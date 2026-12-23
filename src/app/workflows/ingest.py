"""Ingestion workflow: run context + per-source loaders (REQ-ING-001/-004).

A run stamps every stored row with the same ``observed_at`` and reports
per-source stored/skipped counts (PRD §7 observability). Re-running a source
replaces its working set deterministically (REQ-ING-004).
"""

from __future__ import annotations

import math
import sqlite3
from datetime import date

from app.clients.aider import parse_polyglot, staleness_flag
from app.clients.arc_prize import parse_arc_agi_2
from app.clients.arena import ARENA_BOARDS, parse_arena
from app.clients.datacurve import parse_datacurve
from app.clients.deepswe import parse_deepswe
from app.clients.epoch import (
    parse_swe_bench_verified as parse_epoch_swe_bench_verified,
)
from app.clients.epoch import validate_last_verified
from app.clients.litellm import parse_pricing
from app.clients.livebench import parse_livebench
from app.clients.metr import parse_metr
from app.clients.models_dev import parse_facts, parse_models_dev
from app.clients.osworld import parse_osworld
from app.clients.protocols import RawSource, SourceError
from app.clients.simplebench import parse_simplebench
from app.clients.swebench import parse_verified
from app.clients.terminalbench import parse_terminalbench_4
from app.workflows.model_age import store_facts
from app.workflows.registry import resolve_effort
from app.workflows.run_records import RunContext as RunContext
from app.workflows.run_records import SourceReport as SourceReport
from app.workflows.schema import (
    EFFORT_LEVELS,
    EFFORT_UNSPECIFIED,
    PricingRow,
    ScoreRow,
    reset_source,
)


def _store_pricing(
    conn: sqlite3.Connection, source_name: str, rows: list[PricingRow], run: RunContext
) -> None:
    """Replace one source's pricing working set atomically (REQ-ING-004)."""
    try:
        with conn:
            reset_source(conn, "pricing", source_name)
            conn.executemany(
                "INSERT INTO pricing (alias, input_per_m, output_per_m, context,"
                " source, source_url, observed_at) VALUES (?,?,?,?,?,?,?)",
                [
                    (
                        r.alias,
                        r.input_per_m,
                        r.output_per_m,
                        r.context,
                        r.source,
                        r.source_url,
                        run.observed_at,
                    )
                    for r in rows
                ],
            )
    except sqlite3.IntegrityError as exc:
        msg = f"{source_name}: pricing working set violates schema constraints: {exc}"
        raise SourceError(msg) from exc


def ingest_litellm(conn: sqlite3.Connection, source: RawSource, run: RunContext) -> SourceReport:
    """Fetch + parse LiteLLM pricing and replace its working set (REQ-ING-001/-004)."""
    rows, skipped = parse_pricing(source.fetch_raw(), source=source.name, source_url=source.url)
    _store_pricing(conn, source.name, rows, run)
    report = SourceReport(source=source.name, stored=len(rows), skipped=skipped)
    run.reports.append(report)
    return report


def ingest_models_dev(conn: sqlite3.Connection, source: RawSource, run: RunContext) -> SourceReport:
    """Fetch + parse the models.dev makers' prices (REQ-ING-005/-004, D-194), and every entry's release facts."""
    raw = source.fetch_raw()
    rows, skipped = parse_models_dev(raw, source=source.name, source_url=source.url)
    _store_pricing(conn, source.name, rows, run)
    # D-258 (#642): the same catalogue dates releases and flags routers for the score-only rule.
    store_facts(conn, parse_facts(raw), source=source.name, source_url=source.url, observed_at=run.observed_at)
    report = SourceReport(source=source.name, stored=len(rows), skipped=skipped)
    run.reports.append(report)
    return report


def _calendar_date(value: str | None) -> str | None:
    """A run date only if it IS one (M17 closure security seat MINOR-2). Every client meets here, so
    upstream text can no longer become an `evidence_date` by truncation: `<script>alert(1)</script>`
    had become `<script>al`. The rule `epoch_board.py` and `arena_slices.py` each carried on their own."""
    if not isinstance(value, str) or not value.strip():
        return None
    try:
        return date.fromisoformat(value.strip()[:10]).isoformat()
    except ValueError:
        return None


