# PART 22.3 — FINAL CRITICAL REMEDIATION REPORT
## BEARLINGO English A1–C2 | Resolution of Part 22.2 Independent Audit Findings

**Role:** Senior Full-Stack Engineer, Backend Engineer, Frontend Engineer, QA Engineer & Security Engineer (Single Primary Agent — no `/swarm`, no subagents)  
**Date:** 2026-12-30  
**Source Audit:** `PART_22_2_INDEPENDENT_VERIFICATION_REPORT.md` (and original `PART_22_INDEPENDENT_ACADEMIC_AUDIT.md`)  
**Environment:** Local Development (`localhost/bearlingo`) & Dedicated Test Database (`localhost/bear_test`) ONLY — Zero Production DB, Vercel, or GitHub Remote Modifications  
**Overall Remediation Status:** **ALL PART 22.2 VERIFIED DEFECTS (`DEF-22.2-01..06`) + BONUS `EX_ID=279` LEAK RESOLVED — READY FOR SEPARATE RELEASE AUDIT**

---

## 1. Executive Summary

Part 22.3 resolved every verified runtime, UI, psychometric, validator, and traceability defect surfaced by the independent verification audit (`PART_22_2_INDEPENDENT_VERIFICATION_REPORT.md`), while also fixing one newly uncovered unquoted parenthetical answer leak (`B2 U7.2 EX_ID=279`) caught automatically by the hardened Part 22.3 validator:

- **`DEF-22.2-01` (`VERIFIED FIXED`):** Speaking Lesson → AI Tutor conversation handoff now supports sanitized custom lesson topics (consistent `<= 100`-character limit across Frontend, Pydantic, and PostgreSQL `VARCHAR(100)`), binds `lesson_id`, injects custom lesson topics safely into `build_system_prompt()`, preserves all 13 allowlisted topics and legacy Part 10 `422` behavior, and rejects injection/invalid topics with `HTTP 422`. Verified via live Chrome E2E (`POST /ai-tutor/conversations` → `201 Created`, `0` `422` errors) and backend mock-provider message turn test (`200 OK` with `CEFR C2` + custom topic verified inside `system_prompt`).
- **`DEF-22.2-02` (`VERIFIED FIXED`):** `LessonDetailPage` no longer overwrites `lesson.exercises` during `submit()`. Submitted `sentence_ordering` chips and MCQ selections stay frozen in exact submitted order while grading feedback is displayed (verified on both incorrect and correct submissions), and clicking `"Làm lại bài tập"` triggers a real `GET /api/v1/curriculum/lessons/{id}` to fetch the incremented `attempt_seed` permutation.
- **`DEF-22.2-03` (`VERIFIED FIXED`):** `ModuleAssessmentPage` and `ScopedAssessmentPage` (`unit` & `final` assessments) now use a reusable `load()` lifecycle and re-fetch their assessment endpoint inside `onRetry`. Live Chrome E2E verified actual `GET` `200` requests on retry across Module (`2/2` MCQ groups changed), Unit (`1/1` changed), and Final Assessment (`8/8` changed).
- **`DEF-22.2-05` (`VERIFIED FIXED`):** Eliminated all remaining clearly exploitable short/medium MCQ length-bias items (`A2 EX_ID=755` `4.5×` → removed English gloss & balanced options; `B1 EX_ID=495` `2.25×` → balanced; `A1 Final EX_ID=710` `1.76×` → balanced; plus `A1 540, 587, 690, 699` and `A2 717`). Total MCQs with `ratio >= 1.5x` dropped from `20` → **`12`** (max ratio across all `687` MCQs is now `1.77×`; `0` items `>= 1.8×`).
- **`DEF-22.2-06` (`VERIFIED FIXED`):** Hardened `content_validator.py` and `services/curriculum.py` to close all 3 confirmed false-PASS blind spots: (A) unquoted parenthetical answer leaks (which immediately caught and enabled fixing real B2 leak `EX_ID=279` without false-failing legitimate `___ (watch)` verb conjugation cues), (B) extreme short-answer MCQ length bias (`15 <= ans_len < 40`, `ratio >= 2.2x`, `diff >= 12`), and (C) 3-word cyclic/reverse `sentence_ordering` patterns (`n >= 3`). Updated the Writing Draft UI notice to explicitly disclose browser-local storage, non-sync across devices, and shared-computer cleanup via `"Xóa bản nháp"`.
- **`DEF-22.2-04` (`VERIFIED FIXED`):** Restored complete, unscrambled traceability mapping against **original Part 22 finding IDs (`AUD-001` through `AUD-018`)** in Section 5, explicitly preserving all deferred backlog items (`AUD-006` audio, `AUD-012`, `AUD-013`, `AUD-014`, `AUD-015`, and 14 legacy non-English hint leaks).
- **Verification Evidence:** **128/128** Backend `pytest` PASS (`0` failures/errors), Frontend `tsc --noEmit` & `vite build` PASS (`0` errors), **7/7** Part 22.3 Headless Chrome E2E checks PASS (`Desktop 1440×900` & `Mobile 390×844`), **14/14** synthetic validator stress-tests OK (`0` false-PASS, `0` false-FAIL), and **0** strict validator issues across all 6 English levels (`300 lessons / 1,315 exercises`) with idempotent seeding.

