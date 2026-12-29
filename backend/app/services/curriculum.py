"""Business logic for BEARLINGO Part 15 – Curriculum grading, progress sync, and queries."""

from __future__ import annotations

import logging
import re
from typing import Any

from fastapi import HTTPException
from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.curriculum import (
    Curriculum,
    CurriculumExercise,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
    ProficiencyLevel,
    UserCurriculumEnrollment,
    UserCurriculumLessonProgress,
    UserExerciseSubmission,
)
from app.models.user import now
from app.services.ai_tutor import record_exercise_mistakes
from app.services.gamification import record_learning_event
from app.services.notifications import notify_lesson_completed

logger = logging.getLogger("bearlingo.curriculum")

PASSING_SCORE_PERCENT = 70


def _norm_text(value: Any) -> str:
    text = str(value or "").strip().lower()
    return re.sub(r"\s+", " ", text)


def grade_exercise(ex: CurriculumExercise, submitted: Any) -> tuple[bool, Any]:
    """Server-side grading for all 9 supported exercise types. Returns (is_correct, expected_display)."""
    expected = ex.correct_answer or {}
    ex_type = ex.exercise_type

    if ex_type == "sentence_ordering":
        target_order = [str(w).strip() for w in expected.get("order", [])]
        if isinstance(submitted, list):
            got = [str(w).strip() for w in submitted]
            return got == target_order, " ".join(target_order)
        if isinstance(submitted, str):
            return _norm_text(submitted) == _norm_text(" ".join(target_order)), " ".join(target_order)
        return False, " ".join(target_order)

    if ex_type == "matching":
        target_pairs: dict[str, str] = {str(k).strip(): str(v).strip() for k, v in (expected.get("pairs") or {}).items()}
        if not isinstance(submitted, dict) or not target_pairs:
            return False, target_pairs
        got_pairs = {str(k).strip(): str(v).strip() for k, v in submitted.items()}
        is_ok = len(got_pairs) == len(target_pairs) and all(
            _norm_text(got_pairs.get(k)) == _norm_text(v) for k, v in target_pairs.items()
        )
        return is_ok, target_pairs

    if ex_type == "true_false":
        target_bool = _norm_text(expected.get("value"))
        got_bool = _norm_text("true" if submitted is True else "false" if submitted is False else submitted)
        return got_bool == target_bool, target_bool

    # multiple_choice, fill_blank, reading_comprehension, listening_comprehension, vocabulary_practice, grammar_practice
    accepted = expected.get("accepted")
    if isinstance(accepted, list) and accepted:
        is_ok = any(_norm_text(submitted) == _norm_text(a) for a in accepted)
        return is_ok, accepted[0]
    target_val = expected.get("value", "")
    return _norm_text(submitted) == _norm_text(target_val), target_val


def serialize_exercise_for_learner(ex: CurriculumExercise) -> dict:
    """Return exercise prompt & payload without leaking correct_answer."""
    return {
        "id": ex.id,
        "exercise_type": ex.exercise_type,
        "prompt": ex.prompt,
        "payload": ex.payload or {},
        "points": ex.points,
        "sort_order": ex.sort_order,
    }


