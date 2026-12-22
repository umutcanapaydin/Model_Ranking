"""#662 and R50 (the owner's answer, 2026-12-18): what stops #648's cut after a quantization word.

#648 reads whatever follows a quantization word as a host's affix (`hy4-fp8-modal` is `hy4`), unless those words hold a
parameter size (the #648 delta's M36: `zeta-9-fp8-70b` and `zeta-9-fp8-7b` stay two models).

#662 (the release Security re-verify's M37): a mixture-of-experts size (`8x7b`) and an active-parameter word (`a3b`) are
sizes there too, as `70b` is.

R50, the owner *(translated)*: "No. Variant words such as mini, nano, flash, pro, lite, max, turbo are not host suffixes;
like a size they stop the join, the name stays as itself, and it goes on the 'possible duplicate' list."
"""

from __future__ import annotations

import pytest

from .test_quant_host_suffix_648 import TODAY, _conn, _id, _model_of


@pytest.mark.parametrize(("child", "sibling"), [
    ("zeta-9-fp8-8x7b", "zeta-9-fp8-8x22b"),
    ("zeta-9-fp8-a3b", "zeta-9-fp8-a22b"),
])
def test_a_mixture_of_experts_or_active_size_after_a_quantization_word_is_no_host(child: str, sibling: str) -> None:
    """#662: two sizes are two models (D-258 clause 3), with or without the `fp8` between."""
    from app.workflows.registry import reconcile

    conn = _conn([child, sibling, "Zeta 9"])
    report = reconcile(conn, today=TODAY)
    assert _model_of(conn, child) != _model_of(conn, sibling)
    assert _id("Zeta 9") not in {_model_of(conn, child), _model_of(conn, sibling)}
    assert f"{_id(child)} ~ {_id('Zeta 9')}" in report.duplicates


@pytest.mark.parametrize("variant", ["mini", "nano", "flash", "pro", "lite", "max", "turbo", "Mini", "acme-mini"])
def test_a_variant_word_after_a_quantization_word_stops_the_join(variant: str) -> None:
    """R50: `o3-fp8-mini` is not `o3`; the name stands as itself and is listed as a possible duplicate."""
    from app.workflows.registry import reconcile

    child = f"zeta-9-fp8-{variant}"
    conn = _conn([child, "Zeta 9"])
    report = reconcile(conn, today=TODAY)
    assert _model_of(conn, child) != _id("Zeta 9")
    assert f"{_model_of(conn, child)} ~ {_id('Zeta 9')}" in report.duplicates


def test_a_host_after_a_quantization_word_still_joins() -> None:
    """The #648 rule stands for a word that is neither a size nor a variant: `hy4-fp8-modal` is `hy4`."""
    from app.workflows.registry import reconcile

    conn = _conn(["hy4-fp8-modal", "Hy4"], prices=["tencent/hy4"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "hy4-fp8-modal") == "hy4"


def test_a_variant_word_before_the_quantization_word_stays_with_the_name() -> None:
    """`zeta-9-mini-fp8-acme` is Zeta 9 Mini served by a host: the variant is part of the model, before the cut."""
    from app.workflows.registry import reconcile

    conn = _conn(["zeta-9-mini-fp8-acme", "Zeta 9 Mini", "Zeta 9"])
    reconcile(conn, today=TODAY)
    assert _model_of(conn, "zeta-9-mini-fp8-acme") == _id("Zeta 9 Mini")
