"""Safe, idempotent, deterministic vocabulary data migration for BEARLINGO Part 25A.

Migrates existing vocabulary from all legacy sources into the unified normalized schema:
  1. Embedded `curriculum_lessons.content["vocabulary"]` (all 7 languages x 41 levels)
  2. Embedded `curriculum_lessons.content["reading"]["key_vocabulary"]` (role="reading_highlight")
  3. Hardcoded legacy `app.services.content.COURSES` (35 entries, preserving `legacy_word_id`)
  4. Legacy `cms_vocabularies` table (preserving `legacy_cms_id` when rows exist)
  5. Legacy `word_states` -> `user_vocabulary_states` (preserving favorites, SRS intervals, and progress)

Guarantees:
  - Protected by transaction-scoped PostgreSQL advisory lock (`pg_advisory_xact_lock`).
  - Zero duplicate canonical records and zero duplicate lesson-vocabulary links on repeated runs.
  - Never overwrites entries marked `is_manually_edited = True`.
  - Never overwrites existing `user_vocabulary_states` rows.
  - Never deletes legacy tables or columns (`word_states`, `cms_vocabularies`, lesson JSONB remain intact).
  - Explicitly reports any unmappable legacy `word_states` rows instead of fabricating mappings.
"""

from __future__ import annotations

from decimal import Decimal
import re
from typing import Any
import unicodedata

from sqlalchemy import func, select, text
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.orm import Session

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
from app.models.user import now
from app.models.vocabulary import (
    CurriculumLessonVocabulary,
    UserVocabularyState,
    VocabularyEntry,
)
from app.services.content import COURSES

_VOCAB_MIGRATION_LOCK_KEY = 814003
_LEGACY_BOX_INTERVALS = (0, 1, 3, 7, 14, 30)

_POS_MAP = {
    "danh từ": "noun",
    "danh tu": "noun",
    "n": "noun",
    "n.": "noun",
    "noun": "noun",
    "động từ": "verb",
    "dong tu": "verb",
    "v": "verb",
    "v.": "verb",
    "verb": "verb",
    "tính từ": "adjective",
    "tinh tu": "adjective",
    "adj": "adjective",
    "adj.": "adjective",
    "adjective": "adjective",
    "trạng từ": "adverb",
    "trang tu": "adverb",
    "adv": "adverb",
    "adv.": "adverb",
    "adverb": "adverb",
    "cụm từ": "phrase",
    "cum tu": "phrase",
    "phrase": "phrase",
    "idiom": "idiom",
    "thành ngữ": "idiom",
    "liên từ": "conjunction",
    "conj": "conjunction",
    "conjunction": "conjunction",
    "giới từ": "preposition",
    "prep": "preposition",
    "preposition": "preposition",
    "đại từ": "pronoun",
    "pron": "pronoun",
    "pronoun": "pronoun",
    "thán từ": "interjection",
    "interjection": "interjection",
    "cấu trúc": "expression",
    "ngữ pháp": "expression",
    "expression": "expression",
    "trợ từ": "particle",
    "particle": "particle",
}

_LEVEL_RANK_MAP = {
    "A1": 1, "A2": 2, "B1": 3, "B2": 4, "C1": 5, "C2": 6,
    "HSK 1": 1, "HSK 2": 2, "HSK 3": 3, "HSK 4": 4, "HSK 5": 5, "HSK 6": 6,
    "N5": 1, "N4": 2, "N3": 3, "N2": 4, "N1": 5,
    "TOPIK 1": 1, "TOPIK 2": 2, "TOPIK 3": 3, "TOPIK 4": 4, "TOPIK 5": 5, "TOPIK 6": 6,
}

_JA_PAREN_RE = re.compile(r"^([^\(（]+?)\s*[\(（]([^\)）]+)[\)）]\s*$")
_HAS_KANJI_RE = re.compile(r"[\u4e00-\u9fff]")
_HAS_KANA_RE = re.compile(r"[\u3040-\u30ff]")


def _acquire_vocab_lock(db: Session) -> None:
    bind = db.get_bind()
    if bind is not None and bind.dialect.name == "postgresql":
        db.execute(text("SELECT pg_advisory_xact_lock(:k)"), {"k": _VOCAB_MIGRATION_LOCK_KEY})


