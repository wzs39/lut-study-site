#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CLI tool to add a new course to courses.yaml and scaffold a compliant starter lecture."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

import yaml

for _stream in (sys.stdout, sys.stderr):
    reconfigure = getattr(_stream, "reconfigure", None)
    if reconfigure is not None:
        try:
            reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError, OSError):
            pass

V2_ROOT = Path(__file__).resolve().parents[1]
VALID_CATEGORIES = ("stem-cs", "stem-math", "lang", "guide")
VALID_ARCHETYPES = ("stem", "language", "guide")
VALID_STATUSES = ("active", "archived")
SAFE_ID_RE = re.compile(r"^[A-Za-z0-9_-]+$")
STARTER_SLUG = "l01-overview"
STARTER_CHAPTER = "第 1 章 课程导论与核心框架"
STARTER_TITLE = "第 1 讲 · 课程导论与知识脉络"


def _build_starter_lecture(
    *,
    course_id: str,
    code: str,
    name_zh: str,
    name_en: str,
    archetype: str,
    school: str,
    term: str,
    summary: str,
) -> str:
    tldr_raw = f"{code} {name_zh}导论：核心主题、知识框架与学习路径概览。"
    tldr = tldr_raw[:80]

    frontmatter = {
        "id": f"{course_id}/{STARTER_SLUG}",
        "course_id": course_id,
        "slug": STARTER_SLUG,
        "chapter": STARTER_CHAPTER,
        "order": 1,
        "archetype": archetype,
        "quality": "contributed",
        "title": STARTER_TITLE,
        "subtitle": f"{code} · {name_en} Overview",
        "tldr": tldr,
        "prerequisites": [f"具备 {school} 相关先修基础或按教学大纲同步预习"],
        "outcomes": [
            f"梳理 {name_zh}（{code}）的整体知识结构与核心模块边界",
            "明确本课程的考核方式、核心术语与后续复习抓手",
        ],
        "exam_points": [
            {
                "tier": "must",
                "title": f"{code} 核心概念与知识主线",
                "detail": f"围绕「{summary}」建立章节之间的联系，结合例题与历年要求整理高频考点。",
            }
        ],
        "practice": [
            {
                "id": "q1",
                "prompt": f"请结合 {name_zh}（{code}）的课程定位，简述本课程最核心的两条知识主线及常见应用边界。",
                "hint": "对照课程简介中的核心主题，按模块拆解输入、处理过程与输出结论。",
                "answer": f"本课程（{code}，{school} {term}）聚焦「{summary}」。复习时应先掌握基础定义与核心模型，再通过典型题型核对边界条件。",
            }
        ],
        "glossary": [
            {
                "en": name_en,
                "zh": name_zh,
                "note": f"{school} {code}（{term}）课程核心主题总览",
            }
        ],
        "sources": [
            {
                "file": f"{code}-syllabus-{term}.md",
                "pages": "Overview",
                "note": "课程初始化大纲与导论条目",
            }
        ],
    }

    fm_yaml = yaml.safe_dump(frontmatter, allow_unicode=True, sort_keys=False).strip()
    body = (
        f"## 课程定位与核心脉络\n\n"
        f"**{name_zh}**（{name_en}，课程代码 `{code}`，开设院校 `{school}`，学期 `{term}`）"
        f"的核心内容涵盖：{summary}\n\n"
        f"建议按「先建整体框架、再逐章精读、最后以例题与闪卡复盘」的三步节奏推进学习。"
        f"随着后续同学投稿与讲义补充，各章节内容将持续挂载到本课程大纲下。\n\n"
        f"## 考核聚焦与学习策略\n\n"
        f"1. **概念与边界**：在每章结束时整理核心术语与适用条件，避免只记结论而忽略前提。\n"
        f"2. **习题与复盘**：结合考前速查页的 `must` / `warn` 考点标记与自测闪卡，定期回看错题。\n"
    )
    return f"---\n{fm_yaml}\n---\n\n{body}"


