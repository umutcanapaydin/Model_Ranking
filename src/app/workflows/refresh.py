"""One refresh cycle: build a candidate, compare what it would SERVE, publish or discard.

REQ-REF-001/-002. The product's claim is that it says what is true about AI tools right now, and
until this module its evidence was as fresh as the last time a human remembered to type a command.

**What this module deliberately does NOT do: build.** It calls `app.workflows.build`'s own entry
point with a temporary target and lets that code own every safety property it already has — the
unique workspace, the read-back before publish, the cleanup under `except BaseException`, the
refusal to leave a partial artifact. Reimplementing any of that here would create a second
definition of "safe to serve", and this project has spent several milestones on what happens when
one set acquires two definitions (`docs/plans/m9-plan.md` §3).

So the only new judgement here is the one the build cannot make: **is this candidate worth
publishing at all?** W1 answers the narrow half of that — did anything a user would notice change.
The half that decides whether the candidate is WORSE is W2, and it is deliberately absent rather
than half-written.
"""

from __future__ import annotations

import argparse
import contextlib
import dataclasses
import datetime as dt
import fcntl
import hashlib
import json
import math
import os
import re
import shutil
import signal
import sqlite3
import stat
import statistics
import subprocess
import sys
import tempfile
import threading
import time
from collections import Counter
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, fields
from pathlib import Path
from typing import NamedTuple, TypeVar

import yaml

from app.clients import epoch_bundle
from app.clients.protocols import cycle_budget, cycle_ends
from app.workflows import access
from app.workflows import boards as declared_boards
from app.workflows.board_tables import REMOVED_SOURCES
from app.workflows.build import CARRY_TABLES
from app.workflows.build import main as build_main
from app.workflows.categories import CATEGORIES
from app.workflows.floors import board_rows, derived_floor
from app.workflows.rank import build_price_medians, ranked_with_ids
from app.workflows.recommend import BUDGETS, eligible_for, round_optional_score, round_score
from app.workflows.registry import MODEL_RULES, recent
from app.workflows.schema import open_readonly
from app.workflows.serving_bounds import bounds_from_env, egress_problems
from app.workflows.status_record import read_status
from app.workflows.yaml_guard import safe_load_bounded

# NOTHING IS IMPORTED FROM `app.adapter`, and that is REQ-REF-007 rather than tidiness. D-116 keeps
# ingestion off the serving host; a refresh that imports the adapter to borrow a helper has reached
# into the serving process, and the boundary would then exist only in prose.
#
# What this comment USED TO SAY was that opening read-only here with the stdlib URI form directly
# is "two lines of `sqlite3` and not a second definition of any project behaviour". It was a second
# definition, and it was the broken one: `f"file:{path}?mode=ro"` returns a WRITABLE connection for
# four different path shapes, measured at M10 Stage 4.0. `adapter.main.open_readonly` had carried
# the correct construction and a docstring describing this exact defect since M6.
#
# The boundary and the single definition are not in tension — `open_readonly` now lives in
# `app.workflows.schema`, which is a workflows module. The rule that was actually needed is
# narrower than the one the old comment enforced: do not import the ADAPTER, rather than do not
# share code at all. "Avoiding a dependency" is not a reason to keep a private copy of a
# security-relevant construction.

#: Published, because something a user would notice changed.
EXIT_PUBLISHED = 0
#: Nothing a user would notice changed, so nothing was published. **A RESULT, not an error** —
#: the same shape as the recommendation CLI's exit 1 meaning "no model fits this budget". A
#: scheduler that treats this as a failure will page somebody every twelve hours for working
#: correctly, which is how an alert channel gets muted.
EXIT_UNCHANGED = 1
#: The candidate could not be built, or could not be published. The live artifact is untouched.
EXIT_FAILED = 2
#: Another cycle holds the lock. Nothing was attempted and nothing is wrong — a scheduler firing
#: while the previous run is still going is ordinary, and it must not read as a failure or it will
#: page somebody for working correctly.
EXIT_BUSY = 4
#: The candidate built fine and is WORSE than what is being served, so it was refused (D-128).
#: A first-class outcome and not an error: nothing is broken, and the right response is to look at
#: the upstream rather than at this process.
EXIT_REFUSED = 3

#: W-126 (M18-W6, #90). Every fetch of a cycle ends within this, together; a source not yet fetched
#: then fails and carries its last good data (D-156), instead of a slow night running into the
#: engine's kill and losing every source's night.
FETCH_BUDGET_SECONDS = 20 * 60.0
#: The cycle then ends here, whatever it is doing, before the engine's kill
#: (`nightly.TIMEOUT_SECONDS`, 30 minutes). The kernel ends it: SIGALRM with its default action,
#: so no Python code runs, a call that holds the interpreter cannot delay it, and no shutdown can
#: race it (the W6 review's M1: a timer thread fired 4.8 s late behind one regex, and once aborted
#: Python). The engine reads the signal as "timed out". The live artifact is untouched, since a
#: publish is one rename; the lock goes with the process; the reader it may have started ends on its
#: own watchdog (D-165).
CYCLE_LIMIT_SECONDS = 27 * 60.0
#: #426 (D-223 clause 1): the build runs in a child of the cycle, in its process group, and the cycle kills it
#: here with its own clock, two minutes before its own limit, so a killed night still writes why. On
#: 2026-10-23 a night outlived the 27-minute alarm and the engine's kill left no record of where it was.
BUILD_LIMIT_SECONDS = CYCLE_LIMIT_SECONDS - 2 * 60.0
#: What `build_in_child` returns for a build it killed; the build's own codes are 0-3.
EXIT_BUILD_KILLED = 124
#: How often the cycle checks that the engine that started it is still there. The engine starts it
#: in a session of its own, so its kill takes the cycle's whole group (W-130), and launchd's cleanup
#: of a dead engine's group no longer reaches it. A cycle whose engine is gone ends itself, the same
#: way as at its limit (the W6 review's M1).
PARENT_POLL_SECONDS = 5.0
#: The engine names itself here, so a cycle whose engine died before the cycle got going still
#: knows it (its parent is already launchd by then). A cycle run by hand watches the shell instead.
ENGINE_PID = "MODEL_RANKING_ENGINE_PID"


class _Limits:
    """The cycle's wall-clock limit and its watch on its parent, for the length of one `main`."""

    def __init__(self, seconds: float, poll: float) -> None:
        self._previous = signal.signal(signal.SIGALRM, signal.SIG_DFL)
        signal.setitimer(signal.ITIMER_REAL, seconds)
        _CycleClock.ends = time.monotonic() + seconds
        named = os.environ.get(ENGINE_PID, "")
        self._parent = os.getppid()
        if named.isdigit() and self._parent == 1 and int(named) != 1:
            # Already orphaned: the engine that named itself died before this cycle got going. In any
            # other case the cycle watches its real parent, so a variable copied into a shell does
            # not end a cycle run by hand (the W6 Tester's R2).
            self._parent = int(named)
        self._done = threading.Event()
        threading.Thread(target=self._watch, args=(poll,), name="parent-watch", daemon=True).start()

    def _watch(self, poll: float) -> None:
        while not self._done.wait(poll):
            if os.getppid() != self._parent:  # the engine is gone; this cycle was its child
                os.kill(os.getpid(), signal.SIGALRM)

    def close(self) -> None:
        self._done.set()
        signal.setitimer(signal.ITIMER_REAL, 0)
        _CycleClock.ends = None
        if self._previous is not None:
            signal.signal(signal.SIGALRM, self._previous)


@dataclass(frozen=True)
class RefreshOutcome:
    """What one cycle did, in the terms it decided on."""

    published: bool
    reason: str
    live_fingerprint: str | None
    candidate_fingerprint: str
    surfaces: int
    #: D-156, as the BUILD reported them (never re-derived here: review MINOR-1). Sources that arrived
    #: fresh; sources serving carried rows and sources whose data aged out, each with the stamp its
    #: age is measured from, so `/health` can state the age on any later night.
    arrived: tuple[str, ...] = ()
    carried: dict[str, str | None] = dataclasses.field(default_factory=dict)
    expired: dict[str, str | None] = dataclasses.field(default_factory=dict)
    #: M16-W4: declared boards missing or reshaped in a bundle that arrived, as the build found them.
    drift: tuple[str, ...] = ()
    #: D-157 clause 4, from the build: models derived from the data, and the top unmatched names.
    derived: tuple[str, ...] = ()
    unmatched: tuple[str, ...] = ()
    #: #39 (D-173 clause 2): models whose served name changed while their id did not, `old -> new`;
    #: then board rows re-spelled while their model did not (#100, D-179), `old -> new on <board>`.
    #: Information, never a reason to refuse.
    renamed: tuple[str, ...] = ()
    #: D-253 (#613): the names a submission board's growth guards set aside without a ruling, `<name> on <board>`,
    #: each excusing at most one row; a refused night lists them too (the #613 security review's M1). Information.
    admitted: tuple[str, ...] = ()
    #: #230: the board that changed most against the live artifact, as `largest_board_change` reads it.
    largest_board_change: dict[str, object] | None = None
    #: #426: each source's seconds in the build, `None` for one it started and never finished.
    source_seconds: dict[str, float | None] = dataclasses.field(default_factory=dict)

    def as_json(self) -> str:
        return json.dumps(
            {
                "published": self.published,
                "reason": self.reason,
                "live_fingerprint": self.live_fingerprint,
                "candidate_fingerprint": self.candidate_fingerprint,
                "surfaces_answering": self.surfaces,
                # #230: the service log keeps only this line, and the record is rewritten each night,
                # so what a release's simulated first nights predict is read from here.
                "renamed_count": len(self.renamed),
                "admitted_count": len(self.admitted),
                "largest_board_change": self.largest_board_change,
            }
        )


#: D-128. A surface losing MORE than this fraction of its ranked models is damage, not churn.
#:
#: Not zero, and the reason matters more than the number: boards drop models constantly, so
#: "refuse on any loss" would refuse nearly every real refresh and freeze the product at whatever
#: artifact happened to be current — while every gate reported healthy and every cycle exited
#: cleanly. **That failure looks exactly like success**, which is why it is the one to fear. A
#: refusal is recoverable by waiting; a freeze is only recoverable by someone noticing.
#:
#: A quarter is a judgement recorded as one. The smallest surface ships 13 models, so it trips at
#: three — above routine churn, below anything a real outage could hide behind.
MAX_SURFACE_LOSS = 0.25


#: D-132. How much of a surface's roster may be NEW, and how far its median price may move, before
#: a human has to look. Both are a quarter, deliberately the same figure as D-128's shrinkage
#: limit: the rule a reader can hold in their head is that **a surface may not change by more than
#: a quarter in either direction without somebody looking.**
#:
#: ORDINARY MOVEMENT, MEASURED — the sentence D-128 lacked and had to be corrected for. Between two
#: consecutive builds against live sources on 2026-08-22: **0% new names on all nine surfaces, and
#: 0.0% median price movement on all nine.** Rosters are stable; individual prices move without
#: shifting a median. So a quarter is not a tight threshold being defended, it is a wide one that
#: ordinary movement does not come close to — which is the right shape, because the failure to fear
#: is the product freezing while every check reports healthy.
MAX_SURFACE_GAIN = 0.25
MAX_MEDIAN_PRICE_MOVE = 0.25

#: D-253 (#613): the own boards that grow by submission files their publisher merges in batches, source -> why.
#: A named entry with its reason (AGENTS.md 3.5); `submission_surfaces` fails closed on one no surface ranks on.
#: Their arrivals are computed (`arrivals`) and set aside as D-251's listed additions are.
SUBMISSION_BOARDS: dict[str, str] = {
    "terminalbench_4_1": (
        "Terminal-Bench's leaderboard is the submission files in its publisher's repository "
        "(harbor-framework/terminal-bench, leaderboard/submissions), merged in batches: 21 rows on 2026-09-29, "
        "32 on 2026-11-11, 46 on 2026-11-15, with every served row kept (#605, #613); its 4.1.0 files since "
        "D-263 (#654), 38 on 2026-12-18"
    ),
}

#: D-253 clause 2: the share of a submission board's candidate rows that may be new for its arrivals to be computed. The worst gap
#: measured against a served artifact was 11 of 32 rows (34%, 2026-11-11); a board that more than doubles
#: between two publishes is judged as before, and published by hand.
MAX_SUBMISSION_GAIN = 0.5

#: How the board guards name a surface's own board (D-159) and a declared board (D-164), in their
#: reasons and in the night's record of re-spellings (#100).
OWN_BOARD = "{name}'s board"
DECLARED_BOARD = "board {name}"


class LinkedRow(NamedTuple):
    """A board row the reconcile linked to a model, as the board guards compare it (#100, D-179).

    Not its raw name: an upstream that re-spells a model keeps the row, as D-173 clause 2 keeps a
    re-spelled model on a surface's roster. Nor its harness or effort, which a relabel changes on
    rows the board already had (a provenance update, published). `copy` numbers one model's rows, so
    a second row of a model already on the board is a row of its own: the floor counts every row
    (D-159), and a board flooded with spellings of models it had must still read as new rows.
    """

    model: str
    copy: int


@dataclass(frozen=True)
class UnlinkedRow:
    """A board row the reconcile linked to no model, as the board guards compare it (#415, D-220).

    By its spelling key, not its raw name: LMArena re-spelled every model on 2026-10-13
    (`claude-3-5-sonnet-20240620` -> `Claude 3.5 Sonnet (20240620)`), and a raw name read each such row
    as lost and new. `copy` numbers the rows of one key, as `LinkedRow.copy` numbers a model's. A
    dataclass, not a NamedTuple: as tuples, the unlinked key `zorblax0` and the model `zorblax0` were
    one row, and a row that lost its link read as kept.
    """

    key: str
    copy: int


