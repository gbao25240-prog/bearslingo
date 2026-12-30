# PART 22.4 — ENGLISH A1–C2 RELEASE AUDIT & DEPLOYMENT READINESS REPORT

**Audit Role:** Single Primary Agent acting as Senior Release Engineer, QA Automation Engineer, Backend Engineer, Frontend Engineer, DevOps Engineer & Application Security Engineer (no `/swarm`, no subagents)  
**Audit Date:** 2026-12-30  
**Mode:** STRICT READ-ONLY RELEASE AUDIT — Zero modifications to source code, curriculum content, migrations, configuration, dependencies, Git history, Neon Production, or Vercel  
**Target Release Scope:** BEARLINGO English CEFR A1–C2 Master Curricula & Remediations (**Parts 19, 20, 21, 22, 22.1, 22.2, 22.3**) built on `master @ 8d1cc11`  
**Final Release Verdict:** **`CONDITIONALLY READY`**

---

## 1. Executive Summary

An independent, production-grade release audit of BEARLINGO Parts 19–22.3 confirms that the **English A1–C2 learning platform (300 lessons, 1,315 exercises across 6 CEFR-oriented levels)** has **zero confirmed P0 Release Blockers** and **zero unresolved P1 functional bugs**:

- **Zero Schema Migration Risk:** Alembic revision head remains unchanged at `i7d1a53b0f64` (identical to current Production `8d1cc11`); zero new migrations, zero deleted files, and zero package dependency modifications (`backend/requirements.txt`, `frontend/package.json` untouched).
- **Automated Verification Green:** Full backend test suite passed **`128/128`** (`pytest -q`, `0` failures/errors); Frontend TypeScript check (`tsc --noEmit`) and production build (`vite build`) passed cleanly (`0` errors, `1.20s`); strict master curriculum validator reported **`0` issues across all 6/6 English levels** (`A1–C2`); full 13-step learner journey Chrome E2E verified end-to-end on Desktop (`1440×900`) and Mobile (`390×844`) with zero cross-account data leakage.
- **Security Posture Solid:** All **87/87** inspected protected routes (`curriculum: 16`, `admin_curriculum: 17`, `admin: 44`, `ai_tutor: 10`) enforce authentication/RBAC (`current_user` / `require_roles`), zero `correct_answer` leakage, zero static XSS/SQLi/hardcoded secret findings, Argon2 hashing, Origin CSRF guard, rate limiting + 50/day AI quota, HSTS/security headers, and `/docs` disabled in Production.
- **Why `CONDITIONALLY READY` (not unconditional `RELEASE READY`):**
  1. **Live External AI Provider Turn (`NOT VERIFIED / BLOCKED` in offline sandbox):** Outbound network access is disabled inside the audit sandbox, so real Gemini/Groq API responses with the new custom lesson-topic conversation prompt could only be verified via mock provider in `pytest` (not counted as live provider PASS).
  2. **Fresh Pre-Release Neon Production Backup & Idempotent Seeding Required:** Production DB has NOT been backed up since Part 18.2; a fresh Neon Branch Snapshot + `pg_dump -Fc` via `DATABASE_URL_UNPOOLED` is mandatory before running `ensure_curriculum_seeded()` on Production.
  3. **Online CVE Dependency Audit (`NOT VERIFIED` in offline sandbox):** `npm audit` / `pip-audit` require online registry access and must run in CI or an online release workstation before release.
  4. **Known Operational Limits:** `SMTP` (email verification / password reset) and Vercel Serverless Cron scheduling remain externally dependent and must be confirmed in Production env settings.

---

## 2. Final Release Verdict

### Verdict: **`CONDITIONALLY READY`**

| Gate Category | Count | Release Impact |
| :--- | :---: | :--- |
| **P0 — Release Blockers** | **0** | None |
| **P1 — High Priority Functional Defects** | **0** *(3 pre-release verification gates required)* | Must complete live AI smoke test, fresh Neon backup, and online dependency audit during the controlled release phase |
| **P2 — Medium Priority (Accepted Backlog)** | **8** | Non-blocking for English A1–C2 release; transparently tracked for post-release sprints |
| **P3 — Low Priority** | **3** | Non-blocking cosmetic / a11y / UX polish |

**Clear Release-Phase Gate Answer:** **YES — eligible to proceed to the separate controlled Release Phase**, strictly contingent on satisfying the 4 pre-release conditions in Section 15 (GitHub CI green, fresh Neon backup, controlled idempotent Production seed, and post-deploy live AI/health smoke checks).

---

## 3. Scope & Methodology

