"""Rule-based, transparent learning recommendation engine for BEARLINGO.

This module implements deterministic weighted scoring using real persisted
learning signals (placement results, proficiency level, lesson progress,
spaced-repetition word states, quiz/exercise attempts, writing drafts, and
daily study frequency/goals). No machine learning model is claimed or used.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from typing import Any

from app.services.analytics import MIN_QUESTIONS, STRONG, WEAK, skill_summary
from app.services.catalog import LANGUAGES, LESSONS, TOPICS, UNITS, lesson_keys
from app.services.content import COURSES
from app.services.placement import BANKS
from app.services.skills import SKILLS

ENGINE_ALGORITHM = "rule_based_weighted_scoring"
ENGINE_VERSION = "1.0"

WEIGHTS: dict[str, float] = {
    "skill_gap": 30.0,
    "urgency": 25.0,
    "proficiency_fit": 20.0,
    "goal_fit": 15.0,
    "freshness": 10.0,
}

FACTOR_LABELS: dict[str, str] = {
    "skill_gap": "Mức độ cần cải thiện kỹ năng",
    "urgency": "Độ ưu tiên & tiến độ dở dang",
    "proficiency_fit": "Độ phù hợp trình độ hiện tại",
    "goal_fit": "Phù hợp mục tiêu & thời gian học hôm nay",
    "freshness": "Độ mới & tránh lặp lại",
}

SKILL_NAMES_VI: dict[str, str] = {
    "vocabulary": "Từ vựng",
    "grammar": "Ngữ pháp",
    "listening": "Nghe",
    "reading": "Đọc",
    "writing": "Viết",
    "speaking": "Nói",
    "general": "Tổng hợp",
}

GOAL_KEYWORDS: dict[str, tuple[str, ...]] = {
    "speaking": ("nói", "giao tiếp", "speaking", "talk", "conversation", "du lịch", "travel"),
    "listening": ("nghe", "listening", "phim", "podcast", "giao tiếp"),
    "reading": ("đọc", "reading", "sách", "báo", "thi", "ielts", "jlpt", "hsk", "topik"),
    "writing": ("viết", "writing", "email", "công việc", "work", "essay", "luận"),
    "grammar": ("ngữ pháp", "grammar", "thi", "chứng chỉ", "ielts", "jlpt", "hsk", "topik"),
    "vocabulary": ("từ vựng", "vocab", "vocabulary", "từ mới", "giao tiếp", "du lịch"),
}

STALE_REVIEW_DAYS = 7
RECENT_WINDOW_HOURS = 24
REPETITION_PENALTY_ITEM = 22.0
REPETITION_PENALTY_SKILL = 10.0
DIVERSITY_SAME_CATEGORY_PENALTY = 12.0
DIVERSITY_SAME_SKILL_PENALTY = 8.0


@dataclass(frozen=True)
class LanguageProfile:
    """Snapshot of a single user's real learning state for one language."""

    language: str
    framework: str
    level: str
    daily_minutes: int
    goal: str
    now_at: datetime
    minutes_today: int
    streak: int
    usual_time: str | None
    completed_lessons: set[str] = field(default_factory=set)
    word_states: list[dict[str, Any]] = field(default_factory=list)
    activities: list[dict[str, Any]] = field(default_factory=list)
    skill_attempts: list[dict[str, Any]] = field(default_factory=list)
    writing_drafts: dict[str, str] = field(default_factory=dict)
    placements: list[dict[str, Any]] = field(default_factory=list)
    has_open_placement: bool = False
    open_placement_answered: int = 0
    unified_vocab_total: int = 0
    unified_vocab_due: int = 0
    unified_vocab_tracked: int = 0
    unified_vocab_favorites: int = 0


def proficiency_tier(framework: str, level: str) -> str:
    """Normalize any supported language framework/level into beginner/intermediate/advanced."""
    lvl = level.strip().upper()
    if lvl in {"A1", "N5", "HSK 1", "HSK 2", "TOPIK 1", "TOPIK 2"}:
        return "beginner"
    if lvl in {"A2", "B1", "N4", "N3", "HSK 3", "HSK 4", "TOPIK 3", "TOPIK 4"}:
        return "intermediate"
    return "advanced"


def _tier_alignment(tier: str, category: str, skill: str) -> float:
    """Return a 0..1 proficiency alignment score for a candidate category/skill."""
    if tier == "beginner":
        return {
            "lesson": 0.95,
            "vocabulary": 0.95,
            "placement": 0.90,
            "grammar": 0.85,
            "listening": 0.78,
            "reading": 0.72,
            "speaking": 0.70,
            "writing": 0.65,
            "review": 0.85,
        }.get(category, 0.70)
    if tier == "intermediate":
        return {
            "grammar": 0.92,
            "listening": 0.92,
            "reading": 0.90,
            "writing": 0.85,
            "speaking": 0.85,
            "lesson": 0.88,
            "vocabulary": 0.82,
            "review": 0.88,
            "placement": 0.80,
        }.get(category, 0.75)
    # Advanced learners benefit most from production, comprehension, path completion, and spaced review.
    return {
        "writing": 0.95,
        "speaking": 0.95,
        "reading": 0.92,
        "listening": 0.90,
        "review": 0.90,
        "lesson": 0.88,
        "grammar": 0.80,
        "vocabulary": 0.75,
        "placement": 0.75,
    }.get(category, 0.75)


