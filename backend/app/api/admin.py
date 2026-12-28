"""RBAC-protected Admin & Content Management APIs for BEARLINGO Part 13."""

from __future__ import annotations

from datetime import timedelta
from typing import Any, Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import Field
from sqlalchemy import delete, func, or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.api.ai_tutor import get_provider_manager
from app.api.deps import require_admin, require_content_staff, require_staff
from app.core.config import settings
from app.db.session import get_db
from app.models.admin_cms import (
    AdminAuditLog,
    CMSCourse,
    CMSLesson,
    CMSQuestion,
    CMSSkillContent,
    CMSVocabulary,
)
from app.models.ai_tutor import AIConversation, AIUsageLog
from app.models.gamification import (
    AchievementDefinition,
    UserAchievement,
    UserGamification,
    XPTransaction,
)
from app.models.learning import LessonProgress
from app.models.notifications import LearningReminder, Notification
from app.models.placement import PlacementAttempt
from app.models.skill import SkillAttempt
from app.models.study import Activity
from app.models.user import LoginSession, User, now
from app.schemas.user import Strict
from app.services.ai_providers import AIProviderManager
from app.services.catalog import LANGUAGES, lesson_keys
from app.services.content import COURSES
from app.services.gamification import (
    DAILY_CHALLENGE_CATALOG,
    XP_REWARDS,
    award_xp,
    ensure_achievement_definitions,
)
from app.services.notifications import create_notification
from app.services.placement import BANKS, PER_SKILL, SKILLS as PLACEMENT_SKILLS

router = APIRouter(prefix="/admin")

StatusType = Literal["draft", "published", "archived"]
RoleType = Literal["user", "content_manager", "moderator", "admin"]
SkillCmsType = Literal["grammar", "listening", "reading"]
QuestionBankType = Literal["practice", "placement"]
QuestionSkillType = Literal["vocabulary", "grammar", "listening", "reading"]


def _audit(
    db: Session,
    *,
    actor: User,
    action: str,
    target_type: str,
    target_id: str = "",
    result: str = "success",
    details: dict[str, Any] | None = None,
) -> None:
    db.add(
        AdminAuditLog(
            actor_id=actor.id,
            actor_email=actor.email,
            action=action[:64],
            target_type=target_type[:48],
            target_id=str(target_id)[:80],
            result=result,
            details=details or {},
            created_at=now(),
        )
    )


def _active_admin_count(db: Session) -> int:
    return int(
        db.scalar(
            select(func.count(User.id)).where(User.role == "admin", User.is_active.is_(True))
        )
        or 0
    )


def _validate_https_or_empty(url: str) -> str:
    cleaned = (url or "").strip()
    if cleaned and not cleaned.startswith("https://"):
        raise HTTPException(422, "URL âm thanh phải bắt đầu bằng https://.")
    return cleaned


# ---------------------------------------------------------------------------
# 13.2 – Admin Dashboard & Real Statistics
# ---------------------------------------------------------------------------


@router.get("/dashboard")
def admin_dashboard(
    days: int = Query(30, ge=1, le=365),
    _staff: User = Depends(require_staff),
    db: Session = Depends(get_db),
):
    since = now() - timedelta(days=days)
    total_users = int(db.scalar(select(func.count(User.id))) or 0)
    new_users = int(db.scalar(select(func.count(User.id)).where(User.created_at >= since)) or 0)
    active_users = int(
        db.scalar(select(func.count(User.id)).where(User.is_active.is_(True), User.last_active_at >= since)) or 0
    )

    official_lessons = len(lesson_keys("en", "CEFR", "A1"))
    cms_courses = int(db.scalar(select(func.count(CMSCourse.id))) or 0)
    cms_lessons = int(db.scalar(select(func.count(CMSLesson.id))) or 0)
    cms_vocab = int(db.scalar(select(func.count(CMSVocabulary.id))) or 0)
    cms_skills = int(db.scalar(select(func.count(CMSSkillContent.id))) or 0)
    cms_questions = int(db.scalar(select(func.count(CMSQuestion.id))) or 0)

    total_activities = int(db.scalar(select(func.count(Activity.id))) or 0)
    recent_activities = int(db.scalar(select(func.count(Activity.id)).where(Activity.created_at >= since)) or 0)
    total_skill_attempts = int(db.scalar(select(func.count(SkillAttempt.id))) or 0)
    total_lessons_done = int(db.scalar(select(func.count(LessonProgress.lesson_key))) or 0)
    total_placements = int(
        db.scalar(select(func.count(PlacementAttempt.id)).where(PlacementAttempt.finished_at.is_not(None))) or 0
    )

    ai_total_turns = int(db.scalar(select(func.count(AIUsageLog.id))) or 0)
    ai_recent_turns = int(db.scalar(select(func.count(AIUsageLog.id)).where(AIUsageLog.created_at >= since)) or 0)
    ai_errors = int(
        db.scalar(select(func.count(AIUsageLog.id)).where(AIUsageLog.status == "error", AIUsageLog.created_at >= since))
        or 0
    )

    gam_total_xp = int(db.scalar(select(func.coalesce(func.sum(UserGamification.total_xp), 0))) or 0)
    gam_unlocked = int(db.scalar(select(func.count(UserAchievement.achievement_code))) or 0)
    gam_active_streaks = int(
        db.scalar(select(func.count(UserGamification.user_id)).where(UserGamification.current_streak > 0)) or 0
    )

    notif_total = int(db.scalar(select(func.count(Notification.id))) or 0)
    notif_unread = int(db.scalar(select(func.count(Notification.id)).where(Notification.is_read.is_(False))) or 0)
    reminders_enabled = int(
        db.scalar(select(func.count(LearningReminder.user_id)).where(LearningReminder.enabled.is_(True))) or 0
    )

    return {
        "window_days": days,
        "users": {"total": total_users, "new": new_users, "active": active_users},
        "content": {
            "official_a1_lessons": official_lessons,
            "official_courses": len(COURSES),
            "cms_courses": cms_courses,
            "cms_lessons": cms_lessons,
            "cms_vocabularies": cms_vocab,
            "cms_skill_contents": cms_skills,
            "cms_questions": cms_questions,
            "total_managed_items": cms_courses + cms_lessons + cms_vocab + cms_skills + cms_questions,
        },
        "learning": {
            "total_activities": total_activities + total_skill_attempts + total_lessons_done,
            "recent_study_activities": recent_activities,
            "lessons_completed": total_lessons_done,
            "skill_attempts": total_skill_attempts,
            "placements_completed": total_placements,
        },
        "ai_tutor": {
            "total_requests": ai_total_turns,
            "recent_requests": ai_recent_turns,
            "recent_errors": ai_errors,
        },
        "gamification": {
            "total_xp_awarded": gam_total_xp,
            "achievements_unlocked": gam_unlocked,
            "active_streaks": gam_active_streaks,
        },
        "notifications": {
            "total": notif_total,
            "unread": notif_unread,
            "reminders_enabled": reminders_enabled,
        },
    }


