"""part 16 review workflow, quality governance, unit and final assessments

Revision ID: h6c0f42a9e53
Revises: g5b9e31f8d42
Create Date: 2026-12-29 01:45:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = "h6c0f42a9e53"
down_revision: Union[str, Sequence[str], None] = "g5b9e31f8d42"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # 1. Expand status check constraints to include 'review' + add quality governance columns
    op.drop_constraint("ck_curricula_status", "curricula", type_="check")
    op.create_check_constraint(
        "ck_curricula_status", "curricula", "status IN ('draft', 'review', 'published', 'archived')"
    )
    op.add_column("curricula", sa.Column("quality_checked", sa.Boolean(), nullable=False, server_default=sa.text("false")))
    op.add_column("curricula", sa.Column("quality_notes", sa.Text(), nullable=False, server_default=""))

    op.drop_constraint("ck_curriculum_lessons_status", "curriculum_lessons", type_="check")
    op.create_check_constraint(
        "ck_curriculum_lessons_status", "curriculum_lessons", "status IN ('draft', 'review', 'published', 'archived')"
    )
    op.add_column("curriculum_lessons", sa.Column("quality_checked", sa.Boolean(), nullable=False, server_default=sa.text("false")))
    op.add_column("curriculum_lessons", sa.Column("quality_notes", sa.Text(), nullable=False, server_default=""))

    # 2. Extend curriculum_exercises for unit and final assessments
    op.add_column("curriculum_exercises", sa.Column("unit_id", sa.Integer(), nullable=True))
    op.add_column("curriculum_exercises", sa.Column("curriculum_id", sa.Integer(), nullable=True))
    op.add_column(
        "curriculum_exercises",
        sa.Column("assessment_scope", sa.String(length=16), nullable=False, server_default="lesson"),
    )
    op.create_foreign_key(
        "fk_curriculum_exercises_unit", "curriculum_exercises", "curriculum_units", ["unit_id"], ["id"], ondelete="CASCADE"
    )
    op.create_foreign_key(
        "fk_curriculum_exercises_curriculum", "curriculum_exercises", "curricula", ["curriculum_id"], ["id"], ondelete="CASCADE"
    )
    op.drop_constraint("ck_curriculum_exercises_owner", "curriculum_exercises", type_="check")
    op.create_check_constraint(
        "ck_curriculum_exercises_owner",
        "curriculum_exercises",
        "lesson_id IS NOT NULL OR unit_id IS NOT NULL OR module_id IS NOT NULL OR curriculum_id IS NOT NULL",
    )
    op.create_check_constraint(
        "ck_curriculum_exercises_scope",
        "curriculum_exercises",
        "assessment_scope IN ('lesson', 'unit', 'module', 'final')",
    )
    op.create_index("ix_curriculum_exercises_unit_sort", "curriculum_exercises", ["unit_id", "sort_order"])
    op.create_index("ix_curriculum_exercises_curr_sort", "curriculum_exercises", ["curriculum_id", "sort_order"])

    # Backfill scope for existing module-level exercises
    op.execute("UPDATE curriculum_exercises SET assessment_scope = 'module' WHERE lesson_id IS NULL AND module_id IS NOT NULL")

    # 3. Extend user_exercise_submissions for unit and final assessments
    op.add_column("user_exercise_submissions", sa.Column("unit_id", sa.Integer(), nullable=True))
    op.add_column("user_exercise_submissions", sa.Column("curriculum_id", sa.Integer(), nullable=True))
    op.create_foreign_key(
        "fk_user_ex_sub_unit", "user_exercise_submissions", "curriculum_units", ["unit_id"], ["id"], ondelete="CASCADE"
    )
    op.create_foreign_key(
        "fk_user_ex_sub_curriculum", "user_exercise_submissions", "curricula", ["curriculum_id"], ["id"], ondelete="CASCADE"
    )


def downgrade() -> None:
    op.drop_constraint("fk_user_ex_sub_curriculum", "user_exercise_submissions", type_="foreignkey")
    op.drop_constraint("fk_user_ex_sub_unit", "user_exercise_submissions", type_="foreignkey")
    op.drop_column("user_exercise_submissions", "curriculum_id")
    op.drop_column("user_exercise_submissions", "unit_id")

    op.drop_index("ix_curriculum_exercises_curr_sort", table_name="curriculum_exercises")
    op.drop_index("ix_curriculum_exercises_unit_sort", table_name="curriculum_exercises")
    op.drop_constraint("ck_curriculum_exercises_scope", "curriculum_exercises", type_="check")
    op.drop_constraint("ck_curriculum_exercises_owner", "curriculum_exercises", type_="check")
    op.create_check_constraint(
        "ck_curriculum_exercises_owner", "curriculum_exercises", "lesson_id IS NOT NULL OR module_id IS NOT NULL"
    )
    op.drop_constraint("fk_curriculum_exercises_curriculum", "curriculum_exercises", type_="foreignkey")
    op.drop_constraint("fk_curriculum_exercises_unit", "curriculum_exercises", type_="foreignkey")
    op.drop_column("curriculum_exercises", "assessment_scope")
    op.drop_column("curriculum_exercises", "curriculum_id")
    op.drop_column("curriculum_exercises", "unit_id")

    op.drop_column("curriculum_lessons", "quality_notes")
    op.drop_column("curriculum_lessons", "quality_checked")
    op.drop_constraint("ck_curriculum_lessons_status", "curriculum_lessons", type_="check")
    op.create_check_constraint(
        "ck_curriculum_lessons_status", "curriculum_lessons", "status IN ('draft', 'published', 'archived')"
    )

    op.drop_column("curricula", "quality_notes")
    op.drop_column("curricula", "quality_checked")
    op.drop_constraint("ck_curricula_status", "curricula", type_="check")
    op.create_check_constraint(
        "ck_curricula_status", "curricula", "status IN ('draft', 'published', 'archived')"
    )
