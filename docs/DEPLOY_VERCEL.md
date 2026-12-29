# Triển khai Vercel (Production Services)

## Kiến trúc hiện tại (`vercel.json`)
- Sử dụng **Vercel Services** với 2 service cùng tên miền (tương thích cookie phiên `SameSite=Lax`):
  - `frontend` (`root: frontend`, framework `vite`, SPA rewrite `/(.*) -> /index.html`)
  - `backend` (`root: backend`, framework `fastapi`, entrypoint `main:app`, route `/api/(.*)`)

## Biến môi trường Production (chỉ tên biến, không lưu secret trong Git)
- **Database**: `DATABASE_URL` (pooled, cho runtime), `DATABASE_URL_UNPOOLED` (direct, cho migration & backup thủ công).
- **App/Security**: `ENVIRONMENT=production`, `COOKIE_SECURE=true`, `FRONTEND_URL`, `CORS_ORIGINS`, `AUTO_MIGRATE=false`.
- **AI Tutor**: `GEMINI_API_KEY`, `GEMINI_MODEL`, `GROQ_API_KEY`, `GROQ_MODEL` (chỉ đặt ở Backend).
- **Email (SMTP)**: `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD`, `MAIL_FROM`.
  - Nếu **chưa cấu hình SMTP**: có thể bật `AUTO_VERIFY_WHEN_NO_SMTP=true` để người dùng đăng ký và đăng nhập ngay, **nhưng** tính năng gửi email xác thực và **Quên mật khẩu (`/auth/forgot-password`) không hoạt động** (API sẽ trả `503` thay vì giả vờ đã gửi email).
- **Scheduler**: `SCHEDULER_ENABLED=false` (mặc định tắt trên Vercel Serverless vì vòng lặp nền không tồn tại giữa các invocation). Nếu muốn gửi nhắc học tự động định kỳ trên Production, hãy cấu hình **Vercel Cron / Vercel Schedules** gọi endpoint bảo vệ bằng secret cron token theo chu kỳ.

## Quy trình Migration & Seed an toàn cho Production
1. Tạo bản sao lưu Neon (Neon Branch snapshot hoặc `pg_dump "$DATABASE_URL_UNPOOLED" -Fc ...`).
2. Chạy migration **thủ công** qua kết nối direct (`DATABASE_URL_UNPOOLED`), **không** dựa vào `AUTO_MIGRATE` trên serverless:
   ```bash
   cd backend
   DATABASE_URL_UNPOOLED="<unpooled-url>" alembic upgrade head
   ```
3. Chạy seed giáo trình idempotent một lần sau migration để tránh tải khởi tạo ở request đầu tiên:
   ```bash
   python -c "from app.db.session import SessionLocal; from app.services.curriculum_seed import ensure_curriculum_seeded; db = SessionLocal(); print(ensure_curriculum_seeded(db)); db.close()"
   ```
4. Deploy/Promote lên Production và chạy smoke-test `/api/v1/health`, `/api/v1/ready`, đăng nhập, giáo trình và AI Tutor.
5. **Rollback**: Nếu ứng dụng có lỗi, rollback deployment trên Vercel về bản `READY` trước đó. **Không chạy `alembic downgrade` trên Production.**
