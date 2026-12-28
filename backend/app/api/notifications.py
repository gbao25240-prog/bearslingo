"""Authenticated FastAPI endpoints for BEARLINGO Part 11 – Notifications & Learning Reminders."""

from __future__ import annotations

from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import Field
from sqlalchemy import func, select, update
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.api.deps import current_user
from app.db.session import get_db
from app.models.notifications import LearningReminder, Notification, NotificationPreference
from app.models.user import User, now
from app.schemas.user import Strict
from app.services.notifications import (
    compute_weekly_summary,
    get_preference_dict,
    get_reminder_dict,
    is_valid_timezone,
    normalize_reminder_days,
    parse_reminder_time,
)

router = APIRouter(prefix="/notifications")

CategoryType = Literal[
    "learning_reminder",
    "lesson_completed",
    "learning_progress",
    "review_suggestion",
    "weekly_summary",
    "system",
]


class PreferenceUpdate(Strict):
    in_app_enabled: bool = True
    learning_reminder_enabled: bool = True
    weekly_summary_enabled: bool = True
    preferred_timezone: str = Field(default="Asia/Ho_Chi_Minh", min_length=1, max_length=64)


class ReminderUpdate(Strict):
    enabled: bool = False
    reminder_time: str = Field(default="19:30", min_length=5, max_length=5)
    reminder_days: list[int] = Field(default_factory=lambda: [0, 1, 2, 3, 4, 5, 6], max_length=7)
    timezone: str = Field(default="Asia/Ho_Chi_Minh", min_length=1, max_length=64)


def _serialize_notification(n: Notification) -> dict:
    return {
        "id": n.id,
        "type": n.type,
        "title": n.title,
        "message": n.message,
        "link": n.link,
        "meta": n.meta or {},
        "is_read": n.is_read,
        "created_at": n.created_at,
        "read_at": n.read_at,
    }


def _owned_notification(db: Session, user: User, notification_id: int) -> Notification:
    item = db.scalar(
        select(Notification).where(
            Notification.id == notification_id,
            Notification.user_id == user.id,
        )
    )
    if not item:
        raise HTTPException(404, "Không tìm thấy thông báo.")
    return item


@router.get("")
def list_notifications(
    limit: int = Query(20, ge=1, le=50),
    offset: int = Query(0, ge=0, le=5000),
    unread_only: bool = Query(False),
    category: CategoryType | None = Query(None),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    filters = [Notification.user_id == user.id]
    if unread_only:
        filters.append(Notification.is_read.is_(False))
    if category is not None:
        filters.append(Notification.type == category)

    total = int(db.scalar(select(func.count(Notification.id)).where(*filters)) or 0)
    unread_count = int(
        db.scalar(
            select(func.count(Notification.id)).where(
                Notification.user_id == user.id,
                Notification.is_read.is_(False),
            )
        )
        or 0
    )
    rows = db.scalars(
        select(Notification)
        .where(*filters)
        .order_by(Notification.created_at.desc(), Notification.id.desc())
        .offset(offset)
        .limit(limit)
    ).all()

    return {
        "items": [_serialize_notification(n) for n in rows],
        "unread_count": unread_count,
        "total": total,
        "has_more": offset + len(rows) < total,
    }


@router.get("/unread-count")
def unread_count(user: User = Depends(current_user), db: Session = Depends(get_db)):
    count = int(
        db.scalar(
            select(func.count(Notification.id)).where(
                Notification.user_id == user.id,
                Notification.is_read.is_(False),
            )
        )
        or 0
    )
    return {"unread_count": count}


@router.patch("/{notification_id}/read")
def mark_read(
    notification_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    item = _owned_notification(db, user, notification_id)
    if not item.is_read:
        item.is_read = True
        item.read_at = now()
        db.commit()
        db.refresh(item)
    return _serialize_notification(item)


@router.post("/read-all")
def mark_all_read(user: User = Depends(current_user), db: Session = Depends(get_db)):
    moment = now()
    result = db.execute(
        update(Notification)
        .where(Notification.user_id == user.id, Notification.is_read.is_(False))
        .values(is_read=True, read_at=moment)
    )
    db.commit()
    return {"updated": int(result.rowcount or 0)}


@router.delete("/{notification_id}")
def delete_notification(
    notification_id: int,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    item = _owned_notification(db, user, notification_id)
    db.delete(item)
    db.commit()
    return {"message": "Đã xóa thông báo."}


@router.get("/preferences")
def get_preferences(user: User = Depends(current_user), db: Session = Depends(get_db)):
    return get_preference_dict(db, user.id)


@router.put("/preferences")
def update_preferences(
    data: PreferenceUpdate,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    tz = data.preferred_timezone.strip()
    if not is_valid_timezone(tz):
        raise HTTPException(422, "Múi giờ không hợp lệ. Vui lòng chọn múi giờ IANA chuẩn (VD: Asia/Ho_Chi_Minh).")
    moment = now()
    values = {
        "in_app_enabled": data.in_app_enabled,
        "learning_reminder_enabled": data.learning_reminder_enabled,
        "weekly_summary_enabled": data.weekly_summary_enabled,
        "preferred_timezone": tz,
        "updated_at": moment,
    }
    db.execute(
        insert(NotificationPreference)
        .values(user_id=user.id, created_at=moment, **values)
        .on_conflict_do_update(index_elements=["user_id"], set_=values)
    )
    db.commit()
    return get_preference_dict(db, user.id)


@router.get("/reminder")
def get_reminder(user: User = Depends(current_user), db: Session = Depends(get_db)):
    return get_reminder_dict(db, user.id)


@router.put("/reminder")
def update_reminder(
    data: ReminderUpdate,
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    tz = data.timezone.strip()
    if not is_valid_timezone(tz):
        raise HTTPException(422, "Múi giờ không hợp lệ. Vui lòng chọn múi giờ IANA chuẩn (VD: Asia/Ho_Chi_Minh).")
    if parse_reminder_time(data.reminder_time) is None:
        raise HTTPException(422, "Giờ nhắc học không hợp lệ. Dùng định dạng 24 giờ HH:MM (VD: 19:30).")
    days = normalize_reminder_days(data.reminder_days)
    if data.enabled and not days:
        raise HTTPException(422, "Vui lòng chọn ít nhất một ngày trong tuần khi bật nhắc lịch học.")

    moment = now()
    values = {
        "enabled": data.enabled,
        "reminder_time": data.reminder_time.strip(),
        "reminder_days": days,
        "timezone": tz,
        "updated_at": moment,
    }
    db.execute(
        insert(LearningReminder)
        .values(user_id=user.id, created_at=moment, **values)
        .on_conflict_do_update(index_elements=["user_id"], set_=values)
    )
    # Keep preferred timezone aligned if user has not set one yet
    pref_existing = db.get(NotificationPreference, user.id)
    if pref_existing is None:
        db.execute(
            insert(NotificationPreference)
            .values(
                user_id=user.id,
                in_app_enabled=True,
                learning_reminder_enabled=True,
                weekly_summary_enabled=True,
                preferred_timezone=tz,
                created_at=moment,
                updated_at=moment,
            )
            .on_conflict_do_nothing()
        )
    db.commit()
    return get_reminder_dict(db, user.id)


@router.get("/weekly-summary")
def weekly_summary(
    week_offset: int = Query(0, ge=-12, le=0),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    return compute_weekly_summary(db, user_id=user.id, week_offset=week_offset)
