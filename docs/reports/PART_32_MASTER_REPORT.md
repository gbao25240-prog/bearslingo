# BEARLINGO PART 32 — JAPANESE JLPT N5–N4 MASTER CURRICULUM & NATIVE AUDIO PIPELINE

**Master Implementation, Quality Verification & Release Readiness Report**

| Metadata | Value |
|---|---|
| **Project** | BEARLINGO (BEAR Ecosystem) |
| **Part** | Part 32 — Japanese JLPT N5–N4 Master Curriculum & Native Audio Pipeline |
| **Date** | 2027-01-02 |
| **Execution Mode** | Single Primary Agent (no `/swarm`, no subagents) |
| **Feature Branch** | `feature/part32-japanese-master-curriculum` |
| **Base Branch / Commit** | `master` @ `a1d33ae3df29528c6d121e8b63aa2fda392065ab` |
| **Pull Request** | https://github.com/gbao25240-prog/bearslingo/pull/5 (Open — NOT merged) |
| **Database Migration** | None required — remains on Alembic head `l0a4d86e3c97` (44 verified tables) |
| **Production Status** | Unchanged — zero Neon Production mutations, zero Vercel Production deployments |
| **Overall Verdict** | **CONDITIONALLY READY** *(Implementation Complete; Automated & Agent-Validated; Native-Speaker Pedagogical Review & Production Seed Approval Pending)* |

---

## 1. Executive Summary

Part 32 upgrades BEARLINGO's Japanese **JLPT N5** (`ja-n5-starter`) and **JLPT N4** (`ja-n4-te-form-daily`) from starter shells (2 N5 lessons and 3 N4 lessons) into full, original, pedagogically structured **Master Curricula** aligned with BEARLINGO's strict `validate_master_curriculum()` standard (matching the structural and psychometric rigor established for English A1–C2 in Parts 19–22.3).

### Key Delivered Outcomes
- **JLPT N5 Master Curriculum (`ja-n5-starter`)**: 5 Modules, 8 Units, **40 full lessons**, **216 graded exercises** (160 lesson + 24 unit + 20 module + 12 final), complete **46 Hiragana + 46 Katakana** + Dakuten/Handakuten/Yōon/Sokuon/Long Vowels/Mora pronunciation foundations, **105 unique N5 Kanji cards**, and progressive Romaji fade-out after Module 1.
- **JLPT N4 Master Curriculum (`ja-n4-te-form-daily`)**: 5 Modules, 8 Units, **40 full lessons**, **216 graded exercises** (160 lesson + 24 unit + 20 module + 12 final), **102 unique N4 Kanji cards** (**205 cumulative unique Kanji** across N5–N4), true N4 progression without repeating N5 basics (Plain Form, Nominalization, Relative Clauses, 6 Expanded て-forms, Potential Form, Transitivity, 4 Conditionals, Reason/Contrast/Purpose, Advice/Obligation/Expectation, Giving/Receiving, Volitional/Decisions, Reported Speech/Uncertainty, Passive/Causative, and Keigo Foundations).
- **Zero-Disruption Legacy Preservation**: All 5 legacy Japanese slugs (`ja-n5-intro-desu`, `ja-n5-l01-particles-ni-de-o`, `ja-n4-te-mo-ii-koto`, `ja-n4-l01-permission-potential-form`, `ja-n4-p18-listening-station`) retain their exact primary key IDs in-place, preserving 100% of existing enrollments, lesson progress, submissions, and SRS states.
- **Canonical Vocabulary & SRS Expansion**: Canonical Japanese `vocabulary_entries` expanded from **136 → 541** (+405 net new entries across N5–N4, total corpus **1,843** across 7 languages, **1,151** lesson-vocabulary links) with **0 warnings, 0 repeated examples, 0 bad Kana metadata, 0 duplicates, and 0 resets** of `user_vocabulary_states`.
- **Honest Audio Pipeline**: Expanded Japanese Listening Activities (`5 → 11` total; `+3 N5`, `+3 N4`) and Pronunciation Drills (`5 → 11` total; `+3 N5`, `+3 N4`) with **100% transparent provenance** (`source_type="browser_tts"`, `audio_url=None`, `quality_status="fallback_tts"`). Zero fabricated audio URLs and zero misrepresentation of TTS as native studio recordings.
- **Japanese Typography & Kana/Kanji UI Polish**: Added system Japanese font stack (`.ja-text` / `[lang="ja"]`) in `frontend/src/styles/index.css` (zero paid/unlicensed fonts) and interactive Kana chart (tap-to-pronounce 0.75x Web Speech `ja-JP`) + Kanji study cards (`On`/`Kun`/examples) in `frontend/src/pages/Curricula.tsx`.

