import re
from datetime import timedelta

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import select, update


from app.core import mail, ratelimit  
from app.db.base import Base  
from app.db.session import SessionLocal, engine  
from app.main import app  
from app.models.user import LoginSession, User, now  

A = "/api/v1/auth"
ME = "/api/v1/users/me"
PW = "mat-khau-dai-1"
outbox: list[str] = []


@pytest.fixture(autouse=True)
def clean(monkeypatch):
    assert engine.url.database.endswith("_test")
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    ratelimit.hits.clear()
    outbox.clear()
    monkeypatch.setattr(mail, "send", lambda to, subject, body: outbox.append(body))


def token() -> str:
    return re.search(r"token=([\w-]+)", outbox[-1]).group(1)


def register(c, email="a@example.com"):
    return c.post(f"{A}/register", json={"email": email, "password": PW, "display_name": "Gấu"})


def login(c, email="a@example.com", password=PW):
    return c.post(f"{A}/login", json={"email": email, "password": password})


def signed_in(email="a@example.com"):
    c = TestClient(app)
    register(c, email)
    c.post(f"{A}/verify-email", json={"token": token(), "password": PW})
    assert login(c, email).status_code == 200
    return c


def test_register_validation_and_duplicate():
    c = TestClient(app)
    assert register(c).status_code == 201
    assert register(c, "A@Example.com").status_code == 409
    assert register(c, "bad").status_code == 422
    assert c.post(f"{A}/register", json={"email": "b@example.com", "password": "1", "display_name": "x"}).status_code == 422
    with SessionLocal() as db:
        assert db.scalar(select(User)).password_hash.startswith("$argon2")


def test_verify_required_and_single_use():
    c = TestClient(app)
    register(c)
    assert login(c).status_code == 403
    body = {"token": token(), "password": PW}
    assert c.post(f"{A}/verify-email", json={**body, "password": "sai"}).status_code == 400
    assert c.post(f"{A}/verify-email", json=body).status_code == 200
    assert c.post(f"{A}/verify-email", json=body).status_code == 400
    r = login(c)
    assert r.status_code == 200 and "HttpOnly" in r.headers["set-cookie"]


def test_wrong_password_is_throttled():
    c = signed_in()
    codes = [login(c, password="sai-mat-khau").status_code for _ in range(6)]
    assert codes[0] == 401 and codes[-1] == 429


def test_private_logout_and_expiry():
    assert TestClient(app).get(ME).status_code == 401
    c = signed_in()
    old = c.cookies.get("session")
    assert c.post(f"{A}/logout").status_code == 200
    c.cookies.set("session", old)
    assert c.get(ME).status_code == 401
    c.cookies.clear()
    login(c)
    with SessionLocal.begin() as db:
        db.execute(update(LoginSession).values(expires_at=now() - timedelta(seconds=1)))
    assert c.get(ME).status_code == 401


def test_forgot_and_reset():
    c = signed_in()
    known = c.post(f"{A}/forgot-password", json={"email": "a@example.com"})
    t = token()
    unknown = c.post(f"{A}/forgot-password", json={"email": "no@example.com"})
    assert known.json() == unknown.json()
    body = {"token": t, "password": "mat-khau-moi-2"}
    assert c.post(f"{A}/reset-password", json=body).status_code == 200
    assert c.post(f"{A}/reset-password", json=body).status_code == 400
    assert c.get(ME).status_code == 401
    assert login(c).status_code == 401
    assert login(c, password="mat-khau-moi-2").status_code == 200


def test_change_password_revokes_other_sessions():
    c = signed_in()
    other = TestClient(app)
    login(other)
    url = f"{ME}/password"
    assert c.post(url, json={"current_password": "sai", "new_password": "mat-khau-moi-2"}).status_code == 400
    assert c.post(url, json={"current_password": PW, "new_password": "mat-khau-moi-2"}).status_code == 200
    assert c.get(ME).status_code == 200 and other.get(ME).status_code == 401


def test_profile_isolation_and_origin():
    a, b = signed_in(), signed_in("b@example.com")
    assert b.patch(ME, json={"id": a.get(ME).json()["id"], "display_name": "Hack"}).status_code == 422
    assert b.patch(ME, json={"display_name": "B", "avatar_url": "javascript:alert(1)"}).status_code == 422
    assert b.patch(ME, json={"display_name": "B"}).status_code == 200
    assert a.get(ME).json()["display_name"] == "Gấu"
    assert a.patch(ME, json={"display_name": "x"}, headers={"Origin": "https://evil.example"}).status_code == 403
