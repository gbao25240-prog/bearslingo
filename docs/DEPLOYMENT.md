# BEARLINGO Deployment & CI/CD Guide

## CI/CD Pipeline
GitHub Actions workflow [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) runs on every push/PR:
1. Spins up PostgreSQL 16 test service.
2. Verifies Alembic `upgrade head → downgrade -1 → upgrade head`.
3. Runs the full backend `pytest -v` suite.
4. Runs frontend `npm ci && npm run build` (`tsc --noEmit && vite build`).

## Production Deployment Steps
1. **Provision PostgreSQL 16** (managed Postgres or Supabase Session Pooler; SSL enforced automatically for `.supabase.` URLs).
2. **Configure Backend Environment Variables** (never commit `.env` to Git; see `docs/ENVIRONMENT_VARIABLES.md`).
3. **Run Database Migrations** before shifting traffic:
   ```bash
   cd backend
   alembic upgrade head
   python -m scripts.backup_verify
   ```
4. **Deploy Backend Container** using `backend/Dockerfile` (non-root user `appuser`, port `8000`, `HEALTHCHECK` on `/api/v1/health`).
   - For serverless/multi-instance hosting, set `SCHEDULER_ENABLED=false` and run `python -m scripts.run_reminders` on an external 1–5 min cron.
5. **Deploy Frontend Static Bundle** (`frontend/dist` built via `npm ci && npm run build`) behind the same domain as the API (e.g., reverse proxy `/api/*` → backend so `SameSite=Lax` cookies work seamlessly over HTTPS).
6. **Post-Deploy Smoke Checks**:
   - `GET /api/v1/health` → `200 {"status":"ok"}`
   - `GET /api/v1/ready` → `200 {"status":"ready","database":"ok",...}`
   - Verify HTTPS, CORS headers, login flow, and zero 5xx logs.

## Rollback Plan
1. Re-point traffic to the previous backend container tag and frontend build artifact.
2. All Part 9–14 migrations are additive; only downgrade schema if explicitly required (`alembic downgrade <target_rev>`) **after** taking a fresh database backup.
