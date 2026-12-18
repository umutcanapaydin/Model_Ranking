"""Ranking + median price + export tests — cite REQ-CAN-003, REQ-RANK-001/-002."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

import pytest

from app.clients.fakes import FakeRawSource
from app.workflows.ingest import RunContext, ingest_litellm, ingest_swebench
from app.workflows.rank import (
    BLEND_NOTE,
    build_price_medians,
    coding_ranking,
    export_ranking,
    read_export_csv,
)
from app.workflows.registry import reconcile
from app.workflows.schema import connect

from .coding_board import pin_coding_to_swe_bench


@pytest.fixture(autouse=True)
def _coding_on_swe_bench(monkeypatch: pytest.MonkeyPatch) -> None:
    """D-262 (#653): this file tests the ranking's tie rules on SWE-bench Verified, `coding`'s board before D-262."""
    pin_coding_to_swe_bench(monkeypatch)


PRICING = json.dumps(
    {
        # three providers for gpt-5: median must beat the outlier (REQ-CAN-003)
        "gpt-5": {"mode": "chat", "input_cost_per_token": 1.25e-06, "output_cost_per_token": 1e-05},
        "azure/gpt-5": {
            "mode": "chat",
            "input_cost_per_token": 1.30e-06,
            "output_cost_per_token": 1.1e-05,
        },
        "cheap-provider/gpt-5": {
            "mode": "chat",
            "input_cost_per_token": 1e-08,
            "output_cost_per_token": 1e-08,
        },
        "claude-4-5-opus": {
            "mode": "chat",
            "input_cost_per_token": 5e-06,
            "output_cost_per_token": 2.5e-05,
        },
    }
)


SCORES = json.dumps(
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
                    {"name": "mini-SWE-agent + GPT-5", "resolved": 74.4, "date": "2025-09-01"},
                    {"name": "worse-agent + GPT-5", "resolved": 60.0, "date": "2025-05-01"},
                ],
            }
        ]
    }
)
AIDER = """
- model: gpt-5
  pass_rate_2: 88.0
  total_cost: 12.5
  date: 2025-08-12
"""


def _pipeline(conn: sqlite3.Connection) -> None:
    from app.workflows.ingest import ingest_aider

    run = RunContext(observed_at="2026-08-10T00:00:00+00:00")
    ingest_litellm(conn, FakeRawSource("litellm", PRICING), run)
    ingest_swebench(conn, FakeRawSource("swebench", SCORES), run)
    ingest_aider(conn, FakeRawSource("aider", AIDER), run)
    reconcile(conn)
    build_price_medians(conn)


def test_median_not_min_beats_outlier() -> None:
    """REQ-CAN-003: an outlier cheap alias must not become the reference price."""
    conn = connect()
    _pipeline(conn)
    in_m, out_m = conn.execute(
        "SELECT in_m, out_m FROM px_median WHERE model_id='gpt-5'"
    ).fetchone()
    assert in_m == 1.25  # median of (0.01, 1.25, 1.30)
    assert out_m == 10.0


def test_ranking_takes_best_score_and_its_harness() -> None:
    """REQ-RANK-001: best score per model wins; its harness travels with it."""
    conn = connect()
    _pipeline(conn)
    ranking = coding_ranking(conn)
    assert [r.model for r in ranking] == ["Claude Opus 4.5", "GPT-5"]
    gpt5 = ranking[1]
    assert gpt5.score == 74.4
    assert gpt5.harness == "mini-SWE-agent"
    assert gpt5.secondary_score == 88.0
    assert gpt5.secondary_cost == 12.5
    assert gpt5.blended_per_m == round(1.25 * 0.75 + 10.0 * 0.25, 2)


def test_model_without_price_is_excluded() -> None:
    """REQ-RANK-001: a model with a score but NO price must not appear (real seed)."""
    conn = connect()
    scores = json.dumps(
        {
            "leaderboards": [
                {
                    "name": "Verified",
                    "results": [{"name": "TRAE + Doubao-Seed-Code", "resolved": 78.8}],
                }
            ]
        }
    )
    run = RunContext(observed_at="t")
    ingest_swebench(conn, FakeRawSource("swebench", scores), run)
    reconcile(conn)
    build_price_medians(conn)
    # the score-only model IS in the registry…
    assert conn.execute("SELECT id FROM models WHERE id='doubao-seed-code'").fetchone()
    # …but has no price, so it must not rank
    assert coding_ranking(conn) == []


