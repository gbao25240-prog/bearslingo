"""Part 22.1 Critical Remediation — Comprehensive Unit, Integration & Regression Test Suite.

Covers:
- AUD-001: Per-user/per-attempt deterministic MCQ option permutation, order-independent scoring, no answer leakage.
- AUD-002: Non-cyclic sentence_ordering permutation, terminal punctuation stripping, repeated tokens.
- AUD-003/004: Zero hint/prompt answer leakage + letter/word-count validator guards.
- AUD-005: MCQ distractor length balance across all 6 English levels.
- AUD-006: Unicode NFKC, typographic apostrophe, outer punctuation & multi-blank delimiter grading (plus negative bounds).
- AUD-007: Lesson API exposes curriculum.level_code for AI Tutor context handoff.
- AUD-008/010/011/012/015: Writing sample length targets, listening metadata, hygiene & future-prevention validator tests.
"""

from __future__ import annotations

from collections import Counter

from sqlalchemy import select

from app.db.session import SessionLocal
from app.models.curriculum import (
    Curriculum,
    CurriculumExercise,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
)
from app.services.content_validator import (
    validate_curriculum_assessment_integrity,
    validate_exercise,
    validate_master_curriculum,
)
from app.services.curriculum import (
    _norm_text,
    grade_exercise,
    permute_mcq_options,
    permute_sentence_tokens,
    serialize_exercise_for_learner,
)
from app.services.curriculum_seed import ensure_curriculum_seeded
from tests.test_auth import clean, signed_in  # noqa: F401

EN_SLUGS = [
    "en-a1-foundations",
    "en-a2-everyday-past-travel",
    "en-b1-work-opinions",
    "en-b2-argumentation",
    "en-c1-nuanced-discourse",
    "en-c2-rhetoric-precision",
]


def _make_fake_ex(ex_type: str, prompt: str, payload: dict, correct_answer: dict, ex_id: int = 99999):
    return CurriculumExercise(
        id=ex_id,
        exercise_type=ex_type,
        prompt=prompt,
        payload=payload,
        correct_answer=correct_answer,
        explanation="Test explanation.",
        points=10,
        sort_order=1,
    )


# ---------------------------------------------------------------------------
# 1. Unit tests — Permutation, Normalization, Grading & Negative Boundaries
# ---------------------------------------------------------------------------


def test_mcq_permutation_is_deterministic_non_mutating_and_balanced():
    """MCQ permutation must be deterministic per (ex_id, user_id, attempt), non-mutating, and balanced across slots."""
    opts = ["Correct Choice", "Distractor Alpha", "Distractor Beta", "Distractor Gamma"]
    ex = _make_fake_ex("multiple_choice", "Pick one", {"options": list(opts)}, {"value": "Correct Choice"}, ex_id=42)

    s1 = serialize_exercise_for_learner(ex, user_id=7, attempt_seed=0)
    s2 = serialize_exercise_for_learner(ex, user_id=7, attempt_seed=0)
    assert s1["payload"]["options"] == s2["payload"]["options"]
    assert set(s1["payload"]["options"]) == set(opts)
    # Canonical DB payload must remain untouched
    assert ex.payload["options"] == opts
    # Must never expose correct_answer to learner
    assert "correct_answer" not in s1

    # Across 200 distinct (ex_id, user_id, attempt_seed) combinations, correct answer position must be well-distributed
    pos_counts = Counter()
    for uid in range(1, 51):
        for att in range(4):
            perm = permute_mcq_options(opts, exercise_id=100 + uid, user_id=uid, attempt_seed=att)
            assert set(perm) == set(opts)
            pos_counts[perm.index("Correct Choice")] += 1

    assert len(pos_counts) == 4
    for slot in range(4):
        assert 25 <= pos_counts[slot] <= 75, f"Slot {slot} skewed: {pos_counts}"

    # Scoring must remain order-independent
    assert grade_exercise(ex, "Correct Choice")[0] is True
    assert grade_exercise(ex, "Distractor Alpha")[0] is False


