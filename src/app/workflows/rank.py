"""Coding ranking + median prices + export (REQ-CAN-003, REQ-RANK-001/-002).

Reference price per canonical model is the MEDIAN across its alias/provider
prices — never the minimum, so an outlier cheap variant cannot become the
model's price (REQ-CAN-003, spike lesson). Blended price = input*0.75 +
output*0.25 $/1M tokens (documented in every export).
"""

from __future__ import annotations

import csv
import json
import sqlite3
import statistics
from collections.abc import Iterable
from dataclasses import asdict, dataclass
from pathlib import Path

from app.workflows.board_tables import (
    ARENA_ATTRIBUTION,
    ARENA_SLICES,
    CC_BY_4,
    CC_BY_NC_4,
    CREDITS,
    DATACURVE_SITE_URL,
    EPOCH_ATTRIBUTION,
    EPOCH_EXTERNAL_ATTRIBUTION,
    LIVEBENCH_SITE_URL,
    METR_SITE_URL,
    OSWORLD_SITE_URL,
    RETIRED_EXTERNAL_ATTRIBUTION,
    SIMPLEBENCH_SITE_URL,
)
from app.workflows.categories import CATEGORIES, CategorySpec
from app.workflows.schema import EFFORT_LEVELS

BLEND_INPUT_WEIGHT = 0.75
BLEND_OUTPUT_WEIGHT = 0.25
BLEND_NOTE = "blended $/1M = input*0.75 + output*0.25"
# REQ-ING-008 / D-101: attribution travels with every export.
# ATTRIBUTIONS is the CATALOGUE — every citation this project can owe. It is the right
# thing to print on a full export, which covers every source. It is the WRONG thing to
# print in a recommendation payload under a key named `sources` (W4 review BLOCKING-2):
# an `assistant` answer ranks purely on Arena Elo, and claiming SWE-bench, Aider and
# Epoch alongside it is a false provenance claim in a machine contract. Payloads build
# their list from the evidence they actually used, via `attributions_for`.
# #124: each publisher under its own licence, with links. D-194: the second price source is models.dev
# (MIT) in OpenRouter's place, whose terms licensed no use of its catalogue.
PRICING_ATTRIBUTION = (
    "Pricing data: BerriAI/litellm (MIT) and models.dev (MIT), https://models.dev"
)
#: The credit where the served prices are LiteLLM's alone, as in the hosted engine's public artifact
#: (#88, D-185; the M19-W5 review's MJ1): crediting a catalogue the artifact does not carry is a
#: false provenance claim, as W4's BLOCKING-2 put it for scores.
PRICING_ATTRIBUTION_LITELLM = "Pricing data: BerriAI/litellm (MIT)"
#: The #265 review's B2: the credit of an artifact an older release built, whose second price is OpenRouter's.
PRICING_ATTRIBUTION_OPENROUTER = (
    "Pricing data: BerriAI/litellm (MIT) and OpenRouter's public model catalog, https://openrouter.ai/api/v1/models"
)
SWEBENCH_ATTRIBUTION = f"Coding scores: SWE-bench leaderboard, https://www.swebench.com ({CC_BY_NC_4})"
AIDER_ATTRIBUTION = "Coding scores: Aider polyglot leaderboard, https://github.com/Aider-AI/aider (Apache-2.0)"
#: D-194 (#265): ARC Prize's own runs on the public evaluation set, scored from its MIT dataset.
ARC_ATTRIBUTION = ("ARC-AGI-2 scores: ARC Prize's public evaluation runs, "
                   "https://huggingface.co/datasets/arcprize/arc_agi_v2_public_eval (MIT)")
#: D-194 (#265): TB 4.0's leaderboard, read from its repository in place of Epoch's copy of TB 2.0; its 4.1.0
#: runs only since D-263 (#654).
TERMINALBENCH_ATTRIBUTION = ("Terminal-Bench 4.1 scores: Terminal-Bench leaderboard submissions, "
                             "https://github.com/harbor-framework/terminal-bench (Apache-2.0)")
