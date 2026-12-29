"""Automated tests for BEARLINGO Part 16 – 7 Languages x 41 Levels, Content Quality Gate & Assessments."""

from __future__ import annotations

from sqlalchemy import select, update

from app.db.session import SessionLocal
from app.models.curriculum import (
    Curriculum,
    CurriculumExercise,
    CurriculumLesson,
    UserCurriculumLessonProgress,
    UserExerciseSubmission,
)
from app.models.user import User
from app.services.content_validator import validate_curriculum
from app.services.curriculum_packs import part16_groups
from app.services.curriculum_seed import sync_part16_group_expansions
from tests.test_auth import clean, signed_in  # noqa: F401


def _set_role(email: str, role: str) -> None:
    with SessionLocal.begin() as db:
        db.execute(update(User).where(User.email == email).values(role=role))


def test_part16_all_7_languages_and_41_levels_100_percent_covered():
    client = signed_in("p16_coverage@example.com")
    res = client.get("/api/v1/curriculum/coverage")
    assert res.status_code == 200
    data = res.json()
    totals = data["totals"]
    assert totals["languages"] == 7
    assert totals["levels"] == 41
    assert totals["levels_with_published_curriculum"] == 41
    assert totals["coverage_percent"] == 100
    assert totals["quality_checked_percent"] == 100
    assert totals["lessons"] >= 98
    assert totals["exercises"] >= 434

    expected = {"en": 6, "zh": 6, "ja": 5, "ko": 6, "fr": 6, "de": 6, "es": 6}
    actual = {lg["language_code"]: lg["covered_levels"] for lg in data["languages"]}
    assert actual == expected


def test_part16_automated_content_validation_and_zero_duplicates():
    # Ensure seeded
    client = signed_in("p16_validator@example.com")
    assert client.get("/api/v1/curriculum/coverage").status_code == 200

    with SessionLocal() as db:
        currs = db.scalars(select(Curriculum)).all()
        assert len(currs) == 41
        for c in currs:
            rep = validate_curriculum(db, c)
            assert rep["passed"] is True, f"Curriculum {c.slug} failed validation: {rep['issues']}"

        lessons = db.scalars(select(CurriculumLesson)).all()
        slugs = [l.slug for l in lessons]
        assert len(slugs) == len(set(slugs)), "Duplicate lesson slugs detected"

        exercises = db.scalars(select(CurriculumExercise)).all()
        prompts = [e.prompt.strip().lower() for e in exercises]
        assert len(prompts) == len(set(prompts)), "Duplicate exercise prompts detected"


def test_part16_unit_and_final_assessments_with_idempotency():
    learner = signed_in("p16_assess@example.com")
    detail = learner.get("/api/v1/curriculum/curricula/ja-n1-academic-discourse").json()
    assert detail["final_assessment_count"] >= 1
    unit = detail["modules"][0]["units"][0]
    assert unit["unit_assessment_count"] >= 1

    # 1. Unit Assessment
    u_get = learner.get(f"/api/v1/curriculum/units/{unit['id']}/assessment")
    assert u_get.status_code == 200
    u_exs = u_get.json()["exercises"]
    assert len(u_exs) >= 1
    assert all("correct_answer" not in e for e in u_exs)

    with SessionLocal() as db:
        u_ans = {}
        for e in u_exs:
            row = db.get(CurriculumExercise, e["id"])
            u_ans[str(row.id)] = row.correct_answer["value"]

    u_sub = learner.post(
        f"/api/v1/curriculum/units/{unit['id']}/assessment/submit",
        json={"answers": u_ans, "idempotency_key": "p16-unit-1"},
    )
    assert u_sub.status_code == 200
    assert u_sub.json()["passed"] is True
    assert u_sub.json()["score_percent"] == 100

    # Idempotent replay
    u_rep = learner.post(
        f"/api/v1/curriculum/units/{unit['id']}/assessment/submit",
        json={"answers": u_ans, "idempotency_key": "p16-unit-1"},
    )
    assert u_rep.status_code == 200
    assert u_rep.json()["idempotent_replay"] is True

    # 2. Final Assessment
    f_get = learner.get(f"/api/v1/curriculum/curricula/{detail['id']}/final-assessment")
    assert f_get.status_code == 200
    f_exs = f_get.json()["exercises"]
    assert len(f_exs) >= 1

    with SessionLocal() as db:
        f_ans = {}
        for e in f_exs:
            row = db.get(CurriculumExercise, e["id"])
            f_ans[str(row.id)] = row.correct_answer["value"]

    f_sub = learner.post(
        f"/api/v1/curriculum/curricula/{detail['id']}/final-assessment/submit",
        json={"answers": f_ans, "idempotency_key": "p16-final-1"},
    )
    assert f_sub.status_code == 200
    assert f_sub.json()["passed"] is True
    assert f_sub.json()["score_percent"] == 100


def test_part16_admin_review_workflow_and_quality_validation_gate():
    admin = signed_in("p16_admin@example.com")
    _set_role("p16_admin@example.com", "admin")

    levels = admin.get("/api/v1/admin/curriculum/levels?language_code=zh").json()
    hsk4 = next(lv for lv in levels if lv["code"] == "HSK 4")

    # Create empty draft -> move to review -> validate should report issues
    created = admin.post(
        "/api/v1/admin/curriculum/curricula",
        json={
            "language_code": "zh",
            "level_id": hsk4["id"],
            "title": "HSK 4 Draft Review Test",
            "description": "Testing review workflow.",
            "status": "draft",
        },
    )
    assert created.status_code == 201
    cid = created.json()["id"]

    rev = admin.patch(f"/api/v1/admin/curriculum/curricula/{cid}", json={"status": "review"})
    assert rev.status_code == 200
    assert rev.json()["status"] == "review"

    val = admin.post(f"/api/v1/admin/curriculum/curricula/{cid}/validate")
    assert val.status_code == 200
    assert val.json()["passed"] is False
    assert val.json()["issue_count"] >= 2

    qr = admin.get("/api/v1/admin/curriculum/quality-report")
    assert qr.status_code == 200
    assert qr.json()["totals"]["levels"] == 41


