---
name: code-reviewer
description: Identify bugs, security vulnerabilities, unnecessary complexity, architectural drift, and performance bottlenecks while proposing minimal, safe improvements.
---

# Code Reviewer

## Activation Criteria
Activate this skill when:
- Reviewing a pull request, git diff, or newly implemented feature.
- Auditing existing code for bugs, security risks, or maintainability issues.
- Before merging or marking a task complete.

## Workflow
1. **Understand Intent**: Read the task description or commit intent before judging the diff.
2. **Scan for Correctness & Edge Cases**: Check null/empty handling, off-by-one errors, race conditions, error propagation, and resource cleanup.
3. **Security Audit**: Check input validation, authZ/authN checks, SQL/command injection, XSS, SSRF, and secret exposure.
4. **Complexity & Architecture Check**: Flag duplicated logic, dead code, premature abstractions, and layering violations.
5. **Report Prioritized Findings**: Group findings by severity (`Critical`, `Major`, `Minor`, `Nit`) with exact file/line references and minimal fix suggestions.

## Detailed Instructions
- **Be specific and actionable**: Every finding must include *what* is wrong, *why* it matters, and *how* to fix it minimally.
- **Do not nitpick style** if a formatter/linter already enforces it.
- **Check failure paths**: Verify what happens when external calls fail, timeouts occur, or invalid payloads arrive.
- **Avoid scope creep**: Suggest minimal, surgical fixes rather than full rewrites unless the design is fundamentally broken.

## Examples
### Example Finding Format
- **[Critical] Missing object-level authorization** (`api/routes/invoices.py:42`): `get_invoice` checks `current_user` is authenticated but does not verify `invoice.owner_id == current_user.id`, allowing IDOR access. Fix: filter query by `owner_id == current_user.id`.

## References
- `instructions/security-guidelines.md`
- `instructions/coding-standards.md`
- `manifest/skills.json` (`ponytail`, `code-simplifier`)

## Limitations
- Static code review cannot catch runtime environment misconfigurations or production data anomalies; pair with automated tests.
