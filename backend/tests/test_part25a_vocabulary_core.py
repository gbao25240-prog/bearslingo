"""Part 25A – Comprehensive tests for Unified Multilingual Vocabulary Core, Migration, SRS, APIs & AI Tutor Foundation."""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from pathlib import Path

from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
import pytest
from sqlalchemy import func, select, text
from sqlalchemy.exc import IntegrityError

from app.core import ratelimit
from app.core.security import hasher
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.main import app
from app.models.admin_cms import CMSVocabulary
from app.models.curriculum import (
    Curriculum,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
    Language,
    ProficiencyLevel,
)
from app.models.study import WordState
from app.models.user import User, now
from app.models.vocabulary import (
    CurriculumLessonVocabulary,
    UserVocabularyState,
    VocabularyEntry,
)
from app.services.ai_tutor import build_learner_context
from app.services.curriculum_seed import ensure_curriculum_seeded
from app.services.vocabulary import apply_srs_review, get_ai_tutor_vocabulary_context
from app.services.vocabulary_migration import (
    migrate_existing_vocabulary,
    verify_vocabulary_migration,
)


def _alembic_cfg() -> Config:
    backend_root = Path(__file__).resolve().parents[1]
    cfg = Config(str(backend_root / "alembic.ini"))
    cfg.set_main_option("script_location", str(backend_root / "alembic"))
    return cfg


def _reset_schema_with_alembic() -> None:
    assert engine.url.database.endswith("_test")
    with engine.begin() as conn:
        conn.execute(text("DROP SCHEMA public CASCADE; CREATE SCHEMA public;"))
    command.upgrade(_alembic_cfg(), "head")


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


# ---------------------------------------------------------------------------
# 1. Database Schema, Constraints, Homographs & Migration Rollback
# ---------------------------------------------------------------------------


def test_alembic_upgrade_downgrade_guard_and_rollback(monkeypatch):
    assert engine.url.database.endswith("_test")
    with engine.begin() as conn:
        conn.execute(text("DROP SCHEMA public CASCADE; CREATE SCHEMA public;"))
    command.upgrade(_alembic_cfg(), "j8e2b64c1a75")
    monkeypatch.delenv("ALLOW_DESTRUCTIVE_DOWNGRADE", raising=False)

    with engine.connect() as conn:
        assert conn.execute(text("SELECT version_num FROM alembic_version")).scalar_one() == "j8e2b64c1a75"

    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        user = User(
            email="rollback_vocab@example.com",
            password_hash=hasher.hash("StrongPass!123"),
            display_name="Rollback QA",
            email_verified=True,
            is_active=True,
            role="user",
            created_at=now(),
        )
        db.add(user)
        db.flush()
        v = db.scalar(select(VocabularyEntry).order_by(VocabularyEntry.id))
        assert v is not None
        db.add(UserVocabularyState(user_id=user.id, vocabulary_id=v.id, is_favorite=True))
        db.commit()

    # Default downgrade MUST be blocked when user_vocabulary_states contains data
    with pytest.raises(RuntimeError, match="DESTRUCTIVE DOWNGRADE BLOCKED"):
        command.downgrade(_alembic_cfg(), "-1")

    with engine.connect() as conn:
        assert conn.execute(text("SELECT COUNT(*) FROM user_vocabulary_states")).scalar_one() == 1

    # Opt-in destructive downgrade on test DB succeeds cleanly and re-upgrades to j8e2b64c1a75 and head
    monkeypatch.setenv("ALLOW_DESTRUCTIVE_DOWNGRADE", "true")
    command.downgrade(_alembic_cfg(), "-1")
    with engine.connect() as conn:
        assert conn.execute(text("SELECT version_num FROM alembic_version")).scalar_one() == "i7d1a53b0f64"

    command.upgrade(_alembic_cfg(), "j8e2b64c1a75")
    with engine.connect() as conn:
        assert conn.execute(text("SELECT version_num FROM alembic_version")).scalar_one() == "j8e2b64c1a75"

    command.upgrade(_alembic_cfg(), "head")