def normalize_word(word: str) -> str:
    """Canonical Unicode NFC, lowercased, whitespace-collapsed lexical form."""
    cleaned = unicodedata.normalize("NFC", (word or "")).strip().lower()
    return " ".join(cleaned.split())[:160]


def ascii_fold(text_val: str) -> str:
    """Strip combining diacritics for accent-insensitive Latin/Vietnamese/Pinyin search."""
    decomposed = unicodedata.normalize("NFKD", (text_val or "").lower())
    folded = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return " ".join(folded.replace("đ", "d").split())


def build_search_text(word: str, pronunciation: str, phonetic: str, meaning: str) -> str:
    parts: list[str] = []
    for raw in (word, pronunciation, phonetic, meaning):
        val = " ".join(unicodedata.normalize("NFC", (raw or "")).strip().lower().split())
        if val and val not in parts:
            parts.append(val)
        folded = ascii_fold(val)
        if folded and folded not in parts:
            parts.append(folded)
    return " | ".join(parts)[:360]


def normalize_pos(pos: str) -> str:
    raw = " ".join(unicodedata.normalize("NFC", (pos or "")).strip().lower().split())
    if not raw:
        return ""
    if raw in _POS_MAP:
        return _POS_MAP[raw]
    # Handle slash-separated POS like "v./n." or "noun / verb"
    first = re.split(r"[/,;]", raw)[0].strip()
    if first in _POS_MAP:
        return _POS_MAP[first]
    return raw[:48]


def level_rank_from_code(level_code: str, fallback_sort: int | None = None) -> int:
    key = " ".join((level_code or "").strip().upper().split())
    if key in _LEVEL_RANK_MAP:
        return _LEVEL_RANK_MAP[key]
    if fallback_sort is not None and 1 <= fallback_sort <= 10:
        return int(fallback_sort)
    return 1


def build_canonical_key(language_code: str, normalized_word_val: str, pos_val: str, sense_key: str = "s1") -> str:
    pos_part = pos_val or "any"
    return f"{language_code}:{normalized_word_val}:{pos_part}:{sense_key}"[:220]


def extract_language_metadata(
    language_code: str,
    word: str,
    reading: str,
    extra: dict[str, Any] | None = None,
) -> tuple[str, str, dict[str, Any]]:
    """Split pronunciation, phonetic transcription, and structured language-specific metadata."""
    extra = extra or {}
    lang = (language_code or "en").strip().lower()
    raw_reading = (reading or "").strip()[:160]
    meta: dict[str, Any] = {}

    if lang == "zh":
        pronunciation = raw_reading
        phonetic = raw_reading
        meta["simplified"] = word
        if raw_reading:
            meta["pinyin"] = raw_reading
        if extra.get("traditional"):
            meta["traditional"] = str(extra["traditional"]).strip()
    elif lang == "ja":
        kana = ""
        romaji = ""
        m = _JA_PAREN_RE.match(raw_reading)
        if m:
            left = m.group(1).strip()
            right = m.group(2).strip()
            if _HAS_KANA_RE.search(left):
                kana = left
                romaji = right
            else:
                romaji = left
                kana = right if _HAS_KANA_RE.search(right) else ""
        elif raw_reading:
            if _HAS_KANA_RE.search(raw_reading):
                kana = raw_reading
            else:
                romaji = raw_reading
        pronunciation = (kana or romaji or raw_reading)[:160]
        phonetic = (romaji or kana or raw_reading)[:160]
        if _HAS_KANJI_RE.search(word):
            meta["kanji"] = word
        if kana:
            meta["kana"] = kana
        if romaji:
            meta["romaji"] = romaji
        if raw_reading:
            meta["reading_raw"] = raw_reading
    elif lang == "ko":
        pronunciation = raw_reading
        phonetic = raw_reading
        meta["hangul"] = word
        if raw_reading:
            meta["romanization"] = raw_reading
    else:
        # CEFR Latin-script languages: en, fr, de, es
        pronunciation = raw_reading
        phonetic = raw_reading
        if raw_reading:
            meta["ipa"] = raw_reading

    for key in ("context", "common_mistake", "confusable_with", "note", "gender", "article", "register"):
        val = extra.get(key)
        if isinstance(val, str) and val.strip():
            meta[key] = val.strip()

    return pronunciation, phonetic, meta


