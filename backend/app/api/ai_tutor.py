"""Authenticated FastAPI endpoints for BEARLINGO Part 10 – AI Tutor."""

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
from app.models.ai_tutor import AIConversation, AIMessage, AIUsageLog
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
    sanitize_ai_output,
    sanitize_user_text,
)

router = APIRouter(prefix="/ai-tutor")

ModeType = Literal["chat", "learning", "conversation", "writing", "vocabulary"]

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


class SendMessage(Strict):
    content: str = Field(min_length=1, max_length=1500)


class WritingCheck(Strict):
    text: str = Field(min_length=1, max_length=1500)
    conversation_id: int | None = None


class VocabularyPractice(Strict):
    word: str = Field(default="", max_length=80)
    prompt: str = Field(default="", max_length=400)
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

    mode = conv.mode if conv is not None else (new_conv_spec or {}).get("mode", "chat")
    cefr_level = conv.cefr_level if conv is not None else (new_conv_spec or {}).get("cefr_level", "A1")
    topic = conv.topic if conv is not None else (new_conv_spec or {}).get("topic", "")

    with _reserve_user_quota(db, user):
        # Load bounded recent history for conversation context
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

        learner_ctx = build_learner_context(db, user, cefr_level=cefr_level)
        system_prompt = build_system_prompt(
            mode=mode,
            cefr_level=cefr_level,
            topic=topic,
            learner_ctx=learner_ctx,
        )

        try:
            ai_res = manager.generate(
                system_prompt=system_prompt,
                messages=chat_history,
                max_tokens=700,
                temperature=0.35 if mode in ("writing", "learning", "vocabulary") else 0.5,
            )
        except ProviderAuthError as exc:
            db.add(
                AIUsageLog(
                    user_id=user.id,
                    conversation_id=conv.id if conv is not None else None,
                    mode=mode,
                    provider=exc.provider,
                    model="",
                    status="error",
                )
            )
            db.commit()
            raise HTTPException(
                503,
                "Cấu hình khóa API của nhà cung cấp AI trên máy chủ không hợp lệ. Vui lòng báo quản trị viên.",
            ) from exc
        except ProviderBadRequestError as exc:
            db.add(
                AIUsageLog(
                    user_id=user.id,
                    conversation_id=conv.id if conv is not None else None,
                    mode=mode,
                    provider=exc.provider,
                    model="",
                    status="error",
                )
            )
            db.commit()
            raise HTTPException(400, "Yêu cầu gửi tới AI không hợp lệ. Hãy rút gọn hoặc thử lại.") from exc
        except AllProvidersUnavailableError as exc:
            db.add(
                AIUsageLog(
                    user_id=user.id,
                    conversation_id=conv.id if conv is not None else None,
                    mode=mode,
                    provider="none",
                    model="",
                    status="error",
                )
            )
            db.commit()
            raise HTTPException(503, str(exc)) from exc

        safe_reply = sanitize_ai_output(
            ai_res.text,
            secrets=(settings.gemini_api_key, settings.groq_api_key),
        )

        # Persist conversation (if new), both messages, and usage log atomically
        moment = now()
        if conv is None:
            spec = new_conv_spec or {}
            conv = AIConversation(
                user_id=user.id,
                mode=mode,
                cefr_level=cefr_level,
                topic=topic,
                title=spec.get("title") or (cleaned[:60] + ("…" if len(cleaned) > 60 else "")),
                created_at=moment,
                updated_at=moment,
            )
            db.add(conv)
            db.flush()

        user_msg = AIMessage(
            conversation_id=conv.id,
            user_id=user.id,
            role="user",
            content=cleaned,
            created_at=moment,
        )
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
            conv.title = (cleaned[:60] + ("…" if len(cleaned) > 60 else ""))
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
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
    manager: AIProviderManager = Depends(get_provider_manager),
):
    ctx = build_learner_context(db, user, cefr_level="A1")
    return {
        "cefr_scope": "A1",
        "supported_levels": list(SUPPORTED_CEFR_LEVELS),
        "provider_status": manager.status(),
        "usage": _usage_summary(db, user.id),
        "modes": [{"id": k, **v} for k, v in MODE_META.items()],
        "conversation_topics": [
            {"id": k, "label": v["label"]} for k, v in CONVERSATION_TOPICS.items()
        ],
        "learner_context": {
            "lessons_completed": ctx["lessons_completed"],
            "lessons_total": ctx["lessons_total"],
            "weak_skills": ctx["weak_skills"],
            "due_words": ctx["due_words"],
            "placement_level": ctx["placement_level"],
            "official_a1_words": ctx["official_a1_words"],
            "official_a1_grammar": ctx["official_a1_grammar"],
        },
    }


@router.get("/conversations")
def list_conversations(
    mode: ModeType | None = Query(None),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    stmt = select(AIConversation).where(AIConversation.user_id == user.id)
    if mode is not None:
        stmt = stmt.where(AIConversation.mode == mode)
    rows = db.scalars(stmt.order_by(AIConversation.updated_at.desc()).limit(50)).all()
    return [_serialize_conversation(c) for c in rows]


@router.post("/conversations", status_code=201)
def create_conversation(
    data: CreateConversation,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    level = data.cefr_level.strip().upper()
    if level not in SUPPORTED_CEFR_LEVELS:
        raise HTTPException(
            422,
            "BEARLINGO AI Tutor hiện chỉ hỗ trợ trình độ chính thức English A1.",
        )
    topic = sanitize_user_text(data.topic, max_length=100)
    if data.mode == "conversation":
        if topic and topic not in CONVERSATION_TOPICS:
            raise HTTPException(422, "Chủ đề hội thoại A1 không hợp lệ.")
        topic = topic or "introductions"
    default_title = (
        f"Hội thoại: {CONVERSATION_TOPICS[topic]['label']}"
        if data.mode == "conversation" and topic in CONVERSATION_TOPICS
        else f"Phiên {MODE_META[data.mode]['label']}"
    )
    title = sanitize_user_text(data.title, max_length=120) or default_title
    moment = now()
    conv = AIConversation(
        user_id=user.id,
        mode=data.mode,
        cefr_level=level,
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
        if conv.mode != "writing":
            raise HTTPException(422, "Cuộc trò chuyện này không thuộc chế độ Sửa viết.")
    return _run_turn(
        db=db,
        user=user,
        conv=conv,
        user_text=data.text,
        manager=manager,
        new_conv_spec={"mode": "writing", "cefr_level": "A1", "topic": "", "title": "Phiên Sửa viết & Ngữ pháp"},
    )


@router.post("/vocabulary/practice")
def practice_vocabulary(
    data: VocabularyPractice,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
    manager: AIProviderManager = Depends(get_provider_manager),
):
    word = sanitize_user_text(data.word, max_length=80)
    extra = sanitize_user_text(data.prompt, max_length=400)
    if word and extra:
        prompt_text = f"Từ vựng: {word}. Yêu cầu: {extra}"
    elif word:
        prompt_text = f"Hãy giải thích từ '{word}' ở trình độ A1 (nghĩa, phát âm, ví dụ) và cho 1 câu hỏi luyện tập ngắn."
    elif extra:
        prompt_text = extra
    else:
        prompt_text = "Hãy chọn 1 từ vựng A1 phù hợp từ tiến độ học của tôi để giải thích và tạo 1 câu hỏi luyện tập ngắn."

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
            "cefr_level": "A1",
            "topic": word,
            "title": f"Từ vựng: {word}" if word else "Phiên Luyện từ vựng A1",
        },
    )
