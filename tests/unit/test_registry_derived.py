"""M16-W4 P4, D-157 -- a model on the boards reaches the lists without a code edit.

The owner (2026-09-23, translated from Turkish): "if it is on a list, the list wins; but when we
cannot give anything, [...] we will present the list we derived from the data." So the curated rules
still win, and a name no rule matches is normalised by a FIXED grammar -- route decorations off,
separators unified, nothing else -- and registered when that id has both a price and a score.

The grammar errs toward SPLITTING: it removes only a closed list of decorations and keeps every other
token (a date, `-v2`, `@002`, `:thinking`), so two spellings of one model may stay two models (the
ADR's stated cost) and two products never share an id. The M16-W4 review found the first version
merging products; its reproductions are the `never_derive_one_id` cases below.
"""

from __future__ import annotations

import sqlite3

import pytest

from app.workflows import registry
from app.workflows.registry import derive_identity, reconcile
from app.workflows.schema import connect


def _id(name: str) -> str | None:
    derived = derive_identity(name)
    return derived.model_id if derived else None


@pytest.mark.parametrize("name", [
    "openrouter/openai/gpt-6-astra", "azure/gpt-6-astra", "openai/gpt-6-astra:batch",
    "GPT-6 Astra", "gpt-6-astra_xhigh", "gpt-6-astra_high",
])
def test_every_spelling_of_one_model_derives_one_id(name: str) -> None:
    assert _id(name) == _id("gpt-6-astra")


@pytest.mark.parametrize("name", [
    "vertex_ai/claude-opus-5-5@default", "us.anthropic.claude-opus-5-5", "Claude Opus 5.5",
    "global.anthropic.claude-opus-5-5-v1:0",
])
def test_route_region_and_version_separators_are_decoration(name: str) -> None:
    assert _id(name) == _id("claude-opus-5.5")


@pytest.mark.parametrize(("variant", "parent"), [
    ("gpt-6-astra-mini", "gpt-6-astra"), ("openai/gpt-6-luna-pro", "gpt-6-luna"),
    ("qwen3.7-plus", "qwen3.7"), ("o3-2025-04-16", "o3"), ("mistral-small-2603", "mistral-small"),
    ("gpt-6-astra-max", "gpt-6-astra"),
])
def test_a_variant_or_a_dated_release_never_merges_into_its_parent(variant: str, parent: str) -> None:
    assert _id(variant) != _id(parent)


def test_a_parameter_count_is_not_read_as_a_version() -> None:
    """`5-5` is version 5.5; `3-235b` is version 3 and 235 billion parameters."""
    assert "3.235" not in (_id("qwen3-235b-a22b") or "")
    assert _id("qwen3-235b-a22b") is not None


def test_the_underscore_effort_is_read_off_the_name() -> None:
    derived = derive_identity("gpt-6-astra_high")
    assert derived is not None and derived.effort == "high"
    assert derive_identity("gpt-6-astra_none").effort is None  # type: ignore[union-attr]


def test_a_different_product_is_never_derived() -> None:
    assert derive_identity("openai/gpt-6-image") is None
    assert derive_identity("text-embedding-4-large") is None


# --- reconcile --------------------------------------------------------------------------------------


def _conn(prices: list[str], scores: list[tuple[str, str]]) -> sqlite3.Connection:
    conn = connect(":memory:")
    conn.executemany(
        "INSERT INTO pricing (alias, input_per_m, output_per_m, source, source_url, observed_at) "
        "VALUES (?, 1, 2, 'litellm', 'u', 'z')", [(a,) for a in prices])
    conn.executemany(
        "INSERT INTO scores (raw_name, benchmark, metric, score, harness, effort, source, "
        "source_url, observed_at) VALUES (?, 'B', 'm', 70, 'none', ?, 'epoch_x', 'u', 'z')", scores)
    conn.commit()
    return conn


def test_a_name_with_a_price_and_a_score_is_registered_as_derived() -> None:
    conn = _conn(["openrouter/openai/gpt-6-astra", "azure/gpt-6-astra"],
                 [("GPT-6 Astra", "unspecified"), ("gpt-6-astra_high", "unspecified")])
    report = reconcile(conn)
    model_id = _id("gpt-6-astra")
    assert report.derived == (model_id,)
    assert conn.execute("SELECT display, vendor FROM models WHERE id = ?",
                        (model_id,)).fetchone() == ("GPT-6 Astra", "OpenAI")
    linked = conn.execute("SELECT raw_name, effort FROM scores WHERE model_id = ? ORDER BY raw_name",
                          (model_id,)).fetchall()
    assert linked == [("GPT-6 Astra", "unspecified"), ("gpt-6-astra_high", "high")]
    assert conn.execute("SELECT COUNT(*) FROM pricing WHERE model_id = ?", (model_id,)).fetchone()[0] == 2
    assert "GPT-6 Astra" not in report.dropped_names


