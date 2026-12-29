"""SQLAlchemy models for BEARLINGO Part 10 & Part 18 – Multilingual AI Tutor & Error Tracking."""

from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models.user import now

# Preserve all Part 10 modes + add all Part 18 modes
VALID_MODES = (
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
)

MISTAKE_CATEGORIES = (
    "vocabulary",
    "grammar",
    "sentence_structure",
    "reading",
    "listening",
)


class AIConversation(Base):
    __tablename__ = "ai_conversations"
    __table_args__ = (
        CheckConstraint(
            "mode IN ('chat', 'learning', 'conversation', 'writing', 'vocabulary', "
            "'explain', 'practice', 'correct', 'grammar', 'lesson_assistant')",
            name="ck_ai_conversations_mode",
        ),
        Index("ix_ai_conversations_user_updated", "user_id", "updated_at"),
        Index("ix_ai_conversations_user_lang", "user_id", "language_code", "updated_at"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    mode: Mapped[str] = mapped_column(String(24), default="chat")
    cefr_level: Mapped[str] = mapped_column(String(8), default="A1")
    language_code: Mapped[str] = mapped_column(String(8), default="en")
    level_code: Mapped[str] = mapped_column(String(24), default="A1")
    curriculum_id: Mapped[int | None] = mapped_column(
        ForeignKey("curricula.id", ondelete="SET NULL"), nullable=True
    )
    lesson_id: Mapped[int | None] = mapped_column(
        ForeignKey("curriculum_lessons.id", ondelete="SET NULL"), nullable=True
    )
    topic: Mapped[str] = mapped_column(String(100), default="")
    title: Mapped[str] = mapped_column(String(120), default="Cuộc trò chuyện mới")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class AIMessage(Base):
    __tablename__ = "ai_messages"
    __table_args__ = (
        CheckConstraint("role IN ('user', 'assistant')", name="ck_ai_messages_role"),
        Index("ix_ai_messages_conv_created", "conversation_id", "created_at"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    conversation_id: Mapped[int] = mapped_column(
        ForeignKey("ai_conversations.id", ondelete="CASCADE"), index=True
    )
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    role: Mapped[str] = mapped_column(String(16))
    content: Mapped[str] = mapped_column(Text)
    provider: Mapped[str | None] = mapped_column(String(20), nullable=True)
    model: Mapped[str | None] = mapped_column(String(80), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class AIUsageLog(Base):
    __tablename__ = "ai_usage_logs"
    __table_args__ = (
        CheckConstraint("status IN ('success', 'fallback', 'error')", name="ck_ai_usage_logs_status"),
        CheckConstraint("prompt_tokens >= 0", name="ck_ai_usage_logs_prompt_tokens"),
        CheckConstraint("completion_tokens >= 0", name="ck_ai_usage_logs_completion_tokens"),
        CheckConstraint("latency_ms >= 0", name="ck_ai_usage_logs_latency_ms"),
        Index("ix_ai_usage_logs_user_created", "user_id", "created_at"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    conversation_id: Mapped[int | None] = mapped_column(
        ForeignKey("ai_conversations.id", ondelete="SET NULL"), nullable=True
    )
    mode: Mapped[str] = mapped_column(String(24))
    provider: Mapped[str] = mapped_column(String(20))
    model: Mapped[str] = mapped_column(String(80), default="")
    status: Mapped[str] = mapped_column(String(20))
    prompt_tokens: Mapped[int] = mapped_column(Integer, default=0)
    completion_tokens: Mapped[int] = mapped_column(Integer, default=0)
    latency_ms: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class UserLearningMistake(Base):
    """Per-user error tracking for adaptive multilingual AI Tutor practice."""

    __tablename__ = "user_learning_mistakes"
    __table_args__ = (
        CheckConstraint(
            "category IN ('vocabulary', 'grammar', 'sentence_structure', 'reading', 'listening')",
            name="ck_user_learning_mistakes_cat",
        ),
        CheckConstraint("source_type IN ('exercise', 'ai_tutor')", name="ck_user_learning_mistakes_src"),
        Index("ix_user_mistakes_user_lang_created", "user_id", "language_code", "created_at"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    language_code: Mapped[str] = mapped_column(String(8), default="en")
    level_code: Mapped[str] = mapped_column(String(24), default="A1")
    category: Mapped[str] = mapped_column(String(24), default="grammar")
    source_type: Mapped[str] = mapped_column(String(16), default="exercise")
    lesson_id: Mapped[int | None] = mapped_column(
        ForeignKey("curriculum_lessons.id", ondelete="SET NULL"), nullable=True
    )
    prompt_snippet: Mapped[str] = mapped_column(String(240), default="")
    mistake_detail: Mapped[str] = mapped_column(Text, default="")
    expected_answer: Mapped[str] = mapped_column(String(240), default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