def test_database_constraints_homographs_and_fks():
    _reset_fast()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)

        # Invalid language FK fails
        bad_lang = VocabularyEntry(
            language_code="xx",
            canonical_key="xx:foo:noun:s1",
            word="foo",
            normalized_word="foo",
            meaning="bar",
            pos="noun",
        )
        db.add(bad_lang)
        with pytest.raises(IntegrityError):
            db.commit()
        db.rollback()

        # Homographs: identical spelling with different POS or different sense_key coexist cleanly
        v_verb = VocabularyEntry(
            language_code="en",
            canonical_key="en:lead:verb:s1",
            word="lead",
            normalized_word="lead",
            meaning="dẫn dắt",
            pos="verb",
            sense_key="s1",
            phonetic="/liːd/",
        )
        v_noun_metal = VocabularyEntry(
            language_code="en",
            canonical_key="en:lead:noun:s1",
            word="lead",
            normalized_word="lead",
            meaning="chì (kim loại)",
            pos="noun",
            sense_key="s1",
            phonetic="/led/",
        )
        v_noun_role = VocabularyEntry(
            language_code="en",
            canonical_key="en:lead:noun:s2",
            word="lead",
            normalized_word="lead",
            meaning="vai chính / vị trí dẫn đầu",
            pos="noun",
            sense_key="s2",
            phonetic="/liːd/",
        )
        db.add_all([v_verb, v_noun_metal, v_noun_role])
        db.commit()

        # Duplicate (language_code, normalized_word, pos, sense_key) rejected
        dup = VocabularyEntry(
            language_code="en",
            canonical_key="en:lead:noun:s1:other",
            word="Lead",
            normalized_word="lead",
            meaning="duplicate",
            pos="noun",
            sense_key="s1",
        )
        db.add(dup)
        with pytest.raises(IntegrityError):
            db.commit()
        db.rollback()

        # Duplicate (lesson_id, vocabulary_id) rejected
        lesson = db.scalar(select(CurriculumLesson).order_by(CurriculumLesson.id))
        db.add(CurriculumLessonVocabulary(lesson_id=lesson.id, vocabulary_id=v_verb.id, teaching_order=1))
        db.commit()
        db.add(CurriculumLessonVocabulary(lesson_id=lesson.id, vocabulary_id=v_verb.id, teaching_order=2))
        with pytest.raises(IntegrityError):
            db.commit()
        db.rollback()


# ---------------------------------------------------------------------------
# 2. Safe Migration, Deduplication, Legacy Progress, CMS & Malformed Data
# ---------------------------------------------------------------------------


