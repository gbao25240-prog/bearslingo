"""Part 25A: Unified multilingual vocabulary_entries, curriculum_lesson_vocabulary, and user_vocabulary_states.

Revision ID: j8e2b64c1a75
Revises: i7d1a53b0f64
Create Date: 2026-12-30

SAFE PRODUCTION ROLLBACK GUIDANCE:
- `upgrade()` is 100% additive and backward-compatible with Part 23 application code.
- Legacy tables (`word_states`, `cms_vocabularies`) and `curriculum_lessons.content` JSONB
  are preserved untouched during transition.
- On Production, roll back the application deployment only — DO NOT run `alembic downgrade`
  on Production once user vocabulary state rows exist.
- `downgrade()` refuses to drop `user_vocabulary_states` when user rows exist unless
  `ALLOW_DESTRUCTIVE_DOWNGRADE=true` is explicitly set (non-production/test only).
"""

from __future__ import annotations

import os

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "j8e2b64c1a75"
down_revision = "i7d1a53b0f64"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # 1. Canonical multilingual vocabulary entries
    op.create_table(
        "vocabulary_entries",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "language_code",
            sa.String(length=8),
            sa.ForeignKey("languages.code", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column(
            "level_id",
            sa.Integer(),
            sa.ForeignKey("proficiency_levels.id", ondelete="SET NULL"),
            nullable=True,
        ),
        sa.Column("canonical_key", sa.String(length=220), nullable=False),
        sa.Column("word", sa.String(length=160), nullable=False),
        sa.Column("normalized_word", sa.String(length=160), nullable=False),
        sa.Column("search_text", sa.String(length=360), nullable=False, server_default=""),
        sa.Column("meaning", sa.String(length=320), nullable=False),
        sa.Column("pos", sa.String(length=48), nullable=False, server_default=""),
        sa.Column("sense_key", sa.String(length=32), nullable=False, server_default="s1"),
        sa.Column("pronunciation", sa.String(length=160), nullable=False, server_default=""),
        sa.Column("phonetic", sa.String(length=160), nullable=False, server_default=""),
        sa.Column("example_sentence", sa.Text(), nullable=False, server_default=""),
        sa.Column("example_translation", sa.Text(), nullable=False, server_default=""),
        sa.Column("collocations", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'[]'::jsonb")),
        sa.Column("language_metadata", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column("difficulty_level", sa.String(length=24), nullable=False, server_default=""),
        sa.Column("difficulty_rank", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("topic", sa.String(length=120), nullable=False, server_default=""),
        sa.Column("source_type", sa.String(length=32), nullable=False, server_default="curriculum"),
        sa.Column("legacy_word_id", sa.String(length=80), nullable=True),
        sa.Column("legacy_cms_id", sa.Integer(), nullable=True),
        sa.Column("is_manually_edited", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.Column("status", sa.String(length=16), nullable=False, server_default="published"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("NOW()")),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("NOW()")),
        sa.UniqueConstraint("canonical_key", name="uq_vocab_canonical_key"),
        sa.UniqueConstraint(
            "language_code",
            "normalized_word",
            "pos",
            "sense_key",
            name="uq_vocab_entry_identity",
        ),
        sa.CheckConstraint(
            "status IN ('draft', 'review', 'published', 'archived')",
            name="ck_vocab_entries_status",
        ),
        sa.CheckConstraint(
            "source_type IN ('curriculum', 'legacy_content', 'cms', 'manual')",
            name="ck_vocab_entries_source",
        ),
        sa.CheckConstraint(
            "difficulty_rank >= 1 AND difficulty_rank <= 10",
            name="ck_vocab_entries_diff_rank",
        ),
    )
    op.create_index("ix_vocabulary_entries_language_code", "vocabulary_entries", ["language_code"])
    op.create_index("ix_vocabulary_entries_level_id", "vocabulary_entries", ["level_id"])
    op.create_index("ix_vocabulary_entries_canonical_key", "vocabulary_entries", ["canonical_key"], unique=True)
    op.create_index("ix_vocabulary_entries_legacy_word_id", "vocabulary_entries", ["legacy_word_id"])
    op.create_index("ix_vocabulary_entries_legacy_cms_id", "vocabulary_entries", ["legacy_cms_id"])
    op.create_index("ix_vocab_lang_level_status", "vocabulary_entries", ["language_code", "level_id", "status"])
    op.create_index("ix_vocab_lang_diff_status", "vocabulary_entries", ["language_code", "difficulty_rank", "status"])
    op.create_index("ix_vocab_lang_norm_word", "vocabulary_entries", ["language_code", "normalized_word"])

    # 2. Many-to-many relationship between lessons and canonical vocabulary entries
    op.create_table(
        "curriculum_lesson_vocabulary",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column(
            "lesson_id",
            sa.Integer(),
            sa.ForeignKey("curriculum_lessons.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column(
            "vocabulary_id",
            sa.Integer(),
            sa.ForeignKey("vocabulary_entries.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("teaching_order", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("role", sa.String(length=24), nullable=False, server_default="required"),
        sa.Column("context_note", sa.Text(), nullable=False, server_default=""),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("NOW()")),
        sa.UniqueConstraint("lesson_id", "vocabulary_id", name="uq_lesson_vocab_pair"),
        sa.CheckConstraint("teaching_order >= 0", name="ck_lesson_vocab_order"),
        sa.CheckConstraint(
            "role IN ('required', 'extension', 'reading_highlight', 'review')",
            name="ck_lesson_vocab_role",
        ),
    )
    op.create_index("ix_lesson_vocab_lesson_order", "curriculum_lesson_vocabulary", ["lesson_id", "teaching_order"])
    op.create_index("ix_lesson_vocab_vocab_id", "curriculum_lesson_vocabulary", ["vocabulary_id"])

    # 3. Unified per-user vocabulary state & deterministic SRS scheduling
    op.create_table(
        "user_vocabulary_states",
        sa.Column(
            "user_id",
            sa.Integer(),
            sa.ForeignKey("users.id", ondelete="CASCADE"),
            primary_key=True,
        ),
        sa.Column(
            "vocabulary_id",
            sa.Integer(),
            sa.ForeignKey("vocabulary_entries.id", ondelete="CASCADE"),
            primary_key=True,
        ),
        sa.Column("is_favorite", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.Column("learning_status", sa.String(length=20), nullable=False, server_default="new"),
        sa.Column("mastery_score", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("review_interval_days", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("ease_factor", sa.Numeric(precision=4, scale=2), nullable=False, server_default="2.50"),
        sa.Column("next_review_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("last_reviewed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("correct_count", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("incorrect_count", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("consecutive_correct", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("NOW()")),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("NOW()")),
        sa.CheckConstraint(
            "learning_status IN ('new', 'learning', 'reviewing', 'mastered')",
            name="ck_user_vocab_learning_status",
        ),
        sa.CheckConstraint("mastery_score >= 0 AND mastery_score <= 100", name="ck_user_vocab_mastery_score"),
        sa.CheckConstraint("review_interval_days >= 0", name="ck_user_vocab_interval"),
        sa.CheckConstraint("ease_factor >= 1.30 AND ease_factor <= 3.50", name="ck_user_vocab_ease_factor"),
        sa.CheckConstraint("correct_count >= 0", name="ck_user_vocab_correct_cnt"),
        sa.CheckConstraint("incorrect_count >= 0", name="ck_user_vocab_incorrect_cnt"),
        sa.CheckConstraint("consecutive_correct >= 0", name="ck_user_vocab_consec_cnt"),
    )
    op.create_index("ix_user_vocab_due", "user_vocabulary_states", ["user_id", "next_review_at"])
    op.create_index("ix_user_vocab_fav", "user_vocabulary_states", ["user_id", "is_favorite"])
    op.create_index("ix_user_vocab_status", "user_vocabulary_states", ["user_id", "learning_status"])


def downgrade() -> None:
    bind = op.get_bind()
    user_state_count = int(bind.execute(sa.text("SELECT COUNT(*) FROM user_vocabulary_states")).scalar() or 0)
    allow_destructive = os.getenv("ALLOW_DESTRUCTIVE_DOWNGRADE", "").strip().lower() == "true"

    if user_state_count > 0 and not allow_destructive:
        raise RuntimeError(
            "DESTRUCTIVE DOWNGRADE BLOCKED for revision j8e2b64c1a75: "
            f"found {user_state_count} row(s) in user_vocabulary_states. "
            "Safe Production rollback: roll back the application deployment only and keep schema j8e2b64c1a75. "
            "On a non-production/test database with a verified backup, set ALLOW_DESTRUCTIVE_DOWNGRADE=true to proceed."
        )

    op.drop_index("ix_user_vocab_status", table_name="user_vocabulary_states")
    op.drop_index("ix_user_vocab_fav", table_name="user_vocabulary_states")
    op.drop_index("ix_user_vocab_due", table_name="user_vocabulary_states")
    op.drop_table("user_vocabulary_states")

    op.drop_index("ix_lesson_vocab_vocab_id", table_name="curriculum_lesson_vocabulary")
    op.drop_index("ix_lesson_vocab_lesson_order", table_name="curriculum_lesson_vocabulary")
    op.drop_table("curriculum_lesson_vocabulary")

    op.drop_index("ix_vocab_lang_norm_word", table_name="vocabulary_entries")
    op.drop_index("ix_vocab_lang_diff_status", table_name="vocabulary_entries")
    op.drop_index("ix_vocab_lang_level_status", table_name="vocabulary_entries")
    op.drop_index("ix_vocabulary_entries_legacy_cms_id", table_name="vocabulary_entries")
    op.drop_index("ix_vocabulary_entries_legacy_word_id", table_name="vocabulary_entries")
    op.drop_index("ix_vocabulary_entries_canonical_key", table_name="vocabulary_entries")
    op.drop_index("ix_vocabulary_entries_level_id", table_name="vocabulary_entries")
    op.drop_index("ix_vocabulary_entries_language_code", table_name="vocabulary_entries")
    op.drop_table("vocabulary_entries")
