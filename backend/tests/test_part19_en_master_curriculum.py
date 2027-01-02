"""Automated QA & Regression Test Suite for BEARLINGO Part 19 — English A1 & A2 Master Curricula."""

from __future__ import annotations

from sqlalchemy import func, select

from app.db.session import SessionLocal
from app.models.curriculum import (
    Curriculum,
    CurriculumExercise,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
    Language,
    ProficiencyLevel,
    UserCurriculumLessonProgress,
)
from app.models.user import User, now
from app.services.content_validator import validate_master_curriculum
from app.services.curriculum_seed import ensure_curriculum_seeded
from tests.test_auth import clean, signed_in  # noqa: F401

LEGACY_SLUGS = {
    "en-a1-greetings-to-be",
    "en-a1-daily-routine-present-simple",
    "en-a1-reading-weekend",
    "en-a1-listening-coffee-shop",
    "en-a2-past-simple-travel",
}


def test_part19_master_curricula_qa_validator_zero_issues():
    """Both English A1 and A2 Master Curricula must pass strict Part 19 QA validator with 0 issues."""
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)

        expected = {
            "en-a1-foundations": {"modules": 5, "units": 10, "lessons": 50, "exercises": 211},
            "en-a2-everyday-past-travel": {"modules": 5, "units": 10, "lessons": 50, "exercises": 216},
        }

        for slug, exp in expected.items():
            curr = db.scalar(select(Curriculum).where(Curriculum.slug == slug))
            assert curr is not None, f"Missing curriculum {slug}"
            report = validate_master_curriculum(db, curr)
            assert report["passed"], f"{slug} failed QA ({report['issue_count']} issues): {report['issues'][:10]}"
            assert report["metrics"] == exp


def test_part19_idempotent_reseed_preserves_legacy_ids_and_user_progress():
    """Re-running ensure_curriculum_seeded creates 0 duplicates and preserves legacy IDs + learner progress."""
    client = signed_in("p19_preserve@example.com")

    with SessionLocal() as db:
        ensure_curriculum_seeded(db)

        legacy_before = {
            row.slug: row.id
            for row in db.scalars(select(CurriculumLesson).where(CurriculumLesson.slug.in_(LEGACY_SLUGS))).all()
        }
        assert set(legacy_before.keys()) == LEGACY_SLUGS

        user = db.scalar(select(User).where(User.email == "p19_preserve@example.com"))
        assert user is not None

        a1_legacy_id = legacy_before["en-a1-greetings-to-be"]
        a2_legacy_id = legacy_before["en-a2-past-simple-travel"]
        db.add(
            UserCurriculumLessonProgress(
                user_id=user.id,
                lesson_id=a1_legacy_id,
                status="completed",
                best_score=100,
                attempts_count=1,
                time_spent_seconds=120,
                completed_at=now(),
                updated_at=now(),
            )
        )
        db.add(
            UserCurriculumLessonProgress(
                user_id=user.id,
                lesson_id=a2_legacy_id,
                status="completed",
                best_score=90,
                attempts_count=2,
                time_spent_seconds=180,
                completed_at=now(),
                updated_at=now(),
            )
        )
        db.commit()

        counts_before = (
            db.scalar(select(func.count(Language.code))),
            db.scalar(select(func.count(ProficiencyLevel.id))),
            db.scalar(select(func.count(Curriculum.id))),
            db.scalar(select(func.count(CurriculumModule.id))),
            db.scalar(select(func.count(CurriculumUnit.id))),
            db.scalar(select(func.count(CurriculumLesson.id))),
            db.scalar(select(func.count(CurriculumExercise.id))),
        )

        # Re-run seed twice
        r1 = ensure_curriculum_seeded(db)
        r2 = ensure_curriculum_seeded(db)
        assert r1 == {"languages": 0, "levels": 0, "curricula": 0, "lessons": 0, "exercises": 0}
        assert r2 == {"languages": 0, "levels": 0, "curricula": 0, "lessons": 0, "exercises": 0}

        counts_after = (
            db.scalar(select(func.count(Language.code))),
            db.scalar(select(func.count(ProficiencyLevel.id))),
            db.scalar(select(func.count(Curriculum.id))),
            db.scalar(select(func.count(CurriculumModule.id))),
            db.scalar(select(func.count(CurriculumUnit.id))),
            db.scalar(select(func.count(CurriculumLesson.id))),
            db.scalar(select(func.count(CurriculumExercise.id))),
        )
        assert counts_after == counts_before == (7, 41, 41, 111, 147, 453, 2066)

        legacy_after = {
            row.slug: row.id
            for row in db.scalars(select(CurriculumLesson).where(CurriculumLesson.slug.in_(LEGACY_SLUGS))).all()
        }
        assert legacy_after == legacy_before

    # Verify user progress is 100% preserved via API
    detail_a1 = client.get("/api/v1/curriculum/curricula/en-a1-foundations")
    assert detail_a1.status_code == 200
    assert detail_a1.json()["completed_lessons"] == 1
    assert detail_a1.json()["total_lessons"] == 50

    detail_a2 = client.get("/api/v1/curriculum/curricula/en-a2-everyday-past-travel")
    assert detail_a2.status_code == 200
    assert detail_a2.json()["completed_lessons"] == 1
    assert detail_a2.json()["total_lessons"] == 50


