"""Part 31 – Comprehensive tests for Personalized Learning Experience & Learning Journey System."""

from __future__ import annotations

from datetime import timedelta
from pathlib import Path
import time

from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
import pytest
from sqlalchemy import event, func, select, text

from app.core import ratelimit
from app.core.security import hasher
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.main import app
from app.models.ai_tutor import UserLearningMistake
from app.models.curriculum import (
    Curriculum,
    CurriculumExercise,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
    ProficiencyLevel,
    UserCurriculumLessonProgress,
)
from app.models.learning import UserLanguage, UserLessonSession
from app.models.user import User, now
from app.models.vocabulary import UserVocabularyState, VocabularyEntry
from app.services.curriculum_seed import ensure_curriculum_seeded
from app.services.journey import compute_honest_mastery


def _alembic_cfg() -> Config:
    backend_root = Path(__file__).resolve().parents[1]
    cfg = Config(str(backend_root / "alembic.ini"))
    cfg.set_main_option("script_location", str(backend_root / "alembic"))
    return cfg


def _reset_fast() -> None:
    assert engine.url.database.endswith("_test")
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    ratelimit.hits.clear()


def _create_user_and_client(email: str, role: str = "user") -> tuple[int, TestClient]:
    with SessionLocal() as db:
        u = User(
            email=email,
            password_hash=hasher.hash("StrongPass!123"),
            display_name=email.split("@")[0],
            email_verified=True,
            is_active=True,
            role=role,
            created_at=now(),
        )
        db.add(u)
        db.commit()
        uid = u.id
    client = TestClient(app)
    r = client.post("/api/v1/auth/login", json={"email": email, "password": "StrongPass!123"})
    assert r.status_code == 200
    return uid, client


def _get_first_published_lesson(db, language_code: str, level_code: str) -> tuple[CurriculumLesson, list[CurriculumExercise]]:
    lesson = db.scalar(
        select(CurriculumLesson)
        .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
        .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
        .join(Curriculum, Curriculum.id == CurriculumModule.curriculum_id)
        .join(ProficiencyLevel, ProficiencyLevel.id == Curriculum.level_id)
        .where(
            Curriculum.language_code == language_code,
            func.upper(ProficiencyLevel.code) == level_code.upper(),
            Curriculum.status == "published",
            CurriculumLesson.status == "published",
        )
        .order_by(CurriculumModule.sort_order, CurriculumUnit.sort_order, CurriculumLesson.sort_order, CurriculumLesson.id)
        .limit(1)
    )
    assert lesson is not None
    exercises = list(
        db.scalars(
            select(CurriculumExercise)
            .where(
                CurriculumExercise.lesson_id == lesson.id,
                CurriculumExercise.assessment_scope == "lesson",
            )
            .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
        ).all()
    )
    return lesson, exercises


def _correct_answers_for(exercises: list[CurriculumExercise]) -> dict[str, object]:
    out: dict[str, object] = {}
    for ex in exercises:
        ca = ex.correct_answer or {}
        if "value" in ca:
            out[str(ex.id)] = ca["value"]
        elif "order" in ca:
            out[str(ex.id)] = ca["order"]
        elif "pairs" in ca:
            out[str(ex.id)] = ca["pairs"]
        elif "accepted" in ca and ca["accepted"]:
            out[str(ex.id)] = ca["accepted"][0]
    return out


# ---------------------------------------------------------------------------
# 1. Migration Upgrade, Downgrade Guard & Schema Verification
# ---------------------------------------------------------------------------


