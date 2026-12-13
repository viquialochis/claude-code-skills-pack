---
description: Generate my daily stand-up from git activity in the last 24 hours
allowed-tools: Bash(git log:*), Bash(git status:*), Bash(git diff:*)
argument-hint: "[hours, default 24]"
---

Look at my recent work in this repository:

- Commits: !`git log --since="${ARGUMENTS:-24} hours ago" --author="$(git config user.name)" --pretty=format:"%h %s" --no-merges`
- Uncommitted changes: !`git status --short`

Write a stand-up update with three short sections: **Yesterday** (from the commits, grouped by feature),
**Today** (inferred from the uncommitted changes), and **Blockers** (say "None" if nothing suggests one).
Maximum 8 bullets. Plain language a non-technical manager understands.
