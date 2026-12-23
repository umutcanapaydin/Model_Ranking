"""#649, D-260/D-261 acceptance criterion 3 (the owner's): web-dev, computer-use and agentic-coding keep their own
lists; computer-use loses `osworld_verified` (135 days old) under D-260 rule 1, and nothing else changes."""

from __future__ import annotations

import datetime as dt
import pathlib

import pytest
from fastapi.testclient import TestClient

from app.workflows import families

TODAY = dt.date(2026, 12, 14)


def _ago(days: int) -> str:
    return (TODAY - dt.timedelta(days=days)).isoformat()


def test_web_dev_and_agentic_coding_keep_their_declared_lists_when_all_boards_are_fresh() -> None:
    fresh = {b: _ago(10) for f in families.FAMILIES.values() for b in f}
    for surface in ("web-dev", "agentic-coding"):
        led = families.led_family(families.FAMILIES[surface], fresh, TODAY)
        assert led.boards == families.FAMILIES[surface]
        assert led.stale_primary is None and led.stale_boards == ()


def test_computer_use_loses_osworld_verified_at_135_days_and_keeps_its_two_fresh_boards() -> None:
    dates = {"terminalbench_4_1": _ago(20), "osworld_verified": _ago(135), "arena_agent": _ago(3)}
    led = families.led_family(families.FAMILIES["computer-use"], dates, TODAY)
    assert led.boards == ("terminalbench_4_1", "arena_agent")
    assert led.stale_boards == ("osworld_verified",)
    assert led.stale_primary is None


@pytest.fixture
def client(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> TestClient:
    from app.adapter import main as adapter
    from app.workflows.schema import connect

    from .test_api_v1 import _seeded_db

    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    conn = connect(str(db))
    model = conn.execute("SELECT model_id FROM scores WHERE source = 'swebench' AND model_id IS NOT NULL").fetchone()[0]
    boards = (("terminalbench_4_1", "Terminal-Bench 4", 20), ("osworld_verified", "OSWorld", 135),
              ("arena_agent", "Arena agent", 3), ("arena_webdev", "Arena WebDev", 1),
              ("arena_text_coding", "Arena text (coding)", 22), ("datacurve_deepswe", "DeepSWE", 30))
    for source, benchmark, days in boards:
        conn.execute("DELETE FROM scores WHERE source = ?", (source,))
        conn.execute(
            "INSERT INTO scores (raw_name, model_id, benchmark, metric, score, harness, effort, run_date, source, "
            "source_url, observed_at) VALUES ('x', ?, ?, 'elo', 1500, 'none', 'unspecified', ?, ?, "
            "'https://example.test', ?)", (model, benchmark, _ago(days), source, TODAY.isoformat()))
    conn.commit()
    conn.close()
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    return TestClient(adapter.app)


def test_the_categories_serve_each_surface_its_own_list(client: TestClient) -> None:
    served = {c["id"]: c for c in client.get("/v1/categories").json()["categories"]}
    # D-267: web-dev's family is coding's two boards, so it is not listed; coding is, with both.
    assert "web-dev" not in served and sorted(served["coding"]["boards"]) == ["arena_text_coding", "arena_webdev"]
    assert served["agentic-coding"]["boards"] == ["arena_agent", "terminalbench_4_1", "datacurve_deepswe"]  # D-265
    assert served["computer-use"]["boards"] == ["terminalbench_4_1", "arena_agent"]
    assert served["computer-use"]["stale_boards"] == ["osworld_verified"]
    assert "osworld_verified" in {b["id"] for b in client.get("/v1/boards").json()["boards"]}