def test_migration_all_sources_idempotency_and_user_progress_preservation():
    _reset_fast()
    with SessionLocal() as db:
        # Seed curriculum + initial vocab migration
        ensure_curriculum_seeded(db)

        # Create user with legacy WordState progress (favorites, due_at, box) + unmappable orphan
        u = User(
            email="mig_user@example.com",
            password_hash=hasher.hash("StrongPass!123"),
            display_name="Mig User",
            email_verified=True,
            is_active=True,
            role="user",
            created_at=now(),
        )
        db.add(u)
        db.flush()
        due_time = now() - timedelta(hours=2)
        db.add_all([
            WordState(user_id=u.id, word_id="en:mother", box=3, due_at=due_time, favorite=True),
            WordState(user_id=u.id, word_id="ja:学生", box=5, due_at=now() + timedelta(days=10), favorite=True),
            WordState(user_id=u.id, word_id="zh:学生", box=1, due_at=due_time, favorite=False),
            WordState(user_id=u.id, word_id="zz:nonexistent_word_xyz", box=2, due_at=due_time, favorite=True),
        ])

        # Insert legacy CMSVocabulary row + malformed row (empty meaning)
        db.add_all([
            CMSVocabulary(
                language="fr",
                cefr_level="A1",
                word="bonjour",
                reading="/bɔ̃.ʒuʁ/",
                pos="interjection",
                meaning="xin chào",
                example="Bonjour, comment allez-vous ?",
                example_vi="Xin chào, bạn khỏe không?",
                topic="Greetings",
                note="Trang trọng",
                status="published",
            ),
            CMSVocabulary(
                language="xx",
                cefr_level="A1",
                word="badlang",
                meaning="invalid",
                status="draft",
            ),
        ])

        # Also inject a malformed vocabulary entry inside a lesson JSONB to verify safe skipping
        any_lesson = db.scalar(select(CurriculumLesson).order_by(CurriculumLesson.id))
        c_copy = dict(any_lesson.content or {})
        v_copy = list(c_copy.get("vocabulary") or [])
        v_copy.append({"word": "", "meaning": "missing word"})
        v_copy.append("not-a-dict")
        c_copy["vocabulary"] = v_copy
        any_lesson.content = c_copy
        db.commit()

        # Run migration explicitly and verify stats
        stats1 = migrate_existing_vocabulary(db, commit=True)
        assert stats1["user_states_migrated"] == 3
        assert stats1["favorites_preserved"] == 2
        assert stats1["cms_vocab_processed"] == 1
        assert stats1["skipped_malformed"] >= 3
        assert len(stats1["unmapped_word_states"]) == 1
        assert stats1["unmapped_word_states"][0]["word_id"] == "zz:nonexistent_word_xyz"

        # Verify language-specific metadata preserved across scripts
        zh_word = db.scalar(select(VocabularyEntry).where(VocabularyEntry.legacy_word_id == "zh:学生"))
        assert zh_word is not None
        assert zh_word.language_metadata.get("simplified") == "学生"
        assert zh_word.language_metadata.get("pinyin") == "xuésheng"

        ja_word = db.scalar(select(VocabularyEntry).where(VocabularyEntry.legacy_word_id == "ja:学生"))
        assert ja_word is not None
        assert ja_word.language_metadata.get("kanji") == "学生"
        assert ja_word.language_metadata.get("kana") == "がくせい"
        assert ja_word.language_metadata.get("romaji") == "gakusei"

        ko_word = db.scalar(select(VocabularyEntry).where(VocabularyEntry.language_code == "ko").limit(1))
        assert ko_word is not None and ko_word.language_metadata.get("hangul") == ko_word.word

        fr_cms = db.scalar(select(VocabularyEntry).where(VocabularyEntry.language_code == "fr", VocabularyEntry.normalized_word == "bonjour"))
        assert fr_cms is not None and fr_cms.legacy_cms_id is not None

        # Verify English B2 "corroborate" is ONE canonical entry linked to TWO lessons (zero duplication!)
        corr_entries = list(
            db.scalars(
                select(VocabularyEntry).where(
                    VocabularyEntry.language_code == "en",
                    VocabularyEntry.normalized_word == "corroborate",
                )
            ).all()
        )
        assert len(corr_entries) == 1
        corr_links = db.scalar(
            select(func.count(CurriculumLessonVocabulary.id)).where(
                CurriculumLessonVocabulary.vocabulary_id == corr_entries[0].id
            )
        )
        assert corr_links >= 2

        # Verify manual edit protection on re-seed
        corr_entries[0].meaning = "xác nhận bằng chứng (đã biên tập thủ công)"
        corr_entries[0].is_manually_edited = True
        db.commit()

        # Repeat migration: ZERO new entries, ZERO new lesson links, ZERO user state overwrites, manual edit intact
        stats2 = migrate_existing_vocabulary(db, commit=True)
        assert stats2["entries_created"] == 0
        assert stats2["lesson_links_created"] == 0
        assert stats2["user_states_migrated"] == 0
        db.refresh(corr_entries[0])
        assert corr_entries[0].meaning == "xác nhận bằng chứng (đã biên tập thủ công)"

        # Verify full integrity report across all 7 languages
        verify = verify_vocabulary_migration(db)
        assert verify["integrity_ok"] is True
        assert verify["orphan_lesson_links"] == 0
        assert verify["orphan_user_states"] == 0
        assert verify["duplicate_identities"] == 0
        assert set(verify["by_language"].keys()) == {"en", "zh", "ja", "ko", "fr", "de", "es"}
        assert verify["shared_across_multiple_lessons"] >= 10
        assert verify["total_user_states"] == 3
        assert verify["total_favorites"] == 2


# ---------------------------------------------------------------------------
# 3. Deterministic SRS Algorithm & Concurrent Review Safety
# ---------------------------------------------------------------------------


