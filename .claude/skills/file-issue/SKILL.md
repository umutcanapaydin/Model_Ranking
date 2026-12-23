---
name: file-issue
description: Use only when the owner asks to file an issue, or when you find a defect a user would hit outside the task at hand. Anything else you notice is one line in docs/later.md, not an issue.
---

Everything else found along the way — a nit, a refactor idea, drifted docs, a flaky test, a review's MINOR
finding — is one line in `docs/later.md` (or the PR body, for a review finding). No issue.

1. **Search for a duplicate first**, open and closed:
   `gh issue list --state all --search '<key words> in:title,body' --json number,title,state`.
   One exists → comment on it; never open a second.
2. **The body:**
   - a `bug`: **symptom** (what the user sees), **steps** to reproduce, **expected** vs observed, environment,
     and where it was found (a commit sha or a file and line);
   - an `enhancement` the owner asked for: what would change and why.
3. **Labels:** only ones that already exist (`make labels` creates the set). A `bug` gets exactly one
   `severity:*`, by measured impact.
   `gh issue create --title '…' --body '…' --label bug --label severity:<level>`
4. **Do not start fixing it here** — you are in the middle of something else. Name the issue in your final reply.
