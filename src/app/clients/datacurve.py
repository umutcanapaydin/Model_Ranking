"""DeepSWE from Datacurve's own leaderboard: client + parser (REQ-SRC-012, D-216).

It replaces Epoch's copy of the board (`epoch_deepswe_external`), which publishes no licence (#265). Datacurve's site
loads its leaderboard as one JSON file (`/artifacts/<version>/leaderboard-live.json`, DeepSWE v1.1 on 2026-11-10);
each night the client reads the path the page names and takes the newest version, never one older than
`VERSION_FLOOR` (D-250). The file holds one row a configuration, with its model,
harness, stated `reasoning_effort` and Pass@1. It is public, so no token is read or sent, and it publishes no licence:
its numbers are used under D-215, attributed to Datacurve with its link.

A row keeps the effort Datacurve states; a row that states none ran at its model's default and stands at `high`, the
surface's level (D-194 clause 1), as the leaderboard itself labels Gemini 3.1 Pro's default run. The list gathers jobs
of several dates and names none per row; it names its newest job (`latest_job.finished_at`). Every row carries that
date (#651, D-265): no row ran after it, so it is the board's newest evidence, which D-259 and D-260 judge. A file
whose newest job carries no readable date leaves the rows undated, as before, never dated by guess.

There is no fallback. On a night the site fails, answers with something that is not the board, or redirects off its
host, the source fails, and the refresh carries the previous night's rows (D-156), as for every source (the owner's
ruling of 2026-10-21).
"""

from __future__ import annotations

import datetime as dt
import json
import math
import re
from typing import Any

from app.clients.protocols import SourceError, fetch_bounded
from app.workflows.schema import EFFORT_LEVELS, ScoreRow

SOURCE_NAME = "datacurve_deepswe"
BENCHMARK = "DeepSWE"
METRIC = "% resolved"
SITE_URL = "https://deepswe.datacurve.ai/"
#: D-250 clause 3: the newest leaderboard the page loads, never a version older than the last read by hand.
VERSION_FLOOR = (1, 1)
_TIMEOUT_S = 60.0
#: The leaderboard path the page loads, as its HTML names it. Each part is at most six digits: a longer one is no
#: real version, and past 4,300 digits `int` raises a `ValueError` the build does not catch (the security delta's M24).
_LEADERBOARD_PATH = re.compile(r"/artifacts/v(\d{1,6}(?:\.\d{1,6}){0,3})/leaderboard-live\.json")
#: The benchmark a leaderboard row must name.
_LEADERBOARD_SOURCE = "deep-swe"
#: D-216 clause 3: a row that states no effort ran at its model's default and stands at `agentic-coding`'s level.
DEFAULT_EFFORT = "high"
#: #651: the newest job's finish time, an ISO 8601 UTC timestamp (`2026-09-01T07:35:13Z`); its day dates the board.
_JOB_TIME = re.compile(r"(\d{4}-\d{2}-\d{2})T(?:[01]\d|2[0-3]):[0-5]\d:[0-5]\d(?:\.\d{1,6})?(?:Z|[+-](?:[01]\d|2[0-3]):[0-5]\d)")


def leaderboard_url(version: tuple[int, ...]) -> str:
    """The leaderboard file of one version, on the site's own host."""
    return f"https://deepswe.datacurve.ai/artifacts/v{'.'.join(map(str, version))}/leaderboard-live.json"


def newest_leaderboard(page: str, *, source: str = SOURCE_NAME) -> tuple[int, ...]:
    """The newest leaderboard version the page loads, never older than the floor (D-250 clause 3)."""
    named = {tuple(int(part) for part in found.split(".")) for found in _LEADERBOARD_PATH.findall(page)}
    usable = [version for version in named if version >= VERSION_FLOOR]
    if not usable:
        msg = f"{source}: the page loads no leaderboard at or past v{'.'.join(map(str, VERSION_FLOOR))}"
        raise SourceError(msg)
    return max(usable)


