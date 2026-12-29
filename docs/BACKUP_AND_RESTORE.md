# BEARLINGO Backup & Disaster Recovery

## Targets
- **RPO (Recovery Point Objective)**: <= 24 hours (daily automated PostgreSQL dumps; <= 5 minutes if WAL/PITR is enabled on managed Postgres).
- **RTO (Recovery Time Objective)**: <= 30 minutes for full database restore + application verification.

## Backup Procedure
- Always take a backup **before** running Production migrations or releases:
  - **Neon PostgreSQL (Recommended)**: Create a Neon Branch snapshot (instant copy-on-write) or verify Point-in-Time Restore (PITR) window before migrating.
  - **Logical dump**: Use `pg_dump` in custom compressed format (`-Fc`) against `DATABASE_URL_UNPOOLED` (direct connection, not PgBouncer pooler) with credentials supplied via environment/pgpass (never stored in Git, logs, or public buckets):
    ```bash
    pg_dump "$DATABASE_URL_UNPOOLED" -Fc -f "bearlingo_$(date +%Y%m%d_%H%M%S).dump"
    ```
- Encrypt backup artifacts at rest (e.g., KMS/SSE on private object storage) and retain daily backups for 14–30 days + weekly backups for 90 days.
- Back up environment configuration separately in a secret manager (never alongside SQL dumps).

## Restore & Verification Procedure
1. Provision a clean target PostgreSQL database (never overwrite production blindly).
2. Restore the dump:
   ```bash
   pg_restore --clean --if-exists --no-owner -d "$TARGET_DATABASE_URL" bearlingo_YYYYMMDD_HHMMSS.dump
   ```
3. Run schema & row-count verification (covers all 35 tables across Parts 1–18, including the 10 Curriculum tables and `user_learning_mistakes`, without printing credentials):
   ```bash
   cd backend
   python -m scripts.backup_verify
   ```
4. Confirm `alembic_version` matches the expected head (`i7d1a53b0f64`), verify `/api/v1/ready` returns `200`, and test login + read-only user/admin/curriculum checks before switching traffic.

## Safe Production Rollback Policy
- Migration `i7d1a53b0f64` (Part 18) is **additive and backward-compatible** with Part 16 application code.
- **DO NOT run `alembic downgrade` on Production**: downgrading `i7d1a53b0f64` is destructive (drops `user_learning_mistakes` and narrows `ai_conversations.mode`) and is blocked by default when Part 18 data exists.
- If a Production release has an application regression, perform an **application-only rollback** (e.g., Vercel instant rollback to the previous READY deployment) while keeping the database at `i7d1a53b0f64`.
- For severe database corruption, restore from the pre-release Neon Branch snapshot or `pg_dump` artifact instead of running downgrade.
