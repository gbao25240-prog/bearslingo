"""Part 29 – Idempotent Listening & Pronunciation seed synchronizer and automated quality validator."""

from __future__ import annotations

from collections import Counter, defaultdict
import re
from typing import Any

from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from app.models.curriculum import (
    Curriculum,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
    ProficiencyLevel,
)
from app.models.listening import (
    AUDIO_SOURCE_TYPES,
    AudioAsset,
    ListeningActivity,
    PronunciationItem,
)
from app.models.user import now
from app.services.listening import SPEECH_LANG_MAP
from app.services.listening_packs.listening_content import LISTENING_ACTIVITIES_PACK
from app.services.listening_packs.pronunciation_content import PRONUNCIATION_ITEMS_PACK
from app.services.vocabulary_migration import level_rank_from_code
from app.services.vocabulary_packs import VALID_LANGUAGE_LEVELS

_LISTENING_LOCK_KEY = 814004
_PLACEHOLDER_RE = re.compile(r"(\bTODO\b|\bTBD\b|\bplaceholder\b|lorem ipsum|example\.com)")


def _acquire_listening_lock(db: Session) -> None:
    bind = db.get_bind()
    if bind is not None and bind.dialect.name == "postgresql":
        db.execute(text("SELECT pg_advisory_xact_lock(:k)"), {"k": _LISTENING_LOCK_KEY})


def _estimate_duration_seconds(transcript: str, lang_code: str) -> int:
    if lang_code in ("zh", "ja"):
        chars = sum(1 for c in transcript if not c.isspace())
        return max(4, round(chars / 4.0))
    words = len((transcript or "").split())
    return max(4, round(words / 2.2))


