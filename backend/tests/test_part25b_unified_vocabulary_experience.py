"""Part 25B – End-to-end integration tests for Unified Vocabulary Experience, Consumer Migrations, Idempotency & Admin CMS."""

from __future__ import annotations

from datetime import timedelta

from fastapi.testclient import TestClient
from sqlalchemy import func, select

from app.core import ratelimit
from app.core.security import hasher
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.main import app
from app.models.curriculum import CurriculumLesson
from app.models.gamification import XPTransaction
from app.models.learning import UserLanguage
from app.models.notifications import LearningReminder, Notification
from app.models.study import WordState
from app.models.user import User, now
from app.models.vocabulary import UserVocabularyState, VocabularyEntry
from app.services.curriculum_seed import ensure_curriculum_seeded
from app.services.gamification import _compute_achievement_metrics
from app.services.notifications import compute_weekly_summary, process_due_reminders
from app.services.vocabulary import get_unified_vocab_metrics_for_user


def _reset_db() -> None:
    assert engine.url.database.endswith("_test")
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    ratelimit.hits.clear()


def _create_user_client(email: str, role: str = "user") -> tuple[int, TestClient]:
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


def test_review_idempotency_prevents_double_srs_advance_and_double_xp():
    _reset_db()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        vid = db.scalar(select(VocabularyEntry.id).where(VocabularyEntry.language_code == "en").limit(1))

    uid, client = _create_user_client("idem_rev@example.com")
    r1 = client.post(
        f"/api/v1/vocabulary/{vid}/review",
        json={"rating": "good", "idempotency_key": "rev-card-1-round-1"},
    )
    assert r1.status_code == 200
    j1 = r1.json()
    assert j1["idempotent_replay"] is False
    assert j1["user_state"]["correct_count"] == 1
    assert j1["user_state"]["review_interval_days"] == 1

    # Submitting the exact same idempotency_key again MUST NOT advance SRS or add XP twice
    r2 = client.post(
        f"/api/v1/vocabulary/{vid}/review",
        json={"rating": "good", "idempotency_key": "rev-card-1-round-1"},
    )
    assert r2.status_code == 200
    j2 = r2.json()
    assert j2["idempotent_replay"] is True
    assert j2["user_state"]["correct_count"] == 1
    assert j2["user_state"]["review_interval_days"] == 1

    with SessionLocal() as db:
        xp_rows = db.scalar(
            select(func.count(XPTransaction.id)).where(
                XPTransaction.user_id == uid, XPTransaction.source == "vocabulary"
            )
        )
        assert xp_rows == 1


def test_unified_metrics_and_backend_consumers_analytics_gamification_notifications_recommendations():
    _reset_db()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        ko_vocab = db.scalar(
            select(VocabularyEntry).where(
                VocabularyEntry.language_code == "ko", VocabularyEntry.status == "published"
            ).limit(1)
        )
        en_mother = db.scalar(
            select(VocabularyEntry).where(VocabularyEntry.legacy_word_id == "en:mother")
        )
        assert ko_vocab is not None and en_mother is not None
        ko_vid, en_vid = ko_vocab.id, en_mother.id

    uid, client = _create_user_client("consumers@example.com")

    # Enroll user in Korean TOPIK 1 (a language/level NOT in legacy content.COURSES!)
    with SessionLocal() as db:
        db.add(UserLanguage(user_id=uid, language="ko", framework="TOPIK", level="TOPIK 1", daily_minutes=15, goal="Du lịch"))
        # Add both a migrated WordState (en:mother) and its unified state so we verify ZERO double-counting
        past = now() - timedelta(hours=3)
        db.add(WordState(user_id=uid, word_id="en:mother", box=2, due_at=past, favorite=True))
        db.add(
            UserVocabularyState(
                user_id=uid,
                vocabulary_id=en_vid,
                is_favorite=True,
                learning_status="reviewing",
                mastery_score=40,
                review_interval_days=3,
                next_review_at=past,
                last_reviewed_at=past,
                correct_count=2,
                consecutive_correct=2,
            )
        )
        db.commit()

    # Review Korean word via unified API and mark it due in the past
    r_rev = client.post(f"/api/v1/vocabulary/{ko_vid}/review", json={"rating": "good", "idempotency_key": "ko-1"})
    assert r_rev.status_code == 200
    with SessionLocal() as db:
        ko_st = db.get(UserVocabularyState, (uid, ko_vid))
        ko_st.next_review_at = now() - timedelta(minutes=30)
        db.commit()

        # 1. Deduplicated metrics: en:mother (in both tables) + ko_vocab = 2 tracked, 2 due (NOT 3!)
        metrics = get_unified_vocab_metrics_for_user(db, uid)
        assert metrics["tracked_words"] == 2
        assert metrics["due_words"] == 2

        # 2. Gamification achievement counter uses deduplicated unified count (2, not 3)
        ach = _compute_achievement_metrics(db, uid)
        assert ach["vocabulary_starter"] == 2

        # 3. Notifications weekly summary & due reminders read unified due_words and dedupe reminders
        ws = compute_weekly_summary(db, user_id=uid)
        assert ws["due_words"] == 2

        ref_utc = now()
        db.add(
            LearningReminder(
                user_id=uid,
                enabled=True,
                timezone="UTC",
                reminder_time="00:00",
                reminder_days=[0, 1, 2, 3, 4, 5, 6],
            )
        )
        db.commit()
        sent1 = process_due_reminders(db, now_utc=ref_utc)
        sent2 = process_due_reminders(db, now_utc=ref_utc)
        assert sent1 == 1
        assert sent2 == 0  # No duplicate reminder on same local day
        notif = db.scalar(select(Notification).where(Notification.user_id == uid, Notification.type == "learning_reminder"))
        assert notif is not None and "2 từ" in notif.title

    # 4. Analytics API reflects deduplicated unified vocabulary count
    r_an = client.get("/api/v1/analytics")
    assert r_an.status_code == 200
    assert r_an.json()["words"] == 2

    # 5. Recommendations API generates real unified SRS due recommendation for Korean TOPIK 1
    r_rec = client.get("/api/v1/recommendations", params={"language": "ko"})
    assert r_rec.status_code == 200
    rec_json = r_rec.json()
    rec_items = rec_json.get("recommended_for_you", []) + rec_json.get("review_suggestions", [])
    assert any("từ vựng" in (it.get("title") or "").lower() for it in rec_items)

    # 6. Legacy /study/progress reports unified Korean + English counts cleanly
    r_sp = client.get("/api/v1/study/progress")
    assert r_sp.status_code == 200
    lang_map = {x["language"]: x["words"] for x in r_sp.json()["languages"]}
    assert lang_map.get("ko") == 1
    assert lang_map.get("en") == 1


