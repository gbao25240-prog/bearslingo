# BEARLINGO Security Architecture & Hardening

## Implemented Controls
- **Authentication**: Argon2id password hashing (`argon2-cffi`), SHA-256 hashed session tokens stored in PostgreSQL (`sessions`), `HttpOnly` + `SameSite=Lax` + `Secure` (production) cookies, session revocation on password change/reset/account lock.
- **Authorization & RBAC**: Server-side `current_user` + `require_staff` / `require_content_staff` / `require_admin` dependencies; strict `user_id == user.id` ownership checks (returning `404` on foreign resource IDs to prevent IDOR/enumeration); `Strict` Pydantic schemas (`extra="forbid"`) prevent mass-assignment/role self-escalation; last active admin cannot be locked or demoted.
- **Secrets & AI Security**: `GEMINI_API_KEY` and `GROQ_API_KEY` exist only in backend environment variables, sent via HTTP headers only, never returned in responses or logs; output scrubber redacts accidental secret echoes; hardened A1 system prompts treat user input as untrusted data.
- **Rate Limiting & Abuse Protection**: Login/auth brute-force throttling; AI Tutor 12 req/min + atomic 50 req/day per-user concurrency-safe quota; database-enforced XP `idempotency_key` prevents XP farming.
- **HTTP & Browser Security**: Origin verification on state-changing requests, explicit CORS allowlist, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: strict-origin-when-cross-origin`, `Permissions-Policy`, production `Strict-Transport-Security`, disabled Swagger `/docs` in production, HTTPS-only URL validation for avatars and listening audio, React text escaping (zero `dangerouslySetInnerHTML`).
- **Database Security**: Parameterized SQLAlchemy queries, PostgreSQL RLS enabled on all tables with public roles revoked, immutable append-only `admin_audit_logs`.

## Known Security Considerations
- In-memory rate limiters (`ratelimit.py`, `_in_flight_by_user`) are exact for single-worker deployments; multi-worker production deployments should migrate rate-limit counters to Redis.
- No system is 100% immune to risk; rotate API keys periodically and keep OS, Python, and Node dependencies patched.
