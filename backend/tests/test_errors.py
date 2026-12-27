from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.db.session import get_db
from app.main import app

ORIGIN = {"Origin": "http://localhost:5173"}
BODY = {"email": "a@example.com", "password": "mat-khau-dai-1", "display_name": "Gấu"}


def post_with_db_error(error, headers=ORIGIN):
    def broken():
        raise error
        yield

    app.dependency_overrides[get_db] = broken
    try:
        return TestClient(app, raise_server_exceptions=False).post("/api/v1/auth/register", json=BODY, headers=headers)
    finally:
        app.dependency_overrides.clear()


def test_db_down_is_readable_by_browser():
    r = post_with_db_error(OperationalError("x", {}, Exception("secret-host")))
    assert r.status_code == 503 and "secret-host" not in r.text
    assert r.headers.get("access-control-allow-origin") == ORIGIN["Origin"]


def test_unexpected_error_has_cors():
    r = post_with_db_error(RuntimeError("secret"))
    assert r.status_code == 500 and "secret" not in r.text
    assert r.headers.get("access-control-allow-origin") == ORIGIN["Origin"]
