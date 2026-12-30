"""Automated Content Quality Governance Validator for BEARLINGO Part 16."""

from __future__ import annotations

import re
from collections import Counter
from statistics import mean

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.curriculum import (
    Curriculum,
    CurriculumExercise,
    CurriculumLesson,
    CurriculumModule,
    CurriculumUnit,
    Language,
    ProficiencyLevel,
)
from app.services.curriculum import (
    MCQ_EXERCISE_TYPES,
    _is_predictable_order,
    _norm_text,
    serialize_exercise_for_learner,
)

PLACEHOLDER_PATTERNS = (
    re.compile(r"\blorem ipsum\b", re.IGNORECASE),
    re.compile(r"\bTODO\b"),
    re.compile(r"\bTBD\b", re.IGNORECASE),
    re.compile(r"\bplaceholder\b", re.IGNORECASE),
    re.compile(r"\bsample text here\b", re.IGNORECASE),
)

DEV_LEAK_PATTERNS = (
    re.compile(r"\bPart\s*1[5-9]\b|\bPart\s*2[0-9]\b", re.IGNORECASE),
    re.compile(r"\b(?:en|zh|ja|ko|fr|de|es)-[a-z0-9]+-[a-z0-9-]{4,}\b"),
)

CJK_LANGUAGES = frozenset({"zh", "ja"})


def _has_placeholder(text: str) -> bool:
    val = text or ""
    return any(p.search(val) for p in PLACEHOLDER_PATTERNS)


