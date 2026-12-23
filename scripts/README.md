# scripts/

LLM-free, deterministic and fast (seed C.7). Run them through `make` — `make help` lists every target.

| Script | Run by | Purpose |
|---|---|---|
| `secrets_scan.py` | `make secrets` (a leg of `make gate`) | gitleaks over the files git tracks, every match redacted |
| `standup.sh` | `make standup`; `/start-session` | where things stand in one screen: open PRs, open issues, `docs/later.md`, git state |
| `create_labels.py` | `make labels` | creates the missing issue labels on GitHub from the table in `.agents/rules/issues.md`, once per repository |
| `next_adr.py` | `make next-adr`; `/log-decision` | the next free ADR id in `docs/decisions.md`, without reading the file |
| `prune_merged.py` | `make prune-merged`; `/post-merge` | deletes local branches whose work is on the default branch; local only |
| `leak_scan.py` | `make leak-scan` | REPORT ONLY, always exit 0: tracked files that look like data (a dump, a key store, a large CSV) |
| `cost_ledger.py` | `make cost`, `make cost-advise`; `.claude/statusline.py` | ADVISORY: tokens this project's Claude Code sessions spent, from their local transcripts |
| `write_install_marker.py` | `make install` | writes `.gp/installed`: the DevFlow version this tree installed |
| `export_project.py` | `make export-project` (distribution only) | produces an installation from the package |
| `pin-actions.sh` | by hand, when a workflow action changes | pins every workflow `uses:` to a commit SHA |
| `upgrade_v8.py` | the owner's line in `UPGRADING.md`; `--check` by the upgrade session | a v7.x or v8.x project's upgrade to the tag: the file part in one commit, and the done test |
| `upgrade_v8.shipped` | `upgrade_v8.py`, read from the tag (never installed); written by the workshop when it cuts a release | every copy DevFlow shipped of each file the upgrade replaces, by blob: a file matching none is the project's change |

A project adds its own scripts under the same rule: no model calls, runs in seconds, reached through a `make` target.

**The Bash guard** is `.claude/hooks/bash_guard.py`, run by the PreToolUse hook in `.claude/settings.json` (and by
`.codex/hooks.json` for Codex). It enforces the git lines of the floor in `AGENTS.md` §4. **The statusline** is
`.claude/statusline.py`: it runs the owner's own statusline command and appends DevFlow's segment; it reads files
only and makes no network call.
