"""Automated Content Quality Governance Validator for BEARLINGO Part 16."""

from __future__ import annotations

import re

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.curriculum import (
    Curriculum,
    CurriculumExercise,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
    Language,
    ProficiencyLevel,
)

PLACEHOLDER_PATTERNS = (
    re.compile(r"\blorem ipsum\b", re.IGNORECASE),
    re.compile(r"\bTODO\b"),
    re.compile(r"\bTBD\b", re.IGNORECASE),
    re.compile(r"\bplaceholder\b", re.IGNORECASE),
    re.compile(r"\bsample text here\b", re.IGNORECASE),
)


def _has_placeholder(text: str) -> bool:
    val = text or ""
    return any(p.search(val) for p in PLACEHOLDER_PATTERNS)


def validate_exercise(ex: CurriculumExercise) -> list[str]:
    issues: list[str] = []
    if not ex.prompt or len(ex.prompt.strip()) < 5:
        issues.append(f"Exercise #{ex.id}: prompt quá ngắn (< 5 ký tự).")
    if _has_placeholder(ex.prompt):
        issues.append(f"Exercise #{ex.id}: phát hiện nội dung placeholder trong prompt.")
    if not ex.explanation or len(ex.explanation.strip()) < 5:
        issues.append(f"Exercise #{ex.id}: thiếu giải thích đáp án.")
    ca = ex.correct_answer or {}
    payload = ex.payload or {}
    if ex.exercise_type in ("multiple_choice", "reading_comprehension", "listening_comprehension", "vocabulary_practice", "grammar_practice"):
        opts = payload.get("options") or []
        val = ca.get("value")
        if len(opts) < 2:
            issues.append(f"Exercise #{ex.id}: trắc nghiệm cần ít nhất 2 lựa chọn.")
        elif val not in opts:
            issues.append(f"Exercise #{ex.id}: đáp án đúng '{val}' không nằm trong danh sách options.")
    elif ex.exercise_type == "true_false":
        if str(ca.get("value", "")).lower() not in ("true", "false"):
            issues.append(f"Exercise #{ex.id}: true_false phải có correct_answer.value là 'true' hoặc 'false'.")
    elif ex.exercise_type == "sentence_ordering":
        if not isinstance(ca.get("order"), list) or len(ca["order"]) < 2:
            issues.append(f"Exercise #{ex.id}: sentence_ordering cần danh sách order >= 2 từ.")
    elif ex.exercise_type == "matching":
        if not isinstance(ca.get("pairs"), dict) or len(ca["pairs"]) < 2:
            issues.append(f"Exercise #{ex.id}: matching cần ít nhất 2 cặp nối.")
    return issues


def validate_lesson(db: Session, lesson: CurriculumLesson) -> list[str]:
    issues: list[str] = []
    if not lesson.objective or len(lesson.objective.strip()) < 10:
        issues.append(f"Lesson '{lesson.slug}': thiếu mục tiêu học tập rõ ràng.")
    if _has_placeholder(lesson.title) or _has_placeholder(lesson.objective):
        issues.append(f"Lesson '{lesson.slug}': phát hiện nội dung placeholder.")
    content = lesson.content or {}
    has_any_section = any(
        bool(content.get(k)) for k in ("vocabulary", "grammar", "reading", "listening", "speaking", "writing")
    )
    if not has_any_section:
        issues.append(f"Lesson '{lesson.slug}': chưa có nội dung giảng dạy thực tế.")
    exercises = db.scalars(select(CurriculumExercise).where(CurriculumExercise.lesson_id == lesson.id)).all()
    if len(exercises) < 2:
        issues.append(f"Lesson '{lesson.slug}': cần ít nhất 2 bài tập thực hành (hiện có {len(exercises)}).")
    for ex in exercises:
        issues.extend(validate_exercise(ex))
    return issues


def validate_curriculum(db: Session, curr: Curriculum) -> dict:
    """Validate a single curriculum end-to-end before publishing."""
    issues: list[str] = []
    if not curr.description or len(curr.description.strip()) < 10:
        issues.append("Giáo trình thiếu mô tả chi tiết.")
    if _has_placeholder(curr.title) or _has_placeholder(curr.description):
        issues.append("Giáo trình chứa từ khóa placeholder.")

    modules = db.scalars(select(CurriculumModule).where(CurriculumModule.curriculum_id == curr.id)).all()
    if not modules:
        issues.append("Giáo trình chưa có chương (Module).")
    mod_ids = [m.id for m in modules]
    units = db.scalars(select(CurriculumUnit).where(CurriculumUnit.module_id.in_(mod_ids))).all() if mod_ids else []
    unit_ids = [u.id for u in units]
    lessons = db.scalars(select(CurriculumLesson).where(CurriculumLesson.unit_id.in_(unit_ids))).all() if unit_ids else []
    if not lessons:
        issues.append("Giáo trình chưa có bài học (Lesson).")

    for lesson in lessons:
        issues.extend(validate_lesson(db, lesson))

    unit_assessments = (
        db.scalars(
            select(CurriculumExercise).where(
                CurriculumExercise.unit_id.in_(unit_ids), CurriculumExercise.assessment_scope == "unit"
            )
        ).all()
        if unit_ids
        else []
    )
    for ex in unit_assessments:
        issues.extend(validate_exercise(ex))

    final_assessments = db.scalars(
        select(CurriculumExercise).where(
            CurriculumExercise.curriculum_id == curr.id, CurriculumExercise.assessment_scope == "final"
        )
    ).all()
    if not final_assessments:
        issues.append("Giáo trình chưa có bài kiểm tra cuối khóa (Final Assessment).")
    for ex in final_assessments:
        issues.extend(validate_exercise(ex))

    return {
        "curriculum_id": curr.id,
        "slug": curr.slug,
        "passed": len(issues) == 0,
        "issue_count": len(issues),
        "issues": issues,
    }


