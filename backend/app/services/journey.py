"""Unified Personalized Learning Journey & Experience Engine for BEARLINGO Part 31.

Connects Curriculum, Lessons, Exercises, Unified Vocabulary/SRS, Listening/Pronunciation,
Assessments, Mistake History, Goals, and Session Recovery into a single language-isolated,
server-authoritative, explainable learning journey.

Design guarantees:
- Strict user_id and language_code isolation on every query and calculation.
- Deterministic, explainable rule-based recommendations (zero LLM calls).
- Zero duplicated SRS engines (reuses app.services.vocabulary directly).
- Honest separation between Completion, Accuracy, Estimated Mastery, and Assessed Proficiency.
- Documented minimum-evidence requirements; never fabricates scores or official certification claims.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
import hashlib
import json
from typing import Any

from fastapi import HTTPException
from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.orm import Session

from app.models.ai_tutor import UserLearningMistake
from app.models.analytics import StudyDay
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
from app.models.learning import UserLanguage, UserLessonSession
from app.models.listening import (
    ListeningActivity,
    PronunciationItem,
    UserListeningAttempt,
    UserPronunciationAttempt,
)
from app.models.placement import PlacementAttempt
from app.models.skill import SkillAttempt
from app.models.study import Activity
from app.models.user import now
from app.models.vocabulary import UserVocabularyState, VocabularyEntry
from app.services.analytics import MIN_QUESTIONS, STRONG, WEAK
from app.services.catalog import LANGUAGES as CATALOG_LANGUAGES
from app.services.curriculum_seed import seed_if_empty
from app.services.placement import BANKS, estimate
from app.services.vocabulary import get_due_vocabulary, get_unified_vocab_metrics_for_user, serialize_vocabulary_entry

ALLOWED_PREFERRED_ACTIVITIES = frozenset(
    {
        "lesson",
        "vocabulary",
        "review",
        "listening",
        "pronunciation",
        "grammar",
        "reading",
        "writing",
        "ai_tutor",
    }
)

ALLOWED_SECTIONS = frozenset(
    {
        "overview",
        "vocabulary",
        "grammar",
        "reading",
        "listening",
        "speaking",
        "writing",
        "exercises",
    }
)

# Minimum evidence thresholds for Mastery Estimation (Phase 31.6)
MASTERY_MIN_GRADED_QUESTIONS = 10
MASTERY_MIN_LESSONS_ALT = 3
MASTERY_MIN_VOCAB_ALT = 5
MASTERY_FORMULA_DOC = (
    "Ước tính nắm vững nội bộ = 50% Độ chính xác bài tập/nghe + 30% Tỷ lệ hoàn thành bài học cấp độ hiện tại "
    "+ 20% Điểm nắm vững từ vựng SRS trung bình. Yêu cầu tối thiểu >= 10 câu hỏi đã chấm điểm "
    "(hoặc >= 3 bài học hoàn thành kèm >= 5 từ vựng đã học). Không tương đương chứng chỉ CEFR/JLPT/HSK/TOPIK chính thức."
)

PROFICIENCY_DISCLAIMER_VI = (
    "Hoàn thành 100% bài học trong giáo trình phản ánh tiến độ học tập trên BEARLINGO, "
    "không đồng nghĩa với việc đã đạt chứng chỉ năng lực chính thức (CEFR, JLPT, HSK 2.0, TOPIK)."
)

REC_ENGINE_VERSION = "31.1-rule-based"
REC_WEIGHTS: dict[str, int] = {
    "continuity": 35,
    "review_urgency": 25,
    "weakness_remediation": 20,
    "goal_and_time_fit": 10,
    "curriculum_progression": 10,
}

SKILL_LABELS_VI: dict[str, str] = {
    "vocabulary": "Từ vựng",
    "grammar": "Ngữ pháp",
    "reading": "Đọc hiểu",
    "listening": "Nghe hiểu",
    "writing": "Viết",
    "speaking": "Nói / Phát âm",
}


def _as_utc(dt: datetime | None) -> datetime | None:
    if dt is None:
        return None
    return dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt.astimezone(timezone.utc)


def _local_today_bounds(moment: datetime, tz_offset_minutes: int) -> tuple[Any, datetime, datetime]:
    offset = timedelta(minutes=tz_offset_minutes)
    local_tz = timezone(offset)
    local_now = _as_utc(moment).astimezone(local_tz)
    local_day = local_now.date()
    start_local = datetime(local_day.year, local_day.month, local_day.day, tzinfo=local_tz)
    end_local = start_local + timedelta(days=1)
    return local_day, start_local.astimezone(timezone.utc), end_local.astimezone(timezone.utc)


def _compute_lesson_content_hash(lesson: CurriculumLesson, exercises: list[CurriculumExercise]) -> str:
    payload = {
        "lesson_id": lesson.id,
        "status": lesson.status,
        "exercises": [{"id": ex.id, "type": ex.exercise_type, "prompt": ex.prompt[:120]} for ex in exercises],
    }
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()[:32]


def _lesson_has_valid_content(lesson: CurriculumLesson, exercise_count: int) -> bool:
    if lesson.status != "published":
        return False
    content = lesson.content or {}
    has_sections = any(
        bool(content.get(k))
        for k in ("introduction", "vocabulary", "grammar", "reading", "listening", "speaking", "writing")
    )
    return bool(has_sections or exercise_count > 0)


def _resolve_active_language_row(
    enrolled_rows: list[UserLanguage],
    requested_language: str | None = None,
) -> UserLanguage | None:
    if not enrolled_rows:
        return None
    if requested_language:
        req = requested_language.strip().lower()
        match = next((r for r in enrolled_rows if r.language == req), None)
        if match is None:
            raise HTTPException(404, f"Bạn chưa thiết lập mục tiêu cho ngôn ngữ '{req}'.")
        return match
    active = next((r for r in enrolled_rows if bool(r.is_active)), None)
    return active or enrolled_rows[0]


def _find_matching_curriculum(
    db: Session,
    *,
    language_code: str,
    level_code: str,
) -> tuple[Curriculum | None, ProficiencyLevel | None]:
    lang = language_code.strip().lower()
    lvl_upper = level_code.strip().upper()
    row = db.execute(
        select(Curriculum, ProficiencyLevel)
        .join(ProficiencyLevel, ProficiencyLevel.id == Curriculum.level_id)
        .where(
            Curriculum.language_code == lang,
            func.upper(ProficiencyLevel.code) == lvl_upper,
            Curriculum.status == "published",
        )
        .order_by(Curriculum.sort_order, Curriculum.id)
        .limit(1)
    ).first()
    if row:
        return row[0], row[1]

    # Fallback: match level by language even if no published curriculum exists yet
    lv = db.scalar(
        select(ProficiencyLevel)
        .where(
            ProficiencyLevel.language_code == lang,
            func.upper(ProficiencyLevel.code) == lvl_upper,
        )
        .limit(1)
    )
    return None, lv


# ---------------------------------------------------------------------------
# Phase 31.1 & 31.7: Unified Learner Profile & Goals
# ---------------------------------------------------------------------------


def get_learner_profile(db: Session, *, user_id: int, _skip_seed: bool = False) -> dict[str, Any]:
    """Return the unified per-language learner profile with strict language isolation."""
    if not _skip_seed:
        seed_if_empty(db)
    moment = now()

    enrolled_rows = list(
        db.scalars(
            select(UserLanguage)
            .where(UserLanguage.user_id == user_id)
            .order_by(UserLanguage.is_active.desc(), UserLanguage.updated_at.desc())
        ).all()
    )
    all_langs = list(
        db.scalars(
            select(Language).where(Language.is_active.is_(True)).order_by(Language.sort_order, Language.code)
        ).all()
    )
    all_levels = list(
        db.scalars(
            select(ProficiencyLevel)
            .where(ProficiencyLevel.is_active.is_(True))
            .order_by(ProficiencyLevel.language_code, ProficiencyLevel.sort_order, ProficiencyLevel.id)
        ).all()
    )
    levels_by_lang: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for lv in all_levels:
        levels_by_lang[lv.language_code].append(
            {
                "id": lv.id,
                "code": lv.code,
                "name": lv.name,
                "framework": lv.framework,
            }
        )

    lang_meta_map = {lg.code: lg for lg in all_langs}

    # Aggregate completed lessons per language (published curricula only)
    completed_by_lang = dict(
        db.execute(
            select(Curriculum.language_code, func.count(UserCurriculumLessonProgress.id))
            .join(CurriculumModule, CurriculumModule.curriculum_id == Curriculum.id)
            .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
            .join(CurriculumLesson, CurriculumLesson.unit_id == CurriculumUnit.id)
            .join(UserCurriculumLessonProgress, UserCurriculumLessonProgress.lesson_id == CurriculumLesson.id)
            .where(
                UserCurriculumLessonProgress.user_id == user_id,
                UserCurriculumLessonProgress.status == "completed",
                Curriculum.status == "published",
                CurriculumLesson.status == "published",
            )
            .group_by(Curriculum.language_code)
        ).all()
    )

    last_session_by_lang = dict(
        db.execute(
            select(UserLessonSession.language_code, func.max(UserLessonSession.last_activity_at))
            .where(UserLessonSession.user_id == user_id)
            .group_by(UserLessonSession.language_code)
        ).all()
    )

    active_row = _resolve_active_language_row(enrolled_rows)
    enrolled_items = []
    for row in enrolled_rows:
        lg = lang_meta_map.get(row.language)
        vocab_m = get_unified_vocab_metrics_for_user(db, user_id, language=row.language, now_utc=moment)
        curr, _lv = _find_matching_curriculum(db, language_code=row.language, level_code=row.level)
        last_act = last_session_by_lang.get(row.language) or row.updated_at
        enrolled_items.append(
            {
                "language": row.language,
                "language_name": lg.name if lg else row.language.upper(),
                "native_name": lg.native_name if lg else "",
                "flag_emoji": lg.flag_emoji if lg else "",
                "framework": row.framework,
                "level": row.level,
                "daily_minutes": row.daily_minutes,
                "daily_lessons_target": row.daily_lessons_target,
                "daily_reviews_target": row.daily_reviews_target,
                "preferred_activities": list(row.preferred_activities or []),
                "goal": row.goal,
                "is_active": bool(active_row and active_row.language == row.language),
                "curriculum_slug": curr.slug if curr else None,
                "curriculum_title": curr.title if curr else None,
                "completed_lessons_count": int(completed_by_lang.get(row.language, 0)),
                "vocab_tracked": vocab_m["tracked_words"],
                "vocab_due": vocab_m["due_words"],
                "vocab_mastered": vocab_m["mastered_words"],
                "last_activity_at": _as_utc(last_act).isoformat() if last_act else None,
            }
        )

    available_languages = [
        {
            "code": lg.code,
            "name": lg.name,
            "native_name": lg.native_name,
            "flag_emoji": lg.flag_emoji,
            "proficiency_system": lg.proficiency_system,
            "levels": levels_by_lang.get(lg.code, []),
            "frameworks": CATALOG_LANGUAGES.get(lg.code, (lg.name, {}))[1],
        }
        for lg in all_langs
    ]

    return {
        "active_language": active_row.language if active_row else None,
        "enrolled_languages": enrolled_items,
        "available_languages": available_languages,
        "allowed_activities": sorted(ALLOWED_PREFERRED_ACTIVITIES),
    }


def upsert_language_goal(
    db: Session,
    *,
    user_id: int,
    language: str,
    framework: str,
    level: str,
    daily_minutes: int,
    daily_lessons_target: int,
    daily_reviews_target: int,
    preferred_activities: list[str],
    goal: str,
    set_active: bool = True,
) -> dict[str, Any]:
    """Create or update a single language's independent learning goals without altering other languages."""
    seed_if_empty(db)
    lang = language.strip().lower()
    lang_row = db.get(Language, lang)
    if not lang_row or not lang_row.is_active:
        raise HTTPException(422, f"Ngôn ngữ '{lang}' không được hỗ trợ.")

    lv_clean = level.strip()
    valid_level = db.scalar(
        select(ProficiencyLevel).where(
            ProficiencyLevel.language_code == lang,
            func.upper(ProficiencyLevel.code) == lv_clean.upper(),
            ProficiencyLevel.is_active.is_(True),
        )
    )
    if valid_level is None:
        raise HTTPException(422, f"Trình độ '{lv_clean}' không thuộc hệ thống của {lang_row.name}.")

    clean_prefs: list[str] = []
    for act in preferred_activities:
        a = act.strip().lower()
        if a not in ALLOWED_PREFERRED_ACTIVITIES:
            raise HTTPException(422, f"Hoạt động ưu tiên không hợp lệ: '{act}'.")
        if a not in clean_prefs:
            clean_prefs.append(a)

    ts = now()
    fw_clean = (framework or valid_level.framework).strip()[:30] or valid_level.framework

    if set_active:
        # Clear is_active on other languages ONLY (never touching their level, goals, or progress!)
        other_rows = db.scalars(
            select(UserLanguage).where(UserLanguage.user_id == user_id, UserLanguage.language != lang)
        ).all()
        for other in other_rows:
            if other.is_active:
                other.is_active = False

    values = {
        "framework": fw_clean,
        "level": valid_level.code,
        "daily_minutes": daily_minutes,
        "daily_lessons_target": daily_lessons_target,
        "daily_reviews_target": daily_reviews_target,
        "preferred_activities": clean_prefs,
        "goal": (goal or "").strip()[:200],
        "is_active": bool(set_active),
        "updated_at": ts,
    }
    db.execute(
        pg_insert(UserLanguage)
        .values(user_id=user_id, language=lang, **values)
        .on_conflict_do_update(index_elements=["user_id", "language"], set_=values)
    )

    # Ensure curriculum enrollment exists for the chosen language/level (idempotent, preserves all existing enrollments)
    curr, _ = _find_matching_curriculum(db, language_code=lang, level_code=valid_level.code)
    if curr is not None:
        db.execute(
            pg_insert(UserCurriculumEnrollment)
            .values(
                user_id=user_id,
                curriculum_id=curr.id,
                enrolled_at=ts,
                last_accessed_at=ts,
            )
            .on_conflict_do_update(
                index_elements=["user_id", "curriculum_id"],
                set_={"last_accessed_at": ts},
            )
        )

    db.commit()
    return get_learner_profile(db, user_id=user_id)


