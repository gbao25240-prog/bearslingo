"""Notification, learning reminder, weekly summary, and scheduler services for BEARLINGO Part 11."""

from __future__ import annotations

import logging
import re
from datetime import date, datetime, time as dt_time, timedelta, timezone
from typing import Any
from zoneinfo import ZoneInfo, available_timezones

from sqlalchemy import select, text
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.session import SessionLocal
from app.models.analytics import StudyDay
from app.models.learning import LessonProgress, UserLanguage
from app.models.notifications import LearningReminder, Notification, NotificationPreference
from app.models.skill import SkillAttempt
from app.models.study import Activity, WordState
from app.models.user import now
from app.services.analytics import skill_summary

logger = logging.getLogger("bearlingo.notifications")

DEFAULT_TIMEZONE = "Asia/Ho_Chi_Minh"
ADVISORY_LOCK_KEY = 811011
_VALID_TIMEZONES = available_timezones()
_HHMM_RE = re.compile(r"^([01][0-9]|2[0-3]):([0-5][0-9])$")


def resolve_timezone(tz_name: str | None) -> str:
    """Return a valid IANA timezone name, falling back to Asia/Ho_Chi_Minh if unset or invalid."""
    candidate = (tz_name or "").strip()
    if candidate and candidate in _VALID_TIMEZONES:
        return candidate
    fallback = (settings.default_timezone or DEFAULT_TIMEZONE).strip()
    return fallback if fallback in _VALID_TIMEZONES else DEFAULT_TIMEZONE


def is_valid_timezone(tz_name: str) -> bool:
    return (tz_name or "").strip() in _VALID_TIMEZONES


def parse_reminder_time(hhmm: str) -> tuple[int, int] | None:
    m = _HHMM_RE.match((hhmm or "").strip())
    if not m:
        return None
    return int(m.group(1)), int(m.group(2))


def normalize_reminder_days(days: list[int]) -> list[int]:
    """Validate and deduplicate weekdays (0=Monday .. 6=Sunday)."""
    cleaned = sorted({int(d) for d in days if isinstance(d, int) and 0 <= d <= 6})
    return cleaned


def _as_utc(dt: datetime) -> datetime:
    return dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt.astimezone(timezone.utc)


def get_preference_dict(db: Session, user_id: int) -> dict[str, Any]:
    pref = db.get(NotificationPreference, user_id)
    if not pref:
        return {
            "in_app_enabled": True,
            "learning_reminder_enabled": True,
            "weekly_summary_enabled": True,
            "preferred_timezone": resolve_timezone(None),
            "updated_at": None,
        }
    return {
        "in_app_enabled": pref.in_app_enabled,
        "learning_reminder_enabled": pref.learning_reminder_enabled,
        "weekly_summary_enabled": pref.weekly_summary_enabled,
        "preferred_timezone": resolve_timezone(pref.preferred_timezone),
        "updated_at": pref.updated_at,
    }


def get_reminder_dict(db: Session, user_id: int) -> dict[str, Any]:
    rem = db.get(LearningReminder, user_id)
    if not rem:
        pref_tz = get_preference_dict(db, user_id)["preferred_timezone"]
        return {
            "enabled": False,
            "reminder_time": "19:30",
            "reminder_days": [0, 1, 2, 3, 4, 5, 6],
            "timezone": pref_tz,
            "last_sent_local_date": None,
            "updated_at": None,
        }
    return {
        "enabled": rem.enabled,
        "reminder_time": rem.reminder_time,
        "reminder_days": list(rem.reminder_days or []),
        "timezone": resolve_timezone(rem.timezone),
        "last_sent_local_date": rem.last_sent_local_date,
        "updated_at": rem.updated_at,
    }


def _preference_allows(pref: dict[str, Any], notif_type: str) -> bool:
    if not pref["in_app_enabled"]:
        return False
    if notif_type == "learning_reminder" and not pref["learning_reminder_enabled"]:
        return False
    if notif_type == "weekly_summary" and not pref["weekly_summary_enabled"]:
        return False
    return True