#: D-216 (#265): Datacurve's own DeepSWE leaderboard, in place of Epoch's copy. It publishes no licence; its public
#: numbers are used with this attribution (D-215).
DATACURVE_ATTRIBUTION = f"DeepSWE scores \u00a9 Datacurve: Datacurve's DeepSWE leaderboard, {DATACURVE_SITE_URL}"
#: #379 (D-219): OSWorld-Verified's workbook, under the CC BY-SA 4.0 licence its site states.
OSWORLD_ATTRIBUTION = (f"OSWorld-Verified scores: the OSWorld team's leaderboard, {OSWORLD_SITE_URL} "
                       "(CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/)")
#: #379 (D-219): LiveBench 2.0's release. No data licence published; its public numbers are used with this credit.
LIVEBENCH_ATTRIBUTION = f"LiveBench scores: LiveBench 2.0 (the newest release), {LIVEBENCH_SITE_URL}"
#: #379 (D-219): SimpleBench's leaderboard. No licence on its site; its public numbers are used with this credit.
SIMPLEBENCH_ATTRIBUTION = f"SimpleBench scores: the SimpleBench Team's leaderboard, {SIMPLEBENCH_SITE_URL}"
#: #379 (D-219), back by D-268: METR's time horizons, under the CC BY 4.0 grant METR's page states; the credit names
#: the creator, the copyright, the licence and its URI, and the material's link (CC BY 4.0 section 3(a)).
METR_ATTRIBUTION = f"Time-horizon data \u00a9 METR: METR's Time Horizon 1.1, {METR_SITE_URL} ({CC_BY_4})"
ATTRIBUTIONS = (
    ARENA_ATTRIBUTION,
    PRICING_ATTRIBUTION,
    SWEBENCH_ATTRIBUTION,
    AIDER_ATTRIBUTION,
    TERMINALBENCH_ATTRIBUTION,
    ARC_ATTRIBUTION,
    DATACURVE_ATTRIBUTION,
    OSWORLD_ATTRIBUTION,
    LIVEBENCH_ATTRIBUTION,
    SIMPLEBENCH_ATTRIBUTION,
    METR_ATTRIBUTION,
    EPOCH_ATTRIBUTION,
    *EPOCH_EXTERNAL_ATTRIBUTION.values(),
    *RETIRED_EXTERNAL_ATTRIBUTION.values(),
)

