"""Standalone cron/worker entry point for BEARLINGO Part 11 reminders & weekly summaries.

Usage:
    cd backend && python -m scripts.run_reminders

Safe to invoke concurrently from external cron jobs or multiple workers because
run_scheduled_cycle() coordinates via PostgreSQL advisory lock + unique dedupe_key.
"""

from app.services.notifications import run_scheduled_cycle


def main() -> None:
    result = run_scheduled_cycle()
    print("BEARLINGO reminder cycle:", result)


if __name__ == "__main__":
    main()
