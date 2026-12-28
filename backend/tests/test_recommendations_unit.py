"""Deterministic unit tests for the rule-based recommendation engine."""

from datetime import datetime, timedelta, timezone

from app.services.catalog import lesson_keys
from app.services.content import COURSES
from app.services.recommendations import (
    ENGINE_ALGORITHM,
    WEIGHTS,
    LanguageProfile,
    build_recommendations,
    proficiency_tier,
)

NOW = datetime(2026, 12, 28, 12, 0, tzinfo=timezone.utc)


def _profile(**overrides) -> LanguageProfile:
    base = dict(
        language="en",
        framework="CEFR",
        level="A1",
        daily_minutes=20,
        goal="Giao tiếp du lịch",
        now_at=NOW,
        minutes_today=0,
        streak=0,
        usual_time=None,
    )
    base.update(overrides)
    return LanguageProfile(**base)


def test_proficiency_tier_mapping():
    assert proficiency_tier("CEFR", "A1") == "beginner"
    assert proficiency_tier("CEFR", "B1") == "intermediate"
    assert proficiency_tier("CEFR", "C1") == "advanced"
    assert proficiency_tier("JLPT", "N5") == "beginner"
    assert proficiency_tier("JLPT", "N3") == "intermediate"
    assert proficiency_tier("JLPT", "N1") == "advanced"
    assert proficiency_tier("HSK 2.0", "HSK 1") == "beginner"
    assert proficiency_tier("HSK 3.0", "HSK 4") == "intermediate"
    assert proficiency_tier("HSK 3.0", "HSK 7") == "advanced"
    assert proficiency_tier("TOPIK", "TOPIK 2") == "beginner"
    assert proficiency_tier("TOPIK", "TOPIK 6") == "advanced"


def test_cold_start_no_enrolled_languages():
    res = build_recommendations(None, enrolled_languages=[], minutes_today=0, streak=0)
    assert res["language"] is None
    assert res["engine_meta"]["algorithm"] == ENGINE_ALGORITHM
    assert res["engine_meta"]["data_sufficiency"] == "none"
    assert sum(WEIGHTS.values()) == 100.0
    links = [item["link"] for item in res["recommended_for_you"]]
    assert "/dashboard" in links
    assert "/placement" in links
    assert all(item["reason"] and item["factors"] for item in res["recommended_for_you"])


def test_beginner_no_history_gets_diverse_starter_plan():
    p = _profile(language="en", framework="CEFR", level="A1")
    res = build_recommendations(
        p,
        enrolled_languages=[{"language": "en", "name": "Tiếng Anh", "framework": "CEFR", "level": "A1"}],
        limit=6,
    )
    assert res["proficiency_tier"] == "beginner"
    assert res["engine_meta"]["data_sufficiency"] == "none"
    recs = res["recommended_for_you"]
    assert len(recs) == 6
    # Unique IDs and diverse categories (at least 4 distinct categories in top 6)
    ids = [r["id"] for r in recs]
    assert len(ids) == len(set(ids))
    assert len({r["category"] for r in recs}) >= 4
    # First unlocked lesson is in continue_learning
    assert any(c["category"] == "lesson" for c in res["continue_learning"])


def test_intermediate_and_advanced_users_only_get_available_content():
    # en B1 now has full interactive COURSES + SKILLS content, so intermediate gets rich diverse activities
    inter = build_recommendations(
        _profile(language="en", framework="CEFR", level="B1"),
        enrolled_languages=[{"language": "en", "name": "Tiếng Anh", "framework": "CEFR", "level": "B1"}],
        limit=6,
    )
    assert inter["proficiency_tier"] == "intermediate"
    assert len(inter["recommended_for_you"]) == 6
    assert len({r["category"] for r in inter["recommended_for_you"]}) >= 4

    # ja N4 and zh HSK 2 also have real interactive content
    ja_n4 = build_recommendations(
        _profile(language="ja", framework="JLPT", level="N4"),
        enrolled_languages=[{"language": "ja", "name": "Tiếng Nhật", "framework": "JLPT", "level": "N4"}],
        limit=6,
    )
    assert ja_n4["proficiency_tier"] == "intermediate"
    assert any(r["category"] == "vocabulary" for r in ja_n4["recommended_for_you"])

    zh_hsk2 = build_recommendations(
        _profile(language="zh", framework="HSK 2.0", level="HSK 2"),
        enrolled_languages=[{"language": "zh", "name": "Tiếng Trung", "framework": "HSK 2.0", "level": "HSK 2"}],
        limit=6,
    )
    assert any(r["category"] == "grammar" for r in zh_hsk2["recommended_for_you"])

    # Advanced levels without COURSES/SKILLS (ja N1, en C2) fall back cleanly without fabricating content
    adv_ja = build_recommendations(
        _profile(language="ja", framework="JLPT", level="N1"),
        enrolled_languages=[{"language": "ja", "name": "Tiếng Nhật", "framework": "JLPT", "level": "N1"}],
    )
    assert adv_ja["proficiency_tier"] == "advanced"
    assert [r["category"] for r in adv_ja["recommended_for_you"]] == ["lesson"]

    adv_en = build_recommendations(
        _profile(language="en", framework="CEFR", level="C2"),
        enrolled_languages=[{"language": "en", "name": "Tiếng Anh", "framework": "CEFR", "level": "C2"}],
    )
    assert adv_en["proficiency_tier"] == "advanced"
    assert all(r["category"] in {"lesson", "placement"} for r in adv_en["recommended_for_you"])


