---
name: start-session
description: Use at the start of a session — new, resumed, or after a compaction — and when asked where things stand or what to pick up.
---

State lives in files, not in the session: read it, do not reconstruct it.

1. **`make standup`** — print its output **raw**, never paraphrased. Add one sentence: which item most needs
   attention, and why. A line naming an open run file means a run is in progress: resume it (`/plan-run`)
   unless the owner, here, says otherwise.
2. **Confirm the tree and the branch** — `git status` and `git log --oneline -5`. Stale clones of the same
   remote diverge; read an archive as an archive, never commit in it.
3. **Pick the work** — the owner's request, else the top triaged issue. An unclear or large one goes to
   `/triage-issue` first. About to change code and unsure the tree is green: `make check` once, so "I broke
   this" and "it was already red" stay apart.

Rules come from `AGENTS.md`; open `.agents/rules/practices.md` or a stack's notes only when the task needs
them. For anything the code does not explain, read `docs/decisions.md`.
