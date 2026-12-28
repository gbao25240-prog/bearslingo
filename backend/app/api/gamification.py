"""Authenticated FastAPI endpoints for BEARLINGO Part 12 – Gamification & Achievements."""

from __future__ import annotations

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.api.deps import current_user
from app.db.session import get_db
from app.models.gamification import XPTransaction
from app.models.user import User, now
from app.schemas.user import Strict
from app.services.gamification import (
    _get_or_create_profile,
    calculate_level_progress,
    get_achievements_view,
    get_daily_challenges_view,
    get_leaderboard_view,
)

router = APIRouter(prefix="/gamification")


class PrivacyUpdate(Strict):
    leaderboard_visible: bool


@router.get("/summary")
def summary(user: User = Depends(current_user), db: Session = Depends(get_db)):
    profile = _get_or_create_profile(db, user.id)
    db.commit()
    level_prog = calculate_level_progress(profile.total_xp)
    achievements = get_achievements_view(db, user_id=user.id)
    challenges = get_daily_challenges_view(db, user_id=user.id)
    return {
        "display_name": user.display_name,
        "avatar_url": user.avatar_url,
        **level_prog,
        "current_streak": profile.current_streak,
        "longest_streak": profile.longest_streak,
        "last_activity_date": profile.last_activity_date,
        "leaderboard_visible": profile.leaderboard_visible,
        "achievements_unlocked": achievements["unlocked_count"],
        "achievements_total": achievements["total_count"],
        "challenges_completed": challenges["completed_count"],
        "challenges_total": challenges["total_count"],
    }


@router.get("/achievements")
def achievements(user: User = Depends(current_user), db: Session = Depends(get_db)):
    data = get_achievements_view(db, user_id=user.id)
    db.commit()
    return data


@router.get("/challenges")
def challenges(user: User = Depends(current_user), db: Session = Depends(get_db)):
    return get_daily_challenges_view(db, user_id=user.id)


@router.get("/xp-history")
def xp_history(
    limit: int = Query(20, ge=1, le=50),
    offset: int = Query(0, ge=0, le=5000),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    total = int(
        db.scalar(select(func.count(XPTransaction.id)).where(XPTransaction.user_id == user.id)) or 0
    )
    rows = db.scalars(
        select(XPTransaction)
        .where(XPTransaction.user_id == user.id)
        .order_by(XPTransaction.created_at.desc(), XPTransaction.id.desc())
        .offset(offset)
        .limit(limit)
    ).all()
    return {
        "items": [
            {
                "id": r.id,
                "source": r.source,
                "amount": r.amount,
                "description": r.description,
                "created_at": r.created_at,
            }
            for r in rows
        ],
        "total": total,
        "has_more": offset + len(rows) < total,
    }


@router.get("/leaderboard")
def leaderboard(
    limit: int = Query(20, ge=1, le=50),
    offset: int = Query(0, ge=0, le=1000),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    data = get_leaderboard_view(db, current_user_id=user.id, limit=limit, offset=offset)
    db.commit()
    return data


@router.put("/privacy")
def update_privacy(
    data: PrivacyUpdate,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    profile = _get_or_create_profile(db, user.id, lock=True)
    profile.leaderboard_visible = data.leaderboard_visible
    profile.updated_at = now()
    db.commit()
    return {"leaderboard_visible": profile.leaderboard_visible}
