# BEARLINGO Backup & Disaster Recovery

## Targets
- **RPO (Recovery Point Objective)**: <= 24 hours (daily automated PostgreSQL dumps; <= 5 minutes if WAL/PITR is enabled on managed Postgres).
- **RTO (Recovery Time Objective)**: <= 30 minutes for full database restore + application verification.

## Backup Procedure
- Use `pg_dump` in custom compressed format (`-Fc`) with credentials supplied via environment/pgpass (never stored in Git or public buckets):
  ```bash
  pg_dump "$DATABASE_URL" -Fc -f "bearlingo_$(date +%Y%m%d_%H%M%S).dump"
  ```
- Encrypt backup artifacts at rest (e.g., KMS/SSE on private object storage) and retain daily backups for 14–30 days + weekly backups for 90 days.
- Back up environment configuration separately in a secret manager (never alongside SQL dumps).

## Restore & Verification Procedure
1. Provision a clean target PostgreSQL database (never overwrite production blindly).
2. Restore the dump:
   ```bash
   pg_restore --clean --if-exists --no-owner -d "$TARGET_DATABASE_URL" bearlingo_YYYYMMDD_HHMMSS.dump
   ```
3. Run schema & row-count verification:
   ```bash
   cd backend
   python -m scripts.backup_verify
   ```
4. Confirm `alembic_version` matches the expected head (`f4a8d92e1c31`), verify `/api/v1/ready` returns `200`, and test login + read-only user/admin checks before switching traffic.
