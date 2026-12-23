# CI traps — for the CI issue agent

Read this when the brief turns the CI issue agent on, or when an agent's draft shows no CI run. Two repository
settings make the CI issue agent (`.github/workflows/issue-agent.yml`) fail quietly. Neither is a defect in the
change, and neither is the agent's to fix: each is the owner's step, one row in `docs/owner-actions.md` (add it if
it is missing).

1. **Actions may not open a pull request.** Until the owner allows it (Settings → Actions → General → "Allow
   GitHub Actions to create and approve pull requests"), the fix lane's `gh pr create` fails with "GitHub Actions
   is not permitted to create or approve pull requests". The branch is pushed; the draft is not. Say so in the
   issue; do not retry or open the draft another way. The owner's command:
   `gh api -X PUT repos/{owner}/{repo}/actions/permissions/workflow -F can_approve_pull_request_reviews=true`
2. **The agent's draft starts no CI.** A push or pull request made with the workflow's `GITHUB_TOKEN` starts no
   other workflow, so `ci.yml` never runs on it and its required checks wait — not red, nothing to diagnose. CI
   starts at the next push made with a person's credentials. The lasting fix is the owner's: a GitHub App or a
   fine-grained token for the agent's push, stored as a secret, and a workflow change.
