from fastapi import APIRouter, Cookie, Depends, HTTPException
from sqlalchemy import delete
from sqlalchemy.orm import Session

from app.api.deps import current_user
from app.core import ratelimit
from app.core.security import digest, hasher, verify
from app.db.session import get_db
from app.models.user import EmailToken, LoginSession, User
from app.schemas.user import ChangePassword, Profile, UserOut

router = APIRouter(prefix="/users/me")


@router.get("", response_model=UserOut)
def me(user: User = Depends(current_user)):
    return user


@router.patch("", response_model=UserOut)
def update_me(data: Profile, user: User = Depends(current_user), db: Session = Depends(get_db)):
    user.display_name = data.display_name
    if "avatar_url" in data.model_fields_set:
        url = data.avatar_url
        if url and url.scheme != "https":
            raise HTTPException(422, "Avatar phải dùng https.")
        user.avatar_url = str(url) if url else None
    db.commit()
    return user


@router.post("/password")
def change_password(data: ChangePassword, session: str = Cookie(), user: User = Depends(current_user), db: Session = Depends(get_db)):
    ratelimit.limit(f"password:{user.id}")
    db.refresh(user, with_for_update=True)
    if not verify(user.password_hash, data.current_password):
        raise HTTPException(400, "Mật khẩu hiện tại không đúng.")
    user.password_hash = hasher.hash(data.new_password)
    db.execute(delete(LoginSession).where(LoginSession.user_id == user.id, LoginSession.token_hash != digest(session)))
    db.execute(delete(EmailToken).where(EmailToken.user_id == user.id))
    db.commit()
    return {"message": "Đã đổi mật khẩu."}
