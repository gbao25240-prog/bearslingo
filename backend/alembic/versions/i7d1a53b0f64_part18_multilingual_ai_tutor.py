"""Part 18: Multilingual AI Tutor columns on ai_conversations + user_learning_mistakes table.

Revision ID: i7d1a53b0f64
Revises: h6c0f42a9e53
Create Date: 2026-12-29

SAFE PRODUCTION ROLLBACK GUIDANCE:
- `upgrade()` is 100% additive and backward-compatible with Part 16 application code.
- If a Production release needs rollback, roll back the application deployment only
  (e.g., Vercel instant rollback) — DO NOT run `alembic downgrade` on Production.
- `downgrade()` is DESTRUCTIVE when `user_learning_mistakes` has rows or when
  `ai_conversations` contains Part 18 modes ('explain', 'practice', 'correct',
  'grammar', 'lesson_assistant'). It refuses to run unless
  `ALLOW_DESTRUCTIVE_DOWNGRADE=true` is explicitly set (non-production/test only).
"""

import os

from alembic import op
import sqlalchemy as sa

revision = "i7d1a53b0f64"
down_revision = "h6c0f42a9e53"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # 1. Extend ai_conversations safely with defaults so all Part 10 rows remain valid
    op.add_column("ai_conversations", sa.Column("language_code", sa.String(length=8), nullable=False, server_default="en"))
    op.add_column("ai_conversations", sa.Column("level_code", sa.String(length=24), nullable=False, server_default="A1"))
    op.add_column(
        "ai_conversations",
        sa.Column("curriculum_id", sa.Integer(), sa.ForeignKey("curricula.id", ondelete="SET NULL"), nullable=True),
    )
    op.add_column(
        "ai_conversations",
        sa.Column("lesson_id", sa.Integer(), sa.ForeignKey("curriculum_lessons.id", ondelete="SET NULL"), nullable=True),
    )
    op.create_index("ix_ai_conversations_user_lang", "ai_conversations", ["user_id", "language_code", "updated_at"])

    # Expand mode check constraint to include Part 18 modes alongside Part 10 modes
    op.drop_constraint("ck_ai_conversations_mode", "ai_conversations", type_="check")
    op.create_check_constraint(
        "ck_ai_conversations_mode",
        "ai_conversations",
        "mode IN ('chat', 'learning', 'conversation', 'writing', 'vocabulary', "
        "'explain', 'practice', 'correct', 'grammar', 'lesson_assistant')",
    )

    # 2. Create user_learning_mistakes for learner error memory
    op.create_table(
        "user_learning_mistakes",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("user_id", sa.Integer(), sa.ForeignKey("users.id", ondelete="CASCADE"), nullable=False),
        sa.Column("language_code", sa.String(length=8), nullable=False, server_default="en"),
        sa.Column("level_code", sa.String(length=24), nullable=False, server_default="A1"),
        sa.Column("category", sa.String(length=24), nullable=False, server_default="grammar"),
        sa.Column("source_type", sa.String(length=16), nullable=False, server_default="exercise"),
        sa.Column("lesson_id", sa.Integer(), sa.ForeignKey("curriculum_lessons.id", ondelete="SET NULL"), nullable=True),
        sa.Column("prompt_snippet", sa.String(length=240), nullable=False, server_default=""),
        sa.Column("mistake_detail", sa.Text(), nullable=False, server_default=""),
        sa.Column("expected_answer", sa.String(length=240), nullable=False, server_default=""),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("NOW()")),
        sa.CheckConstraint(
            "category IN ('vocabulary', 'grammar', 'sentence_structure', 'reading', 'listening')",
            name="ck_user_learning_mistakes_cat",
        ),
        sa.CheckConstraint("source_type IN ('exercise', 'ai_tutor')", name="ck_user_learning_mistakes_src"),
    )
    op.create_index("ix_user_learning_mistakes_user_id", "user_learning_mistakes", ["user_id"])
    op.create_index(
        "ix_user_mistakes_user_lang_created",
        "user_learning_mistakes",
        ["user_id", "language_code", "created_at"],
    )


def downgrade() -> None:
    bind = op.get_bind()
    mistakes_count = int(bind.execute(sa.text("SELECT COUNT(*) FROM user_learning_mistakes")).scalar() or 0)
    part18_mode_count = int(
        bind.execute(
            sa.text(
                "SELECT COUNT(*) FROM ai_conversations "
                "WHERE mode NOT IN ('chat', 'learning', 'conversation', 'writing', 'vocabulary')"
            )
        ).scalar()
        or 0
    )

    allow_destructive = os.getenv("ALLOW_DESTRUCTIVE_DOWNGRADE", "").strip().lower() == "true"
    if (mistakes_count > 0 or part18_mode_count > 0) and not allow_destructive:
        raise RuntimeError(
            "DESTRUCTIVE DOWNGRADE BLOCKED for revision i7d1a53b0f64: "
            f"found {mistakes_count} row(s) in user_learning_mistakes and "
            f"{part18_mode_count} ai_conversations row(s) using Part 18 modes. "
            "Safe Production rollback: roll back the application deployment only (schema i7d1a53b0f64 is "
            "backward-compatible with Part 16 code) and DO NOT downgrade Production DB. "
            "On a non-production/test database with a verified backup, set ALLOW_DESTRUCTIVE_DOWNGRADE=true "
            "to explicitly remap Part 18 conversation modes to 'chat' and drop user_learning_mistakes."
        )

    if part18_mode_count > 0:
        op.execute(
            sa.text(
                "UPDATE ai_conversations SET mode = 'chat' "
                "WHERE mode NOT IN ('chat', 'learning', 'conversation', 'writing', 'vocabulary')"
            )
        )

    op.drop_index("ix_user_mistakes_user_lang_created", table_name="user_learning_mistakes")
    op.drop_index("ix_user_learning_mistakes_user_id", table_name="user_learning_mistakes")
    op.drop_table("user_learning_mistakes")

    op.drop_constraint("ck_ai_conversations_mode", "ai_conversations", type_="check")
    op.create_check_constraint(
        "ck_ai_conversations_mode",
        "ai_conversations",
        "mode IN ('chat', 'learning', 'conversation', 'writing', 'vocabulary')",
    )
    op.drop_index("ix_ai_conversations_user_lang", table_name="ai_conversations")
    op.drop_column("ai_conversations", "lesson_id")
    op.drop_column("ai_conversations", "curriculum_id")
    op.drop_column("ai_conversations", "level_code")
    op.drop_column("ai_conversations", "language_code")