def test_weak_skill_prioritization_and_review_items():
    grammar_title = COURSES[("en", "CEFR", "A1")]["grammar"]["title"]
    p = _profile(
        word_states=[
            {"word_id": "en:mother", "box": 0, "due_at": NOW - timedelta(hours=2), "favorite": True},
            {"word_id": "en:water", "box": 1, "due_at": NOW - timedelta(minutes=5), "favorite": False},
        ],
        activities=[
            {"kind": "quiz", "ref": grammar_title, "score": 2, "total": 5, "created_at": NOW - timedelta(hours=3)},
        ],
        skill_attempts=[
            {"level": "A1", "skill": "listening", "item": "lunch", "score": 1, "total": 6, "text": "", "created_at": NOW - timedelta(days=1)},
            {"level": "A1", "skill": "reading", "item": "family", "score": 6, "total": 6, "text": "", "created_at": NOW - timedelta(hours=2)},
        ],
        writing_drafts={"en:sentence": "My mother is"},
    )
    res = build_recommendations(
        p,
        enrolled_languages=[{"language": "en", "name": "Tiếng Anh", "framework": "CEFR", "level": "A1"}],
        limit=6,
    )
    assert res["skill_overview"]["listening"]["status"] == "weak"
    assert res["skill_overview"]["grammar"]["status"] == "weak"
    assert res["skill_overview"]["reading"]["status"] == "strong"

    # Unfinished writing draft must appear in continue_learning
    assert any(item["id"] == "en:writing:draft:sentence" for item in res["continue_learning"])

    # Due words, failed grammar quiz, and failed listening must appear in review_recommendations
    review_ids = {item["id"] for item in res["review_recommendations"]}
    assert "en:review:vocab_due" in review_ids
    assert "en:review:grammar:A1" in review_ids
    assert "en:review:listening:lunch" in review_ids

    # Weak skills section must target weak skills, not strong reading
    weak_skills_returned = {item["skill"] for item in res["improve_weak_skills"]}
    assert "reading" not in weak_skills_returned
    assert weak_skills_returned.issubset({"listening", "grammar", "vocabulary", "writing", "speaking"})


def test_completed_lessons_never_recommended_and_level_advancement():
    all_en_a1 = set(lesson_keys("en", "CEFR", "A1"))
    # Partially completed: first lesson must not be recommended
    first = lesson_keys("en", "CEFR", "A1")[0]
    second = lesson_keys("en", "CEFR", "A1")[1]
    res_partial = build_recommendations(
        _profile(completed_lessons={first}),
        enrolled_languages=[{"language": "en", "name": "Tiếng Anh", "framework": "CEFR", "level": "A1"}],
    )
    lesson_ids = [r["id"] for r in res_partial["continue_learning"] if r["category"] == "lesson"]
    assert f"en:lesson:{first}" not in lesson_ids
    assert f"en:lesson:{second}" in lesson_ids

    # Fully completed A1: recommends advancing to A2
    res_done = build_recommendations(
        _profile(completed_lessons=all_en_a1),
        enrolled_languages=[{"language": "en", "name": "Tiếng Anh", "framework": "CEFR", "level": "A1"}],
    )
    assert any(r["id"] == "en:lesson:advance:A2" for r in res_done["continue_learning"])


def test_repetition_penalty_and_dynamic_update():
    # Before completing reading: reading is fresh
    before = build_recommendations(
        _profile(),
        enrolled_languages=[{"language": "en", "name": "Tiếng Anh", "framework": "CEFR", "level": "A1"}],
        limit=10,
    )
    assert any(r["id"] == "en:reading:family" for r in before["recommended_for_you"])

    # Immediately after passing reading with 100%, it is no longer recommended as fresh or review
    after = build_recommendations(
        _profile(
            skill_attempts=[
                {"level": "A1", "skill": "reading", "item": "family", "score": 2, "total": 2, "text": "", "created_at": NOW - timedelta(minutes=10)},
            ]
        ),
        enrolled_languages=[{"language": "en", "name": "Tiếng Anh", "framework": "CEFR", "level": "A1"}],
        limit=10,
    )
    assert all(r["id"] != "en:reading:family" for r in after["recommended_for_you"])
    assert all(r["id"] != "en:review:reading:family" for r in after["review_recommendations"])


def test_multilanguage_independence():
    en_res = build_recommendations(
        _profile(language="en", framework="CEFR", level="A1"),
        enrolled_languages=[
            {"language": "en", "name": "Tiếng Anh", "framework": "CEFR", "level": "A1"},
            {"language": "ja", "name": "Tiếng Nhật", "framework": "JLPT", "level": "N5"},
        ],
    )
    ja_res = build_recommendations(
        _profile(language="ja", framework="JLPT", level="N5"),
        enrolled_languages=[
            {"language": "en", "name": "Tiếng Anh", "framework": "CEFR", "level": "A1"},
            {"language": "ja", "name": "Tiếng Nhật", "framework": "JLPT", "level": "N5"},
        ],
    )
    assert en_res["language"] == "en"
    assert ja_res["language"] == "ja"
    assert all(r["language"] == "en" for r in en_res["recommended_for_you"])
    assert all(r["language"] == "ja" for r in ja_res["recommended_for_you"])
    assert {r["id"] for r in en_res["recommended_for_you"]}.isdisjoint({r["id"] for r in ja_res["recommended_for_you"]})
