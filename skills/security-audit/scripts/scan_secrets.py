#!/usr/bin/env python3
"""Dependency-free secret scanner. Usage: scan_secrets.py [path]  (exit 1 if findings)."""
import math
import re
import sys
from pathlib import Path

PATTERNS = {
    "AWS access key": r"AKIA[0-9A-Z]{16}",
    "GitHub token": r"gh[pousr]_[A-Za-z0-9]{36,}",
    "Anthropic API key": r"sk-ant-[A-Za-z0-9_\-]{20,}",
    "OpenAI-style key": r"sk-(?:proj-)?[A-Za-z0-9]{32,}",
    "Slack token": r"xox[baprs]-[A-Za-z0-9-]{10,}",
    "Private key": r"-----BEGIN (?:RSA |EC |OPENSSH |)PRIVATE KEY-----",
    "Password assignment": r"(?i)(?:password|passwd|secret)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]",
}
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "dist", "build", "__pycache__"}
SKIP_EXT = {".png", ".jpg", ".gif", ".pdf", ".zip", ".lock", ".ico", ".woff", ".woff2"}


def entropy(s: str) -> float:
    return -sum(s.count(c) / len(s) * math.log2(s.count(c) / len(s)) for c in set(s)) if s else 0.0


def mask(s: str) -> str:
    return s[:4] + "…" + s[-2:] if len(s) > 8 else "****"


def scan(root: Path):
    for path in root.rglob("*"):
        if path.is_dir() or path.suffix in SKIP_EXT or SKIP_DIRS & set(path.parts):
            continue
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (UnicodeDecodeError, OSError):
            continue
        for n, line in enumerate(lines, 1):
            if "scan-secrets: ignore" in line:
                continue
            for kind, rx in PATTERNS.items():
                for m in re.finditer(rx, line):
                    yield path, n, kind, mask(m.group(0))
            for token in re.findall(r"['\"]([A-Za-z0-9+/=_\-]{32,})['\"]", line):
                if entropy(token) > 4.5:
                    yield path, n, "High-entropy string", mask(token)


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
    findings = list(scan(root))
    for path, n, kind, value in findings:
        print(f"{path}:{n}: {kind}: {value}")
    print(f"\n{len(findings)} potential secret(s) found." if findings else "No secrets found. ✅")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
