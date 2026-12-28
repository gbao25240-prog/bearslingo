"""Core Gamification & Achievements service for BEARLINGO Part 12.

All XP, levels, streaks, achievements, daily challenges, and leaderboard
rankings are computed and validated strictly on the backend with database-level
idempotency and fault isolation (never disrupting primary learning flows).
"""

from __future__ import annotations

import logging
from datetime import date, datetime, time as dt_time, timedelta, timezone
from typing import Any
from zoneinfo import ZoneInfo

from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.models.gamification import (
    AchievementDefinition,
    DailyChallengeProgress,
    UserAchievement,
    UserGamification,
    XPTransaction,
)
from app.models.learning import LessonProgress
from app.models.skill import SkillAttempt
from app.models.study import Activity, WordState
from app.models.user import User, now
from app.services.notifications import (
    create_notification,
    get_preference_dict,
    resolve_timezone,
)

logger = logging.getLogger("bearlingo.gamification")

# Backend-configured XP rewards (never supplied by frontend)
XP_REWARDS: dict[str, int] = {
    "lesson": 40,
    "vocabulary": 10,
    "grammar": 30,
    "listening": 25,
    "reading": 25,
    "writing": 25,
    "speaking": 15,
    "placement": 50,
}

# Master achievement catalog (seeded into achievement_definitions)
ACHIEVEMENT_CATALOG: tuple[dict[str, Any], ...] = (
    {
        "code": "first_step",
        "title": "First Step",
        "description": "Hoàn thành bài học đầu tiên trong lộ trình.",
        "category": "lessons",
        "target_value": 1,
        "xp_reward": 25,
        "sort_order": 1,
    },
    {
        "code": "vocabulary_starter",
        "title": "Vocabulary Starter",
        "description": "Ôn tập hoặc học từ vựng lần đầu tiên.",
        "category": "vocabulary",
        "target_value": 1,
        "xp_reward": 20,
        "sort_order": 2,
    },
    {
        "code": "grammar_explorer",
        "title": "Grammar Explorer",
        "description": "Hoàn thành đạt (>=70%) ít nhất 2 bài luyện ngữ pháp.",
        "category": "grammar",
        "target_value": 2,
        "xp_reward": 30,
        "sort_order": 3,
    },
    {
        "code": "listening_beginner",
        "title": "Listening Beginner",
        "description": "Hoàn thành đạt (>=70%) ít nhất 1 bài luyện nghe.",
        "category": "listening",
        "target_value": 1,
        "xp_reward": 25,
        "sort_order": 4,
    },
    {
        "code": "reading_beginner",
        "title": "Reading Beginner",
        "description": "Hoàn thành đạt (>=70%) ít nhất 1 bài luyện đọc.",
        "category": "reading",
        "target_value": 1,
        "xp_reward": 25,
        "sort_order": 5,
    },
    {
        "code": "dedicated_learner",
        "title": "Dedicated Learner",
        "description": "Duy trì chuỗi học 3 ngày liên tiếp.",
        "category": "streak",
        "target_value": 3,
        "xp_reward": 40,
        "sort_order": 6,
    },
    {
        "code": "perfect_practice",
        "title": "Perfect Practice",
        "description": "Đạt điểm tuyệt đối 100% trong một bài luyện tập.",
        "category": "practice",
        "target_value": 1,
        "xp_reward": 35,
        "sort_order": 7,
    },
    {
        "code": "learning_milestone",
        "title": "Learning Milestone",
        "description": "Tích lũy đạt mốc 200 XP hợp lệ.",
        "category": "xp",
        "target_value": 200,
        "xp_reward": 50,
        "sort_order": 8,
    },
    {
        "code": "consistent_learner",
        "title": "Consistent Learner",
        "description": "Hoàn thành tổng cộng 5 hoạt động học tập hợp lệ.",
        "category": "consistency",
        "target_value": 5,
        "xp_reward": 30,
        "sort_order": 9,
    },
)

