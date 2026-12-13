---
description: Review the current branch against main using the code-review skill and the reviewer subagent
argument-hint: "[base branch, default main]"
---

Review all changes on this branch compared with `${ARGUMENTS:-main}`:
1. Run `git diff ${ARGUMENTS:-main}...HEAD --stat` to scope the review.
2. Delegate the deep review to the `reviewer` subagent so the main conversation stays small.
3. Present its findings using the format from the `code-review` skill.
