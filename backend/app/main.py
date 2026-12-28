import logging

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import OperationalError, ProgrammingError

from app.api import analytics, auth, learning, placement, skills, study, users
from app.api.health import router
from app.core.config import settings

logging.basicConfig(level=settings.log_level)
logger = logging.getLogger("bearlingo")
app = FastAPI(title="BEARLINGO API")
for r in (router, auth.router, users.router, learning.router, study.router, skills.router, placement.router, analytics.router):
    app.include_router(r, prefix="/api/v1")


@app.middleware("http")
async def guard(request: Request, call_next):
    origin = request.headers.get("origin")
    if request.method not in ("GET", "HEAD", "OPTIONS") and origin and origin not in settings.cors_origins:
        return JSONResponse(status_code=403, content={"detail": "Nguồn yêu cầu không hợp lệ. Hãy mở trang tại http://localhost:5173."})
    try:
        return await call_next(request)
    except OperationalError as exc:
        logger.error("Lỗi database: %s", type(exc.orig).__name__, exc_info=exc)
        return JSONResponse(status_code=503, content={"detail": "Máy chủ không kết nối được database. Xem terminal backend."})
    except ProgrammingError as exc:
        logger.error("Lỗi schema, hãy chạy: alembic upgrade head", exc_info=exc)
        return JSONResponse(status_code=503, content={"detail": "Database chưa sẵn sàng. Hãy chạy: alembic upgrade head."})
    except Exception as exc:
        logger.error("Lỗi tại %s", request.url.path, exc_info=exc)
        return JSONResponse(status_code=500, content={"detail": "Lỗi máy chủ. Xem terminal backend."})


# Thêm sau cùng để CORS bọc ngoài, mọi phản hồi lỗi đều đọc được từ trình duyệt
app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