def _skill_overview(profile: LanguageProfile) -> dict[str, dict[str, Any]]:
    """Build per-skill status for this language, reusing Part 8 skill_summary + speaking ratings."""
    events: list[dict[str, Any]] = []
    for a in profile.activities:
        events.append({
            "skill": "grammar" if a["kind"] == "quiz" else "vocabulary",
            "score": a["score"],
            "total": a["total"],
        })
    speaking_ratings: list[int] = []
    for s in profile.skill_attempts:
        if s["skill"] == "speaking":
            speaking_ratings.append(int(s["score"]))
        else:
            events.append({"skill": s["skill"], "score": s["score"], "total": s["total"]})
    for p in profile.placements:
        for sk, v in p.get("skills", {}).items():
            events.append({"skill": sk, "score": v["correct"], "total": v["total"]})

    summary = skill_summary(events)
    if speaking_ratings:
        avg_pct = round(100 * sum(speaking_ratings) / (len(speaking_ratings) * 3))
        if len(speaking_ratings) < 2:
            sp_status = "insufficient"
        elif avg_pct < WEAK:
            sp_status = "weak"
        elif avg_pct >= STRONG:
            sp_status = "strong"
        else:
            sp_status = "fair"
        summary["speaking"] = {
            "accuracy": avg_pct,
            "questions": len(speaking_ratings),
            "status": sp_status,
            "self_rated": True,
        }
    else:
        summary["speaking"] = {
            "accuracy": None,
            "questions": 0,
            "status": "insufficient",
            "self_rated": True,
        }
    return summary


def _skill_gap_raw(skill: str, overview: dict[str, dict[str, Any]]) -> float:
    info = overview.get(skill)
    if not info:
        return 0.55
    status = info["status"]
    if status == "weak":
        acc = info["accuracy"] if info["accuracy"] is not None else 50
        # Lower accuracy -> closer to 1.0
        return round(min(1.0, 0.75 + (WEAK - min(acc, WEAK)) / 140.0), 3)
    if status == "insufficient":
        return 0.68
    if status == "fair":
        return 0.48
    return 0.18


def _goal_fit_raw(
    profile: LanguageProfile,
    skill: str,
    estimated_minutes: int,
) -> float:
    remaining = max(0, profile.daily_minutes - profile.minutes_today)
    score = 0.45
    if remaining > 0:
        if estimated_minutes <= remaining:
            score += 0.30
        elif estimated_minutes <= remaining + 5:
            score += 0.15
    else:
        # Daily target already met: favor short optional activities
        score += 0.15 if estimated_minutes <= 6 else 0.05

    # Streak protection: if 0 minutes studied today, favor quick 3-6 min wins
    if profile.minutes_today == 0 and estimated_minutes <= 6:
        score += 0.10

    goal_text = (profile.goal or "").lower()
    if goal_text and skill in GOAL_KEYWORDS:
        if any(kw in goal_text for kw in GOAL_KEYWORDS[skill]):
            score += 0.15

    return round(min(1.0, score), 3)


def _score_candidate(
    *,
    skill_gap: float,
    urgency: float,
    proficiency_fit: float,
    goal_fit: float,
    freshness: float,
    repetition_penalty: float = 0.0,
) -> tuple[float, str, list[dict[str, Any]]]:
    raw_map = {
        "skill_gap": max(0.0, min(1.0, skill_gap)),
        "urgency": max(0.0, min(1.0, urgency)),
        "proficiency_fit": max(0.0, min(1.0, proficiency_fit)),
        "goal_fit": max(0.0, min(1.0, goal_fit)),
        "freshness": max(0.0, min(1.0, freshness)),
    }
    factors = []
    total = 0.0
    for key, weight in WEIGHTS.items():
        contrib = round(raw_map[key] * weight, 1)
        total += contrib
        factors.append({
            "key": key,
            "label": FACTOR_LABELS[key],
            "weight": weight,
            "raw_score": round(raw_map[key], 2),
            "contribution": contrib,
        })
    final_score = round(max(0.0, min(100.0, total - repetition_penalty)), 1)
    priority = "high" if final_score >= 72.0 else "medium" if final_score >= 48.0 else "low"
    return final_score, priority, factors


def _as_utc(dt: datetime) -> datetime:
    """Normalize naive datetimes (e.g., from SQLite) to UTC-aware for safe comparisons."""
    return dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt


def _recent_counts(profile: LanguageProfile) -> tuple[set[tuple[str, str]], dict[str, int]]:
    """Return items completed successfully in the last 24h and per-skill recent activity counts."""
    cutoff = _as_utc(profile.now_at) - timedelta(hours=RECENT_WINDOW_HOURS)
    recent_success: set[tuple[str, str]] = set()
    recent_skill_counts: dict[str, int] = {}

    for a in profile.activities:
        if _as_utc(a["created_at"]) >= cutoff:
            sk = "grammar" if a["kind"] == "quiz" else "vocabulary"
            recent_skill_counts[sk] = recent_skill_counts.get(sk, 0) + 1
            if a["total"] > 0 and (a["score"] / a["total"]) >= 0.7:
                recent_success.add((sk, a["ref"]))

    for s in profile.skill_attempts:
        if _as_utc(s["created_at"]) >= cutoff:
            sk = s["skill"]
            recent_skill_counts[sk] = recent_skill_counts.get(sk, 0) + 1
            if sk == "speaking":
                if s["score"] >= 2:
                    recent_success.add((sk, s["item"]))
            elif s["total"] > 0 and (s["score"] / s["total"]) >= 0.7:
                recent_success.add((sk, s["item"]))

    return recent_success, recent_skill_counts