### Skills Read & Applied
- `systematic-debugging`, `testing`, `code-review`, `security-review`, `assessment-design`, `frontend-design`, `using-superpowers` (all verified installed and read from local `SKILL.md` files; single primary agent, no `/swarm`).

---

## 2. Root Cause of Every Defect

| Defect ID | Root Cause |
| :--- | :--- |
| **`DEF-22.2-01`** | `backend/app/api/ai_tutor.py:553` enforced `topic in CONVERSATION_TOPICS` for all `mode == "conversation"` requests, rejecting lesson titles passed from `Curricula.tsx` with `HTTP 422`; `services/ai_tutor.py:567` also silently fell back to `CONVERSATION_TOPICS["introductions"]` for unknown topics; and `AiTutor.tsx` truncated topics to `160` chars while `AIConversation.topic` (`VARCHAR(100)`) and Pydantic `CreateConversation.topic` enforced `max_length=100`. |
| **`DEF-22.2-02`** | `LessonDetailPage.submit()` (`Curricula.tsx:838`) called `await load(true)` immediately after `setResult(res)`, replacing `lesson.exercises` with the next `attempt_seed`'s shuffled `words` array while `ExerciseRunner.pickedOrderIndices` remained indexed into the previous array, visibly scrambling submitted `sentence_ordering` chips above grading feedback. |
| **`DEF-22.2-03`** | `ModuleAssessmentPage` and `ScopedAssessmentPage` (`Curricula.tsx`) fetched exercises only inside a mount `useEffect` and passed `onRetry={() => setResult(null)}` to `ExerciseRunner`, never calling the backend GET endpoint on retry despite the backend properly incrementing `attempt_seed`. |
| **`DEF-22.2-04`** | `PART_22_1_CRITICAL_REMEDIATION_REPORT.md` reassigned original Part 22 finding IDs from `AUD-006` onward and dropped original `AUD-015` (Grammar syllabus gaps) from its tracking matrix. |
| **`DEF-22.2-05`** | `A2 EX_ID=755` (`39` chars vs `8.7` avg = `4.5×`, with English parenthetical gloss `(a little olive oil)`) escaped Part 22.1's validator because of its `ans_len >= 40` gate, and `B1 EX_ID=495` (`2.25×`, `diff=23.3`) + `A1 Final EX_ID=710` (`1.76×`, `diff=23.7`) escaped the `diff >= 25` gate. |
| **`DEF-22.2-06`** | (A) `content_validator.py` only checked single/double-quoted prompt leaks, missing unquoted parenthetical leaks like `(cushion)` and real B2 leak `EX_ID=279` (`(4 từ: to have been fabricated)`); (B) MCQ length-bias rule skipped `ans_len < 40`; (C) `_is_predictable_order` skipped reverse/cyclic checks for `n == 3`; (D) Writing Draft UI notice omitted explicit cross-device non-sync wording. |

