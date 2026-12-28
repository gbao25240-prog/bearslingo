from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import Field
from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.api.deps import current_user
from app.api.learning import enrolled
from app.api.study import Answers, normalize
from app.db.session import get_db
from app.models.skill import Draft, SkillAttempt
from app.models.user import User
from app.schemas.user import Strict
from app.services.gamification import record_learning_event
from app.services.notifications import notify_practice_completed
from app.services.skills import SKILLS

router = APIRouter(prefix="/skills")


class Spoken(Strict):
    item: str
    rating: int = Field(ge=1, le=3)


class Essay(Strict):
    text: str = Field(min_length=1, max_length=3000)


def context(db: Session, user: User, language: str):
    level = enrolled(db, user, language)
    return level.level, SKILLS.get((language, level.framework, level.level))


def find(data, skill: str, item_id: str):
    found = next((x for x in (data or {}).get(skill, []) if x["id"] == item_id), None)
    if not found:
        raise HTTPException(404, "Không có bài này ở trình độ của bạn.")
    return found


def record(db: Session, user: User, **values):
    db.add(SkillAttempt(user_id=user.id, **values))
    db.commit()


@router.get("/progress")
def progress(user: User = Depends(current_user), db: Session = Depends(get_db)):
    rows = db.scalars(select(SkillAttempt).where(SkillAttempt.user_id == user.id).order_by(SkillAttempt.id.desc())).all()
    groups: dict = {}
    for r in rows:
        groups.setdefault((r.language, r.level, r.skill), []).append(r)
    return [{"language": k[0], "level": k[1], "skill": k[2], "attempts": len(v),
             "average": round(100 * sum(x.score for x in v) / sum(x.total for x in v)),
             "history": [{f: getattr(x, f) for f in ("id", "item", "score", "total", "text", "created_at")} for x in v[:5]]}
            for k, v in groups.items()]


@router.get("/{language}")
def exercises(language: str, user: User = Depends(current_user), db: Session = Depends(get_db)):
    _, data = context(db, user, language)
    if not data:
        return None

    def public(x):
        return {**x, "questions": [{k: v for k, v in q.items() if k not in ("answer", "why")} for q in x["questions"]]}

    drafts = {d.item: d.text for d in db.scalars(select(Draft).where(Draft.user_id == user.id))}
    return {"listening": [public(x) for x in data["listening"]], "reading": [public(x) for x in data["reading"]],
            "writing": [{**x, "draft": drafts.get(f"{language}:{x['id']}", "")} for x in data["writing"]]}


@router.post("/{language}/speaking")
def speaking(language: str, data: Spoken, user: User = Depends(current_user), db: Session = Depends(get_db)):
    level, content = context(db, user, language)
    ex = find(content, "listening", data.item)
    # Điểm do người học tự đánh giá, không phải chấm phát âm
    db.add(SkillAttempt(user_id=user.id, language=language, level=level, skill="speaking", item=data.item, score=data.rating, total=3))
    record_learning_event(
        db,
        user_id=user.id,
        source="speaking",
        event_ref=f"{language}:{data.item}",
        description=f"Luyện nói: {ex['title']}",
    )
    db.commit()
    return {"message": "Đã lưu lượt luyện nói."}


@router.put("/{language}/writing/{item_id}/draft")
def draft(language: str, item_id: str, data: Essay, user: User = Depends(current_user), db: Session = Depends(get_db)):
    find(context(db, user, language)[1], "writing", item_id)
    db.execute(insert(Draft).values(user_id=user.id, item=f"{language}:{item_id}", text=data.text)
               .on_conflict_do_update(index_elements=["user_id", "item"], set_={"text": data.text}))
    db.commit()
    return {"message": "Đã lưu bản nháp."}


@router.post("/{language}/writing/{item_id}")
def write(language: str, item_id: str, data: Essay, user: User = Depends(current_user), db: Session = Depends(get_db)):
    level, content = context(db, user, language)
    task = find(content, "writing", item_id)
    text = data.text.strip()
    length = len(text.split()) if language == "en" else sum(c.isalnum() for c in text)
    checks = [{"name": f"Đủ độ dài ({length}/{task['minimum']})", "ok": length >= task["minimum"]},
              *({"name": f"Có dùng “{w}”", "ok": w in text.lower()} for w in task["required"]),
              {"name": "Kết thúc bằng dấu câu", "ok": text.endswith((".", "!", "?", "。", "！", "？"))}]
    score = sum(c["ok"] for c in checks)
    db.add(SkillAttempt(user_id=user.id, language=language, level=level, skill="writing", item=item_id, score=score, total=len(checks), text=text))
    notify_practice_completed(
        db,
        user_id=user.id,
        language=language,
        kind="writing",
        item_label=f"Viết ({task['kind']})",
        score=score,
        total=len(checks),
    )
    record_learning_event(
        db,
        user_id=user.id,
        source="writing",
        event_ref=f"{language}:{item_id}",
        description=f"Hoàn thành bài viết ({task['kind']})",
        score=score,
        total=len(checks),
    )
    db.commit()
    return {"score": score, "total": len(checks), "checks": checks}


@router.post("/{language}/{skill}/{item_id}")
def answer(language: str, skill: Literal["listening", "reading"], item_id: str, data: Answers,
           user: User = Depends(current_user), db: Session = Depends(get_db)):
    level, content = context(db, user, language)
    exercise = find(content, skill, item_id)
    questions = exercise["questions"]
    if len(data.answers) != len(questions):
        raise HTTPException(422, "Số câu trả lời không khớp.")
    results = []
    for q, given in zip(questions, data.answers):
        accepted = q["answer"] if isinstance(q["answer"], list) else [q["answer"]]
        results.append({"correct": normalize(given) in map(normalize, accepted), "answer": accepted[0], "why": q["why"]})
    score = sum(r["correct"] for r in results)
    skill_vi = "Nghe" if skill == "listening" else "Đọc"
    db.add(SkillAttempt(user_id=user.id, language=language, level=level, skill=skill, item=item_id, score=score, total=len(results)))
    notify_practice_completed(
        db,
        user_id=user.id,
        language=language,
        kind=skill,
        item_label=f"{skill_vi}: {exercise['title']}",
        score=score,
        total=len(results),
    )
    record_learning_event(
        db,
        user_id=user.id,
        source=skill,
        event_ref=f"{language}:{item_id}",
        description=f"Hoàn thành bài {skill_vi.lower()}: {exercise['title']}",
        score=score,
        total=len(results),
    )
    db.commit()
    return {"score": score, "total": len(results), "results": results}
