# Quality Assurance Report – Group 1: English A1 & A2 Core Curriculum

- **Date**: `2026-12-29`
- **Scope**: `en-a1-foundations` (CEFR A1) & `en-a2-everyday-past-travel` (CEFR A2)
- **QA Verdict**: **PASS (Completed – Ready for DB Seed Integration)**

## 1. Automated Structural Verification Results
Executed `validate_curriculum.py` across all 12 authored files:
- **Files checked**: `12` (5 EN-A1 module files + 5 EN-A2 module files + 2 assessment files)
- **Lessons verified**: `40 / 40` unique Lesson IDs (`EN-A1-L01..L20`, `EN-A2-L01..L20`)
- **DB Slugs verified**: `40 / 40` unique URL/DB-safe slugs
- **Graded Exercises verified**: `214 / 214` unique Exercise IDs:
  - English A1: `60` Lesson exercises + `20` Unit Review items + `15` Module Test items + `12` Final Assessment items (`107` total + Capstone Rubric)
  - English A2: `60` Lesson exercises + `20` Unit Review items + `15` Module Test items + `12` Final Assessment items (`107` total + Capstone Rubric)
- **Required 14 Lesson Components**: `40 / 40 PASS` (Title, Position, ABCD Objectives, Core Knowledge, Theory, Vocabulary w/ IPA, Grammar, Realistic Dialogue/Text, Skill Practice, Guided Practice, Interactive Exercises, Answer Key, Vietnamese Explanations, Summary & Review)
- **Placeholders / BOM / Duplicate IDs**: `0`

## 2. Pedagogical & Linguistic Audit
- **CEFR Alignment**:
  - **A1** covers survival foundations (*to be*, Present Simple, time/prepositions, *there is/are*, directions, countable/uncountable, café/shopping, *like + V-ing*, Present Continuous, *can/can't*, intro *be going to*).
  - **A2** makes a clear vertical jump without repeating A1 (*Past Simple* regular/irregular, *Past Continuous* + `when/while`, narrative sequencing, airport/hotel problem-solving, `-ed/-ing` adjectives, comparatives/superlatives, `too/enough/a few/a little`, returns/refunds email, `going to` vs Present Continuous vs `will`, polite declining, `should`, `mustn't` vs `don't have to`, Present Perfect `ever/never/for/since` vs Past Simple).
- **Assessment Quality (`assessment-design`)**:
  - Distractors target genuine Vietnamese learner errors (e.g., *"I have 20 years old"*, *"Because ... so ..."*, *"more cheaper"*, *"mustn't"* vs *"don't have to"*, *"looking forward to see"*).
  - Every item has a single unambiguous answer and a Vietnamese teaching explanation.
- **Localization & Encoding (`localization-i18n`)**:
  - Pure UTF-8 without BOM; natural Vietnamese instructional explanations; culturally realistic scenarios (Hanoi, Hue, Da Nang, Da Lat, Hoi An alongside international travel contexts).
- **Copyright Compliance**:
  - 100% original BEARLINGO dialogues, passages, and exercises; aligned to Council of Europe CEFR (2020) and Cambridge English public standards without copying commercial textbooks.

## 3. Known Limitations & Review Notes
- Audio scripts are provided as ready-to-record / TTS-compatible scripts (`Listening Script`); studio voice recordings are out of scope for text authoring.
- Speaking & Writing Capstones include structured 4-part rubrics designed for AI Tutor / self-evaluation rather than deterministic auto-grading.
- Database seed integration (`curriculum_seed.py`) has **not** been modified yet; integration will follow after user review or completion of additional groups, keeping production untouched.
