"""Part 32 — Comprehensive Automated Verification for Japanese JLPT N5–N4 Master Curricula & Audio Pipeline."""

from __future__ import annotations

from collections import Counter
import re

from sqlalchemy import func, select

from app.db.session import SessionLocal
from app.models.curriculum import (
    Curriculum,
    CurriculumExercise,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
)
from app.models.listening import AudioAsset, ListeningActivity, PronunciationItem
from app.models.vocabulary import CurriculumLessonVocabulary, VocabularyEntry
from app.services.content_validator import validate_master_curriculum
from app.services.curriculum_seed import ensure_curriculum_seeded
from app.services.listening_packs import validate_part29_packs
from tests.test_auth import clean, signed_in  # noqa: F401

LEGACY_JA_SLUGS = (
    "ja-n5-intro-desu",
    "ja-n5-l01-particles-ni-de-o",
    "ja-n4-te-mo-ii-koto",
    "ja-n4-l01-permission-potential-form",
    "ja-n4-p18-listening-station",
)

HIRAGANA_46 = set("あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをん")
KATAKANA_46 = set("アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワヲン")
XSS_RE = re.compile(r"<\s*script|javascript:|onerror\s*=|onload\s*=", re.IGNORECASE)


def test_part32_japanese_n5_n4_master_validator_passes_strictly():
    db = SessionLocal()
    try:
        ensure_curriculum_seeded(db)
        for slug in ("ja-n5-starter", "ja-n4-te-form-daily"):
            curr = db.scalar(select(Curriculum).where(Curriculum.slug == slug))
            assert curr is not None, f"Missing curriculum {slug}"
            report = validate_master_curriculum(db, curr)
            assert report["passed"] is True, f"{slug} failed master validator: {report['issues']}"
            assert report["metrics"] == {"modules": 5, "units": 8, "lessons": 40, "exercises": 216}
    finally:
        db.close()


def test_part32_japanese_double_seed_idempotency_and_legacy_slugs_preserved():
    db = SessionLocal()
    try:
        ensure_curriculum_seeded(db)
        pre_ids = {
            row.slug: row.id
            for row in db.scalars(select(CurriculumLesson).where(CurriculumLesson.slug.in_(LEGACY_JA_SLUGS))).all()
        }
        assert set(pre_ids.keys()) == set(LEGACY_JA_SLUGS)

        pre_total_lessons = db.scalar(select(func.count(CurriculumLesson.id)))
        pre_total_ex = db.scalar(select(func.count(CurriculumExercise.id)))

        res2 = ensure_curriculum_seeded(db)
        assert res2["lessons"] == 0
        assert res2["exercises"] == 0

        post_ids = {
            row.slug: row.id
            for row in db.scalars(select(CurriculumLesson).where(CurriculumLesson.slug.in_(LEGACY_JA_SLUGS))).all()
        }
        assert post_ids == pre_ids
        assert db.scalar(select(func.count(CurriculumLesson.id))) == pre_total_lessons
        assert db.scalar(select(func.count(CurriculumExercise.id))) == pre_total_ex
    finally:
        db.close()


def test_part32_kana_46_kanji_coverage_unique_prompts_and_xss_hygiene():
    db = SessionLocal()
    try:
        ensure_curriculum_seeded(db)
        n5 = db.scalar(select(Curriculum).where(Curriculum.slug == "ja-n5-starter"))
        n4 = db.scalar(select(Curriculum).where(Curriculum.slug == "ja-n4-te-form-daily"))
        assert n5 is not None and n4 is not None

        kana_blob = ""
        kanji_n5: set[str] = set()
        kanji_n4: set[str] = set()
        all_prompts: list[str] = []

        for curr, target_kanji in ((n5, kanji_n5), (n4, kanji_n4)):
            mods = db.scalars(select(CurriculumModule).where(CurriculumModule.curriculum_id == curr.id)).all()
            units = db.scalars(select(CurriculumUnit).where(CurriculumUnit.module_id.in_([m.id for m in mods]))).all()
            lessons = db.scalars(select(CurriculumLesson).where(CurriculumLesson.unit_id.in_([u.id for u in units]))).all()

            for lesson in lessons:
                c = lesson.content or {}
                blob = f"{lesson.title} {lesson.objective} {c}"
                assert not XSS_RE.search(blob), f"Unsafe markup detected in {lesson.slug}"
                for row in c.get("kana_table") or []:
                    kana_blob += " ".join(row.get("chars") or [])
                for k in c.get("kanji_list") or []:
                    for ch in str(k.get("char") or ""):
                        if "\u4e00" <= ch <= "\u9fff":
                            target_kanji.add(ch)

            ex_rows = db.scalars(
                select(CurriculumExercise).where(
                    (CurriculumExercise.lesson_id.in_([l.id for l in lessons]))
                    | (CurriculumExercise.unit_id.in_([u.id for u in units]))
                    | (CurriculumExercise.module_id.in_([m.id for m in mods]))
                    | (CurriculumExercise.curriculum_id == curr.id)
                )
            ).all()
            all_prompts.extend(e.prompt for e in ex_rows)

        assert not (HIRAGANA_46 - set(kana_blob)), "Missing Hiragana characters in N5 Module 1"
        assert not (KATAKANA_46 - set(kana_blob)), "Missing Katakana characters in N5 Module 1"
        assert len(kanji_n5) >= 100
        assert len(kanji_n4) >= 100
        assert len(kanji_n5 | kanji_n4) >= 200
        assert not [p for p, cnt in Counter(all_prompts).items() if cnt > 1], "Duplicate exercise prompt across N5/N4"
    finally:
        db.close()