def test_legacy_study_endpoints_mirror_into_unified_vocabulary_state():
    _reset_db()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        en_mother = db.scalar(select(VocabularyEntry).where(VocabularyEntry.legacy_word_id == "en:mother"))
        assert en_mother is not None
        en_vid = en_mother.id

    uid, client = _create_user_client("legacy_mirror@example.com")
    with SessionLocal() as db:
        db.add(UserLanguage(user_id=uid, language="en", framework="CEFR", level="A1", daily_minutes=15, goal="Giao tiếp"))
        db.commit()

    assert client.put("/api/v1/study/words/en:mother/favorite", json={"favorite": True}).status_code == 200
    assert client.post("/api/v1/study/words/en:mother/review", json={"rating": "good"}).status_code == 200

    # Unified /api/v1/vocabulary/{id} immediately reflects mirrored favorite + review!
    r_det = client.get(f"/api/v1/vocabulary/{en_vid}")
    assert r_det.status_code == 200
    ust = r_det.json()["user_state"]
    assert ust["is_favorite"] is True
    assert ust["correct_count"] == 1
    assert ust["review_interval_days"] == 1


def test_admin_unified_cms_permissions_unpublished_filtering_and_lesson_linking():
    _reset_db()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        ko_lesson_id = db.scalar(
            select(CurriculumLesson.id)
            .where(CurriculumLesson.slug.like("ko-%"))
            .order_by(CurriculumLesson.id)
            .limit(1)
        )
        assert ko_lesson_id is not None

    _u_id, user_client = _create_user_client("normal_u@example.com", role="user")
    _a_id, admin_client = _create_user_client("staff_a@example.com", role="content_manager")

    # Normal user blocked from unpublished list & staff lesson search
    assert user_client.get("/api/v1/vocabulary", params={"include_unpublished": "true"}).status_code == 403
    assert user_client.get("/api/v1/vocabulary", params={"status": "draft"}).status_code == 403
    assert user_client.get("/api/v1/vocabulary/lessons/search", params={"language": "ko"}).status_code == 403

    # Staff searches Korean lessons, creates a draft entry, sees it with include_unpublished=true, publishes & links it
    r_ls = admin_client.get("/api/v1/vocabulary/lessons/search", params={"language": "ko"})
    assert r_ls.status_code == 200 and len(r_ls.json()["items"]) >= 1

    r_create = admin_client.post(
        "/api/v1/vocabulary",
        json={
            "language_code": "ko",
            "difficulty_level": "TOPIK 1",
            "word": "감사합니다",
            "meaning": "cảm ơn (trang trọng)",
            "pos": "expression",
            "pronunciation": "gamsahamnida",
            "phonetic": "gamsahamnida",
            "status": "draft",
        },
    )
    assert r_create.status_code == 201
    vid = r_create.json()["id"]

    # Draft entry hidden from normal learners, visible to staff with include_unpublished=true
    assert user_client.get(f"/api/v1/vocabulary/{vid}").status_code == 404
    r_drafts = admin_client.get("/api/v1/vocabulary", params={"language": "ko", "status": "draft", "include_unpublished": "true"})
    assert r_drafts.status_code == 200 and any(it["id"] == vid for it in r_drafts.json()["items"])

    # Publish & link to Korean lesson with teaching_order & role
    assert admin_client.put(f"/api/v1/vocabulary/{vid}", json={"status": "published"}).status_code == 200
    r_link = admin_client.post(
        f"/api/v1/vocabulary/lessons/{ko_lesson_id}/link",
        json={"vocabulary_id": vid, "teaching_order": 50, "role": "extension", "context_note": "Giao tiếp lịch sự"},
    )
    assert r_link.status_code == 201

    # Learner now sees the linked entry inside GET /api/v1/vocabulary/lessons/{ko_lesson_id}
    r_lv = user_client.get(f"/api/v1/vocabulary/lessons/{ko_lesson_id}")
    assert r_lv.status_code == 200
    found = next((x for x in r_lv.json()["items"] if x["id"] == vid), None)
    assert found is not None
    assert found["lesson_context"]["role"] == "extension"
    assert found["lesson_context"]["teaching_order"] == 50

    # Unlink removes lesson link without deleting canonical entry
    assert admin_client.delete(f"/api/v1/vocabulary/lessons/{ko_lesson_id}/link/{vid}").status_code == 200
    assert user_client.get(f"/api/v1/vocabulary/{vid}").status_code == 200