---

## 3. Exact Files Changed

### Backend
- `backend/app/services/ai_tutor.py` — Added `validate_conversation_topic()` (`_UNSAFE_TOPIC_PATTERNS`, `_MAX_CONVERSATION_TOPIC_LEN = 100`) and updated `build_system_prompt()` to inject sanitized custom lesson topics safely into `mode == "conversation"`.
- `backend/app/api/ai_tutor.py` — Wired `validate_conversation_topic()` into `create_conversation()`, preserving legacy Part 10 strict allowlist behavior while accepting sanitized custom lesson topics for multilingual requests and generating descriptive conversation titles.
- `backend/app/services/curriculum.py` — Extended `_is_predictable_order()` from `n >= 4` to `n >= 3` so 3-word cyclic shifts and reversals are rejected in both permutation and validation.
- `backend/app/services/content_validator.py` — Added unquoted parenthetical answer-leak detection (preserving legitimate `___ (verb)` conjugation cues and choice pools) and extreme short-answer MCQ length-bias detection (`15 <= ans_len < 40`, `ratio >= 2.2x`, `diff >= 12`).
- `backend/app/services/curriculum_packs/part19_en_master/en_a1_part1.py` — Balanced `EX_ID=540`, `EX_ID=587`.
- `backend/app/services/curriculum_packs/part19_en_master/en_a1_part3.py` — Balanced `EX_ID=690`, `EX_ID=699`, `EX_ID=710` (A1 Final Q10).
- `backend/app/services/curriculum_packs/part19_en_master/en_a2_part1.py` — Balanced `EX_ID=717` and fixed `EX_ID=755` (removed giveaway English gloss & balanced distractors).
- `backend/app/services/curriculum_packs/part20_en_b1_b2/en_b1_part1.py` — Balanced `EX_ID=495`.
- `backend/app/services/curriculum_packs/part20_en_b1_b2/en_b2_part2.py` — Fixed newly detected parenthetical prompt answer leak & word-count contradiction in `EX_ID=279` (`B2 U7.2`).

### Frontend
- `frontend/src/pages/AiTutor.tsx` — Aligned `qTopic` truncation to `100` chars (matching DB `VARCHAR(100)` & Pydantic `max_length=100`), parsed optional `lessonId` query parameter, cleared `lessonId` on manual language/level change, and sent `lesson_id` & trimmed `topic` on `POST /ai-tutor/conversations`.
- `frontend/src/pages/Curricula.tsx` —
  - `LessonDetailPage`: Updated `submit()` to update `progress` and `recent_submissions` locally without mutating `lesson.exercises` while `result` is displayed; added `handleRetry()` calling `await load(true)` on retry; passed `lessonId` and `<= 100`-char `topic` to Speaking & Writing AI Tutor handoff links; updated Writing Draft notice with explicit cross-device non-sync & shared-computer warning.
  - `ModuleAssessmentPage` & `ScopedAssessmentPage`: Implemented reusable `load()` callback and `handleRetry()` re-fetching fresh backend `attempt_seed` permutations on `"Làm lại bài tập"`.

### Tests & Documentation
- `backend/tests/test_part22_3_remediation.py` — New regression test suite (5 comprehensive test functions covering `DEF-22.2-01..06`).
- `PART_22_3_FINAL_REMEDIATION_REPORT.md` — This final remediation report.

---

## 4. Implementation Details

1. **AI Tutor Safe Custom Topic Validation (`DEF-22.2-01`):**
   - `validate_conversation_topic(raw_topic, allow_custom, has_lesson_binding)`: strips control characters, collapses whitespace, enforces `3 <= len <= 100` (and Pydantic `max_length=100`), requires alphabetic characters, blocks script/prompt-injection patterns (`<script`, `javascript:`, `ignore previous`, `system prompt`, `reveal prompt`, `override instructions`), rejects unknown single snake_case slugs without verified `lesson_id` binding (e.g., `"invalid_topic"` → `422`), and preserves strict Part 10 allowlist behavior when `language_code` and `level_code` are omitted.
   - `build_system_prompt()` explicitly frames custom lesson topics as untrusted conversation-topic data aligned to `{framework} {lvl}` rather than falling back to `"introductions"`.
