---
name: work-enhancement
description: Use for a feature, a refactor or a migration — an issue or an owner request that changes behaviour or structure rather than fixing a bug. A short plan in the PR body, the change in slices, one draft PR.
---

1. Branch `enhancement/<slug>` (or `enhancement/issue-<n>-<slug>`) from the default branch.
2. **A short plan, in the draft PR body** — not a separate file; every body is written with the Write tool and
   sent with `--body-file` (`/pre-merge` §5):
   - goal, in scope, out of scope;
   - acceptance criteria (from the issue or the owner); done means these pass;
   - the slices, in order, each small enough to review on its own, each with its own check;
   - open decisions. Ask the owner about them **before** coding; one batched question, not one per slice.
     A decision that is expensive to reverse becomes an ADR (`/log-decision`).
   Push the first commit and open the draft PR with this plan; tick each slice as it lands.
3. **A new module starts from its acceptance tests**: write them first, red, against the interface the plan
   names; then build until they pass. A change in behaviour → a test that goes red first. A pure refactor or
   removal → no new test; the existing suite staying green is the check — say so in the PR body.
4. **Independent slices can run in parallel** — one subagent per slice, each in its own worktree:
   - independent means no slice edits a file another one edits, and none needs another's output;
   - every shared contract (a function signature, a schema, an endpoint, a config key) is written in the plan
     and **grep-verified** in the code (`grep -n`) before the subagents start, so each builds against what is
     really there, not what the plan remembers;
   - merge the slices back one at a time and run the tests after each.
   Slices that depend on each other run in order.
5. Per slice: one conventional commit, `make check-fast` as you go. A slice still red after three attempts →
   stop, revert it, and tell the owner. Something outside the plan you notice → fixed if small and in a
   touched file, else one line in `docs/later.md`.
6. Before the push: `make gate` once on the committed tree. Never push red.
7. **Review only when needed:** the change touches a path the project brief lists as HIGH (auth, payment,
   migrations, deploy) or the owner asks → the Code-Reviewer or `/repo-review` on the branch diff. BLOCKING →
   fix here; MINOR → a list in the PR body.
8. Finish the PR body as the record — what changed, why, how it was tested, what is not covered — with
   `Closes #<n>` on its own line when there is an issue. No AI attribution. Then `/pre-merge`; after the
   owner merges, `/post-merge`.