def validate_exercise(ex: CurriculumExercise, *, strict: bool = False) -> list[str]:
    issues: list[str] = []
    if not ex.prompt or len(ex.prompt.strip()) < 5:
        issues.append(f"Exercise #{ex.id}: prompt quá ngắn (< 5 ký tự).")
    if _has_placeholder(ex.prompt):
        issues.append(f"Exercise #{ex.id}: phát hiện nội dung placeholder trong prompt.")
    if not ex.explanation or len(ex.explanation.strip()) < 5:
        issues.append(f"Exercise #{ex.id}: thiếu giải thích đáp án.")
    ca = ex.correct_answer or {}
    payload = ex.payload or {}
    if ex.exercise_type in MCQ_EXERCISE_TYPES:
        opts = payload.get("options") or []
        val = ca.get("value")
        if len(opts) < 2:
            issues.append(f"Exercise #{ex.id}: trắc nghiệm cần ít nhất 2 lựa chọn.")
        elif val not in opts:
            issues.append(f"Exercise #{ex.id}: đáp án đúng '{val}' không nằm trong danh sách options.")
        else:
            norm_opts = [_norm_text(o) for o in opts]
            if len(set(norm_opts)) < len(norm_opts):
                issues.append(f"Exercise #{ex.id}: phát hiện phương án trắc nghiệm trùng lặp hoặc mơ hồ.")
            if strict and len(opts) >= 3:
                ans_len = len(str(val))
                other_lens = [len(str(o)) for o in opts if str(o) != str(val)]
                if other_lens:
                    other_avg = mean(other_lens)
                    ratio = (ans_len / other_avg) if other_avg > 0 else 0.0
                    diff = ans_len - other_avg
                    is_severe_long = ans_len >= 40 and ratio >= 1.5 and diff >= 25
                    is_extreme_short = 15 <= ans_len < 40 and ratio >= 2.2 and diff >= 12
                    if is_severe_long or is_extreme_short:
                        issues.append(
                            f"Exercise #{ex.id}: thiên lệch độ dài đáp án MCQ (đáp án={ans_len} ký tự vs TB nhiễu={other_avg:.1f}, tỷ lệ={ratio:.2f}x)."
                        )
    elif ex.exercise_type == "true_false":
        if str(ca.get("value", "")).lower() not in ("true", "false"):
            issues.append(f"Exercise #{ex.id}: true_false phải có correct_answer.value là 'true' hoặc 'false'.")
    elif ex.exercise_type == "sentence_ordering":
        order = ca.get("order")
        if not isinstance(order, list) or len(order) < 2:
            issues.append(f"Exercise #{ex.id}: sentence_ordering cần danh sách order >= 2 từ.")
        else:
            words = payload.get("words")
            if isinstance(words, list) and words:
                if sorted(str(w) for w in words) != sorted(str(w) for w in order):
                    issues.append(f"Exercise #{ex.id}: sentence_ordering payload.words không khớp tập từ với order.")
                elif strict and _is_predictable_order([str(w) for w in words], [str(w) for w in order]):
                    issues.append(f"Exercise #{ex.id}: sentence_ordering payload.words bị sắp xếp dễ đoán (trùng gốc/đảo ngược/xoay vòng).")
    elif ex.exercise_type == "matching":
        pairs = ca.get("pairs")
        if not isinstance(pairs, dict) or len(pairs) < 2:
            issues.append(f"Exercise #{ex.id}: matching cần ít nhất 2 cặp nối.")
        else:
            left = payload.get("left")
            right = payload.get("right")
            if isinstance(left, list) and set(str(x) for x in left) != set(str(k) for k in pairs.keys()):
                issues.append(f"Exercise #{ex.id}: matching payload.left không khớp khóa pairs.")
            if isinstance(right, list) and set(str(x) for x in right) != set(str(v) for v in pairs.values()):
                issues.append(f"Exercise #{ex.id}: matching payload.right không khớp giá trị pairs.")
            if len(set(str(v) for v in pairs.values())) < len(pairs):
                issues.append(f"Exercise #{ex.id}: matching có giá trị vế phải trùng lặp gây mơ hồ.")
    elif ex.exercise_type == "fill_blank":
        accepted_list = ca.get("accepted") if isinstance(ca.get("accepted"), list) else []
        raw_val = ca.get("value") or (accepted_list[0] if accepted_list else "")
        val = str(raw_val or "").strip()
        if not val:
            issues.append(f"Exercise #{ex.id}: fill_blank thiếu đáp án correct_answer.value/accepted.")
        elif strict:
            vl = val.lower()
            hint = str(payload.get("hint") or "").strip()
            hl = hint.lower()
            prompt_text = ex.prompt or ""
            pl_low = prompt_text.lower()

            # 1. Hint leakage detection (allow multi-choice pools like "a hoặc an", "some or any")
            is_choice_pool = bool(re.search(r"\b(hoặc|or)\b", hl)) and not hl.startswith(("ví dụ:", "example:"))
            if hl:
                if hl.startswith(("ví dụ:", "example:")) and vl in hl:
                    issues.append(f"Exercise #{ex.id}: payload.hint lộ thẳng đáp án '{val}' qua ví dụ.")
                elif hl == vl or f"'{vl}'" in hl or f'"{vl}"' in hl:
                    issues.append(f"Exercise #{ex.id}: payload.hint lộ trực tiếp đáp án '{val}'.")
                elif not is_choice_pool and re.search(r"(?<!\w)" + re.escape(vl) + r"(?!\w)", hl):
                    issues.append(f"Exercise #{ex.id}: payload.hint chứa đáp án '{val}' ngoài nhóm lựa chọn.")

            # 2. Prompt direct answer leakage (quoted or unquoted parenthetical exact answer outside choice lists)
            if len(vl) >= 4:
                has_quoted_leak = (f"'{vl}'" in pl_low or f'"{vl}"' in pl_low) and not (
                    re.search(r"['\"]" + re.escape(vl) + r"['\"]\s*(hoặc|or|/)\s*['\"]", pl_low)
                    or re.search(r"['\"]\s*(hoặc|or|/)\s*['\"]" + re.escape(vl) + r"['\"]", pl_low)
                )
                has_paren_leak = False
                for m_par in re.finditer(r"\(([^()]{1,80})\)", pl_low):
                    inner = m_par.group(1).strip()
                    # Allow explicit choice pools inside parentheses (e.g. "(much/many)", "(have hoặc has)")
                    if re.search(r"\b(hoặc|or)\b|/", inner):
                        continue
                    if re.search(r":\s*" + re.escape(vl) + r"$", inner):
                        has_paren_leak = True
                        break
                    if inner == vl:
                        # Allow legitimate single-word verb conjugation cues directly after a blank: "___ (watch)"
                        before = pl_low[: m_par.start()]
                        if " " not in vl and re.search(r"_{2,}\s*$", before):
                            continue
                        has_paren_leak = True
                        break
                if has_quoted_leak or has_paren_leak:
                    issues.append(f"Exercise #{ex.id}: prompt lộ thẳng đáp án '{val}' trong dấu ngoặc.")

            # 3. Letter-count & explicit word-count consistency checks
            letters_only = re.sub(r"[^A-Za-z]", "", val)
            if letters_only:
                for m_ch in re.finditer(r"(\d+)\s*chữ\s*cái", prompt_text, re.IGNORECASE):
                    claimed_letters = int(m_ch.group(1))
                    # Ignore phrases explicitly saying "động từ gốc N chữ cái"
                    ctx_before = prompt_text[max(0, m_ch.start() - 20) : m_ch.start()].lower()
                    if "gốc" in ctx_before:
                        continue
                    if claimed_letters != len(letters_only):
                        issues.append(
                            f"Exercise #{ex.id}: prompt ghi '{claimed_letters} chữ cái' nhưng đáp án '{val}' có {len(letters_only)} chữ cái."
                        )
            m_words = re.search(r"điền\s+(\d+)\s+từ\b", prompt_text, re.IGNORECASE)
            if m_words:
                claimed_words = int(m_words.group(1))
                actual_words = len([w for w in re.split(r"[\s/]+", val) if w])
                if claimed_words != actual_words:
                    issues.append(
                        f"Exercise #{ex.id}: prompt ghi 'điền {claimed_words} từ' nhưng đáp án '{val}' có {actual_words} từ."
                    )
    return issues