def test_tied_best_scores_pick_deterministically() -> None:
    """W3 review MINOR-3: ties resolve by newest run_date, then harness name."""
    conn = connect()
    scores = json.dumps(
        {
            "leaderboards": [
                {
                    "name": "Verified",
                    "results": [
                        {"name": "zeta-agent + GPT-5", "resolved": 74.4, "date": "2025-01-01"},
                        {"name": "alpha-agent + GPT-5", "resolved": 74.4, "date": "2025-09-01"},
                    ],
                }
            ]
        }
    )
    run = RunContext(observed_at="t")
    ingest_litellm(conn, FakeRawSource("litellm", PRICING), run)
    ingest_swebench(conn, FakeRawSource("swebench", scores), run)
    reconcile(conn)
    build_price_medians(conn)
    (row,) = coding_ranking(conn)
    assert row.harness == "alpha-agent"  # newest date wins regardless of insert order
    assert row.evidence_date == "2025-09-01"


def test_even_count_median_is_middle_mean() -> None:
    """REQ-CAN-003 edge: two provider prices → median is their mean."""
    conn = connect()
    pricing = json.dumps(
        {
            "gpt-5": {
                "mode": "chat",
                "input_cost_per_token": 1e-06,
                "output_cost_per_token": 2e-06,
            },
            "azure/gpt-5": {
                "mode": "chat",
                "input_cost_per_token": 2e-06,
                "output_cost_per_token": 4e-06,
            },
        }
    )
    run = RunContext(observed_at="t")
    ingest_litellm(conn, FakeRawSource("litellm", pricing), run)
    reconcile(conn)
    build_price_medians(conn)
    in_m, out_m = conn.execute(
        "SELECT in_m, out_m FROM px_median WHERE model_id='gpt-5'"
    ).fetchone()
    assert in_m == 1.5
    assert out_m == 3.0


def test_median_of_per_source_medians_beats_outlier_source() -> None:
    """REQ-ING-006 (M2): a source with MANY cheap aliases must not outweigh another source."""
    from app.workflows.ingest import ingest_models_dev

    conn = connect()
    run = RunContext(observed_at="t")
    # litellm: ONE fair price
    ingest_litellm(
        conn,
        FakeRawSource(
            "litellm",
            json.dumps(
                {
                    "gpt-5": {
                        "mode": "chat",
                        "input_cost_per_token": 1.25e-06,
                        "output_cost_per_token": 1e-05,
                    }
                }
            ),
        ),
        run,
    )
    # models_dev: THREE dirt-cheap spellings of the same model
    cheap = {"input": 0.01, "output": 0.01}
    ingest_models_dev(
        conn,
        FakeRawSource(
            "models_dev",
            json.dumps({"openai": {"models": {name: {"cost": cheap} for name in ("gpt-5", "GPT-5", "gpt5")}}}),
        ),
        run,
    )
    reconcile(conn)
    build_price_medians(conn)
    in_m, _ = conn.execute("SELECT in_m, out_m FROM px_median WHERE model_id='gpt-5'").fetchone()
    # per-source medians: litellm=1.25, models_dev=0.01 → cross-source median = 0.63 (mean of two)
    # under the OLD flat median the three cheap rows would win outright (0.01)
    assert in_m == pytest.approx((1.25 + 0.01) / 2, abs=0.01)
    assert in_m > 0.5, "outlier source must not dominate the reference price"


def test_export_empty_ranking_does_not_crash(tmp_path: Path) -> None:
    """REQ-RANK-002 edge: empty ranking → header-only CSV + empty JSON rows."""
    csv_path, json_path = export_ranking([], tmp_path, [])
    assert read_export_csv(csv_path) == []
    # REQ-LIC-002: even an empty export carries its licence header.
    assert csv_path.read_text(encoding="utf-8").startswith("#")
    assert json.loads(json_path.read_text(encoding="utf-8"))["rows"] == []


def test_export_csv_and_json_identical_rows(tmp_path: Path) -> None:
    """REQ-RANK-002: one command → CSV + JSON with identical rows + metadata."""
    conn = connect()
    _pipeline(conn)
    ranking = coding_ranking(conn)
    meta: list[dict[str, str | int | None]] = [
        {"source": "litellm", "observed_at": "2026-08-10T00:00:00+00:00"}
    ]
    csv_path, json_path = export_ranking(ranking, tmp_path, meta)

    csv_rows = read_export_csv(csv_path)
    payload = json.loads(json_path.read_text(encoding="utf-8"))
    assert payload["note"] == BLEND_NOTE
    assert payload["generated_from"] == meta
    assert len(csv_rows) == len(payload["rows"]) == len(ranking)
    for c, j in zip(csv_rows, payload["rows"], strict=True):
        assert c["model"] == j["model"]
        assert float(c["blended_per_m"]) == j["blended_per_m"]


