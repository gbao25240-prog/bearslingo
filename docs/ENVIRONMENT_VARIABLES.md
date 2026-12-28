# BEARLINGO Environment Variables

Store real secrets **only** in `backend/.env` (local) or your hosting provider's Secret Manager. Never commit `.env` to Git.

## Backend (`backend/.env.example`)
| Variable | Required | Default | Description |
| :--- | :--- | :--- | :--- |
| `DATABASE_URL` | Yes | — | PostgreSQL connection URI (`postgresql+psycopg://...`) |
| `ENVIRONMENT` | No | `production` | `development` or `production` (production disables `/docs` and enables HSTS) |
| `COOKIE_SECURE` | No | `true` | Set `true` in HTTPS production, `false` for local HTTP |
| `FRONTEND_URL` | No | `http://localhost:5173` | Public frontend origin for email links |
| `CORS_ORIGINS` | No | `["http://localhost:5173"]` | JSON array of allowed origins |
| `SESSION_DAYS` | No | `7` | Session cookie lifetime in days |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `MAIL_FROM` | Prod | `""` | STARTTLS SMTP settings for verification/reset emails |
| `GEMINI_API_KEY`, `GEMINI_MODEL` | For AI | `gemini-flash-lite-latest` | Primary AI Tutor provider (backend-only) |
| `GROQ_API_KEY`, `GROQ_MODEL` | Backup AI | `openai/gpt-oss-20b` | Backup AI Tutor provider (backend-only) |
| `AI_TIMEOUT_SECONDS`, `AI_COOLDOWN_SECONDS`, `AI_MAX_RETRIES` | No | `20` / `120` / `1` | Provider reliability limits |
| `AI_RATE_LIMIT_PER_MINUTE`, `AI_DAILY_MESSAGE_LIMIT`, `AI_MAX_CONTEXT_MESSAGES` | No | `12` / `50` / `12` | Per-user AI abuse & quota controls |
| `SCHEDULER_ENABLED`, `SCHEDULER_INTERVAL_SECONDS`, `DEFAULT_TIMEZONE` | No | `true` / `60` / `Asia/Ho_Chi_Minh` | Reminder & weekly summary scheduler |

## Frontend (`frontend/.env.example`)
| Variable | Required | Default | Description |
| :--- | :--- | :--- | :--- |
| `VITE_API_URL` | No | `/api/v1` | Backend API base path (never place secrets in `VITE_*`!) |
