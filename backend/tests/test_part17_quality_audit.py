"""Part 17 Quality Audit regression tests: 41-level completeness, exhaustive grading, and E2E progress recovery."""

from __future__ import annotations

from sqlalchemy import func, select

from app.db.session import SessionLocal
from app.models.curriculum import (
    Curriculum,
    CurriculumExercise,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
)
from app.services.curriculum import grade_exercise
from tests.test_auth import clean, signed_in  # noqa: F401


def test_part17_all_41_curricula_have_complete_assessments_and_quality_flags():
    client = signed_in("p17_completeness@example.com")
    assert client.get("/api/v1/curriculum/coverage").status_code == 200

    with SessionLocal() as db:
        curricula = db.scalars(select(Curriculum)).all()
        assert len(curricula) == 41

        # Every published lesson must be quality_checked=True
        lessons = db.scalars(select(CurriculumLesson)).all()
        assert len(lessons) >= 98
        unchecked = [l.slug for l in lessons if not l.quality_checked or l.status != "published"]
        assert unchecked == [], f"Lessons not published/quality_checked: {unchecked}"

        # Every curriculum must have unit, module, and final assessments
        for c in curricula:
            mod_ids = db.scalars(select(CurriculumModule.id).where(CurriculumModule.curriculum_id == c.id)).all()
            unit_ids = db.scalars(select(CurriculumUnit.id).where(CurriculumUnit.module_id.in_(mod_ids))).all()
            u_cnt = db.scalar(
                select(func.count(CurriculumExercise.id)).where(
                    CurriculumExercise.unit_id.in_(unit_ids), CurriculumExercise.assessment_scope == "unit"
                )
            ) or 0
            m_cnt = db.scalar(
                select(func.count(CurriculumExercise.id)).where(
                    CurriculumExercise.module_id.in_(mod_ids), CurriculumExercise.assessment_scope == "module"
                )
            ) or 0
            f_cnt = db.scalar(
                select(func.count(CurriculumExercise.id)).where(
                    CurriculumExercise.curriculum_id == c.id, CurriculumExercise.assessment_scope == "final"
                )
            ) or 0
            assert u_cnt >= 1, f"{c.slug} missing unit assessment"
            assert m_cnt >= 1, f"{c.slug} missing module assessment"
            assert f_cnt >= 1, f"{c.slug} missing final assessment"


def test_part17_exhaustive_grading_accuracy_on_all_exercises():
    client = signed_in("p17_grading@example.com")
    assert client.get("/api/v1/curriculum/coverage").status_code == 200

    with SessionLocal() as db:
        exercises = db.scalars(select(CurriculumExercise)).all()
        assert len(exercises) >= 436
        for ex in exercises:
            ca = ex.correct_answer or {}
            payload = ex.payload or {}
            if ex.exercise_type == "sentence_ordering":
                order = ca["order"]
                assert sorted(payload["words"]) == sorted(order), f"Ex {ex.id} words != order"
                assert grade_exercise(ex, order)[0] is True
            elif ex.exercise_type == "matching":
                pairs = ca["pairs"]
                assert grade_exercise(ex, pairs)[0] is True
            elif ex.exercise_type == "true_false":
                val = ca["value"]
                opp = "false" if str(val).lower() == "true" else "true"
                assert grade_exercise(ex, val)[0] is True
                assert grade_exercise(ex, opp)[0] is False
            elif ex.exercise_type == "fill_blank":
                accepted = ca.get("accepted") or [ca["value"]]
                for acc in accepted:
                    assert grade_exercise(ex, acc)[0] is True
                assert grade_exercise(ex, "__wrong_answer_p17__")[0] is False
            else:
                opts = payload["options"]
                assert len(opts) == len(set(opts)), f"Duplicate options in Ex {ex.id}"
                val = ca["value"]
                assert grade_exercise(ex, val)[0] is True
                wrong = next(o for o in opts if o != val)
                assert grade_exercise(ex, wrong)[0] is False


def test_part17_e2e_learner_journey_and_progress_recovery():
    # 1. Select language -> level -> curriculum -> enroll -> study -> submit
    c = signed_in("p17_journey@example.com")
    langs = c.get("/api/v1/curriculum/languages").json()
    assert len(langs) == 7
    levels_res = c.get("/api/v1/curriculum/languages/ja/levels").json()
    assert len(levels_res["levels"]) == 5

    curr = c.get("/api/v1/curriculum/curricula/ja-n5-starter").json()
    assert curr["enrolled"] is False
    enr = c.post(f"/api/v1/curriculum/curricula/{curr['id']}/enroll")
    assert enr.status_code == 201

    first_lesson_id = curr["modules"][0]["units"][0]["lessons"][0]["id"]
    ld = c.get(f"/api/v1/curriculum/lessons/{first_lesson_id}").json()
    assert all("correct_answer" not in e for e in ld["exercises"])

    with SessionLocal() as db:
        ans = {}
        for ex in ld["exercises"]:
            row = db.get(CurriculumExercise, ex["id"])
            ca = row.correct_answer
            ans[str(row.id)] = ca.get("value") or (ca.get("accepted") or [""])[0] or ca.get("order") or ca.get("pairs")

    sub = c.post(
        f"/api/v1/curriculum/lessons/{first_lesson_id}/submit",
        json={"answers": ans, "time_spent_seconds": 45, "idempotency_key": "p17-ja-n5-l1"},
    )
    assert sub.status_code == 200
    assert sub.json()["passed"] is True
    assert sub.json()["lesson_completed"] is True

    # 2. Recover progress on reload / next fetch
    curr_after = c.get("/api/v1/curriculum/curricula/ja-n5-starter").json()
    assert curr_after["enrolled"] is True
    assert curr_after["completed_lessons"] == 1
    assert curr_after["next_lesson_id"] != first_lesson_id
    ld_after = c.get(f"/api/v1/curriculum/lessons/{first_lesson_id}").json()
    assert ld_after["progress"]["status"] == "completed"
    assert ld_after["progress"]["best_score"] == 100
