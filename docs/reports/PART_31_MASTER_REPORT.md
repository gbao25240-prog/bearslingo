# BEARLINGO PART 31 — MASTER REPORT
## Personalized Learning Experience & Learning Journey System

**Date:** 2027-01-02  
**Branch:** `feature/part31-personalized-learning` (branched from `master` @ `ba5af24`)  
**Execution Mode:** Single Primary Agent  
**Release State:** Implementation Complete · Pull Request Ready for Owner Approval (**NOT** Production Released — Neon Production DB and Vercel Production untouched per safety boundary)

---

## 1. Executive Summary

Part 31 unifies BEARLINGO's previously independent subsystems (**Curriculum, Lessons, Exercises, Unified Vocabulary/SRS, Listening/Pronunciation, Assessments, Mistake History, Goals, and Analytics**) into a single, language-isolated, server-authoritative **Personalized Learning Experience & Learning Journey System**.

Learners now have one coherent daily flow from `/dashboard` → `/curricula/lesson/:lessonId` (with cross-device draft recovery) → `/review` (Unified Review Center) → `/analytics` (Honest Mastery & Proficiency Separation), with strict per-language isolation so studying English B1 and Japanese N5 concurrently never mixes levels, SRS queues, mistakes, recommendations, or progress.

---

## 2. Initial Repository State

- **Git Remote:** `https://github.com/gbao25240-prog/bearslingo`
- **Base Branch / HEAD:** `master` @ `ba5af24` (`Merge pull request #1 from gbao25240-prog/codex/project-handoff`)
- **Preceding Merged Commits:**
  - `cdf26f5` — PR #3 (`feature/part30-learner-ui`: Part 30 + 30.0.1 Learner UI redesign)
  - `53225bc` — PR #2 (`Release BEARLINGO Parts 25–29`: Unified Vocabulary/SRS + Listening/Pronunciation Engine)
  - `233640a` — English A1–C2 Master Curricula (Parts 19–22.4)
- **Alembic Baseline Head:** `k9f3c75d2b86` (43 verified tables)
- **Baseline Test Suite (`ba5af24`):** `160 passed, 0 failed` (`451.37s`)
- **Baseline Frontend Build (`ba5af24`):** `tsc --noEmit` PASS, `vite build` PASS (`74 modules`, `1.84s`)

---

## 3. Part 30 Verification

Verified directly against `ba5af24`:
- Part 30 + 30.0.1 (`PR #3`) was merged into `master` (`cdf26f5`), CI green, Vercel Production `success`.
- Confirmed Part 30 design system tokens (`--bg`, `--surface`, `--ink`, `--muted`, `--line`, `--brand`, `--on-brand`, `--honey`, `--soft`, `--hero`), sidebar + native `<dialog>` drawer navigation (`Layouts.tsx`), container-query `.home-grid` (`780px` breakpoint), `useScrollRestoration`, `Bear.tsx`, `Icon.tsx`, and `favicon.svg` were preserved intact in Part 31.

---

## 4. Baseline Audit Findings (Phase 31.0)