def _build_onboarding_response(
    *,
    minutes_today: int,
    streak: int,
    usual_time: str | None,
) -> dict[str, Any]:
    """Sensible cold-start recommendations when the user has not enrolled in any language yet."""
    setup_score, setup_prio, setup_factors = _score_candidate(
        skill_gap=0.70, urgency=1.0, proficiency_fit=0.95, goal_fit=0.95, freshness=1.0,
    )
    placement_score, placement_prio, placement_factors = _score_candidate(
        skill_gap=0.65, urgency=0.80, proficiency_fit=0.90, goal_fit=0.85, freshness=1.0,
    )
    items = [
        {
            "id": "onboarding:choose_language",
            "category": "onboarding",
            "skill": "general",
            "language": None,
            "title": "Chọn ngôn ngữ và tạo lộ trình học",
            "subtitle": "Hỗ trợ 7 ngôn ngữ (CEFR, JLPT, HSK, TOPIK)",
            "link": "/dashboard",
            "score": setup_score,
            "priority": setup_prio,
            "estimated_minutes": 3,
            "reason": "Bạn chưa đăng ký ngôn ngữ nào. Hãy chọn ngôn ngữ, trình độ và mục tiêu mỗi ngày để nhận gợi ý cá nhân hóa.",
            "factors": setup_factors,
            "tags": ["Bắt đầu", "3 phút"],
        },
        {
            "id": "en:placement:start",
            "category": "placement",
            "skill": "general",
            "language": "en",
            "title": "Làm bài kiểm tra xếp lớp Tiếng Anh",
            "subtitle": "Ước tính nhanh trình độ A1–B1 qua 4 kỹ năng",
            "link": "/placement",
            "score": placement_score,
            "priority": placement_prio,
            "estimated_minutes": 8,
            "reason": "Nếu bạn muốn học Tiếng Anh, bài xếp lớp giúp xác định chính xác trình độ và kỹ năng mạnh/yếu ngay từ đầu.",
            "factors": placement_factors,
            "tags": ["Xếp lớp", "8 phút"],
        },
    ]
    return {
        "language": None,
        "language_name": None,
        "framework": None,
        "level": None,
        "proficiency_tier": "beginner",
        "enrolled_languages": [],
        "daily_context": {
            "minutes_today": minutes_today,
            "daily_minutes": 20,
            "remaining_minutes": max(0, 20 - minutes_today),
            "streak": streak,
            "goal": "",
            "usual_time": usual_time,
        },
        "skill_overview": {},
        "recommended_for_you": items,
        "continue_learning": [],
        "improve_weak_skills": [],
        "daily_suggestions": items,
        "review_recommendations": [],
        "engine_meta": {
            "algorithm": ENGINE_ALGORITHM,
            "version": ENGINE_VERSION,
            "data_sufficiency": "none",
            "total_signals": 0,
            "weights": WEIGHTS,
        },
    }


def _diverse_rank(candidates: list[dict[str, Any]], limit: int) -> list[dict[str, Any]]:
    """Select up to `limit` unique items while promoting category and skill diversity."""
    remaining = sorted(candidates, key=lambda c: (-c["score"], c["id"]))
    selected: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    cat_counts: dict[str, int] = {}
    skill_counts: dict[str, int] = {}

    while remaining and len(selected) < limit:
        best_idx = 0
        best_adjusted = -1e9
        for idx, cand in enumerate(remaining):
            if cand["id"] in seen_ids:
                continue
            penalty = (
                cat_counts.get(cand["category"], 0) * DIVERSITY_SAME_CATEGORY_PENALTY
                + skill_counts.get(cand["skill"], 0) * DIVERSITY_SAME_SKILL_PENALTY
            )
            adjusted = cand["score"] - penalty
            if adjusted > best_adjusted:
                best_adjusted = adjusted
                best_idx = idx
        chosen = remaining.pop(best_idx)
        if chosen["id"] in seen_ids:
            continue
        seen_ids.add(chosen["id"])
        cat_counts[chosen["category"]] = cat_counts.get(chosen["category"], 0) + 1
        skill_counts[chosen["skill"]] = skill_counts.get(chosen["skill"], 0) + 1
        selected.append(chosen)

    return selected


def _public_item(c: dict[str, Any]) -> dict[str, Any]:
    """Strip internal-only flags before returning to API consumers."""
    return {k: v for k, v in c.items() if not k.startswith("_")}