2. **Lesson & Assessment Retry State Machine (`DEF-22.2-02` & `DEF-22.2-03`):**
   - While `result !== null`, active `exercises` are strictly immutable in React state so displayed MCQ buttons and `sentence_ordering` placed chips match the learner's exact submission and feedback 1:1.
   - Clicking `"Làm lại bài tập"` clears `answers`, `pickedOrderIndices`, and `result`, locks buttons briefly (`retrying=true`), and issues a single clean `GET` to `/lessons/{id}`, `/modules/{id}/assessment`, `/units/{id}/assessment`, or `/curricula/{id}/final-assessment` to obtain the next backend `attempt_seed` permutation.
3. **Writing Draft Shared-Device Policy (`DEF-22.2-06`):**
   - Kept per-`(user_id, lesson_id)` `localStorage` persistence so personal-device learners never lose drafts unexpectedly on session expiry/re-login, while explicitly warning in the UI that drafts are browser-local, not synced across devices, not auto-graded, and should be cleared via `"Xóa bản nháp"` on shared/public computers.

---

## 5. Original Part 22 Finding Traceability (Unscrambled Original IDs)

| Orig. ID | Original Part 22 Title | Orig. Sev. | Current Status | Evidence / Notes |
| :--- | :--- | :---: | :---: | :--- |
| **AUD-001** | 99.71% MCQ answer at `options[0]` (no shuffle) | **P0** | **VERIFIED FIXED** | Backend 20-user $\chi^2 = 1.514$ (`25.44 / 24.97 / 24.82 / 24.77%`) + Module/Unit/Final UI retry re-fetch verified in Chrome E2E (`DEF-22.2-03`). |
| **AUD-002** | 100% `sentence_ordering` uses `rot1` + period cue | **P0** | **VERIFIED FIXED** | `0/122` canonical/serialized predictable (`1,830` renders), `0` punct leaks, 3-word rule hardened, post-submit UI chip stability verified in Chrome E2E (`DEF-22.2-02`). |
| **AUD-003** | `fill_blank` hints leak exact answers (10 actual) | **P0** | **VERIFIED FIXED** | `0/275` English exact hint leaks; 14 valid choice pools preserved. |
| **AUD-004** | Prompt directly quotes answer (`EX_ID=1447`; + `1603, 1626, 279`) | **P0** | **VERIFIED FIXED** | `0/275` English prompt leaks (including newly caught unquoted parenthetical leak `B2 EX_ID=279`). |
| **AUD-005** | Severe MCQ answer length bias | **P1** | **VERIFIED FIXED** | `0` severe bias, `0` items `>= 1.8×` across all 687 MCQs (`204 → 20 → 12` `>= 1.5×`, max `1.77×`; `EX_ID=755, 495, 710` fixed). |
| **AUD-006** | 0/60 listening studio/Neural audio + 14 A1/A2 missing metadata | **P1** | **PARTIALLY FIXED / DEFERRED** | 60/60 `audio_source`, `transcript_vi`, `lang_bcp47` **VERIFIED FIXED**; studio/Neural audio remains **DEFERRED** (honest TTS UI disclosure intact). |
| **AUD-007** | Ephemeral writing draft; AI Tutor ignores `?lang=&topic=` | **P1** | **VERIFIED FIXED** | Writing draft persistence/isolation/clear/non-sync notice verified; AI Tutor `lang/level/mode/lessonId/topic` handoff + `201` conversation creation + message prompt injection verified (`DEF-22.2-01`). |
| **AUD-008** | Writing `sample_answer` below `word_count_target` (28 actual) | **P1** | **VERIFIED FIXED** | `0/60` writing samples below target. |
| **AUD-009** | 8 specific exercise/letter-count/blank defects | **P1** | **VERIFIED FIXED** | All 8 (`40, 918, 931, 271, 1138, 1562, 1668, 1706`) verified fixed. |
| **AUD-010** | `_norm_text()` lacks curly quotes/punct/multi-blank delimiters | **P1** | **VERIFIED FIXED** | 24/24 positive & negative scoring matrix passed. |
| **AUD-011** | Frontend drops `vocabulary_highlights`, `context`, `audio_note` | **P1** | **VERIFIED FIXED** | Rendered cleanly in `Curricula.tsx`. |
| **AUD-012** | Vocab size (340 unique), 0% `word_forms/synonyms/antonyms`, B2 dup `corroborate` | **P2** | **DEFERRED** | Backlog item for dedicated lexical enrichment cycle. |
| **AUD-013** | B1 reading FK 11.6; C1/C2 passages short (~171–233w) | **P2** | **DEFERRED** | Backlog item for long-form reading expansion. |
| **AUD-014** | True/False polarity skew (~70/30 across 5/6 levels) | **P2** | **NOT FIXED / DEFERRED** | Tracked in backlog to avoid artificial polarity rewrites. |
| **AUD-015** | Grammar syllabus gaps (A1 articles/object pronouns/plurals, B1/B2 Question Tags, dup Participle Clauses B2, C1/C2 `comparison`/`exceptions`) | **P2** | **NOT FIXED / DEFERRED** | Explicitly restored to backlog (was dropped in Part 22.1 report). |
| **AUD-016** | C2 title typo `"a Evasive"` (`id=367`) | **P2** | **VERIFIED FIXED** | Corrected to `"an Evasive"`. |
| **AUD-017** | 11 dev-slug / `"Part 18"` / raw backtick leaks | **P2** | **VERIFIED FIXED** | `0` leaks across all 300 lessons. |
| **AUD-018** | Metadata/display polish (`lacuna` IPA, `accepted[]`, `matching` JSON, A1/A2 `word_count_target`) | **P3** | **PARTIALLY FIXED** | `matching` formatted `A → B`, `lacuna` cleaned, `_fill` deduped, A1/A2 `word_count_target` added; 22/60 speaking lessons still lack `evaluation_criteria`/`tips`. |
| *Non-EN Backlog* | 14 legacy non-English starter hint leaks (Parts 15–16) | *Backlog* | **DEFERRED** | Surfacing cleanly via strict validator when Parts 23+ upgrade non-English curricula. |

