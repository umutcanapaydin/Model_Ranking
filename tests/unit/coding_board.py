"""D-262 (#653): `coding` ranks on Arena's coding board, with Arena WebDev as its second benchmark.

The fixtures written while `coding` ranked on SWE-bench Verified (with Aider polyglot second) seed it from those
sources' JSON and YAML. These helpers seed the two Arena boards from the SAME payloads, so a fixture keeps its models,
dates and order: each score moves to Arena's scale as ``elo(points)``. The scale is chosen so that a gap keeps its
meaning against the surface's thresholds: SWE-bench's close call was 1.5 points and Arena coding's is 9.6 Elo
(``ELO_PER_POINT`` = 6.4), so two models a fixture put inside or outside a close call stay there. The SWE-bench and Aider
rows are still ingested by the fixtures: both boards are still built and published (D-262 clause 2).

The files that test the engine's own rules on a percentage board (the recommender, the subscription recommender, the
coverage report) keep SWE-bench Verified instead, through ``pin_coding_to_swe_bench``: `coding`'s spec as it shipped
before D-262, so each rule is read on the scale its assertions are written in. The shipped spec is held by
`tests/unit/test_coding_cards_653.py` and `tests/unit/test_categories.py`.
"""

from __future__ import annotations

import dataclasses
import sqlite3

import pytest

from app.clients.aider import parse_polyglot
from app.clients.swebench import parse_verified
from app.workflows.board_tables import HARNESS
from app.workflows.categories import CATEGORIES
from app.workflows.ingest import RunContext, _store_scores
from app.workflows.registry import split_harness
from app.workflows.schema import ScoreRow

CODING_SOURCE = "arena_text_coding"
CODING_BENCHMARK = "Arena text (coding)"
WEBDEV_SOURCE = "arena_webdev"
WEBDEV_BENCHMARK = "Arena WebDev"
ELO_BASE = 1000.0
#: Arena coding's close call over SWE-bench Verified's (9.6 / 1.5, D-262 clause 3).
ELO_PER_POINT = 6.4


def elo(points: float) -> float:
    """A fixture's SWE-bench or Aider score on Arena's scale."""
    return ELO_BASE + ELO_PER_POINT * points


def _arena_rows(rows: list[ScoreRow], source: str, benchmark: str) -> list[ScoreRow]:
    best: dict[str, ScoreRow] = {}
    for row in rows:
        name = split_harness(row.raw_name)[1]
        moved = ScoreRow(raw_name=name, benchmark=benchmark, metric="elo", score=elo(row.score), harness=HARNESS,
                         run_date=row.run_date, cost_total=None, source=source,
                         source_url=f"https://example.test/{source}")
        if name not in best or moved.score > best[name].score:
            best[name] = moved
    return list(best.values())


def ingest_coding(conn: sqlite3.Connection, raw: str, run: RunContext) -> None:
    """Arena's coding board from a SWE-bench Verified payload: one row a model, its best run."""
    rows, _ = parse_verified(raw)
    _store_scores(conn, CODING_SOURCE, _arena_rows(rows, CODING_SOURCE, CODING_BENCHMARK), run)


def ingest_webdev(conn: sqlite3.Connection, raw: str, run: RunContext) -> None:
    """Arena's WebDev board from an Aider polyglot payload."""
    rows, _ = parse_polyglot(raw)
    _store_scores(conn, WEBDEV_SOURCE, _arena_rows(rows, WEBDEV_SOURCE, WEBDEV_BENCHMARK), run)


#: `coding` as it shipped before D-262: SWE-bench Verified, Aider polyglot second, its percentage thresholds.
SWE_BENCH_CODING = dataclasses.replace(
    CATEGORIES["coding"], primary_benchmark="SWE-bench Verified", metric="% resolved", score_unit="points",
    secondary_benchmark="Aider polyglot", primary_source="swebench", value_window=6.0, close_call=1.5)


def pin_coding_to_swe_bench(monkeypatch: pytest.MonkeyPatch) -> None:
    """For a test of the engine's rules written on SWE-bench Verified: `coding` reads that board for this test only."""
    monkeypatch.setitem(CATEGORIES, "coding", SWE_BENCH_CODING)


def pin_coding_as_d261(monkeypatch: pytest.MonkeyPatch) -> None:
    """`coding` as D-261 shipped it: SWE-bench Verified declared first, then Arena's two boards, then Aider. The real case
    D-259 and D-260 were found on; their route tests keep it, since D-262 moved `coding` onto its fresh board."""
    from app.workflows import families

    pin_coding_to_swe_bench(monkeypatch)
    monkeypatch.setitem(families.FAMILIES, "coding", ("swebench", "arena_text_coding", "arena_webdev", "aider"))
