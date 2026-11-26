---
name: python-backend-engineer
description: Python, FastAPI, and Django backend engineering covering REST API design, PostgreSQL optimization, authentication/authorization, async processing, and pytest testing.
---

# Python Backend Engineer

## Activation Criteria
Activate this skill when:
- Working in a Python project (`pyproject.toml`, `requirements.txt`, `manage.py`, FastAPI/Django/Flask/Litestar).
- Designing or modifying REST/GraphQL endpoints, auth flows, background workers, or service layers.

## Workflow
1. **Inspect Environment**: Check Python version, framework (FastAPI vs. Django), ORM (SQLAlchemy 2.x, Django ORM, Tortoise), and test runner (`pytest`).
2. **Design API & Schemas**: Define strict Pydantic v2 models or DRF serializers, explicit status codes, and pagination/filtering conventions.
3. **Implement Service & Data Layers**: Separate HTTP transport from business logic and repository/DB queries.
4. **Secure & Optimize**: Enforce authN/authZ dependencies, prevent N+1 queries, and use async I/O cleanly without blocking the event loop.
5. **Verify**: Run `pytest`, `ruff`/`mypy` (if configured), and test edge/error cases.

## Detailed Instructions
- **FastAPI Async Hygiene**: Never call synchronous blocking I/O (`requests.get`, `time.sleep`, sync DB drivers) inside `async def` routes; use `httpx.AsyncClient` and async DB drivers (`asyncpg`, `psycopg` async) or `def` routes for threadpool execution.
- **Django Best Practices**: Use `select_related` / `prefetch_related` to eliminate N+1 queries, wrap multi-model writes in `transaction.atomic()`, and keep views thin.
- **Authentication & Authorization**: Verify both authentication (who the user is) and object-level authorization (whether they own/can access the resource) on every protected endpoint.
- **Configuration**: Load secrets from environment variables via `pydantic-settings` or `django-environ`; never hardcode credentials.

## Examples
### Example: FastAPI Dependency-Injected Auth & Pagination
```python
@router.get("/items", response_model=PaginatedResponse[ItemOut])
async def list_items(
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    ...
```

## References
- `skills/custom/database-engineer/SKILL.md`
- `skills/custom/testing-engineer/SKILL.md`
- `instructions/security-guidelines.md`

## Limitations
- Assumes Python 3.10+ idioms; adapt type annotations (`Optional[X]` vs `X | None`) if targeting older runtimes.