def test_sentence_ordering_permutation_non_cyclic_punctuation_and_repeated_tokens():
    """Sentence ordering must never return identity/rot1 for len>=4, strip terminal punct, and preserve repeated tokens."""
    order = ["The", "cat", "chased", "the", "dog."]
    ex = _make_fake_ex(
        "sentence_ordering",
        "Arrange the sentence:",
        {"words": ["cat", "chased", "the", "dog.", "The"]},
        {"order": order},
        ex_id=77,
    )

    seen_orders = set()
    for uid in range(1, 30):
        for att in range(3):
            ser = serialize_exercise_for_learner(ex, user_id=uid, attempt_seed=att)
            display_words = ser["payload"]["words"]
            seen_orders.add(tuple(display_words))
            # Terminal period stripped so last word is not given away
            assert all(not w.endswith(".") for w in display_words)
            # Exact multiset count preserved (both 'The' and 'the')
            assert Counter(w.lower() for w in display_words) == Counter(["the", "the", "cat", "chased", "dog"])
            # Never identical or cyclic rotation of canonical order
            stripped_order = ["The", "cat", "chased", "the", "dog"]
            rotations = [stripped_order[k:] + stripped_order[:k] for k in range(len(stripped_order))]
            assert display_words not in rotations

    assert len(seen_orders) >= 5
    # Grading works with stripped display tiles AND canonical punctuated tiles
    assert grade_exercise(ex, ["The", "cat", "chased", "the", "dog"])[0] is True
    assert grade_exercise(ex, ["The", "cat", "chased", "the", "dog."])[0] is True
    # Wrong order must fail
    assert grade_exercise(ex, ["The", "dog", "chased", "the", "cat"])[0] is False
    # Missing repeated token must fail
    assert grade_exercise(ex, ["The", "cat", "chased", "dog"])[0] is False


def test_fill_blank_normalization_edge_cases_and_negative_bounds():
    """Normalization must accept Unicode/curly apostrophes/outer punct/multi-blank delimiters without over-normalizing."""
    assert _norm_text("  Don’t  ") == "don't"
    assert _norm_text("“hello”") == '"hello"'

    # Single blank with apostrophe & outer punctuation
    ex_single = _make_fake_ex(
        "fill_blank",
        "Complete:",
        {"hint": "phủ định hiện tại đơn"},
        {"value": "doesn't", "accepted": ["doesn't", "does not"]},
    )
    assert grade_exercise(ex_single, "doesn't")[0] is True
    assert grade_exercise(ex_single, "doesn’t")[0] is True
    assert grade_exercise(ex_single, "  DOESN’T. ")[0] is True
    assert grade_exercise(ex_single, "does not!")[0] is True
    # Negative cases must NOT pass
    assert grade_exercise(ex_single, "don't")[0] is False
    assert grade_exercise(ex_single, "doesnt")[0] is False
    assert grade_exercise(ex_single, "")[0] is False

    # Multi-blank delimiter flexibility
    ex_multi = _make_fake_ex(
        "fill_blank",
        "Complete two blanks:",
        {"hint": "present perfect"},
        {"value": "has / seen", "accepted": ["has / seen"]},
    )
    assert grade_exercise(ex_multi, "has / seen")[0] is True
    assert grade_exercise(ex_multi, "has, seen")[0] is True
    assert grade_exercise(ex_multi, "has; seen.")[0] is True
    # Negative cases: swapped order or wrong word must fail
    assert grade_exercise(ex_multi, "seen / has")[0] is False
    assert grade_exercise(ex_multi, "have / seen")[0] is False
    assert grade_exercise(ex_multi, "has")[0] is False


