"""Compact builders for Part 16 multilingual curriculum packs (100% compatible with CurriculumLesson JSONB & content_validator)."""

from __future__ import annotations


def vocab(word: str, reading: str, pos: str, meaning: str, example: str, example_vi: str) -> dict:
    return {
        "word": word,
        "reading": reading,
        "pos": pos,
        "meaning": meaning,
        "example": example,
        "example_vi": example_vi,
    }


def grammar(title: str, formula: str, usage: str, examples: list[str], mistakes: list[str]) -> dict:
    return {
        "title": title,
        "formula": formula,
        "usage": usage,
        "examples": examples,
        "common_mistakes": mistakes,
    }


VALID_MCQ_TYPES = {
    "multiple_choice",
    "reading_comprehension",
    "listening_comprehension",
    "vocabulary_practice",
    "grammar_practice",
}


def mcq(prompt: str, options: list[str], answer: str, explanation: str, ex_type: str = "multiple_choice") -> dict:
    assert ex_type in VALID_MCQ_TYPES, f"Invalid MCQ exercise_type '{ex_type}'"
    assert answer in options, f"Answer '{answer}' not in options {options}"
    return {
        "exercise_type": ex_type,
        "prompt": prompt,
        "payload": {"options": options},
        "correct_answer": {"value": answer},
        "explanation": explanation,
    }


def fill(prompt: str, accepted: list[str] | str, explanation: str, hint: str = "") -> dict:
    ca = {"value": accepted} if isinstance(accepted, str) else {"accepted": accepted}
    return {
        "exercise_type": "fill_blank",
        "prompt": prompt,
        "payload": {"hint": hint} if hint else {},
        "correct_answer": ca,
        "explanation": explanation,
    }


def tf(prompt: str, statement: str, is_true: bool, explanation: str) -> dict:
    return {
        "exercise_type": "true_false",
        "prompt": prompt,
        "payload": {"statement": statement},
        "correct_answer": {"value": "true" if is_true else "false"},
        "explanation": explanation,
    }


def order_ex(prompt: str, words: list[str], correct_order: list[str], explanation: str) -> dict:
    return {
        "exercise_type": "sentence_ordering",
        "prompt": prompt,
        "payload": {"words": words},
        "correct_answer": {"order": correct_order},
        "explanation": explanation,
    }


def match_ex(prompt: str, pairs: dict[str, str], explanation: str) -> dict:
    left = list(pairs.keys())
    right = list(pairs.values())
    return {
        "exercise_type": "matching",
        "prompt": prompt,
        "payload": {"left": left, "right": right},
        "correct_answer": {"pairs": pairs},
        "explanation": explanation,
    }


def lesson(
    slug: str,
    title: str,
    skill_focus: str,
    objective: str,
    content: dict,
    exercises: list[dict],
    minutes: int = 20,
) -> dict:
    return {
        "slug": slug,
        "title": title,
        "skill_focus": skill_focus,
        "objective": objective,
        "estimated_minutes": minutes,
        "content": content,
        "exercises": exercises,
    }