def test_part31_alembic_upgrade_downgrade_guard_and_schema(monkeypatch):
    assert engine.url.database.endswith("_test")
    with engine.begin() as conn:
        conn.execute(text("DROP SCHEMA public CASCADE; CREATE SCHEMA public;"))
    command.upgrade(_alembic_cfg(), "head")
    monkeypatch.delenv("ALLOW_DESTRUCTIVE_DOWNGRADE", raising=False)

    with engine.connect() as conn:
        assert conn.execute(text("SELECT version_num FROM alembic_version")).scalar_one() == "l0a4d86e3c97"

    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        user = User(
            email="p31_mig@example.com",
            password_hash=hasher.hash("StrongPass!123"),
            display_name="Mig P31",
            email_verified=True,
            is_active=True,
            role="user",
            created_at=now(),
        )
        db.add(user)
        db.flush()
        lesson, _ = _get_first_published_lesson(db, "en", "A1")
        db.add(
            UserLessonSession(
                user_id=user.id,
                lesson_id=lesson.id,
                language_code="en",
                current_section="exercises",
                draft_answers_json={"1": "a"},
                session_status="in_progress",
                revision=1,
            )
        )
        db.commit()

    with pytest.raises(RuntimeError, match="DESTRUCTIVE DOWNGRADE BLOCKED"):
        command.downgrade(_alembic_cfg(), "-1")

    monkeypatch.setenv("ALLOW_DESTRUCTIVE_DOWNGRADE", "true")
    command.downgrade(_alembic_cfg(), "-1")
    with engine.connect() as conn:
        assert conn.execute(text("SELECT version_num FROM alembic_version")).scalar_one() == "k9f3c75d2b86"

    command.upgrade(_alembic_cfg(), "head")
    with engine.connect() as conn:
        assert conn.execute(text("SELECT version_num FROM alembic_version")).scalar_one() == "l0a4d86e3c97"


# ---------------------------------------------------------------------------
# 2. Scenario C: Multilingual Learner Profile & Strict Language Isolation
# ---------------------------------------------------------------------------


def test_learner_profile_goals_and_strict_multilingual_isolation():
    _reset_fast()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        en_vocab = db.scalar(select(VocabularyEntry).where(VocabularyEntry.language_code == "en", VocabularyEntry.status == "published"))
        ja_vocab = db.scalar(select(VocabularyEntry).where(VocabularyEntry.language_code == "ja", VocabularyEntry.status == "published"))
        assert en_vocab is not None and ja_vocab is not None
        en_vocab_id, ja_vocab_id = en_vocab.id, ja_vocab.id

    uid, client = _create_user_and_client("p31_multi@example.com")

    # Enroll EN B1 and JA N5 with distinct goals & preferences
    r_en = client.put(
        "/api/v1/journey/goals/en",
        json={
            "framework": "CEFR",
            "level": "B1",
            "daily_minutes": 30,
            "daily_lessons_target": 2,
            "daily_reviews_target": 15,
            "preferred_activities": ["lesson", "listening"],
            "goal": "Giao tiếp công việc",
            "set_active": True,
        },
    )
    assert r_en.status_code == 200
    r_ja = client.put(
        "/api/v1/journey/goals/ja",
        json={
            "framework": "JLPT",
            "level": "N5",
            "daily_minutes": 15,
            "daily_lessons_target": 1,
            "daily_reviews_target": 5,
            "preferred_activities": ["vocabulary", "review"],
            "goal": "Du lịch Nhật Bản",
            "set_active": True,
        },
    )
    assert r_ja.status_code == 200
    prof = r_ja.json()
    assert prof["active_language"] == "ja"
    by_lang = {e["language"]: e for e in prof["enrolled_languages"]}
    assert by_lang["en"]["level"] == "B1" and by_lang["en"]["daily_minutes"] == 30
    assert by_lang["ja"]["level"] == "N5" and by_lang["ja"]["daily_minutes"] == 15

    # Seed due SRS word ONLY in EN, and mistake ONLY in JA
    with SessionLocal() as db:
        db.add(
            UserVocabularyState(
                user_id=uid,
                vocabulary_id=en_vocab_id,
                learning_status="learning",
                mastery_score=30,
                next_review_at=now() - timedelta(hours=2),
            )
        )
        db.add(
            UserLearningMistake(
                user_id=uid,
                language_code="ja",
                level_code="N5",
                category="grammar",
                source_type="exercise",
                prompt_snippet="は vs が",
                mistake_detail="Nhầm trợ từ",
                expected_answer="は",
            )
        )
        db.commit()

    # Switch back to EN -> JA level/goals untouched, EN sees due vocab & NO JA mistakes
    sw = client.post("/api/v1/journey/active-language", json={"language": "en"})
    assert sw.status_code == 200
    assert sw.json()["level"] == "B1"

    en_rev = client.get("/api/v1/journey/review-center?language=en").json()
    ja_rev = client.get("/api/v1/journey/review-center?language=ja").json()

    assert en_rev["summary"]["due_vocabulary_count"] == 1
    assert en_rev["summary"]["recent_mistakes_count"] == 0
    assert ja_rev["summary"]["due_vocabulary_count"] == 0
    assert ja_rev["summary"]["recent_mistakes_count"] == 1

    # Verify EN overview recommendations never point to JA lessons, and JA never points to EN
    en_ov = client.get("/api/v1/journey/overview?language=en").json()
    ja_ov = client.get("/api/v1/journey/overview?language=ja").json()
    assert all(r["language_code"] == "en" for r in en_ov["recommendations"])
    assert all(r["language_code"] == "ja" for r in ja_ov["recommendations"])
    assert en_ov["active_goal"]["level"] == "B1"
    assert ja_ov["active_goal"]["level"] == "N5"


