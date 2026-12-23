"""FastAPI adapter: the L.7 /health probe plus the M6 read-only /v1 surface.

Seed C.1: day-1 green baseline. The very first commit must include a runnable
app + at least one passing test. Even if the app only serves /health.

Seed L.7: version-stamp the health probe so "which code is live?" is one curl.
  `APP_BUILD` (image tag / git SHA) is set by CI/build (e.g. `ENV APP_BUILD=<tag>`
  in the Dockerfile, or the deploy env). It defaults to "unknown" so dev/test/CI
  on defaults are unaffected. `/health` returns `{status, version, build}` from
  Day 1 (additive fields only -- the liveness `status` contract is untouched).

This module is the seed of `src/<pkg>/adapter/` -- customer-facing API surface
per K.1 boundary discipline (D-001).

M6-W1 adds `/v1`, and it adds NOTHING to the engine. Every number served here is
computed by `app.workflows.recommend`; this module chooses what to expose and how to
label it. If a route ever needs the engine to behave differently, that is a finding.

**The contract this surface freezes (owner Ruling A, 2026-08-16).** A coding request
returns BOTH coding answers -- `coding` (dated evidence, narrower) and `agentic-coding`
(broader, undated evidence) -- and NEITHER leads. The answers are ordered alphabetically
by surface id precisely because alphabetical order is meaningless, and the envelope says
so in the payload rather than in documentation the caller will not read. There is no
`primary` flag, no top-level winner, and no single-answer shortcut, because each of those
would re-introduce a ranking the owner did not make.
"""

from __future__ import annotations

import asyncio
import contextlib
import datetime as dt
import ipaddress
import logging
import os
import sqlite3
import time
from collections.abc import AsyncIterator
from dataclasses import fields
from pathlib import Path
from typing import Any

import anyio.to_thread
from fastapi import FastAPI, Query
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import HTMLResponse, JSONResponse

from app.adapter import nightly
from app.workflows.categories import CATEGORIES, CategorySpec
from app.workflows.coverage import SOURCE_STALE_DAYS, source_health
from app.workflows.families import FAMILIES, REFINED_BOARD, LedFamily, led_family
from app.workflows.floors import derived_floor
from app.workflows.rank import (
    BLEND_INPUT_WEIGHT,
    BLEND_NOTE,
    BLEND_OUTPUT_WEIGHT,
    RankingRow,
    UnbuiltEvidenceError,
    category_ranking,
    require_price_medians,
)
from app.workflows.recommend import (
    BUDGETS,
    Pick,
    Recommendation,
    recommend,
    round_optional_score,
    round_score,
    secondary_age_days,
)
from app.workflows.registry import score_only_models
from app.workflows.schema import open_readonly as schema_open_readonly
from app.workflows.serialize import recommendation_json
from app.workflows.serving_bounds import (
    ServingBounds,
    bounds_from_env,
    egress_problems,
    largest_surface_row_count,
    ranked_row_count,
    standings_problem,
)
from app.workflows.standings import board_standings, evidence_dates

APP_VERSION = "1.2.0"
# CI/build sets APP_BUILD to the image tag or git SHA; defaults to "unknown".
APP_BUILD = os.environ.get("APP_BUILD", "unknown")

API_VERSION = "v1"

_LOG = logging.getLogger(__name__)

#: Ruling A: the surfaces a bare coding request answers on, in a DELIBERATELY
#: non-semantic order. Alphabetical is the point -- any order that could be read as
#: a ranking is the defect this constant exists to avoid.
CODING_INTENT: tuple[str, ...] = ("agentic-coding", "coding")

#: Ruling A's disclosure (REQ-APP-003). It exists to stop a reader inferring a winner from a
#: position, which is the whole reason `task=coding` answers with two surfaces instead of one.
#:
#: **Rewritten at M12-W2 because it had become false, and by our own hand.** It used to open
#: "Answers are ordered alphabetically by surface id" — true when it was written, and untrue since
#: M11 fixed W-064, where the client began putting the SELECTED surface first so that asking for
#: coding stopped being answered by "Agentic coding" three times in a row. The note kept asserting
#: an ordering the reader could see was not happening.
#:
#: The sentence now says what is INVARIANT rather than what the order happens to be: no position
#: means anything. That survives a client reordering, which is the point — a disclosure pinned to
#: an implementation detail is a disclosure with an expiry date.
#:
#: "plans" also became "models" here. The engine ranks MODELS on these surfaces; plans are the
#: subscription CLI's subject, and the word had been copied across (council finding, M11).
ORDERING_NOTE = (  # D-176: Notices.swift holds a copy, held equal by a test
    "No position here means anything: neither coding surface leads the other, and the one you "
    "chose is shown first only because you chose it. They rank different sets of models on "
    "different evidence, and each states its own weakness."
)

#: The ENTIRE surface this milestone declares (REQ-API-001). Asserted exactly, not merely
#: scanned for mutating verbs: the W1 security pass found that FastAPI's defaults shipped four
#: more routes than the plan declares, two of which execute unpinned third-party JavaScript from
#: a CDN. A route nobody declared is a route nobody reviewed.
DECLARED_ROUTES: frozenset[str] = frozenset(
    {
        "/health",
        f"/{API_VERSION}/categories",
        f"/{API_VERSION}/recommendations",
        # FOURTH route, added at M11-W3 under D-134. `/v1/recommendations` reports
        # `eligible_count` beside a `ranking` array that is NOT budget-filtered, and the cap the
        # count was computed against was published nowhere — so a consumer receiving 58 rows under
        # `budget=low` could not even work out which 25 fit (W-044). This resource publishes the
        # caps. It does not change the recommendations payload, which is what D-115 froze.
        f"/{API_VERSION}/budgets",
        # FIFTH, at M17-W4 under D-167: every board's standings as positions, which the phone
        # fetches whatever the question is and keeps, to combine on the device (D-160, #61).
        f"/{API_VERSION}/boards",
        # SIXTH, for the App Store submission under D-248: the privacy policy App Store Connect links,
        # a static page beside the code whose behaviour it describes.
        "/privacy",
    }
)

# docs_url / redoc_url / openapi_url are OFF because the plan declares three routes and these
# would make seven. `/v1/categories` is the discovery surface; it needs no CDN.
#: Environments where a missing or permissive security config is a defect rather than a
#: convenience. Anything else is a developer machine, where refusing to boot helps nobody.
PRODUCTION_ENVS = frozenset({"production", "prod"})

#: The only environments allowed to RELAX the startup checks, spelled exactly. Everything else —
#: including unset — is strict. See `validate_startup_config` for the two Stage-4.0 findings that
#: inverted this default.
RELAXED_ENVS = frozenset({"development", "dev", "test", "local"})

# --- W-017 is CLOSED (M7-W3), and the budget machinery went with it -------------------------------
#
# M6 could not fix the write-while-serving defect -- its signed plan forbade engine changes -- so it
# CONTAINED it by copying the database into memory per request, and then spent a Stage-4.0 round
# deriving a memory ceiling for that copy: an RSS factor, a VM budget, a process baseline, a
# concurrency cap, and a derived `max_database_bytes()`. Every one of those constants existed to
# size a copy that no longer happens.
#
# M7-W2 removed the write; M7-W3 removed the copy. The serving path now opens the operator's file
# read-only and reads it. **A ceiling for a copy that does not happen is a control with nothing
# behind it**, so the constants are deleted rather than left at comfortable values -- keeping them
# would leave a future reader tuning a budget that governs nothing.
#
# What DOES still bound this process is the thread-pool limiter, which is a real property of the
# server regardless of snapshots: sync handlers run on AnyIO's pool, whose default of 40 is a
# number nobody in this project chose.

#: How many requests may execute a handler at once. Set on AnyIO's limiter at startup; `fly.toml`
#: ties its edge concurrency to the same number, and a test fails if the two drift.


class ConfigError(RuntimeError):
    """Security-relevant configuration is missing or unusable. Raised at STARTUP, never per-request.

    V3C-51: a process that boots with a broken security config and fails per-request has already
    served the request that mattered.
    """


def _positive_env(name: str, default: str) -> int:
    """An operator-supplied count that must be a positive integer, checked at import.

    Stage-4.0 MINOR-6: `MODEL_RANKING_MAX_CONCURRENCY=0` made the process boot, bind its port, and
    then hang EVERY request including `/health` — measured at 120 s with no response. A liveness
    probe that never answers reads as a slow start, so the deploy would have been retried rather
    than diagnosed. A negative value does the same, and a non-numeric one crashed with a ValueError
    that said nothing about which variable was wrong.
    """
    raw = os.environ.get(name, default).strip()
    try:
        value = int(raw)
    except ValueError as exc:
        msg = f"{name} must be a positive integer; got {raw!r}"
        raise ConfigError(msg) from exc
    if value < 1:
        msg = (
            f"{name} must be at least 1; got {value}. A limiter of zero binds the port and then "
            "answers nothing, including /health"
        )
        raise ConfigError(msg)
    return value


MAX_CONCURRENT_REQUESTS = _positive_env("MODEL_RANKING_MAX_CONCURRENCY", "8")

#: #187 (M20-W5): requests one client may make per minute. Unset or empty, nothing is limited (the
#: owner's Mac); `fly.toml` sets it for the hosted engine. A fairness control, so it fails OPEN
#: (AGENTS.md section 5): a limiter that breaks serves the request.
RATE_LIMIT_VAR = "MODEL_RANKING_RATE_LIMIT"
#: The most clients counted at once. Past it, an earlier minute's entries are dropped; if every entry
#: is this minute's, a new client is served uncounted, and no count it holds is reset (the W5
#: review's M1: a crowd of new addresses must not free a client already refused).
RATE_WINDOW_KEYS = 10_000
#: path -> how many requests one answer counts as. A `/v1/boards` answer is about 0.5 MB and a phone
#: needs it once a day, so it counts as thirty: four a minute under a limit of 120 (the M20 closure
#: security seat's S1), in a window of its own, so standings never block a question (#228). Every
#: other path counts as one.
RATE_WEIGHTS: dict[str, int] = {"/v1/boards": 30}
#: client -> (the minute, its questions, its standings, whether this window's refusal was logged). One
#: window per minute per client, its two counts in ONE entry, so the full-table rule ("a crowd of new
#: clients never resets a count it holds") holds per client (the M21-W1 review's R1). A refused request
#: is not charged (#228), so the counts alone cannot say whether a refusal was logged.
_RATE_WINDOWS: dict[str, tuple[int, int, int, int]] = {}
#: Which of a client's two counts a path is charged to: standings in one, everything else in the other
#: (#228: standings never block questions).
_STANDINGS, _QUESTIONS = 2, 1
#: The minute a full table was last scanned for an earlier minute's entries, and the scans so far: a
#: table full of this minute's clients is scanned once, not for every new one (the W5 Tester's T2).
#: And the minute a broken limiter last warned, so it warns once a minute (the Tester's R1).
_RATE_STATE: dict[str, int] = {"scanned": -1, "scans": 0, "warned": -1}