- **Reports Audited Against Actual Code & Runtime:** `PART_19_MASTER_REPORT.md`, `PART_20_MASTER_REPORT.md`, `PART_21_MASTER_REPORT.md`, `PART_22_INDEPENDENT_ACADEMIC_AUDIT.md`, `PART_22_1_CRITICAL_REMEDIATION_REPORT.md`, `PART_22_2_INDEPENDENT_VERIFICATION_REPORT.md`, `PART_22_3_FINAL_REMEDIATION_REPORT.md`.
- **Single-Agent Execution:** One primary Agent; no `/swarm`, no subagents.
- **Databases Used:**
  - Read-only SQL & validator inspection on Local PostgreSQL (`localhost/bearlingo`, `SET TRANSACTION READ ONLY`).
  - Automated `pytest` & Chrome E2E execution strictly against Dedicated Test PostgreSQL (`localhost/bear_test`).
  - **Zero connections to Neon Production, Vercel, or GitHub remote.**
- **Installed Skills Verified, Read (`SKILL.md`), and Applied:**
  - `deployment` (`C:\Users\PC\.gemini\config\skills\deployment\SKILL.md`)
  - `security-review` (`C:\Users\PC\.gemini\config\skills\security-review\SKILL.md`)
  - `code-review` (`C:\Users\PC\.gemini\config\skills\code-review\SKILL.md`)
  - `testing` (`C:\Users\PC\.gemini\config\skills\testing\SKILL.md`)
  - `systematic-debugging` (`C:\Users\PC\.gemini\config\skills\systematic-debugging\SKILL.md`)
  - `using-superpowers` (`C:\Users\PC\.gemini\config\plugins\superpowers\skills\using-superpowers\SKILL.md`)

---

## 4. Git Diff & Change Audit (Phase A)

Verified via `git branch`, `git log -n 3`, `git diff --name-status`, `git status --short`:
- **Branch & Base Commit:** `master` @ `8d1cc11` (`feat(release): complete Parts 16-18.2 multilingual curriculum, AI Tutor, hardening & mobile nav`).
- **Deleted Files:** **0**
- **Dependency Changes (`backend/requirements.txt`, `frontend/package.json`, `package-lock.json`):** **0**
- **Database Schema / Alembic Migration Changes:** **0** (latest migration remains `i7d1a53b0f64_part18_multilingual_ai_tutor.py`; all Parts 19–22.3 content fits existing `JSONB` & `assessment_scope` schema).
- **Modified Tracked Files (`12`):**
  - Backend API/Services: `backend/app/api/ai_tutor.py`, `backend/app/api/curriculum.py`, `backend/app/services/ai_tutor.py`, `backend/app/services/content_validator.py`, `backend/app/services/curriculum.py`, `backend/app/services/curriculum_packs/part16_groups/__init__.py`, `backend/app/services/curriculum_seed.py`.
  - Existing Tests Updated for New Counts: `backend/tests/test_curriculum_part15.py`, `backend/tests/test_part18_2_release_hardening.py`.
  - Frontend: `frontend/src/pages/AiTutor.tsx`, `frontend/src/pages/Curricula.tsx`, `frontend/src/types/curriculum.ts`.
- **Untracked New Files/Directories (`15`):**
  - Curriculum Packs: `backend/app/services/curriculum_packs/part19_en_master/`, `part20_en_b1_b2/`, `part21_en_c1_c2/`.
  - New Test Suites: `test_part19_en_master_curriculum.py`, `test_part20_en_b1_b2_master_curriculum.py`, `test_part21_en_c1_c2_master_curriculum.py`, `test_part22_1_remediation.py`, `test_part22_3_remediation.py`.
  - Audit/Master Reports: `PART_19` through `PART_22_3` markdown files (plus this `PART_22_4` report).
- **API Contract Changes (Strictly Additive & Backward-Compatible):**
  - `GET /api/v1/curriculum/lessons/{id}` adds `navigation` and `curriculum.level_code` (additive).
  - `GET /lessons/{id}`, `/modules/{id}/assessment`, `/units/{id}/assessment`, `/curricula/{id}/final-assessment` now deterministically permute MCQ `options` and `sentence_ordering` `words` per `(exercise_id, user_id, attempt_seed)` (same JSON shape; order-independent grading).
  - `POST /api/v1/ai-tutor/conversations` now accepts sanitized custom lesson topics (`<= 100` chars) when `language_code` or `level_code` is provided, while keeping legacy Part 10 strict allowlist validation intact.
- **Auth/Authz Changes:** Zero weakening of authentication or RBAC guards.

---

## 5. Backend Audit (Phase B)

