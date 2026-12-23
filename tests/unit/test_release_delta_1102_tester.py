"""The release delta Tester's tests for run 1102 (`1a5fec0..970ffea`): faults injected into the range's code that the
range's own tests left green. Each case below is red when the named line is changed (the fault is in the docstring).

covers #552, #566, D-243. (The cases for #551, #553, #555 and #563 tested v7's deploy gate and wave check, which
DevFlow v8.0 deleted; they went with them, D-266.)
"""

from __future__ import annotations

import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

import pytest

from app.workflows import refresh as refresh_mod
from tests.unit.test_standup_566 import _awaiting, _clone

ROOT = Path(__file__).resolve().parents[2]


# --- #552 (D-243): the rule at its edges, and the script's refusals ---------------------------------------------

AT = dt.datetime(2026, 11, 2, 21, 30, tzinfo=dt.UTC).timestamp()


def _iso(days: float, naive: bool = False) -> str:
    then = dt.datetime.fromtimestamp(AT - days * 86400, tz=dt.UTC)
    return (then.replace(tzinfo=None) if naive else then).isoformat(timespec="seconds")


def test_552_a_stamp_in_the_future_is_named_only_beyond_a_day() -> None:
    """Faults: the future bound made 0 (every clock-skewed stamp named) or removed (an impossible stamp trusted)."""
    assert refresh_mod.silent_sources({"a": _iso(-2 / 24)}, AT) == {}
    assert refresh_mod.silent_sources({"a": _iso(-25 / 24)}, AT) == {"a": _iso(-25 / 24)}


def test_552_a_stamp_with_no_zone_is_read_as_utc() -> None:
    """Fault: a naive stamp skipped instead of read as UTC, so an old naive arrival was never named."""
    assert refresh_mod.silent_sources({"a": _iso(8, naive=True), "b": _iso(6, naive=True)}, AT) == {
        "a": _iso(8, naive=True)}


def test_552_the_rule_takes_its_days_and_returns_the_names_sorted() -> None:
    """Faults: the `days` argument ignored; the result left in the record's order."""
    last_ok = {"zeta": _iso(3), "alpha": _iso(3), "mid": _iso(1)}
    assert list(refresh_mod.silent_sources(last_ok, AT, days=2)) == ["alpha", "zeta"]
    assert refresh_mod.silent_sources(last_ok, AT, days=4) == {}


def _script(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, str(ROOT / "scripts" / "silent_sources.py"), *args], capture_output=True,
                          text=True, timeout=60, check=False)


# Explicit ids (#588): an id holding the 200,000-bracket input overflows PYTEST_CURRENT_TEST on Linux.
@pytest.mark.parametrize("content", ["[]", '{"silent": {"arena": 5}}', '{"silent": {"arena": null}}',
                                     "[" * 200000, None],
                         ids=["list", "number-arrival", "null-arrival", "deep-nesting", "undecodable"])
def test_552_the_script_refuses_what_is_not_a_map_of_strings(tmp_path: Path, content: str | None) -> None:
    """Faults: a non-object record taken for "no silent source"; a non-string arrival accepted; the recursion error
    of a deeply nested file left as a traceback; an undecodable file left as a traceback."""
    record = tmp_path / "advisor.db.refresh.json"
    if content is None:
        record.write_bytes(b'{"silent": {"a": "\xff\xfe"}}')
    else:
        record.write_text(content, encoding="utf-8")
    done = _script("--issue", str(record))
    assert done.returncode == 2 and done.stdout == "", (done.returncode, done.stdout, done.stderr[-300:])
    assert done.stderr.startswith("silent sources:") and "Traceback" not in done.stderr, done.stderr[-300:]


def test_552_the_issue_quotes_each_name_and_arrival_and_lists_them_sorted(tmp_path: Path) -> None:
    """Faults: a name or an arrival left bare (an @mention would notify); a backtick left to break the quoting; the
    names left in the record's order."""
    record = tmp_path / "advisor.db.refresh.json"
    record.write_text(json.dumps({"silent": {"zeta": "2026-10-01T00:00:00+00:00", "@owner`x": "2026-09-01"}}),
                      encoding="utf-8")
    body = json.loads(_script("--issue", str(record)).stdout)["body"]
    rows = [line for line in body.splitlines() if line.startswith("| `")]
    assert rows == ["| `@owner'x` | `2026-09-01` |", "| `zeta` | `2026-10-01T00:00:00+00:00` |"], body
    plain = _script(str(record)).stdout.splitlines()
    assert [line.split()[0] for line in plain] == ["@owner`x", "zeta"]


# --- #566: standup.sh reads each default-branch candidate, `refs/remotes/origin/master` included ----------------

def test_566_a_clone_whose_default_branch_is_origin_master_still_compares(tmp_path: Path) -> None:
    """Fault: `refs/remotes/origin/master` dropped from the candidates -- with no other default ref, "ADRs awaiting"
    listed nothing."""
    clone, env = _clone(tmp_path)

    def git(*args: str) -> None:
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@x", *args], cwd=clone, check=True,
                       capture_output=True, env=env)

    git("push", "-q", "origin", "main:refs/heads/master")
    git("fetch", "-q", "origin")
    git("remote", "set-head", "origin", "-d")
    git("update-ref", "-d", "refs/remotes/origin/main")
    git("switch", "-q", "fix/issue-1-x")
    git("branch", "-D", "main")
    assert _awaiting(clone, env) == ["D-101"]
