from collections import Counter
from datetime import timedelta, timezone

from fastapi import APIRouter, Depends, Query
from pydantic import Field
from sqlalchemy import case, func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.api.deps import current_user
from app.db.session import get_db
from app.models.analytics import StudyDay
from app.models.learning import LessonProgress, UserLanguage
from app.models.placement import PlacementAttempt
from app.models.skill import SkillAttempt
from app.models.study import Activity, WordState
from app.models.user import User, now
from app.schemas.user import Strict
from app.services.analytics import recommend, skill_summary, streaks
from app.services.notifications import notify_daily_goal_reached
from app.services.placement import BANKS, estimate

router = APIRouter(prefix="/analytics")
MAX_GAP = 45  # seconds; the client pings every 30
MIN_EVENTS = 5  # needed before reporting a usual study time


class Ping(Strict):
    tz: int = Field(ge=-720, le=840)  # minutes east of UTC


@router.post("/ping")
def ping(data: Ping, user: User = Depends(current_user), db: Session = Depends(get_db)):
    moment = now()
    local_day = (moment + timedelta(minutes=data.tz)).date()
    gap = func.extract("epoch", moment - StudyDay.last_ping)
    # Credit only real elapsed time, computed by the server in one atomic statement
    db.execute(insert(StudyDay).values(user_id=user.id, day=local_day, seconds=0, last_ping=moment)
               .on_conflict_do_update(index_elements=["user_id", "day"], set_={
                   "seconds": StudyDay.seconds + case((gap.between(0, MAX_GAP), func.round(gap)), else_=0),
                   "last_ping": moment}))
    day_row = db.get(StudyDay, (user.id, local_day))
    if day_row and day_row.seconds > 0:
        goal_row = db.scalar(
            select(UserLanguage)
            .where(UserLanguage.user_id == user.id)
            .order_by(UserLanguage.updated_at.desc())
            .limit(1)
        )
        if goal_row and day_row.seconds >= goal_row.daily_minutes * 60:
            notify_daily_goal_reached(
                db, user_id=user.id, daily_minutes=goal_row.daily_minutes, local_day=local_day
            )
    db.commit()
    return {"message": "ok"}


@router.get("")
def analytics(tz: int = Query(0, ge=-720, le=840), user: User = Depends(current_user), db: Session = Depends(get_db)):
    offset = timedelta(minutes=tz)
    today = (now() + offset).date()

    def rows(model, *where):
        return db.scalars(select(model).where(model.user_id == user.id, *where)).all()

    events = []

    def add(at, language, kind, skill, score, total):
        events.append({"at": at, "language": language, "kind": kind, "skill": skill, "score": score, "total": total})

    for a in rows(Activity):
        add(a.created_at, a.language, a.kind, "grammar" if a.kind == "quiz" else "vocabulary", a.score, a.total)
    for s in rows(SkillAttempt):
        # Speaking is self-rated, so it counts as activity but never as accuracy
        add(s.created_at, s.language, s.skill, s.skill, s.score, 0 if s.skill == "speaking" else s.total)
    lessons = rows(LessonProgress)
    for x in lessons:
        add(x.completed_at, x.lesson_key.split("|")[0], "lesson", None, 0, 0)
    placements = []
    for p in rows(PlacementAttempt, PlacementAttempt.finished_at.is_not(None)):
        bank = BANKS[p.language]
        result = estimate(bank, p.answers)
        for skill, v in result["skills"].items():
            add(p.finished_at, p.language, "placement", skill, v["correct"], v["total"])
        level = result["overall"]
        placements.append({"language": p.language, "at": p.finished_at, "level": bank["levels"][level] if level >= 0 else f"<{bank['levels'][0]}",
                           "correct": sum(a["ok"] for a in p.answers), "total": len(p.answers)})

    study = {d.day: d.seconds for d in rows(StudyDay)}
    local_tz = timezone(offset)
    local = [e["at"].astimezone(local_tz) for e in events]
    per_day = Counter(t.date() for t in local)
    active = set(per_day) | {d for d, s in study.items() if s >= 60}
    current, longest = streaks(active, today)
    from app.services.vocabulary import get_unified_vocab_metrics_for_user

    vocab_metrics = get_unified_vocab_metrics_for_user(db, user.id)
    goal_row = db.scalar(select(UserLanguage).where(UserLanguage.user_id == user.id).order_by(UserLanguage.updated_at.desc()).limit(1))
    goal = goal_row and {k: getattr(goal_row, k) for k in ("language", "daily_minutes", "goal")}
    skills = skill_summary(events)
    total = sum(e["total"] for e in events)
    periods = Counter("morning" if 5 <= t.hour < 12 else "afternoon" if t.hour < 18 and t.hour >= 12 else "evening" for t in local)
    minutes_today = study.get(today, 0) // 60
    due = vocab_metrics["due_words"]
    languages = sorted({e["language"] for e in events})
    return {
        "total_minutes": sum(study.values()) // 60, "minutes_today": minutes_today, "goal": goal,
        "streak": current, "longest_streak": longest, "lessons": len(lessons), "words": vocab_metrics["tracked_words"],
        "accuracy": round(100 * sum(e["score"] for e in events if e["total"]) / total) if total else None,
        "daily": [{"day": d, "minutes": study.get(d, 0) // 60, "activities": per_day[d]}
                  for d in (today - timedelta(days=n) for n in range(27, -1, -1))],
        "skills": skills,
        "languages": [{"language": c, "activities": sum(e["language"] == c for e in events),
                       "skills": skill_summary([e for e in events if e["language"] == c])} for c in languages],
        "placements": sorted(placements, key=lambda p: p["at"], reverse=True),
        "usual_time": periods.most_common(1)[0][0] if len(events) >= MIN_EVENTS else None,
        "history": [{k: e[k] for k in ("at", "language", "kind", "skill", "score", "total")}
                    for e in sorted(events, key=lambda e: e["at"], reverse=True) if e["kind"] != "placement"][:15],
        "recommendations": recommend(skills, due, minutes_today, goal, {p["language"] for p in placements}),
    }