def _should_split_homograph(existing: VocabularyEntry, new_phonetic: str, new_meaning: str) -> bool:
    """Only split into a distinct sense_key when phonetic differs AND meaning tokens have zero overlap."""
    ex_ph = ascii_fold(existing.phonetic)
    nw_ph = ascii_fold(new_phonetic)
    if not ex_ph or not nw_ph or ex_ph == nw_ph:
        return False
    ex_tokens = {t for t in re.split(r"[\s,;()/·]+", ascii_fold(existing.meaning)) if len(t) > 1}
    nw_tokens = {t for t in re.split(r"[\s,;()/·]+", ascii_fold(new_meaning)) if len(t) > 1}
    if not ex_tokens or not nw_tokens:
        return False
    return ex_tokens.isdisjoint(nw_tokens)


def _upsert_canonical_entry(
    db: Session,
    *,
    language_code: str,
    level_id: int | None,
    difficulty_level: str,
    difficulty_rank: int,
    word: str,
    meaning: str,
    pos: str,
    reading: str,
    example_sentence: str,
    example_translation: str,
    collocations: list[str],
    extra_meta: dict[str, Any],
    topic: str,
    source_type: str,
    legacy_word_id: str | None = None,
    legacy_cms_id: int | None = None,
    status: str = "published",
    cache: dict[tuple[str, str, str], list[VocabularyEntry]],
    stats: dict[str, int],
) -> VocabularyEntry | None:
    clean_word = unicodedata.normalize("NFC", (word or "")).strip()[:160]
    clean_meaning = unicodedata.normalize("NFC", (meaning or "")).strip()[:320]
    if not clean_word or not clean_meaning:
        stats["skipped_malformed"] += 1
        return None

    norm_w = normalize_word(clean_word)
    norm_p = normalize_pos(pos)
    pronunciation, phonetic, lang_meta = extract_language_metadata(language_code, clean_word, reading, extra_meta)
    clean_collocations = [str(c).strip() for c in (collocations or []) if isinstance(c, str) and str(c).strip()]
    search_val = build_search_text(clean_word, pronunciation, phonetic, clean_meaning)

    # 1. Look up existing entries for (language_code, normalized_word, pos) or fallback same word with empty pos
    bucket_key = (language_code, norm_w, norm_p)
    candidates = cache.get(bucket_key, [])
    if not candidates and not norm_p:
        # Reading highlights lack POS; match any existing canonical entry of the same word in this language
        for (lc, nw, _p), entries in cache.items():
            if lc == language_code and nw == norm_w and entries:
                candidates = entries
                break

    matched: VocabularyEntry | None = None
    for cand in candidates:
        if not _should_split_homograph(cand, phonetic, clean_meaning):
            matched = cand
            break

    ts = now()
    if matched is not None:
        stats["entries_reused"] += 1
        # Preserve legacy links even if manually edited
        if legacy_word_id and not matched.legacy_word_id:
            matched.legacy_word_id = legacy_word_id
        if legacy_cms_id and not matched.legacy_cms_id:
            matched.legacy_cms_id = legacy_cms_id

        # Respect manual edits policy: never overwrite manually edited content fields
        if not matched.is_manually_edited:
            changed = False
            if not matched.pronunciation and pronunciation:
                matched.pronunciation = pronunciation
                changed = True
            if not matched.phonetic and phonetic:
                matched.phonetic = phonetic
                changed = True
            if not matched.example_sentence and example_sentence:
                matched.example_sentence = example_sentence.strip()
                changed = True
            if not matched.example_translation and example_translation:
                matched.example_translation = example_translation.strip()
                changed = True
            if clean_collocations and not matched.collocations:
                matched.collocations = clean_collocations
                changed = True
            if lang_meta:
                merged_meta = dict(matched.language_metadata or {})
                before_len = len(merged_meta)
                for mk, mv in lang_meta.items():
                    if mk not in merged_meta or not merged_meta[mk]:
                        merged_meta[mk] = mv
                if len(merged_meta) != before_len or merged_meta != (matched.language_metadata or {}):
                    matched.language_metadata = merged_meta
                    changed = True
            if level_id is not None and matched.level_id is None:
                matched.level_id = level_id
                matched.difficulty_level = difficulty_level or matched.difficulty_level
                matched.difficulty_rank = difficulty_rank
                changed = True
            elif level_id is not None and difficulty_rank < matched.difficulty_rank:
                # Keep lowest proficiency level as the canonical home level so beginners see appropriate words
                matched.level_id = level_id
                matched.difficulty_level = difficulty_level
                matched.difficulty_rank = difficulty_rank
                changed = True
            if not matched.topic and topic:
                matched.topic = topic[:120]
                changed = True
            if changed:
                matched.search_text = build_search_text(
                    matched.word, matched.pronunciation, matched.phonetic, matched.meaning
                )
                matched.updated_at = ts
                stats["entries_enriched"] += 1
        return matched

    # Allocate next sense_key if another homograph exists under the same (lang, norm_word, pos)
    existing_senses = {e.sense_key for e in cache.get(bucket_key, [])}
    sense_idx = 1
    while f"s{sense_idx}" in existing_senses:
        sense_idx += 1
    sense_key = f"s{sense_idx}"
    canonical_key = build_canonical_key(language_code, norm_w, norm_p, sense_key)

    entry = VocabularyEntry(
        language_code=language_code,
        level_id=level_id,
        canonical_key=canonical_key,
        word=clean_word,
        normalized_word=norm_w,
        search_text=search_val,
        meaning=clean_meaning,
        pos=norm_p,
        sense_key=sense_key,
        pronunciation=pronunciation,
        phonetic=phonetic,
        example_sentence=(example_sentence or "").strip(),
        example_translation=(example_translation or "").strip(),
        collocations=clean_collocations,
        language_metadata=lang_meta,
        difficulty_level=(difficulty_level or "")[:24],
        difficulty_rank=max(1, min(10, difficulty_rank)),
        topic=(topic or "")[:120],
        source_type=source_type,
        legacy_word_id=legacy_word_id,
        legacy_cms_id=legacy_cms_id,
        is_manually_edited=False,
        status=status if status in ("draft", "review", "published", "archived") else "published",
        created_at=ts,
        updated_at=ts,
    )
    db.add(entry)
    db.flush()
    cache.setdefault(bucket_key, []).append(entry)
    stats["entries_created"] += 1
    return entry


