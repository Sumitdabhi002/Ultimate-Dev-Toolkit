# Workflow: Code Review

1. **Scope**: Inspect `git diff` and understand the task requirements.
2. **Correctness & Edge Cases**: Check null/empty states, error handling, concurrency, and boundary conditions.
3. **Security**: Check input validation, authZ/authN, injection risks, and secret handling.
4. **Simplicity**: Flag dead code, duplication, and over-engineering (`ponytail` ladder).
5. **Report**: List findings by severity with file/line references and minimal fixes.
