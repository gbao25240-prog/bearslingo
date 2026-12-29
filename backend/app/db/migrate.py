"""Idempotent Alembic migration runner (local/non-serverless only).

Production Serverless (Vercel) MUST NOT run Alembic migrations automatically
at cold start over a pooled DATABASE_URL. Run migrations explicitly before
deploying using DATABASE_URL_UNPOOLED:

    DATABASE_URL="$DATABASE_URL_UNPOOLED" alembic upgrade head
"""

from __future__ import annotations

import logging
import os
from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy import text

from app.core.config import settings
from app.db.session import engine

logger = logging.getLogger("bearlingo.migrate")

_MIGRATION_LOCK_KEY = 814001


def _is_pooled_url(url: str) -> bool:
    lowered = url.lower()
    return "-pooler." in lowered or "pgbouncer=true" in lowered


def run_auto_migrations() -> bool:
    """Run `alembic upgrade head` under a PostgreSQL advisory lock when safe.

    Returns True if migrations were executed, False if skipped by safety guards.
    """
    if settings.is_serverless_production or (
        os.getenv("VERCEL") and settings.environment == "production"
    ):
        logger.warning(
            "Skipping AUTO_MIGRATE on Production Serverless. "
            "Run 'alembic upgrade head' manually with DATABASE_URL_UNPOOLED before deploying."
        )
        return False

    migration_url = settings.database_url_unpooled or settings.database_url
    if _is_pooled_url(migration_url):
        logger.warning(
            "Skipping AUTO_MIGRATE because the configured database URL appears pooled "
            "(PgBouncer/Neon pooler). Set DATABASE_URL_UNPOOLED and run 'alembic upgrade head' manually."
        )
        return False

    backend_root = Path(__file__).resolve().parents[2]
    ini_path = backend_root / "alembic.ini"
    script_dir = backend_root / "alembic"
    if not ini_path.exists() or not script_dir.exists():
        logger.warning("Alembic config not found at %s; skipping auto-migration.", ini_path)
        return False

    cfg = Config(str(ini_path))
    cfg.set_main_option("script_location", str(script_dir))

    with engine.connect() as conn:
        dialect = conn.dialect.name
        if dialect == "postgresql":
            conn.execute(text("SELECT pg_advisory_lock(:k)"), {"k": _MIGRATION_LOCK_KEY})
            conn.commit()
        try:
            command.upgrade(cfg, "head")
            logger.info("Alembic auto-migration reached head.")
        finally:
            if dialect == "postgresql":
                conn.execute(text("SELECT pg_advisory_unlock(:k)"), {"k": _MIGRATION_LOCK_KEY})
                conn.commit()
    return True
