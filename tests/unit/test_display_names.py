"""#112 (M18-W7; REQ-CAN-001 as M19 states it): the names a reader sees are product names, in their
maker's spelling and word order.

On the 2026-10-04 artifact 28 of 315 models were served under their raw id (`mimo-v2.6-flash`,
`o3-2025-04-16`), and Claude names came in two word orders ("Claude 4.5 Opus" beside "Claude Opus
4.6"). Anthropic names its models "Claude 3.5 Sonnet" up to version 3.7 and "Claude Opus 4.5" from
version 4 on, so that is the rule. `/v1` changes no field; only `models.display` values move.
"""

from __future__ import annotations

import re
import sqlite3
from pathlib import Path

import pytest

from app.workflows import registry

ARTIFACT = Path("advisor.db")

#: The ids served under their raw id on the 2026-10-04 artifact (`select id from models where
#: display = id`, plus the six dated Claude ids served under a board's raw spelling).
RAW_ON_2026_10_04 = {
    "dbrx-instruct", "mimo-v2-flash", "mimo-v2-omni", "mimo-v2-pro", "mimo-v2.5", "mimo-v2.6-flash",
    "mimo-v2.6-pro", "minimax-m1", "nova-lite", "nova-micro", "nova-pro", "o1-2024-12-17", "o1-preview",
    "o3", "o3-2025-04-16", "o3-mini", "o3-mini-high", "o3-pro", "o4-mini", "qwen2-72b-instruct",
    "qwen2.5-14b-instruct", "qwen2.5-32b-instruct", "qwen2.5-72b-instruct", "qwen2.5-7b-instruct",
    "qwen3-4b", "qwen3.5-122b-a10b", "qwq-plus", "trinity-large-thinking", "claude3.5-haiku20241022",
    "claude3.5-sonnet20240620", "claude3.5-sonnet20241022", "claude3-haiku20240307",
    "claude3-opus20240229", "claude3-sonnet20240229",
}
#: Ids that ARE their product name: OpenAI writes its reasoning models in lower case, as their ids.
SPELLED_AS_THEIR_ID = {"o1-preview", "o3", "o3-mini", "o3-pro", "o4-mini"}
#: Ids of 2026-10-04 that are no longer models: each is another model's score now.
NO_LONGER_MODELS = {
    "o3-mini-high",  # #130: o3-mini at high effort
    # #129: each dated id is its release's only snapshot, one model with the undated one
    "claude3-haiku20240307", "claude3-opus20240229", "claude3-sonnet20240229", "claude3.5-haiku20241022",
    "o3-2025-04-16",
}

#: #112's remainder (the W7 review's M4 class): served under a lower-case spelling of the id, not the
#: id itself. Measured with M19-W1's code on a candidate built from live sources on 2026-10-06.
LOWER_CASE_ON_2026_10_06 = {
    "c4ai-aya-expanse32b", "codellama34b-instruct", "codellama70b-instruct", "command-a03-2025",
    "command-r-plus08-2024", "command-r08-2024", "devstral-small2505", "ernie5.1", "gemini-exp1206",
    "gemini3.1-flash-lite-preview", "gemma2-27b-it", "gemma2b-it", "gemma3-12b-it", "gemma3-27b-it",
    "gemma3-4b-it", "gemma4-31b", "gemma7b-it", "glm4.5-air", "glm4.5v", "glm5v-turbo", "gpt-oss120b",
    "gpt-oss20b", "gpt3.5-turbo0125", "gpt3.5-turbo0613", "gpt3.5-turbo1106", "gpt4-0125-preview",
    "gpt4-0613", "gpt4-1106-preview", "gpt4-turbo2024-04-09", "gpt4.5-preview", "gpt4o-mini2024-07-18",
    "gpt5.1-codex-max", "granite4.1-8b", "granite4.2-8b", "grok-code-fast1", "grok4.1-fast-reasoning",
    "grok4.20-multi-agent-beta0309", "grok4.3", "jamba1.5-large", "jamba1.5-mini", "llama2-7b-chat",
    "llama3-70b-instruct", "magistral-small2509", "mercury2", "mistral-medium2505",
    "mistral-small2402", "nova2-lite",
    "o1-mini2024-09-12", "o1-pro2025-03-19", "pixtral12b2409", "qwen-plus2025-01-25", "qwen-turbo2024-11-01",
    "qwen3-30b-a3b-thinking2507", "qwen3-4b-instruct2507", "qwen3-vl235b-a22b-thinking", "step3.5-flash",
    "zephyr7b-beta",
    # and the 17 the artifact test found once it named models by `reconcile`, as a build does
    "gemma4-26b-a4b-it", "glm4.7-flash", "llama3.1-nemotron-ultra253b-v1", "llama3.1-nemotron70b-instruct",
    "mistral-small24b-instruct2501", "mixtral8x22b-instruct-v0.1", "nous-hermes2-mixtral8x7b-dpo",
    "nvidia-nemotron3-super120b-a12b", "phi3-medium4k-instruct", "phi3-mini128k-instruct", "qwen2-vl7b-instruct",
    "qwen2.5-vl32b-instruct", "qwen2.5-vl72b-instruct", "qwen3-30b-a3b-instruct2507", "qwen3-next80b-a3b-instruct",
    "qwen3-next80b-a3b-thinking", "qwen3-vl235b-a22b-instruct",
}