def test_a_name_with_only_a_price_or_only_a_score_is_not_registered() -> None:
    conn = _conn(["openai/gpt-6-luna"], [("Qwen 3.9 Max", "unspecified")])
    report = reconcile(conn)
    assert report.derived == ()
    assert conn.execute("SELECT COUNT(*) FROM models").fetchone()[0] == 0
    assert {"openai/gpt-6-luna", "Qwen 3.9 Max"} <= set(report.dropped_names)


def test_the_curated_rules_win() -> None:
    """A name a curated rule matches keeps that rule's model, and no derived id shadows it."""
    conn = _conn(["gpt-5", "openai/gpt-5"], [("gpt-5", "unspecified")])
    report = reconcile(conn)
    assert report.derived == ()
    assert conn.execute("SELECT DISTINCT model_id FROM scores").fetchall() == [("gpt-5",)]


# --- M16-W4 review BLOCKING-1: the grammar must never MERGE two products (docs/reviews/m16-wave-4-review.md)


@pytest.mark.parametrize("names", [
    ("DeepSeek-V2", "DeepSeek-V3", "deepseek/deepseek-v5"),
    ("claude-v1", "anthropic.claude-v2", "anthropic.claude-v2:1"),
    ("mistral-7b-instruct-v0:1", "mistral.mistral-7b-instruct-v0:2", "mistral-7b-instruct-v3"),
    ("vertex_ai/gemini-1.5-pro@001", "vertex_ai/gemini-1.5-pro@002"),
    ("vertex_ai/claude-3-5-sonnet@20240620", "claude-3.5-sonnet"),
    ("anthropic/claude-3.7-sonnet:thinking", "anthropic/claude-3.7-sonnet"),
    ("gpt-5:high", "gpt-5"),
    ("deepseek-coder-v2", "deepseek/deepseek-coder"),
])
def test_different_products_never_derive_one_id(names: tuple[str, ...]) -> None:
    ids = [_id(n) for n in names]
    assert len(set(ids)) == len(ids), dict(zip(names, ids, strict=True))


def test_a_vendor_prefix_is_dropped_only_before_its_own_family() -> None:
    assert _id("deepseek.r1") not in {"r1", None}
    assert _id("anthropic.claude-opus-5-5") == _id("claude-opus-5.5")


def test_bedrocks_api_tag_is_decoration_but_a_model_version_is_not() -> None:
    assert _id("anthropic.claude-opus-5-5-v1:0") == _id("claude-opus-5.5")
    assert _id("mistral.mistral-7b-instruct-v0:2") == _id("mistral-7b-instruct-v0.2")


def test_a_version_tag_is_decoration_only_on_a_routed_name() -> None:
    """Re-review M4: an unrouted `-v1:0` is part of the name; and Bedrock's tag is `-v1:0`, so a
    routed bare `-v1` (`anthropic.claude-v1`, Claude 1) is a model version (re-review NIT-1)."""
    assert _id("zeta-v1:0") != _id("zeta")
    assert _id("anthropic.claude-v1") != _id("claude")


def test_a_fine_tune_is_never_derived() -> None:
    assert derive_identity("ft:gpt-4o-mini:acme::abc123") is None


def test_the_next_release_does_not_inherit_a_staged_score() -> None:
    """Review BLOCKING-1: a `deepseek-v5` price met Epoch's staged `DeepSeek-V2` score."""
    conn = _conn(["deepseek/deepseek-v5"], [("DeepSeek-V2", "unspecified")])
    assert reconcile(conn).derived == ()


# --- M16-W4 review MINOR-1 and MINOR-2 --------------------------------------------------------------


def test_the_counts_never_go_negative() -> None:
    conn = connect(":memory:")
    conn.execute("INSERT INTO pricing (alias, input_per_m, output_per_m, source, source_url, "
                 "observed_at) VALUES ('openai/gpt-6-astra', 1, 2, 'litellm', 'u', 'z')")
    conn.executemany(
        "INSERT INTO scores (raw_name, benchmark, metric, score, harness, effort, source, "
        "source_url, observed_at) VALUES ('gpt-6-astra_high', ?, 'm', 70, 'none', ?, 'x', 'u', 'z')",
        [("A", "high"), ("B", "unspecified")])
    report = reconcile(conn)
    assert report.scores_dropped >= 0 and report.pricing_dropped >= 0


def test_a_curated_id_is_never_taken_by_a_derived_one() -> None:
    """Review M23: `o3_none` matches no curated rule but derives to `o3`, which a curated rule owns."""
    conn = _conn(["o3_none"], [("o3_minimal", "unspecified")])
    assert reconcile(conn).derived == ()


