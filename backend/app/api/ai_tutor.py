"""Authenticated FastAPI endpoints for BEARLINGO Part 10 & Part 18 – Multilingual AI Tutor."""

from __future__ import annotations

from contextlib import contextmanager
from datetime import datetime, timezone
import threading
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import Field
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.api.deps import current_user
from app.core import ratelimit
from app.core.config import settings
from app.db.session import get_db
from app.models.ai_tutor import AIConversation, AIMessage, AIUsageLog, UserLearningMistake
from app.models.curriculum import (
    Curriculum,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
    Language,
    ProficiencyLevel,
    UserCurriculumEnrollment,
)
from app.models.user import User, now
from app.schemas.user import Strict
from app.services.ai_providers import (
    AIProviderManager,
    AllProvidersUnavailableError,
    ChatMessage,
    ProviderAuthError,
    ProviderBadRequestError,
    build_default_manager,
)
from app.services.ai_tutor import (
    CONVERSATION_TOPICS,
    MODE_META,
    SUPPORTED_CEFR_LEVELS,
    build_learner_context,
    build_system_prompt,
    resolve_language_and_level,
    sanitize_ai_output,
    sanitize_user_text,
    validate_conversation_topic,
)

router = APIRouter(prefix="/ai-tutor")

ModeType = Literal[
    "chat",
    "learning",
    "conversation",
    "writing",
    "vocabulary",
    "explain",
    "practice",
    "correct",
    "grammar",
    "lesson_assistant",
]

_default_manager: AIProviderManager | None = None
_quota_lock = threading.Lock()
_in_flight_by_user: dict[int, int] = {}


def get_provider_manager() -> AIProviderManager:
    global _default_manager
    if _default_manager is None:
        _default_manager = build_default_manager(settings)
    return _default_manager


class CreateConversation(Strict):
    mode: ModeType = "chat"
    topic: str = Field(default="", max_length=100)
    title: str = Field(default="", max_length=120)
    cefr_level: str = Field(default="A1", max_length=8)
    # Part 18 multilingual fields (optional for 100% Part 10 backward compatibility)
    language_code: str | None = Field(default=None, max_length=8)
    level_code: str | None = Field(default=None, max_length=24)
    curriculum_id: int | None = None
    lesson_id: int | None = None


class SendMessage(Strict):
    content: str = Field(min_length=1, max_length=1500)


class WritingCheck(Strict):
    text: str = Field(min_length=1, max_length=1500)
    conversation_id: int | None = None
    language_code: str = Field(default="en", max_length=8)
    level_code: str = Field(default="A1", max_length=24)


class VocabularyPractice(Strict):
    word: str = Field(default="", max_length=80)
    prompt: str = Field(default="", max_length=400)
    conversation_id: int | None = None
    language_code: str = Field(default="en", max_length=8)
    level_code: str = Field(default="A1", max_length=24)


class SpeakingFeedbackRequest(Strict):
    transcript: str = Field(min_length=1, max_length=1500)
    target_prompt: str = Field(default="", max_length=400)
    language_code: str = Field(default="en", max_length=8)
    level_code: str = Field(default="A1", max_length=24)
    curriculum_id: int | None = None
    lesson_id: int | None = None
    conversation_id: int | None = None


def _utc_day_start() -> datetime:
    moment = now()
    return moment.replace(hour=0, minute=0, second=0, microsecond=0, tzinfo=timezone.utc)


def _daily_used(db: Session, user_id: int) -> int:
    start = _utc_day_start()
    count = db.scalar(
        select(func.count(AIUsageLog.id)).where(
            AIUsageLog.user_id == user_id,
            AIUsageLog.status.in_(("success", "fallback")),
            AIUsageLog.created_at >= start,
        )
    )
    return int(count or 0)


def _usage_summary(db: Session, user_id: int) -> dict:
    used = _daily_used(db, user_id)
    daily_limit = settings.ai_daily_message_limit
    return {
        "used_today": used,
        "daily_limit": daily_limit,
        "remaining_today": max(0, daily_limit - used),
    }


