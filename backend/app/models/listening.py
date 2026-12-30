"""SQLAlchemy models for BEARLINGO Part 29 – Listening & Pronunciation Engine & Audio Asset Registry."""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models.user import now

AUDIO_SOURCE_TYPES = ("native_recorded", "licensed_external", "browser_tts", "text_only")
AUDIO_QUALITY_STATUSES = ("verified", "draft", "fallback_tts", "needs_native_recording")
LISTENING_ACTIVITY_TYPES = (
    "vocabulary_listening",
    "phrase_recognition",
    "dialogue_comprehension",
    "short_passage",
    "dictation_fill_blank",
)
TRANSCRIPT_POLICIES = ("after_submit", "always_available", "after_first_play")
PRACTICE_MODES = ("speech_recognition", "self_recording", "shadowing_fallback")
CONTENT_STATUSES = ("draft", "published", "archived")


class AudioAsset(Base):
    """Extensible, truthfully classified audio metadata registry supporting future native/licensed audio."""

    __tablename__ = "audio_assets"
    __table_args__ = (
        CheckConstraint(
            "source_type IN ('native_recorded', 'licensed_external', 'browser_tts', 'text_only')",
            name="ck_audio_assets_source_type",
        ),
        CheckConstraint(
            "quality_status IN ('verified', 'draft', 'fallback_tts', 'needs_native_recording')",
            name="ck_audio_assets_quality_status",
        ),
        CheckConstraint(
            "duration_seconds IS NULL OR duration_seconds >= 0",
            name="ck_audio_assets_duration",
        ),
        Index("ix_audio_assets_lang_source", "language_code", "source_type"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    asset_key: Mapped[str] = mapped_column(String(160), unique=True, index=True)
    language_code: Mapped[str] = mapped_column(
        ForeignKey("languages.code", ondelete="CASCADE"),
        index=True,
    )
    level_id: Mapped[int | None] = mapped_column(
        ForeignKey("proficiency_levels.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    source_type: Mapped[str] = mapped_column(String(24), default="browser_tts")
    provider: Mapped[str] = mapped_column(String(64), default="web_speech_api")
    audio_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    voice_name: Mapped[str] = mapped_column(String(120), default="")
    accent: Mapped[str] = mapped_column(String(80), default="")
    transcript: Mapped[str] = mapped_column(Text, default="")
    transcript_translation: Mapped[str] = mapped_column(Text, default="")
    duration_seconds: Mapped[int | None] = mapped_column(Integer, nullable=True)
    license_info: Mapped[str] = mapped_column(String(240), default="")
    quality_status: Mapped[str] = mapped_column(String(32), default="fallback_tts")
    metadata_json: Mapped[dict] = mapped_column(JSONB, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class ListeningActivity(Base):
    """Structured listening comprehension activity linked to language, level, skill, and optional lesson."""

    __tablename__ = "listening_activities"
    __table_args__ = (
        CheckConstraint(
            "activity_type IN ('vocabulary_listening', 'phrase_recognition', 'dialogue_comprehension', 'short_passage', 'dictation_fill_blank')",
            name="ck_listening_activity_type",
        ),
        CheckConstraint(
            "transcript_policy IN ('after_submit', 'always_available', 'after_first_play')",
            name="ck_listening_transcript_policy",
        ),
        CheckConstraint(
            "status IN ('draft', 'published', 'archived')",
            name="ck_listening_status",
        ),
        CheckConstraint(
            "difficulty_rank >= 1 AND difficulty_rank <= 10",
            name="ck_listening_diff_rank",
        ),
        Index("ix_listening_lang_level_status", "language_code", "level_id", "status"),
        Index("ix_listening_lesson_status", "lesson_id", "status"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(160), unique=True, index=True)
    language_code: Mapped[str] = mapped_column(
        ForeignKey("languages.code", ondelete="CASCADE"),
        index=True,
    )
    level_id: Mapped[int | None] = mapped_column(
        ForeignKey("proficiency_levels.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    lesson_id: Mapped[int | None] = mapped_column(
        ForeignKey("curriculum_lessons.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    audio_asset_id: Mapped[int | None] = mapped_column(
        ForeignKey("audio_assets.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    title: Mapped[str] = mapped_column(String(200))
    topic: Mapped[str] = mapped_column(String(120), default="")
    difficulty_level: Mapped[str] = mapped_column(String(24), default="")
    difficulty_rank: Mapped[int] = mapped_column(Integer, default=1)
    activity_type: Mapped[str] = mapped_column(String(32), default="dialogue_comprehension")
    listening_skill: Mapped[str] = mapped_column(String(48), default="detail")
    transcript_policy: Mapped[str] = mapped_column(String(24), default="after_submit")
    instructions: Mapped[str] = mapped_column(Text, default="")
    listening_tips: Mapped[str] = mapped_column(Text, default="")
    questions_json: Mapped[list] = mapped_column(JSONB, default=list)
    estimated_minutes: Mapped[int] = mapped_column(Integer, default=5)
    status: Mapped[str] = mapped_column(String(16), default="published")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class UserListeningAttempt(Base):
    """Per-user graded listening comprehension attempt with idempotency protection."""

    __tablename__ = "user_listening_attempts"
    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "activity_id",
            "idempotency_key",
            name="uq_user_listening_attempt_idempotency",
        ),
        CheckConstraint("score >= 0 AND total >= 0", name="ck_listening_attempt_scores"),
        CheckConstraint("score_percent >= 0 AND score_percent <= 100", name="ck_listening_attempt_pct"),
        Index("ix_user_listening_user_created", "user_id", "created_at"),
        Index("ix_user_listening_user_activity", "user_id", "activity_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    activity_id: Mapped[int] = mapped_column(ForeignKey("listening_activities.id", ondelete="CASCADE"), index=True)
    answers_json: Mapped[list] = mapped_column(JSONB, default=list)
    results_json: Mapped[list] = mapped_column(JSONB, default=list)
    score: Mapped[int] = mapped_column(Integer, default=0)
    total: Mapped[int] = mapped_column(Integer, default=0)
    score_percent: Mapped[int] = mapped_column(Integer, default=0)
    passed: Mapped[bool] = mapped_column(Boolean, default=False)
    play_count: Mapped[int] = mapped_column(Integer, default=1)
    playback_rate_used: Mapped[str] = mapped_column(String(12), default="1.0")
    transcript_viewed: Mapped[bool] = mapped_column(Boolean, default=False)
    idempotency_key: Mapped[str | None] = mapped_column(String(80), nullable=True)
    xp_awarded: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class PronunciationItem(Base):
    """Language-specific pronunciation drill with phonetic coaching and minimal pairs."""

    __tablename__ = "pronunciation_items"
    __table_args__ = (
        CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_pron_status"),
        CheckConstraint("difficulty_rank >= 1 AND difficulty_rank <= 10", name="ck_pron_diff_rank"),
        Index("ix_pron_lang_level_status", "language_code", "level_id", "status"),
        Index("ix_pron_lesson_status", "lesson_id", "status"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(160), unique=True, index=True)
    language_code: Mapped[str] = mapped_column(
        ForeignKey("languages.code", ondelete="CASCADE"),
        index=True,
    )
    level_id: Mapped[int | None] = mapped_column(
        ForeignKey("proficiency_levels.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    lesson_id: Mapped[int | None] = mapped_column(
        ForeignKey("curriculum_lessons.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    audio_asset_id: Mapped[int | None] = mapped_column(
        ForeignKey("audio_assets.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    title: Mapped[str] = mapped_column(String(200))
    target_text: Mapped[str] = mapped_column(String(400))
    pronunciation_guide: Mapped[str] = mapped_column(String(320), default="")
    meaning_vi: Mapped[str] = mapped_column(String(320), default="")
    focus_category: Mapped[str] = mapped_column(String(48), default="phonemes")
    coaching_notes: Mapped[str] = mapped_column(Text, default="")
    common_errors: Mapped[str] = mapped_column(Text, default="")
    minimal_pairs_json: Mapped[list] = mapped_column(JSONB, default=list)
    difficulty_level: Mapped[str] = mapped_column(String(24), default="")
    difficulty_rank: Mapped[int] = mapped_column(Integer, default=1)
    topic: Mapped[str] = mapped_column(String(120), default="")
    status: Mapped[str] = mapped_column(String(16), default="published")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class UserPronunciationAttempt(Base):
    """Per-user pronunciation practice log with transparent STT lexical comparison or honest fallback."""

    __tablename__ = "user_pronunciation_attempts"
    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "item_id",
            "idempotency_key",
            name="uq_user_pron_attempt_idempotency",
        ),
        CheckConstraint(
            "practice_mode IN ('speech_recognition', 'self_recording', 'shadowing_fallback')",
            name="ck_pron_attempt_mode",
        ),
        CheckConstraint(
            "match_ratio IS NULL OR (match_ratio >= 0 AND match_ratio <= 100)",
            name="ck_pron_attempt_ratio",
        ),
        CheckConstraint(
            "self_rating IS NULL OR (self_rating >= 1 AND self_rating <= 3)",
            name="ck_pron_attempt_rating",
        ),
        Index("ix_user_pron_user_created", "user_id", "created_at"),
        Index("ix_user_pron_user_item", "user_id", "item_id"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    item_id: Mapped[int] = mapped_column(ForeignKey("pronunciation_items.id", ondelete="CASCADE"), index=True)
    practice_mode: Mapped[str] = mapped_column(String(24), default="speech_recognition")
    recognized_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    match_ratio: Mapped[int | None] = mapped_column(Integer, nullable=True)
    self_rating: Mapped[int | None] = mapped_column(Integer, nullable=True)
    missing_tokens_json: Mapped[list] = mapped_column(JSONB, default=list)
    substituted_tokens_json: Mapped[list] = mapped_column(JSONB, default=list)
    feedback_summary: Mapped[str] = mapped_column(Text, default="")
    idempotency_key: Mapped[str | None] = mapped_column(String(80), nullable=True)
    xp_awarded: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