| Control / Area | Status | Evidence |
| :--- | :---: | :--- |
| Route Auth & RBAC Inventory | **PASS** | `curriculum` (`16/16` `current_user`), `admin_curriculum` (`17/17` `require_roles`), `admin` (`44/44` `require_roles`), `ai_tutor` (`10/10` `current_user`) — `0` unprotected routes across `87` inspected routes. |
| AI Tutor Custom Topic Handoff & Context Binding | **PASS** *(mock provider)* | `validate_conversation_topic()` + `build_system_prompt()` verified in `test_part22_3_remediation.py` (`201 Created`, `lesson_id` verified against published lesson & language, `CEFR C2` + custom topic injected into `system_prompt`, 6 invalid/injection/`>100` topics rejected with `422`). |
| AI Tutor Rate Limiting & Quota | **PASS** | `_reserve_user_quota()` enforces `12` req/min (`ratelimit.limit`) + `50` msg/day per-user quota with in-flight lock (`test_ai_tutor.py`, `test_part18_multilingual_ai_listening.py`). |
| Retry & `attempt_seed` Progression | **PASS** | Verified across Lesson (`prog.attempts_count`), Module (`count(module_id)`), Unit (`count(unit_id)`), and Final Assessment (`count(curriculum_id)` where lesson/unit/module null) in `test_part22_3_remediation.py`. |
| 9-Type Exercise Scoring & Normalization | **PASS** | Unicode NFKC, typographic apostrophes/quotes, outer punctuation, multi-blank `,`/`;`/`/` delimiters, repeated-token `sentence_ordering`, and negative bounds verified (`test_part22_1_remediation.py` + 24-case matrix). |
| Seed Concurrency & Idempotency | **PASS** | `ensure_curriculum_seeded()` uses PostgreSQL transaction-level advisory lock (`test_part18_2_release_hardening.py`); consecutive seed runs produce `0` new inserts and preserve all `378` lesson & `1,655` exercise IDs. |
| Error Handling & Safe Logging | **PASS** | `main.py` middleware catches `OperationalError`/`ProgrammingError`/`Exception`, logs `request_id` + exception internally, returns generic safe Vietnamese messages; `sanitize_ai_output()` redacts configured API keys from AI outputs. |
| Live External AI Provider Turn | **NOT VERIFIED (BLOCKED in sandbox)** | Sandbox blocks outbound network; mocked `_RecordingProvider` PASS is NOT counted as live provider verification. |

---

## 6. Frontend & Learner Journey Audit (Phase C)

Executed full **13-step learner journey** in Headless Chrome against live local FastAPI (`bear_test`) + Vite (`verify_part22_4_learner_journey.mjs`, plus Part 22.3 retry E2E `verify_part22_3_e2e.mjs`):

| Journey Step | Status | Live Evidence |
| :--- | :---: | :--- |
| 1. Register / Real UI Login | **PASS** | Registered fresh user via `/auth/register`, logged in through `/login` UI form (`STEP_01_UI_LOGIN`). |
| 2–5. Language → Level → Curriculum Enroll → Module/Unit → Open Lesson | **PASS** | 7 language buttons rendered (`aria-pressed`), enrolled in `en-c2-rhetoric-precision`, expanded all 5 modules, opened Lesson 50 (`/curricula/lesson/378`). |
| 6–8. Study Content → Complete Exercises (MCQ, `fill_blank`, `sentence_ordering`) → Submit & Review | **PASS** | Mid-attempt reload kept identical MCQ order (`reloadStable=true`); submitted all 3 exercises → `Kết quả: 3/3 (100%)`; submitted `sentence_ordering` chips stayed exact (`chipsStable=true`). |
| 9. Retry Lesson, Module, Unit & Final Assessments | **PASS** | Verified in `verify_part22_3_e2e.mjs`: real `GET 200` fired on retry across Lesson, Module (`2/2` changed), Unit (`1/1` changed), and Final Assessment (`8/8` changed). |
| 10. AI Tutor Handoff | **PASS** *(creation)* / **NOT VERIFIED** *(live LLM)* | Speaking link switched context to `en / C2` (`GET /ai-tutor/status?language_code=en&level_code=C2` `200`), `+ Mới` returned **`201 Created`** (`0` `422` errors). |
| 11–12. Writing Draft Persistence & Progress Continuation | **PASS** | Progress persisted across reload (`Đã hoàn thành (Cao nhất: 100%)`); Writing Draft stored strictly in browser `localStorage` (`bearlingo_writing_draft_u${user.id}_l${lessonId}` — **NOT synced to cloud**), restored verbatim after reload, explicit non-sync & shared-PC `"Xóa bản nháp"` disclosure rendered (`nonSyncShown=true`). |
| 13. Logout & Account Switch Isolation | **PASS** | Clicked `"Đăng xuất"`, logged in as User B via `/login` UI → User B saw empty textarea (`userBDraftEmpty=true`), `Chưa hoàn thành` (`userBNotCompleted=true`), and `0` AI Tutor conversations (`userBAiConvs=0`). |
| Responsive Desktop (`1440×900`) & Mobile (`390×844`) + Basic A11y | **PASS (with 1 P3 note)** | `scrollWidth=390 === innerWidth=390` (`0` overflow), `h1Count=1`, `hasMain=true`, `consoleErrors=[]`; **P3 note (`REL-P3-01`):** mobile layout lacks semantic `<nav>` landmark (`hasNav: false`). |