---

## 2. Skills Audit & Applied Skills

Only verified, genuinely installed skills were read and applied during Part 32:

| Skill | Verified Location | How Applied in Part 32 |
|---|---|---|
| `language-curriculum-design` | `.agents/skills/language-curriculum-design/SKILL.md` | Enforced strict JLPT N5–N1 framework separation (never mixing CEFR labels), Kana-before-Kanji spiral sequencing, and non-overlapping N5→N4 progression. |
| `assessment-design` | `C:\Users\PC\.gemini\config\skills\assessment-design\SKILL.md` | Guided application-level exercise prompts, plausible balanced distractors (catching and fixing 5 length-biased MCQs), and explanatory Vietnamese feedback. |
| `testing` | `C:\Users\PC\.gemini\config\skills\testing\SKILL.md` | Structured deterministic integration, double-seed idempotency, legacy ID preservation, and full 171-test regression verification. |
| `frontend-design` / `design-taste-frontend` | `C:\Users\PC\.gemini\config\skills\frontend-design\SKILL.md` | Crafted crisp, accessible Kana/Kanji cards integrated into BEARLINGO's Part 30 visual language with Light/Dark and Mobile/Tablet fidelity. |
| `security-review` | `C:\Users\PC\.gemini\config\skills\security-review\SKILL.md` | Verified XSS/markup hygiene across all 80 lessons, zero secret exposure, CSRF-compliant cookie E2E testing, and zero Production mutations. |
| `verification-before-completion` | `C:\Users\PC\.gemini\config\plugins\superpowers\skills\verification-before-completion\SKILL.md` | Enforced fresh command execution (`pytest`, `tsc --noEmit`, `vite build`, Chrome CDP E2E, `gh pr checks`) before every completion claim. |
| `github` | `C:\Users\PC\.gemini\config\plugins\github\skills\github\SKILL.md` | Used official plugin `gh.cmd` CLI to open PR #5 and monitor GitHub Actions CI & Vercel Preview without merging. |

---

## 3. Repository & Baseline Audit (Checkpoint A)

### Pre-Part 32 State (Verified on Local DB & `master` @ `a1d33ae`)
- **Curriculum Corpus**: 7 languages, 41 levels, 41 curricula, 106 modules, 136 units, 378 lessons, 1,655 exercises.
- **Japanese Pre-Part 32 Inventory**:
  - `ja-n5-starter`: 2 lessons (`ja-n5-intro-desu`, `ja-n5-l01-particles-ni-de-o`), 31 vocab entries, 1 listening activity, 1 pronunciation item.
  - `ja-n4-te-form-daily`: 3 lessons (`ja-n4-te-mo-ii-koto`, `ja-n4-l01-permission-potential-form`, `ja-n4-p18-listening-station`), 31 vocab entries, 1 listening activity, 1 pronunciation item.
  - N3 / N2 / N1: 2 lessons each (explicitly out of scope and untouched).
- **Schema Baseline**: Alembic revision `l0a4d86e3c97` (44 verified tables). Existing JSONB `curriculum_lessons.content`, `vocabulary_entries.language_metadata`, `audio_assets`, `listening_activities`, and `pronunciation_items` fully accommodate Part 32 with **zero database migrations**.

---

## 4. Official Source Research & Attribution Policy

