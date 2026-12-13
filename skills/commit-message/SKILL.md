---
name: commit-message
description: Write a Conventional Commits message from the staged changes. Use when the user asks to commit, write a commit message, or describe their changes.
---

# Commit message

1. Run `git diff --cached`. If nothing is staged, tell the user and show `git status --short`.
2. Pick the type: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `perf`, `ci`, `build`.
3. Pick a scope from the main folder or module touched (optional).
4. Write:
   - Subject: `type(scope): summary`, imperative mood, at most 72 characters, no final period.
   - Body (only if the change is not obvious): what changed and **why**, wrapped at 72 columns.
   - Footer: `BREAKING CHANGE: ...` or `Closes #123` when relevant.
5. Show the message and ask before running `git commit`. Never commit files that look like secrets (`.env`, `*.pem`, `credentials*`).

## Examples
- `feat(auth): add password reset by email`
- `fix(api): return 404 instead of 500 for unknown user`
- `refactor(db): extract query builder from repository`
