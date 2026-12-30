"""Authenticated learner APIs for BEARLINGO Part 15 – Multilingual Curricula, Lessons & Exercises."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.api.deps import current_user
from app.db.session import get_db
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
from app.services.content_validator import build_coverage_and_quality_report
from app.services.curriculum import (
    serialize_exercise_for_learner,
    submit_lesson_exercises,
    submit_module_assessment,
    submit_scoped_assessment,
)
from app.services.curriculum_seed import seed_if_empty

router = APIRouter(prefix="/curriculum", tags=["curriculum"], dependencies=[Depends(current_user)])


class ExerciseSubmitRequest(BaseModel):
    answers: dict[str, Any] = Field(default_factory=dict)
    time_spent_seconds: int = Field(default=0, ge=0, le=7200)
    idempotency_key: str | None = Field(default=None, max_length=120)


@router.get("/languages")
def list_languages(user: User = Depends(current_user), db: Session = Depends(get_db)):
    seed_if_empty(db)
    langs = db.scalars(select(Language).where(Language.is_active.is_(True)).order_by(Language.sort_order, Language.code)).all()

    level_counts = dict(
        db.execute(
            select(ProficiencyLevel.language_code, func.count(ProficiencyLevel.id))
            .where(ProficiencyLevel.is_active.is_(True))
            .group_by(ProficiencyLevel.language_code)
        ).all()
    )
    curr_counts = dict(
        db.execute(
            select(Curriculum.language_code, func.count(Curriculum.id))
            .where(Curriculum.status == "published")
            .group_by(Curriculum.language_code)
        ).all()
    )
    completed_by_lang = dict(
        db.execute(
            select(Curriculum.language_code, func.count(UserCurriculumLessonProgress.id))
            .join(CurriculumModule, CurriculumModule.curriculum_id == Curriculum.id)
            .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
            .join(CurriculumLesson, CurriculumLesson.unit_id == CurriculumUnit.id)
            .join(UserCurriculumLessonProgress, UserCurriculumLessonProgress.lesson_id == CurriculumLesson.id)
            .where(
                UserCurriculumLessonProgress.user_id == user.id,
                UserCurriculumLessonProgress.status == "completed",
            )
            .group_by(Curriculum.language_code)
        ).all()
    )
    total_by_lang = dict(
        db.execute(
            select(Curriculum.language_code, func.count(CurriculumLesson.id))
            .join(CurriculumModule, CurriculumModule.curriculum_id == Curriculum.id)
            .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
            .join(CurriculumLesson, CurriculumLesson.unit_id == CurriculumUnit.id)
            .where(Curriculum.status == "published", CurriculumLesson.status == "published")
            .group_by(Curriculum.language_code)
        ).all()
    )

    return [
        {
            "code": lang.code,
            "name": lang.name,
            "native_name": lang.native_name,
            "flag_emoji": lang.flag_emoji,
            "description": lang.description,
            "proficiency_system": lang.proficiency_system,
            "is_active": lang.is_active,
            "levels_count": level_counts.get(lang.code, 0),
            "curricula_count": curr_counts.get(lang.code, 0),
            "completed_lessons": completed_by_lang.get(lang.code, 0),
            "total_lessons": total_by_lang.get(lang.code, 0),
        }
        for lang in langs
    ]


@router.get("/languages/{code}/levels")
def list_language_levels(code: str, db: Session = Depends(get_db)):
    seed_if_empty(db)
    lang = db.get(Language, code)
    if not lang or not lang.is_active:
        raise HTTPException(404, "Không tìm thấy ngôn ngữ.")
    levels = db.scalars(
        select(ProficiencyLevel)
        .where(ProficiencyLevel.language_code == code, ProficiencyLevel.is_active.is_(True))
        .order_by(ProficiencyLevel.sort_order, ProficiencyLevel.id)
    ).all()
    curr_counts = dict(
        db.execute(
            select(Curriculum.level_id, func.count(Curriculum.id))
            .where(Curriculum.language_code == code, Curriculum.status == "published")
            .group_by(Curriculum.level_id)
        ).all()
    )
    return {
        "language": {
            "code": lang.code,
            "name": lang.name,
            "native_name": lang.native_name,
            "flag_emoji": lang.flag_emoji,
            "proficiency_system": lang.proficiency_system,
            "description": lang.description,
        },
        "levels": [
            {
                "id": lv.id,
                "code": lv.code,
                "name": lv.name,
                "framework": lv.framework,
                "certificate_note": lv.certificate_note,
                "description": lv.description,
                "learning_outcomes": lv.learning_outcomes,
                "required_knowledge": lv.required_knowledge,
                "completion_criteria": lv.completion_criteria,
                "sort_order": lv.sort_order,
                "curricula_count": curr_counts.get(lv.id, 0),
            }
            for lv in levels
        ],
    }


@router.get("/curricula")
def list_curricula(
    language: str | None = Query(default=None, max_length=8),
    level_id: int | None = Query(default=None),
    q: str = Query(default="", max_length=100),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=50),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    seed_if_empty(db)
    stmt = select(Curriculum).where(Curriculum.status == "published")
    if language:
        stmt = stmt.where(Curriculum.language_code == language)
    if level_id:
        stmt = stmt.where(Curriculum.level_id == level_id)
    if q.strip():
        like = f"%{q.strip()}%"
        stmt = stmt.where(Curriculum.title.ilike(like) | Curriculum.description.ilike(like))

    total = db.scalar(select(func.count()).select_from(stmt.subquery())) or 0
    items = db.scalars(
        stmt.order_by(Curriculum.language_code, Curriculum.sort_order, Curriculum.id)
        .offset((page - 1) * page_size)
        .limit(page_size)
    ).all()

    curr_ids = [c.id for c in items]
    levels_map = {lv.id: lv for lv in db.scalars(select(ProficiencyLevel)).all()}
    langs_map = {lg.code: lg for lg in db.scalars(select(Language)).all()}

    mod_counts = (
        dict(
            db.execute(
                select(CurriculumModule.curriculum_id, func.count(CurriculumModule.id))
                .where(CurriculumModule.curriculum_id.in_(curr_ids))
                .group_by(CurriculumModule.curriculum_id)
            ).all()
        )
        if curr_ids
        else {}
    )
    lesson_counts = (
        dict(
            db.execute(
                select(CurriculumModule.curriculum_id, func.count(CurriculumLesson.id))
                .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
                .join(CurriculumLesson, CurriculumLesson.unit_id == CurriculumUnit.id)
                .where(CurriculumModule.curriculum_id.in_(curr_ids), CurriculumLesson.status == "published")
                .group_by(CurriculumModule.curriculum_id)
            ).all()
        )
        if curr_ids
        else {}
    )
    done_counts = (
        dict(
            db.execute(
                select(CurriculumModule.curriculum_id, func.count(UserCurriculumLessonProgress.id))
                .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
                .join(CurriculumLesson, CurriculumLesson.unit_id == CurriculumUnit.id)
                .join(UserCurriculumLessonProgress, UserCurriculumLessonProgress.lesson_id == CurriculumLesson.id)
                .where(
                    CurriculumModule.curriculum_id.in_(curr_ids),
                    UserCurriculumLessonProgress.user_id == user.id,
                    UserCurriculumLessonProgress.status == "completed",
                )
                .group_by(CurriculumModule.curriculum_id)
            ).all()
        )
        if curr_ids
        else {}
    )
    enrolled_ids = (
        set(
            db.scalars(
                select(UserCurriculumEnrollment.curriculum_id).where(
                    UserCurriculumEnrollment.user_id == user.id,
                    UserCurriculumEnrollment.curriculum_id.in_(curr_ids),
                )
            ).all()
        )
        if curr_ids
        else set()
    )

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "items": [
            {
                "id": c.id,
                "slug": c.slug,
                "title": c.title,
                "description": c.description,
                "language_code": c.language_code,
                "language_name": langs_map[c.language_code].name if c.language_code in langs_map else c.language_code,
                "flag_emoji": langs_map[c.language_code].flag_emoji if c.language_code in langs_map else "",
                "level_id": c.level_id,
                "level_code": levels_map[c.level_id].code if c.level_id in levels_map else "",
                "level_name": levels_map[c.level_id].name if c.level_id in levels_map else "",
                "framework": levels_map[c.level_id].framework if c.level_id in levels_map else "",
                "estimated_hours": c.estimated_hours,
                "modules_count": mod_counts.get(c.id, 0),
                "lessons_count": lesson_counts.get(c.id, 0),
                "completed_lessons": done_counts.get(c.id, 0),
                "progress_percent": int(round((done_counts.get(c.id, 0) / lesson_counts.get(c.id, 1)) * 100))
                if lesson_counts.get(c.id, 0) > 0
                else 0,
                "enrolled": c.id in enrolled_ids,
            }
            for c in items
        ],
    }


@router.get("/curricula/{slug_or_id}")
def get_curriculum_detail(slug_or_id: str, user: User = Depends(current_user), db: Session = Depends(get_db)):
    seed_if_empty(db)
    curr = (
        db.get(Curriculum, int(slug_or_id))
        if slug_or_id.isdigit()
        else db.scalar(select(Curriculum).where(Curriculum.slug == slug_or_id))
    )
    if not curr or curr.status != "published":
        raise HTTPException(404, "Không tìm thấy giáo trình.")

    lang = db.get(Language, curr.language_code)
    level = db.get(ProficiencyLevel, curr.level_id)
    enrollment = db.scalar(
        select(UserCurriculumEnrollment).where(
            UserCurriculumEnrollment.user_id == user.id,
            UserCurriculumEnrollment.curriculum_id == curr.id,
        )
    )
    modules = db.scalars(
        select(CurriculumModule).where(CurriculumModule.curriculum_id == curr.id).order_by(CurriculumModule.sort_order, CurriculumModule.id)
    ).all()
    mod_ids = [m.id for m in modules]
    units = (
        db.scalars(select(CurriculumUnit).where(CurriculumUnit.module_id.in_(mod_ids)).order_by(CurriculumUnit.sort_order, CurriculumUnit.id)).all()
        if mod_ids
        else []
    )
    unit_ids = [u.id for u in units]
    lessons = (
        db.scalars(
            select(CurriculumLesson)
            .where(CurriculumLesson.unit_id.in_(unit_ids), CurriculumLesson.status == "published")
            .order_by(CurriculumLesson.sort_order, CurriculumLesson.id)
        ).all()
        if unit_ids
        else []
    )
    lesson_ids = [l.id for l in lessons]

    prog_map = (
        {
            p.lesson_id: p
            for p in db.scalars(
                select(UserCurriculumLessonProgress).where(
                    UserCurriculumLessonProgress.user_id == user.id,
                    UserCurriculumLessonProgress.lesson_id.in_(lesson_ids),
                )
            ).all()
        }
        if lesson_ids
        else {}
    )
    ex_counts = (
        dict(
            db.execute(
                select(CurriculumExercise.lesson_id, func.count(CurriculumExercise.id))
                .where(CurriculumExercise.lesson_id.in_(lesson_ids))
                .group_by(CurriculumExercise.lesson_id)
            ).all()
        )
        if lesson_ids
        else {}
    )
    mod_test_counts = (
        dict(
            db.execute(
                select(CurriculumExercise.module_id, func.count(CurriculumExercise.id))
                .where(CurriculumExercise.module_id.in_(mod_ids), CurriculumExercise.lesson_id.is_(None))
                .group_by(CurriculumExercise.module_id)
            ).all()
        )
        if mod_ids
        else {}
    )
    unit_test_counts = (
        dict(
            db.execute(
                select(CurriculumExercise.unit_id, func.count(CurriculumExercise.id))
                .where(CurriculumExercise.unit_id.in_(unit_ids), CurriculumExercise.assessment_scope == "unit")
                .group_by(CurriculumExercise.unit_id)
            ).all()
        )
        if unit_ids
        else {}
    )
    final_test_count = (
        db.scalar(
            select(func.count(CurriculumExercise.id)).where(
                CurriculumExercise.curriculum_id == curr.id,
                CurriculumExercise.assessment_scope == "final",
            )
        )
        or 0
    )

    units_by_mod: dict[int, list[CurriculumUnit]] = {}
    for u in units:
        units_by_mod.setdefault(u.module_id, []).append(u)
    lessons_by_unit: dict[int, list[CurriculumLesson]] = {}
    for l in lessons:
        lessons_by_unit.setdefault(l.unit_id, []).append(l)

    total_lessons = 0
    completed_lessons = 0
    next_lesson_id: int | None = None
    modules_out = []

    for m in modules:
        m_total = 0
        m_done = 0
        units_out = []
        for u in units_by_mod.get(m.id, []):
            lessons_out = []
            for l in lessons_by_unit.get(u.id, []):
                m_total += 1
                total_lessons += 1
                p = prog_map.get(l.id)
                is_done = bool(p and p.status == "completed")
                if is_done:
                    m_done += 1
                    completed_lessons += 1
                elif next_lesson_id is None:
                    next_lesson_id = l.id
                lessons_out.append({
                    "id": l.id,
                    "slug": l.slug,
                    "title": l.title,
                    "skill_focus": l.skill_focus,
                    "objective": l.objective,
                    "estimated_minutes": l.estimated_minutes,
                    "exercises_count": ex_counts.get(l.id, 0),
                    "status": "completed" if is_done else ("in_progress" if p else "not_started"),
                    "best_score": p.best_score if p else 0,
                    "attempts_count": p.attempts_count if p else 0,
                })
            units_out.append({
                "id": u.id,
                "title": u.title,
                "description": u.description,
                "unit_assessment_count": unit_test_counts.get(u.id, 0),
                "lessons": lessons_out,
            })
        modules_out.append({
            "id": m.id,
            "title": m.title,
            "description": m.description,
            "objectives": m.objectives,
            "sort_order": m.sort_order,
            "total_lessons": m_total,
            "completed_lessons": m_done,
            "progress_percent": int(round((m_done / m_total) * 100)) if m_total > 0 else 0,
            "assessment_questions_count": mod_test_counts.get(m.id, 0),
            "units": units_out,
        })

    return {
        "id": curr.id,
        "slug": curr.slug,
        "title": curr.title,
        "description": curr.description,
        "learning_goals": curr.learning_goals,
        "estimated_hours": curr.estimated_hours,
        "prerequisites": curr.prerequisites,
        "language": {
            "code": lang.code,
            "name": lang.name,
            "native_name": lang.native_name,
            "flag_emoji": lang.flag_emoji,
            "proficiency_system": lang.proficiency_system,
        }
        if lang
        else None,
        "level": {
            "id": level.id,
            "code": level.code,
            "name": level.name,
            "framework": level.framework,
            "certificate_note": level.certificate_note,
            "learning_outcomes": level.learning_outcomes,
            "completion_criteria": level.completion_criteria,
        }
        if level
        else None,
        "enrolled": enrollment is not None,
        "enrolled_at": enrollment.enrolled_at.isoformat() if enrollment else None,
        "completed_at": enrollment.completed_at.isoformat() if enrollment and enrollment.completed_at else None,
        "total_lessons": total_lessons,
        "completed_lessons": completed_lessons,
        "progress_percent": int(round((completed_lessons / total_lessons) * 100)) if total_lessons > 0 else 0,
        "next_lesson_id": next_lesson_id,
        "final_assessment_count": final_test_count,
        "quality_checked": curr.quality_checked,
        "modules": modules_out,
    }


@router.post("/curricula/{curriculum_id}/enroll", status_code=201)
def enroll_curriculum(curriculum_id: int, user: User = Depends(current_user), db: Session = Depends(get_db)):
    curr = db.get(Curriculum, curriculum_id)
    if not curr or curr.status != "published":
        raise HTTPException(404, "Không tìm thấy giáo trình.")
    ts = now()
    enr = db.scalar(
        select(UserCurriculumEnrollment).where(
            UserCurriculumEnrollment.user_id == user.id,
            UserCurriculumEnrollment.curriculum_id == curr.id,
        )
    )
    if enr is None:
        enr = UserCurriculumEnrollment(user_id=user.id, curriculum_id=curr.id, enrolled_at=ts, last_accessed_at=ts)
        db.add(enr)
    else:
        enr.last_accessed_at = ts
    db.commit()
    return {"message": "Đã đăng ký giáo trình thành công.", "curriculum_id": curr.id, "enrolled": True}


@router.get("/lessons/{lesson_id}")
def get_lesson_detail(lesson_id: int, user: User = Depends(current_user), db: Session = Depends(get_db)):
    lesson = db.get(CurriculumLesson, lesson_id)
    if not lesson or lesson.status != "published":
        raise HTTPException(404, "Không tìm thấy bài học.")
    unit = db.get(CurriculumUnit, lesson.unit_id)
    module = db.get(CurriculumModule, unit.module_id) if unit else None
    curr = db.get(Curriculum, module.curriculum_id) if module else None
    if not curr or curr.status != "published":
        raise HTTPException(404, "Giáo trình chưa được xuất bản.")

    exercises = db.scalars(
        select(CurriculumExercise)
        .where(CurriculumExercise.lesson_id == lesson.id)
        .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
    ).all()
    prog = db.scalar(
        select(UserCurriculumLessonProgress).where(
            UserCurriculumLessonProgress.user_id == user.id,
            UserCurriculumLessonProgress.lesson_id == lesson.id,
        )
    )
    history = db.scalars(
        select(UserExerciseSubmission)
        .where(UserExerciseSubmission.user_id == user.id, UserExerciseSubmission.lesson_id == lesson.id)
        .order_by(UserExerciseSubmission.submitted_at.desc())
        .limit(10)
    ).all()

    ordered_lessons = db.execute(
        select(CurriculumLesson.id, CurriculumLesson.slug, CurriculumLesson.title, CurriculumLesson.unit_id)
        .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
        .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
        .where(CurriculumModule.curriculum_id == curr.id, CurriculumLesson.status == "published")
        .order_by(
            CurriculumModule.sort_order,
            CurriculumModule.id,
            CurriculumUnit.sort_order,
            CurriculumUnit.id,
            CurriculumLesson.sort_order,
            CurriculumLesson.id,
        )
    ).all()

    cur_idx = next((i for i, row in enumerate(ordered_lessons) if row.id == lesson.id), 0)
    prev_row = ordered_lessons[cur_idx - 1] if cur_idx > 0 else None
    next_row = ordered_lessons[cur_idx + 1] if cur_idx + 1 < len(ordered_lessons) else None
    is_last_in_unit = (next_row is None) or (next_row.unit_id != lesson.unit_id)
    unit_assessment_count = (
        db.scalar(
            select(func.count(CurriculumExercise.id)).where(
                CurriculumExercise.unit_id == unit.id,
                CurriculumExercise.assessment_scope == "unit",
            )
        )
        or 0
        if unit
        else 0
    )

    level = db.get(ProficiencyLevel, curr.level_id) if curr else None
    attempt_seed = prog.attempts_count if prog else 0

    return {
        "id": lesson.id,
        "slug": lesson.slug,
        "title": lesson.title,
        "skill_focus": lesson.skill_focus,
        "objective": lesson.objective,
        "estimated_minutes": lesson.estimated_minutes,
        "content": lesson.content or {},
        "curriculum": {
            "id": curr.id,
            "slug": curr.slug,
            "title": curr.title,
            "language_code": curr.language_code,
            "level_code": level.code if level else "",
        },
        "module": {"id": module.id, "title": module.title} if module else None,
        "unit": {"id": unit.id, "title": unit.title} if unit else None,
        "navigation": {
            "prev_lesson": {"id": prev_row.id, "slug": prev_row.slug, "title": prev_row.title} if prev_row else None,
            "next_lesson": {"id": next_row.id, "slug": next_row.slug, "title": next_row.title} if next_row else None,
            "lesson_index": cur_idx + 1,
            "total_lessons_in_curriculum": len(ordered_lessons),
            "unit_id": unit.id if unit else None,
            "unit_assessment_count": unit_assessment_count,
            "is_last_in_unit": is_last_in_unit,
        },
        "progress": {
            "status": prog.status if prog else "not_started",
            "best_score": prog.best_score if prog else 0,
            "attempts_count": prog.attempts_count if prog else 0,
            "time_spent_seconds": prog.time_spent_seconds if prog else 0,
            "completed_at": prog.completed_at.isoformat() if prog and prog.completed_at else None,
        },
        "exercises": [serialize_exercise_for_learner(ex, user_id=user.id, attempt_seed=attempt_seed) for ex in exercises],
        "recent_submissions": [
            {
                "id": h.id,
                "score_percent": h.score_percent,
                "correct_count": h.correct_count,
                "total_questions": h.total_questions,
                "passed": h.passed,
                "submitted_at": h.submitted_at.isoformat(),
            }
            for h in history
        ],
    }


@router.post("/lessons/{lesson_id}/submit")
def submit_lesson(
    lesson_id: int,
    payload: ExerciseSubmitRequest,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    lesson = db.get(CurriculumLesson, lesson_id)
    if not lesson or lesson.status != "published":
        raise HTTPException(404, "Không tìm thấy bài học.")
    unit = db.get(CurriculumUnit, lesson.unit_id)
    module = db.get(CurriculumModule, unit.module_id) if unit else None
    curr = db.get(Curriculum, module.curriculum_id) if module else None
    if not curr or curr.status != "published":
        raise HTTPException(404, "Giáo trình chưa được xuất bản.")
    return submit_lesson_exercises(
        db,
        user_id=user.id,
        lesson=lesson,
        answers=payload.answers,
        time_spent_seconds=payload.time_spent_seconds,
        idempotency_key=payload.idempotency_key,
    )


@router.get("/modules/{module_id}/assessment")
def get_module_assessment(module_id: int, user: User = Depends(current_user), db: Session = Depends(get_db)):
    module = db.get(CurriculumModule, module_id)
    if not module:
        raise HTTPException(404, "Không tìm thấy chương.")
    curr = db.get(Curriculum, module.curriculum_id)
    if not curr or curr.status != "published":
        raise HTTPException(404, "Giáo trình chưa được xuất bản.")
    exercises = db.scalars(
        select(CurriculumExercise)
        .where(CurriculumExercise.module_id == module.id, CurriculumExercise.lesson_id.is_(None))
        .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
    ).all()
    history = db.scalars(
        select(UserExerciseSubmission)
        .where(UserExerciseSubmission.user_id == user.id, UserExerciseSubmission.module_id == module.id)
        .order_by(UserExerciseSubmission.submitted_at.desc())
        .limit(5)
    ).all()
    mod_attempts = (
        db.scalar(
            select(func.count(UserExerciseSubmission.id)).where(
                UserExerciseSubmission.user_id == user.id,
                UserExerciseSubmission.module_id == module.id,
            )
        )
        or 0
    )
    return {
        "module": {"id": module.id, "title": module.title, "curriculum_id": curr.id, "curriculum_slug": curr.slug},
        "exercises": [serialize_exercise_for_learner(ex, user_id=user.id, attempt_seed=mod_attempts) for ex in exercises],
        "recent_submissions": [
            {
                "id": h.id,
                "score_percent": h.score_percent,
                "correct_count": h.correct_count,
                "total_questions": h.total_questions,
                "passed": h.passed,
                "submitted_at": h.submitted_at.isoformat(),
            }
            for h in history
        ],
    }


@router.post("/modules/{module_id}/assessment/submit")
def submit_module_test(
    module_id: int,
    payload: ExerciseSubmitRequest,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    module = db.get(CurriculumModule, module_id)
    if not module:
        raise HTTPException(404, "Không tìm thấy chương.")
    curr = db.get(Curriculum, module.curriculum_id)
    if not curr or curr.status != "published":
        raise HTTPException(404, "Giáo trình chưa được xuất bản.")
    return submit_module_assessment(
        db,
        user_id=user.id,
        module=module,
        answers=payload.answers,
        idempotency_key=payload.idempotency_key,
    )


@router.get("/units/{unit_id}/assessment")
def get_unit_assessment(unit_id: int, user: User = Depends(current_user), db: Session = Depends(get_db)):
    unit = db.get(CurriculumUnit, unit_id)
    if not unit:
        raise HTTPException(404, "Không tìm thấy Unit.")
    mod = db.get(CurriculumModule, unit.module_id)
    curr = db.get(Curriculum, mod.curriculum_id) if mod else None
    if not curr or curr.status != "published":
        raise HTTPException(404, "Giáo trình chưa được xuất bản.")
    exercises = db.scalars(
        select(CurriculumExercise)
        .where(CurriculumExercise.unit_id == unit.id, CurriculumExercise.assessment_scope == "unit")
        .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
    ).all()
    unit_attempts = (
        db.scalar(
            select(func.count(UserExerciseSubmission.id)).where(
                UserExerciseSubmission.user_id == user.id,
                UserExerciseSubmission.unit_id == unit.id,
            )
        )
        or 0
    )
    return {
        "unit": {"id": unit.id, "title": unit.title, "curriculum_id": curr.id, "curriculum_slug": curr.slug},
        "exercises": [serialize_exercise_for_learner(ex, user_id=user.id, attempt_seed=unit_attempts) for ex in exercises],
    }


@router.post("/units/{unit_id}/assessment/submit")
def submit_unit_test(unit_id: int, payload: ExerciseSubmitRequest, user: User = Depends(current_user), db: Session = Depends(get_db)):
    unit = db.get(CurriculumUnit, unit_id)
    if not unit:
        raise HTTPException(404, "Không tìm thấy Unit.")
    mod = db.get(CurriculumModule, unit.module_id)
    curr = db.get(Curriculum, mod.curriculum_id) if mod else None
    if not curr or curr.status != "published":
        raise HTTPException(404, "Giáo trình chưa được xuất bản.")
    return submit_scoped_assessment(
        db,
        user_id=user.id,
        scope="unit",
        target_id=unit.id,
        target_title=unit.title,
        answers=payload.answers,
        idempotency_key=payload.idempotency_key,
    )


@router.get("/curricula/{curriculum_id}/final-assessment")
def get_final_assessment(curriculum_id: int, user: User = Depends(current_user), db: Session = Depends(get_db)):
    curr = db.get(Curriculum, curriculum_id)
    if not curr or curr.status != "published":
        raise HTTPException(404, "Không tìm thấy giáo trình.")
    exercises = db.scalars(
        select(CurriculumExercise)
        .where(CurriculumExercise.curriculum_id == curr.id, CurriculumExercise.assessment_scope == "final")
        .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
    ).all()
    final_attempts = (
        db.scalar(
            select(func.count(UserExerciseSubmission.id)).where(
                UserExerciseSubmission.user_id == user.id,
                UserExerciseSubmission.curriculum_id == curr.id,
                UserExerciseSubmission.lesson_id.is_(None),
                UserExerciseSubmission.unit_id.is_(None),
                UserExerciseSubmission.module_id.is_(None),
            )
        )
        or 0
    )
    return {
        "curriculum": {"id": curr.id, "slug": curr.slug, "title": curr.title},
        "exercises": [serialize_exercise_for_learner(ex, user_id=user.id, attempt_seed=final_attempts) for ex in exercises],
    }


@router.post("/curricula/{curriculum_id}/final-assessment/submit")
def submit_final_test(curriculum_id: int, payload: ExerciseSubmitRequest, user: User = Depends(current_user), db: Session = Depends(get_db)):
    curr = db.get(Curriculum, curriculum_id)
    if not curr or curr.status != "published":
        raise HTTPException(404, "Không tìm thấy giáo trình.")
    return submit_scoped_assessment(
        db,
        user_id=user.id,
        scope="final",
        target_id=curr.id,
        target_title=curr.title,
        answers=payload.answers,
        idempotency_key=payload.idempotency_key,
    )


@router.get("/coverage")
def get_curriculum_coverage(db: Session = Depends(get_db)):
    seed_if_empty(db)
    return build_coverage_and_quality_report(db)


@router.get("/progress")
def get_user_curriculum_progress(user: User = Depends(current_user), db: Session = Depends(get_db)):
    """User-isolated learning progress across all enrolled curricula, lessons, skills, and review queue."""
    seed_if_empty(db)
    enrollments = db.scalars(
        select(UserCurriculumEnrollment)
        .where(UserCurriculumEnrollment.user_id == user.id)
        .order_by(UserCurriculumEnrollment.last_accessed_at.desc())
    ).all()
    progress_rows = db.scalars(
        select(UserCurriculumLessonProgress).where(UserCurriculumLessonProgress.user_id == user.id)
    ).all()
    recent_subs = db.scalars(
        select(UserExerciseSubmission)
        .where(UserExerciseSubmission.user_id == user.id)
        .order_by(UserExerciseSubmission.submitted_at.desc())
        .limit(10)
    ).all()

    completed_count = sum(1 for p in progress_rows if p.status == "completed")
    total_time_seconds = sum(p.time_spent_seconds for p in progress_rows)
    avg_score = int(round(sum(p.best_score for p in progress_rows) / len(progress_rows))) if progress_rows else 0

    # Skill breakdown & review queue (lessons with best_score < 85)
    lesson_ids = [p.lesson_id for p in progress_rows]
    lessons_map = (
        {l.id: l for l in db.scalars(select(CurriculumLesson).where(CurriculumLesson.id.in_(lesson_ids))).all()}
        if lesson_ids
        else {}
    )
    skill_stats: dict[str, dict[str, int]] = {}
    review_queue = []
    for p in progress_rows:
        l = lessons_map.get(p.lesson_id)
        if not l:
            continue
        bucket = skill_stats.setdefault(l.skill_focus, {"completed": 0, "total_score": 0, "count": 0})
        bucket["count"] += 1
        bucket["total_score"] += p.best_score
        if p.status == "completed":
            bucket["completed"] += 1
        if p.best_score < 85:
            review_queue.append({
                "lesson_id": l.id,
                "title": l.title,
                "skill_focus": l.skill_focus,
                "best_score": p.best_score,
                "status": p.status,
            })

    return {
        "enrolled_curricula_count": len(enrollments),
        "completed_lessons_count": completed_count,
        "in_progress_lessons_count": len(progress_rows) - completed_count,
        "average_score_percent": avg_score,
        "total_time_minutes": total_time_seconds // 60,
        "skill_breakdown": [
            {
                "skill": sk,
                "completed": st["completed"],
                "average_score": int(round(st["total_score"] / st["count"])) if st["count"] else 0,
            }
            for sk, st in skill_stats.items()
        ],
        "review_queue": review_queue[:8],
        "recent_submissions": [
            {
                "id": s.id,
                "lesson_id": s.lesson_id,
                "module_id": s.module_id,
                "score_percent": s.score_percent,
                "correct_count": s.correct_count,
                "total_questions": s.total_questions,
                "passed": s.passed,
                "submitted_at": s.submitted_at.isoformat(),
            }
            for s in recent_subs
        ],
    }


@router.get("/listening")
def list_listening_lessons(
    language_code: str | None = Query(None, max_length=8),
    level_code: str | None = Query(None, max_length=24),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    """List published listening lessons across all 7 languages (never leaks correct_answer)."""
    seed_if_empty(db)
    stmt = (
        select(CurriculumLesson, Curriculum, ProficiencyLevel)
        .join(CurriculumUnit, CurriculumLesson.unit_id == CurriculumUnit.id)
        .join(CurriculumModule, CurriculumUnit.module_id == CurriculumModule.id)
        .join(Curriculum, CurriculumModule.curriculum_id == Curriculum.id)
        .join(ProficiencyLevel, Curriculum.level_id == ProficiencyLevel.id)
        .where(
            Curriculum.status == "published",
            CurriculumLesson.status == "published",
            CurriculumLesson.skill_focus == "listening",
        )
        .order_by(Curriculum.language_code, ProficiencyLevel.sort_order, CurriculumLesson.id)
    )
    if language_code:
        stmt = stmt.where(Curriculum.language_code == language_code.strip().lower())
    if level_code:
        stmt = stmt.where(ProficiencyLevel.code == level_code.strip().upper())

    rows = db.execute(stmt).all()
    lesson_ids = [r[0].id for r in rows]
    prog_map = (
        {
            p.lesson_id: p
            for p in db.scalars(
                select(UserCurriculumLessonProgress).where(
                    UserCurriculumLessonProgress.user_id == user.id,
                    UserCurriculumLessonProgress.lesson_id.in_(lesson_ids),
                )
            ).all()
        }
        if lesson_ids
        else {}
    )
    ex_counts = (
        dict(
            db.execute(
                select(CurriculumExercise.lesson_id, func.count(CurriculumExercise.id))
                .where(CurriculumExercise.lesson_id.in_(lesson_ids))
                .group_by(CurriculumExercise.lesson_id)
            ).all()
        )
        if lesson_ids
        else {}
    )

    items = []
    for l_row, c_row, lv_row in rows:
        listening_meta = (l_row.content or {}).get("listening") or {}
        p = prog_map.get(l_row.id)
        items.append({
            "lesson_id": l_row.id,
            "slug": l_row.slug,
            "title": l_row.title,
            "objective": l_row.objective,
            "language_code": c_row.language_code,
            "level_code": lv_row.code,
            "framework": lv_row.framework,
            "curriculum_slug": c_row.slug,
            "audio_source": listening_meta.get("audio_source", "web_speech_tts"),
            "lang_bcp47": listening_meta.get("lang_bcp47", ""),
            "exercises_count": ex_counts.get(l_row.id, 0),
            "status": p.status if p else "not_started",
            "best_score": p.best_score if p else 0,
        })
    return {"total": len(items), "audio_pipeline": "web_speech_tts", "items": items}
