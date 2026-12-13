---
name: code-review
description: Review a diff or set of files for bugs, security issues and readability, and report findings ranked by severity. Use when the user asks for a code review, a PR review, or "check my changes".
---

# Code review

## Steps
1. Find what changed: `git diff --stat` then `git diff` (or the files the user named). If nothing is staged or changed, ask what to review.
2. Read enough surrounding code to understand each change. Never judge a line without its context.
3. Check, in this order:
   - **Correctness**: logic errors, off-by-one, null/undefined handling, wrong conditions, race conditions.
   - **Security**: injection (SQL, shell, path), secrets in code, missing auth checks, unsafe deserialization.
   - **Error handling**: swallowed exceptions, missing timeouts, unclear error messages.
   - **Tests**: is the new behavior covered? Suggest the missing test case.
   - **Readability**: naming, dead code, functions doing too much.
4. Verify each finding before reporting it: describe the concrete input that triggers it. Drop what you cannot justify.

## Output format
```
## Review: <scope>
**Verdict:** ✅ ready / ⚠️ needs changes / ❌ blocking issues

| # | Severity | File:line | Problem | Fix |
|---|----------|-----------|---------|-----|
| 1 | 🔴 high  | ...       | ...     | ... |
```
Severity: 🔴 high (bug or vulnerability), 🟡 medium (likely problem), 🔵 low (style / nit).
End with one line on what is good about the change.
