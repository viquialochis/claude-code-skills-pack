---
name: readme-writer
description: Generate or improve a professional README.md by reading the actual project (manifest files, entry points, scripts, tests). Use when the user asks for a README, project documentation, or to make a repo look professional.
---

# README writer

## Gather facts first (never invent)
- Manifest: `package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`...: name, scripts, dependencies.
- Entry points and CLI flags, environment variables (`grep -r "getenv\|process.env"`), Docker files, CI workflows, license.

## Structure
1. Title with one-line value proposition, plus badges (CI, language, license).
2. **What it does**: 3-5 bullets focused on the user's benefit.
3. **Demo**: a command and its real output, or a screenshot placeholder.
4. **Architecture**: a Mermaid diagram if there are 3 or more components.
5. **Quick start**: copy-pasteable install, run and test commands, verified against the scripts.
6. **Configuration**: a table of environment variables.
7. **Project structure**: a short tree of the important folders.
8. **Roadmap / contributing / license**.

Keep it scannable: short paragraphs, tables, code blocks. Every command must actually work.
