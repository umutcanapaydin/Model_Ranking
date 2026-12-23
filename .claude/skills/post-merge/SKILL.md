---
name: post-merge
description: Use right after the owner has merged a PR — clean up, close what it closed, pick the next item. Never merges anything itself.
---

## 1 · Confirm the merge before deleting anything

```bash
gh pr view <pr> --json state,mergedAt
```

Not MERGED → stop and delete nothing. This is what keeps unmerged work from being lost to an early cleanup.

## 2 · Clean up

```bash
git checkout <default-branch> && git pull
make prune-merged PR=<pr>
```

It deletes local branches only — the PR's own, and every merged one whose upstream is gone — and says why
it keeps any other. The remote branch is GitHub's to delete (delete-branch-on-merge).

**An integration PR:** with a merge commit GitHub marks each stacked PR MERGED by itself. One still OPEN
means the integration PR was squashed or that branch was left out: close it with one comment naming the
integration PR and the commit that carries its change. A PR the run file lists as `stopped` stays open.

## 3 · Close what the PR closed

- **QA verification off (the default):** every issue the PR resolved is closed by the merge, bugs included.
  One still open → close it with one comment naming the merged PR and the test that went red, then green.
- **QA verification on** (`.agents/rules/issues-qa.md`): a `bug` stays open with `dev:done` and one comment
  linking the PR — never `qa:ready`: merged is not deployed, wait to be told. A bug the merge closed anyway
  is reopened with `dev:done`, and say which PR carried the keyword. Later: "it is deployed" → `qa:ready`;
  `qa:passed` → close; `qa:failed` or `qa:blocked` → `/triage-issue`. Swap labels, never stack them:
  `gh issue edit <n> --remove-label "<old>" --add-label "<new>"`.

## 4 · Say what was left, then the next item

Anything uncovered or knowingly skipped: one line in `docs/later.md`, or a comment on the issue if it is
still open — now, while the context is fresh. Then `make standup` and pick the next triaged issue or the
owner's next request.
