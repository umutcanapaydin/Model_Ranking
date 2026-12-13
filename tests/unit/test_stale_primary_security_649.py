"""#649, D-259: the release Security-Reviewer's delta 2026-12-14.

`/v1/categories` now dates every board on each request to lead a family (D-259). It is the phone's discovery route, so
it keeps answering on an artifact that is missing, unreadable, empty or malformed (D-138), and the family it serves
holds only declared board ids: no text from a score row, a source name or a date reaches `boards`, `primary_board` or
`stale_primary`.
"""

from __future__ import annotations

import pathlib
import sqlite3
from collections.abc import Callable
from typing import Any

import pytest
from fastapi.testclient import TestClient

from app.workflows.families import FAMILIES

from .test_api_v1 import _seeded_db

HOSTILE = "<script>alert(1)</script>"


def _served(db: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> dict[str, dict[str, Any]]:
    from app.adapter import main as adapter

    monkeypatch.setenv("MODEL_RANKING_DB", str(db))
    response = TestClient(adapter.app).get("/v1/categories")
    assert response.status_code == 200
    return {c["id"]: c for c in response.json()["categories"]}


def _assert_declared(served: dict[str, dict[str, Any]]) -> None:
    for surface, category in served.items():
        family = FAMILIES[surface]
        assert sorted(category["boards"]) == sorted(family)
        assert category["primary_board"] == category["boards"][0]
        assert category["stale_primary"] in (None, family[0])


def _mutated(tmp_path: pathlib.Path, mutate: Callable[[sqlite3.Connection], object]) -> pathlib.Path:
    db = tmp_path / "pipeline.db"
    _seeded_db(db)
    conn = sqlite3.connect(db)
    mutate(conn)
    conn.commit()
    conn.close()
    return db


@pytest.mark.parametrize("kind", ["missing", "not_sqlite", "empty_scores"])
def test_the_route_answers_the_declared_families_with_no_artifact_to_date_them(
    kind: str, tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    if kind == "missing":
        db = tmp_path / "absent.db"
    elif kind == "not_sqlite":
        db = tmp_path / "garbage.db"
        db.write_bytes(b"not a database" * 64)
    else:
        db = _mutated(tmp_path, lambda c: c.execute("DELETE FROM scores"))
    served = _served(db, monkeypatch)
    _assert_declared(served)
    assert all(c["boards"] == list(FAMILIES[s]) and c["stale_primary"] is None for s, c in served.items())


@pytest.mark.parametrize(
    "statement",
    [
        "UPDATE scores SET observed_at = 'zz-not-a-date'",
        "UPDATE scores SET run_date = '2026-13-45'",
        "UPDATE scores SET run_date = 20260101",
        f"UPDATE scores SET run_date = '{HOSTILE}' WHERE source = 'swebench'",
    ],
    ids=["observed_at-garbage", "run_date-impossible", "run_date-integer", "run_date-markup"],
)
def test_a_malformed_date_leaves_the_route_answering_with_declared_boards(
    statement: str, tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _assert_declared(_served(_mutated(tmp_path, lambda c: c.execute(statement)), monkeypatch))


def test_a_fresh_row_under_an_undeclared_source_never_enters_a_family(
    tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A source name is artifact text: a fresh row under one no family declares leads nothing and is served nowhere."""

    def plant(conn: sqlite3.Connection) -> None:
        model = conn.execute("SELECT model_id FROM scores WHERE model_id IS NOT NULL").fetchone()[0]
        conn.execute("UPDATE scores SET run_date = '2025-01-01' WHERE source = 'swebench'")
        conn.execute(
            "INSERT INTO scores (raw_name, model_id, benchmark, metric, score, harness, effort, run_date, source, "
            "source_url, observed_at) VALUES ('x', ?, 'SWE-bench Verified', 'resolved_rate', 0.9, 'none', "
            "'unspecified', '2026-08-10', ?, 'https://example.test', '2026-08-16T00:00:00+00:00')", (model, HOSTILE))

    served = _served(_mutated(tmp_path, plant), monkeypatch)
    _assert_declared(served)
    assert HOSTILE not in str(served)
