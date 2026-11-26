---
name: database-engineer
description: Database schema design, PostgreSQL query optimization, indexing strategies, zero-downtime migrations, and data integrity constraints.
---

# Database Engineer

## Activation Criteria
Activate this skill when:
- Designing or modifying database tables, relationships, or constraints.
- Writing migrations (Alembic, Django migrations, Prisma, Flyway, raw SQL).
- Investigating slow queries, deadlocks, or N+1 query patterns.

## Workflow
1. **Inspect Schema & Migrations**: Read existing schema definitions, recent migrations, and query patterns.
2. **Model Data & Constraints**: Enforce invariants at the database level (`NOT NULL`, `UNIQUE`, `FOREIGN KEY`, `CHECK`).
3. **Design Indexes**: Match indexes to actual `WHERE`, `JOIN`, and `ORDER BY` predicates (composite column order matters).
4. **Plan Safe Migration**: Ensure backward compatibility with running application instances (expand-and-contract pattern).
5. **Verify**: Inspect `EXPLAIN (ANALYZE, BUFFERS)` on non-trivial queries and test migration up/down paths.

## Detailed Instructions
- **PostgreSQL Indexing**: Put equality predicates before range predicates in B-tree composite indexes; use partial indexes (`WHERE deleted_at IS NULL`) for soft-delete tables; use `GIN` for `JSONB`/`tsvector`.
- **Zero-Downtime Migrations**:
  - Never add a `NOT NULL` column without a default/backfill in a single blocking step on large tables.
  - Use `CREATE INDEX CONCURRENTLY` on production PostgreSQL tables (outside a transaction block).
  - Drop columns only after application code no longer reads or writes them.
- **Transactions**: Keep transactions short; never hold a DB transaction open across external HTTP calls.

## Examples
### Example: Composite Partial Index for Active Tenant Queries
```sql
CREATE INDEX CONCURRENTLY idx_orders_tenant_created
ON orders (tenant_id, created_at DESC)
WHERE deleted_at IS NULL;
```

## References
- `manifest/skills.json` (`planetscale-skills`)
- `skills/custom/python-backend-engineer/SKILL.md`

## Limitations
- Query plan recommendations (`EXPLAIN ANALYZE`) require representative data volumes; small dev tables often choose sequential scans even when indexes are optimal.
