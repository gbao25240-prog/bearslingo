"""Part 29 – Listening & Pronunciation Engine and Extensible Audio Asset Registry.

Revision ID: k9f3c75d2b86
Revises: j8e2b64c1a75
Create Date: 2026-12-30

Additive schema expansion:
  - audio_assets
  - listening_activities
  - user_listening_attempts
  - pronunciation_items
  - user_pronunciation_attempts

Zero destructive changes to existing tables, user progress, vocabulary, or curriculum data.
"""

from __future__ import annotations

import os

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "k9f3c75d2b86"
down_revision = "j8e2b64c1a75"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "audio_assets",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("asset_key", sa.String(length=160), nullable=False),
        sa.Column("language_code", sa.String(length=8), sa.ForeignKey("languages.code", ondelete="CASCADE"), nullable=False),
        sa.Column("level_id", sa.Integer(), sa.ForeignKey("proficiency_levels.id", ondelete="SET NULL"), nullable=True),
        sa.Column("source_type", sa.String(length=24), nullable=False, server_default="browser_tts"),
        sa.Column("provider", sa.String(length=64), nullable=False, server_default="web_speech_api"),
        sa.Column("audio_url", sa.String(length=500), nullable=True),
        sa.Column("voice_name", sa.String(length=120), nullable=False, server_default=""),
        sa.Column("accent", sa.String(length=80), nullable=False, server_default=""),
        sa.Column("transcript", sa.Text(), nullable=False, server_default=""),
        sa.Column("transcript_translation", sa.Text(), nullable=False, server_default=""),
        sa.Column("duration_seconds", sa.Integer(), nullable=True),
        sa.Column("license_info", sa.String(length=240), nullable=False, server_default=""),
        sa.Column("quality_status", sa.String(length=32), nullable=False, server_default="fallback_tts"),
        sa.Column("metadata_json", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.UniqueConstraint("asset_key", name="uq_audio_assets_asset_key"),
        sa.CheckConstraint(
            "source_type IN ('native_recorded', 'licensed_external', 'browser_tts', 'text_only')",
            name="ck_audio_assets_source_type",
        ),
        sa.CheckConstraint(
            "quality_status IN ('verified', 'draft', 'fallback_tts', 'needs_native_recording')",
            name="ck_audio_assets_quality_status",
        ),
        sa.CheckConstraint(
            "duration_seconds IS NULL OR duration_seconds >= 0",
            name="ck_audio_assets_duration",
        ),
    )
    op.create_index("ix_audio_assets_language_code", "audio_assets", ["language_code"])
    op.create_index("ix_audio_assets_level_id", "audio_assets", ["level_id"])
    op.create_index("ix_audio_assets_lang_source", "audio_assets", ["language_code", "source_type"])

    op.create_table(
        "listening_activities",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("slug", sa.String(length=160), nullable=False),
        sa.Column("language_code", sa.String(length=8), sa.ForeignKey("languages.code", ondelete="CASCADE"), nullable=False),
        sa.Column("level_id", sa.Integer(), sa.ForeignKey("proficiency_levels.id", ondelete="SET NULL"), nullable=True),
        sa.Column("lesson_id", sa.Integer(), sa.ForeignKey("curriculum_lessons.id", ondelete="SET NULL"), nullable=True),
        sa.Column("audio_asset_id", sa.Integer(), sa.ForeignKey("audio_assets.id", ondelete="SET NULL"), nullable=True),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("topic", sa.String(length=120), nullable=False, server_default=""),
        sa.Column("difficulty_level", sa.String(length=24), nullable=False, server_default=""),
        sa.Column("difficulty_rank", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("activity_type", sa.String(length=32), nullable=False, server_default="dialogue_comprehension"),
        sa.Column("listening_skill", sa.String(length=48), nullable=False, server_default="detail"),
        sa.Column("transcript_policy", sa.String(length=24), nullable=False, server_default="after_submit"),
        sa.Column("instructions", sa.Text(), nullable=False, server_default=""),
        sa.Column("listening_tips", sa.Text(), nullable=False, server_default=""),
        sa.Column("questions_json", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'[]'::jsonb")),
        sa.Column("estimated_minutes", sa.Integer(), nullable=False, server_default="5"),
        sa.Column("status", sa.String(length=16), nullable=False, server_default="published"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.UniqueConstraint("slug", name="uq_listening_activities_slug"),
        sa.CheckConstraint(
            "activity_type IN ('vocabulary_listening', 'phrase_recognition', 'dialogue_comprehension', 'short_passage', 'dictation_fill_blank')",
            name="ck_listening_activity_type",
        ),
        sa.CheckConstraint(
            "transcript_policy IN ('after_submit', 'always_available', 'after_first_play')",
            name="ck_listening_transcript_policy",
        ),
        sa.CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_listening_status"),
        sa.CheckConstraint("difficulty_rank >= 1 AND difficulty_rank <= 10", name="ck_listening_diff_rank"),
    )
    op.create_index("ix_listening_activities_language_code", "listening_activities", ["language_code"])
    op.create_index("ix_listening_activities_level_id", "listening_activities", ["level_id"])
    op.create_index("ix_listening_activities_lesson_id", "listening_activities", ["lesson_id"])
    op.create_index("ix_listening_activities_audio_asset_id", "listening_activities", ["audio_asset_id"])
    op.create_index("ix_listening_lang_level_status", "listening_activities", ["language_code", "level_id", "status"])
    op.create_index("ix_listening_lesson_status", "listening_activities", ["lesson_id", "status"])

    op.create_table(
        "user_listening_attempts",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("activity_id", sa.Integer(), sa.ForeignKey("listening_activities.id", ondelete="CASCADE"), nullable=False),
        sa.Column("answers_json", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'[]'::jsonb")),
        sa.Column("results_json", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'[]'::jsonb")),
        sa.Column("score", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("total", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("score_percent", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("passed", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("play_count", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("playback_rate_used", sa.String(length=12), nullable=False, server_default="1.0"),
        sa.Column("transcript_viewed", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("idempotency_key", sa.String(length=80), nullable=True),
        sa.Column("xp_awarded", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.UniqueConstraint("user_id", "activity_id", "idempotency_key", name="uq_user_listening_attempt_idempotency"),
        sa.CheckConstraint("score >= 0 AND total >= 0", name="ck_listening_attempt_scores"),
        sa.CheckConstraint("score_percent >= 0 AND score_percent <= 100", name="ck_listening_attempt_pct"),
    )
    op.create_index("ix_user_listening_attempts_user_id", "user_listening_attempts", ["user_id"])
    op.create_index("ix_user_listening_attempts_activity_id", "user_listening_attempts", ["activity_id"])
    op.create_index("ix_user_listening_user_created", "user_listening_attempts", ["user_id", "created_at"])
    op.create_index("ix_user_listening_user_activity", "user_listening_attempts", ["user_id", "activity_id"])

    op.create_table(
        "pronunciation_items",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("slug", sa.String(length=160), nullable=False),
        sa.Column("language_code", sa.String(length=8), sa.ForeignKey("languages.code", ondelete="CASCADE"), nullable=False),
        sa.Column("level_id", sa.Integer(), sa.ForeignKey("proficiency_levels.id", ondelete="SET NULL"), nullable=True),
        sa.Column("lesson_id", sa.Integer(), sa.ForeignKey("curriculum_lessons.id", ondelete="SET NULL"), nullable=True),
        sa.Column("audio_asset_id", sa.Integer(), sa.ForeignKey("audio_assets.id", ondelete="SET NULL"), nullable=True),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("target_text", sa.String(length=400), nullable=False),
        sa.Column("pronunciation_guide", sa.String(length=320), nullable=False, server_default=""),
        sa.Column("meaning_vi", sa.String(length=320), nullable=False, server_default=""),
        sa.Column("focus_category", sa.String(length=48), nullable=False, server_default="phonemes"),
        sa.Column("coaching_notes", sa.Text(), nullable=False, server_default=""),
        sa.Column("common_errors", sa.Text(), nullable=False, server_default=""),
        sa.Column("minimal_pairs_json", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'[]'::jsonb")),
        sa.Column("difficulty_level", sa.String(length=24), nullable=False, server_default=""),
        sa.Column("difficulty_rank", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("topic", sa.String(length=120), nullable=False, server_default=""),
        sa.Column("status", sa.String(length=16), nullable=False, server_default="published"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.UniqueConstraint("slug", name="uq_pronunciation_items_slug"),
        sa.CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_pron_status"),
        sa.CheckConstraint("difficulty_rank >= 1 AND difficulty_rank <= 10", name="ck_pron_diff_rank"),
    )
    op.create_index("ix_pronunciation_items_language_code", "pronunciation_items", ["language_code"])
    op.create_index("ix_pronunciation_items_level_id", "pronunciation_items", ["level_id"])
    op.create_index("ix_pronunciation_items_lesson_id", "pronunciation_items", ["lesson_id"])
    op.create_index("ix_pronunciation_items_audio_asset_id", "pronunciation_items", ["audio_asset_id"])
    op.create_index("ix_pron_lang_level_status", "pronunciation_items", ["language_code", "level_id", "status"])
    op.create_index("ix_pron_lesson_status", "pronunciation_items", ["lesson_id", "status"])

    op.create_table(
        "user_pronunciation_attempts",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("item_id", sa.Integer(), sa.ForeignKey("pronunciation_items.id", ondelete="CASCADE"), nullable=False),
        sa.Column("practice_mode", sa.String(length=24), nullable=False, server_default="speech_recognition"),
        sa.Column("recognized_text", sa.Text(), nullable=True),
        sa.Column("match_ratio", sa.Integer(), nullable=True),
        sa.Column("self_rating", sa.Integer(), nullable=True),
        sa.Column("missing_tokens_json", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'[]'::jsonb")),
        sa.Column("substituted_tokens_json", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'[]'::jsonb")),
        sa.Column("feedback_summary", sa.Text(), nullable=False, server_default=""),
        sa.Column("idempotency_key", sa.String(length=80), nullable=True),
        sa.Column("xp_awarded", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.UniqueConstraint("user_id", "item_id", "idempotency_key", name="uq_user_pron_attempt_idempotency"),
        sa.CheckConstraint(
            "practice_mode IN ('speech_recognition', 'self_recording', 'shadowing_fallback')",
            name="ck_pron_attempt_mode",
        ),
        sa.CheckConstraint(
            "match_ratio IS NULL OR (match_ratio >= 0 AND match_ratio <= 100)",
            name="ck_pron_attempt_ratio",
        ),
        sa.CheckConstraint(
            "self_rating IS NULL OR (self_rating >= 1 AND self_rating <= 3)",
            name="ck_pron_attempt_rating",
        ),
    )
    op.create_index("ix_user_pronunciation_attempts_user_id", "user_pronunciation_attempts", ["user_id"])
    op.create_index("ix_user_pronunciation_attempts_item_id", "user_pronunciation_attempts", ["item_id"])
    op.create_index("ix_user_pron_user_created", "user_pronunciation_attempts", ["user_id", "created_at"])
    op.create_index("ix_user_pron_user_item", "user_pronunciation_attempts", ["user_id", "item_id"])


def downgrade() -> None:
    # WARNING: Destructive downgrade drops Part 29 listening & pronunciation tables and practice history.
    bind = op.get_bind()
    l_count = int(bind.execute(sa.text("SELECT COUNT(*) FROM user_listening_attempts")).scalar() or 0)
    p_count = int(bind.execute(sa.text("SELECT COUNT(*) FROM user_pronunciation_attempts")).scalar() or 0)
    total_user_rows = l_count + p_count
    allow_destructive = os.getenv("ALLOW_DESTRUCTIVE_DOWNGRADE", "").strip().lower() == "true"

    if total_user_rows > 0 and not allow_destructive:
        raise RuntimeError(
            "DESTRUCTIVE DOWNGRADE BLOCKED for revision k9f3c75d2b86: "
            f"found {l_count} row(s) in user_listening_attempts and {p_count} row(s) in user_pronunciation_attempts. "
            "Safe Production rollback: roll back the application deployment only and keep schema k9f3c75d2b86. "
            "On a non-production/test database with a verified backup, set ALLOW_DESTRUCTIVE_DOWNGRADE=true to proceed."
        )

    op.drop_table("user_pronunciation_attempts")
    op.drop_table("pronunciation_items")
    op.drop_table("user_listening_attempts")
    op.drop_table("listening_activities")
    op.drop_table("audio_assets")
