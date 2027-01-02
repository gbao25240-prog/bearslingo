# BEARLINGO — Agent instructions

## Project
BEARLINGO is a multilingual learning web app maintained as part of the BEAR ecosystem. Prioritize usefulness, learner safety, accuracy, maintainability, and accessibility over feature volume.

- Frontend: React, TypeScript, Vite, Tailwind CSS.
- Backend: Python, FastAPI, SQLAlchemy, Alembic, PostgreSQL.
- Deployment: Vercel and Neon. Treat production as read-only unless the owner explicitly approves a release or database operation.
- Read README.md, relevant docs/ and existing source before implementing changes.

## Working method
- Use one primary agent unless the owner asks for delegation.
- Start by checking the current branch, git status, recent commits, relevant implementation, tests, and migrations. Preserve unrelated local changes.
- Identify the requested Part or task and its acceptance criteria. Make minimal, maintainable changes consistent with existing architecture.
- Do not silently expand scope, replace frameworks, rewrite working modules, or introduce new dependencies.
- For learning material, use original examples and verify level fit, language accuracy, grading, and lack of duplicates. Do not copy protected textbooks. Prioritize English and Japanese when the owner asks for curriculum extensions.
- Keep API contracts, authorization, session security, rate limits, and existing user progress intact. Never commit secrets, .env files, database URLs, or credentials.
- Do not bypass tests, lower validation standards, or mark unfinished work complete.

## Test and release
- Backend: use a dedicated local/test PostgreSQL database; verify TEST_DATABASE_URL before running tests. Run `cd backend && python -m pytest -q` when available.
- Frontend: `cd frontend && npm ci && npm run typecheck && npm run build`. Run relevant browser checks when available.
- For schema changes, verify Alembic heads and test migrations on an isolated database. Seeds must be idempotent and preserve learner progress.
- Do not run production migrations, seed production, change Vercel/Neon settings, access production secrets, or merge/deploy without explicit task-specific approval.
- Use a feature branch and provide a reviewable diff. Report actual test results, limitations, risks, changed files, and follow-up work. Do not claim commands were run unless verified.

## Handoff checkpoint
At the time this file was prepared, GitHub master was at commit `233640a861350a7de45f38d9e5a5b525bcb09e9b`, with English A1–C2 content and Parts 19–22.4 remediations. Later local work may exist outside GitHub; verify the actual working tree and any supplied handoff/QA reports before deciding what is missing. Never regenerate or overwrite later work just because it is absent from the remote branch.

## Completion report
Provide a concise summary, files changed, commands and observed results, remaining issues, migration/deployment impact, and the recommended next step. Clearly distinguish completed, unverified, and blocked work.