# Which citation each `scores.source` value obliges. A source missing from this map is
# an unattributed source, which for a CC-BY feed is a licence breach — so it raises
# rather than silently dropping the obligation (fail loud, D-107 discipline).
SOURCE_ATTRIBUTION: dict[str, str] = {
    "arena": ARENA_ATTRIBUTION,
    # M14-W2. Other configs of the SAME dataset under the SAME CC-BY-4.0 grant, so the citation is
    # identical. Listed individually and not matched by an `arena_` prefix, for the reason the
    # Epoch block below gives: a prefix rule attributes a source nobody reviewed the licence of.
    "arena_document": ARENA_ATTRIBUTION,
    "arena_factuality": ARENA_ATTRIBUTION,
    # M15-W3. Listed one by one rather than by an `arena` prefix rule, for the reason the M14-W2
    # review gave: a prefix would attribute a board nobody registered, and attribution is the
    # licence condition this dataset is served under.
    "arena_vision": ARENA_ATTRIBUTION,
    "arena_search": ARENA_ATTRIBUTION,
    "arena_search_factuality": ARENA_ATTRIBUTION,
    # M21-W1 (#185): LMArena's own WebDev board, the same dataset and grant.
    "arena_webdev": ARENA_ATTRIBUTION,
    # #378 (D-218 clause 1): LMArena's five image and video boards, the same dataset and grant.
    "arena_image_edit": ARENA_ATTRIBUTION,
    "arena_text_to_image": ARENA_ATTRIBUTION,
    "arena_image_to_video": ARENA_ATTRIBUTION,
    "arena_text_to_video": ARENA_ATTRIBUTION,
    "arena_video_edit": ARENA_ATTRIBUTION,
    # M17-W2: the 35 category slices, the same dataset and grant. Derived from the DECLARED table,
    # which is the reviewed list, and still not from an `arena_` prefix: a slice nobody declared
    # stays unattributed and raises.
    **{board.source_name: ARENA_ATTRIBUTION for board in ARENA_SLICES},
    "swebench": SWEBENCH_ATTRIBUTION,
    "aider": AIDER_ATTRIBUTION,
    "terminalbench_4_1": TERMINALBENCH_ATTRIBUTION,
    "arc_agi_2": ARC_ATTRIBUTION,
    "datacurve_deepswe": DATACURVE_ATTRIBUTION,
    "osworld_verified": OSWORLD_ATTRIBUTION,
    "livebench": LIVEBENCH_ATTRIBUTION,
    "simplebench": SIMPLEBENCH_ATTRIBUTION,
    "metr_time_horizons": METR_ATTRIBUTION,
    "epoch_swe_bench_verified": EPOCH_ATTRIBUTION,
    # D-127's boards. All seven come out of the same owner-placed Epoch bundle, and are listed
    # individually rather than matched by an `epoch_` prefix: a prefix rule would attribute a source
    # nobody had reviewed the licence of, which is the opposite of what this table is for. Three
    # Epoch ran itself and carry its citation; four it compiles from other publishers, and each of
    # those is credited to its source (#124). #376 (D-215): Epoch's WebDev copy left this map for
    # `RETIRED_EXTERNAL_ATTRIBUTION`, a duplicate of `arena_webdev`.
    "epoch_eci": EPOCH_ATTRIBUTION,
    "epoch_gpqa": EPOCH_ATTRIBUTION,
    "epoch_aime": EPOCH_ATTRIBUTION,
    "epoch_mmlu": EPOCH_EXTERNAL_ATTRIBUTION["epoch_mmlu"],
    # M17-W3 (#37): five more Epoch-run boards, CC-BY like GPQA, listed one by one as above.
    "epoch_simpleqa": EPOCH_ATTRIBUTION,
    "epoch_frontiermath": EPOCH_ATTRIBUTION,
    "epoch_frontiermath_t4": EPOCH_ATTRIBUTION,
    "epoch_chess": EPOCH_ATTRIBUTION,
    "epoch_mystery": EPOCH_ATTRIBUTION,
}
#: Sources a payload serves that are not boards, and the citation each obliges (the #260 review's
#: M1). Apart from `SOURCE_ATTRIBUTION`, whose keys are the boards the engine can serve.
METADATA_ATTRIBUTION: dict[str, str] = {
    # Each model's accessibility, from Epoch's model metadata (CC BY, the licence review's row 2).
    "epoch_access": EPOCH_ATTRIBUTION,
}


#: #260: the publishers each citation credits, in the order the Credits screen names them. Keyed by the
#: citation, so a payload's credits follow from the attributions it already owes: a source cannot be
#: attributed and left off the screen, and a citation with no entry here is refused (`credits_for`).
CREDITS_BY_ATTRIBUTION: dict[str, tuple[str, ...]] = {
    ARENA_ATTRIBUTION: ("lmarena",),
    PRICING_ATTRIBUTION: ("litellm", "models_dev"),
    PRICING_ATTRIBUTION_LITELLM: ("litellm",),
    PRICING_ATTRIBUTION_OPENROUTER: ("litellm", "openrouter"),
    SWEBENCH_ATTRIBUTION: ("swebench",),
    AIDER_ATTRIBUTION: ("aider",),
    TERMINALBENCH_ATTRIBUTION: ("terminal_bench",),
    ARC_ATTRIBUTION: ("arc_prize", "arc_prize_solutions"),
    DATACURVE_ATTRIBUTION: ("datacurve_site",),
    OSWORLD_ATTRIBUTION: ("osworld",),
    LIVEBENCH_ATTRIBUTION: ("livebench",),
    SIMPLEBENCH_ATTRIBUTION: ("simplebench",),
    METR_ATTRIBUTION: ("metr",),
    EPOCH_ATTRIBUTION: ("epoch",),
    # A board Epoch compiles credits its publisher first, then Epoch's compilation (#124), which claims
    # no licence of its own (the #260 review's B1).
    **{EPOCH_EXTERNAL_ATTRIBUTION[source]: (publisher, "epoch_compilation") for source, publisher in (
        ("epoch_mmlu", "helm"),)},
    # The #265 review's B2: as D-193 credited them, for an artifact an older release built.
    **{RETIRED_EXTERNAL_ATTRIBUTION[source]: (publisher, "epoch_compilation") for source, publisher in (
        ("epoch_arc_agi", "arc_prize_leaderboard"), ("epoch_terminalbench", "terminal_bench_2"),
        ("epoch_webdev", "arena_site"), ("epoch_deepswe_external", "datacurve_leaderboard"))},
}


