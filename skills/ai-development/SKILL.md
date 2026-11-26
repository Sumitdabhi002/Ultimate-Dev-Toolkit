---
name: ai-development
description: Official Anthropic agent skills and @c0x12c/ai-toolkit workflows for AI agent development, MCP/skill authoring, and structured engineering.
---

# AI Development Integrations

## 1. Anthropic Skills (`anthropics/skills`)
- **Upstream Repository**: `https://github.com/anthropics/skills`
- **License**: Proprietary / Custom terms (see upstream `LICENSE.txt`; **not vendored** in this repository)
- **Installation**:
  - Cross-agent CLI: `npx skills@latest add anthropics/skills -y`
  - Claude Code plugin:
    ```bash
    /plugin marketplace add anthropics/skills
    /plugin install example-skills@anthropic-agent-skills
    ```

## 2. AI Toolkit (`@c0x12c/ai-toolkit`)
- **Package**: `@c0x12c/ai-toolkit`
- **Installation** (project-local):
  ```bash
  npx @c0x12c/ai-toolkit@latest --local
  ```

## When to Use
- Building or testing Claude/agent skills, document workflows, and AI-assisted development pipelines.
- Pair with `skills/custom/ai-genai-engineer/SKILL.md`.
