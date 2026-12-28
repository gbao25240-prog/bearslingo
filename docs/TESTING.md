# BEARLINGO Testing Guide

## Backend Automated Tests (PostgreSQL)
All backend tests run against a dedicated `*_test` database (configured via `TEST_DATABASE_URL`, default `postgresql+psycopg://bear:localtest@localhost/bear_test`).

```bash
cd backend
python -m pytest -v
```

### Test Suites
- `test_api.py`, `test_config.py`, `test_errors.py`: Health, CORS, config normalization, error middleware.
- `test_auth.py`: Registration, verification, login, throttling, logout, expiry, password reset, isolation.
- `test_learning.py`, `test_study.py`, `test_skills.py`, `test_placement.py`: Learning path, flashcards/SRS, quizzes, 4 skills, adaptive placement.
- `test_analytics.py`: Streaks, skill thresholds, server-measured time, isolation.
- `test_recommendations_unit.py`, `test_recommendations_api.py`: Rule-based scoring, tiers, diversity, multi-language, auth/isolation.
- `test_ai_providers.py`, `test_ai_tutor.py`: Gemini/Groq adapters, 429/timeout fallback, auth error fail-fast, concurrent daily quota, rate limit, orphan prevention, isolation.
- `test_notifications.py`: Notification Center CRUD, event hooks, IANA/DST reminders, scheduler advisory lock, weekly summary.
- `test_gamification.py`: Level formula, XP idempotency/anti-farm, streaks, achievements, daily challenges, leaderboard privacy, fault isolation.
- `test_admin.py`: RBAC, self-escalation prevention, last-admin protection, CMS CRUD/publish/archive, import/export, immutable audit logs.
- `test_production_readiness.py`: Security headers, `X-Request-ID`, `/api/v1/ready`, full E2E learner-to-admin journey.

## Frontend Verification
```bash
cd frontend
npm run typecheck
npm run build
npm audit
```
*(Note: Vitest/React Testing Library component test suites are not yet installed in `frontend/package.json`.)*
