"""Automated tests for BEARLINGO Part 15 – Multilingual Curricula, Exercises, Progress & Admin CMS."""

from __future__ import annotations

from fastapi.testclient import TestClient
from sqlalchemy import select, update

from app.db.session import SessionLocal
from app.main import app
from app.models.admin_cms import AdminAuditLog
from app.models.curriculum import CurriculumExercise
from app.models.user import User
from tests.test_auth import clean, signed_in  # noqa: F401


def _promote(email: str, role: str = "admin") -> None:
    with SessionLocal.begin() as db:
        db.execute(update(User).where(User.email == email).values(role=role))


def test_curriculum_requires_auth_and_admin_rbac():
    anon = TestClient(app)
    assert anon.get("/api/v1/curriculum/languages").status_code == 401
    assert anon.get("/api/v1/admin/curriculum/analytics").status_code == 401

    learner = signed_in("learner_rbac@example.com")
    assert learner.get("/api/v1/curriculum/languages").status_code == 200
    assert learner.get("/api/v1/admin/curriculum/analytics").status_code == 403
    assert (
        learner.post(
            "/api/v1/admin/curriculum/languages",
            json={"code": "it", "name": "Italian", "native_name": "Italiano"},
        ).status_code
        == 403
    )


def test_seven_languages_and_distinct_proficiency_systems():
    client = signed_in("polyglot@example.com")
    r = client.get("/api/v1/curriculum/languages")
    assert r.status_code == 200
    langs = r.json()
    codes = {x["code"] for x in langs}
    assert codes == {"en", "zh", "ja", "ko", "fr", "de", "es"}

    # Verify Chinese strictly uses HSK 2.0 (6 levels, not 9)
    zh = client.get("/api/v1/curriculum/languages/zh/levels")
    assert zh.status_code == 200
    zh_levels = zh.json()["levels"]
    assert len(zh_levels) == 6
    assert all(lv["framework"] == "HSK 2.0" for lv in zh_levels)

    # Verify Japanese uses JLPT N5-N1 (5 levels)
    ja = client.get("/api/v1/curriculum/languages/ja/levels")
    assert ja.status_code == 200
    assert [lv["code"] for lv in ja.json()["levels"]] == ["N5", "N4", "N3", "N2", "N1"]

    # Verify Korean uses TOPIK 1-6 (6 levels)
    ko = client.get("/api/v1/curriculum/languages/ko/levels")
    assert ko.status_code == 200
    assert len(ko.json()["levels"]) == 6


def test_full_learning_flow_grading_idempotency_and_user_isolation():
    alice = signed_in("alice_p15@example.com")

    # 1. Inspect English A1 curriculum & enroll
    detail = alice.get("/api/v1/curriculum/curricula/en-a1-foundations")
    assert detail.status_code == 200
    body = detail.json()
    assert body["enrolled"] is False
    assert body["total_lessons"] >= 4
    first_lesson = body["modules"][0]["units"][0]["lessons"][0]

    enr = alice.post(f"/api/v1/curriculum/curricula/{body['id']}/enroll")
    assert enr.status_code == 201
    assert enr.json()["enrolled"] is True

    # 2. Fetch lesson — ensure correct_answer is NOT leaked to learner
    les_res = alice.get(f"/api/v1/curriculum/lessons/{first_lesson['id']}")
    assert les_res.status_code == 200
    les = les_res.json()
    assert len(les["exercises"]) == 4
    for ex in les["exercises"]:
        assert "correct_answer" not in ex

    # 3. Failing submission (< 70%) must NOT mark lesson completed
    wrong_answers = {str(ex["id"]): "wrong" for ex in les["exercises"]}
    fail_res = alice.post(
        f"/api/v1/curriculum/lessons/{first_lesson['id']}/submit",
        json={"answers": wrong_answers, "time_spent_seconds": 30, "idempotency_key": "alice-fail-1"},
    )
    assert fail_res.status_code == 200
    fail_data = fail_res.json()
    assert fail_data["passed"] is False
    assert fail_data["lesson_completed"] is False
    assert fail_data["score_percent"] == 0

    # 4. Correct submission across multiple_choice, fill_blank, sentence_ordering, matching
    with SessionLocal() as db:
        exs = db.scalars(
            select(CurriculumExercise)
            .where(CurriculumExercise.lesson_id == first_lesson["id"])
            .order_by(CurriculumExercise.sort_order)
        ).all()
        right_answers = {}
        for ex in exs:
            ca = ex.correct_answer
            if ex.exercise_type == "sentence_ordering":
                right_answers[str(ex.id)] = ca["order"]
            elif ex.exercise_type == "matching":
                right_answers[str(ex.id)] = ca["pairs"]
            else:
                right_answers[str(ex.id)] = ca["value"]

    pass_res = alice.post(
        f"/api/v1/curriculum/lessons/{first_lesson['id']}/submit",
        json={"answers": right_answers, "time_spent_seconds": 60, "idempotency_key": "alice-pass-1"},
    )
    assert pass_res.status_code == 200
    pass_data = pass_res.json()
    assert pass_data["passed"] is True
    assert pass_data["score_percent"] == 100
    assert pass_data["lesson_completed"] is True
    assert pass_data["idempotent_replay"] is False

    # 5. Idempotency replay returns exact same submission without duplicating
    replay = alice.post(
        f"/api/v1/curriculum/lessons/{first_lesson['id']}/submit",
        json={"answers": right_answers, "time_spent_seconds": 60, "idempotency_key": "alice-pass-1"},
    )
    assert replay.status_code == 200
    assert replay.json()["idempotent_replay"] is True
    assert replay.json()["submission_id"] == pass_data["submission_id"]

    # 6. Check module chapter assessment
    mod_id = body["modules"][0]["id"]
    mod_test = alice.get(f"/api/v1/curriculum/modules/{mod_id}/assessment")
    assert mod_test.status_code == 200
    assert len(mod_test.json()["exercises"]) >= 2

    # 7. Check Alice's progress
    prog = alice.get("/api/v1/curriculum/progress").json()
    assert prog["enrolled_curricula_count"] == 1
    assert prog["completed_lessons_count"] == 1

    # 8. User isolation: Bob sees zero of Alice's progress
    bob = signed_in("bob_p15@example.com")
    bob_prog = bob.get("/api/v1/curriculum/progress").json()
    assert bob_prog["enrolled_curricula_count"] == 0
    assert bob_prog["completed_lessons_count"] == 0
    bob_detail = bob.get("/api/v1/curriculum/curricula/en-a1-foundations").json()
    assert bob_detail["enrolled"] is False
    assert bob_detail["completed_lessons"] == 0