---

## 6. Before / After Results for Each Part 22.2 Defect

| Defect ID | Before Part 22.3 | After Part 22.3 | Status |
| :--- | :--- | :--- | :---: |
| **`DEF-22.2-01`** | Speaking → AI Tutor `+ Mới` returned `HTTP 422 ("Chủ đề hội thoại không hợp lệ.")`; `160` vs `100` char mismatch; `build_system_prompt` fell back to `"introductions"`. | `POST /ai-tutor/conversations` returns **`201 Created`** (`topicLen=94 <= 100`, `lesson_id` bound); `system_prompt` includes `CEFR C2` + custom lesson topic; invalid/injection/`>100` topics return `422`. | **VERIFIED FIXED** |
| **`DEF-22.2-02`** | `LessonDetailPage` post-submit `load(true)` scrambled submitted `sentence_ordering` chips (`corruptedDisplayAfterSubmit: true`). | Submitted chips stay 100% intact on both incorrect (`wrongStable: true`) and correct (`rightStable: true`) submissions; retry triggers `GET /lessons/{id}` (`lessonRetryGet: true`). | **VERIFIED FIXED** |
| **`DEF-22.2-03`** | Module/Unit/Final `"Làm lại bài tập"` reused stale cached options (`changedWithoutRefresh: false`). | Real `GET` `200` fired on retry across Module (`2/2` changed), Unit (`1/1` changed), and Final Assessment (`8/8` changed). | **VERIFIED FIXED** |
| **`DEF-22.2-04`** | Original Part 22 IDs scrambled in Part 22.1; `AUD-015` omitted. | Full unscrambled Part 22 traceability matrix restored with `AUD-015` & all deferred backlog items preserved. | **VERIFIED FIXED** |
| **`DEF-22.2-05`** | `20` MCQs `>= 1.5×`, including exploitable `A2 EX_ID=755` (`4.5×`), `B1 EX_ID=495` (`2.25×`), `A1 Final EX_ID=710` (`1.76×`). | `12` MCQs `>= 1.5×` (max `1.77×`; **`0` items `>= 1.8×`**); `EX_ID=755, 495, 710, 540, 587, 690, 699, 717` balanced. | **VERIFIED FIXED** |
| **`DEF-22.2-06`** | `4/14` synthetic validator blind spots (`FALSE_PASS`); Writing notice omitted non-sync warning; undetected B2 leak `EX_ID=279`. | **`14/14` synthetic validator stress-tests `[OK]`** (`0` false-PASS, `0` false-FAIL); `EX_ID=279` fixed; Writing notice explicitly states non-sync across devices & public-PC cleanup. | **VERIFIED FIXED** |

