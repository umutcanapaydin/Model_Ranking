"""The release Security-Reviewer's delta 2026-12-18f (#651 D-265, #662): M39 and M40.

M39: a size or a variant word after a quantization word stops the host join whatever separates it from the rest of
the name (`(`, `:`, `/`, `.`), not only `-`, `_` or a blank: two sizes stay two models, and the pair is reported.

M40: DeepSWE's board is dated by its newest job only when that job's time is a real instant (no `99:99:99`) and
its day is not after today; otherwise the rows stay undated, as a file with no job time does (D-265 clause 1).
"""

from __future__ import annotations

import datetime as dt
import json

import pytest

from .test_quant_host_suffix_648 import TODAY, _conn, _id, _model_of


@pytest.mark.parametrize("tail", ["({})", "({}):beta", ":{}", "/{}", ".{}", "{}(beta)"])
def test_a_size_after_a_quantization_word_stops_the_join_after_any_separator(tail: str) -> None:
    """M39: `zeta-9-fp8-70b(beta)` and `zeta-9-fp8-7b(beta)` are two models, neither joined to Zeta 9."""
    from app.workflows.registry import reconcile

    child, sibling = "zeta-9-fp8-" + tail.format("70b"), "zeta-9-fp8-" + tail.format("7b")
    conn = _conn([child, sibling, "Zeta 9"])
    report = reconcile(conn, today=TODAY)
    assert _model_of(conn, child) != _model_of(conn, sibling)
    assert _id("Zeta 9") not in {_model_of(conn, child), _model_of(conn, sibling)}
    assert report.duplicates, "a pair that stops the join is reported, never merged in silence"


@pytest.mark.parametrize("name", ["zeta-9-fp8-acme(mini)", "zeta-9-fp8-acme:mini", "zeta-9-fp8-acme/mini"])
def test_a_variant_word_after_a_quantization_word_stops_the_join_after_any_separator(name: str) -> None:
    """M39 for R50's variant words: `mini` behind any separator is still a variant, never a host's affix."""
    from app.workflows.registry import reconcile

    conn = _conn([name, "Zeta 9"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, name) != _id("Zeta 9")


def test_a_decimal_size_is_one_word() -> None:
    """The fix keeps a dot between digits: `7.5b` is a size, not `7` and `5b`."""
    from app.workflows.registry import _before_quantization

    assert _before_quantization("zeta-9-fp8-7.5b") == ("zeta-9", False)


def _board(finished: object) -> str:
    return json.dumps({"latest_job": {"finished_at": finished}, "rows": [
        {"source": "deep-swe", "model": "m1", "harness": "mini-swe-agent", "pass_at_1": 0.5}]})


@pytest.mark.parametrize("finished", [
    "2026-09-01T99:99:99Z", "2026-09-01T24:00:00Z", "2026-09-01T12:60:00Z", "2026-09-01T12:00:00+25:00",
])
def test_an_impossible_job_time_leaves_the_board_undated(finished: str) -> None:
    """M40: a time of day that is no instant does not date the board."""
    from app.clients.datacurve import parse_datacurve

    rows, _ = parse_datacurve(_board(finished))
    assert rows and all(row.run_date is None for row in rows)


def test_a_job_day_after_today_leaves_the_board_undated() -> None:
    """M40: a job that finished after today cannot date the board (a future board would never age out)."""
    from app.clients.datacurve import parse_datacurve

    tomorrow = (dt.datetime.now(dt.UTC) + dt.timedelta(days=2)).strftime("%Y-%m-%dT00:00:00Z")
    rows, _ = parse_datacurve(_board(tomorrow))
    assert rows and all(row.run_date is None for row in rows)


def test_a_job_time_in_another_zone_is_dated_by_its_utc_day() -> None:
    """The day is the instant's day in UTC: 23:30 at -02:00 on 31 August is 1 September."""
    from app.clients.datacurve import parse_datacurve

    rows, _ = parse_datacurve(_board("2026-08-31T23:30:00-02:00"))
    assert rows and {row.run_date for row in rows} == {"2026-09-01"}


@pytest.mark.parametrize("finished", ["0001-01-01T00:00:00+23:59", "9999-12-31T23:59:59-23:59"])
def test_a_job_time_that_overflows_in_utc_leaves_the_board_undated(finished: str) -> None:
    """The re-verify's M41: an instant whose UTC day falls outside the calendar must not raise out of the parser
    (an `OverflowError` is no `SourceError`, and it would end the whole night's build); the rows stay undated."""
    from app.clients.datacurve import parse_datacurve

    rows, _ = parse_datacurve(_board(finished))
    assert rows and all(row.run_date is None for row in rows)
