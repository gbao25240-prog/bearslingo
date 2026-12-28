"""SQLAlchemy models for BEARLINGO Part 13 – Admin, CMS & Immutable Audit Logs."""

from datetime import datetime

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Index, Integer, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models.user import now

PUBLISH_STATUSES = ("draft", "published", "archived")


class CMSCourse(Base):
    __tablename__ = "cms_courses"
    __table_args__ = (
        CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_cms_courses_status"),
        Index("ix_cms_courses_status", "status"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(60), unique=True)
    language: Mapped[str] = mapped_column(String(8), default="en")
    framework: Mapped[str] = mapped_column(String(30), default="CEFR")
    cefr_level: Mapped[str] = mapped_column(String(20), default="A1")
    title: Mapped[str] = mapped_column(String(160))
    description: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[str] = mapped_column(String(16), default="draft")
    created_by: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)


class CMSLesson(Base):
    __tablename__ = "cms_lessons"
    __table_args__ = (
        CheckConstraint("lesson_type IN ('vocab', 'grammar', 'practice')", name="ck_cms_lessons_type"),
        CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_cms_lessons_status"),
        CheckConstraint("sort_order >= 0", name="ck_cms_lessons_sort"),
        Index("ix_cms_lessons_course_order", "course_id", "sort_order"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    course_id: Mapped[int] = mapped_column(ForeignKey("cms_courses.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(160))
    topic: Mapped[str] = mapped_column(String(100), default="")
    unit: Mapped[str] = mapped_column(String(100), default="")
    lesson_type: Mapped[str] = mapped_column(String(20), default="vocab")
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    content: Mapped[dict] = mapped_column(JSONB, default=dict)
    status: Mapped[str] = mapped_column(String(16), default="draft")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)


class CMSVocabulary(Base):
    __tablename__ = "cms_vocabularies"
    __table_args__ = (
        CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_cms_vocabularies_status"),
        Index("uq_cms_vocab_lang_level_word", "language", "cefr_level", "word", unique=True),
        Index("ix_cms_vocab_topic_status", "topic", "status"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    language: Mapped[str] = mapped_column(String(8), default="en")
    cefr_level: Mapped[str] = mapped_column(String(20), default="A1")
    word: Mapped[str] = mapped_column(String(80))
    reading: Mapped[str] = mapped_column(String(100), default="")
    pos: Mapped[str] = mapped_column(String(40), default="")
    meaning: Mapped[str] = mapped_column(String(200))
    example: Mapped[str] = mapped_column(Text, default="")
    example_vi: Mapped[str] = mapped_column(Text, default="")
    topic: Mapped[str] = mapped_column(String(100), default="")
    note: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[str] = mapped_column(String(16), default="draft")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class CMSSkillContent(Base):
    """Managed content for Grammar, Listening, and Reading skills."""

    __tablename__ = "cms_skill_contents"
    __table_args__ = (
        CheckConstraint("skill IN ('grammar', 'listening', 'reading')", name="ck_cms_skill_contents_skill"),
        CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_cms_skill_contents_status"),
        Index("ix_cms_skill_contents_skill_status", "skill", "status"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    skill: Mapped[str] = mapped_column(String(16))
    language: Mapped[str] = mapped_column(String(8), default="en")
    cefr_level: Mapped[str] = mapped_column(String(20), default="A1")
    title: Mapped[str] = mapped_column(String(160))
    topic: Mapped[str] = mapped_column(String(100), default="")
    explanation: Mapped[str] = mapped_column(Text, default="")
    audio_url: Mapped[str] = mapped_column(String(500), default="")
    transcript: Mapped[list] = mapped_column(JSONB, default=list)
    examples: Mapped[list] = mapped_column(JSONB, default=list)
    questions: Mapped[list] = mapped_column(JSONB, default=list)
    status: Mapped[str] = mapped_column(String(16), default="draft")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)


class CMSQuestion(Base):
    """Question Bank & Placement Test question items."""

    __tablename__ = "cms_questions"
    __table_args__ = (
        CheckConstraint("bank_type IN ('practice', 'placement')", name="ck_cms_questions_bank_type"),
        CheckConstraint("skill IN ('vocabulary', 'grammar', 'listening', 'reading')", name="ck_cms_questions_skill"),
        CheckConstraint("difficulty >= 1 AND difficulty <= 3", name="ck_cms_questions_difficulty"),
        CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_cms_questions_status"),
        Index("ix_cms_questions_bank_skill_status", "bank_type", "skill", "status"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    bank_type: Mapped[str] = mapped_column(String(16), default="practice")
    language: Mapped[str] = mapped_column(String(8), default="en")
    cefr_level: Mapped[str] = mapped_column(String(20), default="A1")
    skill: Mapped[str] = mapped_column(String(16))
    difficulty: Mapped[int] = mapped_column(Integer, default=1)
    prompt: Mapped[str] = mapped_column(Text)
    options: Mapped[list] = mapped_column(JSONB, default=list)
    correct_answer: Mapped[str] = mapped_column(String(240))
    explanation: Mapped[str] = mapped_column(Text, default="")
    audio_text: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[str] = mapped_column(String(16), default="draft")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class AdminAuditLog(Base):
    """Append-only audit trail for all administrative mutations."""

    __tablename__ = "admin_audit_logs"
    __table_args__ = (
        CheckConstraint("result IN ('success', 'failure')", name="ck_admin_audit_logs_result"),
        Index("ix_admin_audit_logs_created", "created_at"),
        Index("ix_admin_audit_logs_actor_created", "actor_id", "created_at"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    actor_id: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    actor_email: Mapped[str] = mapped_column(String(254))
    action: Mapped[str] = mapped_column(String(64))
    target_type: Mapped[str] = mapped_column(String(48))
    target_id: Mapped[str] = mapped_column(String(80), default="")
    result: Mapped[str] = mapped_column(String(16), default="success")
    details: Mapped[dict] = mapped_column(JSONB, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
