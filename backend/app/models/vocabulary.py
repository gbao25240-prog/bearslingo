"""SQLAlchemy models for BEARLINGO Part 25A – Unified Multilingual Vocabulary Core & SRS State."""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models.user import now

VOCAB_STATUSES = ("draft", "review", "published", "archived")
VOCAB_SOURCES = ("curriculum", "legacy_content", "cms", "manual")
LESSON_VOCAB_ROLES = ("required", "extension", "reading_highlight", "review")
LEARNING_STATUSES = ("new", "learning", "reviewing", "mastered")


class VocabularyEntry(Base):
    """Canonical, language-aware vocabulary entry reusable across lessons and levels."""

    __tablename__ = "vocabulary_entries"
    __table_args__ = (
        UniqueConstraint(
            "language_code",
            "normalized_word",
            "pos",
            "sense_key",
            name="uq_vocab_entry_identity",
        ),
        CheckConstraint(
            "status IN ('draft', 'review', 'published', 'archived')",
            name="ck_vocab_entries_status",
        ),
        CheckConstraint(
            "source_type IN ('curriculum', 'legacy_content', 'cms', 'manual')",
            name="ck_vocab_entries_source",
        ),
        CheckConstraint(
            "difficulty_rank >= 1 AND difficulty_rank <= 10",
            name="ck_vocab_entries_diff_rank",
        ),
        Index("ix_vocab_lang_level_status", "language_code", "level_id", "status"),
        Index("ix_vocab_lang_diff_status", "language_code", "difficulty_rank", "status"),
        Index("ix_vocab_lang_norm_word", "language_code", "normalized_word"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    language_code: Mapped[str] = mapped_column(
        ForeignKey("languages.code", ondelete="CASCADE"),
        index=True,
    )
    level_id: Mapped[int | None] = mapped_column(
        ForeignKey("proficiency_levels.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    canonical_key: Mapped[str] = mapped_column(String(220), unique=True, index=True)
    word: Mapped[str] = mapped_column(String(160))
    normalized_word: Mapped[str] = mapped_column(String(160))
    search_text: Mapped[str] = mapped_column(String(360), default="")
    meaning: Mapped[str] = mapped_column(String(320))
    pos: Mapped[str] = mapped_column(String(48), default="")
    sense_key: Mapped[str] = mapped_column(String(32), default="s1")
    pronunciation: Mapped[str] = mapped_column(String(160), default="")
    phonetic: Mapped[str] = mapped_column(String(160), default="")
    example_sentence: Mapped[str] = mapped_column(Text, default="")
    example_translation: Mapped[str] = mapped_column(Text, default="")
    collocations: Mapped[list] = mapped_column(JSONB, default=list)
    language_metadata: Mapped[dict] = mapped_column(JSONB, default=dict)
    difficulty_level: Mapped[str] = mapped_column(String(24), default="")
    difficulty_rank: Mapped[int] = mapped_column(Integer, default=1)
    topic: Mapped[str] = mapped_column(String(120), default="")
    source_type: Mapped[str] = mapped_column(String(32), default="curriculum")
    legacy_word_id: Mapped[str | None] = mapped_column(String(80), nullable=True, index=True)
    legacy_cms_id: Mapped[int | None] = mapped_column(Integer, nullable=True, index=True)
    is_manually_edited: Mapped[bool] = mapped_column(Boolean, default=False)
    status: Mapped[str] = mapped_column(String(16), default="published")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class CurriculumLessonVocabulary(Base):
    """Many-to-many link between canonical vocabulary entries and curriculum lessons."""

    __tablename__ = "curriculum_lesson_vocabulary"
    __table_args__ = (
        UniqueConstraint("lesson_id", "vocabulary_id", name="uq_lesson_vocab_pair"),
        CheckConstraint("teaching_order >= 0", name="ck_lesson_vocab_order"),
        CheckConstraint(
            "role IN ('required', 'extension', 'reading_highlight', 'review')",
            name="ck_lesson_vocab_role",
        ),
        Index("ix_lesson_vocab_lesson_order", "lesson_id", "teaching_order"),
        Index("ix_lesson_vocab_vocab_id", "vocabulary_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    lesson_id: Mapped[int] = mapped_column(
        ForeignKey("curriculum_lessons.id", ondelete="CASCADE"),
    )
    vocabulary_id: Mapped[int] = mapped_column(
        ForeignKey("vocabulary_entries.id", ondelete="CASCADE"),
    )
    teaching_order: Mapped[int] = mapped_column(Integer, default=1)
    role: Mapped[str] = mapped_column(String(24), default="required")
    context_note: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class UserVocabularyState(Base):
    """Per-user unified vocabulary progress, favorites, mastery, and deterministic SM-2 SRS state."""

    __tablename__ = "user_vocabulary_states"
    __table_args__ = (
        CheckConstraint(
            "learning_status IN ('new', 'learning', 'reviewing', 'mastered')",
            name="ck_user_vocab_learning_status",
        ),
        CheckConstraint(
            "mastery_score >= 0 AND mastery_score <= 100",
            name="ck_user_vocab_mastery_score",
        ),
        CheckConstraint("review_interval_days >= 0", name="ck_user_vocab_interval"),
        CheckConstraint(
            "ease_factor >= 1.30 AND ease_factor <= 3.50",
            name="ck_user_vocab_ease_factor",
        ),
        CheckConstraint("correct_count >= 0", name="ck_user_vocab_correct_cnt"),
        CheckConstraint("incorrect_count >= 0", name="ck_user_vocab_incorrect_cnt"),
        CheckConstraint("consecutive_correct >= 0", name="ck_user_vocab_consec_cnt"),
        Index("ix_user_vocab_due", "user_id", "next_review_at"),
        Index("ix_user_vocab_fav", "user_id", "is_favorite"),
        Index("ix_user_vocab_status", "user_id", "learning_status"),
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        primary_key=True,
    )
    vocabulary_id: Mapped[int] = mapped_column(
        ForeignKey("vocabulary_entries.id", ondelete="CASCADE"),
        primary_key=True,
    )
    is_favorite: Mapped[bool] = mapped_column(Boolean, default=False)
    learning_status: Mapped[str] = mapped_column(String(20), default="new")
    mastery_score: Mapped[int] = mapped_column(Integer, default=0)
    review_interval_days: Mapped[int] = mapped_column(Integer, default=0)
    ease_factor: Mapped[Decimal] = mapped_column(Numeric(4, 2), default=Decimal("2.50"))
    next_review_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    last_reviewed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    correct_count: Mapped[int] = mapped_column(Integer, default=0)
    incorrect_count: Mapped[int] = mapped_column(Integer, default=0)
    consecutive_correct: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