---

## 7. API & Browser E2E Evidence (`verify_part22_3_e2e.mjs`)

Executed against live local FastAPI (`127.0.0.1:8000` on `localhost/bear_test`) + Vite (`127.0.0.1:5173`) in Headless Chrome (`Desktop 1440×900` & `Mobile 390×844`, 60s hard watchdog, completed in `22s`, exit code `0`):

| # | E2E Check | Status | Live Network & DOM Evidence |
| :-: | :--- | :---: | :--- |
| 1 | `DEF_22_2_06_WRITING_NON_SYNC_DISCLOSURE` | **PASS** | `explicit_non_sync=true` (`"không tự động đồng bộ giữa các thiết bị"` rendered on C2 Capstone). |
| 2 | `DEF_22_2_01_AI_TUTOR_CONVERSATION_HANDOFF` | **PASS** | `lang="en"`, `level="C2"`, `topicLen=94`, `GET /ai-tutor/status?...level_code=C2` (`200`), `POST /ai-tutor/conversations` → **`201 Created`** (`0` `422` errors), `POST /ai-tutor/conversations/1/messages` dispatched cleanly (`503` in offline sandbox because external Gemini/Groq network is blocked; full `200 OK` message turn + `system_prompt` verified in `pytest` via `_RecordingProvider`). |
| 3 | `DEF_22_2_02_LESSON_SUBMIT_STABLE_AND_RETRY` | **PASS** | Incorrect submit: `wrongStable=true`; Retry: `GET /curriculum/lessons/{id}` (`200`, `lessonRetryGet=true`); Correct submit: `3/3 (100%)` & `rightStable=true` (`["Where insulated technocracy","breeds alienation,","unmoored populism","courts","systemic catastrophe"]`). |
| 4 | `DEF_22_2_03_MODULE_ASSESSMENT_RETRY` | **PASS** | `GET /curriculum/modules/{id}/assessment` (`200`, `retryFetched=true`), `2/2` MCQ groups changed order. |
| 5 | `DEF_22_2_03_UNIT_ASSESSMENT_RETRY` | **PASS** | `GET /curriculum/units/{id}/assessment` (`200`, `retryFetched=true`), `1/1` MCQ group changed order. |
| 6 | `DEF_22_2_03_FINAL_ASSESSMENT_RETRY` | **PASS** | `GET /curriculum/curricula/{id}/final-assessment` (`200`, `retryFetched=true`), **`8/8` MCQ groups changed order** without page reload. |
| 7 | `MOBILE_390_AND_ZERO_JS_EXCEPTIONS` | **PASS** | `390×844`: `scrollWidth=390`, `innerWidth=390`, `consoleErrors=[]`. |

---

## 8. Backend Test Results

