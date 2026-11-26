# Workflow: Bug Fixing

1. **Reproduce**: Confirm the exact failure mode, inputs, and environment.
2. **Root Cause Analysis**: Trace the execution path; do not patch symptoms blindly.
3. **Regression Test**: Write a failing test that reproduces the bug (`testing-engineer`).
4. **Minimal Fix**: Apply the smallest safe fix that resolves the root cause.
5. **Verify**: Confirm the new test and full relevant test suite pass without regressions.
