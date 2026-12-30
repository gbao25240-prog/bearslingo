# PART 22.2 — INDEPENDENT VERIFICATION AUDIT REPORT
## BEARLINGO English A1–C2 | Parts 19–22.1

**Audit Role:** Independent Senior QA Engineer, Software Architect, Security Auditor & Digital Language Assessment Auditor (Single Primary Agent — no `/swarm`, no subagents)  
**Audit Date:** 2026-12-30  
**Mode:** STRICT READ-ONLY AUDIT — Zero modifications to application source code, database content, curriculum content, migrations, configuration, Git history, Vercel, or Neon Production  
**Target Reports Verified:** `PART_19_MASTER_REPORT.md`, `PART_20_MASTER_REPORT.md`, `PART_21_MASTER_REPORT.md`, `PART_22_INDEPENDENT_ACADEMIC_AUDIT.md`, `PART_22_1_CRITICAL_REMEDIATION_REPORT.md`  
**Final Verdict:** **`CONDITIONAL PASS`**

---

## 1. Executive Summary

An independent, skeptical verification of BEARLINGO Parts 19–22.1 confirms that **all 4 original P0 Critical assessment-integrity defects (`AUD-001` through `AUD-004`) are genuinely fixed** in the backend, database, and learner-facing APIs, the full backend test suite passes (`123/123`), the frontend TypeScript check and production build pass (`0` errors), and the 300-lesson English A1–C2 curriculum (`1,315` exercises) demonstrates genuine CEFR-oriented depth with honest TTS/non-acoustic disclosures.

However, independent source-code inspection, API probing, and live Headless Chrome testing uncovered **concrete runtime defects and reporting inaccuracies that prevent an unconditional `PASS`**:

1. **Confirmed Runtime Defect (`HIGH` — `DEF-22.2-01`):** Clicking `"Luyện hội thoại thêm với AI Tutor →"` from any lesson passes `mode=conversation&topic=<lesson.title>`, which `AiTutor.tsx` displays in the topic dropdown, **but clicking `+ Mới` or sending a message immediately fails with `HTTP 422 ("Chủ đề hội thoại không hợp lệ.")`** because `backend/app/api/ai_tutor.py:551-556` rejects any `topic` not in the hardcoded `CONVERSATION_TOPICS` dictionary (and enforces `max_length=100` vs. frontend `slice(0, 160)`). Part 22.1's E2E test only asserted the `<select>` value and never triggered conversation creation.
2. **Confirmed Runtime UI Defect (`HIGH` — `DEF-22.2-02`):** On `LessonDetailPage` (`Curricula.tsx:838`), submitting exercises immediately calls `await load(true)` while the grading feedback (`result`) is still displayed, replacing `lesson.exercises` with the next attempt's permuted `words` array while `pickedOrderIndices` stays bound to the old indices. Live Chrome verification proved this visibly **scrambles the learner's submitted `sentence_ordering` chips into gibberish** directly above the `"✓ Chính xác!"` feedback badge.
3. **Confirmed Retry Defect (`MEDIUM-HIGH` — `DEF-22.2-03`):** On `ModuleAssessmentPage` and `ScopedAssessmentPage` (`unit` and `final` assessments in `Curricula.tsx`), clicking `"Làm lại bài tập"` only clears `result` without re-fetching exercises from the API. Although the backend properly increments `attempt_seed` (`7/8` C2 Final MCQs changed order on backend re-fetch), **in the actual browser UI, retrying a Module/Unit/Final assessment reuses the exact same cached option order** unless the learner manually reloads the page.
4. **Confirmed Report Traceability Inaccuracy (`MEDIUM` — `DEF-22.2-04`):** `PART_22_1_CRITICAL_REMEDIATION_REPORT.md` **silently renumbered original Part 22 finding IDs** (`AUD-006`, `AUD-009`, `AUD-010`, `AUD-012`, `AUD-014`, `AUD-015`, `AUD-016`, `AUD-017`, `AUD-018`), obscured that original `AUD-006` (P1) was only **PARTIALLY FIXED** (metadata fixed, TTS-only audio remains DEFERRED), and **omitted original `AUD-015` (P2 Grammar syllabus gaps)** from its remediation table. The claim *"All in-scope P1 resolved"* is **inaccurate as stated** due to both the `AUD-006` split and the broken `AUD-007` conversation handoff (`HTTP 422`).
5. **Residual Assessment & Validator Gaps (`MEDIUM` — `DEF-22.2-05`, `DEF-22.2-06`):** At least 2 of the 20 remaining `ratio >= 1.5x` MCQs (`A2 EX_ID=755` at `4.5×` with English parenthetical giveaway; `B1 EX_ID=495` at `2.25×`) remain exploitable, strict-longest MCQ rates at B2 (`61.1%`) and C2 (`67.9%`) remain elevated, and `validate_exercise(strict=True)` has 3 confirmed false-PASS blind spots (unquoted parenthetical prompt leaks, `ans_len < 40` extreme length ratios, and 3-word cyclic/reverse `sentence_ordering`).

### Verification Status Summary
| Audit Area | Verification Status | Outcome |
| :--- | :---: | :--- |
| Project & Git State / DB Safety | **VERIFIED** | Local/Test only; zero Production contact; zero source mutations |
| Part 22 → 22.1 Traceability | **VERIFIED** | ID scrambling & dropped `AUD-015` confirmed |
| MCQ Randomization (Backend/API) | **VERIFIED** | Uniform 4-slot distribution ($\chi^2 = 1.514$), zero leaks |
| MCQ Randomization (Assessment UI Retries) | **VERIFIED (DEFECT)** | Module/Unit/Final UI retries do NOT re-fetch new permutation |
| Sentence Ordering (All 122 DB & API) | **VERIFIED** | 0 predictable layouts, 0 punct leaks, 0 grading failures |
| Sentence Ordering (Post-Submit UI) | **VERIFIED (DEFECT)** | Submitted chip tray scrambles after `load(true)` on `LessonDetailPage` |
| Answer Leakage & 9-Type Scoring | **VERIFIED** | 0 leaks across all 4 endpoints; 24/24 scoring matrix passed |
| Writing Draft Persistence & Isolation | **VERIFIED** | Reload, corruption resilience & cross-account UI isolation work; minor UX/shared-PC notes |
| AI Tutor Handoff (`lang/level/mode/topic`) | **VERIFIED (DEFECT)** | `/status` context switches cleanly (`A2/B2/C2`), **but `POST /conversations` returns `422` on lesson topics** |
| Academic Content Quality (60L + 68 FA) | **VERIFIED** *(AI-assisted + automated; NOT native-speaker reviewed)* | High CEFR depth; 0 grammar errors in sample; residual distractor & speaking-rubric gaps |
| Listening & Speaking Transparency | **VERIFIED** | 60/60 honest `tts_only` / `web_speech_tts` + `transcript_vi`; non-acoustic speaking disclaimer intact |
| Validators & Regression Coverage | **VERIFIED** | `123/123` pytest PASS; Frontend build PASS; 3 validator false-PASS blind spots found |

