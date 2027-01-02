"""Part 31 – Personalized Learning Journey: extended per-language goals & server-side lesson session recovery.

Revision ID: l0a4d86e3c97
Revises: k9f3c75d2b86
Create Date: 2027-01-02

Additive schema changes only:
  - Adds non-destructive preference/goal columns with safe defaults to user_languages:
      daily_lessons_target, daily_reviews_target, preferred_activities, is_active
  - Creates user_lesson_sessions table for Continue Learning & optimistic-concurrency session recovery.

Zero destructive modifications to existing user data, curriculum, vocabulary, or listening tables.
"""

from __future__ import annotations

import os

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision = "l0a4d86e3c97"
down_revision = "k9f3c75d2b86"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column(
        "user_languages",
        sa.Column("daily_lessons_target", sa.Integer(), nullable=False, server_default="1"),
    )
    op.add_column(
        "user_languages",
        sa.Column("daily_reviews_target", sa.Integer(), nullable=False, server_default="10"),
    )
    op.add_column(
        "user_languages",
        sa.Column(
            "preferred_activities",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'[]'::jsonb"),
        ),
    )
    op.add_column(
        "user_languages",
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.text("false")),
    )
    op.create_check_constraint(
        "ck_user_languages_daily_lessons_target",
        "user_languages",
        "daily_lessons_target >= 1 AND daily_lessons_target <= 20",
    )
    op.create_check_constraint(
        "ck_user_languages_daily_reviews_target",
        "user_languages",
        "daily_reviews_target >= 0 AND daily_reviews_target <= 200",
    )

    op.create_table(
        "user_lesson_sessions",
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("lesson_id", sa.Integer(), sa.ForeignKey("curriculum_lessons.id", ondelete="CASCADE"), primary_key=True),
        sa.Column("language_code", sa.String(length=8), nullable=False),
        sa.Column("current_section", sa.String(length=32), nullable=False, server_default="overview"),
        sa.Column("current_exercise_index", sa.Integer(), nullable=False, server_default="0"),
        sa.Column(
            "draft_answers_json",
            postgresql.JSONB(astext_type=sa.Text()),
            nullable=False,
            server_default=sa.text("'{}'::jsonb"),
        ),
        sa.Column("session_status", sa.String(length=20), nullable=False, server_default="in_progress"),
        sa.Column("revision", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("content_hash", sa.String(length=32), nullable=False, server_default=""),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("NOW()")),
        sa.Column("last_activity_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("NOW()")),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("NOW()")),
        sa.CheckConstraint(
            "current_section IN ('overview', 'vocabulary', 'grammar', 'reading', 'listening', 'speaking', 'writing', 'exercises')",
            name="ck_user_lesson_sessions_section",
        ),
        sa.CheckConstraint("current_exercise_index >= 0", name="ck_user_lesson_sessions_ex_idx"),
        sa.CheckConstraint("session_status IN ('in_progress', 'completed')", name="ck_user_lesson_sessions_status"),
        sa.CheckConstraint("revision >= 1", name="ck_user_lesson_sessions_revision"),
    )
    op.create_index("ix_user_lesson_sessions_language_code", "user_lesson_sessions", ["language_code"])
    op.create_index(
        "ix_user_lesson_sessions_user_lang_activity",
        "user_lesson_sessions",
        ["user_id", "language_code", "last_activity_at"],
    )


def downgrade() -> None:
    bind = op.get_bind()
    session_count = int(bind.execute(sa.text("SELECT COUNT(*) FROM user_lesson_sessions")).scalar() or 0)
    allow_destructive = os.getenv("ALLOW_DESTRUCTIVE_DOWNGRADE", "").strip().lower() == "true"

    if session_count > 0 and not allow_destructive:
        raise RuntimeError(
            "DESTRUCTIVE DOWNGRADE BLOCKED for revision l0a4d86e3c97: "
            f"found {session_count} row(s) in user_lesson_sessions. "
            "Safe Production rollback: roll back the application deployment only and keep schema l0a4d86e3c97. "
            "On a non-production/test database with a verified backup, set ALLOW_DESTRUCTIVE_DOWNGRADE=true to proceed."
        )

    op.drop_index("ix_user_lesson_sessions_user_lang_activity", table_name="user_lesson_sessions")
    op.drop_index("ix_user_lesson_sessions_language_code", table_name="user_lesson_sessions")
    op.drop_table("user_lesson_sessions")

    op.drop_constraint("ck_user_languages_daily_reviews_target", "user_languages", type_="check")
    op.drop_constraint("ck_user_languages_daily_lessons_target", "user_languages", type_="check")
    op.drop_column("user_languages", "is_active")
    op.drop_column("user_languages", "preferred_activities")
    op.drop_column("user_languages", "daily_reviews_target")
    op.drop_column("user_languages", "daily_lessons_target")
