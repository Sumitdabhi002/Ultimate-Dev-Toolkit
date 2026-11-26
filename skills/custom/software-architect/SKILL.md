---
name: software-architect
description: Analyze project requirements, recommend architecture, map modules and dependencies, evaluate scalability and maintainability, and produce architecture documentation before implementation.
---

# Software Architect

## Activation Criteria
Activate this skill when:
- Starting a new project or major feature/subsystem.
- Refactoring module boundaries, data flows, or service architectures.
- Making technology stack, database, or API contract decisions.
- A task touches 3+ modules or introduces new external dependencies.

## Workflow
1. **Context Discovery**: Inspect repository structure, `README.md`, dependency manifests (`package.json`, `pyproject.toml`), and existing architecture docs.
2. **Requirement Clarification**: Identify functional requirements, non-functional requirements (latency, throughput, consistency, security), and hard constraints.
3. **Dependency & Boundary Mapping**: Map existing modules, shared types, data stores, and external integrations.
4. **Architecture Proposal**: Evaluate 2-3 viable options with explicit trade-offs (simplicity vs. scalability, operational cost, migration effort).
5. **Architecture Decision Record (ADR) / Design Doc**: Write a concise design doc before any implementation begins.

## Detailed Instructions
- **Never write implementation code first.** Produce the module diagram, data flow, and interface contracts before editing source files.
- **Prefer modular monoliths over premature microservices** unless independent scaling, team isolation, or compliance boundaries require separate deployments.
- **Respect existing conventions**: Do not introduce a new ORM, state manager, or build tool if the codebase already has a working standard.
- **Define failure modes**: Explicitly document what happens when downstream APIs, databases, or queues fail (timeouts, retries, idempotency, circuit breakers).

## Examples
### Example: Adding Asynchronous Job Processing to FastAPI
- **Modules**: `api/routes/jobs.py` (enqueue + status), `workers/tasks.py` (execution), `db/models/job.py` (state machine: `pending -> running -> completed|failed`).
- **Contract**: `POST /jobs` returns `202 Accepted` with `job_id`; clients poll `GET /jobs/{job_id}` or subscribe via SSE.
- **Trade-off**: Use PostgreSQL-backed queue (`SKIP LOCKED`) or Redis/ARQ for <10k jobs/day instead of introducing Kafka.

## References
- `instructions/architecture-guidelines.md`
- `workflows/project-initialization/WORKFLOW.md`

## Limitations
- Architecture recommendations depend on accurate traffic, team-size, and SLA assumptions; state assumptions explicitly when requirements are underspecified.
- Does not replace load testing or infrastructure cost modeling in production.