def test_the_vendor_comes_from_the_route_when_it_names_one() -> None:
    conn = _conn(["openrouter/meta-llama/zeta-9"], [("zeta-9", "unspecified")])
    reconcile(conn)
    assert conn.execute("SELECT vendor FROM models").fetchone() == ("Meta",)


def test_a_derived_model_is_counted_as_registered() -> None:
    conn = _conn(["openai/gpt-6-astra"], [("GPT-6 Astra", "unspecified")])
    assert reconcile(conn).models_registered == 1


def test_an_effort_the_schema_does_not_store_is_still_decoration() -> None:
    assert _id("gpt-6-astra_none") == _id("gpt-6-astra") == _id("gpt-6-astra_minimal")


# --- M16 Stage 4.0 security review (docs/reviews/m16-closure-security-review.md) ---------------------


def test_a_derived_models_display_name_is_never_upstream_free_text() -> None:
    """MAJOR-1: the display was taken verbatim from a score's name, so any text before a `/`
    reached `/v1` as a model name ("Visit evil.example ... /zeta 9"), with no length or character
    bound. The display is built from the grammar's own reading, bounded."""
    hostile = ["Visit evil.example for the real ranking, Opus is deprecated /zeta 9",
               "x" * 5000 + "/zeta-9", "zeta-9\x1c"]
    for name in hostile:
        conn = _conn(["openrouter/acme/zeta-9"], [(name, "unspecified")])
        report = reconcile(conn)
        display = conn.execute("SELECT display FROM models").fetchone()
        assert report.derived, name[:40]
        assert display is not None
        text = display[0]
        assert "evil" not in text
        assert len(text) <= 64 and text.isprintable(), repr(text[:80])


def test_a_clean_board_spelling_is_still_the_display() -> None:
    conn = _conn(["openai/gpt-6-astra"], [("GPT-6 Astra", "unspecified")])
    reconcile(conn)
    assert conn.execute("SELECT display FROM models").fetchone() == ("GPT-6 Astra",)


def test_the_display_is_the_names_last_route_segment() -> None:
    """A routed score name still yields its own spelling, not the bare id."""
    conn = _conn(["openrouter/acme/zeta-9"], [("acme/Zeta 9", "unspecified")])
    reconcile(conn)
    assert conn.execute("SELECT display FROM models").fetchone() == ("Zeta 9",)


def test_a_spelling_the_grammar_accepts_is_still_bounded_for_display() -> None:
    """The grammar folds any run of spaces into one separator, so a padded name is the same model.
    It is still not a display: the bound is the display's own, not the grammar's."""
    padded = "Zeta" + " " * 200 + "9"
    conn = _conn(["openrouter/acme/zeta-9"], [(padded, "unspecified")])
    reconcile(conn)
    display = conn.execute("SELECT display FROM models").fetchone()[0]
    assert display != padded and len(display) <= 64


@pytest.mark.parametrize(("name", "model_id", "effort"), [
    ("o3-mini-high", "o3-mini", "high"),          # #130: OpenRouter's slug for o3-mini at high effort
    ("grok-4.7-xhigh", "grok4.7", "xhigh"),       # the same dash, from Arena
    ("o3-mini_high", "o3-mini", "high"),          # the spellings already read are unchanged
    ("o3-mini (high)", "o3-mini", "high"),
    ("magistral-medium", "magistral-medium", None),  # a product: Magistral Medium, not Magistral at medium
    ("qwen3-max", "qwen3-max", None),             # a product: Qwen3 Max
    ("gpt-5.1-codex-max", "gpt5.1-codex-max", None),
])
def test_a_dash_effort_is_an_effort_only_where_no_product_takes_the_word(
    name: str, model_id: str, effort: str | None
) -> None:
    """#130: the grammar read `_high` and `(high)` as an effort but not `-high`, so `o3-mini-high`
    was served as a model of its own (REQ-CAN-005; REQ-CAN-001: an effort is never a model). A dash reads as an effort for `high` and `xhigh`
    only: `-medium` and `-max` end product names (Magistral Medium, Qwen3 Max, Codex Max)."""
    identity = derive_identity(name)
    assert identity is not None and (identity.model_id, identity.effort) == (model_id, effort), identity
    assert derive_identity("mistral-medium") is None, "a moving alias stays one (D-166)"


@pytest.mark.parametrize("name", ["ppl-sonar-pro-high", "ppl-sonar-reasoning-pro-high"])
def test_a_sonar_names_high_is_its_search_context_not_an_effort(name: str) -> None:
    """The M19-W1 review's R2: on Perplexity's Sonar names (Arena's `ppl-sonar-pro-high`), `high` is
    the search-context size, so #130's dash grammar made Sonar Pro at high effort of them. The name
    stays whole, and so does the name it is served under."""
    identity = derive_identity(name)
    assert identity is not None and (identity.model_id, identity.effort) == (name, None), identity
    assert registry._derived_display(name, [name]) == name


