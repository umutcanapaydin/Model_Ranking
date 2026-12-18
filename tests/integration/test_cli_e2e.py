"""End-to-end test through the REAL entry point (V4C-50; REQ-REC-001).

Builds a real SQLite file from fixture sources, then invokes the CLI exactly
as a user would: ``python -m app.workflows.recommend --db … --budget …``.
Network-free (fixtures); NOT env-gated — this is a load-bearing path.
"""

from __future__ import annotations

import json
import os
import sqlite3
import subprocess
import sys
from pathlib import Path

SRC_DIR = Path(__file__).parents[2] / "src"


def _build_db(tmp_path: Path) -> Path:
    from app.clients.fakes import FakeRawSource
    from app.workflows.ingest import RunContext, ingest_litellm, ingest_swebench
    from app.workflows.rank import build_price_medians
    from app.workflows.registry import reconcile
    from tests.unit.coding_board import ingest_coding

    pricing = json.dumps(
        {
            "claude-4-5-opus": {
                "mode": "chat",
                "input_cost_per_token": 5e-06,
                "output_cost_per_token": 2.5e-05,
            },
            "deepseek-v3.2": {
                "mode": "chat",
                "input_cost_per_token": 2.8e-07,
                "output_cost_per_token": 4.1e-07,
            },
        }
    )
    scores = json.dumps(
        {
            "leaderboards": [
                {
                    "name": "Verified",
                    "results": [
                        {
                            "name": "live-SWE-agent + Claude 4.5 Opus",
                            "resolved": 79.2,
                            "date": "2025-12-15",
                        },
                        {
                            "name": "mini-SWE-agent + DeepSeek V3.2",
                            "resolved": 70.0,
                            "date": "2026-02-17",
                        },
                    ],
                }
            ]
        }
    )
    db_path = tmp_path / "advisor.db"
    conn = sqlite3.connect(db_path)
    from app.workflows.schema import DDL

    conn.executescript(DDL)
    run = RunContext(observed_at="2026-08-10T00:00:00+00:00")
    ingest_litellm(conn, FakeRawSource("litellm", pricing), run)
    ingest_swebench(conn, FakeRawSource("swebench", scores), run)
    ingest_coding(conn, scores, run)  # D-262 (#653): `coding` ranks on Arena's coding board
    reconcile(conn)
    # M7-W2: production builds the price medians in `app.workflows.build`, not inside
    # `recommend()`. A fixture that reconciles is standing in for that build, so it does
    # the same last step -- otherwise it seeds an artifact the engine correctly refuses.
    build_price_medians(conn)
    conn.commit()
    conn.close()
    return db_path


def _run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    prior = os.environ.get("PYTHONPATH")
    pythonpath = str(SRC_DIR) if not prior else f"{SRC_DIR}{os.pathsep}{prior}"
    env = {**os.environ, "PYTHONPATH": pythonpath}
    return subprocess.run(
        [sys.executable, "-m", "app.workflows.recommend", *args],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
        env=env,
    )


def _run_schema_cli(*args: str) -> subprocess.CompletedProcess[str]:
    prior = os.environ.get("PYTHONPATH")
    pythonpath = str(SRC_DIR) if not prior else f"{SRC_DIR}{os.pathsep}{prior}"
    return subprocess.run(
        [sys.executable, "-m", "app.workflows.schema", *args],
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
        env={**os.environ, "PYTHONPATH": pythonpath},
    )