### Installed Skills Actually Read & Applied
- `using-superpowers` (`C:\Users\PC\.gemini\config\plugins\superpowers\skills\using-superpowers\SKILL.md`)
- `code-review` (`C:\Users\PC\.gemini\config\skills\code-review\SKILL.md`)
- `security-review` (`C:\Users\PC\.gemini\config\skills\security-review\SKILL.md`)
- `testing` (`C:\Users\PC\.gemini\config\skills\testing\SKILL.md`)
- `assessment-design` (`C:\Users\PC\.gemini\config\skills\assessment-design\SKILL.md`)
- `curriculum-design` (`C:\Users\PC\.gemini\config\skills\curriculum-design\SKILL.md`)

---

## 2. Actual Project & Git State

Inspected via `git branch --show-current`, `git log -n 3 --oneline`, `git status -s`, and `git diff --stat` (**VERIFIED**):

- **Repository:** `C:\Users\PC\.gemini\antigravity\scratch\bearlingo-part9`
- **Current Branch:** `master`
- **HEAD Commit:** `8d1cc11` (`feat(release): complete Parts 16-18.2 multilingual curriculum, AI Tutor, hardening & mobile nav`)
- **Working Tree State:** Uncommitted local changes spanning Parts 19–22.1 (**10 modified tracked files**, `1,862 insertions / 173 deletions`, plus **12 untracked files/directories**):
  - **Modified tracked files:** `backend/app/api/curriculum.py`, `backend/app/services/content_validator.py`, `backend/app/services/curriculum.py`, `backend/app/services/curriculum_packs/part16_groups/__init__.py`, `backend/app/services/curriculum_seed.py`, `backend/tests/test_curriculum_part15.py`, `backend/tests/test_part18_2_release_hardening.py`, `frontend/src/pages/AiTutor.tsx`, `frontend/src/pages/Curricula.tsx`, `frontend/src/types/curriculum.ts`.
  - **Untracked files/folders:** `PART_19_MASTER_REPORT.md`, `PART_20_MASTER_REPORT.md`, `PART_21_MASTER_REPORT.md`, `PART_22_INDEPENDENT_ACADEMIC_AUDIT.md`, `PART_22_1_CRITICAL_REMEDIATION_REPORT.md`, `backend/app/services/curriculum_packs/part19_en_master/`, `part20_en_b1_b2/`, `part21_en_c1_c2/`, and `backend/tests/test_part19..22_1*.py`.
- **Missing-files check:** All files claimed modified/created in `PART_19` through `PART_22_1` are present in the working tree. None have been staged, committed, pushed, or deployed.

---

## 3. Environment & Database Safety Confirmation

**Status: VERIFIED**

- **Local Development DB:** `localhost/bearlingo` (Alembic revision `i7d1a53b0f64`). Accessed strictly with `assert engine.url.host in ("localhost", "127.0.0.1")` and `SET TRANSACTION READ ONLY` — **0 writes** performed during Part 22.2.
- **Dedicated Test DB:** `localhost/bear_test` (configured in `backend/tests/conftest.py` and explicitly forced via `DATABASE_URL` env var for API & Chrome browser verification).
- **Neon Production / Vercel / GitHub Remote:** **Zero connections, zero queries, zero configuration reads/writes, zero secrets logged.**
- **Local DB Exact Totals (verified read-only):** `languages=7`, `proficiency_levels=41`, `curricula=41`, `modules=106`, `units=136`, `lessons=378`, `exercises=1655` (English A1–C2 subset = `30` modules, `60` units, `300` lessons, `1,315` exercises).
- **Exact Verification Commands Executed:**
  1. `python <scratch>/part22_2_independent_audit.py` (read-only SQL + statistical + validator audit on `localhost/bearlingo`)
  2. `python <scratch>/part22_2_api_and_scoring.py` (live FastAPI `TestClient` API + 24-case scoring matrix on `localhost/bear_test`)
  3. `python <scratch>/part22_2_review_60_lessons.py` (deep review of 60 stratified lessons + 68 Final Assessment items)
  4. `npm run typecheck && npm run build` (in `frontend/`)
  5. `node <scratch>/part22_2_browser_audit.mjs` (Observations 1–3) & `node <scratch>/part22_2_browser_audit_obs45.mjs` (Observations 4–5, 45s hard timeout) against local FastAPI (`bear_test`) + Vite (`5173`)
  6. `pytest -q` (in `backend/` against `bear_test`)
- **Audit Execution Delay Note:** Two earlier browser script runs (`task-2871`, `task-2874`) hung after catching errors because the scratch script's `finally` block omitted `process.exit()` and left the CDP WebSocket handle open (and `task-2874` timed out on Obs 4 because Obs 3's real logout properly invalidated User A's server session cookie). Both were canceled cleanly, diagnosed from logs, and Obs 4–5 completed cleanly in `14s` via the bounded continuation script with `0` duplicate processes.

---

## 4. Part 22 → Part 22.1 Traceability Matrix (Original Part 22 IDs Preserved)

> **Critical Audit Finding:** `PART_22_1_CRITICAL_REMEDIATION_REPORT.md` did **not** preserve original Part 22 IDs from `AUD-006` onward (details reconciled in Section 13). The table below strictly preserves **original Part 22 IDs, titles, and severities**.

