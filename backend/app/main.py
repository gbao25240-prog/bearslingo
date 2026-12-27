import logging

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api import auth, users
from app.api.health import router
from app.core.config import settings

logging.basicConfig(level=settings.log_level)
logger = logging.getLogger("bearlingo")
app = FastAPI(title="BEARLINGO API")
app.add_middleware(CORSMiddleware, allow_origins=settings.cors_origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
for r in (router, auth.router, users.router):
    app.include_router(r, prefix="/api/v1")


@app.middleware("http")
async def check_origin(request: Request, call_next):
    origin = request.headers.get("origin")
    if request.method not in ("GET", "HEAD", "OPTIONS") and origin and origin not in settings.cors_origins:
        return JSONResponse(status_code=403, content={"detail": "Nguồn yêu cầu không hợp lệ."})
    return await call_next(request)


@app.exception_handler(Exception)
async def unhandled(request: Request, exc: Exception) -> JSONResponse:
    logger.error("Lỗi tại %s", request.url.path, exc_info=exc)
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})
