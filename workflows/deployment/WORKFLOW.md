# Workflow: Deployment Preparation

1. **Pre-Flight Checks**: Run lint, typecheck, unit/integration tests, and production build.
2. **Config & Secrets**: Verify `.env.example` documents all required environment variables without real secrets.
3. **Container & IaC Validation**: Run `docker compose config`, `terraform fmt -check`, and `terraform validate` (`terrashark`).
4. **Database Migrations**: Verify migrations are backward-compatible and reversible.
5. **Health & Rollback**: Confirm health check endpoints and rollback steps are documented.
