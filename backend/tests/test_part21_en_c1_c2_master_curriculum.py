"""Automated QA & Regression Test Suite for BEARLINGO Part 21 — English C1 & C2 Master Curricula."""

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

LEGACY_C1_SLUGS = {
    "en-c1-negative-inversion",
    "en-c1-l01-cleft-sentences-emphasis",
    "en-c1-l02-participle-clauses-hedging",
    "en-c1-l03-nominalization-cohesion",
}

LEGACY_C2_SLUGS = {
    "en-c2-subjunctive-precision",
    "en-c2-l01-inverted-conditionals",
    "en-c2-l02-rhetorical-editing-precision",
}

ALL_PART21_LEGACY_SLUGS = LEGACY_C1_SLUGS | LEGACY_C2_SLUGS


def test_part21_all_six_english_cefr_master_curricula_qa_validator_zero_issues():
    """All 6 English CEFR levels (A1–C2) must pass strict Master Curriculum QA validator with 0 issues."""
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)

        expected = {
            "en-a1-foundations": {"modules": 5, "units": 10, "lessons": 50, "exercises": 211},
            "en-a2-everyday-past-travel": {"modules": 5, "units": 10, "lessons": 50, "exercises": 216},
            "en-b1-work-opinions": {"modules": 5, "units": 10, "lessons": 50, "exercises": 222},
            "en-b2-argumentation": {"modules": 5, "units": 10, "lessons": 50, "exercises": 222},
            "en-c1-nuanced-discourse": {"modules": 5, "units": 10, "lessons": 50, "exercises": 222},
            "en-c2-rhetoric-precision": {"modules": 5, "units": 10, "lessons": 50, "exercises": 222},
        }

        for slug, exp in expected.items():
            curr = db.scalar(select(Curriculum).where(Curriculum.slug == slug))
            assert curr is not None, f"Missing curriculum {slug}"
            report = validate_master_curriculum(db, curr)
            assert report["passed"], f"{slug} failed QA ({report['issue_count']} issues): {report['issues'][:10]}"
            assert report["metrics"] == exp

        # Confirm zero copy-paste overlap between C1 and C2 lesson titles/slugs
        c1 = db.scalar(select(Curriculum).where(Curriculum.slug == "en-c1-nuanced-discourse"))
        c2 = db.scalar(select(Curriculum).where(Curriculum.slug == "en-c2-rhetoric-precision"))
        c1_lessons = db.scalars(
            select(CurriculumLesson)
            .join(CurriculumUnit)
            .join(CurriculumModule)
            .where(CurriculumModule.curriculum_id == c1.id)
        ).all()
        c2_lessons = db.scalars(
            select(CurriculumLesson)
            .join(CurriculumUnit)
            .join(CurriculumModule)
            .where(CurriculumModule.curriculum_id == c2.id)
        ).all()
        assert len(c1_lessons) == 50 and len(c2_lessons) == 50
        assert not ({l.slug for l in c1_lessons} & {l.slug for l in c2_lessons})
        assert not ({l.title for l in c1_lessons} & {l.title for l in c2_lessons})


