"""Services for BEARLINGO Part 29 – Listening & Pronunciation Engine, Audio Asset Registry & Honest STT Comparison."""

from __future__ import annotations

from collections import defaultdict
from difflib import SequenceMatcher
import re
from typing import Any
import unicodedata

from fastapi import HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.curriculum import Curriculum, CurriculumLesson, CurriculumModule, CurriculumUnit, Language, ProficiencyLevel
from app.models.listening import (
    AUDIO_QUALITY_STATUSES,
    AUDIO_SOURCE_TYPES,
    AudioAsset,
    ListeningActivity,
    PronunciationItem,
    UserListeningAttempt,
    UserPronunciationAttempt,
)
from app.models.user import now
from app.services.gamification import record_learning_event
from app.services.notifications import notify_practice_completed

SPEECH_LANG_MAP: dict[str, str] = {
    "en": "en-US",
    "zh": "zh-CN",
    "ja": "ja-JP",
    "ko": "ko-KR",
    "fr": "fr-FR",
    "de": "de-DE",
    "es": "es-ES",
}

AUDIO_SOURCE_LABELS: dict[str, str] = {
    "native_recorded": "Âm thanh bản xứ thu âm",
    "licensed_external": "Âm thanh bên thứ ba có bản quyền",
    "browser_tts": "Tổng hợp giọng nói trình duyệt (Web Speech TTS)",
    "text_only": "Chỉ văn bản / Transcript (không có âm thanh)",
}

STT_DISCLAIMER_VI = (
    "Kết quả này dựa trên so khớp văn bản từ nhận diện giọng nói trình duyệt (Speech-to-Text), "
    "KHÔNG phải chấm điểm ngữ âm chuẩn âm vị (phoneme-level). Độ chính xác phụ thuộc vào trình duyệt, "
    "micro, tiếng ồn nền và gói ngôn ngữ của thiết bị."
)

_PLACEHOLDER_HOST_RE = re.compile(r"^https://(example\.com|example\.org|localhost|127\.0\.0\.1|placeholder\.)", re.IGNORECASE)
_PUNCT_RE = re.compile(r"[^\w\s\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]", re.UNICODE)
_CJK_RE = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]")


def validate_audio_asset_payload(data: dict[str, Any]) -> None:
    """Enforce strict truthfulness and security on audio asset metadata."""
    source_type = (data.get("source_type") or "").strip()
    if source_type not in AUDIO_SOURCE_TYPES:
        raise HTTPException(422, f"source_type không hợp lệ: {source_type}")

    quality = (data.get("quality_status") or "").strip()
    if quality not in AUDIO_QUALITY_STATUSES:
        raise HTTPException(422, f"quality_status không hợp lệ: {quality}")

    audio_url = (data.get("audio_url") or "").strip() or None
    license_info = (data.get("license_info") or "").strip()
    transcript = (data.get("transcript") or "").strip()

    if not transcript:
        raise HTTPException(422, "Audio asset phải có transcript không rỗng.")

    if source_type in ("native_recorded", "licensed_external"):
        if not audio_url or not audio_url.startswith("https://"):
            raise HTTPException(422, "Nguồn âm thanh thu âm/bản quyền phải có audio_url hợp lệ bắt đầu bằng https://.")
        if _PLACEHOLDER_HOST_RE.match(audio_url):
            raise HTTPException(422, "Không chấp nhận URL âm thanh giả lập hoặc placeholder.")
        if not license_info:
            raise HTTPException(422, "Nguồn âm thanh thu âm/bản quyền phải khai báo rõ license_info / quyền sử dụng.")
    else:
        if audio_url is not None:
            raise HTTPException(422, f"Nguồn '{source_type}' không được gắn audio_url giả.")


def serialize_audio_asset(
    asset: AudioAsset | None,
    *,
    include_transcript: bool = False,
) -> dict[str, Any] | None:
    if asset is None:
        return None
    meta = dict(asset.metadata_json or {})
    return {
        "id": asset.id,
        "asset_key": asset.asset_key,
        "language_code": asset.language_code,
        "source_type": asset.source_type,
        "source_label": AUDIO_SOURCE_LABELS.get(asset.source_type, asset.source_type),
        "is_native_audio": asset.source_type == "native_recorded",
        "provider": asset.provider,
        "audio_url": asset.audio_url if asset.source_type in ("native_recorded", "licensed_external") else None,
        "voice_name": asset.voice_name,
        "accent": asset.accent,
        "speech_lang": meta.get("speech_lang") or SPEECH_LANG_MAP.get(asset.language_code, "en-US"),
        "duration_seconds": asset.duration_seconds,
        "license_info": asset.license_info,
        "quality_status": asset.quality_status,
        "transcript": asset.transcript if include_transcript else None,
        "transcript_translation": asset.transcript_translation if include_transcript else None,
    }


def normalize_answer_text(text: str) -> str:
    cleaned = unicodedata.normalize("NFC", (text or "")).strip().lower()
    cleaned = _PUNCT_RE.sub(" ", cleaned)
    return " ".join(cleaned.split())