# Daily challenges grounded strictly in existing BEARLINGO A1 content
DAILY_CHALLENGE_CATALOG: tuple[dict[str, Any], ...] = (
    {
        "code": "daily_lesson",
        "title": "Hoàn thành 1 bài học",
        "description": "Đánh dấu hoàn thành 1 bài trong lộ trình học của bạn.",
        "target_value": 1,
        "xp_reward": 30,
        "link": "/dashboard",
    },
    {
        "code": "daily_vocab",
        "title": "Ôn tập 3 từ vựng",
        "description": "Ôn ít nhất 3 thẻ từ vựng A1 trong mục Học tập.",
        "target_value": 3,
        "xp_reward": 25,
        "link": "/study",
    },
    {
        "code": "daily_listening",
        "title": "Hoàn thành 1 bài nghe",
        "description": "Đạt từ 70% trở lên ở 1 bài luyện nghe A1.",
        "target_value": 1,
        "xp_reward": 25,
        "link": "/skills",
    },
    {
        "code": "daily_reading",
        "title": "Hoàn thành 1 bài đọc",
        "description": "Đạt từ 70% trở lên ở 1 bài luyện đọc A1.",
        "target_value": 1,
        "xp_reward": 25,
        "link": "/skills",
    },
    {
        "code": "daily_practice_good",
        "title": "Luyện tập đạt chuẩn",
        "description": "Đạt từ 70% trở lên trong bất kỳ bài quiz ngữ pháp, nghe, đọc hoặc viết.",
        "target_value": 1,
        "xp_reward": 30,
        "link": "/study",
    },
)


def xp_for_next_level(level: int) -> int:
    """XP required to advance from `level` to `level + 1` (independent of CEFR)."""
    return 100 + max(0, level - 1) * 50


def calculate_level_progress(total_xp: int) -> dict[str, int]:
    """Compute gamification level and progress cleanly, supporting multi-level jumps."""
    remaining = max(0, int(total_xp))
    level = 1
    while True:
        needed = xp_for_next_level(level)
        if remaining < needed:
            progress_pct = round(100 * remaining / needed) if needed > 0 else 100
            return {
                "level": level,
                "total_xp": max(0, int(total_xp)),
                "xp_in_current_level": remaining,
                "xp_for_next_level": needed,
                "xp_to_next_level": needed - remaining,
                "progress_percent": progress_pct,
            }
        remaining -= needed
        level += 1


def ensure_achievement_definitions(db: Session) -> None:
    """Idempotently seed achievement definitions if missing."""
    existing = set(db.scalars(select(AchievementDefinition.code)))
    missing = [row for row in ACHIEVEMENT_CATALOG if row["code"] not in existing]
    if missing:
        db.execute(insert(AchievementDefinition).values(missing).on_conflict_do_nothing())


def _get_or_create_profile(db: Session, user_id: int, *, lock: bool = False) -> UserGamification:
    moment = now()
    db.execute(
        insert(UserGamification)
        .values(
            user_id=user_id,
            total_xp=0,
            level=1,
            current_streak=0,
            longest_streak=0,
            last_activity_date=None,
            leaderboard_visible=True,
            created_at=moment,
            updated_at=moment,
        )
        .on_conflict_do_nothing()
    )
    stmt = select(UserGamification).where(UserGamification.user_id == user_id)
    if lock:
        stmt = stmt.with_for_update()
    return db.scalar(stmt)


def _user_local_date(db: Session, user_id: int, *, now_utc: datetime | None = None) -> tuple[date, str]:
    tz_name = resolve_timezone(get_preference_dict(db, user_id)["preferred_timezone"])
    ref = now_utc or now()
    ref_utc = ref.replace(tzinfo=timezone.utc) if ref.tzinfo is None else ref.astimezone(timezone.utc)
    return ref_utc.astimezone(ZoneInfo(tz_name)).date(), tz_name