def validate_lesson(db: Session, lesson: CurriculumLesson) -> list[str]:
    issues: list[str] = []
    if not lesson.objective or len(lesson.objective.strip()) < 10:
        issues.append(f"Lesson '{lesson.slug}': thiếu mục tiêu học tập rõ ràng.")
    if _has_placeholder(lesson.title) or _has_placeholder(lesson.objective):
        issues.append(f"Lesson '{lesson.slug}': phát hiện nội dung placeholder.")
    content = lesson.content or {}
    has_any_section = any(
        bool(content.get(k)) for k in ("vocabulary", "grammar", "reading", "listening", "speaking", "writing")
    )
    if not has_any_section:
        issues.append(f"Lesson '{lesson.slug}': chưa có nội dung giảng dạy thực tế.")
    exercises = db.scalars(select(CurriculumExercise).where(CurriculumExercise.lesson_id == lesson.id)).all()
    if len(exercises) < 2:
        issues.append(f"Lesson '{lesson.slug}': cần ít nhất 2 bài tập thực hành (hiện có {len(exercises)}).")
    for ex in exercises:
        issues.extend(validate_exercise(ex))
    return issues


def validate_curriculum(db: Session, curr: Curriculum) -> dict:
    """Validate a single curriculum end-to-end before publishing."""
    issues: list[str] = []
    if not curr.description or len(curr.description.strip()) < 10:
        issues.append("Giáo trình thiếu mô tả chi tiết.")
    if _has_placeholder(curr.title) or _has_placeholder(curr.description):
        issues.append("Giáo trình chứa từ khóa placeholder.")

    modules = db.scalars(select(CurriculumModule).where(CurriculumModule.curriculum_id == curr.id)).all()
    if not modules:
        issues.append("Giáo trình chưa có chương (Module).")
    mod_ids = [m.id for m in modules]
    units = db.scalars(select(CurriculumUnit).where(CurriculumUnit.module_id.in_(mod_ids))).all() if mod_ids else []
    unit_ids = [u.id for u in units]
    lessons = db.scalars(select(CurriculumLesson).where(CurriculumLesson.unit_id.in_(unit_ids))).all() if unit_ids else []
    if not lessons:
        issues.append("Giáo trình chưa có bài học (Lesson).")

    for lesson in lessons:
        issues.extend(validate_lesson(db, lesson))

    unit_assessments = (
        db.scalars(
            select(CurriculumExercise).where(
                CurriculumExercise.unit_id.in_(unit_ids), CurriculumExercise.assessment_scope == "unit"
            )
        ).all()
        if unit_ids
        else []
    )
    for ex in unit_assessments:
        issues.extend(validate_exercise(ex))

    final_assessments = db.scalars(
        select(CurriculumExercise).where(
            CurriculumExercise.curriculum_id == curr.id, CurriculumExercise.assessment_scope == "final"
        )
    ).all()
    if not final_assessments:
        issues.append("Giáo trình chưa có bài kiểm tra cuối khóa (Final Assessment).")
    for ex in final_assessments:
        issues.extend(validate_exercise(ex))

    return {
        "curriculum_id": curr.id,
        "slug": curr.slug,
        "passed": len(issues) == 0,
        "issue_count": len(issues),
        "issues": issues,
    }