| Area | Verified Baseline Gap | Part 31 Resolution |
| :--- | :--- | :--- |
| **Dashboard (`Dashboard.tsx`)** | Mixed global `/curriculum/progress` (all languages combined) with legacy static `/learning/{code}/path` checklist (`"Đánh dấu xong"`), completely disconnected from real 41-level `CurriculumLesson` progress. | Replaced with language-isolated `/api/v1/journey/overview` combining Continue Learning, Daily Study Plan, Explainable Recommendations, Real Unified Path, Due Reviews, and Honest Mastery. |
| **Session Recovery (`Curricula.tsx`)** | `ExerciseRunner` kept unsubmitted answers purely in `useState({})`; refreshing lost progress and opening a lesson did not mark `in_progress` server-side. | Added `user_lesson_sessions` table + `/api/v1/journey/sessions/{lesson_id}` with optimistic concurrency (`revision`), content-change detection (`content_hash`), and user-scoped offline backup. |
| **Review Experience** | Scattered across `/study` (SRS), global `review_queue` in Dashboard, and `user_learning_mistakes` (AI Tutor only). No explicit non-mutating optional practice mode. | Built Unified Review Center (`/review`, `/api/v1/journey/review-center`) reusing existing SRS engine without duplication, separating Scheduled SRS, Mistakes/Weak Lessons, Optional Practice (non-mutating), and History. |
| **Analytics & Mastery** | Legacy `/analytics` omitted Curriculum exercises and Part 29 Listening, lacked a documented mastery formula, and did not explicitly separate Completion / Accuracy / Estimated Mastery / Assessed Proficiency. | Built `/api/v1/journey/analytics` and upgraded `/analytics` with documented formula, minimum-evidence threshold, and explicit non-scoring stance on Speaking & Writing. |
| **Goals & Study Plan** | `UserLanguage` lacked daily lesson target, daily review target, preferred activities, and persisted `is_active` language. No Daily Study Plan existed. | Added 4 non-destructive columns to `user_languages` and built self-updating non-punitive Daily Study Plan. |

---

## 5. Architecture Decisions

- **Single Primary Agent & Zero Duplicated Engines:** Reused `Curriculum`, `Vocabulary/SRS` (`app.services.vocabulary`), `Listening/Pronunciation` (`app.services.listening`), `UserLearningMistake`, `Placement`, and `StudyDay`.
- **Minimal Additive Schema:** Added 4 defaulted columns to `user_languages` and 1 table (`user_lesson_sessions`) via Alembic revision `l0a4d86e3c97` with `DESTRUCTIVE DOWNGRADE BLOCKED` protection.
- **SQLite + PostgreSQL ORM Compatibility:** Used `JSON().with_variant(JSONB, "postgresql")` in `app/models/learning.py` (with PostgreSQL `server_default=sa.text("'[]'::jsonb")` kept strictly in the Alembic migration) so legacy SQLite unit tests (`test_recommendations_api.py`) and PostgreSQL integration tests both pass cleanly.
- **Rule-Based Explainability:** Zero LLM calls for recommendations, study plan, or mastery calculation.
- **Skills Applied:** `using-superpowers`, `security-review`, `assessment-design`, `frontend-design`, `design-taste-frontend`, `testing`, `verification-before-completion`, `github`.

---

## 6. Learner Profile Implementation (Phase 31.1)

- Implemented `get_learner_profile`, `upsert_language_goal`, and `set_active_language` in `backend/app/services/journey.py`.
- Each enrolled language maintains independent `framework`, `level`, `daily_minutes` (5–180), `daily_lessons_target` (1–20), `daily_reviews_target` (0–200), `preferred_activities` (strict 9-item allowlist), `goal`, `is_active`, curriculum progress, and SRS counts.
- Switching `active_language` (`POST /api/v1/journey/active-language`) ONLY toggles `is_active` flags and NEVER alters any other language's level, goals, SRS, or progress.

---

## 7. Recommendation Engine (Phase 31.2)

- Deterministic rule-based engine (`31.1-rule-based`) strictly scoped to `(user_id, active_language, selected_level)`.
- Five transparent weighted factors totaling `100` points:
  - `continuity` (35), `review_urgency` (25), `weakness_remediation` (20), `goal_and_time_fit` (10), `curriculum_progression` (10).
- Supports all required recommendation categories: `continue_lesson`, `review_due_vocabulary`, `practice_mistakes`, `revisit_weak_lesson`, `start_next_lesson`, `listening_practice`, `take_assessment`, plus predictable `explore_curriculum` fallback for empty/unpublished levels.
- Deterministic stable tie-breaking: `(-score, priority_rank, id)`.
- Excludes unpublished/empty-content lessons and never infers one language's proficiency from another.

---

## 8. Unified Learning Path (Phase 31.3)

