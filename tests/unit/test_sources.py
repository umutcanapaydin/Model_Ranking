"""M7-W1 — the source registry agrees with the filesystem (REQ-ING-012).

`sources.py` makes the builder and the smoke gate agree with *each other*. It cannot make either
agree with *reality* — that is this file's job, and it does it by producing the list of clients
from `src/app/clients/` with `ast` rather than typing one out.

This is the M6 lesson in executable form: **an enumeration that is typed out is a denylist wearing
better clothes**, and every one of the four found in M6 was missing exactly the member that
mattered. A registry of five sources that nobody derives is the fifth.
"""

from __future__ import annotations

import ast
import pathlib

from app.clients.arena_slices import ARENA_SLICES
from app.workflows.sources import (
    ARENA_SLICE_CLIENT,
    EPOCH_BOARD_CLIENT,
    EPOCH_BOARDS,
    LOCAL_BUNDLES,
    REMOTE_SOURCES,
)

CLIENTS_DIR = pathlib.Path(__file__).resolve().parents[2] / "src" / "app" / "clients"


def _client_classes() -> dict[str, str]:
    """Every `*Client` class defined under src/app/clients/, produced from the tree."""
    found: dict[str, str] = {}
    for path in sorted(CLIENTS_DIR.glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef) and node.name.endswith("Client"):
                found[node.name] = path.name
    return found


def test_the_walk_finds_clients_at_all() -> None:
    """A derivation that silently finds nothing would make every test below vacuously pass."""
    classes = _client_classes()
    assert len(classes) >= 5, f"expected the real client modules, walked up {classes}"


def test_every_client_is_either_ingested_or_declared_a_local_bundle() -> None:
    """The check the typed-out list cannot do: nothing may be silently absent.

    A new client added to src/app/clients/ fails here until someone decides, in writing, whether
    the builder ingests it or whether it is an owner-placed artifact that must never be fetched.
    """
    declared_remote = {source.client.__name__ for source in REMOTE_SOURCES}
    declared_local = {bundle.client_class for bundle in LOCAL_BUNDLES}
    # M8: a THIRD kind of registry entry. `EPOCH_BOARDS` declares many boards that all read
    # through one parameterised client, so the client is named once here rather than per board —
    # which is the whole point of that table. This guard caught the new client the moment it
    # appeared and before it could be used, which is what it was written for.
    declared_boards = {EPOCH_BOARD_CLIENT.__name__} if EPOCH_BOARDS else set()
    # M17-W2: the fourth kind, Arena's category slices, in the same shape as the Epoch boards.
    declared_slices = {ARENA_SLICE_CLIENT.__name__} if ARENA_SLICES else set()
    declared = declared_remote | declared_local | declared_boards | declared_slices

    undeclared = {
        name: module for name, module in _client_classes().items() if name not in declared
    }
    assert not undeclared, (
        "these clients exist but the source registry neither ingests them nor declares them "
        f"local bundles: {undeclared}"
    )


def test_the_registry_names_nothing_that_does_not_exist() -> None:
    """The other direction: a client deleted from the tree must not linger in the registry."""
    existing = set(_client_classes())
    declared_local = {bundle.client_class for bundle in LOCAL_BUNDLES}

    assert declared_local <= existing, (
        f"local bundles name absent classes: {declared_local - existing}"
    )
    for source in REMOTE_SOURCES:
        assert source.client.__name__ in existing, f"{source.name} names an absent client"


def test_local_bundles_state_why_they_are_never_fetched() -> None:
    """D-101's boundary is a reason, not a status. An empty reason is an undocumented exemption."""
    for bundle in LOCAL_BUNDLES:
        assert bundle.reason.strip(), f"{bundle.name} is excluded from the build with no reason"


def test_every_remote_source_declares_a_non_zero_floor() -> None:
    """A floor of zero would let a 200-carrying-an-empty-list pass as a working dependency."""
    for source in REMOTE_SOURCES:
        assert source.minimum_rows > 0, f"{source.name} has no floor; a hollow feed would pass"


def test_arena_is_the_only_optional_source() -> None:
    """D-121 permits exactly one exception, and an exception nobody pins becomes the default.

    Added by the Stage-3b Tester: flipping `arena` back to required, and separately flipping the
    dataclass default to `required=False` for every source, both left the suite green. `required`
    is the flag that decides whether an upstream outage produces a refusal or a quiet artifact, so
    its value is an acceptance criterion, not an implementation detail.
    """
    optional = {source.name for source in REMOTE_SOURCES if not source.required}
    # M14-W2 widened this set, and the owner ruled on it (D-144, amended 2026-09-20): every board of
    # the LMArena dataset may fail a cycle without failing the build. His ruling goes further --
    # a failed source keeps serving its last good data for about a month, then its list drops --
    # and that carry-forward is scheduled work, not what this assertion pins. What it pins is the
    # SET: an exception nobody pins becomes the default.
    # M15-W3 added three more boards of the same dataset, by measurement rather than by choice
    # (`docs/research/m15-board-survey-2026-09-21.md`). The rule is unchanged and so is its reason:
    # every OPTIONAL source here is a board of the one dataset D-121/D-144 name, and nothing else
    # in this registry may be optional.
    assert optional == {
        "arena",
        "arena_document",
        "arena_factuality",
        "arena_vision",
        "arena_search",
        "arena_search_factuality",
        # M21-W1 (#185): LMArena's own WebDev board, the same dataset.
        "arena_webdev",
        # #378 (D-218 clause 1): LMArena's five image and video boards, the same dataset.
        "arena_image_edit",
        "arena_text_to_image",
        "arena_image_to_video",
        "arena_text_to_video",
        "arena_video_edit",
        # D-216 clause 4 (#265): the one exception outside the LMArena dataset, ruled by its own ADR. A
        # board fetched from Hugging Face with the owner's token, which CI's contract build never holds.
        "datacurve_deepswe",
        # #379 (D-219 clause 2): each board it serves is optional, ruled by its own ADR. None is a surface's only
        # evidence but METR's (back by D-268), and a failed night is carried by the refresh (D-156).
        "osworld_verified",
        "metr_time_horizons",
        "livebench",
        "simplebench",
    }, (
        f"D-121 + D-144 name the LMArena boards, D-216 Datacurve's and D-219 #379's, as the only optional ones; "
        f"found {optional}"
    )


