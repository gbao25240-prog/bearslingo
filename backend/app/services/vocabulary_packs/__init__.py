"""Part 27 – Master Vocabulary Content Expansion loader, idempotent DB sync, and quality validator.

Integrates:
  - Batch 1: Complete enrichment of all 184 incomplete English reading-glossary entries
  - Metadata repair of 19 legacy Japanese entries with Romaji inside `language_metadata["kana"]`
  - Batches 2–7: 700 curated canonical vocabulary entries across Chinese (HSK 2.0),
    Japanese (JLPT N5–N1), Korean (TOPIK 1–6), French (CEFR A1–C2), German (CEFR A1–C2),
    and Spanish (CEFR A1–C2).

Safety guarantees:
  - Strictly idempotent & transaction-lock safe (pg_advisory_xact_lock).
  - Never deletes existing entries, canonical IDs, lesson links, or user_vocabulary_states.
  - Never overwrites entries marked `is_manually_edited = True`.
  - Requires ZERO database schema changes (Alembic revision remains `j8e2b64c1a75`).
"""

from __future__ import annotations

import re
from collections import Counter, defaultdict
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
from app.models.user import now
from app.models.vocabulary import (
    CurriculumLessonVocabulary,
    UserVocabularyState,
    VocabularyEntry,
)
from app.services.vocabulary_packs.de_cefr import DE_CEFR_PACK
from app.services.vocabulary_packs.en_enrichment import EN_ENRICHMENT
from app.services.vocabulary_packs.es_cefr import ES_CEFR_PACK
from app.services.vocabulary_packs.fr_cefr import FR_CEFR_PACK
from app.services.vocabulary_packs.ja_jlpt import JA_JLPT_PACK
from app.services.vocabulary_packs.ko_topik import KO_TOPIK_PACK
from app.services.vocabulary_packs.zh_hsk2 import ZH_HSK2_PACK

VALID_LANGUAGE_LEVELS: dict[str, set[str]] = {
    "en": {"A1", "A2", "B1", "B2", "C1", "C2"},
    "zh": {"HSK 1", "HSK 2", "HSK 3", "HSK 4", "HSK 5", "HSK 6"},
    "ja": {"N5", "N4", "N3", "N2", "N1"},
    "ko": {"TOPIK 1", "TOPIK 2", "TOPIK 3", "TOPIK 4", "TOPIK 5", "TOPIK 6"},
    "fr": {"A1", "A2", "B1", "B2", "C1", "C2"},
    "de": {"A1", "A2", "B1", "B2", "C1", "C2"},
    "es": {"A1", "A2", "B1", "B2", "C1", "C2"},
}

_HAS_KANJI_RE = re.compile(r"[\u4e00-\u9fff]")
_HAS_KANA_RE = re.compile(r"[\u3040-\u30ff]")
_HAS_HANGUL_RE = re.compile(r"[\uac00-\ud7af\u1100-\u11ff\u3130-\u318f]")
_HAS_CJK_OR_KANA_RE = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]")
_PLACEHOLDER_RE = re.compile(
    r"(\bTODO\b|\bTBD\b|\bplaceholder\b|lorem ipsum|example sentence here|\bdummy\b)"
)