def test_deterministic_srs_algorithm_transitions():
    base_ts = datetime(2026, 12, 30, 12, 0, 0, tzinfo=timezone.utc)
    st = UserVocabularyState(
        user_id=1,
        vocabulary_id=1,
        is_favorite=False,
        learning_status="new",
        mastery_score=0,
        review_interval_days=0,
        ease_factor=Decimal("2.50"),
        correct_count=0,
        incorrect_count=0,
        consecutive_correct=0,
    )

    # 1st good -> interval 1 day, learning
    apply_srs_review(st, "good", moment=base_ts)
    assert st.review_interval_days == 1
    assert st.consecutive_correct == 1
    assert st.learning_status == "learning"
    assert st.next_review_at == base_ts + timedelta(days=1)

    # 2nd good -> interval 6 days, reviewing
    t2 = base_ts + timedelta(days=1)
    apply_srs_review(st, "good", moment=t2)
    assert st.review_interval_days == 6
    assert st.consecutive_correct == 2
    assert st.learning_status == "reviewing"

    # 3rd good -> round(6 * 2.5) = 15 days
    t3 = t2 + timedelta(days=6)
    apply_srs_review(st, "good", moment=t3)
    assert st.review_interval_days == 15
    assert st.consecutive_correct == 3

    # 4th good -> round(15 * 2.5) = 38 days, mastered!
    t4 = t3 + timedelta(days=15)
    apply_srs_review(st, "good", moment=t4)
    assert st.review_interval_days >= 21
    assert st.learning_status == "mastered"

    # Lapse ("again") -> resets streak, 10m retry, ease decreases by 0.20
    t5 = t4 + timedelta(days=1)
    apply_srs_review(st, "again", moment=t5)
    assert st.consecutive_correct == 0
    assert st.incorrect_count == 1
    assert st.review_interval_days == 0
    assert st.ease_factor == Decimal("2.30")
    assert st.learning_status == "learning"
    assert st.next_review_at == t5 + timedelta(minutes=10)

    # Ease clamping floor (1.30) and ceiling (3.50)
    for _ in range(10):
        apply_srs_review(st, "again", moment=t5)
    assert st.ease_factor == Decimal("1.30")
    for _ in range(25):
        apply_srs_review(st, "easy", moment=t5)
    assert st.ease_factor == Decimal("3.50")
    assert st.review_interval_days <= 365


# ---------------------------------------------------------------------------
# 4. API Tests: Auth, RBAC, User Isolation, Search, Pagination, Reviews, CRUD
# ---------------------------------------------------------------------------


