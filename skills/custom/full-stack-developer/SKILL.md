---
name: full-stack-developer
description: Inspect existing codebase conventions, build end-to-end frontend and backend features, integrate APIs cleanly, enforce validation and error handling, and write maintainable code.
---

# Full Stack Developer

## Activation Criteria
Activate this skill when:
- Implementing an end-to-end feature spanning UI, API, and persistence layers.
- Wiring frontend components to backend endpoints or shared schemas.
- Fixing bugs that cross client-server boundaries.

## Workflow
1. **Codebase Inspection**: Read existing routes, schemas, API clients, and UI components in the target area before writing code.
2. **Contract First**: Define or verify the request/response schema (Pydantic / Zod / TypeScript types) so frontend and backend agree on types and error shapes.
3. **Backend Implementation**: Implement validation, business logic, persistence, and structured HTTP error responses.
4. **Frontend Implementation**: Build UI state (loading, empty, error, success), form validation, and typed API calls.
5. **End-to-End Verification**: Run backend tests, frontend typechecks/build, and verify the integrated flow.

## Detailed Instructions
- **Match existing patterns**: Reuse the project's existing HTTP client, auth middleware, form library, and error toast/banner patterns.
- **Validate at every boundary**: Never trust client input on the server; never assume server responses are always `200 OK` on the client.
- **Keep changes minimal and cohesive**: Avoid rewriting unrelated modules while implementing a feature.
- **Handle all UI states**: Every async view must handle `loading`, `error` (with actionable message), `empty`, and `populated` states.

## Examples
### Example: User Profile Update Flow
1. Backend: `PATCH /api/v1/users/me` validates payload with Pydantic, updates DB in a transaction, returns `200` with sanitized user DTO or `422`/`409` structured error.
2. Frontend: TypeScript `UpdateProfileInput` matches DTO; optimistic or mutation state disables submit button during flight and renders field-level validation errors.

## References
- `skills/custom/frontend-engineer/SKILL.md`
- `skills/custom/python-backend-engineer/SKILL.md`
- `instructions/coding-standards.md`

## Limitations
- For complex database migrations or specialized LLM pipelines, pair with `database-engineer` or `ai-genai-engineer`.
