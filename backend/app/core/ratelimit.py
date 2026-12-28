"""Giới hạn tần suất trong bộ nhớ: chỉ đúng khi chạy một tiến trình."""
import threading
import time

from fastapi import HTTPException

hits: dict[str, list[float]] = {}
_lock = threading.Lock()


def limit(
    key: str,
    maximum: int = 5,
    seconds: int = 900,
    detail: str = "Thử quá nhiều lần. Hãy đợi 15 phút.",
) -> None:
    with _lock:
        t = time.monotonic()
        recent = [x for x in hits.get(key, []) if t - x < seconds]
        if len(recent) >= maximum:
            raise HTTPException(429, detail)
        hits[key] = [*recent, t]