def _owned_conversation(db: Session, user: User, conversation_id: int) -> AIConversation:
    conv = db.scalar(
        select(AIConversation).where(
            AIConversation.id == conversation_id,
            AIConversation.user_id == user.id,
        )
    )
    if not conv:
        raise HTTPException(404, "Không tìm thấy cuộc trò chuyện.")
    return conv


def _serialize_conversation(c: AIConversation) -> dict:
    return {
        "id": c.id,
        "mode": c.mode,
        "cefr_level": c.cefr_level,
        "language_code": c.language_code,
        "level_code": c.level_code,
        "curriculum_id": c.curriculum_id,
        "lesson_id": c.lesson_id,
        "topic": c.topic,
        "title": c.title,
        "created_at": c.created_at,
        "updated_at": c.updated_at,
    }


def _serialize_message(m: AIMessage) -> dict:
    return {
        "id": m.id,
        "role": m.role,
        "content": m.content,
        "provider": m.provider,
        "model": m.model,
        "created_at": m.created_at,
    }


def _validate_curriculum_lesson_binding(
    db: Session,
    *,
    language_code: str,
    curriculum_id: int | None,
    lesson_id: int | None,
) -> tuple[int | None, int | None]:
    """Ensure user-supplied curriculum_id/lesson_id reference published content matching language_code."""
    resolved_curr_id = curriculum_id
    resolved_lesson_id = lesson_id

    if lesson_id is not None:
        l_row = db.get(CurriculumLesson, lesson_id)
        if l_row is None or l_row.status != "published":
            raise HTTPException(404, "Bài học không tồn tại hoặc chưa được xuất bản.")
        u_row = db.get(CurriculumUnit, l_row.unit_id)
        m_row = db.get(CurriculumModule, u_row.module_id) if u_row else None
        c_row = db.get(Curriculum, m_row.curriculum_id) if m_row else None
        if c_row is None or c_row.status != "published" or c_row.language_code != language_code:
            raise HTTPException(422, "Bài học không thuộc ngôn ngữ đã chọn.")
        resolved_curr_id = c_row.id

    if resolved_curr_id is not None:
        c_row = db.get(Curriculum, resolved_curr_id)
        if c_row is None or c_row.status != "published":
            raise HTTPException(404, "Giáo trình không tồn tại hoặc chưa được xuất bản.")
        if c_row.language_code != language_code:
            raise HTTPException(422, "Giáo trình không thuộc ngôn ngữ đã chọn.")

    return resolved_curr_id, resolved_lesson_id


@contextmanager
def _reserve_user_quota(db: Session, user: User):
    """Atomically enforce per-minute rate limit and per-user daily quota across concurrent requests."""
    ratelimit.limit(
        f"ai:{user.id}",
        maximum=settings.ai_rate_limit_per_minute,
        seconds=60,
        detail=f"Bạn gửi quá nhanh (tối đa {settings.ai_rate_limit_per_minute} lượt/phút). Hãy đợi 1 phút rồi thử lại.",
    )
    with _quota_lock:
        used = _daily_used(db, user.id)
        in_flight = _in_flight_by_user.get(user.id, 0)
        daily_limit = settings.ai_daily_message_limit
        if used + in_flight >= daily_limit:
            raise HTTPException(
                429,
                f"Bạn đã dùng hết hạn mức {daily_limit} lượt AI Tutor hôm nay. Hãy quay lại vào ngày mai.",
            )
        _in_flight_by_user[user.id] = in_flight + 1
    try:
        yield
    finally:
        with _quota_lock:
            remaining_flight = _in_flight_by_user.get(user.id, 1) - 1
            if remaining_flight <= 0:
                _in_flight_by_user.pop(user.id, None)
            else:
                _in_flight_by_user[user.id] = remaining_flight


