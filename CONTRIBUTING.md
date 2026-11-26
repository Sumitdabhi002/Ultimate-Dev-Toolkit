# Contributing to Ultimate AI Software Development Toolkit

Contributions are welcome! Please follow these guidelines to keep the toolkit modular, safe, and cross-platform.

## Adding a New Custom Skill

1. Create a directory under `skills/<category>/<skill-name>/` with a `SKILL.md` file.
2. Include valid YAML frontmatter (`name`, `description`) following the Agent Skills standard.
3. Include clear **Activation Criteria**, **Workflow**, **Instructions**, **Examples**, **References**, and **Limitations**.
4. Register the skill in `manifest/skills.json`.
5. Run `python scripts/validate.py` to verify schema, frontmatter, and duplicate checks.

## Adding a Third-Party Skill or Plugin

1. Verify the upstream repository, license, and installation command.
2. **Do not** vendor or redistribute third-party files with restrictive or proprietary licenses (e.g., `anthropics/skills`). Reference the upstream installer command in `manifest/skills.json` or `manifest/plugins.json` instead.
3. Document any agent-specific limitations (e.g., Claude Code-only `/plugin` commands) in `docs/compatibility.md`.

## Quality & Security Rules

- Never commit API keys, tokens, or `.env` files.
- Keep all installers idempotent and non-destructive (never overwrite existing project `CLAUDE.md`, `GEMINI.md`, or `AGENTS.md` without explicit user consent).
- Test changes on both Windows (`install.ps1` / `python scripts/setup.py`) and POSIX (`install.sh`) where possible.
