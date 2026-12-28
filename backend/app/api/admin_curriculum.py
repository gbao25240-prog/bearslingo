"""RBAC-protected Admin Curriculum, Language, Level, Lesson & Analytics APIs (Part 15.9)."""

from __future__ import annotations

import re
from typing import Any, Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy import case, func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.api.deps import require_content_staff, require_staff
from app.db.session import get_db
from app.models.admin_cms import AdminAuditLog
from app.models.curriculum import (
    Curriculum,
    CurriculumExercise,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
    Language,
    ProficiencyLevel,
    UserCurriculumEnrollment,
    UserCurriculumLessonProgress,
    UserExerciseSubmission,
)
from app.models.user import User, now
from app.services.content_validator import build_coverage_and_quality_report, validate_curriculum
from app.services.curriculum_seed import seed_if_empty

router = APIRouter(prefix="/admin/curriculum", tags=["admin-curriculum"])

StatusType = Literal["draft", "review", "published", "archived"]
SkillType = Literal["vocabulary", "grammar", "reading", "listening", "speaking", "writing", "mixed"]
ExerciseType = Literal[
    "multiple_choice",
    "fill_blank",
    "matching",
    "sentence_ordering",
    "true_false",
    "reading_comprehension",
    "listening_comprehension",
    "vocabulary_practice",
    "grammar_practice",
]


def _audit(db: Session, actor: User, action: str, target_type: str, target_id: str, details: dict | None = None) -> None:
    db.add(
        AdminAuditLog(
            actor_id=actor.id,
            actor_email=actor.email,
            action=action,
            target_type=target_type,
            target_id=str(target_id),
            result="success",
            details=details or {},
            created_at=now(),
        )
    )