def create_notification(
    db: Session,
    *,
    user_id: int,
    notif_type: str,
    title: str,
    message: str,
    link: str = "",
    dedupe_key: str | None = None,
    meta: dict[str, Any] | None = None,
    respect_preferences: bool = True,
    commit: bool = False,
) -> bool:
    """Create a notification safely with database-level deduplication.

    Returns True if a new row was inserted, False if skipped by preferences or dedupe_key.
    """
    if respect_preferences:
        pref = get_preference_dict(db, user_id)
        if not _preference_allows(pref, notif_type):
            return False

    moment = now()
    values = {
        "user_id": user_id,
        "type": notif_type,
        "title": title[:160],
        "message": message,
        "link": link[:120],
        "dedupe_key": dedupe_key[:120] if dedupe_key else None,
        "meta": meta or {},
        "is_read": False,
        "created_at": moment,
        "read_at": None,
    }
    stmt = insert(Notification).values(**values)
    if dedupe_key:
        stmt = stmt.on_conflict_do_nothing(
            index_elements=["user_id", "dedupe_key"],
            index_where=text("dedupe_key IS NOT NULL"),
        )
    inserted_id = db.execute(stmt.returning(Notification.id)).scalar_one_or_none()
    if commit:
        db.commit()
    return inserted_id is not None


# ---------------------------------------------------------------------------
# Stage 11.5 – Learning Event Notifications (grounded in real Parts 1-10 data)
# ---------------------------------------------------------------------------


def notify_lesson_completed(
    db: Session,
    *,
    user_id: int,
    language: str,
    level: str,
    lesson_key: str,
    lesson_title: str,
    completed_count: int,
    total_count: int,
) -> None:
    """Emit deduplicated lesson completion (and milestone) notifications."""
    create_notification(
        db,
        user_id=user_id,
        notif_type="lesson_completed",
        title=f"Hoàn thành bài học: {lesson_title}",
        message=f"Bạn đã hoàn thành {completed_count}/{total_count} bài ở trình độ {language.upper()} {level}.",
        link="/dashboard",
        dedupe_key=f"lesson_done:{lesson_key}",
        meta={"language": language, "level": level, "completed": completed_count, "total": total_count},
    )
    if total_count > 0 and completed_count == total_count:
        create_notification(
            db,
            user_id=user_id,
            notif_type="learning_progress",
            title=f"Đạt cột mốc hoàn thành {language.upper()} {level}!",
            message=f"Chúc mừng bạn đã hoàn thành toàn bộ {total_count} bài học trong lộ trình {language.upper()} {level}.",
            link="/recommendations",
            dedupe_key=f"milestone_level:{language}:{level}",
            meta={"language": language, "level": level, "completed": completed_count, "total": total_count},
        )


def notify_practice_completed(
    db: Session,
    *,
    user_id: int,
    language: str,
    kind: str,
    item_label: str,
    score: int,
    total: int,
) -> None:
    """Emit a progress notification ONLY when a practice activity is passed (>= 70%)."""
    if total <= 0 or score * 10 < total * 7:
        return
    pct = round(100 * score / total)
    pref = get_preference_dict(db, user_id)
    local_day = _as_utc(now()).astimezone(ZoneInfo(pref["preferred_timezone"])).date().isoformat()
    create_notification(
        db,
        user_id=user_id,
        notif_type="learning_progress",
        title=f"Hoàn thành bài luyện {item_label}",
        message=f"Bạn đạt {score}/{total} ({pct}%) ở hoạt động {item_label} ({language.upper()}).",
        link="/analytics",
        dedupe_key=f"practice:{language}:{kind}:{item_label}:{local_day}",
        meta={"language": language, "kind": kind, "score": score, "total": total, "percent": pct},
    )


