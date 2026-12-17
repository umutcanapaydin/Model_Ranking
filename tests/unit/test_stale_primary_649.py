"""#649 (the owner's rule, 2026-12-14): a surface's primary board whose newest evidence is older than 90 days gives
way to a fresher board of its family, and stands second, labelled as old data.

The owner (translated): "If the source really stopped: write a general rule. If a category's primary board is older
than 90 days and the category has a fresher board, the fresh one moves ahead; the old one stays second with an
'old data' label. One constant, no list of board names. It applies to every category. Red test first: a fabricated
category whose primary board is older than 90 days and whose secondary board is fresh."

Found: `coding` answered from `swebench`, whose newest run is 2026-02-26, while `arena_text_coding` (2026-11-22)
stands in the same family.
"""

from __future__ import annotations

import datetime as dt
import pathlib

import pytest
from fastapi.testclient import TestClient

from app.workflows import families

from .coding_board import pin_coding_as_d261

TODAY = dt.date(2026, 12, 14)
FABRICATED = ("fab_primary", "fab_stale_second", "fab_fresh_third")


def _days_ago(days: int) -> str:
    return (TODAY - dt.timedelta(days=days)).isoformat()



def test_a_stale_primary_gives_way_to_the_familys_first_fresh_board() -> None:
    """D-260 amends "stands second": a primary older than 90 days beside a fresh board is left out."""
    dates = {"fab_primary": _days_ago(120), "fab_stale_second": _days_ago(200), "fab_fresh_third": _days_ago(10)}
    led = families.led_family(FABRICATED, dates, TODAY)
    assert led.boards == ("fab_fresh_third",)
    assert led.stale_primary == "fab_primary"
    assert led.stale_boards == ("fab_primary", "fab_stale_second")


def test_the_first_fresh_board_in_the_familys_order_leads_not_the_newest() -> None:
    family = ("fab_primary", "fab_fresh_second", "fab_fresh_third")
    dates = {"fab_primary": _days_ago(300), "fab_fresh_second": _days_ago(40), "fab_fresh_third": _days_ago(1)}
    assert families.led_family(family, dates, TODAY).boards == family[1:]


@pytest.mark.parametrize("age", [0, 45, 90])
def test_a_primary_no_older_than_the_constant_keeps_its_place(age: int) -> None:
    assert families.PRIMARY_FRESH_DAYS == 90  # the owner's one constant
    dates = {"fab_primary": _days_ago(age), "fab_stale_second": _days_ago(200), "fab_fresh_third": _days_ago(1)}
    led = families.led_family(FABRICATED, dates, TODAY)
    assert led.boards == ("fab_primary", "fab_fresh_third")  # D-260: the stale second is left out
    assert led.stale_primary is None


@pytest.mark.parametrize("fresh", [None, _days_ago(91), (TODAY + dt.timedelta(days=3)).isoformat(), "not a date"])
def test_a_stale_primary_keeps_its_place_when_no_board_is_fresh(fresh: str | None) -> None:
    """Undated, stale, future-dated or unreadable: none of them is a fresher board."""
    dates = {"fab_primary": _days_ago(150), "fab_stale_second": _days_ago(200), "fab_fresh_third": fresh}
    led = families.led_family(FABRICATED, dates, TODAY)
    assert led.boards == FABRICATED
    assert led.stale_primary is None


def test_an_undated_primary_is_not_judged() -> None:
    """Its age is unknown, not old: `epoch_eci` publishes an index with no run date."""
    dates = {"fab_primary": None, "fab_fresh_third": _days_ago(1)}
    assert families.led_family(FABRICATED, dates, TODAY).boards == FABRICATED


def test_the_rule_reads_no_board_name() -> None:
    """One constant and the family's order: a list of board names would be the rule kept by hand."""
    import inspect

    source = inspect.getsource(families.led_family)
    assert not any(board in source for family in families.FAMILIES.values() for board in family)


@pytest.fixture
def client(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> TestClient:
    from app.adapter import main as adapter
    from app.workflows.schema import connect

    from .test_api_v1 import _seeded_db

    pin_coding_as_d261(monkeypatch)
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


def test_the_categories_lead_coding_with_its_fresh_board_and_label_the_stale_primary(client: TestClient) -> None:
    served = {c["id"]: c for c in client.get("/v1/categories").json()["categories"]}
    coding = served["coding"]
    assert coding["boards"][0] == "arena_text_coding"
    assert sorted(coding["boards"] + coding["stale_boards"]) == sorted(families.FAMILIES["coding"])
    assert coding["primary_board"] == "arena_text_coding"
    assert coding["stale_primary"] == "swebench"
    # A surface whose primary is not old keeps its family and labels nothing.
    assert served["assistant"]["boards"] == list(families.FAMILIES["assistant"])
    assert served["assistant"]["stale_primary"] is None


def test_a_fresh_board_at_exactly_the_constant_leads() -> None:
    """The boundary is inclusive on the board's side as on the primary's: 90 days old is still fresh."""
    dates = {"fab_primary": _days_ago(150), "fab_stale_second": _days_ago(200), "fab_fresh_third": _days_ago(90)}
    led = families.led_family(FABRICATED, dates, TODAY)
    assert led.boards == ("fab_fresh_third",)
    assert led.stale_primary == "fab_primary"


def test_the_categories_judge_age_against_the_artifacts_anchor_not_the_wall_clock(
    tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The seeded artifact's newest `observed_at` is 2026-08-16 (D-259 clause 1): a board dated 2026-08-01 is 15 days
    old against it, whatever day the suite runs, and `swebench` (2026-02-26, 171 days) gives way to it."""
    from app.adapter import main as adapter
    from app.workflows.schema import connect

    from .test_api_v1 import _seeded_db

    pin_coding_as_d261(monkeypatch)
    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    conn = connect(str(db))
    model = conn.execute("SELECT model_id FROM scores WHERE source = 'swebench' AND model_id IS NOT NULL").fetchone()[0]
    conn.execute("DELETE FROM scores WHERE source = 'arena_text_coding'")  # the seed's own (D-262); dated here
    conn.execute(
        "INSERT INTO scores (raw_name, model_id, benchmark, metric, score, harness, effort, run_date, source, "
        "source_url, observed_at) VALUES ('fresh', ?, 'Arena text (coding)', 'elo', 1500, 'none', 'unspecified', "
        "'2026-08-01', 'arena_text_coding', 'https://example.test', '2026-08-16T00:00:00+00:00')", (model,))
    conn.commit()
    conn.close()
    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    coding = {c["id"]: c for c in TestClient(adapter.app).get("/v1/categories").json()["categories"]}["coding"]
    assert coding["primary_board"] == "arena_text_coding"
    assert coding["stale_primary"] == "swebench"
