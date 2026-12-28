---
name: language-assessment-design
description: >-
  Designs valid, unambiguous language exercises, chapter assessments, grading keys,
  and Vietnamese explanations for BEARLINGO's 9 exercise types. Use when authoring
  Part 16 exercises, module tests, placement items, or auditing item quality,
  distractors, and scoring thresholds.
---

# Language Assessment Design (BEARLINGO)

Use this skill when creating or reviewing exercises, chapter assessments, and placement
questions in BEARLINGO.

## Supported Exercise Types (Server-Side Graded)

Choose the exercise type that directly measures the lesson objective:

1. `multiple_choice` — 4 options (`payload.options`), 1 unambiguous `correct_answer.value`.
2. `fill_blank` — concise gap fill with `payload.hint`; use `correct_answer.accepted` list when valid contractions or variants exist (e.g., `["don't", "do not"]`).
3. `matching` — 3–5 balanced pairs (`payload.left`, `payload.right`, `correct_answer.pairs`).
4. `sentence_ordering` — 4–8 tokens (`payload.words`, `correct_answer.order`) with one grammatical word order.
5. `true_false` — clear factual or grammatical statement (`payload.statement`, `correct_answer.value`: `"true"` or `"false"`).
6. `reading_comprehension` — answer must be strictly verifiable from the lesson's reading passage.
7. `listening_comprehension` — answer must be strictly verifiable from the lesson's listening script.
8. `vocabulary_practice` — tests meaning, collocation, or contextual usage (not obscure trivia).
9. `grammar_practice` — isolates one target grammar rule at the lesson's proficiency level.

## Psychometric & Quality Rules

- **Construct Alignment**: Every question must test knowledge actually taught in the lesson or module.
- **Plausible Distractors**: Wrong options must reflect realistic learner errors (e.g., wrong verb agreement, wrong particle `は/を`, wrong patchim `이에요/예요`), never joke or obviously absurd choices.
- **Single Unambiguous Answer**: Verify no distractor could also be grammatically acceptable in context.
- **Constructive Vietnamese Explanation**: Every exercise MUST include a clear `explanation` explaining *why* the correct answer works and why common mistakes fail.
- **Mastery Threshold**: BEARLINGO requires `>= 70%` to complete a lesson or pass a module assessment; ensure question counts allow meaningful partial progress (prefer 3–5 questions per lesson, 4–8 per module test).

## Security & Integrity Checks

- Never expose `correct_answer` in learner GET responses.
- Keep all grading strictly server-side (`backend/app/services/curriculum.py`).
- Verify `prompt` length `>= 3` characters and valid JSONB `payload` / `correct_answer` schemas before seeding.
