"""M5 W2 effort parsing, storage, ranking, and disclosure (REQ-CAN-005/-REC-011)."""

from __future__ import annotations

import json
import os
from pathlib import Path

import pytest

from app.clients.deepswe import parse_deepswe
from app.clients.fakes import FakeRawSource
from app.workflows.categories import CATEGORIES
from app.workflows.coverage import main as coverage_main
from app.workflows.ingest import RunContext, ingest_swebench
from app.workflows.rank import (
    build_price_medians,
    category_ranking,
    export_ranking,
    read_export_csv,
)
from app.workflows.recommend import main
from app.workflows.registry import canonicalize, resolve_effort
from app.workflows.schema import EFFORT_LEVELS, connect

from .agentic_board import pin_agentic_to_deepswe

SOURCE_URL = "https://epoch.ai/data/benchmark_data.zip#deepswe_external.csv"


@pytest.mark.parametrize("separator", ["_", "-"])
@pytest.mark.parametrize("effort", EFFORT_LEVELS)
def test_effort_suffix_family_is_removed_before_base_registry_rule(
    separator: str, effort: str
) -> None:
    """REQ-CAN-005: every effort suffix is data, never swallowed by a base rule."""
    raw = f"claude-opus-5{separator}{effort}"
    resolved = resolve_effort(raw)
    assert resolved.model_name == "claude-opus-5"
    assert resolved.effort == effort
    assert canonicalize(resolved.model_name) == canonicalize(raw)


def test_model_family_max_is_not_misread_as_effort() -> None:
    """REQ-CAN-005: Qwen's model-family token remains part of the model identity."""
    resolved = resolve_effort("qwen3.7-max")
    assert resolved.model_name == "qwen3.7-max"
    assert resolved.effort is None


def test_explicit_effort_wins_suffix_conflict_and_unknown_is_visible() -> None:
    """REQ-CAN-005: column precedence is deterministic; conflict/unknown are counted."""
    raw = """Model version,Pass@1,Harness,Reasoning effort,Release date
claude-opus-5_max,0.70,mini-swe-agent,medium,2026-07-01
gpt-5.6-sol_xhigh,0.68,mini-swe-agent,,2026-07-01
kimi-k2.7-code,0.30,mini-swe-agent,,2026-07-01
"""
    rows, stats = parse_deepswe(raw, source="epoch_deepswe_external", source_url=SOURCE_URL)
    assert [(r.raw_name, r.effort, r.run_date) for r in rows] == [
        ("claude-opus-5_max", "medium", None),
        ("gpt-5.6-sol_xhigh", "xhigh", None),
    ]
    assert [r.score for r in rows] == [70.0, 68.0]
    assert stats.skipped == 1
    assert stats.unknown_effort == 1
    assert stats.conflicts == 1


def test_suffix_effort_is_stored_through_existing_ingest_entrypoint() -> None:
    """REQ-CAN-005: suffix inference reaches the persisted score, not only a helper."""
    payload = json.dumps(
        {
            "leaderboards": [
                {
                    "name": "Verified",
                    "results": [{"name": "agent + Claude Opus 5_max", "resolved": 70.0}],
                }
            ]
        }
    )
    conn = connect()
    ingest_swebench(conn, FakeRawSource("swebench", payload), RunContext(observed_at="t"))
    assert conn.execute("SELECT effort FROM scores").fetchone() == ("max",)