def credits_for(attributions: Iterable[str]) -> list[dict[str, str | None]]:
    """#260: the publishers a payload's attributions credit, each once, in the order they come."""
    ids: list[str] = []
    for citation in attributions:
        owed = CREDITS_BY_ATTRIBUTION.get(citation)
        if owed is None:
            msg = f"no credit for the attribution {citation!r}; add it to CREDITS_BY_ATTRIBUTION"
            raise ValueError(msg)
        ids.extend(credit for credit in owed if credit not in ids)
    return [asdict(CREDITS[credit]) for credit in ids]


def secondary_evidence_sources(conn: sqlite3.Connection, spec: CategorySpec) -> set[str]:
    """Sources that supplied the category's SECONDARY benchmark rows.

    M5 security review MINOR: a payload whose primary evidence is Epoch can still serve
    an Aider secondary score and grade its confidence "two independent benchmarks" —
    while citing only Epoch. The second benchmark is served data too, so it owes its
    citation.
    """
    if not spec.secondary_benchmark:
        return set()
    return {
        row[0]
        for row in conn.execute(
            "SELECT DISTINCT source FROM scores WHERE benchmark = ? AND model_id IS NOT NULL",
            (spec.secondary_benchmark,),
        )
    }


def served_pricing_sources(conn: sqlite3.Connection) -> frozenset[str]:
    """The price sources the served artifact holds for a canonical model (M19-W5 review, MJ1)."""
    return frozenset(row[0] for row in conn.execute("SELECT DISTINCT source FROM pricing WHERE model_id IS NOT NULL"))


#: `attributions_for`'s marker for "not given": a priced payload must say which price sources it
#: serves, or `None` for the owner's full export (the second W5 review's R4).
_UNSAID: frozenset[str] = frozenset({"<unsaid>"})


