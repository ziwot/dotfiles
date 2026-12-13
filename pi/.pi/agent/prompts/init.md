---
description: Analyze this repo and generate AGENTS.md
argument-hint: "[focus]"
---
Analyze this repository and write or update `AGENTS.md` at its root.

Include:
- what the project is and its stack
- build, test, lint, and run commands that actually exist in the repo
- directory layout and where new code belongs
- conventions, code style, and gotchas
- files or paths that must not be touched

Focus: ${1:-general orientation}.

Keep it concise, factual, and under ~120 lines. Do not invent commands — verify them in the repo (package.json, Makefile, pyproject.toml, scripts, CI config, README) and only list ones you confirmed. If an `AGENTS.md` already exists, merge into it instead of overwriting, and preserve its existing content.
