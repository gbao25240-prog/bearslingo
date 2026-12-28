"""Kiểm tra database thật: chạy `python -m scripts.check_db` trong thư mục backend."""
import re
import secrets

from fastapi.testclient import TestClient
from sqlalchemy import delete, text

from app.core import mail
from app.db.base import Base
from app.db.session import SessionLocal, engine
from app.main import app
from app.models.user import User

with engine.connect() as db:
    rows = db.execute(text(
        "select relname, relrowsecurity from pg_class where relnamespace = 'public'::regnamespace "
        "and relkind = 'r' order by 1")).all()
print("Bảng và RLS:", {name: rls for name, rls in rows})
expected = set(Base.metadata.tables) | {"alembic_version"}
found = {name: rls for name, rls in rows}
assert all(found.get(t) for t in expected), "Thiếu bảng hoặc chưa bật RLS: chạy alembic upgrade head"

outbox: list[str] = []
mail.send = lambda to, subject, body: outbox.append(body)  # không gửi email thật
email = f"kiemtra-{secrets.token_hex(6)}@example.com"
password = secrets.token_urlsafe(16)
client = TestClient(app, base_url="https://testserver")


def check(name: str, response, expected: int) -> None:
    print(f"{name}: {response.status_code}")
    assert response.status_code == expected, response.text


try:
    check("Đăng ký", client.post("/api/v1/auth/register", json={"email": email, "password": password, "display_name": "Kiểm tra"}), 201)
    token = re.search(r"token=([\w-]+)", outbox[-1]).group(1)
    check("Xác thực email", client.post("/api/v1/auth/verify-email", json={"token": token, "password": password}), 200)
    check("Đăng nhập", client.post("/api/v1/auth/login", json={"email": email, "password": password}), 200)
    check("Xem hồ sơ", client.get("/api/v1/users/me"), 200)
    check("Đăng xuất", client.post("/api/v1/auth/logout"), 200)
    check("Sau đăng xuất", client.get("/api/v1/users/me"), 401)
    print("ĐẠT")
finally:
    with SessionLocal.begin() as db:
        db.execute(delete(User).where(User.email == email))