def attributions_for(
    evidence_sources: Iterable[str], *, priced: bool, pricing_sources: Iterable[str] | None = _UNSAID,
    metadata_sources: Iterable[str] = (),
) -> tuple[str, ...]:
    """The citations a payload actually owes, in catalogue order.

    ``priced`` adds the pricing citation for payloads that rank on $/1M (the model
    engine). The subscription engine ranks on the curated plan table's monthly price
    and must not claim the per-token pricing feeds it never read. ``pricing_sources`` names the
    price sources the served artifact holds (`served_pricing_sources`): models.dev is credited only
    where its prices are; with `None`, the whole catalogue's credit (an export on the owner's Mac). A
    priced call must say which: one that forgot would credit a catalogue it does not serve.
    """
    if priced and pricing_sources is _UNSAID:
        msg = "a priced payload names the price sources it serves (served_pricing_sources), or None"
        raise TypeError(msg)
    served = None if pricing_sources is None else set(pricing_sources)
    pricing = (PRICING_ATTRIBUTION if served is None or "models_dev" in served
               else PRICING_ATTRIBUTION_OPENROUTER if "openrouter" in served  # an older release's artifact (B2)
               else PRICING_ATTRIBUTION_LITELLM)
    owed = {pricing} if priced else set()
    for source in evidence_sources:
        citation = SOURCE_ATTRIBUTION.get(source) or RETIRED_EXTERNAL_ATTRIBUTION.get(source)
        if citation is None:
            msg = f"unattributed evidence source {source!r}; add it to SOURCE_ATTRIBUTION"
            raise ValueError(msg)
        owed.add(citation)
    # The #260 round-2 review's M3: metadata is looked up in its own map, so a board never passes the
    # board check on a metadata source's citation, and an unknown one is named where it belongs.
    for source in metadata_sources:
        citation = METADATA_ATTRIBUTION.get(source)
        if citation is None:
            msg = f"unattributed metadata source {source!r}; add it to METADATA_ATTRIBUTION"
            raise ValueError(msg)
        owed.add(citation)
    catalogue = [pricing if c == PRICING_ATTRIBUTION else c for c in ATTRIBUTIONS]
    # The #260 Tester's M4: a citation outside the catalogue was dropped here, and served uncredited.
    if stray := owed - set(catalogue):
        msg = f"citations outside the catalogue (ATTRIBUTIONS): {sorted(stray)}"
        raise ValueError(msg)
    return tuple(c for c in catalogue if c in owed)


@dataclass(frozen=True)
class RankingRow:
    """One line of a category ranking (REQ-RANK-001, generalized in M2 REQ-CAT-002).

    ``score`` is ALWAYS on the category's primary-benchmark scale (REQ-CAT-003);
    ``secondary_*`` is evidence-only and never affects ordering.
    """

    model: str
    vendor: str
    score: float
    harness: str
    evidence_source: str
    effort: str
    higher_effort: str | None
    higher_effort_score: float | None
    evidence_date: str | None
    secondary_score: float | None
    secondary_cost: float | None
    # None on a surface ranked on quality only (`CategorySpec.priced`, D-218 clause 1), and only there:
    # every other surface ranks a model only with its price median.
    input_per_m: float | None
    output_per_m: float | None
    blended_per_m: float | None


def higher_effort_evidence(
    conn: sqlite3.Connection,
    model_id: str,
    spec: CategorySpec,
    *,
    harness: str,
    source: str,
) -> tuple[str | None, float | None]:
    """Higher-effort score for the selected model+harness+source evidence identity."""
    if spec.ranking_effort is None:
        return None, None
    try:
        current = EFFORT_LEVELS.index(spec.ranking_effort)
    except ValueError as exc:
        raise ValueError(f"unknown ranking effort {spec.ranking_effort!r}") from exc
    for effort in reversed(EFFORT_LEVELS[current + 1 :]):
        row = conn.execute(
            "SELECT MAX(score) FROM scores WHERE model_id = ? AND benchmark = ?"
            " AND metric = ? AND effort = ? AND harness = ? AND source = ?",
            (model_id, spec.primary_benchmark, spec.metric, effort, harness, source),
        ).fetchone()
        if row is not None and row[0] is not None:
            return effort, row[0]
    return None, None


def build_price_medians(conn: sqlite3.Connection) -> int:
    """Reference price per canonical model (REQ-CAN-003 + REQ-ING-006).

    Two stages so no source outweighs another by alias count: median WITHIN
    each (model, source) first, then median ACROSS the per-source medians.
    """
    per_source: dict[tuple[str, str], tuple[list[float], list[float]]] = {}
    for mid, src, i, o in conn.execute(
        "SELECT model_id, source, input_per_m, output_per_m FROM pricing WHERE model_id IS NOT NULL"
    ):
        ins, outs = per_source.setdefault((mid, src), ([], []))
        ins.append(i)
        outs.append(o)
    by_model: dict[str, tuple[list[float], list[float]]] = {}
    for (mid, _src), (ins, outs) in per_source.items():
        m_ins, m_outs = by_model.setdefault(mid, ([], []))
        m_ins.append(statistics.median(ins))
        m_outs.append(statistics.median(outs))
    with conn:
        conn.execute("DELETE FROM px_median")
        conn.executemany(
            "INSERT INTO px_median (model_id, in_m, out_m) VALUES (?,?,?)",
            [
                (mid, round(statistics.median(ins), 3), round(statistics.median(outs), 3))
                for mid, (ins, outs) in by_model.items()
            ],
        )
    return len(by_model)