def test_part19_api_lesson_navigation_content_security_and_learner_journey():
    """End-to-end learner journey through English A1 & A2 via API without leaking correct_answer."""
    client = signed_in("p19_journey@example.com")

    # 1. Fetch English A1 curriculum detail
    res_curr = client.get("/api/v1/curriculum/curricula/en-a1-foundations")
    assert res_curr.status_code == 200
    curr_data = res_curr.json()
    assert curr_data["total_lessons"] == 50
    assert len(curr_data["modules"]) == 5
    assert sum(len(m["units"]) for m in curr_data["modules"]) == 10
    assert curr_data["final_assessment_count"] == 10

    # 2. Enroll
    res_enroll = client.post(f"/api/v1/curriculum/curricula/{curr_data['id']}/enroll")
    assert res_enroll.status_code == 201
    assert res_enroll.json()["enrolled"] is True

    # 3. Inspect Lesson 1 (rich content + navigation + no answer leak)
    first_lesson_id = curr_data["modules"][0]["units"][0]["lessons"][0]["id"]
    res_l1 = client.get(f"/api/v1/curriculum/lessons/{first_lesson_id}")
    assert res_l1.status_code == 200
    l1 = res_l1.json()
    assert l1["navigation"]["prev_lesson"] is None
    assert l1["navigation"]["next_lesson"] is not None
    assert l1["navigation"]["lesson_index"] == 1
    assert l1["navigation"]["total_lessons_in_curriculum"] == 50
    for req_field in (
        "learning_objectives",
        "introduction",
        "guided_practice",
        "independent_practice",
        "summary",
        "knowledge_connection",
    ):
        assert l1["content"].get(req_field), f"Missing {req_field} in API lesson response"
    for ex in l1["exercises"]:
        assert "correct_answer" not in ex

    # 4. Submit Lesson 1 with exact answers from DB & verify completion + idempotent replay
    with SessionLocal() as db:
        db_exercises = db.scalars(
            select(CurriculumExercise)
            .where(CurriculumExercise.lesson_id == first_lesson_id)
            .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
        ).all()
        answers = {}
        for ex in db_exercises:
            ca = ex.correct_answer
            if ex.exercise_type == "sentence_ordering":
                answers[str(ex.id)] = ca["order"]
            elif ex.exercise_type == "matching":
                answers[str(ex.id)] = ca["pairs"]
            else:
                answers[str(ex.id)] = ca["value"]

    sub1 = client.post(
        f"/api/v1/curriculum/lessons/{first_lesson_id}/submit",
        json={"answers": answers, "time_spent_seconds": 90, "idempotency_key": "p19-l1-key"},
    )
    assert sub1.status_code == 200, sub1.text
    s1 = sub1.json()
    assert s1["passed"] is True
    assert s1["score_percent"] == 100
    assert s1["idempotent_replay"] is False

    # Replay same idempotency_key
    sub2 = client.post(
        f"/api/v1/curriculum/lessons/{first_lesson_id}/submit",
        json={"answers": answers, "time_spent_seconds": 90, "idempotency_key": "p19-l1-key"},
    )
    assert sub2.status_code == 200
    assert sub2.json()["idempotent_replay"] is True

    # 5. Navigate to Lesson 4 of Unit 1 (Listening) and verify honest audio_status="tts_only"
    listening_lesson_id = curr_data["modules"][0]["units"][0]["lessons"][3]["id"]
    res_lst = client.get(f"/api/v1/curriculum/lessons/{listening_lesson_id}")
    assert res_lst.status_code == 200
    lst_data = res_lst.json()
    lst_sec = lst_data["content"]["listening"]
    assert lst_sec["audio_status"] == "tts_only"
    assert lst_sec.get("transcript") or lst_sec.get("audio_text") or lst_sec.get("script")
    assert lst_data["navigation"]["prev_lesson"] is not None
    assert lst_data["navigation"]["next_lesson"] is not None

    # 6. Check last lesson of Unit 1 flags is_last_in_unit=True & exposes unit_assessment_count >= 3
    u1_last_id = curr_data["modules"][0]["units"][0]["lessons"][-1]["id"]
    res_u1_last = client.get(f"/api/v1/curriculum/lessons/{u1_last_id}")
    assert res_u1_last.status_code == 200
    assert res_u1_last.json()["navigation"]["is_last_in_unit"] is True
    assert res_u1_last.json()["navigation"]["unit_assessment_count"] >= 3

    # 7. Check English A2 Final Assessment endpoint
    res_a2 = client.get("/api/v1/curriculum/curricula/en-a2-everyday-past-travel")
    assert res_a2.status_code == 200
    a2_id = res_a2.json()["id"]
    res_fa = client.get(f"/api/v1/curriculum/curricula/{a2_id}/final-assessment")
    assert res_fa.status_code == 200
    assert len(res_fa.json()["exercises"]) == 10
    for ex in res_fa.json()["exercises"]:
        assert "correct_answer" not in ex
