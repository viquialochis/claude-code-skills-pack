#!/usr/bin/env python3
"""PreToolUse hook: block destructive shell commands before Claude runs them.

Claude Code sends the tool call as JSON on stdin. Exit code 2 blocks the call and
the message on stderr is shown to Claude so it can choose a safer approach.
"""
import json
import re
import sys

BLOCKED = [
    (r"\brm\s+-[a-z]*r[a-z]*f?[a-z]*\s+(/|~|\$HOME|\*)(\s|$)", "recursive delete of a root, home or wildcard path"),
    (r"\bgit\s+push\b.*(--force|-f)\b(?!-with-lease)", "force push (use --force-with-lease)"),
    (r"\bgit\s+reset\s+--hard\b", "git reset --hard discards work"),
    (r"\b(curl|wget)\b[^|]*\|\s*(sudo\s+)?(ba|z)?sh\b", "piping a download into a shell"),
    (r"\bchmod\s+(-R\s+)?777\b", "world-writable permissions"),
    (r"\b(mkfs|dd\s+if=)", "disk-level write"),
    (r"\bDROP\s+(TABLE|DATABASE)\b", "dropping a database object"),
]


def check(command: str):
    for pattern, reason in BLOCKED:
        if re.search(pattern, command, re.I):
            return reason
    return None


def main() -> int:
    payload = json.load(sys.stdin)
    command = payload.get("tool_input", {}).get("command", "")
    reason = check(command)
    if reason:
        print(f"Blocked by dev-productivity-pack: {reason}. Ask the user to run it themselves if it is really needed.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
