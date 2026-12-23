#!/usr/bin/env bash
# Where things stand, in one screen, with no model call (seed C.7). /start-session prints it raw.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1

echo "===== STANDUP $(date '+%Y-%m-%d %H:%M') ====="

echo "----- Needs the owner (docs/owner-actions.md, not done) -----"
needs=""
[ -f docs/owner-actions.md ] && needs=$(awk -F'|' '/^\|/ { if (++n <= 2) next; s = $(NF-1); gsub(/^[ \t]+|[ \t]+$/, "", s); if (tolower(s) != "done") print }' docs/owner-actions.md)
for f in docs/plans/run-*.md; do
  [ -f "$f" ] && grep -qE '^Ended:[[:space:]]*open[[:space:]]*$' "$f" && needs="${needs:+$needs
}a run is open: $f (/plan-run resumes it)"
done
printf '%s\n' "${needs:-(nothing)}"

if command -v gh >/dev/null 2>&1 && gh auth status >/dev/null 2>&1; then
  echo "----- Open pull requests -----"
  gh pr list --limit 15 2>/dev/null | head -15 || true
  echo "----- Open issues (newest 15) -----"
  gh issue list --limit 15 2>/dev/null | head -15 || true
else
  echo "----- GitHub -----"
  echo "(gh not installed or not signed in: no PRs or issues listed)"
fi

echo "----- Later (docs/later.md) -----"
if [ -f docs/later.md ]; then
  echo "$(grep -cE '^- ' docs/later.md || true) item(s); newest:"
  grep -E '^- ' docs/later.md | tail -3 || true
else
  echo "(none)"
fi

# An ADR is accepted once the commit that added it is on the default branch.
if [ -f docs/decisions.md ]; then
  for ref in origin/HEAD origin/main origin/master main master; do
    git rev-parse -q --verify "$ref:./docs/decisions.md" >/dev/null 2>&1 && { base=$ref; break; }
  done
  if [ -n "${base:-}" ]; then
    waiting=$(MERGED=$(git show "$base:./docs/decisions.md" 2>/dev/null | grep -oE '^## [DP]-[0-9]+' | sed 's/^## //' | tr '\n' ' ') \
      awk 'BEGIN { n = split(ENVIRON["MERGED"], a, " "); for (i = 1; i <= n; i++) m[a[i]] = 1 }
           /^## [DP]-[0-9]+/ { match($0, /[DP]-[0-9]+/); if (!(substr($0, RSTART, RLENGTH) in m)) print }' docs/decisions.md | head -10)
    [ -n "$waiting" ] && { echo "----- ADRs waiting for a merge -----"; printf '%s\n' "$waiting"; }
  fi
fi

echo "----- Git -----"
if git rev-parse --git-dir >/dev/null 2>&1; then
  echo "Branch: $(git branch --show-current 2>/dev/null || echo '<detached>')"
  git status -s 2>/dev/null | head -10
  git log --oneline -5 2>/dev/null
else
  echo "(not a git repository)"
fi
echo "===== END ====="