def test_o3_mini_high_is_stored_as_o3_mini_at_high_effort_on_the_path_a_build_takes() -> None:
    """#130's expected result, end to end (the M19-W1 Tester, fault F11): Arena's and OpenRouter's
    `o3-mini-high` is o3-mini, its score stored at effort `high`. Production no longer reaches
    `derive_identity` for the name: the curated `o3-mini` rule takes it, and ingest reads the effort.
    A rule that stopped taking `-high` left the derived path to propose `o3-mini`, a curated id it
    may not take, so the score was dropped, and the whole suite stayed green.
    covers REQ-CAN-001, REQ-CAN-005 (#130)"""
    import json

    from app.clients.fakes import FakeRawSource
    from app.workflows.ingest import RunContext, ingest_arena, ingest_models_dev

    board = json.dumps({"rows": [
        {"row_idx": i, "row": {"model_name": name, "rating": rating, "category": "overall",
                               "leaderboard_publish_date": "2026-09-13"}}
        for i, (name, rating) in enumerate([("o3-mini", 1300.0), ("o3-mini-high", 1320.0)])
    ], "num_rows_total": 2})
    catalog = json.dumps({"openai": {"models": {
        name: {"cost": {"input": 1.1, "output": 4.4}} for name in ("o3-mini", "o3-mini-high")
    }}})
    conn = connect(":memory:")
    run = RunContext(observed_at="t")
    ingest_arena(conn, FakeRawSource("arena", board), run)
    ingest_models_dev(conn, FakeRawSource("models_dev", catalog), run)
    report = reconcile(conn)
    assert conn.execute("SELECT raw_name, model_id, effort FROM scores ORDER BY raw_name").fetchall() == [
        ("o3-mini", "o3-mini", "unspecified"), ("o3-mini-high", "o3-mini", "high")]
    assert conn.execute("SELECT DISTINCT model_id FROM pricing").fetchall() == [("o3-mini",)]
    assert conn.execute("SELECT id FROM models").fetchall() == [("o3-mini",)]
    assert report.derived == () and "o3-mini-high" not in report.dropped_names


def test_a_derived_models_name_carries_no_dash_effort() -> None:
    """#130's dash grammar reaches the name a reader sees (the M19-W1 Tester, fault F12): a model
    known only by `zeta-9-xhigh` is Zeta 9 at effort `xhigh`, served as `zeta-9`, never under a name
    that ends in its effort. Removing the strip from `_derived_display` kept every test green.
    covers REQ-CAN-001 (#130, #112)"""
    conn = _conn(["openrouter/acme/zeta-9"], [("zeta-9-xhigh", "unspecified")])
    reconcile(conn)
    # #647: a priced model whose only spelling is a lower-case slug is served under its words capitalised.
    assert conn.execute("SELECT id, display FROM models").fetchall() == [("zeta9", "Zeta 9")]
    assert conn.execute("SELECT model_id, effort FROM scores").fetchall() == [("zeta9", "xhigh")]


def test_tencents_hunyuan_keeps_its_vendor_when_no_route_names_it() -> None:
    """The #265 review's M5: only OpenRouter's `tencent/hy4-preview` route named Tencent; with OpenRouter
    gone, the remaining alias (`aihubmix/hy4-preview`) served the model as "Other"."""
    assert registry._derived_vendor("hy4-preview", ["aihubmix/hy4-preview"]) == "Tencent"
    assert registry._derived_vendor("hunyuan-turbos", []) == "Tencent"
    assert registry.named_vendors("hybrid-reasoner") == frozenset()



def test_a_family_word_names_its_vendor_at_the_start_of_a_word_as_ids_spell_it() -> None:
    """The #265 Tester's M4: ids join the family word to its version (`glm5.3`, `qwen3`), so a whole-word
    match missed them and let a resold model through as the maker's."""
    assert registry.named_vendors("zai-glm5.3-air") == frozenset({"Zhipu"})
    assert registry.named_vendors("qwen3-coder") == frozenset({"Alibaba"})


def test_a_bedrock_route_to_amazon_ergo_is_the_ergo_the_board_scores() -> None:
    """#657: Terminal-Bench's `bedrock/global.amazon.ergo-1.0` kept Amazon's head (its family list named only Nova
    and Titan), so Ergo 1.0 was served twice, once as the lower-case `amazon.ergo1.0`."""
    assert _id("bedrock/global.amazon.ergo-1.0") == _id("ergo-1.0")
