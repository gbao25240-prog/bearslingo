# BEARLINGO System Architecture

## High-Level Topology
```text
Browser (React 19 + TypeScript + Vite + Tailwind CSS v4)
  ├─ Public Routes: /, /login, /register, /verify-email, /forgot-password, /reset-password
  └─ Lazy-Loaded Authenticated Routes:
       /dashboard, /study, /skills, /placement, /analytics,
       /recommendations, /ai-tutor, /gamification, /notifications, /profile, /admin
          │  (HTTPS / SameSite=Lax HttpOnly session cookie)
          ▼
FastAPI Application (backend/app/main.py)
  ├─ Middleware: CORSMiddleware -> Security Headers + Origin Guard + X-Request-ID + Structured Logs
  ├─ Lifespan: Non-blocking Notification/Reminder Scheduler (PostgreSQL advisory lock)
  ├─ Routers (/api/v1/*): health, auth, users, learning, study, skills, placement,
  │                       analytics, recommendations, ai_tutor, notifications, gamification, admin
  ├─ Services: catalog, content, skills, placement, analytics, recommendations,
  │            ai_providers (Gemini -> Groq fallback), ai_tutor, notifications, gamification
  └─ Persistence: SQLAlchemy 2 (pooled engine) -> PostgreSQL 16 + Alembic migrations + RLS
```

## Key Architectural Principles
1. **Server-Side Authority**: All authentication, RBAC, XP, levels, streaks, achievements, AI quotas, and recommendation scores are computed and enforced on the backend.
2. **Fault Isolation**: Secondary hooks (Gamification via `db.begin_nested()`) cannot break or roll back primary learning operations.
3. **Provider Independence**: AI Tutor business logic is decoupled from Gemini/Groq via `AIProviderManager` with bounded retries, cooldowns, and strict error classification.
4. **Multi-Worker Safety**: Reminder scheduler coordinates via PostgreSQL `pg_try_advisory_lock` + unique `dedupe_key`; standalone `scripts/run_reminders.py` supports serverless/external cron.
