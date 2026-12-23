---
name: plan-run
description: Use only when the owner says they are away and wants a batch of issues done unattended — "ask me everything now, then work through the queue"; also to resume or end such a run.
---

**Only the owner opens a run.** The purpose: the owner answers every decision up front, leaves, and comes
back to one integration PR to merge. A run never deploys, merges or readies a PR, or pushes the default
branch. The session must not prompt: the owner starts it in auto mode (or with
`--dangerously-skip-permissions` inside a sandbox, `INSTALL.md`) from the repository root.

**One file carries the state:** `docs/plans/run-<name>.md`, from `docs/run.template.md`. A new session, a
compaction and the owner all resume from it, never from memory. Update it as each item moves.

## 1 · The queue, and every question in ONE message

1. `/start-session`. A run file with `Ended: open` already exists → resume (§2, step 4).
2. The queue is triaged issues — the ones the owner named, else the open ones in priority order.
   `/triage-issue` any without a verdict. For each enhancement, sketch its plan (`/work-enhancement`) far
   enough to see its open decisions.
3. Ask, in **one** message, numbered, every decision the queue holds — a choice between two designs, a
   library, an unclear acceptance criterion, an approval a skill would ask for mid-way — each with what it
   decides, the options, and the default you would take. Ask nothing the repository already answers. An
   unanswered question takes its default, written down. **The answers are the signal to start.**
4. Copy the template to the run file: the queue in order, the decisions with their answers. An answer that
   is expensive to reverse is also an ADR (`/log-decision`).

## 2 · Work the queue without waiting for merges

1. `git checkout -b integration/run-<name>` from the default branch; commit the run file; push; open its
   **draft** PR against the default branch, body: the queue and **"merge commit, never squash"**.
2. Per item, in order: branch `fix/issue-<n>-<slug>` or `enhancement/<slug>` **from the integration
   branch's head**; `/fix-issue` or `/work-enhancement` (each opens its own draft PR); then
   `git checkout integration/run-<name> && git merge --no-ff <branch>`, `make gate`, push; the row
   `stacked` with its PR.
3. **Stop an item only for:** the floor (AGENTS.md §4), a decision the owner reserved that §1 did not
   cover, something that cannot run here (a tool, the network), or three failed attempts at one failure.
   Then commit what stands, push, its draft PR says what blocks it, one row in Stops, the item `stopped` —
   and **go on with the next independent item.** A small, reversible question takes the most conservative
   answer, written in the item's PR body; that is not a stop. A stop is never worked around.
4. **Resume** (a new session, a compaction): the `running` row names the branch; check it out — it exists
   with the commits so far.

## 3 · End

Every item stacked or stopped → `Ended: <date> — <why>`, commit, push. Rewrite the integration PR body
(`/pre-merge` §5–6, `--body-file`): the stacked PRs in merge order, the stopped ones named apart, the one merge line. The
run file's **For the owner**: merge the integration PR (merge commit), then each stop's question.

The owner says "stop the run" → commit and push the running item, mark it `stopped` (an `owner` row in
Stops), `Ended: <date> — owner stopped`. After the merge, `/post-merge` closes the stacked drafts.