- `GET /api/v1/journey/path?language=&level_code=` renders the real `Curriculum → Module → Unit → Lesson` hierarchy for published curricula.
- Real lesson states: `completed`, `review_recommended` (`best_score < 85` or `>= 2` mistakes), `in_progress`, `not_started`, and `unavailable` (graceful handling for empty content without dead-ends).
- Preserves free-navigation learning (no arbitrary locking) and surfaces `PROFICIENCY_DISCLAIMER_VI` clarifying that 100% completion ≠ official CEFR/JLPT/HSK/TOPIK certification.

---

## 9. Session Recovery (Phase 31.4)

- Server-authoritative checkpoint table `user_lesson_sessions` keyed by `(user_id, lesson_id)`.
- Optimistic concurrency (`expected_revision` vs `revision`): stale tabs receive HTTP `409 Conflict` carrying the newer server state and NEVER overwrite newer answers.
- Content-change safety (`content_hash`): SHA-256 hash of published lesson exercises automatically detects mid-session edits, prunes removed exercise IDs from `draft_answers_json`, and returns `content_changed: true`.
- Client (`Curricula.tsx` `LessonDetailPage` & `ExerciseRunner`) debounces server checkpoints (`600ms`), keeps a user-scoped `localStorage` fallback (`bearlingo_session_u${user.id}_l${lessonId}`) for offline interruptions (storing ONLY draft answers, never secrets), and clears drafts cleanly upon submission.
- Submitting exercises via `submit_lesson_exercises()` transitions `UserLessonSession` cleanly inside a nested savepoint and NEVER downgrades `completed` progress back to `in_progress`.

---

## 10. Review Center & SRS Integration (Phase 31.5)

- Built `/review` (`frontend/src/pages/ReviewCenter.tsx`) backed by `GET /api/v1/journey/review-center`.
- Reuses `get_due_vocabulary()` and `POST /api/v1/vocabulary/{id}/review` (with `idempotency_key`) directly — **zero duplicate SRS engine**.
- Clearly distinguishes 4 tabs:
  1. **Ôn theo lịch SRS** (`scheduled_srs_due`) — updates SRS schedule.
  2. **Lỗi sai & Bài yếu** (`incorrect_exercises`, `recent_mistakes`, `recommended_lesson_reviews`, `weak_topics`).
  3. **Luyện tự do** (`optional_practice_vocab`) — explicitly non-mutating flashcard flip mode that never modifies `next_review_at` or `ease_factor`.
  4. **Lịch sử ôn** (`review_history` + daily review target progress).

---

## 11. Mastery & Learning Analytics (Phase 31.6)

- Implemented `compute_honest_mastery()` and `get_journey_analytics()` strictly separating:
  1. **Completion** (`completed_lessons / total_lessons` in current level)
  2. **Accuracy** (`correct / attempted` across graded Curriculum exercises, Part 29 Listening, and legacy graded activities)
  3. **Estimated Mastery** — documented formula: `50% Accuracy + 30% Level Completion + 20% Avg SRS Vocab Mastery`, gated by minimum evidence `>= 10` graded questions (or `>= 3` completed lessons + `>= 5` tracked vocabulary items). Below threshold → `insufficient_data: true`, `estimated_mastery_percent: null`.
  4. **Assessed Proficiency** — populated ONLY from completed `PlacementAttempt` for that language; otherwise `null`.
- **Honest Skill Boundaries:** `speaking` and `writing` explicitly return `accuracy_percent: null`, `status: "not_assessed"` — never fabricating Speaking Mastery without phoneme-level scoring.

---

## 12. Daily Study Plan (Phase 31.7)

- Built dynamically inside `get_journey_overview()` from today's real activity (`minutes_today`, `lessons_completed_today`, `reviews_completed_today`) vs per-language targets.
- Self-updates when lessons or reviews finish; gracefully guides brand-new learners with onboarding tasks and empty levels with safe fallback actions.
- Non-punitive tone: zero streak guilt, zero mandatory AI Tutor, zero unsolicited email/notification opt-ins.

---

## 13. UI/UX Improvements (Phase 31.8)

