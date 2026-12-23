---
name: log-decision
description: Use when a decision is expensive to reverse — a data model, a library or provider, a public contract, a security boundary, an architectural split — or the owner asks to record one. Appends an ADR to docs/decisions.md; a reversal supersedes, never edits.
---

A choice that is cheap to change later needs no ADR: the PR body says why.

1. `make next-adr` prints the next ID; do not work it out by reading `docs/decisions.md`. Project ADRs start
   at D-100; while D-100 is still the `<First project decision>` placeholder, the first decision fills it.
   Read only the ADRs this one touches.
2. Missing content → ask the owner for the topic, the decision and why.
3. Append at the end of `docs/decisions.md`:
   ```
   ## D-NNN — <Topic>

   **Decision:** <what we chose>
   **Rationale:** <why this option won>
   **Mitigation if violated:** <what would go wrong>
   **Revisit when:** <the trigger to reopen it>
   ```
4. **Supersede, never edit.** IDs are never reused. A reversal is a new ADR; the old one keeps its body and
   gets one new line, `Status: superseded by D-NNN`.
5. Commit it with the change it belongs to. It is accepted when the owner merges that PR.
