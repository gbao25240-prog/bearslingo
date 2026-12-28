# BEARLINGO API Documentation

Base prefix: `/api/v1`. All private routes require an active `HttpOnly` `session` cookie (`401` if missing/expired, `403` if account locked or lacking RBAC role).

## Health & Readiness
- `GET /health` — Liveness probe (`200 {"status":"ok"}`).
- `GET /ready` — Readiness probe verifying PostgreSQL `SELECT 1` (`200` ready / `503` unavailable).

## Auth & Profile
- `POST /auth/register`, `/auth/verify-email`, `/auth/resend-verification`, `/auth/login`, `/auth/logout`, `/auth/forgot-password`, `/auth/reset-password`
- `GET /users/me`, `PATCH /users/me`, `POST /users/me/password`

## Learning, Study, Skills & Placement
- `GET /languages`, `GET /learning`, `PUT /learning/{language}`, `GET /learning/{language}/path`, `POST /learning/{language}/complete`
- `GET /study/progress`, `GET /study/{language}`, `POST /study/words/{word_id}/review`, `PUT /study/words/{word_id}/favorite`, `POST /study/{language}/quiz`
- `GET /skills/progress`, `GET /skills/{language}`, `POST /skills/{language}/speaking`, `PUT /skills/{language}/writing/{item_id}/draft`, `POST /skills/{language}/writing/{item_id}`, `POST /skills/{language}/{listening|reading}/{item_id}`
- `GET /placement`, `POST /placement/{language}/start`, `GET /placement/attempts/{id}`, `POST /placement/attempts/{id}/answer`

## Analytics & Recommendations
- `POST /analytics/ping`, `GET /analytics?tz=`
- `GET /recommendations?language=&tz=&limit=`

## AI Tutor
- `GET /ai-tutor/status`, `GET/POST /ai-tutor/conversations`, `GET/DELETE /ai-tutor/conversations/{id}`, `POST /ai-tutor/conversations/{id}/messages`, `POST /ai-tutor/writing/check`, `POST /ai-tutor/vocabulary/practice`

## Notifications & Reminders
- `GET /notifications`, `GET /notifications/unread-count`, `PATCH /notifications/{id}/read`, `POST /notifications/read-all`, `DELETE /notifications/{id}`
- `GET/PUT /notifications/preferences`, `GET/PUT /notifications/reminder`, `GET /notifications/weekly-summary?week_offset=`

## Gamification
- `GET /gamification/summary`, `GET /gamification/achievements`, `GET /gamification/challenges`, `GET /gamification/xp-history`, `GET /gamification/leaderboard`, `PUT /gamification/privacy`

## Admin & CMS (RBAC Protected)
- `GET /admin/dashboard?days=` (`admin`, `moderator`, `content_manager`)
- `GET /admin/users`, `GET /admin/users/{id}`, `PATCH /admin/users/{id}/status`, `PATCH /admin/users/{id}/role` (`admin`)
- Courses, Lessons, Vocabularies, Skills, Questions, Placement Overview (`admin`, `content_manager`)
- AI Tutor Overview, Gamification Overview/Adjustments, Notifications Broadcast, Immutable Audit Logs, Safe Settings (`admin`)
