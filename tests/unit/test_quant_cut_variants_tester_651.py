"""The release Tester's delta 2026-12-18f: the named entries of #662 and R50 that no author test reached.

R50 names seven variant words; `_VARIANT_WORDS` adds five of the same kind (`plus`, `ultra`, `air`, `small`, `large`),
and `_CUT_SIZE` reads a dotted size (`7.5b`) and a million-parameter size (`600m`). Each stops the join as a size does.
"""

from __future__ import annotations

import pytest

from .test_quant_host_suffix_648 import TODAY, _conn, _id, _model_of


@pytest.mark.parametrize("word", ["plus", "ultra", "air", "small", "large", "Ultra"])
def test_the_other_variant_words_stop_the_join(word: str) -> None:
    from app.workflows.registry import reconcile

    child = f"zeta-9-fp8-{word}"
    conn = _conn([child, "Zeta 9"])
    report = reconcile(conn, today=TODAY)
    assert _model_of(conn, child) != _id("Zeta 9")
    assert f"{_model_of(conn, child)} ~ {_id('Zeta 9')}" in report.duplicates


@pytest.mark.parametrize(("size", "other"), [("7.5b", "3.5b"), ("600m", "300m"), ("8X7B", "8X22B"), ("A3B", "A22B")])
def test_a_dotted_million_or_upper_case_size_stops_the_join(size: str, other: str) -> None:
    from app.workflows.registry import reconcile

    child, sibling = f"zeta-9-fp8-{size}", f"zeta-9-fp8-{other}"
    conn = _conn([child, sibling, "Zeta 9"])
    report = reconcile(conn, today=TODAY)
    assert _model_of(conn, child) != _model_of(conn, sibling)
    assert _id("Zeta 9") not in {_model_of(conn, child), _model_of(conn, sibling)}
    assert f"{_id(child)} ~ {_id('Zeta 9')}" in report.duplicates