def _slugify(raw: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", raw.strip().lower()).strip("-")
    return slug[:95] or "item"


class LanguageCreate(BaseModel):
    code: str = Field(min_length=2, max_length=8, pattern=r"^[a-z]{2,8}$")
    name: str = Field(min_length=2, max_length=80)
    native_name: str = Field(min_length=1, max_length=80)
    flag_emoji: str = Field(default="", max_length=16)
    description: str = Field(default="", max_length=1000)
    proficiency_system: str = Field(default="CEFR", max_length=60)
    is_active: bool = True
    sort_order: int = Field(default=10, ge=0, le=999)


class LanguagePatch(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=80)
    native_name: str | None = Field(default=None, min_length=1, max_length=80)
    flag_emoji: str | None = Field(default=None, max_length=16)
    description: str | None = Field(default=None, max_length=1000)
    proficiency_system: str | None = Field(default=None, max_length=60)
    is_active: bool | None = None
    sort_order: int | None = Field(default=None, ge=0, le=999)


class LevelCreate(BaseModel):
    language_code: str = Field(min_length=2, max_length=8)
    code: str = Field(min_length=1, max_length=24)
    name: str = Field(min_length=2, max_length=120)
    framework: str = Field(min_length=2, max_length=48)
    certificate_note: str = Field(default="", max_length=200)
    description: str = Field(default="", max_length=1000)
    learning_outcomes: list[str] = Field(default_factory=list)
    required_knowledge: list[str] = Field(default_factory=list)
    completion_criteria: str = Field(default="", max_length=500)
    sort_order: int = Field(default=1, ge=0, le=999)
    is_active: bool = True


class LevelPatch(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=120)
    certificate_note: str | None = Field(default=None, max_length=200)
    description: str | None = Field(default=None, max_length=1000)
    learning_outcomes: list[str] | None = None
    required_knowledge: list[str] | None = None
    completion_criteria: str | None = Field(default=None, max_length=500)
    sort_order: int | None = Field(default=None, ge=0, le=999)
    is_active: bool | None = None


class CurriculumCreate(BaseModel):
    slug: str | None = Field(default=None, max_length=100)
    language_code: str = Field(min_length=2, max_length=8)
    level_id: int
    title: str = Field(min_length=3, max_length=180)
    description: str = Field(default="", max_length=2000)
    learning_goals: list[str] = Field(default_factory=list)
    estimated_hours: int = Field(default=10, ge=1, le=500)
    prerequisites: str = Field(default="", max_length=500)
    status: StatusType = "draft"
    sort_order: int = Field(default=0, ge=0, le=999)


class CurriculumPatch(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=180)
    description: str | None = Field(default=None, max_length=2000)
    learning_goals: list[str] | None = None
    estimated_hours: int | None = Field(default=None, ge=1, le=500)
    prerequisites: str | None = Field(default=None, max_length=500)
    status: StatusType | None = None
    sort_order: int | None = Field(default=None, ge=0, le=999)


class ModuleCreate(BaseModel):
    title: str = Field(min_length=2, max_length=180)
    description: str = Field(default="", max_length=1000)
    objectives: list[str] = Field(default_factory=list)
    sort_order: int = Field(default=1, ge=0, le=999)


class UnitCreate(BaseModel):
    title: str = Field(min_length=2, max_length=180)
    description: str = Field(default="", max_length=1000)
    sort_order: int = Field(default=1, ge=0, le=999)


class LessonCreate(BaseModel):
    slug: str | None = Field(default=None, max_length=120)
    title: str = Field(min_length=2, max_length=180)
    skill_focus: SkillType = "mixed"
    objective: str = Field(default="", max_length=1000)
    estimated_minutes: int = Field(default=15, ge=1, le=180)
    sort_order: int = Field(default=1, ge=0, le=999)
    content: dict[str, Any] = Field(default_factory=dict)
    status: StatusType = "published"


class LessonPatch(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=180)
    skill_focus: SkillType | None = None
    objective: str | None = Field(default=None, max_length=1000)
    estimated_minutes: int | None = Field(default=None, ge=1, le=180)
    sort_order: int | None = Field(default=None, ge=0, le=999)
    content: dict[str, Any] | None = None
    status: StatusType | None = None


class ExerciseCreate(BaseModel):
    lesson_id: int | None = None
    module_id: int | None = None
    exercise_type: ExerciseType = "multiple_choice"
    prompt: str = Field(min_length=3, max_length=1000)
    payload: dict[str, Any] = Field(default_factory=dict)
    correct_answer: dict[str, Any] = Field(default_factory=dict)
    explanation: str = Field(default="", max_length=1000)
    points: int = Field(default=10, ge=1, le=100)
    sort_order: int = Field(default=1, ge=0, le=999)


# ── Languages ─────────────────────────────────────────────────────────────────

@router.get("/languages")
def admin_list_languages(_staff: User = Depends(require_staff), db: Session = Depends(get_db)):
    seed_if_empty(db)
    langs = db.scalars(select(Language).order_by(Language.sort_order, Language.code)).all()
    return [
        {
            "code": l.code,
            "name": l.name,
            "native_name": l.native_name,
            "flag_emoji": l.flag_emoji,
            "description": l.description,
            "proficiency_system": l.proficiency_system,
            "is_active": l.is_active,
            "sort_order": l.sort_order,
        }
        for l in langs
    ]


@router.post("/languages", status_code=201)
def admin_create_language(data: LanguageCreate, staff: User = Depends(require_content_staff), db: Session = Depends(get_db)):
    if db.get(Language, data.code):
        raise HTTPException(409, "Mã ngôn ngữ đã tồn tại.")
    ts = now()
    lang = Language(**data.model_dump(), created_at=ts, updated_at=ts)
    db.add(lang)
    _audit(db, staff, "create_language", "language", data.code, {"name": data.name})
    db.commit()
    return {"code": lang.code, "name": lang.name, "is_active": lang.is_active}


@router.patch("/languages/{code}")
def admin_update_language(code: str, data: LanguagePatch, staff: User = Depends(require_content_staff), db: Session = Depends(get_db)):
    lang = db.get(Language, code)
    if not lang:
        raise HTTPException(404, "Không tìm thấy ngôn ngữ.")
    changes = data.model_dump(exclude_none=True)
    for k, v in changes.items():
        setattr(lang, k, v)
    lang.updated_at = now()
    _audit(db, staff, "update_language", "language", code, changes)
    db.commit()
    return {"code": lang.code, "name": lang.name, "is_active": lang.is_active}


# ── Proficiency Levels ────────────────────────────────────────────────────────

@router.get("/levels")
def admin_list_levels(
    language_code: str | None = Query(default=None),
    _staff: User = Depends(require_staff),
    db: Session = Depends(get_db),
):
    seed_if_empty(db)
    stmt = select(ProficiencyLevel)
    if language_code:
        stmt = stmt.where(ProficiencyLevel.language_code == language_code)
    rows = db.scalars(stmt.order_by(ProficiencyLevel.language_code, ProficiencyLevel.sort_order, ProficiencyLevel.id)).all()
    return [
        {
            "id": lv.id,
            "language_code": lv.language_code,
            "code": lv.code,
            "name": lv.name,
            "framework": lv.framework,
            "certificate_note": lv.certificate_note,
            "description": lv.description,
            "learning_outcomes": lv.learning_outcomes,
            "required_knowledge": lv.required_knowledge,
            "completion_criteria": lv.completion_criteria,
            "sort_order": lv.sort_order,
            "is_active": lv.is_active,
        }
        for lv in rows
    ]


@router.post("/levels", status_code=201)
def admin_create_level(data: LevelCreate, staff: User = Depends(require_content_staff), db: Session = Depends(get_db)):
    if not db.get(Language, data.language_code):
        raise HTTPException(404, "Không tìm thấy ngôn ngữ.")
    ts = now()
    lv = ProficiencyLevel(**data.model_dump(), created_at=ts, updated_at=ts)
    db.add(lv)
    try:
        db.flush()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Trình độ đã tồn tại cho ngôn ngữ và khung này.")
    _audit(db, staff, "create_level", "proficiency_level", str(lv.id), {"language_code": lv.language_code, "code": lv.code})
    db.commit()
    return {"id": lv.id, "code": lv.code, "name": lv.name}


@router.patch("/levels/{level_id}")
def admin_update_level(level_id: int, data: LevelPatch, staff: User = Depends(require_content_staff), db: Session = Depends(get_db)):
    lv = db.get(ProficiencyLevel, level_id)
    if not lv:
        raise HTTPException(404, "Không tìm thấy trình độ.")
    changes = data.model_dump(exclude_none=True)
    for k, v in changes.items():
        setattr(lv, k, v)
    lv.updated_at = now()
    _audit(db, staff, "update_level", "proficiency_level", str(level_id), changes)
    db.commit()
    return {"id": lv.id, "code": lv.code, "name": lv.name, "is_active": lv.is_active}


# ── Curricula ─────────────────────────────────────────────────────────────────

@router.get("/curricula")
def admin_list_curricula(
    language_code: str | None = Query(default=None),
    status: StatusType | None = Query(default=None),
    _staff: User = Depends(require_staff),
    db: Session = Depends(get_db),
):
    seed_if_empty(db)
    stmt = select(Curriculum)
    if language_code:
        stmt = stmt.where(Curriculum.language_code == language_code)
    if status:
        stmt = stmt.where(Curriculum.status == status)
    rows = db.scalars(stmt.order_by(Curriculum.language_code, Curriculum.sort_order, Curriculum.id)).all()
    levels = {lv.id: lv for lv in db.scalars(select(ProficiencyLevel)).all()}
    return [
        {
            "id": c.id,
            "slug": c.slug,
            "language_code": c.language_code,
            "level_id": c.level_id,
            "level_code": levels[c.level_id].code if c.level_id in levels else "",
            "title": c.title,
            "description": c.description,
            "learning_goals": c.learning_goals,
            "estimated_hours": c.estimated_hours,
            "prerequisites": c.prerequisites,
            "status": c.status,
            "sort_order": c.sort_order,
        }
        for c in rows
    ]


@router.post("/curricula", status_code=201)
def admin_create_curriculum(data: CurriculumCreate, staff: User = Depends(require_content_staff), db: Session = Depends(get_db)):
    if not db.get(Language, data.language_code):
        raise HTTPException(404, "Không tìm thấy ngôn ngữ.")
    lv = db.get(ProficiencyLevel, data.level_id)
    if not lv or lv.language_code != data.language_code:
        raise HTTPException(422, "Trình độ không khớp với ngôn ngữ đã chọn.")
    slug = _slugify(data.slug or f"{data.language_code}-{lv.code}-{data.title}")
    ts = now()
    curr = Curriculum(
        slug=slug,
        language_code=data.language_code,
        level_id=data.level_id,
        title=data.title,
        description=data.description,
        learning_goals=data.learning_goals,
        estimated_hours=data.estimated_hours,
        prerequisites=data.prerequisites,
        status=data.status,
        sort_order=data.sort_order,
        created_by=staff.id,
        created_at=ts,
        updated_at=ts,
        published_at=ts if data.status == "published" else None,
    )
    db.add(curr)
    try:
        db.flush()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Slug giáo trình đã tồn tại.")
    _audit(db, staff, "create_curriculum", "curriculum", str(curr.id), {"slug": curr.slug, "status": curr.status})
    db.commit()
    return {"id": curr.id, "slug": curr.slug, "title": curr.title, "status": curr.status}


@router.patch("/curricula/{curriculum_id}")
def admin_update_curriculum(curriculum_id: int, data: CurriculumPatch, staff: User = Depends(require_content_staff), db: Session = Depends(get_db)):
    curr = db.get(Curriculum, curriculum_id)
    if not curr:
        raise HTTPException(404, "Không tìm thấy giáo trình.")
    changes = data.model_dump(exclude_none=True)
    for k, v in changes.items():
        setattr(curr, k, v)
    ts = now()
    curr.updated_at = ts
    if changes.get("status") == "published" and curr.published_at is None:
        curr.published_at = ts
    _audit(db, staff, "update_curriculum", "curriculum", str(curriculum_id), changes)
    db.commit()
    return {"id": curr.id, "slug": curr.slug, "title": curr.title, "status": curr.status}


@router.post("/curricula/{curriculum_id}/validate")
def admin_validate_curriculum(curriculum_id: int, staff: User = Depends(require_content_staff), db: Session = Depends(get_db)):
    curr = db.get(Curriculum, curriculum_id)
    if not curr:
        raise HTTPException(404, "Không tìm thấy giáo trình.")
    report = validate_curriculum(db, curr)
    curr.quality_checked = report["passed"]
    curr.quality_notes = "Passed automated quality gate." if report["passed"] else "; ".join(report["issues"][:5])
    curr.updated_at = now()
    _audit(db, staff, "validate_curriculum", "curriculum", str(curriculum_id), {"passed": report["passed"], "issue_count": report["issue_count"]})
    db.commit()
    return report


@router.get("/quality-report")
def admin_quality_report(_staff: User = Depends(require_staff), db: Session = Depends(get_db)):
    seed_if_empty(db)
    return build_coverage_and_quality_report(db)


# ── Modules, Units, Lessons, Exercises ────────────────────────────────────────

@router.post("/curricula/{curriculum_id}/modules", status_code=201)
def admin_create_module(curriculum_id: int, data: ModuleCreate, staff: User = Depends(require_content_staff), db: Session = Depends(get_db)):
    if not db.get(Curriculum, curriculum_id):
        raise HTTPException(404, "Không tìm thấy giáo trình.")
    ts = now()
    mod = CurriculumModule(curriculum_id=curriculum_id, **data.model_dump(), created_at=ts, updated_at=ts)
    db.add(mod)
    db.flush()
    _audit(db, staff, "create_module", "curriculum_module", str(mod.id), {"curriculum_id": curriculum_id, "title": mod.title})
    db.commit()
    return {"id": mod.id, "title": mod.title, "curriculum_id": curriculum_id}


@router.post("/modules/{module_id}/units", status_code=201)
def admin_create_unit(module_id: int, data: UnitCreate, staff: User = Depends(require_content_staff), db: Session = Depends(get_db)):
    if not db.get(CurriculumModule, module_id):
        raise HTTPException(404, "Không tìm thấy chương.")
    unit = CurriculumUnit(module_id=module_id, **data.model_dump())
    db.add(unit)
    db.flush()
    _audit(db, staff, "create_unit", "curriculum_unit", str(unit.id), {"module_id": module_id, "title": unit.title})
    db.commit()
    return {"id": unit.id, "title": unit.title, "module_id": module_id}


@router.post("/units/{unit_id}/lessons", status_code=201)
def admin_create_lesson(unit_id: int, data: LessonCreate, staff: User = Depends(require_content_staff), db: Session = Depends(get_db)):
    if not db.get(CurriculumUnit, unit_id):
        raise HTTPException(404, "Không tìm thấy unit.")
    slug = _slugify(data.slug or f"u{unit_id}-{data.title}")
    ts = now()
    lesson = CurriculumLesson(
        unit_id=unit_id,
        slug=slug,
        title=data.title,
        skill_focus=data.skill_focus,
        objective=data.objective,
        estimated_minutes=data.estimated_minutes,
        sort_order=data.sort_order,
        content=data.content,
        status=data.status,
        created_at=ts,
        updated_at=ts,
    )
    db.add(lesson)
    try:
        db.flush()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Slug bài học đã tồn tại.")
    _audit(db, staff, "create_lesson", "curriculum_lesson", str(lesson.id), {"unit_id": unit_id, "slug": slug})
    db.commit()
    return {"id": lesson.id, "slug": lesson.slug, "title": lesson.title, "status": lesson.status}


@router.patch("/lessons/{lesson_id}")
def admin_update_lesson(lesson_id: int, data: LessonPatch, staff: User = Depends(require_content_staff), db: Session = Depends(get_db)):
    lesson = db.get(CurriculumLesson, lesson_id)
    if not lesson:
        raise HTTPException(404, "Không tìm thấy bài học.")
    changes = data.model_dump(exclude_none=True)
    for k, v in changes.items():
        setattr(lesson, k, v)
    lesson.updated_at = now()
    _audit(db, staff, "update_lesson", "curriculum_lesson", str(lesson_id), {k: v for k, v in changes.items() if k != "content"})
    db.commit()
    return {"id": lesson.id, "slug": lesson.slug, "title": lesson.title, "status": lesson.status}


@router.post("/exercises", status_code=201)
def admin_create_exercise(data: ExerciseCreate, staff: User = Depends(require_content_staff), db: Session = Depends(get_db)):
    if data.lesson_id is None and data.module_id is None:
        raise HTTPException(422, "Phải chọn lesson_id hoặc module_id.")
    if data.lesson_id is not None and not db.get(CurriculumLesson, data.lesson_id):
        raise HTTPException(404, "Không tìm thấy bài học.")
    if data.module_id is not None and not db.get(CurriculumModule, data.module_id):
        raise HTTPException(404, "Không tìm thấy chương.")
    ex = CurriculumExercise(**data.model_dump())
    db.add(ex)
    db.flush()
    _audit(db, staff, "create_exercise", "curriculum_exercise", str(ex.id), {"lesson_id": data.lesson_id, "module_id": data.module_id, "type": data.exercise_type})
    db.commit()
    return {"id": ex.id, "exercise_type": ex.exercise_type, "lesson_id": ex.lesson_id, "module_id": ex.module_id}


# ── Curriculum Analytics ──────────────────────────────────────────────────────

@router.get("/analytics")
def admin_curriculum_analytics(_staff: User = Depends(require_staff), db: Session = Depends(get_db)):
    """Real database analytics for Part 15.9: learners, curricula usage, completion & high-error lessons."""
    seed_if_empty(db)
    total_enrolled_learners = db.scalar(select(func.count(func.distinct(UserCurriculumEnrollment.user_id)))) or 0
    total_enrollments = db.scalar(select(func.count(UserCurriculumEnrollment.id))) or 0
    total_submissions = db.scalar(select(func.count(UserExerciseSubmission.id))) or 0
    passed_submissions = db.scalar(select(func.count(UserExerciseSubmission.id)).where(UserExerciseSubmission.passed.is_(True))) or 0

    top_curricula_rows = db.execute(
        select(
            Curriculum.id,
            Curriculum.title,
            Curriculum.language_code,
            func.count(UserCurriculumEnrollment.id).label("enrollments"),
        )
        .outerjoin(UserCurriculumEnrollment, UserCurriculumEnrollment.curriculum_id == Curriculum.id)
        .group_by(Curriculum.id)
        .order_by(func.count(UserCurriculumEnrollment.id).desc(), Curriculum.id)
        .limit(8)
    ).all()

    popular_lessons_rows = db.execute(
        select(
            CurriculumLesson.id,
            CurriculumLesson.title,
            func.count(UserCurriculumLessonProgress.id).label("learners"),
            func.sum(case((UserCurriculumLessonProgress.status == "completed", 1), else_=0)).label("completed"),
        )
        .join(UserCurriculumLessonProgress, UserCurriculumLessonProgress.lesson_id == CurriculumLesson.id)
        .group_by(CurriculumLesson.id)
        .order_by(func.count(UserCurriculumLessonProgress.id).desc())
        .limit(8)
    ).all()

    hard_lessons_rows = db.execute(
        select(
            CurriculumLesson.id,
            CurriculumLesson.title,
            func.count(UserExerciseSubmission.id).label("attempts"),
            func.avg(UserExerciseSubmission.score_percent).label("avg_score"),
            func.sum(case((UserExerciseSubmission.passed.is_(False), 1), else_=0)).label("failed"),
        )
        .join(UserExerciseSubmission, UserExerciseSubmission.lesson_id == CurriculumLesson.id)
        .group_by(CurriculumLesson.id)
        .order_by(func.avg(UserExerciseSubmission.score_percent).asc())
        .limit(8)
    ).all()

    return {
        "summary": {
            "active_languages": db.scalar(select(func.count(Language.code)).where(Language.is_active.is_(True))) or 0,
            "total_levels": db.scalar(select(func.count(ProficiencyLevel.id))) or 0,
            "published_curricula": db.scalar(select(func.count(Curriculum.id)).where(Curriculum.status == "published")) or 0,
            "published_lessons": db.scalar(select(func.count(CurriculumLesson.id)).where(CurriculumLesson.status == "published")) or 0,
            "enrolled_learners": total_enrolled_learners,
            "total_enrollments": total_enrollments,
            "total_submissions": total_submissions,
            "pass_rate_percent": int(round((passed_submissions / total_submissions) * 100)) if total_submissions else 0,
        },
        "top_curricula": [
            {"id": r.id, "title": r.title, "language_code": r.language_code, "enrollments": int(r.enrollments or 0)}
            for r in top_curricula_rows
        ],
        "popular_lessons": [
            {
                "id": r.id,
                "title": r.title,
                "learners": int(r.learners or 0),
                "completed": int(r.completed or 0),
                "completion_rate_percent": int(round(((r.completed or 0) / r.learners) * 100)) if r.learners else 0,
            }
            for r in popular_lessons_rows
        ],
        "high_error_lessons": [
            {
                "id": r.id,
                "title": r.title,
                "attempts": int(r.attempts or 0),
                "failed_attempts": int(r.failed or 0),
                "average_score_percent": int(round(float(r.avg_score or 0))),
            }
            for r in hard_lessons_rows
        ],
    }
