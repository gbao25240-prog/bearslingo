"""Standalone CLI validator for BEARLINGO Part 27 Master Vocabulary Corpus (packs + local DB)."""

from __future__ import annotations

import json
import sys

from app.db.session import SessionLocal
from app.services.vocabulary_packs import validate_all_packs, validate_db_vocabulary_corpus


def main() -> int:
    pack_report = validate_all_packs()
    print("=== PACK VALIDATION ===")
    print(json.dumps(pack_report, ensure_ascii=False, indent=2))

    with SessionLocal() as db:
        db_report = validate_db_vocabulary_corpus(db)
    print("\n=== DATABASE CORPUS VALIDATION ===")
    print(json.dumps(db_report, ensure_ascii=False, indent=2))

    if not pack_report["valid"] or not db_report["valid"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
