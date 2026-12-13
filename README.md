# 🧰 Claude Code Skills Pack — automate everyday dev work

![CI](https://github.com/viquialochis/claude-code-skills-pack/actions/workflows/ci.yml/badge.svg)
![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-orange) ![License](https://img.shields.io/badge/license-MIT-green)

A **Claude Code plugin** that bundles every way of extending an AI coding agent:
**Agent Skills**, **slash commands**, a **subagent** and **safety hooks**, all validated in CI.

## What's inside

| Type | Name | What it does |
|---|---|---|
| 🧠 Skill | `code-review` | Severity-ranked review of a diff, with a verified failure scenario per finding |
| 🧠 Skill | `commit-message` | Conventional Commits from the staged diff, refusing to commit secrets |
| 🧠 Skill | `readme-writer` | A professional README built from the real project, never invented |
| 🧠 Skill | `security-audit` | Secret scan (bundled script), risky patterns and dependency audit |
| 🧠 Skill | `test-writer` | Tests in the project's own style, plus regression tests that fail before the fix |
| ⚡ Command | `/standup` | Daily stand-up generated from your git activity |
| ⚡ Command | `/review-pr` | Branch review delegated to the reviewer subagent |
| 🤖 Subagent | `reviewer` | Read-only senior reviewer with its own context window |
| 🛡️ Hook | `guard_bash.py` | Blocks `rm -rf /`, force pushes, `curl \| sh`, `chmod 777`, `DROP TABLE`... |
| 🛡️ Hook | `guard_files.py` | Stops writes to `.env`, keys, lockfiles and `.git` |

### Skills vs commands vs subagents vs hooks

- **Skills** are folders of instructions plus scripts. Claude **loads them on its own** when the task matches the `description`, so they cost no context until needed.
- **Slash commands** are prompts **you** trigger (`/standup`).
- **Subagents** run in **their own context** with limited tools, which keeps the main conversation small.
- **Hooks** are **deterministic code** that runs on events (here, before every tool call). They are the right place for guarantees, because a prompt can be ignored and a hook cannot.

## Install

```bash
# In Claude Code
/plugin marketplace add viquialochis/claude-code-skills-pack
/plugin install dev-productivity-pack@viquialochis-plugins
```

Or copy single skills into `~/.claude/skills/` (all projects) or `.claude/skills/` (one project).

## Develop

```bash
python3 scripts/validate.py   # lint manifest, skills, agents, commands, hooks
pip install pytest && pytest -q
```

The skills follow the open **Agent Skills** format (`SKILL.md` with `name` and `description`),
so they also work in other tools that support it.

## License
MIT