def test_vocabulary_api_end_to_end_and_user_isolation():
    _reset_fast()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)

    # Unauthenticated access rejected
    anon = TestClient(app)
    assert anon.get("/api/v1/vocabulary").status_code == 401
    assert anon.get("/api/v1/vocabulary/due").status_code == 401

    uid_a, client_a = _create_user_and_client("vocab_a@example.com", role="user")
    uid_b, client_b = _create_user_and_client("vocab_b@example.com", role="user")
    _uid_adm, client_adm = _create_user_and_client("vocab_admin@example.com", role="admin")

    # Pagination & filtering across languages
    r_en = client_a.get("/api/v1/vocabulary", params={"language": "en", "level_code": "A1", "page": 1, "page_size": 10})
    assert r_en.status_code == 200
    j_en = r_en.json()
    assert j_en["total"] >= 50
    assert len(j_en["items"]) == 10
    assert j_en["has_more"] is True
    # Internal ease_factor must NOT leak to frontend
    assert "ease_factor" not in j_en["items"][0]["user_state"]

    # Accent-insensitive search (French "a mon avis" finds "à mon avis")
    r_fr = client_a.get("/api/v1/vocabulary", params={"language": "fr", "q": "a mon avis"})
    assert r_fr.status_code == 200
    assert any(it["normalized_word"] == "à mon avis" for it in r_fr.json()["items"])

    # Lesson vocabulary endpoint
    with SessionLocal() as db:
        lesson_id = db.scalar(select(CurriculumLessonVocabulary.lesson_id).limit(1))
    r_lv = client_a.get(f"/api/v1/vocabulary/lessons/{lesson_id}")
    assert r_lv.status_code == 200
    assert r_lv.json()["total"] >= 1
    first_vocab_id = r_lv.json()["items"][0]["id"]

    # Detail + related lessons + related vocabulary
    r_det = client_a.get(f"/api/v1/vocabulary/{first_vocab_id}")
    assert r_det.status_code == 200
    assert len(r_det.json()["lessons"]) >= 1

    r_rel = client_a.get(f"/api/v1/vocabulary/{first_vocab_id}/related")
    assert r_rel.status_code == 200
    assert all(it["id"] != first_vocab_id for it in r_rel.json()["items"])

    # User A sets favorite, updates state, submits review ("again" makes due in 10m; force due to test /due)
    r_fav = client_a.put(f"/api/v1/vocabulary/{first_vocab_id}/favorite", json={"is_favorite": True})
    assert r_fav.status_code == 200 and r_fav.json()["user_state"]["is_favorite"] is True

    r_st = client_a.patch(
        f"/api/v1/vocabulary/{first_vocab_id}/state",
        json={"learning_status": "learning", "mastery_score": 40},
    )
    assert r_st.status_code == 200 and r_st.json()["user_state"]["mastery_score"] == 40

    r_rev = client_a.post(f"/api/v1/vocabulary/{first_vocab_id}/review", json={"rating": "good"})
    assert r_rev.status_code == 200
    rev_state = r_rev.json()["user_state"]
    assert rev_state["correct_count"] == 1
    assert rev_state["review_interval_days"] == 1
    assert "ease_factor" not in rev_state

    # Make item due for User A and verify /due + user isolation against User B
    with SessionLocal() as db:
        st_a = db.get(UserVocabularyState, (uid_a, first_vocab_id))
        st_a.next_review_at = now() - timedelta(minutes=5)
        db.commit()

    r_due_a = client_a.get("/api/v1/vocabulary/due")
    assert r_due_a.status_code == 200 and r_due_a.json()["total_due"] == 1
    assert r_due_a.json()["items"][0]["id"] == first_vocab_id

    # Cross-user isolation: User B MUST see 0 favorites, 0 due, 0 tracked states
    r_due_b = client_b.get("/api/v1/vocabulary/due")
    assert r_due_b.status_code == 200 and r_due_b.json()["total_due"] == 0
    r_states_b = client_b.get("/api/v1/vocabulary/states")
    assert r_states_b.status_code == 200 and r_states_b.json()["summary"]["tracked"] == 0
    r_det_b = client_b.get(f"/api/v1/vocabulary/{first_vocab_id}")
    assert r_det_b.json()["user_state"]["is_favorite"] is False
    assert r_det_b.json()["user_state"]["correct_count"] == 0

    # Strict input validation (extra fields & invalid ratings rejected)
    assert client_a.post(f"/api/v1/vocabulary/{first_vocab_id}/review", json={"rating": "invalid"}).status_code == 422
    assert client_a.put(f"/api/v1/vocabulary/{first_vocab_id}/favorite", json={"is_favorite": True, "hack": 1}).status_code == 422

    # RBAC: normal user blocked from CRUD & lesson linking
    payload = {
        "language_code": "ko",
        "difficulty_level": "TOPIK 1",
        "word": "안녕하세요",
        "meaning": "xin chào",
        "pos": "interjection",
        "pronunciation": "annyeonghaseyo",
        "phonetic": "annyeonghaseyo",
    }
    assert client_a.post("/api/v1/vocabulary", json=payload).status_code == 403
    assert client_a.delete(f"/api/v1/vocabulary/{first_vocab_id}").status_code == 403
    assert client_a.post(
        f"/api/v1/vocabulary/lessons/{lesson_id}/link",
        json={"vocabulary_id": first_vocab_id, "teaching_order": 1, "role": "required"},
    ).status_code == 403

    # Admin CRUD + duplicate 409 + link/unlink + safe archive
    r_cr = client_adm.post("/api/v1/vocabulary", json=payload)
    assert r_cr.status_code == 201
    new_vid = r_cr.json()["id"]
    assert client_adm.post("/api/v1/vocabulary", json=payload).status_code == 409

    r_up = client_adm.put(f"/api/v1/vocabulary/{new_vid}", json={"meaning": "xin chào (lịch sự)"})
    assert r_up.status_code == 200 and r_up.json()["meaning"] == "xin chào (lịch sự)"

    with SessionLocal() as db:
        ko_lesson_id = db.scalar(
            select(CurriculumLesson.id).where(CurriculumLesson.slug.like("ko-%")).limit(1)
        )
        assert ko_lesson_id is not None

    r_lk = client_adm.post(
        f"/api/v1/vocabulary/lessons/{ko_lesson_id}/link",
        json={"vocabulary_id": new_vid, "teaching_order": 99, "role": "extension", "context_note": "Mở rộng"},
    )
    assert r_lk.status_code == 201
    assert client_adm.delete(f"/api/v1/vocabulary/lessons/{ko_lesson_id}/link/{new_vid}").status_code == 200

    # Deleting published entry archives it safely; deleting archived entry removes it
    r_del1 = client_adm.delete(f"/api/v1/vocabulary/{new_vid}")
    assert r_del1.status_code == 200 and r_del1.json()["status"] == "archived"
    r_del2 = client_adm.delete(f"/api/v1/vocabulary/{new_vid}")
    assert r_del2.status_code == 200 and r_del2.json()["status"] == "deleted"