#: A board row as the guards compare it: linked, or, where the reconcile linked no model, by its
#: spelling key (D-220 clause 1).
BoardRow = UnlinkedRow | LinkedRow

#: model id -> the raw names its rows on one board arrived under: what a re-spelling changes.
Spellings = dict[str, frozenset[str]]

_Item = TypeVar("_Item")


def board_identities(rows: Iterable[tuple[str, str | None]]) -> tuple[frozenset[BoardRow], Spellings]:
    """A board's rows, (raw name, model id), as the guards compare them, and each linked model's
    spellings for the night's record (#100)."""
    unlinked: Counter[str] = Counter()
    spellings: dict[str, list[str]] = {}
    for raw_name, model_id in rows:
        if model_id is None:
            unlinked[spelling_key(raw_name)] += 1
        else:
            spellings.setdefault(model_id, []).append(raw_name)
    linked = {LinkedRow(model, copy) for model, names in spellings.items() for copy in range(len(names))}
    keyed = {UnlinkedRow(key, copy) for key, count in unlinked.items() for copy in range(count)}
    return frozenset(keyed | linked), {model: frozenset(names) for model, names in spellings.items()}


def spelling_key(raw_name: str) -> str:
    """A name's letters, digits and `+`, in lower case (D-220 clause 1). The `+` stays: `Command R+` and
    `Command R` are two models."""
    return re.sub(r"[^a-z0-9+]", "", raw_name.lower())


#: D-220 clause 3: the cuts the owner accepted, board by board, each named row by row; D-221: each with an
#: expiry and an ADR the decision log holds.
ACCEPTED_CUTS_PATH = Path(__file__).resolve().parents[3] / "data" / "accepted-cuts.yaml"
DECISIONS_PATH = Path(__file__).resolve().parents[3] / "docs" / "decisions.md"
_CUT_KEYS = {"board", "decision", "reason", "until", "rows"}


class AcceptedCutError(ValueError):
    """`data/accepted-cuts.yaml` is not its schema: the refresh fails, it never excuses everything."""


def parse_accepted_cuts(
    raw: str, *, today: dt.date | None = None, decisions: str | None = None
) -> dict[str, frozenset[str]]:
    """Each declared board's accepted cut: the raw names it may lose. Anything else in the file raises,
    a cut past its `until:` date included (D-221 clause 3), and one whose ADR the log does not hold."""
    doc = _accepted_doc(raw)
    known = {board.source for board in declared_boards.uncovered()}
    cuts: dict[str, frozenset[str]] = {}
    for entry in doc["cuts"]:
        if decisions is None:
            decisions = _decision_log()
        board, rows = _checked_cut(entry, known, today or dt.datetime.now(tz=dt.UTC).date(), decisions)
        if board in cuts:
            raise AcceptedCutError(f"accepted cuts: {board!r} is named twice")
        cuts[board] = rows
    return cuts


def _accepted_doc(raw: str) -> dict[str, list[object]]:
    """The file: `cuts`, a list, and beside it, optionally, `respellings` (D-228 clause 1) and `additions`
    (D-251 clause 1), each a list."""
    try:
        doc = safe_load_bounded(raw, what="the accepted cuts (data/accepted-cuts.yaml)", unique_keys=True)
    except yaml.YAMLError as exc:
        raise AcceptedCutError(f"accepted cuts: unparseable YAML: {exc}") from exc
    if (not isinstance(doc, dict) or "cuts" not in doc or not set(doc) <= {"cuts", "respellings", "additions"}
            or not all(isinstance(entries, list) for entries in doc.values())):
        raise AcceptedCutError("accepted cuts: the file is `cuts`, a list, and optionally `respellings` and "
                               "`additions`, each a list")
    return doc


def _checked_cut(entry: object, known: set[str], today: dt.date, decisions: str) -> tuple[str, frozenset[str]]:
    """One cut, its every field checked; the board and the names it may lose."""
    if not isinstance(entry, dict) or set(entry) != _CUT_KEYS:
        raise AcceptedCutError(f"accepted cuts: each cut has exactly {sorted(_CUT_KEYS)}")
    board, decision, reason, until, rows = (entry[key] for key in ("board", "decision", "reason", "until", "rows"))
    if not isinstance(board, str) or board not in known:  # #479: a list or a mapping is no board
        raise AcceptedCutError(f"accepted cuts: {board!r} is not a declared board")
    _check_terms(board, decision, reason, until, today, decisions)
    # The #418 security review's M3: a name with no letter or digit has an empty spelling key, and would
    # excuse a lost unlinked row of any such name.
    if not isinstance(rows, list) or not rows or not all(isinstance(r, str) and spelling_key(r) for r in rows):
        raise AcceptedCutError(f"accepted cuts: {board}'s rows are not a list of names, each with a letter or digit")
    return board, frozenset(rows)


def _check_terms(board: str, decision: object, reason: object, until: object, today: dt.date, decisions: str) -> None:
    """What a cut and a re-spelling both owe: an ADR the log holds that names the board, a reason, and an
    `until:` no more than MAX_CUT_DAYS out (D-221, D-223)."""
    if not isinstance(decision, str) or not re.fullmatch(r"D-\d{3,}", decision):
        raise AcceptedCutError(f"accepted cuts: {board}'s decision is not an ADR id")
    _check_cut_adr(board, decision, decisions)
    if not isinstance(reason, str) or not reason.strip():
        raise AcceptedCutError(f"accepted cuts: {board} gives no reason")
    expiry = _cut_expiry(until)
    if expiry is None or not today <= expiry <= today + dt.timedelta(days=MAX_CUT_DAYS):
        raise AcceptedCutError(f"accepted cuts: {board}'s cut has no `until:` date, or it is past, or more than "
                               f"{MAX_CUT_DAYS} days out ({until}; D-223 clause 2)")


#: D-228: a re-spelling the owner accepted names its board and each old -> new pair, under a cut's terms.
_RESPELLING_KEYS = {"board", "decision", "reason", "until", "pairs"}


def parse_accepted_respellings(
    raw: str, *, today: dt.date | None = None, decisions: str | None = None
) -> dict[str, dict[str, str]]:
    """Each board's accepted re-spelling: old raw name -> new raw name (D-228). A surface names its own board,
    a declared board its source. Anything that is not the schema raises, as a cut does."""
    doc = _accepted_doc(raw)
    known = set(CATEGORIES) | {board.source for board in declared_boards.uncovered()}
    accepted: dict[str, dict[str, str]] = {}
    for entry in doc.get("respellings", []):
        if decisions is None:
            decisions = _decision_log()
        board, pairs = _checked_respelling(entry, known, today or dt.datetime.now(tz=dt.UTC).date(), decisions)
        if board in accepted:
            raise AcceptedCutError(f"accepted cuts: {board!r}'s re-spelling is named twice")
        accepted[board] = pairs
    return accepted


def _checked_respelling(entry: object, known: set[str], today: dt.date, decisions: str) -> tuple[str, dict[str, str]]:
    """One re-spelling, its every field checked: names with a letter or digit, no name kept, no two old names
    onto one new one, no name both old and new (D-228 clause 1)."""
    if not isinstance(entry, dict) or set(entry) != _RESPELLING_KEYS:
        raise AcceptedCutError(f"accepted cuts: each re-spelling has exactly {sorted(_RESPELLING_KEYS)}")
    board, decision, reason, until, pairs = (entry[key] for key in ("board", "decision", "reason", "until", "pairs"))
    if not isinstance(board, str) or board not in known:  # #479: a list or a mapping is no board
        raise AcceptedCutError(f"accepted cuts: {board!r} is neither a surface nor a declared board")
    _check_terms(board, decision, reason, until, today, decisions)
    if (not isinstance(pairs, dict) or not pairs
            or not all(isinstance(old, str) and isinstance(new, str) and spelling_key(old) and spelling_key(new)
                       and old != new for old, new in pairs.items())):
        raise AcceptedCutError(f"accepted cuts: {board}'s pairs are not a map of old names to new ones, each "
                               "with a letter or digit")
    if len(set(pairs.values())) != len(pairs) or set(pairs) & set(pairs.values()):
        raise AcceptedCutError(f"accepted cuts: {board}'s pairs map two names onto one, or chain one onto another")
    return board, dict(pairs)


def load_accepted_respellings(path: Path = ACCEPTED_CUTS_PATH) -> dict[str, dict[str, str]]:
    """The committed re-spellings (D-228). A missing file accepts none; an unreadable one raises."""
    if not path.exists():
        return {}
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise AcceptedCutError(f"accepted cuts: {path} cannot be read: {exc}") from exc
    return parse_accepted_respellings(raw)


def respelled(
    candidate: ServingSummary, live: ServingSummary | None, accepted: Mapping[str, Mapping[str, str]]
) -> ServingSummary:
    """The candidate as the guards judge it under the re-spellings the owner accepted (D-228 clause 2).

    On each named board, a pair moves the candidate's model back to the served one only where it is a
    re-spelling: the old name's model left that board, the new name's model is one that board never had, and
    one model maps to one. The candidate's rows then read as the rows they were, on that board alone, and on a
    surface's own board in its ranked models too. The digest is the candidate's: what is published is
    unchanged. A first artifact has nothing to be re-spelled from."""
    if live is None:
        return candidate
    board, boards, models, spellings = dict(candidate.board), dict(candidate.boards), dict(candidate.models), dict(
        candidate.spellings)
    for name, pairs in sorted(accepted.items()):
        for subject, rows_by, ranked in ((OWN_BOARD, board, models), (DECLARED_BOARD, boards, None)):
            key = subject.format(name=name)
            if name not in rows_by or key not in live.spellings:
                continue
            ids = _respelled_ids(live.spellings[key], spellings.get(key, {}), pairs)
            if not ids:
                continue
            rows_by[name] = _moved_rows(rows_by[name], ids)
            spellings[key] = _moved_spellings(spellings.get(key, {}), ids)
            if ranked is not None and name in ranked:
                ranked[name] = frozenset(ids.get(model, model) for model in ranked[name])
    return dataclasses.replace(candidate, board=board, boards=boards, models=models, spellings=spellings)


def relinked(candidate: ServingSummary, live: ServingSummary | None) -> ServingSummary:
    """The candidate as the board guards judge it when rows the served board held unlinked now link (D-258, #642).

    A row is named by its model where it links and by its spelling key where it does not (D-179, D-220), so a row
    the registry newly links -- a model registered from its score alone, a dated release joined to its parent -- read
    as one row lost under its key and one new under its model. On each board, a candidate model's rows beyond those
    the served board linked to it read as the unlinked rows they were, one for one, where a raw name of that model
    carries the key of a served unlinked row the candidate no longer holds unlinked. A row arriving new, a row of
    another spelling, and a row losing its link are judged as before. The digest is the candidate's: what is
    published is unchanged. A first artifact has nothing to be relinked from."""
    if live is None:
        return candidate
    board, boards = dict(candidate.board), dict(candidate.boards)
    for subject, rows_by, was_by in ((OWN_BOARD, board, live.board), (DECLARED_BOARD, boards, live.boards)):
        for name in sorted(set(rows_by) & set(was_by)):
            key = subject.format(name=name)
            rows_by[name] = _relinked_rows(rows_by[name], was_by[name], candidate.spellings.get(key, {}))
    return dataclasses.replace(candidate, board=board, boards=boards)


def _relinked_rows(now: frozenset[BoardRow], was: frozenset[BoardRow], spellings: Spellings) -> frozenset[BoardRow]:
    """One board's candidate rows, each newly linked row that was a served unlinked row of its spelling read as that
    row (`relinked`)."""
    unlinked_now = Counter(row.key for row in now if isinstance(row, UnlinkedRow))
    free = Counter(row.key for row in was if isinstance(row, UnlinkedRow)) - unlinked_now
    served_rows = Counter(row.model for row in was if isinstance(row, LinkedRow))
    rows = set(now)
    for model, names in sorted(spellings.items()):
        copies = sorted((row.copy for row in now if isinstance(row, LinkedRow) and row.model == model), reverse=True)
        extra = copies[: max(0, len(copies) - served_rows[model])]
        for spelled in sorted({spelling_key(raw) for raw in names}):
            # A raw name can hold several rows (one per effort), so a key relinks as many as were served unlinked.
            while extra and free[spelled] > 0:
                rows.discard(LinkedRow(model, extra.pop(0)))
                rows.add(UnlinkedRow(spelled, unlinked_now[spelled]))
                unlinked_now[spelled] += 1
                free[spelled] -= 1
    return frozenset(rows)


def _respelled_ids(before: Spellings, after: Spellings, pairs: Mapping[str, str]) -> dict[str, str]:
    """The candidate's model -> the served one, for each pair that is a re-spelling on this board.

    #478: a pair names rows, not models. A model moves only when the pairs list every name it had on the
    served board, and its new model's names are exactly theirs."""
    was = {raw: model for model, names in before.items() for raw in names}
    now = {raw: model for model, names in after.items() for raw in names}

    def respelling(old: str, new: str) -> bool:
        return (old in was and new in now and old not in now and new not in was
                and now[new] not in before and was[old] not in after)

    # The #477 security round's M4: every name of the old model is a pair that is itself a re-spelling, so a
    # pair whose new name was already served never moves its row along with a sibling that passes.
    found: list[tuple[str, str]] = [
        (now[new], was[old]) for old, new in pairs.items()
        if respelling(old, new)
        and before[was[old]] <= pairs.keys()
        and all(respelling(name, pairs[name]) for name in before[was[old]])
        and after[now[new]] == {pairs[name] for name in before[was[old]]}]
    # One model to one: a candidate model claimed by two served ones, or the reverse, is not a re-spelling.
    targets = Counter(model for _, model in set(found))
    sources = Counter(model for model, _ in set(found))
    return {new: old for new, old in set(found) if sources[new] == 1 and targets[old] == 1}


