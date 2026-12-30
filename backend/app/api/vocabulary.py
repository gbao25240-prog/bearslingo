"""Unified Vocabulary API endpoints for BEARLINGO Part 25A."""

from __future__ import annotations

from typing import Any, Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.api.deps import current_user, require_content_staff
from app.db.session import get_db
from app.models.admin_cms import AdminAuditLog
from app.models.curriculum import (
    Curriculum,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
    ProficiencyLevel,
)
from app.models.user import User, now
from app.models.vocabulary import CurriculumLessonVocabulary, VocabularyEntry
from app.schemas.user import Strict
from app.services.vocabulary import (
    ReviewRating,
    create_vocabulary_entry,
    get_due_vocabulary,
    get_lesson_vocabulary,
    get_related_vocabulary,
    get_vocabulary_by_id,
    list_user_vocabulary_states,
    list_vocabulary,
    serialize_vocabulary_entry,
    set_vocabulary_favorite,
    set_vocabulary_learning_state,
    submit_vocabulary_review,
)
from app.services.vocabulary_migration import (
    build_canonical_key,
    build_search_text,
    level_rank_from_code,
    normalize_pos,
    normalize_word,
)

router = APIRouter(prefix="/vocabulary", tags=["vocabulary"])

LearningStatusType = Literal["new", "learning", "reviewing", "mastered"]
VocabStatusType = Literal["draft", "review", "published", "archived"]
LessonRoleType = Literal["required", "extension", "reading_highlight", "review"]


class FavoriteUpdate(Strict):
    is_favorite: bool


class LearningStateUpdate(Strict):
    learning_status: LearningStatusType
    mastery_score: int | None = Field(default=None, ge=0, le=100)


class ReviewSubmit(Strict):
    rating: ReviewRating
    idempotency_key: str | None = Field(default=None, max_length=120)


class VocabularyCreate(Strict):
    language_code: str = Field(min_length=2, max_length=8)
    level_id: int | None = Field(default=None, ge=1)
    difficulty_level: str = Field(default="", max_length=24)
    difficulty_rank: int = Field(default=1, ge=1, le=10)
    word: str = Field(min_length=1, max_length=160)
    meaning: str = Field(min_length=1, max_length=320)
    pos: str = Field(default="", max_length=48)
    sense_key: str = Field(default="s1", min_length=1, max_length=32)
    pronunciation: str = Field(default="", max_length=160)
    phonetic: str = Field(default="", max_length=160)
    example_sentence: str = Field(default="", max_length=1000)
    example_translation: str = Field(default="", max_length=1000)
    collocations: list[str] = Field(default_factory=list, max_length=20)
    language_metadata: dict[str, Any] = Field(default_factory=dict)
    topic: str = Field(default="", max_length=120)
    status: VocabStatusType = "published"


class VocabularyUpdate(Strict):
    level_id: int | None = Field(default=None, ge=1)
    difficulty_level: str | None = Field(default=None, max_length=24)
    difficulty_rank: int | None = Field(default=None, ge=1, le=10)
    word: str | None = Field(default=None, min_length=1, max_length=160)
    meaning: str | None = Field(default=None, min_length=1, max_length=320)
    pos: str | None = Field(default=None, max_length=48)
    pronunciation: str | None = Field(default=None, max_length=160)
    phonetic: str | None = Field(default=None, max_length=160)
    example_sentence: str | None = Field(default=None, max_length=1000)
    example_translation: str | None = Field(default=None, max_length=1000)
    collocations: list[str] | None = Field(default=None, max_length=20)
    language_metadata: dict[str, Any] | None = None
    topic: str | None = Field(default=None, max_length=120)
    status: VocabStatusType | None = None


def _record_vocab_audit(
    db: Session,
    *,
    actor: User,
    action: str,
    target_type: str,
    target_id: str | int,
    details: dict[str, Any] | None = None,
) -> None:
    db.add(
        AdminAuditLog(
            actor_id=actor.id,
            actor_email=actor.email,
            action=action[:64],
            target_type=target_type[:48],
            target_id=str(target_id)[:80],
            result="success",
            details=details or {},
            created_at=now(),
        )
    )


def _escape_like(val: str) -> str:
    return val.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")


class LessonLinkPayload(Strict):
    vocabulary_id: int = Field(ge=1)
    teaching_order: int = Field(default=1, ge=0, le=500)
    role: LessonRoleType = "required"
    context_note: str = Field(default="", max_length=500)


# ---------------------------------------------------------------------------
# Authenticated Learner Endpoints
# ---------------------------------------------------------------------------


