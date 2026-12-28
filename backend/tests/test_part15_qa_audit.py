"""Post-Implementation QA Audit test suite for BEARLINGO Part 15."""

from __future__ import annotations

from fastapi.testclient import TestClient
from sqlalchemy import func, inspect, select, update

from app.db.session import SessionLocal, engine
from app.main import app
from app.models.admin_cms import AdminAuditLog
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
from app.models.gamification import UserGamification, XPTransaction
from app.models.notifications import Notification
from app.models.user import User
from app.services import curriculum as curr_service
from app.services.curriculum import grade_exercise
from app.services.curriculum_seed import ensure_curriculum_seeded
from tests.test_auth import clean, signed_in  # noqa: F401


def _set_role(email: str, role: str) -> None:
    with SessionLocal.begin() as db:
        db.execute(update(User).where(User.email == email).values(role=role))


def test_qa_db_schema_constraints_indexes_and_seed_idempotency():
    insp = inspect(engine)
    tables = set(insp.get_table_names())
    expected_tables = {
        "languages",
        "proficiency_levels",
        "curricula",
        "curriculum_modules",
        "curriculum_units",
        "curriculum_lessons",
        "curriculum_exercises",
        "user_curriculum_enrollments",
        "user_curriculum_lesson_progress",
        "user_exercise_submissions",
    }
    assert expected_tables.issubset(tables)

    # Verify foreign keys exist on dependent tables
    for tbl in expected_tables - {"languages"}:
        assert len(insp.get_foreign_keys(tbl)) >= 1, f"Missing FK on {tbl}"

    # Verify indexes exist on key lookup tables
    for tbl in ("languages", "proficiency_levels", "curricula", "curriculum_exercises", "user_exercise_submissions"):
        assert len(insp.get_indexes(tbl)) >= 1, f"Missing indexes on {tbl}"

    # Run seed 3 consecutive times — must be 100% idempotent
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        r2 = ensure_curriculum_seeded(db)
        r3 = ensure_curriculum_seeded(db)
        assert all(v == 0 for v in r2.values())
        assert all(v == 0 for v in r3.values())
        assert db.scalar(select(func.count(Language.code))) == 7
        assert db.scalar(select(func.count(ProficiencyLevel.id))) == 41


def test_qa_all_nine_exercise_types_server_side_grading():
    cases = [
        ("multiple_choice", {"value": "is"}, "is", "are"),
        ("fill_blank", {"accepted": ["don't", "do not"]}, "DO NOT", "doesn't"),
        ("matching", {"pairs": {"I": "am", "He": "is"}}, {"I": "am", "He": "is"}, {"I": "is", "He": "am"}),
        ("sentence_ordering", {"order": ["Nice", "to", "meet", "you"]}, ["Nice", "to", "meet", "you"], ["you", "meet", "to", "Nice"]),
        ("true_false", {"value": "true"}, "true", "false"),
        ("reading_comprehension", {"value": "In the park"}, "in the park", "At school"),
        ("listening_comprehension", {"value": "One iced coffee"}, "One iced coffee", "Two teas"),
        ("vocabulary_practice", {"value": "student"}, " student ", "teacher"),
        ("grammar_practice", {"value": "studies"}, "studies", "study"),
    ]
    for ex_type, correct_answer, good_input, bad_input in cases:
        ex = CurriculumExercise(exercise_type=ex_type, prompt="p", payload={}, correct_answer=correct_answer)
        ok, _ = grade_exercise(ex, good_input)
        fail, _ = grade_exercise(ex, bad_input)
        assert ok is True, f"{ex_type} should pass"
        assert fail is False, f"{ex_type} should fail"