def _run_turn(
    *,
    db: Session,
    user: User,
    conv: AIConversation | None,
    user_text: str,
    manager: AIProviderManager,
    new_conv_spec: dict | None = None,
) -> dict:
    cleaned = sanitize_user_text(user_text, max_length=1500)
    if not cleaned:
        raise HTTPException(422, "Nội dung tin nhắn không được để trống.")

    spec = new_conv_spec or {}
    mode = conv.mode if conv is not None else spec.get("mode", "chat")
    cefr_level = conv.cefr_level if conv is not None else spec.get("cefr_level", "A1")
    language_code = conv.language_code if conv is not None else spec.get("language_code", "en")
    level_code = conv.level_code if conv is not None else spec.get("level_code", cefr_level)
    curriculum_id = conv.curriculum_id if conv is not None else spec.get("curriculum_id")
    lesson_id = conv.lesson_id if conv is not None else spec.get("lesson_id")
    topic = conv.topic if conv is not None else spec.get("topic", "")

    with _reserve_user_quota(db, user):
        recent_rows: list[AIMessage] = []
        if conv is not None:
            recent_rows = list(
                db.scalars(
                    select(AIMessage)
                    .where(AIMessage.conversation_id == conv.id, AIMessage.user_id == user.id)
                    .order_by(AIMessage.id.desc())
                    .limit(max(0, settings.ai_max_context_messages - 1))
                )
            )
            recent_rows.reverse()

        chat_history = [ChatMessage(role=m.role, content=m.content) for m in recent_rows]
        chat_history.append(ChatMessage(role="user", content=cleaned))

        learner_ctx = build_learner_context(
            db,
            user,
            cefr_level=cefr_level,
            language_code=language_code,
            level_code=level_code,
            curriculum_id=curriculum_id,
            lesson_id=lesson_id,
        )
        system_prompt = build_system_prompt(
            mode=mode,
            cefr_level=cefr_level,
            topic=topic,
            learner_ctx=learner_ctx,
            language_code=language_code,
            level_code=level_code,
        )

        try:
            ai_res = manager.generate(
                system_prompt=system_prompt,
                messages=chat_history,
                max_tokens=700,
                temperature=0.35 if mode in ("writing", "correct", "learning", "explain", "grammar", "vocabulary") else 0.5,
            )
        except ProviderAuthError as exc:
            db.add(AIUsageLog(user_id=user.id, conversation_id=conv.id if conv else None, mode=mode, provider=exc.provider, model="", status="error"))
            db.commit()
            raise HTTPException(503, "Cấu hình khóa API của nhà cung cấp AI trên máy chủ không hợp lệ. Vui lòng báo quản trị viên.") from exc
        except ProviderBadRequestError as exc:
            db.add(AIUsageLog(user_id=user.id, conversation_id=conv.id if conv else None, mode=mode, provider=exc.provider, model="", status="error"))
            db.commit()
            raise HTTPException(400, "Yêu cầu gửi tới AI không hợp lệ. Hãy rút gọn hoặc thử lại.") from exc
        except AllProvidersUnavailableError as exc:
            db.add(AIUsageLog(user_id=user.id, conversation_id=conv.id if conv else None, mode=mode, provider="none", model="", status="error"))
            db.commit()
            raise HTTPException(503, str(exc)) from exc

        safe_reply = sanitize_ai_output(
            ai_res.text,
            secrets=(settings.gemini_api_key, settings.groq_api_key),
        )

        moment = now()
        if conv is None:
            conv = AIConversation(
                user_id=user.id,
                mode=mode,
                cefr_level=cefr_level[:8],
                language_code=language_code,
                level_code=level_code,
                curriculum_id=curriculum_id,
                lesson_id=lesson_id,
                topic=topic,
                title=spec.get("title") or (cleaned[:60] + ("…" if len(cleaned) > 60 else "")),
                created_at=moment,
                updated_at=moment,
            )
            db.add(conv)
            db.flush()

        user_msg = AIMessage(conversation_id=conv.id, user_id=user.id, role="user", content=cleaned, created_at=moment)
        assistant_msg = AIMessage(
            conversation_id=conv.id,
            user_id=user.id,
            role="assistant",
            content=safe_reply,
            provider=ai_res.provider,
            model=ai_res.model,
            created_at=now(),
        )
        if conv.title in ("Cuộc trò chuyện mới", "") or conv.title.startswith("Phiên "):
            conv.title = cleaned[:60] + ("…" if len(cleaned) > 60 else "")
        conv.updated_at = assistant_msg.created_at

        db.add_all([
            user_msg,
            assistant_msg,
            AIUsageLog(
                user_id=user.id,
                conversation_id=conv.id,
                mode=conv.mode,
                provider=ai_res.provider,
                model=ai_res.model,
                status="fallback" if ai_res.used_fallback else "success",
                prompt_tokens=ai_res.prompt_tokens,
                completion_tokens=ai_res.completion_tokens,
                latency_ms=ai_res.latency_ms,
                created_at=assistant_msg.created_at,
            ),
        ])
        db.commit()
        db.refresh(conv)
        db.refresh(user_msg)
        db.refresh(assistant_msg)

        return {
            "conversation": _serialize_conversation(conv),
            "user_message": _serialize_message(user_msg),
            "assistant_message": _serialize_message(assistant_msg),
            "used_fallback": ai_res.used_fallback,
            "usage": _usage_summary(db, user.id),
        }