| Orig. ID | Original Part 22 Title | Orig. Sev. | Part 22.1 Label & Claim | Actual Files / DB Records Involved | Independent Verification Method | Result | Remaining Risk |
| :--- | :--- | :---: | :--- | :--- | :--- | :---: | :--- |
| **AUD-001** | 99.71% MCQ answer at `options[0]` (no shuffle) | **P0** | `AUD-001`: RESOLVED | `services/curriculum.py` (`permute_mcq_options`, `serialize_exercise_for_learner`), `api/curriculum.py`, `Curricula.tsx` | 20-user × 687-MCQ $\chi^2$ test + live API + live Chrome Final Assessment retry | **PARTIALLY FIXED** *(Backend/API: VERIFIED FIXED; Module/Unit/Final UI retries fail to re-fetch)* | **Medium-High:** UI retry on Module/Unit/Final assessments repeats exact same option order until page refresh (`DEF-22.2-03`). |
| **AUD-002** | 100% `sentence_ordering` uses `rot1` + period cue | **P0** | `AUD-002`: RESOLVED | `en_a1_part1.py` (`_order`), `services/curriculum.py` (`permute_sentence_tokens`, `_strip_display_terminal_punct`), `Curricula.tsx` | Independent cyclic/reverse checker on all 122 DB & 1,830 serialized renders + Chrome submit | **PARTIALLY FIXED** *(DB/API/Grading: VERIFIED FIXED; `LessonDetailPage` UI scrambles chips post-submit)* | **High UX bug:** Post-submit `load(true)` scrambles submitted chips above grading feedback (`DEF-22.2-02`); 101/122 still have capitalized first-word cue (minor). |
| **AUD-003** | `fill_blank` hints leak exact answers (9 reported; 10 actual) | **P0** | `AUD-003`: RESOLVED | `en_a1_part1..3.py`, `en_a2_part1,3.py` (`EX_ID=527,528,564,582,639,703,15,742,749,918`), `content_validator.py` | Individual DB inspection of all 10 IDs + full 275 `fill_blank` scan | **VERIFIED FIXED** | **Low:** 14 legacy non-English starter packs still have hint leaks (out-of-scope for EN). |
| **AUD-004** | Prompt directly prints answer (`EX_ID=1447` `'cushion'`) | **P0** | `AUD-004`: RESOLVED (also fixed `1603`, `1626`) | `en_c1_part2.py`, `en_c2_part2.py` (`EX_ID=1447,1603,1626`), `content_validator.py` | Individual DB inspection of `1447, 1603, 1626` + full 275 `fill_blank` scan | **VERIFIED FIXED** | **Low:** Validator blind spot for unquoted parenthetical leaks (`DEF-22.2-06`). |
| **AUD-005** | Severe MCQ answer length bias (B1–C2, 83.9% C2) | **P1** | `AUD-005`: RESOLVED (185→0 severe) | All `part19/20/21` packs, `content_validator.py` | Full 687 MCQ ratio & strict-longest audit + inspection of all 20 remaining `>=1.5x` | **PARTIALLY FIXED** | **Medium:** `A2 EX_ID=755` (`4.5×`) & `B1 EX_ID=495` (`2.25×`) still exploitable; strict-longest still `61.1%` (B2) & `67.9%` (C2) (`DEF-22.2-05`). |
| **AUD-006** | 0/60 listening studio/Neural audio + 14 A1/A2 missing `transcript_vi`/`audio_source`/`lang_bcp47` | **P1** | Split & relabeled: TTS→`AUD-009 (DEFERRED)`, metadata→`AUD-011 (RESOLVED)` | `part19_en_master/__init__.py` (`_hydrate_part19_metadata`) | Read-only check of all 60 English listening lessons | **PARTIALLY FIXED** *(Metadata: VERIFIED FIXED 60/60; Audio: DEFERRED)* | **High (deferred):** B2–C2 listening still single-voice browser Web Speech TTS (`0/60` studio/Neural audio). |
| **AUD-007** | Writing draft ephemeral/not saved; AI Tutor ignores `?lang=&topic=` | **P1** | `AUD-007`: RESOLVED | `Curricula.tsx`, `AiTutor.tsx`, `api/curriculum.py`, `api/ai_tutor.py` | Live API `TestClient` + live Chrome E2E across A2, B2, C2 + logout/reload/corruption tests | **PARTIALLY FIXED** *(Writing draft & `/status` level switch: VERIFIED; Conversation creation from lesson topic: BROKEN `HTTP 422`)* | **High:** Every Speaking lesson's `"Luyện hội thoại thêm với AI Tutor →"` link leads to `HTTP 422` when creating/sending a conversation (`DEF-22.2-01`). |
| **AUD-008** | Writing `sample_answer` below `word_count_target` (22 reported; 28 actual) | **P1** | `AUD-008`: RESOLVED (28→0) | `en_b2_part1..3.py`, `en_c1_part1..3.py`, `en_c2_part1..3.py`, `content_validator.py` | Full word-count audit of all 60 English writing lessons | **VERIFIED FIXED** | **Low:** `0/60` below target (`2/60` slightly above upper ceiling, benign). |
| **AUD-009** | 8 specific item/grammar/letter-count defects (`EX_ID=40,918,931,271,1138,1562,1668,1706`) | **P1** | Relabeled as `AUD-010`: RESOLVED | `en_a1_part3.py`, `en_a2_part3.py`, `en_b1_part1.py`, `en_b2_part1..2.py`, `en_c2_part1..3.py` | Individual DB inspection of all 8 IDs | **VERIFIED FIXED** | **None.** |
| **AUD-010** | `_norm_text()` lacks curly quote/punct/multi-blank delimiter support | **P1** | Relabeled as `AUD-006`: RESOLVED | `services/curriculum.py` (`_norm_text`, `_strip_outer_sentence_punct`, `_norm_multi_blank`, `grade_exercise`) | 24-case positive & negative scoring matrix | **VERIFIED FIXED** | **Low:** Single-blank vs. multi-blank heuristics cleanly separated; no false positives observed in 24 cases. |
| **AUD-011** | Frontend silently drops `vocabulary_highlights`, `context`, `audio_note` (14 A1/A2 lessons) | **P1** | `AUD-011`: RESOLVED | `frontend/src/types/curriculum.ts`, `frontend/src/pages/Curricula.tsx` | Source inspection + prior/verified rendering check | **VERIFIED FIXED** | **Low:** `listening.recommended_rates` & `lang_bcp47` remain informational metadata only (UI uses fixed `0.75/0.9/1.0x` and `LANG_SPEECH` map). |
| **AUD-012** | Small vocab bank (340 unique), 0% `word_forms/synonyms/antonyms`, dup `corroborate` in B2 | **P2** | Split/relabeled as `AUD-014`/`AUD-015`: DEFERRED/PARTIAL | `part19/20/21` packs (`id=283`, `id=296`) | Full DB vocab reconciliation (`341` total, `340` unique, `corroborate: 2`) | **DEFERRED** | **Medium:** Vocab volume and duplicate `corroborate` remain unchanged (intentional per scope). |
| **AUD-013** | B1 reading FK 11.6; C1/C2 reading passages short (171–233w) | **P2** | `AUD-013`: DEFERRED | `part20/21` packs | Reading length audit across 60 sampled lessons | **DEFERRED** | **Medium:** C1/C2 reading remains ~180–233w (intentional per scope). |
| **AUD-014** | True/False polarity skew (~70/30 across 5/6 levels) | **P2** | Relabeled as `AUD-017`: RECORDED | All `true_false` items | DB polarity count audit | **NOT FIXED / DEFERRED** | **Low-Medium:** Skew persists (C1 `10T/25F`, C2 `26T/12F`, B1 `9T/22F`, A2 `8T/18F`, B2 `11T/22F`). |
| **AUD-015** | Grammar syllabus gaps (A1 articles/object pronouns/plurals, B1/B2 Question Tags, dup Participle Clauses in B2, C1/C2 `comparison`/`exceptions`) | **P2** | **OMITTED** from Part 22.1 table (`AUD-015` reused for editorial polish) | `part19/20/21` packs | Direct comparison of Part 22 vs. Part 22.1 tables + DB lesson audit | **NOT FIXED (DROPPED FROM TRACKING)** | **Medium:** Gaps remain untracked if not restored to backlog. |
| **AUD-016** | C2 title typo `"Rewriting a Evasive Crisis Statement"` (`id=367`) | **P2** | Folded into `AUD-010`: RESOLVED (`AUD-016` reused for acoustic scoring) | `en_c2_part2.py` (`id=367`) | DB lesson title check | **VERIFIED FIXED** | **None.** |
| **AUD-017** | 11 dev-slug / `"Part 18"` / raw backtick leaks in learner text | **P2** | Relabeled as `AUD-012`: RESOLVED | `en_b1_part1.py`, `en_c1/c2` packs, `content_validator.py` | Regex scan across all 300 lessons (`0` matches) | **VERIFIED FIXED** | **None.** |
| **AUD-018** | Metadata & display polish (`lacuna` IPA, `accepted[]` case-dups, `matching` `JSON.stringify`, A1/A2 `word_count_target`) | **P3** | `AUD-018`: RESOLVED (`matching` only; others folded elsewhere) | `Curricula.tsx` (`formatExpectedAnswer`), `en_a1_part1.py` (`_fill`), `part19/__init__.py`, `en_c2_part3.py` | Source & DB inspection | **PARTIALLY FIXED** | **Low:** `matching`, `lacuna`, `_fill` dedup & A1/A2 `word_count_target` fixed; `speaking.pronunciation_focus` & `evaluation_criteria` still missing on 22/60 speaking lessons (`recommended_rates` still unused). |