def test_content_validator_catches_synthetic_p0_and_p1_defects():
    """Reusable language-agnostic validator must catch hint leaks, prompt leaks, length bias, dup opts, and rot1."""
    # 1. Exact hint leak
    ex_hint = _make_fake_ex(
        "fill_blank",
        "Fill in the blank: 'I ___ a student.'",
        {"hint": "am"},
        {"value": "am", "accepted": ["am"]},
        ex_id=1,
    )
    assert any("lộ trực tiếp đáp án" in msg for msg in validate_exercise(ex_hint, strict=True))

    # 2. Prompt single-quoted direct answer leak
    ex_prompt = _make_fake_ex(
        "fill_blank",
        "Điền động từ 'cushion' vào chỗ trống: 'Tariffs help ___ households.'",
        {"hint": "động từ 7 chữ cái"},
        {"value": "cushion", "accepted": ["cushion"]},
        ex_id=2,
    )
    assert any("prompt lộ thẳng đáp án" in msg for msg in validate_exercise(ex_prompt, strict=True))

    # 3. Letter-count mismatch
    ex_len = _make_fake_ex(
        "fill_blank",
        "Điền từ (7 chữ cái): 'This is ___.'",
        {"hint": "bắt đầu bằng s..."},
        {"value": "subsumes", "accepted": ["subsumes"]},
        ex_id=3,
    )
    assert any("prompt ghi '7 chữ cái'" in msg for msg in validate_exercise(ex_len, strict=True))

    # 4. Duplicate MCQ options
    ex_dup = _make_fake_ex(
        "multiple_choice",
        "Pick one:",
        {"options": ["Alpha", "Alpha", "Beta", "Gamma"]},
        {"value": "Alpha"},
        ex_id=4,
    )
    assert any("trùng lặp" in msg for msg in validate_exercise(ex_dup, strict=True))

    # 5. Severe MCQ length bias
    ex_bias = _make_fake_ex(
        "multiple_choice",
        "Pick the nuanced analysis:",
        {
            "options": [
                "A thorough and well-supported institutional explanation detailing every statutory safeguard and boundary condition.",
                "Short A.",
                "Short B.",
                "Short C.",
            ]
        },
        {
            "value": "A thorough and well-supported institutional explanation detailing every statutory safeguard and boundary condition."
        },
        ex_id=5,
    )
    assert any("thiên lệch độ dài" in msg for msg in validate_exercise(ex_bias, strict=True))

    # 6. Predictable cyclic rotation in sentence_ordering
    ex_rot1 = _make_fake_ex(
        "sentence_ordering",
        "Order:",
        {"words": ["goes", "to", "school", "every", "day.", "She"]},
        {"order": ["She", "goes", "to", "school", "every", "day."]},
        ex_id=6,
    )
    assert any("xoay vòng" in msg for msg in validate_exercise(ex_rot1, strict=True))


# ---------------------------------------------------------------------------
# 2. Integration & DB Integrity — All 6 English Levels + Idempotency
# ---------------------------------------------------------------------------


def test_part22_1_all_six_english_levels_zero_validator_issues_and_balanced_serialization():
    """All 6 English levels (A1–C2) must pass strict QA & serialized assessment integrity with 0 issues."""
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        # Second seed run must be strictly idempotent
        second_run = ensure_curriculum_seeded(db)
        assert second_run == {"languages": 0, "levels": 0, "curricula": 0, "lessons": 0, "exercises": 0}

        total_mcq = 0
        total_so = 0
        serialized_mcq_pos = Counter()

        for slug in EN_SLUGS:
            curr = db.scalar(select(Curriculum).where(Curriculum.slug == slug))
            assert curr is not None
            report = validate_master_curriculum(db, curr)
            assert report["passed"], f"{slug} failed strict QA ({report['issue_count']}): {report['issues'][:10]}"

            # Check serialized assessment integrity across multiple users
            lessons = db.scalars(
                select(CurriculumLesson)
                .join(CurriculumUnit)
                .join(CurriculumModule)
                .where(CurriculumModule.curriculum_id == curr.id)
            ).all()
            lesson_ids = [l.id for l in lessons]
            mod_ids = [m.id for m in db.scalars(select(CurriculumModule).where(CurriculumModule.curriculum_id == curr.id)).all()]
            unit_ids = [u.id for u in db.scalars(select(CurriculumUnit).where(CurriculumUnit.module_id.in_(mod_ids))).all()]
            exercises = db.scalars(
                select(CurriculumExercise).where(
                    (CurriculumExercise.lesson_id.in_(lesson_ids))
                    | (CurriculumExercise.module_id.in_(mod_ids))
                    | (CurriculumExercise.unit_id.in_(unit_ids))
                    | (CurriculumExercise.curriculum_id == curr.id)
                )
            ).all()

            integrity_issues = validate_curriculum_assessment_integrity(db, curr, exercises)
            assert not integrity_issues, f"{slug} failed assessment integrity: {integrity_issues[:5]}"

            for ex in exercises:
                if ex.exercise_type in (
                    "multiple_choice",
                    "reading_comprehension",
                    "listening_comprehension",
                    "vocabulary_practice",
                    "grammar_practice",
                ) and isinstance((ex.payload or {}).get("options"), list):
                    total_mcq += 1
                    ser = serialize_exercise_for_learner(ex, user_id=11, attempt_seed=0)
                    ans_val = (ex.correct_answer or {}).get("value")
                    serialized_mcq_pos[ser["payload"]["options"].index(ans_val)] += 1
                elif ex.exercise_type == "sentence_ordering":
                    total_so += 1

        assert total_mcq == 687
        assert total_so == 122
        # Serialized correct answer position across all 687 MCQs must be evenly spread across 0,1,2,3 (no index-0 bias)
        for slot in range(4):
            ratio = serialized_mcq_pos[slot] / total_mcq
            assert 0.18 <= ratio <= 0.32, f"Serialized MCQ position {slot} skewed: {serialized_mcq_pos}"


