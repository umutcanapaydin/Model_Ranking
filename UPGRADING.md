# Upgrading to DevFlow v8.0

v8.0 mostly **removes** things: the mandatory machinery of v7.x (records validator, ledgers, process log, deploy
gate, review-need, gate stamp, heavy mode, the shipped conformance suite) and the records a project wrote for it.
A v7.x project keeps its code, tests, PRD, architecture, security invariants and decisions. Older than v7.0:
install v8.0 fresh beside your code instead (`INSTALL.md`, "Installing into an existing repository").

## The owner's part: one line, one sentence

1. In Claude Code, in the project's root, paste this line (the leading `!` runs it as your own shell command):

   ```bash
   ! git fetch -q --no-tags https://github.com/SADCAIVibe/DevFlow.git tag v8.0.2 && git show v8.0.2:scripts/upgrade_v8.py | python3 - v8.0.2
   ```

   The line first checks everything: the default branch checked out, nothing uncommitted, a DevFlow v7.x or v8.x
   project, the tag, no hook outside the project that the upgrade would break. If anything is wrong, it lists every
   problem with the command that fixes it and changes nothing; fix them and paste the line again. Then it makes the
   branch `upgrade/v8.0.2`, does the file part of the upgrade in one commit, prints what it deleted, and deletes the
   tag it fetched. If a step fails (a hook refuses the commit, you press Ctrl-C), it undoes itself: the project is
   as it was. It changes no product code and no product test. The same line works from v7.x and from v8.x; from
   v8.x it deletes nothing but the old process's hooks, and step 2 is shorter: see "From a v8.x project" below.

   **A v8.0.1 attempt left half done** (you are on `upgrade/v8.0.1`, its changes uncommitted): paste the same line.
   It undoes that attempt, keeps its files under `refs/devflow/`, and prints the one command to run next.
2. From v7.x: quit Claude Code, start it again in the same folder, and say: **v8.0'a geç** (or "upgrade to v8.0"). That
   session does the rest below and opens one draft pull request. You merge it.

**Why a restart.** A running v7.x session holds the old Bash guard pinned by hash. The moment the script puts
v8.0's guard in place, that session refuses every command until it restarts. This was tested on 2026-12-20. The
v7.x guard itself lets the script run, but the session that ran it cannot go on.

## What the script does

`scripts/upgrade_v8.py` needs no model and can be run again: all or nothing. Before it touches anything it lists
every problem at once; after that, a step that fails puts back exactly what the run changed. Run on the branch an
attempt cut short left (`upgrade/v8.*`, no commit), it undoes that attempt; it refuses if a change there is not
the attempt's (an edit made after it, a staged file it never writes), and leaves your untracked files where they are. It passes over a file that is not there. It warns, without stopping,
about an open branch that changes a record it deletes.
- **v8.0's own files:** the guard, the settings, the statusline, the hooks, the skills, the agent profiles, the
  rules, the scripts, the Makefile and the shipped documents, all taken from the tag. `AGENTS.md` is v8.0's, with
  the project's §1–§2 carried over. A workflow file that is DevFlow's own copy (v7.0 or later, whatever its
  `runs-on`) is replaced by v8.0's, keeping each job's `runs-on` exactly as the project had it; one the project
  changed is kept untouched and listed as "kept (customised)"; a workflow the project does not have is not added.
- **What v8.0 no longer ships:** the v7.x scripts, skills, hooks, templates and dotfiles, and the git hooks the
  upgrade breaks, whoever wrote them: a hook (a file named as git names its hooks) in the folder git runs hooks from
  or under `.githooks/` that RUNS a script the upgrade deletes, or `make` with a target the project's Makefile had
  and neither v8.0's Makefile nor `stack.mk` has. A shell hook is read as shell, a Python hook by its `subprocess`
  and `os` calls; a name in an echo, a print or a comment is no call. Each is named in the report and the commit; a
  hook only `.git/hooks/` held is first copied to `.devflow-upgrade/removed-hooks/`. Any other hook stays and runs
  at the upgrade's commit. If one refuses the commit, the run undoes itself, names the hook and prints one line:
  the same line with `--drop-hook <hook>`, which deletes that hook with the upgrade. A hook outside the project (a
  global `core.hooksPath`) or under a product folder is never touched: one the upgrade would break is a problem the
  line lists.
- **DevFlow files the project had changed:** each file the upgrade replaces is compared, byte for byte, with every
  copy DevFlow ever shipped at that path (`scripts/upgrade_v8.shipped`, read from the tag, never installed). One
  that matches none is the project's change: the upgrade still takes the tag's copy, and names the file in the
  commit and at the end of `UPGRADE-v8.0.md`, with the command that shows the project's version.
