---
name: security-audit
description: Audit a repository for leaked secrets, risky code patterns and vulnerable dependencies, then produce a prioritized remediation report. Use when the user asks for a security review, secret scan, or "is this safe to publish".
---

# Security audit

## 1. Secrets scan (deterministic)
Run the bundled scanner, which needs no dependencies:
```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/scan_secrets.py .
```
It reports file, line and the type of secret, with the value masked. Also check `git log -p` for secrets
that were committed and later deleted: those are still in the history and must be rotated.

## 2. Risky patterns
Search for and review in context:
- Shell or SQL built with string concatenation (`os.system`, `subprocess(..., shell=True)`, f-strings in SQL).
- `eval`, `exec`, `pickle.loads`, `yaml.load` without `SafeLoader`.
- Disabled TLS verification (`verify=False`, `rejectUnauthorized: false`).
- Wildcard CORS, debug mode in production, hardcoded admin users.

## 3. Dependencies
`npm audit --omit=dev`, `pip-audit`, or `govulncheck ./...` when available. Report only high and critical findings.

## Report
Group findings as 🔴 Critical, 🟠 High, 🟡 Medium. For each: location, risk in one sentence, exact fix.
Never print a full secret value. Recommend rotating any secret that was ever committed.