---

## 7. Academic Content Audit (Phase D)

Verified read-only on `localhost/bearlingo` (`300` English lessons, `1,315` exercises; `6/6` levels pass hardened `validate_master_curriculum()` with **`0` issues**):
- **Verified Strengths:** Clear CEFR A1→C2 progression (30 modules, 60 units, 300 lessons), `0` exact hint leaks (`0/275`), `0` prompt answer leaks (`0/275`, including newly fixed `B2 EX_ID=279`), `0` duplicate prompts, `60/60` writing samples meeting `word_count_target`, `60/60` listening lessons with honest `audio_status="tts_only"`, `audio_source="web_speech_tts"`, `transcript`, `transcript_vi`, `lang_bcp47`, and clear UI TTS warning badge.
- **Explicitly NOT Implemented / NOT Claimed Complete:**
  - Neural / studio multi-speaker listening audio (**DEFERRED**, `AUD-006`).
  - Independent human native-speaker editorial review (**NOT PERFORMED**).
  - Acoustic pronunciation scoring (**NOT IMPLEMENTED**; AI Tutor explicitly returns `pronunciation_evaluated: false` with disclaimer).
  - Automated server-side AI grading of lesson Writing textareas (**NOT IMPLEMENTED**; explicit non-auto-graded notice + manual AI Tutor handoff button).
- **Confirmed Deferred Academic Backlog:** `AUD-006` (audio), `AUD-012` (vocab depth `340` unique + dup `corroborate` in B2), `AUD-013` (C1/C2 reading ~171–233w; B1 FK 11.6), `AUD-014` (T/F polarity skew), `AUD-015` (grammar syllabus gaps), `AUD-018` (`22/60` speaking lessons missing `evaluation_criteria`/`tips`), and `14` legacy non-English starter hint leaks (Parts 15–16 — isolated from English A1–C2 release).

---

## 8. Assessment Integrity & MCQ Randomization Audit (Phase E)

| Check | Status | Verified Evidence |
| :--- | :---: | :--- |
| MCQ Randomization Mechanism | **PASS** | `permute_mcq_options()` uses deterministic SHA-256 RNG over `bearlingo:mcq:v1:{exercise_id}:{user_id}:{attempt_seed}` on a copied payload (never mutates canonical DB). |
| Correct-Answer Mapping After Shuffle | **PASS** | Server grades by normalized option text value (`grade_exercise()`), completely independent of display index. |
| `attempt_seed` Source & Persistence | **PASS** | Computed server-side from persistent DB records (`UserCurriculumLessonProgress.attempts_count` for lessons; `UserExerciseSubmission` counts for Module/Unit/Final assessments). |
| Mid-Attempt Page Reload Stability | **PASS** | Confirmed both in Python (`50/50` deterministic) and live Chrome (`reloadStable=true`): reloading before submitting preserves exact option order. |
| Retry Fresh Permutation Across All 4 Scopes | **PASS** | Verified in Chrome E2E (`verify_part22_3_e2e.mjs`) + `pytest`: Lesson, Module, Unit, and Final Assessment all re-fetch backend endpoints on `"Làm lại bài tập"` (zero stale cached options). |
| Statistical Slot Uniformity (`N = 13,740`) | **PASS** | `[25.44%, 24.97%, 24.82%, 24.77%]`, $\chi^2(3) = 1.514 < 7.815$. |
| 12 Remaining `ratio >= 1.5x` MCQs & Strict-Longest Rates | **PASS WITH P2 NOTE** | All `12` remaining `>=1.5x` items have max ratio **`1.77×`** (`0` items `>= 1.8×`, `0` severe/extreme bias). However, **strict-longest answer rates at B2 (`61.1%`) and C2 (`67.9%`)** remain above uniform `25%` (`REL-P2-01` — mild residual guessing cue for attentive test-takers, documented transparently). |

---

## 9. Security & Privacy Audit (Phase F)

