# Installing DevFlow

One package for every OS. Only the way you get the tools differs: **Windows** below, or **macOS /
Linux** after it. Then the **common steps**, the same everywhere — in Git Bash on Windows, in a
terminal elsewhere.

| Tool | Why DevFlow needs it |
|---|---|
| git, bash and grep | the scripts and the pre-push hook are bash; on Windows that is Git Bash |
| Python ≥3.11 | the Bash guard and DevFlow's few scripts are Python on every stack |
| GNU make | every command is a make target; the post-edit hook runs `make check-fast` |
| gh, the GitHub CLI | `make labels`, `make standup` and the draft pull requests the skills open |
| gitleaks | `make secrets`, a leg of `make gate` before every push |
| Claude Code 2.1.295 or later | the hooks set `"onFailure": "block"`, which Claude Code reads from 2.1.295 |

**The Bash guard** (`.claude/hooks/bash_guard.py`) refuses only the floor in `AGENTS.md` §4: force and mirror
pushes, a push to the default branch, `reset --hard`, discarding checkouts and restores, `clean -f`, `--no-verify`,
`gh pr merge` / `gh pr ready`, and a recursive `rm` outside the temp directory, a `mktemp` result or a whole
`.claude/worktrees/<name>`. It is not pinned by hash: a change to it is an ordinary reviewed pull request.

**Permission modes.** `permissions.allow` in `.claude/settings.json` names the read-only and gate commands that
never ask. An unattended run (`/plan-run`) needs a mode that does not prompt — Claude Code's auto mode, or
`--dangerously-skip-permissions` inside a sandbox; there the hooks are the only guard, which is why they fail
closed. In Claude Code's macOS sandbox pip cannot reach the system trust store (`OSStatus -26276`): set
`PIP_USE_DEPRECATED=legacy-certs` in the `env` of `.claude/settings.local.json`.

## Windows

Windows 10 or 11, working in **Git Bash**: every command in this file after the installs runs there,
never in PowerShell or cmd, because the Makefile's recipes are POSIX shell. Claude Code on Windows
runs its Bash tool and its hooks through Git Bash as well.

Install from PowerShell or Windows Terminal (winget ships with Windows 11 and current Windows 10),
then open a **new** Git Bash window so it reads the new PATH:

```powershell
winget install -e --id Git.Git
winget install -e --id Python.Python.3.12 --scope user
winget install -e --id ezwinports.make
winget install -e --id GitHub.cli
winget install -e --id Gitleaks.Gitleaks
```

The Python package is the python.org installer, and winget runs it with "add to PATH" on.

**Then turn off the Microsoft Store aliases for Python.** Windows puts a `python.exe` and a
`python3.exe` on PATH that open the Store instead of running anything. Settings → Apps → Advanced
app settings → App execution aliases: switch off both **App Installer** entries, `python.exe` and
`python3.exe`. The python.org installer provides `python` and `py` but no `python3`, so afterwards
`python3` is simply not found. That is correct: the Makefile and the guards fall back to `python`.
If no interpreter works at all, every guarded tool call is refused with
`BLOCKED: this guard cannot read the tool call -- no working python3 or python on PATH (see INSTALL.md).`

Verify, in the new Git Bash:

| Command | Expect |
|---|---|
| `git --version` | `git version 2.x.windows.N` |
| `command -v python` | a path under `AppData/Local/Programs/Python/` — **not** `WindowsApps` |
| `python -c 'import json, sys; print(sys.version)'` | `3.12.x` — this is the check the guards run |
| `command -v python3` | nothing, or a real interpreter — never a `WindowsApps` path |
| `make --version` | `GNU Make 4.4.1` |
| `gh --version`, then `gh auth login` | `gh version 2.x`, logged in to the host your repository is on |
| `gitleaks version` | `8.x` |

What you do **not** have to do on Windows:

- **Symlinks.** `CLAUDE.md` is a one-line file, `@AGENTS.md`, so it loads the house rules whatever
  `core.symlinks` says.
- **Line endings.** `.gitattributes` checks out `*.sh`, `.githooks/*`, the `Makefile`, `*.mk` and
  `.devflow-stack` with LF on every OS, whatever `core.autocrlf` says.
