"""gamification xp, levels, achievements, streaks, daily challenges

Revision ID: e9b2c41f7a80
Revises: d7f3a18c420e
Create Date: 2026-12-28 22:50:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "e9b2c41f7a80"
down_revision: Union[str, Sequence[str], None] = "d7f3a18c420e"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Create Part 12 gamification tables with constraints, indexes, and RLS."""
    op.create_table(
        "user_gamification",
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("total_xp", sa.Integer(), nullable=False),
        sa.Column("level", sa.Integer(), nullable=False),
        sa.Column("current_streak", sa.Integer(), nullable=False),
        sa.Column("longest_streak", sa.Integer(), nullable=False),
        sa.Column("last_activity_date", sa.String(length=10), nullable=True),
        sa.Column("leaderboard_visible", sa.Boolean(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("total_xp >= 0", name="ck_user_gamification_total_xp"),
        sa.CheckConstraint("level >= 1", name="ck_user_gamification_level"),
        sa.CheckConstraint("current_streak >= 0", name="ck_user_gamification_current_streak"),
        sa.CheckConstraint("longest_streak >= 0", name="ck_user_gamification_longest_streak"),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("user_id"),
    )
    op.create_index(
        "ix_user_gamification_leaderboard",
        "user_gamification",
        ["leaderboard_visible", "total_xp", "user_id"],
        unique=False,
    )

    op.create_table(
        "xp_transactions",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("source", sa.String(length=32), nullable=False),
        sa.Column("amount", sa.Integer(), nullable=False),
        sa.Column("idempotency_key", sa.String(length=140), nullable=False),
        sa.Column("description", sa.String(length=200), nullable=False),
        sa.Column("meta", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint(
            "source IN ('lesson', 'vocabulary', 'grammar', 'listening', 'reading', 'writing', 'speaking', 'placement', 'challenge', 'achievement', 'adjustment')",
            name="ck_xp_transactions_source",
        ),
        sa.CheckConstraint("amount <> 0", name="ck_xp_transactions_amount"),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_xp_transactions_user_id", "xp_transactions", ["user_id"], unique=False)
    op.create_index("uq_xp_transactions_user_idem", "xp_transactions", ["user_id", "idempotency_key"], unique=True)
    op.create_index("ix_xp_transactions_user_created", "xp_transactions", ["user_id", "created_at"], unique=False)

    op.create_table(
        "achievement_definitions",
        sa.Column("code", sa.String(length=48), nullable=False),
        sa.Column("title", sa.String(length=100), nullable=False),
        sa.Column("description", sa.String(length=240), nullable=False),
        sa.Column("category", sa.String(length=32), nullable=False),
        sa.Column("target_value", sa.Integer(), nullable=False),
        sa.Column("xp_reward", sa.Integer(), nullable=False),
        sa.Column("sort_order", sa.Integer(), nullable=False),
        sa.CheckConstraint("target_value >= 1", name="ck_achievement_definitions_target"),
        sa.CheckConstraint("xp_reward >= 0", name="ck_achievement_definitions_xp"),
        sa.PrimaryKeyConstraint("code"),
    )

    op.create_table(
        "user_achievements",
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("achievement_code", sa.String(length=48), nullable=False),
        sa.Column("unlocked_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["achievement_code"], ["achievement_definitions.code"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("user_id", "achievement_code"),
    )

    op.create_table(
        "daily_challenge_progress",
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("local_date", sa.String(length=10), nullable=False),
        sa.Column("challenge_code", sa.String(length=48), nullable=False),
        sa.Column("target_value", sa.Integer(), nullable=False),
        sa.Column("current_value", sa.Integer(), nullable=False),
        sa.Column("xp_reward", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("target_value >= 1", name="ck_daily_challenge_target"),
        sa.CheckConstraint("current_value >= 0", name="ck_daily_challenge_current"),
        sa.CheckConstraint("xp_reward >= 0", name="ck_daily_challenge_xp"),
        sa.CheckConstraint(
            "status IN ('not_started', 'in_progress', 'completed')",
            name="ck_daily_challenge_status",
        ),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("user_id", "local_date", "challenge_code"),
    )
    op.create_index("ix_daily_challenge_user_date", "daily_challenge_progress", ["user_id", "local_date"], unique=False)

    tables = (
        "user_gamification",
        "xp_transactions",
        "achievement_definitions",
        "user_achievements",
        "daily_challenge_progress",
    )
    for table in tables:
        op.execute(f"ALTER TABLE {table} ENABLE ROW LEVEL SECURITY")
    op.execute(
        """DO $$ DECLARE r text; BEGIN FOREACH r IN ARRAY ARRAY['anon','authenticated'] LOOP
        IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r) THEN
            EXECUTE format('REVOKE ALL ON user_gamification, xp_transactions, achievement_definitions, user_achievements, daily_challenge_progress FROM %I', r);
            EXECUTE format('REVOKE ALL ON SEQUENCE xp_transactions_id_seq FROM %I', r);
        END IF; END LOOP; END $$"""
    )


def downgrade() -> None:
    """Drop Part 12 gamification tables."""
    op.drop_index("ix_daily_challenge_user_date", table_name="daily_challenge_progress")
    op.drop_table("daily_challenge_progress")
    op.drop_table("user_achievements")
    op.drop_table("achievement_definitions")
    op.drop_index("ix_xp_transactions_user_created", table_name="xp_transactions")
    op.drop_index("uq_xp_transactions_user_idem", table_name="xp_transactions")
    op.drop_index("ix_xp_transactions_user_id", table_name="xp_transactions")
    op.drop_table("xp_transactions")
    op.drop_index("ix_user_gamification_leaderboard", table_name="user_gamification")
    op.drop_table("user_gamification")
