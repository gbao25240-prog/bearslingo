"""Unified multilingual vocabulary services, deterministic SM-2 SRS engine, and AI Tutor bridge."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
from decimal import Decimal
from typing import Any, Literal

from fastapi import HTTPException
from sqlalchemy import func, or_, select
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.orm import Session

from app.models.curriculum import (
    Curriculum,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
    Language,
    ProficiencyLevel,
)
from app.models.study import Activity
from app.models.user import now
from app.models.vocabulary import (
    CurriculumLessonVocabulary,
    UserVocabularyState,
    VocabularyEntry,
)
from app.services.gamification import record_learning_event
from app.services.vocabulary_migration import (
    ascii_fold,
    build_canonical_key,
    build_search_text,
    extract_language_metadata,
    level_rank_from_code,
    normalize_pos,
    normalize_word,
)

ReviewRating = Literal["again", "hard", "good", "easy"]

_MIN_EASE = Decimal("1.30")
_MAX_EASE = Decimal("3.50")
_DEFAULT_EASE = Decimal("2.50")
_MAX_INTERVAL_DAYS = 365


def _as_utc(dt: datetime | None) -> datetime | None:
    if dt is None:
        return None
    return dt if dt.tzinfo is not None else dt.replace(tzinfo=timezone.utc)


def _clamp_ease(val: Decimal) -> Decimal:
    return max(_MIN_EASE, min(_MAX_EASE, val.quantize(Decimal("0.01"))))


def _escape_like(val: str) -> str:
    return val.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


def apply_srs_review(
    state: UserVocabularyState,
    rating: ReviewRating,
    moment: datetime | None = None,
) -> UserVocabularyState:
    """Deterministic simplified SM-2 SRS update.

    Rules:
      - again: lapse -> reset consecutive_correct=0, interval=0 (due in 10m), ease -= 0.20, mastery -= 25
      - hard:  pass  -> consecutive_correct += 1, interval = 1 or round(interval * 1.2), ease -= 0.15, mastery += 10
      - good:  pass  -> consecutive_correct += 1, interval = 1 -> 6 -> round(interval * ease), ease unchanged, mastery += 20
      - easy:  pass  -> consecutive_correct += 1, interval = 4 -> 10 -> round(interval * ease * 1.3), ease += 0.15, mastery += 30
    """
    ts = _as_utc(moment) or now()
    ease = Decimal(str(state.ease_factor if state.ease_factor is not None else _DEFAULT_EASE))
    interval = int(state.review_interval_days or 0)
    consec = int(state.consecutive_correct or 0)
    mastery = int(state.mastery_score or 0)

    if rating == "again":
        state.incorrect_count = int(state.incorrect_count or 0) + 1
        consec = 0
        ease = _clamp_ease(ease - Decimal("0.20"))
        interval = 0
        next_due = ts + timedelta(minutes=10)
        status = "learning"
        mastery = max(0, mastery - 25)
    elif rating == "hard":
        state.correct_count = int(state.correct_count or 0) + 1
        consec += 1
        ease = _clamp_ease(ease - Decimal("0.15"))
        interval = 1 if interval <= 1 else min(_MAX_INTERVAL_DAYS, max(2, round(interval * 1.2)))
        next_due = ts + timedelta(days=interval)
        status = "learning" if consec < 2 else "reviewing"
        mastery = min(100, mastery + 10)
    elif rating == "good":
        state.correct_count = int(state.correct_count or 0) + 1
        consec += 1
        ease = _clamp_ease(ease)
        if consec == 1:
            interval = 1
        elif consec == 2:
            interval = 6
        else:
            interval = min(_MAX_INTERVAL_DAYS, max(interval + 1, round(interval * float(ease))))
        next_due = ts + timedelta(days=interval)
        if consec >= 4 and interval >= 21:
            status = "mastered"
        elif consec >= 2:
            status = "reviewing"
        else:
            status = "learning"
        mastery = min(100, mastery + 20)
    else:  # easy
        state.correct_count = int(state.correct_count or 0) + 1
        consec += 1
        ease = _clamp_ease(ease + Decimal("0.15"))
        if consec == 1:
            interval = 4
        elif consec == 2:
            interval = 10
        else:
            interval = min(_MAX_INTERVAL_DAYS, max(interval + 2, round(interval * float(ease) * 1.3)))
        next_due = ts + timedelta(days=interval)
        status = "mastered" if (consec >= 3 and interval >= 14) else "reviewing"
        mastery = min(100, mastery + 30)

    state.ease_factor = ease
    state.review_interval_days = interval
    state.consecutive_correct = consec
    state.learning_status = status
    state.mastery_score = mastery
    state.last_reviewed_at = ts
    state.next_review_at = next_due
    state.updated_at = ts
    return state


def serialize_user_state(state: UserVocabularyState | None, moment: datetime | None = None) -> dict[str, Any]:
    """Serialize user vocabulary progress without exposing internal SRS parameters (ease_factor)."""
    ts = _as_utc(moment) or now()
    if state is None:
        return {
            "is_favorite": False,
            "learning_status": "new",
            "mastery_score": 0,
            "review_interval_days": 0,
            "next_review_at": None,
            "last_reviewed_at": None,
            "correct_count": 0,
            "incorrect_count": 0,
            "consecutive_correct": 0,
            "is_due": False,
        }
    due_at = _as_utc(state.next_review_at)
    return {
        "is_favorite": bool(state.is_favorite),
        "learning_status": state.learning_status,
        "mastery_score": int(state.mastery_score),
        "review_interval_days": int(state.review_interval_days),
        "next_review_at": due_at.isoformat() if due_at else None,
        "last_reviewed_at": _as_utc(state.last_reviewed_at).isoformat() if state.last_reviewed_at else None,
        "correct_count": int(state.correct_count),
        "incorrect_count": int(state.incorrect_count),
        "consecutive_correct": int(state.consecutive_correct),
        "is_due": bool(due_at is not None and due_at <= ts),
    }


def serialize_vocabulary_entry(
    entry: VocabularyEntry,
    *,
    state: UserVocabularyState | None = None,
    lesson_link: CurriculumLessonVocabulary | None = None,
    related_lessons: list[dict[str, Any]] | None = None,
    moment: datetime | None = None,
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "id": entry.id,
        "canonical_key": entry.canonical_key,
        "language_code": entry.language_code,
        "level_id": entry.level_id,
        "difficulty_level": entry.difficulty_level,
        "difficulty_rank": entry.difficulty_rank,
        "word": entry.word,
        "normalized_word": entry.normalized_word,
        "meaning": entry.meaning,
        "pos": entry.pos,
        "sense_key": entry.sense_key,
        "pronunciation": entry.pronunciation,
        "phonetic": entry.phonetic,
        "example_sentence": entry.example_sentence,
        "example_translation": entry.example_translation,
        "collocations": list(entry.collocations or []),
        "language_metadata": dict(entry.language_metadata or {}),
        "topic": entry.topic,
        "source_type": entry.source_type,
        "status": entry.status,
        "user_state": serialize_user_state(state, moment=moment),
        "created_at": _as_utc(entry.created_at).isoformat() if entry.created_at else None,
        "updated_at": _as_utc(entry.updated_at).isoformat() if entry.updated_at else None,
    }
    if lesson_link is not None:
        payload["lesson_context"] = {
            "link_id": lesson_link.id,
            "lesson_id": lesson_link.lesson_id,
            "teaching_order": lesson_link.teaching_order,
            "role": lesson_link.role,
            "context_note": lesson_link.context_note,
        }
    if related_lessons is not None:
        payload["lessons"] = related_lessons
    return payload


def _ensure_locked_user_state(db: Session, *, user_id: int, vocab_id: int) -> tuple[VocabularyEntry, UserVocabularyState]:
    entry = db.get(VocabularyEntry, vocab_id)
    if entry is None or entry.status == "archived":
        raise HTTPException(404, "Không tìm thấy mục từ vựng.")
    ts = now()
    stmt = (
        pg_insert(UserVocabularyState)
        .values(
            user_id=user_id,
            vocabulary_id=vocab_id,
            is_favorite=False,
            learning_status="new",
            mastery_score=0,
            review_interval_days=0,
            ease_factor=_DEFAULT_EASE,
            correct_count=0,
            incorrect_count=0,
            consecutive_correct=0,
            created_at=ts,
            updated_at=ts,
        )
        .on_conflict_do_nothing(index_elements=["user_id", "vocabulary_id"])
    )
    db.execute(stmt)
    state = db.get(UserVocabularyState, (user_id, vocab_id), with_for_update=True)
    return entry, state


def _batch_user_states(db: Session, user_id: int, vocab_ids: list[int]) -> dict[int, UserVocabularyState]:
    if not vocab_ids:
        return {}
    rows = db.scalars(
        select(UserVocabularyState).where(
            UserVocabularyState.user_id == user_id,
            UserVocabularyState.vocabulary_id.in_(vocab_ids),
        )
    ).all()
    return {r.vocabulary_id: r for r in rows}


def get_vocabulary_by_id(db: Session, *, vocab_id: int, user_id: int, include_unpublished: bool = False) -> dict[str, Any]:
    entry = db.get(VocabularyEntry, vocab_id)
    if entry is None or (not include_unpublished and entry.status != "published"):
        raise HTTPException(404, "Không tìm thấy mục từ vựng.")
    state = db.get(UserVocabularyState, (user_id, entry.id))
    lesson_rows = db.execute(
        select(
            CurriculumLessonVocabulary,
            CurriculumLesson.slug,
            CurriculumLesson.title,
            Curriculum.slug.label("curriculum_slug"),
            Curriculum.title.label("curriculum_title"),
            ProficiencyLevel.code.label("level_code"),
        )
        .join(CurriculumLesson, CurriculumLesson.id == CurriculumLessonVocabulary.lesson_id)
        .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
        .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
        .join(Curriculum, Curriculum.id == CurriculumModule.curriculum_id)
        .join(ProficiencyLevel, ProficiencyLevel.id == Curriculum.level_id)
        .where(CurriculumLessonVocabulary.vocabulary_id == entry.id)
        .order_by(ProficiencyLevel.sort_order, CurriculumLesson.sort_order, CurriculumLesson.id)
    ).all()
    related_lessons = [
        {
            "link_id": link.id,
            "lesson_id": link.lesson_id,
            "lesson_slug": l_slug,
            "lesson_title": l_title,
            "curriculum_slug": c_slug,
            "curriculum_title": c_title,
            "level_code": lv_code,
            "teaching_order": link.teaching_order,
            "role": link.role,
            "context_note": link.context_note,
        }
        for link, l_slug, l_title, c_slug, c_title, lv_code in lesson_rows
    ]
    return serialize_vocabulary_entry(entry, state=state, related_lessons=related_lessons)


def get_lesson_vocabulary(db: Session, *, lesson_id: int, user_id: int, include_unpublished: bool = False) -> dict[str, Any]:
    lesson = db.get(CurriculumLesson, lesson_id)
    if lesson is None or (not include_unpublished and lesson.status != "published"):
        raise HTTPException(404, "Không tìm thấy bài học.")
    stmt = (
        select(CurriculumLessonVocabulary, VocabularyEntry)
        .join(VocabularyEntry, VocabularyEntry.id == CurriculumLessonVocabulary.vocabulary_id)
        .where(CurriculumLessonVocabulary.lesson_id == lesson_id)
        .order_by(CurriculumLessonVocabulary.teaching_order, CurriculumLessonVocabulary.id)
    )
    if not include_unpublished:
        stmt = stmt.where(VocabularyEntry.status == "published")
    pairs = db.execute(stmt).all()
    vocab_ids = [v.id for _, v in pairs]
    state_map = _batch_user_states(db, user_id, vocab_ids)
    ts = now()
    items = [
        serialize_vocabulary_entry(v, state=state_map.get(v.id), lesson_link=link, moment=ts)
        for link, v in pairs
    ]
    return {
        "lesson_id": lesson.id,
        "lesson_slug": lesson.slug,
        "lesson_title": lesson.title,
        "total": len(items),
        "items": items,
    }


def list_vocabulary(
    db: Session,
    *,
    user_id: int,
    language: str | None = None,
    level_id: int | None = None,
    level_code: str | None = None,
    lesson_id: int | None = None,
    q: str = "",
    favorite_only: bool = False,
    due_only: bool = False,
    learning_status: str | None = None,
    status_filter: str | None = None,
    include_unpublished: bool = False,
    page: int = 1,
    page_size: int = 20,
) -> dict[str, Any]:
    stmt = select(VocabularyEntry)
    if not include_unpublished:
        stmt = stmt.where(VocabularyEntry.status == "published")
    elif status_filter:
        stmt = stmt.where(VocabularyEntry.status == status_filter)

    if language:
        stmt = stmt.where(VocabularyEntry.language_code == language.strip().lower())
    if level_id is not None:
        stmt = stmt.where(VocabularyEntry.level_id == level_id)
    if level_code:
        stmt = stmt.where(func.upper(VocabularyEntry.difficulty_level) == level_code.strip().upper())
    if lesson_id is not None:
        stmt = stmt.join(
            CurriculumLessonVocabulary,
            CurriculumLessonVocabulary.vocabulary_id == VocabularyEntry.id,
        ).where(CurriculumLessonVocabulary.lesson_id == lesson_id)

    if q.strip():
        raw_q = q.strip()
        folded_q = ascii_fold(raw_q)
        like_raw = f"%{_escape_like(raw_q)}%"
        like_fold = f"%{_escape_like(folded_q)}%"
        stmt = stmt.where(
            or_(
                VocabularyEntry.word.ilike(like_raw, escape="\\"),
                VocabularyEntry.meaning.ilike(like_raw, escape="\\"),
                VocabularyEntry.pronunciation.ilike(like_raw, escape="\\"),
                VocabularyEntry.search_text.ilike(like_fold, escape="\\"),
            )
        )

    ts = now()
    if learning_status == "new" and not favorite_only and not due_only:
        stmt = stmt.outerjoin(
            UserVocabularyState,
            (UserVocabularyState.vocabulary_id == VocabularyEntry.id)
            & (UserVocabularyState.user_id == user_id),
        ).where(
            or_(
                UserVocabularyState.vocabulary_id.is_(None),
                UserVocabularyState.learning_status == "new",
            )
        )
    elif favorite_only or due_only or learning_status:
        stmt = stmt.join(
            UserVocabularyState,
            (UserVocabularyState.vocabulary_id == VocabularyEntry.id)
            & (UserVocabularyState.user_id == user_id),
        )
        if favorite_only:
            stmt = stmt.where(UserVocabularyState.is_favorite.is_(True))
        if due_only:
            stmt = stmt.where(
                UserVocabularyState.next_review_at.is_not(None),
                UserVocabularyState.next_review_at <= ts,
            )
        if learning_status:
            stmt = stmt.where(UserVocabularyState.learning_status == learning_status)

    total = int(db.scalar(select(func.count()).select_from(stmt.subquery())) or 0)
    entries = list(
        db.scalars(
            stmt.order_by(VocabularyEntry.difficulty_rank, VocabularyEntry.id)
            .offset((page - 1) * page_size)
            .limit(page_size)
        ).all()
    )
    state_map = _batch_user_states(db, user_id, [e.id for e in entries])
    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "has_more": (page * page_size) < total,
        "items": [serialize_vocabulary_entry(e, state=state_map.get(e.id), moment=ts) for e in entries],
    }


def get_related_vocabulary(db: Session, *, vocab_id: int, user_id: int, limit: int = 10) -> dict[str, Any]:
    entry = db.get(VocabularyEntry, vocab_id)
    if entry is None or entry.status != "published":
        raise HTTPException(404, "Không tìm thấy mục từ vựng.")

    lesson_ids = list(
        db.scalars(
            select(CurriculumLessonVocabulary.lesson_id).where(
                CurriculumLessonVocabulary.vocabulary_id == entry.id
            )
        ).all()
    )
    related_ids: list[int] = []
    if lesson_ids:
        related_ids = list(
            db.scalars(
                select(CurriculumLessonVocabulary.vocabulary_id)
                .join(VocabularyEntry, VocabularyEntry.id == CurriculumLessonVocabulary.vocabulary_id)
                .where(
                    CurriculumLessonVocabulary.lesson_id.in_(lesson_ids),
                    CurriculumLessonVocabulary.vocabulary_id != entry.id,
                    VocabularyEntry.status == "published",
                )
                .distinct()
                .limit(limit)
            ).all()
        )

    if len(related_ids) < limit:
        remaining = limit - len(related_ids)
        extra_stmt = (
            select(VocabularyEntry.id)
            .where(
                VocabularyEntry.language_code == entry.language_code,
                VocabularyEntry.status == "published",
                VocabularyEntry.id != entry.id,
                VocabularyEntry.id.notin_(related_ids) if related_ids else True,
                VocabularyEntry.difficulty_rank <= entry.difficulty_rank,
            )
            .order_by(
                (VocabularyEntry.level_id == entry.level_id).desc(),
                VocabularyEntry.difficulty_rank.desc(),
                VocabularyEntry.id,
            )
            .limit(remaining)
        )
        related_ids.extend(db.scalars(extra_stmt).all())

    if not related_ids:
        return {"vocabulary_id": entry.id, "items": []}

    entries = list(
        db.scalars(select(VocabularyEntry).where(VocabularyEntry.id.in_(related_ids))).all()
    )
    entry_map = {e.id: e for e in entries}
    ordered = [entry_map[i] for i in related_ids if i in entry_map]
    state_map = _batch_user_states(db, user_id, [e.id for e in ordered])
    ts = now()
    return {
        "vocabulary_id": entry.id,
        "items": [serialize_vocabulary_entry(e, state=state_map.get(e.id), moment=ts) for e in ordered],
    }


def list_user_vocabulary_states(
    db: Session,
    *,
    user_id: int,
    language: str | None = None,
    level_code: str | None = None,
    favorite_only: bool = False,
    learning_status: str | None = None,
    page: int = 1,
    page_size: int = 20,
) -> dict[str, Any]:
    stmt = (
        select(UserVocabularyState, VocabularyEntry)
        .join(VocabularyEntry, VocabularyEntry.id == UserVocabularyState.vocabulary_id)
        .where(
            UserVocabularyState.user_id == user_id,
            VocabularyEntry.status == "published",
        )
    )
    if language:
        stmt = stmt.where(VocabularyEntry.language_code == language.strip().lower())
    if level_code:
        stmt = stmt.where(func.upper(VocabularyEntry.difficulty_level) == level_code.strip().upper())
    if favorite_only:
        stmt = stmt.where(UserVocabularyState.is_favorite.is_(True))
    if learning_status:
        stmt = stmt.where(UserVocabularyState.learning_status == learning_status)

    total = int(db.scalar(select(func.count()).select_from(stmt.subquery())) or 0)
    rows = db.execute(
        stmt.order_by(UserVocabularyState.updated_at.desc(), VocabularyEntry.id)
        .offset((page - 1) * page_size)
        .limit(page_size)
    ).all()

    ts = now()
    summary_stmt = (
        select(
            func.count(UserVocabularyState.vocabulary_id),
            func.count(UserVocabularyState.vocabulary_id).filter(UserVocabularyState.is_favorite.is_(True)),
            func.count(UserVocabularyState.vocabulary_id).filter(UserVocabularyState.learning_status == "mastered"),
            func.count(UserVocabularyState.vocabulary_id).filter(
                UserVocabularyState.next_review_at.is_not(None),
                UserVocabularyState.next_review_at <= ts,
            ),
        )
        .join(VocabularyEntry, VocabularyEntry.id == UserVocabularyState.vocabulary_id)
        .where(UserVocabularyState.user_id == user_id, VocabularyEntry.status == "published")
    )
    if language:
        summary_stmt = summary_stmt.where(VocabularyEntry.language_code == language.strip().lower())
    if level_code:
        summary_stmt = summary_stmt.where(func.upper(VocabularyEntry.difficulty_level) == level_code.strip().upper())
    s_total, s_fav, s_mastered, s_due = db.execute(summary_stmt).one()

    return {
        "summary": {
            "tracked": int(s_total or 0),
            "favorites": int(s_fav or 0),
            "mastered": int(s_mastered or 0),
            "due": int(s_due or 0),
        },
        "total": total,
        "page": page,
        "page_size": page_size,
        "has_more": (page * page_size) < total,
        "items": [serialize_vocabulary_entry(v, state=st, moment=ts) for st, v in rows],
    }


def get_due_vocabulary(
    db: Session,
    *,
    user_id: int,
    language: str | None = None,
    level_code: str | None = None,
    limit: int = 20,
) -> dict[str, Any]:
    ts = now()
    stmt = (
        select(UserVocabularyState, VocabularyEntry)
        .join(VocabularyEntry, VocabularyEntry.id == UserVocabularyState.vocabulary_id)
        .where(
            UserVocabularyState.user_id == user_id,
            UserVocabularyState.next_review_at.is_not(None),
            UserVocabularyState.next_review_at <= ts,
            VocabularyEntry.status == "published",
        )
    )
    if language:
        stmt = stmt.where(VocabularyEntry.language_code == language.strip().lower())
    if level_code:
        stmt = stmt.where(func.upper(VocabularyEntry.difficulty_level) == level_code.strip().upper())

    total_due = int(db.scalar(select(func.count()).select_from(stmt.subquery())) or 0)
    rows = db.execute(
        stmt.order_by(UserVocabularyState.next_review_at.asc(), VocabularyEntry.id).limit(limit)
    ).all()
    return {
        "total_due": total_due,
        "items": [serialize_vocabulary_entry(v, state=st, moment=ts) for st, v in rows],
    }


def set_vocabulary_favorite(db: Session, *, user_id: int, vocab_id: int, is_favorite: bool) -> dict[str, Any]:
    entry, state = _ensure_locked_user_state(db, user_id=user_id, vocab_id=vocab_id)
    if entry.status != "published":
        raise HTTPException(404, "Không tìm thấy mục từ vựng.")
    state.is_favorite = bool(is_favorite)
    state.updated_at = now()
    db.commit()
    db.refresh(state)
    return {
        "vocabulary_id": entry.id,
        "user_state": serialize_user_state(state),
    }


def set_vocabulary_learning_state(
    db: Session,
    *,
    user_id: int,
    vocab_id: int,
    learning_status: str,
    mastery_score: int | None = None,
) -> dict[str, Any]:
    entry, state = _ensure_locked_user_state(db, user_id=user_id, vocab_id=vocab_id)
    if entry.status != "published":
        raise HTTPException(404, "Không tìm thấy mục từ vựng.")
    ts = now()
    state.learning_status = learning_status
    if mastery_score is not None:
        state.mastery_score = max(0, min(100, int(mastery_score)))
    elif learning_status == "mastered" and state.mastery_score < 80:
        state.mastery_score = 100
    elif learning_status == "new":
        state.mastery_score = 0
        state.review_interval_days = 0
        state.consecutive_correct = 0
        state.next_review_at = None
    if learning_status in ("learning", "reviewing") and state.next_review_at is None:
        state.next_review_at = ts
    state.updated_at = ts
    db.commit()
    db.refresh(state)
    return {
        "vocabulary_id": entry.id,
        "user_state": serialize_user_state(state),
    }


def submit_vocabulary_review(
    db: Session,
    *,
    user_id: int,
    vocab_id: int,
    rating: ReviewRating,
    idempotency_key: str | None = None,
) -> dict[str, Any]:
    entry, state = _ensure_locked_user_state(db, user_id=user_id, vocab_id=vocab_id)
    if entry.status != "published":
        raise HTTPException(404, "Không tìm thấy mục từ vựng.")
    ts = now()
    clean_key = (idempotency_key or "").strip()[:48]
    activity_ref = f"vocab:{entry.id}:{clean_key}"[:80] if clean_key else f"vocab:{entry.id}"

    if clean_key:
        existing_act = db.scalar(
            select(Activity.id).where(
                Activity.user_id == user_id,
                Activity.kind == "review",
                Activity.ref == activity_ref,
            ).limit(1)
        )
        if existing_act is not None:
            return {
                "vocabulary_id": entry.id,
                "rating": rating,
                "idempotent_replay": True,
                "user_state": serialize_user_state(state, moment=ts),
            }

    apply_srs_review(state, rating, moment=ts)
    db.add(
        Activity(
            user_id=user_id,
            language=entry.language_code,
            kind="review",
            ref=activity_ref,
            score=int(rating != "again"),
            total=1,
            created_at=ts,
        )
    )
    record_learning_event(
        db,
        user_id=user_id,
        source="vocabulary",
        event_ref=f"vocab:{entry.id}",
        description=f"Ôn tập từ vựng: {entry.word}",
    )
    db.commit()
    db.refresh(state)
    return {
        "vocabulary_id": entry.id,
        "rating": rating,
        "idempotent_replay": False,
        "user_state": serialize_user_state(state, moment=ts),
    }


def get_unified_vocab_metrics_for_user(
    db: Session,
    user_id: int,
    *,
    language: str | None = None,
    now_utc: datetime | None = None,
) -> dict[str, Any]:
    """Deduplicated canonical vocabulary metrics across UserVocabularyState + unmigrated legacy WordState."""
    from sqlalchemy import inspect as sa_inspect
    from app.models.study import WordState

    ref_utc = _as_utc(now_utc) or now()
    lang_filter = language.strip().lower() if language else None

    unified_rows: list[tuple[UserVocabularyState, str, str | None]] = []
    bind = db.get_bind()
    if bind is not None and sa_inspect(bind).has_table("user_vocabulary_states"):
        stmt = (
            select(UserVocabularyState, VocabularyEntry.language_code, VocabularyEntry.legacy_word_id)
            .join(VocabularyEntry, VocabularyEntry.id == UserVocabularyState.vocabulary_id)
            .where(UserVocabularyState.user_id == user_id)
        )
        if lang_filter:
            stmt = stmt.where(VocabularyEntry.language_code == lang_filter)
        unified_rows = list(db.execute(stmt).all())

    covered_legacy_ids: set[str] = set()
    by_lang: dict[str, dict[str, int]] = {}
    tracked = 0
    due = 0
    favorites = 0
    mastered = 0

    for st, lang_code, legacy_wid in unified_rows:
        if legacy_wid:
            covered_legacy_ids.add(legacy_wid)
        bucket = by_lang.setdefault(lang_code, {"tracked": 0, "due": 0, "favorites": 0, "mastered": 0})
        is_tracked = bool(st.next_review_at is not None or st.last_reviewed_at is not None or st.learning_status != "new")
        if is_tracked:
            tracked += 1
            bucket["tracked"] += 1
        if st.next_review_at is not None and _as_utc(st.next_review_at) <= ref_utc:
            due += 1
            bucket["due"] += 1
        if st.is_favorite:
            favorites += 1
            bucket["favorites"] += 1
        if st.learning_status == "mastered":
            mastered += 1
            bucket["mastered"] += 1

    # Add any unmigrated legacy WordState rows without double-counting
    ws_stmt = select(WordState).where(WordState.user_id == user_id)
    if lang_filter:
        ws_stmt = ws_stmt.where(WordState.word_id.like(f"{lang_filter}:%"))
    for ws in db.scalars(ws_stmt).all():
        if ws.word_id in covered_legacy_ids:
            continue
        w_lang = ws.word_id.split(":", 1)[0] if ":" in ws.word_id else "en"
        bucket = by_lang.setdefault(w_lang, {"tracked": 0, "due": 0, "favorites": 0, "mastered": 0})
        if ws.due_at is not None:
            tracked += 1
            bucket["tracked"] += 1
            if _as_utc(ws.due_at) <= ref_utc:
                due += 1
                bucket["due"] += 1
        if ws.favorite:
            favorites += 1
            bucket["favorites"] += 1
        if (ws.box or 0) >= 4:
            mastered += 1
            bucket["mastered"] += 1

    return {
        "tracked_words": tracked,
        "due_words": due,
        "favorite_words": favorites,
        "mastered_words": mastered,
        "by_language": by_lang,
    }


def create_vocabulary_entry(db: Session, *, data: dict[str, Any]) -> VocabularyEntry:
    lang_code = data["language_code"].strip().lower()
    if db.get(Language, lang_code) is None:
        raise HTTPException(422, f"Ngôn ngữ '{lang_code}' không tồn tại.")

    level_id = data.get("level_id")
    diff_level = (data.get("difficulty_level") or "").strip()
    diff_rank = int(data.get("difficulty_rank") or 1)
    if level_id is not None:
        lv = db.get(ProficiencyLevel, level_id)
        if lv is None or lv.language_code != lang_code:
            raise HTTPException(422, "Trình độ không thuộc ngôn ngữ đã chọn.")
        diff_level = diff_level or lv.code
        diff_rank = level_rank_from_code(lv.code, lv.sort_order)
    elif diff_level:
        diff_rank = level_rank_from_code(diff_level)

    word = data["word"].strip()
    meaning = data["meaning"].strip()
    if not word:
        raise HTTPException(422, "Từ vựng không được để trống.")
    if not meaning:
        raise HTTPException(422, "Nghĩa của từ không được để trống.")
    norm_w = normalize_word(word)
    norm_p = normalize_pos(data.get("pos") or "")
    sense_key = (data.get("sense_key") or "s1").strip().lower()[:32] or "s1"
    canonical_key = build_canonical_key(lang_code, norm_w, norm_p, sense_key)

    reading_input = (data.get("phonetic") or data.get("pronunciation") or "").strip()
    pron, phon, meta = extract_language_metadata(
        lang_code, word, reading_input, data.get("language_metadata") or {}
    )
    if data.get("pronunciation"):
        pron = data["pronunciation"].strip()[:160]
    if data.get("phonetic"):
        phon = data["phonetic"].strip()[:160]
    if isinstance(data.get("language_metadata"), dict):
        merged = dict(meta)
        merged.update(data["language_metadata"])
        meta = merged

    ts = now()
    entry = VocabularyEntry(
        language_code=lang_code,
        level_id=level_id,
        canonical_key=canonical_key,
        word=word,
        normalized_word=norm_w,
        search_text=build_search_text(word, pron, phon, data["meaning"]),
        meaning=data["meaning"].strip(),
        pos=norm_p,
        sense_key=sense_key,
        pronunciation=pron,
        phonetic=phon,
        example_sentence=(data.get("example_sentence") or "").strip(),
        example_translation=(data.get("example_translation") or "").strip(),
        collocations=[c.strip() for c in (data.get("collocations") or []) if c.strip()],
        language_metadata=meta,
        difficulty_level=diff_level[:24],
        difficulty_rank=max(1, min(10, diff_rank)),
        topic=(data.get("topic") or "").strip()[:120],
        source_type="manual",
        is_manually_edited=True,
        status=data.get("status") or "published",
        created_at=ts,
        updated_at=ts,
    )
    db.add(entry)
    return entry


def get_ai_tutor_vocabulary_context(
    db: Session,
    *,
    user_id: int,
    language_code: str,
    level_code: str,
    lesson_id: int | None = None,
    limit: int = 12,
) -> dict[str, Any]:
    """Phase 4 unified AI Tutor vocabulary provider.

    Enforces strict language isolation and level ceiling (`difficulty_rank <= max_rank`)
    so unrelated languages or overly advanced vocabulary are never injected into beginner sessions.
    """
    lang = (language_code or "en").strip().lower()
    max_rank = level_rank_from_code(level_code)

    relevant: list[dict[str, str]] = []
    seen_ids: set[int] = set()

    if lesson_id is not None:
        lesson_rows = db.execute(
            select(VocabularyEntry)
            .join(CurriculumLessonVocabulary, CurriculumLessonVocabulary.vocabulary_id == VocabularyEntry.id)
            .where(
                CurriculumLessonVocabulary.lesson_id == lesson_id,
                VocabularyEntry.language_code == lang,
                VocabularyEntry.status == "published",
                VocabularyEntry.difficulty_rank <= max_rank,
            )
            .order_by(CurriculumLessonVocabulary.teaching_order, VocabularyEntry.id)
            .limit(limit)
        ).scalars().all()
        for v in lesson_rows:
            seen_ids.add(v.id)
            relevant.append({"word": v.word, "reading": v.pronunciation or v.phonetic, "meaning": v.meaning})

    if len(relevant) < limit:
        remaining = limit - len(relevant)
        level_rows = db.scalars(
            select(VocabularyEntry)
            .where(
                VocabularyEntry.language_code == lang,
                VocabularyEntry.status == "published",
                VocabularyEntry.difficulty_rank <= max_rank,
                VocabularyEntry.id.notin_(seen_ids) if seen_ids else True,
            )
            .order_by(
                (func.upper(VocabularyEntry.difficulty_level) == level_code.strip().upper()).desc(),
                VocabularyEntry.difficulty_rank.desc(),
                VocabularyEntry.id,
            )
            .limit(remaining)
        ).all()
        for v in level_rows:
            relevant.append({"word": v.word, "reading": v.pronunciation or v.phonetic, "meaning": v.meaning})

    ts = now()
    due_rows = db.scalars(
        select(VocabularyEntry.word)
        .join(UserVocabularyState, UserVocabularyState.vocabulary_id == VocabularyEntry.id)
        .where(
            UserVocabularyState.user_id == user_id,
            VocabularyEntry.language_code == lang,
            VocabularyEntry.status == "published",
            VocabularyEntry.difficulty_rank <= max_rank,
            UserVocabularyState.next_review_at.is_not(None),
            UserVocabularyState.next_review_at <= ts,
        )
        .order_by(UserVocabularyState.next_review_at.asc())
        .limit(10)
    ).all()

    fav_rows = db.scalars(
        select(VocabularyEntry.word)
        .join(UserVocabularyState, UserVocabularyState.vocabulary_id == VocabularyEntry.id)
        .where(
            UserVocabularyState.user_id == user_id,
            VocabularyEntry.language_code == lang,
            VocabularyEntry.status == "published",
            VocabularyEntry.difficulty_rank <= max_rank,
            UserVocabularyState.is_favorite.is_(True),
        )
        .order_by(UserVocabularyState.updated_at.desc())
        .limit(10)
    ).all()

    return {
        "source": "unified_vocabulary" if relevant else "fallback",
        "relevant_vocabulary": relevant,
        "due_words": list(due_rows),
        "favorite_words": list(fav_rows),
    }
