"""Database backup verification utility (safe, secret-free).

Usage:
    cd backend && python -m scripts.backup_verify

Verifies PostgreSQL connectivity, Alembic revision head, and table row counts
without ever printing credentials or sensitive user data.
"""

from sqlalchemy import text

from app.db.session import SessionLocal


def main() -> None:
    tables = [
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
    ]
    with SessionLocal() as db:
        rev = db.scalar(text("SELECT version_num FROM alembic_version LIMIT 1"))
        print(f"Alembic revision: {rev}")
        for tbl in tables:
            count = db.scalar(text(f"SELECT COUNT(*) FROM {tbl}"))
            print(f"  {tbl}: {count}")


if __name__ == "__main__":
    main()
