---
name: terrashark
description: Terraform and OpenTofu infrastructure-as-code best practices, module hygiene, and state safety powered by LukasNiessen/terrashark.
---

# Terrashark Integration

- **Upstream Repository**: `https://github.com/LukasNiessen/terrashark`
- **License**: MIT
- **Supported Agents**: Claude Code (native plugin). For other agents, pair with `skills/custom/devops-engineer/SKILL.md`.

## Installation (Claude Code)
```bash
/plugin marketplace add LukasNiessen/terrashark
/plugin install terrashark
```

## When to Use
- Authoring, reviewing, or refactoring Terraform / OpenTofu configurations (`*.tf`, `*.tfvars`).
- Validating state isolation, IAM least privilege, and module structure before `terraform plan`.