def migrate_existing_vocabulary(
    db: Session,
    *,
    commit: bool = True,
    include_reading_highlights: bool = True,
) -> dict[str, Any]:
    """Idempotently migrate all legacy vocabulary sources and user states into the unified core."""
    if commit:
        _acquire_vocab_lock(db)

    stats: dict[str, Any] = {
        "entries_before": int(db.scalar(select(func.count(VocabularyEntry.id))) or 0),
        "lesson_links_before": int(db.scalar(select(func.count(CurriculumLessonVocabulary.id))) or 0),
        "user_states_before": int(db.scalar(select(func.count(UserVocabularyState.vocabulary_id))) or 0),
        "entries_created": 0,
        "entries_reused": 0,
        "entries_enriched": 0,
        "lesson_links_created": 0,
        "lesson_links_skipped_existing": 0,
        "legacy_content_processed": 0,
        "cms_vocab_processed": 0,
        "user_states_migrated": 0,
        "user_states_skipped_existing": 0,
        "favorites_preserved": 0,
        "skipped_malformed": 0,
        "unmapped_word_states": [],
    }

    valid_languages = set(db.scalars(select(Language.code)).all())
    if not valid_languages:
        # Languages must be seeded before vocabulary migration can attach FKs
        return stats

    level_by_lang_code: dict[tuple[str, str], ProficiencyLevel] = {}
    for lv in db.scalars(select(ProficiencyLevel)).all():
        level_by_lang_code[(lv.language_code, lv.code.upper())] = lv

    # Pre-load existing canonical entries and lesson links into memory (zero N+1 queries)
    cache: dict[tuple[str, str, str], list[VocabularyEntry]] = {}
    for entry in db.scalars(select(VocabularyEntry).order_by(VocabularyEntry.id)).all():
        cache.setdefault((entry.language_code, entry.normalized_word, entry.pos), []).append(entry)

    existing_links: set[tuple[int, int]] = set(
        db.execute(select(CurriculumLessonVocabulary.lesson_id, CurriculumLessonVocabulary.vocabulary_id)).all()
    )

    ts = now()

    # ------------------------------------------------------------------
    # 1. Curriculum lessons embedded JSONB (`vocabulary` + `reading.key_vocabulary`)
    # ------------------------------------------------------------------
    lesson_rows = db.execute(
        select(
            CurriculumLesson,
            Curriculum.language_code,
            ProficiencyLevel.id.label("level_id"),
            ProficiencyLevel.code.label("level_code"),
            ProficiencyLevel.sort_order.label("level_sort"),
            CurriculumModule.title.label("module_title"),
        )
        .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
        .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
        .join(Curriculum, Curriculum.id == CurriculumModule.curriculum_id)
        .join(ProficiencyLevel, ProficiencyLevel.id == Curriculum.level_id)
        .order_by(
            Curriculum.language_code,
            ProficiencyLevel.sort_order,
            CurriculumModule.sort_order,
            CurriculumUnit.sort_order,
            CurriculumLesson.sort_order,
            CurriculumLesson.id,
        )
    ).all()

    for lesson, lang_code, level_id, level_code, level_sort, module_title in lesson_rows:
        if lang_code not in valid_languages:
            continue
        content = lesson.content if isinstance(lesson.content, dict) else {}
        rank = level_rank_from_code(level_code, level_sort)
        order_cursor = 0

        vocab_list = content.get("vocabulary")
        if isinstance(vocab_list, list):
            for item in vocab_list:
                if not isinstance(item, dict):
                    stats["skipped_malformed"] += 1
                    continue
                order_cursor += 1
                entry = _upsert_canonical_entry(
                    db,
                    language_code=lang_code,
                    level_id=level_id,
                    difficulty_level=level_code,
                    difficulty_rank=rank,
                    word=str(item.get("word") or ""),
                    meaning=str(item.get("meaning") or ""),
                    pos=str(item.get("pos") or ""),
                    reading=str(item.get("reading") or item.get("phonetic") or ""),
                    example_sentence=str(item.get("example") or ""),
                    example_translation=str(item.get("example_vi") or ""),
                    collocations=item.get("collocations") if isinstance(item.get("collocations"), list) else [],
                    extra_meta=item,
                    topic=module_title or "",
                    source_type="curriculum",
                    status=lesson.status,
                    cache=cache,
                    stats=stats,
                )
                if entry is None:
                    continue
                pair = (lesson.id, entry.id)
                if pair in existing_links:
                    stats["lesson_links_skipped_existing"] += 1
                else:
                    db.add(
                        CurriculumLessonVocabulary(
                            lesson_id=lesson.id,
                            vocabulary_id=entry.id,
                            teaching_order=order_cursor,
                            role="required",
                            context_note=str(item.get("context") or "").strip(),
                            created_at=ts,
                        )
                    )
                    existing_links.add(pair)
                    stats["lesson_links_created"] += 1

        if include_reading_highlights:
            reading_block = content.get("reading")
            kv_list = reading_block.get("key_vocabulary") if isinstance(reading_block, dict) else None
            if isinstance(kv_list, list):
                for kv in kv_list:
                    if not isinstance(kv, dict):
                        stats["skipped_malformed"] += 1
                        continue
                    order_cursor += 1
                    entry = _upsert_canonical_entry(
                        db,
                        language_code=lang_code,
                        level_id=level_id,
                        difficulty_level=level_code,
                        difficulty_rank=rank,
                        word=str(kv.get("word") or ""),
                        meaning=str(kv.get("meaning") or ""),
                        pos=str(kv.get("pos") or ""),
                        reading=str(kv.get("reading") or ""),
                        example_sentence=str(kv.get("example") or ""),
                        example_translation=str(kv.get("example_vi") or ""),
                        collocations=[],
                        extra_meta=kv,
                        topic=module_title or "",
                        source_type="curriculum",
                        status=lesson.status,
                        cache=cache,
                        stats=stats,
                    )
                    if entry is None:
                        continue
                    pair = (lesson.id, entry.id)
                    if pair in existing_links:
                        stats["lesson_links_skipped_existing"] += 1
                    else:
                        db.add(
                            CurriculumLessonVocabulary(
                                lesson_id=lesson.id,
                                vocabulary_id=entry.id,
                                teaching_order=order_cursor,
                                role="reading_highlight",
                                context_note="Từ vựng nổi bật trong bài đọc",
                                created_at=ts,
                            )
                        )
                        existing_links.add(pair)
                        stats["lesson_links_created"] += 1

    # ------------------------------------------------------------------
    # 2. Legacy hardcoded `app.services.content.COURSES` (35 entries)
    # ------------------------------------------------------------------
    for (lang_code, _framework, level_code), course_data in COURSES.items():
        if lang_code not in valid_languages:
            continue
        lv_obj = level_by_lang_code.get((lang_code, level_code.upper()))
        rank = level_rank_from_code(level_code, lv_obj.sort_order if lv_obj else None)
        topic = str(course_data.get("topic") or "")
        for tup in course_data.get("words", []):
            if len(tup) < 4:
                stats["skipped_malformed"] += 1
                continue
            word, reading, pos, meaning = tup[0], tup[1], tup[2], tup[3]
            example = tup[4] if len(tup) > 4 else ""
            example_vi = tup[5] if len(tup) > 5 else ""
            note = tup[6] if len(tup) > 6 else ""
            legacy_wid = f"{lang_code}:{word}"
            _upsert_canonical_entry(
                db,
                language_code=lang_code,
                level_id=lv_obj.id if lv_obj else None,
                difficulty_level=level_code,
                difficulty_rank=rank,
                word=word,
                meaning=meaning,
                pos=pos,
                reading=reading,
                example_sentence=example,
                example_translation=example_vi,
                collocations=[],
                extra_meta={"note": note} if note else {},
                topic=topic,
                source_type="legacy_content",
                legacy_word_id=legacy_wid,
                status="published",
                cache=cache,
                stats=stats,
            )
            stats["legacy_content_processed"] += 1

    # ------------------------------------------------------------------
    # 3. Legacy `cms_vocabularies` (if any rows exist)
    # ------------------------------------------------------------------
    for cms in db.scalars(select(CMSVocabulary).order_by(CMSVocabulary.id)).all():
        lang_code = (cms.language or "en").strip().lower()
        if lang_code not in valid_languages:
            stats["skipped_malformed"] += 1
            continue
        lv_obj = level_by_lang_code.get((lang_code, (cms.cefr_level or "A1").strip().upper()))
        rank = level_rank_from_code(cms.cefr_level or "A1", lv_obj.sort_order if lv_obj else None)
        _upsert_canonical_entry(
            db,
            language_code=lang_code,
            level_id=lv_obj.id if lv_obj else None,
            difficulty_level=cms.cefr_level or "A1",
            difficulty_rank=rank,
            word=cms.word,
            meaning=cms.meaning,
            pos=cms.pos or "",
            reading=cms.reading or "",
            example_sentence=cms.example or "",
            example_translation=cms.example_vi or "",
            collocations=[],
            extra_meta={"note": cms.note} if cms.note else {},
            topic=cms.topic or "",
            source_type="cms",
            legacy_cms_id=cms.id,
            status=cms.status or "draft",
            cache=cache,
            stats=stats,
        )
        stats["cms_vocab_processed"] += 1

    db.flush()

    # ------------------------------------------------------------------
    # 4. Legacy `word_states` -> `user_vocabulary_states` (lossless, non-overwriting)
    # ------------------------------------------------------------------
    by_legacy_id: dict[str, VocabularyEntry] = {}
    by_lang_word: dict[tuple[str, str], VocabularyEntry] = {}
    for entries in cache.values():
        for e in entries:
            if e.legacy_word_id:
                by_legacy_id[e.legacy_word_id] = e
            by_lang_word.setdefault((e.language_code, e.normalized_word), e)

    existing_user_states: set[tuple[int, int]] = set(
        db.execute(select(UserVocabularyState.user_id, UserVocabularyState.vocabulary_id)).all()
    )

    for ws in db.scalars(select(WordState)).all():
        target = by_legacy_id.get(ws.word_id)
        if target is None and ":" in ws.word_id:
            w_lang, w_word = ws.word_id.split(":", 1)
            target = by_lang_word.get((w_lang.strip().lower(), normalize_word(w_word)))
        if target is None:
            stats["unmapped_word_states"].append({"user_id": ws.user_id, "word_id": ws.word_id})
            continue

        pair = (ws.user_id, target.id)
        if pair in existing_user_states:
            stats["user_states_skipped_existing"] += 1
            continue

        box = max(0, min(5, int(ws.box or 0)))
        interval_days = _LEGACY_BOX_INTERVALS[box]
        if box >= 4:
            l_status = "mastered"
        elif box >= 2:
            l_status = "reviewing"
        elif ws.due_at is not None or box >= 1:
            l_status = "learning"
        else:
            l_status = "new"
        mastery = min(100, box * 20)

        stmt = (
            pg_insert(UserVocabularyState)
            .values(
                user_id=ws.user_id,
                vocabulary_id=target.id,
                is_favorite=bool(ws.favorite),
                learning_status=l_status,
                mastery_score=mastery,
                review_interval_days=interval_days,
                ease_factor=Decimal("2.50"),
                next_review_at=ws.due_at,
                last_reviewed_at=ts if ws.due_at is not None else None,
                correct_count=box,
                incorrect_count=0,
                consecutive_correct=box,
                created_at=ts,
                updated_at=ts,
            )
            .on_conflict_do_nothing(index_elements=["user_id", "vocabulary_id"])
        )
        db.execute(stmt)
        existing_user_states.add(pair)
        stats["user_states_migrated"] += 1
        if ws.favorite:
            stats["favorites_preserved"] += 1

    # Part 27: Enrich incomplete English entries, repair JA metadata, and upsert 6-language packs idempotently
    from app.services.vocabulary_packs import sync_part27_master_vocabulary

    part27_stats = sync_part27_master_vocabulary(db, commit=False)
    stats["part27"] = part27_stats

    if commit:
        db.commit()
    else:
        db.flush()

    stats["entries_after"] = int(db.scalar(select(func.count(VocabularyEntry.id))) or 0)
    stats["lesson_links_after"] = int(db.scalar(select(func.count(CurriculumLessonVocabulary.id))) or 0)
    stats["user_states_after"] = int(db.scalar(select(func.count(UserVocabularyState.vocabulary_id))) or 0)
    return stats


