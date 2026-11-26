# Coding Standards

1. **Inspect Before Editing**: Read surrounding modules, conventions, and tests before writing code.
2. **Minimal Diffs**: Change only what is needed for the task; preserve existing working functionality.
3. **No Duplication**: Extract shared helpers when logic repeats across two or more places.
4. **Shallow Nesting & Early Returns**: Prefer guard clauses over deeply nested conditionals.
5. **Explicit Error Handling**: Never swallow exceptions silently; return structured, actionable errors.
6. **Type Safety**: Use strict TypeScript types and Python type annotations at all module boundaries.
7. **Progressive Skill Activation**: Only load skills relevant to the detected stack (e.g., FastAPI, React, PostgreSQL, Terraform).
