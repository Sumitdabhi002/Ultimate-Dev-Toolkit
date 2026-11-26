# Workflow: Refactoring

1. **Green Baseline**: Ensure all existing tests pass before touching any code.
2. **Small Steps**: Extract helpers, flatten nesting, or remove duplication in small, reversible commits.
3. **Preserve Behavior**: Do not change public APIs or observable behavior during a refactor.
4. **Re-Verify**: Run the full test suite and typechecks after refactoring.
