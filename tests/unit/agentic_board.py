"""D-265 (#651): `agentic-coding` ranks on Arena's agent board, in IPS points, with Terminal-Bench 4.1 second.

The fixtures written while `agentic-coding` ranked on DeepSWE seed it from Datacurve's leaderboard JSON. ``ingest_agent``
seeds Arena's agent board from the SAME payload, so a fixture keeps its models and order: each pass@1 moves to the
agent board's scale as ``ips_points(percent)``. The scale keeps a gap's meaning against the surface's thresholds:
DeepSWE's close call was 2.6 points and the agent board's is 1.5 IPS points (``IPS_PER_POINT`` = 1.5 / 2.6), so two models
a fixture put inside or outside a close call stay there. The DeepSWE rows are still ingested: the board is still built,
published, and held in the family (D-265 clause 3).

The files that test the engine's rules on a percentage board ranked at one effort (the effort contract, the board
standings' effort policy, the coverage report) keep DeepSWE instead, through ``pin_agentic_to_deepswe``: the spec as it
shipped before D-265, so each rule is read on the board its assertions are written for. The shipped spec is held by
`tests/unit/test_agentic_coding_cards_651.py`.
"""

from __future__ import annotations

import dataclasses
import sqlite3

import pytest

from app.clients.datacurve import parse_datacurve
from app.workflows.board_tables import AGENT_HARNESS, IPS_METRIC
from app.workflows.categories import CATEGORIES
from app.workflows.ingest import RunContext, _store_scores
from app.workflows.schema import ScoreRow

AGENT_SOURCE = "arena_agent"
AGENT_BENCHMARK = "Agent Arena"
#: The agent board's close call over DeepSWE's (1.5 / 2.6, D-265 clause 5).
IPS_PER_POINT = 1.5 / 2.6


def ips_points(percent: float) -> float:
    """A fixture's DeepSWE pass@1 (a percentage) on the agent board's scale (IPS points)."""
    return IPS_PER_POINT * percent


def ingest_agent(conn: sqlite3.Connection, raw: str, run: RunContext) -> None:
    """Arena's agent board from a DeepSWE leaderboard payload: one row a model, its best run."""
    rows, _ = parse_datacurve(raw)
    best: dict[str, ScoreRow] = {}
    for row in rows:
        moved = ScoreRow(raw_name=row.raw_name, benchmark=AGENT_BENCHMARK, metric=IPS_METRIC,
                         score=ips_points(row.score), harness=AGENT_HARNESS, run_date=row.run_date, cost_total=None,
                         source=AGENT_SOURCE, source_url=f"https://example.test/{AGENT_SOURCE}")
        if row.raw_name not in best or moved.score > best[row.raw_name].score:
            best[row.raw_name] = moved
    _store_scores(conn, AGENT_SOURCE, list(best.values()), run)


#: `agentic-coding` as it shipped before D-265: DeepSWE at `high`, its percentage thresholds (D-216 clause 7).
DEEPSWE_AGENTIC = dataclasses.replace(
    CATEGORIES["agentic-coding"], primary_benchmark="DeepSWE", metric="% resolved", score_unit="points",
    secondary_benchmark=None, primary_source="datacurve_deepswe", value_window=3.0, close_call=2.6,
    ranking_effort="high")


def pin_agentic_to_deepswe(monkeypatch: pytest.MonkeyPatch) -> None:
    """For a test of the engine's rules written on DeepSWE: `agentic-coding` reads that board for this test only."""
    monkeypatch.setitem(CATEGORIES, "agentic-coding", DEEPSWE_AGENTIC)
