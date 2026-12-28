# BEARLINGO Database Schema

Engine: **PostgreSQL** with **SQLAlchemy 2** ORM and **Alembic** linear migration history (`head: f4a8d92e1c31`). All tables enable PostgreSQL Row-Level Security (RLS) with `anon` and `authenticated` public API privileges revoked.

## Tables by Domain
- **Accounts & RBAC**: `users` (`id`, `email` unique, `password_hash` Argon2, `display_name`, `avatar_url`, `email_verified`, `role`, `is_active`, `last_active_at`, `created_at`), `sessions`, `email_tokens`.
- **Learning & Study**: `user_languages` (PK `user_id, language`), `lesson_progress` (PK `user_id, lesson_key`), `word_states` (PK `user_id, word_id`), `activities` (composite index `user_id, language, created_at`).
- **Skills, Placement & Analytics**: `skill_attempts` (composite index `user_id, language, created_at`), `writing_drafts`, `placement_attempts` (partial unique open placement + composite index `user_id, language, finished_at`), `study_days`.
- **AI Tutor**: `ai_conversations`, `ai_messages`, `ai_usage_logs`.
- **Notifications & Reminders**: `notifications` (partial unique `user_id, dedupe_key`), `notification_preferences`, `learning_reminders`.
- **Gamification**: `user_gamification` (leaderboard index `leaderboard_visible, total_xp, user_id`), `xp_transactions` (unique `user_id, idempotency_key`), `achievement_definitions`, `user_achievements`, `daily_challenge_progress`.
- **Admin CMS & Audit**: `cms_courses`, `cms_lessons`, `cms_vocabularies`, `cms_skill_contents`, `cms_questions`, `admin_audit_logs` (append-only).

## Connection Pooling
Configured in `backend/app/db/session.py`: `pool_pre_ping=True`, `pool_size=5`, `max_overflow=10`, `pool_recycle=1800`, `pool_timeout=30`.
