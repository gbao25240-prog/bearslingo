# BEARLINGO Part 16.2 – Core Curriculum Development Progress Tracker

- **Version**: `16.2.0`
- **Last Updated**: `2026-12-29`
- **Execution Mode**: Single Agent (Sequential, Group-by-Group)
- **Schema Target**: PostgreSQL `curricula` → `curriculum_modules` → `curriculum_units` → `curriculum_lessons` → `curriculum_exercises` (Alembic head `h6c0f42a9e53`)

## 1. Skills Audit & Usage Registry

| Skill | Installed | Path / Verification | Status in Part 16.2 |
| --- | :---: | --- | --- |
| `curriculum-design` | Yes | `C:\Users\PC\.gemini\config\skills\curriculum-design\SKILL.md` | **Applied** (Backward Design, Bloom's Taxonomy, vertical alignment) |
| `instructional-design` | Yes | `C:\Users\PC\.gemini\config\skills\instructional-design\SKILL.md` | **Applied** (ADDIE/LXD, ABCD objectives, cognitive load chunking) |
| `assessment-design` | Yes | `C:\Users\PC\.gemini\config\skills\assessment-design\SKILL.md` | **Applied** (Application/scenario items, plausible distractors, teaching feedback) |
| `localization-i18n` | Yes | `C:\Users\PC\.gemini\config\skills\localization-i18n\SKILL.md` | **Applied** (UTF-8 safety, natural Vietnamese explanations, locale/cultural accuracy; ERP-only sections skipped) |
| `document_deliverables` | **No** | Not present in global or `.agents/skills/` | **Self-fulfilled** by Agent (structured Markdown + DB-compatible IDs) |
| `testing` | Yes | `C:\Users\PC\.gemini\config\skills\testing\SKILL.md` | **Applied** (Automated content validation script per completed group) |
| `code-review` | Yes | `C:\Users\PC\.gemini\config\skills\code-review\SKILL.md` | **Pending** (Used when integrating validated content into seed/backend) |

## 2. Master Progress Matrix (7 Languages × 41 Levels)

Status legend: `Completed` | `In Progress` | `Needs Review` | `Blocked` | `Pending`

| Group | Language | Level | Framework | Source Ref | Curriculum Map | Modules / Units / Lessons (Core) | Assessments (U/M/F) | QA Report | Status |
| :---: | --- | --- | --- | :---: | :---: | :---: | :---: | :---: | --- |
| **G1** | English (`en`) | **A1** | CEFR | Verified | Upgraded | 5M / 10U / 20L (60 ex) | 10U / 5M / 1F (47 ex) | [en-a1-a2-qa.md](quality-reports/en-a1-a2-qa.md) | **Completed** |
| **G1** | English (`en`) | **A2** | CEFR | Verified | Upgraded | 5M / 10U / 20L (60 ex) | 10U / 5M / 1F (47 ex) | [en-a1-a2-qa.md](quality-reports/en-a1-a2-qa.md) | **Completed** |
| G2 | English (`en`) | B1 | CEFR | Verified | Baseline Map | Planned (5M/10U/20L) | Planned | Pending | Pending |
| G2 | English (`en`) | B2 | CEFR | Verified | Baseline Map | Planned (5M/10U/20L) | Planned | Pending | Pending |
| G3 | English (`en`) | C1 | CEFR | Verified | Baseline Map | Planned (5M/10U/20L) | Planned | Pending | Pending |
| G3 | English (`en`) | C2 | CEFR | Verified | Baseline Map | Planned (5M/10U/20L) | Planned | Pending | Pending |
| G4 | Chinese (`zh`) | HSK 1–6 | HSK 2.0 | Verified | Baseline Map | Pending | Pending | Pending | Pending |
| G5 | Japanese (`ja`) | JLPT N5–N1 | JLPT | Verified | Baseline Map | Pending | Pending | Pending | Pending |
| G6 | Korean (`ko`) | TOPIK 1–6 | TOPIK + KSIF | Verified | Baseline Map | Pending | Pending | Pending | Pending |
| G7 | French (`fr`) | A1–C2 | CEFR / DELF-DALF | Verified | Baseline Map | Pending | Pending | Pending | Pending |
| G8 | German (`de`) | A1–C2 | CEFR / Goethe | Verified | Baseline Map | Pending | Pending | Pending | Pending |
| G9 | Spanish (`es`) | A1–C2 | CEFR / PCIC-DELE | Verified | Baseline Map | Pending | Pending | Pending | Pending |

## 3. Naming & ID Convention (DB-Compatible)
- **Curriculum slug**: `{lang}-{level}-core` (mapped to existing DB slugs where applicable, e.g., `en-a1-foundations`, `en-a2-everyday-past-travel`).
- **Module ID**: `{LANG}-{LEVEL}-M{01..05}`
- **Unit ID**: `{LANG}-{LEVEL}-M{01..05}-U{1..2}`
- **Lesson ID**: `{LANG}-{LEVEL}-L{01..20}` (stable, unique slug: `{lang}-{level}-l{01..20}-{topic}`)
- **Exercise ID**: `{LANG}-{LEVEL}-EX-{scope}-{###}` (`scope`: `L`, `U`, `M`, `F`)