def test_admin_curriculum_crud_publishing_and_analytics():
    admin = signed_in("admin_p15@example.com")
    _promote("admin_p15@example.com", "admin")

    # Get English A2 level_id
    levels = admin.get("/api/v1/admin/curriculum/levels?language_code=en").json()
    a2 = next(lv for lv in levels if lv["code"] == "A2")

    # Create draft curriculum
    c_res = admin.post(
        "/api/v1/admin/curriculum/curricula",
        json={
            "language_code": "en",
            "level_id": a2["id"],
            "title": "English A2 Business Basics",
            "description": "Workplace A2 English.",
            "estimated_hours": 12,
            "status": "draft",
        },
    )
    assert c_res.status_code == 201
    curr_id = c_res.json()["id"]
    slug = c_res.json()["slug"]

    # Draft curriculum is NOT visible to learner detail endpoint
    assert admin.get(f"/api/v1/curriculum/curricula/{slug}").status_code == 404

    # Publish curriculum
    pub = admin.patch(f"/api/v1/admin/curriculum/curricula/{curr_id}", json={"status": "published"})
    assert pub.status_code == 200
    assert pub.json()["status"] == "published"
    assert admin.get(f"/api/v1/curriculum/curricula/{slug}").status_code == 200

    # Add module -> unit -> lesson -> exercise
    mod = admin.post(f"/api/v1/admin/curriculum/curricula/{curr_id}/modules", json={"title": "Module 1"}).json()
    unit = admin.post(f"/api/v1/admin/curriculum/modules/{mod['id']}/units", json={"title": "Unit 1"}).json()
    les = admin.post(
        f"/api/v1/admin/curriculum/units/{unit['id']}/lessons",
        json={"title": "Office Emails", "skill_focus": "writing", "objective": "Write short emails"},
    ).json()
    ex = admin.post(
        "/api/v1/admin/curriculum/exercises",
        json={
            "lesson_id": les["id"],
            "exercise_type": "multiple_choice",
            "prompt": "Best email greeting?",
            "payload": {"options": ["Dear Team,", "Yo!"]},
            "correct_answer": {"value": "Dear Team,"},
            "explanation": "Formal greeting.",
        },
    )
    assert ex.status_code == 201

    # Verify analytics & immutable audit log
    analytics = admin.get("/api/v1/admin/curriculum/analytics")
    assert analytics.status_code == 200
    assert analytics.json()["summary"]["active_languages"] == 7
    assert analytics.json()["summary"]["published_curricula"] >= 13

    with SessionLocal() as db:
        audit_count = len(db.scalars(select(AdminAuditLog).where(AdminAuditLog.action == "create_curriculum")).all())
        assert audit_count >= 1
