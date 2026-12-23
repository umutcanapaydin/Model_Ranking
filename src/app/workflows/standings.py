"""Every board's standings, as positions: what the phone will combine on the device (D-160, D-167;
the combination itself arrives with #61).

The phone fetches this whole payload whatever the question is, so the request reveals nothing about
the question (D-167 clause 1). It carries POSITIONS and no score, so no code on the phone can
average two scales, whatever a later change tries (D-105, D-167 clause 2).

A board is a source: every source holds exactly one benchmark under one metric (measured on the
2026-09-25 candidate, and refused here if that ever stops being true). The models that stand on it
are every reconciled model, priced or not (D-258 clause 4, #642): a model with no price stands on a priced
board too, and is listed apart in `unpriced_models` (D-218 clause 1's field), so every `models` entry keeps its
price. A budget pick still ranks only priced models (`recommend.py`). Effort follows D-112, as every surface does: a board a surface ranks at one effort
(`ranking_effort`) stands at that effort; any other board stands on each model's best evidence, and
every standing says which effort its evidence was run at, so the phone can disclose an unequal
comparison (M17-W4 review B1).
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from typing import Any

from app.workflows import access_served
from app.workflows.categories import CATEGORIES
from app.workflows.rank import (
    BLEND_INPUT_WEIGHT,
    BLEND_OUTPUT_WEIGHT,
    attributions_for,
    credits_for,
    secondary_evidence_sources,
    served_pricing_sources,
)

#: The metrics served today, every one higher-is-better. A position needs to know which way a board
#: runs; a metric not named here is refused rather than ranked the wrong way round.
#: #379 (D-219; D-268): `minutes` is METR's time horizon, the length of task a model finishes half the time.
HIGHER_IS_BETTER = frozenset({"elo", "ips", "% correct", "% resolved", "% pass_rate_2", "ECI", "minutes"})

# Every row of a registered model. A priced board's row once needed its model's price median, which hid every
# model registered from its score alone (D-258 clause 4, #642); a price decides `models` against
# `unpriced_models` below, never whether a row stands.
_ROWS = """
    SELECT s.source, s.benchmark, s.metric, s.model_id, s.score, s.effort, s.run_date, s.observed_at,
           s.harness, s.raw_name
    FROM scores s
    JOIN models m ON m.id = s.model_id
