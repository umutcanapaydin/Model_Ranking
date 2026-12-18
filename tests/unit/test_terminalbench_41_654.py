"""#654, D-263 (the owner's ruling, 2026-12-15): Terminal-Bench is read as its 4.1.0 board only, under a new id.

The owner (translated): "Take only the 4.1 runs; set the 4.0.0 and unversioned runs apart."

Found: `terminalbench_4` ranked every submission file of `harbor-framework/terminal-bench` as one order, labelled
"Terminal-Bench 4.0": on 2026-12-18, 38 files declared `"leaderboard": "4-1-0"`, 4 declared `"4-0-0"` and 39 none.
"""

from __future__ import annotations

import json

from app.clients import terminalbench
from app.workflows import families
from app.workflows.board_tables import REMOVED_SOURCES
from app.workflows.categories import CATEGORIES
from app.workflows.refresh import SUBMISSION_BOARDS
from app.workflows.sources import REMOTE_SOURCES


def _file(model: str, version: str | None, accuracy: float) -> dict[str, str]:
    body: dict[str, object] = {
        "source_filter": {"agent": "claude-code", "model_name": model, "reasoning_effort": "high"},
        "metadata": {"date": "2026-12-01", "reasoning_effort": "high", "model_display": {"label": model}},
        "metrics": {"accuracy": accuracy, "accuracy_ci95_half_width": 3.1, "n_trials": 330, "total_cost_usd": 10.0},
    }
    if version is not None:
        body["leaderboard"] = version
    return {"file": f"{model.replace('/', '-')}.json", "body": json.dumps(body)}


def test_only_the_files_that_declare_4_1_0_are_rows_and_the_rest_are_counted() -> None:
    raw = json.dumps([_file("a/four-one", "4-1-0", 60.0), _file("b/four-oh", "4-0-0", 70.0),
                      _file("c/no-version", None, 80.0)])
    rows, skipped = terminalbench.parse_terminalbench_4(raw)
    assert [r.raw_name for r in rows] == ["a/four-one"]
    assert skipped == 2
    assert (rows[0].source, rows[0].benchmark) == ("terminalbench_4_1", "Terminal-Bench 4.1")


def test_the_board_has_a_new_id_and_the_old_one_is_removed() -> None:
    """D-263 clauses 1-3: a new id, so the first night is a board returning; the mixed board is removed."""
    assert "terminalbench_4_1" in {source.name for source in REMOTE_SOURCES}
    assert "terminalbench_4" not in {source.name for source in REMOTE_SOURCES}
    assert "terminalbench_4" in REMOVED_SOURCES
    assert set(SUBMISSION_BOARDS) == {"terminalbench_4_1"}


def test_computer_use_ranks_on_the_4_1_0_board_and_both_families_hold_it() -> None:
    spec = CATEGORIES["computer-use"]
    assert (spec.primary_source, spec.primary_benchmark) == ("terminalbench_4_1", "Terminal-Bench 4.1")
    assert (spec.close_call, spec.value_window) == (3.2, 10.0)  # docs/research/issue-654-computer-use-calibration.json
    for surface in ("computer-use", "agentic-coding"):
        assert "terminalbench_4_1" in families.FAMILIES[surface]
        assert "terminalbench_4" not in families.FAMILIES[surface]
    assert "terminalbench_4_1" not in families.FAMILIES["coding"]  # D-263 clause 3
