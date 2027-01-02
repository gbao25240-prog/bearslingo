"""Authenticated Personalized Learning Journey API endpoints for BEARLINGO Part 31."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Depends, Query
from pydantic import Field
from sqlalchemy.orm import Session

from app.api.deps import current_user
from app.db.session import get_db
from app.models.user import User
from app.schemas.user import Strict
from app.services.journey import (
    clear_lesson_session,
    get_journey_analytics,
    get_journey_overview,
    get_learner_profile,
    get_lesson_session,
    get_review_center,
    get_unified_learning_path,
    save_lesson_session,
    set_active_language,
    upsert_language_goal,
)

router = APIRouter(prefix="/journey", tags=["journey"], dependencies=[Depends(current_user)])


class LanguageGoalPayload(Strict):
    framework: str = Field(default="", max_length=30)
    level: str = Field(min_length=1, max_length=20)
    daily_minutes: int = Field(default=20, ge=5, le=180)
    daily_lessons_target: int = Field(default=1, ge=1, le=20)
    daily_reviews_target: int = Field(default=10, ge=0, le=200)
    preferred_activities: list[str] = Field(default_factory=list, max_length=9)
    goal: str = Field(default="", max_length=200)
    set_active: bool = True


class ActiveLanguagePayload(Strict):
    language: str = Field(min_length=2, max_length=8)


class LessonSessionSavePayload(Strict):
    current_section: str = Field(default="overview", max_length=32)
    current_exercise_index: int = Field(default=0, ge=0, le=500)
    draft_answers: dict[str, Any] = Field(default_factory=dict)
    expected_revision: int | None = Field(default=None, ge=0)


@router.get("/profile")
def api_get_learner_profile(
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return get_learner_profile(db, user_id=user.id)


@router.put("/goals/{language}")
def api_upsert_language_goal(
    language: str,
    data: LanguageGoalPayload,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return upsert_language_goal(
        db,
        user_id=user.id,
        language=language,
        framework=data.framework,
        level=data.level,
        daily_minutes=data.daily_minutes,
        daily_lessons_target=data.daily_lessons_target,
        daily_reviews_target=data.daily_reviews_target,
        preferred_activities=data.preferred_activities,
        goal=data.goal,
        set_active=data.set_active,
    )


@router.post("/active-language")
def api_set_active_language(
    data: ActiveLanguagePayload,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return set_active_language(db, user_id=user.id, language=data.language)


@router.get("/overview")
def api_get_journey_overview(
    language: str | None = Query(default=None, max_length=8),
    tz: int = Query(default=0, ge=-720, le=840),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return get_journey_overview(db, user_id=user.id, language=language, tz=tz)


@router.get("/path")
def api_get_unified_path(
    language: str | None = Query(default=None, max_length=8),
    level_code: str | None = Query(default=None, max_length=24),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return get_unified_learning_path(db, user_id=user.id, language=language, level_code=level_code)


@router.get("/sessions/{lesson_id}")
def api_get_lesson_session(
    lesson_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return get_lesson_session(db, user_id=user.id, lesson_id=lesson_id)


@router.put("/sessions/{lesson_id}")
def api_save_lesson_session(
    lesson_id: int,
    data: LessonSessionSavePayload,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return save_lesson_session(
        db,
        user_id=user.id,
        lesson_id=lesson_id,
        current_section=data.current_section,
        current_exercise_index=data.current_exercise_index,
        draft_answers=data.draft_answers,
        expected_revision=data.expected_revision,
    )


@router.delete("/sessions/{lesson_id}")
def api_clear_lesson_session(
    lesson_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return clear_lesson_session(db, user_id=user.id, lesson_id=lesson_id)


@router.get("/review-center")
def api_get_review_center(
    language: str | None = Query(default=None, max_length=8),
    tz: int = Query(default=0, ge=-720, le=840),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return get_review_center(db, user_id=user.id, language=language, tz=tz)


@router.get("/analytics")
def api_get_journey_analytics(
    language: str | None = Query(default=None, max_length=8),
    tz: int = Query(default=0, ge=-720, le=840),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return get_journey_analytics(db, user_id=user.id, language=language, tz=tz)