| Security Domain | Status | Evidence |
| :--- | :---: | :--- |
| Auth & Session Cookies | **PASS** | Argon2 password hashing (`argon2-cffi`), opaque DB-backed session tokens, `HttpOnly`, `SameSite`, `Secure` (defaults `True` in `config.py`). |
| Authorization / RBAC / IDOR | **PASS** | `87/87` inspected routes protected; conversations scoped by `AIConversation.user_id == user.id` (`_owned_conversation()`); lesson/submission/progress queries scoped by `user.id`. |
| CSRF & CORS | **PASS** | `main.py:98-112` enforces Origin validation on all state-changing HTTP methods (`POST`/`PUT`/`PATCH`/`DELETE`), rejecting cross-origin requests outside `settings.cors_origins` with `403`; `allow_origins` never `*`. |
| XSS & SQL Injection | **PASS** | Static scan across `frontend/src` found `0` `dangerouslySetInnerHTML`, `0` `.innerHTML`, `0` `eval`/`new Function`. Backend uses SQLAlchemy ORM/bound parameters (`notifications.py` `text()` calls interpolate only hardcoded integer `ADVISORY_LOCK_KEY`). |
| Secrets & Logging Privacy | **PASS** | `0` hardcoded API keys or credentials in code; `0` `VITE_*` secret env vars; AI keys server-side only; `sanitize_ai_output()` scrubs keys; `main.py` logs method/path/status/duration only (no payloads/secrets). |
| Local Storage Privacy | **PASS (P3 note)** | `localStorage` drafts isolated in UI per `user.id`; explicit public-PC `"Xóa bản nháp"` reminder shown (`REL-P3-02`: raw key persists in browser storage after logout unless cleared). |
| Prompt Injection & AI Abuse | **PASS** | System prompt frames user/curriculum/topic text as untrusted data; `validate_conversation_topic()` blocks injection & script patterns (`422`); per-minute (`12`) + daily (`50`) rate limits enforced server-side. |
| Dependency CVE Audit (`npm audit` / `pip-audit`) | **NOT VERIFIED (BLOCKED)** | Offline sandbox blocks advisory registry queries; must run in CI / online release environment prior to Production release. |

---

## 10. Production Configuration Audit (Phase G — Read-Only Inspection)

| Component | Configuration Verified | Status / Known Limit |
| :--- | :--- | :--- |
| **Vercel Config (`vercel.json`)** | Services architecture: `frontend` (`vite`, SPA rewrite `/(.*) -> /index.html`) + `backend` (`fastapi`, `main:app`, `/api/(.*)` rewrite). | **PASS** |
| **GitHub CI (`.github/workflows/ci.yml`)** | Runs PostgreSQL 16 service, `alembic upgrade head` → `downgrade -1` → `upgrade head`, `pytest -v`, and `npm ci && npm run build`. | **PASS** *(must verify green on new commit once pushed)* |
| **Neon Connection & SSL (`config.py`)** | Auto-normalizes `postgres(ql)://` → `postgresql+psycopg://` and enforces `sslmode=require` on `.neon.tech`. Supports separate `DATABASE_URL` (pooled runtime) & `DATABASE_URL_UNPOOLED` (migrations/backups). | **PASS** |
| **Migration Strategy (`main.py`, `config.py`)** | `AUTO_MIGRATE` defaults `False` and is explicitly blocked on Production Serverless (`is_serverless_production`). Schema head `i7d1a53b0f64` unchanged by Parts 19–22.3 → **no Production migration needed**. | **PASS** |
| **Seed Strategy (`curriculum_seed.py`)** | Idempotent in-place upsert with PostgreSQL transaction advisory lock; preserves all existing PKs & user progress. Must run explicitly once against Neon Production after fresh backup. | **READY (pending pre-release backup)** |
| **Backup & Rollback (`docs/BACKUP_AND_RESTORE.md`)** | Documented Neon Branch Snapshot + `pg_dump -Fc` + `scripts.backup_verify` + application-only Vercel rollback policy (no destructive `alembic downgrade`). | **NEEDS FRESH PRE-RELEASE BACKUP** *(no Part 22.4 Production snapshot exists yet)* |
| **Health & Readiness (`api/health.py`)** | `GET /api/v1/health` (liveness `200`) and `GET /api/v1/ready` (`SELECT 1` DB check, `200` / `503`) verified live; `/docs` & `/redoc` disabled when `ENVIRONMENT=production`. | **PASS** |
| **SMTP & Email Flows** | Local `.env` confirms `SMTP_HOST=EMPTY`, `SMTP_USER=EMPTY`, `SMTP_PASSWORD=EMPTY`, `MAIL_FROM=EMPTY`. | **KNOWN LIMIT:** Email verification & forgot-password email delivery unavailable unless SMTP is configured in Production Vercel env vars. |
| **Scheduler / Cron** | `scheduler_enabled = not bool(os.getenv("VERCEL"))` (auto-disabled on Vercel Serverless). | **KNOWN LIMIT:** Scheduled reminders/weekly summaries require Vercel Cron or external worker in Production. |
| **AI Provider Env Vars** | Local `.env` confirms `GEMINI_API_KEY=SET`, `GROQ_API_KEY=SET` (values never printed). Production Vercel env vars not queried during read-only local audit. | **NOT VERIFIED LIVE** *(confirm in Vercel Dashboard & post-deploy smoke test)* |

