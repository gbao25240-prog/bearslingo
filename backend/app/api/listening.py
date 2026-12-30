"""Listening & Pronunciation Engine API endpoints for BEARLINGO Part 29."""

from __future__ import annotations

from typing import Any, Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import Field
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.api.deps import current_user, require_content_staff
from app.db.session import get_db
from app.models.admin_cms import AdminAuditLog
from app.models.listening import AudioAsset, ListeningActivity
from app.models.user import User, now
from app.schemas.user import Strict
from app.services.listening import (
    _user_has_attempted_activity,
    create_audio_asset_staff,
    get_lesson_listening_and_pronunciation,
    get_listening_activity_detail,
    get_listening_playback_cue,
    get_pronunciation_item_detail,
    get_user_listening_progress,
    list_listening_activities,
    list_pronunciation_items,
    serialize_audio_asset,
    submit_listening_attempt,
    submit_pronunciation_attempt,
)

router = APIRouter(prefix="/listening", tags=["listening"])

ActivityType = Literal[
    "vocabulary_listening",
    "phrase_recognition",
    "dialogue_comprehension",
    "short_passage",
    "dictation_fill_blank",
]
PracticeModeType = Literal["speech_recognition", "self_recording", "shadowing_fallback"]
AudioSourceType = Literal["native_recorded", "licensed_external", "browser_tts", "text_only"]
AudioQualityType = Literal["verified", "draft", "fallback_tts", "needs_native_recording"]


class ListeningSubmitPayload(Strict):
    answers: list[str] = Field(min_length=1, max_length=20)
    play_count: int = Field(default=1, ge=0, le=100)
    playback_rate_used: str = Field(default="1.0", max_length=12)
    transcript_viewed: bool = False
    idempotency_key: str | None = Field(default=None, max_length=80)


class PronunciationAttemptPayload(Strict):
    practice_mode: PracticeModeType
    recognized_text: str | None = Field(default=None, max_length=500)
    self_rating: int | None = Field(default=None, ge=1, le=3)
    idempotency_key: str | None = Field(default=None, max_length=80)


class AudioAssetCreatePayload(Strict):
    asset_key: str = Field(min_length=3, max_length=160)
    language_code: str = Field(min_length=2, max_length=8)
    level_id: int | None = Field(default=None, ge=1)
    source_type: AudioSourceType
    provider: str = Field(default="web_speech_api", max_length=64)
    audio_url: str | None = Field(default=None, max_length=500)
    voice_name: str = Field(default="", max_length=120)
    accent: str = Field(default="", max_length=80)
    transcript: str = Field(min_length=1, max_length=5000)
    transcript_translation: str = Field(default="", max_length=5000)
    duration_seconds: int | None = Field(default=None, ge=0, le=3600)
    license_info: str = Field(default="", max_length=240)
    quality_status: AudioQualityType = "fallback_tts"
    metadata_json: dict[str, Any] = Field(default_factory=dict)


@router.get("/activities")
def get_listening_activities(
    language: str | None = Query(default=None, max_length=8),
    level_code: str | None = Query(default=None, max_length=24),
    topic: str | None = Query(default=None, max_length=120),
    activity_type: ActivityType | None = Query(default=None),
    listening_skill: str | None = Query(default=None, max_length=48),
    lesson_id: int | None = Query(default=None, ge=1),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=50),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return list_listening_activities(
        db,
        user_id=user.id,
        language=language,
        level_code=level_code,
        topic=topic,
        activity_type=activity_type,
        listening_skill=listening_skill,
        lesson_id=lesson_id,
        page=page,
        page_size=page_size,
    )


@router.get("/activities/{activity_id}")
def get_listening_activity(
    activity_id: int,
    played: bool = Query(default=False),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return get_listening_activity_detail(
        db,
        activity_id=activity_id,
        user_id=user.id,
        played_confirmed=played,
    )


@router.post("/activities/{activity_id}/playback")
def get_listening_playback(
    activity_id: int,
    _user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return get_listening_playback_cue(db, activity_id=activity_id)


@router.post("/activities/{activity_id}/submit")
def post_listening_submit(
    activity_id: int,
    data: ListeningSubmitPayload,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return submit_listening_attempt(
        db,
        user_id=user.id,
        activity_id=activity_id,
        answers=data.answers,
        play_count=data.play_count,
        playback_rate_used=data.playback_rate_used,
        transcript_viewed=data.transcript_viewed,
        idempotency_key=data.idempotency_key,
    )


@router.get("/pronunciation")
def get_pronunciation_list(
    language: str | None = Query(default=None, max_length=8),
    level_code: str | None = Query(default=None, max_length=24),
    focus_category: str | None = Query(default=None, max_length=48),
    lesson_id: int | None = Query(default=None, ge=1),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=50),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return list_pronunciation_items(
        db,
        user_id=user.id,
        language=language,
        level_code=level_code,
        focus_category=focus_category,
        lesson_id=lesson_id,
        page=page,
        page_size=page_size,
    )


@router.get("/pronunciation/{item_id}")
def get_pronunciation_detail(
    item_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return get_pronunciation_item_detail(db, item_id=item_id, user_id=user.id)


@router.post("/pronunciation/{item_id}/attempt")
def post_pronunciation_attempt(
    item_id: int,
    data: PronunciationAttemptPayload,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return submit_pronunciation_attempt(
        db,
        user_id=user.id,
        item_id=item_id,
        practice_mode=data.practice_mode,
        recognized_text=data.recognized_text,
        self_rating=data.self_rating,
        idempotency_key=data.idempotency_key,
    )


@router.get("/lessons/{lesson_id}")
def get_lesson_listening_pronunciation(
    lesson_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return get_lesson_listening_and_pronunciation(db, lesson_id=lesson_id, user_id=user.id)


@router.get("/progress")
def get_listening_progress(
    language: str | None = Query(default=None, max_length=8),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return get_user_listening_progress(db, user_id=user.id, language=language)


@router.get("/audio-assets/{asset_id}")
def get_audio_asset_metadata(
    asset_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    asset = db.get(AudioAsset, asset_id)
    if asset is None:
        raise HTTPException(404, "Không tìm thấy audio asset.")
    # Prevent transcript bypass via direct audio-asset lookup for gated listening activities
    is_staff = user.role in ("admin", "content_manager")
    include_transcript = True
    if not is_staff:
        gated_activities = list(
            db.scalars(
                select(ListeningActivity).where(
                    ListeningActivity.audio_asset_id == asset.id,
                    ListeningActivity.transcript_policy == "after_submit",
                    ListeningActivity.status == "published",
                )
            ).all()
        )
        if gated_activities and not any(_user_has_attempted_activity(db, user.id, a.id) for a in gated_activities):
            include_transcript = False
    return serialize_audio_asset(asset, include_transcript=include_transcript)


@router.post("/audio-assets", status_code=201)
def create_audio_asset(
    data: AudioAssetCreatePayload,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    asset = create_audio_asset_staff(db, data=data.model_dump())
    try:
        db.flush()
        db.add(
            AdminAuditLog(
                actor_id=staff.id,
                actor_email=staff.email,
                action="audio_asset_create",
                target_type="audio_asset",
                target_id=str(asset.id),
                result="success",
                details={"asset_key": asset.asset_key, "source_type": asset.source_type, "language_code": asset.language_code},
                created_at=now(),
            )
        )
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Audio asset với asset_key này đã tồn tại.")
    db.refresh(asset)
    return serialize_audio_asset(asset, include_transcript=True)
