# Installation Guide

## Prerequisites
- **Required**: Python 3.10+, Git 2.30+
- **Optional (for `--with-upstream`)**:
  - Node.js 18+ / `npx` (for `vercel/*`, `planetscale/skills`, `anthropics/skills`, `@c0x12c/ai-toolkit`, `paperclip`, `ponytail`)
  - `claude` CLI (for Claude Code `/plugin` marketplaces)
  - `uv` (for `graphifyy`)

## Project-Local vs. Global Installation

- **Project-local (`--scope project`, default)**: Installs skills into `<target>/.agents/skills/` and `<target>/.claude/skills/` (if `.claude` or `claude` CLI is present). Automatically detects your project stack (`FastAPI`, `React`, `PostgreSQL`, `Terraform`, etc.) unless `--all` is passed.
- **Global (`--scope global`)**: Installs skills into `~/.gemini/config/skills/`, `~/.agents/skills/`, or `~/.claude/skills/` so they are available across all projects.

## Dry-Run Preview
Preview every file copy and upstream command without making changes:
```bash
python scripts/setup.py --target /path/to/project --with-upstream --dry-run
```