def _rate_clock() -> float:
    """The limiter's clock: the wall time, read in one place so a test can hold the minute still."""
    return time.time()


def rate_limit_problems() -> list[str]:
    """What is wrong with the limit's setting, for the startup check: a strict environment refuses it."""
    raw = os.environ.get(RATE_LIMIT_VAR, "").strip()
    if not raw:
        return []
    try:
        value = int(raw)
    except ValueError:
        return [f"{RATE_LIMIT_VAR} must be a whole number of requests per minute; got {raw!r}"]
    return [] if value >= 0 else [f"{RATE_LIMIT_VAR} must not be negative; got {value}"]


def _rate_limit() -> int:
    """The limit in force, or 0 (no limit) when it is unset or unreadable; the startup check refuses
    an unreadable one in production, and a relaxed environment serves rather than refuses."""
    raw = os.environ.get(RATE_LIMIT_VAR, "").strip()
    try:
        return max(int(raw), 0) if raw else 0
    except ValueError:
        return 0


def reset_rate_windows() -> None:
    """Forget every count (tests)."""
    _RATE_WINDOWS.clear()
    _RATE_STATE.update(scanned=-1, scans=0, warned=-1)


def rate_window_count() -> int:
    return len(_RATE_WINDOWS)


def rate_window_used(key: str, now: float, bucket: int = _QUESTIONS) -> int:
    """What `key` has used of this minute's window, in one of its two counts (tests)."""
    window = _RATE_WINDOWS.get(key)
    return window[bucket] if window is not None and window[0] == int(now // 60) else 0


def rate_table_scans() -> int:
    """How many times a full table was scanned for an earlier minute's entries (tests)."""
    return _RATE_STATE["scans"]


def _client_key(request: Any) -> str:
    """The client: Fly's proxy names it in `Fly-Client-IP`; otherwise the connection's address. An IPv6
    address is counted by its /64, which one host holds whole (the W5 review's M1)."""
    named = str(request.headers.get("fly-client-ip", "")).strip()
    client = request.scope.get("client")
    address = named[:64] if named else (str(client[0]) if client else "unknown")
    try:
        parsed = ipaddress.ip_address(address)
    except ValueError:
        return address
    if isinstance(parsed, ipaddress.IPv6Address):
        # An IPv4 address written as IPv6 is that IPv4 client (the W5 Tester's T1).
        if parsed.ipv4_mapped is not None:
            return str(parsed.ipv4_mapped)
        return str(ipaddress.ip_network(f"{parsed}/64", strict=False))
    return address


def _over_limit(key: str, limit: int, now: float, weight: int = 1, bucket: int = _QUESTIONS) -> tuple[bool, int]:
    """Count one request of `weight` for `key` in this minute, in one of its two counts; whether it is
    past `limit`, and the seconds left."""
    minute = int(now // 60)
    wait = 60 - int(now % 60)
    if key not in _RATE_WINDOWS and len(_RATE_WINDOWS) >= RATE_WINDOW_KEYS:
        if _RATE_STATE["scanned"] != minute:
            _RATE_STATE["scanned"] = minute
            _RATE_STATE["scans"] += 1
            for stale in [k for k, (start, *_rest) in _RATE_WINDOWS.items() if start != minute]:
                del _RATE_WINDOWS[stale]
        if len(_RATE_WINDOWS) >= RATE_WINDOW_KEYS:
            return False, wait
    window = list(_RATE_WINDOWS.get(key, (minute, 0, 0, 0)))
    if window[0] != minute:
        window = [minute, 0, 0, 0]
    if window[bucket] + weight > limit:
        # #228: a refused request is not charged, so a client that waits is served at once. Said once
        # per client per window, and never with its address (the W5 review's M4).
        if not window[3]:
            _LOG.info("rate limited: one client passed %d requests in a minute", limit)
        window[3] = 1
        _RATE_WINDOWS[key] = (window[0], window[1], window[2], window[3])
        return True, wait
    window[bucket] += weight
    _RATE_WINDOWS[key] = (window[0], window[1], window[2], window[3])
    return False, wait



#: The largest ranked-model count this process will serve. Measured rather than guessed: the
#: Stage-4.0 pass drove a container capped at the VM size `fly.toml` declares and found ~10,000
#: ranked models using 58% of it and ~50,000 OOM-killed, against 73 in the shipped artifact. Set an
#: order of magnitude below the measured failure and two above today's data, so a refresh that
#: doubles the registry is fine and one that multiplies it by a hundred stops at deploy.
#: The bounds are defined once, in `app.workflows.serving_bounds`, which the refresh checks too
#: (D-173 clause 4, #57); these names are the process's values, read when it starts.
_BOUNDS = bounds_from_env()
MAX_RANKED_ROWS = _BOUNDS.ranked_rows

#: The largest ranking ONE answer may publish. This is an EGRESS bound, not a memory bound, and it
#: is checked at BOOT rather than trimmed at serve time -- deliberately.
#:
#: D-125 added the full `ranking` array beside the three picks, which took an unauthenticated GET
#: from ~1-2 KB to ~20 KB. The obvious fix, truncating in the serializer, is the one thing this
#: product refuses: a silently shortened list is a list the reader believes is complete, and
#: disclosing the truncation would need a new payload field -- a SECOND contract revision, where
#: D-124 permits one and D-125 already spent it.
#:
#: So the artifact is bounded instead of the response. An artifact that would publish a larger
#: answer cannot boot, and the operator is told which surface and what the bound is. Nothing is
#: ever truncated, because the state that would require truncating is unreachable.
#:
#: 500 is a runaway guard, not a product limit: the largest surface today is 58 rows, and 500 caps
#: one answer near ~100 KB. Raising it is a deliberate egress decision, which is why it is an
#: environment variable with a name that says what it costs.
MAX_PUBLISHED_RANKING_ROWS = _BOUNDS.answer_rows

#: The largest `/v1/boards` payload, in (board, model) positions: the same egress bound, checked at
#: boot for the same reason (D-167). Measured on 2026-09-25: 6,955 positions, 500 KB (36 KB gzipped);
#: this runaway guard sits about 3.6 times above that, not a product limit.
MAX_PUBLISHED_STANDINGS_ROWS = _BOUNDS.standings_rows


def _standings_problem(db: Path) -> str | None:
    """Why `/v1/boards` could not be served from `db` (M17-W4 review M1), at this process's bound."""
    return standings_problem(db, MAX_PUBLISHED_STANDINGS_ROWS)


def _largest_surface_row_count(db: Path) -> tuple[str, int] | None:
    """The biggest ranking any single answer would publish, and which surface it is."""
    return largest_surface_row_count(db)


def _ranked_row_count(db: Path) -> int | None:
    """How many models the artifact can actually rank, or None if it cannot be asked."""
    return ranked_row_count(db)


def _db_path() -> Path | None:
    """The evidence database, named EXPLICITLY or not at all.

    The W1 security pass: a working-directory-relative default serves the WRONG DATABASE with a
    200 instead of refusing to boot, and a server's CWD is not a thing anyone reviews. There is no
    default. Unset is a fail-closed 503, like every other unusable-evidence condition.
    """
    raw = os.environ.get("MODEL_RANKING_DB", "").strip()
    return Path(raw) if raw else None


def cors_origins() -> tuple[str, ...]:
    """The explicit origin allowlist, from `MODEL_RANKING_CORS_ORIGINS` (V3C-13).

    **A wildcard is refused, not warned about.** The baseline forbids allow-all with credentials;
    this surface goes further and forbids allow-all outright, because the answer is public data and
    no caller needs a wildcard to read it — while a wildcard frozen into `/v1` would be a contract
    to widen later rather than a default to tighten.

    Empty means NO cross-origin access, which is what a same-origin iOS client needs and is the
    safer of the two possible defaults. The W1 security pass judged deferring this safe on exactly
    that condition: that W3 would not satisfy the clause with a wildcard.
    """
    raw = os.environ.get("MODEL_RANKING_CORS_ORIGINS", "").strip()
    if not raw:
        return ()
    origins = tuple(part.strip() for part in raw.split(",") if part.strip())
    for origin in origins:
        if origin == "*":
            msg = (
                "MODEL_RANKING_CORS_ORIGINS contains '*'. This surface serves public data and needs"
                " no wildcard; a wildcard frozen into /v1 becomes a contract. List origins"
                " explicitly, or leave it unset for no cross-origin access."
            )
            raise ConfigError(msg)
        if not origin.startswith(("http://", "https://")):
            msg = f"MODEL_RANKING_CORS_ORIGINS entry {origin!r} is not an absolute origin"
            raise ConfigError(msg)
    return origins


def open_readonly(path: Path) -> sqlite3.Connection:
    """Open the pipeline database READ-ONLY.

    INV-23: the URI is derived through `Path.resolve().as_uri()`, never concatenated -- a `?` in
    the path silently dropped the mode and created a database when this was string-built elsewhere.
    The construction itself now lives in `app.workflows.schema.open_readonly`, because "elsewhere"
    turned out to include a module written three milestones after this warning (M10 Stage 4.0).

    Read-only is not a precaution here, it is the contract. `schema.connect()` migrates on open
    (W-009), so a serving path that used it would let an anonymous GET rewrite the operator's
    schema. The API reads; the operator migrates, explicitly, with `schema migrate`.
    """
    return schema_open_readonly(path)


#: Memo for `_database_unusable`, keyed on the artifact's identity rather than its path.
#:
#: **M13-W1 review MAJOR-1.** The serving-path probe is the right check and it is not free: an
#: independent seat measured the old structural checks at ~0.06 ms and the new nine-ranking probe at
#: ~11 ms on the shipping artifact, ~75 ms at the largest artifact this process will boot, and
#: ~910 ms at the `MAX_RANKED_ROWS` ceiling. `health()` calls this **per request**, `fly.toml` and
#: `Dockerfile` each poll `/health` every 30 s, and `health()` is a sync handler occupying a worker
#: from the same bounded pool `/v1` uses. The wave reasoned about boot cost only, and the second
#: call site was not in its plan.
#:
#: The key is the artifact's identity and NOT its path, because the refresh publishes by replacing
#: the file (D-129). A memo keyed on the path would keep answering for the artifact that was
#: retired, which is the "healthy to every existence check" shape this module keeps paying for.
#:
#: **M13 Stage 4.0 MAJOR-1: the first key asked the wrong question.** `(path, mtime, size)` asks "is
#: this the same content?", and the probe answers "can this process serve it?". A `chmod 000`, or a
#: same-size write with the mtime set back, left that key unchanged and `/health` read `servable`
#: over a 503. `st_ctime_ns` moves on every chmod, chown and content write, and `os.utime` cannot set
#: it; `st_dev`/`st_ino` name the file itself; the mode and owners are the access the probe depends
#: on, kept in the key for a filesystem whose ctime is coarse.
_UNUSABLE_MEMO: dict[tuple[str | int, ...], str | None] = {}


def _artifact_key(db: Path) -> tuple[str | int, ...] | None:
    """The artifact's identity for the memos below, or `None` when it cannot be stat'd."""
    try:
        s = db.stat()
    except OSError:
        return None
    return (
        str(db), s.st_dev, s.st_ino, s.st_mtime_ns, s.st_ctime_ns, s.st_size,
        s.st_mode, s.st_uid, s.st_gid,
    )  # fmt: skip


def _database_unusable(db: Path) -> str | None:
    """Open the evidence database read-only and ask it whether it can answer. `None` if it can.

    Three checks, and each of them is a way the previous stat-only version said yes to a database
    that could not serve: it must open as SQLite, it must carry the tables the serving path reads,
    and those tables must carry the columns this milestone's engine selects. The third is the one
    that catches a pre-M6 artifact — the schema migrated forward and the read-only path cannot.
    """
    key = _artifact_key(db)
    if key is None:
        # A file that cannot be stat'd cannot be memoised, and it must not acquire a NEW refusal
        # message here: an absent artifact is already reported by the open below, in words an
        # operator has seen since Stage 4.0 BLOCKING-3. Fall through and let it say so.
        return _probe_database(db)
    if key in _UNUSABLE_MEMO:
        return _UNUSABLE_MEMO[key]
    verdict = _probe_database(db)
    # Bounded so a long-lived process that sees many artifacts cannot grow this without limit. Two
    # entries is enough for the case that matters -- the artifact being served and the one that just
    # replaced it -- and the cost of a miss is one probe, not an error.
    if len(_UNUSABLE_MEMO) > 4:
        _UNUSABLE_MEMO.clear()
    _UNUSABLE_MEMO[key] = verdict
    return verdict


#: (artifact key) -> its score-only count: `/health` is probed every few seconds, and the artifact changes nightly.
_SCORE_ONLY_MEMO: dict[object, int] = {}


def _score_only_count(db: Path) -> int | None:
    """The served artifact's score-only models (D-258 clause 5), or None when it cannot be read: `/health`'s
    `status` never depends on it."""
    key = _artifact_key(db)
    if key is not None and key in _SCORE_ONLY_MEMO:
        return _SCORE_ONLY_MEMO[key]
    try:
        conn = open_readonly(db)
        try:
            count = len(score_only_models(conn))
        finally:
            conn.close()
    except sqlite3.Error:
        return None
    if key is not None:
        if len(_SCORE_ONLY_MEMO) > 4:
            _SCORE_ONLY_MEMO.clear()
        _SCORE_ONLY_MEMO[key] = count
    return count


def _probe_database(db: Path) -> str | None:
    """The probe itself. Separated only so `_database_unusable` can memoise it."""
    try:
        conn = open_readonly(db)
    except sqlite3.Error as exc:
        return f"MODEL_RANKING_DB cannot be opened read-only: {type(exc).__name__}"
    try:
        tables = {
            row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")
        }
        missing = {"scores", "pricing"} - tables
        if missing:
            return (
                f"MODEL_RANKING_DB is not a model_ranking database — missing table(s) "
                f"{sorted(missing)}"
            )
        columns = {row[1] for row in conn.execute("PRAGMA table_info(scores)")}
        if "effort" not in columns:
            return (
                "MODEL_RANKING_DB predates M5's effort column, and the serving path is read-only "
                "so it cannot migrate. Run `python -m app.workflows.schema migrate --db PATH` "
                "before shipping this artifact; serving it would answer every request with zero "
                "picks while /health reported the deploy healthy"
            )
        # M7-W2: a FOURTH way to say yes to a database that cannot serve. Until this wave
        # `recommend()` built the price medians itself, so an empty `px_median` was impossible at
        # serving time. The build moved to `app.workflows.build`, and `rank.py` JOINs that table —
        # an empty one yields zero rows, `recommend()` returns None, and every query answers 200
        # with no picks while `/health` reports a healthy build. Refusing to boot is the fail-closed
        # direction (V3C-33/45), and it names the command rather than leaving an operator to guess.
        if (
            "px_median" not in tables
            or not conn.execute("SELECT count(*) FROM px_median").fetchone()[0]
        ):
            return (
                "MODEL_RANKING_DB has no price medians, so every query would answer with no "
                "picks. Build it with `python -m app.workflows.build --db <path>`"
            )
        # M13-W1, REQ-FIX-002: the FIFTH way this probe said yes to a database that cannot serve,
        # and the last one it can be made to have.
        #
        # Every check above names an object from a list somebody wrote down. `models` was never on
        # that list — and `rank.py` joins it on every ranking — so an artifact with `scores`,
        # `pricing` and price medians but no `models` was reported USABLE. The process booted,
        # `/health` said the build was live, and each surface answered unavailable per request.
        # W-023 and W-058 are the same shape: healthy to every existence check, answering nothing.
        #
        # A longer list would only move the failure to the next table a query acquires, because a
        # list is a thing somebody has to remember. So the probe RUNS the serving path instead —
        # one real ranking per advertised surface, read-only, measured at 14 ms for all nine on the
        # shipping artifact. It cannot drift from the code it is checking, because it IS that code.
        #
        # `UnbuiltEvidenceError` is deliberately NOT caught: it is the engine's own way of saying
        # "this artifact is not built", which the checks above already report in words an operator
        # can act on, and swallowing it here would hide a real refusal behind a generic one.
        # **The result is READ, not merely produced — M13-W1 review BLOCKING-1.** The first cut of
        # this loop called `category_ranking` and threw the rows away, so it caught a MISSING table
        # (which raises) and missed an EMPTY one (which returns zero rows). An independent seat
        # reproduced three artifacts that still booted green: `DELETE FROM models`,
        # `DELETE FROM scores`, and a `px_median` holding one row that joins nothing. Each answered
        # every surface with "no evidence to rank" while `/health` said `servable`. The comment
        # here previously claimed to be "the last way this probe can say yes"; it was not, and the
        # claim was refuted by a three-line reproduction.
        #
        # **The rule is ZERO surfaces, not any surface, and the difference is a deliberate refusal
        # to fail closed too hard.** An artifact that ranks eight of nine is degraded, and the
        # engine already answers the ninth honestly per request (`main.py` returns "no evidence to
        # rank" for that surface). Refusing to boot on it would turn a partial outage into a total
        # one. An artifact that ranks NOTHING serves nothing, and that is what this refuses.
        rankable = 0
        for surface, spec in CATEGORIES.items():
            try:
                if category_ranking(conn, spec):
                    rankable += 1
            except sqlite3.Error as exc:
                return (
                    f"MODEL_RANKING_DB cannot answer the `{surface}` surface: "
                    f"{type(exc).__name__}: {exc}. The schema is missing something the ranking "
                    f"reads; serving this artifact would report a healthy build and answer every "
                    f"query with nothing"
                )
        if rankable == 0:
            return (
                "MODEL_RANKING_DB ranks nothing on any of the "
                f"{len(CATEGORIES)} advertised surfaces. Its schema is readable, so this is an "
                "EMPTY or half-built artifact rather than a wrong one — the shape that answers "
                "every query with no picks while /health reports a healthy build. Build it with "
                "`python -m app.workflows.build --db <path>`"
            )
    except sqlite3.Error as exc:
        return f"MODEL_RANKING_DB is unreadable: {type(exc).__name__}"
    finally:
        with contextlib.suppress(sqlite3.Error):
            conn.close()
    return None


def _egress_problems(db: Path) -> list[str]:
    """The artifact-size bounds, each checked at boot and never trimmed at serve time: the largest
    single answer, the `/v1/boards` payload (D-167) and the ranked-model count. The refresh checks
    its candidate against the same function (D-173 clause 4)."""
    return egress_problems(db, ServingBounds(answer_rows=MAX_PUBLISHED_RANKING_ROWS,
                                             standings_rows=MAX_PUBLISHED_STANDINGS_ROWS,
                                             ranked_rows=MAX_RANKED_ROWS))


#: D-171 (M18-W1): the Host names this engine answers to, a comma list. The service always sets it
#: (loopback included, so a browser page cannot rebind a name to the engine); unset, as in tests and
#: by-hand development, every Host is served.
ALLOWED_HOSTS_VAR = "MODEL_RANKING_ALLOWED_HOSTS"
#: D-171: the address uvicorn binds, as the service's launcher passes it. Loopback unless opted in.
BIND_VAR = "MODEL_RANKING_BIND"
_LOOPBACK = frozenset({"127.0.0.1", "::1", "localhost"})


def allowed_hosts() -> frozenset[str]:
    """The Host names on the service's list, lower-cased; empty when no list is set."""
    raw = os.environ.get(ALLOWED_HOSTS_VAR, "")
    return frozenset(name.strip().lower() for name in raw.split(",") if name.strip())


def _host_name(header: str) -> str:
    """A Host header without its port: `[::1]:8080` -> `::1`, `a.local:8080` -> `a.local`."""
    host = header.strip().lower()
    if host.startswith("["):
        return host[1 : host.index("]")] if "]" in host else host
    return host.rsplit(":", 1)[0] if host.count(":") == 1 else host


def _arrived_off_loopback(server: Any) -> bool:
    """Whether a request came in on a network address rather than loopback: uvicorn reports the
    local address each connection arrived on, whatever the bind. A name, as tests use, is not one."""
    import ipaddress

    if not server:
        return False
    try:
        return not ipaddress.ip_address(str(server[0])).is_loopback
    except ValueError:
        return False


def validate_startup_config(env: str | None = None) -> tuple[str, ...]:
    """Check the security-relevant configuration once, at import, and FAIL CLOSED unless told not to.

    V3C-51. Returns the warnings a deliberately relaxed environment may run with; raises otherwise.

    **Two Stage-4.0 BLOCKING findings live in the first three lines of this function.**

    *The environment used to default to `development`*, which is the permissive branch — so the
    hardening activated only when `APP_ENV` was spelled exactly `production` or `prod`, and the only
    places setting that were `Dockerfile` and `fly.toml`, two files this milestone explicitly
    declines to adopt. `APP_ENV=staging` with no database booted and served happily. An unset or
    unrecognised environment is now the STRICT branch: a process that cannot tell where it runs
    assumes the place where being wrong costs the most.

    *And the database check asked whether the VARIABLE was set*, never whether a database exists —
    while the deploy proposals set that variable unconditionally against a separately-shipped
    volume. The result was a process that booted, answered `/health` with 200, and failed every real
    request; Stage 4.3 verifies deploys with `/health`, so it would have called that deploy healthy.
    """
    raw_env = env if env is not None else os.environ.get("APP_ENV", "")
    environment = raw_env.strip().lower()
    problems: list[str] = []

    cors_origins()  # raises ConfigError on a wildcard or a malformed origin, in every environment

    strict = environment not in RELAXED_ENVS
    if environment and environment not in RELAXED_ENVS and environment not in PRODUCTION_ENVS:
        problems.append(
            f"APP_ENV={raw_env.strip()!r} is not a recognised environment, so the startup checks "
            f"are being applied strictly. Set one of {sorted(RELAXED_ENVS | PRODUCTION_ENVS)}"
        )

    db = _db_path()
    if db is None:
        problems.append("MODEL_RANKING_DB is unset — the process has no evidence database to serve")
    elif not db.is_file():
        problems.append(
            "MODEL_RANKING_DB points at no readable file — the evidence database is a shipped "
            "artifact (D-116) and this process has none, so /health would report a healthy deploy "
            "over a total evidence outage"
        )
    else:
        # **Stage 4.0 re-review RR-BLOCKING-2: stat is not open.** The previous check asked the
        # filesystem about the path and never asked SQLite about the contents, so a zero-byte file,
        # a truncated one, a non-SQLite one and one the process cannot read all booted and answered
        # `/health` with 200. It was not hypothetical: this repository's own `advisor.db` is
        # pre-M6 schema, the read-only serving path cannot migrate it, and the process would have
        # served 200s with zero picks over it. Stage 4.3 verifies deploys with `/health`.
        problem = _database_unusable(db)
        if problem:
            problems.append(problem)

        # The database-SIZE ceiling was deleted at M7-W3 with the snapshot it existed for, and the
        # Stage-4.0 pass proved that deletion right by measuring the thing it measured: a file
        # inflated to 121 MB with the same 73 models cost **zero** additional memory, so the old
        # check would have refused a harmless artifact. It also showed what the old check MISSED —
        # a 6 MB artifact with 10,000 ranked models reached 58% of a 256 MB VM, and 50,000 models
        # was OOM-killed. **The cost is linear in RANKED ROWS, not in file bytes.**
        #
        # So the ceiling is not restored, it is re-pointed at the right quantity. Not attacker
        # reachable — `task` and `budget` are closed enums and the artifact is operator-built — but
        # a data refresh that outgrows the machine should still fail at DEPLOY rather than under
        # the first burst of traffic, which is what W-017's condition (a) was always about.
        problems.extend(_egress_problems(db))

    # D-171: beyond loopback only with a list of the Hosts the engine answers to. The service's
    # preflight turns this problem into a refused start.
    bind = os.environ.get(BIND_VAR, "127.0.0.1").strip().lower()
    if bind not in _LOOPBACK and not allowed_hosts():
        problems.append(
            f"{BIND_VAR}={bind!r} serves beyond loopback with no {ALLOWED_HOSTS_VAR}: a page in the "
            "owner's browser could rebind a name to this engine (D-171)"
        )

    # D-154: the engine's own nightly refresh runs only where ingestion may (D-116).
    refresh_problem = nightly.switch_problem(
        os.environ.get(nightly.SWITCH), environment, RELAXED_ENVS
    )
    if refresh_problem:
        problems.append(refresh_problem)

    if strict and APP_BUILD == "unknown":
        problems.append(
            "APP_BUILD is unset — /health cannot say which code is live, so a deploy cannot be"
            " verified (L.7)"
        )

    # #187 (M20-W5): an unreadable request limit is a broken fairness control at boot, not per request.
    problems.extend(rate_limit_problems())
    if strict and not _rate_limit():
        # The owner's Mac runs strict with no limit; a hosted engine sets one (`fly.toml`). Said, not
        # refused (the W5 review's R2).
        _LOG.warning("%s is unset or 0: this engine serves with no request limit", RATE_LIMIT_VAR)
    if problems and strict:
        raise ConfigError("; ".join(problems))
    return tuple(problems)


@contextlib.asynccontextmanager
async def _lifespan(_app: FastAPI) -> AsyncIterator[None]:
    """W-017 condition (c): cap in-process concurrency EXPLICITLY, inside the running loop.

    Sync handlers run on AnyIO's thread pool, whose default limiter is **40** — a number this
    project never chose, while `fly.toml` asserted `hard_limit = 8` as "W-017's containment". Two
    different caps, one of them accidental, is not a containment; it is a coincidence that happened
    to be in the safer direction. Setting it here makes the memory arithmetic above true of the
    process that actually runs, and `test_the_concurrency_cap_is_applied_to_the_running_loop` reads
    it back rather than trusting this comment.

    It cannot be done at import: the limiter needs a loop, and asking for one outside a lifespan
    raises. That is also why the first attempt at this condition failed loudly instead of silently
    doing nothing — which is the better of the two ways to get it wrong.
    """
    anyio.to_thread.current_default_thread_limiter().total_tokens = MAX_CONCURRENT_REQUESTS
    # D-154: the nightly refresh is a task on this loop that only ever WAITS on a child process, so
    # a cycle that hangs, raises or is killed cannot hold a request (see `nightly`'s docstring).
    schedule = nightly.NightlyRefresh.from_environment(RELAXED_ENVS)
    task = None
    if schedule is not None:
        _NIGHTLY["schedule"] = schedule
        task = asyncio.create_task(schedule.serve(), name="nightly-refresh")
    try:
        yield
    finally:
        if task is not None:
            task.cancel()
            with contextlib.suppress(asyncio.CancelledError):
                await task
        _NIGHTLY.pop("schedule", None)


#: The running schedule, for `/health`. Empty when the switch is off.
_NIGHTLY: dict[str, nightly.NightlyRefresh] = {}


app = FastAPI(
    title="model_ranking",
    version=APP_VERSION,
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
    lifespan=_lifespan,
)


#: **Run at import, which is the only startup this process has.** `make serve` is
#: `uvicorn app.adapter.main:app`, so importing this module IS the boot — and until M6-W3 this
#: validator was defined and called by nothing but tests. All three review seats found it
#: independently, and the security seat named why mutation testing could not: a mutant of a
#: function no production path reaches is killed by a test of a function nobody calls.
STARTUP_WARNINGS = validate_startup_config()
if STARTUP_WARNINGS:
    # **Emitted, not just returned.** The first version computed these and dropped them, which is a
    # smaller instance of the defect this same fix closed one line up — and the test asserting the
    # development path had a docstring saying "a developer machine that stays silent about it is a
    # control nobody learns from" while the process stayed silent. Found by the W3 code review.
    logging.getLogger(__name__).warning(
        "model_ranking starting with unmet configuration: %s", "; ".join(STARTUP_WARNINGS)
    )

#: #55 (D-173 clause 5): responses of 1 KB or more are gzip-compressed for a client that accepts it.
#: The data is public, so compression leaks nothing; `/v1/boards` goes from about 500 KB to about
#: 36 KB. The phone's URLSession asks for it and decompresses before any size check.
app.add_middleware(GZipMiddleware, minimum_size=1024)

_ALLOWED_ORIGINS = cors_origins()
if _ALLOWED_ORIGINS:
    from fastapi.middleware.cors import CORSMiddleware

    app.add_middleware(
        CORSMiddleware,
        allow_origins=list(_ALLOWED_ORIGINS),
        # Credentials are never allowed on this surface: it serves public data and authenticates
        # nobody, so allowing them could only ever be an accident with consequences.
        allow_credentials=False,
        allow_methods=["GET"],
        allow_headers=["Accept", "Content-Type"],
    )


@app.middleware("http")
async def _limited(request: Any, call_next: Any) -> Any:
    """#187: one client past the limit in a minute is told to wait; `/health` never is. Fails open.
    Declared before `_known_host`, so Starlette runs the Host check first: a request to a Host not on
    the list is a 400 and is never counted (INV-26; the M20 closure security seat's S2)."""
    limit = _rate_limit()
    if limit and request.url.path != "/health":
        now = _rate_clock()
        try:
            # A weight above the limit costs the whole minute, never every minute (the closure fixes M4).
            weight = min(RATE_WEIGHTS.get(request.url.path, 1), limit)
            # #228: standings count apart from questions, in the client's one entry (the W1 review's R1),
            # so standings never block questions (phones behind one carrier address fetch them together).
            bucket = _STANDINGS if request.url.path in RATE_WEIGHTS else _QUESTIONS
            over, wait = _over_limit(_client_key(request), limit, now, weight, bucket)
        except Exception as exc:
            # Fails open, and says so once a minute: a broken limiter must be seen (the W5 review's
            # M4), not repeated on every request (the Tester's R1).
            if _RATE_STATE["warned"] != int(now // 60):
                _RATE_STATE["warned"] = int(now // 60)
                _LOG.warning("rate limiter failed (%s); requests are served", type(exc).__name__)
            over, wait = False, 0
        if over:
            response = _error(429, "rate_limited", "Too many requests from one client; try again shortly.")
            response.headers["Retry-After"] = str(max(wait, 1))
            response.headers["X-Content-Type-Options"] = "nosniff"
            return response
    return await call_next(request)


@app.middleware("http")
async def _known_host(request: Any, call_next: Any) -> Any:
    """D-171: with a list set, a request to a Host not on it is refused before any route runs. With
    no list, only what arrives on loopback is served, whatever the bind: `make run` and a hand-typed
    uvicorn bound 0.0.0.0 with no list, and this is what holds them (W1 review B1)."""
    allowed = allowed_hosts()
    refused = (_host_name(request.headers.get("host", "")) not in allowed if allowed
               else _arrived_off_loopback(request.scope.get("server")))
    if refused:
        response = _error(400, "unknown_host", "This engine does not answer to that host.")
        response.headers["X-Content-Type-Options"] = "nosniff"
        return response
    return await call_next(request)


@app.middleware("http")
async def _no_sniff(request: Any, call_next: Any) -> Any:
    """Error and answer bodies are JSON; never let a browser guess otherwise."""
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


@app.exception_handler(Exception)
async def _unhandled(request: Any, exc: Exception) -> JSONResponse:
    """The 500, in the same shape as every other error and with the same header.

    Starlette's `ServerErrorMiddleware` sits OUTSIDE user middleware, so the header above never
    reached an unhandled error — the W1 security re-review measured it. This handler also keeps the
    exception's text out of the body: an exception message is the one place a secret reaches a
    response without anyone deciding it should.

    The header is set HERE rather than relying on the middleware, for the same reason this handler
    exists: `ServerErrorMiddleware` runs outside it, so nothing above would ever add it.
    """
    response = _error(500, "internal_error", "The request could not be served.")
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


# `serving_snapshot` was DELETED at M7-W3, and W-017 closed with it.
#
# It copied the whole evidence database into memory for every unauthenticated GET, because
# `recommend()` wrote on every call and an HTTP surface cannot serve from a read-write handle. That
# containment was measured at roughly 47,000x amplification and named by D-116 as a condition of
# go-live. Three security passes derived three different numbers for it and the closure review
# explained why: the ratio is dominated by database SIZE, an operator variable an attacker cannot
# move, so the per-byte figure was never the quantity that decided anything.
#
# **The amplification is not bounded now, it is gone.** M7-W2 moved the median build into
# `app.workflows.build`, so the serving path performs no write at all and reads the operator's file
# directly through `open_readonly`. Nothing is copied, so there is no ceiling to compute and no
# budget to tune -- the machinery that existed only to size that copy went with it.


def _echo(value: str, limit: int = 40) -> str:
    """Attacker-controlled text going back out. Bounded, and bounded visibly."""
    return value if len(value) <= limit else f"{value[:limit]}…"


def _error(status: int, code: str, message: str) -> JSONResponse:
    """The one error shape. Loud, closed, and carrying no filesystem path (REQ-API-005)."""
    return JSONResponse(status_code=status, content={"error": {"code": code, "message": message}})


def _evidence_dating(picks: tuple[Pick, ...], benchmark: str) -> tuple[str, str | None]:
    """Whether the evidence THIS ANSWER served carries evaluation dates (REQ-API-004).

    Derived from the rows actually published, never from the category's policy -- publishing the
    policy where the reader will assume evidence is the exact defect M5's security review caught
    as BLOCKING-1.

    **The note NAMES the benchmark (M13-W2, REQ-UNC-003).** It used to say "This answer's
    benchmark", and six of the twelve score sources in the shipping artifact carry no evaluation
    date at all. The criterion is that every source carries a date or the product names the one
    that does not; a sentence about "this answer's benchmark" names nothing a reader could look up.

    It describes the EVIDENCE IN THIS ANSWER, not the board's publishing habits. The first version
    said "TerminalBench publishes no evaluation dates", which is false: the board publishes a `Run
    date` column that the shipping artifact was built before this milestone learned to read. Which
    of the two is true is a fact about the build, and the answer can only see its own rows.
    """
    if not picks:
        return "unknown", None
    dated = [p.evidence_date is not None for p in picks]
    if all(dated):
        return "dated", None
    if not any(dated):
        return (
            "undated",
            f"The {benchmark} evidence in this answer carries no evaluation dates, only model "
            "release dates. Its scores cannot be aged, so freshness is unknown rather than recent.",
        )
    return (
        "mixed",
        f"Some picks in this answer carry an evaluation date from {benchmark} and some do not; "
        "the undated ones cannot be aged.",
    )


def _source_health_json(
    conn: sqlite3.Connection, spec: CategorySpec, today: dt.date
) -> dict[str, Any]:
    """Whether this surface's evidence source has gone quiet, on a WALL CLOCK (REQ-API-005).

    **This exists because the first version of this wave failed OPEN, and that is the one direction
    a health check may never fail in.** What shipped was `Recommendation.stale_notice`, whose own
    docstring (`recommend.py:245-252`) admits it is a RELATIVE proxy: newest `run_date` compared
    against newest `observed_at` in the same database. For a CLI run right after an ingest that is
    a fair signal. For a server process serving one static file for months it is structurally
    incapable of firing — the two dates freeze together and the answer goes quiet exactly as the
    evidence ages. The wave's own fixture proved it: `source_health` reported both sources stale
    (swebench 172 days; the DeepSWE board with no parseable date at all) while the payload served
    `stale_notice: null`.

    `coverage.source_health` is the project's wall-clock model and it was already hardened for this:
    a source with rows but NO parseable date reports `stale=True` (`coverage.py:66-69`), which is
    fail-toward-disclosure. The API reads that, rather than owning a second opinion about freshness.

    Unknown is not healthy. A benchmark the database has never heard of reports `stale: true`.

    **Keyed on the BENCHMARK, not on `spec.primary_source`.** The first version of this fix joined
    on `primary_source`, which `categories.py:23` annotates as *"informational"* — and
    `rank.py:173-235` selects rows by `benchmark` with **no source predicate**, while `rank.py:52`
    registers `epoch_swe_bench_verified` as a second first-class source for the same benchmark. The
    security re-review built the case: swebench re-dated fresh, Epoch rows 800 days old winning the
    ranking, and the payload asserted `"stale": false` beside a `sources` list naming Epoch. **One
    payload contradicting itself, and a positive false claim of freshness is worse than the silence
    it replaced.** So this asks what the ranking asks: every source contributing to this benchmark,
    stale if ANY of them is stale.
    """
    sources = [
        row[0]
        for row in conn.execute(
            "SELECT DISTINCT source FROM scores WHERE benchmark = ? ORDER BY source",
            (spec.primary_benchmark,),
        )
    ]
    by_source = {h.source: h for h in source_health(conn, today=today)}
    entries: list[dict[str, Any]] = []
    for name in sources:
        health = by_source.get(name)
        if health is None:  # pragma: no cover - a source with rows always appears in the report
            entries.append(
                {
                    "source": name,
                    "rows": 0,
                    "newest_run_date": None,
                    "age_days": None,
                    "stale": True,
                }
            )
            continue
        age = health.age_days
        # A negative age is evidence dated in the FUTURE. `coverage.py:253` reads `age > window`,
        # which is False for a negative number, so an unusable date reported HEALTHY. That branch
        # was CLI-only until this wave put it on a network. Unusable is not fresh.
        stale = bool(health.stale or (age is not None and age < 0))
        entries.append(
            {
                "source": health.source,
                "rows": health.rows,
                "newest_run_date": health.newest_run_date,
                "age_days": age,
                "stale": stale,
            }
        )

    if not entries:
        return {
            "benchmark": spec.primary_benchmark,
            "sources": [],
            "stale": True,
            "notice": (
                f"No evidence source for {spec.primary_benchmark} is present in the served "
                "database, so freshness cannot be established."
            ),
            "reason": "no_source",  # D-176 clause 7: why `sources` is empty
        }

    stale_entries = [e for e in entries if e["stale"]]
    notice: str | None = None
    if stale_entries:
        parts = []
        for entry in stale_entries:
            age = entry["age_days"]
            if age is None:
                parts.append(f"{entry['source']} publishes no parseable evaluation date")
            elif age < 0:
                parts.append(f"{entry['source']} is dated {-age} days in the future")
            else:
                parts.append(f"{entry['source']} last published {age} days ago")
        notice = (
            f"Evidence behind {spec.primary_benchmark} may be out of date past the "
            f"{SOURCE_STALE_DAYS}-day window: {'; '.join(parts)}. The ranking may not reflect "
            "current models."
        )
    return {
        "benchmark": spec.primary_benchmark,
        "sources": entries,
        "stale": bool(stale_entries),
        "notice": notice,
        "reason": None,
    }


#: Pick fields whose value is VERBATIM third-party text rather than a number or an allowlisted
#: identifier. `model` and `vendor` are safe: they come from the canonical registry, so a source can
#: only influence WHICH registered name is chosen, never what the string is. `harness` is different
#: — it is copied out of a leaderboard row, and nothing upstream bounds it.
UNTRUSTED_PICK_TEXT = frozenset({"harness"})

#: Where a third-party string is cut. Far longer than every real harness name in the current
#: artifact; short enough that a hostile leaderboard row cannot push a megabyte through an
#: unauthenticated GET into whatever renders it. Stage 4.0 MINOR-7 — hygiene today, and worth doing
#: now because an iOS client is the next piece of work rather than a distant one.
MAX_UNTRUSTED_TEXT = 120


def _bounded_pick(pick: dict[str, Any]) -> dict[str, Any]:
    """Bound the pick fields that carry third-party text through to the caller."""
    for field in UNTRUSTED_PICK_TEXT:
        value = pick.get(field)
        if isinstance(value, str) and len(value) > MAX_UNTRUSTED_TEXT:
            pick[field] = value[:MAX_UNTRUSTED_TEXT] + "…"
    return pick


#: `Recommendation` fields the envelope RELOCATES rather than repeats. `task` is the answer's
#: `surface`; `budget` belongs to the query, which is one query for all the answers — repeating it
#: per answer would give two copies of one value a chance to disagree.
RELOCATED_FIELDS = ("task", "budget")

#: **The publication allowlist for an UNAUTHENTICATED surface (Stage 4.0 BLOCKING-1).**
#:
#: W1's hand-written dictionary was a drift hazard and W2 was right to kill it — but on a public
#: surface that dictionary was also doing a second job nobody had named: it decided what gets
#: PUBLISHED. Replacing it with an `asdict` passthrough made the default for every future engine
#: field "served to anonymous callers, because nobody excluded it". The parity tests could not see
#: it: they enforce that engine fields REACH the payload, never that only declared ones do.
#:
#: So the two jobs are now separate and both explicit. `recommendation_json` still enumerates
#: nothing — a field added to the engine cannot silently fail to arrive. This set decides whether
#: it is allowed OUT, and `test_no_engine_field_reaches_the_public_surface_undeclared` fails until
#: a human puts a new field in one of the three lists. **Publication is a decision, not a default.**
PUBLIC_ANSWER_FIELDS = frozenset(
    {
        "ranking_effort",
        "sources",
        "eligible_count",
        "frontier_size",
        "close_call",
        "close_call_fact",  # D-176
        "effort_mix_notice",
        "stale_notice",
        "picks",
    }
)

#: Engine fields deliberately WITHHELD from `/v1`. Empty today, and it exists so that withholding
#: one is a recorded decision rather than an omission.
WITHHELD_ANSWER_FIELDS: frozenset[str] = frozenset()

#: **The same decision, one level down (Stage 4.0 re-review RR-BLOCKING-1).** `picks` is a single
#: allowlisted key whose value is the recursive serialization of every `Pick` — nineteen more
#: fields, and the first version of this fix filtered none of them. The finding it was closing had
#: named both halves in its own narration ("all nineteen `Pick` fields and all ten `Recommendation`
#: fields") and the fix restored the allowlist for the ten. An allowlist that stops at the top level
#: of a nested document is not an allowlist; it is a lid on one drawer.
PUBLIC_PICK_FIELDS = frozenset(
    {
        "label",
        "model",
        # D-182 (#138): the model's id, so a client makes one card per model, as the engine decides
        # one; additive, never shown.
        "model_id",
        "vendor",
        "score",
        "metric",
        "secondary_score",
        "blended_per_m",
        "input_per_m",
        "output_per_m",
        "evidence_date",
        "harness",
        "effort",
        "higher_effort",
        "higher_effort_score",
        "effort_note",
        "confidence",
        "confidence_basis",
        "why",
        "trade_off",
        # D-136: the machine-readable half of the two sentences above. Published so a client can
        # compose them in another language from the same values the English is derived from,
        # rather than the engine holding a second copy of the product's voice — which is what
        # `?lang=tr` would have made it hold.
        "why_fact",
        "trade_off_fact",
    }
)

#: Pick fields deliberately WITHHELD. Empty today, same reason as above.
WITHHELD_PICK_FIELDS: frozenset[str] = frozenset()


#: Fields a RANKING row publishes. Deliberately smaller than `PUBLIC_PICK_FIELDS`: a ranking row is
#: a model's position in one ordering, while a pick additionally carries WHY the engine chose it
#: (`label`, `why`, `trade_off`), which is meaningless for a row nobody chose. Keeping the sets
#: separate also keeps the payload honest about its own size — up to 44 rows per answer.
PUBLIC_RANKING_FIELDS = frozenset(
    {
        "model",
        "vendor",
        "score",
        "metric",
        "secondary_score",
        "blended_per_m",
        "input_per_m",
        "output_per_m",
        "evidence_date",
        "harness",
        "effort",
    }
)


def _ranking_json(rows: list[RankingRow], spec: CategorySpec) -> list[dict[str, Any]]:
    """The full ranking for one surface, in the ENGINE's order (D-125).

    **The client never re-sorts this** (M8 plan, Trap 1). The order is the engine's answer to one
    question — highest primary-benchmark score first — and a client that re-orders it is answering
    a different question with the engine's numbers.

    Derived from the dataclass rather than enumerated, for the same reason `_answer_json` stopped
    listing nineteen `Pick` fields by hand: a field added to `RankingRow` arrives here whether or
    not anyone remembers this function exists, and the allowlist above decides what is published.
    """
    published = []
    for row in rows:
        raw = {f.name: getattr(row, f.name) for f in fields(row)}
        entry = {k: v for k, v in raw.items() if k in PUBLIC_RANKING_FIELDS}
        # D-109: rounding happens at the OUTPUT BOUNDARY, and this is one. Every other boundary
        # already did it -- recommend.py, rank.py's export, subscribe.py, coverage.py -- and this
        # function, added with D-125, did not. The result was one model appearing TWICE in a single
        # payload with two different scores: 83.5 in `picks` and 83.47107438016529 in `ranking`,
        # rendered on the phone as "83.5 % resolved" directly above "83.471 % resolved". D-109's
        # own rationale names this exact shape. Found by the M8 fresh-eyes review.
        entry["score"] = round_score(entry["score"])
        entry["secondary_score"] = round_optional_score(entry["secondary_score"])
        # The metric is a property of the SURFACE, not of the row, and the client needs it beside
        # every score it renders rather than having to reach back up the payload.
        entry["metric"] = spec.metric
        published.append(_bounded_pick(entry))
    return published


def _answer_json(
    spec: CategorySpec,
    ranking: list[dict[str, Any]],
    rec: Recommendation | None,
    unavailable_reason: str | None,
    source_health_json: dict[str, Any],
    unavailable_reason_code: str | None = None,
) -> dict[str, Any]:
    """One answer: the engine's own serialization, plus the fields only the API knows.

    **Nothing here enumerates an engine field.** The previous version listed all nineteen `Pick`
    fields and all ten `Recommendation` fields by hand; it was correct the day it was written and
    the W1 review killed it by deleting one line, with every test still green. `recommendation_json`
    walks the dataclass, so a field added to the engine arrives here whether anyone remembers it or
    not — and `tests/unit/test_serializer_parity.py` fails if one does not.

    The API's own additions are the ones the engine cannot know: which surface this is, how fresh
    its source is on a wall clock, whether its evidence carries dates, and why it has no picks.
    """
    picks = rec.picks if rec else ()
    dating, dating_note = _evidence_dating(picks, spec.primary_benchmark)

    if rec is not None:
        # The engine's own serialization, and NOTHING to fall back on. The first version merged
        # the engine over a scaffold of Nones built from the dataclass, which meant a field the
        # serializer dropped was silently replaced by `null` — the W2 fault injection caught it:
        # deleting `close_call` and `effort_mix_notice` left every test green because the scaffold
        # supplied them. A default that hides a missing field is the mirror problem wearing a
        # different hat.
        engine = recommendation_json(rec)
        # Filtered to what this surface DECLARES it publishes, not to what the engine happens to
        # carry. An undeclared field is dropped rather than served, and the citing test fails on it
        # so the drop is loud in CI rather than silent in production.
        engine = {k: v for k, v in engine.items() if k in PUBLIC_ANSWER_FIELDS}
        # ...and the same filter one level down, because `picks` is a door rather than a value.
        engine["picks"] = [
            _bounded_pick({k: v for k, v in pick.items() if k in PUBLIC_PICK_FIELDS})
            for pick in engine.get("picks", [])
        ]
    else:
        # No run happened, so there is nothing to serialize and every engine field is genuinely
        # absent. This scaffold is a statement about an ANSWER THAT DOES NOT EXIST, not a fallback
        # for one that does.
        engine = {
            field.name: [] if field.name == "picks" else None
            for field in fields(Recommendation)
            if field.name in PUBLIC_ANSWER_FIELDS
        }
        engine.update(
            eligible_count=0,
            frontier_size=0,
            sources=[],
            # The caller asked about a surface and the surface has a policy, even with no run.
            # Where a run EXISTS its own value wins — M5's BLOCKING-1, never the policy in place
            # of the evidence.
            ranking_effort=spec.ranking_effort,
        )

    return {
        **engine,
        "surface": spec.id,
        "title": spec.title,
        # D-125: every model the engine ranked for this surface, in its order. Per-answer by
        # construction, so it cannot become a cross-surface leaderboard — Ruling A is untouched.
        "ranking": ranking,
        "primary_benchmark": spec.primary_benchmark,
        "metric": spec.metric,
        "source_health": source_health_json,
        "evidence_dating": dating,
        "evidence_dating_note": dating_note,
        "unavailable_reason": unavailable_reason,
        # D-176 clause 7 (M18-W2 review M2): which of the three reasons, so a client composing the
        # sentence in another language says the right one: `no_evidence`, `over_budget`, `unreadable`.
        "unavailable_reason_code": unavailable_reason_code,
    }


def _utc_today() -> dt.date:
    """The wall clock, in UTC, behind a seam a test can replace.

    The engine's four existing date call sites all take an injectable `today`; this one did not,
    which is why the freshness arithmetic had no way to be tested for its `False` case.
    """
    return dt.datetime.now(tz=dt.UTC).date()


def _answer_for(
    conn: sqlite3.Connection, task: str, budget: str, today: dt.date | None = None
) -> dict[str, Any]:
    """One surface's answer. A surface that cannot answer is DISCLOSED, never dropped.

    Dropping it would tell the caller there is only one coding answer, which is precisely the
    thing Ruling A forbids -- and it would do so most often when the data is thinnest.
    """
    spec = CATEGORIES[task]
    try:
        # UTC, matching every existing call site (`coverage.main`). Local time made the API and
        # the CLI disagree about one database at one instant near the 90-day boundary — measured:
        # local 2026-08-17 while UTC was still 2026-08-16. Two artifacts of one run disagreeing
        # is Trap 1, which this milestone exists to close, not to add to.
        health = _source_health_json(conn, spec, today=today or _utc_today())
    except sqlite3.DatabaseError:
        health = {
            "benchmark": spec.primary_benchmark,
            "sources": [],
            "stale": True,
            "notice": "This surface's evidence could not be read; freshness is unknown.",
            "reason": "unreadable",
        }
    try:
        rec = recommend(conn, budget=budget, task=task)
    except UnbuiltEvidenceError:
        # Defence in depth behind the startup probe, which normally stops the process from booting
        # on an unbuilt artifact. This catches the case where the file is replaced UNDER a running
        # process — the mounted-artifact deploy shape (D-116) makes that a real sequence, not a
        # hypothetical. Re-raised as the same 503 class M6 already uses for an unreadable database,
        # because both are "the server cannot answer", not "the answer is empty".
        raise
    except sqlite3.DatabaseError:
        return _answer_json(
            spec, [], None, "This surface's evidence could not be read.", health, "unreadable"
        )

    # Computed HERE, and `recommend()` computes it again at `recommend.py:298`. An earlier version
    # of this comment claimed it was "computed ONCE and reused" and that asking twice "is how the
    # two drift" -- both false, and an independent review caught it. They cannot drift: it is the
    # same function against the same connection inside one request, so the two results are the
    # same rows by construction. The real cost is a duplicate query per answer, twice per coding
    # request. Ledgered rather than threaded through `recommend()`, because that is a signature
    # change on the scoring path and this is a comment that was wrong, not a defect that was.
    try:
        ranked = category_ranking(conn, spec)
    except sqlite3.DatabaseError:
        ranked = []
    ranking = _ranking_json(ranked, spec)

    if rec is None:
        # WHY the answer is empty decides whether it is honest, and there are two different
        # reasons. M7-W1's security and code-review seats both found this line attaching the
        # BUDGET explanation unconditionally, including on a surface whose evidence source is
        # absent entirely — where nothing was excluded by budget and the sentence is simply false.
        #
        # One payload then carried two contradictory accounts of itself: `source_health` correctly
        # said "no evidence source is present", and this field said "nothing fits your budget".
        # D-121 permits a degraded build ONLY because the surface discloses a missing source, so a
        # false cause served beside the true one invalidates the ADR rather than inconveniencing
        # it. An evidence engine with no evidence fails CLOSED on the question (V3C-33/45): it says
        # it cannot answer, rather than implying it looked and found nothing.
        # **The predicate asks whether evidence reached the RANKING, not whether rows landed in a
        # table**, and the difference is a finding rather than a refinement. The first version
        # tested `health["sources"]`, which is non-empty as soon as a single row exists under this
        # benchmark — including a row whose model name never reconciled to the registry and so
        # never entered `category_ranking`. The security seat reached that state deliberately: one
        # unreconciled arena row put the surface back on the budget sentence with nothing ranked.
        # `minimum_rows` counts rows STORED, not rows usable, and the build's reconciliation floor
        # is global rather than per-benchmark, so nothing upstream rules the state out.
        if not ranked:
            return _answer_json(
                spec,
                ranking,
                None,
                f"This surface has no evidence to rank: nothing on {spec.primary_benchmark} "
                "reached the ranking in the served database, so no budget was applied. "
                "This is a gap in the evidence, not a result.",
                health,
                "no_evidence",
            )
        return _answer_json(
            spec,
            ranking,
            None,
            "No model on this surface's benchmark fits the requested budget, so this answer "
            "ranks nothing. It is shown rather than hidden.",
            health,
            "over_budget",
        )
    return _answer_json(spec, ranking, rec, None, health)


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness + build identity (L.7).

    A green probe proves the process is *up*, never *which code* it is; the
    `build` stamp closes that gap (one `curl /health | jq .build` vs three
    exec-and-grep checks). Additive fields only; `status` is unchanged.

    `evidence` is the M11-W3 addition, and it exists because of a measurement: the startup probe
    refuses to BOOT on an unservable artifact, but the artifact can stop being servable afterwards
    — which is not hypothetical, since M9 shipped a refresh that replaces that exact file every
    twelve hours. In that state every `/v1` query answered 503 and this endpoint answered
    `{"status": "ok"}`. Stage 4.3 verifies a deploy by curling here, so the deploy check was
    measuring the process rather than the product: the W-023 shape, which is a thing that looks
    healthy to every existence check and answers nothing.

    **`status` is NOT changed, on purpose.** The line above promises additive fields and a fixed
    `status`, and re-defining what a liveness probe reports is a contract change that belongs to
    the owner rather than to the wave that noticed it (W-058). This adds the field a deploy check
    can read; whether the deploy check reads it is the owner's call.
    """
    path = _db_path()
    problem = "no database configured" if path is None else _database_unusable(path)
    body = {
        "status": "ok",
        "version": APP_VERSION,
        "build": APP_BUILD,
        "evidence": "servable" if problem is None else "unavailable",
    }
    # D-258 clause 5 (#642), additive: how many models the served artifact names from a score alone.
    if path is not None and problem is None and (count := _score_only_count(path)) is not None:
        body["score_only"] = str(count)
    # D-154, additive: with no button and no screen (D-151), this and the log are the only places a
    # failed night shows. `refresh_last` is the refresh's OWN record, not this process's memory.
    schedule = _NIGHTLY.get("schedule")
    body.update(schedule.report() if schedule is not None else {"refresh": "off"})
    return body


#: D-248: the privacy policy App Store Connect is given. Static, English, and held claim by claim by
#: `tests/unit/test_privacy_page.py`: change what the app sends or what the engine keeps, and this changes too.
PRIVACY_POLICY = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Model Ranking: Privacy Policy</title>
<style>
body { font: 16px/1.55 -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; max-width: 42rem;
       margin: 0 auto; padding: 1.5rem 1rem 3rem; color: #1d1d1f; background: #fff; }
h1 { font-size: 1.6rem; } h2 { font-size: 1.15rem; margin-top: 1.8rem; }
a { color: #0066cc; } code { font-size: 0.95em; }
@media (prefers-color-scheme: dark) { body { color: #f5f5f7; background: #000; } a { color: #2997ff; } }
</style>
</head>
<body>
<h1>Privacy Policy</h1>
<p>Model Ranking is a free iOS app that helps you choose an AI model for a task from published benchmark results.
It has no account, no ads, no tracking and no analytics. This page says what it does with data.
Last updated: 8 November 2026.</p>

<h2>Your question never leaves your device</h2>
<p>You type a question; the app reads it on your iPhone, with Apple Intelligence where your device has it and by
matching words where it does not. The words you type are never sent anywhere.</p>

<h2>What the app sends</h2>
<p>To show a list, the app asks the Model Ranking engine for public benchmark data: the list of task kinds it ranks,
the standings of every board, and for a question, two ids naming the kind of task (<code>task</code>, for example
<code>coding</code>) and a price range (<code>budget</code>, for example <code>low</code>). Nothing else is sent: no
account, no device identifier, no location, no contacts, and not your question.</p>

<h2>What the app keeps on your device</h2>
<ul>
<li>The language you chose for the app.</li>
<li>A copy of the public standings, so the app works between updates. Your device may clear it at any time.</li>
<li>The questions the app could not answer (at most 200, each cut to 200 characters), so you can see what it does
not cover yet. They are kept only on this device, encrypted while it is locked and left out of backups. You can
clear them in the app at any time.</li>
</ul>
<p>All of it is removed when you delete the app.</p>

<h2>What the engine keeps</h2>
<p>The engine keeps no log of who asked what. To stop one client from flooding it, it counts each network address's
requests per minute, in memory only; the count starts again every minute, and the address is dropped when the table
fills or the engine restarts. It writes no address to any log or file.</p>

<h2>Hosting</h2>
<p>The engine runs on Fly.io, which carries its network traffic and may keep its own operational records under
<a href="https://fly.io/legal/privacy-policy">Fly.io's privacy policy</a>.</p>

<h2>Children</h2>
<p>The app collects no personal data from anyone, children included.</p>

<h2>Changes and contact</h2>
<p>If this changes, this page changes first. Questions:
<a href="https://github.com/umutcanapaydin/Model_Ranking/issues">github.com/umutcanapaydin/Model_Ranking/issues</a>.</p>
</body>
</html>
"""


@app.get("/privacy", response_class=HTMLResponse)
def privacy() -> HTMLResponse:
    """D-248: the privacy policy, a fixed page; it reads no database and no request."""
    response = HTMLResponse(PRIVACY_POLICY)
    # The page runs no script and loads nothing but its own inline style.
    response.headers["Content-Security-Policy"] = "default-src 'none'; style-src 'unsafe-inline'; frame-ancestors 'none'"
    return response


def _led_families(conn: sqlite3.Connection) -> dict[str, LedFamily]:
    """D-259 (#649): each surface's family as served, led by a fresher board where its primary's evidence is old,
    against the artifact's own anchor (the newest `observed_at`, as `secondary_age_days` reads it): a rebuild of the
    same artifact leads the same way. No anchor (an empty artifact) leads nothing."""
    anchor = conn.execute("SELECT MAX(observed_at) FROM scores").fetchone()[0]
    try:
        today = dt.date.fromisoformat(str(anchor)[:10]) if anchor else None
    except ValueError:
        today = None
    if today is None:
        return {}
    dates = evidence_dates(conn)
    return {surface: led_family(family, dates, today) for surface, family in FAMILIES.items()}


def _family(led: dict[str, LedFamily], surface: str) -> LedFamily:
    """A surface's family as led (D-259), or as declared when the artifact could not date it."""
    return led.get(surface) or LedFamily(FAMILIES[surface], None)


def _listed(led: dict[str, LedFamily]) -> list[CategorySpec]:
    """D-267: the surfaces `/v1/categories` lists, in the engine's order. A surface whose family as served is the same
    set of boards as a surface listed before it is not listed: the phone draws a surface's list from its family, every
    board counting the same (D-188 clause 4), so it would show the same list under a second title. It is listed again
    the day its family differs (computer-use, when its own OSWorld-Verified board is fresh again, D-260).
    `/v1/recommendations` still answers it."""
    seen: set[frozenset[str]] = set()
    listed = []
    for spec in CATEGORIES.values():
        boards = frozenset(_family(led, spec.id).boards)
        if boards in seen:
            continue
        seen.add(boards)
        listed.append(spec)
    return listed


def _artifact_facts() -> tuple[dict[str, int | None], dict[str, float | None], dict[str, LedFamily]]:
    """Each surface's SECONDARY board age (D-138, REQ-UNC-002), its FLOOR (D-152, D-159) and its family as led
    (D-259), read from the served artifact over one connection. The floor is derived from the surface's own board
    by `app.workflows.floors` -- the number the Budget Pick is judged against, never a copy of it.

    The fields on `/v1/categories` that are not policy constants (the floor, and on an Elo surface
    the anchor that is the floor, D-162), and so the ones that may be absent. Discovery must keep answering while the artifact is missing or being republished: the
    app builds its navigation from this route, and a discovery call that can blank the product is a
    worse dependency than the fact it would add. An unreadable artifact therefore yields no ages,
    never an error.
    """
    path = _db_path()
    if path is None or not path.is_file():
        return {}, {}, {}
    try:
        conn = open_readonly(path)
    except sqlite3.Error as exc:
        # Logged, not raised and not silent: the route answers, and an operator can still find out
        # why every age read null (M13-W2 review NIT-3).
        _warn_once(path, "/v1/categories could not open the artifact for ages: %s", exc)
        return {}, {}, {}
    try:
        ages = {
            spec.id: secondary_age_days(conn, spec)
            for spec in CATEGORIES.values()
            if spec.secondary_benchmark
        }
        floors = {spec.id: derived_floor(conn, spec) for spec in CATEGORIES.values()}
        return ages, floors, _led_families(conn)
    except sqlite3.Error as exc:
        _warn_once(path, "/v1/categories could not read ages from the artifact: %s", exc)
        return {}, {}, {}
    finally:
        with contextlib.suppress(sqlite3.Error):
            conn.close()


#: `(artifact identity, message)` pairs already logged. **M13 Stage 4.0 MINOR-1:** the route is
#: unauthenticated, so one warning per REQUEST was a log volume a caller chose -- 101 requests
#: against a corrupt artifact wrote 101 lines. Once per artifact says the same thing once, and a
#: republished artifact that is still bad says it again, because its identity changed.
_WARNED: set[tuple[tuple[str | int, ...] | None, str]] = set()


def _warn_once(path: Path, message: str, exc: Exception) -> None:
    seen = (_artifact_key(path), message)
    if seen in _WARNED:
        return
    if len(_WARNED) > 8:
        _WARNED.clear()
    _WARNED.add(seen)
    _LOG.warning(message, type(exc).__name__)


@app.get(f"/{API_VERSION}/categories")
def categories() -> dict[str, Any]:
    """The rankable surfaces, so a client discovers them instead of hardcoding them.

    **D-138 (M13-W2) adds three fields, and the recommendations answer's field sets do not move.**
    The engine has
    always decided two things it never published: the margin inside which it calls two models
    indistinguishable (`close_call`, native scale), and how old the second board is that decides
    whether a pick counts as measured twice. A client that wanted to stop printing `#2 of 50` for a
    model the engine calls tied with the first had to invent the margin, and inventing it on the
    phone is the thing `Models.swift` promises never to do. D-134's reasoning applies unchanged: the
    frozen thing is the answer payload a consumer already parses, and its field sets do not move.
    One VALUE does: `evidence_dating_note` now names its benchmark (REQ-UNC-003).
    """
    ages, floors, led = _artifact_facts()
    return {
        "categories": [
            {
                "id": spec.id,
                "title": spec.title,
                "primary_benchmark": spec.primary_benchmark,
                "metric": spec.metric,
                "ranking_effort": spec.ranking_effort,
                # REQ-UNC-001. On the surface's own scale, like every threshold in `categories.py`:
                # 5.0 on `expert` is points, 8.0 on `assistant` is Elo. Never comparable across
                # surfaces, which is D-105 and why it is not normalised here.
                "close_call_margin": spec.close_call,
                # D-143 / REQ-SCR-003, as D-162 amends them (#15, owner ruling 2026-09-23). The
                # reference an Elo score is converted against to read out of 100 IS the surface's
                # floor below, so 50 means "at the bar this product recommends from" -- the app's
                # own sentence. It moves with the board, as the floor does (D-159). `null` on a
                # scale already out of 100 (identity), on ECI (rank-only, D-143), and wherever
                # there is no floor to anchor at (no artifact, or an empty board): the app then
                # keeps the engine's own scale (D-146 clause 1).
                "score_anchor": floors.get(spec.id) if spec.metric == "elo" else None,
                # D-152 (W-112). The floor this surface recommends from, on its own scale -- the
                # number behind "we would not recommend below this", which the detail screen shows.
                # On an Elo surface `score_anchor` above is this same number (D-162).
                # D-159 (M17-W1): derived from the served board, `null` without an artifact.
                "min_quality": floors.get(spec.id),
                # D-153 (W-119). What this surface's price leaves out, as a code the client words in
                # its own language; absent where the price is the whole story.
                "price_excludes": spec.price_excludes,
                # D-218 clause 1 (#378): False on a surface ranked on quality only. Its answers carry
                # no price (null, never zero), one pick (the best quality), and no budget filter.
                "priced": spec.priced,
                # M17-W5 (D-168): the phone's first board when a question selects this surface, by id;
                # the benchmark's name cannot say which, since two boards publish SWE-bench Verified (#53).
                # D-259 (#649): the family's leading board, so a fresher board of the family in place of a
                # primary whose evidence is more than 90 days old. The engine's own answer still ranks on
                # `primary_benchmark`, whose thresholds are calibrated on that benchmark's scale.
                "primary_board": _family(led, spec.id).boards[0],
                # M20-W1 (D-188 clause 1, #209): the surface's family, every board that measures its
                # task, the leading board first (D-259), without its boards older than 90 days when it
                # holds a fresher one (D-260). The phone combines it and reads each board's
                # date from `/v1/boards`, so no date is copied here.
                "boards": list(_family(led, spec.id).boards),
                # D-259 (#649): the primary board a fresher one leads in place of, left out of `boards`
                # (D-260); `null` while the primary leads, or with no artifact to date it.
                "stale_primary": _family(led, spec.id).stale_primary,
                # D-260 (#649): the family's boards older than 90 days, left out of `boards` because the
                # family holds a fresher one; still published on `/v1/boards`. Empty when nothing is.
                "stale_boards": list(_family(led, spec.id).stale_boards),
                # The M20 repo review's M1 (D-188 clause 6): the board a refinement takes the place of,
                # the family's board of Arena's text vote; `null` where no refinement refines the surface.
                "refined_board": REFINED_BOARD.get(spec.id),
                # REQ-UNC-002. The age is the engine's own (`recommend.secondary_age_days`) against
                # the artifact's anchor; `null` when the board is undated or unreadable.
                "secondary_benchmark": spec.secondary_benchmark,
                "secondary_age_days": ages.get(spec.id),
            }
            for spec in _listed(led)  # D-267: never the same list under two titles
        ],
        "coding_intent_surfaces": list(CODING_INTENT),
        "surfaces_are_ranked": False,
    }


@app.get(f"/{API_VERSION}/budgets")
def budgets() -> dict[str, Any]:
    """The budget caps, so a consumer can tell which ranked rows fit. REQ-API-011, W-044, D-134.

    **The defect this closes, measured before it was written.** `/v1/recommendations` answers a
    `budget=low` query with `eligible_count: 25` and a `ranking` array of **58** rows whose most
    expensive model is $36.09/1M. The array is unfiltered by design — D-125 publishes every ranked
    model — but the cap those 25 were counted against ($2.00/1M blended) appeared nowhere in the
    API. This app handles it on screen; **any other consumer received 58 rows under a low-budget
    query with nothing saying they were unfiltered, and no way to compute it either.**

    Published here rather than added to the answer, on the owner's ruling. D-115 froze the `/v1`
    PAYLOAD and D-124 granted one revision window that D-125 spent; a sibling resource changes no
    existing response, so it costs no window. The alternative — a third revision — was on the table
    and was not taken.

    `blend` ships with the caps because a cap in blended dollars is not actionable without the
    formula that produces the number it is compared against. Every ranking row already carries
    `blended_per_m`, so a consumer needs the cap to filter; it needs the weights to REPRODUCE the
    filter, and a threshold nobody can reproduce is a number to trust rather than check.
    """
    return {
        "api_version": API_VERSION,
        "blend": {
            "note": BLEND_NOTE,
            "input_weight": BLEND_INPUT_WEIGHT,
            "output_weight": BLEND_OUTPUT_WEIGHT,
        },
        "budgets": [
            # `null` is the honest encoding of `unlimited`: it is the ABSENCE of a cap, not a very
            # large one. A sentinel would invite a consumer to compare against it.
            {"id": name, "blended_cap_per_m": cap}
            for name, cap in BUDGETS.items()
        ],
    }


#: #55 (D-173 clause 5): `/v1/boards`' payload, built once per artifact. Keyed on the artifact's
#: identity (`_artifact_key`), as `_database_unusable`'s memo is, because the refresh publishes by
#: replacing the file. Only a payload that was served is kept; a refusal is decided again each time.
_BOARDS_MEMO: dict[tuple[str | int, ...], dict[str, Any]] = {}


@app.get(f"/{API_VERSION}/boards")
def boards() -> Any:
    """Every board's standings as positions, for the phone to keep and combine on the device (D-167;
    the combination arrives with #61).

    It takes no parameters: the phone fetches it whatever the question is, so the request can say
    nothing about the question (D-160 clause 1). FastAPI ignores a query string here, and the test
    suite pins that it gets the same bytes back.
    """
    path = _db_path()
    if path is None or not path.is_file():
        return _error(503, "evidence_unavailable", "The evidence database is not available.")
    # The identity is read BEFORE the open and again after the build, and the payload is kept only
    # when the two agree: a publish landing in between filed the old payload under the new
    # artifact's key (W4 review M1). `.get`, because another worker may clear the memo meanwhile.
    key = _artifact_key(path)
    cached = _BOARDS_MEMO.get(key) if key is not None else None
    if cached is not None:
        return cached
    try:
        conn = open_readonly(path)
    except sqlite3.Error:
        return _error(503, "evidence_unavailable", "The evidence database is not available.")
    try:
        require_price_medians(conn)
        payload = {"api_version": API_VERSION, **board_standings(conn)}
        if key is not None and _artifact_key(path) == key:
            if len(_BOARDS_MEMO) > 2:
                _BOARDS_MEMO.clear()
            _BOARDS_MEMO[key] = payload
        return payload
    except (UnbuiltEvidenceError, sqlite3.Error, ValueError) as exc:
        # A ValueError is a payload the boot check refuses (`_standings_problem`); it reaches a
        # request only when the nightly refresh publishes such an artifact under a running process.
        # Logged for the operator, and closed with the one error shape for the reader.
        if isinstance(exc, ValueError):
            # The reason itself, for the operator (second review M7); a metric name carries `%`.
            reason = str(exc).replace("%", "%%")
            _warn_once(path, f"/v1/boards cannot publish the artifact ({reason}): %s", exc)
        return _error(503, "evidence_unavailable", "The evidence database is not available.")
    finally:
        conn.close()


@app.get(f"/{API_VERSION}/recommendations")
def recommendations(
    task: str = Query(default="coding"),
    budget: str = Query(default="unlimited"),
) -> Any:
    """Ruling A's endpoint: `task=coding` answers on BOTH coding surfaces, neither leading.

    A caller that names one surface explicitly has already chosen, and gets that one alone --
    Ruling A binds the coding INTENT, not every possible request.
    """
    if task not in CATEGORIES:
        return _error(
            400,
            "unknown_task",
            # The surfaces are listed at `/v1/categories`, not here: with #378's five the list alone
            # outgrew the bound on an error body that reflects the caller's text (REQ-API-005).
            f"unknown task {_echo(task)!r}; the surfaces are listed at /{API_VERSION}/categories",
        )
    if budget not in BUDGETS:
        return _error(
            400,
            "unknown_budget",
            f"unknown budget {_echo(budget)!r}; expected one of {sorted(BUDGETS)}",
        )

    path = _db_path()
    if path is None or not path.is_file():
        # Fail closed, and say nothing about where the file was looked for: a path in an error
        # body is a free map of the host for anyone probing the surface.
        return _error(503, "evidence_unavailable", "The evidence database is not available.")

    surfaces = CODING_INTENT if task == "coding" else (task,)
    try:
        # Direct read-only handle: nothing is copied, because nothing writes.
        conn = open_readonly(path)
    except sqlite3.Error:
        return _error(503, "evidence_unavailable", "The evidence database is not available.")
    try:
        answers = [_answer_for(conn, surface, budget) for surface in surfaces]
    except UnbuiltEvidenceError:
        # REQ-API-008. NOT a 200 with empty picks: an unbuilt artifact means the server cannot
        # answer, which is the `evidence_unavailable` class M6 already defined, not an answer whose
        # result happens to be empty. The remedy stays OUT of the body — the operator finds it in
        # the startup log and in the CLI, and a public error body is not the place to publish what
        # command fixes this host.
        return _error(503, "evidence_unavailable", "The evidence database is not available.")
    finally:
        conn.close()

    return {
        "api_version": API_VERSION,
        "query": {"task": task, "budget": budget},
        "surfaces_are_ranked": False,
        "ordering_note": ORDERING_NOTE,
        "answers": answers,
    }
