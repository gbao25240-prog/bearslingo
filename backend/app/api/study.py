import random
from datetime import timedelta
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import Field
from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session

from app.api.deps import current_user
from app.api.learning import enrolled
from app.db.session import get_db
from app.models.study import Activity, WordState
from app.models.user import User, now
from app.schemas.user import Strict
from app.services.content import COURSES, WORDS
from app.services.gamification import record_learning_event
from app.services.notifications import notify_practice_completed

router = APIRouter(prefix="/study")
DAYS = [0, 1, 3, 7, 14, 30]
FIELDS = ("word", "reading", "pos", "meaning", "example", "example_vi", "note")


class Rating(Strict):
    rating: Literal["again", "hard", "good", "easy"]


class Favorite(Strict):
    favorite: bool


class Answers(Strict):
    answers: list[str] = Field(max_length=20)


def course(db: Session, user: User, language: str):
    row = enrolled(db, user, language)
    return COURSES.get((language, row.framework, row.level))


def states(db: Session, user: User) -> dict[str, WordState]:
    return {s.word_id: s for s in db.scalars(select(WordState).where(WordState.user_id == user.id))}


def word_state(db: Session, user: User, word_id: str) -> WordState:
    key = WORDS.get(word_id)
    if not key or course(db, user, key[0]) is not COURSES[key]:
        raise HTTPException(404, "Từ không thuộc trình độ bạn đang học.")
    db.execute(insert(WordState).values(user_id=user.id, word_id=word_id).on_conflict_do_nothing())
    return db.get(WordState, (user.id, word_id), with_for_update=True)


@router.get("/progress")
def progress(user: User = Depends(current_user), db: Session = Depends(get_db)):
    from app.services.vocabulary import get_unified_vocab_metrics_for_user

    metrics = get_unified_vocab_metrics_for_user(db, user.id)
    by_lang = metrics["by_language"]
    logs = list(db.scalars(select(Activity).where(Activity.user_id == user.id).order_by(Activity.id.desc())))
    languages = sorted(set(by_lang.keys()) | {a.language for a in logs})
    return {
        "languages": [{
            "language": c,
            "words": by_lang.get(c, {}).get("tracked", 0),
            "grammar": len({a.ref for a in logs if a.language == c and a.kind == "quiz" and a.score * 10 >= a.total * 7}),
        } for c in languages],
        "history": [{k: getattr(a, k) for k in ("id", "language", "kind", "ref", "score", "total", "created_at")} for a in logs[:20]],
    }


@router.get("/{language}")
def overview(language: str, user: User = Depends(current_user), db: Session = Depends(get_db)):
    data = course(db, user, language)
    if not data:
        return {"topic": None, "words": [], "grammar": None}
    mine = states(db, user)
    words = []
    for values in data["words"]:
        word_id = f"{language}:{values[0]}"
        state = mine.get(word_id)
        words.append({"id": word_id, **dict(zip(FIELDS, values)), "favorite": bool(state and state.favorite),
                      "due": not state or not state.due_at or state.due_at <= now()})
    grammar = data["grammar"]
    passed = db.scalar(select(Activity.id).where(
        Activity.user_id == user.id, Activity.language == language, Activity.ref == grammar["title"],
        Activity.kind == "quiz", Activity.score * 10 >= Activity.total * 7).limit(1))
    questions = []
    for x in grammar["questions"]:
        options = random.sample(x["options"], len(x["options"]))
        item = {"type": x["type"], "prompt": x["prompt"], "options": options}
        if x["type"] == "match":
            item["targets"] = random.sample(x["answer"], len(x["answer"]))
            item["options"] = x["options"]
        questions.append(item)
    return {"topic": data["topic"], "words": words,
            "grammar": {**{k: grammar[k] for k in ("title", "explain", "examples")}, "questions": questions, "completed": bool(passed)}}


