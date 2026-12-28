# BEARLINGO

Language learning web platform built with **React + TypeScript + Vite + Tailwind CSS v4** (Frontend) and **Python + FastAPI + SQLAlchemy 2 + PostgreSQL + Alembic** (Backend).

## Implemented Modules (Parts 1–14)
- **Authentication & Accounts (Part 2)**: Argon2 password hashing, HttpOnly session cookies, email verification, password reset, rate limiting, RBAC (`user`, `content_manager`, `moderator`, `admin`).
- **Learning Path & Study (Parts 3–5)**: Multi-language catalog, lesson progression, spaced-repetition vocabulary flashcards (Leitner boxes), grammar quizzes.
- **Four Skills & Adaptive Placement (Parts 6–7)**: Listening, Reading, Writing (with saved drafts), self-rated Speaking, adaptive English Placement Test.
- **Analytics & Learning Recommendations (Parts 8–9)**: Server-measured study time, streaks, skill accuracy, transparent rule-based weighted recommendations.
- **AI Tutor (Part 10)**: Provider-independent Gemini (primary) + Groq (backup) architecture with cooldown/fallback, 5 A1 modes, conversation persistence, per-minute & daily quota enforcement.
- **Notifications & Learning Reminders (Part 11)**: In-app Notification Center, IANA timezone/DST-safe daily reminders, PostgreSQL advisory-lock scheduler, weekly learning summaries.
- **Gamification & Achievements (Part 12)**: Backend-validated XP ledger with idempotency, independent gamification levels, 9 achievements, timezone-safe streaks, daily challenges, privacy-aware leaderboard.
- **Admin & Content Management (Part 13)**: RBAC-protected Admin Panel, user management, CMS for courses/lessons/vocab/skills/questions/placement, AI & Gamification oversight, immutable audit logs.
- **Production Readiness (Part 14)**: HTTP security headers, `/api/v1/ready` DB probe, DB connection pooling, frontend route code splitting, Docker, GitHub Actions CI, backup verification, full ops docs.

## Quick Start (Local Development)
1. **PostgreSQL**: Create `bearlingo` and `bear_test` databases owned by your DB user.
2. **Backend**:
   ```bash
   cd backend
   cp .env.example .env   # Fill DATABASE_URL, optional GEMINI_API_KEY / GROQ_API_KEY
   pip install -r requirements.txt
   alembic upgrade head
   uvicorn app.main:app --reload
   ```
3. **Frontend**:
   ```bash
   cd frontend
   npm ci
   npm run dev
   ```
4. Open `http://localhost:5173` (use `localhost`, not `127.0.0.1`, so `SameSite=Lax` cookies work).
5. Promote an admin user safely via CLI:
   ```bash
   cd backend && python -m scripts.create_admin your-email@example.com
   ```

## Documentation Index
- [Architecture](docs/ARCHITECTURE.md) · [Database](docs/DATABASE.md) · [API](docs/API_DOCUMENTATION.md)
- [Security](docs/SECURITY.md) · [Deployment](docs/DEPLOYMENT.md) · [Backup & Restore](docs/BACKUP_AND_RESTORE.md)
- [Testing](docs/TESTING.md) · [Environment Variables](docs/ENVIRONMENT_VARIABLES.md) · [Troubleshooting](docs/TROUBLESHOOTING.md)
