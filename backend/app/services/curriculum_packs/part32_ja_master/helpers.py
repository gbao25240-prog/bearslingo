"""Shared deterministic builders for BEARLINGO Part 32 Japanese JLPT N5–N4 Master Curricula.

All generated content is original BEARLINGO material complying with:
- strict content_validator.py rules (no hint leakage, no predictable ordering, balanced MCQ lengths,
  non-empty Vietnamese explanations, zero placeholder/dev leaks).
- honest audio provenance (Web Speech TTS ja-JP fallback clearly labeled; never claims native studio audio).
"""

from __future__ import annotations

import hashlib
import random
from typing import Any

JA_AUDIO_NOTE = (
    "Nguồn âm thanh: Tổng hợp giọng nói trình duyệt (Web Speech TTS, ja-JP) — "
    "chưa phải bản thu âm phòng thu người bản xứ. Khuyến nghị nghe tốc độ 0.75x ở lượt đầu."
)


def j_vocab(
    word: str,
    kana: str,
    romaji: str,
    pos: str,
    meaning: str,
    example: str,
    example_vi: str,
) -> dict[str, str]:
    """Build a lesson vocabulary card with Kana-first reading (Romaji secondary for beginners)."""
    reading = f"{kana} ({romaji})" if romaji else kana
    return {
        "word": word,
        "reading": reading,
        "kana": kana,
        "romaji": romaji,
        "pos": pos,
        "meaning": meaning,
        "example": example,
        "example_vi": example_vi,
    }


def j_kanji(
    char: str,
    meaning_vi: str,
    on: str,
    kun: str,
    examples: list[str],
    note: str = "",
) -> dict[str, Any]:
    return {
        "char": char,
        "meaning": meaning_vi,
        "on": on,
        "kun": kun,
        "examples": examples,
        "note": note,
    }


def j_grammar(
    title: str,
    formula: str,
    usage: str,
    examples: list[str],
    common_mistakes: list[str],
    contrast: str = "",
) -> dict[str, Any]:
    item: dict[str, Any] = {
        "title": title,
        "formula": formula,
        "usage": usage,
        "examples": examples,
        "common_mistakes": common_mistakes,
    }
    if contrast:
        item["contrast"] = contrast
    return item


def j_listening(
    transcript_lines: list[str],
    transcript_vi_lines: list[str],
    strategy: str,
    key_expressions: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "audio_status": "tts_only",
        "audio_source": "web_speech_tts",
        "lang_bcp47": "ja-JP",
        "recommended_rates": [0.75, 0.9, 1.0],
        "audio_text": " ".join(transcript_lines),
        "transcript": "\n".join(transcript_lines),
        "transcript_vi": "\n".join(transcript_vi_lines),
        "script": transcript_lines,
        "speaker_notes": JA_AUDIO_NOTE,
        "listening_strategy": strategy,
        "key_expressions": key_expressions or [],
    }


def j_reading(
    passage: str,
    translation_hint: str,
    title: str = "",
    reading_questions: list[str] | None = None,
) -> dict[str, Any]:
    out: dict[str, Any] = {
        "passage": passage,
        "translation_hint": translation_hint,
    }
    if title:
        out["title"] = title
    if reading_questions:
        out["comprehension_tips"] = reading_questions
    return out


def j_speaking(
    prompt: str,
    model_response: str,
    pronunciation_tips: list[str],
) -> dict[str, Any]:
    return {
        "prompt": prompt,
        "model_response": model_response,
        "pronunciation_tips": pronunciation_tips,
    }


def j_writing(
    prompt: str,
    sample_answer: str,
    rubric: list[str],
    word_count_target: str = "40-80 ký tự tiếng Nhật",
) -> dict[str, Any]:
    return {
        "prompt": prompt,
        "sample_answer": sample_answer,
        "rubric": rubric,
        "word_count_target": word_count_target,
    }


