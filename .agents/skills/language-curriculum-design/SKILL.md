---
name: language-curriculum-design
description: >-
  Designs structured multilingual language curricula, modules, units, and multi-skill
  lessons for BEARLINGO across CEFR (A1-C2), HSK 2.0 (6 levels), JLPT (N5-N1), and
  TOPIK (I-II / Levels 1-6). Use when planning or authoring Part 16 learning content,
  expanding curricula for any of the 7 languages, or auditing lesson progression and
  proficiency alignment.
---

# Language Curriculum Design (BEARLINGO)

Use this skill whenever designing, expanding, or auditing language curricula, modules,
units, or lessons in BEARLINGO.

## Core Rules

1. **Respect Official Proficiency Frameworks (Never Mix Systems)**:
   - **English (`en`)**: CEFR `A1`, `A2`, `B1`, `B2`, `C1`, `C2`.
   - **Chinese (`zh`)**: Strictly **HSK 2.0** (6 levels: `HSK 1`–`HSK 6`). Never mix with HSK 3.0.
   - **Japanese (`ja`)**: JLPT `N5`, `N4`, `N3`, `N2`, `N1`.
   - **Korean (`ko`)**: TOPIK I (`TOPIK 1`–`2`) and TOPIK II (`TOPIK 3`–`6`).
   - **French (`fr`)**, **German (`de`)**, **Spanish (`es`)**: CEFR `A1`–`C2` (linked respectively to DELF/DALF, Goethe-Zertifikat, DELE — never claim 1:1 equivalence with non-CEFR frameworks).
2. **Hierarchy & Backward Design**:
   - Follow `Language → ProficiencyLevel → Curriculum → Module → Unit → Lesson → Exercises`.
   - Start from measurable **can-do outcomes** for the target level, then design the chapter assessment, then design units and lessons that scaffold learners to pass.
3. **Spiral Progression & Cognitive Load**:
   - Introduce 5–10 core vocabulary items and 1–2 focused grammar structures per 15-minute lesson.
   - Recycle vocabulary from earlier units in reading, listening, speaking, and writing tasks.
4. **Authentic, Non-Placeholder Content Only**:
   - Every published lesson must include: clear Vietnamese objective, authentic target-language examples with pronunciation/reading (`IPA`, `Pinyin`, `Hiragana/Romaji`, `Hangul/Romanization`) and Vietnamese translations, common learner mistakes, and graded practice.
   - Never copy copyrighted textbooks verbatim; author original, everyday, culturally accurate content.
   - Never mark a skeleton or placeholder lesson as `published`.

## Lesson Content Checklist (6 Skills)

- **Vocabulary**: `word`, `reading`, `pos`, `meaning` (Vietnamese), `example`, `example_vi`.
- **Grammar**: `title`, `formula`, `usage`, `examples[]`, `common_mistakes[]` (targeting Vietnamese learner transfer errors).
- **Reading**: level-appropriate passage + concise Vietnamese `translation_hint`.
- **Listening**: natural dialogue `audio_text` (TTS-friendly) + line-by-line `script[]` + `speaker_notes`.
- **Speaking**: communicative `topic`, `prompts[]`, `sample_dialogue[]`, practical `tips`.
- **Writing**: realistic `prompt`, clear `instructions`, `sample_answer`, and 3-point `rubric[]`.

## Verification Before Publishing

- Confirm `language_code` matches `ProficiencyLevel.language_code`.
- Confirm every lesson has `>= 2` graded exercises aligned with its stated `objective`.
- Confirm idempotent seeding (`ensure_curriculum_seeded`) inserts zero duplicates on re-run.