CLAUDE = re.compile(r"Claude (?:(?P<old>\d(?:\.\d)?) (?:Opus|Sonnet|Haiku)|(?:Opus|Sonnet|Haiku) (?P<new>\d(?:\.\d)?))\b")


def _claude_order_problem(display: str) -> str | None:
    match = CLAUDE.match(display)
    if not match:
        return None
    version = float(match.group("old") or match.group("new"))
    if version >= 4 and match.group("old"):
        return f"{display!r}: from Claude 4 on the tier comes first ('Claude Opus 4.5')"
    if version < 4 and match.group("new"):
        return f"{display!r}: before Claude 4 the version comes first ('Claude 3.5 Sonnet')"
    return None


def test_every_claude_name_is_in_anthropics_word_order() -> None:
    names = [rule.display for rule in registry.MODEL_RULES] + list(registry.DISPLAY_NAMES.values())
    assert sum(1 for name in names if name.startswith("Claude")) >= 10, "no Claude names were read"
    problems = [p for name in names if (p := _claude_order_problem(name))]
    assert not problems, problems


def test_the_word_order_check_fails_on_the_old_spellings() -> None:
    assert _claude_order_problem("Claude 4.5 Opus")
    assert _claude_order_problem("Claude Sonnet 3.5")
    assert not _claude_order_problem("Claude Opus 4.6")
    assert not _claude_order_problem("Claude 3.7 Sonnet")


def test_no_model_served_under_its_raw_id_is_left_without_a_name() -> None:
    named = set(registry.DISPLAY_NAMES) | SPELLED_AS_THEIR_ID | NO_LONGER_MODELS
    assert RAW_ON_2026_10_04 - named == set(), sorted(RAW_ON_2026_10_04 - named)


def test_no_model_served_under_a_lower_case_spelling_of_its_id_is_left_without_a_name() -> None:
    """#112's remainder: `c4ai-aya-expanse-32b` is the id with its dashes back, not a name."""
    assert LOWER_CASE_ON_2026_10_06 - set(registry.DISPLAY_NAMES) == set(), sorted(
        LOWER_CASE_ON_2026_10_06 - set(registry.DISPLAY_NAMES))


def test_each_name_in_the_table_is_a_bounded_spelling_and_wins_for_its_model() -> None:
    """A table name reaches `/v1` like any display, so it keeps D-157's bound (M16 MAJOR-1)."""
    for model_id, name in registry.DISPLAY_NAMES.items():
        assert name != model_id, model_id
        assert registry._DISPLAY.fullmatch(name), name
        assert registry._derived_display(model_id, [model_id]) == name, model_id


def test_a_board_spelling_in_the_other_order_is_turned_round() -> None:
    """The W7 review's M4: the rule held the curated names only; a derived Claude kept whatever word
    order its board wrote."""
    assert registry._derived_display("claude4.9-opus", ["Claude 4.9 Opus"]) == "Claude Opus 4.9"
    assert registry.claude_word_order("Claude Sonnet 3.5") == "Claude 3.5 Sonnet"
    assert registry.claude_word_order("Claude Fable 5") == "Claude Fable 5"
    assert registry.claude_word_order("Claude Opus 4.5 (20251101)") == "Claude Opus 4.5 (20251101)"