def _moved_rows(rows: frozenset[BoardRow], ids: Mapping[str, str]) -> frozenset[BoardRow]:
    """A board's rows with each re-spelled model read as the served one, its rows numbered as `LinkedRow`'s."""
    counts = Counter(ids.get(row.model, row.model) for row in rows if isinstance(row, LinkedRow))
    linked = {LinkedRow(model, copy) for model, count in counts.items() for copy in range(count)}
    return frozenset({row for row in rows if isinstance(row, UnlinkedRow)} | linked)


def _moved_spellings(spellings: Spellings, ids: Mapping[str, str]) -> Spellings:
    moved: dict[str, frozenset[str]] = {}
    for model, names in spellings.items():
        target = ids.get(model, model)
        moved[target] = moved.get(target, frozenset()) | names
    return moved


#: D-251 (#605): names the owner accepted as new on one board, under a cut's terms.
_ADDITION_KEYS = {"board", "decision", "reason", "until", "names"}


def parse_accepted_additions(
    raw: str, *, today: dt.date | None = None, decisions: str | None = None
) -> dict[str, frozenset[str]]:
    """Each board's accepted additions: the raw names it may gain without the growth guards counting them
    (D-251). A surface names its own board, a declared board its source. Anything that is not the schema
    raises, as a cut does."""
    doc = _accepted_doc(raw)
    known = set(CATEGORIES) | {board.source for board in declared_boards.uncovered()}
    accepted: dict[str, frozenset[str]] = {}
    for entry in doc.get("additions", []):
        if decisions is None:
            decisions = _decision_log()
        board, names = _checked_addition(entry, known, today or dt.datetime.now(tz=dt.UTC).date(), decisions)
        if board in accepted:
            raise AcceptedCutError(f"accepted cuts: {board!r}'s additions are named twice")
        accepted[board] = names
    return accepted


def _checked_addition(entry: object, known: set[str], today: dt.date, decisions: str) -> tuple[str, frozenset[str]]:
    """One addition, its every field checked: a non-empty list of distinct names, each with a letter or digit."""
    if not isinstance(entry, dict) or set(entry) != _ADDITION_KEYS:
        raise AcceptedCutError(f"accepted cuts: each addition has exactly {sorted(_ADDITION_KEYS)}")
    board, decision, reason, until, names = (entry[key] for key in ("board", "decision", "reason", "until", "names"))
    if not isinstance(board, str) or board not in known:
        raise AcceptedCutError(f"accepted cuts: {board!r} is neither a surface nor a declared board")
    _check_terms(board, decision, reason, until, today, decisions)
    if (not isinstance(names, list) or not names or len(set(map(str, names))) != len(names)
            or not all(isinstance(name, str) and spelling_key(name) for name in names)):
        raise AcceptedCutError(f"accepted cuts: {board}'s names are not a list of distinct names, each with a "
                               "letter or digit")
    return board, frozenset(names)


def load_accepted_additions(path: Path = ACCEPTED_CUTS_PATH) -> dict[str, frozenset[str]]:
    """The committed additions (D-251). A missing file accepts none; an unreadable one raises."""
    if not path.exists():
        return {}
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise AcceptedCutError(f"accepted cuts: {path} cannot be read: {exc}") from exc
    return parse_accepted_additions(raw)


def added(
    candidate: ServingSummary, live: ServingSummary | None, accepted: Mapping[str, frozenset[str]]
) -> ServingSummary:
    """The candidate as the guards judge it under the additions the owner accepted (D-251 clause 1).

    On each named board, a listed name's rows leave the count, and only where they are new: a linked row
    whose model the served board does not hold and every one of whose names on the candidate board is
    listed (#478: a name is accepted, a model is not), or an unlinked row whose key the served board does not
    hold. A listed name excuses ONE row, the one the owner looked at: a model arriving under two listed names
    excuses two of its rows, and the rest of a flood under one name stays counted (the release security
    delta's M26; D-159's flood rule). On a surface's own board its model leaves the surface's ranked models
    too, and the counts the loss guards read (`surfaces`, `eligible`) with it, so an accepted arrival cannot
    stand in for a served model that left (M25), and from its median price (D-253 clause 3). A board the served artifact does not hold is returning and
    passes already; it is left as it is. Rows the served board holds are never touched, so an addition cannot
    excuse a loss. The digest is the candidate's: what is published is unchanged. A first artifact has
    nothing to add to."""
    if live is None:
        return candidate
    board, boards, models = dict(candidate.board), dict(candidate.boards), dict(candidate.models)
    surfaces = dict(candidate.surfaces)
    median_price = dict(candidate.median_price)
    eligible = {name: dict(counts) for name, counts in candidate.eligible.items()}
    for name, names in sorted(accepted.items()):
        for subject, rows_by, served_by, ranked in ((OWN_BOARD, board, live.board, models),
                                                    (DECLARED_BOARD, boards, live.boards, None)):
            served = served_by.get(name)
            if name not in rows_by or not served:
                continue
            served_models = {row.model for row in served if isinstance(row, LinkedRow)}
            served_keys = {row.key for row in served if isinstance(row, UnlinkedRow)}
            spellings = candidate.spellings.get(subject.format(name=name), {})
            # A linked spelling excuses linked rows only (the #613 security review's B1): as a key it would also
            # excuse an unlinked twin, a second row under one name.
            linked = frozenset().union(*spellings.values()) if spellings else frozenset()
            keys = Counter(key for key in map(spelling_key, names - linked) if key not in served_keys)
            leaving = {model: len(raws) for model, raws in spellings.items()
                       if model not in served_models and raws and raws <= names}
            rows_by[name] = frozenset(
                row for row in rows_by[name]
                if not (row.copy < leaving.get(row.model, 0) if isinstance(row, LinkedRow)
                        else row.copy < keys[row.key]))
            if ranked is not None and name in ranked:
                gone = (ranked[name] & leaving.keys()) - live.models.get(name, frozenset())
                ranked[name] = ranked[name] - gone
                surfaces[name] = surfaces.get(name, 0) - len(gone)
                offered = candidate.eligible_models.get(name, {})
                for budget, count in eligible.get(name, {}).items():
                    eligible[name][budget] = count - len(gone & offered.get(budget, frozenset()))
                if gone and name in median_price:
                    # D-253 clause 3: an arrival's price is not a price change. The median is the served
                    # models' again, so a feed moving their prices still trips the guard.
                    kept = [price for model, price in candidate.model_prices.get(name, ()) if model not in gone]
                    median_price[name] = statistics.median(kept) if kept else 0.0
    return dataclasses.replace(candidate, board=board, boards=boards, models=models, surfaces=surfaces,
                               eligible=eligible, median_price=median_price)


def submission_surfaces(boards: Mapping[str, str] | None = None) -> tuple[str, ...]:
    """The surfaces whose own board `SUBMISSION_BOARDS` names (D-253 clause 1). Fails closed: an empty set, or a
    source no surface ranks on, is a ValueError, never a set that computes nothing."""
    boards = SUBMISSION_BOARDS if boards is None else boards
    surfaces = tuple(sorted(name for name, spec in CATEGORIES.items() if spec.primary_source in boards))
    ranked_on = {CATEGORIES[name].primary_source for name in surfaces}
    missing = sorted(set(boards) - ranked_on)
    if not boards or missing:
        msg = f"submission boards: {missing or 'none'} is a surface's own board nowhere (D-253 clause 1)"
        raise ValueError(msg)
    return surfaces


def arrivals(
    candidate: ServingSummary, live: ServingSummary | None, surfaces: Iterable[str]
) -> dict[str, frozenset[str]]:
    """Each submission surface's arrivals on its own board, as `added` takes listed names (D-253 clause 2).

    The names of the models the served board does not hold, and the keys of unlinked rows it does not hold. Only
    while every served row is still on the board (an append-only board keeps its rows; a parser or alias break
    loses them), and while the board's new rows, excused or not, are at most `MAX_SUBMISSION_GAIN` of it.
    `added` excuses one row a name (M26). A board failing either is absent, and the guards judge it as before. A first artifact has none."""
    if live is None:
        return {}
    computed: dict[str, frozenset[str]] = {}
    for name in sorted(surfaces):
        served, now = live.board.get(name), candidate.board.get(name)
        if not served or not now or not served <= now:
            continue
        served_models = {row.model for row in served if isinstance(row, LinkedRow)}
        served_keys = {row.key for row in served if isinstance(row, UnlinkedRow)}
        spellings = candidate.spellings.get(OWN_BOARD.format(name=name), {})
        new_models = {model: raws for model, raws in spellings.items() if model not in served_models and raws}
        names = frozenset().union(*new_models.values()) if new_models else frozenset()
        new_keys = frozenset(row.key for row in now if isinstance(row, UnlinkedRow) and row.key not in served_keys)
        # The cap reads the board's new rows, whatever excuses them (the #613 security review's B1): a board more
        # than half new since the served artifact is judged as before.
        if (names or new_keys) and len(now - served) <= len(now) * MAX_SUBMISSION_GAIN:
            computed[name] = names | new_keys
    return computed


def merged_additions(
    accepted: Mapping[str, frozenset[str]], computed: Mapping[str, frozenset[str]]
) -> dict[str, frozenset[str]]:
    """The owner's listed additions and the computed arrivals, board by board (D-253 clause 2)."""
    return {name: accepted.get(name, frozenset()) | computed.get(name, frozenset())
            for name in sorted(set(accepted) | set(computed))}


#: D-223 clause 2 (#429): a cut is a short exception; renewing it past this takes a new ADR.
MAX_CUT_DAYS = 30
_FENCED = re.compile(r"^```.*?^```[^\n]*$", re.M | re.S)


def _check_cut_adr(board: str, decision: str, decisions: str) -> None:
    """D-223 clause 3 (#429): the ADR is a header of the log outside any code block, is not superseded, and names
    the cut's board."""
    log = _FENCED.sub("", decisions)
    header = re.search(rf"^## {re.escape(decision)} \u2014", log, re.M)
    if header is None:
        raise AcceptedCutError(f"accepted cuts: {board}'s decision {decision} is not in docs/decisions.md")
    following = re.search(r"^## ", log[header.end():], re.M)
    section = log[header.start(): header.end() + following.start()] if following else log[header.start():]
    if re.search(r"\*\*Superseded by|\*\*Status:\*\* superseded", section):
        raise AcceptedCutError(f"accepted cuts: {board}'s decision {decision} is superseded")
    if not re.search(rf"(?<![\w-]){re.escape(board)}(?![\w-])", section):
        raise AcceptedCutError(f"accepted cuts: {board}'s decision {decision} does not name {board}")


def _cut_expiry(until: object) -> dt.date | None:
    """A cut's `until:` as a date: YAML reads `2026-11-30` as one; an ISO string is read too."""
    if isinstance(until, dt.date) and not isinstance(until, dt.datetime):
        return until
    if isinstance(until, str):
        with contextlib.suppress(ValueError):
            return dt.date.fromisoformat(until)
    return None


def _decision_log() -> str:
    try:
        return DECISIONS_PATH.read_text(encoding="utf-8")
    except OSError as exc:
        raise AcceptedCutError(f"accepted cuts: {DECISIONS_PATH} cannot be read: {exc}") from exc


def load_accepted_cuts(path: Path = ACCEPTED_CUTS_PATH) -> dict[str, frozenset[str]]:
    """The committed cuts. A missing file excuses nothing; an unreadable one raises."""
    if not path.exists():
        return {}
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise AcceptedCutError(f"accepted cuts: {path} cannot be read: {exc}") from exc
    return parse_accepted_cuts(raw)


def _excused(lost: frozenset[BoardRow], before: Spellings, after: Spellings, names: frozenset[str]) -> int:
    """How many of a board's lost rows an accepted cut names, by each row's own name (D-221 clause 2): a
    model's lost rows up to its lost spellings the cut names, an unlinked row's by its key. Never by
    model: a cut naming the spelling a model keeps excuses none of the rows it loses."""
    keys = Counter(spelling_key(name) for name in names)
    lost_by_key = Counter(row.key for row in lost if isinstance(row, UnlinkedRow))
    lost_by_model = Counter(row.model for row in lost if isinstance(row, LinkedRow))
    return (sum(min(count, keys[key]) for key, count in lost_by_key.items())
            + sum(min(count, len((before.get(model, frozenset()) - after.get(model, frozenset())) & names))
                  for model, count in lost_by_model.items()))


def _mostly_new(
    live: Mapping[str, frozenset[_Item]], candidate: Mapping[str, frozenset[_Item]],
    subject: str, noun: str, why: str,
) -> list[str]:
    """D-132's limit: every surface where more than a quarter of what it would show is new."""
    reasons: list[str] = []
    for name, was in sorted(live.items()):
        now = candidate.get(name, frozenset())
        if not now:
            continue  # a surface losing everything is `degradations`' business, not this one
        if not was:
            # It was blind and now answers. That is a surface RETURNING — exactly what happened
            # when arena came back and `assistant` went from nothing to 65 models — and refusing it
            # would freeze the product for the one event everybody wants.
            continue
        fresh = now - was
        if len(fresh) > len(now) * MAX_SURFACE_GAIN:
            reasons.append(
                f"{subject.format(name=name)} would be {len(fresh)} of {len(now)} {noun} this "
                f"artifact has never seen ({len(fresh) / len(now):.0%}, over the "
                f"{MAX_SURFACE_GAIN:.0%} limit); {why}"
            )
    return reasons


