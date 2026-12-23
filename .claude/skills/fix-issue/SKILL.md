---
name: fix-issue
description: Use to fix a bug — an issue or the owner's report of something broken. Red test first, the smallest fix, `make gate`, one draft PR whose body is the record.
---

1. **Read the issue** (`gh issue view <n> --comments`). Unclear what is wrong, or larger than one fix →
   `/triage-issue` first. A feature or refactor is `/work-enhancement`, not this skill.
2. Branch `fix/issue-<n>-<slug>` from the default branch. Never work on the default branch.
3. **Reproduce with a failing test, and commit it alone:** `test: reproduce #<n> (red)`.
   - Test the symptom the user saw, at the lowest level that still shows it: the function when the bug is in
     one function, the endpoint or screen flow when it lives in the wiring between parts.
   - It must fail **for the reported reason** — read the failure message; an import error or a typo in the
     test is not red.
   - Every other test still passes. The separate commit shows the test came before the fix.
   - No test can reproduce it (device-only, timing, visual) → say so in the PR body and write the manual
     check you will run instead.
4. **The smallest fix that turns it green:** `fix: <what>`. Touch only what the issue covers — no refactors,
   no adjacent improvements. Something else you notice: fix it here if it is small and in a file you already
   touch; otherwise one line in `docs/later.md`.
   **Honest green:** no test, assertion, fixture or coverage floor weakened, skipped or deleted; no branch on
   the test's inputs; no mock of the code under fix.
   **Is it a class?** If the same mistake sits in other places, fix those that are in scope and note the rest
   in `docs/later.md`.
5. **Three attempts that leave it red, then stop.** Make no fourth. Put the tree back as it was, comment the
   three attempts on the issue (what each changed, what the test said), open no PR, and tell the owner.
6. **Fix lands in a generated file** → stop and say so on the issue; the next generation run overwrites it.
7. Stage with `git add -u` and new files by path (never `-A`, never `--no-verify`). Run `make gate` once, on
   the committed tree. Green, then push. Never push red.
8. **Review — only when needed.** The change touches a path the project brief lists as HIGH (auth, payment,
   migrations, deploy), or the owner asks → the Code-Reviewer (`.claude/agents/Code-Reviewer.md`) or
   `/repo-review` on the branch diff. Otherwise no reviewer: the red→green test and the gate are the check.
   - BLOCKING (a defect a user would hit, an exploitable leak) → fix it on this branch, re-run the gate.
   - MINOR findings → a short list in the PR body. Not new issues.
9. `git push -u origin HEAD`, then `gh pr create --draft --body-file <file>` (the body written with the Write
   tool, `/pre-merge` §5). The body is the record:
   - **What** was broken and what changed; **Why** this fix; **How tested** (the red→green test, `make gate`,
     any manual check); anything not covered.
   - `Closes #<n>` on its own line. No AI attribution.
10. `/pre-merge` before hand-off. After the owner merges, `/post-merge`.

Never edit `.github/workflows/**`, deploy files or a production database here: propose the diff and stop.

## When the owner wants to be in the loop

The issue touches a sensitive area (AGENTS.md §6), needs design judgment, or the owner said so: write the
options and their trade-offs first and get direction before coding; pause before anything irreversible.