def _iter_six_language_packs() -> list[dict[str, Any]]:
    """Flatten Batches 2–7 into uniform structured dictionaries."""
    rows: list[dict[str, Any]] = []

    for level_code, word, pinyin, pos, meaning, example, example_vi, topic in ZH_HSK2_PACK:
        rows.append(
            {
                "batch": "Batch 2: Chinese HSK 2.0",
                "language_code": "zh",
                "level_code": level_code,
                "word": word,
                "pronunciation": pinyin,
                "phonetic": pinyin,
                "pos": pos,
                "meaning": meaning,
                "example_sentence": example,
                "example_translation": example_vi,
                "topic": topic,
                "language_metadata": {
                    "simplified": word,
                    "pinyin": pinyin,
                    "framework": "HSK 2.0",
                },
            }
        )

    for level_code, word, kana, romaji, pos, meaning, example, example_vi, topic in JA_JLPT_PACK:
        meta: dict[str, Any] = {"kana": kana, "romaji": romaji, "framework": "JLPT"}
        if _HAS_KANJI_RE.search(word):
            meta["kanji"] = word
        rows.append(
            {
                "batch": "Batch 3: Japanese JLPT",
                "language_code": "ja",
                "level_code": level_code,
                "word": word,
                "pronunciation": kana,
                "phonetic": romaji,
                "pos": pos,
                "meaning": meaning,
                "example_sentence": example,
                "example_translation": example_vi,
                "topic": topic,
                "language_metadata": meta,
            }
        )

    for level_code, word, romanization, pos, meaning, example, example_vi, topic in KO_TOPIK_PACK:
        rows.append(
            {
                "batch": "Batch 4: Korean TOPIK",
                "language_code": "ko",
                "level_code": level_code,
                "word": word,
                "pronunciation": romanization,
                "phonetic": romanization,
                "pos": pos,
                "meaning": meaning,
                "example_sentence": example,
                "example_translation": example_vi,
                "topic": topic,
                "language_metadata": {
                    "hangul": word,
                    "romanization": romanization,
                    "framework": "TOPIK",
                },
            }
        )

    for batch_name, lang_code, pack in (
        ("Batch 5: French CEFR", "fr", FR_CEFR_PACK),
        ("Batch 6: German CEFR", "de", DE_CEFR_PACK),
        ("Batch 7: Spanish CEFR", "es", ES_CEFR_PACK),
    ):
        for level_code, word, ipa, pos, meaning, example, example_vi, topic in pack:
            meta = {"ipa": ipa, "framework": "CEFR"}
            if lang_code == "de":
                first_tok = word.split()[0] if word.split() else ""
                if first_tok in ("der", "die", "das"):
                    meta["article"] = first_tok
            rows.append(
                {
                    "batch": batch_name,
                    "language_code": lang_code,
                    "level_code": level_code,
                    "word": word,
                    "pronunciation": ipa,
                    "phonetic": ipa,
                    "pos": pos,
                    "meaning": meaning,
                    "example_sentence": example,
                    "example_translation": example_vi,
                    "topic": topic,
                    "language_metadata": meta,
                }
            )
    return rows