def award_xp(
    db: Session,
    *,
    user_id: int,
    source: str,
    amount: int,
    idempotency_key: str,
    description: str,
    meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Award XP idempotently within the active transaction and handle multi-level-ups."""
    if amount == 0:
        return {"awarded": False, "amount": 0, "leveled_up": False}

    moment = now()
    inserted_id = db.execute(
        insert(XPTransaction)
        .values(
            user_id=user_id,
            source=source,
            amount=amount,
            idempotency_key=idempotency_key[:140],
            description=description[:200],
            meta=meta or {},
            created_at=moment,
        )
        .on_conflict_do_nothing(index_elements=["user_id", "idempotency_key"])
        .returning(XPTransaction.id)
    ).scalar_one_or_none()

    if inserted_id is None:
        return {"awarded": False, "amount": 0, "leveled_up": False}

    profile = _get_or_create_profile(db, user_id, lock=True)
    old_level = profile.level
    profile.total_xp = max(0, profile.total_xp + amount)
    prog = calculate_level_progress(profile.total_xp)
    profile.level = prog["level"]
    profile.updated_at = moment

    leveled_up = profile.level > old_level
    if leveled_up:
        create_notification(
            db,
            user_id=user_id,
            notif_type="learning_progress",
            title=f"Chúc mừng lên Cấp {profile.level}!",
            message=f"Bạn đã tích lũy {profile.total_xp} XP và thăng lên Cấp {profile.level} trên BEARLINGO.",
            link="/gamification",
            dedupe_key=f"level_up:{profile.level}",
            meta={"level": profile.level, "total_xp": profile.total_xp},
        )
    return {"awarded": True, "amount": amount, "leveled_up": leveled_up, "new_level": profile.level}


def update_streak(db: Session, *, user_id: int, local_day: date) -> tuple[int, int]:
    """Update user's streak safely on a valid completed learning activity.

    Never double-counts the same local date and never breaks streak on timezone shifts backwards.
    """
    profile = _get_or_create_profile(db, user_id, lock=True)
    today_str = local_day.isoformat()
    if profile.last_activity_date == today_str:
        return profile.current_streak, profile.longest_streak

    if profile.last_activity_date:
        last_date = date.fromisoformat(profile.last_activity_date)
        delta_days = (local_day - last_date).days
        if delta_days < 0:
            # User moved to a western timezone: keep existing streak intact without double-counting
            return profile.current_streak, profile.longest_streak
        if delta_days == 1:
            profile.current_streak += 1
        else:
            profile.current_streak = 1
    else:
        profile.current_streak = 1

    profile.longest_streak = max(profile.longest_streak, profile.current_streak)
    profile.last_activity_date = today_str
    profile.updated_at = now()
    return profile.current_streak, profile.longest_streak


def _advance_daily_challenges(
    db: Session,
    *,
    user_id: int,
    local_day: date,
    source: str,
    passed: bool,
) -> list[str]:
    """Update relevant daily challenges and award completion bonus XP idempotently."""
    today_str = local_day.isoformat()
    matched_codes: list[str] = []
    if source == "lesson":
        matched_codes.append("daily_lesson")
    elif source == "vocabulary":
        matched_codes.append("daily_vocab")
    elif source == "listening" and passed:
        matched_codes.extend(["daily_listening", "daily_practice_good"])
    elif source == "reading" and passed:
        matched_codes.extend(["daily_reading", "daily_practice_good"])
    elif source in ("grammar", "writing") and passed:
        matched_codes.append("daily_practice_good")

    if not matched_codes:
        return []

    catalog_map = {c["code"]: c for c in DAILY_CHALLENGE_CATALOG}
    completed_now: list[str] = []
    moment = now()

    for code in matched_codes:
        spec = catalog_map[code]
        db.execute(
            insert(DailyChallengeProgress)
            .values(
                user_id=user_id,
                local_date=today_str,
                challenge_code=code,
                target_value=spec["target_value"],
                current_value=0,
                xp_reward=spec["xp_reward"],
                status="not_started",
                completed_at=None,
                updated_at=moment,
            )
            .on_conflict_do_nothing()
        )
        row = db.scalar(
            select(DailyChallengeProgress)
            .where(
                DailyChallengeProgress.user_id == user_id,
                DailyChallengeProgress.local_date == today_str,
                DailyChallengeProgress.challenge_code == code,
            )
            .with_for_update()
        )
        if row.status == "completed":
            continue
        row.current_value = min(row.target_value, row.current_value + 1)
        row.updated_at = moment
        if row.current_value >= row.target_value:
            row.status = "completed"
            row.completed_at = moment
            completed_now.append(code)
            award_xp(
                db,
                user_id=user_id,
                source="challenge",
                amount=row.xp_reward,
                idempotency_key=f"challenge:{today_str}:{code}",
                description=f"Hoàn thành thử thách ngày: {spec['title']}",
                meta={"challenge_code": code, "local_date": today_str},
            )
        elif row.current_value > 0:
            row.status = "in_progress"

    return completed_now


def _compute_achievement_metrics(db: Session, user_id: int) -> dict[str, int]:
    """Compute real achievement progress counters from persisted tables."""
    profile = _get_or_create_profile(db, user_id)
    lessons_count = int(
        db.scalar(select(func.count(LessonProgress.lesson_key)).where(LessonProgress.user_id == user_id)) or 0
    )
    vocab_count = int(
        db.scalar(
            select(func.count(WordState.word_id)).where(
                WordState.user_id == user_id, WordState.due_at.is_not(None)
            )
        )
        or 0
    )
    activities = list(db.scalars(select(Activity).where(Activity.user_id == user_id)))
    skills = list(db.scalars(select(SkillAttempt).where(SkillAttempt.user_id == user_id)))

    grammar_passed = sum(1 for a in activities if a.kind == "quiz" and a.total > 0 and a.score * 10 >= a.total * 7)
    listening_passed = sum(
        1 for s in skills if s.skill == "listening" and s.total > 0 and s.score * 10 >= s.total * 7
    )
    reading_passed = sum(
        1 for s in skills if s.skill == "reading" and s.total > 0 and s.score * 10 >= s.total * 7
    )
    perfect_count = sum(
        1 for a in activities if a.kind == "quiz" and a.total > 0 and a.score == a.total
    ) + sum(
        1 for s in skills if s.skill in ("listening", "reading", "writing") and s.total > 0 and s.score == s.total
    )
    valid_xp_events = int(
        db.scalar(
            select(func.count(XPTransaction.id)).where(
                XPTransaction.user_id == user_id,
                XPTransaction.source.in_(
                    ("lesson", "vocabulary", "grammar", "listening", "reading", "writing", "speaking", "placement")
                ),
            )
        )
        or 0
    )

    return {
        "first_step": lessons_count,
        "vocabulary_starter": vocab_count,
        "grammar_explorer": grammar_passed,
        "listening_beginner": listening_passed,
        "reading_beginner": reading_passed,
        "dedicated_learner": profile.longest_streak,
        "perfect_practice": perfect_count,
        "learning_milestone": profile.total_xp,
        "consistent_learner": valid_xp_events,
    }


def evaluate_achievements(db: Session, *, user_id: int) -> list[str]:
    """Unlock all newly earned achievements idempotently and award their XP rewards."""
    ensure_achievement_definitions(db)
    metrics = _compute_achievement_metrics(db, user_id)
    defs = list(db.scalars(select(AchievementDefinition).order_by(AchievementDefinition.sort_order.asc())))
    already = set(
        db.scalars(select(UserAchievement.achievement_code).where(UserAchievement.user_id == user_id))
    )
    unlocked_now: list[str] = []
    moment = now()

    for d in defs:
        if d.code in already:
            continue
        if metrics.get(d.code, 0) >= d.target_value:
            inserted_code = db.execute(
                insert(UserAchievement)
                .values(user_id=user_id, achievement_code=d.code, unlocked_at=moment)
                .on_conflict_do_nothing()
                .returning(UserAchievement.achievement_code)
            ).scalar_one_or_none()
            if inserted_code is not None:
                unlocked_now.append(d.code)
                if d.xp_reward > 0:
                    award_xp(
                        db,
                        user_id=user_id,
                        source="achievement",
                        amount=d.xp_reward,
                        idempotency_key=f"achievement:{d.code}",
                        description=f"Mở khóa huy hiệu: {d.title}",
                        meta={"achievement_code": d.code},
                    )
                create_notification(
                    db,
                    user_id=user_id,
                    notif_type="learning_progress",
                    title=f"Mở khóa huy hiệu: {d.title}!",
                    message=f"{d.description} (+{d.xp_reward} XP).",
                    link="/gamification",
                    dedupe_key=f"achievement_unlock:{d.code}",
                    meta={"achievement_code": d.code, "xp_reward": d.xp_reward},
                )
    return unlocked_now


def record_learning_event(
    db: Session,
    *,
    user_id: int,
    source: str,
    event_ref: str,
    description: str,
    score: int | None = None,
    total: int | None = None,
    now_utc: datetime | None = None,
) -> dict[str, Any]:
    """Safe, fault-isolated gamification hook invoked after a valid backend learning action.

    Uses a nested savepoint so any unexpected gamification failure NEVER disrupts
    or rolls back the primary learning activity.
    """
    passed = True
    if source in ("grammar", "listening", "reading", "writing"):
        passed = bool(total and total > 0 and score is not None and score * 10 >= total * 7)
        if not passed:
            return {"awarded": False, "reason": "not_passed"}

    xp_amount = XP_REWARDS.get(source, 0)
    if xp_amount <= 0:
        return {"awarded": False, "reason": "unknown_source"}

    try:
        with db.begin_nested():
            local_day, tz_name = _user_local_date(db, user_id, now_utc=now_utc)
            if source in ("lesson", "placement"):
                idem_key = f"{source}:{event_ref}"
            else:
                # Anti-farm: at most once per (source, item, local_date)
                idem_key = f"{source}:{event_ref}:{local_day.isoformat()}"

            xp_res = award_xp(
                db,
                user_id=user_id,
                source=source,
                amount=xp_amount,
                idempotency_key=idem_key,
                description=description,
                meta={"ref": event_ref, "local_date": local_day.isoformat(), "timezone": tz_name},
            )
            if not xp_res["awarded"]:
                # Duplicate / already rewarded event: do NOT double-count challenges or streak
                return {"awarded": False, "duplicate": True}

            streak_cur, streak_long = update_streak(db, user_id=user_id, local_day=local_day)
            challenges_done = _advance_daily_challenges(
                db, user_id=user_id, local_day=local_day, source=source, passed=passed
            )
            unlocked = evaluate_achievements(db, user_id=user_id)
            return {
                "awarded": True,
                "xp_gained": xp_amount,
                "leveled_up": xp_res["leveled_up"],
                "streak": streak_cur,
                "longest_streak": streak_long,
                "challenges_completed": challenges_done,
                "achievements_unlocked": unlocked,
            }
    except Exception:
        logger.exception("Gamification hook failed safely for user_id=%s source=%s", user_id, source)
        return {"awarded": False, "error": True}


def get_daily_challenges_view(db: Session, *, user_id: int, now_utc: datetime | None = None) -> dict[str, Any]:
    local_day, tz_name = _user_local_date(db, user_id, now_utc=now_utc)
    tz = ZoneInfo(tz_name)
    starts_at = datetime.combine(local_day, dt_time.min, tzinfo=tz).isoformat()
    ends_at = datetime.combine(local_day, dt_time(23, 59, 59), tzinfo=tz).isoformat()

    rows = {
        r.challenge_code: r
        for r in db.scalars(
            select(DailyChallengeProgress).where(
                DailyChallengeProgress.user_id == user_id,
                DailyChallengeProgress.local_date == local_day.isoformat(),
            )
        )
    }
    items = []
    for spec in DAILY_CHALLENGE_CATALOG:
        row = rows.get(spec["code"])
        cur = row.current_value if row else 0
        status = row.status if row else "not_started"
        items.append({
            "code": spec["code"],
            "title": spec["title"],
            "description": spec["description"],
            "target_value": spec["target_value"],
            "current_value": cur,
            "xp_reward": spec["xp_reward"],
            "status": status,
            "completed_at": row.completed_at if row else None,
            "link": spec["link"],
            "starts_at": starts_at,
            "ends_at": ends_at,
        })
    return {
        "local_date": local_day.isoformat(),
        "timezone": tz_name,
        "starts_at": starts_at,
        "ends_at": ends_at,
        "completed_count": sum(1 for x in items if x["status"] == "completed"),
        "total_count": len(items),
        "items": items,
    }


def get_achievements_view(db: Session, *, user_id: int) -> dict[str, Any]:
    ensure_achievement_definitions(db)
    db.flush()
    defs = list(db.scalars(select(AchievementDefinition).order_by(AchievementDefinition.sort_order.asc())))
    unlocked_map = {
        u.achievement_code: u.unlocked_at
        for u in db.scalars(select(UserAchievement).where(UserAchievement.user_id == user_id))
    }
    metrics = _compute_achievement_metrics(db, user_id)

    items = []
    for d in defs:
        unlocked_at = unlocked_map.get(d.code)
        cur = min(d.target_value, metrics.get(d.code, 0)) if unlocked_at is None else d.target_value
        items.append({
            "code": d.code,
            "title": d.title,
            "description": d.description,
            "category": d.category,
            "target_value": d.target_value,
            "current_value": cur,
            "xp_reward": d.xp_reward,
            "unlocked": unlocked_at is not None,
            "unlocked_at": unlocked_at,
        })
    return {
        "unlocked_count": len(unlocked_map),
        "total_count": len(defs),
        "items": items,
    }


def get_leaderboard_view(
    db: Session,
    *,
    current_user_id: int,
    limit: int = 20,
    offset: int = 0,
) -> dict[str, Any]:
    """Return privacy-safe, paginated leaderboard of opted-in learners (never exposing emails)."""
    total = int(
        db.scalar(
            select(func.count(UserGamification.user_id)).where(UserGamification.leaderboard_visible.is_(True))
        )
        or 0
    )
    rows = db.execute(
        select(
            UserGamification.user_id,
            UserGamification.total_xp,
            UserGamification.level,
            UserGamification.current_streak,
            User.display_name,
            User.avatar_url,
        )
        .join(User, User.id == UserGamification.user_id)
        .where(UserGamification.leaderboard_visible.is_(True))
        .order_by(UserGamification.total_xp.desc(), UserGamification.user_id.asc())
        .offset(offset)
        .limit(limit)
    ).all()

    items = [
        {
            "rank": offset + idx + 1,
            "display_name": r.display_name,
            "avatar_url": r.avatar_url,
            "level": r.level,
            "total_xp": r.total_xp,
            "current_streak": r.current_streak,
            "is_current_user": r.user_id == current_user_id,
        }
        for idx, r in enumerate(rows)
    ]

    me = _get_or_create_profile(db, current_user_id)
    my_rank: int | None = None
    if me.leaderboard_visible:
        ahead = int(
            db.scalar(
                select(func.count(UserGamification.user_id)).where(
                    UserGamification.leaderboard_visible.is_(True),
                    (UserGamification.total_xp > me.total_xp)
                    | (
                        (UserGamification.total_xp == me.total_xp)
                        & (UserGamification.user_id < me.user_id)
                    ),
                )
            )
            or 0
        )
        my_rank = ahead + 1

    return {
        "items": items,
        "total": total,
        "has_more": offset + len(items) < total,
        "current_user_visible": me.leaderboard_visible,
        "current_user_rank": my_rank,
    }
