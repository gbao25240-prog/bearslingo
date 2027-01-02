import asyncio
from contextlib import asynccontextmanager
import logging
import time
import uuid

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import OperationalError, ProgrammingError

from app.api import admin, admin_curriculum, ai_tutor, analytics, auth, curriculum, gamification, journey, learning, listening, notifications, placement, recommendations, skills, study, users, vocabulary
from app.api.health import router
from app.core.config import settings
from app.db.migrate import run_auto_migrations
from app.services.notifications import run_scheduled_cycle

logging.basicConfig(
    level=settings.log_level,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)
logger = logging.getLogger("bearlingo")


@asynccontextmanager
async def lifespan(_app: FastAPI):
    if settings.auto_migrate:
        if settings.is_serverless_production:
            logger.warning(
                "AUTO_MIGRATE is disabled on Production Serverless. "
                "Run 'alembic upgrade head' manually with DATABASE_URL_UNPOOLED."
            )
        else:
            await asyncio.to_thread(run_auto_migrations)
    task: asyncio.Task | None = None
    if settings.scheduler_enabled and settings.scheduler_interval_seconds > 0:
        async def _scheduler_loop():
            while True:
                try:
                    await asyncio.to_thread(run_scheduled_cycle)
                except asyncio.CancelledError:
                    raise
                except Exception:
                    logger.exception("Unexpected error in notification scheduler loop.")
                await asyncio.sleep(settings.scheduler_interval_seconds)

        task = asyncio.create_task(_scheduler_loop())
    try:
        yield
    finally:
        if task is not None:
            task.cancel()
            try:
                await task
            except asyncio.CancelledError:
                pass


app = FastAPI(
    title="BEARLINGO API",
    docs_url=None if settings.environment == "production" else "/docs",
    redoc_url=None if settings.environment == "production" else "/redoc",
    lifespan=lifespan,
)
for r in (
    router,
    auth.router,
    users.router,
    learning.router,
    study.router,
    skills.router,
    placement.router,
    analytics.router,
    recommendations.router,
    ai_tutor.router,
    notifications.router,
    gamification.router,
    admin.router,
    curriculum.router,
    admin_curriculum.router,
    vocabulary.router,
    listening.router,
    journey.router,
):
    app.include_router(r, prefix="/api/v1")


def _apply_security_headers(response, request_id: str):
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = "camera=(), geolocation=()"
    if settings.environment == "production":
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    return response


@app.middleware("http")
async def guard(request: Request, call_next):
    request_id = request.headers.get("x-request-id") or uuid.uuid4().hex[:12]
    started = time.monotonic()
    origin = request.headers.get("origin")
    host = request.headers.get("x-forwarded-host") or request.headers.get("host") or ""
    is_same_origin_https = bool(origin and host and origin == f"https://{host}")
    if (
        request.method not in ("GET", "HEAD", "OPTIONS")
        and origin
        and not is_same_origin_https
        and origin not in settings.cors_origins
    ):
        res = JSONResponse(
            status_code=403,
            content={"detail": "Nguồn yêu cầu không hợp lệ."},
        )
        return _apply_security_headers(res, request_id)
    try:
        res = await call_next(request)
    except OperationalError as exc:
        logger.error("request_id=%s db_error=%s path=%s", request_id, type(exc.orig).__name__, request.url.path)
        res = JSONResponse(
            status_code=503,
            content={"detail": "Máy chủ không kết nối được database. Xem terminal backend."},
        )
    except ProgrammingError:
        logger.error("request_id=%s schema_error path=%s (run: alembic upgrade head)", request_id, request.url.path)
        res = JSONResponse(
            status_code=503,
            content={"detail": "Database chưa sẵn sàng. Hãy chạy: alembic upgrade head."},
        )
    except Exception:
        logger.exception("request_id=%s unhandled_error path=%s", request_id, request.url.path)
        res = JSONResponse(status_code=500, content={"detail": "Lỗi máy chủ. Xem terminal backend."})

    duration_ms = int((time.monotonic() - started) * 1000)
    logger.info(
        "request_id=%s method=%s path=%s status=%s duration_ms=%d",
        request_id,
        request.method,
        request.url.path,
        res.status_code,
        duration_ms,
    )
    return _apply_security_headers(res, request_id)


# Thêm sau cùng để CORS bọc ngoài, mọi phản hồi lỗi đều đọc được từ trình duyệt
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