def sync_part27_master_vocabulary(db: Session, *, commit: bool = True) -> dict[str, Any]:
    """Deterministically enrich existing English/Japanese entries and upsert Batches 2–7."""
    from app.services.vocabulary_migration import (
        _acquire_vocab_lock,
        build_canonical_key,
        build_search_text,
        level_rank_from_code,
        normalize_pos,
        normalize_word,
    )

    _acquire_vocab_lock(db)

    stats: dict[str, Any] = {
        "en_enriched": 0,
        "en_collision_s2_assigned": 0,
        "ja_metadata_repaired": 0,
        "new_entries_created": 0,
        "new_entries_skipped_existing": 0,
        "by_language_created": {},
    }

    levels_by_lang_code: dict[tuple[str, str], ProficiencyLevel] = {}
    for lv in db.scalars(select(ProficiencyLevel)).all():
        levels_by_lang_code[(lv.language_code, lv.code.strip().upper())] = lv

    all_entries = list(db.scalars(select(VocabularyEntry).order_by(VocabularyEntry.id)).all())
    by_identity: dict[tuple[str, str, str, str], VocabularyEntry] = {
        (e.language_code, e.normalized_word, e.pos, e.sense_key): e for e in all_entries
    }
    by_lang_norm: dict[tuple[str, str], list[VocabularyEntry]] = defaultdict(list)
    for e in all_entries:
        by_lang_norm[(e.language_code, e.normalized_word)].append(e)

    ts = now()

    # ------------------------------------------------------------------
    # 1. Batch 1 — Enrich all incomplete English entries without touching IDs or links
    # ------------------------------------------------------------------
    for entry in all_entries:
        if entry.language_code != "en" or entry.is_manually_edited:
            continue
        spec = EN_ENRICHMENT.get(entry.normalized_word)
        if spec is None:
            continue
        needs_update = (
            not (entry.pronunciation or "").strip()
            or not (entry.phonetic or "").strip()
            or not (entry.example_sentence or "").strip()
            or not (entry.example_translation or "").strip()
            or not (entry.pos or "").strip()
        )
        if not needs_update:
            continue

        target_pos = normalize_pos(spec["pos"])
        if not (entry.pos or "").strip() and target_pos:
            old_ident = (entry.language_code, entry.normalized_word, entry.pos, entry.sense_key)
            candidate_sense = entry.sense_key or "s1"
            candidate_ident = (entry.language_code, entry.normalized_word, target_pos, candidate_sense)
            if candidate_ident in by_identity and by_identity[candidate_ident].id != entry.id:
                candidate_sense = "s2"
                candidate_ident = (entry.language_code, entry.normalized_word, target_pos, candidate_sense)
                stats["en_collision_s2_assigned"] += 1
            if candidate_ident not in by_identity or by_identity[candidate_ident].id == entry.id:
                by_identity.pop(old_ident, None)
                entry.pos = target_pos
                entry.sense_key = candidate_sense
                entry.canonical_key = build_canonical_key(
                    entry.language_code, entry.normalized_word, entry.pos, entry.sense_key
                )
                by_identity[candidate_ident] = entry

        if not (entry.pronunciation or "").strip():
            entry.pronunciation = spec["ipa"][:160]
        if not (entry.phonetic or "").strip():
            entry.phonetic = spec["ipa"][:160]
        if not (entry.example_sentence or "").strip():
            entry.example_sentence = spec["example"]
        if not (entry.example_translation or "").strip():
            entry.example_translation = spec["example_vi"]
        if not (entry.topic or "").strip():
            entry.topic = spec["topic"][:120]

        meta = dict(entry.language_metadata or {})
        if "ipa" not in meta:
            meta["ipa"] = spec["ipa"]
        meta.setdefault("pronunciation_convention", "General American IPA")
        entry.language_metadata = meta
        entry.search_text = build_search_text(
            entry.word, entry.pronunciation, entry.phonetic, entry.meaning
        )
        entry.updated_at = ts
        stats["en_enriched"] += 1

    # ------------------------------------------------------------------
    # 2. Repair legacy Japanese entries where Latin Romaji sat inside `meta["kana"]`
    # ------------------------------------------------------------------
    for entry in all_entries:
        if entry.language_code != "ja" or entry.is_manually_edited:
            continue
        meta = dict(entry.language_metadata or {})
        raw_kana = str(meta.get("kana") or "").strip()
        if raw_kana and not _HAS_KANA_RE.search(raw_kana):
            if not meta.get("romaji"):
                meta["romaji"] = raw_kana
            meta.pop("kana", None)
            entry.language_metadata = meta
            entry.updated_at = ts
            stats["ja_metadata_repaired"] += 1

    # ------------------------------------------------------------------
    # 3. Batches 2–7 — Upsert curated 6-language expansion packs idempotently
    # ------------------------------------------------------------------
    for item in _iter_six_language_packs():
        lang = item["language_code"]
        word = item["word"].strip()
        norm_w = normalize_word(word)
        pos = normalize_pos(item["pos"])
        sense_key = "s1"

        # Skip if exact canonical identity OR same normalized word already exists (prevents near-dups)
        ident = (lang, norm_w, pos, sense_key)
        if ident in by_identity or (lang, norm_w) in by_lang_norm:
            stats["new_entries_skipped_existing"] += 1
            continue

        lv = levels_by_lang_code.get((lang, item["level_code"].strip().upper()))
        level_id = lv.id if lv else None
        diff_level = lv.code if lv else item["level_code"]
        diff_rank = level_rank_from_code(diff_level, lv.sort_order if lv else None)
        canonical_key = build_canonical_key(lang, norm_w, pos, sense_key)

        entry = VocabularyEntry(
            language_code=lang,
            level_id=level_id,
            canonical_key=canonical_key,
            word=word,
            normalized_word=norm_w,
            search_text=build_search_text(word, item["pronunciation"], item["phonetic"], item["meaning"]),
            meaning=item["meaning"].strip(),
            pos=pos,
            sense_key=sense_key,
            pronunciation=item["pronunciation"].strip()[:160],
            phonetic=item["phonetic"].strip()[:160],
            example_sentence=item["example_sentence"].strip(),
            example_translation=item["example_translation"].strip(),
            collocations=[],
            language_metadata=dict(item["language_metadata"]),
            difficulty_level=diff_level[:24],
            difficulty_rank=max(1, min(10, diff_rank)),
            topic=item["topic"].strip()[:120],
            source_type="curriculum",
            is_manually_edited=False,
            status="published",
            created_at=ts,
            updated_at=ts,
        )
        db.add(entry)
        by_identity[ident] = entry
        by_lang_norm[(lang, norm_w)].append(entry)
        stats["new_entries_created"] += 1
        stats["by_language_created"][lang] = stats["by_language_created"].get(lang, 0) + 1

    if commit:
        db.commit()
    else:
        db.flush()
    return stats


