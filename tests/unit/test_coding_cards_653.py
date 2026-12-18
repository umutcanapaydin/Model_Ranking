"""#653, D-262 (the owner's ruling, 2026-12-15): `coding`'s engine answer ranks on Arena's coding board.

The owner (translated): "Solve the part the server can solve: the cards use the board that took the lead, recalibrate
the thresholds on that board's scale. Acceptance [...]: no 'best' recommendation anywhere on the coding screen rests on
data older than 90 days."

Found on app 1.1.0 (build 9), #649: the combined list answered from Arena's coding and WebDev boards, and the engine's
own cards one tap away still ranked on SWE-bench Verified (newest 2026-02-26): Best quality Claude Opus 4.7.
"""

from __future__ import annotations

import datetime as dt
import pathlib

import pytest
from fastapi.testclient import TestClient

from app.workflows import families
from app.workflows.categories import CATEGORIES

TODAY = dt.date(2026, 12, 15)


def test_coding_ranks_on_arenas_coding_board_with_thresholds_measured_on_it() -> None:
    """D-262 clauses 1 and 3: the board, its Elo scale, and the pair measured on the board of 2026-11-22."""
    spec = CATEGORIES["coding"]
    assert (spec.primary_source, spec.primary_benchmark, spec.metric, spec.score_unit) == (
        "arena_text_coding", "Arena text (coding)", "elo", "Elo")
    assert spec.secondary_benchmark == "Arena WebDev"
    assert (spec.value_window, spec.close_call) == (38.3, 9.6)  # docs/research/issue-653-coding-calibration.json


def test_swe_bench_and_aider_leave_codings_family() -> None:
    """D-262 clause 2: the family is the two Arena boards; SWE-bench and Aider stand outside, still published."""
    assert families.FAMILIES["coding"] == ("arena_text_coding", "arena_webdev")
    assert {"swebench", "aider"} <= set(families.OUTSIDE_FAMILIES)


@pytest.fixture
def client(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> tuple[TestClient, str, str]:
    """The canonical seed, its SWE-bench rows dated February, and an Arena coding board of 2026-11-22 that ranks a
    model SWE-bench puts last above the one SWE-bench puts first."""
    from app.adapter import main as adapter
    from app.workflows.schema import connect

    from .test_api_v1 import _seeded_db

    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    conn = connect(str(db))
    ranked = [row[0] for row in conn.execute(
        "SELECT s.model_id FROM scores s JOIN px_median p ON p.model_id = s.model_id"
        " WHERE s.source = 'swebench' AND s.model_id IS NOT NULL GROUP BY s.model_id ORDER BY MAX(s.score) DESC")]
    swe_leader, arena_leader = ranked[0], ranked[-1]
    conn.execute("UPDATE scores SET run_date = '2026-02-26' WHERE source = 'swebench'")
    conn.execute("DELETE FROM scores WHERE source = 'arena_text_coding'")  # the seed's own Arena rows; dated here
    for model, elo in ((arena_leader, 1560.0), (swe_leader, 1500.0)):
        conn.execute(
            "INSERT INTO scores (raw_name, model_id, benchmark, metric, score, harness, effort, run_date, source, "
            "source_url, observed_at) VALUES (?, ?, 'Arena text (coding)', 'elo', ?, 'arena-crowd', 'unspecified', "
            "'2026-11-22', 'arena_text_coding', 'https://example.test', ?)",
            (model, model, elo, TODAY.isoformat()))
    conn.commit()
    conn.close()
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    return TestClient(adapter.app), swe_leader, arena_leader


def test_the_coding_cards_follow_arenas_coding_board(client: tuple[TestClient, str, str]) -> None:
    """Through the route build 9 calls: Best quality is Arena's leader, and its evidence is November's, not February's."""
    http, swe_leader, arena_leader = client
    body = http.get("/v1/recommendations", params={"task": "coding", "budget": "unlimited"}).json()
    coding = {a["surface"]: a for a in body["answers"]}["coding"]
    best = {p["label"]: p for p in coding["picks"]}
    quality = next(p for label, p in best.items() if "quality" in label.lower())
    assert quality["model_id"] == arena_leader != swe_leader
    assert "2026-02-26" not in str(coding)
