"""Authenticated recommendation API endpoints."""

from collections import Counter
from datetime import timedelta, timezone

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import current_user
from app.db.session import get_db
from app.models.analytics import StudyDay
from app.models.learning import LessonProgress, UserLanguage
from app.models.placement import PlacementAttempt
from app.models.skill import Draft, SkillAttempt
from app.models.study import Activity, WordState
from app.models.user import User, now
from app.services.analytics import streaks
from app.services.catalog import LANGUAGES
from app.services.placement import BANKS, estimate
from app.services.recommendations import LanguageProfile, build_recommendations

router = APIRouter(prefix="/recommendations")
MIN_EVENTS_FOR_USUAL_TIME = 5


@router.get("")
def get_recommendations(
    language: str | None = Query(None, max_length=8),
    tz: int = Query(0, ge=-720, le=840),
    limit: int = Query(6, ge=1, le=20),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
):
    """Return personalized, rule-based recommendations strictly scoped to the authenticated user."""
    moment = now()
    offset = timedelta(minutes=tz)
    today = (moment + offset).date()

    enrolled_rows = list(
        db.scalars(
            select(UserLanguage)
            .where(UserLanguage.user_id == user.id)
            .order_by(UserLanguage.updated_at.desc())
        )
    )
    enrolled_languages = [
        {
            "language": r.language,
            "name": LANGUAGES.get(r.language, (r.language.upper(), {}))[0],
            "framework": r.framework,
            "level": r.level,
        }
        for r in enrolled_rows
    ]

    study_rows = list(db.scalars(select(StudyDay).where(StudyDay.user_id == user.id)))
    study_by_day = {d.day: d.seconds for d in study_rows}
    minutes_today = study_by_day.get(today, 0) // 60

    if not enrolled_rows:
        if language is not None:
            raise HTTPException(404, "Bạn chưa chọn ngôn ngữ này.")
        active_days = {d for d, secs in study_by_day.items() if secs >= 60}
        current_streak, _ = streaks(active_days, today)
        return build_recommendations(
            None,
            enrolled_languages=[],
            limit=limit,
            minutes_today=minutes_today,
            streak=current_streak,
            usual_time=None,
        )

    if language is not None:
        target_row = next((r for r in enrolled_rows if r.language == language), None)
        if not target_row:
            raise HTTPException(404, "Bạn chưa chọn ngôn ngữ này.")
    else:
        target_row = enrolled_rows[0]

    lang = target_row.language

    # Fetch language-scoped signals with targeted queries (no N+1, strict user_id isolation)
    lesson_rows = list(
        db.execute(
            select(LessonProgress.lesson_key, LessonProgress.completed_at).where(
                LessonProgress.user_id == user.id,
                LessonProgress.lesson_key.like(f"{lang}|%"),
            )
        ).all()
    )
    lesson_keys_done = {row[0] for row in lesson_rows}
    word_rows = list(
        db.scalars(
            select(WordState).where(
                WordState.user_id == user.id,
                WordState.word_id.like(f"{lang}:%"),
            )
        )
    )
    activity_rows = list(
        db.scalars(
            select(Activity).where(
                Activity.user_id == user.id,
                Activity.language == lang,
            )
        )
    )
    skill_rows = list(
        db.scalars(
            select(SkillAttempt).where(
                SkillAttempt.user_id == user.id,
                SkillAttempt.language == lang,
            )
        )
    )
    draft_rows = list(
        db.scalars(
            select(Draft).where(
                Draft.user_id == user.id,
                Draft.item.like(f"{lang}:%"),
            )
        )
    )
    placement_rows = list(
        db.scalars(
            select(PlacementAttempt).where(
                PlacementAttempt.user_id == user.id,
                PlacementAttempt.language == lang,
            )
        )
    )

    finished_placements = []
    has_open_placement = False
    open_placement_answered = 0
    event_timestamps = []

    for p in placement_rows:
        if p.finished_at is None:
            has_open_placement = True
            open_placement_answered = len(p.answers or [])
        elif p.language in BANKS:
            bank = BANKS[p.language]
            est = estimate(bank, p.answers or [])
            finished_placements.append({
                "finished_at": p.finished_at,
                "overall": est["overall"],
                "skills": est["skills"],
            })
            event_timestamps.append(p.finished_at)

    for _, completed_at in lesson_rows:
        event_timestamps.append(completed_at)
    for a in activity_rows:
        event_timestamps.append(a.created_at)
    for s in skill_rows:
        event_timestamps.append(s.created_at)

    local_tz = timezone(offset)
    local_times = [
        (ts.replace(tzinfo=timezone.utc) if ts.tzinfo is None else ts).astimezone(local_tz)
        for ts in event_timestamps
    ]
    active_days = {t.date() for t in local_times} | {d for d, secs in study_by_day.items() if secs >= 60}
    current_streak, _ = streaks(active_days, today)

    periods = Counter(
        "morning" if 5 <= t.hour < 12 else "afternoon" if 12 <= t.hour < 18 else "evening"
        for t in local_times
    )
    usual_time = periods.most_common(1)[0][0] if len(local_times) >= MIN_EVENTS_FOR_USUAL_TIME else None

    from sqlalchemy import func, inspect as sa_inspect
    from app.models.vocabulary import VocabularyEntry
    from app.services.vocabulary import get_unified_vocab_metrics_for_user

    unified_metrics = get_unified_vocab_metrics_for_user(db, user.id, language=lang, now_utc=moment)
    unified_vocab_total = 0
    bind = db.get_bind()
    if bind is not None and sa_inspect(bind).has_table("vocabulary_entries"):
        unified_vocab_total = int(
            db.scalar(
                select(func.count(VocabularyEntry.id)).where(
                    VocabularyEntry.language_code == lang,
                    VocabularyEntry.status == "published",
                )
            )
            or 0
        )

    profile = LanguageProfile(
        language=lang,
        framework=target_row.framework,
        level=target_row.level,
        daily_minutes=target_row.daily_minutes,
        goal=target_row.goal or "",
        now_at=moment,
        minutes_today=minutes_today,
        streak=current_streak,
        usual_time=usual_time,
        completed_lessons=lesson_keys_done,
        word_states=[
            {"word_id": w.word_id, "box": w.box, "due_at": w.due_at, "favorite": w.favorite}
            for w in word_rows
        ],
        unified_vocab_total=unified_vocab_total,
        unified_vocab_due=unified_metrics["due_words"],
        unified_vocab_tracked=unified_metrics["tracked_words"],
        unified_vocab_favorites=unified_metrics["favorite_words"],
        activities=[
            {
                "kind": a.kind,
                "ref": a.ref,
                "score": a.score,
                "total": a.total,
                "created_at": a.created_at,
            }
            for a in activity_rows
        ],
        skill_attempts=[
            {
                "level": s.level,
                "skill": s.skill,
                "item": s.item,
                "score": s.score,
                "total": s.total,
                "text": s.text,
                "created_at": s.created_at,
            }
            for s in skill_rows
        ],
        writing_drafts={d.item: d.text for d in draft_rows},
        placements=finished_placements,
        has_open_placement=has_open_placement,
        open_placement_answered=open_placement_answered,
    )

    return build_recommendations(
        profile,
        enrolled_languages=enrolled_languages,
        limit=limit,
        minutes_today=minutes_today,
        streak=current_streak,
        usual_time=usual_time,
    )
