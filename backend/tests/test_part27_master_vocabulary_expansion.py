"""Part 27 – Comprehensive automated tests for Master Vocabulary Content Expansion."""

from __future__ import annotations

from datetime import timedelta

from fastapi.testclient import TestClient
from sqlalchemy import select

from app.core import ratelimit
from app.core.security import hasher
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.main import app
from app.models.user import User, now
from app.models.vocabulary import UserVocabularyState, VocabularyEntry
from app.services.curriculum_seed import ensure_curriculum_seeded
from app.services.vocabulary_migration import verify_vocabulary_migration
from app.services.vocabulary_packs import (
    sync_part27_master_vocabulary,
    validate_all_packs,
    validate_db_vocabulary_corpus,
)


def _reset_db() -> None:
    assert engine.url.database.endswith("_test")
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    ratelimit.hits.clear()


def _create_user_client(email: str) -> tuple[int, TestClient]:
    with SessionLocal() as db:
        u = User(
            email=email,
            password_hash=hasher.hash("StrongPass!27"),
            display_name=email.split("@")[0],
            email_verified=True,
            is_active=True,
            role="user",
            created_at=now(),
        )
        db.add(u)
        db.commit()
        uid = u.id
    client = TestClient(app)
    r = client.post("/api/v1/auth/login", json={"email": email, "password": "StrongPass!27"})
    assert r.status_code == 200
    return uid, client


def test_all_part27_packs_pass_automated_validation():
    """All 7 Part 27 content packs must pass structural, script, IPA/Pinyin/Kana/Romaji, and duplicate checks."""
    report = validate_all_packs()
    assert report["valid"] is True, f"Pack validation errors: {report['errors']}"
    assert report["errors"] == []
    assert report["en_enrichment_count"] == 184
    assert report["six_language_pack_total"] == 700
    assert report["by_batch"] == {
        "Batch 2: Chinese HSK 2.0": 120,
        "Batch 3: Japanese JLPT": 100,
        "Batch 4: Korean TOPIK": 120,
        "Batch 5: French CEFR": 120,
        "Batch 6: German CEFR": 120,
        "Batch 7: Spanish CEFR": 120,
    }


def test_part27_seed_enriches_all_184_en_repairs_ja_and_expands_6_languages_idempotently():
    """Full seed produces 1,438 complete entries across 7 languages x 41 levels with zero missing fields or duplicates."""
    _reset_db()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        db_report = validate_db_vocabulary_corpus(db)
        mig_report = verify_vocabulary_migration(db)

        assert db_report["valid"] is True, f"DB validation errors: {db_report['errors']}"
        assert db_report["warnings"] == [], f"Unexpected warnings: {db_report['warnings']}"
        assert db_report["total_entries"] == 1843
        assert db_report["total_lesson_links"] == 1151
        assert db_report["missing_counts"] == {}
        assert db_report["bad_ja_kana"] == 0
        assert db_report["duplicate_canonical_keys"] == 0
        assert db_report["duplicate_identities"] == 0
        assert db_report["orphan_lesson_links"] == 0
        assert db_report["cross_language_lesson_links"] == 0
        assert db_report["repeated_examples_count"] == 0
        assert db_report["by_language"] == {
            "de": 150,
            "en": 537,
            "es": 149,
            "fr": 148,
            "ja": 541,
            "ko": 153,
            "zh": 165,
        }
        assert len(db_report["by_lang_level"]) == 41
        assert all(cnt >= 23 for cnt in db_report["by_lang_level"].values())
        assert mig_report["integrity_ok"] is True

        # Idempotency check: re-running Part 27 sync MUST make zero changes
        rerun = sync_part27_master_vocabulary(db, commit=True)
        assert rerun["en_enriched"] == 0
        assert rerun["ja_metadata_repaired"] == 0
        assert rerun["new_entries_created"] == 0
        assert rerun["new_entries_skipped_existing"] == 700


def test_part27_preserves_user_states_favorites_srs_and_manual_edits():
    """Part 27 sync must never overwrite user states, favorites, SRS schedules, or manually edited entries."""
    _reset_db()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)
        u = User(
            email="preserve_p27@example.com",
            password_hash=hasher.hash("StrongPass!27"),
            display_name="Preserve User",
            email_verified=True,
            is_active=True,
            role="user",
            created_at=now(),
        )
        db.add(u)
        db.flush()

        en_entry = db.scalar(
            select(VocabularyEntry).where(
                VocabularyEntry.language_code == "en",
                VocabularyEntry.normalized_word == "suburb",
            )
        )
        assert en_entry is not None
        assert en_entry.pronunciation == "/ˈsʌb.ɜːrb/"
        assert en_entry.example_sentence != ""

        # Mark an entry manually edited and attach a user SRS state + favorite
        en_entry.is_manually_edited = True
        en_entry.example_sentence = "Custom admin example preserved."
        due_time = now() + timedelta(days=6)
        db.add(
            UserVocabularyState(
                user_id=u.id,
                vocabulary_id=en_entry.id,
                is_favorite=True,
                learning_status="reviewing",
                mastery_score=60,
                review_interval_days=6,
                next_review_at=due_time,
                correct_count=2,
                consecutive_correct=2,
            )
        )
        db.commit()
        uid, vid = u.id, en_entry.id

    with SessionLocal() as db:
        sync_part27_master_vocabulary(db, commit=True)
        e_after = db.get(VocabularyEntry, vid)
        st_after = db.get(UserVocabularyState, (uid, vid))
        assert e_after is not None and e_after.example_sentence == "Custom admin example preserved."
        assert st_after is not None
        assert st_after.is_favorite is True
        assert st_after.learning_status == "reviewing"
        assert st_after.review_interval_days == 6
        assert st_after.mastery_score == 60


def test_part27_api_serves_all_seven_languages_with_complete_fields():
    """Authenticated /api/v1/vocabulary returns complete pronunciation, examples & translations for all 7 languages."""
    _reset_db()
    with SessionLocal() as db:
        ensure_curriculum_seeded(db)

    _, client = _create_user_client("seven_lang_p27@example.com")

    samples = [
        ("en", "C2", "Goodhart's Law"),
        ("zh", "HSK 6", "未雨绸缪"),
        ("ja", "N1", "整合性"),
        ("ko", "TOPIK 6", "구축하다"),
        ("fr", "C2", "corroborer"),
        ("de", "C2", "die Kausalität"),
        ("es", "C2", "la causalidad"),
    ]
    for lang, lvl, query in samples:
        r = client.get("/api/v1/vocabulary", params={"language": lang, "level_code": lvl, "q": query})
        assert r.status_code == 200, f"Failed for {lang}:{lvl}"
        items = r.json()["items"]
        assert len(items) >= 1, f"Not found: {lang}:{lvl}:{query}"
        hit = items[0]
        assert hit["pronunciation"].strip() != ""
        assert hit["example_sentence"].strip() != ""
        assert hit["example_translation"].strip() != ""
        assert hit["pos"].strip() != ""
        if lang == "ja":
            assert hit["language_metadata"].get("kana") == "せいごうせい"
            assert hit["language_metadata"].get("romaji") == "seigousei"