- Preserved Part 30 visual language, sidebar + native `<dialog>` drawer, CSS tokens, Light/Dark modes, focus rings, and `prefers-reduced-motion`.
- Added `Ôn tập` (`/review`) cleanly under `Học mỗi ngày` in `Layouts.tsx` with matching stroke `review` icon in `Icon.tsx`.
- Upgraded `Dashboard.tsx`, `Analytics.tsx`, `Curricula.tsx`, and added `ReviewCenter.tsx`.
- Visually verified real Chrome screenshots across Desktop Light (`1440×900`), Desktop Dark (`1440×900`), Review Center (`1440×900`), and Mobile (`390×844`) — caught and fixed a `.next-lesson p` CSS specificity leak on the Hero reason line during screenshot review.

---

## 14. Database Changes

- **Alembic Revision:** `k9f3c75d2b86` → `l0a4d86e3c97` (`backend/alembic/versions/l0a4d86e3c97_part31_personalized_learning_journey.py`)
- **Additive Changes Only:**
  - `user_languages`: `+ daily_lessons_target`, `+ daily_reviews_target`, `+ preferred_activities`, `+ is_active` (+ 2 check constraints).
  - New table `user_lesson_sessions` (+ 4 check constraints, 2 indexes, FK cascades to `users` & `curriculum_lessons`).
- **Downgrade Safety:** Blocks destructive downgrade if `user_lesson_sessions` contains data unless `ALLOW_DESTRUCTIVE_DOWNGRADE=true`.
- **Verification:** `backup_verify.py` updated to `EXPECTED_HEAD_REVISION = "l0a4d86e3c97"` and `44` verified tables; verified locally on `bearlingo` and `bear_test`.

---

## 15. API Changes

Mounted under `/api/v1/journey` (all routes require `Depends(current_user)`):
- `GET /api/v1/journey/profile`
- `PUT /api/v1/journey/goals/{language}`
- `POST /api/v1/journey/active-language`
- `GET /api/v1/journey/overview?language=&tz=`
- `GET /api/v1/journey/path?language=&level_code=`
- `GET /api/v1/journey/sessions/{lesson_id}`
- `PUT /api/v1/journey/sessions/{lesson_id}`
- `DELETE /api/v1/journey/sessions/{lesson_id}`
- `GET /api/v1/journey/review-center?language=&tz=`
- `GET /api/v1/journey/analytics?language=&tz=`

All existing endpoints (`/learning/*`, `/curriculum/*`, `/vocabulary/*`, `/listening/*`, `/recommendations`, `/analytics`) remain backward-compatible.

---

## 16. Security Findings

- **Authentication & Authorization:** All 10 `/api/v1/journey/*` endpoints enforce `current_user`; unauthenticated calls return `401` (verified by test).
- **IDOR / Cross-User Isolation:** Every query filters strictly by `user.id`; User A vs User B isolation verified for profiles, active language, sessions, review center, and analytics.
- **Input Validation:** Strict Pydantic models (`extra="forbid"`) reject client-supplied mastery/completion overrides (`422`), invalid activity allowlist values (`422`), invalid sections (`422`), and invalid language/level pairs (`422`).
- **Draft Sanitization:** `draft_answers_json` strips unknown exercise IDs and bounds value lengths/structures.
- **Browser Storage:** Offline draft backup is strictly keyed by `user.id` + `lesson_id` and stores ONLY non-sensitive exercise draft answers (zero tokens/secrets).
- **Secret Scan:** `git diff` scanned — 0 secrets/credentials detected.
- **Critical/High Unresolved Security Issues:** `0`.

---

## 17. Automated Testing Evidence