def verify_vocabulary_migration(db: Session) -> dict[str, Any]:
    """Read-only integrity report verifying counts, uniqueness, orphans, and progress mapping."""
    total_entries = int(db.scalar(select(func.count(VocabularyEntry.id))) or 0)
    unique_keys = int(db.scalar(select(func.count(func.distinct(VocabularyEntry.canonical_key)))) or 0)
    total_links = int(db.scalar(select(func.count(CurriculumLessonVocabulary.id))) or 0)
    total_user_states = int(db.scalar(select(func.count(UserVocabularyState.vocabulary_id))) or 0)
    total_favorites = int(
        db.scalar(
            select(func.count(UserVocabularyState.vocabulary_id)).where(UserVocabularyState.is_favorite.is_(True))
        )
        or 0
    )
    legacy_word_states = int(db.scalar(select(func.count(WordState.word_id))) or 0)
    legacy_favorites = int(
        db.scalar(select(func.count(WordState.word_id)).where(WordState.favorite.is_(True))) or 0
    )

    orphan_lesson_links = int(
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
    duplicate_identities = int(
        db.scalar(
            text(
                "SELECT COUNT(*) FROM ("
                "  SELECT language_code, normalized_word, pos, sense_key "
                "  FROM vocabulary_entries "
                "  GROUP BY language_code, normalized_word, pos, sense_key "
                "  HAVING COUNT(*) > 1"
                ") t"
            )
        )
        or 0
    )
    by_language = dict(
        db.execute(
            select(VocabularyEntry.language_code, func.count(VocabularyEntry.id))
            .group_by(VocabularyEntry.language_code)
            .order_by(VocabularyEntry.language_code)
        ).all()
    )
    by_source = dict(
        db.execute(
            select(VocabularyEntry.source_type, func.count(VocabularyEntry.id))
            .group_by(VocabularyEntry.source_type)
        ).all()
    )
    shared_across_lessons = int(
        db.scalar(
            text(
                "SELECT COUNT(*) FROM ("
                "  SELECT vocabulary_id FROM curriculum_lesson_vocabulary "
                "  GROUP BY vocabulary_id HAVING COUNT(*) > 1"
                ") s"
            )
        )
        or 0
    )

    return {
        "total_entries": total_entries,
        "unique_canonical_keys": unique_keys,
        "total_lesson_links": total_links,
        "shared_across_multiple_lessons": shared_across_lessons,
        "total_user_states": total_user_states,
        "total_favorites": total_favorites,
        "legacy_word_states": legacy_word_states,
        "legacy_favorites": legacy_favorites,
        "orphan_lesson_links": orphan_lesson_links,
        "orphan_user_states": orphan_user_states,
        "duplicate_identities": duplicate_identities,
        "by_language": by_language,
        "by_source": by_source,
        "integrity_ok": (
            total_entries == unique_keys
            and orphan_lesson_links == 0
            and orphan_user_states == 0
            and duplicate_identities == 0
        ),
    }
