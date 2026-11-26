# Workflow: Feature Development (11-Phase Lifecycle)

1. **Project Discovery** -> Inspect workspace and detect stack.
2. **Codebase Analysis** -> Read related modules and tests.
3. **Requirement Clarification** -> Confirm edge cases and acceptance criteria.
4. **Architecture Planning** -> Use `software-architect` to define contracts and boundaries.
5. **Task Breakdown** -> Split into small, verifiable increments.
6. **Implementation** -> Apply minimal, convention-aligned changes (respecting `ponytail` decision ladder).
7. **Testing** -> Write/run unit & integration tests (`testing-engineer`).
8. **Code Review** -> Audit diff for bugs, security, and complexity (`code-reviewer`).
9. **Refactoring** -> Simplify safely (`code-simplifier`) while keeping tests green.
10. **Documentation** -> Update README/docstrings/API docs.
11. **Deployment Preparation** -> Validate migrations, env vars, Docker/CI checks.