- **The console code page.** The Makefile exports `PYTHONUTF8=1` and `.claude/settings.json` sets it
  for the hooks, so a cp1254 or cp1252 console no longer garbles a file or crashes a script. To run
  a script by hand outside `make`, add it to your shell once: `echo 'export PYTHONUTF8=1' >> ~/.bashrc`.
- **The venv layout.** A Windows venv keeps its interpreter in `.venv/Scripts/`; the Makefile looks
  there.

Prefer WSL2? Follow the Linux steps inside the distribution and keep the clone on its filesystem.

## macOS / Linux

**macOS**, with [Homebrew](https://brew.sh):

```bash
xcode-select --install                   # git, make and bash (the Command Line Tools)
brew install python@3.12 gh gitleaks
```

The Command Line Tools' own `python3` is older than 3.11: the Makefile skips it and finds
`python3.12`, and the guards can still use it. Without the Command Line Tools, `/usr/bin/python3` is
a stub that only offers to install them, and the guards refuse every call until a real Python is on
PATH.

**Debian / Ubuntu** (Ubuntu 24.04 or later, Debian 13 or later):

```bash
sudo apt update
sudo apt install -y git make python3 python3-venv gh gitleaks
```

Older releases: Ubuntu 22.04 ships Python 3.10, so add `python3.11 python3.11-venv`; neither it nor
Debian 12 packages gitleaks — take the binary from its releases page,
<https://github.com/gitleaks/gitleaks/releases>.

Verify:

| Command | Expect |
|---|---|
| `git --version` | any recent git |
| `python3.12 --version` (or `python3.11`, `python3`) | 3.11 or later |
| `make --version` | GNU Make — the 3.81 macOS ships works |
| `gh --version`, then `gh auth login` | `gh version 2.x`, logged in |
| `gitleaks version` | `8.x` |

## Common steps

In Git Bash (Windows) or a terminal (macOS, Linux), at the repository root.

1. **Get the files.** An existing repository: [Installing into an existing repository](#installing-into-an-existing-repository)
   below, then step 2. A brand-new project (`<tag>` is the DevFlow release you install, e.g. `v8.0`):

   ```bash
   git init -b main my-project && cd my-project
   git remote add devflow https://github.com/SADCAIVibe/DevFlow.git
   git fetch devflow --tags
   git archive <tag> | tar -xf -
   ```
2. **Name the project in `pyproject.toml`** (a Python product), and point the coverage paths at your package.
3. `make install` — *every clone*: the venv and the project; it records the installed version in `.gp/installed`.
4. **The install commit, by you:** `git add -A && git commit -m "Install DevFlow <tag>"`, then
   `git remote add origin <your repository> && git push -u origin main`.
5. `make hooks` — *every clone*: `make gate` runs before every push.
6. `make labels` — once per repository (without `gh` it prints the labels to create by hand).
7. **`/setup-project`** in a Claude Code session started in the repository root. A few questions; it writes
   `docs/project-brief.md` and `.devflow-stack` on a branch and opens a draft PR. Merging it is you signing the choices.
8. A stack other than `python`: bind it in `stack.mk` ([Binding another stack](#binding-another-stack)).
9. Branch protection on the default branch (`docs/branch-protection.md`) if the repository can have it. CI on a
   self-hosted runner: set the variable `DEVFLOW_RUNNER` to the runner's label; unset, GitHub's `ubuntu-latest`.
10. Fill `AGENTS.md` §1–§2, `docs/prd.md` and `docs/architecture.md`, then start work: `/file-issue`, or straight to
    `/fix-issue` / `/work-enhancement`.

## Installing into an existing repository

DevFlow's files are added beside yours and **nothing of yours is overwritten**. Work on a branch; the owner merges.

```bash
git switch -c setup/devflow
git remote add devflow https://github.com/SADCAIVibe/DevFlow.git
git fetch devflow --tags
# every DevFlow path you already have (writes nothing):
git ls-tree -r --name-only <tag> | while IFS= read -r f; do [ -e "$f" ] && echo "COLLIDES  $f"; done
# copy only the paths you do not have, and stage them by path:
new=$(git ls-tree -r --name-only <tag> | while IFS= read -r f; do [ -e "$f" ] || echo "$f"; done)
[ -n "$new" ] && git archive <tag> $new | tar -xf - && git add $new
```

| Colliding path | Rule |
|---|---|
| `README.md` | Merge: your title and description on top, DevFlow's README after it. |
| `.gitignore` | Concatenate: `git show <tag>:.gitignore >> .gitignore`, committed first. |
| `src/`, `tests/` | Keep yours; DevFlow's scaffold files join beside them, and a file at the same path stays yours. |
| `CLAUDE.md`, `AGENTS.md` | Move what yours says into `AGENTS.md` §1–§2, then take DevFlow's `CLAUDE.md` (`@AGENTS.md`). |
| `docs/decisions.md` | DevFlow's universal decisions first, yours after them, keeping their ids. |
| `Makefile`, `pyproject.toml` | Take DevFlow's, then carry yours over: your targets into `stack.mk`, a Python project's `[project]` table and dependencies into DevFlow's `pyproject.toml`. |
| `.husky/`, `.pre-commit-config.yaml` | Keep yours, and call `.githooks/pre-push` from your pre-push hook instead of running `make hooks`. |
| `.github/workflows/` | A human's part: keep yours and add DevFlow's `ci.yml` beside them, under another name if taken. |
| anything else | Keep yours, read DevFlow's, merge by hand. |

Then continue at step 2 of the common steps. `make leak-scan` and `docs/adoption-audit.template.md` help read an
adopted codebase before changing it.

## Binding another stack

`.devflow-stack` names the product's stack in one word (`python` by default). On any other value, the targets run
the commands bound in `stack.mk` — a file you write at the repository root, which DevFlow never ships:

| Variable | Runs as | Unbound |
|---|---|---|
| `STACK_FAST` | `make check-fast`, after every edit | skipped, with a line saying so |
| `STACK_LINT` | `make lint` | skipped, with a line saying so |
| `STACK_TYPECHECK` | `make typecheck` | skipped, with a line saying so |
| `STACK_TEST` | `make test` | **fails** with `BIND ME:` — the gate cannot do without tests |
| `STACK_DEPS` | `make deps` | skipped, with a line saying so |

**Keep `STACK_FAST` to seconds.** It runs after every edit: a formatter check or a linter on the changed files, never
a build or a test. Field projects lost 1–8 minutes per edit to a post-edit hook that ran the suite.

**Keep `STACK_TEST` to what a push needs.** The full suite belongs in CI. A long suite (a UI suite on a simulator)
runs its fast part here — the build, the unit tests and the UI tests of the screens the change touched — and the rest
in CI or before a release.

**Example — a Swift/iOS product.** `.devflow-stack` holds `swift`, and `stack.mk`:

```make
SCHEME      ?= MyApp
DESTINATION ?= platform=iOS Simulator,name=iPhone 16

STACK_FAST      = swiftlint lint --quiet $$(git diff --name-only HEAD -- '*.swift')
STACK_LINT      = swiftlint lint --strict
STACK_TYPECHECK = xcodebuild build -scheme $(SCHEME) -destination '$(DESTINATION)' -derivedDataPath build/dd -quiet
# Unit tests only at the push; the UI suite runs in CI and before a release. A hung simulator is killed after 15 min.
STACK_TEST      = timeout 900 xcodebuild test -scheme $(SCHEME) -destination '$(DESTINATION)' -derivedDataPath build/dd -only-testing:MyAppTests -quiet
STACK_DEPS      = echo "deps: Dependabot alerts on the repository cover Swift packages"
```

On Windows `xcodebuild` cannot run. Bind the leg to skip there, with the reason, as long as a macOS clone or a CI job
still runs it before every merge:

```make
ifeq ($(OS),Windows_NT)
STACK_TEST = echo "SKIPPED test on Windows: xcodebuild needs macOS -- CI runs it"
endif
```

**CI** runs ruff, mypy and pytest in `.github/workflows/ci.yml`; on another stack a human changes the `test` job's
steps to the product's own commands.