def set_active_language(db: Session, *, user_id: int, language: str) -> dict[str, Any]:
    """Switch the learner's active language without overwriting any other language's level or progress."""
    lang = language.strip().lower()
    rows = list(db.scalars(select(UserLanguage).where(UserLanguage.user_id == user_id)).all())
    target = next((r for r in rows if r.language == lang), None)
    if target is None:
        raise HTTPException(404, "Bạn chưa thiết lập ngôn ngữ này trong lộ trình.")
    for r in rows:
        r.is_active = r.language == lang
    target.updated_at = now()
    db.commit()
    return {"active_language": lang, "level": target.level, "framework": target.framework}


# ---------------------------------------------------------------------------
# Phase 31.4: Continue Learning & Session Recovery
# ---------------------------------------------------------------------------


def _sanitize_draft_answers(
    draft_answers: dict[str, Any],
    valid_exercise_ids: set[str],
) -> tuple[dict[str, Any], bool]:
    """Keep only answers for currently valid exercise IDs with bounded primitive/list/dict sizes."""
    cleaned: dict[str, Any] = {}
    pruned = False
    for raw_k, raw_v in (draft_answers or {}).items():
        k = str(raw_k).strip()
        if k not in valid_exercise_ids:
            pruned = True
            continue
        if isinstance(raw_v, str):
            cleaned[k] = raw_v[:1000]
        elif isinstance(raw_v, (int, float, bool)) or raw_v is None:
            cleaned[k] = raw_v
        elif isinstance(raw_v, list):
            cleaned[k] = [str(item)[:200] for item in raw_v[:40]]
        elif isinstance(raw_v, dict):
            cleaned[k] = {str(dk)[:120]: str(dv)[:200] for dk, dv in list(raw_v.items())[:30]}
        else:
            pruned = True
    return cleaned, pruned


def _load_published_lesson_with_context(
    db: Session,
    lesson_id: int,
) -> tuple[CurriculumLesson, Curriculum, list[CurriculumExercise]]:
    row = db.execute(
        select(CurriculumLesson, Curriculum)
        .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
        .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
        .join(Curriculum, Curriculum.id == CurriculumModule.curriculum_id)
        .where(
            CurriculumLesson.id == lesson_id,
            CurriculumLesson.status == "published",
            Curriculum.status == "published",
        )
    ).first()
    if row is None:
        raise HTTPException(404, "Không tìm thấy bài học đã xuất bản.")
    lesson, curr = row
    exercises = list(
        db.scalars(
            select(CurriculumExercise)
            .where(
                CurriculumExercise.lesson_id == lesson.id,
                CurriculumExercise.assessment_scope == "lesson",
            )
            .order_by(CurriculumExercise.sort_order, CurriculumExercise.id)
        ).all()
    )
    return lesson, curr, exercises


def get_lesson_session(db: Session, *, user_id: int, lesson_id: int) -> dict[str, Any]:
    """Fetch saved server session checkpoint for a lesson, handling mid-session content changes safely."""
    lesson, curr, exercises = _load_published_lesson_with_context(db, lesson_id)
    current_hash = _compute_lesson_content_hash(lesson, exercises)
    valid_ex_ids = {str(ex.id) for ex in exercises}

    sess = db.get(UserLessonSession, (user_id, lesson.id))
    prog = db.scalar(
        select(UserCurriculumLessonProgress).where(
            UserCurriculumLessonProgress.user_id == user_id,
            UserCurriculumLessonProgress.lesson_id == lesson.id,
        )
    )

    if sess is None:
        return {
            "lesson_id": lesson.id,
            "language_code": curr.language_code,
            "exists": False,
            "current_section": "overview",
            "current_exercise_index": 0,
            "draft_answers": {},
            "session_status": "completed" if (prog and prog.status == "completed") else "not_started",
            "revision": 0,
            "content_hash": current_hash,
            "content_changed": False,
            "last_activity_at": _as_utc(prog.updated_at).isoformat() if prog else None,
            "server_progress": {
                "status": prog.status if prog else "not_started",
                "best_score": prog.best_score if prog else 0,
                "attempts_count": prog.attempts_count if prog else 0,
            },
        }

    content_changed = bool(sess.content_hash and sess.content_hash != current_hash)
    cleaned_answers, pruned = _sanitize_draft_answers(dict(sess.draft_answers_json or {}), valid_ex_ids)
    if content_changed or pruned:
        sess.draft_answers_json = cleaned_answers
        sess.content_hash = current_hash
        sess.updated_at = now()
        db.commit()

    return {
        "lesson_id": lesson.id,
        "language_code": sess.language_code,
        "exists": True,
        "current_section": sess.current_section,
        "current_exercise_index": min(sess.current_exercise_index, max(0, len(exercises) - 1)),
        "draft_answers": cleaned_answers,
        "session_status": sess.session_status,
        "revision": sess.revision,
        "content_hash": current_hash,
        "content_changed": content_changed,
        "last_activity_at": _as_utc(sess.last_activity_at).isoformat(),
        "server_progress": {
            "status": prog.status if prog else "not_started",
            "best_score": prog.best_score if prog else 0,
            "attempts_count": prog.attempts_count if prog else 0,
        },
    }