class DatacurveClient:
    """Production RawSource for Datacurve's DeepSWE leaderboard (D-001, D-250): the page, then the one public file
    it loads, both from the site's own host."""

    name = SOURCE_NAME
    url = SITE_URL
    hosts: tuple[str, ...] = ("deepswe.datacurve.ai",)

    def fetch_raw(self) -> str:
        page = fetch_bounded(SITE_URL, self.name, _TIMEOUT_S, hosts=self.hosts)
        version = newest_leaderboard(page, source=self.name)
        return fetch_bounded(leaderboard_url(version), self.name, _TIMEOUT_S, hosts=self.hosts)


def parse_datacurve(raw: str, *, source: str = SOURCE_NAME) -> tuple[list[ScoreRow], int]:
    """Parse the leaderboard into one row a configuration; returns (rows, skipped).

    A row that is not a usable DeepSWE score is skipped and counted; a file that is not the board fails the source.
    """
    try:
        board: Any = json.loads(raw)
    except (ValueError, RecursionError) as exc:  # #411: a 4,300-digit integer, deep nesting
        msg = f"{source}: the leaderboard is not valid JSON: {exc}"
        raise SourceError(msg) from exc
    entries = board.get("rows") if isinstance(board, dict) else None
    if not isinstance(entries, list) or not entries:
        msg = f"{source}: the leaderboard holds no rows"
        raise SourceError(msg)
    board_date = _newest_job_date(board)
    best: dict[tuple[str, str, str], ScoreRow] = {}
    skipped = 0
    for entry in entries:
        row = _row(entry, source, board_date)
        if row is None:
            skipped += 1
            continue
        key = (row.raw_name, row.harness, row.effort or "")
        if key in best:
            skipped += 1
            if row.score <= best[key].score:
                continue
        best[key] = row
    return list(best.values()), skipped


def _newest_job_date(board: dict[str, Any]) -> str | None:
    """The day the leaderboard's newest job finished (#651), or `None` when the file names none it can read."""
    job = board.get("latest_job")
    finished = job.get("finished_at") if isinstance(job, dict) else None
    if not isinstance(finished, str) or len(finished) > 40 or not (found := _JOB_TIME.fullmatch(finished)):
        return None
    # The whole instant, not its date prefix: a time of day that is no instant (`99:99:99`) dates nothing, the day is
    # the instant's day in UTC, and a day after today dates nothing either -- a board dated in the future would never
    # age out of its family (the release Security delta 2026-12-18f's M40).
    try:
        finished_at = dt.datetime.fromisoformat(found.group(0).replace("Z", "+00:00"))
        # An instant whose UTC day leaves the calendar (`0001-01-01T00:00:00+23:59`) overflows: undated, never an
        # error out of the parser, which would end the whole night's build (the re-verify 2026-12-18f's M41).
        day = finished_at.astimezone(dt.UTC).date()
    except (ValueError, OverflowError):
        return None
    return day.isoformat() if day <= dt.datetime.now(dt.UTC).date() else None


def _row(entry: object, source: str, board_date: str | None = None) -> ScoreRow | None:
    if not isinstance(entry, dict) or entry.get("source") != _LEADERBOARD_SOURCE:
        return None
    model, harness, mean = entry.get("model"), entry.get("harness"), entry.get("pass_at_1")
    if not isinstance(model, str) or not model.strip() or not isinstance(harness, str) or not harness.strip():
        return None
    if not isinstance(mean, int | float) or isinstance(mean, bool) or not math.isfinite(mean) or not 0 <= mean <= 1:
        return None
    stated = entry.get("reasoning_effort")
    effort = DEFAULT_EFFORT if stated is None else stated if stated in EFFORT_LEVELS else None
    if effort is None:
        return None
    return ScoreRow(
        raw_name=model.strip(),
        benchmark=BENCHMARK,
        metric=METRIC,
        score=float(mean) * 100.0,
        harness=harness.strip(),
        run_date=board_date,
        cost_total=None,
        source=source,
        source_url=SITE_URL,
        effort=effort,
    )