def tokenize_for_stt_comparison(text: str, language_code: str) -> list[str]:
    """Tokenize speech text cleanly: character-level for CJK (zh/ja), word-level for Latin/Hangul."""
    norm = normalize_answer_text(text)
    if not norm:
        return []
    if language_code in ("zh", "ja") or _CJK_RE.search(norm):
        return [ch for ch in norm if not ch.isspace()]
    return norm.split()


def evaluate_stt_lexical_match(
    *,
    target_text: str,
    recognized_text: str,
    language_code: str,
    coaching_notes: str = "",
) -> dict[str, Any]:
    """Honest lexical word/character comparison between target phrase and browser STT transcript.

    Explicitly NOT a phoneme-level acoustic scorer.
    """
    target_tokens = tokenize_for_stt_comparison(target_text, language_code)
    rec_tokens = tokenize_for_stt_comparison(recognized_text, language_code)

    if not target_tokens:
        return {
            "match_ratio": 0,
            "exact_match": False,
            "missing_tokens": [],
            "substituted_tokens": [],
            "feedback_summary": "Không có câu mẫu hợp lệ để đối chiếu.",
        }

    if not rec_tokens:
        return {
            "match_ratio": 0,
            "exact_match": False,
            "missing_tokens": target_tokens[:12],
            "substituted_tokens": [],
            "feedback_summary": "Chưa nhận diện được lời nói rõ ràng. Hãy thử nói chậm, rõ hơn gần micro hoặc dùng chế độ nghe-nhắc lại.",
        }

    matcher = SequenceMatcher(None, target_tokens, rec_tokens)
    missing: list[str] = []
    substituted: list[dict[str, str]] = []
    matched_count = 0
    extra: list[str] = []

    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "equal":
            matched_count += (i2 - i1)
        elif tag == "delete":
            missing.extend(target_tokens[i1:i2])
        elif tag == "insert":
            extra.extend(rec_tokens[j1:j2])
        elif tag == "replace":
            exp_chunk = " ".join(target_tokens[i1:i2]) if language_code not in ("zh", "ja") else "".join(target_tokens[i1:i2])
            got_chunk = " ".join(rec_tokens[j1:j2]) if language_code not in ("zh", "ja") else "".join(rec_tokens[j1:j2])
            substituted.append({"expected": exp_chunk, "heard": got_chunk})

    exact = target_tokens == rec_tokens
    # Penalize inserted words as well as missing/substituted ones. Avoid a
    # rounded 100% when a long, otherwise matching phrase has an extra token.
    ratio = 100 if exact else min(99, round(100 * matched_count / max(len(target_tokens), len(rec_tokens))))

    if exact:
        summary = "Văn bản nhận diện khớp hoàn toàn với câu mẫu! Hãy nghe lại đối chiếu nhịp điệu và trọng âm để chắc chắn tự nhiên."
    elif ratio >= 80:
        summary = f"Khớp khoảng {ratio}% từ khóa chính. Chú ý lại các phần còn thiếu hoặc nhận diện khác bên dưới rồi thử thêm 1 lượt."
    elif ratio >= 50:
        summary = f"Khớp khoảng {ratio}% văn bản mẫu. Hãy nghe chậm (0.75x), tách rõ từng cụm và đọc lại."
    else:
        summary = (
            f"Văn bản nhận diện chỉ khớp {ratio}%. Có thể do tốc độ nói, tiếng ồn nền hoặc độ nhạy STT của trình duyệt với ngôn ngữ này. "
            "Hãy nghe mẫu chậm và thử lại."
        )

    if extra:
        extra_text = ("" if language_code in ("zh", "ja") else " ").join(extra[:15])
        summary = f"{summary} Văn bản nhận diện có thêm từ/ký tự ngoài câu mẫu: {extra_text}."

    if coaching_notes and not exact:
        summary = f"{summary} Gợi ý trọng tâm: {coaching_notes[:180]}"

    return {
        "match_ratio": max(0, min(100, int(ratio))),
        "exact_match": exact,
        "missing_tokens": missing[:15],
        "substituted_tokens": substituted[:10],
        "feedback_summary": summary,
    }