def _mostly_lost(
    live: Mapping[str, frozenset[BoardRow]], candidate: Mapping[str, frozenset[BoardRow]],
    subject: str, why: str, excused: Callable[[str, frozenset[BoardRow]], int] | None = None,
) -> list[str]:
    """D-128's limit on a board's rows: every board that would lose a quarter or more of them, less
    the rows an accepted cut names (`excused`, D-220 clause 3)."""
    reasons: list[str] = []
    for name, was in sorted(live.items()):
        gone = was - candidate.get(name, frozenset())
        lost = len(gone) - (excused(name, gone) if excused is not None else 0)
        if was and lost >= len(was) * MAX_SURFACE_LOSS:
            reasons.append(
                f"{subject.format(name=name)} would lose {lost} of {len(was)} rows "
                f"({lost / len(was):.0%}, at or over the {MAX_SURFACE_LOSS:.0%} limit); {why}"
            )
    return reasons


def largest_board_change(
    live: ServingSummary, candidate: ServingSummary, baseline: ServingSummary | None
) -> dict[str, object] | None:
    """The board, own or declared, whose rows changed most, as the two guards judge it (#230): rows lost
    against the cycle's baseline (`degradations`), rows new against it over the boards `live` serves,
    a board appearing for the first time excused (`upward_anomalies`). Its changed rows, of how many,
    and the limit; None when no board row changed. Information, never a reason to refuse."""
    base = baseline or live
    largest: tuple[float, dict[str, object]] | None = None

    def weigh(subject: str, name: str, changed: int, of: int, limit: float) -> None:
        nonlocal largest
        if of and changed and (largest is None or changed / of > largest[0]):
            largest = (changed / of, {"board": subject.format(name=name), "changed": changed, "of": of,
                                      "limit": limit})

    for subject, field in ((OWN_BOARD, "board"), (DECLARED_BOARD, "boards")):
        was_by: dict[str, frozenset[BoardRow]] = getattr(base, field)
        now_by: dict[str, frozenset[BoardRow]] = getattr(candidate, field)
        for name, was in sorted(was_by.items()):
            weigh(subject, name, len(was - now_by.get(name, frozenset())), len(was), MAX_SURFACE_LOSS)
        for name, rows in sorted(getattr(live, field).items()):
            was, now = was_by.get(name) or rows, now_by.get(name, frozenset())
            if was and now:
                weigh(subject, name, len(now - was), len(now), MAX_SURFACE_GAIN)
    return largest[1] if largest is not None else None


def upward_anomalies(
    live: ServingSummary, candidate: ServingSummary, prices: ServingSummary | None = None
) -> list[str]:
    """Ways the candidate is implausibly BETTER. Empty means nothing suspicious.

    W-049, and it is the failure the refresh CREATED rather than one it exposed. Every other
    automated defence on served content is a shrinkage detector — the `minimum_rows` floors, and
    every axis of D-128. All of them exempt gains, on the reasoning that a model getting worse is
    news rather than damage. **The inverse had no guard at all**, so an upstream that added
    fabricated high-rated models, or dropped prices, produced a larger and cheaper artifact that
    every check called healthy and that shipped to readers twice a day.

    Under the owner's ruling of 2026-08-22 the outcome is always REFUSE. This function never
    decides that something is fine on balance; it reports what looks wrong and the cycle stops.

    `prices` is the baseline the MEDIAN is judged against on an expiry night (D-156): expired rows
    leaving can move a median legitimately. The roster's new-names guard always reads `live`:
    removing rows never adds a model, so an expiry needs no excuse there, and a surface the expiry
    blinds must not pass for "a surface returning" (M16-W3 third review MINOR-1). The board guards
    read the baseline's rows where it has any: since D-179 a row is its link, and an expired price
    feed unlinks the derived models it alone priced, so a row is not new for being unlinked (the
    M19-W1 Tester's M5). A board the expiry empties keeps its live rows, for MINOR-1's reason.
    """
    reasons = _mostly_new(
        live.models, candidate.models, "{name}", "models",
        "a board adds models one or two at a time",
    )
    # The same limit on the surface's OWN BOARD (owner, 2026-09-23; D-159 correction). Its floor is
    # derived from every row, ranked or not, so rows nobody prices can move the floor and every
    # Budget Pick while the ranked names above stay exactly the same.
    # Rows are compared by the model each links to (#100, D-179), so a re-spelled set is not new
    # here; a set returning after a gap still is.
    base = prices or live
    board = {name: base.board.get(name) or rows for name, rows in live.board.items()}
    boards = {name: base.boards.get(name) or rows for name, rows in live.boards.items()}
    reasons += _mostly_new(
        board, candidate.board, OWN_BOARD, "rows",
        "its floor is derived from every one of their rows (D-159); a returning set reads as new "
        "here too, and is published by hand",
    )

    # D-164 clause 2: the same limit on every declared board. A board appearing for the first time
    # passes as returning (`_mostly_new`'s empty-set rule), so the night the boards arrive publishes.
    reasons += _mostly_new(
        boards, candidate.boards, DECLARED_BOARD, "rows",
        "a board is published content and is guarded as one (D-164); a board that is mostly new "
        "rows overnight is published by hand",
    )

    for name, before in sorted((prices or live).median_price.items()):
        if before <= 0:
            before = live.median_price.get(name, 0.0)  # the baseline is blind: the served median
        after = candidate.median_price.get(name, 0.0)
        if before <= 0 or after <= 0:
            continue
        move = abs(after - before) / before
        if move > MAX_MEDIAN_PRICE_MOVE:
            direction = "down" if after < before else "up"
            reasons.append(
                f"{name}'s median price would move {direction} {move:.0%} "
                f"(${before:.2f} to ${after:.2f}, over the {MAX_MEDIAN_PRICE_MOVE:.0%} limit); one "
                "provider changing a price does not move a surface's median"
            )

    return reasons


def display_changes(live: ServingSummary, candidate: ServingSummary) -> list[str]:
    """Models served under a new name while their id is unchanged, as `old -> new` (#39, D-173
    clause 2). Recorded with the night, never a reason to refuse: nobody's identity changed."""
    return [
        f"{live.displays[model_id]} -> {candidate.displays[model_id]}"
        for model_id in sorted(live.displays.keys() & candidate.displays.keys())
        if live.displays[model_id] != candidate.displays[model_id]
    ]


def board_respellings(live: ServingSummary, candidate: ServingSummary) -> list[str]:
    """Board rows re-spelled while their model stayed (#100, D-179), as `old -> new on <board>`.
    Recorded with the night's `renamed`, never a reason to refuse: the board guards compare the model
    a row links to, so a re-spelling moved none of them. One upstream name is on every board its
    source publishes (Arena's slices), so each is said once, with how many more boards it was on."""
    seen: dict[tuple[str, str], list[str]] = {}
    for board, models in live.spellings.items():
        after = candidate.spellings.get(board, {})
        for model, before in models.items():
            now = after.get(model, frozenset())
            old, new = before - now, now - before
            if old and new:
                seen.setdefault((" / ".join(sorted(old)), " / ".join(sorted(new))), []).append(board)
    return [
        f"{old} -> {new} on {min(boards)}" + (f" and {len(boards) - 1} more" if len(boards) > 1 else "")
        for (old, new), boards in sorted(seen.items())
    ]


def degradations(
    live: ServingSummary, candidate: ServingSummary, cuts: Mapping[str, frozenset[str]] | None = None
) -> list[str]:
    """Every way the candidate would be WORSE than what is being served. Empty means it is safe.

    Reasons are returned rather than a boolean, because the operator's first question on a refusal
    is always "worse how", and a rule that cannot answer that gets disabled the second time it
    fires.

    Deliberately NOT degradations: a surface gaining models, prices moving either way, scores
    falling. **A model getting worse is news, not damage** — reporting what the measurements say is
    the product, and refusing to publish a decline would be worse than publishing it.
    """
    reasons: list[str] = []
    for name, was in sorted(live.surfaces.items()):
        now = candidate.surfaces.get(name, 0)
        if was and not now:
            reasons.append(f"{name} answered with {was} models and would now answer nothing")
        elif was and now <= was * (1 - MAX_SURFACE_LOSS):
            lost = was - now
            reasons.append(
                f"{name} would lose {lost} of {was} models "
                f"({lost / was:.0%}, at or over the {MAX_SURFACE_LOSS:.0%} limit)"
            )

    # The board axis (owner, 2026-09-23; M17-W1 re-review 2 MAJOR-1). The floor is derived from
    # every row of a surface's own board, so a board that loses a quarter of its names moves the
    # floor and the Budget Pick as surely as one that gains them -- and unguarded, the names'
    # return would then be refused every night by the growth limit in `upward_anomalies`.
    reasons += _mostly_lost(live.board, candidate.board, OWN_BOARD,
                            "its floor is derived from every one of their rows (D-159)")

    # D-164 clause 2: every declared board, by the same limit. An expired board's rows are already
    # gone from `live` on an expiry night (`_served_without`), so its drop is excused exactly.
    # D-220 clause 3: a cut the owner accepted in `data/accepted-cuts.yaml`, named row by row.
    accepted = load_accepted_cuts() if cuts is None else cuts

    def excused(name: str, gone: frozenset[BoardRow]) -> int:
        names = accepted.get(name)
        board = DECLARED_BOARD.format(name=name)
        return (_excused(gone, live.spellings.get(board, {}), candidate.spellings.get(board, {}), names)
                if names else 0)

    reasons += _mostly_lost(live.boards, candidate.boards, DECLARED_BOARD,
                            "a board is published content and is guarded as one (D-164)", excused)

    # #42 (D-173 clause 3): the phone filters on accessibility, so a truncated model_metadata.csv
    # empties the filter on a night that still publishes. A quarter lost refuses, as D-128's boards.
    if live.accessible and candidate.accessible <= live.accessible * (1 - MAX_SURFACE_LOSS):
        lost = live.accessible - candidate.accessible
        reasons.append(
            f"accessibility values would fall from {live.accessible} to {candidate.accessible} "
            f"models ({lost / live.accessible:.0%}, at or over the {MAX_SURFACE_LOSS:.0%} limit); "
            "the phone filters on them, and a truncated file would empty the filter"
        )

    # The budget axis. A surface that answered a reader on some budget and would now answer nothing
    # is "fewer surfaces answering" in the only sense a reader experiences — REQ-REF-003's own
    # words — and it is invisible to every row count, because the rows are all still there and
    # merely unaffordable.
    for name, budgets in sorted(live.eligible.items()):
        after = candidate.eligible.get(name, {})
        for budget, was_eligible in sorted(budgets.items()):
            if was_eligible and not after.get(budget, 0):
                reasons.append(
                    f"{name} offered {was_eligible} models at the {budget} budget "
                    "and would now offer none"
                )
    return reasons


#: Fields of a ranked row that are DELIBERATELY outside the fingerprint, each with its reason.
#:
#: The set is an exclusion list rather than an inclusion list, and the direction is the point: a
#: field added to `RankingRow` is hashed by DEFAULT and has to be excluded on purpose. An inclusion
#: list fails the other way — a new published field silently falls out of the comparison, which is
#: exactly what happened. An independent review measured the cost: `evidence_date`, `vendor`,
#: `input_per_m` and `output_per_m` were all published to users and none was hashed, so **the same
#: scores republished with FRESH EVALUATION DATES read as "nothing a user would notice changed"**.
#: The refresh was structurally incapable of publishing a freshness improvement, which inverts this
#: milestone's entire purpose.
#: MEASURED, not guessed: a field belongs here only when NOTHING a reader sees is a function of it.
#: `higher_effort` and `higher_effort_score` are deliberately NOT here — they are absent from a
#: ranking row and present on a PICK, which is still somewhere a reader looks.
#:
#: **M13-W1, REQ-FIX-003: `evidence_source` was here and should never have been, and the reasoning
#: that put it here is worth keeping because it was one question too shallow.** The original note
#: read: *"these two are the only fields of a ranked row that appear in neither
#: `PUBLIC_RANKING_FIELDS` nor `PUBLIC_PICK_FIELDS`, so no reader can see them on any surface."*
#: Every clause of that is true. But `rank.attributions_for` maps each `scores.source` through
#: `SOURCE_ATTRIBUTION` to build the `sources` list, and `sources` IS in `PUBLIC_ANSWER_FIELDS` —
#: so the field is invisible while its VALUE decides visible text.
#:
#: The consequence was a refresh that would not publish an artifact whose evidence had moved from
#: one board to another, while the citation on screen went on naming a source the answer no longer
#: came from. REQ-LIC-001 makes a CC-BY citation a licence obligation carried by every export, so
#: that is not a display detail.
#:
#: **The test to apply is not "is this field in the payload" but "is anything in the payload a
#: function of it".** `secondary_cost` passes that test — it is read and rendered nowhere, and
#: nothing derives from it — so it stays, and `tests/unit/test_refresh_attribution_fingerprint.py`
#: pins both halves so a later sweep cannot take it along.
UNHASHED_ROW_FIELDS = {
    "secondary_cost",
}