def test_cli_end_to_end_three_picks(tmp_path: Path) -> None:
    """V4C-50: the REAL entry point returns three valid picks as JSON."""
    db = _build_db(tmp_path)
    proc = _run_cli("--db", str(db), "--budget", "unlimited")
    assert proc.returncode == 0, proc.stderr
    payload = json.loads(proc.stdout)
    assert [p["label"] for p in payload["picks"]] == ["best_quality", "best_value", "budget_pick"]
    assert payload["picks"][0]["model"] == "Claude Opus 4.5"
    assert payload["task"] == "coding"
    # W4 review BLOCKING-2: cite what this run actually read (Arena's coding board since D-262, and pricing), and
    # do not claim Epoch, which this fixture never ingests, nor SWE-bench, which `coding` no longer reads.
    assert any("lmarena-ai/leaderboard-dataset" in source for source in payload["sources"])
    assert not any("swebench.com" in source for source in payload["sources"])
    assert any("litellm" in source for source in payload["sources"])
    assert not any("Epoch AI" in source for source in payload["sources"])


def test_cli_budget_filters_through_entry_point(tmp_path: Path) -> None:
    db = _build_db(tmp_path)
    proc = _run_cli("--db", str(db), "--budget", "low")
    assert proc.returncode == 0, proc.stderr
    payload = json.loads(proc.stdout)
    assert all(p["blended_per_m"] <= 2.0 for p in payload["picks"])


def test_cli_missing_db_exits_2(tmp_path: Path) -> None:
    proc = _run_cli("--db", str(tmp_path / "nope.db"), "--budget", "medium")
    assert proc.returncode == 2
    assert "not found" in json.loads(proc.stdout)["error"]


def test_cli_task_assistant_through_entry_point(tmp_path: Path) -> None:
    """REQ-REC-005 (V4C-50): --task assistant works through the REAL entry point."""
    db_path = tmp_path / "advisor.db"
    conn = sqlite3.connect(db_path)
    from app.clients.fakes import FakeRawSource
    from app.workflows.ingest import RunContext, ingest_arena, ingest_litellm
    from app.workflows.rank import build_price_medians
    from app.workflows.registry import reconcile
    from app.workflows.schema import DDL

    conn.executescript(DDL)
    run = RunContext(observed_at="2026-08-11T00:00:00+00:00")
    ingest_litellm(
        conn,
        FakeRawSource(
            "litellm",
            json.dumps(
                {
                    "gpt-5-chat": {
                        "mode": "chat",
                        "input_cost_per_token": 1.25e-06,
                        "output_cost_per_token": 1e-05,
                    },
                    "gemini-3-flash": {
                        "mode": "chat",
                        "input_cost_per_token": 5e-07,
                        "output_cost_per_token": 3e-06,
                    },
                }
            ),
        ),
        run,
    )
    arena = json.dumps(
        {
            "rows": [
                {
                    "row": {
                        "model_name": "gpt-5-chat",
                        "rating": 1420.0,
                        "category": "overall",
                        "leaderboard_publish_date": "2026-08-01",
                    }
                },
                {
                    "row": {
                        "model_name": "gemini-3-flash",
                        "rating": 1398.0,
                        "category": "overall",
                        "leaderboard_publish_date": "2026-08-01",
                    }
                },
            ],
            "num_rows_total": 2,
        }
    )
    ingest_arena(conn, FakeRawSource("arena", arena), run)
    reconcile(conn)
    # M7-W2: production builds the price medians in `app.workflows.build`, not inside
    # `recommend()`. A fixture that reconciles is standing in for that build, so it does
    # the same last step -- otherwise it seeds an artifact the engine correctly refuses.
    build_price_medians(conn)
    conn.commit()
    conn.close()

    proc = _run_cli("--db", str(db_path), "--budget", "unlimited", "--task", "assistant")
    assert proc.returncode == 0, proc.stderr
    payload = json.loads(proc.stdout)
    assert payload["task"] == "assistant"
    assert payload["picks"][0]["metric"] == "elo"
    assert payload["picks"][0]["model"] == "GPT-5 chat"


def test_cli_invalid_task_rejected(tmp_path: Path) -> None:
    proc = _run_cli("--db", str(tmp_path / "x.db"), "--task", "resim")
    assert proc.returncode == 2
    assert "invalid choice" in proc.stderr


