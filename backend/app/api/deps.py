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
            return user
    raise HTTPException(401, "Bạn cần đăng nhập.")
