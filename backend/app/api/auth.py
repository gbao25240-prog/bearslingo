from datetime import timedelta

from fastapi import APIRouter, BackgroundTasks, Cookie, Depends, HTTPException, Request, Response
from sqlalchemy import delete, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core import mail, ratelimit
from app.core.config import settings
from app.core.security import DUMMY_HASH, digest, hasher, new_token, verify
from app.db.session import get_db
from app.models.user import EmailToken, LoginSession, User, now
from app.schemas.user import EmailOnly, Login, Register, Reset, UserOut, VerifyEmail

router = APIRouter(prefix="/auth")


def throttle(request: Request, name: str, maximum: int = 20) -> None:
    ratelimit.limit(f"{name}:{request.client.host}", maximum)


def _require_smtp_in_production() -> None:
    if settings.environment == "production" and not settings.smtp_configured:
        raise HTTPException(
            503,
            "Hệ thống chưa cấu hình máy chủ email (SMTP), tạm thời không thể gửi email xác thực hoặc đặt lại mật khẩu.",
        )


def email_link(db: Session, tasks: BackgroundTasks, user: User, purpose: str) -> None:
    _require_smtp_in_production()
    raw = new_token()
    page, minutes = ("verify-email", 1440) if purpose == "verify" else ("reset-password", 30)
    db.execute(delete(EmailToken).where(EmailToken.user_id == user.id, EmailToken.purpose == purpose))
    db.add(EmailToken(token_hash=digest(raw), user_id=user.id, purpose=purpose, expires_at=now() + timedelta(minutes=minutes)))
    db.commit()
    tasks.add_task(mail.send, user.email, "BEARLINGO", f"{settings.frontend_url}/{page}#token={raw}")


def consume(db: Session, raw: str, purpose: str) -> User:
    user_id = db.scalar(delete(EmailToken).where(
        EmailToken.token_hash == digest(raw), EmailToken.purpose == purpose, EmailToken.expires_at > now()
    ).returning(EmailToken.user_id))
    if user_id is None:
        raise HTTPException(400, "Liên kết không hợp lệ hoặc đã hết hạn.")
    return db.get(User, user_id, with_for_update=True)


@router.post("/register", status_code=201)
def register(data: Register, request: Request, tasks: BackgroundTasks, db: Session = Depends(get_db)):
    throttle(request, "register")
    auto_verify = settings.auto_verify_when_no_smtp and not settings.smtp_host
    user = User(
        email=data.email,
        password_hash=hasher.hash(data.password),
        display_name=data.display_name,
        email_verified=auto_verify,
    )
    db.add(user)
    try:
        db.flush()
    except IntegrityError:
        raise HTTPException(409, "Email đã được đăng ký.")
    if auto_verify:
        db.commit()
        return {"message": "Đăng ký thành công! Bạn có thể đăng nhập ngay."}
    email_link(db, tasks, user, "verify")
    return {"message": "Hãy kiểm tra email để xác thực."}


@router.post("/resend-verification")
def resend(data: EmailOnly, request: Request, tasks: BackgroundTasks, db: Session = Depends(get_db)):
    throttle(request, "resend", 5)
    ratelimit.limit(f"mail:{data.email}", 3)
    _require_smtp_in_production()
    user = db.scalar(select(User).where(User.email == data.email))
    if user and not user.email_verified:
        email_link(db, tasks, user, "verify")
    return {"message": "Nếu email cần xác thực, liên kết đã được gửi."}


@router.post("/verify-email")
def verify_email(data: VerifyEmail, request: Request, db: Session = Depends(get_db)):
    throttle(request, "verify")
    user = consume(db, data.token, "verify")
    # Cần mật khẩu, để người đăng ký hộ email của bạn không dùng được tài khoản
    if not verify(user.password_hash, data.password):
        raise HTTPException(400, "Mật khẩu không đúng. Nếu bạn không đặt nó, hãy dùng Quên mật khẩu.")
    user.email_verified = True
    db.commit()
    return {"message": "Đã xác thực email."}


@router.post("/login", response_model=UserOut)
def login(data: Login, request: Request, response: Response, db: Session = Depends(get_db)):
    throttle(request, "login-ip", 30)
    key = f"login:{request.client.host}:{data.email}"
    ratelimit.limit(key)
    user = db.scalar(select(User).where(User.email == data.email).with_for_update())
    if not verify(user.password_hash if user else DUMMY_HASH, data.password) or not user:
        raise HTTPException(401, "Email hoặc mật khẩu không đúng.")
    ratelimit.hits.pop(key, None)
    if not user.email_verified:
        if settings.auto_verify_when_no_smtp and not settings.smtp_host:
            user.email_verified = True
        else:
            raise HTTPException(403, "Bạn chưa xác thực email.")
    if not user.is_active:
        raise HTTPException(403, "Tài khoản của bạn đã bị khóa.")
    raw, age = new_token(), timedelta(days=settings.session_days)
    moment = now()
    user.last_active_at = moment
    db.execute(delete(LoginSession).where(LoginSession.user_id == user.id, LoginSession.expires_at <= moment))
    db.add(LoginSession(token_hash=digest(raw), user_id=user.id, expires_at=moment + age))
    db.commit()
    response.set_cookie("session", raw, max_age=int(age.total_seconds()), httponly=True, secure=settings.cookie_secure, samesite="lax")
    return user


@router.post("/logout")
def logout(response: Response, session: str | None = Cookie(None), db: Session = Depends(get_db)):
    if session:
        db.execute(delete(LoginSession).where(LoginSession.token_hash == digest(session)))
        db.commit()
    response.delete_cookie("session")
    return {"message": "Đã đăng xuất."}


@router.post("/forgot-password")
def forgot(data: EmailOnly, request: Request, tasks: BackgroundTasks, db: Session = Depends(get_db)):
    throttle(request, "forgot", 5)
    ratelimit.limit(f"mail:{data.email}", 3)
    _require_smtp_in_production()
    user = db.scalar(select(User).where(User.email == data.email))
    if user:
        email_link(db, tasks, user, "reset")
    return {"message": "Nếu email tồn tại, liên kết đặt lại đã được gửi."}


@router.post("/reset-password")
def reset(data: Reset, request: Request, db: Session = Depends(get_db)):
    throttle(request, "reset")
    user = consume(db, data.token, "reset")
    user.password_hash, user.email_verified = hasher.hash(data.password), True
    db.execute(delete(LoginSession).where(LoginSession.user_id == user.id))
    db.commit()
    return {"message": "Đã đặt lại mật khẩu."}