def submit_lesson_exercises(
    db: Session,
    *,
    user_id: int,
    lesson: CurriculumLesson,
    answers: dict[str, Any],
    time_spent_seconds: int = 0,
    idempotency_key: str | None = None,
) -> dict:
    """Grade all exercises for a lesson, persist idempotently, and sync progress/XP/notifications."""
    clean_key = (idempotency_key or "").strip()[:120] or None
    if clean_key:
        existing = db.scalar(
            select(UserExerciseSubmission).where(
                UserExerciseSubmission.user_id == user_id,
                UserExerciseSubmission.idempotency_key == clean_key,
            )
        )
        if existing is not None:
            if existing.lesson_id != lesson.id:
                raise HTTPException(409, "Mã idempotency_key đã được dùng cho một bài khác.")
            return {
                "submission_id": existing.id,
                "idempotent_replay": True,
                "total_questions": existing.total_questions,
                "correct_count": existing.correct_count,
                "score_percent": existing.score_percent,
                "passed": existing.passed,
                "lesson_completed": existing.passed,
                "answers_detail": existing.answers_detail,
                "submitted_at": existing.submitted_at.isoformat(),
            }

    exercises = db.scalars(
        select(CurriculumExercise)
        .where(CurriculumExercise.lesson_id == lesson.id)
        .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
    ).all()

    details: list[dict] = []
    correct_count = 0
    for ex in exercises:
        submitted_val = answers.get(str(ex.id), answers.get(ex.id))
        is_correct, expected_display = grade_exercise(ex, submitted_val)
        if is_correct:
            correct_count += 1
        details.append({
            "exercise_id": ex.id,
            "exercise_type": ex.exercise_type,
            "prompt": ex.prompt,
            "submitted": submitted_val,
            "correct": is_correct,
            "expected": expected_display,
            "explanation": ex.explanation,
        })

    total = len(exercises)
    score_percent = int(round((correct_count / total) * 100)) if total > 0 else 100
    passed = score_percent >= PASSING_SCORE_PERCENT
    ts = now()

    sub = UserExerciseSubmission(
        user_id=user_id,
        lesson_id=lesson.id,
        idempotency_key=clean_key,
        total_questions=total,
        correct_count=correct_count,
        score_percent=score_percent,
        passed=passed,
        answers_detail=details,
        submitted_at=ts,
    )
    db.add(sub)
    try:
        db.flush()
    except IntegrityError:
        db.rollback()
        if clean_key:
            existing = db.scalar(
                select(UserExerciseSubmission).where(
                    UserExerciseSubmission.user_id == user_id,
                    UserExerciseSubmission.idempotency_key == clean_key,
                    UserExerciseSubmission.lesson_id == lesson.id,
                )
            )
            if existing is not None:
                return {
                    "submission_id": existing.id,
                    "idempotent_replay": True,
                    "total_questions": existing.total_questions,
                    "correct_count": existing.correct_count,
                    "score_percent": existing.score_percent,
                    "passed": existing.passed,
                    "lesson_completed": existing.passed,
                    "answers_detail": existing.answers_detail,
                    "submitted_at": existing.submitted_at.isoformat(),
                }
        raise HTTPException(409, "Yêu cầu nộp bài bị trùng lặp.")

    # Upsert lesson progress
    prog = db.scalar(
        select(UserCurriculumLessonProgress).where(
            UserCurriculumLessonProgress.user_id == user_id,
            UserCurriculumLessonProgress.lesson_id == lesson.id,
        )
    )
    newly_completed = False
    if prog is None:
        prog = UserCurriculumLessonProgress(
            user_id=user_id,
            lesson_id=lesson.id,
            status="completed" if passed else "in_progress",
            best_score=score_percent,
            attempts_count=1,
            time_spent_seconds=max(0, min(time_spent_seconds, 7200)),
            completed_at=ts if passed else None,
            updated_at=ts,
        )
        db.add(prog)
        newly_completed = passed
    else:
        prog.attempts_count += 1
        prog.best_score = max(prog.best_score, score_percent)
        prog.time_spent_seconds += max(0, min(time_spent_seconds, 7200))
        prog.updated_at = ts
        if passed and prog.status != "completed":
            prog.status = "completed"
            prog.completed_at = ts
            newly_completed = True
    db.flush()

    # Resolve curriculum & update enrollment last_accessed_at / completed_at
    unit = db.get(CurriculumUnit, lesson.unit_id)
    module = db.get(CurriculumModule, unit.module_id) if unit else None
    curriculum = db.get(Curriculum, module.curriculum_id) if module else None
    if curriculum is not None:
        enr = db.scalar(
            select(UserCurriculumEnrollment).where(
                UserCurriculumEnrollment.user_id == user_id,
                UserCurriculumEnrollment.curriculum_id == curriculum.id,
            )
        )
        if enr is None:
            enr = UserCurriculumEnrollment(user_id=user_id, curriculum_id=curriculum.id, enrolled_at=ts, last_accessed_at=ts)
            db.add(enr)
        else:
            enr.last_accessed_at = ts

        # Check if all published lessons in curriculum are now completed
        all_lesson_ids = list(
            db.scalars(
                select(CurriculumLesson.id)
                .join(CurriculumUnit, CurriculumLesson.unit_id == CurriculumUnit.id)
                .join(CurriculumModule, CurriculumUnit.module_id == CurriculumModule.id)
                .where(CurriculumModule.curriculum_id == curriculum.id, CurriculumLesson.status == "published")
            ).all()
        )
        done_count = (
            db.scalar(
                select(func.count(UserCurriculumLessonProgress.id)).where(
                    UserCurriculumLessonProgress.user_id == user_id,
                    UserCurriculumLessonProgress.lesson_id.in_(all_lesson_ids) if all_lesson_ids else False,
                    UserCurriculumLessonProgress.status == "completed",
                )
            )
            or 0
        )
        if all_lesson_ids and done_count >= len(all_lesson_ids) and enr.completed_at is None:
            enr.completed_at = ts

        # Record any wrong answers into user_learning_mistakes inside a safe savepoint (Part 18 Error Tracking)
        if correct_count < total:
            try:
                lv = db.get(ProficiencyLevel, curriculum.level_id)
                with db.begin_nested():
                    record_exercise_mistakes(
                        db,
                        user_id=user_id,
                        language_code=curriculum.language_code,
                        level_code=lv.code if lv else "A1",
                        lesson_id=lesson.id,
                        details=details,
                    )
            except Exception:
                logger.exception("Mistake tracking failed for lesson_id=%s user_id=%s", lesson.id, user_id)

        # Safe savepoint integration with Gamification (Part 12) and Notifications (Part 11)
        if newly_completed:
            try:
                with db.begin_nested():
                    record_learning_event(
                        db,
                        user_id=user_id,
                        source="lesson",
                        event_ref=f"curriculum_lesson:{lesson.id}",
                        description=f"Hoàn thành bài học giáo trình: {lesson.title}",
                        score=correct_count,
                        total=total,
                    )
                    notify_lesson_completed(
                        db,
                        user_id=user_id,
                        language=curriculum.language_code,
                        level=curriculum.slug,
                        lesson_key=f"curr:{lesson.slug}",
                        lesson_title=lesson.title,
                        completed_count=done_count,
                        total_count=max(len(all_lesson_ids), 1),
                    )
            except Exception:
                logger.exception("Side-effect sync failed for lesson_id=%s user_id=%s", lesson.id, user_id)

    db.commit()
    return {
        "submission_id": sub.id,
        "idempotent_replay": False,
        "total_questions": total,
        "correct_count": correct_count,
        "score_percent": score_percent,
        "passed": passed,
        "lesson_completed": prog.status == "completed",
        "newly_completed": newly_completed,
        "answers_detail": details,
        "submitted_at": ts.isoformat(),
    }