def save_lesson_session(
    db: Session,
    *,
    user_id: int,
    lesson_id: int,
    current_section: str,
    current_exercise_index: int,
    draft_answers: dict[str, Any],
    expected_revision: int | None = None,
) -> dict[str, Any]:
    """Save lesson session checkpoint with optimistic concurrency to prevent stale-tab overwrites."""
    if current_section not in ALLOWED_SECTIONS:
        raise HTTPException(422, f"Phần bài học không hợp lệ: '{current_section}'.")

    lesson, curr, exercises = _load_published_lesson_with_context(db, lesson_id)
    current_hash = _compute_lesson_content_hash(lesson, exercises)
    valid_ex_ids = {str(ex.id) for ex in exercises}
    cleaned_answers, _ = _sanitize_draft_answers(draft_answers, valid_ex_ids)
    safe_idx = max(0, min(int(current_exercise_index), max(0, len(exercises) - 1)))
    ts = now()

    sess = db.get(UserLessonSession, (user_id, lesson.id), with_for_update=True)
    if sess is not None and expected_revision is not None and expected_revision < sess.revision:
        raise HTTPException(
            status_code=409,
            detail={
                "message": "Phiên học đã có bản lưu mới hơn từ tab hoặc thiết bị khác.",
                "server_revision": sess.revision,
                "current_section": sess.current_section,
                "current_exercise_index": sess.current_exercise_index,
                "draft_answers": dict(sess.draft_answers_json or {}),
                "session_status": sess.session_status,
            },
        )

    if sess is None:
        sess = UserLessonSession(
            user_id=user_id,
            lesson_id=lesson.id,
            language_code=curr.language_code,
            current_section=current_section,
            current_exercise_index=safe_idx,
            draft_answers_json=cleaned_answers,
            session_status="in_progress",
            revision=1,
            content_hash=current_hash,
            started_at=ts,
            last_activity_at=ts,
            updated_at=ts,
        )
        db.add(sess)
    else:
        sess.language_code = curr.language_code
        sess.current_section = current_section
        sess.current_exercise_index = safe_idx
        sess.draft_answers_json = cleaned_answers
        # If learner is actively answering draft exercises again, session is in_progress
        if cleaned_answers or sess.session_status != "completed":
            sess.session_status = "in_progress"
        sess.revision += 1
        sess.content_hash = current_hash
        sess.last_activity_at = ts
        sess.updated_at = ts

    # Ensure enrollment exists & mark lesson progress 'in_progress' ONLY if not already 'completed'
    db.execute(
        pg_insert(UserCurriculumEnrollment)
        .values(
            user_id=user_id,
            curriculum_id=curr.id,
            enrolled_at=ts,
            last_accessed_at=ts,
        )
        .on_conflict_do_update(
            index_elements=["user_id", "curriculum_id"],
            set_={"last_accessed_at": ts},
        )
    )
    existing_prog = db.scalar(
        select(UserCurriculumLessonProgress).where(
            UserCurriculumLessonProgress.user_id == user_id,
            UserCurriculumLessonProgress.lesson_id == lesson.id,
        )
    )
    if existing_prog is None:
        db.add(
            UserCurriculumLessonProgress(
                user_id=user_id,
                lesson_id=lesson.id,
                status="in_progress",
                best_score=0,
                attempts_count=0,
                time_spent_seconds=0,
                updated_at=ts,
            )
        )
    else:
        # NEVER downgrade 'completed' back to 'in_progress'!
        existing_prog.updated_at = ts

    db.commit()
    return get_lesson_session(db, user_id=user_id, lesson_id=lesson.id)


def clear_lesson_session(db: Session, *, user_id: int, lesson_id: int) -> dict[str, Any]:
    """Reset unsubmitted draft answers for a lesson without touching server-confirmed lesson progress."""
    sess = db.get(UserLessonSession, (user_id, lesson_id))
    if sess is not None:
        sess.draft_answers_json = {}
        sess.current_exercise_index = 0
        sess.revision += 1
        sess.updated_at = now()
        db.commit()
    return {"cleared": True, "lesson_id": lesson_id}


def mark_lesson_session_completed(
    db: Session,
    *,
    user_id: int,
    lesson_id: int,
    language_code: str,
    passed: bool,
) -> None:
    """Update UserLessonSession inside the active transaction when a lesson exercise submission occurs."""
    ts = now()
    sess = db.get(UserLessonSession, (user_id, lesson_id))
    if sess is None:
        db.add(
            UserLessonSession(
                user_id=user_id,
                lesson_id=lesson_id,
                language_code=language_code,
                current_section="exercises",
                current_exercise_index=0,
                draft_answers_json={},
                session_status="completed" if passed else "in_progress",
                revision=1,
                content_hash="",
                started_at=ts,
                last_activity_at=ts,
                updated_at=ts,
            )
        )
    else:
        sess.draft_answers_json = {}
        sess.current_section = "exercises"
        sess.session_status = "completed" if passed else "in_progress"
        sess.revision += 1
        sess.last_activity_at = ts
        sess.updated_at = ts


# ---------------------------------------------------------------------------
# Phase 31.3: Unified Learning Path (Real Curriculum Tree)
# ---------------------------------------------------------------------------