@router.get("/status")
def status(
    language_code: str = Query("en", max_length=8),
    level_code: str = Query("A1", max_length=24),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
    manager: AIProviderManager = Depends(get_provider_manager),
):
    ctx = build_learner_context(db, user, cefr_level="A1", language_code=language_code, level_code=level_code)

    # Catalog of all 7 languages x 41 levels from real DB
    langs = db.scalars(select(Language).where(Language.is_active.is_(True)).order_by(Language.sort_order)).all()
    levels = db.scalars(
        select(ProficiencyLevel)
        .where(ProficiencyLevel.is_active.is_(True))
        .order_by(ProficiencyLevel.language_code, ProficiencyLevel.sort_order)
    ).all()
    lv_by_lang: dict[str, list[dict]] = {}
    for lv in levels:
        lv_by_lang.setdefault(lv.language_code, []).append({
            "code": lv.code,
            "name": lv.name,
            "framework": lv.framework,
        })

    # User's real enrolled curricula
    enrolled_rows = db.execute(
        select(Curriculum.id, Curriculum.slug, Curriculum.title, Curriculum.language_code, ProficiencyLevel.code)
        .join(UserCurriculumEnrollment, UserCurriculumEnrollment.curriculum_id == Curriculum.id)
        .join(ProficiencyLevel, Curriculum.level_id == ProficiencyLevel.id)
        .where(UserCurriculumEnrollment.user_id == user.id, Curriculum.status == "published")
        .order_by(UserCurriculumEnrollment.last_accessed_at.desc())
        .limit(10)
    ).all()

    mistakes_count = db.scalar(
        select(func.count(UserLearningMistake.id)).where(UserLearningMistake.user_id == user.id)
    ) or 0

    return {
        "cefr_scope": "A1",
        "supported_levels": list(SUPPORTED_CEFR_LEVELS),
        "multilingual_enabled": True,
        "languages": [
            {
                "code": lg.code,
                "name": lg.name,
                "native_name": lg.native_name,
                "flag_emoji": lg.flag_emoji,
                "proficiency_system": lg.proficiency_system,
                "levels": lv_by_lang.get(lg.code, []),
            }
            for lg in langs
        ],
        "enrolled_curricula": [
            {"id": r[0], "slug": r[1], "title": r[2], "language_code": r[3], "level_code": r[4]}
            for r in enrolled_rows
        ],
        "recent_mistakes_count": int(mistakes_count),
        "provider_status": manager.status(),
        "usage": _usage_summary(db, user.id),
        "modes": [{"id": k, **v} for k, v in MODE_META.items()],
        "conversation_topics": [{"id": k, "label": v["label"]} for k, v in CONVERSATION_TOPICS.items()],
        "learner_context": {
            "language_code": ctx["language_code"],
            "level_code": ctx["level_code"],
            "framework": ctx["framework"],
            "curriculum_title": ctx["curriculum_title"],
            "lessons_completed": ctx["lessons_completed"],
            "lessons_total": ctx["lessons_total"],
            "weak_skills": ctx["weak_skills"],
            "due_words": ctx["due_words"],
            "placement_level": ctx["placement_level"],
            "official_a1_words": ctx["official_a1_words"],
            "official_a1_grammar": ctx["official_a1_grammar"],
            "relevant_vocabulary": ctx["relevant_vocabulary"],
            "relevant_grammar": ctx["relevant_grammar"],
            "recent_mistakes": ctx["recent_mistakes"],
        },
    }