def _effort_cli_db(path: Path) -> None:
    conn = connect(str(path))
    conn.executemany(
        "INSERT INTO models (id, display, vendor) VALUES (?,?,?)",
        [
            ("claude-5-opus", "Claude Opus 5", "Anthropic"),
            ("gpt-5.6-sol", "GPT-5.6 Sol", "OpenAI"),
        ],
    )
    conn.executemany(
        "INSERT INTO pricing (alias, model_id, input_per_m, output_per_m, source,"
        " source_url, observed_at) VALUES (?,?,?,?,?,?,?)",
        [
            ("claude-opus-5", "claude-5-opus", 10.0, 20.0, "prices", "https://p", "t"),
            ("gpt-5.6-sol", "gpt-5.6-sol", 1.0, 4.0, "prices", "https://p", "t"),
        ],
    )
    conn.execute(
        "INSERT INTO plan_config (id, staleness_days, cap_dusuk, cap_orta) VALUES (1,30,10,25)"
    )
    conn.executemany(
        "INSERT INTO plans (id, provider, name, monthly_usd, currency, region, limits,"
        " source_url, last_verified, observed_at) VALUES (?,?,?,?,?,?,?,?,?,?)",
        [
            (
                "claude-plan",
                "Anthropic",
                "Claude Plan",
                20.0,
                "USD",
                "US",
                "verbatim",
                "https://plans/claude",
                "2026-08-15",
                "2026-08-16T00:00:00+00:00",
            ),
            (
                "gpt-plan",
                "OpenAI",
                "GPT Plan",
                10.0,
                "USD",
                "US",
                "verbatim",
                "https://plans/gpt",
                "2026-08-15",
                "2026-08-16T00:00:00+00:00",
            ),
        ],
    )
    conn.executemany(
        "INSERT INTO plan_models (plan_id, raw_name, model_id) VALUES (?,?,?)",
        [
            ("claude-plan", "Claude Opus 5", "claude-5-opus"),
            ("gpt-plan", "GPT-5.6 Sol", "gpt-5.6-sol"),
        ],
    )
    conn.executemany(
        "INSERT INTO scores (model_id, raw_name, benchmark, metric, score, harness, effort,"
        " source, source_url, observed_at) VALUES (?,?,?,?,?,?,?,?,?,?)",
        [
            (
                "claude-5-opus",
                "claude-opus-5_high",
                "DeepSWE",
                "% resolved",
                65.0,
                "mini-swe-agent",
                "high",
                "epoch_deepswe_external",
                SOURCE_URL,
                "t",
            ),
            (
                "gpt-5.6-sol",
                "gpt-5.6-sol_high",
                "DeepSWE",
                "% resolved",
                60.0,
                "mini-swe-agent",
                "high",
                "epoch_deepswe_external",
                SOURCE_URL,
                "t",
            ),
            (
                "gpt-5.6-sol",
                "gpt-5.6-sol_max",
                "DeepSWE",
                "% resolved",
                75.0,
                "mini-swe-agent",
                "max",
                "epoch_deepswe_external",
                SOURCE_URL,
                "t",
            ),
            (
                "claude-5-opus",
                "claude-opus-5_low",
                "DeepSWE",
                "% resolved",
                40.0,
                "mini-swe-agent",
                "low",
                "epoch_deepswe_external",
                SOURCE_URL,
                "t",
            ),
            (
                "claude-5-opus",
                "claude-opus-5_max_foreign_harness",
                "DeepSWE",
                "% resolved",
                99.0,
                "foreign-agent",
                "max",
                "epoch_deepswe_external",
                SOURCE_URL,
                "t",
            ),
            (
                "claude-5-opus",
                "claude-opus-5_max_foreign_source",
                "DeepSWE",
                "% resolved",
                98.0,
                "mini-swe-agent",
                "max",
                "other_deepswe_copy",
                "https://other.example/board.csv",
                "t",
            ),
            # Adversarial rows: neither a foreign harness nor a foreign source may
            # supply the range disclosed beside mini-swe-agent/Epoch evidence.
            (
                "gpt-5.6-sol",
                "gpt-5.6-sol_max_foreign_harness",
                "DeepSWE",
                "% resolved",
                99.0,
                "foreign-agent",
                "max",
                "epoch_deepswe_external",
                SOURCE_URL,
                "t",
            ),
            (
                "gpt-5.6-sol",
                "gpt-5.6-sol_max_foreign_source",
                "DeepSWE",
                "% resolved",
                98.0,
                "mini-swe-agent",
                "max",
                "other_deepswe_copy",
                "https://other.example/board.csv",
                "t",
            ),
        ],
    )
    # M7-W2: `recommend()` no longer builds the price medians; `app.workflows.build` does.
    # A fixture standing in for a shipped artifact must do that last step too.
    build_price_medians(conn)
    conn.commit()
    conn.close()


