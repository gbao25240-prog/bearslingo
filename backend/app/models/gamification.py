"""SQLAlchemy models for BEARLINGO Part 12 – Gamification & Achievements."""

from datetime import datetime

from sqlalchemy import Boolean, CheckConstraint, DateTime, ForeignKey, Index, Integer, String
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models.user import now


class UserGamification(Base):
    """Per-user XP, gamification level (independent of CEFR), streak, and leaderboard privacy."""

    __tablename__ = "user_gamification"
    __table_args__ = (
        CheckConstraint("total_xp >= 0", name="ck_user_gamification_total_xp"),
        CheckConstraint("level >= 1", name="ck_user_gamification_level"),
        CheckConstraint("current_streak >= 0", name="ck_user_gamification_current_streak"),
        CheckConstraint("longest_streak >= 0", name="ck_user_gamification_longest_streak"),
        Index("ix_user_gamification_leaderboard", "leaderboard_visible", "total_xp", "user_id"),
    )

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    total_xp: Mapped[int] = mapped_column(Integer, default=0)
    level: Mapped[int] = mapped_column(Integer, default=1)
    current_streak: Mapped[int] = mapped_column(Integer, default=0)
    longest_streak: Mapped[int] = mapped_column(Integer, default=0)
    last_activity_date: Mapped[str | None] = mapped_column(String(10), nullable=True)
    leaderboard_visible: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class XPTransaction(Base):
    """Immutable, idempotent ledger of every XP award or adjustment."""

    __tablename__ = "xp_transactions"
    __table_args__ = (
        CheckConstraint(
            "source IN ('lesson', 'vocabulary', 'grammar', 'listening', 'reading', 'writing', 'speaking', 'placement', 'challenge', 'achievement', 'adjustment')",
            name="ck_xp_transactions_source",
        ),
        CheckConstraint("amount <> 0", name="ck_xp_transactions_amount"),
        Index("uq_xp_transactions_user_idem", "user_id", "idempotency_key", unique=True),
        Index("ix_xp_transactions_user_created", "user_id", "created_at"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    source: Mapped[str] = mapped_column(String(32))
    amount: Mapped[int] = mapped_column(Integer)
    idempotency_key: Mapped[str] = mapped_column(String(140))
    description: Mapped[str] = mapped_column(String(200))
    meta: Mapped[dict] = mapped_column(JSONB, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class AchievementDefinition(Base):
    """Master catalog of unlockable badges/achievements."""

    __tablename__ = "achievement_definitions"
    __table_args__ = (
        CheckConstraint("target_value >= 1", name="ck_achievement_definitions_target"),
        CheckConstraint("xp_reward >= 0", name="ck_achievement_definitions_xp"),
    )

    code: Mapped[str] = mapped_column(String(48), primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(String(240))
    category: Mapped[str] = mapped_column(String(32))
    target_value: Mapped[int] = mapped_column(Integer)
    xp_reward: Mapped[int] = mapped_column(Integer, default=0)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)


class UserAchievement(Base):
    """Unlocked achievements per user (composite PK prevents duplicate unlocks)."""

    __tablename__ = "user_achievements"

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    achievement_code: Mapped[str] = mapped_column(
        ForeignKey("achievement_definitions.code", ondelete="CASCADE"), primary_key=True
    )
    unlocked_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class DailyChallengeProgress(Base):
    """Per-user, per-local-date progress toward daily challenges."""

    __tablename__ = "daily_challenge_progress"
    __table_args__ = (
        CheckConstraint("target_value >= 1", name="ck_daily_challenge_target"),
        CheckConstraint("current_value >= 0", name="ck_daily_challenge_current"),
        CheckConstraint("xp_reward >= 0", name="ck_daily_challenge_xp"),
        CheckConstraint(
            "status IN ('not_started', 'in_progress', 'completed')",
            name="ck_daily_challenge_status",
        ),
        Index("ix_daily_challenge_user_date", "user_id", "local_date"),
    )

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    local_date: Mapped[str] = mapped_column(String(10), primary_key=True)
    challenge_code: Mapped[str] = mapped_column(String(48), primary_key=True)
    target_value: Mapped[int] = mapped_column(Integer)
    current_value: Mapped[int] = mapped_column(Integer, default=0)
    xp_reward: Mapped[int] = mapped_column(Integer, default=0)
    status: Mapped[str] = mapped_column(String(16), default="not_started")
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
