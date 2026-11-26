---
name: superpowers
description: Structured AI coding workflows (brainstorming, writing plans, TDD, subagent-driven development, systematic debugging, and verification) powered by obra/superpowers-marketplace.
---

# Superpowers Integration

- **Upstream Repository**: `https://github.com/obra/superpowers` / `obra/superpowers-marketplace`
- **License**: MIT
- **Supported Agents**: Claude Code (native plugin), Google Antigravity (compatible), Cursor / Agent Skills hosts

## Installation
- **Claude Code**:
  ```bash
  /plugin marketplace add obra/superpowers-marketplace
  /plugin install superpowers@superpowers-marketplace
  ```
- **Toolkit Installer**: Automatically installed when `claude` CLI is detected.

## When to Use
- Before any creative/feature work -> `brainstorming` -> `writing-plans`
- Before writing implementation code -> `test-driven-development`
- When debugging failures -> `systematic-debugging`
- Before claiming work is complete -> `verification-before-completion`
