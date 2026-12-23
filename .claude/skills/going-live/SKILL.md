---
name: going-live
description: Use when cutting a release or deploying to users, for a hotfix after a release, and to answer "is it out yet". Runs the release's one fresh-eyes review, writes the owner's device checklist, deploys.
---

A release rides on one branch, `release/<version>`, with its draft PR. Three steps, in this order.

## 1 · The one fresh-eyes review (AGENTS.md §4, rule 2)

The range is the whole diff since the last release: `git describe --tags --abbrev=0` gives the tag (the
first release: since the first commit). Two subagents that did not write the code:

1. **The Tester** (`.claude/agents/Tester.md`, subagent type `tester`) first — it may add tests, and those
   are part of what ships. Verdict: `docs/reviews/release-<version>-tester.md`.
2. **Then the Security-Reviewer** (`.claude/agents/Security-Reviewer.md`, subagent type
   `security-reviewer`), at the Tester's head. Hand it the brief's HIGH path list and the output of
   `make secrets` and `make deps`, not the whole log. Verdict: `docs/reviews/release-<version>-security.md`.

Each verdict names its `**Reviewed head:** <sha>`. **BLOCKING only for a defect a user would hit or a leak an
attacker could use** — fix it on the release branch (`/fix-issue`'s red test first), and the same reviewer
reads the fix. A missing record, signature or format is never BLOCKING. MINOR findings go in the release
PR body as one list, not into issues.

What the reviewers should look at, because each one reached a user before:
- **Built is not wired.** Every guard, limit or check added this release is reachable from the live
  request path — proven by an end-to-end call, not by the component's unit test.
- **Every external dependency is called once for real** (model, queue, store, callback) and its result
  read — not its config screen.
- **Readiness can say no.** A health check that returns 200 with the database gone is decoration.

## 2 · The owner's device checklist (AGENTS.md §4, rule 3)

Copy `docs/release.template.md` to `docs/releases/<version>.md`. Its checklist is **at most ten lines**:
what changed, as a user sees it — each line something to try on the device or browser and what should
happen. Behaviour, not commits. Commit it and both verdicts on the release branch.

**The release is out only when the owner has walked the checklist.** A line that fails is a bug: one issue,
`/fix-issue`, then the hotfix path below. An automated test that mints its own token is not the human path.

## 3 · Deploy

Before the deploy, read each file the brief lists under `Runtime config files:` — gitignored files no
check sees: it exists, names the target's hosts (not localhost or a placeholder), and carries only a key the
client may ship. Say what you read (hosts and the kind of key, never the key).

Run the brief's `Deploy command:` once the owner has merged the release PR or said go. Where the owner
deploys by hand (a store upload, a dashboard), the PR body's **For the owner** section has the command.
There is no deploy gate. Then, on the deployed build:
- **Which build is live?** One request should answer it: `curl <target>/health | jq .build` equals the tag
  or SHA you meant to ship. Restart is not rebuild.
- **Config reaches the process:** read each critical value back from inside the running process.

The release PR body (written with the Write tool, sent with `--body-file`, `/pre-merge` §5) ends with the
owner's lines: the merge, then
`git tag -a <version> <sha> -m "<version>" && git push origin <version> && gh release create <version> --notes-file docs/releases/<version>.md`.

## A hotfix

One fix after a release: `/fix-issue`, then the Security-Reviewer and the Tester on **that fix's diff
only**, deploy, and one line for the fix in the release's checklist for the owner to walk. Several fixes
together are a new release.

## If the deploy fails

Run the brief's `Rollback command:`, confirm with `/health` that the previous build is the one running,
open one `bug` issue for the failure, and write what happened under the release file's "Rollback".

## Before you say it is live

Say which of the checks above you did and which you skipped, and whether the owner has walked the
checklist. "Deployed" and "out" are different sentences until they have.