# ---------------------------------------------------------------------------
# 3. Scenario D: Session Recovery, Optimistic Concurrency & Content Changes
# ---------------------------------------------------------------------------


def test_session_recovery_optimistic_concurrency_and_content_change():
    _reset_fast()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        lesson, exercises = _get_first_published_lesson(db, "en", "A1")
        lesson_id = lesson.id
        first_ex_id = str(exercises[0].id)
        all_correct = _correct_answers_for(exercises)

    uid, client = _create_user_and_client("p31_sess@example.com")
    client.put(
        "/api/v1/journey/goals/en",
        json={"framework": "CEFR", "level": "A1", "daily_minutes": 20, "goal": "Nền tảng"},
    )

    # Save draft answer for exercise 1
    s1 = client.put(
        f"/api/v1/journey/sessions/{lesson_id}",
        json={
            "current_section": "exercises",
            "current_exercise_index": 0,
            "draft_answers": {first_ex_id: "draft_choice", "999999": "invalid_removed_id"},
            "expected_revision": 0,
        },
    )
    assert s1.status_code == 200
    d1 = s1.json()
    assert d1["revision"] == 1
    assert d1["draft_answers"] == {first_ex_id: "draft_choice"}
    assert "999999" not in d1["draft_answers"]

    # Overview Continue Learning immediately points to this exact in-progress session!
    ov = client.get("/api/v1/journey/overview?language=en").json()
    assert ov["continue_learning"]["kind"] == "resume_lesson"
    assert ov["continue_learning"]["lesson_id"] == lesson_id
    assert ov["continue_learning"]["draft_answers_count"] == 1

    # Newer save advances revision to 2
    s2 = client.put(
        f"/api/v1/journey/sessions/{lesson_id}",
        json={
            "current_section": "exercises",
            "current_exercise_index": 1,
            "draft_answers": {first_ex_id: "newer_choice"},
            "expected_revision": 1,
        },
    )
    assert s2.status_code == 200
    assert s2.json()["revision"] == 2

    # Stale tab sending expected_revision=1 MUST receive 409 Conflict and NOT overwrite newer_choice
    stale = client.put(
        f"/api/v1/journey/sessions/{lesson_id}",
        json={
            "current_section": "exercises",
            "current_exercise_index": 0,
            "draft_answers": {first_ex_id: "stale_old_tab_value"},
            "expected_revision": 1,
        },
    )
    assert stale.status_code == 409
    assert stale.json()["detail"]["server_revision"] == 2
    assert stale.json()["detail"]["draft_answers"][first_ex_id] == "newer_choice"

    # Simulate lesson content change mid-session -> GET detects content_changed=True safely
    with SessionLocal() as db:
        ex_row = db.get(CurriculumExercise, int(first_ex_id))
        ex_row.prompt = ex_row.prompt + " (updated)"
        db.commit()

    after_change = client.get(f"/api/v1/journey/sessions/{lesson_id}").json()
    assert after_change["content_changed"] is True

    # Submit full correct exercises -> transitions session to completed & clears drafts
    sub = client.post(
        f"/api/v1/curriculum/lessons/{lesson_id}/submit",
        json={"answers": all_correct, "time_spent_seconds": 60, "idempotency_key": "p31-sess-sub-1"},
    )
    assert sub.status_code == 200
    assert sub.json()["passed"] is True

    sess_done = client.get(f"/api/v1/journey/sessions/{lesson_id}").json()
    assert sess_done["session_status"] == "completed"
    assert sess_done["draft_answers"] == {}
    assert sess_done["server_progress"]["status"] == "completed"

    # Saving another draft later MUST NEVER downgrade server progress from 'completed' back to 'in_progress'
    reopen = client.put(
        f"/api/v1/journey/sessions/{lesson_id}",
        json={"current_section": "grammar", "current_exercise_index": 0, "draft_answers": {}},
    )
    assert reopen.status_code == 200
    assert reopen.json()["server_progress"]["status"] == "completed"