@pytest.mark.artifact
def test_every_model_the_artifact_serves_is_named_by_this_code_as_a_product() -> None:
    """The plan's check for #112, over the served names: every model in the artifact, named by this
    code's own `reconcile` over the artifact's rows, as a build names them. None reads as its raw id
    or a lower-case spelling of it (#112's remainder), but OpenAI's, and every Claude is in
    Anthropic's order (the review's M4, and its R1: a new model served under its raw id shows here).

    M19-W1: this read each model's score names AND price aliases, an approximation of the build,
    which names a derived model from its score names only (the W7 Tester's T4). A capitalised price
    alias (`azure_ai/Phi-3-medium-4k-instruct`) then hid 17 lower-case names the build serves."""
    source = sqlite3.connect(f"file:{ARTIFACT}?mode=ro", uri=True)
    conn = sqlite3.connect(":memory:")
    try:
        source.backup(conn)
        conn.execute("UPDATE scores SET model_id = NULL")
        conn.execute("UPDATE pricing SET model_id = NULL")
        conn.execute("DELETE FROM models")
        registry.reconcile(conn)
        served = conn.execute("SELECT id, display FROM models").fetchall()
        # D-258 (#642): a model no rule names is served under a board's own spelling, lower case or not, when it
        # came in by D-258 -- with no price, or holding a dated release joined to it (its date dropped) -- the
        # owner's ruling: "shown under the name its source gives".
        priced = {row[0] for row in conn.execute("SELECT DISTINCT model_id FROM pricing WHERE model_id IS NOT NULL")}
        board_spelled: set[tuple[str, str]] = set()
        joined: set[str] = set()
        for model_id, raw_name in conn.execute("SELECT DISTINCT model_id, raw_name FROM scores WHERE model_id IS NOT NULL"):
            written = registry.resolve_effort(registry.split_harness(raw_name)[1]).model_name.rsplit("/", 1)[-1]
            # An effort the name carries is no part of it, as `_derived_display` reads it (`_xhigh`, `(high)`).
            written = registry._PAREN_EFFORT.sub("", registry._UNDERSCORE_EFFORT.sub("", written)).strip()
            board_spelled |= {(model_id, written), (model_id, registry._SPELLED_DATE_TAIL.sub("", written))}
            own = registry.derive_identity(written)
            if own is not None and own.model_id != model_id:
                joined.add(model_id)
    finally:
        source.close()
        conn.close()
    assert len(served) > 100, "the artifact named almost nothing: the check would prove nothing"
    raw_ids, lower_case, misordered = [], [], []
    for model_id, name in served:
        curated = model_id in {rule.canonical_id for rule in registry.MODEL_RULES}
        by_d258 = not curated and (model_id not in priced or model_id in joined)
        if by_d258 and model_id not in registry.DISPLAY_NAMES and (model_id, name) in board_spelled:
            pass  # D-258 clause 2: a score-only model's name is its board's
        elif name == model_id and model_id not in SPELLED_AS_THEIR_ID:
            raw_ids.append(model_id)
        elif name == name.lower() and model_id not in SPELLED_AS_THEIR_ID | set(registry.DISPLAY_NAMES):
            # #112's remainder: the id with its dashes back is no name. A table name is ruled with its
            # source, and OpenAI writes some in lower case (`gpt-oss-120b`, `o1-mini (2024-09-12)`).
            lower_case.append(model_id)
        if problem := _claude_order_problem(name):
            misordered.append(problem)
    assert not raw_ids, f"served under their raw id: {sorted(raw_ids)}"
    assert not lower_case, f"served under a lower-case spelling of their id: {sorted(lower_case)}"
    assert not misordered, misordered


def test_claude_4_is_the_edge_and_the_rest_of_a_name_stays() -> None:
    """Tester (M18-W7), #112: the turn's edges. Claude 4 itself is tier first, a Haiku turns like an
    Opus, and what follows the version (a date, a mode) stays with the name. With the edge moved
    either way, Haiku left out, or the rest of the name dropped, every earlier test passed."""
    turn = registry.claude_word_order
    assert turn("Claude 4 Opus") == "Claude Opus 4"
    assert turn("Claude Opus 4") == "Claude Opus 4"
    assert turn("Claude 4.9 Haiku") == "Claude Haiku 4.9"
    assert turn("Claude Haiku 3.5") == "Claude 3.5 Haiku"
    assert turn("Claude 4.9 Opus (thinking)") == "Claude Opus 4.9 (thinking)"
    assert turn("Claude Sonnet 3.7 (2025-02-19)") == "Claude 3.7 Sonnet (2025-02-19)"


#: #544: the 2026-10-30 artifact's raw spellings that were served as their id or a lower-case spelling of
#: it, each with the name derived from the source's own words: each word capitalised, a version kept as
#: the source writes it, and no word the source does not give. `MiniMax` is the registry's own spelling.
MEDIA_IDS_ON_2026_10_30 = {
    "kling-v2.1-master": "Kling V2.1 Master",  # Arena's video boards publish only the id as the name
    "minimax-h3": "MiniMax H3",
    "ray2": "Ray2",
    "sora": "Sora",
    "p-video": "P Video",
    "veo-3.1-fast-audio-1080p": "Veo 3.1 Fast Audio 1080p",
    "hailuo-02-fast": "Hailuo 02 Fast",
    "wan2.5-i2v-preview": "Wan2.5 I2v Preview",
    "ltx-2-19b": "Ltx 2 19b",
}
TEXT_IDS_ON_2026_10_30 = {
    "qwen3.8-flash": "Qwen3.8 Flash",                    # LiveBench; as `qwen3.5-flash` is named
    "gpt-4": "GPT-4",                                    # METR; as `gpt4-0613` is named
    "gpt-3-5-turbo-instruct": "GPT-3.5 Turbo Instruct",  # METR; as `gpt3.5-turbo0125` is named
    "muse-wonder-1.0": "Muse Wonder 1.0",                # LiveBench
}


