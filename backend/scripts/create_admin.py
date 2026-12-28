"""Safe server-side CLI to promote an existing verified user to Admin.

Usage:
    cd backend && python -m scripts.create_admin user@example.com
"""

import sys
from sqlalchemy import select

from app.db.session import SessionLocal
from app.models.admin_cms import AdminAuditLog
from app.models.user import User, now


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python -m scripts.create_admin <email>")
        raise SystemExit(2)
    email = sys.argv[1].strip().lower()
    with SessionLocal() as db:
        user = db.scalar(select(User).where(User.email == email))
        if not user:
            print(f"User not found: {email}")
            raise SystemExit(1)
        user.role = "admin"
        user.is_active = True
        user.email_verified = True
        db.add(
            AdminAuditLog(
                actor_id=user.id,
                actor_email="system-cli",
                action="cli.promote_admin",
                target_type="user",
                target_id=str(user.id),
                result="success",
                details={"email": email},
                created_at=now(),
            )
        )
        db.commit()
        print(f"Promoted {email} to admin.")


if __name__ == "__main__":
    main()