def sync_part29_listening_and_pronunciation(db: Session, *, commit: bool = True) -> dict[str, Any]:
    """Deterministically seed all 41 listening activities, 41 pronunciation drills, and audio assets."""
    _acquire_listening_lock(db)

    stats = {
        "audio_assets_created": 0,
        "listening_activities_created": 0,
        "pronunciation_items_created": 0,
        "listening_linked_to_lessons": 0,
        "pronunciation_linked_to_lessons": 0,
    }

    levels_map: dict[tuple[str, str], ProficiencyLevel] = {}
    for lv in db.scalars(select(ProficiencyLevel)).all():
        levels_map[(lv.language_code, lv.code.strip().upper())] = lv

    # Map each (language_code, level_code) to best matching published curriculum lesson
    lesson_rows = db.execute(
        select(
            Curriculum.language_code,
            ProficiencyLevel.code,
            CurriculumLesson.id,
            CurriculumLesson.skill_focus,
        )
        .join(ProficiencyLevel, ProficiencyLevel.id == Curriculum.level_id)
        .join(CurriculumModule, CurriculumModule.curriculum_id == Curriculum.id)
        .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
        .join(CurriculumLesson, CurriculumLesson.unit_id == CurriculumUnit.id)
        .where(CurriculumLesson.status == "published")
        .order_by(CurriculumLesson.id)
    ).all()

    listening_lesson_map: dict[tuple[str, str], int] = {}
    pron_lesson_map: dict[tuple[str, str], int] = {}
    fallback_lesson_map: dict[tuple[str, str], int] = {}
    for lang, lv_code, lid, skill in lesson_rows:
        key = (lang, lv_code.strip().upper())
        fallback_lesson_map.setdefault(key, lid)
        if skill == "listening" and key not in listening_lesson_map:
            listening_lesson_map[key] = lid
        if skill in ("speaking", "vocabulary", "mixed") and key not in pron_lesson_map:
            pron_lesson_map[key] = lid

    existing_assets = {a.asset_key: a for a in db.scalars(select(AudioAsset)).all()}
    existing_listening = {a.slug: a for a in db.scalars(select(ListeningActivity)).all()}
    existing_pron = {p.slug: p for p in db.scalars(select(PronunciationItem)).all()}
    ts = now()

    # 1. Seed 41 Listening Activities + Audio Assets
    for spec in LISTENING_ACTIVITIES_PACK:
        lang = spec["language_code"]
        lv_code = spec["level_code"]
        lv = levels_map.get((lang, lv_code.upper()))
        level_id = lv.id if lv else None
        asset_key = f"tts-listen-{spec['slug']}"

        asset = existing_assets.get(asset_key)
        if asset is None:
            asset = AudioAsset(
                asset_key=asset_key,
                language_code=lang,
                level_id=level_id,
                source_type="browser_tts",
                provider="web_speech_api",
                audio_url=None,
                voice_name="Browser Default Voice",
                accent=spec["accent"],
                transcript=spec["transcript"],
                transcript_translation=spec["transcript_translation"],
                duration_seconds=_estimate_duration_seconds(spec["transcript"], lang),
                license_info="Client-side Web Speech API synthesis (no external recorded audio file)",
                quality_status="fallback_tts",
                metadata_json={
                    "speech_lang": SPEECH_LANG_MAP.get(lang, "en-US"),
                    "recommended_rates": [0.75, 0.9, 1.0, 1.15],
                },
                created_at=ts,
                updated_at=ts,
            )
            db.add(asset)
            db.flush()
            existing_assets[asset_key] = asset
            stats["audio_assets_created"] += 1

        if spec["slug"] not in existing_listening:
            lesson_id = listening_lesson_map.get((lang, lv_code.upper())) or fallback_lesson_map.get((lang, lv_code.upper()))
            act = ListeningActivity(
                slug=spec["slug"],
                language_code=lang,
                level_id=level_id,
                lesson_id=lesson_id,
                audio_asset_id=asset.id,
                title=spec["title"],
                topic=spec["topic"],
                difficulty_level=lv.code if lv else lv_code,
                difficulty_rank=level_rank_from_code(lv_code, lv.sort_order if lv else None),
                activity_type=spec["activity_type"],
                listening_skill=spec["listening_skill"],
                transcript_policy=spec.get("transcript_policy", "after_submit"),
                instructions=spec["instructions"],
                listening_tips=spec["listening_tips"],
                questions_json=spec["questions"],
                estimated_minutes=spec.get("estimated_minutes", 5),
                status="published",
                created_at=ts,
                updated_at=ts,
            )
            db.add(act)
            existing_listening[spec["slug"]] = act
            stats["listening_activities_created"] += 1
            if lesson_id is not None:
                stats["listening_linked_to_lessons"] += 1

    # 2. Seed 41 Pronunciation Drills + Audio Assets
    for spec in PRONUNCIATION_ITEMS_PACK:
        lang = spec["language_code"]
        lv_code = spec["level_code"]
        lv = levels_map.get((lang, lv_code.upper()))
        level_id = lv.id if lv else None
        asset_key = f"tts-pron-{spec['slug']}"

        asset = existing_assets.get(asset_key)
        if asset is None:
            asset = AudioAsset(
                asset_key=asset_key,
                language_code=lang,
                level_id=level_id,
                source_type="browser_tts",
                provider="web_speech_api",
                audio_url=None,
                voice_name="Browser Default Voice",
                accent=spec["accent"],
                transcript=spec["target_text"],
                transcript_translation=spec["meaning_vi"],
                duration_seconds=_estimate_duration_seconds(spec["target_text"], lang),
                license_info="Client-side Web Speech API synthesis (no external recorded audio file)",
                quality_status="fallback_tts",
                metadata_json={
                    "speech_lang": SPEECH_LANG_MAP.get(lang, "en-US"),
                    "recommended_rates": [0.75, 0.9, 1.0],
                },
                created_at=ts,
                updated_at=ts,
            )
            db.add(asset)
            db.flush()
            existing_assets[asset_key] = asset
            stats["audio_assets_created"] += 1

        if spec["slug"] not in existing_pron:
            lesson_id = pron_lesson_map.get((lang, lv_code.upper())) or fallback_lesson_map.get((lang, lv_code.upper()))
            item = PronunciationItem(
                slug=spec["slug"],
                language_code=lang,
                level_id=level_id,
                lesson_id=lesson_id,
                audio_asset_id=asset.id,
                title=spec["title"],
                target_text=spec["target_text"],
                pronunciation_guide=spec["pronunciation_guide"],
                meaning_vi=spec["meaning_vi"],
                focus_category=spec["focus_category"],
                coaching_notes=spec["coaching_notes"],
                common_errors=spec["common_errors"],
                minimal_pairs_json=spec["minimal_pairs"],
                difficulty_level=lv.code if lv else lv_code,
                difficulty_rank=level_rank_from_code(lv_code, lv.sort_order if lv else None),
                topic=spec["topic"],
                status="published",
                created_at=ts,
                updated_at=ts,
            )
            db.add(item)
            existing_pron[spec["slug"]] = item
            stats["pronunciation_items_created"] += 1
            if lesson_id is not None:
                stats["pronunciation_linked_to_lessons"] += 1

    if commit:
        db.commit()
    else:
        db.flush()
    return stats


