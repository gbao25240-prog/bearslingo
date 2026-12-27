"""Giới hạn tần suất trong bộ nhớ: chỉ đúng khi chạy một tiến trình."""
import time

from fastapi import HTTPException

hits: dict[str, list[float]] = {}


def limit(key: str, maximum: int = 5, seconds: int = 900) -> None:
    t = time.monotonic()
    recent = [x for x in hits.get(key, []) if t - x < seconds]
    if len(recent) >= maximum:
        raise HTTPException(429, "Thử quá nhiều lần. Hãy đợi 15 phút.")
    hits[key] = [*recent, t]
