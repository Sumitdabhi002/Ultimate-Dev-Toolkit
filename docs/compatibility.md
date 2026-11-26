# Compatibility & Upstream Clarification

## Agent Compatibility Matrix

| Feature | Claude Code | Antigravity | Cursor / VS Code | Notes |
| :--- | :---: | :---: | :---: | :--- |
| Custom Agent Skills (`SKILL.md`) | Yes | Yes | Yes | Standard `.agents/skills/` & `.claude/skills/` |
| `npx skills` packages | Yes | Yes | Yes | Requires Node.js 18+ |
| `graphify` CLI | Yes | Partial | Yes | `uv tool install graphifyy && graphify install` |
| `/plugin` marketplaces (`code-simplifier`, `terrashark`, `example-skills`) | Yes | No | No | Claude Code-only `/plugin` runtime |
| `superpowers`, `ponytail` | Yes | Yes | Yes | Cross-agent skills & Claude plugins |

## Upstream Clarifications & Licensing Notes
- **Pointail -> Ponytail (`DietrichGebert/ponytail`)**: "Pointail" was verified as `DietrichGebert/ponytail` (MIT License).
- **`anthropics/skills`**: Governed by Anthropic's custom `LICENSE.txt` terms. This toolkit does **not** vendor or redistribute `anthropics/skills` files; it installs them directly from upstream via `npx skills@latest add anthropics/skills` or `/plugin install example-skills@anthropic-agent-skills`.
- **`vercel/react-best-practices`**: Hosted in `vercel-labs/agent-skills` (MIT License).