def submit_module_assessment(
    db: Session,
    *,
    user_id: int,
    module: CurriculumModule,
    answers: dict[str, Any],
    idempotency_key: str | None = None,
) -> dict:
    """Grade chapter/module-level assessment exercises idempotently."""
    clean_key = (idempotency_key or "").strip()[:120] or None
    if clean_key:
        existing = db.scalar(
            select(UserExerciseSubmission).where(
                UserExerciseSubmission.user_id == user_id,
                UserExerciseSubmission.idempotency_key == clean_key,
            )
        )
        if existing is not None:
            if existing.module_id != module.id:
                raise HTTPException(409, "Mã idempotency_key đã được dùng cho một bài khác.")
            return {
                "submission_id": existing.id,
                "idempotent_replay": True,
                "total_questions": existing.total_questions,
                "correct_count": existing.correct_count,
                "score_percent": existing.score_percent,
                "passed": existing.passed,
                "answers_detail": existing.answers_detail,
                "submitted_at": existing.submitted_at.isoformat(),
            }

    exercises = db.scalars(
        select(CurriculumExercise)
        .where(CurriculumExercise.module_id == module.id, CurriculumExercise.lesson_id.is_(None))
        .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
    ).all()

    details: list[dict] = []
    correct_count = 0
    for ex in exercises:
        submitted_val = answers.get(str(ex.id), answers.get(ex.id))
        is_correct, expected_display = grade_exercise(ex, submitted_val)
        if is_correct:
            correct_count += 1
        details.append({
            "exercise_id": ex.id,
            "exercise_type": ex.exercise_type,
            "prompt": ex.prompt,
            "submitted": submitted_val,
            "correct": is_correct,
            "expected": expected_display,
            "explanation": ex.explanation,
        })

    total = len(exercises)
    score_percent = int(round((correct_count / total) * 100)) if total > 0 else 100
    passed = score_percent >= PASSING_SCORE_PERCENT
    ts = now()

    sub = UserExerciseSubmission(
        user_id=user_id,
        module_id=module.id,
        idempotency_key=clean_key,
        total_questions=total,
        correct_count=correct_count,
        score_percent=score_percent,
        passed=passed,
        answers_detail=details,
        submitted_at=ts,
    )
    db.add(sub)
    db.flush()

    if passed:
        try:
            with db.begin_nested():
                record_learning_event(
                    db,
                    user_id=user_id,
                    source="quiz",
                    event_ref=f"curriculum_module_test:{module.id}",
                    description=f"Hoàn thành kiểm tra chương: {module.title}",
                    score=correct_count,
                    total=total,
                )
        except Exception:
            logger.exception("Gamification sync failed for module assessment module_id=%s", module.id)

    db.commit()
    return {
        "submission_id": sub.id,
        "idempotent_replay": False,
        "total_questions": total,
        "correct_count": correct_count,
        "score_percent": score_percent,
        "passed": passed,
        "answers_detail": details,
        "submitted_at": ts.isoformat(),
    }