def validate_all_packs() -> dict[str, Any]:
    """Automated structural & linguistic-metadata validator for all Part 27 content packs."""
    from app.services.vocabulary_migration import normalize_word

    errors: list[str] = []
    warnings: list[str] = []

    # Validate Batch 1 (EN enrichment)
    en_examples: Counter[str] = Counter()
    for norm_key, spec in EN_ENRICHMENT.items():
        for field in ("pos", "ipa", "example", "example_vi", "topic"):
            val = (spec.get(field) or "").strip()
            if not val:
                errors.append(f"EN_ENRICHMENT[{norm_key}]: missing {field}")
            elif _PLACEHOLDER_RE.search(val):
                errors.append(f"EN_ENRICHMENT[{norm_key}]: placeholder detected in {field}")
        ipa = (spec.get("ipa") or "").strip()
        if not (ipa.startswith("/") and ipa.endswith("/")):
            errors.append(f"EN_ENRICHMENT[{norm_key}]: IPA must be wrapped in /.../: {ipa}")
        if spec.get("example", "").strip().lower() == spec.get("example_vi", "").strip().lower():
            errors.append(f"EN_ENRICHMENT[{norm_key}]: example equals translation")
        en_examples[spec.get("example", "").strip().lower()] += 1
    for ex, cnt in en_examples.items():
        if cnt > 1:
            errors.append(f"EN_ENRICHMENT: duplicate example sentence ({cnt}x): {ex[:60]}")

    # Validate Batches 2–7
    seen_pack_words: set[tuple[str, str]] = set()
    examples_counter: Counter[str] = Counter()
    by_batch: dict[str, int] = defaultdict(int)
    by_lang_level: dict[tuple[str, str], int] = defaultdict(int)

    for item in _iter_six_language_packs():
        lang = item["language_code"]
        lvl = item["level_code"]
        word = item["word"].strip()
        norm_w = normalize_word(word)
        by_batch[item["batch"]] += 1
        by_lang_level[(lang, lvl)] += 1

        if lang not in VALID_LANGUAGE_LEVELS:
            errors.append(f"{lang}:{word}: invalid language code")
            continue
        if lvl not in VALID_LANGUAGE_LEVELS[lang]:
            errors.append(f"{lang}:{word}: invalid level code '{lvl}'")

        if (lang, norm_w) in seen_pack_words:
            errors.append(f"{lang}:{word}: duplicate word inside pack")
        seen_pack_words.add((lang, norm_w))

        for field in ("word", "meaning", "pos", "pronunciation", "phonetic", "example_sentence", "example_translation", "topic"):
            val = (item.get(field) or "").strip()
            if not val:
                errors.append(f"{lang}:{lvl}:{word}: missing {field}")
            elif _PLACEHOLDER_RE.search(val):
                errors.append(f"{lang}:{lvl}:{word}: placeholder in {field}")

        if item["example_sentence"].strip().lower() == item["example_translation"].strip().lower():
            errors.append(f"{lang}:{lvl}:{word}: example equals translation")
        examples_counter[item["example_sentence"].strip().lower()] += 1

        meta = item.get("language_metadata") or {}
        if lang == "zh":
            if not _HAS_KANJI_RE.search(word):
                errors.append(f"zh:{word}: word must contain Simplified Chinese characters")
            if not meta.get("pinyin"):
                errors.append(f"zh:{word}: missing pinyin metadata")
        elif lang == "ja":
            if not _HAS_CJK_OR_KANA_RE.search(word):
                errors.append(f"ja:{word}: word must contain Japanese script")
            kana = str(meta.get("kana") or "")
            romaji = str(meta.get("romaji") or "")
            if not kana or not _HAS_KANA_RE.search(kana):
                errors.append(f"ja:{word}: invalid kana metadata '{kana}' (must contain Hiragana/Katakana)")
            if not romaji or _HAS_CJK_OR_KANA_RE.search(romaji):
                errors.append(f"ja:{word}: invalid romaji metadata '{romaji}' (must be Latin)")
        elif lang == "ko":
            if not _HAS_HANGUL_RE.search(word):
                errors.append(f"ko:{word}: word must contain Hangul")
            if not meta.get("romanization") or _HAS_HANGUL_RE.search(str(meta.get("romanization"))):
                errors.append(f"ko:{word}: invalid romanization metadata")
        elif lang in ("fr", "de", "es"):
            ipa = item["pronunciation"].strip()
            if not (ipa.startswith("/") and ipa.endswith("/")):
                errors.append(f"{lang}:{word}: IPA must be wrapped in /.../: {ipa}")

    for ex, cnt in examples_counter.items():
        if cnt > 1:
            errors.append(f"Six-language packs: duplicate example sentence ({cnt}x): {ex[:60]}")

    return {
        "valid": len(errors) == 0,
        "en_enrichment_count": len(EN_ENRICHMENT),
        "six_language_pack_total": sum(by_batch.values()),
        "by_batch": dict(by_batch),
        "by_lang_level": {f"{k[0]}:{k[1]}": v for k, v in sorted(by_lang_level.items())},
        "errors": errors,
        "warnings": warnings,
    }