def _scan_nested_text_hygiene(obj: object, prefix: str, issues: list[str], *, check_dev_leaks: bool = False) -> None:
    if isinstance(obj, str):
        if _has_placeholder(obj):
            issues.append(f"{prefix}: phát hiện nội dung placeholder.")
        if check_dev_leaks:
            if "**" in obj:
                issues.append(f"{prefix}: chứa ký tự markdown thô '**' không được render.")
            if "`" in obj:
                issues.append(f"{prefix}: chứa ký tự backtick thô '`' không được render.")
            for pat in DEV_LEAK_PATTERNS:
                if pat.search(obj):
                    issues.append(f"{prefix}: chứa nhãn nội bộ/slug kỹ thuật lộ ra giao diện người học.")
                    break
    elif isinstance(obj, dict):
        for k, v in obj.items():
            _scan_nested_text_hygiene(v, f"{prefix}.{k}", issues, check_dev_leaks=check_dev_leaks)
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            _scan_nested_text_hygiene(item, f"{prefix}[{i}]", issues, check_dev_leaks=check_dev_leaks)


def validate_curriculum_assessment_integrity(db: Session, curr: Curriculum, exercises: list[CurriculumExercise]) -> list[str]:
    """Reusable language-agnostic psychometric & serialization integrity validator across any curriculum."""
    issues: list[str] = []
    mcq_rows = [e for e in exercises if e.exercise_type in MCQ_EXERCISE_TYPES]
    if len(mcq_rows) >= 10:
        # Verify serialized learner options have no systematic position bias across simulated users
        pos_counter: Counter[int] = Counter()
        total_checked = 0
        for uid in (101, 202, 303):
            for ex in mcq_rows:
                ser = serialize_exercise_for_learner(ex, user_id=uid, attempt_seed=0)
                opts = ser["payload"].get("options") or []
                ans = (ex.correct_answer or {}).get("value")
                if ans in opts:
                    pos_counter[opts.index(ans)] += 1
                    total_checked += 1
        if total_checked > 0:
            top_pos, top_cnt = pos_counter.most_common(1)[0]
            share = top_cnt / total_checked
            if share >= 0.45:
                issues.append(
                    f"Curriculum '{curr.slug}': phát hiện thiên lệch vị trí đáp án MCQ sau serialize "
                    f"(vị trí {top_pos} chiếm {share * 100:.1f}%)."
                )

    # Verify serialized sentence_ordering tiles never collapse to predictable cyclic/identity order
    for ex in exercises:
        if ex.exercise_type == "sentence_ordering":
            order = (ex.correct_answer or {}).get("order") or []
            if len(order) >= 4:
                ser = serialize_exercise_for_learner(ex, user_id=101, attempt_seed=0)
                words = ser["payload"].get("words") or []
                norm_w = [_norm_text(w).rstrip(".!?。？！") for w in words]
                norm_o = [_norm_text(w).rstrip(".!?。？！") for w in order]
                if _is_predictable_order(norm_w, norm_o):
                    issues.append(f"Exercise #{ex.id}: sentence_ordering sau serialize vẫn ở thứ tự dễ đoán.")
    return issues


