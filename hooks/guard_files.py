#!/usr/bin/env python3
"""PreToolUse hook: stop Claude from writing to secret or lock files."""
import json
import sys
from pathlib import PurePath

PROTECTED_NAMES = {".env", "id_rsa", "id_ed25519", "credentials.json", "package-lock.json", "poetry.lock"}
PROTECTED_SUFFIXES = {".pem", ".key", ".p12"}


def is_protected(path: str) -> bool:
    p = PurePath(path)
    return p.name in PROTECTED_NAMES or p.name.startswith(".env.") or p.suffix in PROTECTED_SUFFIXES or ".git" in p.parts


def main() -> int:
    path = json.load(sys.stdin).get("tool_input", {}).get("file_path", "")
    if path and is_protected(path):
        print(f"Blocked: {path} is a protected file (secrets, keys, lockfiles or .git).", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
