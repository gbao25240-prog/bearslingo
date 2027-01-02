"""Part 18.2 – Production Release Hardening regression & reliability tests.

Covers:
1. Serverless AUTO_MIGRATE & pooled URL safety guards.
2. Multi-threaded PostgreSQL seed concurrency with pg_advisory_xact_lock.
3. Migration i7d1a53b0f64 upgrade/downgrade safety with representative Part 18 data.
4. Backup verification script coverage (35 tables, head i7d1a53b0f64, zero secrets).
5. Honest SMTP production behavior for forgot-password and resend-verification.
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
import pytest
from sqlalchemy import func, select, text

from app.core import ratelimit
from app.core.config import Settings, settings
from app.core.security import hasher
from app.db.base import Base
from app.db.migrate import run_auto_migrations
from app.db.session import SessionLocal, engine
from app.main import app
from app.models.curriculum import (
    Curriculum,
    CurriculumExercise,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
    Language,
    ProficiencyLevel,
    UserCurriculumEnrollment,
    UserCurriculumLessonProgress,
)
from app.models.user import User, now
from app.services.curriculum_seed import ensure_curriculum_seeded
from scripts.backup_verify import EXPECTED_HEAD_REVISION, VERIFIED_TABLES, main as backup_verify_main, verify_database


def _alembic_cfg() -> Config:
    backend_root = Path(__file__).resolve().parents[1]
    cfg = Config(str(backend_root / "alembic.ini"))
    cfg.set_main_option("script_location", str(backend_root / "alembic"))
    return cfg


def _reset_test_db_with_alembic() -> None:
    assert engine.url.database.endswith("_test")
    with engine.begin() as conn:
        conn.execute(text("DROP SCHEMA public CASCADE; CREATE SCHEMA public;"))
    command.upgrade(_alembic_cfg(), "head")


# ---------------------------------------------------------------------------
# Phase 1: AUTO_MIGRATE & URL normalization guards
# ---------------------------------------------------------------------------

def test_auto_migrate_blocked_on_serverless_production(monkeypatch):
    monkeypatch.setenv("VERCEL", "1")
    monkeypatch.setattr(settings, "environment", "production")
    assert run_auto_migrations() is False


def test_auto_migrate_blocked_on_pooled_database_url(monkeypatch):
    monkeypatch.delenv("VERCEL", raising=False)
    monkeypatch.setattr(settings, "environment", "development")
    monkeypatch.setattr(
        settings,
        "database_url",
        "postgresql+psycopg://u:p@ep-demo-pooler.us-east-1.aws.neon.tech/neondb?sslmode=require",
    )
    monkeypatch.setattr(settings, "database_url_unpooled", "")
    assert run_auto_migrations() is False


def test_unpooled_url_normalization():
    s = Settings(
        database_url="postgres://u:p@ep-demo-pooler.us-east-1.aws.neon.tech/neondb",
        database_url_unpooled="postgresql://u:p@ep-demo.us-east-1.aws.neon.tech/neondb",
    )
    assert s.database_url.startswith("postgresql+psycopg://")
    assert "sslmode=require" in s.database_url
    assert s.database_url_unpooled.startswith("postgresql+psycopg://")
    assert "sslmode=require" in s.database_url_unpooled


# ---------------------------------------------------------------------------
# Phase 2: Seed concurrency with pg_advisory_xact_lock
# ---------------------------------------------------------------------------

def test_concurrent_seed_is_race_free_and_preserves_user_progress():
    assert engine.url.database.endswith("_test")
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    def _seed_worker(_idx: int) -> dict[str, int]:
        with SessionLocal() as db:
            return ensure_curriculum_seeded(db)

    with ThreadPoolExecutor(max_workers=6) as pool:
        worker_results = list(pool.map(_seed_worker, range(6)))

    # Exactly one worker performs the initial insert; all others see committed rows and insert 0
    total_curricula_created = sum(r["curricula"] for r in worker_results)
    assert total_curricula_created == 41

    with SessionLocal() as db:
        counts = (
            db.scalar(select(func.count(Language.code))),
            db.scalar(select(func.count(ProficiencyLevel.id))),
            db.scalar(select(func.count(Curriculum.id))),
            db.scalar(select(func.count(CurriculumModule.id))),
            db.scalar(select(func.count(CurriculumUnit.id))),
            db.scalar(select(func.count(CurriculumLesson.id))),
            db.scalar(select(func.count(CurriculumExercise.id))),
        )
        assert counts == (7, 41, 41, 111, 147, 453, 2066)

        # Create a learner with enrollment + completed lesson progress
        ts = now()
        user = User(
            email="seed_conc@example.com",
            password_hash=hasher.hash("StrongPass123!"),
            display_name="Seed QA",
            email_verified=True,
            is_active=True,
        )
        db.add(user)
        db.flush()
        curr = db.scalar(select(Curriculum).order_by(Curriculum.id))
        lesson = db.scalar(select(CurriculumLesson).order_by(CurriculumLesson.id))
        db.add(UserCurriculumEnrollment(user_id=user.id, curriculum_id=curr.id))
        db.add(
            UserCurriculumLessonProgress(
                user_id=user.id,
                lesson_id=lesson.id,
                status="completed",
                best_score=95,
                attempts_count=1,
                completed_at=ts,
                updated_at=ts,
            )
        )
        db.commit()
        uid, lid = user.id, lesson.id

    # Run 4 concurrent re-seeds: zero duplicates and user progress intact
    with ThreadPoolExecutor(max_workers=4) as pool:
        reseed_results = list(pool.map(_seed_worker, range(4)))
    for r in reseed_results:
        assert r == {"languages": 0, "levels": 0, "curricula": 0, "lessons": 0, "exercises": 0}

    with SessionLocal() as db:
        prog = db.scalar(
            select(UserCurriculumLessonProgress).where(
                UserCurriculumLessonProgress.user_id == uid,
                UserCurriculumLessonProgress.lesson_id == lid,
            )
        )
        assert prog is not None and prog.status == "completed" and prog.best_score == 95


# ---------------------------------------------------------------------------
# Phase 3: Migration i7d1a53b0f64 downgrade safety + Phase 4: Backup verify
# ---------------------------------------------------------------------------

def test_part18_migration_downgrade_guard_and_backup_verify(monkeypatch, capsys):
    _reset_test_db_with_alembic()
    monkeypatch.delenv("ALLOW_DESTRUCTIVE_DOWNGRADE", raising=False)

    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        # Verify Phase 4 backup_verify covers all 44 tables & matches current head l0a4d86e3c97
        report = verify_database(db)
        assert report["revision"] == EXPECTED_HEAD_REVISION == "l0a4d86e3c97"
        assert report["is_head"] is True
        assert report["table_count"] == len(VERIFIED_TABLES) == 44
        assert "user_learning_mistakes" in report["tables"]
        assert "curriculum_lessons" in report["tables"]
        assert "vocabulary_entries" in report["tables"]
        assert "listening_activities" in report["tables"]
        assert "pronunciation_items" in report["tables"]
        assert "user_lesson_sessions" in report["tables"]
        assert report["tables"]["curricula"] == 41
        assert report["tables"]["curriculum_lessons"] == 453

    backup_verify_main()
    captured = capsys.readouterr().out
    assert "l0a4d86e3c97" in captured
    assert "localtest" not in captured
    assert "postgresql" not in captured

    # Step down to i7d1a53b0f64 first (no user_vocabulary_states exist), then verify Part 18 downgrade guard
    command.downgrade(_alembic_cfg(), "i7d1a53b0f64")

    # Insert representative Part 18 data (Part 18 mode conversation + user_learning_mistakes row)
    with engine.begin() as conn:
        uid = conn.execute(
            text(
                "INSERT INTO users (email, password_hash, display_name, email_verified, is_active, role, created_at) "
                "VALUES ('mig_qa@example.com', 'hash', 'Mig QA', true, true, 'user', NOW()) RETURNING id"
            )
        ).scalar_one()
        cid = conn.execute(
            text(
                "INSERT INTO ai_conversations (user_id, mode, cefr_level, topic, title, language_code, level_code, created_at, updated_at) "
                "VALUES (:uid, 'explain', 'A1', 'Particles', 'JLPT N5', 'ja', 'N5', NOW(), NOW()) RETURNING id"
            ),
            {"uid": uid},
        ).scalar_one()
        conn.execute(
            text(
                "INSERT INTO user_learning_mistakes (user_id, language_code, level_code, category, source_type, prompt_snippet, mistake_detail, expected_answer) "
                "VALUES (:uid, 'ja', 'N5', 'grammar', 'ai_tutor', 'wa vs ga', 'particle mixup', 'は')"
            ),
            {"uid": uid},
        )

    # 1. Default downgrade MUST be blocked and preserve user_learning_mistakes + conversation
    with pytest.raises(RuntimeError, match="DESTRUCTIVE DOWNGRADE BLOCKED"):
        command.downgrade(_alembic_cfg(), "-1")

    with engine.connect() as conn:
        assert conn.execute(text("SELECT COUNT(*) FROM user_learning_mistakes")).scalar_one() == 1
        assert conn.execute(text("SELECT mode FROM ai_conversations WHERE id = :cid"), {"cid": cid}).scalar_one() == "explain"

    # 2. Explicit opt-in on test DB safely remaps Part 18 mode -> 'chat' and completes downgrade + re-upgrade
    monkeypatch.setenv("ALLOW_DESTRUCTIVE_DOWNGRADE", "true")
    command.downgrade(_alembic_cfg(), "-1")
    with engine.connect() as conn:
        assert conn.execute(text("SELECT version_num FROM alembic_version")).scalar_one() == "h6c0f42a9e53"
        assert conn.execute(text("SELECT mode FROM ai_conversations WHERE id = :cid"), {"cid": cid}).scalar_one() == "chat"

    command.upgrade(_alembic_cfg(), "head")
    with engine.connect() as conn:
        assert conn.execute(text("SELECT version_num FROM alembic_version")).scalar_one() == EXPECTED_HEAD_REVISION


# ---------------------------------------------------------------------------
# Phase 5: Honest SMTP behavior in production
# ---------------------------------------------------------------------------

def test_production_without_smtp_does_not_pretend_email_sent(monkeypatch):
    assert engine.url.database.endswith("_test")
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    ratelimit.hits.clear()

    monkeypatch.setattr(settings, "environment", "production")
    monkeypatch.setattr(settings, "smtp_host", "")
    monkeypatch.setattr(settings, "auto_verify_when_no_smtp", True)

    client = TestClient(app)
    # Register works honestly via opt-in auto-verify (does not claim email was sent)
    r_reg = client.post(
        "/api/v1/auth/register",
        json={"email": "nosmtp@example.com", "password": "StrongPassword123!", "display_name": "NoSMTP"},
    )
    assert r_reg.status_code == 201
    assert "đăng nhập ngay" in r_reg.json()["message"].lower()

    # Forgot-password and resend-verification MUST return 503 instead of pretending email succeeded
    r_forgot = client.post("/api/v1/auth/forgot-password", json={"email": "nosmtp@example.com"})
    assert r_forgot.status_code == 503
    assert "SMTP" in r_forgot.json()["detail"]

    r_resend = client.post("/api/v1/auth/resend-verification", json={"email": "nosmtp@example.com"})
    assert r_resend.status_code == 503
    assert "SMTP" in r_resend.json()["detail"]