def validate_master_curriculum(db: Session, curr: Curriculum) -> dict:
    """Strict Master Curriculum QA Validator (pedagogical depth, 4-skill balance, psychometric integrity)."""
    base = validate_curriculum(db, curr)
    issues: list[str] = list(base["issues"])

    modules = db.scalars(
        select(CurriculumModule).where(CurriculumModule.curriculum_id == curr.id).order_by(CurriculumModule.sort_order, CurriculumModule.id)
    ).all()
    if len(modules) < 5:
        issues.append(f"Master curriculum '{curr.slug}': cần tối thiểu 5 Modules (hiện có {len(modules)}).")

    total_units = 0
    total_lessons = 0
    total_exercises = 0
    seen_slugs: set[str] = set()
    all_curriculum_exercises: list[CurriculumExercise] = []

    for mod in modules:
        units = db.scalars(
            select(CurriculumUnit).where(CurriculumUnit.module_id == mod.id).order_by(CurriculumUnit.sort_order, CurriculumUnit.id)
        ).all()
        if not units:
            issues.append(f"Module '{mod.title}': không có Unit nào.")
        mod_ex = db.scalars(
            select(CurriculumExercise).where(CurriculumExercise.module_id == mod.id, CurriculumExercise.assessment_scope == "module")
        ).all()
        total_exercises += len(mod_ex)
        all_curriculum_exercises.extend(mod_ex)
        if len(mod_ex) < 3:
            issues.append(f"Module '{mod.title}': cần ít nhất 3 câu kiểm tra Chương (hiện có {len(mod_ex)}).")
        if len({e.prompt for e in mod_ex}) != len(mod_ex):
            issues.append(f"Module '{mod.title}': phát hiện câu hỏi trùng lặp trong bài kiểm tra Chương.")
        for ex in mod_ex:
            issues.extend(validate_exercise(ex, strict=True))

        for unit in units:
            total_units += 1
            lessons = db.scalars(
                select(CurriculumLesson).where(CurriculumLesson.unit_id == unit.id).order_by(CurriculumLesson.sort_order, CurriculumLesson.id)
            ).all()
            if len(lessons) < 5:
                issues.append(f"Unit '{unit.title}': cần ít nhất 5 bài học đầy đủ kỹ năng (hiện có {len(lessons)}).")

            unit_ex = db.scalars(
                select(CurriculumExercise).where(CurriculumExercise.unit_id == unit.id, CurriculumExercise.assessment_scope == "unit")
            ).all()
            total_exercises += len(unit_ex)
            all_curriculum_exercises.extend(unit_ex)
            if len(unit_ex) < 3:
                issues.append(f"Unit '{unit.title}': cần ít nhất 3 câu kiểm tra Unit (hiện có {len(unit_ex)}).")
            if len({e.prompt for e in unit_ex}) != len(unit_ex):
                issues.append(f"Unit '{unit.title}': phát hiện câu hỏi trùng lặp trong Unit Assessment.")
            for ex in unit_ex:
                issues.extend(validate_exercise(ex, strict=True))

            unit_sections: set[str] = set()
            for lesson in lessons:
                total_lessons += 1
                if lesson.slug in seen_slugs:
                    issues.append(f"Lesson '{lesson.slug}': trùng lặp slug trong giáo trình.")
                seen_slugs.add(lesson.slug)

                c = lesson.content or {}
                _scan_nested_text_hygiene(c, f"Lesson '{lesson.slug}'.content", issues, check_dev_leaks=True)
                for req_key in ("learning_objectives", "introduction", "guided_practice", "independent_practice", "summary", "knowledge_connection"):
                    if not c.get(req_key):
                        issues.append(f"Lesson '{lesson.slug}': thiếu phần sư phạm bắt buộc '{req_key}'.")

                if c.get("guided_practice") and not isinstance(c.get("guided_practice"), dict):
                    issues.append(f"Lesson '{lesson.slug}': guided_practice phải là object có steps/worked_example.")
                if c.get("independent_practice") and not isinstance(c.get("independent_practice"), dict):
                    issues.append(f"Lesson '{lesson.slug}': independent_practice phải là object có task/self_check.")
                if c.get("summary") and not isinstance(c.get("summary"), list):
                    issues.append(f"Lesson '{lesson.slug}': summary phải là danh sách điểm ghi nhớ (list).")
                if c.get("knowledge_connection") and not isinstance(c.get("knowledge_connection"), dict):
                    issues.append(f"Lesson '{lesson.slug}': knowledge_connection phải là object có previous/next.")

                for sec in ("vocabulary", "grammar", "reading", "listening", "speaking", "writing"):
                    if c.get(sec):
                        unit_sections.add(sec)

                # Vocabulary depth check
                for v in c.get("vocabulary") or []:
                    if not v.get("word") or not v.get("meaning") or not v.get("example") or not v.get("example_vi"):
                        issues.append(f"Lesson '{lesson.slug}': mục từ vựng '{v.get('word', '?')}' thiếu nghĩa hoặc ví dụ song ngữ.")
                    if not v.get("reading"):
                        issues.append(f"Lesson '{lesson.slug}': mục từ vựng '{v.get('word', '?')}' thiếu phiên âm IPA.")

                # Grammar depth check
                for g in c.get("grammar") or []:
                    if not g.get("title") or not g.get("formula") or not g.get("examples") or not g.get("common_mistakes"):
                        issues.append(f"Lesson '{lesson.slug}': mục ngữ pháp '{g.get('title', '?')}' thiếu công thức, ví dụ hoặc lỗi thường gặp.")

                # Honest audio disclosure & bilingual metadata check for Listening
                if c.get("listening"):
                    lst = c["listening"]
                    if lst.get("audio_status") not in ("tts_only", "studio_audio", "neural_tts"):
                        issues.append(f"Lesson '{lesson.slug}': Listening phải khai báo audio_status hợp lệ minh bạch.")
                    if not lst.get("audio_source"):
                        issues.append(f"Lesson '{lesson.slug}': Listening thiếu metadata audio_source.")
                    if not (lst.get("transcript") or lst.get("audio_text") or lst.get("script")):
                        issues.append(f"Lesson '{lesson.slug}': Listening thiếu transcript/script.")
                    if not lst.get("transcript_vi"):
                        issues.append(f"Lesson '{lesson.slug}': Listening thiếu bản dịch tiếng Việt transcript_vi.")

                # Writing sample length check against stated word_count_target (space-delimited languages)
                if isinstance(c.get("writing"), dict) and curr.language_code not in CJK_LANGUAGES:
                    wr = c["writing"]
                    wct = str(wr.get("word_count_target") or "")
                    sa = str(wr.get("sample_answer") or "")
                    nums = [int(n) for n in re.findall(r"\d+", wct)]
                    if len(nums) >= 2 and sa:
                        sa_words = len(re.findall(r"[A-Za-zÀ-ỹ][A-Za-zÀ-ỹ'-]*", sa))
                        if sa_words < nums[0] or sa_words > nums[-1] + 25:
                            issues.append(
                                f"Lesson '{lesson.slug}': writing.sample_answer có {sa_words} từ, lệch mục tiêu '{wct}'."
                            )

                lex = db.scalars(
                    select(CurriculumExercise).where(CurriculumExercise.lesson_id == lesson.id, CurriculumExercise.assessment_scope == "lesson")
                ).all()
                total_exercises += len(lex)
                all_curriculum_exercises.extend(lex)
                if len(lex) < 3:
                    issues.append(f"Lesson '{lesson.slug}': Master lesson cần ít nhất 3 bài tập chấm điểm (hiện có {len(lex)}).")
                if len({e.prompt for e in lex}) != len(lex):
                    issues.append(f"Lesson '{lesson.slug}': phát hiện bài tập trùng lặp prompt.")
                for ex in lex:
                    issues.extend(validate_exercise(ex, strict=True))

            missing_skills = {"vocabulary", "grammar", "reading", "listening", "speaking", "writing"} - unit_sections
            if missing_skills:
                issues.append(f"Unit '{unit.title}': thiếu kỹ năng/học phần {sorted(missing_skills)}.")

    final_ex = db.scalars(
        select(CurriculumExercise).where(CurriculumExercise.curriculum_id == curr.id, CurriculumExercise.assessment_scope == "final")
    ).all()
    total_exercises += len(final_ex)
    all_curriculum_exercises.extend(final_ex)
    if len(final_ex) < 10:
        issues.append(f"Master curriculum '{curr.slug}': Final Assessment cần ít nhất 10 câu hỏi (hiện có {len(final_ex)}).")
    if len({e.prompt for e in final_ex}) != len(final_ex):
        issues.append(f"Master curriculum '{curr.slug}': phát hiện câu hỏi trùng lặp trong Final Assessment.")
    for ex in final_ex:
        issues.extend(validate_exercise(ex, strict=True))

    issues.extend(validate_curriculum_assessment_integrity(db, curr, all_curriculum_exercises))

    # Deduplicate issues while preserving order (strict validate_exercise runs after base validate_curriculum)
    dedup_issues = list(dict.fromkeys(issues))
    return {
        "curriculum_id": curr.id,
        "slug": curr.slug,
        "passed": len(dedup_issues) == 0,
        "issue_count": len(dedup_issues),
        "issues": dedup_issues,
        "metrics": {
            "modules": len(modules),
            "units": total_units,
            "lessons": total_lessons,
            "exercises": total_exercises,
        },
    }