def build_coverage_and_quality_report(db: Session) -> dict:
    """Real database-backed progress & quality report across all 7 languages and all 41 levels."""
    langs = db.scalars(select(Language).order_by(Language.sort_order, Language.code)).all()
    levels = db.scalars(select(ProficiencyLevel).order_by(ProficiencyLevel.language_code, ProficiencyLevel.sort_order)).all()
    curricula = db.scalars(select(Curriculum)).all()

    curr_by_level: dict[int, list[Curriculum]] = {}
    for c in curricula:
        curr_by_level.setdefault(c.level_id, []).append(c)

    # Pre-aggregate counts per curriculum
    mod_counts = dict(
        db.execute(select(CurriculumModule.curriculum_id, func.count(CurriculumModule.id)).group_by(CurriculumModule.curriculum_id)).all()
    )
    unit_counts = dict(
        db.execute(
            select(CurriculumModule.curriculum_id, func.count(CurriculumUnit.id))
            .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
            .group_by(CurriculumModule.curriculum_id)
        ).all()
    )
    lesson_counts = dict(
        db.execute(
            select(CurriculumModule.curriculum_id, func.count(CurriculumLesson.id))
            .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
            .join(CurriculumLesson, CurriculumLesson.unit_id == CurriculumUnit.id)
            .group_by(CurriculumModule.curriculum_id)
        ).all()
    )
    lesson_ex_counts = dict(
        db.execute(
            select(CurriculumModule.curriculum_id, func.count(CurriculumExercise.id))
            .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
            .join(CurriculumLesson, CurriculumLesson.unit_id == CurriculumUnit.id)
            .join(CurriculumExercise, CurriculumExercise.lesson_id == CurriculumLesson.id)
            .group_by(CurriculumModule.curriculum_id)
        ).all()
    )
    unit_ex_counts = dict(
        db.execute(
            select(CurriculumModule.curriculum_id, func.count(CurriculumExercise.id))
            .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
            .join(CurriculumExercise, CurriculumExercise.unit_id == CurriculumUnit.id)
            .group_by(CurriculumModule.curriculum_id)
        ).all()
    )
    mod_ex_counts = dict(
        db.execute(
            select(CurriculumModule.curriculum_id, func.count(CurriculumExercise.id))
            .join(CurriculumExercise, CurriculumExercise.module_id == CurriculumModule.id)
            .where(CurriculumExercise.lesson_id.is_(None))
            .group_by(CurriculumModule.curriculum_id)
        ).all()
    )
    final_ex_counts = dict(
        db.execute(
            select(CurriculumExercise.curriculum_id, func.count(CurriculumExercise.id))
            .where(CurriculumExercise.curriculum_id.is_not(None))
            .group_by(CurriculumExercise.curriculum_id)
        ).all()
    )

    by_language = []
    totals = {
        "languages": len(langs),
        "levels": len(levels),
        "levels_with_published_curriculum": 0,
        "curricula": 0,
        "quality_checked_curricula": 0,
        "modules": 0,
        "units": 0,
        "lessons": 0,
        "exercises": 0,
    }

    for lang in langs:
        lang_levels = [lv for lv in levels if lv.language_code == lang.code]
        level_rows = []
        lang_covered = 0
        for lv in lang_levels:
            cs = curr_by_level.get(lv.id, [])
            pub = [c for c in cs if c.status == "published"]
            qc = [c for c in cs if c.quality_checked]
            m_cnt = sum(mod_counts.get(c.id, 0) for c in cs)
            u_cnt = sum(unit_counts.get(c.id, 0) for c in cs)
            l_cnt = sum(lesson_counts.get(c.id, 0) for c in cs)
            e_cnt = sum(
                lesson_ex_counts.get(c.id, 0)
                + unit_ex_counts.get(c.id, 0)
                + mod_ex_counts.get(c.id, 0)
                + final_ex_counts.get(c.id, 0)
                for c in cs
            )
            if pub:
                lang_covered += 1
                totals["levels_with_published_curriculum"] += 1
            totals["curricula"] += len(cs)
            totals["quality_checked_curricula"] += len(qc)
            totals["modules"] += m_cnt
            totals["units"] += u_cnt
            totals["lessons"] += l_cnt
            totals["exercises"] += e_cnt

            level_rows.append({
                "level_id": lv.id,
                "level_code": lv.code,
                "level_name": lv.name,
                "framework": lv.framework,
                "curricula_count": len(cs),
                "published_count": len(pub),
                "quality_checked_count": len(qc),
                "modules_count": m_cnt,
                "units_count": u_cnt,
                "lessons_count": l_cnt,
                "exercises_count": e_cnt,
            })

        by_language.append({
            "language_code": lang.code,
            "language_name": lang.name,
            "proficiency_system": lang.proficiency_system,
            "total_levels": len(lang_levels),
            "covered_levels": lang_covered,
            "coverage_percent": int(round((lang_covered / len(lang_levels)) * 100)) if lang_levels else 0,
            "levels": level_rows,
        })

    totals["coverage_percent"] = (
        int(round((totals["levels_with_published_curriculum"] / totals["levels"]) * 100)) if totals["levels"] else 0
    )
    totals["quality_checked_percent"] = (
        int(round((totals["quality_checked_curricula"] / totals["curricula"]) * 100)) if totals["curricula"] else 0
    )
    return {"totals": totals, "languages": by_language}
