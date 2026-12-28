"""Idempotent, advisory-locked Alembic migration runner for serverless startups."""

from __future__ import annotations

import logging
from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy import text

from app.db.session import engine

logger = logging.getLogger("bearlingo.migrate")

_MIGRATION_LOCK_KEY = 814001


def run_auto_migrations() -> None:
    """Run `alembic upgrade head` under a PostgreSQL advisory lock."""
    backend_root = Path(__file__).resolve().parents[2]
    ini_path = backend_root / "alembic.ini"
    script_dir = backend_root / "alembic"
    if not ini_path.exists() or not script_dir.exists():
        logger.warning("Alembic config not found at %s; skipping auto-migration.", ini_path)
        return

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
