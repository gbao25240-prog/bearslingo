import os

# Đặt trước khi import app, để test không bao giờ chạm database thật
os.environ["DATABASE_URL"] = os.getenv("TEST_DATABASE_URL", "postgresql+psycopg://bear:localtest@localhost/bear_test")
os.environ.setdefault("ENVIRONMENT", "development")
os.environ["COOKIE_SECURE"] = "false"  # TestClient dùng http
os.environ["SCHEDULER_ENABLED"] = "false"  # Tests invoke scheduler deterministically
