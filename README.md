# BEARLINGO
Nền tảng học ngoại ngữ đa ngôn ngữ. Hiện mới có nền móng.

Backend (Python 3.12):
    cd backend
    python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload
    python -m pytest

Frontend (Node 22), ở terminal khác:
    cd frontend
    npm install
    npm run dev
    npm run build

## Giai đoạn 2: tài khoản
1. Cài PostgreSQL, tạo user và hai database `bearlingo`, `bear_test` (tên kết thúc bằng _test, test sẽ xoá sạch nó).
2. Chép backend/.env.example thành backend/.env, điền DATABASE_URL.
3. Trong backend: `pip install -r requirements.txt`, rồi `alembic upgrade head`.
4. Test: đặt biến TEST_DATABASE_URL, chạy `python -m pytest`.
Chưa có SMTP và ENVIRONMENT=development: liên kết email in ra terminal backend.
Production: ENVIRONMENT=production, COOKIE_SECURE=true, HTTPS, điền SMTP (STARTTLS).
Mở trang bằng http://localhost:5173 (không dùng 127.0.0.1) để cookie hoạt động.