def notify_daily_goal_reached(
    db: Session,
    *,
    user_id: int,
    daily_minutes: int,
    local_day: date,
) -> None:
    """Emit a single daily goal notification when the user reaches their study target."""
    if daily_minutes <= 0:
        return
    create_notification(
        db,
        user_id=user_id,
        notif_type="learning_progress",
        title="Đạt mục tiêu học tập hôm nay!",
        message=f"Bạn đã hoàn thành mục tiêu {daily_minutes} phút học hôm nay ({local_day.isoformat()}). Hãy giữ vững chuỗi ngày học!",
        link="/analytics",
        dedupe_key=f"daily_goal:{local_day.isoformat()}",
        meta={"daily_minutes": daily_minutes, "day": local_day.isoformat()},
    )


# ---------------------------------------------------------------------------
# Stage 11.6 – Weekly Learning Summary (real database records, DST-safe)
# ---------------------------------------------------------------------------


def compute_weekly_summary(
    db: Session,
    *,
    user_id: int,
    tz_name: str | None = None,
    week_offset: int = 0,
    reference_utc: datetime | None = None,
) -> dict[str, Any]:
    """Compute a truthful weekly learning summary for Monday..Sunday in the user's IANA timezone."""
    safe_tz_name = resolve_timezone(tz_name or get_preference_dict(db, user_id)["preferred_timezone"])
    tz = ZoneInfo(safe_tz_name)
    ref_utc = _as_utc(reference_utc or now())
    local_ref = ref_utc.astimezone(tz)

    # Monday 00:00:00 of the target week in the user's timezone (DST-safe)
    monday_date = local_ref.date() - timedelta(days=local_ref.weekday()) + timedelta(weeks=week_offset)
    sunday_date = monday_date + timedelta(days=6)
    next_monday_date = monday_date + timedelta(days=7)

    start_utc = datetime.combine(monday_date, dt_time.min, tzinfo=tz).astimezone(timezone.utc)
    end_utc = datetime.combine(next_monday_date, dt_time.min, tzinfo=tz).astimezone(timezone.utc)

    # Real persisted records inside [start_utc, end_utc)
    lessons_completed = list(
        db.scalars(
            select(LessonProgress.lesson_key).where(
                LessonProgress.user_id == user_id,
                LessonProgress.completed_at >= start_utc,
                LessonProgress.completed_at < end_utc,
            )
        )
    )
    activities = list(
        db.scalars(
            select(Activity).where(
                Activity.user_id == user_id,
                Activity.created_at >= start_utc,
                Activity.created_at < end_utc,
            )
        )
    )
    skill_attempts = list(
        db.scalars(
            select(SkillAttempt).where(
                SkillAttempt.user_id == user_id,
                SkillAttempt.created_at >= start_utc,
                SkillAttempt.created_at < end_utc,
            )
        )
    )
    study_days = list(
        db.scalars(
            select(StudyDay).where(
                StudyDay.user_id == user_id,
                StudyDay.day >= monday_date,
                StudyDay.day <= sunday_date,
            )
        )
    )
    due_words_count = sum(
        1
        for w in db.scalars(
            select(WordState).where(WordState.user_id == user_id, WordState.due_at.is_not(None))
        )
        if _as_utc(w.due_at) <= ref_utc
    )

    vocab_reviews = sum(1 for a in activities if a.kind == "review")
    grammar_quizzes = sum(1 for a in activities if a.kind == "quiz")
    listening_count = sum(1 for s in skill_attempts if s.skill == "listening")
    reading_count = sum(1 for s in skill_attempts if s.skill == "reading")
    writing_count = sum(1 for s in skill_attempts if s.skill == "writing")
    speaking_count = sum(1 for s in skill_attempts if s.skill == "speaking")

    total_seconds = sum(d.seconds for d in study_days)
    tracked_minutes = total_seconds // 60 if total_seconds > 0 else None

    events: list[dict[str, Any]] = []
    for a in activities:
        events.append({
            "skill": "grammar" if a.kind == "quiz" else "vocabulary",
            "score": a.score,
            "total": a.total,
        })
    for s in skill_attempts:
        if s.skill != "speaking":
            events.append({"skill": s.skill, "score": s.score, "total": s.total})

    skills_map = skill_summary(events)
    weak_skills = [sk for sk, v in skills_map.items() if v["status"] == "weak"]

    suggestions: list[str] = []
    if due_words_count > 0:
        suggestions.append(f"Ôn tập {due_words_count} từ vựng đã đến hạn theo lịch ngắt quãng.")
    skill_vi = {"vocabulary": "Từ vựng", "grammar": "Ngữ pháp", "listening": "Nghe", "reading": "Đọc", "writing": "Viết"}
    for sk in weak_skills:
        suggestions.append(f"Luyện thêm kỹ năng {skill_vi.get(sk, sk)} (độ chính xác dưới 70%).")

    total_activities = len(lessons_completed) + len(activities) + len(skill_attempts)
    has_activity = total_activities > 0 or total_seconds > 0

    iso_year, iso_week, _ = monday_date.isocalendar()
    return {
        "week_label": f"{iso_year}-W{iso_week:02d}",
        "week_start": monday_date.isoformat(),
        "week_end": sunday_date.isoformat(),
        "timezone": safe_tz_name,
        "has_activity": has_activity,
        "lessons_completed": len(lessons_completed),
        "total_activities": total_activities,
        "tracked_minutes": tracked_minutes,
        "study_time_tracked": tracked_minutes is not None,
        "breakdown": {
            "vocabulary_reviews": vocab_reviews,
            "grammar_quizzes": grammar_quizzes,
            "listening": listening_count,
            "reading": reading_count,
            "writing": writing_count,
            "speaking": speaking_count,
        },
        "due_words": due_words_count,
        "weak_skills": weak_skills,
        "review_suggestions": suggestions,
    }