---

## 11. Independent Test Execution Results (Phase H)

Every result below reflects a **fresh execution on the current codebase** during Part 22.4:

| Check | Command / Script | Target Env | Status | Exact Evidence |
| :--- | :--- | :--- | :---: | :--- |
| Backend Full Suite | `pytest -q` (`backend/`) | `localhost/bear_test` | **PASS** | `128 passed, 0 failed, 0 errors, 1 warning` (`173.19s`) |
| Frontend Typecheck | `npm run typecheck` (`frontend/`) | Local | **PASS** | `tsc --noEmit` (`0` errors) |
| Frontend Production Build | `npm run build` (`frontend/`) | Local | **PASS** | `vite build` (`66` modules, `1.20s`) |
| 13-Step Learner Journey E2E | `verify_part22_4_learner_journey.mjs` | Local FastAPI (`bear_test`) + Vite | **PASS** *(a11y P3 noted)* | All 13 functional steps PASS; `0` console errors; `390×844` `0` overflow; `hasNav=false` logged as `REL-P3-01` |
| Retry & Handoff E2E (Part 22.3) | `verify_part22_3_e2e.mjs` | Local FastAPI (`bear_test`) + Vite | **PASS** | `7/7` PASS (`22s`): AI Tutor `201`, Lesson/Module/Unit/Final retry `GET 200` |
| Master Curriculum Validator | `part22_4_release_audit.py` | `localhost/bearlingo` (read-only) | **PASS** | `6/6` English levels `0` issues (`300L / 1,315Ex`); totals `(7,41,41,106,136,378,1655)` |
| Seed Idempotency & Concurrency | `test_part18_2_release_hardening.py` + `test_part22_1_remediation.py` | `localhost/bear_test` | **PASS** | Included in `128/128` pytest PASS |
| Static Security & RBAC Scan | `part22_4_release_audit.py` + router audit | Codebase | **PASS** | `87/87` routes protected; `0` XSS/SQLi/hardcoded secret issues |
| Live External AI Provider Smoke | Real Gemini/Groq HTTP call | Offline sandbox | **NOT VERIFIED / BLOCKED** | Blocked by sandbox network isolation; must run outside sandbox before/after deploy |
| Online Dependency CVE Audit | `npm audit` / `pip-audit` | Offline sandbox | **NOT VERIFIED / BLOCKED** | Requires online registry; run in GitHub CI / online workstation |

---

## 12. Defect Register (Remaining Findings Only)

*(Zero P0 Release Blockers and zero P1 functional defects remain in English A1–C2.)*

| ID | Sev. | Description | Evidence | Repro / Scope | Affected Files | Recommended Fix | Release Impact |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **`REL-GATE-01`** | **Pre-Release Gate** | Live external AI provider (Gemini/Groq) turn not verified end-to-end with new custom lesson topic prompt | Offline sandbox returns `503` on outbound LLM call | Run live conversation handoff with real API keys outside sandbox | `backend/app/api/ai_tutor.py`, `services/ai_tutor.py` | Execute 1 live smoke test on staging/production right after deploy | Required verification gate |
| **`REL-GATE-02`** | **Pre-Release Gate** | No fresh Production DB backup snapshot post-Part 18.2 | Last Neon snapshot predates Parts 19–22.3 | Create Neon Branch Snapshot + `pg_dump -Fc` before Production seed | Neon Production DB | Execute backup + `pg_restore --list` before seeding | Mandatory before Production seed |
| **`REL-GATE-03`** | **Pre-Release Gate** | Online CVE dependency audit (`npm audit`/`pip-audit`) not executed in offline sandbox | Sandbox has no registry network | Run `npm audit --omit=dev` & `pip-audit` online | `frontend/package-lock.json`, `backend/requirements.txt` | Run in CI or online workstation prior to release | Required security hygiene gate |
| **`REL-P2-01`** | **P2** | Elevated strict-longest MCQ rates at B2 (`61.1%`) & C2 (`67.9%`) | 687-MCQ audit (`max ratio = 1.77×`, `0` severe bias) | Compare option lengths on B2/C2 MCQs | `part20_en_b1_b2/`, `part21_en_c1_c2/` | Gradually tighten distractor length parity in future editorial pass | Non-blocking |
| **`REL-P2-02`** | **P2** | `22/60` speaking activities lack `evaluation_criteria`/`tips` (`AUD-018`) | DB check: `has_guidance=38/60` | Inspect B2–C2 speaking JSONB | `part20_en_b1_b2/`, `part21_en_c1_c2/` | Add structured rubrics & tips to remaining 22 speaking lessons | Non-blocking |
| **`REL-P2-03`** | **P2** | Deferred Part 22 academic depth items (`AUD-006` audio, `AUD-012` vocab, `AUD-013` reading length, `AUD-014` T/F balance, `AUD-015` grammar gaps) | Verified in Part 22 & Part 22.2–22.3 | Full English A1–C2 catalog | `part19..21` packs | Address in planned Audio & Content Enrichment sprints | Non-blocking |
| **`REL-P2-04`** | **P2** | 14 legacy non-English starter hint leaks (Parts 15–16) | Flagged by language-agnostic validator on non-EN packs | `ko/de/zh/fr/es` starter curricula | `part16_groups/` | Fix during Parts 23+ non-English upgrades | Out of EN A1–C2 scope |
| **`REL-P3-01`** | **P3** | Missing semantic `<nav>` landmark on mobile `390×844` layout | Chrome E2E: `hasNav: false` (`h1=1`, `hasMain=true`, `0` overflow) | Open any protected page at `390×844` | `frontend/src/layouts/Layouts.tsx` | Wrap mobile nav bar in `<nav aria-label="Điều hướng chính">` | Cosmetic / A11y polish |
| **`REL-P3-02`** | **P3** | `localStorage` Writing Draft keys remain on disk after logout | Chrome E2E: `lsKeysAfterLogoutCount=1` (UI isolated by `user.id`) | Save draft, click Logout, inspect DevTools `localStorage` | `frontend/src/layouts/Layouts.tsx`, `Curricula.tsx` | Keep explicit public-PC warning; optionally add clear-on-logout opt-in | Low privacy hardening |
| **`REL-P3-03`** | **P3** | `listening.recommended_rates` metadata unused by UI `<select>` | `Curricula.tsx` uses fixed `0.75/0.9/1.0x` options | Open B1–C2 listening lesson | `frontend/src/pages/Curricula.tsx` | Optionally bind presets to `recommended_rates` | Cosmetic |

