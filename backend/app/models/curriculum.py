"""SQLAlchemy models for BEARLINGO Part 15 – Multilingual Curriculum, Lessons, Exercises & Progress."""

from datetime import datetime

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models.user import now

CURRICULUM_STATUSES = ("draft", "review", "published", "archived")
ASSESSMENT_SCOPES = ("lesson", "unit", "module", "final")
LESSON_SKILLS = ("vocabulary", "grammar", "reading", "listening", "speaking", "writing", "mixed")
EXERCISE_TYPES = (
    "multiple_choice",
    "fill_blank",
    "matching",
    "sentence_ordering",
    "true_false",
    "reading_comprehension",
    "listening_comprehension",
    "vocabulary_practice",
    "grammar_practice",
)


class Language(Base):
    """Managed language catalog (7 initial languages, extensible without schema rewrite)."""

    __tablename__ = "languages"
    __table_args__ = (
        CheckConstraint("sort_order >= 0", name="ck_languages_sort"),
        Index("ix_languages_active_sort", "is_active", "sort_order"),
    )

    code: Mapped[str] = mapped_column(String(8), primary_key=True)
    name: Mapped[str] = mapped_column(String(80))
    native_name: Mapped[str] = mapped_column(String(80))
    flag_emoji: Mapped[str] = mapped_column(String(16), default="")
    description: Mapped[str] = mapped_column(Text, default="")
    proficiency_system: Mapped[str] = mapped_column(String(60), default="CEFR")
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class ProficiencyLevel(Base):
    """Language-specific proficiency levels (CEFR, HSK 2.0, JLPT, TOPIK, etc.)."""

    __tablename__ = "proficiency_levels"
    __table_args__ = (
        UniqueConstraint("language_code", "framework", "code", name="uq_proficiency_lang_fw_code"),
        CheckConstraint("sort_order >= 0", name="ck_proficiency_levels_sort"),
        Index("ix_proficiency_lang_sort", "language_code", "sort_order"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    language_code: Mapped[str] = mapped_column(ForeignKey("languages.code", ondelete="CASCADE"), index=True)
    code: Mapped[str] = mapped_column(String(24))
    name: Mapped[str] = mapped_column(String(120))
    framework: Mapped[str] = mapped_column(String(48))
    certificate_note: Mapped[str] = mapped_column(String(200), default="")
    description: Mapped[str] = mapped_column(Text, default="")
    learning_outcomes: Mapped[list] = mapped_column(JSONB, default=list)
    required_knowledge: Mapped[list] = mapped_column(JSONB, default=list)
    completion_criteria: Mapped[str] = mapped_column(Text, default="")
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class Curriculum(Base):
    """Structured learning curriculum belonging to a language and proficiency level."""

    __tablename__ = "curricula"
    __table_args__ = (
        CheckConstraint("status IN ('draft', 'review', 'published', 'archived')", name="ck_curricula_status"),
        CheckConstraint("estimated_hours >= 1", name="ck_curricula_hours"),
        CheckConstraint("sort_order >= 0", name="ck_curricula_sort"),
        Index("ix_curricula_lang_level_status", "language_code", "level_id", "status"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    slug: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    language_code: Mapped[str] = mapped_column(ForeignKey("languages.code", ondelete="CASCADE"), index=True)
    level_id: Mapped[int] = mapped_column(ForeignKey("proficiency_levels.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(180))
    description: Mapped[str] = mapped_column(Text, default="")
    learning_goals: Mapped[list] = mapped_column(JSONB, default=list)
    estimated_hours: Mapped[int] = mapped_column(Integer, default=10)
    prerequisites: Mapped[str] = mapped_column(Text, default="")
    status: Mapped[str] = mapped_column(String(16), default="published")
    quality_checked: Mapped[bool] = mapped_column(Boolean, default=False)
    quality_notes: Mapped[str] = mapped_column(Text, default="")
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    created_by: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    published_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)


class CurriculumModule(Base):
    """Chapter / Module inside a curriculum."""

    __tablename__ = "curriculum_modules"
    __table_args__ = (
        CheckConstraint("sort_order >= 0", name="ck_curriculum_modules_sort"),
        Index("ix_curriculum_modules_curr_sort", "curriculum_id", "sort_order"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    curriculum_id: Mapped[int] = mapped_column(ForeignKey("curricula.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(180))
    description: Mapped[str] = mapped_column(Text, default="")
    objectives: Mapped[list] = mapped_column(JSONB, default=list)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class CurriculumUnit(Base):
    """Unit grouping lessons inside a module."""

    __tablename__ = "curriculum_units"
    __table_args__ = (
        CheckConstraint("sort_order >= 0", name="ck_curriculum_units_sort"),
        Index("ix_curriculum_units_mod_sort", "module_id", "sort_order"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    module_id: Mapped[int] = mapped_column(ForeignKey("curriculum_modules.id", ondelete="CASCADE"), index=True)
    title: Mapped[str] = mapped_column(String(180))
    description: Mapped[str] = mapped_column(Text, default="")
    sort_order: Mapped[int] = mapped_column(Integer, default=0)


class CurriculumLesson(Base):
    """Real lesson with multi-skill learning content."""

    __tablename__ = "curriculum_lessons"
    __table_args__ = (
        CheckConstraint(
            "skill_focus IN ('vocabulary', 'grammar', 'reading', 'listening', 'speaking', 'writing', 'mixed')",
            name="ck_curriculum_lessons_skill",
        ),
        CheckConstraint("status IN ('draft', 'review', 'published', 'archived')", name="ck_curriculum_lessons_status"),
        CheckConstraint("estimated_minutes >= 1", name="ck_curriculum_lessons_minutes"),
        CheckConstraint("sort_order >= 0", name="ck_curriculum_lessons_sort"),
        Index("ix_curriculum_lessons_unit_sort", "unit_id", "sort_order"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    unit_id: Mapped[int] = mapped_column(ForeignKey("curriculum_units.id", ondelete="CASCADE"), index=True)
    slug: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    title: Mapped[str] = mapped_column(String(180))
    skill_focus: Mapped[str] = mapped_column(String(24), default="mixed")
    objective: Mapped[str] = mapped_column(Text, default="")
    estimated_minutes: Mapped[int] = mapped_column(Integer, default=15)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)
    content: Mapped[dict] = mapped_column(JSONB, default=dict)
    status: Mapped[str] = mapped_column(String(16), default="published")
    quality_checked: Mapped[bool] = mapped_column(Boolean, default=False)
    quality_notes: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class CurriculumExercise(Base):
    """Graded exercise belonging to a lesson, unit assessment, module assessment, or final assessment."""

    __tablename__ = "curriculum_exercises"
    __table_args__ = (
        CheckConstraint(
            "exercise_type IN ('multiple_choice', 'fill_blank', 'matching', 'sentence_ordering', "
            "'true_false', 'reading_comprehension', 'listening_comprehension', 'vocabulary_practice', 'grammar_practice')",
            name="ck_curriculum_exercises_type",
        ),
        CheckConstraint("assessment_scope IN ('lesson', 'unit', 'module', 'final')", name="ck_curriculum_exercises_scope"),
        CheckConstraint("points >= 1", name="ck_curriculum_exercises_points"),
        CheckConstraint("sort_order >= 0", name="ck_curriculum_exercises_sort"),
        CheckConstraint(
            "lesson_id IS NOT NULL OR unit_id IS NOT NULL OR module_id IS NOT NULL OR curriculum_id IS NOT NULL",
            name="ck_curriculum_exercises_owner",
        ),
        Index("ix_curriculum_exercises_lesson_sort", "lesson_id", "sort_order"),
        Index("ix_curriculum_exercises_unit_sort", "unit_id", "sort_order"),
        Index("ix_curriculum_exercises_module_sort", "module_id", "sort_order"),
        Index("ix_curriculum_exercises_curr_sort", "curriculum_id", "sort_order"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    lesson_id: Mapped[int | None] = mapped_column(ForeignKey("curriculum_lessons.id", ondelete="CASCADE"), nullable=True)
    unit_id: Mapped[int | None] = mapped_column(ForeignKey("curriculum_units.id", ondelete="CASCADE"), nullable=True)
    module_id: Mapped[int | None] = mapped_column(ForeignKey("curriculum_modules.id", ondelete="CASCADE"), nullable=True)
    curriculum_id: Mapped[int | None] = mapped_column(ForeignKey("curricula.id", ondelete="CASCADE"), nullable=True)
    assessment_scope: Mapped[str] = mapped_column(String(16), default="lesson")
    exercise_type: Mapped[str] = mapped_column(String(32))
    prompt: Mapped[str] = mapped_column(Text)
    payload: Mapped[dict] = mapped_column(JSONB, default=dict)
    correct_answer: Mapped[dict] = mapped_column(JSONB, default=dict)
    explanation: Mapped[str] = mapped_column(Text, default="")
    points: Mapped[int] = mapped_column(Integer, default=10)
    sort_order: Mapped[int] = mapped_column(Integer, default=0)


class UserCurriculumEnrollment(Base):
    """Tracks which curricula a user has enrolled in."""

    __tablename__ = "user_curriculum_enrollments"
    __table_args__ = (
        UniqueConstraint("user_id", "curriculum_id", name="uq_user_curriculum_enrollment"),
        Index("ix_user_enrollments_user_accessed", "user_id", "last_accessed_at"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    curriculum_id: Mapped[int] = mapped_column(ForeignKey("curricula.id", ondelete="CASCADE"), index=True)
    enrolled_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    last_accessed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)


class UserCurriculumLessonProgress(Base):
    """Per-user completion and best score for each curriculum lesson."""

    __tablename__ = "user_curriculum_lesson_progress"
    __table_args__ = (
        UniqueConstraint("user_id", "lesson_id", name="uq_user_curriculum_lesson"),
        CheckConstraint("status IN ('in_progress', 'completed')", name="ck_user_curr_lesson_status"),
        CheckConstraint("best_score >= 0 AND best_score <= 100", name="ck_user_curr_lesson_score"),
        Index("ix_user_curr_lesson_user_status", "user_id", "status"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    lesson_id: Mapped[int] = mapped_column(ForeignKey("curriculum_lessons.id", ondelete="CASCADE"), index=True)
    status: Mapped[str] = mapped_column(String(16), default="in_progress")
    best_score: Mapped[int] = mapped_column(Integer, default=0)
    attempts_count: Mapped[int] = mapped_column(Integer, default=0)
    time_spent_seconds: Mapped[int] = mapped_column(Integer, default=0)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)


class UserExerciseSubmission(Base):
    """Idempotent record of a user's exercise or module assessment submission."""

    __tablename__ = "user_exercise_submissions"
    __table_args__ = (
        CheckConstraint("score_percent >= 0 AND score_percent <= 100", name="ck_user_ex_sub_score"),
        CheckConstraint("total_questions >= 0 AND correct_count >= 0", name="ck_user_ex_sub_counts"),
        Index("ix_user_ex_sub_user_submitted", "user_id", "submitted_at"),
        Index("ix_user_ex_sub_lesson_passed", "lesson_id", "passed"),
        Index(
            "uq_user_ex_sub_idempotency",
            "user_id",
            "idempotency_key",
            unique=True,
            postgresql_where=text("idempotency_key IS NOT NULL"),
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    lesson_id: Mapped[int | None] = mapped_column(ForeignKey("curriculum_lessons.id", ondelete="CASCADE"), nullable=True)
    unit_id: Mapped[int | None] = mapped_column(ForeignKey("curriculum_units.id", ondelete="CASCADE"), nullable=True)
    module_id: Mapped[int | None] = mapped_column(ForeignKey("curriculum_modules.id", ondelete="CASCADE"), nullable=True)
    curriculum_id: Mapped[int | None] = mapped_column(ForeignKey("curricula.id", ondelete="CASCADE"), nullable=True)
    idempotency_key: Mapped[str | None] = mapped_column(String(120), nullable=True)
    total_questions: Mapped[int] = mapped_column(Integer, default=0)
    correct_count: Mapped[int] = mapped_column(Integer, default=0)
    score_percent: Mapped[int] = mapped_column(Integer, default=0)
    passed: Mapped[bool] = mapped_column(Boolean, default=False)
    answers_detail: Mapped[list] = mapped_column(JSONB, default=list)
    submitted_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=now)