# ---------------------------------------------------------------------------
# Stage 11.4 – Timezone-Aware Reminder & Weekly Summary Scheduler
# ---------------------------------------------------------------------------


def process_due_reminders(db: Session, *, now_utc: datetime | None = None) -> int:
    """Process all enabled user reminders due at `now_utc` in each user's local timezone.

    Prevents duplicate delivery via both `last_sent_local_date` and DB unique `dedupe_key`.
    """
    ref_utc = _as_utc(now_utc or now())
    reminders = list(db.scalars(select(LearningReminder).where(LearningReminder.enabled.is_(True))))
    sent = 0

    for rem in reminders:
        tz_name = resolve_timezone(rem.timezone)
        local_now = ref_utc.astimezone(ZoneInfo(tz_name))
        local_date = local_now.date().isoformat()

        if rem.last_sent_local_date == local_date:
            continue
        days = rem.reminder_days or []
        if local_now.weekday() not in days:
            continue
        parsed = parse_reminder_time(rem.reminder_time)
        if not parsed:
            continue
        target_hour, target_minute = parsed
        if (local_now.hour, local_now.minute) < (target_hour, target_minute):
            continue

        pref = get_preference_dict(db, rem.user_id)
        if not _preference_allows(pref, "learning_reminder"):
            continue

        # Check if the user has due spaced-repetition words to make the reminder actionable
        due_words = sum(
            1
            for w in db.scalars(
                select(WordState).where(WordState.user_id == rem.user_id, WordState.due_at.is_not(None))
            )
            if _as_utc(w.due_at) <= ref_utc
        )
        en_row = db.get(UserLanguage, (rem.user_id, "en"))
        goal_hint = f" Mục tiêu hằng ngày của bạn là {en_row.daily_minutes} phút." if en_row else ""
        if due_words > 0:
            title = f"Đến giờ học! Bạn có {due_words} từ cần ôn tập"
            msg = f"Đã tới khung giờ nhắc học ({rem.reminder_time}). Hãy ôn {due_words} từ đến hạn và tiếp tục lộ trình A1.{goal_hint}"
            link = "/study"
        else:
            title = "Đến giờ học tiếng Anh cùng BEARLINGO!"
            msg = f"Đã tới lịch học bạn đặt ({rem.reminder_time}). Dành vài phút luyện tập để duy trì thói quen nhé.{goal_hint}"
            link = "/recommendations"

        inserted = create_notification(
            db,
            user_id=rem.user_id,
            notif_type="learning_reminder",
            title=title,
            message=msg,
            link=link,
            dedupe_key=f"reminder:{rem.user_id}:{local_date}",
            meta={"local_date": local_date, "timezone": tz_name, "due_words": due_words},
            respect_preferences=False,
        )
        rem.last_sent_local_date = local_date
        rem.updated_at = ref_utc
        if inserted:
            sent += 1

    db.commit()
    return sent


