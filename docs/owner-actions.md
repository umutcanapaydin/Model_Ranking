# Owner actions — what waits for a human

<!-- The one queue of steps only the owner can take: a CI or deploy change the agent proposed, a secret, a tag
     and a release, a deploy, a ruling. An agent appends a row when its work leaves such a step and says so in the
     PR body; `/start-session` reads the open rows first. The owner -- or the agent, once the owner says it is
     done -- sets Status to `done`. One command per row, ready to paste. A merge's command lives in its PR body; a
     row about one (a stack's order) points there:
     | <date> | Merge #12 before #13 | #13 builds on it | the merge line in #12's body | open | -->

| Date | What | Why | The command | Status |
|---|---|---|---|---|
| at install | Turn on Dependabot alerts | GitHub warns of a new advisory in a declared dependency between pushes; `make deps` asks only at a push | `gh api -X PUT repos/{owner}/{repo}/vulnerability-alerts` | open |
| at install | Delete merged branches on GitHub | `/post-merge` deletes local branches only | `gh repo edit --delete-branch-on-merge` | open |