---

## 13. Part 22 Traceability Matrix (Original IDs Preserved)

| Orig. ID | Original Part 22 Finding | Orig. Sev. | Final Audit Status |
| :--- | :--- | :---: | :---: |
| `AUD-001` | MCQ 99.71% index-0 + no shuffle | P0 | **VERIFIED FIXED** (backend + UI retries) |
| `AUD-002` | `sentence_ordering` 100% `rot1` + period cue | P0 | **VERIFIED FIXED** (DB + API + 3-word rule + stable UI chips) |
| `AUD-003` | `fill_blank` exact hint leaks (10 actual) | P0 | **VERIFIED FIXED** (`0/275`) |
| `AUD-004` | Prompt answer leaks (`1447` + `1603, 1626, 279`) | P0 | **VERIFIED FIXED** (`0/275`) |
| `AUD-005` | Severe MCQ length bias | P1 | **VERIFIED FIXED** (`0` severe, max `1.77×`; B2/C2 strict-longest noted as `REL-P2-01`) |
| `AUD-006` | Listening studio/Neural audio + 14 A1/A2 metadata | P1 | **PARTIALLY FIXED / DEFERRED** (metadata `60/60` FIXED; studio/Neural audio DEFERRED) |
| `AUD-007` | Writing draft persistence + AI Tutor query handoff | P1 | **VERIFIED FIXED** (localStorage isolation/notice + `201` custom-topic conversation handoff) |
| `AUD-008` | 28 writing samples below `word_count_target` | P1 | **VERIFIED FIXED** (`0/60` below target) |
| `AUD-009` | 8 specific item/letter-count/blank defects | P1 | **VERIFIED FIXED** (`8/8`) |
| `AUD-010` | `_norm_text()` curly quotes/punct/multi-blank | P1 | **VERIFIED FIXED** (`24/24` scoring matrix) |
| `AUD-011` | Unrendered `vocabulary_highlights`/`context`/`audio_note` | P1 | **VERIFIED FIXED** |
| `AUD-012` | Vocab volume (`340` unique) + B2 dup `corroborate` | P2 | **DEFERRED** |
| `AUD-013` | B1 reading FK 11.6 + short C1/C2 passages | P2 | **DEFERRED** |
| `AUD-014` | True/False polarity skew | P2 | **NOT FIXED / DEFERRED** |
| `AUD-015` | Grammar syllabus gaps | P2 | **NOT FIXED / DEFERRED** |
| `AUD-016` | C2 title typo `"a Evasive"` (`id=367`) | P2 | **VERIFIED FIXED** |
| `AUD-017` | 11 dev-slug / `"Part 18"` / backtick leaks | P2 | **VERIFIED FIXED** (`0`) |
| `AUD-018` | Metadata/display polish (`matching`, `lacuna`, speaking rubrics) | P3 | **PARTIALLY FIXED** (`matching`/`lacuna` FIXED; `22/60` speaking rubrics DEFERRED) |

