---
name: pre-merge
description: Use when handing a finished branch with a draft PR to the owner to merge — gate green, the PR body, the owner's merge line — and when stacking several drafts on one integration branch.
---

The owner merging cannot read every line. This makes the hand-over safe and short.

## 1 · The base — merge it in, never rebase

Read the PR's **real** base; never assume the default branch:

```bash
gh pr view <pr> --json baseRefName
git fetch origin <base>          # a stale remote-tracking ref understates how far behind you are
git rev-list --left-right --count origin/<base>...HEAD
```

Behind → show `git log --oneline HEAD..origin/<base>` and offer to merge the base in (inside `/plan-run`,
just do it). Merge, never rebase or force-push: a rebase rewrites commits a reviewer may have read. The base
moved → the gate runs again.

## 2 · `make gate`, once, on the final tree

Lint, types, tests, secrets. Run it by name and say it passed; "checks pass" is not evidence. HEAD moved
after it (the base merged in, a fix) → run it again. The pre-push hook runs it too.

## 3 · The tests prove the change

- A bug fix: the test went red before the fix — check the history (a `test:` commit before the `fix:`, or
  the test fails on the base); do not take it on trust. No test could reproduce it → the PR body says so and
  describes the manual check (AGENTS.md §4, rule 1).
- Each acceptance criterion the change touched names its test (`file::test`) under "How tested".
- A check that did not run is a line in the body with the reason. A skip is not a pass.

## 4 · Review — only when it is owed

None by default. The Code-Reviewer or `/repo-review` when the owner asked, or the change touches a path the
brief lists as HIGH. BLOCKING → fix it on the branch; MINOR → the PR body, never a new issue.

## 5 · The PR body is the record

- **What** changed, **why**, **how it was tested** (the commands and the named tests). A live document:
  rewrite it in place as the work moves, no "update:" notes.
- `Closes #<n>` for each issue it resolves. GitHub links on `close`/`fix`/`resolve` + `#n` wherever it
  stands — *"do not close #12"* closes #12, and so does a commit message `fix: #12`; write *"leave #12 open"*.
  With `QA verification: on` in the brief, a PR never closes a `bug` (`.agents/rules/issues-qa.md`):
  check `gh pr view <pr> --json closingIssuesReferences` is free of bugs.
- MINOR findings, if a reviewer ran — one list.
- **For the owner:** every step the change leaves to a human (a CI or deploy file change as a proposed diff,
  a secret, a re-pin), each with its one command, and last the merge:
  `gh pr checks <n> --watch --fail-fast && gh pr ready <n> && gh pr merge <n> --merge`
  (no Actions: drop `gh pr checks`).
- **Sending the body:** write it with the Write tool to a file outside the working tree (an absolute path in the
  temp directory), then `gh pr create --draft --body-file <file>` or `gh pr edit <n> --body-file <file>`. Never a
  heredoc, `--body "…"` or `echo`: the guard refuses every Bash command whose text holds `gh pr ready` or
  `gh pr merge`.
- Draft, always. No lifecycle label at this point.

## 6 · The integration lane (`integration/<name>`)

When the owner is not waiting for each merge. Merge each open draft into one `integration/<name>` branch
(`git merge --no-ff`, never rebase), resolve conflicts there, once — a stacked branch is never edited to fit
the stack. Run `make gate` on the integration branch, not only on each stacked one. Its draft PR targets
the default branch and its body lists:
- the stacked PRs in merge order, what the merges resolved, and what only the combination broke;
- the union of their `Closes` lines;
- **"merge commit, never squash"** — a squash leaves every stacked PR open and `/post-merge` has nothing to
  close.

One merge line for the owner, on the integration PR.