# ---------------------------------------------------------------------------
# 4. Explainable Recommendations, Unified Path & Scenario F (Empty Content)
# ---------------------------------------------------------------------------


def test_recommendations_determinism_path_statuses_and_empty_fallback():
    _reset_fast()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)

    uid, client = _create_user_and_client("p31_rec@example.com")
    client.put(
        "/api/v1/journey/goals/en",
        json={"framework": "CEFR", "level": "A1", "daily_minutes": 20, "goal": "Nền tảng"},
    )

    # Determinism: two identical calls produce identical ordered IDs and scores
    ov1 = client.get("/api/v1/journey/overview?language=en").json()
    ov2 = client.get("/api/v1/journey/overview?language=en").json()
    assert [(r["id"], r["score"]) for r in ov1["recommendations"]] == [
        (r["id"], r["score"]) for r in ov2["recommendations"]
    ]
    for r in ov1["recommendations"]:
        assert r["reason"]
        assert abs(sum(f["points"] for f in r["factors"]) - r["score"]) <= 0.3

    # Unified Learning Path includes real modules/units/lessons and explicit proficiency disclaimer
    path_res = client.get("/api/v1/journey/path?language=en&level_code=A1").json()
    assert path_res["has_content"] is True
    assert path_res["total_lessons"] >= 10
    assert "chứng chỉ" in path_res["proficiency_disclaimer"].lower()

    # Scenario F: unpublish all curricula for Spanish C2 -> graceful empty fallback, zero crash, no unpublished leak
    with SessionLocal() as db:
        es_c2 = db.scalars(
            select(Curriculum)
            .join(ProficiencyLevel, ProficiencyLevel.id == Curriculum.level_id)
            .where(Curriculum.language_code == "es", ProficiencyLevel.code == "C2")
        ).all()
        for c in es_c2:
            c.status = "draft"
        db.commit()

    client.put(
        "/api/v1/journey/goals/es",
        json={"framework": "CEFR", "level": "C2", "daily_minutes": 15, "goal": "Thử nghiệm"},
    )
    es_path = client.get("/api/v1/journey/path?language=es&level_code=C2").json()
    assert es_path["has_content"] is False
    assert es_path["total_lessons"] == 0
    assert es_path["empty_reason"]

    es_ov = client.get("/api/v1/journey/overview?language=es").json()
    assert es_ov["continue_learning"] is None
    assert len(es_ov["recommendations"]) >= 1
    assert all("/curricula/lesson/" not in r["link"] for r in es_ov["recommendations"])


# ---------------------------------------------------------------------------
# 5. Review Center SRS Integration & Honest Mastery Analytics
# ---------------------------------------------------------------------------