def test_concurrent_vocabulary_reviews_are_race_free():
    _reset_fast()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        u = User(
            email="conc_rev@example.com",
            password_hash=hasher.hash("StrongPass!123"),
            display_name="Conc QA",
            email_verified=True,
            is_active=True,
            role="user",
            created_at=now(),
        )
        db.add(u)
        db.flush()
        vid = db.scalar(select(VocabularyEntry.id).order_by(VocabularyEntry.id))
        db.commit()
        uid = u.id

    def _review_worker(_i: int):
        from app.services.vocabulary import submit_vocabulary_review

        with SessionLocal() as db:
            return submit_vocabulary_review(db, user_id=uid, vocab_id=vid, rating="good")

    with ThreadPoolExecutor(max_workers=5) as pool:
        outs = list(pool.map(_review_worker, range(5)))
    assert len(outs) == 5

    with SessionLocal() as db:
        st = db.get(UserVocabularyState, (uid, vid))
        assert st is not None
        assert st.correct_count == 5
        assert st.consecutive_correct == 5


# ---------------------------------------------------------------------------
# 5. Phase 4: AI Tutor Integration Foundation (Language & Level Isolation)
# ---------------------------------------------------------------------------


def test_ai_tutor_unified_vocabulary_respects_language_and_level_ceiling():
    _reset_fast()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        u = User(
            email="ai_vocab_qa@example.com",
            password_hash=hasher.hash("StrongPass!123"),
            display_name="AI Vocab QA",
            email_verified=True,
            is_active=True,
            role="user",
            created_at=now(),
        )
        db.add(u)
        db.flush()

        # Mark one A1 word and one C2 word as due/favorite for the user
        a1_word = db.scalar(
            select(VocabularyEntry).where(
                VocabularyEntry.language_code == "en",
                VocabularyEntry.difficulty_rank == 1,
            ).limit(1)
        )
        c2_word = db.scalar(
            select(VocabularyEntry).where(
                VocabularyEntry.language_code == "en",
                VocabularyEntry.difficulty_rank == 6,
            ).limit(1)
        )
        assert a1_word is not None and c2_word is not None

        past = now() - timedelta(hours=1)
        db.add_all([
            UserVocabularyState(user_id=u.id, vocabulary_id=a1_word.id, is_favorite=True, next_review_at=past),
            UserVocabularyState(user_id=u.id, vocabulary_id=c2_word.id, is_favorite=True, next_review_at=past),
        ])
        db.commit()

        # Beginner A1 context MUST NOT inject C2 vocabulary or non-English vocabulary
        ctx_a1 = get_ai_tutor_vocabulary_context(db, user_id=u.id, language_code="en", level_code="A1")
        assert ctx_a1["source"] == "unified_vocabulary"
        assert len(ctx_a1["relevant_vocabulary"]) > 0
        assert a1_word.word in ctx_a1["due_words"]
        assert c2_word.word not in ctx_a1["due_words"]
        assert c2_word.word not in ctx_a1["favorite_words"]

        # Full build_learner_context uses unified vocabulary source and preserves legacy keys
        full_ctx = build_learner_context(db, u, language_code="en", level_code="A1")
        assert full_ctx["vocabulary_source"] == "unified_vocabulary"
        assert a1_word.word in full_ctx["due_words"]
        assert c2_word.word not in full_ctx["due_words"]
        assert "official_a1_words" in full_ctx  # Legacy Part 10 contract preserved

        # Japanese N5 context pulls Japanese words ONLY
        ja_ctx = build_learner_context(db, u, language_code="ja", level_code="N5")
        assert ja_ctx["vocabulary_source"] == "unified_vocabulary"
        assert len(ja_ctx["relevant_vocabulary"]) > 0
        assert a1_word.word not in ja_ctx["due_words"]
