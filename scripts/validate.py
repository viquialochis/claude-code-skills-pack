#!/usr/bin/env python3
"""Validate the plugin: manifest, skills, subagents, commands and hooks. Exit 1 on any error."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
        return {}
    data = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            data[k.strip()] = v.strip().strip('"')
    if len(text[m.end():].strip()) < 50:
        errors.append(f"{path.relative_to(ROOT)}: body is too short to be useful")
    return data


def main() -> int:
    manifest = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    for key in ("name", "version", "description"):
        if not manifest.get(key):
            errors.append(f"plugin.json: missing '{key}'")
    if not re.fullmatch(r"[a-z0-9-]+", manifest.get("name", "")):
        errors.append("plugin.json: name must be kebab-case")

    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    for skill in skills:
        fm = frontmatter(skill)
        if fm.get("name") != skill.parent.name:
            errors.append(f"{skill.relative_to(ROOT)}: name must match folder '{skill.parent.name}'")
        desc = fm.get("description", "")
        if not 40 <= len(desc) <= 1024:
            errors.append(f"{skill.relative_to(ROOT)}: description must be 40-1024 chars")
        if "use when" not in desc.lower():
            errors.append(f"{skill.relative_to(ROOT)}: description should say 'Use when...' so Claude knows when to load it")

    for agent in sorted((ROOT / "agents").glob("*.md")):
        fm = frontmatter(agent)
        for key in ("name", "description"):
            if not fm.get(key):
                errors.append(f"{agent.relative_to(ROOT)}: missing '{key}'")

    for cmd in sorted((ROOT / "commands").glob("*.md")):
        if not frontmatter(cmd).get("description"):
            errors.append(f"{cmd.relative_to(ROOT)}: missing 'description'")

    hooks = json.loads((ROOT / "hooks/hooks.json").read_text())["hooks"]
    for event, entries in hooks.items():
        for entry in entries:
            for h in entry["hooks"]:
                script = re.search(r"hooks/(\w+\.py)", h["command"])
                if script and not (ROOT / "hooks" / script.group(1)).exists():
                    errors.append(f"hooks.json: {event} points to missing {script.group(1)}")

    for e in errors:
        print(f"❌ {e}")
    print(f"Checked {len(skills)} skills. " + ("All good ✅" if not errors else f"{len(errors)} error(s)."))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