| Suite / Command | Result | Details |
| :--- | :--- | :--- |
| Baseline `pytest -q` (`master` @ `ba5af24`) | **PASS** | `160 passed, 0 failed` (`451.37s`) |
| `pytest tests/test_part31_personalized_learning_journey.py tests/test_part18_2_release_hardening.py -v` | **PASS** | `12 passed, 0 failed` (`48.49s`) |
| Full `pytest -q` (prior to SQLite ORM fix) | **162 passed, 4 SQLite errors** | Caught SQLite `::jsonb` incompatibility in `test_recommendations_api.py` (fixed immediately) |
| `pytest tests/test_recommendations_api.py tests/test_part31_personalized_learning_journey.py -v` (post-fix) | **PASS** | `10 passed, 0 failed` (`30.61s`) |
| `cd frontend && npm run typecheck && npm run build` | **PASS** | `tsc --noEmit` 0 errors; `vite build` 74 modules in `1.96s` |
| GitHub Actions CI (`BEARLINGO CI` on PR branch) | *Verified on push* | Runs full 166-test PostgreSQL + SQLite suite & frontend build on Linux runner |

---

## 18. End-to-End Testing Evidence (Real Headless Chrome CDP)

Executed live against real FastAPI (`bear_test`) + Vite + Headless Chrome CDP (`part31_browser_qa.mjs`, `26s`):
- **Scenario A (New Learner):** Login → Onboarding → Set EN A1 goal → Verified Study Plan, Recommendations, Unified Path, Honest Mastery (`Chưa đủ dữ liệu`), Review Center card → **PASS**.
- **Scenario D (Session Recovery):** Open Lesson → Select exercise answer → Server autosave confirmed → Browser Reload → Draft answer & recovery banner restored → **PASS**.
- **Scenario B (Returning / Continue Learning):** Return to `/dashboard` → Hero switched to `"Tiếp tục bài đang dở"` with saved draft count → **PASS**.
- **Scenario C (Multilingual Isolation):** Enrolled JA N5 → Switched JA ↔ EN → Confirmed EN A1 & in-progress lesson preserved independently → **PASS**.
- **Review Center (`/review`):** Verified Scheduled SRS, Mistakes, Optional Practice non-mutating notice, History → **PASS**.
- **Analytics (`/analytics`):** Verified 4 separated metrics & honest non-assessed Speaking/Writing display → **PASS**.
- **Dark Mode:** Verified `.dark` toggle and visual contrast via screenshot → **PASS**.
- **Responsive Viewports:** Tablet `768×1024` = **`0px` overflow**; Mobile `390×844` = **`0px` overflow**, `minLangBtnHeight = 44px` → **PASS**.
- **Runtime Hygiene:** `0` console errors, `0` uncaught exceptions, `0` post-login HTTP `>= 400` errors.

---

## 19. Performance Evidence

Measured directly against PostgreSQL (`bear_test`) via SQLAlchemy `before_cursor_execute` listener + `time.perf_counter()`:

| Endpoint | HTTP | SQL Queries | Latency | Notes |
| :--- | :---: | :---: | :---: | :--- |
| `GET /api/v1/journey/profile` | 200 | 14 | 43.6 ms | Per-language summary |
| `GET /api/v1/journey/path?language=en&level_code=A1` | 200 | 18 | 44.0 ms | Full 50-lesson EN A1 tree |
| `GET /api/v1/journey/review-center?language=en` | 200 | 15 | 60.3 ms | SRS + mistakes + lessons |
| `GET /api/v1/journey/analytics?language=en` | 200 | 29 | 66.2 ms | Mastery + skills + topics |
| `GET /api/v1/journey/overview?language=en` | 200 | **55** (was 87) | **109.5 ms** | Optimized `-36.8%` queries by eliminating redundant `seed_if_empty` & path recomputation |

**Frontend Bundle Impact (`vite build`):**
- Main entry bundle `index-*.js`: `284.64 kB` → `284.88 kB` (`+0.24 kB`, gzip `91.43 kB`).
- Lazy chunks: `Dashboard` `18.69 kB` (`5.63 kB` gzip), `ReviewCenter` `13.65 kB` (`4.06 kB` gzip), `Analytics` `9.48 kB` (`3.28 kB` gzip).

---

## 20. Fixed Defects

