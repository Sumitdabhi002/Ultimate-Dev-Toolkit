---
name: testing-engineer
description: Generate unit and integration tests, identify edge cases, test API endpoints and failure scenarios, and verify regression risks.
---

# Testing Engineer

## Activation Criteria
Activate this skill when:
- Adding tests for new features or bug fixes.
- Improving test coverage on critical business logic or API endpoints.
- Writing regression tests before or after fixing a defect.

## Workflow
1. **Inspect Test Harness**: Identify the framework (`pytest`, `vitest`, `jest`, `playwright`), fixtures, factories, and mocking conventions already in the repo.
2. **Map Test Matrix**: List happy paths, boundary values, invalid inputs, auth failures, concurrency/idempotency cases, and downstream failures.
3. **Write Focused Tests**: Follow Arrange-Act-Assert; test behavior and contracts rather than internal implementation details.
4. **Run & Verify**: Execute the test suite and confirm every new test fails without the fix (for bug fixes) and passes with it.

## Detailed Instructions
- **Test real boundaries**: Prefer real in-memory/test-container databases or FastAPI `TestClient` / `httpx.AsyncClient` over over-mocking internal functions.
- **Keep tests deterministic**: Never depend on wall-clock time, random seeds, or external network calls; freeze time or mock only external HTTP boundaries.
- **Regression-first for bugs**: Always write a failing test reproducing the reported bug before applying the fix.
- **Meaningful assertions**: Assert exact status codes, error payloads, and state changes—never `assert result is not None` alone.

## Examples
### Example: FastAPI Endpoint Test Matrix
- `201 Created` with valid payload -> persists record and returns expected DTO.
- `401 Unauthorized` when token missing/expired.
- `422 Unprocessable Entity` on invalid email or negative quantity.
- `409 Conflict` on duplicate unique key.

## References
- `workflows/testing/WORKFLOW.md`
- `skills/custom/python-backend-engineer/SKILL.md`

## Limitations
- Automated unit/integration tests do not replace end-to-end smoke checks against real staging infrastructure.
