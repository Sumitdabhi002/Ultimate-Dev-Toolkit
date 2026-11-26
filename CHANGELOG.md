# Changelog

All notable changes to **Ultimate AI Software Development Toolkit** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-11-26

### Added
- Initial release of `ultimate-dev-toolkit`.
- Unified manifest registry (`manifest/skills.json`, `manifest/plugins.json`, `manifest/dependencies.json`).
- Nine original, production-grade custom Agent Skills:
  - `software-architect`
  - `full-stack-developer`
  - `python-backend-engineer`
  - `ai-genai-engineer`
  - `frontend-engineer`
  - `database-engineer`
  - `code-reviewer`
  - `testing-engineer`
  - `devops-engineer`
- Verified third-party skill & plugin integrations:
  - `obra/superpowers-marketplace` (`superpowers`)
  - `paperclipai/paperclip` (`paperclip`)
  - `DietrichGebert/ponytail` (`ponytail`, clarified from "pointail")
  - `Graphify-Labs/graphify` (`graphify`)
  - `vercel-labs/agent-skills` (`vercel-react-best-practices`, `web-design-guidelines`)
  - `planetscale/skills`
  - `anthropics/skills` (`example-skills`)
  - `@c0x12c/ai-toolkit`
  - `anthropics/claude-plugins-official` (`code-simplifier`)
  - `LukasNiessen/terrashark` (`terrashark`)
- Role-based agent definitions (`agents/*.md`), structured 11-phase engineering workflows (`workflows/`), and universal engineering instructions (`instructions/`).
- Cross-platform installers (`install.ps1`, `install.sh`, `installers/*.sh`, `scripts/setup.py`, `scripts/validate.py`, `scripts/update.py`).
- Comprehensive documentation in `README.md` and `docs/`.