def test_part16_safe_expansion_preserves_user_progress_and_is_idempotent(monkeypatch):
    """Technical proof that adding modules/lessons via part16_groups/ requires no schema change,
    preserves existing user lesson progress & submissions, passes validation, and is 100% idempotent.
    """
    learner = signed_in("p16_expand_safe@example.com")
    detail = learner.get("/api/v1/curriculum/curricula/en-b1-work-opinions").json()
    existing_lesson_id = detail["modules"][0]["units"][0]["lessons"][0]["id"]

    # 1. Learner completes an existing lesson before expansion
    lesson_detail = learner.get(f"/api/v1/curriculum/lessons/{existing_lesson_id}").json()
    with SessionLocal() as db:
        ans = {}
        for ex in lesson_detail["exercises"]:
            row = db.get(CurriculumExercise, ex["id"])
            ca = row.correct_answer
            ans[str(row.id)] = ca.get("value") or (ca.get("accepted") or [""])[0] or ca.get("order") or ca.get("pairs")
    sub = learner.post(
        f"/api/v1/curriculum/lessons/{existing_lesson_id}/submit",
        json={"answers": ans, "idempotency_key": "p16-safe-expand-before"},
    )
    assert sub.status_code == 200
    assert sub.json()["passed"] is True

    # 2. Simulate future curriculum expansion (new module + unit + lesson + 2 exercises) with zero schema changes
    expanded_map = {
        "en-b1-work-opinions": {
            "modules": [
                {
                    "title": "Chương Mở rộng Kiểm thử: Thuyết trình B1",
                    "description": "Chương mở rộng dùng để chứng minh khả năng thêm nội dung an toàn không mất tiến độ.",
                    "objectives": ["Mở đầu và kết thúc bài thuyết trình B1 rõ ràng"],
                    "units": [
                        {
                            "title": "Unit Mở rộng: Signposting Phrases",
                            "description": "Cụm từ chuyển ý trong thuyết trình.",
                            "lessons": [
                                {
                                    "slug": "en-b1-safe-expansion-proof-lesson",
                                    "title": "Cụm từ chuyển ý trong thuyết trình B1",
                                    "skill_focus": "speaking",
                                    "objective": "Sử dụng chính xác 3 cụm từ chuyển ý cơ bản khi thuyết trình tiếng Anh B1.",
                                    "estimated_minutes": 15,
                                    "content": {
                                        "vocabulary": [
                                            {"word": "to begin with", "reading": "/tuː bɪˈɡɪn wɪð/", "pos": "phrase", "meaning": "trước hết", "example": "To begin with, let's review Q1 results.", "example_vi": "Trước hết, hãy xem kết quả Quý 1."},
                                        ]
                                    },
                                    "exercises": [
                                        {
                                            "exercise_type": "multiple_choice",
                                            "prompt": "[Safe Expansion Proof] Choose the best opening signpost for a B1 presentation:",
                                            "payload": {"options": ["To begin with, let's look at the agenda.", "Finally, hello everyone.", "However, my name is Nam.", "Because of the agenda."]},
                                            "correct_answer": {"value": "To begin with, let's look at the agenda."},
                                            "explanation": "'To begin with' dùng để mở đầu luận điểm đầu tiên trong bài thuyết trình.",
                                        },
                                        {
                                            "exercise_type": "true_false",
                                            "prompt": "[Safe Expansion Proof] True or False: 'To sum up' is used to conclude a presentation.",
                                            "payload": {"statement": "To sum up concludes a presentation."},
                                            "correct_answer": {"value": "true"},
                                            "explanation": "Đúng — 'To sum up' dùng để tóm tắt và kết thúc bài trình bày.",
                                        },
                                    ],
                                }
                            ],
                        }
                    ],
                }
            ]
        }
    }
    monkeypatch.setattr(part16_groups, "ALL_PART16_GROUP_EXPANSIONS", expanded_map)

    with SessionLocal() as db:
        first_run = sync_part16_group_expansions(db)
        assert first_run == {"modules": 1, "units": 1, "lessons": 1, "exercises": 2}

        # 3. Re-running expansion must be 100% idempotent
        second_run = sync_part16_group_expansions(db)
        assert second_run == {"modules": 0, "units": 0, "lessons": 0, "exercises": 0}

        # 4. Existing user progress & submissions are completely preserved
        user = db.scalar(select(User).where(User.email == "p16_expand_safe@example.com"))
        prog = db.scalar(
            select(UserCurriculumLessonProgress).where(
                UserCurriculumLessonProgress.user_id == user.id,
                UserCurriculumLessonProgress.lesson_id == existing_lesson_id,
            )
        )
        assert prog is not None
        assert prog.status == "completed"
        assert prog.best_score == 100
        subs = db.scalars(
            select(UserExerciseSubmission).where(
                UserExerciseSubmission.user_id == user.id,
                UserExerciseSubmission.lesson_id == existing_lesson_id,
            )
        ).all()
        assert len(subs) == 1

        # 5. Expanded curriculum passes automated quality gate
        curr = db.scalar(select(Curriculum).where(Curriculum.slug == "en-b1-work-opinions"))
        rep = validate_curriculum(db, curr)
        assert rep["passed"] is True, rep["issues"]
