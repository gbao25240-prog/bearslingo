# BEARLINGO AI Tutor (Part 10)

## Architecture
```
AI Tutor API (app/api/ai_tutor.py)
  └─ AI Tutor Service (app/services/ai_tutor.py: A1 scope, prompt injection guard, Parts 1-9 context)
       └─ AI Provider Manager (app/services/ai_providers.py: cooldown, bounded retry, fallback rules)
            ├─ GeminiProvider (Primary — Google Gemini REST API via x-goog-api-key header)
            └─ GroqProvider (Backup — Groq OpenAI-compatible REST API via Authorization Bearer header)
```

## Content Scope
- Official content scope is **English CEFR A1** (`cefr_level="A1"`), parameterized so future CEFR levels can be enabled without rewriting the service or schema.
- AI-generated practice is explicitly labeled separately from official BEARLINGO A1 lessons and never mutates official progress records.

## Fallback & Reliability Rules
- Eligible temporary failures (`HTTP 429`, `HTTP 5xx`, timeout, network error) apply bounded retries (`AI_MAX_RETRIES`), trip provider cooldown (`AI_COOLDOWN_SECONDS`), and switch from Gemini to Groq.
- Permanent errors (`HTTP 401/403` invalid key, `HTTP 400/422` malformed request) fail fast without switching providers.
- User and assistant messages are persisted atomically only after a valid provider reply, preventing duplicate messages on retries.

## Database Schema (Migration `c3e7d21a904b_ai_tutor.py`)
- `ai_conversations`: user-owned conversation sessions (`mode`, `cefr_level`, `topic`, `title`, timestamps, CHECK constraint, `(user_id, updated_at)` index, RLS).
- `ai_messages`: ordered messages (`conversation_id`, `user_id`, `role`, `content`, `provider`, `model`, timestamp, CHECK constraint, `(conversation_id, created_at)` index, RLS).
- `ai_usage_logs`: per-turn usage & observability (`mode`, `provider`, `model`, `status`, token counts, latency, `(user_id, created_at)` index, RLS).

## Environment Variables (Backend Only)
- `GEMINI_API_KEY`, `GEMINI_MODEL` (default `gemini-flash-lite-latest`)
- `GROQ_API_KEY`, `GROQ_MODEL` (default `openai/gpt-oss-20b`)
- `AI_TIMEOUT_SECONDS` (default `20`), `AI_COOLDOWN_SECONDS` (default `120`), `AI_MAX_RETRIES` (default `1`)
- `AI_RATE_LIMIT_PER_MINUTE` (default `12`), `AI_DAILY_MESSAGE_LIMIT` (default `50`), `AI_MAX_CONTEXT_MESSAGES` (default `12`)