def submit_scoped_assessment(
    db: Session,
    *,
    user_id: int,
    scope: str,
    target_id: int,
    target_title: str,
    answers: dict[str, Any],
    idempotency_key: str | None = None,
) -> dict:
    """Grade Unit Assessment (scope='unit') or Final Assessment (scope='final') idempotently."""
    clean_key = (idempotency_key or "").strip()[:120] or None
    if clean_key:
        existing = db.scalar(
            select(UserExerciseSubmission).where(
                UserExerciseSubmission.user_id == user_id,
                UserExerciseSubmission.idempotency_key == clean_key,
            )
        )
        if existing is not None:
            owner_match = (existing.unit_id == target_id) if scope == "unit" else (existing.curriculum_id == target_id)
            if not owner_match:
                raise HTTPException(409, "Mã idempotency_key đã được dùng cho một bài khác.")
            return {
                "submission_id": existing.id,
                "idempotent_replay": True,
                "total_questions": existing.total_questions,
                "correct_count": existing.correct_count,
                "score_percent": existing.score_percent,
                "passed": existing.passed,
                "answers_detail": existing.answers_detail,
                "submitted_at": existing.submitted_at.isoformat(),
            }

    if scope == "unit":
        exercises = db.scalars(
            select(CurriculumExercise)
            .where(CurriculumExercise.unit_id == target_id, CurriculumExercise.assessment_scope == "unit")
            .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
        ).all()
    else:
        exercises = db.scalars(
            select(CurriculumExercise)
            .where(CurriculumExercise.curriculum_id == target_id, CurriculumExercise.assessment_scope == "final")
            .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
        ).all()

    details: list[dict] = []
    correct_count = 0
    for ex in exercises:
        submitted_val = answers.get(str(ex.id), answers.get(ex.id))
        is_correct, expected_display = grade_exercise(ex, submitted_val)
        if is_correct:
            correct_count += 1
        details.append({
            "exercise_id": ex.id,
            "exercise_type": ex.exercise_type,
            "prompt": ex.prompt,
            "submitted": submitted_val,
            "correct": is_correct,
            "expected": expected_display,
            "explanation": ex.explanation,
        })

    total = len(exercises)
    score_percent = int(round((correct_count / total) * 100)) if total > 0 else 100
    passed = score_percent >= PASSING_SCORE_PERCENT
    ts = now()

    sub = UserExerciseSubmission(
        user_id=user_id,
        unit_id=target_id if scope == "unit" else None,
        curriculum_id=target_id if scope == "final" else None,
        idempotency_key=clean_key,
        total_questions=total,
        correct_count=correct_count,
        score_percent=score_percent,
        passed=passed,
        answers_detail=details,
        submitted_at=ts,
    )
    db.add(sub)
    db.flush()

    if passed:
        try:
            with db.begin_nested():
                record_learning_event(
                    db,
                    user_id=user_id,
                    source="quiz",
                    event_ref=f"curriculum_{scope}_assessment:{target_id}",
                    description=f"Đạt bài đánh giá ({scope}): {target_title}",
                    score=correct_count,
                    total=total,
                )
        except Exception:
            logger.exception("Gamification sync failed for %s assessment id=%s", scope, target_id)

    db.commit()
    return {
        "submission_id": sub.id,
        "idempotent_replay": False,
        "total_questions": total,
        "correct_count": correct_count,
        "score_percent": score_percent,
        "passed": passed,
        "answers_detail": details,
        "submitted_at": ts.isoformat(),
    }
