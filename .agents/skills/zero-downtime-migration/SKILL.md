---
name: zero-downtime-migration
description: Execute expand-contract database migrations safely with backups, idempotent backfills, and explicit rollback plans.
---

# Zero-Downtime Migration

1. **Backup**: Snapshot affected table schema/data and record SHA-256 checksums before altering production.
2. **Expand**: Add nullable columns or new tables only; avoid table locks on hot paths.
3. **Backfill**: Run batched idempotent updates and verify row counts match expectations.
4. **Cutover**: Deploy code reading/writing the new structure while tolerating legacy rows.
5. **Contract**: Remove deprecated columns only after confirming zero live reads in logs/queries.

---
*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/codex-security-migration-skills)*