def process_weekly_summaries(db: Session, *, now_utc: datetime | None = None) -> int:
    """Create at most one weekly summary notification per ISO week per opted-in user (Sunday >= 18:00 local)."""
    ref_utc = _as_utc(now_utc or now())
    prefs = list(
        db.scalars(
            select(NotificationPreference).where(
                NotificationPreference.in_app_enabled.is_(True),
                NotificationPreference.weekly_summary_enabled.is_(True),
            )
        )
    )
    sent = 0
    for pref in prefs:
        tz_name = resolve_timezone(pref.preferred_timezone)
        local_now = ref_utc.astimezone(ZoneInfo(tz_name))
        # Trigger on Sunday evening (>= 18:00 local time)
        if local_now.weekday() != 6 or local_now.hour < 18:
            continue

        summary = compute_weekly_summary(db, user_id=pref.user_id, tz_name=tz_name, week_offset=0, reference_utc=ref_utc)
        if summary["has_activity"]:
            time_part = f", {summary['tracked_minutes']} phút học" if summary["tracked_minutes"] is not None else ""
            title = f"Tổng kết tuần {summary['week_start']} – {summary['week_end']}"
            msg = f"Tuần này bạn đã hoàn thành {summary['lessons_completed']} bài học và {summary['total_activities']} hoạt động{time_part}."
        else:
            title = f"Tổng kết tuần {summary['week_start']} – {summary['week_end']}"
            msg = "Tuần này bạn chưa có hoạt động học nào được ghi nhận. Bắt đầu lại bằng một bài ngắn 5 phút nhé!"

        inserted = create_notification(
            db,
            user_id=pref.user_id,
            notif_type="weekly_summary",
            title=title,
            message=msg,
            link="/notifications?tab=summary",
            dedupe_key=f"weekly_summary:{pref.user_id}:{summary['week_label']}",
            meta={"week_label": summary["week_label"], "has_activity": summary["has_activity"]},
            respect_preferences=False,
        )
        if inserted:
            sent += 1

    db.commit()
    return sent


def run_scheduled_cycle(session_factory=SessionLocal, *, now_utc: datetime | None = None) -> dict[str, int]:
    """Run one multi-worker-safe scheduler cycle coordinated with a PostgreSQL advisory lock."""
    with session_factory() as db:
        locked = False
        try:
            locked = bool(db.scalar(select(text(f"pg_try_advisory_lock({ADVISORY_LOCK_KEY})"))))
            if not locked:
                return {"reminders_sent": 0, "summaries_sent": 0, "skipped_lock": 1}
            reminders_sent = process_due_reminders(db, now_utc=now_utc)
            summaries_sent = process_weekly_summaries(db, now_utc=now_utc)
            if reminders_sent or summaries_sent:
                logger.info(
                    "Scheduler cycle completed: reminders_sent=%d summaries_sent=%d",
                    reminders_sent,
                    summaries_sent,
                )
            return {"reminders_sent": reminders_sent, "summaries_sent": summaries_sent, "skipped_lock": 0}
        except SQLAlchemyError:
            db.rollback()
            logger.exception("Temporary database error during notification scheduler cycle.")
            return {"reminders_sent": 0, "summaries_sent": 0, "error": 1}
        finally:
            if locked:
                try:
                    db.execute(select(text(f"pg_advisory_unlock({ADVISORY_LOCK_KEY})")))
                except SQLAlchemyError:
                    logger.warning("Failed to release scheduler advisory lock cleanly.")
