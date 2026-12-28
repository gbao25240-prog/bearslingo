# BEARLINGO Notifications & Learning Reminders (Part 11)

## Database Schema (Migration `d7f3a18c420e_notifications.py`)
- `notifications`: user-scoped in-app notifications (`type` CHECK constraint, `is_read`, `read_at`, `meta` JSONB, `dedupe_key` partial unique index `(user_id, dedupe_key) WHERE dedupe_key IS NOT NULL`, `(user_id, created_at)` & `(user_id, is_read)` indexes, RLS).
- `notification_preferences`: 1-to-1 per user (`in_app_enabled`, `learning_reminder_enabled`, `weekly_summary_enabled`, `preferred_timezone` default `Asia/Ho_Chi_Minh`, RLS).
- `learning_reminders`: 1-to-1 per user (`enabled`, `reminder_time` `HH:MM` CHECK constraint, `reminder_days` JSONB `0=Mon..6=Sun`, `timezone` IANA name, `last_sent_local_date`, RLS).

## Scheduler Architecture (Multi-Worker & Serverless Compatible)
- Uses **PostgreSQL advisory lock** (`pg_try_advisory_lock(811011)`) + **DB unique `dedupe_key`** (`ON CONFLICT DO NOTHING`) so multiple workers or restarts can never create duplicate reminders or weekly summaries.
- Runs as a non-blocking FastAPI `lifespan` background task (`asyncio.to_thread(run_scheduled_cycle)`) when `SCHEDULER_ENABLED=true`.
- For serverless / external cron deployments, disable the in-app loop (`SCHEDULER_ENABLED=false`) and invoke `python -m scripts.run_reminders` on a 1–5 minute cron schedule.

## API Endpoints (`/api/v1/notifications`, all authenticated)
- `GET /api/v1/notifications` (`limit`, `offset`, `unread_only`, `category`)
- `GET /api/v1/notifications/unread-count`
- `PATCH /api/v1/notifications/{id}/read`
- `POST /api/v1/notifications/read-all`
- `DELETE /api/v1/notifications/{id}`
- `GET / PUT /api/v1/notifications/preferences`
- `GET / PUT /api/v1/notifications/reminder`
- `GET /api/v1/notifications/weekly-summary` (`week_offset`, `-12..0`)
