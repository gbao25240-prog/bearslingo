# BEARLINGO Environment Variables

Store real secrets **only** in `backend/.env` (local) or your hosting provider's Secret Manager. Never commit `.env` to Git.

## Backend (`backend/.env.example`)
| Variable | Required | Default | Description |
| :--- | :--- | :--- | :--- |
| `DATABASE_URL` | Yes | — | Pooled PostgreSQL connection URI for runtime (`postgresql+psycopg://...`) |
| `DATABASE_URL_UNPOOLED` | Prod | `""` | Direct (unpooled) PostgreSQL URI used for manual `alembic upgrade head` and `pg_dump` backups |
| `ENVIRONMENT` | No | `production` | `development` or `production` (production disables `/docs` and enables HSTS) |
| `COOKIE_SECURE` | No | `true` | Set `true` in HTTPS production, `false` for local HTTP |
| `FRONTEND_URL` | No | `http://localhost:5173` | Public frontend origin for email links |
| `CORS_ORIGINS` | No | `["http://localhost:5173"]` | JSON array of allowed origins |
| `SESSION_DAYS` | No | `7` | Session cookie lifetime in days |
| `AUTO_MIGRATE` | No | `false` | Local/non-serverless only. Blocked on Production Serverless (`VERCEL` + `ENVIRONMENT=production`) and pooled URLs — run `alembic upgrade head` manually with `DATABASE_URL_UNPOOLED` |
| `AUTO_VERIFY_WHEN_NO_SMTP` | No | `false` | Opt-in auto-verification ONLY when `SMTP_HOST` is unset. Without SMTP, verification emails and password-reset emails **cannot be delivered** |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `MAIL_FROM` | Prod | `""` | STARTTLS SMTP settings for verification/reset emails. When unset in Production, `/auth/forgot-password` and `/auth/resend-verification` return `503` instead of claiming delivery succeeded |
| `GEMINI_API_KEY`, `GEMINI_MODEL` | For AI | `gemini-flash-lite-latest` | Primary AI Tutor provider (backend-only) |
| `GROQ_API_KEY`, `GROQ_MODEL` | Backup AI | `openai/gpt-oss-20b` | Backup AI Tutor provider (backend-only) |
| `AI_TIMEOUT_SECONDS`, `AI_COOLDOWN_SECONDS`, `AI_MAX_RETRIES` | No | `20` / `120` / `1` | Provider reliability limits |
| `AI_RATE_LIMIT_PER_MINUTE`, `AI_DAILY_MESSAGE_LIMIT`, `AI_MAX_CONTEXT_MESSAGES` | No | `12` / `50` / `12` | Per-user AI abuse & quota controls |
| `SCHEDULER_ENABLED`, `SCHEDULER_INTERVAL_SECONDS`, `DEFAULT_TIMEZONE` | No | `false` on Vercel (`true` locally) / `60` / `Asia/Ho_Chi_Minh` | In-process reminder loop is disabled on Vercel Serverless; configure Vercel Cron/Schedules if periodic reminders are needed in Production |

## Frontend (`frontend/.env.example`)
| Variable | Required | Default | Description |
| :--- | :--- | :--- | :--- |
| `VITE_API_URL` | No | `/api/v1` | Backend API base path (never place secrets in `VITE_*`!) |
