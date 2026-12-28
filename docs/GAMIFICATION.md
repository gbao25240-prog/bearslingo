# BEARLINGO Gamification & Achievements (Part 12)

## Database Schema (Migration `e9b2c41f7a80_gamification.py`)
- `user_gamification`: 1-to-1 per user (`total_xp`, `level`, `current_streak`, `longest_streak`, `last_activity_date`, `leaderboard_visible`, CHECK constraints, leaderboard composite index, RLS).
- `xp_transactions`: immutable idempotent XP ledger (`source`, `amount`, unique `(user_id, idempotency_key)`, `(user_id, created_at)` index, RLS).
- `achievement_definitions`: master badge catalog (9 initial achievements).
- `user_achievements`: composite PK `(user_id, achievement_code)` preventing duplicate unlocks, with `unlocked_at`.
- `daily_challenge_progress`: composite PK `(user_id, local_date, challenge_code)` tracking daily A1 challenge progress and completion timestamps.

## Core Rules
- **Backend-Only Authority**: All XP, levels, streaks, achievements, daily challenges, and rankings are calculated and validated exclusively on the backend.
- **Level Independence**: Gamification Level (`xp_for_next_level(L) = 100 + (L - 1) * 50`) is strictly independent of CEFR English levels (A1–C2) and supports multi-level jumps.
- **Anti-Farm & Idempotency**: Database unique `(user_id, idempotency_key)` prevents double XP on repeated requests; practice XP requires passing (`>= 70%`); daily repeatable activities are capped at once per item per local day.
- **Fault Isolation**: `record_learning_event()` runs inside a nested savepoint (`db.begin_nested()`) so any gamification error never interrupts primary learning flows.
- **Privacy**: Leaderboard returns only opted-in users (`leaderboard_visible=True`) with `display_name`, `avatar_url`, `level`, `total_xp`, `current_streak` — never emails or private data.

## API Endpoints (`/api/v1/gamification`, all authenticated)
- `GET /api/v1/gamification/summary`
- `GET /api/v1/gamification/achievements`
- `GET /api/v1/gamification/challenges`
- `GET /api/v1/gamification/xp-history` (`limit`, `offset`)
- `GET /api/v1/gamification/leaderboard` (`limit`, `offset`)
- `PUT /api/v1/gamification/privacy` (`{leaderboard_visible}`)