def test_part32_japanese_vocabulary_srs_and_honest_audio_provenance():
    db = SessionLocal()
    try:
        ensure_curriculum_seeded(db)
        ja_vocab_total = db.scalar(select(func.count(VocabularyEntry.id)).where(VocabularyEntry.language_code == "ja")) or 0
        ja_links_total = (
            db.scalar(
                select(func.count(CurriculumLessonVocabulary.id))
                .join(VocabularyEntry, VocabularyEntry.id == CurriculumLessonVocabulary.vocabulary_id)
                .where(VocabularyEntry.language_code == "ja")
            )
            or 0
        )
        assert ja_vocab_total >= 500
        assert ja_links_total >= 440

        pack_report = validate_part29_packs()
        assert pack_report["valid"] is True, pack_report["errors"]

        ja_listening = db.scalars(select(ListeningActivity).where(ListeningActivity.language_code == "ja")).all()
        ja_pron = db.scalars(select(PronunciationItem).where(PronunciationItem.language_code == "ja")).all()
        assert len(ja_listening) >= 8
        assert len(ja_pron) >= 8

        ja_assets = db.scalars(select(AudioAsset).where(AudioAsset.language_code == "ja")).all()
        assert len(ja_assets) >= 16
        for asset in ja_assets:
            assert asset.source_type == "browser_tts"
            assert asset.audio_url is None
            assert asset.quality_status == "fallback_tts"
    finally:
        db.close()


def test_part32_japanese_api_learning_flow_and_journey_isolation():
    client = signed_in("p32_ja_e2e@example.com")
    # 1. List Japanese curricula and verify N5 & N4 have 40 lessons each
    res_list = client.get("/api/v1/curriculum/curricula?language=ja")
    assert res_list.status_code == 200
    items = {c["slug"]: c for c in res_list.json()["items"]}
    assert items["ja-n5-starter"]["lessons_count"] == 40
    assert items["ja-n4-te-form-daily"]["lessons_count"] == 40

    # 2. Fetch N5 curriculum detail and enroll
    res_detail = client.get("/api/v1/curriculum/curricula/ja-n5-starter")
    assert res_detail.status_code == 200
    detail = res_detail.json()
    assert len(detail["modules"]) == 5
    first_lesson = detail["modules"][0]["units"][0]["lessons"][0]
    assert first_lesson["slug"] == "ja-n5-u1-l1-hiragana-basic-1"

    res_enroll = client.post(f"/api/v1/curriculum/curricula/{detail['id']}/enroll")
    assert res_enroll.status_code in (200, 201)

    # 3. Fetch Kana lesson detail and verify kana_table + exercises + lesson vocab
    res_lesson = client.get(f"/api/v1/curriculum/lessons/{first_lesson['id']}")
    assert res_lesson.status_code == 200
    l_data = res_lesson.json()
    assert len(l_data["content"]["kana_table"]) == 5
    assert len(l_data["exercises"]) == 4

    res_vocab = client.get(f"/api/v1/vocabulary/lessons/{first_lesson['id']}")
    assert res_vocab.status_code == 200
    assert len(res_vocab.json()["items"]) >= 6

    # 4. Verify Part 31 Japanese learning journey + EN/JA isolation
    r_goal_ja = client.put(
        "/api/v1/journey/goals/ja",
        json={"framework": "JLPT", "level": "N5", "daily_minutes": 25, "goal": "Đọc trôi chảy Kana và N5", "set_active": True},
    )
    assert r_goal_ja.status_code == 200

    res_home_ja = client.get("/api/v1/journey/overview?language=ja")
    assert res_home_ja.status_code == 200
    ja_overview = res_home_ja.json()
    assert ja_overview["active_language"] == "ja"

    res_an_ja = client.get("/api/v1/journey/analytics?language=ja")
    assert res_an_ja.status_code == 200
    assert res_an_ja.json()["language_code"] == "ja"
    assert res_an_ja.json()["completion"]["total_lessons"] == 40

    r_goal_en = client.put(
        "/api/v1/journey/goals/en",
        json={"framework": "CEFR", "level": "A1", "daily_minutes": 15, "goal": "English A1", "set_active": False},
    )
    assert r_goal_en.status_code == 200
    res_an_en = client.get("/api/v1/journey/analytics?language=en")
    assert res_an_en.status_code == 200
    assert res_an_en.json()["language_code"] == "en"
    assert res_an_en.json()["completion"]["total_lessons"] == 50