class UnbuiltEvidenceError(RuntimeError):
    """The evidence database was never finished, so no answer can be computed from it.

    Deliberately NOT a subclass of ValueError: `recommend()` raises ValueError for an unknown
    budget, which is a caller mistake, and callers that catch it must not silently absorb this.
    """


def require_price_medians(conn: sqlite3.Connection) -> None:
    """Refuse to answer from an artifact whose price medians were never built (REQ-API-008).

    **This is the door M7-W2 opens and must close in the same wave.** Until now `recommend()`
    built the medians itself on every call, so an unbuilt `px_median` was impossible. With the
    build moved to `app.workflows.build`, an artifact can reach the serving path with that table
    empty — and `category_ranking` JOINs it, so an empty table yields zero rows, `recommend()`
    returns None, and `/v1` answers **200 with no picks**. That is a confident wrong answer, and it
    is exactly the shape W-023 shipped: a database that looks healthy to every existence check.

    An evidence engine with no evidence fails CLOSED (V3C-33/45). It says the artifact is unbuilt
    and names the command that builds it, rather than implying it looked and found nothing.
    """
    try:
        built = conn.execute("SELECT count(*) FROM px_median").fetchone()[0]
    except sqlite3.OperationalError as exc:
        # ONLY a missing table means "unbuilt". Anything else — a truncated file, a non-SQLite
        # blob, a locked database — is a corrupt-artifact error and must keep reporting itself as
        # one. Swallowing those into "unbuilt" would tell an operator to rebuild when the real
        # problem is that the file they pointed at is not a database, which is the same
        # wrong-cause defect this guard exists to prevent, inverted.
        if "no such table" not in str(exc).lower():
            raise
        msg = (
            "the evidence database has no px_median table; it was not produced by "
            "`python -m app.workflows.build`"
        )
        raise UnbuiltEvidenceError(msg) from exc
    if built <= 0:
        msg = (
            "the evidence database has no price medians, so nothing can be ranked. This artifact "
            "was never finished: rebuild it with `python -m app.workflows.build --db <path>`"
        )
        raise UnbuiltEvidenceError(msg)


def ranked_population(conn: sqlite3.Connection, spec: CategorySpec) -> list[RankingRow]:
    """**The models this engine can actually recommend on one surface.** REQ-EVI-002, W-037.

    Reconciled to the registry AND carrying a price median. Nothing else can be offered to a
    reader, because a model nobody can buy is not an answer. On a surface ranked on quality only
    (`CategorySpec.priced` False, D-218 clause 1) no model is priced per token, so the population is
    every reconciled model, and no price is read. It sizes the WINDOW and the tie margin
    on the M8 surfaces (D-148 clause 2); the FLOORS are the top third of the whole board's rows since
    M16-W3 (D-148 clause 1), not of this population.

    **It has a name because not having one cost three wrong calibrations.** Thresholds were derived
    from raw CSV rows (204 rows for 59 models on one board), then from parsed board rows, then from
    the full board — 521 models on ECI where the engine ranks 58. Each was caught by measuring and
    none by reading, and the reason it kept happening is that there was no term to look up and no
    function to call, so the question got answered from whatever data was nearest.

    Calibration work calls THIS. `docs/reviews/m8-category-calibration.md` is the record of what
    happens when it does not.
    """
    return category_ranking(conn, spec)


