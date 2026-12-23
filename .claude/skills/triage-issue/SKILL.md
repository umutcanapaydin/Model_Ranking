---
name: triage-issue
description: Use only when an issue is unclear or large — the symptom, the scope or the right lane is not obvious — or when a fix came back still broken. Ends with one verdict line and acceptance criteria; writes no code.
---

A clear bug goes straight to `/fix-issue` and a clear feature to `/work-enhancement`; this skill is for the rest.

1. **Reproduce it** (a bug), through the stack or in the test image (`.agents/rules/environment.md` says how on
   this machine). An `enhancement` has nothing to reproduce: **pin the scope** instead — what changes, what
   stays as it is.
2. **Find the actual root cause**, not the reporter's guess. "Wrong component" is a valid answer: say which one.
3. **Post one comment** on the issue:
   - what is actually wrong, where, and what the reporter saw instead;
   - **acceptance criteria** — two to five checkable lines; done means these pass, nothing more;
   - the last line, exactly one of:
     `Triage verdict: fix-issue` · `Triage verdict: work-enhancement` · `Triage verdict: won't do`
     (`won't do` names the reason in a sentence, and the issue is closed only when the owner agrees).
   Labels: only ones that already exist; a `bug` gets one `severity:*` by measured impact.
4. **Needs the owner's judgment first** (a sensitive area, a design choice, an unpinned scope) → say so in the
   comment and list the open questions; the verdict still names the lane, and the work waits for the answer.

## Special cases

- **Three failed attempts on the issue:** read them before diagnosing — they are what did not work, and why.
  The next attempt is with the owner in the loop, not another solo try.
- **A fix came back still broken** (`qa:failed`, or the owner's device check): read the previous fix's diff.
  *"Why did the earlier fix miss this?"* is part of the diagnosis.
- **The verifier could not test at all** (`qa:blocked`: environment or seed data): the thing to fix is the
  blocker, not the original bug.

No edits, no PR, no closing. Triage only.