### Accuracy Assessment of Part 22.1's Claim: *"All in-scope P1 resolved"*
- **Verdict on Claim:** **NOT ACCURATE (OVERSTATED).**
  1. Original **`AUD-007` (P1)** was claimed `RESOLVED`, but live testing proved its Speaking → AI Tutor conversation handoff **fails with `HTTP 422`** (`DEF-22.2-01`).
  2. Original **`AUD-006` (P1)** was split without keeping its original ID — its metadata sub-item was fixed while its primary TTS-only defect was deferred under a reassigned ID (`AUD-009`).
  3. Original **`AUD-005` (P1)** eliminated all `185` severe (`ans_len >= 40, ratio >= 1.5x, diff >= 25`) items, but left exploitable short-answer bias (`A2 EX_ID=755` at `4.5×`, `B1 EX_ID=495` at `2.25×`) and elevated B2/C2 strict-longest rates (`61.1%` / `67.9%`).

---

## 5. Independent MCQ Verification

**Backend/API Status: VERIFIED | Assessment UI Retry Status: VERIFIED (DEFECT)**

### 5.1 Independent Statistical Fairness Test (`N = 13,740` Serialized Renders)
Queried all `687` English MCQs from `localhost/bearlingo` and serialized each across 20 distinct users (`user_id = 1..20`, `attempt_seed = 0`):
- **Slot Distribution:** Slot 0 = `3,495 (25.44%)`, Slot 1 = `3,431 (24.97%)`, Slot 2 = `3,410 (24.82%)`, Slot 3 = `3,404 (24.77%)`.
- **Goodness-of-Fit:** $\chi^2(\text{df}=3) = 1.514$ (well below $\chi^2_{0.05, 3} = 7.815$; consistent with uniform $25\%$ randomness).
- **Cross-User Independence (`user_id=101` vs `202`):** Exact identical 4-option ordering occurred on `18/687 (2.62%)` MCQs (expected random chance $1/24 = 4.17\%$).
- **Retry Independence (`attempt_seed=0` vs `1`):** Exact identical ordering occurred on `26/687 (3.78%)` MCQs (expected random $4.17\%$).
- **Live Backend API Check (`bear_test`):**
  - `GET /lessons/{id}`: `1/1` MCQ differed between User A & User B; `0` leaked keys.
  - `GET /modules/{id}/assessment`: `1/2` MCQs differed; `0` leaked keys.
  - `GET /units/{id}/assessment`: `1/1` MCQ differed; `0` leaked keys.
  - `GET /curricula/{id}/final-assessment`: `8/8` MCQs differed between User A & User B; after 1 submission (`POST .../final-assessment/submit`), a subsequent `GET` changed option order on **`7/8` MCQs** (proving backend `attempt_seed` increments properly).

### 5.2 Confirmed Frontend Retry Defect (`DEF-22.2-03`)
- **Location:** `frontend/src/pages/Curricula.tsx` (`ModuleAssessmentPage` lines 1396–1435 & `ScopedAssessmentPage` lines 1437–1487).
- **Evidence (Live Chrome `OBSERVATION 1`):** Opened C2 Final Assessment, recorded Q1's 4 displayed options (`["Far was it...", "Ostensibly...", "Ostentatiously...", "Suffices..."]`), submitted, clicked `"Làm lại bài tập"`, and recorded Q1's options again — **identical order (`changedWithoutRefresh: false`)**.
- **Root Cause:** Neither `submit` nor `onRetry` re-fetches the assessment endpoint; React continues rendering the stale initial `exercises` array from mount.