def test_cli_corrupt_db_exits_2(tmp_path: Path) -> None:
    """W4 review MINOR-1: a DB without tables is a crash-class error (2), not 'no match' (1)."""
    db_path = tmp_path / "corrupt.db"
    db_path.write_bytes(b"")  # exists, but has no schema
    proc = _run_cli("--db", str(db_path), "--budget", "medium")
    assert proc.returncode == 2
    # M7-W2: the exit CLASS this test was written for (2, crash-class, not 1 "no match") is
    # unchanged. The message improved: SQLite reads a zero-byte file as a valid empty database, so
    # the honest complaint is that it holds no evidence and names the command that builds one,
    # rather than the older, vaguer "db unusable".
    assert "app.workflows.build" in json.loads(proc.stdout)["error"]


def test_cli_invalid_budget_rejected_by_argparse(tmp_path: Path) -> None:
    proc = _run_cli("--db", str(tmp_path / "x.db"), "--budget", "bedava")
    assert proc.returncode == 2
    assert "invalid choice" in proc.stderr


def test_cli_an_unbuilt_artifact_exits_2_not_1(tmp_path: Path) -> None:
    """M7-W2 inverts this: a schema-valid, EMPTY database is an unbuilt artifact, not a result.

    Exit 1 means "no model fits this budget" — computed from real evidence. Until this wave
    `recommend()` built the price medians itself, so an empty database really did produce that
    answer. Now the build lives in `app.workflows.build`, and reporting an unfinished artifact as
    a budget outcome would tell the operator to loosen their budget when the fix is to build the
    database. Same false-cause defect the /v1 surface had, at the CLI boundary.
    """
    db_path = tmp_path / "empty.db"
    conn = sqlite3.connect(db_path)
    from app.workflows.schema import DDL

    conn.executescript(DDL)
    conn.commit()
    conn.close()
    proc = _run_cli("--db", str(db_path), "--budget", "low")
    assert proc.returncode == 2
    payload = json.loads(proc.stdout)
    assert payload["artifact"] == "unbuilt"
    assert "app.workflows.build" in payload["error"], "the remedy must be named, not implied"
    assert "no eligible model" not in payload["error"]


def test_explicit_schema_migrate_command_through_real_module_entrypoint(tmp_path: Path) -> None:
    """W-004 / V4C-50: the documented migrate subcommand, not a unit shim, evolves the DB."""
    db = tmp_path / "legacy.db"
    conn = sqlite3.connect(db)
    conn.executescript(
        "CREATE TABLE plan_models (plan_id TEXT NOT NULL, raw_name TEXT NOT NULL,"
        " model_id TEXT, UNIQUE (plan_id, raw_name));"
        "INSERT INTO plan_models (plan_id, raw_name) VALUES ('legacy', 'Old Model');"
        "CREATE TABLE scores (model_id TEXT, raw_name TEXT NOT NULL, benchmark TEXT NOT NULL,"
        " metric TEXT NOT NULL, score REAL NOT NULL, harness TEXT NOT NULL, run_date TEXT,"
        " cost_total REAL, source TEXT NOT NULL, source_url TEXT NOT NULL, observed_at TEXT NOT NULL,"
        " UNIQUE (raw_name, benchmark, metric, harness, source));"
        "INSERT INTO scores (raw_name, benchmark, metric, score, harness, source, source_url,"
        " observed_at) VALUES ('old-model', 'DeepSWE', '% resolved', 50, 'agent', 'epoch',"
        " 'https://x', 't');"
    )
    conn.close()

    proc = _run_schema_cli("migrate", "--db", str(db))
    assert proc.returncode == 0, proc.stderr
    payload = json.loads(proc.stdout)
    assert payload["applied_count"] == 4
    migrated = sqlite3.connect(db)
    assert migrated.execute(
        "SELECT plan_id, raw_name, link_source FROM plan_models"
    ).fetchone() == ("legacy", "Old Model", "plan-page")
    assert migrated.execute("SELECT raw_name, effort FROM scores").fetchone() == (
        "old-model",
        "unspecified",
    )
    migrated.close()
