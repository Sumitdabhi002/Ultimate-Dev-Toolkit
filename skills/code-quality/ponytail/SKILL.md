---
name: ponytail
description: Minimalist "laziest senior developer" decision ladder to prevent over-engineering, bloat, and unnecessary dependencies, powered by DietrichGebert/ponytail.
---

# Ponytail Integration

> **Note**: Clarified from "Pointail" -> **`DietrichGebert/ponytail`**.

- **Upstream Repository**: `https://github.com/DietrichGebert/ponytail`
- **License**: MIT
- **Supported Agents**: Claude Code, Codex, Copilot CLI, Gemini CLI, Google Antigravity

## Installation
- **Cross-agent CLI**:
  ```bash
  npx skills@latest add DietrichGebert/ponytail --skill ponytail -y
  ```
- **Claude Code plugin**:
  ```bash
  /plugin marketplace add DietrichGebert/ponytail
  /plugin install ponytail@ponytail
  ```

## Decision Ladder (Before Writing Code)
1. Does this need to exist at all? (YAGNI)
2. Is it already in this codebase?
3. Does the standard library do it?
4. Does a native platform feature cover it?
5. Does an already-installed dependency solve it?
6. Can it be done cleanly in minimal lines without new abstractions?
*(Security, validation, error-handling, and accessibility guardrails are never cut.)*