### 5.3 Independent Re-Evaluation of the 20 Remaining `ratio >= 1.5x` MCQs & Strict-Longest Rates
- **Strict-Longest Rates Across All 687 MCQs:** A1 `37/112 (33.0%)`, A2 `41/120 (34.2%)`, B1 `62/119 (52.1%)`, **B2 `69/113 (61.1%)`**, C1 `61/111 (55.0%)`, **C2 `76/112 (67.9%)`** (down from `77.9%` B2 and `83.9%` C2, but still above uniform `25%`).
- **Breakdown of the 20 Remaining `ratio >= 1.5x` Items:** `8` in A1, `7` in A2, `3` in B1, `1` in B2 (`EX=1269`: `'unsubstantiated'` vs 10-char words — benign single-word vocab), `1` in C1 (`EX=1469`: `'call into question'` vs 2-word verbs — benign), `0` in C2.
- **Confirmed Exploitable Items Remaining (`DEF-22.2-05`):**
  - **`A2 EX_ID=755` (`4.50×`, `diff=30.3`):** Correct answer `'Một chút dầu ô liu (a little olive oil)'` (`39` chars, includes English gloss) vs. `['Nước mắm', 'Sữa tươi', 'Nước tương']` (`8.7` avg chars). Trivially exploitable; bypassed the validator by 1 character (`39 < 40`).
  - **`B1 EX_ID=495` (`2.25×`, `diff=23.3`):** Correct answer `'The client asked for updated budget slides'` (`42` chars) vs. `['Minh is sick', 'Lan is on vacation', 'The meeting room is closed']` (`18.7` avg chars).
  - **`A1 EX_ID=540` (`2.04×`), `587` (`2.06×`), `699` (`2.05×`), `690` (`1.92×`), `710` (A1 Final Q10, `1.76×`, `diff=23.7`):** Moderate visual length cue remaining in A1/A2 comprehension items.

---

## 6. Sentence-Ordering Verification (All 122 Exercises)

**DB/API/Grading Status: VERIFIED | `LessonDetailPage` Post-Submit UI Status: VERIFIED (DEFECT)**

Using an independent cyclic/reverse/identity checker (not calling `app._is_predictable_order`):
- **Population Breakdown:** `122/122` exercises have `4+` tokens (`0` two-word, `0` three-word); `7/122` contain repeated words (case-insensitive).
- **Canonical DB `payload.words`:** `0/122` identity, `0/122` reverse, `0/122` cyclic shift (`rot1..rotN-1`).
- **Serialized API `payload.words` (`122 × 5 users × 3 attempts = 1,830` renders):**
  - `0/1,830` identity, reverse, or cyclic shift.
  - `0/1,830` trailing punctuation leaks (`.?!。？！` cleanly stripped on all display tiles).
  - Cross-user variation (`user 101` vs `202`): `0/122` shared exact order. Retry variation (`attempt 0` vs `1`): `1/122` random collision (`0.82%`).
  - Informational cue: `101/122 (82.8%)` still retain a capitalized first token (standard pedagogical scaffolding in English ordering tasks, noted transparently).
- **Scoring Integrity:** `122/122` passed when submitting stripped display tokens; `0/122` false-passed when submitting reversed order.
- **Confirmed Post-Submit UI Defect (`DEF-22.2-02`):**
  - **Location:** `frontend/src/pages/Curricula.tsx` (`LessonDetailPage.submit` line 838 + `ExerciseRunner` `pickedOrderIndices` state).
  - **Live Chrome Proof (`OBSERVATION 2`):** Submitted canonical order `["Where insulated technocracy", "breeds alienation,", "unmoored populism", "courts", "systemic catastrophe"]` on C2 Capstone. Immediately upon response, `load(true)` updated `lesson.exercises` to the next attempt's shuffled `words`, causing the rendered answer tray chips to mutate to `["systemic catastrophe", "unmoored populism", "courts", "breeds alienation,", "Where insulated technocracy"]` (`corruptedDisplayAfterSubmit: true`) right above `"✓ Chính xác!"`.

---

## 7. Answer Leakage & Scoring Verification

**Status: VERIFIED**

### 7.1 Deep Recursive Answer Leakage Inspection
Scanned all serialized learner payloads across `GET /lessons/{id}`, `GET /modules/{id}/assessment`, `GET /units/{id}/assessment`, and `GET /curricula/{id}/final-assessment` for `correct_answer`, `answer`, `expected_answer`, `expected`, `solution`, and nested objects:
- **Result:** `0` leaked keys across all 4 endpoints and all 687 MCQs / 122 `sentence_ordering` / 275 `fill_blank` / 183 `true_false` / 48 `matching` exercises.
- **Individual Verification of All 10 Original Hint Leaks + All 3 Prompt Leaks:**
  - `EX 527, 528, 564, 582, 639, 703, 15, 742, 749, 918`: All 10 `payload.hint` values verified rewritten to structural/grammatical hints containing zero exact answer text.
  - `EX 1447` (`'cushion'`), `EX 1603` (`'Search'`), `EX 1626` (`'Surely'`): All 3 prompts verified clean of quoted direct answers.

### 7.2 9-Type Scoring Matrix (24 Positive & Negative Edge Cases)
Executed `part22_2_api_and_scoring.py` directly against `grade_exercise()`:
- **Result:** **`24/24` matched expected outcomes (`0` false positives, `0` false negatives)**:
  - Covered all 9 exercise types (`multiple_choice`, `reading_comprehension`, `listening_comprehension`, `vocabulary_practice`, `grammar_practice`, `true_false`, `matching`, `fill_blank`, `sentence_ordering`).
  - Verified Unicode NFKC (`ｈｅｌｌｏ.` → `True`), curly apostrophe (`don’t` == `don't` → `True`), omitted apostrophe (`dont` != `don't` → `False`), multi-blank `,`/`;`/`/` delimiters (`on, at`, `on / at`, `on; at.` → `True`), swapped multi-blank (`at, on` → `False`), single-blank comma rejection (`in, time` != `in time` → `False`), `matching` swap/missing-key rejection (`False`), and repeated-word `sentence_ordering` exact-order enforcement.

---

## 8. Writing Draft Security & Persistence Verification

**Status: VERIFIED (with minor UX/shared-device hardening notes)**

- **Storage Mechanism:** Strictly browser `localStorage` (NOT server-side persistence), keyed by `bearlingo_writing_draft_u${user.id}_l${lessonId}` (`Curricula.tsx:762`), with `try/catch` guards around all storage calls.
- **Verified Behaviors (Live Chrome `OBSERVATION 3` + code review):**
  - **Refresh persistence:** Verified restored verbatim across full `Page.reload`.
  - **Corrupted `localStorage` resilience:** Injecting `{corrupted_json: [invalid` into the draft key and reloading did **not** crash the lesson (`corruptedDidNotCrash: true`) because drafts are stored and read as raw strings rather than `JSON.parse()`.
  - **Cross-account UI isolation:** Logging out as User A (`POST /api/v1/auth/logout`) and logging in as User B in the same browser showed an **empty textarea** (`userBSeesEmptyTextarea: true`). Logout also genuinely revoked User A's server session cookie.
  - **Explicit clear:** `"Xóa bản nháp"` removes the `localStorage` key and persists empty after reload.