def test_a_tie_keeps_its_order_when_display_names_are_re_spelled() -> None:
    """#44 (D-173 clause 1): a tie was ordered by display name, so a re-spelled name moved a model
    inside the tie on a night no score moved. Two tied models whose displays swap alphabetical
    order keep their positions."""
    conn = connect()
    scores = json.dumps({"leaderboards": [{"name": "Verified", "results": [
        {"name": "live-SWE-agent + Claude 4.5 Opus", "resolved": 74.4, "date": "2025-09-01"},
        {"name": "mini-SWE-agent + GPT-5", "resolved": 74.4, "date": "2025-09-01"},
    ]}]})
    run = RunContext(observed_at="t")
    ingest_litellm(conn, FakeRawSource("litellm", PRICING), run)
    ingest_swebench(conn, FakeRawSource("swebench", scores), run)
    reconcile(conn)
    build_price_medians(conn)
    def order() -> list[str]:
        ids_by_display = dict(conn.execute("SELECT display, id FROM models").fetchall())
        return [ids_by_display[row.model] for row in coding_ranking(conn)]

    before = order()
    assert len(before) == 2
    # Re-spell both, so their alphabetical order swaps; nothing measured changed.
    first, second = before
    conn.execute("UPDATE models SET display = ? WHERE id = ?", ("Zz " + first, first))
    conn.execute("UPDATE models SET display = ? WHERE id = ?", ("Aa " + second, second))
    assert order() == before


def _tied_pair(pricing: str = PRICING) -> sqlite3.Connection:
    """Claude 4.5 Opus and GPT-5 tied on SWE-bench Verified, through the real ingest and reconcile."""
    conn = connect()
    scores = json.dumps({"leaderboards": [{"name": "Verified", "results": [
        {"name": "live-SWE-agent + Claude 4.5 Opus", "resolved": 74.4, "date": "2025-09-01"},
        {"name": "mini-SWE-agent + GPT-5", "resolved": 74.4, "date": "2025-09-01"},
    ]}]})
    run = RunContext(observed_at="t")
    ingest_litellm(conn, FakeRawSource("litellm", pricing), run)
    ingest_swebench(conn, FakeRawSource("swebench", scores), run)
    reconcile(conn)
    build_price_medians(conn)
    return conn


def test_a_tie_is_ordered_by_id_whatever_order_the_models_were_registered_in() -> None:
    """W4 Tester T1 (#44, D-173 clause 1): the test above proves a re-spelling moves nothing; this
    proves the order IS the id's. A key that is stable but is not the id -- the order the models were
    registered in, or the id descending -- passed every test."""
    conn = _tied_pair()
    ids = [model_id for (model_id,) in conn.execute("SELECT id FROM models ORDER BY id").fetchall()]
    for index, model_id in enumerate(ids):  # the table's own order becomes the reverse of the ids'
        conn.execute("UPDATE models SET rowid = ? WHERE id = ?", (10_000 - index, model_id))
    ids_by_display = dict(conn.execute("SELECT display, id FROM models").fetchall())
    order = [ids_by_display[row.model] for row in coding_ranking(conn)]
    assert len(order) == 2
    assert order == sorted(order)


def test_the_value_and_budget_picks_take_a_price_tie_in_the_rankings_order() -> None:
    """W4 Tester T2 (#44, D-173 clause 1): `first_cheapest` is tested alone; this holds the two picks
    that call it. Two models tied on score AND price, re-spelled so that their names sort against
    their ids: every pick names the first by id."""
    from app.workflows.recommend import recommend

    price = {"mode": "chat", "input_cost_per_token": 1.25e-06, "output_cost_per_token": 1e-05}
    conn = _tied_pair(json.dumps({"gpt-5": price, "claude-4-5-opus": price}))
    conn.execute("UPDATE models SET display = 'Zz ' || display WHERE id = (SELECT min(id) FROM models)")
    conn.execute("UPDATE models SET display = 'Aa ' || display WHERE id = (SELECT max(id) FROM models)")
    (first,) = conn.execute("SELECT display FROM models ORDER BY id LIMIT 1").fetchone()
    answer = recommend(conn, "unlimited", "coding")
    assert answer is not None and answer.frontier_size == 2
    assert [pick.model for pick in answer.picks] == [first, first, first]