@router.get("/conversations")
def list_conversations(
    mode: ModeType | None = Query(None),
    language_code: str | None = Query(None, max_length=8),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    stmt = select(AIConversation).where(AIConversation.user_id == user.id)
    if mode is not None:
        stmt = stmt.where(AIConversation.mode == mode)
    if language_code is not None:
        stmt = stmt.where(AIConversation.language_code == language_code.strip().lower())
    rows = db.scalars(stmt.order_by(AIConversation.updated_at.desc()).offset(offset).limit(limit)).all()
    return [_serialize_conversation(c) for c in rows]


@router.get("/mistakes")
def list_learning_mistakes(
    language_code: str | None = Query(None, max_length=8),
    limit: int = Query(20, ge=1, le=100),
    offset: int = Query(0, ge=0),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    stmt = select(UserLearningMistake).where(UserLearningMistake.user_id == user.id)
    if language_code:
        stmt = stmt.where(UserLearningMistake.language_code == language_code.strip().lower())
    rows = db.scalars(stmt.order_by(UserLearningMistake.created_at.desc()).offset(offset).limit(limit)).all()
    return [
        {
            "id": m.id,
            "language_code": m.language_code,
            "level_code": m.level_code,
            "category": m.category,
            "source_type": m.source_type,
            "lesson_id": m.lesson_id,
            "prompt_snippet": m.prompt_snippet,
            "expected_answer": m.expected_answer,
            "created_at": m.created_at,
        }
        for m in rows
    ]


@router.post("/conversations", status_code=201)
def create_conversation(
    data: CreateConversation,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    is_legacy_a1 = data.language_code is None and data.level_code is None
    # Legacy Part 10 compatibility: if neither language_code nor level_code was sent, enforce A1-only legacy contract
    if is_legacy_a1:
        level = data.cefr_level.strip().upper()
        if level not in SUPPORTED_CEFR_LEVELS:
            raise HTTPException(
                422,
                "Hãy truyền language_code và level_code để dùng AI Tutor đa ngôn ngữ (hoặc dùng cefr_level='A1' cho chế độ cũ).",
            )
        lang_code = "en"
        level_code = "A1"
        cefr_val = "A1"
    else:
        req_lang = (data.language_code or "en").strip().lower()
        req_level = data.level_code or data.cefr_level or "A1"
        lang_obj, level_obj = resolve_language_and_level(db, req_lang, req_level)
        if lang_obj is None:
            raise HTTPException(422, f"Ngôn ngữ '{req_lang}' không được hỗ trợ.")
        if level_obj is None:
            raise HTTPException(422, f"Cấp độ '{req_level}' không thuộc hệ thống chuẩn của {lang_obj.name}.")
        lang_code = lang_obj.code
        level_code = level_obj.code
        cefr_val = level_code[:8] if level_obj.framework.startswith("CEFR") else "A1"

    curr_id, lesson_id = _validate_curriculum_lesson_binding(
        db,
        language_code=lang_code,
        curriculum_id=data.curriculum_id,
        lesson_id=data.lesson_id,
    )

    if data.mode == "conversation":
        try:
            topic = validate_conversation_topic(
                data.topic,
                allow_custom=not is_legacy_a1,
                has_lesson_binding=lesson_id is not None,
            )
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc
    else:
        topic = sanitize_user_text(data.topic, max_length=100)

    if data.mode == "conversation":
        topic_label = CONVERSATION_TOPICS[topic]["label"] if topic in CONVERSATION_TOPICS else topic[:75]
        default_title = f"Hội thoại ({lang_code.upper()} {level_code}): {topic_label}"
    else:
        default_title = f"Phiên {MODE_META[data.mode]['label']} ({lang_code.upper()} {level_code})"
    title = sanitize_user_text(data.title, max_length=120) or default_title
    moment = now()
    conv = AIConversation(
        user_id=user.id,
        mode=data.mode,
        cefr_level=cefr_val,
        language_code=lang_code,
        level_code=level_code,
        curriculum_id=curr_id,
        lesson_id=lesson_id,
        topic=topic,
        title=title,
        created_at=moment,
        updated_at=moment,
    )
    db.add(conv)
    db.commit()
    db.refresh(conv)
    return _serialize_conversation(conv)


@router.get("/conversations/{conversation_id}")
def get_conversation(
    conversation_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    conv = _owned_conversation(db, user, conversation_id)
    msgs = db.scalars(
        select(AIMessage)
        .where(AIMessage.conversation_id == conv.id, AIMessage.user_id == user.id)
        .order_by(AIMessage.id.asc())
    ).all()
    return {
        **_serialize_conversation(conv),
        "messages": [_serialize_message(m) for m in msgs],
    }


@router.delete("/conversations/{conversation_id}")
def delete_conversation(
    conversation_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    conv = _owned_conversation(db, user, conversation_id)
    db.delete(conv)
    db.commit()
    return {"message": "Đã xóa cuộc trò chuyện."}


@router.post("/conversations/{conversation_id}/messages")
def send_message(
    conversation_id: int,
    data: SendMessage,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
    manager: AIProviderManager = Depends(get_provider_manager),
):
    conv = _owned_conversation(db, user, conversation_id)
    return _run_turn(db=db, user=user, conv=conv, user_text=data.content, manager=manager)


@router.post("/writing/check")
def check_writing(
    data: WritingCheck,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
    manager: AIProviderManager = Depends(get_provider_manager),
):
    conv: AIConversation | None = None
    if data.conversation_id is not None:
        conv = _owned_conversation(db, user, data.conversation_id)
        if conv.mode not in ("writing", "correct"):
            raise HTTPException(422, "Cuộc trò chuyện này không thuộc chế độ Sửa viết.")
    lang_obj, level_obj = resolve_language_and_level(db, data.language_code, data.level_code)
    lang_code = lang_obj.code if lang_obj else "en"
    level_code = level_obj.code if level_obj else "A1"
    return _run_turn(
        db=db,
        user=user,
        conv=conv,
        user_text=data.text,
        manager=manager,
        new_conv_spec={
            "mode": "writing",
            "cefr_level": level_code[:8] if (level_obj and level_obj.framework.startswith("CEFR")) else "A1",
            "language_code": lang_code,
            "level_code": level_code,
            "topic": "",
            "title": f"Phiên Sửa viết ({lang_code.upper()} {level_code})",
        },
    )


@router.post("/vocabulary/practice")
def practice_vocabulary(
    data: VocabularyPractice,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
    manager: AIProviderManager = Depends(get_provider_manager),
):
    lang_obj, level_obj = resolve_language_and_level(db, data.language_code, data.level_code)
    lang_code = lang_obj.code if lang_obj else "en"
    level_code = level_obj.code if level_obj else "A1"

    word = sanitize_user_text(data.word, max_length=80)
    extra = sanitize_user_text(data.prompt, max_length=400)
    if word and extra:
        prompt_text = f"Từ vựng ({lang_code.upper()} {level_code}): {word}. Yêu cầu: {extra}"
    elif word:
        prompt_text = f"Hãy giải thích từ '{word}' ở trình độ {level_code} (nghĩa, phiên âm, ví dụ) và cho 1 câu hỏi luyện tập ngắn."
    elif extra:
        prompt_text = extra
    else:
        prompt_text = f"Hãy chọn 1 từ vựng {level_code} phù hợp từ tiến độ học của tôi để giải thích và tạo 1 câu hỏi luyện tập ngắn."

    conv: AIConversation | None = None
    if data.conversation_id is not None:
        conv = _owned_conversation(db, user, data.conversation_id)
        if conv.mode != "vocabulary":
            raise HTTPException(422, "Cuộc trò chuyện này không thuộc chế độ Luyện từ vựng.")
    return _run_turn(
        db=db,
        user=user,
        conv=conv,
        user_text=prompt_text,
        manager=manager,
        new_conv_spec={
            "mode": "vocabulary",
            "cefr_level": level_code[:8] if (level_obj and level_obj.framework.startswith("CEFR")) else "A1",
            "language_code": lang_code,
            "level_code": level_code,
            "topic": word,
            "title": f"Từ vựng ({lang_code.upper()} {level_code}): {word}" if word else f"Phiên Từ vựng ({lang_code.upper()} {level_code})",
        },
    )


@router.post("/speaking/feedback")
def speaking_feedback(
    data: SpeakingFeedbackRequest,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
    manager: AIProviderManager = Depends(get_provider_manager),
):
    """Text-based feedback for speaking practice transcripts (explicitly does NOT score acoustic pronunciation)."""
    lang_obj, level_obj = resolve_language_and_level(db, data.language_code, data.level_code)
    if lang_obj is None or level_obj is None:
        raise HTTPException(422, "Ngôn ngữ hoặc cấp độ luyện nói không hợp lệ.")
    curr_id, lesson_id = _validate_curriculum_lesson_binding(
        db, language_code=lang_obj.code, curriculum_id=data.curriculum_id, lesson_id=data.lesson_id
    )
    conv: AIConversation | None = None
    if data.conversation_id is not None:
        conv = _owned_conversation(db, user, data.conversation_id)

    transcript = sanitize_user_text(data.transcript, max_length=1500)
    target = sanitize_user_text(data.target_prompt, max_length=400)
    user_prompt = (
        f"[Luyện nói {lang_obj.native_name} {level_obj.code}] "
        f"{f'Câu hỏi mẫu: {target}. ' if target else ''}"
        f"Bản ghi câu trả lời của tôi: \"{transcript}\". "
        "Hãy nhận xét từ vựng, ngữ pháp và gợi ý 1 cách nói tự nhiên hơn (không chấm phát âm âm học vì đây là văn bản)."
    )
    result = _run_turn(
        db=db,
        user=user,
        conv=conv,
        user_text=user_prompt,
        manager=manager,
        new_conv_spec={
            "mode": "correct",
            "cefr_level": level_obj.code[:8] if level_obj.framework.startswith("CEFR") else "A1",
            "language_code": lang_obj.code,
            "level_code": level_obj.code,
            "curriculum_id": curr_id,
            "lesson_id": lesson_id,
            "topic": "speaking",
            "title": f"Luyện nói ({lang_obj.code.upper()} {level_obj.code})",
        },
    )
    return {
        **result,
        "pronunciation_evaluated": False,
        "evaluation_scope": "text_grammar_vocabulary_expression",
        "disclaimer": "Phản hồi được phân tích từ văn bản/transcript (ngữ pháp, từ vựng, diễn đạt); chưa chấm phát âm âm học.",
    }