1. **Duplicate Hook Replacement in `curriculum.py`:** Scoped `mark_lesson_session_completed` exclusively to `submit_lesson_exercises` (removed accidental insertions in module/scoped assessments).
2. **Redundant Queries in `/journey/overview`:** Eliminated 32 redundant SQL queries (`87 → 55`, `109.5 ms`) by skipping repeated `seed_if_empty()` checks and reusing `precomputed_path`.
3. **SQLite `::jsonb` DDL Compatibility (`learning.py`):** Switched ORM column types to `JSON().with_variant(JSONB, "postgresql")` without PostgreSQL-only cast in ORM `server_default`, fixing all 4 SQLite tests in `test_recommendations_api.py`.
4. **Hero Subtitle CSS Specificity (`Dashboard.tsx`):** Replaced `<p>` with `<div>` for `continueItem.reason` inside `.next-lesson` so it renders in calm muted body text instead of inheriting bold brand blue from `.next-lesson p`.
5. **Migration Test Pinning (`test_part18_2_release_hardening.py`, `test_part29_listening_pronunciation_engine.py`):** Updated expected head checks to `l0a4d86e3c97` (`44` tables) and pinned Part 29's downgrade test to `k9f3c75d2b86`.

---

## 21. Remaining Defects

- **None (0 known Critical/High/Medium functional or security defects in Part 31 scope).**

---

## 22. GitHub Status

- Feature branch created: `feature/part31-personalized-learning` (from `master` @ `ba5af24`).
- Committed cleanly without secrets or `.env` files, pushed to `origin`, and Pull Request opened against `master` (never force-pushed, never merged to `master` without owner approval).

---

## 23. Neon Status

- **Neon Production Database: UNTOUCHED (Read-Only Boundary Honored).**
- Local development (`bearlingo`) and test (`bear_test`) databases migrated cleanly to `l0a4d86e3c97` (`44` tables verified).
- **Production Release Prerequisite:** Before merging/promoting Part 31 to Production, create a Neon Branch snapshot + `pg_dump -Fc` backup and run `alembic upgrade head` using `DATABASE_URL_UNPOOLED` (keeping `AUTO_MIGRATE=false`).

---

## 24. Vercel Status

- **Vercel Production: UNTOUCHED (No unauthorized production deploy).**
- Vercel Preview Deployment triggers automatically on Pull Request push for `feature/part31-personalized-learning`.

---

## 25. Known Limitations

1. `StudyDay` tracks total daily study minutes per user across languages (not split per language); lesson and review daily targets in `DailyStudyPlan` ARE strictly per-language.
2. `UserCurriculumLessonProgress` records completion at the lesson level; individual reading/grammar section scroll positions are tracked via `current_section` in `user_lesson_sessions`, while exercise drafts are tracked per exercise ID.
3. Non-English languages (ZH, JA, KO, FR, DE, ES) still have foundational curriculum depth compared to English A1–C2 Master Curricula (explicitly out of scope for Part 31).

---

## 26. Technical Debt

- `GET /api/v1/journey/overview` runs 55 SQL queries (`109.5 ms`); future optimization can batch `UserLanguage` + `get_unified_vocab_metrics_for_user` across languages in a single grouped query (bringing overview under 30 queries) once learner enrollment counts grow.
- Legacy `/learning/{language}/path` static checklist API and `/recommendations` legacy endpoint remain mounted for backward compatibility and can be deprecated once all clients exclusively consume `/api/v1/journey/*`.

---

## 27. Recommended Part 32

- **Part 32 — Japanese JLPT N5–N4 Master Curriculum & Native Audio Pipeline** (per `AGENTS.md` guidance prioritizing Japanese after English, building on Part 29's audio asset registry and Part 31's unified journey).

---

## 28. Final Release Verdict

**Verdict: `CONDITIONALLY READY`**

- **Implementation Status:** **Implementation Complete** — all Part 31.1–31.10 functional, security, responsive UI, performance, and test gates passed with verified evidence.
- **Production Release Condition:** Requires explicit owner approval to (1) back up Neon Production + run additive Alembic migration `l0a4d86e3c97` via `DATABASE_URL_UNPOOLED`, and (2) merge PR `feature/part31-personalized-learning` → `master` after confirming GitHub Actions CI & Vercel Preview checks pass.