def _row_digest(row: object) -> str:
    """One ranked row, as the reader would receive it.

    Scores are rounded exactly as the output boundary rounds them (D-109); prices are NOT, because
    `rank.py` already rounds them to the two decimals the product prints and re-rounding here to one
    would mask a visible one-cent move.
    """
    parts: list[str] = []
    for field in fields(row):  # type: ignore[arg-type]
        if field.name in UNHASHED_ROW_FIELDS:
            continue
        value = getattr(row, field.name)
        if field.name == "score":
            value = round_score(value)
        elif field.name == "secondary_score":
            value = round_optional_score(value)
        elif field.name in ("input_per_m", "output_per_m") and value is not None:
            # `rank.py:311` rounds `blended_per_m` to two decimals and leaves these two RAW, so a
            # median carrying float noise in its ninth decimal would otherwise read as a change
            # nobody can see. Two decimals, matching the precision the product prints prices at —
            # and NOT one, which would mask a visible cent (the mistake this fingerprint already
            # made once with the blended price).
            value = round(value, 2)
        parts.append(f"{field.name}={value}")
    return "|".join(parts) + "\n"


@dataclass(frozen=True)
class ServingSummary:
    """What an artifact would serve: one digest, and the size of every surface behind it.

    The digest answers "did anything change". The per-surface counts answer "did it get WORSE",
    which is a different question and the one D-128 is about. They are produced together, from one
    pass, so the two can never describe different artifacts.
    """

    digest: str
    surfaces: dict[str, int]
    #: surface -> the model IDS it ranks. Counts cannot see a roster that was replaced rather than
    #: resized, and the set is what tells a new model from a fabricated one: a real board adds one
    #: or two at a time, and an injected set arrives together. Ids, not display names (#39, D-173
    #: clause 2): a board that only re-spells its models changed nobody's identity.
    models: dict[str, frozenset[str]]
    #: surface -> the median published price. One provider cutting a price is news; a whole
    #: surface's median moving is a feed, and a feed is what an attacker or a bug controls.
    median_price: dict[str, float]
    #: surface -> budget -> how many models a reader on that budget could actually be offered.
    #:
    #: Row counts alone cannot see the failure that matters most here. `BUDGETS` is a HARD FILTER
    #: applied before any scoring (REQ-REC-002), so a pricing feed that multiplies every price
    #: leaves every surface exactly the same SIZE while `low` and `medium` answer nothing at all,
    #: on all nine surfaces. An independent review landed that on the product and the guard did not
    #: object. D-128 had reasoned that "prices moving in either direction" is not damage because a
    #: price is a reported number — true of the score, false of the price, because the price is
    #: also a filter.
    eligible: dict[str, dict[str, int]]
    #: surface -> every row on its own board (D-159: the floor is derived from all of its rows,
    #: ranked or not), as `board_identities` names them: by the model a row links to, or by its raw
    #: name where it links to none (#100). The ranked ids above cannot see a board flooded with rows
    #: nobody prices, which moves the floor and every Budget Pick (owner, 2026-09-23). Defaults empty
    #: for a summary built by hand, which the board guard then treats as a board returning.
    board: dict[str, frozenset[BoardRow]] = dataclasses.field(default_factory=dict)
    #: D-164: each declared board no surface ranks on (`app.workflows.boards.uncovered`: Arena's
    #: category slices, the Epoch boards no surface uses) -> its rows, named as `board`'s are.
    #: Guarded exactly as a surface's own board is: a quarter lost, or a quarter new.
    boards: dict[str, frozenset[BoardRow]] = dataclasses.field(default_factory=dict)
    #: Each board, named as its guard names it (`OWN_BOARD`, `DECLARED_BOARD`) -> the spellings of its
    #: linked rows, for `board_respellings` (#100).
    spellings: dict[str, Spellings] = dataclasses.field(default_factory=dict)
    #: model id -> the name it is served under, for `display_changes` (#39).
    displays: dict[str, str] = dataclasses.field(default_factory=dict)
    #: How many models carry an accessibility value the phone filters on (#42, D-173 clause 3).
    accessible: int = 0
    #: surface -> budget -> the ids of the models `eligible` counts, so an accepted addition is taken out of
    #: the loss counts as it is out of the growth count (D-251; the release security delta's M25).
    eligible_models: dict[str, dict[str, frozenset[str]]] = dataclasses.field(default_factory=dict)
    #: surface -> (model id, published price) for each priced ranked row, the values `median_price` is the
    #: median of, so an addition's arrivals leave the median as they leave the roster (D-253 clause 3).
    model_prices: dict[str, tuple[tuple[str, float], ...]] = dataclasses.field(default_factory=dict)

    @property
    def answering(self) -> int:
        return sum(1 for count in self.surfaces.values() if count)


def serving_summary(conn: sqlite3.Connection) -> ServingSummary:
    """A digest of what this artifact would SERVE, and how many models stand behind each surface.

    REQ-REF-002 says "changed" is decided on served content, and every word of that is load-bearing:

    * **Not file bytes.** SQLite rewrites pages for reasons that have nothing to do with the answer;
      two byte-different files routinely serve identical results.
    * **Not timestamps.** `observed_at` moves on every single build. A fingerprint including it
      would report "changed" every twelve hours forever, which makes the comparison decorative and
      turns every cycle into a publish — the exact churn this exists to avoid.
    * **Derived through `category_ranking`**, the same function that serves, so the fingerprint
      cannot drift from what is published. A hand-written query here would be a second definition
      of "the answer".

    Scores are rounded exactly as the output boundary rounds them (D-109), because they are not
    rounded before that and float noise in the last decimal — invisible to every user — must not
    count as a change.

    **Prices are NOT rounded here, and that is a correction.** `rank.py` already rounds
    `blended_per_m` to two decimals when it builds the row, which is the precision the product
    publishes (`$8.55/1M`). Passing it through `round_score` again dropped it to ONE decimal — so a
    price moving by a cent, which a user can see on the screen, would have been fingerprinted as
    unchanged and never published. Rounding twice at different precisions is not extra safety; it
    is a second, quieter output boundary that disagrees with the real one.

    A surface with no evidence contributes its id and an empty marker rather than nothing, so a
    category GOING BLIND changes the fingerprint. That is the single most important thing a refresh
    could fail to notice, and W2's refusal rule is built on this same count.
    """
    digest = hashlib.sha256()
    surfaces: dict[str, int] = {}
    eligible: dict[str, dict[str, int]] = {}
    eligible_models: dict[str, dict[str, frozenset[str]]] = {}
    names: dict[str, frozenset[str]] = {}
    prices: dict[str, float] = {}
    model_prices: dict[str, tuple[tuple[str, float], ...]] = {}
    boards: dict[str, frozenset[BoardRow]] = {}
    spellings: dict[str, Spellings] = {}
    displays: dict[str, str] = {}
    for name in sorted(CATEGORIES):
        spec = CATEGORIES[name]
        # NO `except sqlite3.DatabaseError: rows = []` HERE, and its absence is the point.
        #
        # The first version of this function had exactly that, meaning well: a surface whose table
        # is missing should read as empty rather than crash. What it actually did was turn a CORRUPT
        # FILE into a perfectly plausible fingerprint of "every surface empty" — so a candidate of
        # pure junk produced a valid-looking answer, compared unequal to the live one, and was
        # PUBLISHED over a working artifact. Found by this module's own test, not by review.
        #
        # A database error while asking what this artifact would serve means one thing: it cannot
        # be determined. `fingerprint_of` turns that into None, and None means do not publish. An
        # unbuilt-but-valid artifact still fingerprints fine — it simply has no rows, which raises
        # nothing.
        ranked = ranked_with_ids(conn, spec)
        rows = [row for _, row in ranked]
        digest.update(f"surface:{name}:{len(rows)}\n".encode())
        # D-159 (M17-W1 review BLOCKING-1): the floor counts EVERY row of the board, the ranking only
        # the rows it can rank. A board that grows by models nobody prices moves the floor and the
        # Budget Pick with no ranked row changing, so the floor is hashed on its own -- or that
        # change reads as "nothing a user would notice" and is never published.
        digest.update(f"floor:{name}:{derived_floor(conn, spec)}\n".encode())
        surfaces[name] = len(rows)
        offered = {b: {id(row) for row in eligible_for(spec, rows, b)} for b in sorted(BUDGETS)}
        eligible[name] = {b: len(ids) for b, ids in offered.items()}
        eligible_models[name] = {b: frozenset(model_id for model_id, row in ranked if id(row) in ids)
                                 for b, ids in offered.items()}
        names[name] = frozenset(model_id for model_id, _ in ranked)
        displays.update((model_id, row.model) for model_id, row in ranked)
        boards[name], spellings[OWN_BOARD.format(name=name)] = board_identities(board_rows(conn, spec))
        # A surface ranked on quality only has no price to take a median of (D-218 clause 1), so it
        # has no entry: the guard reads an absent median as one it cannot compare.
        priced = [row.blended_per_m for row in rows if row.blended_per_m is not None]
        if spec.priced:
            prices[name] = statistics.median(priced) if priced else 0.0
            model_prices[name] = tuple((model_id, row.blended_per_m) for model_id, row in ranked
                                       if row.blended_per_m is not None)
        for row in rows:
            digest.update(_row_digest(row).encode())
    # D-164: a board is published content (W4 serves the standings, D-160). Every row's name, the
    # model it reconciled to and its score, rounded as the output boundary rounds it (D-109), so a
    # board that moves publishes and one that only re-stamps its rows does not.
    other_boards: dict[str, frozenset[BoardRow]] = {}
    for board in declared_boards.uncovered():
        standings = conn.execute(
            "SELECT raw_name, model_id, score FROM scores WHERE source = ? AND benchmark = ? "
            "ORDER BY raw_name, model_id, score", (board.source, board.benchmark)).fetchall()
        digest.update(f"slice:{board.source}:{len(standings)}\n".encode())
        for raw_name, model_id, score in standings:
            digest.update(f"{raw_name}|{model_id}|{round_score(score)}\n".encode())
        other_boards[board.source], spellings[DECLARED_BOARD.format(name=board.source)] = board_identities(
            (raw_name, model_id) for raw_name, model_id, _ in standings)
    # M17-W3: each model's accessibility is served to the phone (W4), so a change publishes.
    accessibility_of = access.served(conn)
    for model_id, accessibility in accessibility_of.items():
        digest.update(f"access:{model_id}:{accessibility}\n".encode())
    return ServingSummary(
        digest=digest.hexdigest(),
        surfaces=surfaces,
        models=names,
        median_price=prices,
        eligible=eligible,
        board=boards,
        boards=other_boards,
        spellings=spellings,
        displays=displays,
        accessible=len(accessibility_of),
        eligible_models=eligible_models,
        model_prices=model_prices,
    )


class UnreadableArtifact(Exception):
    """The artifact is THERE and cannot be read.

    B2, found by a Stage-4.0 security review after a wave review had raised it and it went unfixed:
    `fingerprint_of` returned `None` for three different facts — no artifact, not a database, and
    any error while reading — and `_cycle` treated all three as "first artifact". So the degradation
    guard and the pre-publish baseline check were both SKIPPED and the candidate published
    unconditionally, including one that blinded every surface. The record then said `first
    artifact`, which was untrue.

    A missing artifact is a reason to publish. An unreadable one is a reason to refuse: **if you
    cannot fingerprint what you would replace, you cannot claim the replacement is not worse.**
    """


def fingerprint_of(path: Path) -> ServingSummary | None:
    """The fingerprint of an artifact on disk, or None when there is nothing readable to compare.

    None is not an error and must not be treated as one: the first refresh on a fresh machine has
    no live artifact, and that is a publish rather than a failure.
    """
    if not path.is_file():
        return None  # nothing to compare against; the caller publishes
    try:
        conn = open_readonly(path)
    except sqlite3.Error as exc:
        raise UnreadableArtifact(str(exc)) from exc
    try:
        # `connect` on a URI is LAZY: it succeeds against a file of random bytes and only fails when
        # something reads. So the file is made to prove it is a database before anything is asked
        # about what it would serve — otherwise "it opened" is mistaken for "it is readable", which
        # is the `stat` is not `open` finding this project already paid for once at M7.
        conn.execute("SELECT count(*) FROM sqlite_master").fetchone()
        return serving_summary(conn)
    except sqlite3.Error as exc:
        raise UnreadableArtifact(str(exc)) from exc
    finally:
        conn.close()


def environment_problems(target: Path, *, at: float) -> list[str]:
    """Assumptions this cycle makes about the world, stated as CHECKS. REQ-GRD-003.

    A Stage-4.0 review's phrasing: the lock, the record, the candidate and the artifact all share
    one directory, and today that is the owner-owned repository root — so the classic attacks do
    not apply. **Nothing enforced the assumption.** In a group- or world-writable directory a
    stranger could pre-create the lock and stop every refresh, or pre-seed the status record and
    defeat the staleness signal that is the only thing telling a human the refresh has stopped.

    V3C-51 asks for exactly this shape: validate the environment at startup and refuse, rather than
    assume and continue.
    """
    problems: list[str] = []

    directory = target.parent
    try:
        mode = directory.stat().st_mode
    except OSError as exc:
        problems.append(f"the artifact's directory cannot be inspected: {exc}")
    else:
        if mode & (stat.S_IWGRP | stat.S_IWOTH):
            problems.append(
                f"{directory} is writable by group or others (mode {stat.filemode(mode)}), so the "
                "lock and the status record can be pre-created by somebody else — one stops every "
                "refresh, the other defeats the signal that says a refresh has stopped"
            )

    if not math.isfinite(at):
        problems.append(f"the clock returned {at!r}, which no staleness arithmetic can use")
    elif at <= 0:
        problems.append(f"the clock returned {at!r}, which predates every artifact this can serve")

    return problems


def lock_path(target: Path) -> Path:
    return target.with_name(target.name + ".refresh.lock")