Created [`docs/curriculum/source-references/japanese_n5_n4_sources.md`](file:///C:/Users/PC/.gemini/antigravity/scratch/bearlingo-part9/docs/curriculum/source-references/japanese_n5_n4_sources.md) (verified via web search on 2027-01-02):
- Official JLPT competency descriptions: Japan Foundation & JEES (`https://www.jlpt.jp/e/about/levelsummary.html`).
- JF Standard for Japanese-Language Education (`https://jfstandard.jpf.go.jp/`), Irodori (`https://www.irodori.jpf.go.jp/`), Marugoto (`https://www.marugoto.jpf.go.jp/`), and JF Japanese e-Learning Minato (`https://minato-jf.jp/`).
- **Strict Honesty Distinction**: JLPT has NOT published official vocabulary or Kanji wordlists since the 2010 exam revision. All curriculum scope benchmarks (~800 words / ~100 Kanji for N5; ~1,500 words / ~300 Kanji cumulative for N4) are explicitly documented as widely accepted pedagogical estimates, and all BEARLINGO lessons/assessments are 100% original material carrying an explicit non-official-JLPT disclaimer.

---

## 5. Architecture & Curriculum Design (Checkpoints B, C, E)

### Package Structure
- `backend/app/services/curriculum_packs/part32_ja_master/`
  - `helpers.py` — Deterministic builders (`j_vocab`, `j_kanji`, `j_grammar`, `j_listening`, `j_reading`, `j_speaking`, `j_writing`, `j_pedagogy`, `j_mcq`, `j_fill`, `j_order`, `j_tf`, `j_match`, `j_lesson`) with deterministic non-cyclic Fisher-Yates shuffling for `sentence_ordering` and honest `audio_status="tts_only"` metadata.
  - `ja_n5_m1_kana.py` — N5 Module 1 (Units 1.1–1.2, 10 lessons): 46 Hiragana + Dakuten/Handakuten/Yōon/Sokuon/Long Vowels/Mora + 46 Katakana + confusable pairs (`シ/ツ`, `ソ/ン`) + `ー` + loanwords + Kana Mastery Check.
  - `ja_n5_m2.py` — N5 Module 2 (Units 2.1–2.2, 10 lessons): Preserves `ja-n5-intro-desu`; greetings, `です/じゃありません`, demonstratives, `の`, time/dates/counters, `あります/います`, spatial terms, Kanji Groups 1–2.
  - `ja_n5_m3.py` — N5 Module 3 (Units 3.1–3.2, 10 lessons): Preserves `ja-n5-l01-particles-ni-de-o`; particles `を・に・で・へ`, `ます` tenses, 3 verb groups, invitations, い/な adjectives, preferences & comparisons, Kanji Groups 3–4.
  - `ja_n5_m4.py` — N5 Module 4 (Unit 4.1, 5 lessons): `て`-form, `～てください`, `～ています`, `～てもいい/～てはいけません/～てから`, Dictionary/`ない`/`た` forms, time connectors (`前に/あとで/とき`), `～くなる/になる`, plans (`つもり`).
  - `ja_n5_m5.py` — N5 Module 5 (Unit 5.1, 5 lessons + 12-question `JA_N5_FINAL_ASSESSMENT`): Final N5 Kanji synthesis (105 unique N5 Kanji), particle/conjugation traps, practical notices reading, integrated listening, N5 capstone.
  - `ja_n4_m1.py` — N4 Module 1 (Units 1.1–1.2, 10 lessons): Plain Form (`普通形`), casual contractions, nominalization (`こと/の`), relative clauses, 6 expanded `て`-forms (`ておく/てみる/てしまう/てある/てくる/ていく`), N4 Kanji Groups 1–2.
  - `ja_n4_m2.py` — N4 Module 2 (Units 2.1–2.2, 10 lessons): Preserves `ja-n4-te-mo-ii-koto`, `ja-n4-l01-permission-potential-form`, and `ja-n4-p18-listening-station`; exemptions (`なくてもいい`), Potential Form (`可能形`), `見える/聞こえる` vs `見られる/聞ける`, Transitive/Intransitive pairs, `ようになる/ようにする`, station/clinic/post office, `すぎる/やすい/にくい`, N4 Kanji Group 3.
  - `ja_n4_m3.py` — N4 Module 3 (Units 3.1–3.2, 10 lessons): All 4 Conditionals (`と・ば・たら・なら`), Reason/Contrast/Purpose (`ので・のに・ために・ように`), Advice/Obligation/Expectation (`ほうがいい・はずだ`), N4 Kanji Groups 4–5.
  - `ja_n4_m4.py` — N4 Module 4 (Unit 4.1, 5 lessons): Giving & Receiving (`あげる・もらう・くれる`, `てあげる/てもらう/てくれる`), Volitional/Plans/Decisions (`意向形`, `ことにする/ことになる`), Reported Speech & Uncertainty (`と言っていました`, `かどうか`, `かもしれない`, `でしょう`, dual `そうです`).
  - `ja_n4_m5.py` — N4 Module 5 (Unit 5.1, 5 lessons + 12-question `JA_N4_FINAL_ASSESSMENT`): Passive (`受身`), Causative (`使役`), Causative-Passive intro, Keigo Foundations (`尊敬語/謙譲語` + `ウチ・ソト`), N4 Kanji synthesis (102 unique N4 Kanji; 205 cumulative), integrated medium reading/listening, N4 capstone.

### Idempotent Seeding Integration (`curriculum_seed.py`)
- Wired `PART32_JA_MASTER_CURRICULA` into `sync_part19_en_master_curricula()` (in-place reconciliation by slug/order), skipped Part 32 slugs in `sync_part16_group_expansions()` and `_backfill_part17_quality_and_assessments()` to eliminate module duplication on re-runs, and updated `seed_if_empty()` thresholds (`lesson_count < 453`, `listening_count < 47`).

---

## 6. Quality Gates & Defects Found and Fixed (Checkpoints D & F)

| Gate | Defect Found | Root Cause | Resolution & Verification |
|---|---|---|---|
| **Checkpoint D (N5 Gate)** | Double-seed created a 6th duplicate module on Seed 2 | `sync_part16_group_expansions()` matched old renamed module title on `ja-n5-starter` | Skipped `PART32_JA_MASTER_CURRICULA` slugs in `sync_part16_group_expansions()`; verified `SEED_2 == all zeros`. |
| **Checkpoint D (N5 Gate)** | 1 matching right-side duplicate (`"Nhóm 3"` twice in Bài 3.2) | Two Group 3 verbs mapped to identical right-side label | Replaced with 4 distinct 1-to-1 verb-group labels. |
| **Checkpoint D (N5 Gate)** | 1 MCQ length-bias issue (Module 1 Q2) | Distractors lacked parenthetical reading annotations | Balanced all 4 MCQ options symmetrically. |
| **Checkpoint D (N5 Gate)** | 1 false dev-leak regex match (`ko-o-hi-i`) | Hyphenated Romaji matched `ko-[a-z0-9]+-[a-z0-9-]{4,}` | Switched to authentic Japanese middle dot `ko・o・hi・i`. |
| **Checkpoint F (N4 Gate)** | 5 MCQ length-bias findings (`#1893, #1985, #1996, #2035, #2047`) | Correct Vietnamese answer strings exceeded distractor lengths by 1.67x–2.40x | Rewrote distractors & tightened correct options for psychometric balance; N4 validator passed with **0 issues**. |
| **Full Regression (`test_part27`)** | 2 repeated Japanese example sentences + 4 N3/N4 verb overlaps (`確認する`, `参加する`, `増える`, `減る`) | Lesson migration ran before Part 27 N3 pack, moving 4 shared verbs from N3 to N4 | Made the 2 examples distinct and swapped the 4 N4 vocab card words to distinct N4 verbs (`見直す`, `出席する`, `変わる`, `止まる`); N3 stayed at 25/25 entries and `validate_db_vocabulary_corpus` passed with **0 warnings**. |

---

## 7. Audio Pipeline & Honest Provenance (Checkpoint G)

- Expanded `listening_content.py` (+6 Japanese activities: `ja-n5-kana-cafe-order`, `ja-n5-library-hours`, `ja-n5-directions-post-office`, `ja-n4-casual-camera-chat`, `ja-n4-clinic-post-service`, `ja-n4-keigo-reception`) and `pronunciation_content.py` (+6 Japanese drills: `ja-n5-five-vowels-special`, `ja-n5-sokuon-kitte`, `ja-n5-katakana-long-dash`, `ja-n4-pitch-accent-pairs`, `ja-n4-casual-contractions`, `ja-n4-keigo-rhythm`).
- Total audio registry across 7 languages: **47 listening activities**, **47 pronunciation drills**, **94 `AudioAsset` rows**.
- **Strict Honesty Audit**: Every Japanese `AudioAsset` has `source_type = "browser_tts"`, `provider = "web_speech_api"`, `audio_url = None`, and `quality_status = "fallback_tts"`. No synthetic or missing audio is presented as native studio audio.

---

## 8. Frontend Japanese UX & Typography Polish (Checkpoint G)

- `frontend/src/styles/index.css`: Added `.ja-text, [lang="ja"]` using standard system Japanese fonts (`Hiragino Sans`, `Yu Gothic`, `Meiryo`, `Noto Sans JP`) with `line-height: 1.75` (zero unlicensed font files).
- `frontend/src/types/curriculum.ts` & `frontend/src/pages/Curricula.tsx`:
  - Added interactive **Bảng chữ Kana trong bài** card with tap-to-listen 0.75x Web Speech `ja-JP` buttons.
  - Added **Chữ Hán (Kanji) trọng tâm** grid cards displaying Kanji, Vietnamese meaning, On/Kun readings, clickable TTS compound examples, and mnemonic notes.
  - Extended Speaking card to render `prompt`, `model_response` (with TTS playback), and `pronunciation_tips`.
- Existing Part 30/31 navigation, Dashboard, Review Center, Study Hub, and non-Japanese curricula remain completely unchanged.

---

## 9. Verification Evidence Summary (Checkpoint H)

### 9.1 Canonical Corpus Metrics (Verified on `bear_test`)

| Metric | Before Part 32 | After Part 32 | Delta |
|---|---:|---:|---:|
| Languages / Levels / Curricula | 7 / 41 / 41 | 7 / 41 / 41 | 0 (preserved) |
| Total Modules / Units | 106 / 136 | **111 / 147** | +5 / +11 |
| Total Lessons (All 7 Languages) | 378 | **453** | **+75** |
| Total Exercises (All 7 Languages) | 1,655 | **2,066** | **+411** |
| JLPT N5 (`ja-n5-starter`) Lessons / Exercises | 2 / 7 | **40 / 216** | +38 / +209 |
| JLPT N4 (`ja-n4-te-form-daily`) Lessons / Exercises | 3 / 11 | **40 / 216** | +37 / +205 |
| Unique Kanji Study Cards (N5 / N4 / Cumulative) | 0 | **105 / 102 / 205** | +205 |
| Canonical Vocabulary Entries (Total / Japanese) | 1,438 / 136 | **1,843 / 541** | +405 / +405 |
| Lesson–Vocabulary Links (Total) | 724 | **1,151** | +427 |
| Listening / Pronunciation / Audio Assets | 41 / 41 / 82 | **47 / 47 / 94** | +6 / +6 / +12 |

### 9.2 Automated Test & Build Results
- **Backend Full Regression (`python -m pytest -q`)**: **171 passed, 0 failed, 0 errors** in 480.17s (includes 5 new tests in `tests/test_part32_japanese_master_curriculum.py` and exact canonical baseline updates in Parts 18.2, 19, 20, 21, 26, 27, 29 — zero weakened or skipped tests).
- **Strict Master Curriculum Validator**:
  - `validate_master_curriculum(db, ja-n5-starter)`: **PASS (`0 issues`)**
  - `validate_master_curriculum(db, ja-n4-te-form-daily)`: **PASS (`0 issues`)**
- **Frontend Build (`npm run typecheck && npm run build`)**: **PASS** (`tsc --noEmit` 0 errors, `vite build` ✓ built in 2.06s).
- **Real Headless Chrome CDP E2E (`part32_browser_qa.mjs`)**: **PASS** (`exit 0`, `0` console errors, `0` page errors):
  - Desktop Light `1366×900`: N5 Kana chart (`あ a`..`つ tsu`), N5 Kanji cards (`日本語`, `学生`, On/Kun), Dashboard (`Tiếng Nhật`), Review Center (`Ôn tập`) — all verified visually via screenshots with `0` horizontal overflow.
  - Desktop Dark `1366×900`: N4 Station Listening lesson (`ja-n4-p18-listening-station`), Japanese SRS flashcards (`乗り換える`, `番線`, `急行`), honest Web Speech TTS disclosure — crisp contrast, `0` overflow.
  - Tablet `768×1024` & Mobile `390×844`: `scrollWidth === clientWidth` (`768 === 768`, `390 === 390`), `0` overflow.
- **Vercel Preview Deployment (PR #5)**: **PASS** (`https://vercel.com/gbao25240-1991/bearlingo/6q1wGM9KzLQfLczD7bFEY4uiWmYi` — Deployment completed).
- **GitHub Actions CI (PR #5, Run `53318321672`)**: **PASS** (`backend` ✓ 6m33s — Alembic + full 171-test suite; `frontend` ✓ 13s — TypeScript + Vite production build).
- **Commits on `feature/part32-japanese-master-curriculum`**:
  - `1afac58` — `feat(part32): add JLPT N5-N4 master curricula (80 lessons, 432 exercises, 205 kanji)`
  - `e28888b` — `feat(part32): expand Japanese N5-N4 listening/pronunciation drills and Kana/Kanji UI`
  - `d9f7f7b` — `test(part32): add Part 32 verification suite and update canonical corpus baselines`

---

## 10. Honest Limitations, Pending Human Reviews & Safe Release Plan

### Explicit Limitations (No Fake Completion)
1. **Native-Speaker Linguistic Review Pending**: All 80 lessons, 432 exercises, 205 Kanji notes, and 12 new audio scripts passed automated strict validation and AI pedagogical QA, but have **not yet been reviewed by a human native Japanese educator** (especially for pitch-accent nuances and idiomatic naturalness).
2. **TTS-Only Audio**: Current audio playback relies on client-side Web Speech API (`ja-JP`). True studio/native speaker MP3/OGG recordings remain a future content-production milestone; the `audio_assets` schema is already ready for drop-in native file URLs without schema changes.
3. **Vocabulary Depth vs. Estimated Exam Totals**: Canonical Japanese N5+N4 vocabulary stands at 473 entries (541 across N5–N1), providing solid mastery coverage for all 80 lessons rather than exhaustive ~1,500-word exam dictionaries.
4. **JLPT N3–N1 Out of Scope**: N3, N2, and N1 remain at their Part 16/27 baseline and were intentionally untouched.

### Safe Production Release Plan (Requires Explicit Owner Approval)
1. Owner reviews PR #5 (`https://github.com/gbao25240-prog/bearslingo/pull/5`) and Vercel Preview.
2. Confirm GitHub Actions CI is green on the final head commit.
3. Before touching Neon Production: create a Neon Branch snapshot + `pg_dump -Fc` backup using `DATABASE_URL_UNPOOLED`.
4. Note: **No Alembic migration is needed** (schema remains `l0a4d86e3c97`).
5. After explicit owner approval: merge PR #5 into `master`, run idempotent `ensure_curriculum_seeded(db)` against Neon Production via `DATABASE_URL_UNPOOLED` (keeping `AUTO_MIGRATE=false`), verify all 5 legacy Japanese lesson IDs & existing user progress remain intact, and verify Vercel Production deployment with live smoke tests.