- **The records the old process wrote:** the process log, the ledgers (warnings, control events), the watchlist,
  closure reports, wave and milestone checklists and plans, the verdict files under `docs/reviews/`, the adoption
  audit, the old marks under `.gp/`, the allow files, `.install-lock` and `.governed-records`. Gate stamps under
  `.git/` are removed too. `docs/owner-actions.md` starts again from v8.0's empty copy.
- `UPGRADE-v8.0.md` at the root, the session's checklist: the section below, word for word. The pull request's
  last commit deletes it, and a new session that finds it is told so (`SessionStart`).

`python3 scripts/upgrade_v8.py --check` reads two things. It lists every old-process term left in the upgrade's own
files (DevFlow's files, `AGENTS.md`, `CLAUDE.md`, `README.md`, `Makefile`, `stack.mk`, `.github/`, `.claude/`,
`.agents/`, `.codex/`, `.githooks/`, `docs/project-brief.md`, `docs/later.md`, `docs/owner-actions.md`; the list of
terms is in the script) — never product code or the product's documents, whose words are the product's. It also
lists every changed product path outside `tests/`, a workflow of the project's included. A file changed or deleted
under `tests/` is an `info` line: information for the pull request, never a finding.

## The session's part

You are finishing a DevFlow v7.x → v8.0 upgrade on the branch the script made (`upgrade/v8.0.2`). The owner said
"v8.0'a geç". The file part is done and committed. `git show --stat HEAD` lists it, and every deleted file can still
be read with `git show <default branch>:<path>`. Work through these in order without waiting for the owner, then
open one draft PR. The control is that PR's diff: the owner reads it and merges.

1. **Tests:** run the project's test command (`make test`, or its own runner if that cannot run here) and fix what
   the upgrade broke. A test that fails on the default branch too is not the upgrade's: leave it, and name it
   separately in the PR body.
2. **Never delete or edit a product test.** Only a test of a tool the upgrade deleted, failing for that reason, may
   be deleted. The PR body lists every deleted test by file name.
3. **DevFlow files the project had changed** (the script lists them at the end of this file, if any): carry each
   change that is still needed onto v8's copy, or into `stack.mk` for a make target, and list them in the PR body.
   The project's own targets from the old Makefile go into `stack.mk` too.
4. **Save the open work before it is gone.** Read the deleted records (`docs/process-log.md`, the ledgers,
   `docs/watchlist.md`, `docs/owner-actions.md`, the review verdicts, the closure reports) on the default branch.
   For each item that is still open and is about the product (an unfixed bug, an owner step still waiting, an
   accepted risk), write one line in `docs/later.md`. **At most 10 lines.** If there are more, keep the 10 that
   matter most and give the number left out in the PR body.
5. **AGENTS.md:** §1–§2 are the project's. Compare the old file (`git show <default branch>:AGENTS.md`). Carry over
   a project rule only if it changed product code many times (v8.0 §7); drop rules like "close all open issues
   first" or "open an issue for every finding".
6. **Remove the old process from what stays:** `CLAUDE.md`, `README.md`, `stack.mk` and the hooks lose every
   reference to the old process's waves, milestones, heavy and light mode, ledgers, the deploy gate, review-need,
   falsify, bootstrap-check, session-check and the rest. Remaining documents lose their record frontmatter (the
   `---` block with `id:`, `status:` and similar). Do not change a workflow's `runs-on` or runner settings. For each
   workflow the script kept (its "kept (customised)" line), put v8.0's version in the PR body as a proposed diff for
   the owner; never edit the workflow itself.
7. **Keep:** product code, `docs/prd.md`, `docs/architecture.md`, `docs/security-invariants.md`,
   `docs/decisions.md`, AGENTS.md's project sections. **Rewrite** `docs/project-brief.md` on v8.0's
   `docs/project-brief.template.md`: carry each answer into the field of the same name, drop the questions v8.0
   no longer asks, keep `Paths that make a change HIGH:` to auth, payment, migration and deploy paths, and fill
   `Device check:`.
8. **GitHub:**
   - Close the open issues about DevFlow's own machinery (the guard, the deploy gate, records, ledgers, gates),
     each with "v8.0 ile gereksiz" ("obsolete in v8.0").
   - Low-priority issues a review spawned: move each to `docs/later.md` (within the 10 lines) and close it.
   - Product bugs and feature requests stay open.
   - Delete the labels that are not in `.agents/rules/issues.md`'s table and that no open issue uses.
   - Close the old process's milestones.
   - Delete the remote branches fully merged into the default branch. Leave unmerged ones alone and name them in
     the PR body.
