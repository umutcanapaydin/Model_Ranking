"""#649, D-261 (the owner's ruling, 2026-12-14): `coding` is answered from Arena's coding and WebDev boards.

The owner (translated): "Decision: path A. Coding boards = arena_text_coding + arena_webdev + terminalbench_4 [...] if
[Epoch's Flawed] reason also holds for the 4.1 we pull AND is of a kind that breaks the ranking, do not add
terminalbench_4 to coding and go with the two Arena boards." It holds (D-261 clause 1): the two Arena boards.

Found: with D-260 alone `coding` was served one board, and app 1.1.0 (build 9) shows a one-board family as the
engine's SWE-bench cards: "best model for coding" stayed Claude Opus 4.7.
"""

from __future__ import annotations

import datetime as dt
import pathlib

import pytest
from fastapi.testclient import TestClient

from app.workflows import families

TODAY = dt.date(2026, 12, 14)


def test_codings_family_holds_both_arena_coding_boards_and_not_epochs_swe_bench_copy() -> None:
    family = families.FAMILIES["coding"]
    assert family == ("arena_text_coding", "arena_webdev")  # D-262 (#653): SWE-bench and Aider left it
    assert "epoch_swe_bench_verified" in families.OUTSIDE_FAMILIES
    assert "terminalbench_4" not in family  # D-261 clause 1


@pytest.fixture
def client(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> TestClient:
    from app.adapter import main as adapter
    from app.workflows.schema import connect

    from .test_api_v1 import _seeded_db

    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    conn = connect(str(db))
    model = conn.execute("SELECT model_id FROM scores WHERE source = 'swebench' AND model_id IS NOT NULL").fetchone()[0]
    conn.execute("UPDATE scores SET run_date = ? WHERE source IN ('swebench', 'aider', 'epoch_swe_bench_verified')",
                 ((TODAY - dt.timedelta(days=200)).isoformat(),))
    # The seed holds no Aider row; live, Aider's newest is 2025-10-03, so it is dated old here too (an undated board
    # is not judged, D-260 clause 2).
    boards = (("arena_text_coding", "Arena text (coding)", 22), ("arena_webdev", "Arena WebDev", 1),
              ("aider", "Aider polyglot", 437))
    for source, benchmark, days in boards:
        conn.execute(
            "INSERT INTO scores (raw_name, model_id, benchmark, metric, score, harness, effort, run_date, source, "
            "source_url, observed_at) VALUES ('fresh', ?, ?, 'elo', 1500, 'none', 'unspecified', ?, ?, "
            "'https://example.test', ?)",
            (model, benchmark, (TODAY - dt.timedelta(days=days)).isoformat(), source, TODAY.isoformat()))
    conn.commit()
    conn.close()
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    return TestClient(adapter.app)


def test_coding_is_served_its_two_fresh_arena_boards_so_build_9_draws_a_combined_list(client: TestClient) -> None:
    """Two boards: build 9 combines them (`AnswerPlan.swift:221` shows one board as the engine's cards)."""
    coding = {c["id"]: c for c in client.get("/v1/categories").json()["categories"]}["coding"]
    assert coding["boards"] == ["arena_text_coding", "arena_webdev"]
    assert coding["primary_board"] == "arena_text_coding"
    assert coding["stale_primary"] is None  # D-262 (#653): the declared primary is the fresh Arena board