def test_review_center_optional_practice_and_honest_mastery_analytics():
    _reset_fast()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)

    # Boundary tests for documented mastery formula
    m0 = compute_honest_mastery(
        graded_questions=0, correct_questions=0, completed_lessons=0,
        total_level_lessons=50, tracked_vocab=0, avg_vocab_mastery=None,
    )
    assert m0["insufficient_data"] is True
    assert m0["estimated_mastery_percent"] is None

    m9 = compute_honest_mastery(
        graded_questions=9, correct_questions=9, completed_lessons=2,
        total_level_lessons=50, tracked_vocab=4, avg_vocab_mastery=90.0,
    )
    assert m9["insufficient_data"] is True

    m10 = compute_honest_mastery(
        graded_questions=10, correct_questions=8, completed_lessons=5,
        total_level_lessons=10, tracked_vocab=6, avg_vocab_mastery=60.0,
    )
    # 0.50*80 + 0.30*50 + 0.20*60 = 40 + 15 + 12 = 67
    assert m10["insufficient_data"] is False
    assert m10["estimated_mastery_percent"] == 67

    uid, client = _create_user_and_client("p31_analytics@example.com")
    client.put(
        "/api/v1/journey/goals/en",
        json={"framework": "CEFR", "level": "A1", "daily_minutes": 20, "goal": "Học đều"},
    )

    # Analytics on brand-new user MUST report insufficient_data & never show fake Speaking Mastery
    an = client.get("/api/v1/journey/analytics?language=en").json()
    assert an["estimated_mastery"]["insufficient_data"] is True
    assert an["estimated_mastery"]["estimated_mastery_percent"] is None
    assert an["assessed_proficiency"] is None
    speaking_sk = next(s for s in an["skills"] if s["skill"] == "speaking")
    assert speaking_sk["accuracy_percent"] is None
    assert speaking_sk["status"] == "not_assessed"

    # Fetching Review Center optional practice MUST NOT create or mutate any UserVocabularyState!
    rev = client.get("/api/v1/journey/review-center?language=en").json()
    assert len(rev["optional_practice_vocab"]) > 0
    with SessionLocal() as db:
        cnt = db.scalar(select(func.count(UserVocabularyState.vocabulary_id)).where(UserVocabularyState.user_id == uid))
        assert cnt == 0


# ---------------------------------------------------------------------------
# 6. Scenario E: Security, Cross-User Isolation, Validation & Performance
# ---------------------------------------------------------------------------


def test_part31_security_isolation_validation_and_query_budget():
    _reset_fast()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        lesson, _ = _get_first_published_lesson(db, "en", "A1")
        lesson_id = lesson.id

    unauth = TestClient(app)
    for ep in (
        "/api/v1/journey/profile",
        "/api/v1/journey/overview",
        "/api/v1/journey/path",
        "/api/v1/journey/review-center",
        "/api/v1/journey/analytics",
        f"/api/v1/journey/sessions/{lesson_id}",
    ):
        assert unauth.get(ep).status_code == 401

    _uid_a, client_a = _create_user_and_client("p31_sec_a@example.com")
    _uid_b, client_b = _create_user_and_client("p31_sec_b@example.com")

    # Strict validation rejects invalid preferred_activities, invalid section, and extra client fields
    assert (
        client_a.put(
            "/api/v1/journey/goals/en",
            json={"level": "A1", "preferred_activities": ["hacked_activity"]},
        ).status_code
        == 422
    )
    assert (
        client_a.put(
            f"/api/v1/journey/sessions/{lesson_id}",
            json={"current_section": "not_a_section", "draft_answers": {}},
        ).status_code
        == 422
    )
    assert (
        client_a.put(
            "/api/v1/journey/goals/en",
            json={"level": "A1", "mastery_score": 100},
        ).status_code
        == 422
    )

    # User A sets goals & saves draft session
    client_a.put(
        "/api/v1/journey/goals/en",
        json={"framework": "CEFR", "level": "A1", "daily_minutes": 25, "goal": "User A secret goal"},
    )
    client_a.put(
        f"/api/v1/journey/sessions/{lesson_id}",
        json={"current_section": "exercises", "draft_answers": {"1": "user_a_only"}},
    )

    # User B MUST see zero trace of User A's goals, session, or history
    prof_b = client_b.get("/api/v1/journey/profile").json()
    assert prof_b["enrolled_languages"] == []
    sess_b = client_b.get(f"/api/v1/journey/sessions/{lesson_id}").json()
    assert sess_b["exists"] is False
    assert sess_b["draft_answers"] == {}

    # Measure overview query count & latency on User A (verify no N+1 explosion)
    query_count = 0

    def _count_queries(_conn, _cursor, _statement, _parameters, _context, _executemany):
        nonlocal query_count
        query_count += 1

    event.listen(engine, "before_cursor_execute", _count_queries)
    try:
        t0 = time.perf_counter()
        ov_r = client_a.get("/api/v1/journey/overview?language=en")
        elapsed_ms = (time.perf_counter() - t0) * 1000
    finally:
        event.remove(engine, "before_cursor_execute", _count_queries)

    assert ov_r.status_code == 200
    assert query_count < 60, f"Too many SQL queries ({query_count}) for /journey/overview"
    assert elapsed_ms < 2500, f"/journey/overview too slow ({elapsed_ms:.1f}ms)"
