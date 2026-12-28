"""recommendation composite indexes

Revision ID: 9a4c2f81b3e0
Revises: fe898d501c38
Create Date: 2026-12-28 18:20:00.000000

"""
from typing import Sequence, Union

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "9a4c2f81b3e0"
down_revision: Union[str, Sequence[str], None] = "fe898d501c38"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add composite indexes for language-scoped recommendation and analytics queries."""
    op.create_index(
        "ix_activities_user_lang_created",
        "activities",
        ["user_id", "language", "created_at"],
        unique=False,
    )
    op.create_index(
        "ix_skill_attempts_user_lang_created",
        "skill_attempts",
        ["user_id", "language", "created_at"],
        unique=False,
    )
    op.create_index(
        "ix_placement_attempts_user_lang_finished",
        "placement_attempts",
        ["user_id", "language", "finished_at"],
        unique=False,
    )


def downgrade() -> None:
    """Drop recommendation composite indexes."""
    op.drop_index("ix_placement_attempts_user_lang_finished", table_name="placement_attempts")
    op.drop_index("ix_skill_attempts_user_lang_created", table_name="skill_attempts")
    op.drop_index("ix_activities_user_lang_created", table_name="activities")