#: #624: the hosted artifact of 2026-11-24 (run 45333569828) served these two under their raw id. Epoch's
#: boards (`epoch_aime`, `epoch_gpqa`, `epoch_frontiermath`, `epoch_mystery`) give only the id, with or
#: without its `_none` effort; each is named as `qwen3.5-flash` is: the family and version as Qwen writes
#: them, then the size or tier as a spaced word.
EPOCH_IDS_ON_2026_11_24 = {
    "qwen3.5-4b_none": "Qwen3.5 4B",
    "qwen3.7-flash": "Qwen3.7 Flash",
    "qwen3.7-flash_none": "Qwen3.7 Flash",
}
#: #624's remainder: the same artifact served these under a lower-case spelling of their id, the next
#: assertion of the artifact test once the two raw ids were named. Each spelling is the source's own
#: (Epoch's with its effort, Terminal-Bench 4.0's with its route), named as the table's nearest
#: precedent is: `gpt-5.2-codex`, `muse-wonder1.0`, `doubao-seed-code`, and a snapshot's date in
#: brackets as `command-a03-2025`'s.
LOWER_CASE_ON_2026_11_24 = {
    "doubao-seed-2.0-lite-260428_high": "Doubao Seed 2.0 Lite (260428)",     # epoch_gpqa
    "doubao-seed-2.1-pro-260628_high": "Doubao Seed 2.1 Pro (260628)",       # epoch_gpqa
    "doubao-seed-2.1-turbo-260628_high": "Doubao Seed 2.1 Turbo (260628)",   # epoch_gpqa
    "openrouter/fireworks/ember-1": "Ember 1",                               # terminalbench_4
    "gpt-5.3-codex_high": "GPT-5.3 Codex",                                   # epoch_swe_bench_verified
    "meta/muse-ember-1.0": "Muse Ember 1.0",                                 # terminalbench_4
    "openrouter/nvidia/nemotron-3.5-super-vl": "Nemotron 3.5 Super VL",      # terminalbench_4
}


def _named(spelling: str, *, media: bool) -> str:
    identity = registry.derive_identity(spelling, media=media)
    assert identity is not None, spelling
    return registry._derived_display(identity.model_id, [spelling], media=media)


@pytest.mark.parametrize(("spelling", "name"), sorted(MEDIA_IDS_ON_2026_10_30.items()))
def test_a_media_board_that_gives_only_the_id_is_named_from_its_words(spelling: str, name: str) -> None:
    """#544: Arena's video boards give the id as the only name (`kling-v2.1-master`)."""
    assert _named(spelling, media=True) == name


@pytest.mark.parametrize(("spelling", "name"), sorted(TEXT_IDS_ON_2026_10_30.items()))
def test_a_text_board_that_gives_only_the_id_is_named_by_the_table(spelling: str, name: str) -> None:
    assert _named(spelling, media=False) == name


@pytest.mark.parametrize(("spelling", "name"), sorted(EPOCH_IDS_ON_2026_11_24.items()))
def test_an_epoch_board_that_gives_only_the_qwen_id_is_named_by_the_table(spelling: str, name: str) -> None:
    """#624: `qwen3.5-4b` and `qwen3.7-flash` reached the app under their raw id."""
    assert _named(spelling, media=False) == name


@pytest.mark.parametrize(("spelling", "name"), sorted(LOWER_CASE_ON_2026_11_24.items()))
def test_a_board_that_gives_only_a_lower_case_id_is_named_by_the_table(spelling: str, name: str) -> None:
    """#624's remainder: the artifact test's lower-case assertion, red on the 2026-11-24 artifact."""
    assert _named(spelling, media=False) == name


def test_a_bracketed_variant_next_to_a_bracketed_mode_is_named_as_written() -> None:
    """#544: `FLUX.1 [dev] (FP8)` was served as its id, `flux.1-dev--fp8`: the name read without its
    brackets spaced the two brackets twice and so read as another id."""
    assert _named("FLUX.1 [dev] (FP8)", media=True) == "FLUX.1 dev FP8"


def test_a_media_name_the_source_spells_is_kept_and_a_text_id_is_not_capitalised() -> None:
    """The rule names an id only: a spelled name stays the source's, and a text board's lower-case id is
    the table's to name (OpenAI writes `o3-mini` so)."""
    assert _named("FLUX.2 [max]", media=True) == "FLUX.2 max"
    assert _named("Reve v1.1", media=True) == "Reve v1.1"
    assert _named("zeta-9-mini", media=False) == "zeta-9-mini"