@router.post("/words/{word_id}/review")
def review(word_id: str, data: Rating, user: User = Depends(current_user), db: Session = Depends(get_db)):
    state = word_state(db, user, word_id)
    step = {"again": -5, "hard": 0, "good": 1, "easy": 2}[data.rating]
    state.box = max(0, min(5, state.box + step))
    wait = timedelta(minutes=10) if data.rating == "again" else timedelta(days=max(1, DAYS[state.box]))
    state.due_at = now() + wait
    db.add(Activity(user_id=user.id, language=word_id.split(":")[0], kind="review", ref=word_id,
                    score=int(data.rating != "again"), total=1))
    record_learning_event(
        db,
        user_id=user.id,
        source="vocabulary",
        event_ref=word_id,
        description=f"Ôn tập từ vựng: {word_id.split(':', 1)[1]}",
    )
    # Mirror legacy review into unified user_vocabulary_states when canonical entry exists
    try:
        from app.models.vocabulary import UserVocabularyState, VocabularyEntry
        from app.services.vocabulary import apply_srs_review

        entry = db.scalar(select(VocabularyEntry).where(VocabularyEntry.legacy_word_id == word_id))
        if entry is not None:
            db.execute(
                insert(UserVocabularyState)
                .values(user_id=user.id, vocabulary_id=entry.id)
                .on_conflict_do_nothing(index_elements=["user_id", "vocabulary_id"])
            )
            ust = db.get(UserVocabularyState, (user.id, entry.id), with_for_update=True)
            if ust is not None:
                apply_srs_review(ust, data.rating)
    except Exception:
        pass
    db.commit()
    return {"due_at": state.due_at}


@router.put("/words/{word_id}/favorite")
def favorite(word_id: str, data: Favorite, user: User = Depends(current_user), db: Session = Depends(get_db)):
    word_state(db, user, word_id).favorite = data.favorite
    try:
        from app.models.vocabulary import UserVocabularyState, VocabularyEntry

        entry = db.scalar(select(VocabularyEntry).where(VocabularyEntry.legacy_word_id == word_id))
        if entry is not None:
            db.execute(
                insert(UserVocabularyState)
                .values(user_id=user.id, vocabulary_id=entry.id, is_favorite=data.favorite)
                .on_conflict_do_nothing(index_elements=["user_id", "vocabulary_id"])
            )
            ust = db.get(UserVocabularyState, (user.id, entry.id), with_for_update=True)
            if ust is not None:
                ust.is_favorite = data.favorite
                ust.updated_at = now()
    except Exception:
        pass
    db.commit()
    return {"message": "Đã lưu."}


def normalize(text: str) -> str:
    return " ".join(text.lower().split()).rstrip(".。!！ ")


@router.post("/{language}/quiz")
def submit(language: str, data: Answers, user: User = Depends(current_user), db: Session = Depends(get_db)):
    found = course(db, user, language)
    if not found:
        raise HTTPException(404, "Chưa có bài cho trình độ này.")
    questions = found["grammar"]["questions"]
    if len(data.answers) != len(questions):
        raise HTTPException(422, "Số câu trả lời không khớp.")
    results = []
    for x, given in zip(questions, data.answers):
        accepted = x["answer"] if isinstance(x["answer"], list) else [x["answer"]]
        if x["type"] == "match":
            accepted = ["|".join(x["answer"])]
        results.append({"correct": normalize(given) in map(normalize, accepted), "answer": accepted[0], "why": x["why"]})
    score = sum(r["correct"] for r in results)
    db.add(Activity(user_id=user.id, language=language, kind="quiz", ref=found["grammar"]["title"], score=score, total=len(questions)))
    notify_practice_completed(
        db,
        user_id=user.id,
        language=language,
        kind="quiz",
        item_label=f"Ngữ pháp: {found['grammar']['title']}",
        score=score,
        total=len(questions),
    )
    record_learning_event(
        db,
        user_id=user.id,
        source="grammar",
        event_ref=f"{language}:{found['grammar']['title']}",
        description=f"Hoàn thành quiz ngữ pháp: {found['grammar']['title']}",
        score=score,
        total=len(questions),
    )
    db.commit()
    return {"score": score, "total": len(questions), "results": results}