def get_unified_learning_path(
    db: Session,
    *,
    user_id: int,
    language: str | None = None,
    level_code: str | None = None,
    _skip_seed: bool = False,
) -> dict[str, Any]:
    """Build the real Curriculum -> Module -> Unit -> Lesson learning path with real learner statuses."""
    if not _skip_seed:
        seed_if_empty(db)
    enrolled_rows = list(
        db.scalars(
            select(UserLanguage)
            .where(UserLanguage.user_id == user_id)
            .order_by(UserLanguage.is_active.desc(), UserLanguage.updated_at.desc())
        ).all()
    )
    target_row = _resolve_active_language_row(enrolled_rows, language) if enrolled_rows else None
    lang_code = (language or (target_row.language if target_row else "en")).strip().lower()
    target_level = (level_code or (target_row.level if target_row else "")).strip()

    lang_obj = db.get(Language, lang_code)
    if not lang_obj or not lang_obj.is_active:
        raise HTTPException(404, f"Không tìm thấy ngôn ngữ '{lang_code}'.")

    if not target_level:
        first_lv = db.scalar(
            select(ProficiencyLevel)
            .where(ProficiencyLevel.language_code == lang_code, ProficiencyLevel.is_active.is_(True))
            .order_by(ProficiencyLevel.sort_order, ProficiencyLevel.id)
            .limit(1)
        )
        target_level = first_lv.code if first_lv else "A1"

    curr, lv = _find_matching_curriculum(db, language_code=lang_code, level_code=target_level)
    if curr is None:
        return {
            "language_code": lang_code,
            "language_name": lang_obj.name,
            "level_code": lv.code if lv else target_level,
            "framework": lv.framework if lv else (target_row.framework if target_row else ""),
            "curriculum": None,
            "has_content": False,
            "total_lessons": 0,
            "completed_lessons": 0,
            "in_progress_lessons": 0,
            "review_recommended_lessons": 0,
            "completion_percent": 0,
            "next_lesson": None,
            "modules": [],
            "proficiency_disclaimer": PROFICIENCY_DISCLAIMER_VI,
            "empty_reason": "Cấp độ này hiện chưa có giáo trình được xuất bản. Bạn có thể chọn cấp độ khác hoặc khám phá Thư viện giáo trình.",
        }

    modules = list(
        db.scalars(
            select(CurriculumModule)
            .where(CurriculumModule.curriculum_id == curr.id)
            .order_by(CurriculumModule.sort_order, CurriculumModule.id)
        ).all()
    )
    mod_ids = [m.id for m in modules]
    units = (
        list(
            db.scalars(
                select(CurriculumUnit)
                .where(CurriculumUnit.module_id.in_(mod_ids))
                .order_by(CurriculumUnit.sort_order, CurriculumUnit.id)
            ).all()
        )
        if mod_ids
        else []
    )
    unit_ids = [u.id for u in units]
    lessons = (
        list(
            db.scalars(
                select(CurriculumLesson)
                .where(CurriculumLesson.unit_id.in_(unit_ids), CurriculumLesson.status == "published")
                .order_by(CurriculumLesson.sort_order, CurriculumLesson.id)
            ).all()
        )
        if unit_ids
        else []
    )
    lesson_ids = [l.id for l in lessons]

    ex_counts = (
        dict(
            db.execute(
                select(CurriculumExercise.lesson_id, func.count(CurriculumExercise.id))
                .where(CurriculumExercise.lesson_id.in_(lesson_ids), CurriculumExercise.assessment_scope == "lesson")
                .group_by(CurriculumExercise.lesson_id)
            ).all()
        )
        if lesson_ids
        else {}
    )
    unit_assess_counts = (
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
    mod_assess_counts = (
        dict(
            db.execute(
                select(CurriculumExercise.module_id, func.count(CurriculumExercise.id))
                .where(CurriculumExercise.module_id.in_(mod_ids), CurriculumExercise.assessment_scope == "module")
                .group_by(CurriculumExercise.module_id)
            ).all()
        )
        if mod_ids
        else {}
    )
    prog_map = (
        {
            p.lesson_id: p
            for p in db.scalars(
                select(UserCurriculumLessonProgress).where(
                    UserCurriculumLessonProgress.user_id == user_id,
                    UserCurriculumLessonProgress.lesson_id.in_(lesson_ids),
                )
            ).all()
        }
        if lesson_ids
        else {}
    )
    sess_map = (
        {
            s.lesson_id: s
            for s in db.scalars(
                select(UserLessonSession).where(
                    UserLessonSession.user_id == user_id,
                    UserLessonSession.lesson_id.in_(lesson_ids),
                )
            ).all()
        }
        if lesson_ids
        else {}
    )
    mistake_counts = (
        dict(
            db.execute(
                select(UserLearningMistake.lesson_id, func.count(UserLearningMistake.id))
                .where(
                    UserLearningMistake.user_id == user_id,
                    UserLearningMistake.lesson_id.in_(lesson_ids),
                )
                .group_by(UserLearningMistake.lesson_id)
            ).all()
        )
        if lesson_ids
        else {}
    )

    units_by_mod: dict[int, list[CurriculumUnit]] = defaultdict(list)
    for u in units:
        units_by_mod[u.module_id].append(u)
    lessons_by_unit: dict[int, list[CurriculumLesson]] = defaultdict(list)
    for l in lessons:
        lessons_by_unit[l.unit_id].append(l)

    total_valid = 0
    completed_total = 0
    in_progress_total = 0
    review_rec_total = 0
    next_lesson: dict[str, Any] | None = None
    first_in_progress: dict[str, Any] | None = None

    serialized_modules = []
    for mod in modules:
        mod_total = 0
        mod_done = 0
        serialized_units = []
        for u in units_by_mod.get(mod.id, []):
            u_total = 0
            u_done = 0
            serialized_lessons = []
            for l in lessons_by_unit.get(u.id, []):
                ex_cnt = int(ex_counts.get(l.id, 0))
                has_valid = _lesson_has_valid_content(l, ex_cnt)
                p = prog_map.get(l.id)
                s = sess_map.get(l.id)
                m_cnt = int(mistake_counts.get(l.id, 0))

                if not has_valid:
                    status = "unavailable"
                elif p and p.status == "completed":
                    if p.best_score < 85 or m_cnt >= 2:
                        status = "review_recommended"
                        review_rec_total += 1
                    else:
                        status = "completed"
                    completed_total += 1
                    u_done += 1
                    mod_done += 1
                elif (p and p.status == "in_progress") or (s and s.session_status == "in_progress"):
                    status = "in_progress"
                    in_progress_total += 1
                else:
                    status = "not_started"

                if has_valid:
                    total_valid += 1
                    u_total += 1
                    mod_total += 1

                lesson_item = {
                    "id": l.id,
                    "slug": l.slug,
                    "title": l.title,
                    "skill_focus": l.skill_focus,
                    "estimated_minutes": l.estimated_minutes,
                    "exercises_count": ex_cnt,
                    "status": status,
                    "best_score": p.best_score if p else 0,
                    "attempts_count": p.attempts_count if p else 0,
                    "mistakes_count": m_cnt,
                    "has_saved_session": bool(s and s.session_status == "in_progress"),
                    "saved_section": s.current_section if (s and s.session_status == "in_progress") else None,
                    "link": f"/curricula/lesson/{l.id}",
                }
                serialized_lessons.append(lesson_item)

                if status == "in_progress" and first_in_progress is None:
                    first_in_progress = {**lesson_item, "unit_title": u.title, "module_title": mod.title}
                elif status == "not_started" and next_lesson is None:
                    next_lesson = {**lesson_item, "unit_title": u.title, "module_title": mod.title}

            serialized_units.append(
                {
                    "id": u.id,
                    "title": u.title,
                    "completed_lessons": u_done,
                    "total_lessons": u_total,
                    "completion_percent": round(100 * u_done / u_total) if u_total else 0,
                    "has_unit_assessment": int(unit_assess_counts.get(u.id, 0)) > 0,
                    "unit_assessment_link": f"/curricula/unit/{u.id}/assessment" if unit_assess_counts.get(u.id, 0) else None,
                    "lessons": serialized_lessons,
                }
            )

        serialized_modules.append(
            {
                "id": mod.id,
                "title": mod.title,
                "completed_lessons": mod_done,
                "total_lessons": mod_total,
                "completion_percent": round(100 * mod_done / mod_total) if mod_total else 0,
                "has_module_assessment": int(mod_assess_counts.get(mod.id, 0)) > 0,
                "module_assessment_link": f"/curricula/module/{mod.id}/assessment" if mod_assess_counts.get(mod.id, 0) else None,
                "units": serialized_units,
            }
        )

    final_assess_count = int(
        db.scalar(
            select(func.count(CurriculumExercise.id)).where(
                CurriculumExercise.curriculum_id == curr.id,
                CurriculumExercise.assessment_scope == "final",
            )
        )
        or 0
    )

    return {
        "language_code": lang_code,
        "language_name": lang_obj.name,
        "level_code": lv.code if lv else target_level,
        "framework": lv.framework if lv else "",
        "curriculum": {
            "id": curr.id,
            "slug": curr.slug,
            "title": curr.title,
            "estimated_hours": curr.estimated_hours,
            "has_final_assessment": final_assess_count > 0,
            "final_assessment_link": f"/curricula/{curr.id}/final-assessment" if final_assess_count > 0 else None,
        },
        "has_content": total_valid > 0,
        "total_lessons": total_valid,
        "completed_lessons": completed_total,
        "in_progress_lessons": in_progress_total,
        "review_recommended_lessons": review_rec_total,
        "completion_percent": round(100 * completed_total / total_valid) if total_valid else 0,
        "next_lesson": first_in_progress or next_lesson,
        "modules": serialized_modules,
        "proficiency_disclaimer": PROFICIENCY_DISCLAIMER_VI,
        "empty_reason": None if total_valid > 0 else "Giáo trình hiện chưa có bài học khả dụng.",
    }


# ---------------------------------------------------------------------------
# Phase 31.5: Unified Review Center & SRS Integration (Zero Duplicate SRS)
# ---------------------------------------------------------------------------


def get_review_center(
    db: Session,
    *,
    user_id: int,
    language: str | None = None,
    tz: int = 0,
    _skip_seed: bool = False,
) -> dict[str, Any]:
    """Unified language-isolated Review Center reusing the existing Unified Vocabulary SRS engine."""
    if not _skip_seed:
        seed_if_empty(db)
    moment = now()
    _local_day, day_start_utc, day_end_utc = _local_today_bounds(moment, tz)

    enrolled_rows = list(
        db.scalars(
            select(UserLanguage)
            .where(UserLanguage.user_id == user_id)
            .order_by(UserLanguage.is_active.desc(), UserLanguage.updated_at.desc())
        ).all()
    )
    target_row = _resolve_active_language_row(enrolled_rows, language) if enrolled_rows else None
    lang_code = (language or (target_row.language if target_row else "en")).strip().lower()
    daily_reviews_target = target_row.daily_reviews_target if target_row else 10

    # 1. Scheduled SRS due vocabulary (strictly reusing Part 25A SRS engine — NO duplicate SRS!)
    due_res = get_due_vocabulary(db, user_id=user_id, language=lang_code, limit=30)
    due_items = due_res["items"]
    due_total = int(due_res["total_due"])

    # 2. Optional practice vocabulary (published entries for this language not currently due; client practices WITHOUT mutating SRS)
    due_ids = {item["id"] for item in due_items}
    opt_rows = db.execute(
        select(VocabularyEntry, UserVocabularyState)
        .outerjoin(
            UserVocabularyState,
            (UserVocabularyState.vocabulary_id == VocabularyEntry.id) & (UserVocabularyState.user_id == user_id),
        )
        .where(
            VocabularyEntry.language_code == lang_code,
            VocabularyEntry.status == "published",
        )
        .order_by(
            UserVocabularyState.mastery_score.asc().nullslast(),
            VocabularyEntry.difficulty_rank.asc(),
            VocabularyEntry.id.asc(),
        )
        .limit(25)
    ).all()
    optional_practice = [
        serialize_vocabulary_entry(entry, state=state, moment=moment)
        for entry, state in opt_rows
        if entry.id not in due_ids
    ][:12]

    # 3. Previously incorrect exercises from real UserExerciseSubmission (language-isolated, published lessons only)
    sub_rows = db.execute(
        select(UserExerciseSubmission, CurriculumLesson, Curriculum)
        .join(CurriculumLesson, CurriculumLesson.id == UserExerciseSubmission.lesson_id)
        .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
        .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
        .join(Curriculum, Curriculum.id == CurriculumModule.curriculum_id)
        .where(
            UserExerciseSubmission.user_id == user_id,
            Curriculum.language_code == lang_code,
            Curriculum.status == "published",
            CurriculumLesson.status == "published",
        )
        .order_by(UserExerciseSubmission.submitted_at.desc())
        .limit(25)
    ).all()

    incorrect_exercises: list[dict[str, Any]] = []
    seen_ex_keys: set[tuple[int, Any]] = set()
    for sub, lesson, _curr in sub_rows:
        for d in list(sub.answers_detail or []):
            if d.get("correct") is False:
                ex_key = (lesson.id, d.get("exercise_id"))
                if ex_key in seen_ex_keys:
                    continue
                seen_ex_keys.add(ex_key)
                incorrect_exercises.append(
                    {
                        "lesson_id": lesson.id,
                        "lesson_title": lesson.title,
                        "exercise_id": d.get("exercise_id"),
                        "exercise_type": d.get("exercise_type", ""),
                        "prompt": d.get("prompt", ""),
                        "expected": d.get("expected"),
                        "explanation": d.get("explanation", ""),
                        "submitted_at": _as_utc(sub.submitted_at).isoformat(),
                        "link": f"/curricula/lesson/{lesson.id}",
                    }
                )
                if len(incorrect_exercises) >= 12:
                    break
        if len(incorrect_exercises) >= 12:
            break

    # 4. Recent mistakes from UserLearningMistake (strictly language-isolated; exclude unpublished lessons)
    mistake_rows = db.execute(
        select(UserLearningMistake, CurriculumLesson.title, CurriculumLesson.status)
        .outerjoin(CurriculumLesson, CurriculumLesson.id == UserLearningMistake.lesson_id)
        .where(
            UserLearningMistake.user_id == user_id,
            UserLearningMistake.language_code == lang_code,
        )
        .order_by(UserLearningMistake.created_at.desc())
        .limit(20)
    ).all()
    recent_mistakes = []
    topic_error_counter: Counter[str] = Counter()
    for m, lesson_title, lesson_status in mistake_rows:
        if m.lesson_id is not None and lesson_status != "published":
            continue
        topic_error_counter[m.category] += 1
        recent_mistakes.append(
            {
                "id": m.id,
                "category": m.category,
                "level_code": m.level_code,
                "lesson_id": m.lesson_id,
                "lesson_title": lesson_title,
                "prompt_snippet": m.prompt_snippet,
                "mistake_detail": m.mistake_detail,
                "expected_answer": m.expected_answer,
                "created_at": _as_utc(m.created_at).isoformat(),
                "link": f"/curricula/lesson/{m.lesson_id}" if m.lesson_id else f"/skills?lang={lang_code}",
            }
        )

    # 5. Recommended lesson reviews (published lessons in THIS language with best_score < 85 or in_progress)
    weak_lesson_rows = db.execute(
        select(UserCurriculumLessonProgress, CurriculumLesson, ProficiencyLevel.code)
        .join(CurriculumLesson, CurriculumLesson.id == UserCurriculumLessonProgress.lesson_id)
        .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
        .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
        .join(Curriculum, Curriculum.id == CurriculumModule.curriculum_id)
        .join(ProficiencyLevel, ProficiencyLevel.id == Curriculum.level_id)
        .where(
            UserCurriculumLessonProgress.user_id == user_id,
            Curriculum.language_code == lang_code,
            Curriculum.status == "published",
            CurriculumLesson.status == "published",
            (UserCurriculumLessonProgress.best_score < 85) | (UserCurriculumLessonProgress.status == "in_progress"),
        )
        .order_by(UserCurriculumLessonProgress.best_score.asc(), UserCurriculumLessonProgress.updated_at.desc())
        .limit(8)
    ).all()
    recommended_lesson_reviews = [
        {
            "lesson_id": l.id,
            "title": l.title,
            "level_code": lv_code,
            "skill_focus": l.skill_focus,
            "status": p.status,
            "best_score": p.best_score,
            "reason": (
                "Bài học đang làm dở, nên hoàn thành để ghi nhận tiến độ."
                if p.status == "in_progress"
                else f"Điểm cao nhất đạt {p.best_score}% (dưới 85%) — nên ôn lại để nắm chắc hơn."
            ),
            "link": f"/curricula/lesson/{l.id}",
        }
        for p, l, lv_code in weak_lesson_rows
    ]

    # 6. Weak topics (combining mistake categories + weak listening skills)
    weak_listening_rows = db.execute(
        select(ListeningActivity.listening_skill, func.avg(UserListeningAttempt.score_percent), func.count(UserListeningAttempt.id))
        .join(ListeningActivity, ListeningActivity.id == UserListeningAttempt.activity_id)
        .where(
            UserListeningAttempt.user_id == user_id,
            ListeningActivity.language_code == lang_code,
        )
        .group_by(ListeningActivity.listening_skill)
    ).all()
    weak_topics: list[dict[str, Any]] = []
    for cat, cnt in topic_error_counter.most_common(5):
        weak_topics.append(
            {
                "topic": cat,
                "label": SKILL_LABELS_VI.get(cat, cat),
                "signal_count": cnt,
                "source": "mistakes",
                "reason": f"Ghi nhận {cnt} lỗi sai gần đây ở nhóm kiến thức này.",
            }
        )
    for l_skill, avg_pct, cnt in weak_listening_rows:
        if avg_pct is not None and float(avg_pct) < 75:
            weak_topics.append(
                {
                    "topic": f"listening:{l_skill}",
                    "label": f"Nghe hiểu ({l_skill})",
                    "signal_count": int(cnt),
                    "source": "listening",
                    "reason": f"Điểm nghe trung bình đạt {round(float(avg_pct))}% ({cnt} lượt).",
                }
            )

    # 7. Review history & today's review completion summary
    reviews_today = int(
        db.scalar(
            select(func.count(UserVocabularyState.vocabulary_id))
            .join(VocabularyEntry, VocabularyEntry.id == UserVocabularyState.vocabulary_id)
            .where(
                UserVocabularyState.user_id == user_id,
                VocabularyEntry.language_code == lang_code,
                UserVocabularyState.last_reviewed_at >= day_start_utc,
                UserVocabularyState.last_reviewed_at < day_end_utc,
            )
        )
        or 0
    )
    recent_reviewed_vocab = db.execute(
        select(VocabularyEntry.word, VocabularyEntry.meaning, UserVocabularyState.learning_status, UserVocabularyState.mastery_score, UserVocabularyState.last_reviewed_at)
        .join(UserVocabularyState, UserVocabularyState.vocabulary_id == VocabularyEntry.id)
        .where(
            UserVocabularyState.user_id == user_id,
            VocabularyEntry.language_code == lang_code,
            UserVocabularyState.last_reviewed_at.is_not(None),
        )
        .order_by(UserVocabularyState.last_reviewed_at.desc())
        .limit(10)
    ).all()
    review_history = [
        {
            "type": "srs_vocabulary",
            "title": f"{word} — {meaning}",
            "status": status,
            "mastery_score": mastery,
            "reviewed_at": _as_utc(reviewed_at).isoformat(),
        }
        for word, meaning, status, mastery, reviewed_at in recent_reviewed_vocab
    ]

    return {
        "language_code": lang_code,
        "summary": {
            "due_vocabulary_count": due_total,
            "incorrect_exercises_count": len(incorrect_exercises),
            "recent_mistakes_count": len(recent_mistakes),
            "recommended_lesson_reviews_count": len(recommended_lesson_reviews),
            "reviews_today": reviews_today,
            "daily_reviews_target": daily_reviews_target,
            "daily_review_goal_met": daily_reviews_target > 0 and reviews_today >= daily_reviews_target,
        },
        "scheduled_srs_due": due_items,
        "optional_practice_vocab": optional_practice,
        "incorrect_exercises": incorrect_exercises,
        "recent_mistakes": recent_mistakes[:10],
        "recommended_lesson_reviews": recommended_lesson_reviews,
        "weak_topics": weak_topics[:8],
        "review_history": review_history,
        "modes_note": {
            "scheduled_review": "Cập nhật lịch ôn ngắt quãng (SRS) dựa trên đánh giá của bạn.",
            "optional_practice": "Luyện lật thẻ tự do — KHÔNG làm thay đổi lịch ôn SRS hay điểm thành thạo.",
            "lesson_review": "Ôn lại bài học có điểm < 85% hoặc câu từng làm sai.",
        },
    }


# ---------------------------------------------------------------------------
# Phase 31.6: Honest Mastery & Learning Analytics
# ---------------------------------------------------------------------------


def compute_honest_mastery(
    *,
    graded_questions: int,
    correct_questions: int,
    completed_lessons: int,
    total_level_lessons: int,
    tracked_vocab: int,
    avg_vocab_mastery: float | None,
) -> dict[str, Any]:
    """Documented, deterministic, boundary-safe mastery estimation separating Completion/Accuracy/Mastery."""
    accuracy_pct = round(100 * correct_questions / graded_questions) if graded_questions > 0 else None
    completion_pct = round(100 * completed_lessons / total_level_lessons) if total_level_lessons > 0 else 0

    enough_evidence = (graded_questions >= MASTERY_MIN_GRADED_QUESTIONS) or (
        completed_lessons >= MASTERY_MIN_LESSONS_ALT and tracked_vocab >= MASTERY_MIN_VOCAB_ALT
    )
    if not enough_evidence:
        return {
            "estimated_mastery_percent": None,
            "insufficient_data": True,
            "confidence": "insufficient",
            "evidence": {
                "graded_questions": graded_questions,
                "min_graded_questions": MASTERY_MIN_GRADED_QUESTIONS,
                "completed_lessons": completed_lessons,
                "tracked_vocab": tracked_vocab,
            },
            "formula": MASTERY_FORMULA_DOC,
            "note": (
                f"Chưa đủ dữ liệu để ước tính mức nắm vững (hiện có {graded_questions}/{MASTERY_MIN_GRADED_QUESTIONS} "
                f"câu hỏi đã chấm điểm và {completed_lessons} bài hoàn thành)."
            ),
        }

    acc_component = float(accuracy_pct) if accuracy_pct is not None else float(completion_pct)
    vocab_component = float(avg_vocab_mastery) if avg_vocab_mastery is not None else acc_component
    composite = round(0.50 * acc_component + 0.30 * float(completion_pct) + 0.20 * vocab_component)
    composite = max(0, min(100, int(composite)))
    confidence = "moderate" if (graded_questions >= 30 and completed_lessons >= 5) else "low"

    return {
        "estimated_mastery_percent": composite,
        "insufficient_data": False,
        "confidence": confidence,
        "evidence": {
            "graded_questions": graded_questions,
            "min_graded_questions": MASTERY_MIN_GRADED_QUESTIONS,
            "completed_lessons": completed_lessons,
            "tracked_vocab": tracked_vocab,
        },
        "formula": MASTERY_FORMULA_DOC,
        "note": (
            "Đây là ước tính nội bộ dựa trên lịch sử luyện tập thực tế (không phải chứng chỉ năng lực chính thức)."
        ),
    }


def get_journey_analytics(
    db: Session,
    *,
    user_id: int,
    language: str | None = None,
    tz: int = 0,
    precomputed_path: dict[str, Any] | None = None,
    _skip_seed: bool = False,
) -> dict[str, Any]:
    """Language-isolated learning analytics separating Completion, Accuracy, Mastery & Assessed Proficiency."""
    if not _skip_seed:
        seed_if_empty(db)
    moment = now()
    local_day, _day_start, _day_end = _local_today_bounds(moment, tz)

    enrolled_rows = list(
        db.scalars(
            select(UserLanguage)
            .where(UserLanguage.user_id == user_id)
            .order_by(UserLanguage.is_active.desc(), UserLanguage.updated_at.desc())
        ).all()
    )
    target_row = _resolve_active_language_row(enrolled_rows, language) if enrolled_rows else None
    lang_code = (language or (target_row.language if target_row else "en")).strip().lower()
    level_code = target_row.level if target_row else ""

    # Curriculum level completion (reuse precomputed_path when called from overview to avoid duplicate queries)
    path_summary = precomputed_path or get_unified_learning_path(
        db, user_id=user_id, language=lang_code, level_code=level_code or None, _skip_seed=True
    )
    completed_level_lessons = path_summary["completed_lessons"]
    total_level_lessons = path_summary["total_lessons"]

    # Graded curriculum exercise submissions for THIS language
    sub_rows = db.execute(
        select(UserExerciseSubmission, CurriculumLesson.skill_focus, CurriculumLesson.title)
        .join(CurriculumLesson, CurriculumLesson.id == UserExerciseSubmission.lesson_id)
        .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
        .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
        .join(Curriculum, Curriculum.id == CurriculumModule.curriculum_id)
        .where(
            UserExerciseSubmission.user_id == user_id,
            Curriculum.language_code == lang_code,
        )
        .order_by(UserExerciseSubmission.submitted_at.desc())
    ).all()

    # Graded Part 29 listening attempts for THIS language
    listen_rows = db.execute(
        select(UserListeningAttempt, ListeningActivity.topic, ListeningActivity.title)
        .join(ListeningActivity, ListeningActivity.id == UserListeningAttempt.activity_id)
        .where(
            UserListeningAttempt.user_id == user_id,
            ListeningActivity.language_code == lang_code,
        )
        .order_by(UserListeningAttempt.created_at.desc())
    ).all()

    # Pronunciation attempts (explicitly NOT counted as objective phoneme mastery!)
    pron_count = int(
        db.scalar(
            select(func.count(UserPronunciationAttempt.id))
            .join(PronunciationItem, PronunciationItem.id == UserPronunciationAttempt.item_id)
            .where(
                UserPronunciationAttempt.user_id == user_id,
                PronunciationItem.language_code == lang_code,
            )
        )
        or 0
    )

    # Legacy graded activities & skill attempts for THIS language
    legacy_acts = list(
        db.scalars(select(Activity).where(Activity.user_id == user_id, Activity.language == lang_code)).all()
    )
    legacy_skills = list(
        db.scalars(select(SkillAttempt).where(SkillAttempt.user_id == user_id, SkillAttempt.language == lang_code)).all()
    )

    # Aggregate skill accuracy strictly from graded sources (NO fake speaking mastery!)
    skill_totals: dict[str, list[int]] = defaultdict(lambda: [0, 0])  # skill -> [correct, total]
    topic_totals: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    total_correct = 0
    total_questions = 0
    recent_performance: list[dict[str, Any]] = []

    for sub, skill_focus, lesson_title in sub_rows:
        total_correct += sub.correct_count
        total_questions += sub.total_questions
        sk = skill_focus if skill_focus in ("vocabulary", "grammar", "reading", "listening") else "grammar"
        skill_totals[sk][0] += sub.correct_count
        skill_totals[sk][1] += sub.total_questions
        topic_totals[lesson_title][0] += sub.correct_count
        topic_totals[lesson_title][1] += sub.total_questions
        if len(recent_performance) < 10:
            recent_performance.append(
                {
                    "type": "lesson_exercise",
                    "title": lesson_title,
                    "score_percent": sub.score_percent,
                    "correct": sub.correct_count,
                    "total": sub.total_questions,
                    "at": _as_utc(sub.submitted_at).isoformat(),
                }
            )

    for att, l_topic, l_title in listen_rows:
        total_correct += att.score
        total_questions += att.total
        skill_totals["listening"][0] += att.score
        skill_totals["listening"][1] += att.total
        topic_key = l_topic or l_title
        topic_totals[topic_key][0] += att.score
        topic_totals[topic_key][1] += att.total
        if len(recent_performance) < 12:
            recent_performance.append(
                {
                    "type": "listening",
                    "title": l_title,
                    "score_percent": att.score_percent,
                    "correct": att.score,
                    "total": att.total,
                    "at": _as_utc(att.created_at).isoformat(),
                }
            )

    for a in legacy_acts:
        sk = "grammar" if a.kind == "quiz" else "vocabulary"
        total_correct += a.score
        total_questions += a.total
        skill_totals[sk][0] += a.score
        skill_totals[sk][1] += a.total

    writing_attempts = 0
    for s in legacy_skills:
        if s.skill == "speaking":
            continue
        if s.skill == "writing":
            writing_attempts += 1
            continue
        total_correct += s.score
        total_questions += s.total
        skill_totals[s.skill][0] += s.score
        skill_totals[s.skill][1] += s.total

    # Unified vocabulary metrics & average mastery score for THIS language
    vocab_m = get_unified_vocab_metrics_for_user(db, user_id, language=lang_code, now_utc=moment)
    avg_vocab_mastery = db.scalar(
        select(func.avg(UserVocabularyState.mastery_score))
        .join(VocabularyEntry, VocabularyEntry.id == UserVocabularyState.vocabulary_id)
        .where(
            UserVocabularyState.user_id == user_id,
            VocabularyEntry.language_code == lang_code,
        )
    )
    avg_vocab_float = float(avg_vocab_mastery) if avg_vocab_mastery is not None else None

    # Assessed proficiency ONLY from actual finished PlacementAttempt or passed Final Assessment for THIS language
    assessed_proficiency: dict[str, Any] | None = None
    placement = db.scalar(
        select(PlacementAttempt)
        .where(
            PlacementAttempt.user_id == user_id,
            PlacementAttempt.language == lang_code,
            PlacementAttempt.finished_at.is_not(None),
        )
        .order_by(PlacementAttempt.finished_at.desc())
        .limit(1)
    )
    if placement and placement.language in BANKS:
        bank = BANKS[placement.language]
        est = estimate(bank, placement.answers or [])
        lv_idx = est["overall"]
        assessed_level = bank["levels"][lv_idx] if lv_idx >= 0 else f"<{bank['levels'][0]}"
        assessed_proficiency = {
            "source": "placement_test",
            "estimated_level": assessed_level,
            "assessed_at": _as_utc(placement.finished_at).isoformat(),
            "correct": sum(1 for a in (placement.answers or []) if a.get("ok")),
            "total": len(placement.answers or []),
            "note": "Kết quả ước tính từ bài kiểm tra xếp lớp nội bộ BEARLINGO (không phải chứng chỉ chính thức).",
        }

    # Build honest per-skill breakdown (Speaking & Writing explicitly NOT given fake mastery!)
    skills_breakdown = []
    for sk in ("vocabulary", "grammar", "reading", "listening"):
        c, t = skill_totals.get(sk, [0, 0])
        acc = round(100 * c / t) if t > 0 else None
        status = (
            "insufficient"
            if t < MIN_QUESTIONS
            else ("weak" if acc < WEAK else "strong" if acc >= STRONG else "fair")
        )
        skills_breakdown.append(
            {
                "skill": sk,
                "label": SKILL_LABELS_VI[sk],
                "accuracy_percent": acc,
                "questions_attempted": t,
                "status": status,
                "assessment_basis": "objective_graded",
                "note": (
                    f"Cần tối thiểu {MIN_QUESTIONS} câu hỏi đã chấm điểm để đánh giá."
                    if status == "insufficient"
                    else f"Đạt {acc}% trên {t} câu hỏi đã chấm điểm."
                ),
            }
        )

    skills_breakdown.append(
        {
            "skill": "writing",
            "label": SKILL_LABELS_VI["writing"],
            "accuracy_percent": None,
            "questions_attempted": writing_attempts,
            "status": "not_assessed",
            "assessment_basis": "rubric_or_ai_assisted",
            "note": "Kỹ năng viết chưa có điểm độ chính xác tự động khách quan; hãy luyện theo rubric hoặc AI Tutor.",
        }
    )
    skills_breakdown.append(
        {
            "skill": "speaking",
            "label": SKILL_LABELS_VI["speaking"],
            "accuracy_percent": None,
            "questions_attempted": pron_count,
            "status": "not_assessed",
            "assessment_basis": "practice_only_no_phoneme_scoring",
            "note": (
                f"Đã thực hành {pron_count} lượt phát âm. Hệ thống KHÔNG hiển thị điểm Speaking Mastery "
                "vì chưa có chấm điểm ngữ âm chuẩn âm vị (phoneme-level)."
            ),
        }
    )

    performance_by_topic = [
        {
            "topic": topic_name,
            "correct": c,
            "total": t,
            "accuracy_percent": round(100 * c / t) if t > 0 else None,
        }
        for topic_name, (c, t) in sorted(topic_totals.items(), key=lambda kv: (kv[1][0] / max(1, kv[1][1]), -kv[1][1]))[:8]
    ]

    mastery = compute_honest_mastery(
        graded_questions=total_questions,
        correct_questions=total_correct,
        completed_lessons=completed_level_lessons,
        total_level_lessons=total_level_lessons,
        tracked_vocab=vocab_m["tracked_words"],
        avg_vocab_mastery=avg_vocab_float,
    )

    overall_accuracy = round(100 * total_correct / total_questions) if total_questions > 0 else None
    recent_performance.sort(key=lambda x: x["at"], reverse=True)

    return {
        "language_code": lang_code,
        "level_code": path_summary["level_code"],
        "completion": {
            "completed_lessons": completed_level_lessons,
            "total_lessons": total_level_lessons,
            "completion_percent": path_summary["completion_percent"],
            "disclaimer": PROFICIENCY_DISCLAIMER_VI,
        },
        "accuracy": {
            "exercises_attempted": total_questions,
            "correct_answers": total_correct,
            "incorrect_answers": max(0, total_questions - total_correct),
            "accuracy_percent": overall_accuracy,
            "insufficient_data": total_questions < MIN_QUESTIONS,
        },
        "estimated_mastery": mastery,
        "assessed_proficiency": assessed_proficiency,
        "vocabulary": {
            "learned": vocab_m["tracked_words"],
            "mastered": vocab_m["mastered_words"],
            "due": vocab_m["due_words"],
            "average_mastery_score": round(avg_vocab_float) if avg_vocab_float is not None else None,
        },
        "skills": skills_breakdown,
        "performance_by_topic": performance_by_topic,
        "recent_performance": recent_performance[:10],
        "as_of_date": local_day.isoformat(),
    }


# ---------------------------------------------------------------------------
# Phase 31.2, 31.7, 31.8: Deterministic Recommendations, Daily Plan & Overview
# ---------------------------------------------------------------------------


def _build_explainable_recommendations(
    *,
    lang_code: str,
    level_code: str,
    daily_minutes: int,
    minutes_today: int,
    preferred_activities: list[str],
    continue_item: dict[str, Any] | None,
    path_data: dict[str, Any],
    review_data: dict[str, Any],
    analytics_data: dict[str, Any],
    unattempted_listening: ListeningActivity | None,
    limit: int = 6,
) -> list[dict[str, Any]]:
    """Deterministic, explainable rule-based recommendation engine strictly scoped to one language."""
    candidates: list[dict[str, Any]] = []
    remaining_minutes = max(0, daily_minutes - minutes_today)
    prefs = set(preferred_activities or [])

    def add_candidate(
        *,
        rec_id: str,
        category: str,
        priority_rank: int,
        title: str,
        reason: str,
        link: str,
        estimated_minutes: int,
        continuity: float,
        review_urgency: float,
        weakness_remediation: float,
        curriculum_progression: float,
        activity_tag: str,
    ) -> None:
        time_fit = 1.0 if (remaining_minutes == 0 or estimated_minutes <= remaining_minutes + 5) else 0.55
        pref_boost = 0.25 if activity_tag in prefs else 0.0
        goal_fit = min(1.0, 0.75 * time_fit + pref_boost)

        factors = [
            {"key": "continuity", "label": "Tiếp nối phiên học đang dở", "weight": REC_WEIGHTS["continuity"], "raw": round(continuity, 2), "points": round(REC_WEIGHTS["continuity"] * continuity, 1)},
            {"key": "review_urgency", "label": "Độ gấp ôn tập SRS & lỗi sai", "weight": REC_WEIGHTS["review_urgency"], "raw": round(review_urgency, 2), "points": round(REC_WEIGHTS["review_urgency"] * review_urgency, 1)},
            {"key": "weakness_remediation", "label": "Củng cố kỹ năng / bài điểm thấp", "weight": REC_WEIGHTS["weakness_remediation"], "raw": round(weakness_remediation, 2), "points": round(REC_WEIGHTS["weakness_remediation"] * weakness_remediation, 1)},
            {"key": "goal_and_time_fit", "label": "Phù hợp mục tiêu & quỹ thời gian", "weight": REC_WEIGHTS["goal_and_time_fit"], "raw": round(goal_fit, 2), "points": round(REC_WEIGHTS["goal_and_time_fit"] * goal_fit, 1)},
            {"key": "curriculum_progression", "label": "Tiến độ đúng trình tự giáo trình", "weight": REC_WEIGHTS["curriculum_progression"], "raw": round(curriculum_progression, 2), "points": round(REC_WEIGHTS["curriculum_progression"] * curriculum_progression, 1)},
        ]
        score = round(sum(f["points"] for f in factors), 1)
        priority = "high" if score >= 55 else "medium" if score >= 30 else "low"
        candidates.append(
            {
                "id": rec_id,
                "category": category,
                "priority": priority,
                "priority_rank": priority_rank,
                "score": score,
                "title": title,
                "reason": reason,
                "estimated_minutes": estimated_minutes,
                "link": link,
                "language_code": lang_code,
                "level_code": level_code,
                "factors": factors,
            }
        )

    # 1. Continue current in-progress lesson
    if continue_item and continue_item["kind"] == "resume_lesson":
        add_candidate(
            rec_id=f"continue:{lang_code}:{continue_item['lesson_id']}",
            category="continue_lesson",
            priority_rank=1,
            title=f"Tiếp tục: {continue_item['title']}",
            reason=continue_item["reason"],
            link=continue_item["link"],
            estimated_minutes=continue_item.get("estimated_minutes", 12),
            continuity=1.0,
            review_urgency=0.35,
            weakness_remediation=0.25,
            curriculum_progression=0.9,
            activity_tag="lesson",
        )

    # 2. Due SRS Vocabulary
    due_cnt = review_data["summary"]["due_vocabulary_count"]
    if due_cnt > 0:
        urgency = min(1.0, 0.55 + due_cnt / 25.0)
        add_candidate(
            rec_id=f"due_vocab:{lang_code}",
            category="review_due_vocabulary",
            priority_rank=2,
            title=f"Ôn {due_cnt} từ vựng đến hạn ({lang_code.upper()})",
            reason=f"Có {due_cnt} từ vựng {lang_code.upper()} đã đến hạn ôn ngắt quãng SRS.",
            link=f"/review?lang={lang_code}&tab=srs",
            estimated_minutes=max(3, min(15, due_cnt)),
            continuity=0.4,
            review_urgency=urgency,
            weakness_remediation=0.5,
            curriculum_progression=0.4,
            activity_tag="review",
        )

    # 3. Practice previous mistakes
    mistakes_cnt = review_data["summary"]["recent_mistakes_count"] + review_data["summary"]["incorrect_exercises_count"]
    if mistakes_cnt > 0:
        add_candidate(
            rec_id=f"mistakes:{lang_code}",
            category="practice_mistakes",
            priority_rank=3,
            title=f"Ôn lại {min(mistakes_cnt, 10)} lỗi sai gần đây",
            reason="Bạn có câu làm sai gần đây ở ngôn ngữ này — xem lại lời giải giúp tránh lặp lỗi.",
            link=f"/review?lang={lang_code}&tab=mistakes",
            estimated_minutes=8,
            continuity=0.25,
            review_urgency=0.75,
            weakness_remediation=0.95,
            curriculum_progression=0.3,
            activity_tag="review",
        )

    # 4. Revisit weak / incomplete lesson
    weak_lessons = review_data["recommended_lesson_reviews"]
    weak_completed = next((w for w in weak_lessons if w["status"] == "completed"), None)
    if weak_completed:
        add_candidate(
            rec_id=f"revisit:{lang_code}:{weak_completed['lesson_id']}",
            category="revisit_weak_lesson",
            priority_rank=4,
            title=f"Ôn lại bài: {weak_completed['title']}",
            reason=weak_completed["reason"],
            link=weak_completed["link"],
            estimated_minutes=10,
            continuity=0.3,
            review_urgency=0.55,
            weakness_remediation=0.9,
            curriculum_progression=0.4,
            activity_tag="lesson",
        )

    # 5. Next published lesson in current curriculum path
    next_l = path_data.get("next_lesson")
    if next_l and (not continue_item or continue_item.get("lesson_id") != next_l["id"] or continue_item["kind"] != "resume_lesson"):
        add_candidate(
            rec_id=f"next_lesson:{lang_code}:{next_l['id']}",
            category="start_next_lesson",
            priority_rank=5,
            title=f"Bài tiếp theo: {next_l['title']}",
            reason=f"Đây là bài học tiếp theo trong giáo trình {lang_code.upper()} {path_data['level_code']}.",
            link=next_l["link"],
            estimated_minutes=next_l.get("estimated_minutes", 15),
            continuity=0.65,
            review_urgency=0.15,
            weakness_remediation=0.2,
            curriculum_progression=1.0,
            activity_tag="lesson",
        )

    # 6. Listening practice for this language/level
    if unattempted_listening is not None:
        listen_skill = next((s for s in analytics_data["skills"] if s["skill"] == "listening"), None)
        is_weak_listen = bool(listen_skill and listen_skill["status"] == "weak")
        add_candidate(
            rec_id=f"listening:{lang_code}:{unattempted_listening.id}",
            category="listening_practice",
            priority_rank=6,
            title=f"Luyện nghe: {unattempted_listening.title}",
            reason=(
                "Kỹ năng nghe của bạn đang cần củng cố — luyện thêm bài nghe đúng trình độ."
                if is_weak_listen
                else f"Luyện nghe hiểu đúng chuẩn {lang_code.upper()} {unattempted_listening.difficulty_level}."
            ),
            link=f"/skills?tab=listening&lang={lang_code}&level={unattempted_listening.difficulty_level}",
            estimated_minutes=unattempted_listening.estimated_minutes or 8,
            continuity=0.15,
            review_urgency=0.35 if is_weak_listen else 0.15,
            weakness_remediation=0.85 if is_weak_listen else 0.35,
            curriculum_progression=0.65,
            activity_tag="listening",
        )

    # 7. Relevant Assessment (Module/Final assessment when ready, or Placement test for EN when unassessed)
    curr_meta = path_data.get("curriculum")
    if curr_meta and path_data["total_lessons"] > 0 and path_data["completed_lessons"] >= path_data["total_lessons"] and curr_meta.get("final_assessment_link"):
        add_candidate(
            rec_id=f"final_assess:{lang_code}:{curr_meta['id']}",
            category="take_assessment",
            priority_rank=7,
            title=f"Làm bài đánh giá tổng kết {path_data['level_code']}",
            reason="Bạn đã hoàn thành toàn bộ bài học trong cấp độ này — làm bài tổng kết để kiểm tra mức nắm vững.",
            link=curr_meta["final_assessment_link"],
            estimated_minutes=15,
            continuity=0.45,
            review_urgency=0.4,
            weakness_remediation=0.3,
            curriculum_progression=1.0,
            activity_tag="lesson",
        )
    elif lang_code == "en" and analytics_data.get("assessed_proficiency") is None:
        add_candidate(
            rec_id="placement:en",
            category="take_assessment",
            priority_rank=8,
            title="Làm bài xếp lớp tiếng Anh",
            reason="Chưa đủ dữ liệu để đánh giá năng lực đầu vào tiếng Anh của bạn — bài xếp lớp giúp gợi ý chính xác hơn.",
            link="/placement",
            estimated_minutes=10,
            continuity=0.1,
            review_urgency=0.25,
            weakness_remediation=0.3,
            curriculum_progression=0.55,
            activity_tag="lesson",
        )

    # Predictable fallback when a level has no published curriculum yet
    if not candidates:
        add_candidate(
            rec_id=f"fallback_explore:{lang_code}",
            category="explore_curriculum",
            priority_rank=9,
            title=f"Khám phá giáo trình {lang_code.upper()} khả dụng",
            reason="Chưa đủ dữ liệu hoặc cấp độ hiện chọn chưa có bài học — bạn có thể chọn cấp độ có sẵn hoặc luyện từ vựng/nghe.",
            link="/curricula",
            estimated_minutes=5,
            continuity=0.1,
            review_urgency=0.1,
            weakness_remediation=0.1,
            curriculum_progression=0.5,
            activity_tag="lesson",
        )

    # Deterministic stable ordering: score DESC, priority_rank ASC, id ASC
    candidates.sort(key=lambda c: (-c["score"], c["priority_rank"], c["id"]))
    return candidates[:limit]


def get_journey_overview(
    db: Session,
    *,
    user_id: int,
    language: str | None = None,
    tz: int = 0,
) -> dict[str, Any]:
    """Single unified payload powering Dashboard, Continue Learning, Daily Plan & Recommendations."""
    seed_if_empty(db)
    moment = now()
    local_day, day_start_utc, day_end_utc = _local_today_bounds(moment, tz)

    profile = get_learner_profile(db, user_id=user_id, _skip_seed=True)
    enrolled_rows = list(
        db.scalars(
            select(UserLanguage)
            .where(UserLanguage.user_id == user_id)
            .order_by(UserLanguage.is_active.desc(), UserLanguage.updated_at.desc())
        ).all()
    )

    if not enrolled_rows:
        return {
            "has_enrolled_language": False,
            "active_language": None,
            "profile": profile,
            "continue_learning": None,
            "daily_study_plan": {
                "date": local_day.isoformat(),
                "daily_minutes_target": 20,
                "minutes_today": 0,
                "daily_lessons_target": 1,
                "lessons_completed_today": 0,
                "daily_reviews_target": 10,
                "reviews_completed_today": 0,
                "tasks": [
                    {
                        "id": "onboarding:choose_language",
                        "kind": "onboarding",
                        "title": "Chọn ngôn ngữ & mục tiêu học đầu tiên",
                        "reason": "Thiết lập ngôn ngữ và trình độ giúp BEARLINGO tạo lộ trình và kế hoạch học hằng ngày phù hợp.",
                        "estimated_minutes": 2,
                        "completed": False,
                        "link": "/dashboard",
                    }
                ],
                "note": "Chọn một ngôn ngữ bên dưới để bắt đầu hành trình học tập cá nhân hóa.",
            },
            "recommendations": [],
            "recommendation_meta": {"algorithm": REC_ENGINE_VERSION, "weights": REC_WEIGHTS},
            "path_summary": None,
            "review_summary": None,
            "analytics_snapshot": None,
            "recent_activity": [],
        }

    target_row = _resolve_active_language_row(enrolled_rows, language)
    lang_code = target_row.language
    level_code = target_row.level

    # Study minutes today (global StudyDay timer)
    day_row = db.get(StudyDay, (user_id, local_day))
    minutes_today = (day_row.seconds // 60) if day_row else 0

    # Lessons completed today for THIS language
    lessons_completed_today = int(
        db.scalar(
            select(func.count(UserCurriculumLessonProgress.id))
            .join(CurriculumLesson, CurriculumLesson.id == UserCurriculumLessonProgress.lesson_id)
            .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
            .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
            .join(Curriculum, Curriculum.id == CurriculumModule.curriculum_id)
            .where(
                UserCurriculumLessonProgress.user_id == user_id,
                Curriculum.language_code == lang_code,
                UserCurriculumLessonProgress.status == "completed",
                UserCurriculumLessonProgress.completed_at >= day_start_utc,
                UserCurriculumLessonProgress.completed_at < day_end_utc,
            )
        )
        or 0
    )

    path_data = get_unified_learning_path(db, user_id=user_id, language=lang_code, level_code=level_code, _skip_seed=True)
    review_data = get_review_center(db, user_id=user_id, language=lang_code, tz=tz, _skip_seed=True)
    analytics_data = get_journey_analytics(
        db, user_id=user_id, language=lang_code, tz=tz, precomputed_path=path_data, _skip_seed=True
    )

    # Continue Learning: (1) latest active UserLessonSession on a published lesson for THIS language
    # (2) latest in_progress UserCurriculumLessonProgress for THIS language
    # (3) next_lesson from current level's unified path
    continue_learning: dict[str, Any] | None = None
    active_sess = db.execute(
        select(UserLessonSession, CurriculumLesson, Curriculum, ProficiencyLevel.code)
        .join(CurriculumLesson, CurriculumLesson.id == UserLessonSession.lesson_id)
        .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
        .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
        .join(Curriculum, Curriculum.id == CurriculumModule.curriculum_id)
        .join(ProficiencyLevel, ProficiencyLevel.id == Curriculum.level_id)
        .where(
            UserLessonSession.user_id == user_id,
            UserLessonSession.language_code == lang_code,
            UserLessonSession.session_status == "in_progress",
            Curriculum.status == "published",
            CurriculumLesson.status == "published",
        )
        .order_by(UserLessonSession.last_activity_at.desc())
        .limit(1)
    ).first()

    if active_sess:
        sess, lesson, curr, lv_c = active_sess
        answered_cnt = len(sess.draft_answers_json or {})
        continue_learning = {
            "kind": "resume_lesson",
            "lesson_id": lesson.id,
            "title": lesson.title,
            "curriculum_title": curr.title,
            "language_code": lang_code,
            "level_code": lv_c,
            "current_section": sess.current_section,
            "draft_answers_count": answered_cnt,
            "estimated_minutes": lesson.estimated_minutes,
            "last_activity_at": _as_utc(sess.last_activity_at).isoformat(),
            "reason": (
                f"Tiếp tục bài học bạn đang làm dở ({answered_cnt} câu trả lời nháp đã được lưu)."
                if answered_cnt > 0
                else "Tiếp tục bài học bạn vừa mở gần đây."
            ),
            "link": f"/curricula/lesson/{lesson.id}",
        }
    else:
        in_prog = db.execute(
            select(UserCurriculumLessonProgress, CurriculumLesson, Curriculum, ProficiencyLevel.code)
            .join(CurriculumLesson, CurriculumLesson.id == UserCurriculumLessonProgress.lesson_id)
            .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
            .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
            .join(Curriculum, Curriculum.id == CurriculumModule.curriculum_id)
            .join(ProficiencyLevel, ProficiencyLevel.id == Curriculum.level_id)
            .where(
                UserCurriculumLessonProgress.user_id == user_id,
                Curriculum.language_code == lang_code,
                UserCurriculumLessonProgress.status == "in_progress",
                Curriculum.status == "published",
                CurriculumLesson.status == "published",
            )
            .order_by(UserCurriculumLessonProgress.updated_at.desc())
            .limit(1)
        ).first()
        if in_prog:
            p_row, lesson, curr, lv_c = in_prog
            continue_learning = {
                "kind": "resume_lesson",
                "lesson_id": lesson.id,
                "title": lesson.title,
                "curriculum_title": curr.title,
                "language_code": lang_code,
                "level_code": lv_c,
                "current_section": "exercises",
                "draft_answers_count": 0,
                "estimated_minutes": lesson.estimated_minutes,
                "last_activity_at": _as_utc(p_row.updated_at).isoformat(),
                "reason": "Tiếp tục bài học chưa hoàn thành để đạt ngưỡng >= 70%.",
                "link": f"/curricula/lesson/{lesson.id}",
            }
        elif path_data.get("next_lesson"):
            nl = path_data["next_lesson"]
            continue_learning = {
                "kind": "start_next_lesson",
                "lesson_id": nl["id"],
                "title": nl["title"],
                "curriculum_title": path_data["curriculum"]["title"] if path_data.get("curriculum") else "",
                "language_code": lang_code,
                "level_code": path_data["level_code"],
                "current_section": "overview",
                "draft_answers_count": 0,
                "estimated_minutes": nl["estimated_minutes"],
                "last_activity_at": None,
                "reason": f"Đây là bài học tiếp theo trong lộ trình {lang_code.upper()} {path_data['level_code']}.",
                "link": nl["link"],
            }

    # Find an unattempted published listening activity for this language/level
    attempted_l_ids = set(
        db.scalars(select(UserListeningAttempt.activity_id).where(UserListeningAttempt.user_id == user_id)).all()
    )
    l_candidates = list(
        db.scalars(
            select(ListeningActivity)
            .where(
                ListeningActivity.language_code == lang_code,
                ListeningActivity.status == "published",
            )
            .order_by(ListeningActivity.difficulty_rank, ListeningActivity.id)
        ).all()
    )
    level_match_l = next(
        (a for a in l_candidates if a.difficulty_level.upper() == level_code.upper() and a.id not in attempted_l_ids),
        None,
    )
    unattempted_listening = level_match_l or next((a for a in l_candidates if a.id not in attempted_l_ids), None)

    recommendations = _build_explainable_recommendations(
        lang_code=lang_code,
        level_code=level_code,
        daily_minutes=target_row.daily_minutes,
        minutes_today=minutes_today,
        preferred_activities=list(target_row.preferred_activities or []),
        continue_item=continue_learning,
        path_data=path_data,
        review_data=review_data,
        analytics_data=analytics_data,
        unattempted_listening=unattempted_listening,
        limit=6,
    )

    # Build Today's Daily Study Plan (self-updating, non-punitive, realistic tasks from real data)
    reviews_today = review_data["summary"]["reviews_today"]
    due_cnt = review_data["summary"]["due_vocabulary_count"]
    plan_tasks: list[dict[str, Any]] = []

    if continue_learning:
        plan_tasks.append(
            {
                "id": f"plan:lesson:{continue_learning['lesson_id']}",
                "kind": continue_learning["kind"],
                "title": (
                    f"Tiếp tục bài đang dở: {continue_learning['title']}"
                    if continue_learning["kind"] == "resume_lesson"
                    else f"Học bài tiếp theo: {continue_learning['title']}"
                ),
                "reason": continue_learning["reason"],
                "estimated_minutes": continue_learning["estimated_minutes"],
                "completed": lessons_completed_today >= target_row.daily_lessons_target and continue_learning["kind"] != "resume_lesson",
                "link": continue_learning["link"],
            }
        )
    elif lessons_completed_today >= target_row.daily_lessons_target and path_data["total_lessons"] > 0:
        plan_tasks.append(
            {
                "id": f"plan:lesson_done:{lang_code}",
                "kind": "lesson_goal_met",
                "title": f"Hoàn thành mục tiêu bài học hôm nay ({lessons_completed_today}/{target_row.daily_lessons_target})",
                "reason": "Bạn đã hoàn thành mục tiêu bài học đã đặt hôm nay.",
                "estimated_minutes": 0,
                "completed": True,
                "link": "/curricula",
            }
        )

    if due_cnt > 0 or target_row.daily_reviews_target > 0:
        plan_tasks.append(
            {
                "id": f"plan:srs:{lang_code}",
                "kind": "due_vocabulary",
                "title": (
                    f"Ôn tập {due_cnt} từ vựng đến hạn (hôm nay: {reviews_today}/{target_row.daily_reviews_target})"
                    if due_cnt > 0
                    else f"Đã ôn hết từ đến hạn hôm nay ({reviews_today} lượt)"
                ),
                "reason": (
                    "Ôn đúng thời điểm SRS giúp ghi nhớ bền vững hơn."
                    if due_cnt > 0
                    else "Hiện không còn từ vựng nào đến hạn — bạn có thể luyện tập tự do nếu muốn."
                ),
                "estimated_minutes": max(3, min(10, due_cnt)) if due_cnt > 0 else 0,
                "completed": due_cnt == 0,
                "link": f"/review?lang={lang_code}&tab=srs",
            }
        )

    if review_data["summary"]["recent_mistakes_count"] > 0 or review_data["summary"]["recommended_lesson_reviews_count"] > 0:
        plan_tasks.append(
            {
                "id": f"plan:weak:{lang_code}",
                "kind": "review_weak",
                "title": "Ôn lại lỗi sai & chủ đề cần củng cố",
                "reason": "Xem lại các câu làm sai gần đây để tránh lặp lại cùng một lỗi.",
                "estimated_minutes": 6,
                "completed": False,
                "link": f"/review?lang={lang_code}&tab=mistakes",
            }
        )
    elif unattempted_listening is not None:
        plan_tasks.append(
            {
                "id": f"plan:listen:{unattempted_listening.id}",
                "kind": "listening_practice",
                "title": f"Luyện nghe ngắn: {unattempted_listening.title}",
                "reason": f"Bổ sung phản xạ nghe đúng trình độ {lang_code.upper()} {unattempted_listening.difficulty_level}.",
                "estimated_minutes": unattempted_listening.estimated_minutes or 8,
                "completed": False,
                "link": f"/skills?tab=listening&lang={lang_code}&level={unattempted_listening.difficulty_level}",
            }
        )

    # Unified recent activity for THIS language (submissions + listening + vocab reviews)
    recent_activity = list(analytics_data["recent_performance"][:6])
    for rh in review_data["review_history"][:4]:
        recent_activity.append(
            {
                "type": "srs_review",
                "title": f"Ôn từ: {rh['title']}",
                "score_percent": rh["mastery_score"],
                "correct": None,
                "total": None,
                "at": rh["reviewed_at"],
            }
        )
    recent_activity.sort(key=lambda x: x["at"], reverse=True)

    return {
        "has_enrolled_language": True,
        "active_language": lang_code,
        "active_goal": {
            "language": lang_code,
            "framework": target_row.framework,
            "level": target_row.level,
            "daily_minutes": target_row.daily_minutes,
            "daily_lessons_target": target_row.daily_lessons_target,
            "daily_reviews_target": target_row.daily_reviews_target,
            "preferred_activities": list(target_row.preferred_activities or []),
            "goal": target_row.goal,
        },
        "profile": profile,
        "continue_learning": continue_learning,
        "daily_study_plan": {
            "date": local_day.isoformat(),
            "daily_minutes_target": target_row.daily_minutes,
            "minutes_today": minutes_today,
            "daily_lessons_target": target_row.daily_lessons_target,
            "lessons_completed_today": lessons_completed_today,
            "daily_reviews_target": target_row.daily_reviews_target,
            "reviews_completed_today": reviews_today,
            "tasks": plan_tasks,
            "note": "Học theo nhịp độ phù hợp với bạn — kế hoạch tự cập nhật mỗi khi bạn hoàn thành hoạt động.",
        },
        "recommendations": recommendations,
        "recommendation_meta": {"algorithm": REC_ENGINE_VERSION, "weights": REC_WEIGHTS},
        "path_summary": path_data,
        "review_summary": review_data["summary"],
        "analytics_snapshot": analytics_data,
        "recent_activity": recent_activity[:8],
    }
