---
name: code-simplifier
description: Post-implementation code simplification and clarity refinement powered by anthropics/claude-plugins-official (code-simplifier).
---

# Claude Code Simplifier Integration

- **Upstream Repository**: `https://github.com/anthropics/claude-plugins-official`
- **Plugin**: `code-simplifier@claude-plugins-official`
- **License**: Apache-2.0
- **Supported Agents**: Claude Code (native plugin). For other agents, apply `skills/custom/code-reviewer/SKILL.md` + `skills/code-quality/ponytail/SKILL.md`.

## Installation (Claude Code)
```bash
/plugin marketplace add anthropics/claude-plugins-official
/plugin install code-simplifier@claude-plugins-official
```

## When to Use
- During **Phase 9 (Refactoring)** after tests pass, to simplify control flow, remove redundant abstractions, and improve readability without changing behavior.