def test_qa_seventy_percent_threshold_cross_lesson_idempotency_and_unpublished_block():
    admin = signed_in("qa_admin_thresh@example.com")
    _set_role("qa_admin_thresh@example.com", "admin")

    levels = admin.get("/api/v1/admin/curriculum/levels?language_code=en").json()
    a1 = next(lv for lv in levels if lv["code"] == "A1")
    curr = admin.post(
        "/api/v1/admin/curriculum/curricula",
        json={"language_code": "en", "level_id": a1["id"], "title": "QA Threshold Course", "status": "published"},
    ).json()
    mod = admin.post(f"/api/v1/admin/curriculum/curricula/{curr['id']}/modules", json={"title": "M1"}).json()
    unit = admin.post(f"/api/v1/admin/curriculum/modules/{mod['id']}/units", json={"title": "U1"}).json()
    les_a = admin.post(f"/api/v1/admin/curriculum/units/{unit['id']}/lessons", json={"title": "L-Threshold"}).json()
    les_b = admin.post(f"/api/v1/admin/curriculum/units/{unit['id']}/lessons", json={"title": "L-Other"}).json()

    # Create 10 exercises on les_a to test exact 60% vs 70% boundary
    ex_ids = []
    for i in range(10):
        ex = admin.post(
            "/api/v1/admin/curriculum/exercises",
            json={
                "lesson_id": les_a["id"],
                "exercise_type": "multiple_choice",
                "prompt": f"Question {i}",
                "payload": {"options": ["A", "B"]},
                "correct_answer": {"value": "A"},
            },
        ).json()
        ex_ids.append(ex["id"])

    learner = signed_in("qa_learner_thresh@example.com")

    # 6/10 = 60% -> FAIL, not completed
    ans_60 = {str(eid): ("A" if idx < 6 else "B") for idx, eid in enumerate(ex_ids)}
    r60 = learner.post(
        f"/api/v1/curriculum/lessons/{les_a['id']}/submit",
        json={"answers": ans_60, "idempotency_key": "k-60"},
    )
    assert r60.status_code == 200
    assert r60.json()["score_percent"] == 60
    assert r60.json()["passed"] is False
    assert r60.json()["lesson_completed"] is False

    # 7/10 = 70% -> PASS, completed!
    ans_70 = {str(eid): ("A" if idx < 7 else "B") for idx, eid in enumerate(ex_ids)}
    r70 = learner.post(
        f"/api/v1/curriculum/lessons/{les_a['id']}/submit",
        json={"answers": ans_70, "idempotency_key": "k-70"},
    )
    assert r70.status_code == 200
    assert r70.json()["score_percent"] == 70
    assert r70.json()["passed"] is True
    assert r70.json()["lesson_completed"] is True

    # Cross-lesson idempotency_key reuse must return 409 Conflict (Bug #3 regression test)
    r_conflict = learner.post(
        f"/api/v1/curriculum/lessons/{les_b['id']}/submit",
        json={"answers": {}, "idempotency_key": "k-70"},
    )
    assert r_conflict.status_code == 409

    # Archive parent curriculum -> learner submit must be blocked with 404 (Bug #1 & #2 regression test)
    admin.patch(f"/api/v1/admin/curriculum/curricula/{curr['id']}", json={"status": "archived"})
    assert learner.post(f"/api/v1/curriculum/lessons/{les_b['id']}/submit", json={"answers": {}}).status_code == 404
    assert learner.post(f"/api/v1/curriculum/modules/{mod['id']}/assessment/submit", json={"answers": {}}).status_code == 404