def _store_scores(
    conn: sqlite3.Connection, source_name: str, rows: list[ScoreRow], run: RunContext
) -> int:
    """Replace one source's score working set atomically (REQ-ING-004).

    An IntegrityError is re-raised as SourceError so THIS source aborts loudly
    while callers batching sources can proceed with the rest (architecture §3);
    the transaction rolls back, so the old working set survives.
    """
    try:
        stored_rows = []
        unclassified = 0
        for row in rows:
            # M17 closure security seat MINOR-2: an infinite score made coding's floor `null` and a
            # recommendation answer 500. Refused loudly, so the source carries its last good data
            # (D-156), rather than dropped where nobody would see it.
            # #92 (N3): a missing score is refused the same way, as a SourceError: `isfinite(None)`
            # raised TypeError, which no caller turns into a failed source.
            if not isinstance(row.score, (int, float)) or not math.isfinite(row.score):
                msg = f"{source_name}: a score that is not finite ({row.raw_name!r}: {row.score}); refused"
                raise SourceError(msg)
            if row.effort is not None and row.effort not in EFFORT_LEVELS:
                msg = f"{source_name}: invalid score effort {row.effort!r}"
                raise SourceError(msg)
            inferred = resolve_effort(row.raw_name, row.effort)
            # W-010: `unspecified` is the right VALUE and silence is the wrong DISCLOSURE. A row
            # whose name carries an effort-looking suffix nobody could confirm is counted here, so
            # `effort_unknown: 0` means "none found" rather than "nothing looked".
            unclassified += int(inferred.unclassified_suffix)
            stored_rows.append((row, inferred.effort or EFFORT_UNSPECIFIED))
        with conn:
            reset_source(conn, "scores", source_name)
            conn.executemany(
                "INSERT INTO scores (raw_name, benchmark, metric, score, harness, effort,"
                " run_date, cost_total, source, source_url, observed_at)"
                " VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                [
                    (
                        r.raw_name,
                        r.benchmark,
                        r.metric,
                        r.score,
                        r.harness,
                        effort,
                        _calendar_date(r.run_date),
                        r.cost_total,
                        r.source,
                        r.source_url,
                        run.observed_at,
                    )
                    for r, effort in stored_rows
                ],
            )
    except sqlite3.IntegrityError as exc:
        msg = f"{source_name}: score working set violates schema constraints: {exc}"
        raise SourceError(msg) from exc
    return unclassified


def ingest_arena(conn: sqlite3.Connection, source: RawSource, run: RunContext) -> SourceReport:
    """Fetch + parse the Arena text leaderboard (REQ-ING-007/-004)."""
    # REQ-SRC-011. The benchmark label is looked up from the REGISTERED board whose id is this
    # source's name -- never defaulted. The first version read `getattr(source, "benchmark",
    # "Arena text")`, and the M14-W2 seat showed what that cost: replace it with the text label and
    # the `document` board's Elo merged into `assistant` (Claude Opus 5 at 1516.3 became the chat
    # leader) while all 905 tests stayed green. A source name no board claims is refused here.
    board = next((b for b in ARENA_BOARDS.values() if b.id == source.name), None)
    if board is None:
        msg = (
            f"arena ingest: no registered board has source id {source.name!r}; "
            f"known: {sorted(b.id for b in ARENA_BOARDS.values())}"
        )
        raise SourceError(msg)
    rows, skipped = parse_arena(
        source.fetch_raw(),
        source=source.name,
        source_url=source.url,
        benchmark=board.benchmark,
    )
    unclassified = _store_scores(conn, source.name, rows, run)
    report = SourceReport(
        source=source.name,
        stored=len(rows),
        skipped=skipped,
        effort_unknown=unclassified,
    )
    run.reports.append(report)
    return report


def ingest_arc_agi_2(conn: sqlite3.Connection, source: RawSource, run: RunContext) -> SourceReport:
    """Read ARC Prize's committed public-evaluation derivation and replace its working set (REQ-SRC-012)."""
    rows, skipped = parse_arc_agi_2(source.fetch_raw(), source=source.name)
    unclassified = _store_scores(conn, source.name, rows, run)
    report = SourceReport(source=source.name, stored=len(rows), skipped=skipped, effort_unknown=unclassified)
    run.reports.append(report)
    return report


def ingest_terminalbench_4(conn: sqlite3.Connection, source: RawSource, run: RunContext) -> SourceReport:
    """Fetch + parse Terminal-Bench's 4.1.0 leaderboard submissions and replace their working set (REQ-SRC-012, D-263)."""
    rows, skipped = parse_terminalbench_4(source.fetch_raw(), source=source.name, source_url=source.url)
    unclassified = _store_scores(conn, source.name, rows, run)
    report = SourceReport(source=source.name, stored=len(rows), skipped=skipped, effort_unknown=unclassified)
    run.reports.append(report)
    return report


def ingest_datacurve(conn: sqlite3.Connection, source: RawSource, run: RunContext) -> SourceReport:
    """Fetch + parse Datacurve's DeepSWE job and replace its working set (REQ-SRC-012, D-216)."""
    rows, skipped = parse_datacurve(source.fetch_raw(), source=source.name)
    unclassified = _store_scores(conn, source.name, rows, run)
    report = SourceReport(source=source.name, stored=len(rows), skipped=skipped, effort_unknown=unclassified)
    run.reports.append(report)
    return report


def ingest_livebench(conn: sqlite3.Connection, source: RawSource, run: RunContext) -> SourceReport:
    """Fetch + parse LiveBench's pinned release and replace its working set (REQ-SRC-013, D-219)."""
    rows, skipped = parse_livebench(source.fetch_raw(), source=source.name)
    unclassified = _store_scores(conn, source.name, rows, run)
    report = SourceReport(source=source.name, stored=len(rows), skipped=skipped, effort_unknown=unclassified)
    run.reports.append(report)
    return report


