"""Each surface's family of boards (M20-W1, D-188 clause 1, #209).

A family is every board that measures a surface's task, the primary first: the boards the phone
combines into the product's own list (M20-W2). The engine holds the only copy and publishes it on
`/v1/categories`; the phone reads it there and keeps none of its own.

A board stands in a family when it measures the task itself, and a family holds at most one board of
each source: Arena publishes slices of one vote (its text, vision and agent boards), and a board beside
its own slice would let that source outvote the others (the W1 review's M1). Two publishers of one
benchmark are two measurements (D-168 clause 5), as SWE-bench's own board and Epoch's once did in
`coding` (until D-261 and D-262). The boards that narrow a question instead (a language, a domain, another facet) stand outside
every family, each with its reason; the ones the app's refinement table names are added by the
question (D-168, M20-W3). A board may stand in two families: Terminal-Bench measures both agentic
coding and operating a computer.

Client-free: the serving process imports this module, so it imports nothing from `app.clients` (W-125).
"""

from __future__ import annotations

import datetime as dt
from dataclasses import dataclass

#: surface -> its family, the primary board first (`categories.CATEGORIES[surface].primary_source`).
FAMILIES: dict[str, tuple[str, ...]] = {
    # D-261 (#649), D-262 (#653): Arena's coding and WebDev boards, the engine's own answer ranking on the first.
    "coding": ("arena_text_coding", "arena_webdev"),
    # D-265 (#651): Arena's agent board first, the engine's own answer ranking on it; DeepSWE stays declared and D-260
    # leaves it out while its newest job is older than 90 days.
    "agentic-coding": ("arena_agent", "terminalbench_4_1", "datacurve_deepswe"),
    "assistant": ("arena",),
    "everyday": ("epoch_eci", "arena", "epoch_mmlu", "livebench", "simplebench"),  # #379 (D-219 clause 3)
    "expert": ("epoch_gpqa", "arena_text_expert", "epoch_mmlu"),
    "mathematics": ("epoch_aime", "epoch_frontiermath", "epoch_frontiermath_t4", "arena_text_math"),
    "computer-use": ("terminalbench_4_1", "osworld_verified", "arena_agent"),  # #379 (D-219 clause 3); D-263
    "abstract": ("arc_agi_2", "epoch_chess", "epoch_mystery"),
    "web-dev": ("arena_webdev", "arena_text_coding"),
    "document": ("arena_document", "arena_text_longer_query"),
    "factuality": ("arena_factuality", "epoch_simpleqa"),
    "vision": ("arena_vision",),
    "search": ("arena_search",),
    "search_factuality": ("arena_search_factuality",),
    # #378 (D-218 clause 1): each image and video surface is its own board, ranked on quality only.
    "text_to_image": ("arena_text_to_image",),
    "image_edit": ("arena_image_edit",),
    "text_to_video": ("arena_text_to_video",),
    "image_to_video": ("arena_image_to_video",),
    "video_edit": ("arena_video_edit",),
    # #379 (D-218 clause 2, D-219 clause 3; D-268): METR's time horizons, the surface's only board.
    "long-tasks": ("metr_time_horizons",),
}

#: surface -> the board a refinement takes the place of: the family's board of Arena's text vote. Every
#: refinement is a slice of that vote, so beside it one vote would count twice, for the coverage and for
#: the mean (the M20 repo review's M1; D-188 clauses 1 and 6). A surface no refinement refines has none.
REFINED_BOARD: dict[str, str] = {
    "assistant": "arena",
    "everyday": "arena",
    "expert": "arena_text_expert",
    "mathematics": "arena_text_math",
    "web-dev": "arena_text_coding",
    "document": "arena_text_longer_query",
    "factuality": "arena_factuality",
}

_LANGUAGE = "a language slice of Arena's text board: a refinement the question adds (D-168), not the task"
_VISION_LANGUAGE = "a language slice of Arena's vision board, which no refinement adds yet"
_TEXT_FACET = "a facet of Arena's text board, which stands in its families through `arena` or one slice"
_NO_LANGUAGE = "a slice of Arena's text board that names no one language a question could ask for"
_DOMAIN = "a domain slice of Arena's text board: a refinement the question adds (D-168), not the task"
_AGENT_FACET = "a facet of Arena's agent board, which stands in the family once through `arena_agent`"
_VISION_FACET = "a facet of Arena's vision board that names no surface's task"

