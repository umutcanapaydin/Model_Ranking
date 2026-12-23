---
name: cycle-close
description: Use only when the owner asks for a retrospective, at the end of a project or a release. Never during the work. Optional and light — a short look back and, if anything was learned, one dated docs/EXPERIENCE.md entry.
---

Optional, once, and short. A retrospective written during the work tires the people doing it; at the end it
costs a few minutes. The answers go to the owner in the reply; the only file it may write is
`docs/EXPERIENCE.md`.

## 1 · What went right, and where we got stuck

A few lines each, each with a referent (a PR, an issue, a commit). What would we do the same way; what cost us
time — and was that time spent on product code, or on process around it?

## 2 · What caught real defects

List the defects that would have reached a user, and what caught each one: a failing test, the release review,
the owner's device check, a practice in `.agents/rules/practices.md`, a seed in `playbook-seeds.md`. This is
the evidence AGENTS.md §7 counts: a practice enters the rules only after enough recorded catches across
projects, so record the catch, not the opinion.

Append one dated entry to `docs/EXPERIENCE.md`, in the format the file shows, for each lesson another project
could reuse — no credentials, customer names, live endpoints or internal URLs; abstract every example.

## 3 · The diet

Count what this project added itself — scripts, hooks, CI steps, local rules — and ask of each: **has it
caught anything?** One that never did is a candidate to delete; say so to the owner and name what, if
anything, would catch its failure instead. Prefer deleting to keeping "just in case". A skill or profile
DevFlow ships is not deleted here: report it upstream instead.