def test_every_source_a_category_names_as_primary_exists_in_the_registry() -> None:
    """The registry's names are the join key the blinded-surface report is derived through.

    `build.py:_surfaces_left_without_evidence` matches `CATEGORIES[*].primary_source` against
    `RemoteSource.name`. Renaming a source therefore silently empties the surface report rather
    than breaking loudly — the mutant that renamed `arena` stayed green.
    """
    from app.workflows.categories import CATEGORIES

    known = (
        {source.name for source in REMOTE_SOURCES}
        | {b.name for b in LOCAL_BUNDLES}
        | {b.source_name for b in EPOCH_BOARDS}
        # D-262 (#653): `coding` ranks on an Arena slice, which the build reports per board (`_ingest_slices`).
        | {s.source_name for s in ARENA_SLICES}
    )
    unknown = {
        task: spec.primary_source
        for task, spec in CATEGORIES.items()
        if spec.primary_source not in known
    }
    assert not unknown, f"categories name primary sources the registry does not define: {unknown}"


def test_a_registry_name_matches_the_name_its_client_writes_rows_under() -> None:
    """The join key the M7-W1 rejection-rollback silently depends on.

    Added by the Stage-3b Tester at re-review. `build.py` rolls a rejected source back with
    `reset_source(conn, table, source.name)` — the REGISTRY's name — while `ingest.py` writes every
    row under `source.name` of the CLIENT. Those are two different objects that happen to agree
    today, and nothing asserted it: if they ever diverge the rollback deletes nothing, the rejected
    feed's rows stay in the artifact, `source_health` then reports the source as PRESENT, and the
    serving path's "no evidence source" disclosure never fires. That is the exact chain D-121
    stakes itself on, broken by a name mismatch nobody would look for.
    """
    for source in REMOTE_SOURCES:
        client = source.client()
        assert client.name == source.name, (
            f"registry calls it {source.name!r} but its client writes rows as {client.name!r}; "
            "the rejection rollback keys on the registry name and would delete nothing"
        )


def test_source_names_are_unique() -> None:
    names = [source.name for source in REMOTE_SOURCES]
    assert len(names) == len(set(names)), f"duplicate source names: {names}"


def test_the_registry_name_matches_the_client_name_it_rolls_back_by() -> None:
    """MINOR-6: the rollback's join key is asserted, not assumed.

    `_ingest_sources` rolls a rejected source back with `reset_source(conn, table, source.name)` —
    the REGISTRY name. The rows were written under `client.name`. All five agree today and nothing
    said so, which is the same silent-divergence class this file exists for: if a registry entry is
    ever renamed without its client, the rollback stops matching and MINOR-1 comes back with no
    test to notice.
    """
    for source in REMOTE_SOURCES:
        client_name = getattr(source.client(), "name", None)
        assert client_name == source.name, (
            f"registry calls it {source.name!r} but its client writes rows as {client_name!r}; "
            "the rejected-source rollback joins on the registry name and would miss them"
        )


# --- the Epoch board table (D-127) --------------------------------------------------------------


def test_every_declared_board_is_distinct_and_complete() -> None:
    """A duplicate source name would silently overwrite a category's evidence at ingestion."""
    from app.workflows.sources import EPOCH_BOARDS

    names = [b.source_name for b in EPOCH_BOARDS]
    files = [b.file for b in EPOCH_BOARDS]
    assert len(names) == len(set(names)), f"duplicate source names: {names}"
    assert len(files) == len(set(files)), f"duplicate files: {files}"
    for board in EPOCH_BOARDS:
        assert board.file.endswith(".csv")
        assert board.benchmark and board.metric and board.score_column
        assert board.scale in {"fraction", "raw"}


def test_a_fraction_board_declares_a_ceiling_and_a_raw_board_does_not() -> None:
    """The pairing is what keeps a unit conversion from becoming a silent corruption.

    A `fraction` board is multiplied by 100, so a value above 1.0 is not a score — it is a sign the
    upstream column changed meaning, and it must be rejected rather than multiplied into nonsense.
    A `raw` board (Elo, an index) has no natural ceiling, so declaring one would reject real rows.
    """
    from app.workflows.sources import EPOCH_BOARDS

    for board in EPOCH_BOARDS:
        if board.scale == "fraction":
            assert board.maximum == 1.0, (
                f"{board.source_name} is a fraction board with no 1.0 ceiling; a value of 84.7 "
                "would be multiplied to 8470"
            )
        else:
            assert board.maximum is None, (
                f"{board.source_name} is a raw board with a ceiling of {board.maximum}; an Elo "
                "board has no natural maximum and this would silently drop its leaders"
            )
