# Learning Recommendation System (Part 9)

## Overview
BEARLINGO's Part 9 Learning Recommendation System provides personalized, explainable next-step study recommendations strictly grounded in real persisted user data and actually available learning content.

## Algorithm (Rule-Based Weighted Scoring — No Fake ML)
- **Algorithm ID**: `rule_based_weighted_scoring` (v1.0)
- **Scoring Weights (100 points total)**:
  - `skill_gap` (30%): Prioritizes weak skills (`< 70%` accuracy over `>= 5` questions), then insufficient-data skills (`< 5` questions), then fair (`70–79%`), then strong (`>= 80%`). Self-rated speaking is tracked separately and transparently labeled.
  - `urgency` (25%): Boosts due spaced-repetition vocabulary (`due_at <= now`), unfinished writing drafts (`writing_drafts`), open placement attempts (`finished_at IS NULL`), next unlocked lessons, failed exercises (`< 70%`), and stale items (`>= 7` days).
  - `proficiency_fit` (20%): Adapts activity weights to normalized proficiency tiers (`beginner`, `intermediate`, `advanced`) across CEFR, JLPT, HSK 2.0/3.0, and TOPIK.
  - `goal_fit` (15%): Matches estimated activity duration against remaining `daily_minutes`, streak protection when `minutes_today == 0`, and user goal keywords.
  - `freshness` (10%): Favors unseen content and applies explicit repetition penalties (`-22` for items passed in the last 24h, `-10` for over-practiced skills).
- **Diversity & Deduplication**:
  - Canonical item IDs prevent duplicates across candidates.
  - `recommended_for_you` uses diversity-aware re-ranking (`-12` same category, `-8` same skill per already-selected item) to balance skills and activity types.
  - Completed lessons are never recommended; completing all lessons in a level recommends advancing to the next level.
- **Cold-Start Handling**:
  - No enrolled languages: returns onboarding recommendations (`/dashboard`, `/placement`).
  - Enrolled language with no history: returns a diverse beginner starter plan grounded in available content.
- **Multi-Language Independence**:
  - All signals are filtered strictly to the selected `language` so progress in one language never affects another.

## API Contract
- **Endpoint**: `GET /api/v1/recommendations`
- **Auth**: Required (`HttpOnly` session cookie via `current_user`; strict `user_id` isolation).
- **Query Parameters**:
  - `language` (`str | None`, max 8 chars): Target enrolled language; defaults to most recently updated enrolled language. Returns `404` if not enrolled.
  - `tz` (`int`, `-720..840`, default `0`): Client timezone offset in minutes east of UTC.
  - `limit` (`int`, `1..20`, default `6`): Maximum items in `recommended_for_you`.
- **Response Sections**:
  - `recommended_for_you`
  - `continue_learning`
  - `improve_weak_skills`
  - `daily_suggestions`
  - `review_recommendations`
  - `daily_context`, `skill_overview`, `enrolled_languages`, `engine_meta`

## Database & Migrations
- Reuses all existing normalized tables (`user_languages`, `lesson_progress`, `word_states`, `activities`, `skill_attempts`, `writing_drafts`, `placement_attempts`, `study_days`).
- Migration `9a4c2f81b3e0_recommendation_indexes.py` adds composite indexes `(user_id, language, created_at)` on `activities` and `skill_attempts`, and `(user_id, language, finished_at)` on `placement_attempts` for fast language-scoped queries.

## Remaining Limitations
- Interactive `COURSES` and `SKILLS` content currently covers `en (CEFR A1, A2, B1)`, `ja (JLPT N5, N4)`, and `zh (HSK 2.0 HSK 1, HSK 2)`; other languages/levels cleanly fall back to catalog lessons (`lesson_keys`) and English placement without fabricating nonexistent exercises.
- Speaking accuracy is based on learner self-ratings (`1..3`), not automated speech scoring.
