# Issues with QA verification on

Read this only when the brief says `QA verification: on`. Off (the default), a bug closes when its fix merges and
none of this applies. `/pre-merge` and `/post-merge` check the flag themselves.

## A bug is not closed by merging its fix

Merging proves the code changed, not that the bug is gone — and where the suite runs against a fake, a green run
proves only that the code does what the fake was told to expect. With QA on, a person verifies on a deployed build.

| Label | Meaning | Who sets it |
|---|---|---|
| `dev:done` | the fix is merged; not verified | `/post-merge`, at merge |
| `qa:ready` | waiting for a person to verify on a deployed build | the agent, once a human says it is deployed |
| `qa:passed` | verified; the issue may be closed | the verifier |
| `qa:failed` | still broken; back to `/triage-issue` | the verifier |
| `qa:blocked` | could not be tested — environment or seed data, not code | the verifier |

- **No label when the PR opens.** At draft time neither `dev:done` nor `qa:ready` is true.
- **Never infer a deploy from a merge.** Wait to be told it is deployed.
- **Swap, never accumulate:** `gh issue edit <n> --remove-label "dev:done" --add-label "qa:ready"`. Two lifecycle
  labels on one issue read as two states at once.
- The last three labels are the verifier's, never the agent's.
- Enhancements and documentation are not in this flow: their merge closes the issue.

## A bug's PR carries no closing keyword

No `Closes`/`Fixes`/`Resolves #<n>` for a bug in the PR body or any commit message. Write `Ref #<n>` and say the
issue stays open on purpose.

GitHub links on any `close`/`fix`/`resolve` followed by an issue reference, whatever the sentence says —
*"please do not close #12"* creates the link it warns against. Write *"please leave #12 open"*. Then check:

```bash
gh pr view <pr> --json closingIssuesReferences   # must name no bug
```

`closingIssuesReferences` is the authority: a body can read clean while a link survives from an earlier revision.
Any PR naming a bug's number can close it — a docs PR, a refactor — so `/pre-merge` runs this check on every PR.