def category_ranking(conn: sqlite3.Connection, spec: CategorySpec) -> list[RankingRow]:
    """Best primary-benchmark score per model + median prices (REQ-CAT-002).

    Ordering uses ONLY the primary benchmark (REQ-CAT-003); the category's
    secondary benchmark (if any) joins as display evidence.
    """
    return [row for _, row in ranked_with_ids(conn, spec)]


def ranked_with_ids(conn: sqlite3.Connection, spec: CategorySpec) -> list[tuple[str, RankingRow]]:
    """`category_ranking`, each row with the model id it ranks, from the one query that serves.

    The refresh's guards compare models by id (#39, D-173 clause 2). `RankingRow` carries no id
    because it is serialized whole onto `/v1`, so the id travels beside it rather than in it.
    """
    secondary = spec.secondary_benchmark or "__none__"
    # D-218 clause 1 (#378): a surface ranked on quality only joins no price (`:priced` is 0), so a
    # model its board names ranks without one, and every price on its rows is None -- never another
    # surface's price. A priced surface keeps only the models with a price median, as before.
    rows = conn.execute(
        """
        WITH best_primary AS (
          SELECT model_id, MAX(score) AS best FROM scores
          WHERE benchmark = :primary AND metric = :metric
            AND (:effort IS NULL OR effort = :effort) AND model_id IS NOT NULL
          GROUP BY model_id
        ),
        primary_detail AS (
          -- deterministic tie-break: newest run first, then harness name (M1-W3 MINOR-3)
          SELECT s.model_id, s.harness, s.source, s.raw_name, s.effort, s.run_date, s.score,
                 ROW_NUMBER() OVER (
                   PARTITION BY s.model_id
                   ORDER BY s.run_date DESC, s.harness ASC, s.source ASC, s.raw_name ASC
                 ) AS rn
          FROM scores s
          JOIN best_primary b ON b.model_id = s.model_id AND b.best = s.score
          WHERE s.benchmark = :primary AND s.metric = :metric
            AND (:effort IS NULL OR s.effort = :effort)
        ),
        best_secondary AS (
          SELECT model_id, MAX(score) AS sec FROM scores
          WHERE benchmark = :secondary AND model_id IS NOT NULL
          GROUP BY model_id
        ),
        secondary_cost AS (
          SELECT s.model_id, s.cost_total,
                 ROW_NUMBER() OVER (
                   PARTITION BY s.model_id ORDER BY s.run_date DESC, s.harness ASC
                 ) AS rn
          FROM scores s
          JOIN best_secondary a ON a.model_id = s.model_id AND a.sec = s.score
          WHERE s.benchmark = :secondary
        )
        SELECT m.id, m.display, m.vendor, b.best,
               (SELECT harness  FROM primary_detail d WHERE d.model_id = m.id AND d.rn = 1),
               (SELECT source   FROM primary_detail d WHERE d.model_id = m.id AND d.rn = 1),
               (SELECT effort   FROM primary_detail d WHERE d.model_id = m.id AND d.rn = 1),
               (SELECT run_date FROM primary_detail d WHERE d.model_id = m.id AND d.rn = 1),
               a.sec,
               (SELECT cost_total FROM secondary_cost c WHERE c.model_id = m.id AND c.rn = 1),
               p.in_m, p.out_m
        FROM models m
        JOIN best_primary b ON b.model_id = m.id
        LEFT JOIN px_median p ON p.model_id = m.id AND :priced
        LEFT JOIN best_secondary a ON a.model_id = m.id
        WHERE NOT :priced OR p.model_id IS NOT NULL
        ORDER BY b.best DESC, m.id  -- #44 (D-173): a tie is ordered by id, never by a spelling
        """,
        {
            "primary": spec.primary_benchmark,
            "metric": spec.metric,
            "secondary": secondary,
            "effort": spec.ranking_effort,
            "priced": int(spec.priced),
        },
    ).fetchall()
    ranking: list[tuple[str, RankingRow]] = []
    for r in rows:
        higher_effort, higher_score = higher_effort_evidence(
            conn, r[0], spec, harness=r[4], source=r[5]
        )
        ranking.append((r[0], RankingRow(
                model=r[1],
                vendor=r[2],
                score=r[3],
                harness=r[4],
                evidence_source=r[5],
                effort=r[6],
                higher_effort=higher_effort,
                higher_effort_score=higher_score,
                evidence_date=r[7],
                secondary_score=r[8],
                secondary_cost=r[9],
                input_per_m=r[10],
                output_per_m=r[11],
                blended_per_m=None if r[10] is None or r[11] is None
                else round(r[10] * BLEND_INPUT_WEIGHT + r[11] * BLEND_OUTPUT_WEIGHT, 2),
            )))
    return ranking


