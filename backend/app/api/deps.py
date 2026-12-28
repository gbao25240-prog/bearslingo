from fastapi import Cookie, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import digest
from app.db.session import get_db
from app.models.user import LoginSession, User, now


def current_user(session: str | None = Cookie(None), db: Session = Depends(get_db)) -> User:
    if session:
        user = db.scalar(select(User).join(LoginSession).where(
            LoginSession.token_hash == digest(session), LoginSession.expires_at > now()))
        if user:
            if not user.is_active:
                raise HTTPException(403, "Tài khoản của bạn đã bị khóa.")
            return user
    raise HTTPException(401, "Bạn cần đăng nhập.")


def require_roles(*roles: str):
    """Backend RBAC guard enforcing allowed user roles on protected routes."""
    allowed = set(roles)

    def _guard(user: User = Depends(current_user)) -> User:
        if user.role not in allowed:
            raise HTTPException(403, "Bạn không có quyền truy cập khu vực quản trị này.")
        return user

    return _guard


require_admin = require_roles("admin")
require_content_staff = require_roles("admin", "content_manager")
require_staff = require_roles("admin", "moderator", "content_manager")
