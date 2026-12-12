"""The release Tester's delta round 2026-12-12 on #642 (D-258): what the author's tests left unpinned.

Two faults stayed green against the author's files: `recent` with its upper bound removed, and the night's call to
`relinked` (the unit tests drive the function, none drives the cycle).
"""

from __future__ import annotations

import datetime as dt
import sqlite3
from pathlib import Path

import pytest

from app.workflows import refresh
from app.workflows.registry import reconcile

from .test_model_age_642 import TODAY, _conn, _registered
from .test_refresh_board_ids import SLICE, _boards


@pytest.mark.parametrize(("ahead", "registers"), [(1, True), (2, False)])
def test_a_row_dated_a_day_ahead_is_in_the_window_two_days_ahead_is_not(ahead: int, registers: bool) -> None:
    """covers D-258 clause 1: the window ends one day after `today` (a publisher a timezone ahead), no later."""
    conn = _conn(["Zeta 9 Nova"], seen=TODAY, run_date=(TODAY + dt.timedelta(days=ahead)).isoformat())
    reconcile(conn, today=TODAY)
    assert bool(_registered(conn)) is registers


def test_the_night_judges_rows_that_gain_their_links_as_the_rows_they_were(tmp_path: Path) -> None:
    """covers D-258 clause 6 through `refresh()`: the served artifact holds four rows unlinked, the candidate links
    them; the night publishes. Without the `relinked` call in the cycle the guards read four rows lost and four new."""
    def unlinked(conn: sqlite3.Connection) -> None:
        conn.execute("UPDATE scores SET model_id = NULL WHERE source = ? AND raw_name IN "
                     "('Probe 00', 'Probe 01', 'Probe 02', 'Probe 03')", (SLICE.source,))

    live = _boards(tmp_path / "advisor.db", unlinked)

    def build(argv: list[str]) -> int:
        _boards(Path(argv[argv.index("--db") + 1]))
        return 0

    outcome, code = refresh.refresh(live, builder=build)
    assert code == refresh.EXIT_PUBLISHED, outcome.reason
