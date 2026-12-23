"""The project's Claude Code settings keep commits and pull requests free of AI attribution (AGENTS.md section 5),
and allow no `make <target>:*` wildcard. Moved from `test_bash_guard_bounds.py`, whose other tests went with v7's
Bash guard (D-266); this one reads `.claude/settings.json`, which DevFlow v8.0 keeps."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SETTINGS = ROOT / ".claude" / "settings.json"


def test_the_settings_keep_the_project_attribution_and_exact_allow_targets() -> None:
    cfg = json.loads(SETTINGS.read_text(encoding="utf-8"))
    assert cfg["attribution"] == {"commit": "", "pr": ""}
    assert not [r for r in cfg["permissions"]["allow"] if re.match(r"^(Bash|PowerShell)\(make\s+\S+:\*\)$", r)]