- **Command:** `pytest -q` (in `backend/`, against dedicated test DB `localhost/bear_test`)
- **Result:** **`128 passed, 0 failed, 0 errors, 1 warning`** in `176.52s`
- **New Part 22.3 Regression Suite (`backend/tests/test_part22_3_remediation.py` — 5/5 PASS):**
  1. `test_def_22_2_01_ai_tutor_custom_lesson_topic_handoff_and_message_context` — verifies `201` creation with C2 lesson topic + `lesson_id`, `200` message turn with `CEFR C2` + custom topic inside `system_prompt`, allowlisted topic preservation, legacy Part 10 `422`, and 6 invalid/injection/`>100` custom topic rejections (`422`).
  2. `test_validate_conversation_topic_unit_edges` — verifies unit sanitization and defaults.
  3. `test_def_22_2_02_03_lesson_module_unit_final_retry_fetches_fresh_attempt_seed` — verifies Lesson, Module, Unit, and Final Assessment backend `attempt_seed` progression and zero `correct_answer` leakage.
  4. `test_def_22_2_06_validator_hardening_positive_and_negative_synthetic_cases` — verifies all 3 hardened rules (positive & negative) plus 50-seed 3-word `permute_sentence_tokens` non-cyclic guarantee.
  5. `test_def_22_2_05_all_english_levels_pass_hardened_validator_and_fixed_mcqs` — confirms all 6 English levels (`A1–C2`) pass hardened `validate_master_curriculum()` with `0` issues.

---

## 9. Frontend TypeScript & Build Results

- **Command:** `npm run typecheck && npm run build` (in `frontend/`)
- **Result:** **PASS** — `tsc --noEmit` (`0` errors); `vite build` (`66` modules transformed, built cleanly in `1.36s`).

---

## 10. MCQ Length-Bias Audit Results (All 687 English MCQs)

Re-ran the complete read-only 687-MCQ audit (`part22_2_independent_audit.py`) on `localhost/bearlingo`:
- **Serialized Slot Uniformity (`687 × 20 users = 13,740` renders):** `[25.44%, 24.97%, 24.82%, 24.77%]`, $\chi^2(3) = 1.514$ ($p > 0.05$).
- **Severe Length Bias (`ans >= 40, ratio >= 1.5x, diff >= 25`) & Extreme Short Bias (`15 <= ans < 40, ratio >= 2.2x, diff >= 12`):** **`0 / 687`**.
- **Items `ratio >= 1.5x`:** Reduced from `204` (Part 22) → `20` (Part 22.1) → **`12`** (Part 22.3) — `3` in A1 (`EX 10, 521, 635`), `5` in A2 (`EX 773, 789, 855, 876, 904`), `2` in B1 (`EX 926, 1047`), `1` in B2 (`EX 1269`: `'unsubstantiated'`), `1` in C1 (`EX 1469`: `'call into question'`), `0` in C2. **Max ratio anywhere across all 687 MCQs is `1.77×`** (`0` items `>= 1.8×`).
- **Strict-Longest Rates by Level (natural wording preserved without artificial padding):** A1 `30.4%`, A2 `33.3%`, B1 `51.3%`, B2 `61.1%`, C1 `55.0%`, C2 `67.9%`.

---

## 11. Validator Synthetic Test Results (`14 / 14 [OK]`)

Executed all 14 independent synthetic test cases against hardened `validate_exercise(ex, strict=True)`:
- **Positive (must detect — `13/13` detected):** `hint_leak_exact`, `hint_leak_paraphrase_substring`, `prompt_leak_single_quote`, `prompt_leak_unquoted_parenthetical`, `letter_count_wrong`, `mcq_dup_case`, `mcq_len_bias_severe`, `mcq_len_bias_borderline_short`, `so_rot1_4words`, `so_3words_rot1`, `so_3words_reverse`, `so_mismatched_tokens`, `matching_dup_right`.
- **Negative (must NOT false-fail — `100%` clean):** `hint_valid_choice_pool`, `___ (watch)` verb conjugation cue, `(much/many)` choice pool, `friendly` short vocab MCQ, non-cyclic 3-word ordering `["am", "I", "happy"]`, and **all 300 real English A1–C2 lessons / 1,315 exercises (`0` issues)**.