def validate_db_vocabulary_corpus(db: Session) -> dict[str, Any]:
    """Run comprehensive structural, metadata, duplicate, and referential checks on the DB corpus."""
    entries = list(db.scalars(select(VocabularyEntry).order_by(VocabularyEntry.id)).all())

    errors: list[str] = []
    warnings: list[str] = []
    by_lang: dict[str, int] = defaultdict(int)
    by_lang_level: dict[tuple[str, str], int] = defaultdict(int)
    missing_counts = Counter()
    example_counter: Counter[str] = Counter()
    canonical_keys: Counter[str] = Counter()
    identities: Counter[tuple[str, str, str, str]] = Counter()
    bad_ja_kana = 0

    for e in entries:
        by_lang[e.language_code] += 1
        by_lang_level[(e.language_code, e.difficulty_level or "NONE")] += 1
        canonical_keys[e.canonical_key] += 1
        identities[(e.language_code, e.normalized_word, e.pos, e.sense_key)] += 1

        if e.language_code not in VALID_LANGUAGE_LEVELS:
            errors.append(f"Entry #{e.id}: invalid language_code '{e.language_code}'")
        elif e.difficulty_level and e.difficulty_level not in VALID_LANGUAGE_LEVELS[e.language_code]:
            errors.append(f"Entry #{e.id} ({e.language_code}:{e.word}): invalid level '{e.difficulty_level}'")

        if e.level_id is None:
            missing_counts["level_id"] += 1
            errors.append(f"Entry #{e.id} ({e.language_code}:{e.word}): missing level_id")
        if not (e.word or "").strip():
            missing_counts["word"] += 1
            errors.append(f"Entry #{e.id}: missing word")
        if not (e.meaning or "").strip():
            missing_counts["meaning"] += 1
            errors.append(f"Entry #{e.id}: missing meaning")
        if not (e.pos or "").strip():
            missing_counts["pos"] += 1
            errors.append(f"Entry #{e.id} ({e.language_code}:{e.word}): missing pos")
        if not (e.pronunciation or "").strip():
            missing_counts["pronunciation"] += 1
            errors.append(f"Entry #{e.id} ({e.language_code}:{e.word}): missing pronunciation")
        if not (e.example_sentence or "").strip():
            missing_counts["example_sentence"] += 1
            errors.append(f"Entry #{e.id} ({e.language_code}:{e.word}): missing example_sentence")
        if not (e.example_translation or "").strip():
            missing_counts["example_translation"] += 1
            errors.append(f"Entry #{e.id} ({e.language_code}:{e.word}): missing example_translation")

        for field_name, val in (
            ("word", e.word),
            ("meaning", e.meaning),
            ("example_sentence", e.example_sentence),
            ("example_translation", e.example_translation),
        ):
            if val and _PLACEHOLDER_RE.search(val):
                errors.append(f"Entry #{e.id}: placeholder in {field_name}")

        if (e.example_sentence or "").strip():
            ex_norm = e.example_sentence.strip().lower()
            example_counter[ex_norm] += 1
            if ex_norm == (e.example_translation or "").strip().lower():
                errors.append(f"Entry #{e.id}: example_sentence identical to example_translation")

        meta = e.language_metadata or {}
        if e.language_code == "ja":
            raw_kana = str(meta.get("kana") or "").strip()
            if raw_kana and not _HAS_KANA_RE.search(raw_kana):
                bad_ja_kana += 1
                errors.append(f"Entry #{e.id} (ja:{e.word}): Romaji inside meta.kana ('{raw_kana}')")

    dup_keys = [k for k, c in canonical_keys.items() if c > 1]
    dup_idents = [k for k, c in identities.items() if c > 1]
    if dup_keys:
        errors.append(f"Duplicate canonical_key count: {len(dup_keys)}")
    if dup_idents:
        errors.append(f"Duplicate identity count: {len(dup_idents)}")

    repeated_examples = [(ex, cnt) for ex, cnt in example_counter.items() if cnt > 1]
    if repeated_examples:
        for ex, cnt in repeated_examples:
            warnings.append(f"Repeated example ({cnt}x): {ex[:70]}")

    # Check lesson link integrity (orphans + cross-language links)
    orphan_links = int(
        db.scalar(
            text(
                "SELECT COUNT(*) FROM curriculum_lesson_vocabulary clv "
                "LEFT JOIN curriculum_lessons cl ON cl.id = clv.lesson_id "
                "LEFT JOIN vocabulary_entries ve ON ve.id = clv.vocabulary_id "
                "WHERE cl.id IS NULL OR ve.id IS NULL"
            )
        )
        or 0
    )
    cross_lang_links = int(
        db.scalar(
            select(func.count(CurriculumLessonVocabulary.id))
            .join(VocabularyEntry, VocabularyEntry.id == CurriculumLessonVocabulary.vocabulary_id)
            .join(CurriculumLesson, CurriculumLesson.id == CurriculumLessonVocabulary.lesson_id)
            .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
            .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
            .join(Curriculum, Curriculum.id == CurriculumModule.curriculum_id)
            .where(VocabularyEntry.language_code != Curriculum.language_code)
        )
        or 0
    )
    orphan_user_states = int(
        db.scalar(
            text(
                "SELECT COUNT(*) FROM user_vocabulary_states uvs "
                "LEFT JOIN users u ON u.id = uvs.user_id "
                "LEFT JOIN vocabulary_entries ve ON ve.id = uvs.vocabulary_id "
                "WHERE u.id IS NULL OR ve.id IS NULL"
            )
        )
        or 0
    )
    if orphan_links > 0:
        errors.append(f"Orphan lesson links: {orphan_links}")
    if cross_lang_links > 0:
        errors.append(f"Cross-language lesson links: {cross_lang_links}")
    if orphan_user_states > 0:
        errors.append(f"Orphan user vocabulary states: {orphan_user_states}")

    total_links = int(db.scalar(select(func.count(CurriculumLessonVocabulary.id))) or 0)
    total_user_states = int(db.scalar(select(func.count(UserVocabularyState.vocabulary_id))) or 0)

    return {
        "valid": len(errors) == 0,
        "total_entries": len(entries),
        "total_lesson_links": total_links,
        "total_user_states": total_user_states,
        "by_language": dict(sorted(by_lang.items())),
        "by_lang_level": {f"{k[0]}:{k[1]}": v for k, v in sorted(by_lang_level.items())},
        "missing_counts": dict(missing_counts),
        "bad_ja_kana": bad_ja_kana,
        "duplicate_canonical_keys": len(dup_keys),
        "duplicate_identities": len(dup_idents),
        "orphan_lesson_links": orphan_links,
        "cross_language_lesson_links": cross_lang_links,
        "orphan_user_states": orphan_user_states,
        "repeated_examples_count": len(repeated_examples),
        "errors": errors,
        "warnings": warnings,
    }
