"""#649, D-260 (the owner's ruling, 2026-12-14): a family holding a board within 90 days is served without its boards
older than 90 days.

The owner (translated): "I am not merging #652; if the answer does not change on 1.1.0, the problem is not solved.
Server side, aiming at 1.1.0: if a category has at least one board within 90 days, boards older than 90 days are NOT
sent in that category's boards list (the same constant as D-259). With no fresh board the list stays as it is."

Found: with D-259 alone, app 1.1.0 (build 9) still answered "coding" with Claude Opus 4.7, because it averages every
board it is sent and `coding` sent three stopped boards beside one fresh one.
"""

from __future__ import annotations

import datetime as dt
import pathlib

import pytest
from fastapi.testclient import TestClient

from app.workflows import families

from .coding_board import pin_coding_as_d261

TODAY = dt.date(2026, 12, 14)
FABRICATED = ("fab_primary", "fab_stale_second", "fab_fresh_third", "fab_undated_fourth")


def _days_ago(days: int) -> str:
    return (TODAY - dt.timedelta(days=days)).isoformat()


def test_a_fabricated_family_with_a_fresh_board_is_served_without_its_stale_boards() -> None:
    """The owner's red test: a stale primary, a stale second, a fresh third; only the fresh one (and the undated one,
    whose age is unknown) is sent, the fresh one leading."""
    dates = {"fab_primary": _days_ago(120), "fab_stale_second": _days_ago(200), "fab_fresh_third": _days_ago(10)}
    led = families.led_family(FABRICATED, dates, TODAY)
    assert led.boards == ("fab_fresh_third", "fab_undated_fourth")
    assert led.stale_primary == "fab_primary"
    assert led.stale_boards == ("fab_primary", "fab_stale_second")


def test_a_fresh_primary_keeps_its_place_and_its_familys_stale_boards_are_left_out() -> None:
    dates = {"fab_primary": _days_ago(5), "fab_stale_second": _days_ago(91), "fab_fresh_third": _days_ago(90)}
    led = families.led_family(FABRICATED, dates, TODAY)
    assert led.boards == ("fab_primary", "fab_fresh_third", "fab_undated_fourth")
    assert led.stale_primary is None
    assert led.stale_boards == ("fab_stale_second",)


@pytest.mark.parametrize("fresh", [None, _days_ago(91), (TODAY + dt.timedelta(days=3)).isoformat(), "not a date"])
def test_a_family_with_no_fresh_board_is_served_as_declared(fresh: str | None) -> None:
    """Undated, stale, future-dated or unreadable: none makes the family fresh, so nothing is left out."""
    dates = {"fab_primary": _days_ago(150), "fab_stale_second": _days_ago(200), "fab_fresh_third": fresh}
    led = families.led_family(FABRICATED, dates, TODAY)
    assert led.boards == FABRICATED
    assert led.stale_primary is None
    assert led.stale_boards == ()


def test_a_future_dated_board_stays_and_never_leads() -> None:
    dates = {"fab_primary": _days_ago(300), "fab_stale_second": (TODAY + dt.timedelta(days=2)).isoformat(),
             "fab_fresh_third": _days_ago(1)}
    led = families.led_family(FABRICATED, dates, TODAY)
    assert led.boards == ("fab_fresh_third", "fab_stale_second", "fab_undated_fourth")
    assert led.stale_boards == ("fab_primary",)


@pytest.fixture
def client(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> TestClient:
    from app.adapter import main as adapter
    from app.workflows.schema import connect

    from .test_api_v1 import _seeded_db

    pin_coding_as_d261(monkeypatch)  # D-262 (#653): the real case D-260 was found on
    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    conn = connect(str(db))
    model = conn.execute("SELECT model_id FROM scores WHERE source = 'swebench' AND model_id IS NOT NULL").fetchone()[0]
    conn.execute("DELETE FROM scores WHERE source = 'arena_text_coding'")  # the seed's own (D-262); dated here
    conn.execute("UPDATE scores SET run_date = ? WHERE source = 'swebench'", (_days_ago(291),))
    conn.execute(
        "INSERT INTO scores (raw_name, model_id, benchmark, metric, score, harness, effort, run_date, source, "
        "source_url, observed_at) VALUES ('fresh', ?, 'Arena text (coding)', 'elo', 1500, 'none', 'unspecified', ?, "
        "'arena_text_coding', 'https://example.test', ?)", (model, _days_ago(22), TODAY.isoformat()))
    conn.commit()
    conn.close()
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    return TestClient(adapter.app)


def test_the_categories_send_coding_without_its_stale_boards_and_boards_keeps_them(client: TestClient) -> None:
    served = {c["id"]: c for c in client.get("/v1/categories").json()["categories"]}
    coding = served["coding"]
    assert coding["primary_board"] == coding["boards"][0] == "arena_text_coding"
    assert "swebench" not in coding["boards"]
    assert coding["stale_primary"] == "swebench"
    assert coding["stale_boards"][0] == "swebench"
    assert sorted(coding["boards"] + coding["stale_boards"]) == sorted(families.FAMILIES["coding"])
    # A left-out board is still published on /v1/boards.
    assert "swebench" in {b["id"] for b in client.get("/v1/boards").json()["boards"]}