def coding_ranking(conn: sqlite3.Connection) -> list[RankingRow]:
    """M1 API kept as a regression lock (REQ-REC-005): coding via the category layer."""
    return category_ranking(conn, CATEGORIES["coding"])


#: Metadata lines the export writes above the header (REQ-LIC-002). Read them with
#: `read_export_csv` rather than reinventing the skip at each call site — a reader that each
#: consumer writes for itself is the same hand-mirror class the /v1 serializer just removed.
EXPORT_COMMENT_PREFIX = "#"


def read_export_csv(path: Path) -> list[dict[str, str]]:
    """Read an exported ranking CSV, skipping the LEADING attribution/blend-note lines.

    Leading, not "any line starting with `#`". The first version filtered every such line in the
    file, so a model whose name begins with `#` would have lost its row silently — the file, the
    JSON half's row count and every existing assertion would all have stayed plausible. A reader
    that quietly drops data is worse than one that fails, and this was found by review rather than
    by any test, because nothing in the fixtures is named that way.

    Metadata only ever precedes the header, so the skip stops at the first non-comment line.
    """
    lines = path.read_text(encoding="utf-8").splitlines()
    start = 0
    while start < len(lines) and lines[start].startswith(EXPORT_COMMENT_PREFIX):
        start += 1
    return list(csv.DictReader(lines[start:]))


def export_ranking(
    ranking: list[RankingRow],
    out_dir: Path,
    generated_from: list[dict[str, str | int | None]],
    category: str = "coding",
) -> tuple[Path, Path]:
    """Write identical CSV + JSON artifacts with dataset metadata (REQ-RANK-002).

    Filenames derive from the category (M2-W3 review: assistant export must not
    overwrite the coding artifact).
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    csv_path = out_dir / f"{category}_ranking.csv"
    json_path = out_dir / f"{category}_ranking.json"

    # D-109: comparison keeps raw precision; every score is rounded once here,
    # at the CSV/JSON boundary. Import locally to avoid the rank -> recommend ->
    # rank module cycle while retaining the single ratified rounding helpers.
    from app.workflows.recommend import round_optional_score, round_score

    dicts = []
    for row in ranking:
        item = asdict(row)
        item["score"] = round_score(row.score)
        item["secondary_score"] = round_optional_score(row.secondary_score)
        item["higher_effort_score"] = round_optional_score(row.higher_effort_score)
        dicts.append(item)
    # W4 review BLOCKING-2: an export cites the sources IT carries, not the catalogue.
    attribution = attributions_for({r.evidence_source for r in ranking}, priced=True, pricing_sources=None)

    fields = list(RankingRow.__dataclass_fields__)
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        # REQ-LIC-002. M5's security review left this half unattributed: the JSON cited its sources
        # and the CSV of the SAME RUN cited nothing. A CC-BY obligation ships where the data is
        # served, and this is the file an analyst actually opens — "it is in the other file" is not
        # a licence position. Metadata rides as `#` comment lines ABOVE the header so a reader that
        # skips comments gets exactly the table it got before; the header is still the first
        # non-comment line.
        for line in (BLEND_NOTE, *attribution):
            f.write(f"# {line}\n")
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(dicts)

    payload = {
        "note": BLEND_NOTE,
        "attribution": attribution,
        "generated_from": generated_from,
        "rows": dicts,
    }
    json_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return csv_path, json_path