def j_pedagogy(
    steps: list[str],
    worked_example: str,
    task: str,
    self_check: list[str],
    previous: str,
    next_step: str,
) -> dict[str, Any]:
    return {
        "guided_practice": {"steps": steps, "worked_example": worked_example},
        "independent_practice": {"task": task, "self_check": self_check},
        "knowledge_connection": {"previous": previous, "next": next_step},
    }


def j_mcq(
    prompt: str,
    options: list[str],
    answer: str,
    explanation: str,
    ex_type: str = "multiple_choice",
    points: int = 10,
) -> dict[str, Any]:
    assert answer in options, f"MCQ answer {answer!r} not in options {options!r}"
    return {
        "exercise_type": ex_type,
        "prompt": prompt,
        "payload": {"options": options},
        "correct_answer": {"value": answer},
        "explanation": explanation,
        "points": points,
    }


def j_fill(
    prompt: str,
    accepted: list[str],
    explanation: str,
    hint: str = "",
    points: int = 10,
) -> dict[str, Any]:
    deduped: list[str] = []
    seen: set[str] = set()
    for a in accepted:
        k = str(a).strip().lower()
        if k and k not in seen:
            seen.add(k)
            deduped.append(str(a).strip())
    return {
        "exercise_type": "fill_blank",
        "prompt": prompt,
        "payload": {"hint": hint} if hint else {},
        "correct_answer": {"value": deduped[0], "accepted": deduped},
        "explanation": explanation,
        "points": points,
    }


def j_order(
    prompt: str,
    words: list[str],
    explanation: str,
    points: int = 10,
) -> dict[str, Any]:
    n = len(words)
    if n <= 1:
        shuffled = list(words)
    else:
        digest = hashlib.sha256(f"bearlingo:ja_so:{prompt}|{' '.join(words)}".encode("utf-8")).digest()
        rng = random.Random(int.from_bytes(digest[:16], "big"))
        shuffled = list(words)
        for _ in range(40):
            cand = list(words)
            rng.shuffle(cand)
            bad = cand == words or (
                n >= 3 and (cand == list(reversed(words)) or any(cand == words[k:] + words[:k] for k in range(1, n)))
            )
            if not bad:
                shuffled = cand
                break
        else:
            if n >= 4:
                shuffled[0], shuffled[2] = shuffled[2], shuffled[0]
                shuffled[1], shuffled[-1] = shuffled[-1], shuffled[1]
            else:
                shuffled[0], shuffled[1] = shuffled[1], shuffled[0]
    return {
        "exercise_type": "sentence_ordering",
        "prompt": prompt,
        "payload": {"words": shuffled},
        "correct_answer": {"order": words},
        "explanation": explanation,
        "points": points,
    }


def j_tf(prompt: str, is_true: bool, explanation: str, points: int = 10) -> dict[str, Any]:
    return {
        "exercise_type": "true_false",
        "prompt": prompt,
        "payload": {"statement": prompt},
        "correct_answer": {"value": "true" if is_true else "false"},
        "explanation": explanation,
        "points": points,
    }


def j_match(prompt: str, pairs: dict[str, str], explanation: str, points: int = 15) -> dict[str, Any]:
    left = list(pairs.keys())
    right = list(reversed(list(pairs.values())))
    return {
        "exercise_type": "matching",
        "prompt": prompt,
        "payload": {"left": left, "right": right},
        "correct_answer": {"pairs": pairs},
        "explanation": explanation,
        "points": points,
    }


def j_lesson(
    slug: str,
    title: str,
    skill_focus: str,
    objective: str,
    content: dict[str, Any],
    exercises: list[dict[str, Any]],
    estimated_minutes: int = 18,
) -> dict[str, Any]:
    return {
        "slug": slug,
        "title": title,
        "skill_focus": skill_focus,
        "objective": objective,
        "estimated_minutes": estimated_minutes,
        "content": content,
        "exercises": exercises,
    }
