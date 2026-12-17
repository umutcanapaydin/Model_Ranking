"""#649, D-260 and D-261: the release Security-Reviewer's delta 2026-12-14b.

`/v1/categories` now leaves a family's stale boards out of `boards` and names them in a new field, `stale_boards`.
Both lists are split from the declared family, never read from the artifact: whatever a score row, a source name or a
date holds, the two lists together are exactly the declared family, disjoint, with `boards` never empty. On an
artifact the route cannot date, `stale_boards` is empty and `boards` is the declared family (D-138).
"""

from __future__ import annotations

import datetime as dt
import itertools
import pathlib
import sqlite3
from typing import Any

import pytest
from fastapi.testclient import TestClient

from app.workflows import families
from app.workflows.families import FAMILIES

from .coding_board import pin_coding_as_d261
from .test_api_v1 import _seeded_db

HOSTILE = "<script>alert(1)</script>"
TODAY = dt.date(2026, 12, 14)
FAMILY = ("fab_a", "fab_b", "fab_c", "fab_d")
DATES: tuple[str | None, ...] = (
    None,
    "",
    "not a date",
    HOSTILE,
    "2026-13-45",
    (TODAY - dt.timedelta(days=1)).isoformat(),
    (TODAY - dt.timedelta(days=90)).isoformat(),
    (TODAY - dt.timedelta(days=91)).isoformat(),
    (TODAY + dt.timedelta(days=5)).isoformat(),
    "0001-01-01",
    "9999-12-31",
)


def _assert_split(
    family: tuple[str, ...], boards: Any, stale_boards: Any, stale_primary: Any
) -> None:
    assert list(boards), "a family is never served empty"
    assert set(boards).isdisjoint(stale_boards)
    assert sorted([*boards, *stale_boards]) == sorted(family)
    assert list(stale_boards) == [
        b for b in family if b in set(stale_boards)
    ], "stale boards keep the family's order"
    assert stale_primary in (None, family[0])
    if stale_primary is not None:
        assert stale_primary in stale_boards


def test_every_date_combination_splits_the_declared_family_and_nothing_else() -> None:
    for combo in itertools.product(DATES, repeat=len(FAMILY)):
        evidence: dict[str, str | None] = dict(zip(FAMILY, combo, strict=True))
        evidence[HOSTILE] = (
            TODAY - dt.timedelta(days=1)
        ).isoformat()  # an undeclared key never enters
        led = families.led_family(FAMILY, evidence, TODAY)
        _assert_split(FAMILY, led.boards, led.stale_boards, led.stale_primary)
        assert HOSTILE not in led.boards and HOSTILE not in led.stale_boards


def _served(
    db: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> tuple[dict[str, dict[str, Any]], str]:
    from app.adapter import main as adapter

    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    response = TestClient(adapter.app).get("/v1/categories")
    assert response.status_code == 200
    return {c["id"]: c for c in response.json()["categories"]}, response.text


@pytest.mark.parametrize("kind", ["missing", "not_sqlite", "empty_scores"])
def test_no_artifact_to_date_serves_no_stale_boards(
    kind: str, tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    db = tmp_path / "pipeline.db"
    if kind == "not_sqlite":
        db.write_bytes(b"not a database" * 64)
    elif kind == "empty_scores":
        _seeded_db(db)
        with sqlite3.connect(db) as conn:
            conn.execute("DELETE FROM scores")
    served, _ = _served(db, monkeypatch)
    for surface, category in served.items():
        assert category["boards"] == list(FAMILIES[surface])
        assert category["stale_boards"] == []


def test_the_route_serves_only_declared_ids_when_a_hostile_row_makes_a_family_fresh(
    tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    pin_coding_as_d261(monkeypatch)  # D-262 (#653): the real case D-260 was found on
    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    with sqlite3.connect(db) as conn:
        model = conn.execute("SELECT model_id FROM scores WHERE model_id IS NOT NULL").fetchone()[0]
        conn.execute(
            "UPDATE scores SET run_date = ?", ((TODAY - dt.timedelta(days=300)).isoformat(),)
        )
        for source in ("arena_text_coding", HOSTILE):
            conn.execute(
                "INSERT INTO scores (raw_name, model_id, benchmark, metric, score, harness, effort, run_date, source, "
                "source_url, observed_at) VALUES (?, ?, ?, 'elo', 1500, 'none', 'unspecified', ?, ?, "
                "'https://example.test', ?)",
                (
                    HOSTILE,
                    model,
                    HOSTILE,
                    (TODAY - dt.timedelta(days=3)).isoformat(),
                    source,
                    TODAY.isoformat(),
                ),
            )
    served, body = _served(db, monkeypatch)
    assert HOSTILE not in body and "<script>" not in body
    for surface, category in served.items():
        _assert_split(
            FAMILIES[surface],
            category["boards"],
            category["stale_boards"],
            category["stale_primary"],
        )
        assert category["primary_board"] == category["boards"][0]
    assert served["coding"]["boards"][0] == "arena_text_coding"
    assert served["coding"]["stale_boards"], "the fixture makes coding's other dated boards stale"
