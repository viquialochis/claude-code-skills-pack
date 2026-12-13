---
name: test-writer
description: Write focused unit tests for a function, module or bug fix using the project's existing test framework and style. Use when the user asks for tests, better coverage, or a regression test for a bug.
---

# Test writer

1. Detect the framework from the project (pytest, unittest, vitest, jest, go test...) and read 1-2 existing test files to copy their style, fixtures and naming.
2. List the behaviors to cover before writing code: happy path, edge cases (empty, zero, huge, unicode), invalid input and error paths, and the exact bug scenario for a regression test.
3. One behavior per test. Name tests after the behavior: `test_rejects_expired_token`.
4. Arrange / Act / Assert. No network, clock or randomness: inject or mock them.
5. Run the tests. A new regression test must **fail before the fix and pass after it**; say so explicitly.
6. Report what is covered and what is intentionally left out.