def build_coverage_and_quality_report(db: Session) -> dict:
    """Real database-backed progress & quality report across all 7 languages and all 41 levels."""
    langs = db.scalars(select(Language).order_by(Language.sort_order, Language.code)).all()
    levels = db.scalars(select(ProficiencyLevel).order_by(ProficiencyLevel.language_code, ProficiencyLevel.sort_order)).all()
    curricula = db.scalars(select(Curriculum)).all()

    curr_by_level: dict[int, list[Curriculum]] = {}
    for c in curricula:
        curr_by_level.setdefault(c.level_id, []).append(c)

    # Pre-aggregate counts per curriculum
    mod_counts = dict(
        db.execute(select(CurriculumModule.curriculum_id, func.count(CurriculumModule.id)).group_by(CurriculumModule.curriculum_id)).all()
    )
    unit_counts = dict(
        db.execute(
            select(CurriculumModule.curriculum_id, func.count(CurriculumUnit.id))
            .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
            .group_by(CurriculumModule.curriculum_id)
        ).all()
    )
    lesson_counts = dict(
        db.execute(
            select(CurriculumModule.curriculum_id, func.count(CurriculumLesson.id))
            .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
            .join(CurriculumLesson, CurriculumLesson.unit_id == CurriculumUnit.id)
            .group_by(CurriculumModule.curriculum_id)
        ).all()
    )
    lesson_ex_counts = dict(
        db.execute(
            select(CurriculumModule.curriculum_id, func.count(CurriculumExercise.id))
            .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
            .join(CurriculumLesson, CurriculumLesson.unit_id == CurriculumUnit.id)
            .join(CurriculumExercise, CurriculumExercise.lesson_id == CurriculumLesson.id)
            .group_by(CurriculumModule.curriculum_id)
        ).all()
    )
    unit_ex_counts = dict(
        db.execute(
            select(CurriculumModule.curriculum_id, func.count(CurriculumExercise.id))
            .join(CurriculumUnit, CurriculumUnit.module_id == CurriculumModule.id)
            .join(CurriculumExercise, CurriculumExercise.unit_id == CurriculumUnit.id)
            .group_by(CurriculumModule.curriculum_id)
        ).all()
    )
    mod_ex_counts = dict(
        db.execute(
            select(CurriculumModule.curriculum_id, func.count(CurriculumExercise.id))
            .join(CurriculumExercise, CurriculumExercise.module_id == CurriculumModule.id)
            .where(CurriculumExercise.lesson_id.is_(None))
            .group_by(CurriculumModule.curriculum_id)
        ).all()
    )
    final_ex_counts = dict(
        db.execute(
            select(CurriculumExercise.curriculum_id, func.count(CurriculumExercise.id))
            .where(CurriculumExercise.curriculum_id.is_not(None))
            .group_by(CurriculumExercise.curriculum_id)
        ).all()
    )

    by_language = []
    totals = {
        "languages": len(langs),
        "levels": len(levels),
        "levels_with_published_curriculum": 0,
        "curricula": 0,
        "quality_checked_curricula": 0,
        "modules": 0,
        "units": 0,
        "lessons": 0,
        "exercises": 0,
    }

    for lang in langs:
        lang_levels = [lv for lv in levels if lv.language_code == lang.code]
        level_rows = []
        lang_covered = 0
        for lv in lang_levels:
            cs = curr_by_level.get(lv.id, [])
            pub = [c for c in cs if c.status == "published"]
            qc = [c for c in cs if c.quality_checked]
            m_cnt = sum(mod_counts.get(c.id, 0) for c in cs)
            u_cnt = sum(unit_counts.get(c.id, 0) for c in cs)
            l_cnt = sum(lesson_counts.get(c.id, 0) for c in cs)
            e_cnt = sum(
                lesson_ex_counts.get(c.id, 0)
                + unit_ex_counts.get(c.id, 0)
                + mod_ex_counts.get(c.id, 0)
                + final_ex_counts.get(c.id, 0)
                for c in cs
            )
            if pub:
                lang_covered += 1
                totals["levels_with_published_curriculum"] += 1
            totals["curricula"] += len(cs)
            totals["quality_checked_curricula"] += len(qc)
            totals["modules"] += m_cnt
            totals["units"] += u_cnt
            totals["lessons"] += l_cnt
            totals["exercises"] += e_cnt

            level_rows.append({
                "level_id": lv.id,
                "level_code": lv.code,
                "level_name": lv.name,
                "framework": lv.framework,
                "curricula_count": len(cs),
                "published_count": len(pub),
                "quality_checked_count": len(qc),
                "modules_count": m_cnt,
                "units_count": u_cnt,
                "lessons_count": l_cnt,
                "exercises_count": e_cnt,
            })

        by_language.append({
            "language_code": lang.code,
            "language_name": lang.name,
            "proficiency_system": lang.proficiency_system,
            "total_levels": len(lang_levels),
            "covered_levels": lang_covered,
            "coverage_percent": int(round((lang_covered / len(lang_levels)) * 100)) if lang_levels else 0,
            "levels": level_rows,
        })

    totals["coverage_percent"] = (
        int(round((totals["levels_with_published_curriculum"] / totals["levels"]) * 100)) if totals["levels"] else 0
    )
    totals["quality_checked_percent"] = (
        int(round((totals["quality_checked_curricula"] / totals["curricula"]) * 100)) if totals["curricula"] else 0
    )
    return {"totals": totals, "languages": by_language}