@contextlib.contextmanager
def _hold_lock(target: Path) -> Iterator[bool]:
    """Hold an exclusive lock for one cycle, or yield False if another cycle holds it.

    **`flock`, and the choice removes a class of bug rather than patching one.** The first version
    used `O_CREAT|O_EXCL` plus a pid file plus a staleness age, and a Stage-4.0 security review
    demonstrated that scheme failing in three ways at once: the age rule was joined with `or`, so a
    lock past two hours was reclaimed **from a holder the pid check had just proved alive**; the age
    was measured from acquisition and never refreshed, so any cycle outliving it lost its own lock;
    and release was by PATH with no ownership check, so an evicted cycle deleted the NEW holder's
    lock on the way out, cascading. The comment beside it said the age rule was "the fallback for
    the case the pid cannot answer" — the code applied it unconditionally. That is the
    claim-disagrees-with-code defect this module had already fixed twice in the same milestone.

    Every one of those bugs exists only because the first scheme had to decide, in userspace, when
    a lock was abandoned. `flock` does not: the kernel releases it when the holding process dies,
    for any reason, including SIGKILL and a power cut. So there is no staleness rule to get wrong,
    no pid to parse (and no `OverflowError` from parsing one), and no reclaim path to race.

    The file is deliberately NOT unlinked on release. Unlinking a lock file is its own race — a
    second holder can be waiting on the inode you are about to remove — and an empty lock file
    costs nothing.
    """
    path = lock_path(target)
    handle = os.open(path, os.O_CREAT | os.O_RDWR, 0o644)
    try:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            # Held by someone else. The loser does not WAIT — waiting turns a scheduler into a
            # queue — it reports BUSY and lets the next trigger try.
            yield False
            return
        os.truncate(handle, 0)
        os.write(handle, f"{os.getpid()}\n".encode())
        yield True
    finally:
        os.close(handle)  # releases the flock


def status_path(target: Path) -> Path:
    """Where a cycle records what it did, beside the artifact it was refreshing."""
    return target.with_name(target.name + ".refresh.json")


#: D-240 clause 3, D-243 clause 1 (#552): a source whose last arrival (D-156) is this many days or more
#: before the cycle is named to the owner. Six days is not named.
SILENT_DAYS = 7


def silent_sources(last_ok: Mapping[str, str], at: float, days: int = SILENT_DAYS) -> dict[str, str]:
    """D-243 clause 1 (#552): each source of `last_ok` whose last arrival is `days` days or more before `at`,
    with that arrival as recorded. A stamp that cannot be read, or one more than a day after `at`, is named
    too: an arrival no one can date is never taken for a recent one (fail toward telling the owner)."""
    now = dt.datetime.fromtimestamp(at, tz=dt.UTC)
    silent: dict[str, str] = {}
    for name, stamp in last_ok.items():
        try:
            then = dt.datetime.fromisoformat(stamp)
        except (TypeError, ValueError):
            silent[name] = stamp
            continue
        if then.tzinfo is None:
            then = then.replace(tzinfo=dt.UTC)
        age = (now - then).total_seconds()
        if age >= days * 86400 or age < -86400:
            silent[name] = stamp
    return dict(sorted(silent.items()))


def _listed(record: dict[str, object], key: str) -> list[str]:
    value = record.get(key)
    return [str(item) for item in value] if isinstance(value, list) else []


def _builds(previous: dict[str, object], code: int) -> tuple[str, str]:
    """#198 (seed L.7 for the data): the build that ran this cycle, and the one that made the artifact
    served now. Names and ids are applied when the data is built, so the hosted deploy names the
    release that built what it ships (`scripts/deploy_hosted_engine.sh`)."""
    # #235 R2: a cycle run without APP_BUILD (by hand, or dev code) is `unstamped`; `unknown` stays what a
    # record from before #198 says, the one name a deploy may accept for data whose builder is unnamed.
    built_by = os.environ.get("APP_BUILD", "").strip() or "unstamped"
    if code == EXIT_PUBLISHED:
        return built_by, built_by
    served_before = previous.get("served_built_by")
    return built_by, served_before if isinstance(served_before, str) else "unknown"


def _another_release_built(target: Path) -> bool:
    """#460 (D-225): this cycle runs a release, and the served artifact's record names another builder or
    none. Its candidate is then published even when nothing a user sees changed, so the deploy, which
    refuses data another release built (#198), ships this release's own build of the same data."""
    built_by = os.environ.get("APP_BUILD", "").strip()
    if not built_by.startswith("release-"):
        return False
    return read_status(status_path(target)).get("served_built_by") != built_by


def _forget_removed(*records: dict[str, str] | dict[str, str | None]) -> None:
    """D-249 clause 4: a removed source never arrives again, so its last arrival would be named silent every
    night (D-243); it leaves every per-source record of the cycle."""
    for record in records:
        for removed in REMOVED_SOURCES:
            record.pop(removed, None)


def write_status(target: Path, outcome: RefreshOutcome, code: int, *, at: float) -> Path:
    """Record this cycle. REQ-REF-004.

    Written on EVERY path, including failures and refusals — especially those. A record that only
    exists when things went well cannot distinguish "nothing needed doing" from "this stopped
    running three days ago", and that distinction is the whole point of keeping one (D-129).

    Written to a temp file and renamed, for the same reason the artifact is: a reader that catches
    this mid-write would see truncated JSON and conclude the refresh is broken, which is the
    opposite of what the record is for.
    """
    path = status_path(target)

    # The record must always carry a timestamp `runner` can do arithmetic on. A non-finite clock is
    # refused by `environment_problems` — but the REFUSAL still has to be recorded, and `json.dumps`
    # rejects NaN, so recording the fault would have crashed on the very value it was reporting.
    # The wall clock is substituted and the reason says what was wrong; a record that cannot be
    # written is indistinguishable from a cycle that never ran, which is the one state D-129
    # forbids.
    if not math.isfinite(at):
        at = time.time()

    # W-046: the record was DEPTH-1, so cycle N+1 erased cycle N and the file could not represent
    # "two refusals in a row" — the exact state the plan's §5.2 says the product must not sit in
    # quietly. Rewriting history is not the answer; carrying two counters forward is. A transient
    # refusal also used to vanish within twelve hours, so an owner reading `runner` the next day
    # saw `published` and never learned a refusal had happened.
    # #466, #496: valid JSON that is not an object, or one nested past the recursion limit, is no
    # previous record, as an unreadable file is.
    previous = read_status(path)

    refused_before = previous.get("consecutive_refusals", 0)
    carried = int(refused_before) if isinstance(refused_before, int) else 0
    if code == EXIT_REFUSED:
        consecutive = carried + 1
    elif code in (EXIT_PUBLISHED, EXIT_UNCHANGED):
        consecutive = 0
    else:
        # A FAILED cycle neither refused nor succeeded, so it must not clear the count: refuse,
        # fail, refuse would otherwise never reach two and never escalate.
        consecutive = carried

    last_published = previous.get("last_published_at")
    if code == EXIT_PUBLISHED:
        last_published = at

    built_by, served_built_by = _builds(previous, code)

    # D-156. When each source last ARRIVED in a cycle whose content is what is served -- published,
    # or unchanged because it matched what is served. A refused or failed cycle's arrivals are not
    # served, so they do not count, and a CARRIED source never counts as arriving: its clock keeps
    # running from the last real arrival, or the 30 days would restart every night.
    seen = previous.get("sources_last_ok")
    last_ok = {str(k): str(v) for k, v in seen.items()} if isinstance(seen, dict) else {}
    served = code in (EXIT_PUBLISHED, EXIT_UNCHANGED)
    if served:
        stamp = dt.datetime.fromtimestamp(at, tz=dt.UTC).isoformat(timespec="seconds")
        last_ok.update({name: stamp for name in outcome.arrived})

    # D-156 clause 4, and review MAJOR-2: the record describes what is SERVED, not what this cycle
    # tried. A cycle that is not served leaves the carried set as it was (those rows are still
    # live); an expired source stays listed until it arrives in a served cycle.
    def _stamps_of(key: str) -> dict[str, str | None]:
        value = previous.get(key)
        return {str(k): (v if isinstance(v, str) else None) for k, v in value.items()} \
            if isinstance(value, dict) else {}

    carried_now = dict(outcome.carried) if served else _stamps_of("carried")
    expired_now = {**_stamps_of("expired"), **outcome.expired}
    if served:
        for name in outcome.arrived:
            expired_now.pop(name, None)
    carried_now = {k: v for k, v in carried_now.items() if k not in expired_now}
    _forget_removed(last_ok, carried_now, expired_now)

    payload = {
        "at": at,
        "at_iso": dt.datetime.fromtimestamp(at, tz=dt.UTC).isoformat(),
        "exit_code": code,
        "outcome": {
            EXIT_PUBLISHED: "published",
            EXIT_UNCHANGED: "unchanged",
            EXIT_FAILED: "failed",
            EXIT_REFUSED: "refused",
            EXIT_BUSY: "busy",
        }.get(code, "unknown"),
        "reason": outcome.reason,
        "surfaces_answering": outcome.surfaces,
        "live_fingerprint": outcome.live_fingerprint,
        "candidate_fingerprint": outcome.candidate_fingerprint,
        #: How many cycles IN A ROW have refused. One refusal is an upstream blip; two is a state
        #: the product should not sit in quietly, because the artifact is now a day old while every
        #: surface still claims to be current.
        "consecutive_refusals": consecutive,
        #: When the served artifact was last actually replaced. Cycle age answers "is the refresh
        #: running"; this answers "is what people are reading current", and they diverge exactly
        #: when it matters — a refresh cycling happily and refusing every time.
        "last_published_at": last_published,
        "sources_last_ok": last_ok,
        #: D-243 (#552): the sources whose last arrival is 7 or more days before this cycle, with it;
        #: `scripts/silent_sources.py` reads this for the nightly's one issue to the owner.
        "silent": silent_sources(last_ok, at),
        #: D-156: what this cycle served from the live artifact because its source failed, and
        #: what aged out and dropped. `/health` reads these.
        "carried": carried_now,
        "expired": expired_now,
        #: M16-W4: what THIS cycle found changed in a bundle's layout (not served state: a layout
        #: is observed, and the next cycle observes it again).
        "drift": list(outcome.drift),
        #: D-157 clause 4: what the SERVED artifact derived and could not match. A cycle that is not
        #: served leaves the previous lists, like `carried`.
        "derived": list(outcome.derived) if served else _listed(previous, "derived"),
        "unmatched": list(outcome.unmatched) if served else _listed(previous, "unmatched"),
        #: #39: what this cycle found re-spelled (information; a refused night lists it too).
        "renamed": list(outcome.renamed),
        #: D-253 (#613): what this cycle admitted on a submission board without a ruling (a refused night lists it too).
        "admitted": list(outcome.admitted),
        #: #198: the build that ran this cycle, and the build that made the artifact served now.
        "built_by": built_by,
        "served_built_by": served_built_by,
        #: #426: THIS cycle's seconds a source, `null` for one it started and never finished (a killed build).
        "source_seconds": dict(outcome.source_seconds),
    }
    # UNIQUE scratch, not a shared name. The artifact's candidate has always used `mkstemp` and
    # this used a fixed `<name>.writing` — the same lesson applied once. An independent review
    # produced the interleave: two cycles collided on that one path, one raised FileNotFoundError
    # on the rename, and the record left on disk carried the OTHER cycle's payload.
    handle, raw = tempfile.mkstemp(prefix=path.name + ".", suffix=".writing", dir=path.parent)
    scratch = Path(raw)
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            stream.write(json.dumps(payload, indent=2) + "\n")
        scratch.replace(path)
    except BaseException:
        scratch.unlink(missing_ok=True)
        raise
    return path


def refresh(
    target: Path,
    *,
    build_args: Sequence[str] = (),
    builder: Callable[[list[str]], int] | None = None,
    clock: Callable[[], float] | None = None,
    fetch_epoch: Callable[[Path], object] | None = None,
) -> tuple[RefreshOutcome, int]:
    """Run one cycle against `target`. Returns the outcome and the process exit code.

    **`builder` defaults to None and is resolved HERE, not in the signature.** Writing
    `builder: Callable = build_main` binds the module attribute at DEFINITION time, so patching
    `refresh.build_main` has no effect and a test that believes it injected a fake runs the real
    build against the real network.

    This project has now found that defect four times: a `sources` default argument, the identical
    bug written into `_ingest_bundles` twenty minutes after fixing it, a `boards` parameter that
    existed and never reached its caller — and this one, written into the module whose docstring
    claimed the parameter was "read at CALL time" while the code bound it at definition time. The
    claim and the code disagreed in the same sentence. Caught by this module's own CLI tests, which
    took twelve seconds because they were running the real build.
    """
    builder = build_main if builder is None else builder
    clock = time.time if clock is None else clock

    def record(outcome: RefreshOutcome, code: int) -> tuple[RefreshOutcome, int]:
        write_status(target, outcome, code, at=clock())
        return outcome, code

    try:
        problems = environment_problems(target, at=clock())
        if problems:
            return record(
                RefreshOutcome(
                    published=False,
                    reason="the environment this cycle runs in is not one it can trust — "
                    + "; ".join(problems),
                    live_fingerprint=None,
                    candidate_fingerprint="",
                    surfaces=0,
                ),
                EXIT_FAILED,
            )

        with _hold_lock(target) as held:
            if not held:
                # M1: this used to write a FULL record — from a cycle that does not hold the lock.
                # An overlapping trigger therefore overwrote a refusal, reset the counter plan §5.2
                # exists for, and wrote an outcome the map did not name, so `runner`'s busy branch
                # was dead code and execution fell through to an implicit exit 0 = PASS.
                #
                # A cycle that did nothing has nothing to record. The previous record stands.
                return (
                    RefreshOutcome(
                        published=False,
                        reason="another refresh cycle is already running; this trigger did "
                        "nothing and the live artifact is untouched",
                        live_fingerprint=None,
                        candidate_fingerprint="",
                        surfaces=0,
                    ),
                    EXIT_BUSY,
                )
            _sweep_stale_scratch(target)
            return _cycle(target, build_args, builder, record, fetch_epoch)
    except BaseException as exc:
        # B1, found by an independent review: `record()` was reachable only from the four `return`
        # sites INSIDE the try, so a builder that raised wrote no record at all — and the previous
        # record survived, saying `published` with its own old timestamp. `runner` then printed
        # "outcome: published, last cycle: minutes ago" and exited 0. **A refresh crashing on every
        # cycle read as healthy**, which is precisely what D-129 forbids: silence reported as
        # success. This function's own docstring claimed "written on EVERY path"; the claim and the
        # code disagreed.
        #
        # `BaseException` deliberately, matching `build.py`: whatever kills this cycle, the record
        # must say so before it goes. The exception is then re-raised unchanged — recording is not
        # handling.
        record(
            RefreshOutcome(
                published=False,
                reason=f"the cycle crashed: {type(exc).__name__}: {exc}; "
                "the live artifact is untouched",
                live_fingerprint=None,
                candidate_fingerprint="",
                surfaces=0,
            ),
            EXIT_FAILED,
        )
        raise


