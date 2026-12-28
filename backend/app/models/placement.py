from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Index, String, text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models.user import now


class PlacementAttempt(Base):
    __tablename__ = "placement_attempts"
    __table_args__ = (
        Index("uq_open_placement", "user_id", "language", unique=True, postgresql_where=text("finished_at IS NULL")),
        Index("ix_placement_attempts_user_lang_finished", "user_id", "language", "finished_at"),
    )
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    language: Mapped[str] = mapped_column(String(8))
    current: Mapped[str | None] = mapped_column(String(20))
    answers: Mapped[list] = mapped_column(JSONB, default=list)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