def build_recommendations(
    profile: LanguageProfile | None,
    *,
    enrolled_languages: list[dict[str, str]],
    limit: int = 6,
    minutes_today: int = 0,
    streak: int = 0,
    usual_time: str | None = None,
) -> dict[str, Any]:
    """Generate personalized, explainable recommendations for a user's selected language."""
    if profile is None:
        return _build_onboarding_response(
            minutes_today=minutes_today, streak=streak, usual_time=usual_time,
        )

    lang = profile.language
    fw = profile.framework
    lvl = profile.level
    tier = proficiency_tier(fw, lvl)
    lang_name = LANGUAGES.get(lang, (lang.upper(), {}))[0]
    overview = _skill_overview(profile)
    recent_success, recent_skill_counts = _recent_counts(profile)

    total_signals = (
        len(profile.completed_lessons)
        + len(profile.word_states)
        + len(profile.activities)
        + len(profile.skill_attempts)
        + len(profile.placements)
    )
    data_sufficiency = (
        "none" if total_signals == 0 else "low" if total_signals < 5 else "sufficient"
    )

    candidates: list[dict[str, Any]] = []
    seen_candidate_ids: set[str] = set()

    def add_candidate(
        *,
        cid: str,
        category: str,
        skill: str,
        title: str,
        subtitle: str,
        link: str,
        estimated_minutes: int,
        reason: str,
        urgency: float,
        freshness: float,
        tags: list[str],
        ref_key: str = "",
        is_continue: bool = False,
        is_review: bool = False,
        custom_skill_gap: float | None = None,
    ) -> None:
        if cid in seen_candidate_ids:
            return
        seen_candidate_ids.add(cid)

        skill_gap = _skill_gap_raw(skill, overview) if custom_skill_gap is None else custom_skill_gap
        prof_fit = _tier_alignment(tier, category, skill)
        goal_fit = _goal_fit_raw(profile, skill, estimated_minutes)

        rep_penalty = 0.0
        if not is_review and not is_continue:
            if ref_key and (skill, ref_key) in recent_success:
                rep_penalty += REPETITION_PENALTY_ITEM
            if recent_skill_counts.get(skill, 0) >= 3:
                rep_penalty += REPETITION_PENALTY_SKILL

        score, priority, factors = _score_candidate(
            skill_gap=skill_gap,
            urgency=urgency,
            proficiency_fit=prof_fit,
            goal_fit=goal_fit,
            freshness=freshness,
            repetition_penalty=rep_penalty,
        )
        candidates.append({
            "id": cid,
            "category": category,
            "skill": skill,
            "language": lang,
            "title": title,
            "subtitle": subtitle,
            "link": link,
            "score": score,
            "priority": priority,
            "estimated_minutes": estimated_minutes,
            "reason": reason,
            "factors": factors,
            "tags": tags,
            "_is_continue": is_continue,
            "_is_review": is_review,
        })

    # 1. NEXT LESSON (from catalog.lesson_keys — never recommend completed lessons)
    all_keys = lesson_keys(lang, fw, lvl)
    next_lesson_key = next((k for k in all_keys if k not in profile.completed_lessons), None)
    completed_count = sum(1 for k in all_keys if k in profile.completed_lessons)
    if next_lesson_key:
        topic_id, unit_id, lesson_kind = next_lesson_key.split("|")[3:]
        lesson_skill = {"vocab": "vocabulary", "grammar": "grammar", "practice": "general"}.get(lesson_kind, "general")
        topic_name = TOPICS[topic_id]
        unit_name = UNITS[unit_id]
        lesson_name = LESSONS[lesson_kind]
        if completed_count == 0:
            reason = f"Đây là bài học mở đầu của lộ trình {lang_name} ({lvl}). Bắt đầu từ đây để mở khóa các bài tiếp theo."
            urgency = 0.85
        else:
            reason = f"Bạn đã hoàn thành {completed_count}/{len(all_keys)} bài ở trình độ {lvl}. Tiếp tục bài kế tiếp trong chủ đề {topic_name}."
            urgency = 0.88
        add_candidate(
            cid=f"{lang}:lesson:{next_lesson_key}",
            category="lesson",
            skill=lesson_skill,
            title=f"Bài tiếp theo: {lesson_name}",
            subtitle=f"{topic_name} · {unit_name} ({lvl})",
            link="/dashboard",
            estimated_minutes=8,
            reason=reason,
            urgency=urgency,
            freshness=1.0,
            tags=["Lộ trình", f"{completed_count}/{len(all_keys)} bài", "8 phút"],
            is_continue=True,
        )
    elif all_keys:
        # All lessons in current level are done: suggest advancing to next level if one exists
        fw_levels = LANGUAGES.get(lang, ("", {}))[1].get(fw, [])
        if lvl in fw_levels and fw_levels.index(lvl) + 1 < len(fw_levels):
            next_lvl = fw_levels[fw_levels.index(lvl) + 1]
            add_candidate(
                cid=f"{lang}:lesson:advance:{next_lvl}",
                category="lesson",
                skill="general",
                title=f"Nâng trình độ lên {next_lvl}",
                subtitle=f"Bạn đã xong toàn bộ {len(all_keys)} bài ở {lvl}",
                link="/dashboard",
                estimated_minutes=5,
                reason=f"Bạn đã hoàn thành 100% bài học trong lộ trình {lang_name} {lvl}. Hãy chuyển lên {next_lvl} để tiếp tục tiến bộ.",
                urgency=0.90,
                freshness=1.0,
                tags=["Thăng cấp", next_lvl],
                is_continue=True,
                custom_skill_gap=0.75,
            )

    # 2. PLACEMENT TEST (only if language has a real placement bank)
    if lang in BANKS:
        if profile.has_open_placement:
            add_candidate(
                cid=f"{lang}:placement:resume",
                category="placement",
                skill="general",
                title=f"Tiếp tục bài xếp lớp {lang_name}",
                subtitle=f"Đã trả lời {profile.open_placement_answered}/12 câu",
                link="/placement",
                estimated_minutes=5,
                reason="Bạn đang làm dở bài kiểm tra xếp lớp. Hoàn thành nốt để hệ thống đánh giá chính xác trình độ hiện tại.",
                urgency=0.96,
                freshness=0.95,
                tags=["Đang làm dở", "5 phút"],
                is_continue=True,
                custom_skill_gap=0.72,
            )
        elif not profile.placements:
            add_candidate(
                cid=f"{lang}:placement:start",
                category="placement",
                skill="general",
                title=f"Làm bài xếp lớp {lang_name}",
                subtitle="Đánh giá 4 kỹ năng: Từ vựng, Ngữ pháp, Đọc, Nghe",
                link="/placement",
                estimated_minutes=8,
                reason=f"Bạn chưa có kết quả xếp lớp cho {lang_name}. Bài kiểm tra thích ứng giúp xác định điểm mạnh/yếu chính xác hơn.",
                urgency=0.78 if total_signals == 0 else 0.62,
                freshness=1.0,
                tags=["Xếp lớp", "8 phút"],
                custom_skill_gap=0.70,
            )

    # 3. COURSE CONTENT: VOCABULARY & GRAMMAR (strictly grounded in content.COURSES)
    course = COURSES.get((lang, fw, lvl))
    if course:
        course_word_ids = {f"{lang}:{w[0]}" for w in course["words"]}
        ws_map = {w["word_id"]: w for w in profile.word_states if w["word_id"] in course_word_ids}

        now_utc = _as_utc(profile.now_at)
        due_words = [
            wid for wid, w in ws_map.items()
            if w["due_at"] is not None and _as_utc(w["due_at"]) <= now_utc
        ]
        unseen_words = [
            wid for wid in course_word_ids
            if wid not in ws_map or ws_map[wid]["due_at"] is None
        ]
        struggling_or_fav = [
            wid for wid, w in ws_map.items()
            if wid not in due_words and (w["box"] <= 1 or w["favorite"])
        ]

        if due_words or profile.unified_vocab_due > 0:
            due_total = max(len(due_words), profile.unified_vocab_due)
            add_candidate(
                cid=f"{lang}:review:vocab_due",
                category="review",
                skill="vocabulary",
                title=f"Ôn {due_total} từ vựng đến hạn",
                subtitle=f"Chủ đề: {course['topic']} ({lvl})",
                link="/study",
                estimated_minutes=max(3, min(10, due_total * 2)),
                reason=f"Lịch ôn ngắt quãng của {due_total} từ đã đến hạn. Ôn ngay giúp giữ trí nhớ dài hạn.",
                urgency=0.98,
                freshness=0.90,
                tags=["Ôn tập SRS", f"{due_total} từ"],
                is_review=True,
            )

        if unseen_words:
            vocab_info = overview["vocabulary"]
            if vocab_info["status"] == "weak":
                reason = f"Độ chính xác Từ vựng hiện là {vocab_info['accuracy']}% (dưới ngưỡng {WEAK}%). Học và ôn {len(unseen_words)} từ mới ở chủ đề {course['topic']}."
            elif total_signals == 0:
                reason = f"Bắt đầu với {len(unseen_words)} thẻ từ vựng nền tảng cho chủ đề {course['topic']} ({lvl})."
            else:
                reason = f"Còn {len(unseen_words)}/{len(course_word_ids)} từ chưa học trong chủ đề {course['topic']}."
            add_candidate(
                cid=f"{lang}:vocabulary:{lvl}",
                category="vocabulary",
                skill="vocabulary",
                title=f"Luyện từ vựng: {course['topic']}",
                subtitle=f"{len(unseen_words)} từ mới · Flashcard & phát âm",
                link="/study",
                estimated_minutes=5,
                reason=reason,
                urgency=0.76 if not due_words else 0.58,
                freshness=1.0,
                tags=["Từ vựng", f"{len(unseen_words)} từ mới", "5 phút"],
                ref_key=f"vocab:{lvl}",
            )
        elif struggling_or_fav:
            add_candidate(
                cid=f"{lang}:review:vocab_reinforce",
                category="review",
                skill="vocabulary",
                title=f"Củng cố {len(struggling_or_fav)} từ hay quên / yêu thích",
                subtitle=f"Chủ đề: {course['topic']} ({lvl})",
                link="/study",
                estimated_minutes=4,
                reason="Các từ này có độ thành thạo thấp hoặc được bạn đánh dấu yêu thích — ôn lại giúp tránh quên.",
                urgency=0.72,
                freshness=0.82,
                tags=["Ôn tập", "Từ yêu thích"],
                is_review=True,
            )

        # Grammar quiz
        grammar_title = course["grammar"]["title"]
        quiz_logs = [
            a for a in profile.activities
            if a["kind"] == "quiz" and a["ref"] == grammar_title
        ]
        latest_quiz = max(quiz_logs, key=lambda a: a["created_at"]) if quiz_logs else None
        passed_quiz = any(a["total"] > 0 and a["score"] * 10 >= a["total"] * 7 for a in quiz_logs)

        if not quiz_logs:
            gram_info = overview["grammar"]
            reason = (
                f"Độ chính xác Ngữ pháp là {gram_info['accuracy']}% (dưới {WEAK}%). Làm bài quiz “{grammar_title}” để củng cố."
                if gram_info["status"] == "weak"
                else f"Bạn chưa làm bài kiểm tra ngữ pháp “{grammar_title}” ở trình độ {lvl}."
            )
            add_candidate(
                cid=f"{lang}:grammar:{lvl}",
                category="grammar",
                skill="grammar",
                title=f"Bài tập ngữ pháp: {grammar_title}",
                subtitle=f"Quiz {len(course['grammar']['questions'])} câu · {lvl}",
                link="/study",
                estimated_minutes=6,
                reason=reason,
                urgency=0.74,
                freshness=1.0,
                tags=["Ngữ pháp", "6 phút"],
                ref_key=grammar_title,
            )
        elif not passed_quiz and latest_quiz is not None:
            pct = round(100 * latest_quiz["score"] / max(1, latest_quiz["total"]))
            add_candidate(
                cid=f"{lang}:review:grammar:{lvl}",
                category="review",
                skill="grammar",
                title=f"Làm lại ngữ pháp: {grammar_title}",
                subtitle=f"Lần gần nhất đạt {latest_quiz['score']}/{latest_quiz['total']} ({pct}%)",
                link="/study",
                estimated_minutes=6,
                reason=f"Lần làm trước chỉ đạt {pct}% (chưa đạt mốc 70%). Ôn lại lý thuyết và thử lại để nắm chắc cấu trúc.",
                urgency=0.88,
                freshness=0.80,
                tags=["Ôn tập", "Cần đạt ≥70%"],
                ref_key=grammar_title,
                is_review=True,
            )
        elif latest_quiz is not None and (_as_utc(profile.now_at) - _as_utc(latest_quiz["created_at"])) >= timedelta(days=STALE_REVIEW_DAYS):
            days_ago = (_as_utc(profile.now_at) - _as_utc(latest_quiz["created_at"])).days
            add_candidate(
                cid=f"{lang}:review:grammar_stale:{lvl}",
                category="review",
                skill="grammar",
                title=f"Ôn lại ngữ pháp: {grammar_title}",
                subtitle=f"Đã {days_ago} ngày kể từ lần luyện gần nhất",
                link="/study",
                estimated_minutes=5,
                reason=f"Bạn đã hoàn thành chủ điểm này {days_ago} ngày trước. Ôn định kỳ giúp duy trì kiến thức lâu dài.",
                urgency=0.70,
                freshness=0.75,
                tags=["Ôn định kỳ", "5 phút"],
                ref_key=grammar_title,
                is_review=True,
            )

    elif profile.unified_vocab_total > 0:
        # Unified multilingual vocabulary recommendations for all 7 languages x 41 levels
        if profile.unified_vocab_due > 0:
            add_candidate(
                cid=f"{lang}:review:unified_vocab_due",
                category="review",
                skill="vocabulary",
                title=f"Ôn {profile.unified_vocab_due} từ vựng đến hạn ({lang_name})",
                subtitle=f"Lịch ôn SRS · {lvl}",
                link="/study",
                estimated_minutes=max(3, min(10, profile.unified_vocab_due * 2)),
                reason=f"Bạn có {profile.unified_vocab_due} từ vựng {lang_name} đã đến hạn ôn tập theo lịch SRS.",
                urgency=0.98,
                freshness=0.90,
                tags=["Ôn tập SRS", f"{profile.unified_vocab_due} từ"],
                is_review=True,
            )
        unseen_unified = max(0, profile.unified_vocab_total - profile.unified_vocab_tracked)
        if unseen_unified > 0:
            add_candidate(
                cid=f"{lang}:vocabulary:unified:{lvl}",
                category="vocabulary",
                skill="vocabulary",
                title=f"Mở rộng vốn từ vựng {lang_name} ({lvl})",
                subtitle=f"{profile.unified_vocab_total} từ chuẩn hóa · Flashcard & SRS",
                link="/study",
                estimated_minutes=6,
                reason=f"Kho từ vựng thống nhất có {unseen_unified} từ chưa ôn của {lang_name}. Luyện Flashcard giúp ghi nhớ lâu dài.",
                urgency=0.76 if profile.unified_vocab_due == 0 else 0.58,
                freshness=1.0,
                tags=["Từ vựng", f"{lvl}", "6 phút"],
                ref_key=f"vocab:{lvl}",
            )
        elif profile.unified_vocab_favorites > 0:
            add_candidate(
                cid=f"{lang}:review:unified_vocab_fav",
                category="review",
                skill="vocabulary",
                title=f"Ôn lại {profile.unified_vocab_favorites} từ yêu thích ({lang_name})",
                subtitle=f"Từ đã lưu · {lvl}",
                link="/study",
                estimated_minutes=4,
                reason="Ôn lại các từ bạn đã đánh dấu yêu thích giúp duy trì phản xạ ngôn ngữ.",
                urgency=0.72,
                freshness=0.82,
                tags=["Ôn tập", "Từ yêu thích"],
                is_review=True,
            )

    # 4. FOUR SKILLS CONTENT (strictly grounded in skills.SKILLS)
    skill_pack = SKILLS.get((lang, fw, lvl))
    if skill_pack:
        attempts_by_key: dict[tuple[str, str], list[dict[str, Any]]] = {}
        for s in profile.skill_attempts:
            attempts_by_key.setdefault((s["skill"], s["item"]), []).append(s)

        # Listening & Reading
        for sk_name, label_vi, est_min in (("listening", "Luyện nghe", 6), ("reading", "Luyện đọc", 6)):
            for ex in skill_pack.get(sk_name, []):
                ex_id = ex["id"]
                logs = attempts_by_key.get((sk_name, ex_id), [])
                sk_info = overview[sk_name]
                if not logs:
                    if sk_info["status"] == "weak":
                        reason = f"Kỹ năng {SKILL_NAMES_VI[sk_name]} đang yếu ({sk_info['accuracy']}%). Thực hành bài “{ex['title']}” để cải thiện."
                    elif sk_info["status"] == "insufficient":
                        reason = f"Chưa đủ {MIN_QUESTIONS} câu để đánh giá kỹ năng {SKILL_NAMES_VI[sk_name]}. Thử bài “{ex['title']}”."
                    else:
                        reason = f"Bài {SKILL_NAMES_VI[sk_name].lower()} “{ex['title']}” phù hợp với trình độ {lvl} của bạn."
                    add_candidate(
                        cid=f"{lang}:{sk_name}:{ex_id}",
                        category=sk_name,
                        skill=sk_name,
                        title=f"{label_vi}: {ex['title']}",
                        subtitle=f"{len(ex['questions'])} câu hỏi · {lvl}",
                        link="/skills",
                        estimated_minutes=est_min,
                        reason=reason,
                        urgency=0.72 if sk_info["status"] == "weak" else 0.62,
                        freshness=1.0,
                        tags=[SKILL_NAMES_VI[sk_name], f"{est_min} phút"],
                        ref_key=ex_id,
                    )
                else:
                    latest = max(logs, key=lambda x: x["created_at"])
                    pct = round(100 * latest["score"] / max(1, latest["total"]))
                    if pct < WEAK:
                        add_candidate(
                            cid=f"{lang}:review:{sk_name}:{ex_id}",
                            category="review",
                            skill=sk_name,
                            title=f"Ôn lại {SKILL_NAMES_VI[sk_name].lower()}: {ex['title']}",
                            subtitle=f"Lần gần nhất đạt {latest['score']}/{latest['total']} ({pct}%)",
                            link="/skills",
                            estimated_minutes=est_min,
                            reason=f"Bạn đạt {pct}% ở bài “{ex['title']}” (dưới ngưỡng {WEAK}%). Làm lại để nâng độ chính xác.",
                            urgency=0.86,
                            freshness=0.80,
                            tags=["Ôn tập", SKILL_NAMES_VI[sk_name]],
                            ref_key=ex_id,
                            is_review=True,
                        )
                    elif (_as_utc(profile.now_at) - _as_utc(latest["created_at"])) >= timedelta(days=STALE_REVIEW_DAYS):
                        days_ago = (_as_utc(profile.now_at) - _as_utc(latest["created_at"])).days
                        add_candidate(
                            cid=f"{lang}:review:{sk_name}_stale:{ex_id}",
                            category="review",
                            skill=sk_name,
                            title=f"Ôn lại {SKILL_NAMES_VI[sk_name].lower()}: {ex['title']}",
                            subtitle=f"Lần luyện gần nhất cách đây {days_ago} ngày",
                            link="/skills",
                            estimated_minutes=5,
                            reason=f"Đã {days_ago} ngày từ lần cuối bạn luyện bài này. Ôn lại giúp duy trì phản xạ {SKILL_NAMES_VI[sk_name].lower()}.",
                            urgency=0.66,
                            freshness=0.74,
                            tags=["Ôn định kỳ", SKILL_NAMES_VI[sk_name]],
                            ref_key=ex_id,
                            is_review=True,
                        )

        # Speaking (uses listening dialogues as prompts, matching api/skills.py)
        for ex in skill_pack.get("listening", []):
            ex_id = ex["id"]
            sp_logs = attempts_by_key.get(("speaking", ex_id), [])
            if not sp_logs:
                add_candidate(
                    cid=f"{lang}:speaking:{ex_id}",
                    category="speaking",
                    skill="speaking",
                    title=f"Luyện nói theo mẫu: {ex['title']}",
                    subtitle=f"{len(ex['lines'])} câu hội thoại · Ghi âm & tự đánh giá",
                    link="/skills",
                    estimated_minutes=5,
                    reason="Bạn chưa luyện nói bài hội thoại này. Thực hành đọc theo mẫu giúp cân bằng kỹ năng sản sinh ngôn ngữ.",
                    urgency=0.58,
                    freshness=1.0,
                    tags=["Nói", "5 phút"],
                    ref_key=ex_id,
                )
            else:
                latest_sp = max(sp_logs, key=lambda x: x["created_at"])
                if latest_sp["score"] <= 1:
                    add_candidate(
                        cid=f"{lang}:review:speaking:{ex_id}",
                        category="review",
                        skill="speaking",
                        title=f"Luyện lại kỹ năng nói: {ex['title']}",
                        subtitle="Lần trước bạn tự đánh giá: Cần luyện thêm",
                        link="/skills",
                        estimated_minutes=5,
                        reason="Bạn tự đánh giá lượt nói gần nhất ở mức “Cần luyện”. Thử ghi âm lại để cải thiện độ trôi chảy.",
                        urgency=0.78,
                        freshness=0.82,
                        tags=["Ôn tập", "Nói"],
                        ref_key=ex_id,
                        is_review=True,
                    )

        # Writing (prioritize unfinished drafts in Continue Learning!)
        for task in skill_pack.get("writing", []):
            t_id = task["id"]
            draft_key = f"{lang}:{t_id}"
            draft_text = profile.writing_drafts.get(draft_key, "").strip()
            wr_logs = attempts_by_key.get(("writing", t_id), [])
            latest_wr = max(wr_logs, key=lambda x: x["created_at"]) if wr_logs else None
            has_unsubmitted_draft = bool(draft_text) and (
                latest_wr is None or latest_wr.get("text", "").strip() != draft_text
            )

            if has_unsubmitted_draft:
                add_candidate(
                    cid=f"{lang}:writing:draft:{t_id}",
                    category="writing",
                    skill="writing",
                    title=f"Hoàn thành bản nháp viết: {task['kind']}",
                    subtitle=task["prompt"],
                    link="/skills",
                    estimated_minutes=7,
                    reason="Bạn đã lưu bản nháp cho bài viết này nhưng chưa nộp. Tiếp tục hoàn thiện để nhận kiểm tra tiêu chí.",
                    urgency=0.94,
                    freshness=0.95,
                    tags=["Bản nháp dở dang", "Viết"],
                    ref_key=t_id,
                    is_continue=True,
                )
            elif not wr_logs:
                wr_info = overview["writing"]
                reason = (
                    f"Kỹ năng Viết đang cần cải thiện ({wr_info['accuracy']}%). Thực hành bài “{task['kind']}”."
                    if wr_info["status"] == "weak"
                    else f"Bạn chưa thử bài viết “{task['kind']}” ở trình độ {lvl}."
                )
                add_candidate(
                    cid=f"{lang}:writing:{t_id}",
                    category="writing",
                    skill="writing",
                    title=f"Luyện viết ({task['kind']})",
                    subtitle=task["prompt"],
                    link="/skills",
                    estimated_minutes=8,
                    reason=reason,
                    urgency=0.68 if wr_info["status"] == "weak" else 0.56,
                    freshness=1.0,
                    tags=["Viết", "8 phút"],
                    ref_key=t_id,
                )
            elif latest_wr is not None:
                pct = round(100 * latest_wr["score"] / max(1, latest_wr["total"]))
                if pct < WEAK:
                    add_candidate(
                        cid=f"{lang}:review:writing:{t_id}",
                        category="review",
                        skill="writing",
                        title=f"Cải thiện bài viết ({task['kind']})",
                        subtitle=f"Lần gần nhất đạt {latest_wr['score']}/{latest_wr['total']} tiêu chí ({pct}%)",
                        link="/skills",
                        estimated_minutes=7,
                        reason=f"Bài viết gần nhất đạt {pct}% tiêu chí hình thức (dưới {WEAK}%). Sửa lại bài để đáp ứng đủ yêu cầu.",
                        urgency=0.84,
                        freshness=0.80,
                        tags=["Ôn tập", "Viết"],
                        ref_key=t_id,
                        is_review=True,
                    )

    # 5. Assemble structured dashboard sections
    recommended_for_you = [_public_item(c) for c in _diverse_rank(candidates, limit=limit)]

    continue_learning = [
        _public_item(c)
        for c in sorted((c for c in candidates if c["_is_continue"]), key=lambda x: (-x["score"], x["id"]))[:4]
    ]

    weak_skills = {sk for sk, v in overview.items() if v["status"] == "weak"}
    insufficient_skills = {sk for sk, v in overview.items() if v["status"] == "insufficient"}
    target_skills = weak_skills if weak_skills else insufficient_skills
    improve_weak_skills = [
        _public_item(c)
        for c in _diverse_rank(
            [c for c in candidates if c["skill"] in target_skills],
            limit=4,
        )
    ]

    review_recommendations = [
        _public_item(c)
        for c in sorted((c for c in candidates if c["_is_review"]), key=lambda x: (-x["score"], x["id"]))[:5]
    ]

    # Daily learning suggestions: fit remaining daily minutes cleanly
    remaining_minutes = max(0, profile.daily_minutes - profile.minutes_today)
    budget = remaining_minutes if remaining_minutes > 0 else min(15, profile.daily_minutes)
    daily_suggestions: list[dict[str, Any]] = []
    used_minutes = 0
    for item in _diverse_rank(candidates, limit=max(limit, 8)):
        if len(daily_suggestions) >= 4:
            break
        est = item["estimated_minutes"]
        if not daily_suggestions or used_minutes + est <= budget + 3:
            daily_suggestions.append(_public_item(item))
            used_minutes += est

    return {
        "language": lang,
        "language_name": lang_name,
        "framework": fw,
        "level": lvl,
        "proficiency_tier": tier,
        "enrolled_languages": enrolled_languages,
        "daily_context": {
            "minutes_today": profile.minutes_today,
            "daily_minutes": profile.daily_minutes,
            "remaining_minutes": remaining_minutes,
            "streak": profile.streak,
            "goal": profile.goal,
            "usual_time": profile.usual_time,
        },
        "skill_overview": overview,
        "recommended_for_you": recommended_for_you,
        "continue_learning": continue_learning,
        "improve_weak_skills": improve_weak_skills,
        "daily_suggestions": daily_suggestions,
        "review_recommendations": review_recommendations,
        "engine_meta": {
            "algorithm": ENGINE_ALGORITHM,
            "version": ENGINE_VERSION,
            "data_sufficiency": data_sufficiency,
            "total_signals": total_signals,
            "weights": WEIGHTS,
        },
    }