- **Minor Gaps Documented:**
  1. **Shared-device residual storage (`Layouts.tsx:38`):** Clicking `"Đăng xuất"` does not purge `bearlingo_writing_draft_*` keys from `localStorage` (`lsKeysAfterLogoutCount: 1`). While isolated in the UI by `user.id`, raw essay text remains readable via browser DevTools on shared/public computers.
  2. **Non-sync disclosure (`Curricula.tsx:1333`):** The UI states `"lưu cục bộ trên trình duyệt — chưa chấm điểm tự động"`, which is accurate, but does not explicitly mention *"không tự động đồng bộ giữa các thiết bị"*.

---

## 9. AI Tutor Handoff Verification

**Status: VERIFIED (CRITICAL RUNTIME DEFECT FOUND — `DEF-22.2-01`)**

Tested end-to-end across **A2 (`en-a2-u1-l4`), B2 (`en-b2-l04`), and C2 (`en-c2-u10-l5`)** in live Chrome (`OBSERVATION 4–5`) AND live FastAPI `TestClient`:

1. **What Works (`VERIFIED`):**
   - Clicking `"Luyện hội thoại thêm với AI Tutor →"` navigates with `lang=en&level=<A2|B2|C2>&mode=conversation&topic=<lesson.title>`.
   - `AiTutor.tsx` parses/validates `useSearchParams()`, updates the dropdowns (`lang="en"`, `level="A2"|"B2"|"C2"`), and **genuinely calls `GET /api/v1/ai-tutor/status?language_code=en&level_code=<A2|B2|C2>`** (confirmed via CDP network logs: `200 /ai-tutor/status?language_code=en&level_code=A2`, `B2`, `C2`). Backend `learner_context.curriculum_title` matches the exact level (`English A2`, `English B2`, `English C2`) — NOT silently stuck on English A1.
   - Invalid URL parameters (`?lang=xx&level=Z9&mode=bogus&topic=`) safely fall back to `en / A1` with `0` console errors (`OBSERVATION 5`).
   - Writing handoff (`mode=writing`) calls `POST /api/v1/ai-tutor/writing/check` with `{ text, language_code, level_code }`, which passes backend validation (though `topic`/`lesson_id` are not forwarded to `/writing/check`).
2. **Confirmed Runtime Defect (`DEF-22.2-01` — `HIGH`):**
   - **Location:** `backend/app/api/ai_tutor.py:72, 551-556` vs. `frontend/src/pages/Curricula.tsx:1255` & `frontend/src/pages/AiTutor.tsx:118, 246`.
   - **Live Evidence:**
     - `TestClient`: `POST /api/v1/ai-tutor/conversations` with `mode="conversation", topic="<C2 Capstone title>"` → **`HTTP 422 {"detail":"Chủ đề hội thoại không hợp lệ."}`**. Even short custom topic `"C2 Viva Defense"` → **`HTTP 422`**. Only hardcoded slugs in `CONVERSATION_TOPICS` (e.g., `"travel"`) returned `201`.
     - Live Chrome (`OBSERVATION 4 [AI Tutor Handoff C2]`): Clicked `"Luyện hội thoại thêm với AI Tutor →"` on C2 Capstone, then clicked `+ Mới` → network received **`422 http://127.0.0.1:5173/api/v1/ai-tutor/conversations`** and UI displayed red alert **`"Chủ đề hội thoại không hợp lệ."`**!
   - **Secondary Length Mismatch:** `AiTutor.tsx:118` truncates `qTopic` to `160` chars, while Pydantic `CreateConversation.topic` enforces `max_length=100` (`api/ai_tutor.py:72`), causing an additional validation failure on long lesson titles.

---

## 10. Academic Content Quality Review (60 Stratified Lessons + All 68 Final Assessment Questions)

> **Review Scope Transparency:** This review combines **100% automated DB verification** with **AI-assisted qualitative linguistic inspection** of **60 stratified lessons** (`10` per level A1–C2: Unit 1 Lessons 1–5, Unit 6 Lessons 1–4, and Unit 10 Lesson 5 Capstone — spanning Vocabulary, Grammar, Reading, Listening, Speaking, and Writing) plus **100% of all 68 Final Assessment questions** (`10` A1, `10` A2, `12` B1, `12` B2, `12` C1, `12` C2). **No independent human native-speaker panel review has occurred**; this is stated explicitly rather than implied.

- **Grammar & Vocabulary Accuracy (`VERIFIED` across 60L + 68 FA):** Zero grammatical errors or L1 transfer slips found in the 60 sampled lessons or 68 Final Assessment questions (`EX_ID=40` properly corrected to `"he is an engineer"`; the single regex hit `'a English'` in `en-a1-greetings-to-be` was verified to be an intentional `common_mistake` counter-example).
- **CEFR Vertical Progression (`VERIFIED`):** Genuine progression from survival To Be / daily routines (A1) → Past/Present Perfect/First Conditional (A2) → Narrative Tenses/Reported Speech/Second Conditional (B1) → Past Modals/Mixed Conditionals/Concession/Counterargument Essay (B2) → Negative Inversion/Clefting/Epistemic Hedging/Mandative Subjunctive (C1) → Semantic Prosody/`lest`/Litotes/Nominative Absolutes/Concessive Verb Fronting/Free Indirect Discourse/Epistemology/Tri-Register Agility/Viva Voce Defense (C2).
- **Final Assessment Quality (`68/68` reviewed):**
  - All 68 questions have clear stems, unambiguous answers, and substantive Vietnamese explanations.
  - C2 Final Assessment distractor balance improved markedly (from 8/8 strictly longest in Part 22 to 4/8; Q1, Q3, Q9 now have the correct answer as the *shortest* option; max ratio on Q12 is `1.36×`).
  - Minor residual: `A1 Final Q10 (EX_ID=710)` still has a `1.76×` length ratio (`55` vs `31.3` avg chars).
- **Writing Samples (`60/60` verified):** All 60/60 writing lessons now include `word_count_target` and meet or exceed the lower bound (`0` below target; e.g., B2 Capstone `229w` in `220–260`, C1 Capstone `289w` in `280–320`, C2 Capstone `333w` in `330–390`).
- **Remaining Pedagogical Weaknesses Confirmed:**
  - `22/60` Speaking activities (primarily B2–C2 Capstones & Units) still lack structured `evaluation_criteria` / `tips` (`has_guidance=38/60`).
  - C1–C2 reading passages remain ~`171–233` words (deferred from Part 22).
  - Core vocabulary flashcards remain `340` unique items across all 6 levels, with `corroborate` still duplicated in B2 (`id=283`, `id=296`) and `0%` structured `word_forms/synonyms/antonyms` (deferred).
  - Grammar syllabus gaps from original `AUD-015` remain unaddressed.