9. **Look once more:** `python3 scripts/upgrade_v8.py --check` prints no `path` line, and no `term` line except the
   product's own words (a feature called a watchlist, a light mode in a README), each named in the PR body. Never
   reword the product to pass it. The last commit deletes `UPGRADE-v8.0.md`.
10. **One draft PR:** push the branch (the pre-push hook runs `make gate`; if a test that failed before the upgrade
    makes it refuse, tell the owner which one, never bypass it), open the PR (the body written with the Write tool,
    sent with `--body-file`), then `/pre-merge`. If the job was large, do not stop for it: the body starts with a
    short summary (how many tests deleted, how many files carried over). It also lists what the script deleted, by
    category and count (in the first commit's message), the lines moved to `docs/later.md`, the closed issues and
    the unmerged branches.

**If the default branch moves while the PR is open** (an open PR was merged): merge the default branch into this
branch. In a conflict, an old-process record (a path the first commit deleted) stays deleted; a DevFlow file keeps
the new version's copy; product code takes the default branch's.

## After the merge

`make install`, `make hooks`, and a new Claude Code session.

## From a v8.x project

The owner's line on a v8.x project updates only DevFlow's own files on `upgrade/v8.0.2`, in one commit: the guard,
the settings, the skills, the agent profiles, the rules, the scripts, the Makefile and the shipped documents,
`AGENTS.md` from §3 on, and a workflow only where it is DevFlow's own copy. It deletes nothing but the git hooks it
breaks: the records v8 writes (`docs/plans/`, `docs/reviews/`, `docs/owner-actions.md`, `docs/later.md`) stay. No
restart: v8's settings pin no hash, and the Bash hook reads the guard file on each call. In the same session the
owner says "UPGRADE-v8.0.md'yi uygula", and the session:

1. Does steps 1–3 of UPGRADING.md's "The session's part": the tests, no product test deleted or edited, the
   project's changes carried onto the replaced files.
2. For each workflow the script kept (its "kept (customised)" line), puts the new version in the PR body as a
   proposed diff for the owner; it never edits the workflow.
3. Runs `python3 scripts/upgrade_v8.py --check` (no `path` line), deletes `UPGRADE-v8.0.md` in the last commit,
   pushes the branch and opens **one draft** PR as step 10 there says. The owner merges it.

**If the default branch moves while the PR is open** (an open PR was merged): merge the default branch into this
branch. In a conflict, an old-process record (a path the first commit deleted) stays deleted; a DevFlow file keeps
the new version's copy; product code takes the default branch's.

## What changed for you

**`v8.0.2`** — PATCH: the upgrade line, all or nothing (2026-12-21). Do not use v8.0 or v8.0.1: on a project whose
own git hooks run `make` at each commit, their line stopped with every change staged and no commit. The line now:
- checks everything first and lists every problem with its command, changing nothing;
- deletes the git hooks the upgrade breaks (a script it deletes, a make target it removes), so the commit goes
  through with the hooks that remain;
- undoes itself when a step fails;
- undoes a v8.0.1 attempt left half done and prints the one next command;
- warns about an open branch that changes a record it deletes.

It names the DevFlow files your project had changed, and the session carries over what is still needed. A hook that
refuses the commit gets one line: the same line with `--drop-hook`. The session deletes a test only when it tests a
tool the upgrade deleted, and the PR body lists each one: the PR's diff is what you check.

**`v8.0.1`** — PATCH: the fixes from the fresh-eyes review. Do not use v8.0 (2026-12-21). The Bash guard now
refuses `gh pr merge` and `gh pr ready` anywhere in a command's text, so a PR body is written with the Write tool
and sent with `--body-file`. The upgrade:
- keeps a workflow you customised;
- has a `--check` that reads only DevFlow's own files;
- finishes a run that was cut short when you run it again;
- deletes the tag it fetched.

A v8.0 project moves to v8.0.1 with the same line and no restart. The starter no longer declares `orjson`, whose
advisories failed CI's dependency audit.

**`v8.0`** — MAJOR: one mode, three rules, the mandatory machinery and its records removed (2026-12-18). The two
owner steps above are the whole upgrade. What you will notice: edits are no longer followed by a test run; review
findings no longer become issues; there is no process log, ledger or deploy gate; a release ends with your device
check.