def test_qa_gamification_notifications_no_duplicate_and_savepoint_isolation(monkeypatch):
    learner = signed_in("qa_gam_user@example.com")
    detail = learner.get("/api/v1/curriculum/curricula/en-a1-foundations").json()
    lesson1 = detail["modules"][0]["units"][0]["lessons"][0]
    lesson2 = detail["modules"][0]["units"][0]["lessons"][1]

    def _answers_for(lesson_id: int) -> dict:
        with SessionLocal() as db:
            exs = db.scalars(select(CurriculumExercise).where(CurriculumExercise.lesson_id == lesson_id)).all()
            out = {}
            for ex in exs:
                ca = ex.correct_answer
                if ex.exercise_type == "sentence_ordering":
                    out[str(ex.id)] = ca["order"]
                elif ex.exercise_type == "matching":
                    out[str(ex.id)] = ca["pairs"]
                elif "accepted" in ca:
                    out[str(ex.id)] = ca["accepted"][0]
                else:
                    out[str(ex.id)] = ca["value"]
            return out

    ans1 = _answers_for(lesson1["id"])
    r1 = learner.post(f"/api/v1/curriculum/lessons/{lesson1['id']}/submit", json={"answers": ans1, "idempotency_key": "g-1"})
    assert r1.status_code == 200 and r1.json()["passed"] is True

    with SessionLocal() as db:
        uid = db.scalar(select(User.id).where(User.email == "qa_gam_user@example.com"))
        xp_after_1 = db.scalar(select(func.count(XPTransaction.id)).where(XPTransaction.user_id == uid))
        streak_after_1 = db.scalar(select(UserGamification.current_streak).where(UserGamification.user_id == uid))
        notif_after_1 = db.scalar(select(func.count(Notification.id)).where(Notification.user_id == uid))
        assert xp_after_1 >= 1
        assert streak_after_1 == 1
        assert notif_after_1 >= 1

    # Re-submit passing score on SAME lesson with DIFFERENT idempotency_key -> NO duplicate XP/streak/notification
    r2 = learner.post(f"/api/v1/curriculum/lessons/{lesson1['id']}/submit", json={"answers": ans1, "idempotency_key": "g-2"})
    assert r2.status_code == 200 and r2.json()["newly_completed"] is False
    with SessionLocal() as db:
        xp_after_2 = db.scalar(select(func.count(XPTransaction.id)).where(XPTransaction.user_id == uid))
        streak_after_2 = db.scalar(select(UserGamification.current_streak).where(UserGamification.user_id == uid))
        notif_after_2 = db.scalar(select(func.count(Notification.id)).where(Notification.user_id == uid))
        assert xp_after_2 == xp_after_1
        assert streak_after_2 == streak_after_1
        assert notif_after_2 == notif_after_1

    # Savepoint fault isolation: simulate Gamification failure -> lesson2 MUST STILL complete!
    def _boom(*_args, **_kwargs):
        raise RuntimeError("Simulated Gamification DB error")

    monkeypatch.setattr(curr_service, "record_learning_event", _boom)
    ans2 = _answers_for(lesson2["id"])
    r_iso = learner.post(f"/api/v1/curriculum/lessons/{lesson2['id']}/submit", json={"answers": ans2, "idempotency_key": "g-iso"})
    assert r_iso.status_code == 200
    assert r_iso.json()["passed"] is True
    assert r_iso.json()["lesson_completed"] is True
    with SessionLocal() as db:
        prog2 = db.scalar(
            select(UserCurriculumLessonProgress).where(
                UserCurriculumLessonProgress.user_id == uid,
                UserCurriculumLessonProgress.lesson_id == lesson2["id"],
            )
        )
        assert prog2 is not None and prog2.status == "completed"


def test_qa_admin_rbac_matrix_and_full_crud_audit():
    anon = TestClient(app)
    assert anon.get("/api/v1/admin/curriculum/languages").status_code == 401

    user = signed_in("qa_normal@example.com")
    assert user.get("/api/v1/admin/curriculum/languages").status_code == 403

    mod_client = signed_in("qa_mod@example.com")
    _set_role("qa_mod@example.com", "moderator")
    # Moderator can read analytics/lists, cannot mutate curriculum content
    assert mod_client.get("/api/v1/admin/curriculum/analytics").status_code == 200
    assert mod_client.patch("/api/v1/admin/curriculum/languages/en", json={"is_active": True}).status_code == 403

    cm = signed_in("qa_cm@example.com")
    _set_role("qa_cm@example.com", "content_manager")
    # Content manager can add & toggle language, add level, edit lesson
    add_l = cm.post(
        "/api/v1/admin/curriculum/languages",
        json={"code": "pt", "name": "Tiếng Bồ Đào Nha", "native_name": "Português", "flag_emoji": "🇵🇹", "proficiency_system": "CEFR"},
    )
    assert add_l.status_code == 201
    assert cm.patch("/api/v1/admin/curriculum/languages/pt", json={"is_active": False}).status_code == 200

    add_lv = cm.post(
        "/api/v1/admin/curriculum/levels",
        json={"language_code": "pt", "code": "A1", "name": "A1 – Beginner", "framework": "CEFR", "sort_order": 1},
    )
    assert add_lv.status_code == 201
    lv_id = add_lv.json()["id"]
    assert cm.patch(f"/api/v1/admin/curriculum/levels/{lv_id}", json={"description": "Updated A1"}).status_code == 200

    with SessionLocal() as db:
        actions = set(db.scalars(select(AdminAuditLog.action).where(AdminAuditLog.actor_email == "qa_cm@example.com")).all())
        assert {"create_language", "update_language", "create_level", "update_level"}.issubset(actions)