def test_part21_idempotent_reseed_preserves_legacy_c1_c2_ids_and_user_progress():
    """Re-running ensure_curriculum_seeded creates 0 duplicates and preserves all 7 legacy C1/C2 IDs + progress."""
    client = signed_in("p21_preserve@example.com")

    with SessionLocal() as db:
        ensure_curriculum_seeded(db)

        legacy_before = {
            row.slug: row.id
            for row in db.scalars(
                select(CurriculumLesson).where(CurriculumLesson.slug.in_(ALL_PART21_LEGACY_SLUGS))
            ).all()
        }
        assert set(legacy_before.keys()) == ALL_PART21_LEGACY_SLUGS

        user = db.scalar(select(User).where(User.email == "p21_preserve@example.com"))
        assert user is not None

        c1_legacy_id = legacy_before["en-c1-negative-inversion"]
        c2_legacy_id = legacy_before["en-c2-subjunctive-precision"]
        db.add(
            UserCurriculumLessonProgress(
                user_id=user.id,
                lesson_id=c1_legacy_id,
                status="completed",
                best_score=100,
                attempts_count=1,
                time_spent_seconds=180,
                completed_at=now(),
                updated_at=now(),
            )
        )
        db.add(
            UserCurriculumLessonProgress(
                user_id=user.id,
                lesson_id=c2_legacy_id,
                status="completed",
                best_score=95,
                attempts_count=1,
                time_spent_seconds=240,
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

        # Re-run seed twice — strictly idempotent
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
        assert counts_after == counts_before == (7, 41, 41, 106, 136, 378, 1655)

        legacy_after = {
            row.slug: row.id
            for row in db.scalars(
                select(CurriculumLesson).where(CurriculumLesson.slug.in_(ALL_PART21_LEGACY_SLUGS))
            ).all()
        }
        assert legacy_after == legacy_before

    # Verify learner progress preserved via API
    detail_c1 = client.get("/api/v1/curriculum/curricula/en-c1-nuanced-discourse")
    assert detail_c1.status_code == 200
    assert detail_c1.json()["completed_lessons"] == 1
    assert detail_c1.json()["total_lessons"] == 50

    detail_c2 = client.get("/api/v1/curriculum/curricula/en-c2-rhetoric-precision")
    assert detail_c2.status_code == 200
    assert detail_c2.json()["completed_lessons"] == 1
    assert detail_c2.json()["total_lessons"] == 50


def _collect_correct_answers(lesson_id: int) -> dict[str, object]:
    with SessionLocal() as db:
        db_exercises = db.scalars(
            select(CurriculumExercise)
            .where(CurriculumExercise.lesson_id == lesson_id)
            .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
        ).all()
        answers: dict[str, object] = {}
        for ex in db_exercises:
            ca = ex.correct_answer
            if ex.exercise_type == "sentence_ordering":
                answers[str(ex.id)] = ca["order"]
            elif ex.exercise_type == "matching":
                answers[str(ex.id)] = ca["pairs"]
            else:
                answers[str(ex.id)] = ca["value"]
        return answers


def test_part21_c1_and_c2_api_learner_journey_listening_and_assessments():
    """End-to-end learner journey through English C1 & C2: catalog, enroll, lessons, TTS listening, grading & assessments."""
    client = signed_in("p21_journey@example.com")

    for slug in ("en-c1-nuanced-discourse", "en-c2-rhetoric-precision"):
        # 1. Curriculum detail structure
        res_curr = client.get(f"/api/v1/curriculum/curricula/{slug}")
        assert res_curr.status_code == 200
        curr_data = res_curr.json()
        assert curr_data["total_lessons"] == 50
        assert len(curr_data["modules"]) == 5
        assert sum(len(m["units"]) for m in curr_data["modules"]) == 10
        assert curr_data["final_assessment_count"] == 12

        # 2. Enroll
        res_enroll = client.post(f"/api/v1/curriculum/curricula/{curr_data['id']}/enroll")
        assert res_enroll.status_code == 201
        assert res_enroll.json()["enrolled"] is True

        # 3. Inspect Lesson 1 (rich schema, navigation, zero answer leaks)
        first_lesson_id = curr_data["modules"][0]["units"][0]["lessons"][0]["id"]
        res_l1 = client.get(f"/api/v1/curriculum/lessons/{first_lesson_id}")
        assert res_l1.status_code == 200
        l1 = res_l1.json()
        assert l1["navigation"]["prev_lesson"] is None
        assert l1["navigation"]["next_lesson"] is not None
        assert l1["navigation"]["lesson_index"] == 1
        assert l1["navigation"]["total_lessons_in_curriculum"] == 50
        assert isinstance(l1["content"]["summary"], list) and len(l1["content"]["summary"]) >= 1
        assert isinstance(l1["content"]["knowledge_connection"], dict)
        assert isinstance(l1["content"]["guided_practice"], dict)
        assert isinstance(l1["content"]["independent_practice"], dict)
        for ex in l1["exercises"]:
            assert "correct_answer" not in ex

        # 4. Submit Lesson 1 with exact answers + verify idempotent replay
        answers = _collect_correct_answers(first_lesson_id)
        sub1 = client.post(
            f"/api/v1/curriculum/lessons/{first_lesson_id}/submit",
            json={"answers": answers, "time_spent_seconds": 140, "idempotency_key": f"p21-{slug}-l1"},
        )
        assert sub1.status_code == 200, sub1.text
        s1 = sub1.json()
        assert s1["passed"] is True
        assert s1["score_percent"] == 100
        assert s1["idempotent_replay"] is False

        sub2 = client.post(
            f"/api/v1/curriculum/lessons/{first_lesson_id}/submit",
            json={"answers": answers, "time_spent_seconds": 140, "idempotency_key": f"p21-{slug}-l1"},
        )
        assert sub2.status_code == 200
        assert sub2.json()["idempotent_replay"] is True

        # 5. Inspect Unit 1 Listening lesson — honest TTS disclosure & Part 18 compatibility
        listening_id = curr_data["modules"][0]["units"][0]["lessons"][3]["id"]
        res_lst = client.get(f"/api/v1/curriculum/lessons/{listening_id}")
        assert res_lst.status_code == 200
        lst = res_lst.json()["content"]["listening"]
        assert lst["audio_status"] == "tts_only"
        assert lst["audio_source"] == "web_speech_tts"
        assert lst.get("transcript") and lst.get("transcript_vi")

        # 6. Inspect Capstone Lesson 50 (last lesson of curriculum)
        last_lesson_id = curr_data["modules"][-1]["units"][-1]["lessons"][-1]["id"]
        res_last = client.get(f"/api/v1/curriculum/lessons/{last_lesson_id}")
        assert res_last.status_code == 200
        last_data = res_last.json()
        assert last_data["navigation"]["lesson_index"] == 50
        assert last_data["navigation"]["next_lesson"] is None
        assert last_data["navigation"]["is_last_in_unit"] is True
        assert last_data["navigation"]["unit_assessment_count"] == 4
        assert isinstance(last_data["content"]["summary"], list)

        # 7. Unit Assessment, Module Assessment & Final Assessment endpoints (no correct_answer leak)
        unit_id = curr_data["modules"][0]["units"][0]["id"]
        res_ua = client.get(f"/api/v1/curriculum/units/{unit_id}/assessment")
        assert res_ua.status_code == 200
        assert len(res_ua.json()["exercises"]) == 4
        for ex in res_ua.json()["exercises"]:
            assert "correct_answer" not in ex

        mod_id = curr_data["modules"][0]["id"]
        res_ma = client.get(f"/api/v1/curriculum/modules/{mod_id}/assessment")
        assert res_ma.status_code == 200
        assert len(res_ma.json()["exercises"]) == 4
        for ex in res_ma.json()["exercises"]:
            assert "correct_answer" not in ex

        res_fa = client.get(f"/api/v1/curriculum/curricula/{curr_data['id']}/final-assessment")
        assert res_fa.status_code == 200
        assert len(res_fa.json()["exercises"]) == 12
        for ex in res_fa.json()["exercises"]:
            assert "correct_answer" not in ex

    # 8. Part 18 /listening catalog compatibility for English C1 & C2
    for level_code in ("C1", "C2"):
        res_p18 = client.get(f"/api/v1/curriculum/listening?language_code=en&level_code={level_code}")
        assert res_p18.status_code == 200
        p18 = res_p18.json()
        assert p18["total"] == 10
        assert p18["audio_pipeline"] == "web_speech_tts"
        assert len(p18["items"]) == 10
        assert all(item["audio_source"] == "web_speech_tts" for item in p18["items"])
