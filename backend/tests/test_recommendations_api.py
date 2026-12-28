"""API, authentication, user-isolation, and multi-language tests for /api/v1/recommendations.

Uses an isolated in-memory SQLite database via FastAPI dependency override so
these API contract and security tests execute reliably even without a local
PostgreSQL test server.
"""

from datetime import timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.ext.compiler import compiles
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.security import digest, hasher
from app.db.base import Base
from app.db.session import get_db
from app.main import app
from app.models.analytics import StudyDay
from app.models.learning import LessonProgress, UserLanguage
from app.models.placement import PlacementAttempt
from app.models.skill import Draft, SkillAttempt
from app.models.study import Activity, WordState
from app.models.user import LoginSession, User, now

API = "/api/v1/recommendations"


@compiles(JSONB, "sqlite")
def _compile_jsonb_sqlite(_type, _compiler, **_kw):
    return "JSON"


@pytest.fixture()
def db_session():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    TestingSession = sessionmaker(engine, expire_on_commit=False)

    def _override_db():
        with TestingSession() as session:
            yield session

    app.dependency_overrides[get_db] = _override_db
    try:
        with TestingSession() as session:
            yield session
    finally:
        app.dependency_overrides.clear()
        Base.metadata.drop_all(engine)
        engine.dispose()


def _create_authenticated_client(db, email: str, token: str) -> tuple[User, TestClient]:
    user = User(
        email=email,
        password_hash=hasher.hash("mat-khau-an-toan-123"),
        display_name=email.split("@")[0],
        email_verified=True,
    )
    db.add(user)
    db.flush()
    db.add(
        LoginSession(
            token_hash=digest(token),
            user_id=user.id,
            expires_at=now() + timedelta(days=1),
        )
    )
    db.commit()
    client = TestClient(app)
    client.cookies.set("session", token)
    return user, client


def test_recommendations_requires_authentication(db_session):
    anon = TestClient(app)
    assert anon.get(API).status_code == 401

    # Expired session cookie must also be rejected
    user = User(
        email="expired@example.com",
        password_hash=hasher.hash("mat-khau-an-toan-123"),
        display_name="Expired",
        email_verified=True,
    )
    db_session.add(user)
    db_session.flush()
    db_session.add(
        LoginSession(
            token_hash=digest("expired-token"),
            user_id=user.id,
            expires_at=now() - timedelta(seconds=10),
        )
    )
    db_session.commit()
    client = TestClient(app)
    client.cookies.set("session", "expired-token")
    assert client.get(API).status_code == 401


def test_query_validation_and_cold_start(db_session):
    _, client = _create_authenticated_client(db_session, "new@example.com", "tok-new")

    # Cold-start user with no enrolled language
    res = client.get(API)
    assert res.status_code == 200
    body = res.json()
    assert body["language"] is None
    assert body["engine_meta"]["data_sufficiency"] == "none"
    assert len(body["recommended_for_you"]) >= 1

    # Requesting an unenrolled language returns 404
    assert client.get(f"{API}?language=en").status_code == 404
    # Out-of-range tz and limit return 422
    assert client.get(f"{API}?tz=9999").status_code == 422
    assert client.get(f"{API}?limit=0").status_code == 422
    assert client.get(f"{API}?limit=50").status_code == 422


def test_strict_user_data_isolation_and_real_signals(db_session):
    user_a, client_a = _create_authenticated_client(db_session, "a@example.com", "tok-a")
    user_b, client_b = _create_authenticated_client(db_session, "b@example.com", "tok-b")

    # Both enroll in English A1
    for u in (user_a, user_b):
        db_session.add(
            UserLanguage(
                user_id=u.id,
                language="en",
                framework="CEFR",
                level="A1",
                daily_minutes=20,
                goal="Luyện nghe nói",
            )
        )
    # Only User A has due word, failed listening, writing draft, and study time
    db_session.add(
        WordState(
            user_id=user_a.id,
            word_id="en:mother",
            box=0,
            due_at=now() - timedelta(hours=1),
            favorite=True,
        )
    )
    db_session.add(
        SkillAttempt(
            user_id=user_a.id,
            language="en",
            level="A1",
            skill="listening",
            item="lunch",
            score=1,
            total=6,
            text="",
        )
    )
    db_session.add(Draft(user_id=user_a.id, item="en:sentence", text="My mother"))
    db_session.add(StudyDay(user_id=user_a.id, day=now().date(), seconds=600, last_ping=now()))
    db_session.commit()

    data_a = client_a.get(f"{API}?language=en&tz=0").json()
    data_b = client_b.get(f"{API}?language=en&tz=0").json()

    # User A sees their real signals
    assert data_a["daily_context"]["minutes_today"] == 10
    assert any(r["id"] == "en:review:vocab_due" for r in data_a["review_recommendations"])
    assert any(r["id"] == "en:writing:draft:sentence" for r in data_a["continue_learning"])
    assert data_a["skill_overview"]["listening"]["status"] == "weak"

    # User B must NEVER see User A's due words, drafts, study minutes, or weak listening
    assert data_b["daily_context"]["minutes_today"] == 0
    assert data_b["review_recommendations"] == []
    assert all(r["id"] != "en:writing:draft:sentence" for r in data_b["continue_learning"])
    assert data_b["skill_overview"]["listening"]["status"] == "insufficient"


def test_multilanguage_switching_and_dynamic_refresh(db_session):
    user, client = _create_authenticated_client(db_session, "poly@example.com", "tok-poly")
    db_session.add_all([
        UserLanguage(
            user_id=user.id,
            language="en",
            framework="CEFR",
            level="A1",
            daily_minutes=20,
            goal="English",
            updated_at=now() - timedelta(minutes=5),
        ),
        UserLanguage(
            user_id=user.id,
            language="ja",
            framework="JLPT",
            level="N5",
            daily_minutes=15,
            goal="Japanese",
            updated_at=now(),
        ),
        PlacementAttempt(
            user_id=user.id,
            language="en",
            current="en0",
            answers=[{"q": "en0", "ok": True}],
            finished_at=None,
        ),
        Activity(
            user_id=user.id,
            language="ja",
            kind="quiz",
            ref="Câu khẳng định A は B です",
            score=1,
            total=5,
        ),
    ])
    db_session.commit()

    # Default language is most recently updated (ja)
    ja_data = client.get(API).json()
    assert ja_data["language"] == "ja"
    assert len(ja_data["enrolled_languages"]) == 2
    assert any(r["id"] == "ja:review:grammar:N5" for r in ja_data["review_recommendations"])
    assert all(r["language"] == "ja" for r in ja_data["recommended_for_you"])

    # Switching to en returns en-only recommendations including open placement
    en_data = client.get(f"{API}?language=en").json()
    assert en_data["language"] == "en"
    assert any(r["id"] == "en:placement:resume" for r in en_data["continue_learning"])
    assert all(r["language"] == "en" for r in en_data["recommended_for_you"])

    # Completing first English lesson dynamically advances next lesson recommendation
    first_key = "en|CEFR|A1|daily|1|vocab"
    db_session.add(LessonProgress(user_id=user.id, lesson_key=first_key))
    db_session.commit()

    en_after = client.get(f"{API}?language=en").json()
    assert all(r["id"] != f"en:lesson:{first_key}" for r in en_after["continue_learning"])
    assert any(r["id"] == "en:lesson:en|CEFR|A1|daily|1|grammar" for r in en_after["continue_learning"])
