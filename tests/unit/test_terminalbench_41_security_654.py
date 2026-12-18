"""#654, D-263: the release Security-Reviewer's delta (2026-12-18b).

The version filter is an exact match on an upstream-written field, so a near spelling or another JSON type is no
4.1.0 run; and the removed id is refused the way D-249 refuses METR: an artifact an older release built, still
holding `terminalbench_4` rows, is never credited and never boots, and the refresh record forgets the id.

covers D-263
"""

from __future__ import annotations

import datetime as dt
import json
import sqlite3
from pathlib import Path

import pytest

from app.clients import terminalbench
from app.workflows.rank import SOURCE_ATTRIBUTION, attributions_for
from app.workflows.refresh import EXIT_PUBLISHED, RefreshOutcome, status_path, write_status
from app.workflows.serving_bounds import standings_problem

from .test_api_v1 import _seeded_db

OLD = "terminalbench_4"


def _file(version: object) -> dict[str, str]:
    body = {"leaderboard": version, "source_filter": {"agent": "claude-code", "model_name": "a/model"},
            "metadata": {"date": "2026-12-01"}, "metrics": {"accuracy": 50.0}}
    return {"file": "a.json", "body": json.dumps(body)}


@pytest.mark.parametrize("version", [
    "4-1-0 ", " 4-1-0", "4-1-0\u0000", "4-1-0\n", "4-1", "4.1.0", "4-1-00", "4-0-0", "", None,
    410, True, ["4-1-0"], {"version": "4-1-0"},
], ids=repr)
def test_a_file_that_does_not_declare_4_1_0_exactly_is_skipped(version: object) -> None:
    rows, skipped = terminalbench.parse_terminalbench_4(json.dumps([_file(version)]))
    assert (rows, skipped) == ([], 1)


def test_the_one_declared_version_is_a_row() -> None:
    """The control: the probe file above is a row when it declares the version exactly."""
    rows, skipped = terminalbench.parse_terminalbench_4(json.dumps([_file(terminalbench.LEADERBOARD)]))
    assert [(r.raw_name, r.source) for r in rows] == [("a/model", "terminalbench_4_1")] and skipped == 0


def test_the_removed_id_is_not_attributed_and_an_artifact_holding_it_does_not_boot(tmp_path: Path) -> None:
    """D-249's mechanism for the old id: no citation, so `/v1/boards` and the boot check refuse the artifact."""
    assert OLD not in SOURCE_ATTRIBUTION
    with pytest.raises(ValueError, match="unattributed evidence source"):
        attributions_for([OLD], priced=False)
    db = tmp_path / "older-release.db"
    _seeded_db(db)
    assert standings_problem(db, 10**9) is None, "the control: the seeded artifact is servable"
    with sqlite3.connect(db) as conn:
        columns = [row[1] for row in conn.execute("PRAGMA table_info(scores)")]
        picked = ", ".join("?" if c == "source" else c for c in columns)
        planted = conn.execute(f"INSERT INTO scores ({', '.join(columns)}) SELECT {picked} FROM scores LIMIT 3",
                               (OLD,)).rowcount
    assert planted > 0
    problem = standings_problem(db, 10**9)
    assert problem is not None and OLD in problem


def test_the_refresh_record_forgets_the_removed_id(tmp_path: Path) -> None:
    """D-249 clause 4 for the old id: otherwise D-243's notice names it silent every night."""
    at = dt.datetime(2026, 12, 20, 21, 30, tzinfo=dt.UTC).timestamp()
    old = dt.datetime(2026, 12, 17, 21, 30, tzinfo=dt.UTC).isoformat(timespec="seconds")
    target = tmp_path / "advisor.db"
    status_path(target).write_text(json.dumps({"sources_last_ok": {OLD: old, "terminalbench_4_1": old}}),
                                   encoding="utf-8")
    outcome = RefreshOutcome(published=True, reason="r", live_fingerprint=None, candidate_fingerprint="",
                             surfaces=1, arrived=())
    write_status(target, outcome, EXIT_PUBLISHED, at=at)
    record = json.loads(status_path(target).read_text(encoding="utf-8"))
    assert OLD not in record["sources_last_ok"] and OLD not in record["silent"]
    assert "terminalbench_4_1" in record["sources_last_ok"]
