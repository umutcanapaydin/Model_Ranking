<!-- The upgrade's checklist, from UPGRADING.md. The pull request's last commit deletes this file. -->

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

## DevFlow files the project had changed

The upgrade replaced each with v8.0.2's copy; the command beside it shows the project's own version. Carry over what is still needed, to v8's copy or `stack.mk`, and list it in the PR body.

- `.agents/rules/issues-qa.md`: `git show b1923b9ebf72:.agents/rules/issues-qa.md`
- `.agents/rules/issues.md`: `git show b1923b9ebf72:.agents/rules/issues.md`
- `.agents/rules/practices.md`: `git show b1923b9ebf72:.agents/rules/practices.md`
- `.claude/agents/Security-Reviewer.md`: `git show b1923b9ebf72:.claude/agents/Security-Reviewer.md`
- `.claude/agents/Tester.md`: `git show b1923b9ebf72:.claude/agents/Tester.md`
- `.claude/hooks/bash_guard.py`: `git show b1923b9ebf72:.claude/hooks/bash_guard.py`
- `.claude/settings.json`: `git show b1923b9ebf72:.claude/settings.json`
- `.claude/skills/file-issue/SKILL.md`: `git show b1923b9ebf72:.claude/skills/file-issue/SKILL.md`
- `.claude/skills/fix-issue/SKILL.md`: `git show b1923b9ebf72:.claude/skills/fix-issue/SKILL.md`
- `.claude/skills/going-live/SKILL.md`: `git show b1923b9ebf72:.claude/skills/going-live/SKILL.md`
- `.claude/skills/log-decision/SKILL.md`: `git show b1923b9ebf72:.claude/skills/log-decision/SKILL.md`
- `.claude/skills/pre-merge/SKILL.md`: `git show b1923b9ebf72:.claude/skills/pre-merge/SKILL.md`
- `.claude/skills/setup-project/SKILL.md`: `git show b1923b9ebf72:.claude/skills/setup-project/SKILL.md`
- `.claude/skills/work-enhancement/SKILL.md`: `git show b1923b9ebf72:.claude/skills/work-enhancement/SKILL.md`
- `.codex/hooks.json`: `git show b1923b9ebf72:.codex/hooks.json`
- `INSTALL.md`: `git show b1923b9ebf72:INSTALL.md`
- `Makefile`: `git show b1923b9ebf72:Makefile`
- `docs/branch-protection.md`: `git show b1923b9ebf72:docs/branch-protection.md`
- `permission-matrix.md`: `git show b1923b9ebf72:permission-matrix.md`
- `scripts/README.md`: `git show b1923b9ebf72:scripts/README.md`
- `scripts/create_labels.py`: `git show b1923b9ebf72:scripts/create_labels.py`
- `scripts/next_adr.py`: `git show b1923b9ebf72:scripts/next_adr.py`
- `scripts/prune_merged.py`: `git show b1923b9ebf72:scripts/prune_merged.py`
- `scripts/secrets_scan.py`: `git show b1923b9ebf72:scripts/secrets_scan.py`
- `scripts/standup.sh`: `git show b1923b9ebf72:scripts/standup.sh`
- `scripts/write_install_marker.py`: `git show b1923b9ebf72:scripts/write_install_marker.py`
