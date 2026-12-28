from fastapi import APIRouter, Depends, HTTPException
from pydantic import Field
from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.api.deps import current_user
from app.db.session import get_db
from app.models.learning import LessonProgress, UserLanguage
from app.models.user import User, now
from app.schemas.user import Strict
from app.services.catalog import LANGUAGES, LESSONS, TOPICS, UNITS, lesson_keys
from app.services.gamification import record_learning_event
from app.services.notifications import notify_lesson_completed

router = APIRouter(dependencies=[Depends(current_user)])


class Choice(Strict):
    framework: str
    level: str
    daily_minutes: int = Field(ge=5, le=180)
    goal: str = Field(default="", max_length=200)


class Done(Strict):
    lesson_key: str = Field(max_length=100)


def enrolled(db: Session, user: User, language: str) -> UserLanguage:
    row = db.get(UserLanguage, (user.id, language))
    if not row:
        raise HTTPException(404, "Bạn chưa chọn ngôn ngữ này.")
    return row


def completed(db: Session, user: User) -> set[str]:
    return set(db.scalars(select(LessonProgress.lesson_key).where(LessonProgress.user_id == user.id)))


@router.get("/languages")
def languages():
    return [{"code": c, "name": n, "frameworks": f} for c, (n, f) in LANGUAGES.items()]


@router.get("/learning")
def mine(user: User = Depends(current_user), db: Session = Depends(get_db)):
    rows = db.scalars(select(UserLanguage).where(UserLanguage.user_id == user.id).order_by(UserLanguage.updated_at.desc()))
    return [{k: getattr(r, k) for k in ("language", "framework", "level", "daily_minutes", "goal")} for r in rows]


@router.put("/learning/{language}")
def choose(language: str, data: Choice, user: User = Depends(current_user), db: Session = Depends(get_db)):
    if language not in LANGUAGES or data.level not in LANGUAGES[language][1].get(data.framework, []):
        raise HTTPException(422, "Ngôn ngữ hoặc trình độ không hợp lệ.")
    values = {**data.model_dump(), "updated_at": now()}
    db.execute(insert(UserLanguage).values(user_id=user.id, language=language, **values)
               .on_conflict_do_update(index_elements=["user_id", "language"], set_=values))
    db.commit()
    return {"message": "Đã lưu lộ trình."}


@router.get("/learning/{language}/path")
def path(language: str, user: User = Depends(current_user), db: Session = Depends(get_db)):
    row, done = enrolled(db, user, language), completed(db, user)
    lessons, open_next = [], True
    for key in lesson_keys(language, row.framework, row.level):
        topic, unit, kind = key.split("|")[3:]
        status = "done" if key in done else "open" if open_next else "locked"
        open_next = open_next and key in done
        lessons.append({"key": key, "topic": TOPICS[topic], "unit": UNITS[unit], "title": LESSONS[kind], "status": status})
    return {"level": row.level, "completed": sum(x["status"] == "done" for x in lessons), "total": len(lessons), "lessons": lessons}


@router.post("/learning/{language}/complete")
def complete(language: str, data: Done, user: User = Depends(current_user), db: Session = Depends(get_db)):
    row, done = enrolled(db, user, language), completed(db, user)
    keys = lesson_keys(language, row.framework, row.level)
    if data.lesson_key not in keys:
        raise HTTPException(404, "Bài học không thuộc lộ trình hiện tại.")
    if any(k not in done for k in keys[:keys.index(data.lesson_key)]):
        raise HTTPException(409, "Hãy hoàn thành các bài trước.")
    inserted = db.execute(
        insert(LessonProgress)
        .values(user_id=user.id, lesson_key=data.lesson_key)
        .on_conflict_do_nothing()
        .returning(LessonProgress.lesson_key)
    ).scalar_one_or_none()
    if inserted is not None:
        topic_id, unit_id, kind = data.lesson_key.split("|")[3:]
        lesson_title = f"{TOPICS[topic_id]} · {UNITS[unit_id]} · {LESSONS[kind]}"
        notify_lesson_completed(
            db,
            user_id=user.id,
            language=language,
            level=row.level,
            lesson_key=data.lesson_key,
            lesson_title=lesson_title,
            completed_count=len(done) + 1,
            total_count=len(keys),
        )
        record_learning_event(
            db,
            user_id=user.id,
            source="lesson",
            event_ref=data.lesson_key,
            description=f"Hoàn thành bài học: {lesson_title}",
        )
    db.commit()
    return {"message": "Đã hoàn thành bài."}