#: board -> why it stands in no family.
OUTSIDE_FAMILIES: dict[str, str] = {
    "swebench": "D-262: SWE-bench Verified's own board, stopped on 2026-02-26; `coding` ranks on Arena's coding board",
    "aider": "D-262: Aider's polyglot board, stopped on 2025-10-03; `coding` ranks on Arena's coding board",
    "epoch_swe_bench_verified": "D-261: Epoch's SWE-bench Verified copy, reviewed Flawed and stopped on 2026-06-25; "
    "`coding` is answered from Arena's coding and WebDev boards",
    "arena_text_chinese": _LANGUAGE,
    "arena_text_english": _NO_LANGUAGE,
    "arena_text_french": _LANGUAGE,
    "arena_text_german": _LANGUAGE,
    "arena_text_japanese": _LANGUAGE,
    "arena_text_korean": _LANGUAGE,
    "arena_text_non_english": _NO_LANGUAGE,
    "arena_text_polish": _LANGUAGE,
    "arena_text_russian": _LANGUAGE,
    "arena_text_spanish": _LANGUAGE,
    "arena_vision_chinese": _VISION_LANGUAGE,
    "arena_vision_english": _VISION_LANGUAGE,
    "arena_text_industry_business_and_management_and_financial_operations": _DOMAIN,
    "arena_text_industry_entertainment_and_sports_and_media": _DOMAIN,
    "arena_text_industry_legal_and_government": _DOMAIN,
    "arena_text_industry_life_and_physical_and_social_science": _DOMAIN,
    "arena_text_industry_mathematical": _DOMAIN,
    "arena_text_industry_medicine_and_healthcare": _DOMAIN,
    "arena_text_industry_software_and_it_services": _DOMAIN,
    "arena_text_industry_writing_and_literature_and_language": _DOMAIN,
    "arena_text_creative_writing": "creative writing: no surface measures it, and no refinement adds it yet",
    "arena_text_instruction_following": _TEXT_FACET,
    "arena_text_multi_turn": _TEXT_FACET,
    "arena_text_hard_prompts": _TEXT_FACET,
    "arena_vision_ocr": "a facet of Arena's vision board, which stands in `vision` itself",
    "arena_vision_diagram": "a facet of Arena's vision board, which stands in `vision` itself",
    "arena_agent_bash_recovery_steps": _AGENT_FACET,
    "arena_agent_praise_complaint": _AGENT_FACET,
    "arena_agent_steerability": _AGENT_FACET,
    "arena_agent_task_outcome_explicit": _AGENT_FACET,
    "arena_agent_tool_hallucination": _AGENT_FACET,
    "arena_vision_captioning": _VISION_FACET,
    "arena_vision_creative_writing_vision": _VISION_FACET,
    "arena_vision_entity_recognition": _VISION_FACET,
    "arena_vision_homework": _VISION_FACET,
    "arena_vision_humor": _VISION_FACET,
}


#: #649 (the owner's rule, 2026-12-14; D-259): how many whole days a family's primary board's newest evidence may be
#: old before a fresher board of its family leads in its place. The same line the phone draws under a combined list
#: (`freshForDays`, D-188 clause 4).
PRIMARY_FRESH_DAYS = 90


@dataclass(frozen=True)
class LedFamily:
    """A family as it is served (D-259, D-260): its boards in order, the leading one first; the primary board that gave
    way to a fresher one (`None` when the primary leads); and every board left out as older than
    `PRIMARY_FRESH_DAYS`, in the family's order (empty when the family holds no fresh board)."""

    boards: tuple[str, ...]
    stale_primary: str | None
    stale_boards: tuple[str, ...] = ()


def _age(evidence: str | None, today: dt.date) -> int | None:
    """Whole days from a board's newest evidence to `today`; `None` for an undated or unreadable date."""
    try:
        return (today - dt.date.fromisoformat(str(evidence)[:10])).days if evidence else None
    except ValueError:
        return None


def led_family(family: tuple[str, ...], evidence: dict[str, str | None], today: dt.date) -> LedFamily:
    """D-259 and D-260 (#649): where a family holds a board whose newest evidence is within `PRIMARY_FRESH_DAYS`, its
    boards older than that are left out, and a primary left out gives way to the family's first fresh board, in the
    family's order. An undated board (its age is unknown, not old) and a future-dated one stay, and neither leads in
    a primary's place nor makes a family fresh. With no fresh board, the family is served as declared."""
    ages = {board: _age(evidence.get(board), today) for board in family}
    fresh = [board for board in family if (age := ages[board]) is not None and 0 <= age <= PRIMARY_FRESH_DAYS]
    if not fresh:
        return LedFamily(tuple(family), None)
    stale = tuple(board for board in family if (age := ages[board]) is not None and age > PRIMARY_FRESH_DAYS)
    kept = [board for board in family if board not in stale]
    primary = family[0]
    if primary in stale:
        return LedFamily((fresh[0], *(board for board in kept if board != fresh[0])), primary, stale)
    return LedFamily(tuple(kept), None, stale)
