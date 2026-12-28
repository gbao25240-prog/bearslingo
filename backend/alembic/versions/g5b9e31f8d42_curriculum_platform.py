"""multilingual curriculum platform schema (Part 15)

Revision ID: g5b9e31f8d42
Revises: f4a8d92e1c31
Create Date: 2026-12-29 00:30:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "g5b9e31f8d42"
down_revision: Union[str, Sequence[str], None] = "f4a8d92e1c31"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "languages",
        sa.Column("code", sa.String(length=8), nullable=False),
        sa.Column("name", sa.String(length=80), nullable=False),
        sa.Column("native_name", sa.String(length=80), nullable=False),
        sa.Column("flag_emoji", sa.String(length=16), nullable=False, server_default=""),
        sa.Column("description", sa.Text(), nullable=False, server_default=""),
        sa.Column("proficiency_system", sa.String(length=60), nullable=False, server_default="CEFR"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.text("true")),
        sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.CheckConstraint("sort_order >= 0", name="ck_languages_sort"),
        sa.PrimaryKeyConstraint("code"),
    )
    op.create_index("ix_languages_active_sort", "languages", ["is_active", "sort_order"])

    op.create_table(
        "proficiency_levels",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("language_code", sa.String(length=8), nullable=False),
        sa.Column("code", sa.String(length=24), nullable=False),
        sa.Column("name", sa.String(length=120), nullable=False),
        sa.Column("framework", sa.String(length=48), nullable=False),
        sa.Column("certificate_note", sa.String(length=200), nullable=False, server_default=""),
        sa.Column("description", sa.Text(), nullable=False, server_default=""),
        sa.Column("learning_outcomes", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'[]'::jsonb")),
        sa.Column("required_knowledge", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'[]'::jsonb")),
        sa.Column("completion_criteria", sa.Text(), nullable=False, server_default=""),
        sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.text("true")),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.ForeignKeyConstraint(["language_code"], ["languages.code"], ondelete="CASCADE"),
        sa.UniqueConstraint("language_code", "framework", "code", name="uq_proficiency_lang_fw_code"),
        sa.CheckConstraint("sort_order >= 0", name="ck_proficiency_levels_sort"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_proficiency_levels_language_code", "proficiency_levels", ["language_code"])
    op.create_index("ix_proficiency_lang_sort", "proficiency_levels", ["language_code", "sort_order"])

    op.create_table(
        "curricula",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("slug", sa.String(length=100), nullable=False),
        sa.Column("language_code", sa.String(length=8), nullable=False),
        sa.Column("level_id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(length=180), nullable=False),
        sa.Column("description", sa.Text(), nullable=False, server_default=""),
        sa.Column("learning_goals", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'[]'::jsonb")),
        sa.Column("estimated_hours", sa.Integer(), nullable=False, server_default="10"),
        sa.Column("prerequisites", sa.Text(), nullable=False, server_default=""),
        sa.Column("status", sa.String(length=16), nullable=False, server_default="published"),
        sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_by", sa.Integer(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.Column("published_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(["language_code"], ["languages.code"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["level_id"], ["proficiency_levels.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["created_by"], ["users.id"], ondelete="SET NULL"),
        sa.CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_curricula_status"),
        sa.CheckConstraint("estimated_hours >= 1", name="ck_curricula_hours"),
        sa.CheckConstraint("sort_order >= 0", name="ck_curricula_sort"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("slug"),
    )
    op.create_index("ix_curricula_slug", "curricula", ["slug"], unique=True)
    op.create_index("ix_curricula_language_code", "curricula", ["language_code"])
    op.create_index("ix_curricula_level_id", "curricula", ["level_id"])
    op.create_index("ix_curricula_lang_level_status", "curricula", ["language_code", "level_id", "status"])

    op.create_table(
        "curriculum_modules",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("curriculum_id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(length=180), nullable=False),
        sa.Column("description", sa.Text(), nullable=False, server_default=""),
        sa.Column("objectives", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'[]'::jsonb")),
        sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.ForeignKeyConstraint(["curriculum_id"], ["curricula.id"], ondelete="CASCADE"),
        sa.CheckConstraint("sort_order >= 0", name="ck_curriculum_modules_sort"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_curriculum_modules_curriculum_id", "curriculum_modules", ["curriculum_id"])
    op.create_index("ix_curriculum_modules_curr_sort", "curriculum_modules", ["curriculum_id", "sort_order"])

    op.create_table(
        "curriculum_units",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("module_id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(length=180), nullable=False),
        sa.Column("description", sa.Text(), nullable=False, server_default=""),
        sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
        sa.ForeignKeyConstraint(["module_id"], ["curriculum_modules.id"], ondelete="CASCADE"),
        sa.CheckConstraint("sort_order >= 0", name="ck_curriculum_units_sort"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_curriculum_units_module_id", "curriculum_units", ["module_id"])
    op.create_index("ix_curriculum_units_mod_sort", "curriculum_units", ["module_id", "sort_order"])

    op.create_table(
        "curriculum_lessons",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("unit_id", sa.Integer(), nullable=False),
        sa.Column("slug", sa.String(length=120), nullable=False),
        sa.Column("title", sa.String(length=180), nullable=False),
        sa.Column("skill_focus", sa.String(length=24), nullable=False, server_default="mixed"),
        sa.Column("objective", sa.Text(), nullable=False, server_default=""),
        sa.Column("estimated_minutes", sa.Integer(), nullable=False, server_default="15"),
        sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("content", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column("status", sa.String(length=16), nullable=False, server_default="published"),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.ForeignKeyConstraint(["unit_id"], ["curriculum_units.id"], ondelete="CASCADE"),
        sa.CheckConstraint(
            "skill_focus IN ('vocabulary', 'grammar', 'reading', 'listening', 'speaking', 'writing', 'mixed')",
            name="ck_curriculum_lessons_skill",
        ),
        sa.CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_curriculum_lessons_status"),
        sa.CheckConstraint("estimated_minutes >= 1", name="ck_curriculum_lessons_minutes"),
        sa.CheckConstraint("sort_order >= 0", name="ck_curriculum_lessons_sort"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("slug"),
    )
    op.create_index("ix_curriculum_lessons_unit_id", "curriculum_lessons", ["unit_id"])
    op.create_index("ix_curriculum_lessons_slug", "curriculum_lessons", ["slug"], unique=True)
    op.create_index("ix_curriculum_lessons_unit_sort", "curriculum_lessons", ["unit_id", "sort_order"])

    op.create_table(
        "curriculum_exercises",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("lesson_id", sa.Integer(), nullable=True),
        sa.Column("module_id", sa.Integer(), nullable=True),
        sa.Column("exercise_type", sa.String(length=32), nullable=False),
        sa.Column("prompt", sa.Text(), nullable=False),
        sa.Column("payload", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column("correct_answer", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'{}'::jsonb")),
        sa.Column("explanation", sa.Text(), nullable=False, server_default=""),
        sa.Column("points", sa.Integer(), nullable=False, server_default="10"),
        sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
        sa.ForeignKeyConstraint(["lesson_id"], ["curriculum_lessons.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["module_id"], ["curriculum_modules.id"], ondelete="CASCADE"),
        sa.CheckConstraint(
            "exercise_type IN ('multiple_choice', 'fill_blank', 'matching', 'sentence_ordering', "
            "'true_false', 'reading_comprehension', 'listening_comprehension', 'vocabulary_practice', 'grammar_practice')",
            name="ck_curriculum_exercises_type",
        ),
        sa.CheckConstraint("points >= 1", name="ck_curriculum_exercises_points"),
        sa.CheckConstraint("sort_order >= 0", name="ck_curriculum_exercises_sort"),
        sa.CheckConstraint("lesson_id IS NOT NULL OR module_id IS NOT NULL", name="ck_curriculum_exercises_owner"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_curriculum_exercises_lesson_sort", "curriculum_exercises", ["lesson_id", "sort_order"])
    op.create_index("ix_curriculum_exercises_module_sort", "curriculum_exercises", ["module_id", "sort_order"])

    op.create_table(
        "user_curriculum_enrollments",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("curriculum_id", sa.Integer(), nullable=False),
        sa.Column("enrolled_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.Column("last_accessed_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["curriculum_id"], ["curricula.id"], ondelete="CASCADE"),
        sa.UniqueConstraint("user_id", "curriculum_id", name="uq_user_curriculum_enrollment"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_user_curriculum_enrollments_user_id", "user_curriculum_enrollments", ["user_id"])
    op.create_index("ix_user_curriculum_enrollments_curriculum_id", "user_curriculum_enrollments", ["curriculum_id"])
    op.create_index("ix_user_enrollments_user_accessed", "user_curriculum_enrollments", ["user_id", "last_accessed_at"])

    op.create_table(
        "user_curriculum_lesson_progress",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("lesson_id", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False, server_default="in_progress"),
        sa.Column("best_score", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("attempts_count", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("time_spent_seconds", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("completed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["lesson_id"], ["curriculum_lessons.id"], ondelete="CASCADE"),
        sa.UniqueConstraint("user_id", "lesson_id", name="uq_user_curriculum_lesson"),
        sa.CheckConstraint("status IN ('in_progress', 'completed')", name="ck_user_curr_lesson_status"),
        sa.CheckConstraint("best_score >= 0 AND best_score <= 100", name="ck_user_curr_lesson_score"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_user_curriculum_lesson_progress_user_id", "user_curriculum_lesson_progress", ["user_id"])
    op.create_index("ix_user_curriculum_lesson_progress_lesson_id", "user_curriculum_lesson_progress", ["lesson_id"])
    op.create_index("ix_user_curr_lesson_user_status", "user_curriculum_lesson_progress", ["user_id", "status"])

    op.create_table(
        "user_exercise_submissions",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("lesson_id", sa.Integer(), nullable=True),
        sa.Column("module_id", sa.Integer(), nullable=True),
        sa.Column("idempotency_key", sa.String(length=120), nullable=True),
        sa.Column("total_questions", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("correct_count", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("score_percent", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("passed", sa.Boolean(), nullable=False, server_default=sa.text("false")),
        sa.Column("answers_detail", postgresql.JSONB(astext_type=sa.Text()), nullable=False, server_default=sa.text("'[]'::jsonb")),
        sa.Column("submitted_at", sa.DateTime(timezone=True), nullable=False, server_default=sa.text("now()")),
        sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["lesson_id"], ["curriculum_lessons.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["module_id"], ["curriculum_modules.id"], ondelete="CASCADE"),
        sa.CheckConstraint("score_percent >= 0 AND score_percent <= 100", name="ck_user_ex_sub_score"),
        sa.CheckConstraint("total_questions >= 0 AND correct_count >= 0", name="ck_user_ex_sub_counts"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_user_exercise_submissions_user_id", "user_exercise_submissions", ["user_id"])
    op.create_index("ix_user_ex_sub_user_submitted", "user_exercise_submissions", ["user_id", "submitted_at"])
    op.create_index("ix_user_ex_sub_lesson_passed", "user_exercise_submissions", ["lesson_id", "passed"])
    op.create_index(
        "uq_user_ex_sub_idempotency",
        "user_exercise_submissions",
        ["user_id", "idempotency_key"],
        unique=True,
        postgresql_where=sa.text("idempotency_key IS NOT NULL"),
    )


def downgrade() -> None:
    op.drop_table("user_exercise_submissions")
    op.drop_table("user_curriculum_lesson_progress")
    op.drop_table("user_curriculum_enrollments")
    op.drop_table("curriculum_exercises")
    op.drop_table("curriculum_lessons")
    op.drop_table("curriculum_units")
    op.drop_table("curriculum_modules")
    op.drop_table("curricula")
    op.drop_table("proficiency_levels")
    op.drop_table("languages")