def validate_part29_packs() -> dict[str, Any]:
    """Automated structural & coverage validator for all 7 languages x 41 levels."""
    errors: list[str] = []
    l_slugs: Counter[str] = Counter()
    p_slugs: Counter[str] = Counter()
    l_coverage: set[tuple[str, str]] = set()
    p_coverage: set[tuple[str, str]] = set()
    total_questions = 0

    for spec in LISTENING_ACTIVITIES_PACK:
        slug = spec["slug"]
        lang = spec["language_code"]
        lvl = spec["level_code"]
        l_slugs[slug] += 1
        l_coverage.add((lang, lvl))

        if lang not in VALID_LANGUAGE_LEVELS or lvl not in VALID_LANGUAGE_LEVELS[lang]:
            errors.append(f"Listening {slug}: invalid language/level {lang}:{lvl}")
        if not spec["transcript"].strip() or not spec["transcript_translation"].strip():
            errors.append(f"Listening {slug}: missing transcript or translation")
        if _PLACEHOLDER_RE.search(spec["transcript"]):
            errors.append(f"Listening {slug}: placeholder detected")
        qs = spec.get("questions") or []
        if len(qs) < 2:
            errors.append(f"Listening {slug}: expected >= 2 questions")
        total_questions += len(qs)
        for q in qs:
            if not q.get("prompt") or not q.get("correct_answer") or not q.get("explanation"):
                errors.append(f"Listening {slug}:{q.get('id')}: incomplete question fields")
            if q.get("type") in ("multiple_choice", "word_recognition") and q.get("correct_answer") not in (q.get("options") or []):
                errors.append(f"Listening {slug}:{q.get('id')}: correct_answer not in options")

    for spec in PRONUNCIATION_ITEMS_PACK:
        slug = spec["slug"]
        lang = spec["language_code"]
        lvl = spec["level_code"]
        p_slugs[slug] += 1
        p_coverage.add((lang, lvl))

        if lang not in VALID_LANGUAGE_LEVELS or lvl not in VALID_LANGUAGE_LEVELS[lang]:
            errors.append(f"Pronunciation {slug}: invalid language/level {lang}:{lvl}")
        for f in ("target_text", "pronunciation_guide", "meaning_vi", "coaching_notes", "common_errors"):
            if not (spec.get(f) or "").strip():
                errors.append(f"Pronunciation {slug}: missing {f}")
        if not spec.get("minimal_pairs"):
            errors.append(f"Pronunciation {slug}: missing minimal_pairs")

    expected_41 = {(lang, lvl) for lang, lvls in VALID_LANGUAGE_LEVELS.items() for lvl in lvls}
    missing_l = sorted(expected_41 - l_coverage)
    missing_p = sorted(expected_41 - p_coverage)
    if missing_l:
        errors.append(f"Listening missing levels: {missing_l}")
    if missing_p:
        errors.append(f"Pronunciation missing levels: {missing_p}")
    for s, c in l_slugs.items():
        if c > 1:
            errors.append(f"Duplicate listening slug: {s}")
    for s, c in p_slugs.items():
        if c > 1:
            errors.append(f"Duplicate pronunciation slug: {s}")

    return {
        "valid": len(errors) == 0,
        "listening_activities": len(LISTENING_ACTIVITIES_PACK),
        "listening_questions": total_questions,
        "pronunciation_items": len(PRONUNCIATION_ITEMS_PACK),
        "listening_levels_covered": len(l_coverage),
        "pronunciation_levels_covered": len(p_coverage),
        "errors": errors,
    }