"""


@dataclass(frozen=True)
class _Row:
    source: str
    benchmark: str
    metric: str
    model: str
    score: float
    effort: str
    run_date: str | None
    observed_at: str
    harness: str
    raw_name: str


def _policies() -> dict[str, str]:
    """benchmark -> the effort a surface ranks it at (D-112). A surface ranks its benchmark across
    every source, so every board of that benchmark stands at that effort (second review R5); two
    surfaces asking two efforts of one benchmark is refused, never settled by which came last."""
    policies: dict[str, str] = {}
    for spec in CATEGORIES.values():
        if not spec.ranking_effort:
            continue
        held = policies.setdefault(spec.primary_benchmark, spec.ranking_effort)
        if held != spec.ranking_effort:
            msg = f"{spec.primary_benchmark}: surfaces rank it at two efforts ({held!r}, {spec.ranking_effort!r})"
            raise ValueError(msg)
    return policies


def _evidence(rows: list[_Row]) -> _Row:
    """A model's evidence row on a board: its best score, and among equal scores the newest run,
    then harness and name, as `rank.category_ranking` breaks the same tie (M1-W3 MINOR-3)."""
    ordered = sorted(rows, key=lambda r: (r.harness, r.raw_name))
    ordered.sort(key=lambda r: r.run_date or "", reverse=True)
    ordered.sort(key=lambda r: r.score, reverse=True)
    return ordered[0]


#: D-268 clause 5: a board whose rows carry no date, dated by the day its publisher last updated it. Without this its
#: age is unknown, and an unknown age never reads as old (D-259), so a board its publisher stopped would be served as
#: current. METR's file dates no evaluation (a `release_date` is a model's, D-139); its page says it "is no longer
#: actively updated", and its last model was added on 2026-05-08 (read from the published page, D-256). Keyed by
#: source and by benchmark (`app.clients.metr.SOURCE_NAME`, `.BENCHMARK`; a test holds them equal); kept here, not in
#: the client, because the serving process never loads a fetcher.
METR_LAST_UPDATED = "2026-05-08"
PUBLISHER_LAST_UPDATED: dict[str, str] = {"metr_time_horizons": METR_LAST_UPDATED}
PUBLISHER_LAST_UPDATED_BY_BENCHMARK: dict[str, str] = {"METR time horizon": METR_LAST_UPDATED}


def evidence_dates(conn: sqlite3.Connection) -> dict[str, str | None]:
    """Each board's newest evidence: the latest `run_date` of the rows it stands on (linked, at its surface's effort),
    `None` when none is dated. `/v1/boards` publishes it as `evidence_date`, and `/v1/categories` reads the same
    number to lead a family (D-259, #649), so the date on screen and the date that decided are one."""
    policies = _policies()
    newest: dict[str, str | None] = {}
    for source, benchmark, effort, run_date in conn.execute(
            "SELECT s.source, s.benchmark, s.effort, s.run_date FROM scores s JOIN models m ON m.id = s.model_id"):
        if (policy := policies.get(benchmark)) is not None and effort != policy:
            continue
        held = newest.get(source)
        newest[source] = max(held, run_date) if held and run_date else held or run_date or None
    for source, updated in PUBLISHER_LAST_UPDATED.items():
        if source in newest and newest[source] is None:
            newest[source] = updated
    return newest


def board_standings(conn: sqlite3.Connection) -> dict[str, Any]:
    """The `/v1/boards` payload, without the API version the route adds. Raises ValueError on an
    unattributed source, a metric whose direction is not declared, or a source holding more than
    one board."""
    policies = _policies()
    grouped: dict[str, dict[str, list[_Row]]] = {}
    shape: dict[str, tuple[str, str]] = {}
    for raw in conn.execute(_ROWS):
        row = _Row(*raw)
        if row.metric not in HIGHER_IS_BETTER:
            msg = f"{row.source}: metric {row.metric!r} has no declared direction; add it to HIGHER_IS_BETTER"
            raise ValueError(msg)
        if shape.setdefault(row.source, (row.benchmark, row.metric)) != (row.benchmark, row.metric):
            msg = f"{row.source}: holds more than one board ({shape[row.source][0]!r}, {row.benchmark!r})"
            raise ValueError(msg)
        policy = policies.get(row.benchmark)
        if policy is not None and row.effort != policy:
            continue
        grouped.setdefault(row.source, {}).setdefault(row.model, []).append(row)

    boards: list[dict[str, Any]] = []
    dates = evidence_dates(conn)
    for source in sorted(grouped):
        (attribution,) = attributions_for([source], priced=False)  # raises on an unattributed source
        evidence = sorted((_evidence(rows) for rows in grouped[source].values()),
                          key=lambda r: (-r.score, r.model))
        standings: list[dict[str, Any]] = []
        for index, row in enumerate(evidence):
            # Competition ranking: tied models share a position, so a tie's order means nothing (#44).
            tied = index > 0 and evidence[index - 1].score == row.score
            position = standings[-1]["position"] if tied else index + 1
            standings.append({"model": row.model, "position": position, "effort": row.effort})
        kept = [r for rows in grouped[source].values() for r in rows]
        benchmark, metric = shape[source]
        boards.append({
            "id": source, "benchmark": benchmark, "metric": metric,
            "ranking_effort": policies.get(benchmark),
            "evidence_date": dates.get(source),
            "observed_at": max(r.observed_at for r in kept)[:10],
            "attribution": attribution,  # a retired source's too, for an older release's artifact (#265 B2)
            "standings": standings,
        })

    accessibility = access_served.served(conn)
    standing_models = {s["model"] for board in boards for s in board["standings"]}
    models: list[dict[str, Any]] = []
    # D-218 clause 1 (#378): a model only a quality-only board names has no price, so it is listed
    # apart, with no price field at all, rather than in `models` with a null one: every `models`
    # entry keeps its price, as every client already reads it, and a missing price is never a zero.
    unpriced: list[dict[str, Any]] = []
    for mid, display, vendor, in_m, out_m in conn.execute(
            "SELECT m.id, m.display, m.vendor, p.in_m, p.out_m FROM models m "
            "LEFT JOIN px_median p ON p.model_id = m.id ORDER BY m.id"):
        if mid not in standing_models:
            continue
        entry: dict[str, Any] = {"id": mid, "display": display, "vendor": vendor}
        if in_m is None or out_m is None:
            unpriced.append({**entry, "accessibility": accessibility.get(mid)})
        else:
            models.append({**entry, "blended_per_m": round(in_m * BLEND_INPUT_WEIGHT + out_m * BLEND_OUTPUT_WEIGHT, 2),
                           "accessibility": accessibility.get(mid)})
    # The #260 review's M1: the accessibility served is credited too, whatever boards are served.
    accessible = {model["id"] for model in models + unpriced if model["accessibility"] is not None}
    # #262: a recommendation also cites its secondary benchmark's sources, every row of them, past the
    # effort filter above; so the credits cover them too, and the screen credits all an answer cites.
    secondaries = {source for spec in CATEGORIES.values() for source in secondary_evidence_sources(conn, spec)}
    attributions = list(attributions_for(sorted({b["id"] for b in boards} | secondaries), priced=True,
                                         pricing_sources=served_pricing_sources(conn),
                                         metadata_sources=sorted(access_served.sources(conn, accessible))))
    return {
        "attributions": attributions,
        # #260: each publisher those attributions credit, with its licence and links, for the
        # phone's Credits screen.
        "credits": credits_for(attributions),
        "boards": boards,
        "models": models,
        "unpriced_models": unpriced,
    }


def standings_row_count(payload: dict[str, Any]) -> int:
    """How many (board, model) positions a payload publishes: the boot-time egress bound."""
    return sum(len(board["standings"]) for board in payload["boards"])