---

## 11. Listening & Speaking Transparency Review (All 60 English Listening & 60 Speaking Lessons)

**Status: VERIFIED**

- **All 60 English Listening Lessons (`localhost/bearlingo`):**
  - Recorded studio audio: **`0 / 60`** (`has_audio_url = 0`)
  - Neural TTS: **`0 / 60`**
  - Browser Web Speech TTS (`audio_status = "tts_only"`, `audio_source = "web_speech_tts"`): **`60 / 60 (100%)`**
  - `transcript` present: **`60 / 60 (100%)`**
  - `transcript_vi` present: **`60 / 60 (100%)`** (fixed from `46/60`)
  - `lang_bcp47` present: **`60 / 60 (100%)`** (fixed from `40/60`)
- **UI Honesty (`Curricula.tsx:1076-1114`):** Displays amber badge `"Nguồn phát: TTS trình duyệt + Transcript (chưa có audio phòng thu)"` whenever `audio_status !== 'studio_audio'`, plus graceful transcript fallback if `speechSynthesis` is absent. Does **not** imply recorded or neural audio.
- **Speaking Transparency (`api/ai_tutor.py:706-751` & `AiTutor.tsx`):** `POST /ai-tutor/speaking/feedback` explicitly returns `pronunciation_evaluated: false`, `evaluation_scope: "text_grammar_vocabulary_expression"`, and a visible Vietnamese `disclaimer` rendered in `AiTutor.tsx`. No false acoustic pronunciation scoring claims exist.

---

## 12. Validator & Regression Test Results

### 12.1 Synthetic Stress-Test of `content_validator.py` (14 Synthetic Cases)
Executed independent synthetic valid & invalid exercises against `validate_exercise(ex, strict=True)`:
- **10/14 Detected Properly:** exact hint leak, substring hint leak, valid choice-pool hint (no false fail), quoted prompt leak, letter-count mismatch, case-duplicate MCQ options, severe MCQ length bias, 4-word `rot1` `sentence_ordering`, mismatched `sentence_ordering` tokens, duplicate `matching` right values.
- **4 Confirmed Validator False-PASS Blind Spots (`DEF-22.2-06`):**
  1. `prompt_leak_unquoted_parenthetical`: `"Điền động từ (cushion) vào chỗ trống: ___"` → **NOT detected** (regex only inspects single/double-quoted text).
  2. `mcq_len_bias_borderline_short`: `ans_len < 40` with extreme ratio (`19` vs `3.7` = `5.1×`, matching real `A2 EX_ID=755` at `39` vs `8.7` = `4.5×`) → **NOT detected** due to hard `ans_len >= 40` gate.
  3. `so_3words_rot1` & `so_3words_reverse`: 3-word cyclic/reverse `sentence_ordering` → **NOT detected** because `_is_predictable_order` restricts reverse/cyclic checks to `n >= 4`.
  4. Level-assignment / cross-curriculum coherence & broken non-curriculum references are not checked by `validate_master_curriculum()`.
- **Non-English Legacy Scope Note:** Strict leakage checks are intentionally gated under `strict=True` so existing Part 16 tests pass while `14` legacy non-English starter hint leaks (Parts 15–16) remain unblocked until Parts 23+.

### 12.2 Executed Test Suites & Builds (Fresh Runs in Part 22.2)
| Suite / Check | Exact Command | Environment | Result | Notes |
| :--- | :--- | :--- | :---: | :--- |
| Backend Full Suite | `pytest -q` (`backend/`) | `localhost/bear_test` | **PASS (`123 passed, 0 failed, 1 warning`, 165.23s)** | Zero tests modified, skipped, or weakened |
| Frontend Typecheck | `npm run typecheck` (`frontend/`) | Local | **PASS (`0` errors)** | `tsc --noEmit` |
| Frontend Build | `npm run build` (`frontend/`) | Local | **PASS (`66` modules, `1.20s`)** | Vite production bundle clean |
| Independent API & Scoring Matrix | `part22_2_api_and_scoring.py` | `localhost/bear_test` | **PASS (24/24 scoring) + DEFECT (`422` AI Tutor conv)** | Proved `DEF-22.2-01` live |
| Independent Chrome Browser Audit | `part22_2_browser_audit.mjs` + `obs45.mjs` | Local FastAPI (`bear_test`) + Vite | **COMPLETED (3 DEFECTS CONFIRMED LIVE)** | Proved `DEF-22.2-01`, `DEF-22.2-02`, `DEF-22.2-03` live |

---

## 13. Reconciliation of Previous Report Inconsistencies

1. **Part 22 Vocabulary Count (`331` vs `341` vs `340`):**
   - **Actual Live DB Truth:** Across all 300 English lessons, there are **`341` total vocabulary entries** (`340` unique words; `corroborate` appears twice in B2 at `id=283` and `id=296`). Across `skill_focus='vocabulary'` lessons only, there are `322` entries (`321` unique), plus `19` vocabulary entries attached to legacy non-vocabulary lessons (`3` in A1 grammar, `2` in B1 listening, `8` in C1 grammar/writing/reading, `6` in C2 grammar/writing: `322 + 19 = 341`).
   - **Source of `331`:** `PART_22_INDEPENDENT_ACADEMIC_AUDIT.md` Section 1 and the Section 5 heading erroneously stated `331` (an arithmetic/drafting typo carried from an early count before summing the Section 5 table: `53+50+52+52+68+66 = 341`), while the Section 5 table Total row correctly printed `341` total / `340` unique.
2. **Part 22.1 Finding ID & Title Mismatches:**
   - `PART_22_1_CRITICAL_REMEDIATION_REPORT.md` shifted IDs from `AUD-006` onward without cross-referencing original Part 22 numbers:
     - Orig `AUD-006` (Listening TTS + A1/A2 metadata) → split into `AUD-009` & `AUD-011`.
     - Orig `AUD-009` (8 exercise defects) → relabeled `AUD-010`.
     - Orig `AUD-010` (`_norm_text()` normalization) → relabeled `AUD-006`.
     - Orig `AUD-012` (Vocab size + dup `corroborate`) → split into `AUD-014` & `AUD-015`.
     - Orig `AUD-014` (T/F skew) → relabeled `AUD-017`.
     - Orig `AUD-015` (Grammar syllabus gaps) → **dropped completely**.
     - Orig `AUD-016` (C2 `"a Evasive"` typo) → merged into `AUD-010`; `AUD-016` reused for acoustic scoring.
     - Orig `AUD-017` (11 dev-slug/backtick leaks) → relabeled `AUD-012`.
