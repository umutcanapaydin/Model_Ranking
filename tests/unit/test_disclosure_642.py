"""#642 (D-258 clause 5): nothing drops silently.

The build report listed the first 20 unmatched names; the other 465 dropped with no trace. It now names every dropped
name with its reason, the models registered from a score alone, and the duplicates left (a score-only model beside
a priced one it differs from only by a date or version tail, which several versions kept from joining). `/health`
counts the score-only models of the artifact it serves.
"""

from __future__ import annotations

import datetime as dt
import sqlite3
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.workflows.registry import reconcile
from app.workflows.schema import connect

TODAY = dt.date(2026, 12, 1)
RECENT, OLD = "2026-11-25", "2020-01-01"


def _conn(prices: list[str], scores: list[tuple[str, str | None]]) -> sqlite3.Connection:
    conn = connect(":memory:")
    conn.executemany(
        "INSERT INTO pricing (alias, input_per_m, output_per_m, source, source_url, observed_at) "
        "VALUES (?, 1, 2, 'litellm', 'u', 'z')", [(a,) for a in prices])
    conn.executemany(
        "INSERT INTO scores (raw_name, benchmark, metric, score, harness, effort, run_date, source, source_url, "
        "observed_at) VALUES (?, 'B', 'm', 70, 'none', 'unspecified', ?, 'epoch_x', 'u', 'z')", scores)
    # D-258 clause 1: each name first seen on this night, so a model's age is no bar to what is disclosed here.
    conn.executemany("INSERT OR IGNORE INTO name_history VALUES (?, ?)", [(n, TODAY.isoformat()) for n, _ in scores])
    conn.commit()
    return conn


def test_every_dropped_name_carries_its_reason() -> None:
    conn = _conn(["acme/price-only-1"], [
        ("Zeta Old", OLD), ("deepseek-chat", RECENT), ("Command R+ (08-2024)", RECENT), ("a" * 70, RECENT),
        ("Zeta New", RECENT)])
    report = reconcile(conn, today=TODAY)
    reasons = dict(report.drop_reasons)
    assert set(reasons) == set(report.dropped_names)
    assert "Zeta New" not in reasons
    assert "no price" in reasons["Zeta Old"] and "365" in reasons["Zeta Old"]
    assert "moving alias" in reasons["deepseek-chat"]
    assert "no product" in reasons["Command R+ (08-2024)"]
    assert "#631" in reasons["a" * 70]
    assert "no score" in reasons["acme/price-only-1"]


def test_the_score_only_models_are_named() -> None:
    conn = _conn(["acme/zeta-priced"], [("Zeta New", RECENT), ("zeta-priced", RECENT)])
    report = reconcile(conn, today=TODAY)
    assert report.score_only == ("zeta-new",)


def test_a_duplicate_left_by_several_versions_is_counted() -> None:
    conn = _conn(["meta/muse-spark-1.1", "meta/muse-spark-1.2"],
                 [("Muse Spark", RECENT), ("muse-spark-1.1", RECENT), ("muse-spark-1.2", RECENT)])
    report = reconcile(conn, today=TODAY)
    assert report.duplicates == ("muse-spark ~ muse-spark1.1", "muse-spark ~ muse-spark1.2")


def test_the_build_report_lists_every_drop_the_score_only_models_and_the_duplicates() -> None:
    from app.workflows.build import build

    from .test_build import PLANS_YAML, ROSTERS_YAML, _sources
    from .test_registry_disclosure import AIDER_GPT6, WITH_GPT6

    conn = connect(":memory:")
    report = build(conn, plans_yaml=PLANS_YAML, rosters_yaml=ROSTERS_YAML,
                   sources=_sources(pricing=WITH_GPT6, aider=AIDER_GPT6), slices=(), minimum_models=2)
    body = report.as_json()
    assert {"dropped", "score_only", "duplicates"} <= set(body)
    assert body["dropped"] and all(len(entry) == 2 and entry[1] for entry in body["dropped"])
    assert report.reconciled is not None
    assert len(body["dropped"]) == len(set(report.reconciled.dropped_names))  # every one, never the first 20
    assert "mystery-model-9" in {name for name, _ in body["dropped"]}
    assert all(len(entry[0]) <= 80 for entry in body["dropped"])  # upstream text, bounded


def test_health_counts_the_score_only_models_it_serves(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    from app.adapter import main

    from .test_score_only_models_642 import _served

    monkeypatch.setenv("MODEL_RANKING_DB", str(_served(tmp_path)))
    body = TestClient(main.app).get("/health").json()
    assert body["status"] == "ok"
    assert body["score_only"] == "1"


def test_an_expired_price_feed_keeps_a_model_a_recent_score_registers(tmp_path: Path) -> None:
    """The expiry baseline re-applies the registry's threshold to the live artifact minus the expired rows; it read
    D-157's (a price AND a score), so a model D-258 keeps would read as lost and new on an expiry night."""
    from app.workflows.refresh import still_registered

    conn = _conn([], [("Zeta New", RECENT)])
    conn.execute("UPDATE scores SET model_id = 'zeta-new'")
    assert still_registered(conn, "zeta-new", TODAY)
    conn.execute("UPDATE scores SET run_date = ?", (OLD,))
    assert not still_registered(conn, "zeta-new", TODAY)