def _sanitize_questions(questions: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Strip correct answers, accepted answers, and explanations before learner submission."""
    safe: list[dict[str, Any]] = []
    for idx, q in enumerate(questions):
        safe.append(
            {
                "id": q.get("id") or f"q{idx + 1}",
                "type": q.get("type", "multiple_choice"),
                "prompt": q.get("prompt", ""),
                "options": list(q.get("options") or []),
                "hint": q.get("hint", ""),
            }
        )
    return safe


def _user_has_attempted_activity(db: Session, user_id: int, activity_id: int) -> bool:
    return (
        db.scalar(
            select(UserListeningAttempt.id)
            .where(
                UserListeningAttempt.user_id == user_id,
                UserListeningAttempt.activity_id == activity_id,
            )
            .limit(1)
        )
        is not None
    )


def _is_transcript_unlocked(
    activity: ListeningActivity,
    *,
    has_attempted: bool,
    played_confirmed: bool = False,
) -> bool:
    if activity.transcript_policy == "always_available":
        return True
    if has_attempted:
        return True
    if activity.transcript_policy == "after_first_play" and played_confirmed:
        return True
    return False


def serialize_listening_activity(
    activity: ListeningActivity,
    *,
    asset: AudioAsset | None,
    has_attempted: bool = False,
    best_score: int | None = None,
    attempts_count: int = 0,
    played_confirmed: bool = False,
    include_questions: bool = False,
) -> dict[str, Any]:
    unlocked = _is_transcript_unlocked(
        activity,
        has_attempted=has_attempted,
        played_confirmed=played_confirmed,
    )
    payload: dict[str, Any] = {
        "id": activity.id,
        "slug": activity.slug,
        "language_code": activity.language_code,
        "level_id": activity.level_id,
        "difficulty_level": activity.difficulty_level,
        "difficulty_rank": activity.difficulty_rank,
        "lesson_id": activity.lesson_id,
        "title": activity.title,
        "topic": activity.topic,
        "activity_type": activity.activity_type,
        "listening_skill": activity.listening_skill,
        "transcript_policy": activity.transcript_policy,
        "transcript_unlocked": unlocked,
        "instructions": activity.instructions,
        "listening_tips": activity.listening_tips,
        "estimated_minutes": activity.estimated_minutes,
        "questions_count": len(activity.questions_json or []),
        "audio_asset": serialize_audio_asset(asset, include_transcript=unlocked),
        "user_progress": {
            "attempts_count": attempts_count,
            "best_score": best_score,
            "completed": bool(best_score is not None and best_score >= 70),
        },
    }
    if include_questions:
        payload["questions"] = _sanitize_questions(list(activity.questions_json or []))
    return payload


def list_listening_activities(
    db: Session,
    *,
    user_id: int,
    language: str | None = None,
    level_code: str | None = None,
    topic: str | None = None,
    activity_type: str | None = None,
    listening_skill: str | None = None,
    lesson_id: int | None = None,
    page: int = 1,
    page_size: int = 20,
) -> dict[str, Any]:
    stmt = select(ListeningActivity).where(ListeningActivity.status == "published")
    if language:
        stmt = stmt.where(ListeningActivity.language_code == language.strip().lower())
    if level_code:
        stmt = stmt.where(func.upper(ListeningActivity.difficulty_level) == level_code.strip().upper())
    if topic:
        stmt = stmt.where(func.lower(ListeningActivity.topic) == topic.strip().lower())
    if activity_type:
        stmt = stmt.where(ListeningActivity.activity_type == activity_type)
    if listening_skill:
        stmt = stmt.where(ListeningActivity.listening_skill == listening_skill)
    if lesson_id is not None:
        stmt = stmt.where(ListeningActivity.lesson_id == lesson_id)

    total = int(db.scalar(select(func.count()).select_from(stmt.subquery())) or 0)
    rows = list(
        db.scalars(
            stmt.order_by(
                ListeningActivity.language_code,
                ListeningActivity.difficulty_rank,
                ListeningActivity.id,
            )
            .offset((page - 1) * page_size)
            .limit(page_size)
        ).all()
    )

    asset_ids = [r.audio_asset_id for r in rows if r.audio_asset_id is not None]
    assets = (
        {a.id: a for a in db.scalars(select(AudioAsset).where(AudioAsset.id.in_(asset_ids))).all()}
        if asset_ids
        else {}
    )
    act_ids = [r.id for r in rows]
    prog_rows = (
        db.execute(
            select(
                UserListeningAttempt.activity_id,
                func.count(UserListeningAttempt.id),
                func.max(UserListeningAttempt.score_percent),
            )
            .where(
                UserListeningAttempt.user_id == user_id,
                UserListeningAttempt.activity_id.in_(act_ids),
            )
            .group_by(UserListeningAttempt.activity_id)
        ).all()
        if act_ids
        else []
    )
    prog_map = {aid: (int(cnt), int(best)) for aid, cnt, best in prog_rows}

    items = []
    for r in rows:
        cnt, best = prog_map.get(r.id, (0, None))
        items.append(
            serialize_listening_activity(
                r,
                asset=assets.get(r.audio_asset_id) if r.audio_asset_id else None,
                has_attempted=cnt > 0,
                best_score=best,
                attempts_count=cnt,
                include_questions=False,
            )
        )
    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "has_more": (page * page_size) < total,
        "items": items,
    }


def get_listening_activity_detail(
    db: Session,
    *,
    activity_id: int,
    user_id: int,
    played_confirmed: bool = False,
) -> dict[str, Any]:
    activity = db.get(ListeningActivity, activity_id)
    if activity is None or activity.status != "published":
        raise HTTPException(404, "Không tìm thấy bài luyện nghe.")
    asset = db.get(AudioAsset, activity.audio_asset_id) if activity.audio_asset_id else None
    attempts = list(
        db.scalars(
            select(UserListeningAttempt)
            .where(
                UserListeningAttempt.user_id == user_id,
                UserListeningAttempt.activity_id == activity.id,
            )
            .order_by(UserListeningAttempt.id.desc())
            .limit(5)
        ).all()
    )
    best = max((a.score_percent for a in attempts), default=None)
    data = serialize_listening_activity(
        activity,
        asset=asset,
        has_attempted=len(attempts) > 0,
        best_score=best,
        attempts_count=len(attempts),
        played_confirmed=played_confirmed,
        include_questions=True,
    )
    data["recent_attempts"] = [
        {
            "id": a.id,
            "score": a.score,
            "total": a.total,
            "score_percent": a.score_percent,
            "passed": a.passed,
            "created_at": a.created_at.isoformat(),
        }
        for a in attempts
    ]
    return data


def get_listening_playback_cue(db: Session, *, activity_id: int) -> dict[str, Any]:
    """Return playback segments for client audio/TTS player without exposing answer keys."""
    activity = db.get(ListeningActivity, activity_id)
    if activity is None or activity.status != "published":
        raise HTTPException(404, "Không tìm thấy bài luyện nghe.")
    asset = db.get(AudioAsset, activity.audio_asset_id) if activity.audio_asset_id else None
    if asset is None:
        raise HTTPException(404, "Bài nghe chưa có nguồn âm thanh.")
    meta = dict(asset.metadata_json or {})
    speech_lang = meta.get("speech_lang") or SPEECH_LANG_MAP.get(asset.language_code, "en-US")
    lines = [ln.strip() for ln in (asset.transcript or "").splitlines() if ln.strip()]
    return {
        "activity_id": activity.id,
        "source_type": asset.source_type,
        "source_label": AUDIO_SOURCE_LABELS.get(asset.source_type, asset.source_type),
        "audio_url": asset.audio_url if asset.source_type in ("native_recorded", "licensed_external") else None,
        "speech_lang": speech_lang,
        "speech_segments": lines if asset.source_type == "browser_tts" else [],
        "recommended_rates": meta.get("recommended_rates") or [0.75, 0.9, 1.0, 1.15],
    }


def submit_listening_attempt(
    db: Session,
    *,
    user_id: int,
    activity_id: int,
    answers: list[str],
    play_count: int = 1,
    playback_rate_used: str = "1.0",
    transcript_viewed: bool = False,
    idempotency_key: str | None = None,
) -> dict[str, Any]:
    activity = db.get(ListeningActivity, activity_id)
    if activity is None or activity.status != "published":
        raise HTTPException(404, "Không tìm thấy bài luyện nghe.")

    questions = list(activity.questions_json or [])
    if len(answers) != len(questions):
        raise HTTPException(422, f"Số câu trả lời ({len(answers)}) không khớp số câu hỏi ({len(questions)}).")

    clean_key = (idempotency_key or "").strip()[:80] or None
    asset = db.get(AudioAsset, activity.audio_asset_id) if activity.audio_asset_id else None

    if clean_key is not None:
        existing = db.scalar(
            select(UserListeningAttempt).where(
                UserListeningAttempt.user_id == user_id,
                UserListeningAttempt.activity_id == activity.id,
                UserListeningAttempt.idempotency_key == clean_key,
            )
        )
        if existing is not None:
            return {
                "attempt_id": existing.id,
                "activity_id": activity.id,
                "score": existing.score,
                "total": existing.total,
                "score_percent": existing.score_percent,
                "passed": existing.passed,
                "xp_awarded": 0,
                "idempotent_replay": True,
                "results": existing.results_json,
                "transcript_unlocked": True,
                "transcript": asset.transcript if asset else "",
                "transcript_translation": asset.transcript_translation if asset else "",
            }

    results: list[dict[str, Any]] = []
    correct_count = 0
    for q, given in zip(questions, answers):
        correct_ans = str(q.get("correct_answer", ""))
        accepted_list = [correct_ans, *(q.get("accepted_answers") or [])]
        accepted_norm = {normalize_answer_text(str(x)) for x in accepted_list if str(x).strip()}
        is_ok = normalize_answer_text(given) in accepted_norm
        if is_ok:
            correct_count += 1
        results.append(
            {
                "question_id": q.get("id", ""),
                "given": given,
                "correct": is_ok,
                "correct_answer": correct_ans,
                "explanation": q.get("explanation", ""),
            }
        )

    total = len(questions)
    score_pct = round(100 * correct_count / total) if total > 0 else 0
    passed = score_pct >= 70

    # Award XP via existing gamification system (daily anti-farm key prevents farming)
    xp_awarded = 0
    gam = record_learning_event(
        db,
        user_id=user_id,
        source="listening",
        event_ref=f"listening:{activity.slug}",
        description=f"Hoàn thành bài nghe ({activity.language_code.upper()} {activity.difficulty_level}): {activity.title}",
        score=correct_count,
        total=total,
    )
    if isinstance(gam, dict):
        xp_awarded = int(gam.get("xp_gained") or gam.get("xp_awarded") or 0)

    notify_practice_completed(
        db,
        user_id=user_id,
        language=activity.language_code,
        kind="listening",
        item_label=f"Nghe ({activity.language_code.upper()} {activity.difficulty_level}): {activity.title}",
        score=correct_count,
        total=total,
    )

    attempt = UserListeningAttempt(
        user_id=user_id,
        activity_id=activity.id,
        answers_json=answers,
        results_json=results,
        score=correct_count,
        total=total,
        score_percent=score_pct,
        passed=passed,
        play_count=max(0, min(100, int(play_count))),
        playback_rate_used=playback_rate_used[:12],
        transcript_viewed=bool(transcript_viewed),
        idempotency_key=clean_key,
        xp_awarded=xp_awarded,
        created_at=now(),
    )
    db.add(attempt)
    db.commit()
    db.refresh(attempt)

    return {
        "attempt_id": attempt.id,
        "activity_id": activity.id,
        "score": correct_count,
        "total": total,
        "score_percent": score_pct,
        "passed": passed,
        "xp_awarded": xp_awarded,
        "idempotent_replay": False,
        "results": results,
        "transcript_unlocked": True,
        "transcript": asset.transcript if asset else "",
        "transcript_translation": asset.transcript_translation if asset else "",
    }


def serialize_pronunciation_item(
    item: PronunciationItem,
    *,
    asset: AudioAsset | None,
    attempts_count: int = 0,
    best_match_ratio: int | None = None,
    recent_attempts: list[UserPronunciationAttempt] | None = None,
) -> dict[str, Any]:
    payload: dict[str, Any] = {
        "id": item.id,
        "slug": item.slug,
        "language_code": item.language_code,
        "level_id": item.level_id,
        "difficulty_level": item.difficulty_level,
        "difficulty_rank": item.difficulty_rank,
        "lesson_id": item.lesson_id,
        "title": item.title,
        "target_text": item.target_text,
        "pronunciation_guide": item.pronunciation_guide,
        "meaning_vi": item.meaning_vi,
        "focus_category": item.focus_category,
        "coaching_notes": item.coaching_notes,
        "common_errors": item.common_errors,
        "minimal_pairs": list(item.minimal_pairs_json or []),
        "topic": item.topic,
        "speech_lang": SPEECH_LANG_MAP.get(item.language_code, "en-US"),
        "audio_asset": serialize_audio_asset(asset, include_transcript=True),
        "stt_disclaimer": STT_DISCLAIMER_VI,
        "user_progress": {
            "attempts_count": attempts_count,
            "best_stt_match_ratio": best_match_ratio,
            "practiced": attempts_count > 0,
        },
    }
    if recent_attempts is not None:
        payload["recent_attempts"] = [
            {
                "id": a.id,
                "practice_mode": a.practice_mode,
                "recognized_text": a.recognized_text,
                "match_ratio": a.match_ratio,
                "self_rating": a.self_rating,
                "missing_tokens": list(a.missing_tokens_json or []),
                "substituted_tokens": list(a.substituted_tokens_json or []),
                "feedback_summary": a.feedback_summary,
                "created_at": a.created_at.isoformat(),
            }
            for a in recent_attempts
        ]
    return payload


def list_pronunciation_items(
    db: Session,
    *,
    user_id: int,
    language: str | None = None,
    level_code: str | None = None,
    focus_category: str | None = None,
    lesson_id: int | None = None,
    page: int = 1,
    page_size: int = 20,
) -> dict[str, Any]:
    stmt = select(PronunciationItem).where(PronunciationItem.status == "published")
    if language:
        stmt = stmt.where(PronunciationItem.language_code == language.strip().lower())
    if level_code:
        stmt = stmt.where(func.upper(PronunciationItem.difficulty_level) == level_code.strip().upper())
    if focus_category:
        stmt = stmt.where(PronunciationItem.focus_category == focus_category.strip().lower())
    if lesson_id is not None:
        stmt = stmt.where(PronunciationItem.lesson_id == lesson_id)

    total = int(db.scalar(select(func.count()).select_from(stmt.subquery())) or 0)
    rows = list(
        db.scalars(
            stmt.order_by(
                PronunciationItem.language_code,
                PronunciationItem.difficulty_rank,
                PronunciationItem.id,
            )
            .offset((page - 1) * page_size)
            .limit(page_size)
        ).all()
    )
    asset_ids = [r.audio_asset_id for r in rows if r.audio_asset_id is not None]
    assets = (
        {a.id: a for a in db.scalars(select(AudioAsset).where(AudioAsset.id.in_(asset_ids))).all()}
        if asset_ids
        else {}
    )
    item_ids = [r.id for r in rows]
    prog_rows = (
        db.execute(
            select(
                UserPronunciationAttempt.item_id,
                func.count(UserPronunciationAttempt.id),
                func.max(UserPronunciationAttempt.match_ratio),
            )
            .where(
                UserPronunciationAttempt.user_id == user_id,
                UserPronunciationAttempt.item_id.in_(item_ids),
            )
            .group_by(UserPronunciationAttempt.item_id)
        ).all()
        if item_ids
        else []
    )
    prog_map = {iid: (int(cnt), int(best) if best is not None else None) for iid, cnt, best in prog_rows}

    items = []
    for r in rows:
        cnt, best = prog_map.get(r.id, (0, None))
        items.append(
            serialize_pronunciation_item(
                r,
                asset=assets.get(r.audio_asset_id) if r.audio_asset_id else None,
                attempts_count=cnt,
                best_match_ratio=best,
            )
        )
    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "has_more": (page * page_size) < total,
        "items": items,
    }


def get_pronunciation_item_detail(db: Session, *, item_id: int, user_id: int) -> dict[str, Any]:
    item = db.get(PronunciationItem, item_id)
    if item is None or item.status != "published":
        raise HTTPException(404, "Không tìm thấy bài luyện phát âm.")
    asset = db.get(AudioAsset, item.audio_asset_id) if item.audio_asset_id else None
    attempts = list(
        db.scalars(
            select(UserPronunciationAttempt)
            .where(
                UserPronunciationAttempt.user_id == user_id,
                UserPronunciationAttempt.item_id == item.id,
            )
            .order_by(UserPronunciationAttempt.id.desc())
            .limit(8)
        ).all()
    )
    best = max((a.match_ratio for a in attempts if a.match_ratio is not None), default=None)
    return serialize_pronunciation_item(
        item,
        asset=asset,
        attempts_count=len(attempts),
        best_match_ratio=best,
        recent_attempts=attempts,
    )


def submit_pronunciation_attempt(
    db: Session,
    *,
    user_id: int,
    item_id: int,
    practice_mode: str,
    recognized_text: str | None = None,
    self_rating: int | None = None,
    idempotency_key: str | None = None,
) -> dict[str, Any]:
    item = db.get(PronunciationItem, item_id)
    if item is None or item.status != "published":
        raise HTTPException(404, "Không tìm thấy bài luyện phát âm.")

    clean_key = (idempotency_key or "").strip()[:80] or None
    if clean_key is not None:
        existing = db.scalar(
            select(UserPronunciationAttempt).where(
                UserPronunciationAttempt.user_id == user_id,
                UserPronunciationAttempt.item_id == item.id,
                UserPronunciationAttempt.idempotency_key == clean_key,
            )
        )
        if existing is not None:
            return {
                "attempt_id": existing.id,
                "item_id": item.id,
                "practice_mode": existing.practice_mode,
                "assessment_type": "stt_lexical_match" if existing.practice_mode == "speech_recognition" else "self_practice_fallback",
                "recognized_text": existing.recognized_text,
                "match_ratio": existing.match_ratio,
                "self_rating": existing.self_rating,
                "missing_tokens": list(existing.missing_tokens_json or []),
                "substituted_tokens": list(existing.substituted_tokens_json or []),
                "feedback_summary": existing.feedback_summary,
                "disclaimer": STT_DISCLAIMER_VI,
                "xp_awarded": 0,
                "idempotent_replay": True,
            }

    match_ratio: int | None = None
    missing_tokens: list[str] = []
    substituted_tokens: list[dict[str, str]] = []
    cleaned_rec = (recognized_text or "").strip() or None

    if practice_mode == "speech_recognition":
        if cleaned_rec is None:
            raise HTTPException(422, "Chế độ nhận diện giọng nói cần nội dung recognized_text.")
        ev = evaluate_stt_lexical_match(
            target_text=item.target_text,
            recognized_text=cleaned_rec,
            language_code=item.language_code,
            coaching_notes=item.coaching_notes,
        )
        match_ratio = ev["match_ratio"]
        missing_tokens = ev["missing_tokens"]
        substituted_tokens = ev["substituted_tokens"]
        feedback_summary = ev["feedback_summary"]
        assessment_type = "stt_lexical_match"
    else:
        # Honest fallback: NEVER fabricate a phonetic score when STT was not used
        match_ratio = None
        assessment_type = "self_practice_fallback"
        if practice_mode == "self_recording":
            feedback_summary = (
                "Đã lưu lượt tự ghi âm và đối chiếu. Hãy nghe lại bản ghi của bạn so với mẫu TTS "
                f"và chú ý trọng tâm: {item.coaching_notes[:180]}"
            )
        else:
            feedback_summary = (
                "Đã lưu lượt luyện đọc đuổi (shadowing) không cần micro. "
                f"Gợi ý luyện tiếp: {item.coaching_notes[:180]}"
            )

    xp_awarded = 0
    gam = record_learning_event(
        db,
        user_id=user_id,
        source="speaking",
        event_ref=f"pron:{item.slug}",
        description=f"Luyện phát âm ({item.language_code.upper()} {item.difficulty_level}): {item.title}",
    )
    if isinstance(gam, dict):
        xp_awarded = int(gam.get("xp_gained") or gam.get("xp_awarded") or 0)

    attempt = UserPronunciationAttempt(
        user_id=user_id,
        item_id=item.id,
        practice_mode=practice_mode,
        recognized_text=cleaned_rec,
        match_ratio=match_ratio,
        self_rating=self_rating,
        missing_tokens_json=missing_tokens,
        substituted_tokens_json=substituted_tokens,
        feedback_summary=feedback_summary,
        idempotency_key=clean_key,
        xp_awarded=xp_awarded,
        created_at=now(),
    )
    db.add(attempt)
    db.commit()
    db.refresh(attempt)

    return {
        "attempt_id": attempt.id,
        "item_id": item.id,
        "practice_mode": attempt.practice_mode,
        "assessment_type": assessment_type,
        "recognized_text": attempt.recognized_text,
        "match_ratio": attempt.match_ratio,
        "self_rating": attempt.self_rating,
        "missing_tokens": missing_tokens,
        "substituted_tokens": substituted_tokens,
        "feedback_summary": feedback_summary,
        "disclaimer": STT_DISCLAIMER_VI,
        "xp_awarded": xp_awarded,
        "idempotent_replay": False,
    }


def get_lesson_listening_and_pronunciation(
    db: Session,
    *,
    lesson_id: int,
    user_id: int,
) -> dict[str, Any]:
    """Fetch curriculum-integrated listening activities & pronunciation drills for a lesson."""
    row = db.execute(
        select(
            CurriculumLesson.id,
            CurriculumLesson.title,
            Curriculum.language_code,
            ProficiencyLevel.code.label("level_code"),
        )
        .join(CurriculumUnit, CurriculumUnit.id == CurriculumLesson.unit_id)
        .join(CurriculumModule, CurriculumModule.id == CurriculumUnit.module_id)
        .join(Curriculum, Curriculum.id == CurriculumModule.curriculum_id)
        .join(ProficiencyLevel, ProficiencyLevel.id == Curriculum.level_id)
        .where(CurriculumLesson.id == lesson_id, CurriculumLesson.status == "published")
    ).first()
    if row is None:
        raise HTTPException(404, "Không tìm thấy bài học.")

    _lid, lesson_title, lang_code, level_code = row

    direct_listening = list(
        db.scalars(
            select(ListeningActivity)
            .where(
                ListeningActivity.lesson_id == lesson_id,
                ListeningActivity.status == "published",
            )
            .order_by(ListeningActivity.id)
        ).all()
    )
    linked_listening = len(direct_listening) > 0
    if not direct_listening:
        direct_listening = list(
            db.scalars(
                select(ListeningActivity)
                .where(
                    ListeningActivity.language_code == lang_code,
                    func.upper(ListeningActivity.difficulty_level) == level_code.strip().upper(),
                    ListeningActivity.status == "published",
                )
                .order_by(ListeningActivity.id)
                .limit(1)
            ).all()
        )

    direct_pron = list(
        db.scalars(
            select(PronunciationItem)
            .where(
                PronunciationItem.lesson_id == lesson_id,
                PronunciationItem.status == "published",
            )
            .order_by(PronunciationItem.id)
        ).all()
    )
    linked_pron = len(direct_pron) > 0
    if not direct_pron:
        direct_pron = list(
            db.scalars(
                select(PronunciationItem)
                .where(
                    PronunciationItem.language_code == lang_code,
                    func.upper(PronunciationItem.difficulty_level) == level_code.strip().upper(),
                    PronunciationItem.status == "published",
                )
                .order_by(PronunciationItem.id)
                .limit(1)
            ).all()
        )

    asset_ids = [
        aid
        for aid in (
            [a.audio_asset_id for a in direct_listening] + [p.audio_asset_id for p in direct_pron]
        )
        if aid is not None
    ]
    assets = (
        {a.id: a for a in db.scalars(select(AudioAsset).where(AudioAsset.id.in_(asset_ids))).all()}
        if asset_ids
        else {}
    )

    l_items = []
    for act in direct_listening:
        act_attempts = list(
            db.scalars(
                select(UserListeningAttempt)
                .where(
                    UserListeningAttempt.user_id == user_id,
                    UserListeningAttempt.activity_id == act.id,
                )
                .order_by(UserListeningAttempt.id.desc())
                .limit(5)
            ).all()
        )
        best_l = max((a.score_percent for a in act_attempts), default=None)
        l_items.append(
            serialize_listening_activity(
                act,
                asset=assets.get(act.audio_asset_id) if act.audio_asset_id else None,
                has_attempted=len(act_attempts) > 0,
                best_score=best_l,
                attempts_count=len(act_attempts),
                include_questions=True,
            )
        )

    p_items = []
    for p in direct_pron:
        p_attempts = list(
            db.scalars(
                select(UserPronunciationAttempt)
                .where(
                    UserPronunciationAttempt.user_id == user_id,
                    UserPronunciationAttempt.item_id == p.id,
                )
                .order_by(UserPronunciationAttempt.id.desc())
                .limit(5)
            ).all()
        )
        best_p = max((a.match_ratio for a in p_attempts if a.match_ratio is not None), default=None)
        p_items.append(
            serialize_pronunciation_item(
                p,
                asset=assets.get(p.audio_asset_id) if p.audio_asset_id else None,
                attempts_count=len(p_attempts),
                best_match_ratio=best_p,
                recent_attempts=p_attempts,
            )
        )

    return {
        "lesson_id": lesson_id,
        "lesson_title": lesson_title,
        "language_code": lang_code,
        "level_code": level_code,
        "listening_directly_linked": linked_listening,
        "pronunciation_directly_linked": linked_pron,
        "listening_activities": l_items,
        "pronunciation_items": p_items,
    }


def get_user_listening_progress(
    db: Session,
    *,
    user_id: int,
    language: str | None = None,
) -> dict[str, Any]:
    """Aggregate listening & pronunciation progress, weak areas, and targeted review suggestions."""
    l_stmt = (
        select(UserListeningAttempt, ListeningActivity)
        .join(ListeningActivity, ListeningActivity.id == UserListeningAttempt.activity_id)
        .where(UserListeningAttempt.user_id == user_id)
    )
    p_stmt = (
        select(UserPronunciationAttempt, PronunciationItem)
        .join(PronunciationItem, PronunciationItem.id == UserPronunciationAttempt.item_id)
        .where(UserPronunciationAttempt.user_id == user_id)
    )
    if language:
        lang = language.strip().lower()
        l_stmt = l_stmt.where(ListeningActivity.language_code == lang)
        p_stmt = p_stmt.where(PronunciationItem.language_code == lang)

    l_rows = db.execute(l_stmt.order_by(UserListeningAttempt.id.desc())).all()
    p_rows = db.execute(p_stmt.order_by(UserPronunciationAttempt.id.desc())).all()

    total_correct = sum(att.score for att, _ in l_rows)
    total_q = sum(att.total for att, _ in l_rows)
    completed_ids = {act.id for att, act in l_rows if att.passed}
    practiced_pron_ids = {item.id for _, item in p_rows}

    skill_scores: dict[tuple[str, str], list[int]] = defaultdict(list)
    weak_activities: dict[int, tuple[ListeningActivity, int]] = {}
    for att, act in l_rows:
        skill_scores[(act.language_code, act.listening_skill)].append(att.score_percent)
        prev = weak_activities.get(act.id)
        if prev is None or att.score_percent > prev[1]:
            weak_activities[act.id] = (act, att.score_percent)

    pron_scores: dict[tuple[str, str], list[int]] = defaultdict(list)
    weak_prons: dict[int, tuple[PronunciationItem, int]] = {}
    for att, item in p_rows:
        if att.match_ratio is not None:
            pron_scores[(item.language_code, item.focus_category)].append(att.match_ratio)
            prev = weak_prons.get(item.id)
            if prev is None or att.match_ratio > prev[1]:
                weak_prons[item.id] = (item, att.match_ratio)

    weak_areas: list[dict[str, Any]] = []
    for (lcode, skill), pcts in skill_scores.items():
        avg = round(sum(pcts) / len(pcts))
        if avg < 75:
            weak_areas.append(
                {
                    "domain": "listening",
                    "language_code": lcode,
                    "skill_or_focus": skill,
                    "average_percent": avg,
                    "attempts": len(pcts),
                }
            )
    for (lcode, focus), pcts in pron_scores.items():
        avg = round(sum(pcts) / len(pcts))
        if avg < 75:
            weak_areas.append(
                {
                    "domain": "pronunciation_stt",
                    "language_code": lcode,
                    "skill_or_focus": focus,
                    "average_percent": avg,
                    "attempts": len(pcts),
                }
            )

    recommended_reviews: list[dict[str, Any]] = []
    for aid, (act, best_pct) in sorted(weak_activities.items(), key=lambda x: x[1][1]):
        if best_pct < 70:
            recommended_reviews.append(
                {
                    "type": "listening",
                    "id": aid,
                    "language_code": act.language_code,
                    "level": act.difficulty_level,
                    "title": act.title,
                    "reason": f"Điểm nghe cao nhất mới đạt {best_pct}% (cần >= 70%).",
                }
            )
    for iid, (item, best_ratio) in sorted(weak_prons.items(), key=lambda x: x[1][1]):
        if best_ratio < 75:
            recommended_reviews.append(
                {
                    "type": "pronunciation",
                    "id": iid,
                    "language_code": item.language_code,
                    "level": item.difficulty_level,
                    "title": item.title,
                    "reason": f"Khớp nhận diện văn bản (STT) cao nhất đạt {best_ratio}% — nên luyện thêm.",
                }
            )

    return {
        "listening_attempts": len(l_rows),
        "listening_activities_completed": len(completed_ids),
        "listening_accuracy": round(100 * total_correct / total_q) if total_q > 0 else None,
        "pronunciation_attempts": len(p_rows),
        "pronunciation_items_practiced": len(practiced_pron_ids),
        "weak_areas": weak_areas[:10],
        "recommended_reviews": recommended_reviews[:8],
    }


def create_audio_asset_staff(db: Session, *, data: dict[str, Any]) -> AudioAsset:
    validate_audio_asset_payload(data)
    lang_code = data["language_code"].strip().lower()
    if db.get(Language, lang_code) is None:
        raise HTTPException(422, f"Ngôn ngữ '{lang_code}' không tồn tại.")
    level_id = data.get("level_id")
    if level_id is not None:
        lv = db.get(ProficiencyLevel, level_id)
        if lv is None or lv.language_code != lang_code:
            raise HTTPException(422, "Trình độ không thuộc ngôn ngữ của audio asset.")

    ts = now()
    asset = AudioAsset(
        asset_key=data["asset_key"].strip()[:160],
        language_code=lang_code,
        level_id=level_id,
        source_type=data["source_type"],
        provider=(data.get("provider") or "web_speech_api").strip()[:64],
        audio_url=(data.get("audio_url") or "").strip() or None,
        voice_name=(data.get("voice_name") or "").strip()[:120],
        accent=(data.get("accent") or "").strip()[:80],
        transcript=data["transcript"].strip(),
        transcript_translation=(data.get("transcript_translation") or "").strip(),
        duration_seconds=data.get("duration_seconds"),
        license_info=(data.get("license_info") or "").strip()[:240],
        quality_status=data.get("quality_status") or "fallback_tts",
        metadata_json=dict(data.get("metadata_json") or {}),
        created_at=ts,
        updated_at=ts,
    )
    db.add(asset)
    return asset