def test_live_recommendation_ranks_high_and_discloses_higher_effort(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """REQ-REC-011: the real CLI ranks one DATA level and publishes the range."""
    pin_agentic_to_deepswe(monkeypatch)  # D-265: the effort contract is read on DeepSWE, the board it was written for
    db = tmp_path / "advisor.db"
    _effort_cli_db(db)
    assert main(["--db", str(db), "--task", "agentic-coding"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["ranking_effort"] == "high"
    assert all(pick["effort"] == "high" for pick in out["picks"])

    by_model = {pick["model"]: pick for pick in out["picks"]}
    gpt = by_model["GPT-5.6 Sol"]
    assert gpt["score"] == 60.0  # max=75 exists but never enters high-level ordering
    assert (gpt["higher_effort"], gpt["higher_effort_score"]) == ("max", 75.0)
    assert "max effort" in gpt["effort_note"]
    assert "75.0 points" in gpt["effort_note"]

    claude = by_model["Claude Opus 5"]
    assert claude["higher_effort"] is None
    assert claude["effort_note"] == (
        "This model was ranked at high effort; the same harness and source "
        "publish no comparable result at a higher effort."
    )
    assert "only" not in claude["effort_note"]  # low evidence also exists


def test_live_subscription_answer_carries_the_same_effort_contract(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """REQ-REC-011: the plan CLI cannot drop the effort/range disclosure."""
    pin_agentic_to_deepswe(monkeypatch)  # D-265: the effort contract is read on DeepSWE, the board it was written for
    db = tmp_path / "advisor.db"
    _effort_cli_db(db)
    assert (
        main(
            [
                "--db",
                str(db),
                "--task",
                "agentic-coding",
                "--subscription",
            ]
        )
        == 0
    )
    out = json.loads(capsys.readouterr().out)
    assert out["ranking_effort"] == "high"
    by_model = {pick["scored_by_model"]: pick for pick in out["picks"]}
    assert by_model["GPT-5.6 Sol"]["score"] == 60.0
    assert by_model["GPT-5.6 Sol"]["higher_effort_score"] == 75.0
    assert "max effort" in by_model["GPT-5.6 Sol"]["effort_note"]
    assert by_model["Claude Opus 5"]["effort_note"] == (
        "This model was ranked at high effort; the same harness and source "
        "publish no comparable result at a higher effort."
    )
    assert "only" not in by_model["Claude Opus 5"]["effort_note"]


def test_ranking_export_rounds_every_score_without_rounding_internal_math(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """D-109/REQ-REC-011: raw selection, one-decimal CSV+JSON boundary."""
    pin_agentic_to_deepswe(monkeypatch)  # D-265: the effort contract is read on DeepSWE, the board it was written for
    db = tmp_path / "advisor.db"
    _effort_cli_db(db)
    conn = connect(str(db))
    conn.execute("UPDATE scores SET score = 60.555 WHERE raw_name = 'gpt-5.6-sol_high'")
    conn.execute("UPDATE scores SET score = 75.555 WHERE raw_name = 'gpt-5.6-sol_max'")
    build_price_medians(conn)
    ranking = category_ranking(conn, CATEGORIES["agentic-coding"])
    gpt = next(row for row in ranking if row.model == "GPT-5.6 Sol")
    assert (gpt.score, gpt.higher_effort_score) == (60.555, 75.555)

    csv_path, json_path = export_ranking(ranking, tmp_path, [], category="agentic-coding")
    json_gpt = next(
        row for row in json.loads(json_path.read_text(encoding="utf-8"))["rows"] if row["model"] == "GPT-5.6 Sol"
    )
    assert (json_gpt["score"], json_gpt["higher_effort_score"]) == (60.6, 75.6)
    csv_gpt = next(row for row in read_export_csv(csv_path) if row["model"] == "GPT-5.6 Sol")
    assert (csv_gpt["score"], csv_gpt["higher_effort_score"]) == ("60.6", "75.6")


def test_coverage_entrypoint_requires_the_category_effort(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    """REQ-CAN-005: max-only evidence cannot make a high-policy plan scoreable."""
    pin_agentic_to_deepswe(monkeypatch)  # D-265: the effort contract is read on DeepSWE, the board it was written for
    db = tmp_path / "advisor.db"
    _effort_cli_db(db)
    conn = connect(str(db))
    conn.execute("INSERT INTO models VALUES ('grok-4.6', 'Grok 4.6', 'xAI')")
    conn.execute(
        "INSERT INTO plans (id, provider, name, monthly_usd, currency, region, limits,"
        " source_url, last_verified, observed_at) VALUES (?,?,?,?,?,?,?,?,?,?)",
        (
            "max-only-plan",
            "xAI",
            "Max Only Plan",
            15.0,
            "USD",
            "US",
            "verbatim",
            "https://plans/max-only",
            "2026-08-15",
            "2026-08-16T00:00:00+00:00",
        ),
    )
    conn.execute(
        "INSERT INTO plan_models (plan_id, raw_name, model_id) VALUES (?,?,?)",
        ("max-only-plan", "Grok 4.6", "grok-4.6"),
    )
    score_values = (
        "grok-4.6_max",
        "DeepSWE",
        "% resolved",
        80.0,
        "mini-swe-agent",
        "max",
        "epoch_deepswe_external",
        SOURCE_URL,
        "t",
    )
    conn.execute(
        "INSERT INTO scores (raw_name, benchmark, metric, score, harness, effort, source,"
        " source_url, observed_at, model_id) VALUES (?,?,?,?,?,?,?,?,?, 'grok-4.6')",
        score_values,
    )
    conn.commit()
    conn.close()

    assert coverage_main(["--db", str(db), "--today", "2026-08-16"]) == 1
    first = json.loads(capsys.readouterr().out)
    agentic = next(row for row in first["plan_coverage"] if row["category"] == "agentic-coding")
    assert "Max Only Plan" in agentic["unscoreable_no_scores"]

    conn = connect(str(db))
    conn.execute(
        "INSERT INTO scores (raw_name, benchmark, metric, score, harness, effort, source,"
        " source_url, observed_at, model_id) VALUES (?,?,?,?,?,?,?,?,?, 'grok-4.6')",
        ("grok-4.6_high", *score_values[1:5], "high", *score_values[6:]),
    )
    conn.commit()
    conn.close()
    assert coverage_main(["--db", str(db), "--today", "2026-08-16"]) == 1
    second = json.loads(capsys.readouterr().out)
    agentic = next(row for row in second["plan_coverage"] if row["category"] == "agentic-coding")
    assert "Max Only Plan" in agentic["scoreable"]


@pytest.mark.needs("epoch")
def test_real_deepswe_shape_has_one_disclosed_unknown_effort() -> None:
    """REQ-CAN-005 contract: owner-fetched 50-row DeepSWE shape stays understood."""
    bundle = Path(os.environ["EPOCH_DATA_DIR"])
    raw = (bundle / "deepswe_external.csv").read_text(encoding="utf-8-sig")
    rows, stats = parse_deepswe(raw, source="epoch_deepswe_external", source_url=SOURCE_URL)
    assert len(rows) == 49
    assert stats == type(stats)(skipped=1, unknown_effort=1, conflicts=0)
    assert {row.effort for row in rows} == set(EFFORT_LEVELS)
    assert all(row.run_date is None for row in rows)


def test_pick_publishes_the_effort_of_its_evidence_not_the_category_policy() -> None:
    """M5 security review BLOCKING-1 citing test: `effort` is EVIDENCE, not policy.

    `coding` has no ranking effort, so the first cut published `effort: null` on every
    coding pick — including one whose selected row was a MAX-effort run. The CSV export
    of the same ranking printed `effort,max` for that model, so two artifacts of one run
    contradicted each other, and Trap 2 of the signed plan shipped in the payload.

    The replaced version of this guard asserted `spec.ranking_effort is None` on a list
    it had just filtered by that same predicate — a tautology, which is precisely why
    the defect survived four waves of green gates.
    """
    from app.workflows.categories import CATEGORIES
    from app.workflows.recommend import recommend
    from app.workflows.schema import connect
    from app.workflows.subscribe import recommend_subscription

    spec = CATEGORIES["coding"]
    assert spec.ranking_effort is None, "fixture assumes an effort-free category"

    conn = connect()
    conn.execute("INSERT INTO models (id, display, vendor) VALUES ('m','Model M','Vendor')")
    conn.execute(
        "INSERT INTO pricing (alias, model_id, input_per_m, output_per_m, source,"
        " source_url, observed_at) VALUES ('m','m',1.0,2.0,'litellm','https://x','t')"
    )
    # One row, explicitly a MAX-effort run — exactly the live GLM-5.2 shape.
    conn.execute(
        "INSERT INTO scores (model_id, raw_name, benchmark, metric, score, harness,"
        " effort, run_date, source, source_url, observed_at)"
        " VALUES ('m','m_max',?,?,78.7,'inspect_ai','max','2026-06-25',"
        "'epoch_swe_bench_verified','https://x','t')",
        (spec.primary_benchmark, spec.metric),
    )
    conn.commit()

    build_price_medians(conn)  # M7-W2: production builds these in app.workflows.build
    rec = recommend(conn, "unlimited", "coding")
    assert rec is not None
    pick = rec.picks[0]
    assert pick.score == 78.7
    # The payload must not call a max-effort run effortless.
    assert pick.effort == "max"
    assert rec.ranking_effort is None  # the POLICY is still stated, separately
    assert pick.effort_note is not None
    assert "max" in pick.effort_note

    # The SUBSCRIPTION engine has its own `_pick` and carried the identical defect —
    # a mutant restored in only one of the two files must not stay green.
    from app.workflows.ingest import RunContext
    from app.workflows.plans import ingest_plans
    from app.workflows.registry import reconcile_plans

    plan_doc = """
schema: 1
staleness_days: 30
budget_caps_usd: {low: 10, medium: 25, unlimited: null}
plans:
  - id: only-plan
    provider: ProvCo
    name: Only Plan
    monthly_usd: 20
    currency: USD
    region: US
    limits: single-plan effort fixture
    included_models: [Gemini 3.1 Pro]
    source_url: https://provco.example/pricing
    last_verified: 2026-08-15
"""
    ingest_plans(conn, plan_doc, RunContext())
    reconcile_plans(conn)
    conn.execute(
        "INSERT OR IGNORE INTO models (id, display, vendor)"
        " VALUES ('gemini-3.1-pro','Gemini 3.1 Pro','Google')"
    )
    conn.execute(
        "INSERT INTO scores (model_id, raw_name, benchmark, metric, score, harness,"
        " effort, run_date, source, source_url, observed_at)"
        " VALUES ('gemini-3.1-pro','g_max',?,?,80.0,'inspect_ai','max','2026-06-25',"
        "'epoch_swe_bench_verified','https://x','t')",
        (spec.primary_benchmark, spec.metric),
    )
    conn.execute("UPDATE plan_models SET model_id = 'gemini-3.1-pro'")
    conn.commit()

    sub = recommend_subscription(conn, "unlimited", "coding")
    assert sub is not None
    assert sub.picks[0].score == 80.0
    assert sub.picks[0].effort == "max"
    assert sub.picks[0].effort_note is not None and "max" in sub.picks[0].effort_note
    conn.close()


def test_comparison_across_unequal_effort_is_disclosed() -> None:
    """M5 quality gate citing test: an unequal comparison must at least be VISIBLE.

    `coding` has no effort policy, so it ranks whatever each board published. On the
    owner's live Epoch board that means 83.5 at `max` above 78.7 at an unstated level.
    No model mixes efforts with itself there, so nothing is overstated per model — what
    was unstated is that the models are not compared at equal effort. Silence about that
    is the quiet half of Trap 2.
    """
    from app.workflows.categories import CATEGORIES
    from app.workflows.recommend import recommend
    from app.workflows.schema import connect

    spec = CATEGORIES["coding"]
    assert spec.ranking_effort is None

    conn = connect()
    for i, (model, score, effort, price) in enumerate(
        [("hi", 83.5, "max", 9.0), ("lo", 78.7, "unspecified", 1.0)]
    ):
        conn.execute("INSERT INTO models (id, display, vendor) VALUES (?,?,?)", (model, model, "V"))
        conn.execute(
            "INSERT INTO pricing (alias, model_id, input_per_m, output_per_m, source,"
            " source_url, observed_at) VALUES (?,?,?,?,'litellm','https://x','t')",
            (model, model, price, price),
        )
        conn.execute(
            "INSERT INTO scores (model_id, raw_name, benchmark, metric, score, harness,"
            " effort, run_date, source, source_url, observed_at)"
            " VALUES (?,?,?,?,?,'inspect_ai',?,'2026-06-25','epoch_swe_bench_verified',"
            "'https://x','t')",
            (model, f"{model}_{i}", spec.primary_benchmark, spec.metric, score, effort),
        )
    conn.commit()

    build_price_medians(conn)  # M7-W2: production builds these in app.workflows.build
    rec = recommend(conn, "unlimited", "coding")
    assert rec is not None
    assert rec.effort_mix_notice is not None
    assert "max" in rec.effort_mix_notice and "unspecified" in rec.effort_mix_notice

    # ...and it stays SILENT when every compared answer is from one level.
    conn.execute("UPDATE scores SET effort = 'max'")
    conn.commit()
    same = recommend(conn, "unlimited", "coding")
    assert same is not None
    assert same.effort_mix_notice is None
    conn.close()