def _reason_to_refuse(
    target: Path, live: ServingSummary | None, fresh: ServingSummary,
    baseline: ServingSummary | None = None, candidate: Path | None = None,
) -> str | None:
    """Why this candidate must not be published, or None if it may be.

    Extracted from `_cycle` when the complexity gate fired at eleven. Keeping it inline would have
    meant a `# noqa`, and the two checks it holds are the two the whole milestone is about — the
    last place to make a reviewer work harder.

    Both are skipped when there is no live artifact, and that is correct: a first artifact cannot
    be worse than one that does not exist. It is NOT skipped when the live artifact is unreadable —
    that raises before this is called (B2).

    `baseline` is what the candidate is judged against: the live artifact, or -- on a night a
    source expired -- the live artifact without that source's rows (D-156 clause 3). The re-read
    below still compares with the LIVE digest; the baseline is a judgement, not a file.
    """
    # #57 (D-173 clause 4): the bounds the engine checks when it starts, on the candidate, before
    # anything else and on a first artifact too -- one past a bound would stop the next restart.
    past = egress_problems(candidate, bounds_from_env()) if candidate is not None else []
    if past:
        return "refused: the candidate is past a bound the engine serves under — " + "; ".join(past)
    if live is None:
        return None
    baseline = live if baseline is None else baseline

    worse = degradations(baseline, fresh)
    if worse:
        return "refused: the candidate is worse than what is being served — " + "; ".join(worse)

    suspicious = upward_anomalies(live, fresh, baseline)
    if suspicious:
        return (
            "refused: the candidate improved in a way ordinary upstream movement does not "
            "produce — " + "; ".join(suspicious)
        )

    return _replaced_underneath(target, live)


def _why_unchanged(target: Path, candidate: Path, same: bool) -> str | None:
    """Why a cycle whose candidate matches the served fingerprint publishes nothing, or None when it
    publishes: content that moved, or a D-225 republish of a release's own build.

    #467 (D-227): a republish still answers to the bounds its own engine checks when it starts. A
    release that lowered one keeps the older artifact serving: unchanged, not counted as a refusal."""
    if not same:
        return None
    if not _another_release_built(target):
        return "nothing a user would notice changed"
    past = egress_problems(candidate, bounds_from_env())
    if past:
        return (
            "unchanged content, not republished: the candidate is past a bound the engine serves under — "
            + "; ".join(past)
        )
    return None


def _replaced_underneath(target: Path, live: ServingSummary) -> str | None:
    """RE-READ the baseline immediately before publishing. The decision to publish was made against
    the artifact as it was when this cycle started, and a hand-run `build.py` can replace it in
    between — a review demonstrated a score of 95.0 published mid-cycle and then overwritten by
    this cycle's candidate, whose comparison had been against the pre-build artifact. The lock
    stops two REFRESHES; it cannot stop a person. D-226: a D-225 republish runs this too."""
    try:
        current = fingerprint_of(target)
    except UnreadableArtifact:
        current = None
    if current is None or current.digest != live.digest:
        return (
            "the live artifact changed while this cycle was building; refusing rather than "
            "publishing over a decision made against an artifact that is gone"
        )
    return None


def _read_last_ok(target: Path) -> dict[str, str]:
    """The per-source arrival record from this artifact's previous cycle (D-156)."""
    seen = read_status(status_path(target)).get("sources_last_ok")
    if isinstance(seen, dict):
        return {str(k): str(v) for k, v in seen.items()}
    return {}


def _read_build_sources(
    path: Path | None,
) -> tuple[tuple[str, ...], dict[str, str | None], dict[str, str | None]]:
    """(arrived, carried, expired) exactly as the build reported them; empty when it said nothing.

    Empty is the safe reading: no arrival moves a clock, and no loss is excused."""
    data: object = None
    if path is not None:
        with contextlib.suppress(OSError, ValueError):
            data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        return (), {}, {}
    raw_since = data.get("since")
    since: dict[str, object] = raw_since if isinstance(raw_since, dict) else {}

    def stamped(key: str) -> dict[str, str | None]:
        names = data.get(key)
        if not isinstance(names, dict):
            return {}
        return {str(n): (v if isinstance(v := since.get(n), str) else None) for n in names}

    raw_arrived = data.get("arrived")
    arrived = raw_arrived if isinstance(raw_arrived, list) else []
    return tuple(str(a) for a in arrived), stamped("carried"), stamped("expired")


def _read_build_list(path: Path | None, key: str) -> tuple[str, ...]:
    """One of the build report's lists (M16-W4: `drift`, `derived`, `unmatched`); empty when the
    build said nothing."""
    data: object = None
    if path is not None:
        with contextlib.suppress(OSError, ValueError):
            data = json.loads(path.read_text(encoding="utf-8"))
    items = data.get(key) if isinstance(data, dict) else None
    return tuple(str(item) for item in items) if isinstance(items, list) else ()


def still_registered(conn: sqlite3.Connection, model_id: str, today: dt.date) -> bool:
    """Whether the registry would still register a derived model from the rows left: a score with a price, or a
    score row dated inside the score-only window (D-258, superseding D-157 clause 2's price AND score)."""
    dates = [row[0] for row in conn.execute("SELECT run_date FROM scores WHERE model_id = ?", (model_id,))]
    if not dates:
        return False
    priced = conn.execute("SELECT 1 FROM pricing WHERE model_id = ? LIMIT 1", (model_id,)).fetchone()
    return priced is not None or any(recent(run_date, today) for run_date in dates)


