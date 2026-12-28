# BEARLINGO Troubleshooting & Incident Runbook

## 1. Readiness Probe Fails (`GET /api/v1/ready` returns `503`)
- Check backend logs for `db_error=` and `request_id=`.
- Verify PostgreSQL is running and `DATABASE_URL` is valid.
- Run `alembic upgrade head` if logs report `schema_error`.

## 2. Login Cookies Not Working Locally
- Open the app at `http://localhost:5173` (not `127.0.0.1`).
- Ensure `COOKIE_SECURE=false` in local `backend/.env` and `COOKIE_SECURE=true` with HTTPS in production.

## 3. AI Tutor Returns `503` or `400`
- Check `/api/v1/admin/ai-tutor/overview` (or `/api/v1/ai-tutor/status`) to inspect provider availability and cooldowns (API keys are never shown).
- Verify `GEMINI_API_KEY` / `GROQ_API_KEY` and model names (`GEMINI_MODEL`, `GROQ_MODEL`) in backend env, then restart the backend process.

## 4. Reminders Not Firing
- Verify `SCHEDULER_ENABLED=true` (or external cron calling `python -m scripts.run_reminders`).
- Confirm the user enabled both `learning_reminders.enabled` and `notification_preferences.in_app_enabled` + `learning_reminder_enabled`, and check their IANA timezone.

## 5. Admin Access Denied (`403`)
- Verify the account's `role` in `users` is `admin` (or `content_manager`/`moderator` for allowed routes). Promote safely via `cd backend && python -m scripts.create_admin user@example.com`.
