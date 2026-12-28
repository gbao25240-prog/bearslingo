"""admin rbac, cms content tables, and audit logs

Revision ID: f4a8d92e1c31
Revises: e9b2c41f7a80
Create Date: 2026-12-28 23:05:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = "f4a8d92e1c31"
down_revision: Union[str, Sequence[str], None] = "e9b2c41f7a80"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Expand users with RBAC columns and create CMS & Audit Log tables."""
    op.add_column("users", sa.Column("role", sa.String(length=20), nullable=False, server_default="user"))
    op.add_column("users", sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.text("true")))
    op.add_column("users", sa.Column("last_active_at", sa.DateTime(timezone=True), nullable=True))
    op.create_check_constraint(
        "ck_users_role",
        "users",
        "role IN ('user', 'content_manager', 'moderator', 'admin')",
    )

    op.create_table(
        "cms_courses",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("code", sa.String(length=60), nullable=False),
        sa.Column("language", sa.String(length=8), nullable=False),
        sa.Column("framework", sa.String(length=30), nullable=False),
        sa.Column("cefr_level", sa.String(length=20), nullable=False),
        sa.Column("title", sa.String(length=160), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("created_by", sa.Integer(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("published_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_cms_courses_status"),
        sa.ForeignKeyConstraint(["created_by"], ["users.id"], ondelete="SET NULL"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("code"),
    )
    op.create_index("ix_cms_courses_status", "cms_courses", ["status"], unique=False)

    op.create_table(
        "cms_lessons",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("course_id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(length=160), nullable=False),
        sa.Column("topic", sa.String(length=100), nullable=False),
        sa.Column("unit", sa.String(length=100), nullable=False),
        sa.Column("lesson_type", sa.String(length=20), nullable=False),
        sa.Column("sort_order", sa.Integer(), nullable=False),
        sa.Column("content", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("published_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint("lesson_type IN ('vocab', 'grammar', 'practice')", name="ck_cms_lessons_type"),
        sa.CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_cms_lessons_status"),
        sa.CheckConstraint("sort_order >= 0", name="ck_cms_lessons_sort"),
        sa.ForeignKeyConstraint(["course_id"], ["cms_courses.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_cms_lessons_course_id", "cms_lessons", ["course_id"], unique=False)
    op.create_index("ix_cms_lessons_course_order", "cms_lessons", ["course_id", "sort_order"], unique=False)

    op.create_table(
        "cms_vocabularies",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("language", sa.String(length=8), nullable=False),
        sa.Column("cefr_level", sa.String(length=20), nullable=False),
        sa.Column("word", sa.String(length=80), nullable=False),
        sa.Column("reading", sa.String(length=100), nullable=False),
        sa.Column("pos", sa.String(length=40), nullable=False),
        sa.Column("meaning", sa.String(length=200), nullable=False),
        sa.Column("example", sa.Text(), nullable=False),
        sa.Column("example_vi", sa.Text(), nullable=False),
        sa.Column("topic", sa.String(length=100), nullable=False),
        sa.Column("note", sa.Text(), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_cms_vocabularies_status"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "uq_cms_vocab_lang_level_word",
        "cms_vocabularies",
        ["language", "cefr_level", "word"],
        unique=True,
    )
    op.create_index("ix_cms_vocab_topic_status", "cms_vocabularies", ["topic", "status"], unique=False)

    op.create_table(
        "cms_skill_contents",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("skill", sa.String(length=16), nullable=False),
        sa.Column("language", sa.String(length=8), nullable=False),
        sa.Column("cefr_level", sa.String(length=20), nullable=False),
        sa.Column("title", sa.String(length=160), nullable=False),
        sa.Column("topic", sa.String(length=100), nullable=False),
        sa.Column("explanation", sa.Text(), nullable=False),
        sa.Column("audio_url", sa.String(length=500), nullable=False),
        sa.Column("transcript", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("examples", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("questions", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("published_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint("skill IN ('grammar', 'listening', 'reading')", name="ck_cms_skill_contents_skill"),
        sa.CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_cms_skill_contents_status"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_cms_skill_contents_skill_status", "cms_skill_contents", ["skill", "status"], unique=False)

    op.create_table(
        "cms_questions",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("bank_type", sa.String(length=16), nullable=False),
        sa.Column("language", sa.String(length=8), nullable=False),
        sa.Column("cefr_level", sa.String(length=20), nullable=False),
        sa.Column("skill", sa.String(length=16), nullable=False),
        sa.Column("difficulty", sa.Integer(), nullable=False),
        sa.Column("prompt", sa.Text(), nullable=False),
        sa.Column("options", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("correct_answer", sa.String(length=240), nullable=False),
        sa.Column("explanation", sa.Text(), nullable=False),
        sa.Column("audio_text", sa.Text(), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("bank_type IN ('practice', 'placement')", name="ck_cms_questions_bank_type"),
        sa.CheckConstraint("skill IN ('vocabulary', 'grammar', 'listening', 'reading')", name="ck_cms_questions_skill"),
        sa.CheckConstraint("difficulty >= 1 AND difficulty <= 3", name="ck_cms_questions_difficulty"),
        sa.CheckConstraint("status IN ('draft', 'published', 'archived')", name="ck_cms_questions_status"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_cms_questions_bank_skill_status", "cms_questions", ["bank_type", "skill", "status"], unique=False)

    op.create_table(
        "admin_audit_logs",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("actor_id", sa.Integer(), nullable=True),
        sa.Column("actor_email", sa.String(length=254), nullable=False),
        sa.Column("action", sa.String(length=64), nullable=False),
        sa.Column("target_type", sa.String(length=48), nullable=False),
        sa.Column("target_id", sa.String(length=80), nullable=False),
        sa.Column("result", sa.String(length=16), nullable=False),
        sa.Column("details", postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("result IN ('success', 'failure')", name="ck_admin_audit_logs_result"),
        sa.ForeignKeyConstraint(["actor_id"], ["users.id"], ondelete="SET NULL"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_admin_audit_logs_created", "admin_audit_logs", ["created_at"], unique=False)
    op.create_index("ix_admin_audit_logs_actor_created", "admin_audit_logs", ["actor_id", "created_at"], unique=False)

    cms_tables = (
        "cms_courses",
        "cms_lessons",
        "cms_vocabularies",
        "cms_skill_contents",
        "cms_questions",
        "admin_audit_logs",
    )
    for table in cms_tables:
        op.execute(f"ALTER TABLE {table} ENABLE ROW LEVEL SECURITY")
    op.execute(
        """DO $$ DECLARE r text; BEGIN FOREACH r IN ARRAY ARRAY['anon','authenticated'] LOOP
        IF EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r) THEN
            EXECUTE format('REVOKE ALL ON cms_courses, cms_lessons, cms_vocabularies, cms_skill_contents, cms_questions, admin_audit_logs FROM %I', r);
            EXECUTE format('REVOKE ALL ON SEQUENCE cms_courses_id_seq, cms_lessons_id_seq, cms_vocabularies_id_seq, cms_skill_contents_id_seq, cms_questions_id_seq, admin_audit_logs_id_seq FROM %I', r);
        END IF; END LOOP; END $$"""
    )


def downgrade() -> None:
    """Drop Part 13 CMS & Audit Log tables and revert users RBAC columns."""
    op.drop_index("ix_admin_audit_logs_actor_created", table_name="admin_audit_logs")
    op.drop_index("ix_admin_audit_logs_created", table_name="admin_audit_logs")
    op.drop_table("admin_audit_logs")
    op.drop_index("ix_cms_questions_bank_skill_status", table_name="cms_questions")
    op.drop_table("cms_questions")
    op.drop_index("ix_cms_skill_contents_skill_status", table_name="cms_skill_contents")
    op.drop_table("cms_skill_contents")
    op.drop_index("ix_cms_vocab_topic_status", table_name="cms_vocabularies")
    op.drop_index("uq_cms_vocab_lang_level_word", table_name="cms_vocabularies")
    op.drop_table("cms_vocabularies")
    op.drop_index("ix_cms_lessons_course_order", table_name="cms_lessons")
    op.drop_index("ix_cms_lessons_course_id", table_name="cms_lessons")
    op.drop_table("cms_lessons")
    op.drop_index("ix_cms_courses_status", table_name="cms_courses")
    op.drop_table("cms_courses")
    op.drop_constraint("ck_users_role", "users", type_="check")
    op.drop_column("users", "last_active_at")
    op.drop_column("users", "is_active")
    op.drop_column("users", "role")