def _served_without(target: Path, sources: set[str]) -> ServingSummary:
    """What the live artifact would serve with `sources`' rows gone: the baseline on an expiry night.

    D-156 clause 3: an expired source's surfaces drop, and the refresh publishes the rest instead
    of refusing -- but it "still refuses every other blinding". Excusing whole SURFACES broke the
    second half (M16-W3 re-review MAJOR-1): one expired secondary source lifted D-128 from the
    fresh primary source beside it. Judging the candidate against the live artifact minus the
    expired rows excuses exactly the loss those rows account for, on every guard -- the count, the
    budget axis and the median price (the last was refusing a legitimate expiry night).

    Built in memory from a read-only copy: the served file is never written (INV-23).
    """
    live = open_readonly(target)
    scratch = sqlite3.connect(":memory:")
    try:
        live.backup(scratch)
    finally:
        live.close()
    try:
        marks = ",".join("?" * len(sources))
        # Every table a source's rows live in (#41: this was a third copy of the list, and missed
        # `access`); one the live artifact predates has nothing to drop.
        present = {row[0] for row in scratch.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
        # The derived models the expired rows linked (the M19-W1 Tester's M5 and K1). D-258 registers
        # a derived model only while it has a score and a price or a recent row, so a build without the source leaves
        # unlinked each one it alone priced or scored. Kept linked here, their board rows read as lost
        # and new (D-179) and their accessibility values as lost (D-173 clause 3). Only these move:
        # every other link stays as the live artifact made it.
        curated = {rule.canonical_id for rule in MODEL_RULES}
        touched = {
            model_id for table in ("scores", "pricing") if table in present
            for (model_id,) in scratch.execute(
                f"SELECT DISTINCT model_id FROM {table} WHERE model_id IS NOT NULL AND source IN ({marks})",  # noqa: S608
                tuple(sources))
        } - curated
        for table in (t for t in CARRY_TABLES if t in present):
            scratch.execute(
                f"DELETE FROM {table} WHERE source IN ({marks})", tuple(sources))  # noqa: S608
        today = dt.datetime.now(tz=dt.UTC).date()
        # The carried tables that link a row to a model (`model_facts` keys a source's name and links none).
        linking = [t for t in CARRY_TABLES if t in present
                   and "model_id" in {row[1] for row in scratch.execute(f"PRAGMA table_info({t})")}]
        for model_id in sorted(touched):
            if still_registered(scratch, model_id, today):
                continue
            for table in linking:
                scratch.execute(f"UPDATE {table} SET model_id = NULL WHERE model_id = ?", (model_id,))  # noqa: S608
            scratch.execute("DELETE FROM models WHERE id = ?", (model_id,))
        # The ranking reads prices from `px_median`, which the build DERIVES from `pricing`; left
        # alone, an expired price feed would still price the baseline.
        build_price_medians(scratch)
        return serving_summary(scratch)
    finally:
        scratch.close()


def _fetched_epoch(
    target: Path, build_args: Sequence[str], fetch_epoch: Callable[[Path], object] | None
) -> tuple[Path | None, list[str]]:
    """D-158: fetch the Epoch bundle into scratch beside the artifact, unless the owner supplied one.

    A fetch that fails, or a bundle `epoch_bundle.unpack` refuses, returns None: the build then has
    no bundle, and the boards carry (D-156) exactly as they did when nobody downloaded it. The
    reason goes to stderr, which is the cycle's log. Returns the scratch directory (the caller
    removes it) and the build arguments that name it."""
    if fetch_epoch is None or "--epoch-dir" in build_args:
        return None, []
    scratch = Path(tempfile.mkdtemp(prefix=f"{target.name}.", suffix=".epoch", dir=target.parent))
    try:
        fetch_epoch(scratch)
    except Exception as exc:
        # ANY failure of the fetch is a failed source (security pass F1): one upstream's bytes
        # must never stop every other source's night. D-158 clause 3.
        shutil.rmtree(scratch, ignore_errors=True)
        print(f"epoch bundle not fetched, its boards carry: {type(exc).__name__}: {exc}",
              file=sys.stderr)
        return None, []
    except BaseException:
        shutil.rmtree(scratch, ignore_errors=True)  # an interrupt still propagates, clean (F2)
        raise
    return scratch, ["--epoch-dir", str(scratch)]


#: A cycle's scratch older than this is from a cycle that died: the engine kills one at 30 minutes.
STALE_SCRATCH_S = 86400.0


def _sweep_stale_scratch(target: Path, *, now: float | None = None) -> list[Path]:
    """Remove what a KILLED cycle left beside the artifact (W-124, security pass F2): candidates,
    build reports, arrival records and unpacked bundles, a day old or more; and (#146) a record's
    `.writing` scratch and the journal SQLite keeps beside a candidate it was writing. Called under
    the lock, so no live cycle's scratch is ever this old; a sibling's minutes-old file is never
    touched."""
    clock = time.time() if now is None else now
    swept: list[Path] = []
    for suffix in ("candidate", "candidate-journal", "sources", "last-ok", "epoch", "writing"):
        for path in target.parent.glob(f"{target.name}.*.{suffix}"):
            try:
                if clock - path.stat().st_mtime < STALE_SCRATCH_S:
                    continue
                if path.is_dir() and not path.is_symlink():
                    shutil.rmtree(path)
                else:
                    path.unlink()
            except OSError:
                continue
            swept.append(path)
    return swept


def _discard(scratch: Path | None) -> None:
    if scratch is not None:
        shutil.rmtree(scratch, ignore_errors=True)


class _CycleClock:
    """When this process's cycle alarm fires (monotonic), set by `_Limits`, or None outside `main`."""

    ends: float | None = None


def _cycle_deadline() -> float | None:
    return _CycleClock.ends


def build_in_child(argv: list[str], *, limit: float = BUILD_LIMIT_SECONDS,
                   command: Sequence[str] | None = None) -> int:
    """Run the build as a child of this cycle and return its exit code, or `EXIT_BUILD_KILLED` once it passes
    `limit` (#426). The child stays in the cycle's process group, so the engine's kill of the group takes it
    too; its stdout goes to this process's stderr, since this cycle's stdout carries only its outcome.

    #453: the child is started with `-B -P -m`, as every other child is, so a planted `app/` in the working
    directory never runs. The cycle's clocks reach it: it is killed two minutes before the cycle's own alarm,
    whichever comes first, so the cycle always outlives it and writes why; and it is handed the seconds left
    of the fetch budget (`--fetch-seconds`), which its own process would otherwise not know."""
    now = time.monotonic()
    deadline = _cycle_deadline()
    if deadline is not None:
        limit = min(limit, deadline - (CYCLE_LIMIT_SECONDS - BUILD_LIMIT_SECONDS) - now)
    fetch_ends = cycle_ends()
    budget = ["--fetch-seconds", f"{max(0.0, fetch_ends - now):.1f}"] if fetch_ends is not None else []
    argv_full = [*(command or [sys.executable, "-B", "-P", "-m", "app.workflows.build"]), *argv, *budget]
    out = sys.stderr.fileno() if _has_fileno(sys.stderr) else None
    proc = subprocess.Popen(argv_full, stdout=out)  # noqa: S603 -- our own interpreter and module, no shell
    try:
        return proc.wait(timeout=limit)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait()
        return EXIT_BUILD_KILLED


def _has_fileno(stream: object) -> bool:
    try:
        stream.fileno()  # type: ignore[attr-defined]
    except (AttributeError, OSError, ValueError):
        return False
    return True


def _read_progress(path: Path) -> dict[str, float | None]:
    """Each source's seconds from the build's progress lines, `None` for one started and not finished."""
    started: dict[str, float] = {}
    seconds: dict[str, float | None] = {}
    try:
        text = path.read_text(encoding="utf-8")
    except OSError:
        return {}
    for line in text.splitlines():
        parts = line.split("\t")
        if len(parts) != 3:
            continue
        event, name, stamp = parts
        try:
            at = float(stamp)
        except ValueError:
            continue
        if not math.isfinite(at):  # #453 R2: `float()` reads `nan` and `inf`
            continue
        if event == "start":
            started[name] = at
            seconds[name] = None
        elif event == "done" and name in started:
            seconds[name] = round(at - started[name], 1)
    return seconds


def _unbuilt(
    code: int, timings: dict[str, float | None], live: ServingSummary | None, expired: dict[str, str | None],
    drift: tuple[str, ...], derived: tuple[str, ...], unmatched: tuple[str, ...],
) -> RefreshOutcome:
    """A night whose build did not finish: killed at its limit (#426), or failed with its own code."""
    if code == EXIT_BUILD_KILLED:
        return _killed_build(timings, live)
    return RefreshOutcome(
        published=False,
        reason=f"the candidate could not be built (build exit {code}); the live artifact is untouched",
        live_fingerprint=live.digest if live else None,
        candidate_fingerprint="",
        surfaces=0,
        expired=expired,  # a REQUIRED source's expiry fails the build; still recorded
        drift=drift,
        derived=derived,
        unmatched=unmatched,
    )


def _killed_build(timings: dict[str, float | None], live: ServingSummary | None) -> RefreshOutcome:
    """A night whose build passed `BUILD_LIMIT_SECONDS`: the sources it started and never finished (#426)."""
    open_sources = [name for name, seconds in timings.items() if seconds is None]
    where = f" while reading {', '.join(open_sources)}" if open_sources else ""
    return RefreshOutcome(
        published=False,
        reason=f"the build passed its limit of {BUILD_LIMIT_SECONDS / 60:.0f} minutes and was "
        f"killed{where}; the live artifact is untouched (#426)",
        live_fingerprint=live.digest if live else None,
        candidate_fingerprint="",
        surfaces=0,
    )


def _with_timings(
    record: Callable[[RefreshOutcome, int], tuple[RefreshOutcome, int]], timings: dict[str, float | None]
) -> Callable[[RefreshOutcome, int], tuple[RefreshOutcome, int]]:
    def recorded(outcome: RefreshOutcome, code: int) -> tuple[RefreshOutcome, int]:
        return record(dataclasses.replace(outcome, source_seconds=timings), code)
    return recorded


def _cycle(
    target: Path,
    build_args: Sequence[str],
    builder: Callable[[list[str]], int],
    record: Callable[[RefreshOutcome, int], tuple[RefreshOutcome, int]],
    fetch_epoch: Callable[[Path], object] | None = None,
) -> tuple[RefreshOutcome, int]:
    """The cycle itself. Split out so `refresh` can record a crash around ALL of it, including the
    live-artifact read and the workspace creation, both of which used to sit outside the guard."""
    try:
        live = fingerprint_of(target)
    except UnreadableArtifact as exc:
        return record(
            RefreshOutcome(
                published=False,
                reason=f"the live artifact is present and unreadable ({exc}); refusing rather "
                "than publishing over something this cycle cannot compare against",
                live_fingerprint=None,
                candidate_fingerprint="",
                surfaces=0,
            ),
            EXIT_FAILED,
        )

    # The candidate is built NEXT TO the live artifact, because publishing is an atomic rename and
    # a rename is only atomic within one filesystem. A candidate in the system temp directory would
    # publish by COPY on a machine where /tmp is a different mount, and a copy is exactly the
    # partially-written artifact every guard in `build.py` exists to prevent.
    handle, raw = tempfile.mkstemp(prefix=f"{target.name}.", suffix=".candidate", dir=target.parent)
    os.close(handle)
    candidate = Path(raw)
    candidate.unlink(missing_ok=True)  # sqlite creates it; mkstemp only reserved the name

    # D-156: the build falls back on the live artifact for any source that fails, judged by the
    # per-source arrival record. Handed over as a file because the build is a separate entry point.
    last_ok = _read_last_ok(target)
    carry_args: list[str] = []
    record_file: Path | None = None
    handle, raw_report = tempfile.mkstemp(prefix=f"{target.name}.", suffix=".sources",
                                          dir=target.parent)
    os.close(handle)
    report_file = Path(raw_report)
    handle, raw_progress = tempfile.mkstemp(prefix=f"{target.name}.", suffix=".progress", dir=target.parent)
    os.close(handle)
    progress_file = Path(raw_progress)
    carry_args = ["--report-out", str(report_file), "--progress-out", str(progress_file)]
    if target.is_file():
        handle, raw_record = tempfile.mkstemp(prefix=f"{target.name}.", suffix=".last-ok",
                                              dir=target.parent)
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            json.dump(last_ok, stream)
        record_file = Path(raw_record)
        carry_args += ["--carry-from", str(target), "--last-ok", str(record_file)]

    epoch_dir: Path | None = None
    try:
        epoch_dir, epoch_args = _fetched_epoch(target, build_args, fetch_epoch)
        # The build prints its own report to stdout, and this function prints ITS outcome there
        # too — so an unattended caller reading stdout got two JSON documents concatenated and
        # could parse neither. Measured, not imagined: the first real CLI run produced
        # `JSONDecodeError: Extra data: line 115`.
        #
        # The build's report is diagnostics and belongs in the log; the refresh outcome is the
        # RESULT and belongs on stdout alone. Redirecting rather than discarding keeps both.
        with contextlib.redirect_stdout(sys.stderr):
            code = builder(["--db", str(candidate), *build_args, *epoch_args, *carry_args])
        timings = _read_progress(progress_file)
        record = _with_timings(record, timings)
        arrived, carried, expired = _read_build_sources(report_file)
        drift = _read_build_list(report_file, "drift")
        derived = _read_build_list(report_file, "derived")
        unmatched = _read_build_list(report_file, "unmatched")
        if code not in (0, 3):  # 3 = an optional source is blind and said so (D-121)
            return record(_unbuilt(code, timings, live, expired, drift, derived, unmatched), EXIT_FAILED)

        try:
            fresh = fingerprint_of(candidate)
        except UnreadableArtifact:
            fresh = None
        if fresh is None:
            outcome = RefreshOutcome(
                published=False,
                reason="the candidate built but cannot be read back; the live artifact is untouched",
                live_fingerprint=live.digest if live else None,
                candidate_fingerprint="",
                surfaces=0,
            )
            return record(outcome, EXIT_FAILED)
        # D-228 (#475): a re-spelling the owner accepted is judged as the rows it was. The digest stays.
        fresh = respelled(fresh, live, load_accepted_respellings())
        # D-251 (#605): an addition the owner accepted, name by name, is not counted as growth; D-253 (#613): nor is a
        # submission board's arrival, computed. The digest stays.
        computed = arrivals(fresh, live, submission_surfaces())
        fresh = added(fresh, live, merged_additions(load_accepted_additions(), computed))
        # D-258 (#642): a row the registry newly links is the row it was, not a row lost and a row new.
        fresh = relinked(fresh, live)
        admitted = tuple(f"{raw} on {OWN_BOARD.format(name=name)}"
                         for name, names in sorted(computed.items()) for raw in sorted(names))

        baseline = _served_without(target, set(expired)) if expired and live else live
        renamed = tuple(display_changes(live, fresh) + board_respellings(live, fresh)) if live is not None else ()

        same = live is not None and fresh.digest == live.digest
        quiet = _why_unchanged(target, candidate, same)
        if quiet is not None:
            return record(
                RefreshOutcome(
                    published=False,
                    reason=quiet,
                    live_fingerprint=fresh.digest,  # `quiet` implies `same`: the served digest
                    candidate_fingerprint=fresh.digest,
                    surfaces=fresh.answering,
                    arrived=arrived,
                    carried=carried,
                    expired=expired,
                    drift=drift,
                    derived=derived,
                    unmatched=unmatched,
                ),
                EXIT_UNCHANGED,
            )

        # #230: computed once, so a published night and a refused one report the same figure.
        largest = largest_board_change(live, fresh, baseline) if live is not None else None
        # D-225 clause 2, amended by D-226 and D-227: on `same` nothing a user sees changed, so only the
        # bounds above and the re-read of the live artifact run, never the refusals that compare content.
        refusal = (_replaced_underneath(target, live) if same and live is not None
                   else _reason_to_refuse(target, live, fresh, baseline, candidate))
        if refusal is not None:
            return record(
                RefreshOutcome(
                    published=False,
                    reason=refusal,
                    live_fingerprint=live.digest if live else None,
                    candidate_fingerprint=fresh.digest,
                    surfaces=fresh.answering,
                    carried=carried,
                    expired=expired,
                    drift=drift,
                    derived=derived,
                    unmatched=unmatched,
                    renamed=renamed,
                    admitted=admitted,
                    largest_board_change=largest,
                ),
                EXIT_REFUSED,
            )

        # RE-READ the baseline immediately before publishing. The degradation decision was made
        # against the artifact as it was when this cycle started, and a hand-run `build.py` can
        # replace it in between — an independent review demonstrated exactly that, with a score of
        # 95.0 published mid-cycle and then overwritten by this cycle's 80.0 candidate, whose
        # comparison had been against the pre-build 74.5. The lock stops two REFRESHES; it cannot
        # stop a human, and a human is who runs `build.py`.
        try:
            candidate.replace(target)
        except OSError as exc:
            return record(
                RefreshOutcome(
                    published=False,
                    reason=f"the candidate could not be published: {exc}; "
                    "the live artifact is untouched",
                    live_fingerprint=live.digest if live else None,
                    candidate_fingerprint=fresh.digest,
                    surfaces=fresh.answering,
                ),
                EXIT_FAILED,
            )

        return record(
            RefreshOutcome(
                published=True,
                reason="first artifact" if live is None else (
                    "unchanged content, republished as this release's own build (D-225)" if same
                    else "the served content changed"
                ),
                live_fingerprint=live.digest if live else None,
                candidate_fingerprint=fresh.digest,
                surfaces=fresh.answering,
                arrived=arrived,
                carried=carried,
                expired=expired,
                drift=drift,
                derived=derived,
                unmatched=unmatched,
                renamed=renamed,
                admitted=admitted,
                largest_board_change=largest,
            ),
            EXIT_PUBLISHED,
        )
    finally:
        # Whatever happened, the candidate does not survive this function. It is either the live
        # artifact now or it is gone; a `.candidate` file left on disk is litter that the next
        # cycle cannot tell from a live sibling's work.
        candidate.unlink(missing_ok=True)
        report_file.unlink(missing_ok=True)
        progress_file.unlink(missing_ok=True)
        if record_file is not None:
            record_file.unlink(missing_ok=True)
        _discard(epoch_dir)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m app.workflows.refresh",
        description="Build a candidate artifact and publish it only if what is served changed.",
    )
    parser.add_argument("--db", default="advisor.db", help="the live artifact to refresh")
    parser.add_argument("--plans", help="passed through to the build")
    parser.add_argument("--rosters", help="passed through to the build")
    parser.add_argument("--epoch-dir", help="passed through to the build")
    parser.add_argument(
        "--fetch-epoch",
        action="store_true",
        help="fetch the Epoch bundle into scratch for this cycle (D-158); --epoch-dir wins",
    )
    args = parser.parse_args(argv)

    passthrough: list[str] = []
    for flag, value in (
        ("--plans", args.plans),
        ("--rosters", args.rosters),
        ("--epoch-dir", args.epoch_dir),
    ):
        if value:
            passthrough += [flag, value]

    limits = _Limits(CYCLE_LIMIT_SECONDS, PARENT_POLL_SECONDS)
    try:
        with cycle_budget(FETCH_BUDGET_SECONDS):
            # #426: the production night builds in a child it can kill on its own clock (`build_in_child`).
            outcome, code = refresh(
                Path(args.db), build_args=passthrough, builder=build_in_child,
                fetch_epoch=epoch_bundle.fetch_bundle if args.fetch_epoch else None,
            )
    except BaseException as exc:
        # The cycle records its own crash and re-raises, so without this the interpreter exits 1 —
        # and 1 is EXIT_UNCHANGED, which this command's own documentation calls "a RESULT, not a
        # failure". A scheduler reading exit codes would have been told nothing happened.
        print(json.dumps({"published": False, "reason": f"crashed: {type(exc).__name__}: {exc}"}))
        return EXIT_FAILED
    finally:
        limits.close()
    print(outcome.as_json())
    return code


if __name__ == "__main__":
    sys.exit(main())