@router.get("")
def get_vocabulary_list(
    language: str | None = Query(default=None, max_length=8),
    level_id: int | None = Query(default=None, ge=1),
    level_code: str | None = Query(default=None, max_length=24),
    lesson_id: int | None = Query(default=None, ge=1),
    q: str = Query(default="", max_length=100),
    favorite_only: bool = Query(default=False),
    due_only: bool = Query(default=False),
    learning_status: LearningStatusType | None = Query(default=None),
    status: VocabStatusType | None = Query(default=None),
    include_unpublished: bool = Query(default=False),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=50),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    is_staff = user.role in ("admin", "content_manager")
    if (include_unpublished or status is not None) and not is_staff:
        raise HTTPException(403, "Chỉ quản trị nội dung mới có quyền xem từ vựng chưa xuất bản.")
    return list_vocabulary(
        db,
        user_id=user.id,
        language=language,
        level_id=level_id,
        level_code=level_code,
        lesson_id=lesson_id,
        q=q,
        favorite_only=favorite_only,
        due_only=due_only,
        learning_status=learning_status,
        status_filter=status if is_staff else None,
        include_unpublished=bool(include_unpublished and is_staff),
        page=page,
        page_size=page_size,
    )


@router.get("/lessons/search")
def search_lessons_for_linking(
    language: str | None = Query(default=None, max_length=8),
    q: str = Query(default="", max_length=100),
    limit: int = Query(default=30, ge=1, le=100),
    _staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    stmt = (
        select(
            CurriculumLesson.id,
            CurriculumLesson.slug,
            CurriculumLesson.title,
            Curriculum.language_code,
            ProficiencyLevel.code.label("level_code"),
        )
        .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
        .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
        .join(Curriculum, Curriculum.id == CurriculumModule.curriculum_id)
        .join(ProficiencyLevel, ProficiencyLevel.id == Curriculum.level_id)
    )
    if language:
        stmt = stmt.where(Curriculum.language_code == language.strip().lower())
    if q.strip():
        like = f"%{_escape_like(q.strip())}%"
        stmt = stmt.where(
            CurriculumLesson.title.ilike(like, escape="\\")
            | CurriculumLesson.slug.ilike(like, escape="\\")
        )
    rows = db.execute(
        stmt.order_by(Curriculum.language_code, ProficiencyLevel.sort_order, CurriculumLesson.id).limit(limit)
    ).all()
    return {
        "items": [
            {
                "id": lid,
                "slug": slug,
                "title": title,
                "language_code": lcode,
                "level_code": lvcode,
            }
            for lid, slug, title, lcode, lvcode in rows
        ]
    }


@router.get("/due")
def get_user_due_vocabulary(
    language: str | None = Query(default=None, max_length=8),
    level_code: str | None = Query(default=None, max_length=24),
    limit: int = Query(default=20, ge=1, le=50),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return get_due_vocabulary(db, user_id=user.id, language=language, level_code=level_code, limit=limit)


@router.get("/states")
def get_user_vocabulary_states_list(
    language: str | None = Query(default=None, max_length=8),
    level_code: str | None = Query(default=None, max_length=24),
    favorite_only: bool = Query(default=False),
    learning_status: LearningStatusType | None = Query(default=None),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=50),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return list_user_vocabulary_states(
        db,
        user_id=user.id,
        language=language,
        level_code=level_code,
        favorite_only=favorite_only,
        learning_status=learning_status,
        page=page,
        page_size=page_size,
    )


@router.get("/lessons/{lesson_id}")
def get_vocabulary_for_lesson(
    lesson_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return get_lesson_vocabulary(db, lesson_id=lesson_id, user_id=user.id)


@router.get("/{vocab_id}")
def get_vocabulary_detail(
    vocab_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    is_staff = user.role in ("admin", "content_manager")
    return get_vocabulary_by_id(db, vocab_id=vocab_id, user_id=user.id, include_unpublished=is_staff)


@router.get("/{vocab_id}/related")
def get_vocabulary_related(
    vocab_id: int,
    limit: int = Query(default=10, ge=1, le=30),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return get_related_vocabulary(db, vocab_id=vocab_id, user_id=user.id, limit=limit)


@router.put("/{vocab_id}/favorite")
def update_vocabulary_favorite(
    vocab_id: int,
    data: FavoriteUpdate,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return set_vocabulary_favorite(db, user_id=user.id, vocab_id=vocab_id, is_favorite=data.is_favorite)


@router.patch("/{vocab_id}/state")
def update_vocabulary_state(
    vocab_id: int,
    data: LearningStateUpdate,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return set_vocabulary_learning_state(
        db,
        user_id=user.id,
        vocab_id=vocab_id,
        learning_status=data.learning_status,
        mastery_score=data.mastery_score,
    )


@router.post("/{vocab_id}/review")
def review_vocabulary(
    vocab_id: int,
    data: ReviewSubmit,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return submit_vocabulary_review(
        db,
        user_id=user.id,
        vocab_id=vocab_id,
        rating=data.rating,
        idempotency_key=data.idempotency_key,
    )


# ---------------------------------------------------------------------------
# Content Staff / Admin RBAC Management Endpoints
# ---------------------------------------------------------------------------


@router.post("", status_code=201)
def create_vocabulary(
    data: VocabularyCreate,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    entry = create_vocabulary_entry(db, data=data.model_dump())
    try:
        db.flush()
        _record_vocab_audit(
            db,
            actor=staff,
            action="vocab_create",
            target_type="vocabulary_entry",
            target_id=entry.id,
            details={"language_code": entry.language_code, "word": entry.word, "status": entry.status},
        )
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Mục từ vựng với định danh chuẩn này đã tồn tại.")
    db.refresh(entry)
    return serialize_vocabulary_entry(entry)


@router.put("/{vocab_id}")
def update_vocabulary(
    vocab_id: int,
    data: VocabularyUpdate,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    entry = db.get(VocabularyEntry, vocab_id)
    if entry is None:
        raise HTTPException(404, "Không tìm thấy mục từ vựng.")

    updates = data.model_dump(exclude_unset=True)
    if "level_id" in updates:
        if updates["level_id"] is None:
            entry.level_id = None
            if "difficulty_level" not in updates:
                entry.difficulty_level = ""
        else:
            lv = db.get(ProficiencyLevel, updates["level_id"])
            if lv is None or lv.language_code != entry.language_code:
                raise HTTPException(422, "Trình độ không thuộc ngôn ngữ của mục từ vựng này.")
            entry.level_id = lv.id
            entry.difficulty_level = updates.get("difficulty_level") or lv.code
            entry.difficulty_rank = level_rank_from_code(lv.code, lv.sort_order)
    if "difficulty_level" in updates and updates["difficulty_level"] is not None:
        entry.difficulty_level = updates["difficulty_level"].strip()[:24]
    if "difficulty_rank" in updates and updates["difficulty_rank"] is not None:
        entry.difficulty_rank = int(updates["difficulty_rank"])
    if "word" in updates and updates["word"] is not None:
        cleaned_word = updates["word"].strip()
        if not cleaned_word:
            raise HTTPException(422, "Từ vựng không được để trống.")
        entry.word = cleaned_word
        entry.normalized_word = normalize_word(entry.word)
    if "meaning" in updates and updates["meaning"] is not None:
        cleaned_meaning = updates["meaning"].strip()
        if not cleaned_meaning:
            raise HTTPException(422, "Nghĩa của từ không được để trống.")
        entry.meaning = cleaned_meaning
    if "pos" in updates and updates["pos"] is not None:
        entry.pos = normalize_pos(updates["pos"])
    if "pronunciation" in updates and updates["pronunciation"] is not None:
        entry.pronunciation = updates["pronunciation"].strip()[:160]
    if "phonetic" in updates and updates["phonetic"] is not None:
        entry.phonetic = updates["phonetic"].strip()[:160]
    if "example_sentence" in updates and updates["example_sentence"] is not None:
        entry.example_sentence = updates["example_sentence"].strip()
    if "example_translation" in updates and updates["example_translation"] is not None:
        entry.example_translation = updates["example_translation"].strip()
    if "collocations" in updates and updates["collocations"] is not None:
        entry.collocations = [c.strip() for c in updates["collocations"] if c.strip()]
    if "language_metadata" in updates and updates["language_metadata"] is not None:
        entry.language_metadata = dict(updates["language_metadata"])
    if "topic" in updates and updates["topic"] is not None:
        entry.topic = updates["topic"].strip()[:120]
    if "status" in updates and updates["status"] is not None:
        entry.status = updates["status"]

    entry.canonical_key = build_canonical_key(entry.language_code, entry.normalized_word, entry.pos, entry.sense_key)
    entry.search_text = build_search_text(entry.word, entry.pronunciation, entry.phonetic, entry.meaning)
    entry.is_manually_edited = True
    entry.updated_at = now()

    _record_vocab_audit(
        db,
        actor=staff,
        action="vocab_update",
        target_type="vocabulary_entry",
        target_id=entry.id,
        details={"fields": sorted(updates.keys()), "status": entry.status},
    )
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Mục từ vựng bị trùng định danh chuẩn.")
    db.refresh(entry)
    return serialize_vocabulary_entry(entry)


@router.delete("/{vocab_id}")
def delete_vocabulary(
    vocab_id: int,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    entry = db.get(VocabularyEntry, vocab_id)
    if entry is None:
        raise HTTPException(404, "Không tìm thấy mục từ vựng.")
    if entry.status == "published":
        entry.status = "archived"
        entry.is_manually_edited = True
        entry.updated_at = now()
        _record_vocab_audit(
            db,
            actor=staff,
            action="vocab_archive",
            target_type="vocabulary_entry",
            target_id=entry.id,
            details={"language_code": entry.language_code, "word": entry.word},
        )
        db.commit()
        return {"message": "Từ vựng đang xuất bản đã được lưu trữ.", "status": "archived"}
    word_snapshot = entry.word
    lang_snapshot = entry.language_code
    db.delete(entry)
    _record_vocab_audit(
        db,
        actor=staff,
        action="vocab_delete",
        target_type="vocabulary_entry",
        target_id=vocab_id,
        details={"language_code": lang_snapshot, "word": word_snapshot},
    )
    db.commit()
    return {"message": "Đã xóa mục từ vựng.", "status": "deleted"}


@router.post("/lessons/{lesson_id}/link", status_code=201)
def link_vocabulary_to_lesson(
    lesson_id: int,
    data: LessonLinkPayload,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    lesson_lang = db.scalar(
        select(Curriculum.language_code)
        .join(CurriculumModule, CurriculumModule.curriculum_id == Curriculum.id)
        .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
        .join(CurriculumLesson, CurriculumLesson.unit_id == CurriculumUnit.id)
        .where(CurriculumLesson.id == lesson_id)
    )
    if lesson_lang is None:
        raise HTTPException(404, "Không tìm thấy bài học.")
    entry = db.get(VocabularyEntry, data.vocabulary_id)
    if entry is None:
        raise HTTPException(404, "Không tìm thấy mục từ vựng.")
    if entry.language_code != lesson_lang:
        raise HTTPException(
            422,
            f"Không thể liên kết từ vựng ngôn ngữ '{entry.language_code}' vào bài học ngôn ngữ '{lesson_lang}'.",
        )

    existing = db.scalar(
        select(CurriculumLessonVocabulary).where(
            CurriculumLessonVocabulary.lesson_id == lesson_id,
            CurriculumLessonVocabulary.vocabulary_id == data.vocabulary_id,
        )
    )
    if existing is not None:
        existing.teaching_order = data.teaching_order
        existing.role = data.role
        existing.context_note = data.context_note.strip()
        _record_vocab_audit(
            db,
            actor=staff,
            action="vocab_lesson_link",
            target_type="curriculum_lesson_vocabulary",
            target_id=f"{lesson_id}:{data.vocabulary_id}",
            details={"teaching_order": existing.teaching_order, "role": existing.role, "updated": True},
        )
        db.commit()
        db.refresh(existing)
        return {
            "link_id": existing.id,
            "lesson_id": existing.lesson_id,
            "vocabulary_id": existing.vocabulary_id,
            "teaching_order": existing.teaching_order,
            "role": existing.role,
            "context_note": existing.context_note,
        }

    link = CurriculumLessonVocabulary(
        lesson_id=lesson_id,
        vocabulary_id=data.vocabulary_id,
        teaching_order=data.teaching_order,
        role=data.role,
        context_note=data.context_note.strip(),
        created_at=now(),
    )
    db.add(link)
    db.flush()
    _record_vocab_audit(
        db,
        actor=staff,
        action="vocab_lesson_link",
        target_type="curriculum_lesson_vocabulary",
        target_id=f"{lesson_id}:{data.vocabulary_id}",
        details={"teaching_order": link.teaching_order, "role": link.role},
    )
    db.commit()
    db.refresh(link)
    return {
        "link_id": link.id,
        "lesson_id": link.lesson_id,
        "vocabulary_id": link.vocabulary_id,
        "teaching_order": link.teaching_order,
        "role": link.role,
        "context_note": link.context_note,
    }


@router.delete("/lessons/{lesson_id}/link/{vocab_id}")
def unlink_vocabulary_from_lesson(
    lesson_id: int,
    vocab_id: int,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    link = db.scalar(
        select(CurriculumLessonVocabulary).where(
            CurriculumLessonVocabulary.lesson_id == lesson_id,
            CurriculumLessonVocabulary.vocabulary_id == vocab_id,
        )
    )
    if link is None:
        raise HTTPException(404, "Không tìm thấy liên kết giữa bài học và từ vựng.")
    db.delete(link)
    _record_vocab_audit(
        db,
        actor=staff,
        action="vocab_lesson_unlink",
        target_type="curriculum_lesson_vocabulary",
        target_id=f"{lesson_id}:{vocab_id}",
    )
    db.commit()
    return {"message": "Đã gỡ liên kết từ vựng khỏi bài học."}