def ingest_metr(conn: sqlite3.Connection, source: RawSource, run: RunContext) -> SourceReport:
    """Fetch + parse METR's time horizons and replace their working set (REQ-SRC-013, D-219, D-268)."""
    rows, skipped = parse_metr(source.fetch_raw(), source=source.name)
    unclassified = _store_scores(conn, source.name, rows, run)
    report = SourceReport(source=source.name, stored=len(rows), skipped=skipped, effort_unknown=unclassified)
    run.reports.append(report)
    return report


def ingest_osworld(conn: sqlite3.Connection, source: RawSource, run: RunContext) -> SourceReport:
    """Fetch + parse the OSWorld-Verified workbook and replace its working set (REQ-SRC-013, D-219)."""
    rows, skipped = parse_osworld(source.fetch_raw(), source=source.name)
    unclassified = _store_scores(conn, source.name, rows, run)
    report = SourceReport(source=source.name, stored=len(rows), skipped=skipped, effort_unknown=unclassified)
    run.reports.append(report)
    return report


def ingest_simplebench(conn: sqlite3.Connection, source: RawSource, run: RunContext) -> SourceReport:
    """Fetch + parse SimpleBench's leaderboard file and replace its working set (REQ-SRC-013, D-219)."""
    rows, skipped = parse_simplebench(source.fetch_raw(), source=source.name)
    unclassified = _store_scores(conn, source.name, rows, run)
    report = SourceReport(source=source.name, stored=len(rows), skipped=skipped, effort_unknown=unclassified)
    run.reports.append(report)
    return report


def ingest_swebench(conn: sqlite3.Connection, source: RawSource, run: RunContext) -> SourceReport:
    """Fetch + parse SWE-bench Verified and replace its working set (REQ-ING-002/-004)."""
    rows, skipped = parse_verified(source.fetch_raw(), source=source.name, source_url=source.url)
    unclassified = _store_scores(conn, source.name, rows, run)
    report = SourceReport(
        source=source.name,
        stored=len(rows),
        skipped=skipped,
        effort_unknown=unclassified,
    )
    run.reports.append(report)
    return report


def ingest_epoch(conn: sqlite3.Connection, source: RawSource, run: RunContext) -> SourceReport:
    """Ingest Epoch's local SWE-bench CSV as its own source (REQ-ING-010).

    The benchmark and metric deliberately match the existing SWE-bench category,
    while ``source.name`` and the parser's ``inspect_ai`` harness keep the evidence
    independently attributable. Re-runs replace only this Epoch board's rows.
    """
    last_verified = getattr(source, "last_verified", None)
    if last_verified is None:
        msg = f"{source.name}: last_verified is mandatory for the Epoch bundle"
        raise SourceError(msg)
    last_verified = validate_last_verified(last_verified, source_name=source.name)

    rows, skipped = parse_epoch_swe_bench_verified(
        source.fetch_raw(), source=source.name, source_url=source.url
    )
    unclassified = _store_scores(conn, source.name, rows, run)
    report = SourceReport(
        source=source.name,
        stored=len(rows),
        skipped=skipped,
        last_verified=last_verified,
        effort_unknown=unclassified,
    )
    run.reports.append(report)
    return report


def ingest_deepswe(conn: sqlite3.Connection, source: RawSource, run: RunContext) -> SourceReport:
    """Ingest the signed DeepSWE board with explicit effort accounting.

    Release dates remain model metadata and are never stored as ``run_date``.
    Consequently source and per-plan health disclose this board as undated.
    """
    last_verified = getattr(source, "last_verified", None)
    if last_verified is None:
        msg = f"{source.name}: last_verified is mandatory for the Epoch bundle"
        raise SourceError(msg)
    last_verified = validate_last_verified(last_verified, source_name=source.name)

    rows, stats = parse_deepswe(source.fetch_raw(), source=source.name, source_url=source.url)
    unclassified = _store_scores(conn, source.name, rows, run)
    report = SourceReport(
        source=source.name,
        stored=len(rows),
        skipped=stats.skipped,
        last_verified=last_verified,
        # Two populations, both REQ-CAN-005: the parser's rows whose EXPLICIT effort was
        # unusable, plus W-010's rows whose suffix could not be confirmed at store time.
        effort_unknown=stats.unknown_effort + unclassified,
        effort_conflicts=stats.conflicts,
    )
    run.reports.append(report)
    return report


def ingest_aider(conn: sqlite3.Connection, source: RawSource, run: RunContext) -> SourceReport:
    """Fetch + parse Aider polyglot; staleness surfaces in the report (REQ-ING-003/-004)."""
    rows, skipped = parse_polyglot(source.fetch_raw(), source=source.name, source_url=source.url)
    unclassified = _store_scores(conn, source.name, rows, run)
    report = SourceReport(
        source=source.name,
        stored=len(rows),
        skipped=skipped,
        health=staleness_flag(rows, run.observed_at),
        effort_unknown=unclassified,
    )
    run.reports.append(report)
    return report
