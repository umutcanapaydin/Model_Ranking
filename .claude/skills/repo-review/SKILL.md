---
name: repo-review
description: Use when the owner asks to review or sanity-check a change here, or when a change touches a path the project brief lists as HIGH. Grades the diff against this repository's own practices, not best practice in general.
---

1. **Load `.agents/rules/practices.md` first**, and any seed in `.agents/rules/playbook-seeds.md` a point you
   make relies on. A review grounded in this repo's rules and one grounded in general best practice are
   different reviews; this is the first.
2. `git diff <base>...HEAD` — the PR's real base, not an assumed default branch.
3. Review that diff with the rules as context. Flag specifically:
   - **correctness**: a defect a user would hit, a broken error path, a security leak;
   - **missing tests for new behaviour** — tests that exercise it, not just import it;
   - **duplicated knowledge not updated in sync** — one fact in two places with nothing tying them together
     (the most frequent defect class across projects);
   - README and documentation that the change made wrong;
   - violations of `practices.md`.

Under ~30 bullets. **Correctness > clarity > nits.** A review that spends its budget on style has spent the
reader's attention on the cheapest thing in the diff.

## Where the findings go

Each finding is **BLOCKING** (a defect a user would hit, or an exploitable leak) or **MINOR**. BLOCKING is fixed
on the branch before hand-off. MINOR findings go into the PR body as a list — not into new issues. A real
defect outside this diff that a user would hit → `/file-issue`; anything else → one line in `docs/later.md`.