# ---------------------------------------------------------------------------
# 13.3 – User Management (Admin only)
# ---------------------------------------------------------------------------


class UserStatusUpdate(Strict):
    is_active: bool
    reason: str = Field(default="", max_length=200)


class UserRoleUpdate(Strict):
    role: RoleType


@router.get("/users")
def list_users(
    search: str = Query("", max_length=100),
    role: RoleType | None = Query(None),
    is_active: bool | None = Query(None),
    limit: int = Query(20, ge=1, le=50),
    offset: int = Query(0, ge=0, le=5000),
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    filters = []
    q = search.strip()
    if q:
        pattern = f"%{q}%"
        filters.append(or_(User.email.ilike(pattern), User.display_name.ilike(pattern)))
    if role is not None:
        filters.append(User.role == role)
    if is_active is not None:
        filters.append(User.is_active.is_(is_active))

    total = int(db.scalar(select(func.count(User.id)).where(*filters)) or 0)
    rows = db.scalars(
        select(User).where(*filters).order_by(User.created_at.desc(), User.id.desc()).offset(offset).limit(limit)
    ).all()
    return {
        "items": [
            {
                "id": u.id,
                "email": u.email,
                "display_name": u.display_name,
                "email_verified": u.email_verified,
                "role": u.role,
                "is_active": u.is_active,
                "created_at": u.created_at,
                "last_active_at": u.last_active_at,
            }
            for u in rows
        ],
        "total": total,
        "has_more": offset + len(rows) < total,
    }


@router.get("/users/{user_id}")
def user_detail(
    user_id: int,
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    u = db.get(User, user_id)
    if not u:
        raise HTTPException(404, "Không tìm thấy người dùng.")
    lessons = int(db.scalar(select(func.count(LessonProgress.lesson_key)).where(LessonProgress.user_id == u.id)) or 0)
    activities = int(db.scalar(select(func.count(Activity.id)).where(Activity.user_id == u.id)) or 0)
    skills = int(db.scalar(select(func.count(SkillAttempt.id)).where(SkillAttempt.user_id == u.id)) or 0)
    ai_turns = int(db.scalar(select(func.count(AIUsageLog.id)).where(AIUsageLog.user_id == u.id)) or 0)
    gam = db.get(UserGamification, u.id)
    return {
        "id": u.id,
        "email": u.email,
        "display_name": u.display_name,
        "email_verified": u.email_verified,
        "role": u.role,
        "is_active": u.is_active,
        "created_at": u.created_at,
        "last_active_at": u.last_active_at,
        "stats": {
            "lessons_completed": lessons,
            "study_activities": activities,
            "skill_attempts": skills,
            "ai_tutor_requests": ai_turns,
            "total_xp": gam.total_xp if gam else 0,
            "level": gam.level if gam else 1,
            "current_streak": gam.current_streak if gam else 0,
        },
    }


@router.patch("/users/{user_id}/status")
def update_user_status(
    user_id: int,
    data: UserStatusUpdate,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    u = db.scalar(select(User).where(User.id == user_id).with_for_update())
    if not u:
        raise HTTPException(404, "Không tìm thấy người dùng.")
    if not data.is_active and u.role == "admin":
        if u.id == admin.id or _active_admin_count(db) <= 1:
            raise HTTPException(409, "Không thể khóa tài khoản Admin đang dùng hoặc Admin hoạt động cuối cùng.")
    u.is_active = data.is_active
    if not data.is_active:
        db.execute(delete(LoginSession).where(LoginSession.user_id == u.id))
    _audit(
        db,
        actor=admin,
        action="user.lock" if not data.is_active else "user.unlock",
        target_type="user",
        target_id=str(u.id),
        details={"is_active": data.is_active, "reason": data.reason},
    )
    db.commit()
    return {"id": u.id, "is_active": u.is_active}


@router.patch("/users/{user_id}/role")
def update_user_role(
    user_id: int,
    data: UserRoleUpdate,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    u = db.scalar(select(User).where(User.id == user_id).with_for_update())
    if not u:
        raise HTTPException(404, "Không tìm thấy người dùng.")
    if u.role == "admin" and data.role != "admin":
        if u.id == admin.id or _active_admin_count(db) <= 1:
            raise HTTPException(409, "Không thể hạ quyền tài khoản Admin cuối cùng hoặc chính bạn.")
    old_role = u.role
    u.role = data.role
    _audit(
        db,
        actor=admin,
        action="user.change_role",
        target_type="user",
        target_id=str(u.id),
        details={"old_role": old_role, "new_role": data.role},
    )
    db.commit()
    return {"id": u.id, "role": u.role}


# ---------------------------------------------------------------------------
# 13.4 – Course & Lesson Management
# ---------------------------------------------------------------------------


class CoursePayload(Strict):
    code: str = Field(min_length=2, max_length=60)
    language: str = Field(default="en", min_length=2, max_length=8)
    framework: str = Field(default="CEFR", min_length=2, max_length=30)
    cefr_level: str = Field(default="A1", min_length=1, max_length=20)
    title: str = Field(min_length=2, max_length=160)
    description: str = Field(default="", max_length=2000)


class LessonPayload(Strict):
    title: str = Field(min_length=2, max_length=160)
    topic: str = Field(default="", max_length=100)
    unit: str = Field(default="", max_length=100)
    lesson_type: Literal["vocab", "grammar", "practice"] = "vocab"
    sort_order: int = Field(default=0, ge=0, le=1000)
    content: dict[str, Any] = Field(default_factory=dict)


class StatusUpdate(Strict):
    status: StatusType


class ReorderLessons(Strict):
    lesson_ids: list[int] = Field(min_length=1, max_length=200)


def _ser_course(c: CMSCourse) -> dict:
    return {
        "id": c.id,
        "code": c.code,
        "language": c.language,
        "framework": c.framework,
        "cefr_level": c.cefr_level,
        "title": c.title,
        "description": c.description,
        "status": c.status,
        "created_at": c.created_at,
        "updated_at": c.updated_at,
        "published_at": c.published_at,
    }


def _ser_lesson(l: CMSLesson) -> dict:
    return {
        "id": l.id,
        "course_id": l.course_id,
        "title": l.title,
        "topic": l.topic,
        "unit": l.unit,
        "lesson_type": l.lesson_type,
        "sort_order": l.sort_order,
        "content": l.content or {},
        "status": l.status,
        "created_at": l.created_at,
        "updated_at": l.updated_at,
        "published_at": l.published_at,
    }


@router.get("/courses")
def list_courses(
    status: StatusType | None = Query(None),
    search: str = Query("", max_length=100),
    limit: int = Query(20, ge=1, le=50),
    offset: int = Query(0, ge=0, le=5000),
    _staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    filters = []
    if status:
        filters.append(CMSCourse.status == status)
    if search.strip():
        p = f"%{search.strip()}%"
        filters.append(or_(CMSCourse.title.ilike(p), CMSCourse.code.ilike(p)))
    total = int(db.scalar(select(func.count(CMSCourse.id)).where(*filters)) or 0)
    rows = db.scalars(
        select(CMSCourse).where(*filters).order_by(CMSCourse.updated_at.desc()).offset(offset).limit(limit)
    ).all()
    return {"items": [_ser_course(c) for c in rows], "total": total, "has_more": offset + len(rows) < total}


@router.post("/courses", status_code=201)
def create_course(
    data: CoursePayload,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    if data.language not in LANGUAGES:
        raise HTTPException(422, "Ngôn ngữ không thuộc danh mục hỗ trợ.")
    moment = now()
    course = CMSCourse(
        **data.model_dump(),
        status="draft",
        created_by=staff.id,
        created_at=moment,
        updated_at=moment,
    )
    db.add(course)
    try:
        db.flush()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Mã khóa học đã tồn tại.")
    _audit(db, actor=staff, action="course.create", target_type="course", target_id=str(course.id), details={"code": course.code})
    db.commit()
    db.refresh(course)
    return _ser_course(course)


@router.put("/courses/{course_id}")
def update_course(
    course_id: int,
    data: CoursePayload,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    course = db.get(CMSCourse, course_id)
    if not course:
        raise HTTPException(404, "Không tìm thấy khóa học.")
    for k, v in data.model_dump().items():
        setattr(course, k, v)
    course.updated_at = now()
    try:
        db.flush()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Mã khóa học bị trùng.")
    _audit(db, actor=staff, action="course.update", target_type="course", target_id=str(course.id))
    db.commit()
    db.refresh(course)
    return _ser_course(course)


@router.patch("/courses/{course_id}/status")
def set_course_status(
    course_id: int,
    data: StatusUpdate,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    course = db.get(CMSCourse, course_id)
    if not course:
        raise HTTPException(404, "Không tìm thấy khóa học.")
    if data.status == "published" and not course.description.strip():
        raise HTTPException(422, "Khóa học cần có mô tả trước khi xuất bản.")
    course.status = data.status
    course.updated_at = now()
    if data.status == "published":
        course.published_at = course.updated_at
    _audit(db, actor=staff, action="course.status", target_type="course", target_id=str(course.id), details={"status": data.status})
    db.commit()
    return _ser_course(course)


@router.delete("/courses/{course_id}")
def archive_or_delete_course(
    course_id: int,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    course = db.get(CMSCourse, course_id)
    if not course:
        raise HTTPException(404, "Không tìm thấy khóa học.")
    # Safe deletion: published courses are archived instead of hard-deleted
    if course.status == "published":
        course.status = "archived"
        course.updated_at = now()
        _audit(db, actor=staff, action="course.archive", target_type="course", target_id=str(course.id))
        db.commit()
        return {"message": "Khóa học đang xuất bản đã được chuyển sang Lưu trữ để bảo toàn dữ liệu.", "status": "archived"}
    db.delete(course)
    _audit(db, actor=staff, action="course.delete", target_type="course", target_id=str(course_id))
    db.commit()
    return {"message": "Đã xóa khóa học.", "status": "deleted"}


@router.get("/courses/{course_id}/lessons")
def list_lessons(
    course_id: int,
    _staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    if not db.get(CMSCourse, course_id):
        raise HTTPException(404, "Không tìm thấy khóa học.")
    rows = db.scalars(
        select(CMSLesson).where(CMSLesson.course_id == course_id).order_by(CMSLesson.sort_order.asc(), CMSLesson.id.asc())
    ).all()
    return [_ser_lesson(l) for l in rows]


@router.post("/courses/{course_id}/lessons", status_code=201)
def create_lesson(
    course_id: int,
    data: LessonPayload,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    if not db.get(CMSCourse, course_id):
        raise HTTPException(404, "Không tìm thấy khóa học.")
    moment = now()
    lesson = CMSLesson(course_id=course_id, **data.model_dump(), status="draft", created_at=moment, updated_at=moment)
    db.add(lesson)
    db.flush()
    _audit(db, actor=staff, action="lesson.create", target_type="lesson", target_id=str(lesson.id), details={"course_id": course_id})
    db.commit()
    db.refresh(lesson)
    return _ser_lesson(lesson)


@router.put("/lessons/{lesson_id}")
def update_lesson(
    lesson_id: int,
    data: LessonPayload,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    lesson = db.get(CMSLesson, lesson_id)
    if not lesson:
        raise HTTPException(404, "Không tìm thấy bài học.")
    for k, v in data.model_dump().items():
        setattr(lesson, k, v)
    lesson.updated_at = now()
    _audit(db, actor=staff, action="lesson.update", target_type="lesson", target_id=str(lesson.id))
    db.commit()
    db.refresh(lesson)
    return _ser_lesson(lesson)


@router.patch("/lessons/{lesson_id}/status")
def set_lesson_status(
    lesson_id: int,
    data: StatusUpdate,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    lesson = db.get(CMSLesson, lesson_id)
    if not lesson:
        raise HTTPException(404, "Không tìm thấy bài học.")
    if data.status == "published" and not lesson.content:
        raise HTTPException(422, "Bài học cần có nội dung trước khi xuất bản.")
    lesson.status = data.status
    lesson.updated_at = now()
    if data.status == "published":
        lesson.published_at = lesson.updated_at
    _audit(db, actor=staff, action="lesson.status", target_type="lesson", target_id=str(lesson.id), details={"status": data.status})
    db.commit()
    return _ser_lesson(lesson)


@router.put("/courses/{course_id}/lessons/reorder")
def reorder_lessons(
    course_id: int,
    data: ReorderLessons,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    rows = {
        l.id: l
        for l in db.scalars(select(CMSLesson).where(CMSLesson.course_id == course_id))
    }
    if any(lid not in rows for lid in data.lesson_ids):
        raise HTTPException(422, "Danh sách bài học không khớp với khóa học.")
    moment = now()
    for idx, lid in enumerate(data.lesson_ids):
        rows[lid].sort_order = idx
        rows[lid].updated_at = moment
    _audit(db, actor=staff, action="lesson.reorder", target_type="course", target_id=str(course_id), details={"order": data.lesson_ids})
    db.commit()
    return {"message": "Đã cập nhật thứ tự bài học."}


@router.delete("/lessons/{lesson_id}")
def delete_lesson(
    lesson_id: int,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    lesson = db.get(CMSLesson, lesson_id)
    if not lesson:
        raise HTTPException(404, "Không tìm thấy bài học.")
    if lesson.status == "published":
        lesson.status = "archived"
        lesson.updated_at = now()
        _audit(db, actor=staff, action="lesson.archive", target_type="lesson", target_id=str(lesson_id))
        db.commit()
        return {"message": "Bài học đang xuất bản đã chuyển sang Lưu trữ.", "status": "archived"}
    db.delete(lesson)
    _audit(db, actor=staff, action="lesson.delete", target_type="lesson", target_id=str(lesson_id))
    db.commit()
    return {"message": "Đã xóa bài học.", "status": "deleted"}


# ---------------------------------------------------------------------------
# 13.5 – Vocabulary Management (CRUD + Import/Export)
# ---------------------------------------------------------------------------


class VocabPayload(Strict):
    language: str = Field(default="en", min_length=2, max_length=8)
    cefr_level: str = Field(default="A1", min_length=1, max_length=20)
    word: str = Field(min_length=1, max_length=80)
    reading: str = Field(default="", max_length=100)
    pos: str = Field(default="", max_length=40)
    meaning: str = Field(min_length=1, max_length=200)
    example: str = Field(default="", max_length=500)
    example_vi: str = Field(default="", max_length=500)
    topic: str = Field(default="", max_length=100)
    note: str = Field(default="", max_length=500)


class VocabImport(Strict):
    items: list[VocabPayload] = Field(min_length=1, max_length=200)


def _ser_vocab(v: CMSVocabulary) -> dict:
    return {
        "id": v.id,
        "language": v.language,
        "cefr_level": v.cefr_level,
        "word": v.word,
        "reading": v.reading,
        "pos": v.pos,
        "meaning": v.meaning,
        "example": v.example,
        "example_vi": v.example_vi,
        "topic": v.topic,
        "note": v.note,
        "status": v.status,
        "created_at": v.created_at,
        "updated_at": v.updated_at,
    }


@router.get("/vocabularies")
def list_vocabularies(
    search: str = Query("", max_length=100),
    topic: str = Query("", max_length=100),
    status: StatusType | None = Query(None),
    limit: int = Query(20, ge=1, le=50),
    offset: int = Query(0, ge=0, le=5000),
    _staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    filters = []
    if search.strip():
        p = f"%{search.strip()}%"
        filters.append(or_(CMSVocabulary.word.ilike(p), CMSVocabulary.meaning.ilike(p)))
    if topic.strip():
        filters.append(CMSVocabulary.topic.ilike(f"%{topic.strip()}%"))
    if status:
        filters.append(CMSVocabulary.status == status)
    total = int(db.scalar(select(func.count(CMSVocabulary.id)).where(*filters)) or 0)
    rows = db.scalars(
        select(CMSVocabulary).where(*filters).order_by(CMSVocabulary.updated_at.desc()).offset(offset).limit(limit)
    ).all()
    return {"items": [_ser_vocab(v) for v in rows], "total": total, "has_more": offset + len(rows) < total}


@router.post("/vocabularies", status_code=201)
def create_vocabulary(
    data: VocabPayload,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    moment = now()
    item = CMSVocabulary(
        **{**data.model_dump(), "word": data.word.strip()},
        status="draft",
        created_at=moment,
        updated_at=moment,
    )
    db.add(item)
    try:
        db.flush()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Từ vựng này đã tồn tại ở cùng ngôn ngữ và trình độ.")
    _audit(db, actor=staff, action="vocab.create", target_type="vocabulary", target_id=str(item.id), details={"word": item.word})
    db.commit()
    db.refresh(item)
    return _ser_vocab(item)


@router.put("/vocabularies/{vocab_id}")
def update_vocabulary(
    vocab_id: int,
    data: VocabPayload,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    item = db.get(CMSVocabulary, vocab_id)
    if not item:
        raise HTTPException(404, "Không tìm thấy từ vựng.")
    for k, v in data.model_dump().items():
        setattr(item, k, v.strip() if k == "word" else v)
    item.updated_at = now()
    try:
        db.flush()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "Từ vựng bị trùng.")
    _audit(db, actor=staff, action="vocab.update", target_type="vocabulary", target_id=str(item.id))
    db.commit()
    db.refresh(item)
    return _ser_vocab(item)


@router.patch("/vocabularies/{vocab_id}/status")
def set_vocab_status(
    vocab_id: int,
    data: StatusUpdate,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    item = db.get(CMSVocabulary, vocab_id)
    if not item:
        raise HTTPException(404, "Không tìm thấy từ vựng.")
    item.status = data.status
    item.updated_at = now()
    _audit(db, actor=staff, action="vocab.status", target_type="vocabulary", target_id=str(item.id), details={"status": data.status})
    db.commit()
    return _ser_vocab(item)


@router.delete("/vocabularies/{vocab_id}")
def delete_vocabulary(
    vocab_id: int,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    item = db.get(CMSVocabulary, vocab_id)
    if not item:
        raise HTTPException(404, "Không tìm thấy từ vựng.")
    if item.status == "published":
        item.status = "archived"
        item.updated_at = now()
        _audit(db, actor=staff, action="vocab.archive", target_type="vocabulary", target_id=str(vocab_id))
        db.commit()
        return {"message": "Từ vựng đang xuất bản đã được lưu trữ.", "status": "archived"}
    db.delete(item)
    _audit(db, actor=staff, action="vocab.delete", target_type="vocabulary", target_id=str(vocab_id))
    db.commit()
    return {"message": "Đã xóa từ vựng.", "status": "deleted"}


@router.post("/vocabularies/import")
def import_vocabularies(
    data: VocabImport,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    inserted, skipped = 0, []
    moment = now()
    for row in data.items:
        w = row.word.strip()
        exists = db.scalar(
            select(CMSVocabulary.id).where(
                CMSVocabulary.language == row.language,
                CMSVocabulary.cefr_level == row.cefr_level,
                CMSVocabulary.word == w,
            )
        )
        if exists:
            skipped.append(w)
            continue
        db.add(
            CMSVocabulary(
                **{**row.model_dump(), "word": w},
                status="draft",
                created_at=moment,
                updated_at=moment,
            )
        )
        inserted += 1
    _audit(
        db,
        actor=staff,
        action="vocab.import",
        target_type="vocabulary",
        details={"inserted": inserted, "skipped_duplicates": len(skipped)},
    )
    db.commit()
    return {"inserted": inserted, "skipped_duplicates": skipped}


@router.get("/vocabularies/export")
def export_vocabularies(
    _staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    rows = db.scalars(select(CMSVocabulary).order_by(CMSVocabulary.id.asc()).limit(1000)).all()
    return {"items": [_ser_vocab(v) for v in rows], "count": len(rows)}


# ---------------------------------------------------------------------------
# 13.6 – Grammar, Listening & Reading Management
# ---------------------------------------------------------------------------


class SkillContentPayload(Strict):
    language: str = Field(default="en", min_length=2, max_length=8)
    cefr_level: str = Field(default="A1", min_length=1, max_length=20)
    title: str = Field(min_length=2, max_length=160)
    topic: str = Field(default="", max_length=100)
    explanation: str = Field(default="", max_length=4000)
    audio_url: str = Field(default="", max_length=500)
    transcript: list[str] = Field(default_factory=list, max_length=100)
    examples: list[str] = Field(default_factory=list, max_length=50)
    questions: list[dict[str, Any]] = Field(default_factory=list, max_length=50)


def _ser_skill_content(x: CMSSkillContent) -> dict:
    return {
        "id": x.id,
        "skill": x.skill,
        "language": x.language,
        "cefr_level": x.cefr_level,
        "title": x.title,
        "topic": x.topic,
        "explanation": x.explanation,
        "audio_url": x.audio_url,
        "transcript": x.transcript or [],
        "examples": x.examples or [],
        "questions": x.questions or [],
        "status": x.status,
        "created_at": x.created_at,
        "updated_at": x.updated_at,
        "published_at": x.published_at,
    }


def _validate_skill_publish(item: CMSSkillContent) -> None:
    if item.skill == "grammar" and not item.explanation.strip():
        raise HTTPException(422, "Bài ngữ pháp cần có phần giải thích trước khi xuất bản.")
    if item.skill == "listening" and not (item.audio_url or item.transcript):
        raise HTTPException(422, "Bài nghe cần có audio URL hoặc transcript trước khi xuất bản.")
    if item.skill == "reading" and not item.transcript:
        raise HTTPException(422, "Bài đọc cần có nội dung văn bản trước khi xuất bản.")


@router.get("/skills/{skill}")
def list_skill_contents(
    skill: SkillCmsType,
    status: StatusType | None = Query(None),
    search: str = Query("", max_length=100),
    limit: int = Query(20, ge=1, le=50),
    offset: int = Query(0, ge=0, le=5000),
    _staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    filters = [CMSSkillContent.skill == skill]
    if status:
        filters.append(CMSSkillContent.status == status)
    if search.strip():
        filters.append(CMSSkillContent.title.ilike(f"%{search.strip()}%"))
    total = int(db.scalar(select(func.count(CMSSkillContent.id)).where(*filters)) or 0)
    rows = db.scalars(
        select(CMSSkillContent).where(*filters).order_by(CMSSkillContent.updated_at.desc()).offset(offset).limit(limit)
    ).all()
    return {"items": [_ser_skill_content(x) for x in rows], "total": total, "has_more": offset + len(rows) < total}


@router.post("/skills/{skill}", status_code=201)
def create_skill_content(
    skill: SkillCmsType,
    data: SkillContentPayload,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    audio = _validate_https_or_empty(data.audio_url)
    moment = now()
    item = CMSSkillContent(
        skill=skill,
        **{**data.model_dump(), "audio_url": audio},
        status="draft",
        created_at=moment,
        updated_at=moment,
    )
    db.add(item)
    db.flush()
    _audit(db, actor=staff, action=f"{skill}.create", target_type=skill, target_id=str(item.id), details={"title": item.title})
    db.commit()
    db.refresh(item)
    return _ser_skill_content(item)


@router.put("/skills/{skill}/{item_id}")
def update_skill_content(
    skill: SkillCmsType,
    item_id: int,
    data: SkillContentPayload,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    item = db.scalar(select(CMSSkillContent).where(CMSSkillContent.id == item_id, CMSSkillContent.skill == skill))
    if not item:
        raise HTTPException(404, "Không tìm thấy nội dung kỹ năng.")
    audio = _validate_https_or_empty(data.audio_url)
    for k, v in data.model_dump().items():
        setattr(item, k, audio if k == "audio_url" else v)
    item.updated_at = now()
    _audit(db, actor=staff, action=f"{skill}.update", target_type=skill, target_id=str(item.id))
    db.commit()
    db.refresh(item)
    return _ser_skill_content(item)


@router.patch("/skills/{skill}/{item_id}/status")
def set_skill_status(
    skill: SkillCmsType,
    item_id: int,
    data: StatusUpdate,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    item = db.scalar(select(CMSSkillContent).where(CMSSkillContent.id == item_id, CMSSkillContent.skill == skill))
    if not item:
        raise HTTPException(404, "Không tìm thấy nội dung kỹ năng.")
    if data.status == "published":
        _validate_skill_publish(item)
    item.status = data.status
    item.updated_at = now()
    if data.status == "published":
        item.published_at = item.updated_at
    _audit(db, actor=staff, action=f"{skill}.status", target_type=skill, target_id=str(item.id), details={"status": data.status})
    db.commit()
    return _ser_skill_content(item)


@router.delete("/skills/{skill}/{item_id}")
def delete_skill_content(
    skill: SkillCmsType,
    item_id: int,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    item = db.scalar(select(CMSSkillContent).where(CMSSkillContent.id == item_id, CMSSkillContent.skill == skill))
    if not item:
        raise HTTPException(404, "Không tìm thấy nội dung kỹ năng.")
    if item.status == "published":
        item.status = "archived"
        item.updated_at = now()
        _audit(db, actor=staff, action=f"{skill}.archive", target_type=skill, target_id=str(item_id))
        db.commit()
        return {"message": "Nội dung đang xuất bản đã chuyển sang Lưu trữ.", "status": "archived"}
    db.delete(item)
    _audit(db, actor=staff, action=f"{skill}.delete", target_type=skill, target_id=str(item_id))
    db.commit()
    return {"message": "Đã xóa nội dung kỹ năng.", "status": "deleted"}


# ---------------------------------------------------------------------------
# 13.7 – Question Bank & Placement Test Management
# ---------------------------------------------------------------------------


class QuestionPayload(Strict):
    bank_type: QuestionBankType = "practice"
    language: str = Field(default="en", min_length=2, max_length=8)
    cefr_level: str = Field(default="A1", min_length=1, max_length=20)
    skill: QuestionSkillType = "vocabulary"
    difficulty: int = Field(default=1, ge=1, le=3)
    prompt: str = Field(min_length=3, max_length=1000)
    options: list[str] = Field(default_factory=list, max_length=8)
    correct_answer: str = Field(min_length=1, max_length=240)
    explanation: str = Field(default="", max_length=1000)
    audio_text: str = Field(default="", max_length=1000)


class QuestionImport(Strict):
    items: list[QuestionPayload] = Field(min_length=1, max_length=200)


def _ser_question(q: CMSQuestion) -> dict:
    return {
        "id": q.id,
        "bank_type": q.bank_type,
        "language": q.language,
        "cefr_level": q.cefr_level,
        "skill": q.skill,
        "difficulty": q.difficulty,
        "prompt": q.prompt,
        "options": q.options or [],
        "correct_answer": q.correct_answer,
        "explanation": q.explanation,
        "audio_text": q.audio_text,
        "status": q.status,
        "created_at": q.created_at,
        "updated_at": q.updated_at,
    }


@router.get("/questions")
def list_questions(
    bank_type: QuestionBankType | None = Query(None),
    skill: QuestionSkillType | None = Query(None),
    difficulty: int | None = Query(None, ge=1, le=3),
    status: StatusType | None = Query(None),
    search: str = Query("", max_length=100),
    limit: int = Query(20, ge=1, le=50),
    offset: int = Query(0, ge=0, le=5000),
    _staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    filters = []
    if bank_type:
        filters.append(CMSQuestion.bank_type == bank_type)
    if skill:
        filters.append(CMSQuestion.skill == skill)
    if difficulty:
        filters.append(CMSQuestion.difficulty == difficulty)
    if status:
        filters.append(CMSQuestion.status == status)
    if search.strip():
        filters.append(CMSQuestion.prompt.ilike(f"%{search.strip()}%"))
    total = int(db.scalar(select(func.count(CMSQuestion.id)).where(*filters)) or 0)
    rows = db.scalars(
        select(CMSQuestion).where(*filters).order_by(CMSQuestion.updated_at.desc()).offset(offset).limit(limit)
    ).all()
    return {"items": [_ser_question(q) for q in rows], "total": total, "has_more": offset + len(rows) < total}


@router.post("/questions", status_code=201)
def create_question(
    data: QuestionPayload,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    moment = now()
    item = CMSQuestion(**data.model_dump(), status="draft", created_at=moment, updated_at=moment)
    db.add(item)
    db.flush()
    _audit(db, actor=staff, action="question.create", target_type="question", target_id=str(item.id), details={"bank_type": item.bank_type})
    db.commit()
    db.refresh(item)
    return _ser_question(item)


@router.put("/questions/{question_id}")
def update_question(
    question_id: int,
    data: QuestionPayload,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    item = db.get(CMSQuestion, question_id)
    if not item:
        raise HTTPException(404, "Không tìm thấy câu hỏi.")
    for k, v in data.model_dump().items():
        setattr(item, k, v)
    item.updated_at = now()
    _audit(db, actor=staff, action="question.update", target_type="question", target_id=str(item.id))
    db.commit()
    db.refresh(item)
    return _ser_question(item)


@router.patch("/questions/{question_id}/status")
def set_question_status(
    question_id: int,
    data: StatusUpdate,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    item = db.get(CMSQuestion, question_id)
    if not item:
        raise HTTPException(404, "Không tìm thấy câu hỏi.")
    if data.status == "published":
        if item.options and item.correct_answer not in item.options:
            raise HTTPException(422, "Đáp án đúng phải nằm trong danh sách lựa chọn trước khi xuất bản.")
        if item.bank_type == "placement" and len(item.options or []) < 3:
            raise HTTPException(422, "Câu hỏi Placement Test cần ít nhất 3 lựa chọn trước khi xuất bản.")
    item.status = data.status
    item.updated_at = now()
    _audit(db, actor=staff, action="question.status", target_type="question", target_id=str(item.id), details={"status": data.status})
    db.commit()
    return _ser_question(item)


@router.delete("/questions/{question_id}")
def delete_question(
    question_id: int,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    item = db.get(CMSQuestion, question_id)
    if not item:
        raise HTTPException(404, "Không tìm thấy câu hỏi.")
    if item.status == "published":
        item.status = "archived"
        item.updated_at = now()
        _audit(db, actor=staff, action="question.archive", target_type="question", target_id=str(question_id))
        db.commit()
        return {"message": "Câu hỏi đang xuất bản đã được lưu trữ.", "status": "archived"}
    db.delete(item)
    _audit(db, actor=staff, action="question.delete", target_type="question", target_id=str(question_id))
    db.commit()
    return {"message": "Đã xóa câu hỏi.", "status": "deleted"}


@router.post("/questions/import")
def import_questions(
    data: QuestionImport,
    staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    moment = now()
    for row in data.items:
        db.add(CMSQuestion(**row.model_dump(), status="draft", created_at=moment, updated_at=moment))
    _audit(db, actor=staff, action="question.import", target_type="question", details={"inserted": len(data.items)})
    db.commit()
    return {"inserted": len(data.items)}


@router.get("/questions/export")
def export_questions(
    bank_type: QuestionBankType | None = Query(None),
    _staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    stmt = select(CMSQuestion).order_by(CMSQuestion.id.asc()).limit(1000)
    if bank_type:
        stmt = stmt.where(CMSQuestion.bank_type == bank_type)
    rows = db.scalars(stmt).all()
    return {"items": [_ser_question(q) for q in rows], "count": len(rows)}


@router.get("/placement/overview")
def placement_overview(
    _staff: User = Depends(require_content_staff),
    db: Session = Depends(get_db),
):
    cms_placement_count = int(
        db.scalar(select(func.count(CMSQuestion.id)).where(CMSQuestion.bank_type == "placement")) or 0
    )
    attempts_total = int(db.scalar(select(func.count(PlacementAttempt.id))) or 0)
    attempts_finished = int(
        db.scalar(select(func.count(PlacementAttempt.id)).where(PlacementAttempt.finished_at.is_not(None))) or 0
    )
    return {
        "structure": {
            "skills": list(PLACEMENT_SKILLS),
            "questions_per_skill": PER_SKILL,
            "total_questions_per_test": len(PLACEMENT_SKILLS) * PER_SKILL,
            "scoring_policy": "Adaptive 3-level bank; a level is passed when correct > incorrect at that level; overall level is median-low across 4 skills.",
        },
        "official_banks": {
            lang: {"framework": b["framework"], "levels": b["levels"], "question_count": len(b["questions"])}
            for lang, b in BANKS.items()
        },
        "cms_placement_questions": cms_placement_count,
        "attempts_total": attempts_total,
        "attempts_finished": attempts_finished,
    }


# ---------------------------------------------------------------------------
# 13.8 – AI Tutor & Gamification Management (Admin only — zero secrets/PII!)
# ---------------------------------------------------------------------------


class AchievementUpdate(Strict):
    title: str = Field(min_length=2, max_length=100)
    description: str = Field(min_length=4, max_length=240)
    target_value: int = Field(ge=1, le=100000)
    xp_reward: int = Field(ge=0, le=5000)


class XPAdjustment(Strict):
    user_id: int
    amount: int = Field(ge=-1000, le=1000)
    reason: str = Field(min_length=4, max_length=200)


@router.get("/ai-tutor/overview")
def admin_ai_tutor_overview(
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
    manager: AIProviderManager = Depends(get_provider_manager),
):
    since_24h = now() - timedelta(hours=24)
    total_convs = int(db.scalar(select(func.count(AIConversation.id))) or 0)
    total_logs = int(db.scalar(select(func.count(AIUsageLog.id))) or 0)
    last_24h_logs = int(db.scalar(select(func.count(AIUsageLog.id)).where(AIUsageLog.created_at >= since_24h)) or 0)
    fallback_count = int(db.scalar(select(func.count(AIUsageLog.id)).where(AIUsageLog.status == "fallback")) or 0)
    error_count = int(db.scalar(select(func.count(AIUsageLog.id)).where(AIUsageLog.status == "error")) or 0)
    return {
        "provider_status": manager.status(),
        "safe_config": {
            "gemini_model": settings.gemini_model,
            "groq_model": settings.groq_model,
            "timeout_seconds": settings.ai_timeout_seconds,
            "cooldown_seconds": settings.ai_cooldown_seconds,
            "rate_limit_per_minute": settings.ai_rate_limit_per_minute,
            "daily_message_limit": settings.ai_daily_message_limit,
            "max_context_messages": settings.ai_max_context_messages,
        },
        "metrics": {
            "total_conversations": total_convs,
            "total_requests": total_logs,
            "requests_last_24h": last_24h_logs,
            "fallback_requests": fallback_count,
            "error_requests": error_count,
        },
        "privacy_note": "Nội dung hội thoại riêng tư của người học không được hiển thị trong khu vực quản trị.",
    }


@router.get("/gamification/overview")
def admin_gamification_overview(
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    ensure_achievement_definitions(db)
    db.commit()
    defs = db.scalars(select(AchievementDefinition).order_by(AchievementDefinition.sort_order.asc())).all()
    high_xp_txs = db.scalars(
        select(XPTransaction)
        .where(or_(XPTransaction.amount >= 100, XPTransaction.source == "adjustment"))
        .order_by(XPTransaction.created_at.desc())
        .limit(20)
    ).all()
    return {
        "xp_rewards": XP_REWARDS,
        "daily_challenges": list(DAILY_CHALLENGE_CATALOG),
        "achievements": [
            {
                "code": d.code,
                "title": d.title,
                "description": d.description,
                "category": d.category,
                "target_value": d.target_value,
                "xp_reward": d.xp_reward,
            }
            for d in defs
        ],
        "notable_xp_transactions": [
            {
                "id": t.id,
                "user_id": t.user_id,
                "source": t.source,
                "amount": t.amount,
                "description": t.description,
                "created_at": t.created_at,
            }
            for t in high_xp_txs
        ],
    }


@router.put("/gamification/achievements/{code}")
def update_achievement(
    code: str,
    data: AchievementUpdate,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    ensure_achievement_definitions(db)
    item = db.get(AchievementDefinition, code)
    if not item:
        raise HTTPException(404, "Không tìm thấy huy hiệu.")
    for k, v in data.model_dump().items():
        setattr(item, k, v)
    _audit(db, actor=admin, action="achievement.update", target_type="achievement", target_id=code, details=data.model_dump())
    db.commit()
    return {"code": item.code, **data.model_dump()}


@router.post("/gamification/xp-adjust")
def adjust_user_xp(
    data: XPAdjustment,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    if data.amount == 0:
        raise HTTPException(422, "Số XP điều chỉnh phải khác 0.")
    target = db.get(User, data.user_id)
    if not target:
        raise HTTPException(404, "Không tìm thấy người dùng.")
    idem = f"admin_adj:{admin.id}:{now().isoformat()}"
    res = award_xp(
        db,
        user_id=target.id,
        source="adjustment",
        amount=data.amount,
        idempotency_key=idem,
        description=f"Điều chỉnh bởi Admin: {data.reason}",
        meta={"admin_id": admin.id, "reason": data.reason},
    )
    _audit(
        db,
        actor=admin,
        action="gamification.xp_adjust",
        target_type="user",
        target_id=str(target.id),
        details={"amount": data.amount, "reason": data.reason},
    )
    db.commit()
    return res


# ---------------------------------------------------------------------------
# 13.9 – Notifications Overview, System Broadcast, Audit Logs & Safe Settings
# ---------------------------------------------------------------------------


class SystemBroadcast(Strict):
    title: str = Field(min_length=3, max_length=160)
    message: str = Field(min_length=5, max_length=1000)
    link: str = Field(default="/dashboard", max_length=120)


@router.get("/notifications/overview")
def admin_notifications_overview(
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    by_type = db.execute(select(Notification.type, func.count(Notification.id)).group_by(Notification.type)).all()
    reminders_enabled = int(
        db.scalar(select(func.count(LearningReminder.user_id)).where(LearningReminder.enabled.is_(True))) or 0
    )
    return {
        "counts_by_type": {t: int(c) for t, c in by_type},
        "reminders_enabled": reminders_enabled,
        "scheduler_enabled": settings.scheduler_enabled,
        "scheduler_interval_seconds": settings.scheduler_interval_seconds,
    }


@router.post("/notifications/system-broadcast")
def system_broadcast(
    data: SystemBroadcast,
    admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    if data.link and not data.link.startswith("/"):
        raise HTTPException(422, "Liên kết thông báo hệ thống phải là đường dẫn nội bộ (bắt đầu bằng /).")
    user_ids = list(db.scalars(select(User.id).where(User.is_active.is_(True))))
    batch_key = f"broadcast:{now().strftime('%Y%m%d%H%M%S')}"
    sent = 0
    for uid in user_ids:
        if create_notification(
            db,
            user_id=uid,
            notif_type="system",
            title=data.title,
            message=data.message,
            link=data.link,
            dedupe_key=batch_key,
        ):
            sent += 1
    _audit(
        db,
        actor=admin,
        action="notification.broadcast",
        target_type="system",
        target_id=batch_key,
        details={"title": data.title, "recipients": sent},
    )
    db.commit()
    return {"sent": sent}


@router.get("/audit-logs")
def list_audit_logs(
    action: str = Query("", max_length=64),
    target_type: str = Query("", max_length=48),
    limit: int = Query(25, ge=1, le=100),
    offset: int = Query(0, ge=0, le=5000),
    _admin: User = Depends(require_admin),
    db: Session = Depends(get_db),
):
    """Read-only, immutable audit trail (no edit or delete routes exist)."""
    filters = []
    if action.strip():
        filters.append(AdminAuditLog.action.ilike(f"%{action.strip()}%"))
    if target_type.strip():
        filters.append(AdminAuditLog.target_type == target_type.strip())
    total = int(db.scalar(select(func.count(AdminAuditLog.id)).where(*filters)) or 0)
    rows = db.scalars(
        select(AdminAuditLog).where(*filters).order_by(AdminAuditLog.created_at.desc(), AdminAuditLog.id.desc()).offset(offset).limit(limit)
    ).all()
    return {
        "items": [
            {
                "id": r.id,
                "actor_id": r.actor_id,
                "actor_email": r.actor_email,
                "action": r.action,
                "target_type": r.target_type,
                "target_id": r.target_id,
                "result": r.result,
                "details": r.details or {},
                "created_at": r.created_at,
            }
            for r in rows
        ],
        "total": total,
        "has_more": offset + len(rows) < total,
    }


@router.get("/settings")
def safe_settings(_admin: User = Depends(require_admin)):
    """Safe, secret-free runtime configuration view."""
    return {
        "environment": settings.environment,
        "cookie_secure": settings.cookie_secure,
        "session_days": settings.session_days,
        "default_timezone": settings.default_timezone,
        "scheduler_enabled": settings.scheduler_enabled,
        "scheduler_interval_seconds": settings.scheduler_interval_seconds,
        "ai_rate_limit_per_minute": settings.ai_rate_limit_per_minute,
        "ai_daily_message_limit": settings.ai_daily_message_limit,
        "gemini_configured": bool(settings.gemini_api_key.strip()),
        "groq_configured": bool(settings.groq_api_key.strip()),
    }
