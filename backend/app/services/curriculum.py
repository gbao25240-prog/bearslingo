"""Business logic for BEARLINGO Part 15 – Curriculum grading, progress sync, and queries."""

from __future__ import annotations

import hashlib
import logging
import random
import re
import unicodedata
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


MCQ_EXERCISE_TYPES = frozenset({
    "multiple_choice",
    "reading_comprehension",
    "listening_comprehension",
    "vocabulary_practice",
    "grammar_practice",
})

_APOSTROPHE_TRANS = str.maketrans({
    "\u2018": "'",
    "\u2019": "'",
    "\u201b": "'",
    "\u02bc": "'",
    "\u201c": '"',
    "\u201d": '"',
})


def _norm_text(value: Any) -> str:
    """Unicode-safe text normalization: NFKC, typographic apostrophes/quotes, lowercase & whitespace collapse."""
    raw = unicodedata.normalize("NFKC", str(value or "")).translate(_APOSTROPHE_TRANS)
    return re.sub(r"\s+", " ", raw.strip().lower())


def _strip_outer_sentence_punct(text: str) -> str:
    """Strip harmless trailing sentence punctuation without mangling internal apostrophes/hyphens."""
    return re.sub(r"[.!?。？！]+$", "", text).strip()


def _norm_multi_blank(text: str) -> str:
    """Normalize common multi-blank delimiters (comma, slash, semicolon) to a single space."""
    cleaned = _strip_outer_sentence_punct(_norm_text(text))
    cleaned = re.sub(r"\s*[,;/]\s*", " ", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def _is_predictable_order(candidate: list[str], target: list[str]) -> bool:
    """Return True if candidate is identical to target, reversed, or any cyclic shift (for len >= 3)."""
    n = len(target)
    if n <= 1:
        return False
    if candidate == target:
        return True
    if n >= 3:
        if candidate == list(reversed(target)):
            return True
        for k in range(1, n):
            if candidate == target[k:] + target[:k]:
                return True
    return False


def _deterministic_rng(namespace: str, exercise_id: int, user_id: int | None, attempt_seed: int) -> random.Random:
    digest = hashlib.sha256(f"bearlingo:{namespace}:v1:{exercise_id}:{user_id or 0}:{attempt_seed}".encode("utf-8")).digest()
    return random.Random(int.from_bytes(digest[:16], "big"))


def permute_mcq_options(
    options: list[str],
    *,
    exercise_id: int,
    user_id: int | None = None,
    attempt_seed: int = 0,
) -> list[str]:
    """Return a safely shuffled copy of MCQ options without mutating canonical data."""
    if len(options) <= 1:
        return list(options)
    shuffled = list(options)
    rng = _deterministic_rng("mcq", exercise_id, user_id, attempt_seed)
    rng.shuffle(shuffled)
    return shuffled


def permute_sentence_tokens(
    words: list[str],
    canonical_order: list[str] | None = None,
    *,
    exercise_id: int,
    user_id: int | None = None,
    attempt_seed: int = 0,
) -> list[str]:
    """Return a non-cyclic, non-identity permutation of sentence tokens for display."""
    target = list(canonical_order) if canonical_order else list(words)
    if len(target) <= 1:
        return list(target)
    rng = _deterministic_rng("so", exercise_id, user_id, attempt_seed)
    # Try Fisher-Yates up to 32 times to avoid identity, reverse, and cyclic rotations
    for _ in range(32):
        cand = list(target)
        rng.shuffle(cand)
        if not _is_predictable_order(cand, target):
            return cand
    # Deterministic non-cyclic fallback for very short or degenerate repeated-token arrays
    cand = list(target)
    if len(cand) >= 4:
        cand[0], cand[2] = cand[2], cand[0]
        cand[1], cand[-1] = cand[-1], cand[1]
    elif len(cand) >= 2:
        cand[0], cand[1] = cand[1], cand[0]
    return cand


def _strip_display_terminal_punct(tokens: list[str]) -> list[str]:
    """Remove trailing sentence-end punctuation from displayed ordering tiles so last tile isn't trivially given away."""
    out: list[str] = []
    for tok in tokens:
        s = str(tok)
        stripped = re.sub(r"[.!?。？！]+$", "", s)
        out.append(stripped if stripped else s)
    return out


def _norm_so_token(tok: Any) -> str:
    return _strip_outer_sentence_punct(_norm_text(tok))


def grade_exercise(ex: CurriculumExercise, submitted: Any) -> tuple[bool, Any]:
    """Server-side grading for all 9 supported exercise types. Returns (is_correct, expected_display)."""
    expected = ex.correct_answer or {}
    ex_type = ex.exercise_type

    if ex_type == "sentence_ordering":
        target_order = [str(w).strip() for w in expected.get("order", [])]
        target_norm = [_norm_so_token(w) for w in target_order]
        display_ans = " ".join(target_order)
        if isinstance(submitted, list):
            got_norm = [_norm_so_token(w) for w in submitted]
            if got_norm == target_norm:
                return True, display_ans
            return False, display_ans
        if isinstance(submitted, str):
            return _strip_outer_sentence_punct(_norm_text(submitted)) == _strip_outer_sentence_punct(_norm_text(display_ans)), display_ans
        return False, display_ans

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

    if ex_type == "fill_blank":
        accepted = expected.get("accepted")
        candidates = [str(a) for a in accepted] if isinstance(accepted, list) and accepted else [str(expected.get("value", ""))]
        sub_norm = _norm_text(submitted)
        if not sub_norm:
            return False, candidates[0]
        is_multi_blank = len(re.findall(r"_{2,}", ex.prompt or "")) >= 2 or any("/" in c for c in candidates)
        sub_stripped = _strip_outer_sentence_punct(sub_norm)
        sub_multi = _norm_multi_blank(sub_norm) if is_multi_blank else ""
        for cand in candidates:
            c_norm = _norm_text(cand)
            if sub_norm == c_norm:
                return True, candidates[0]
            # Allow harmless trailing period/!/? only when expected does not require it
            if c_norm and not re.search(r"[.!?。？！]$", c_norm) and sub_stripped == c_norm:
                return True, candidates[0]
            if is_multi_blank and sub_multi == _norm_multi_blank(c_norm):
                return True, candidates[0]
        return False, candidates[0]

    # multiple_choice, reading_comprehension, listening_comprehension, vocabulary_practice, grammar_practice
    accepted = expected.get("accepted")
    if isinstance(accepted, list) and accepted:
        is_ok = any(_norm_text(submitted) == _norm_text(a) for a in accepted)
        return is_ok, accepted[0]
    target_val = expected.get("value", "")
    return _norm_text(submitted) == _norm_text(target_val), target_val


def serialize_exercise_for_learner(
    ex: CurriculumExercise,
    *,
    user_id: int | None = None,
    attempt_seed: int = 0,
) -> dict:
    """Return exercise prompt & safely permuted payload without mutating DB or leaking correct_answer."""
    payload = dict(ex.payload or {})
    if ex.exercise_type in MCQ_EXERCISE_TYPES and isinstance(payload.get("options"), list):
        payload["options"] = permute_mcq_options(
            [str(o) for o in payload["options"]],
            exercise_id=ex.id,
            user_id=user_id,
            attempt_seed=attempt_seed,
        )
    elif ex.exercise_type == "sentence_ordering":
        canonical_order = (ex.correct_answer or {}).get("order")
        raw_words = payload.get("words") if isinstance(payload.get("words"), list) else canonical_order
        if isinstance(raw_words, list) and raw_words:
            permuted = permute_sentence_tokens(
                [str(w) for w in raw_words],
                [str(w) for w in canonical_order] if isinstance(canonical_order, list) else None,
                exercise_id=ex.id,
                user_id=user_id,
                attempt_seed=attempt_seed,
            )
            payload["words"] = _strip_display_terminal_punct(permuted)

    return {
        "id": ex.id,
        "exercise_type": ex.exercise_type,
        "prompt": ex.prompt,
        "payload": payload,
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

        # Update Part 31 lesson session checkpoint cleanly inside a safe savepoint
        try:
            from app.services.journey import mark_lesson_session_completed

            with db.begin_nested():
                mark_lesson_session_completed(
                    db,
                    user_id=user_id,
                    lesson_id=lesson.id,
                    language_code=curriculum.language_code,
                    passed=passed,
                )
        except Exception:
            logger.exception("Lesson session sync failed for lesson_id=%s user_id=%s", lesson.id, user_id)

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
