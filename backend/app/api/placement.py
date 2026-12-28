import random

from fastapi import APIRouter, Depends, HTTPException
from pydantic import Field
from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.api.deps import current_user
from app.db.session import get_db
from app.models.placement import PlacementAttempt as Attempt
from app.models.user import User, now
from app.schemas.user import Strict
from app.services.gamification import record_learning_event
from app.services.placement import BANKS, PER_SKILL, SKILLS, estimate, next_question

router = APIRouter(prefix="/placement", dependencies=[Depends(current_user)])


class Choice(Strict):
    question: str = Field(max_length=20)
    choice: str = Field(max_length=200)


def view(row: Attempt) -> dict:
    bank = BANKS[row.language]
    out = {"id": row.id, "language": row.language, "framework": bank["framework"], "levels": bank["levels"],
           "answered": len(row.answers), "total": len(SKILLS) * PER_SKILL, "created_at": row.created_at,
           "question": None, "result": None}
    if row.current:
        x = bank["questions"][row.current]
        # Thứ tự lựa chọn cố định theo lượt thi, không lộ đáp án
        options = random.Random(f"{row.id}{row.current}").sample(x["options"], 3)
        out["question"] = {"id": row.current, "skill": x["skill"], "prompt": x["prompt"], "audio": x["audio"], "options": options}
    if row.finished_at:
        review = [{"prompt": x["prompt"], "audio": x["audio"], "choice": a["choice"], "answer": x["options"][0], "correct": a["ok"], "why": x["why"]}
                  for a in row.answers if (x := bank["questions"].get(a["q"]))]
        out["result"] = {**estimate(bank, row.answers), "review": review}
    return out


def owned(db: Session, user: User, attempt_id: int, lock: bool = False) -> Attempt:
    query = select(Attempt).where(Attempt.id == attempt_id, Attempt.user_id == user.id)
    row = db.scalar(query.with_for_update() if lock else query)
    if not row:
        raise HTTPException(404, "Không tìm thấy bài kiểm tra.")
    return row


@router.get("")
def overview(user: User = Depends(current_user), db: Session = Depends(get_db)):
    rows = db.scalars(select(Attempt).where(Attempt.user_id == user.id).order_by(Attempt.id.desc()).limit(20))
    history = [{k: v for k, v in view(r).items() if k != "question"} for r in rows]
    return {"languages": list(BANKS), "history": history}


@router.post("/{language}/start")
def start(language: str, user: User = Depends(current_user), db: Session = Depends(get_db)):
    if language not in BANKS:
        raise HTTPException(404, "Chưa có bài kiểm tra cho ngôn ngữ này.")
    # Chỉ một bài dang dở mỗi ngôn ngữ: gọi lại sẽ làm tiếp
    db.execute(insert(Attempt).values(user_id=user.id, language=language, answers=[], current=next_question(BANKS[language], []))
               .on_conflict_do_nothing())
    db.commit()
    return view(db.scalar(select(Attempt).where(
        Attempt.user_id == user.id, Attempt.language == language, Attempt.finished_at.is_(None))))


@router.get("/attempts/{attempt_id}")
def get(attempt_id: int, user: User = Depends(current_user), db: Session = Depends(get_db)):
    return view(owned(db, user, attempt_id))


@router.post("/attempts/{attempt_id}/answer")
def answer(attempt_id: int, data: Choice, user: User = Depends(current_user), db: Session = Depends(get_db)):
    row = owned(db, user, attempt_id, lock=True)
    if row.current != data.question:
        raise HTTPException(409, "Câu này đã được trả lời.")
    bank = BANKS[row.language]
    options = bank["questions"][row.current]["options"]
    if data.choice not in options:
        raise HTTPException(422, "Lựa chọn không hợp lệ.")
    row.answers = [*row.answers, {"q": row.current, "choice": data.choice, "ok": data.choice == options[0]}]
    row.current = next_question(bank, row.answers)
    row.finished_at = None if row.current else now()
    if row.finished_at is not None:
        record_learning_event(
            db,
            user_id=user.id,
            source="placement",
            event_ref=str(row.id),
            description=f"Hoàn thành bài kiểm tra xếp lớp ({row.language.upper()})",
        )
    db.commit()
    return view(row)
