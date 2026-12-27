# Kiến trúc
- frontend: React, TypeScript, Vite, Tailwind, React Router. pages -> components; gọi API qua services/.
- backend: FastAPI, /api/v1. Luồng dự kiến: api -> services -> repositories -> models.
- DB: PostgreSQL + Alembic ở giai đoạn 2; hiện chỉ có SQLAlchemy Base.
