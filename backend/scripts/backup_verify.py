"""Database backup verification utility (safe, secret-free).

Usage:
    cd backend && python -m scripts.backup_verify

Verifies PostgreSQL connectivity, Alembic revision head, and table row counts
for all Parts 1–18 tables without ever printing credentials or sensitive user data.
"""

from __future__ import annotations

from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db.session import SessionLocal

EXPECTED_HEAD_REVISION = "l0a4d86e3c97"

VERIFIED_TABLES: tuple[str, ...] = (
    # Parts 1–14 core tables
    "users",
    "user_languages",
    "lesson_progress",
    "word_states",
    "activities",
    "skill_attempts",
    "placement_attempts",
    "study_days",
    "ai_conversations",
    "ai_messages",
    "ai_usage_logs",
    "notifications",
    "notification_preferences",
    "learning_reminders",
    "user_gamification",
    "xp_transactions",
    "user_achievements",
    "daily_challenge_progress",
    "cms_courses",
    "cms_lessons",
    "cms_vocabularies",
    "cms_skill_contents",
    "cms_questions",
    "admin_audit_logs",
    # Part 15–17 Curriculum platform (10 tables)
    "languages",
    "proficiency_levels",
    "curricula",
    "curriculum_modules",
    "curriculum_units",
    "curriculum_lessons",
    "curriculum_exercises",
    "user_curriculum_enrollments",
    "user_curriculum_lesson_progress",
    "user_exercise_submissions",
    # Part 18 Multilingual AI Tutor & error memory
    "user_learning_mistakes",
    # Part 25A Unified multilingual vocabulary core (3 tables)
    "vocabulary_entries",
    "curriculum_lesson_vocabulary",
    "user_vocabulary_states",
    # Part 29 Listening & Pronunciation Engine (5 tables)
    "audio_assets",
    "listening_activities",
    "user_listening_attempts",
    "pronunciation_items",
    "user_pronunciation_attempts",
    # Part 31 Personalized Learning Journey & Session Recovery
    "user_lesson_sessions",
)


def verify_database(db: Session, expected_head: str = EXPECTED_HEAD_REVISION) -> dict:
    """Inspect Alembic revision and row counts across all core tables without exposing secrets."""
    rev = db.scalar(text("SELECT version_num FROM alembic_version LIMIT 1"))
    counts: dict[str, int] = {}
    for tbl in VERIFIED_TABLES:
        counts[tbl] = int(db.scalar(text(f"SELECT COUNT(*) FROM {tbl}")) or 0)
    return {
        "revision": rev,
        "expected_head": expected_head,
        "is_head": rev == expected_head,
        "table_count": len(counts),
        "tables": counts,
    }


def main() -> None:
    with SessionLocal() as db:
        report = verify_database(db)
        print(f"Alembic revision: {report['revision']} (expected: {report['expected_head']}, match={report['is_head']})")
        print(f"Verified tables ({report['table_count']}):")
        for tbl, count in report["tables"].items():
            print(f"  {tbl}: {count}")


if __name__ == "__main__":
    main()