---

## 14. Outstanding Risks

1. **Production Seed Timing Window:** Running `ensure_curriculum_seeded()` upgrades existing English A1–C2 rows in-place (preserving legacy lesson PKs and user progress) and adds new lessons/exercises; if executed without a fresh Neon snapshot first, rollback of content edits would be harder.
2. **External AI Provider Live Response Format:** Custom lesson topics in Vietnamese/English have been verified in `system_prompt` via mock provider, but live Gemini/Groq behavior should be verified with 1 real turn post-deploy.
3. **Production SMTP / Cron:** If `SMTP_HOST` remains unconfigured on Vercel Production, forgot-password emails will not deliver (must remain transparently documented to operators).
4. **No Native-Speaker Editorial Sign-off:** Content has passed automated and AI-assisted reviews only.

---

## 15. Deployment Readiness Checklist (For Separate Approved Release Phase)

Execute strictly in this order **only after explicit user approval**:

- [ ] **1. Pre-Commit Review & Hygiene:** Review `git diff` / `git status` (confirm zero `.env`, zero credentials, zero scratch/temp files), decide whether `PART_*.md` reports should be committed or placed under `docs/`.
- [ ] **2. Online Dependency CVE Check:** Run `npm audit --omit=dev` (frontend) and `pip-audit` (backend) on an online machine/CI.
- [ ] **3. Commit & Push to `origin/master`:** Push clean release commit and verify **GitHub Actions CI (`ci.yml`)** passes both `backend` (Postgres 16 + Alembic upgrade/downgrade/upgrade + `pytest -v`) and `frontend` (`npm ci && npm run build`).
- [ ] **4. Fresh Neon Production Backup (MANDATORY):**
  - Create a named Neon Branch Snapshot (e.g. `pre-en-a1-c2-release-2026-12-30`).
  - Run `pg_dump "$DATABASE_URL_UNPOOLED" -Fc -f bearlingo_pre_part22_4.dump` and verify integrity via `pg_restore --list`.
- [ ] **5. Verify Production Schema & Env Vars:** Confirm Neon Production `alembic_version == i7d1a53b0f64` (no migration required), `AUTO_MIGRATE=false`, `ENVIRONMENT=production`, `COOKIE_SECURE=true`, `GEMINI_API_KEY` / `GROQ_API_KEY` set.
- [ ] **6. Idempotent Production Curriculum Seed:** Run `ensure_curriculum_seeded(db)` once against Neon Production (`DATABASE_URL_UNPOOLED`), confirm counts `(7, 41, 41, 106, 136, 378, 1655)` and `0` duplicates, and run `python -m scripts.backup_verify`.
- [ ] **7. Vercel Deployment & Post-Deploy Smoke Tests:**
  - Verify Vercel deployed the exact pushed `master` commit.
  - Probe `GET /api/v1/health` (`200`), `GET /api/v1/ready` (`200`, `database: ok`), `/docs` (`404` in production).
  - Using a dedicated QA account (never another user's data): test login, English A1–C2 catalog (`50` lessons/level), Lesson submit & retry, Final Assessment retry, and **1 live AI Tutor custom-topic conversation turn** with real Gemini/Groq credentials.

---

## 16. Rollback Plan

1. **Application Regression (Frontend or Backend API bug):**
   - Trigger **instant application-only rollback** on Vercel to the previous `READY` deployment (`8d1cc11`).
   - **Database Compatibility Guarantee:** Because Parts 19–22.3 introduced **zero Alembic schema migrations**, the previous Production app (`8d1cc11`) remains 100% schema-compatible with `i7d1a53b0f64`.
   - **NEVER run `alembic downgrade` on Production** (destructive per `docs/BACKUP_AND_RESTORE.md`).
2. **Content / Seeding Data Anomaly:**
   - Restore the pre-release Neon Branch Snapshot (instant point-in-time branch promotion) OR restore `bearlingo_pre_part22_4.dump` to a verified clean DB via `pg_restore` and validate with `python -m scripts.backup_verify`.

---

## 17. Final Recommendation

**Verdict: `CONDITIONALLY READY`**

BEARLINGO English A1–C2 (`300 lessons / 1,315 exercises`) has passed all automated backend (`128/128`), frontend build, strict validator (`0` issues across all 6 levels), security/RBAC (`87/87` routes), and full 13-step learner journey browser checks with **zero P0 Release Blockers and zero unresolved P1 functional bugs**.

**Recommendation:** Proceed to the **separate controlled Release Phase** upon explicit user approval, executing the checklist in Section 15 (CI verification → fresh Neon backup → idempotent Production seed → Vercel deployment → live AI provider & health smoke test).