def create_course(
    *,
    course_id: str,
    code: str,
    name_zh: str,
    name_en: str,
    category: str,
    archetype: str,
    summary: str,
    term: str = "2025-2026",
    school: str = "LUT",
    status: str = "active",
    root: Path = V2_ROOT,
) -> tuple[dict[str, Any], Path]:
    """Validate inputs, append a new course to courses.yaml, and scaffold l01-overview.md."""
    cid = course_id.strip()
    if not cid or not SAFE_ID_RE.fullmatch(cid):
        raise ValueError(f"Invalid course id {course_id!r}; must match [A-Za-z0-9_-]+")
    code_clean = code.strip()
    name_zh_clean = name_zh.strip()
    name_en_clean = name_en.strip()
    summary_clean = summary.strip()
    term_clean = term.strip()
    school_clean = school.strip()

    for label, val in (
        ("code", code_clean),
        ("name-zh", name_zh_clean),
        ("name-en", name_en_clean),
        ("summary", summary_clean),
        ("term", term_clean),
        ("school", school_clean),
    ):
        if not val:
            raise ValueError(f"--{label} must be non-empty")

    if category not in VALID_CATEGORIES:
        raise ValueError(f"Invalid category {category!r}; expected one of {VALID_CATEGORIES}")
    if archetype not in VALID_ARCHETYPES:
        raise ValueError(f"Invalid archetype {archetype!r}; expected one of {VALID_ARCHETYPES}")
    if status not in VALID_STATUSES:
        raise ValueError(f"Invalid status {status!r}; expected one of {VALID_STATUSES}")

    courses_path = root / "courses.yaml"
    if not courses_path.is_file():
        raise FileNotFoundError(f"Missing courses.yaml at {courses_path}")

    raw_text = courses_path.read_text(encoding="utf-8")
    parsed = yaml.safe_load(raw_text)
    if not isinstance(parsed, dict) or not isinstance(parsed.get("courses"), list):
        raise ValueError(f"{courses_path}: invalid courses.yaml structure")

    existing_courses = parsed["courses"]
    existing_ids = {str(c.get("id", "")) for c in existing_courses}
    if cid in existing_ids:
        raise ValueError(f"Course id {cid!r} already exists in courses.yaml")

    next_order = max((int(c.get("order", 0)) for c in existing_courses), default=0) + 1

    new_course: dict[str, Any] = {
        "id": cid,
        "code": code_clean,
        "order": next_order,
        "category": category,
        "archetype": archetype,
        "name_zh": name_zh_clean,
        "name_en": name_en_clean,
        "summary": summary_clean,
        "chapters_count": 1,
        "lectures_count": 1,
        "term": term_clean,
        "school": school_clean,
        "status": status,
        "syllabus": [
            {
                "order": 1,
                "chapter": STARTER_CHAPTER,
                "slug": STARTER_SLUG,
                "title": STARTER_TITLE,
            }
        ],
    }

    lecture_path = root / "content" / cid / f"{STARTER_SLUG}.md"
    if lecture_path.exists():
        raise FileExistsError(f"Starter lecture already exists: {lecture_path}")

    lecture_text = _build_starter_lecture(
        course_id=cid,
        code=code_clean,
        name_zh=name_zh_clean,
        name_en=name_en_clean,
        archetype=archetype,
        school=school_clean,
        term=term_clean,
        summary=summary_clean,
    )

    course_block = yaml.safe_dump([new_course], allow_unicode=True, sort_keys=False)

    updated_yaml = raw_text.rstrip("\n") + "\n" + course_block
    # Sanity-check round-trip parse before committing files
    verify_parsed = yaml.safe_load(updated_yaml)
    if not isinstance(verify_parsed, dict) or len(verify_parsed.get("courses", [])) != len(existing_courses) + 1:
        raise RuntimeError("Failed to verify updated courses.yaml structure")

    courses_path.write_text(updated_yaml, encoding="utf-8")
    lecture_path.parent.mkdir(parents=True, exist_ok=True)
    lecture_path.write_text(lecture_text, encoding="utf-8")
    return new_course, lecture_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Register a new course in courses.yaml and scaffold starter lecture.")
    parser.add_argument("--id", required=True, dest="course_id", help="Unique course ID (e.g. 99001)")
    parser.add_argument("--code", required=True, help="Course code (e.g. CT60A5000)")
    parser.add_argument("--name-zh", required=True, help="Chinese course name")
    parser.add_argument("--name-en", required=True, help="English course name")
    parser.add_argument("--category", required=True, choices=VALID_CATEGORIES, help="Course category")
    parser.add_argument("--archetype", required=True, choices=VALID_ARCHETYPES, help="Course archetype")
    parser.add_argument("--term", default="2025-2026", help="Academic term (default: 2025-2026)")
    parser.add_argument("--school", default="LUT", help="Institution (default: LUT)")
    parser.add_argument("--summary", required=True, help="One-sentence course summary")
    parser.add_argument("--status", default="active", choices=VALID_STATUSES, help="Course status (default: active)")
    parser.add_argument("--root", type=Path, default=V2_ROOT, help="Project root (default: study-site-v2)")
    args = parser.parse_args(argv)

    course, lecture_path = create_course(
        course_id=args.course_id,
        code=args.code,
        name_zh=args.name_zh,
        name_en=args.name_en,
        category=args.category,
        archetype=args.archetype,
        summary=args.summary,
        term=args.term,
        school=args.school,
        status=args.status,
        root=args.root,
    )
    print(f"[NEW COURSE] id={course['id']} code={course['code']} order={course['order']} lecture={lecture_path.as_posix()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
