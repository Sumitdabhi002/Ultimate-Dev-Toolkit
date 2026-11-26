---
name: graphify
description: Deterministic AST-based codebase knowledge graph for mapping code relationships, SQL schemas, and documentation without blind file grepping, powered by Graphify-Labs/graphify.
---

# Graphify Integration

- **Upstream Repository**: `https://github.com/Graphify-Labs/graphify`
- **Package**: `graphifyy` (PyPI)
- **License**: MIT
- **Supported Agents**: Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot

## Installation
```bash
uv tool install graphifyy
graphify install
```
*(Fallback if `uv` is unavailable: `pip install --user graphifyy && graphify install`)*

## When to Use
- During **Phase 2 (Codebase Analysis)** on medium or large repositories.
- Tracing cross-module dependencies, call graphs, SQL table references, and architecture boundaries.
- Run `/graphify` in supported agents or invoke `graphify` CLI to build/query the local knowledge graph.
