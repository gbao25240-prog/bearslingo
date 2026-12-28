# BEARLINGO Admin & Content Management (Part 13)

## RBAC & Security
- `users` expanded with `role` (`user | content_manager | moderator | admin`), `is_active`, and `last_active_at`.
- Backend enforces RBAC on every `/api/v1/admin/*` route via `require_staff`, `require_content_staff`, and `require_admin`.
- Last active admin cannot be locked or demoted (`HTTP 409`); locking a user immediately revokes active sessions and blocks login (`HTTP 403`).
- Bootstrap an initial admin safely via CLI: `cd backend && python -m scripts.create_admin user@example.com`.

## Database Schema (Migration `f4a8d92e1c31_admin_cms.py`)
- `cms_courses`, `cms_lessons`, `cms_vocabularies`, `cms_skill_contents` (grammar/listening/reading), `cms_questions` (practice/placement), and append-only `admin_audit_logs` — all with CHECK constraints, indexes, and PostgreSQL RLS.

## Admin Modules (`/api/v1/admin` & `/admin`)
- Dashboard (`GET /dashboard?days=`), User Management (`/users`), Courses & Lessons (`/courses`, `/lessons`, reorder), Vocabulary (`/vocabularies`, import/export), Grammar/Listening/Reading (`/skills/{skill}`), Question Bank & Placement (`/questions`, `/placement/overview`), AI Tutor Overview (`/ai-tutor/overview`, secret-free & privacy-safe), Gamification Management (`/gamification/overview`, achievement update, audited XP adjustment), Notifications Overview & Broadcast (`/notifications/*`), Immutable Audit Logs (`/audit-logs`), Safe Settings (`/settings`).