# ---------------------------------------------------------------------------
# 3. API Integration — Permutation, Level Code Handoff & Submission
# ---------------------------------------------------------------------------


def test_part22_1_lesson_api_exposes_level_code_permutes_options_and_grades_accurately():
    """Lesson API must return level_code, permute MCQ/ordering without leaking answers, and grade submissions accurately."""
    client = signed_in("p22_1_api@example.com")

    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        c2_lesson = db.scalar(
            select(CurriculumLesson).where(CurriculumLesson.slug == "en-c2-u10-l5-cefr-c2-mastery-capstone")
        )
        assert c2_lesson is not None
        lesson_id = c2_lesson.id
        db_exercises = db.scalars(
            select(CurriculumExercise)
            .where(CurriculumExercise.lesson_id == lesson_id)
            .order_by(CurriculumExercise.sort_order)
        ).all()

    res = client.get(f"/api/v1/curriculum/lessons/{lesson_id}")
    assert res.status_code == 200
    body = res.json()

    # AUD-007: level_code must be present for AI Tutor context handoff
    assert body["curriculum"]["language_code"] == "en"
    assert body["curriculum"]["level_code"] == "C2"

    # Security: zero correct_answer leakage in response
    for ex in body["exercises"]:
        assert "correct_answer" not in ex

    # Build answers using exact serialized display values matching canonical correctness
    answers = {}
    for db_ex in db_exercises:
        if db_ex.exercise_type == "sentence_ordering":
            # Submit stripped display tokens (just as frontend does)
            answers[str(db_ex.id)] = [t.rstrip(".?!。？！") for t in db_ex.correct_answer["order"]]
        else:
            answers[str(db_ex.id)] = db_ex.correct_answer["value"]

    sub = client.post(
        f"/api/v1/curriculum/lessons/{lesson_id}/submit",
        json={"answers": answers, "time_spent_seconds": 30, "idempotency_key": "part22-1-c2-capstone-1"},
    )
    assert sub.status_code == 200
    sdata = sub.json()
    assert sdata["score_percent"] == 100
    assert sdata["passed"] is True
    assert sdata["idempotent_replay"] is False

    # Idempotent replay must return identical submission_id
    sub_replay = client.post(
        f"/api/v1/curriculum/lessons/{lesson_id}/submit",
        json={"answers": answers, "time_spent_seconds": 30, "idempotency_key": "part22-1-c2-capstone-1"},
    )
    assert sub_replay.status_code == 200
    assert sub_replay.json()["idempotent_replay"] is True
    assert sub_replay.json()["submission_id"] == sdata["submission_id"]