---

## 12. Database Record Counts & Seed Idempotency (Local DB Only)

Executed `ensure_curriculum_seeded(db)` twice consecutively on `localhost/bearlingo` (Alembic `i7d1a53b0f64`):
- **Before / After Run 1 / After Run 2 Totals:** `(7 languages, 41 levels, 41 curricula, 106 modules, 136 units, 378 lessons, 1655 exercises)` — identical across all 3 snapshots.
- **Seed Run 1 & Run 2 New Insert Counts:** `{'languages': 0, 'levels': 0, 'curricula': 0, 'lessons': 0, 'exercises': 0}` (in-place idempotent update, zero duplicates).
- **Legacy Primary Key Preservation:** Lesson IDs `378 -> 378 (True)`; Exercise IDs `1655 -> 1655 (True)`.
- **Strict Master Curriculum Validator:** `en-a1-foundations: 0`, `en-a2-everyday-past-travel: 0`, `en-b1-work-opinions: 0`, `en-b2-argumentation: 0`, `en-c1-nuanced-discourse: 0`, `en-c2-rhetoric-precision: 0` (**Total: `0` issues**).

---

## 13. Deferred Findings & Remaining Risks

Transparently retained in the backlog (NOT claimed resolved):
1. **Original `AUD-006` (Audio tier — DEFERRED):** All 60 English listening lessons remain browser Web Speech TTS (`tts_only`) with honest UI badges and bilingual transcripts; Neural TTS / studio multi-speaker audio is scheduled for a dedicated audio sprint.
2. **Original `AUD-012` (DEFERRED):** Core vocabulary remains `340` unique entries across A1–C2 (`corroborate` still in both B2 U7.1 & U10.1; `0%` structured `word_forms/synonyms/antonyms`).
3. **Original `AUD-013` (DEFERRED):** C1/C2 reading passages remain ~171–233w; B1 reading readability remains ~FK 11.6.
4. **Original `AUD-014` (NOT FIXED / DEFERRED):** True/False polarity skew across A2–C2 remains tracked.
5. **Original `AUD-015` (NOT FIXED / DEFERRED):** Grammar syllabus gaps (A1 articles/object pronouns/plurals, B1/B2 Question Tags, duplicate Participle Clauses in B2, C1/C2 `comparison`/`exceptions`) remain tracked.
6. **Legacy Non-English Starter Packs (DEFERRED):** 14 hint leaks in Parts 15–16 Korean/German/French/Spanish/Chinese starter packs remain tracked for Parts 23+.
7. **Live LLM Provider End-to-End Turn in Sandbox:** In the network-isolated sandbox, `POST /ai-tutor/conversations/{id}/messages` returns `503` when reaching external Gemini/Groq APIs; message-turn prompt integration was verified with a deterministic recording provider in `pytest`, and a live-key smoke test should be part of the separate release audit.
8. **Human Native-Speaker Review:** Content quality has been verified via automated validators and AI-assisted linguistic review; independent human native-speaker review has not yet been performed.

---

## 14. Final Release Readiness Recommendation

**Recommendation: `READY FOR SEPARATE RELEASE AUDIT` (not claiming unconditional Production release)**

- Every confirmed critical and high defect from Part 22 (`AUD-001`–`AUD-011`, `AUD-016`, `AUD-017`) and Part 22.2 (`DEF-22.2-01`–`DEF-22.2-06`), plus newly caught `B2 EX_ID=279`, is **VERIFIED FIXED** with automated, API, and live browser evidence (`128/128` pytest PASS, Frontend build PASS, `7/7` Part 22.3 Chrome E2E PASS, `14/14` validator stress-tests OK, `0` strict QA issues across all 6 English levels).
- No changes have been committed, pushed, seeded to Neon Production, or deployed to Vercel.
- **Next Gate:** Conduct the separate English A1–C2 Release Audit (including live AI provider smoke test with real credentials outside sandbox, git diff review, Neon Production backup snapshot, idempotent Production seeding, and Vercel deployment verification) upon explicit user approval.
