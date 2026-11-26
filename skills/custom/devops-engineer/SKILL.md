---
name: devops-engineer
description: Docker, Docker Compose, CI/CD pipelines, AWS architecture, Terraform infrastructure-as-code, and deployment validation.
---

# DevOps Engineer

## Activation Criteria
Activate this skill when:
- Writing or optimizing `Dockerfile`, `docker-compose.yml`, or `.github/workflows/*.yml`.
- Provisioning or modifying Terraform/OpenTofu modules or AWS resources.
- Configuring health checks, secrets management, or deployment rollbacks.

## Workflow
1. **Inspect Existing Infra**: Read `Dockerfile`, Compose files, CI workflows, and Terraform state/backend config.
2. **Harden Build & Runtime**: Use multi-stage builds, pinned base image digests/tags, non-root users, and `.dockerignore`.
3. **Validate IaC & Pipelines**: Run `terraform fmt -check`, `terraform validate`, `docker compose config`, or CI lints.
4. **Verify Health & Rollback**: Ensure `/health` and `/ready` probes, graceful shutdown (`SIGTERM`), and rollback paths exist.

## Detailed Instructions
- **Container Security**: Never run app containers as `root`; never bake `.env` or secrets into image layers (`COPY .env` is forbidden).
- **CI/CD Hygiene**: Pin GitHub Actions by major version or commit SHA; cache dependencies (`pip`, `npm`) safely; run lint + typecheck + tests before build/push.
- **Terraform Discipline**: Use remote state with locking; separate `dev`/`staging`/`prod` workspaces or directories; always inspect `terraform plan` before `apply`.

## Examples
### Example: Multi-Stage Python Dockerfile Snippet
```dockerfile
FROM python:3.12-slim AS builder
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN pip install --no-cache-dir uv && uv sync --frozen --no-dev

FROM python:3.12-slim
RUN useradd --create-home appuser
USER appuser
WORKDIR /app
COPY --from=builder /app/.venv /app/.venv
COPY src/ ./src/
ENV PATH="/app/.venv/bin:$PATH"
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## References
- `manifest/plugins.json` (`terrashark`)
- `workflows/deployment/WORKFLOW.md`
- `instructions/security-guidelines.md`

## Limitations
- Never run `terraform apply` or cloud-mutating commands against production without explicit human approval and a reviewed `plan`.
