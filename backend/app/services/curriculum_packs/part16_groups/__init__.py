"""Registry of all Part 16 Group 2-9 Core Curriculum Expansions (Group 1 preserved untouched)."""

from __future__ import annotations

from app.services.curriculum_packs.part16_groups.group2_en_b1_b2 import GROUP2_EN_B1_B2
from app.services.curriculum_packs.part16_groups.group3_en_c1_c2 import GROUP3_EN_C1_C2
from app.services.curriculum_packs.part16_groups.group4_zh_hsk import GROUP4_ZH_HSK
from app.services.curriculum_packs.part16_groups.group5_ja_jlpt import GROUP5_JA_JLPT
from app.services.curriculum_packs.part16_groups.group6_ko_topik import GROUP6_KO_TOPIK
from app.services.curriculum_packs.part16_groups.group7_fr_cefr import GROUP7_FR_CEFR
from app.services.curriculum_packs.part16_groups.group8_de_cefr import GROUP8_DE_CEFR
from app.services.curriculum_packs.part16_groups.group9_es_cefr import GROUP9_ES_CEFR
from app.services.curriculum_packs.part18_listening import PART18_LISTENING_EXPANSION

PART16_GROUPS_BY_NUMBER: dict[int, tuple[str, dict[str, dict]]] = {
    2: ("English B1–B2 (CEFR)", GROUP2_EN_B1_B2),
    3: ("English C1–C2 (CEFR)", GROUP3_EN_C1_C2),
    4: ("Chinese HSK 1–6 (HSK 2.0)", GROUP4_ZH_HSK),
    5: ("Japanese JLPT N5–N1", GROUP5_JA_JLPT),
    6: ("Korean TOPIK 1–6", GROUP6_KO_TOPIK),
    7: ("French A1–C2 (CEFR / DELF-DALF)", GROUP7_FR_CEFR),
    8: ("German A1–C2 (CEFR / Goethe)", GROUP8_DE_CEFR),
    9: ("Spanish A1–C2 (CEFR / DELE-PCIC)", GROUP9_ES_CEFR),
}

ALL_PART16_GROUP_EXPANSIONS: dict[str, dict] = {}
for _group_num, (_label, _pack) in PART16_GROUPS_BY_NUMBER.items():
    for _slug, _spec in _pack.items():
        assert _slug not in ALL_PART16_GROUP_EXPANSIONS, f"Duplicate expansion slug: {_slug}"
        ALL_PART16_GROUP_EXPANSIONS[_slug] = _spec

# Merge Part 18 Listening modules cleanly into the matching curricula without mutating originals
for _l_slug, _l_spec in PART18_LISTENING_EXPANSION.items():
    if _l_slug in ALL_PART16_GROUP_EXPANSIONS:
        base = ALL_PART16_GROUP_EXPANSIONS[_l_slug]
        ALL_PART16_GROUP_EXPANSIONS[_l_slug] = {
            **base,
            "modules": [*base.get("modules", []), *_l_spec.get("modules", [])],
        }
    else:
        ALL_PART16_GROUP_EXPANSIONS[_l_slug] = _l_spec

# Curricula promoted to full 50-lesson Master Curricula (Part 19 A1-A2, Part 20 B1-B2,
# and Part 21 C1-C2) are managed directly by `sync_part19_en_master_curricula` so Part 16
# legacy modules are not re-inserted during normal seeding.
for _promoted_slug in (
    "en-b1-work-opinions",
    "en-b2-argumentation",
    "en-c1-nuanced-discourse",
    "en-c2-rhetoric-precision",
):
    ALL_PART16_GROUP_EXPANSIONS.pop(_promoted_slug, None)
