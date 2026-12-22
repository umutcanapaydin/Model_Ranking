"""#654, D-263: the first hosted night after the board moves to `terminalbench_4_1` is not refused (Tester round).

The author's claim: a board seen for the first time is "returning" (D-164 clause 3, `_mostly_new` skips an empty
live set), and `fingerprint_of` on a live artifact that still holds `terminalbench_4` rows reads `computer-use`
as blind. Proven here through `refresh()`, with the control that the guard does bite once the live artifact holds
the new board. Also: the calibration record is the source of `computer-use`'s thresholds, and the public copy drops
the removed id's rows.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from app.workflows import public, refresh
from app.workflows.categories import CATEGORIES

from .test_api_v1 import _seeded_db
from .test_refresh import _wide

ROOT = Path(__file__).resolve().parents[2]
NAMES = 12


def _tb(path: Path, source: str, benchmark: str, *, names: range = range(NAMES)) -> Path:
    """`_wide`'s artifact plus one Terminal-Bench board of `source`, a row per probe model in `names`."""
    _wide(path, models=NAMES)
    conn = sqlite3.connect(path)
    try:
        conn.executemany(
            "INSERT INTO scores (model_id, raw_name, source, benchmark, metric, score, harness, effort,"
            " source_url, observed_at) VALUES (?, ?, ?, ?, '% resolved', ?, 'claude-code', 'high', 'fixture://x', 't')",
            [(f"probe-{i:02d}", f"Probe {i:02d}", source, benchmark, 40.0 + i) for i in names])
        conn.commit()
    finally:
        conn.close()
    return path


def _surface(summary: refresh.ServingSummary | None, name: str) -> frozenset[object]:
    assert summary is not None
    return frozenset(summary.models.get(name, frozenset()))


def test_a_live_artifact_with_the_old_id_reads_computer_use_blind(tmp_path: Path) -> None:
    """covers #654 criterion 4: the old rows rank nowhere, so the surface is blind (and so may return)."""
    live = refresh.fingerprint_of(_tb(tmp_path / "live.db", "terminalbench_4", "Terminal-Bench 4.0"))
    candidate = refresh.fingerprint_of(_tb(tmp_path / "cand.db", "terminalbench_4_1", "Terminal-Bench 4.1"))
    assert not _surface(live, "computer-use")
    assert len(_surface(candidate, "computer-use")) == NAMES


def test_the_first_night_after_the_rename_publishes_through_refresh(tmp_path: Path) -> None:
    """covers #654 criterion 4: live holds only `terminalbench_4` rows, the candidate only `terminalbench_4_1`."""
    live = _tb(tmp_path / "advisor.db", "terminalbench_4", "Terminal-Bench 4.0")

    def build(argv: list[str]) -> int:
        _tb(Path(argv[argv.index("--db") + 1]), "terminalbench_4_1", "Terminal-Bench 4.1")
        return 0

    outcome, code = refresh.refresh(live, builder=build)
    assert code == refresh.EXIT_PUBLISHED, outcome.reason
    published = refresh.fingerprint_of(live)
    assert len(_surface(published, "computer-use")) == NAMES


def test_control_a_live_artifact_that_holds_the_new_board_is_still_guarded(tmp_path: Path) -> None:
    """The first-night pass is the empty-live rule, not a hole: 8 of 12 rows new on a board the live one holds
    is over the submission cap of half (`MAX_SUBMISSION_GAIN`) and is refused."""
    live = _tb(tmp_path / "advisor.db", "terminalbench_4_1", "Terminal-Bench 4.1", names=range(4))

    def build(argv: list[str]) -> int:
        _tb(Path(argv[argv.index("--db") + 1]), "terminalbench_4_1", "Terminal-Bench 4.1", names=range(12))
        return 0

    outcome, code = refresh.refresh(live, builder=build)
    assert code == refresh.EXIT_REFUSED, outcome.reason


def test_computer_use_thresholds_are_the_calibration_record(tmp_path: Path) -> None:
    """covers #654 criterion 3: read from `docs/research/issue-654-computer-use-calibration.json`, not restated."""
    record = json.loads((ROOT / "docs/research/issue-654-computer-use-calibration.json").read_text("utf-8"))
    spec = CATEGORIES["computer-use"]
    assert (spec.close_call, spec.value_window) == (record["close_call"], record["value_window"])
    assert (spec.primary_source, spec.primary_benchmark) == (record["source"], record["benchmark"])
    assert round(2 * record["stderr"], 1) == record["close_call"]


def test_the_public_copy_drops_the_removed_id_s_rows(tmp_path: Path) -> None:
    """covers #654 criterion 2: an artifact an older release built still holds `terminalbench_4` rows."""
    built, served = tmp_path / "built.db", tmp_path / "public.db"
    _seeded_db(built)
    with sqlite3.connect(built) as conn:
        columns = [row[1] for row in conn.execute("PRAGMA table_info(scores)")]
        picked = ", ".join("?" if c == "source" else c for c in columns)
        planted = conn.execute(f"INSERT INTO scores ({', '.join(columns)}) SELECT {picked} FROM scores",
                               ("terminalbench_4",)).rowcount
    assert planted > 0
    public.derive(built, served)
    with sqlite3.connect(served) as conn:
        assert conn.execute("SELECT count(*) FROM scores WHERE source = 'terminalbench_4'").fetchone()[0] == 0
        assert conn.execute("SELECT count(*) FROM scores").fetchone()[0] > 0
