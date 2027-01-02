from datetime import datetime

from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKey, Index, Integer, JSON, String
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models.user import now


class UserLanguage(Base):
    __tablename__ = "user_languages"
    __table_args__ = (
        CheckConstraint(
            "daily_lessons_target >= 1 AND daily_lessons_target <= 20",
            name="ck_user_languages_daily_lessons_target",
        ),
        CheckConstraint(
            "daily_reviews_target >= 0 AND daily_reviews_target <= 200",
            name="ck_user_languages_daily_reviews_target",
        ),
    )

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    language: Mapped[str] = mapped_column(String(8), primary_key=True)
    framework: Mapped[str] = mapped_column(String(30))
    level: Mapped[str] = mapped_column(String(20))
    daily_minutes: Mapped[int]
    goal: Mapped[str] = mapped_column(String(200))
    daily_lessons_target: Mapped[int] = mapped_column(Integer, default=1, server_default="1")
    daily_reviews_target: Mapped[int] = mapped_column(Integer, default=10, server_default="10")
    preferred_activities: Mapped[list] = mapped_column(
        JSON().with_variant(JSONB, "postgresql"), default=list
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class LessonProgress(Base):
    __tablename__ = "lesson_progress"
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    lesson_key: Mapped[str] = mapped_column(String(100), primary_key=True)
    completed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class UserLessonSession(Base):
    """Server-authoritative checkpoint for Continue Learning & cross-device session recovery (Part 31)."""

    __tablename__ = "user_lesson_sessions"
    __table_args__ = (
        CheckConstraint(
            "current_section IN ('overview', 'vocabulary', 'grammar', 'reading', 'listening', 'speaking', 'writing', 'exercises')",
            name="ck_user_lesson_sessions_section",
        ),
        CheckConstraint("current_exercise_index >= 0", name="ck_user_lesson_sessions_ex_idx"),
        CheckConstraint(
            "session_status IN ('in_progress', 'completed')",
            name="ck_user_lesson_sessions_status",
        ),
        CheckConstraint("revision >= 1", name="ck_user_lesson_sessions_revision"),
        Index("ix_user_lesson_sessions_user_lang_activity", "user_id", "language_code", "last_activity_at"),
    )

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    lesson_id: Mapped[int] = mapped_column(ForeignKey("curriculum_lessons.id", ondelete="CASCADE"), primary_key=True)
    language_code: Mapped[str] = mapped_column(String(8), index=True)
    current_section: Mapped[str] = mapped_column(String(32), default="overview", server_default="overview")
    current_exercise_index: Mapped[int] = mapped_column(Integer, default=0, server_default="0")
    draft_answers_json: Mapped[dict] = mapped_column(
        JSON().with_variant(JSONB, "postgresql"), default=dict
    )
    session_status: Mapped[str] = mapped_column(String(20), default="in_progress", server_default="in_progress")
    revision: Mapped[int] = mapped_column(Integer, default=1, server_default="1")
    content_hash: Mapped[str] = mapped_column(String(32), default="", server_default="")
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    last_activity_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