3. **The 20 Remaining MCQ Length-Ratio Cases:**
   - Confirmed exact count = **`20`** (`8` A1, `7` A2, `3` B1, `1` B2, `1` C1, `0` C2). Part 22.1 dismissed all 20 as benign short items, whereas independent inspection proved **`A2 EX_ID=755` (`4.5×`, `diff=30.3`)** and **`B1 EX_ID=495` (`2.25×`, `diff=23.3`)** remain clearly exploitable.
4. **Claimed Issue Counts vs. Actual Listed IDs:**
   - Part 22 reported `9` hint leaks (actual `10`, including `528` noted parenthetically), `1` prompt leak (actual `3`, missing C2 `1603` & `1626`), and `22` short writing samples using a `-10w` tolerance (actual `28` under strict lower bound). Part 22.1 accurately documented and fixed all three corrected sets (`10`, `3`, `28`).
5. **Claimed Database Totals vs. Actual Local Database Totals:**
   - **Exact Match (`VERIFIED`):** Local DB totals `(7, 41, 41, 106, 136, 378, 1655)` and English A1–C2 totals `(30M, 60U, 300L, 1,315Ex)` match `PART_21`, `PART_22`, and `PART_22_1` 100%.

---

## 14. Remaining Defects & Risks

| Defect ID | Severity | Location | Verified Defect & Evidence | Recommended Remediation |
| :--- | :---: | :--- | :--- | :--- |
| **DEF-22.2-01** | **High** | `backend/app/api/ai_tutor.py:72, 551-556`, `frontend/src/pages/AiTutor.tsx:118` | Lesson Speaking → AI Tutor handoff sends `mode=conversation&topic=<lesson.title>`, causing **`HTTP 422 ("Chủ đề hội thoại không hợp lệ.")`** on `+ Mới` / send. Also `max_length=100` vs frontend `slice(0, 160)`. | Allow sanitized custom lesson topics in `mode="conversation"` (up to `160` chars) OR pass `lesson_id` + default allowlisted topic with `custom_topic` context; add end-to-end API+UI test that actually creates & sends a handed-off conversation. |
| **DEF-22.2-02** | **High** | `frontend/src/pages/Curricula.tsx:838`, `ExerciseRunner` | Post-submit `await load(true)` swaps `lesson.exercises` to the next `attempt_seed` while `result` is still shown, scrambling `sentence_ordering` chips mapped by `pickedOrderIndices`. | Do NOT overwrite active `exercises` while `result !== null`; defer re-fetching exercises until the user clicks `"Làm lại bài tập"` (`onRetry`), or store submitted strings alongside indices. |
| **DEF-22.2-03** | **Medium-High** | `frontend/src/pages/Curricula.tsx:1396-1487` | `ModuleAssessmentPage` & `ScopedAssessmentPage` never re-fetch exercises on `"Làm lại bài tập"`, so UI retries reuse identical option order until manual page refresh. | Extract `load()` callback in both pages and invoke `load()` inside `onRetry` so each retry renders the new backend `attempt_seed` permutation. |
| **DEF-22.2-04** | **Medium** | `PART_22_1_CRITICAL_REMEDIATION_REPORT.md` | Renumbered original Part 22 IDs (`AUD-006..018`) and dropped original `AUD-015` (Grammar syllabus gaps). | Preserve original Part 22 IDs in future tracking and restore `AUD-015` to the backlog. |
| **DEF-22.2-05** | **Medium** | `en_a2_part1.py` (`EX_ID=755`), `en_b1_part1.py` (`EX_ID=495`), B2/C2 MCQs | `EX_ID=755` (`4.5×` with English parenthetical) & `EX_ID=495` (`2.25×`) remain exploitable; B2 (`61.1%`) & C2 (`67.9%`) strict-longest rates remain elevated. | Balance distractors on `EX_ID=755`, `495`, and `710`; tighten length-ratio threshold in `content_validator.py`. |
| **DEF-22.2-06** | **Low-Medium** | `backend/app/services/content_validator.py`, `Layouts.tsx`, `Curricula.tsx` | 3 validator false-PASS blind spots (unquoted parenthetical prompt leaks, `ans_len < 40` extreme ratio `>=2.5×`, 3-word cyclic/reverse SO); Writing draft notice lacks explicit "không đồng bộ giữa các thiết bị"; logout leaves `localStorage` draft keys on shared devices. | Harden `validate_exercise()` for those 3 cases; refine Writing draft disclaimer; optionally clear or prompt-clear drafts on logout. |
| **Deferred (Part 22)** | **P1–P2 Backlog** | `AUD-006` (TTS-only), `AUD-012` (vocab bank + dup `corroborate`), `AUD-013` (C1/C2 passage length), `AUD-014` (T/F skew), `AUD-015` (grammar gaps), 14 non-EN starter hint leaks | Explicitly deferred outside Part 22.1 scope; tracked transparently. | Schedule in dedicated Audio/Content Enrichment & Parts 23+ non-English sprints. |

---

## 15. Recommended Next Phase

**Verdict: `CONDITIONAL PASS`** — Core English A1–C2 curriculum and P0 psychometric fixes are independently verified and strong, **but do NOT release to Production or clone patterns to the next language until a focused micro-remediation (Part 22.3, ~1–2 hours)** resolves the 3 live runtime/UI defects discovered in this audit:

1. **Fix `DEF-22.2-01` (AI Tutor Conversation Handoff `HTTP 422`):** Support sanitized lesson topics (up to `160` chars) in `POST /api/v1/ai-tutor/conversations` and verify live creation + message turn in both `pytest` and Chrome E2E.
2. **Fix `DEF-22.2-02` & `DEF-22.2-03` (`Curricula.tsx` Assessment/Lesson Retry Lifecycle):** Keep submitted `exercises` frozen while `result` is displayed on `LessonDetailPage`, and re-fetch fresh `attempt_seed` permutations inside `onRetry` across `LessonDetailPage`, `ModuleAssessmentPage`, and `ScopedAssessmentPage`.
3. **Quick Content & Validator Hardening (`DEF-22.2-05`, `DEF-22.2-06`):** Fix `EX_ID=755` & `EX_ID=495`, add the 3 validator guards (unquoted parenthetical prompt leak, `ans_len < 40` extreme `>=2.5×` length ratio, 3-word cyclic/reverse `sentence_ordering`), and add explicit cross-device non-sync text on Writing drafts.
4. **Re-run Targeted Verification → Release Gate:** Once those 3–4 items pass live verification, English A1–C2 will be genuinely solid as the blueprint for the next language curriculum (and ready for a safe Production commit/backup/seed/deploy cycle upon explicit user approval).
