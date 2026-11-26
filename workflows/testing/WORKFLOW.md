# Workflow: Testing

1. **Detect Test Runner**: Identify `pytest`, `vitest`, `jest`, or `playwright`.
2. **Design Matrix**: Cover happy paths, invalid inputs, auth failures, edge cases, and downstream errors.
3. **Implement**: Write isolated, deterministic unit and integration tests.
4. **Execute**: Run the test suite after the final edit and report exact pass/fail counts.
