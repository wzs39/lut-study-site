#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Modular static site generator and guardrail validator for study-site-v2."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any
from urllib.parse import quote, unquote, urlsplit
from xml.sax.saxutils import escape as xml_escape

import markdown
import yaml
from bs4 import BeautifulSoup
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markdown.extensions.toc import slugify_unicode

for _stream in (sys.stdout, sys.stderr):
    reconfigure = getattr(_stream, "reconfigure", None)
    if reconfigure is not None:
        try:
            reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError, OSError):
            pass

ROOT = Path(__file__).resolve().parents[1]
CONTENT_DIR = ROOT / "content"
TEMPLATES_DIR = ROOT / "templates"
SRC_DIR = ROOT / "src"
DIST_DIR = ROOT / "dist"
UPLOADS_DIR = ROOT / "uploads"
DATA_DIR = ROOT / "data"
COURSEWARE_INDEX_FILE = DATA_DIR / "courseware-index.json"
COURSES_FILE = ROOT / "courses.yaml"

DEFAULT_R2_PUBLIC_BASE = "https://pub-38a7790f275347929341e0a0a8d5f151.r2.dev"
DEFAULT_COURSEWARE_BASE_URL = f"{DEFAULT_R2_PUBLIC_BASE}/courseware"
SITE_PUBLIC_ORIGIN = "https://lut-study-site.lut-study-site.workers.dev"
PRIVATE_PATH_RE = re.compile(r"(?:/|\\)submissions(?:/|\\)|zishuo|004027128", re.I)

VALID_CATEGORIES = {"stem-cs", "stem-math", "lang", "guide"}
VALID_ARCHETYPES = {"stem", "language", "guide"}
VALID_TIERS = {"must", "warn"}
VALID_QUALITIES = {"handcrafted", "migrated", "contributed"}
VALID_STATUSES = {"active", "archived"}

ALLOWED_ATTACHMENT_EXTENSIONS = frozenset(
    {
        ".pdf",
        ".pptx",
        ".ppt",
        ".docx",
        ".doc",
        ".xlsx",
        ".xls",
        ".csv",
        ".md",
        ".txt",
        ".py",
        ".ipynb",
        ".json",
        ".yaml",
        ".yml",
        ".sql",
        ".tex",
        ".png",
        ".jpg",
        ".jpeg",
        ".webp",
        ".gif",
        ".mp3",
        ".m4a",
        ".wav",
        ".mp4",
        ".zip",
    }
)
BLOCKED_ATTACHMENT_EXTENSIONS = frozenset(
    {
        ".html",
        ".htm",
        ".xhtml",
        ".svg",
        ".js",
        ".mjs",
        ".cjs",
        ".exe",
        ".dll",
        ".bat",
        ".cmd",
        ".ps1",
        ".sh",
        ".jar",
        ".php",
        ".aspx",
        ".jsp",
        ".msi",
        ".scr",
        ".com",
    }
)
IMAGE_ATTACHMENT_EXTENSIONS = frozenset({".png", ".jpg", ".jpeg", ".webp", ".gif"})
MAX_ATTACHMENT_BYTES = 25 * 1024 * 1024
MAX_TOTAL_ATTACHMENT_BYTES = 100 * 1024 * 1024
MAX_ATTACHMENT_FILES = 10

_ATTACHMENT_BADGES = {
    ".pdf": "PDF",
    ".pptx": "PPTX",
    ".ppt": "PPT",
    ".docx": "DOCX",
    ".doc": "DOC",
    ".xlsx": "XLSX",
    ".xls": "XLS",
    ".csv": "CSV",
    ".md": "MD",
    ".txt": "TXT",
    ".py": "CODE",
    ".ipynb": "CODE",
    ".json": "CODE",
    ".yaml": "CODE",
    ".yml": "CODE",
    ".sql": "CODE",
    ".tex": "CODE",
    ".png": "IMG",
    ".jpg": "IMG",
    ".jpeg": "IMG",
    ".webp": "IMG",
    ".gif": "IMG",
    ".mp3": "AUDIO",
    ".m4a": "AUDIO",
    ".wav": "AUDIO",
    ".mp4": "VIDEO",
    ".zip": "ZIP",
}


def format_file_size(size_bytes: int) -> str:
    """Format a byte count cleanly for attachment metadata."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    if size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    return f"{size_bytes / (1024 * 1024):.1f} MB"


def attachment_badge(ext: str) -> str:
    """Return a concise uppercase badge label for an attachment extension."""
    norm = ext.lower()
    if norm in _ATTACHMENT_BADGES:
        return _ATTACHMENT_BADGES[norm]
    return norm.lstrip(".").upper() or "FILE"

REQUIRED_FRONTMATTER_KEYS = (
    "id",
    "course_id",
    "slug",
    "chapter",
    "order",
    "archetype",
    "title",
    "subtitle",
    "tldr",
    "prerequisites",
    "outcomes",
    "exam_points",
    "practice",
    "glossary",
    "sources",
)

FORBIDDEN_PPT_PHRASES = ("课件指出", "课件称它为", "课件列了", "本机核验")
PLACEHOLDER_RE = re.compile(r"(?:\bTODO\b|\bTBD\b|//\s*\.\.\.)")
PLACEHOLDER_PRACTICE_PROMPTS = {"练习 1", "答案与思路", "参考答案与思路"}
PLACEHOLDER_PRACTICE_PROMPT_RE = re.compile(r"^练习\s*\d+$")
PLACEHOLDER_PRACTICE_ANSWERS = {
    "请对照本讲例题与讲义正文核对。",
    "请对照本讲核心要点核对作答。",
    "请对照本讲正文核对。",
}
LATEX_DOLLAR_RE = re.compile(r"(?<!\\)\$[^$\n]{1,120}\$|\$\$")
LATEX_CMD_RE = re.compile(r"\\(?:frac|Delta|ln|sum|int|begin|alpha|beta|gamma|theta)\b")
FENCED_CODE_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
SVG_BLOCK_RE = re.compile(r"<svg\b.*?</svg>", re.S | re.I)
HTML_TAG_RE = re.compile(r"<[^>]+>")
XSS_PATTERN_RE = re.compile(r"<\s*(?:script|iframe|object|embed)\b|javascript\s*:|\bon[a-z]+\s*=", re.I)
HARDCODED_SVG_COLORS = ("#f8fafc", "#0f172a", "#ffffff", "#000000")


def heading_slugify(value: str, separator: str = "-") -> str:
    """Generate deterministic non-empty anchors for CJK + ASCII headings."""
    slug = slugify_unicode(value, separator)
    return slug or "section"


def html_to_plain_text(html_text: str) -> str:
    """Convert short rendered HTML fragments to clean single-line text."""
    text = BeautifulSoup(html_text or "", "html.parser").get_text(" ", strip=True)
    return re.sub(r"\s+", " ", text).strip()


def wrap_tables(html_text: str) -> str:
    """Wrap rendered tables in .table-wrap for safe horizontal scrolling on mobile."""
    if "<table" not in html_text:
        return html_text
    # Split around <pre>/<svg> blocks so code examples and inline SVGs remain byte-identical.
    chunks = re.split(r"(<pre\b[^>]*>.*?</pre>|<svg\b[^>]*>.*?</svg>)", html_text, flags=re.S | re.I)
    out: list[str] = []
    for idx, chunk in enumerate(chunks):
        if idx % 2 == 1:
            out.append(chunk)
            continue
        out.append(
            re.sub(
                r'(<table\b[^>]*>.*?</table>)',
                r'<div class="table-wrap" role="region" tabindex="0">\1</div>',
                chunk,
                flags=re.S | re.I,
            )
        )
    return "".join(out)


def render_markdown_fragment(text: str) -> str:
    """Render short Markdown fields (exam detail, practice prompt/hint/answer) to HTML."""
    md = markdown.Markdown(extensions=["tables", "fenced_code"])
    return wrap_tables(md.convert((text or "").strip()))


def render_markdown_body(body: str) -> tuple[str, list[dict[str, Any]]]:
    """Render main lecture Markdown to HTML and extract h2/h3 TOC entries."""
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "toc", "md_in_html"],
        extension_configs={"toc": {"slugify": heading_slugify, "toc_depth": "2-3"}},
    )
    html_out = wrap_tables(md.convert(body))
    toc: list[dict[str, Any]] = []

    def flatten(tokens: list[dict[str, Any]]) -> None:
        for tok in tokens:
            level = int(tok.get("level", 2))
            if level in (2, 3):
                toc.append({"level": level, "id": tok["id"], "text": tok["name"]})
            if tok.get("children"):
                flatten(tok["children"])

    flatten(getattr(md, "toc_tokens", []))
    return html_out, toc


def strip_code_and_svg(text: str) -> str:
    """Remove fenced code, inline code, and SVG blocks for prose/LaTeX checks."""
    cleaned = FENCED_CODE_RE.sub("", text)
    cleaned = SVG_BLOCK_RE.sub("", cleaned)
    cleaned = INLINE_CODE_RE.sub("", cleaned)
    return cleaned


def plain_prose_length(body: str) -> int:
    """Measure core prose character count excluding SVG markup and HTML tags."""
    without_svg = SVG_BLOCK_RE.sub("", body)
    without_tags = HTML_TAG_RE.sub(" ", without_svg)
    normalized = re.sub(r"\s+", " ", without_tags).strip()
    return len(normalized)


def parse_frontmatter_file(path: Path) -> tuple[dict[str, Any], str]:
    """Read UTF-8 Markdown file and split YAML frontmatter from body."""
    raw = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not raw.startswith("---\n"):
        raise ValueError(f"{path}: missing opening YAML frontmatter '---'")
    end = raw.find("\n---\n", 4)
    if end < 0:
        if raw.endswith("\n---"):
            end = len(raw) - 4
            body = ""
        else:
            raise ValueError(f"{path}: missing closing YAML frontmatter '---'")
    else:
        body = raw[end + 5 :].lstrip("\n")
    try:
        meta = yaml.safe_load(raw[4:end])
    except yaml.YAMLError as exc:
        raise ValueError(f"{path}: invalid YAML frontmatter: {exc}") from exc
    if not isinstance(meta, dict):
        raise ValueError(f"{path}: frontmatter must parse as a YAML mapping")
    return meta, body


def validate_lecture_doc(
    path: Path,
    meta: dict[str, Any],
    body: str,
    valid_course_ids: set[str],
    check_attachment_files: bool = True,
) -> list[str]:
    """Enforce frontmatter schema and content guardrails for a single lecture."""
    errors: list[str] = []
    rel = path.as_posix()

    for key in REQUIRED_FRONTMATTER_KEYS:
        if key not in meta:
            errors.append(f"{rel}: missing required frontmatter key '{key}'")
    if errors:
        return errors

    course_id = str(meta["course_id"])
    slug = str(meta["slug"])
    if not isinstance(meta["course_id"], str):
        errors.append(f"{rel}: 'course_id' must be a string")
    if course_id not in valid_course_ids:
        errors.append(f"{rel}: unknown course_id '{course_id}'")
    if path.parent.name != course_id:
        errors.append(f"{rel}: parent directory '{path.parent.name}' must match course_id '{course_id}'")
    if path.stem != slug:
        errors.append(f"{rel}: filename stem '{path.stem}' must match slug '{slug}'")
    if meta["id"] != f"{course_id}/{slug}":
        errors.append(f"{rel}: id '{meta['id']}' must equal '{course_id}/{slug}'")
    if not isinstance(meta["order"], int) or isinstance(meta["order"], bool):
        errors.append(f"{rel}: 'order' must be an integer")
    if meta["archetype"] not in VALID_ARCHETYPES:
        errors.append(f"{rel}: invalid archetype '{meta['archetype']}'")
    if not str(meta["title"]).strip():
        errors.append(f"{rel}: 'title' must be non-empty")
    if not str(meta["chapter"]).strip():
        errors.append(f"{rel}: 'chapter' must be non-empty")
    tldr = str(meta["tldr"]).strip()
    if not tldr:
        errors.append(f"{rel}: 'tldr' must be non-empty")
    elif len(tldr) > 80:
        errors.append(f"{rel}: 'tldr' exceeds 80 chars ({len(tldr)})")

    if not isinstance(meta["prerequisites"], list):
        errors.append(f"{rel}: 'prerequisites' must be a list")
    outcomes = meta["outcomes"]
    if not isinstance(outcomes, list) or not (2 <= len(outcomes) <= 5):
        errors.append(f"{rel}: 'outcomes' must have 2-5 items")

    quality = str(meta.get("quality", "handcrafted"))
    if quality not in VALID_QUALITIES:
        errors.append(f"{rel}: invalid quality '{quality}' (must be handcrafted, migrated, or contributed)")

    if "contributor" in meta and not isinstance(meta["contributor"], str):
        errors.append(f"{rel}: 'contributor' must be a string")

    exam_points = meta["exam_points"]
    if not isinstance(exam_points, list):
        errors.append(f"{rel}: 'exam_points' must be a list")
    else:
        if quality != "contributed" and meta["archetype"] != "guide" and len(exam_points) == 0:
            errors.append(f"{rel}: 'exam_points' must be non-empty for archetype '{meta['archetype']}'")
        for idx, pt in enumerate(exam_points):
            if not isinstance(pt, dict) or pt.get("tier") not in VALID_TIERS or not pt.get("title") or not pt.get("detail"):
                errors.append(f"{rel}: exam_points[{idx}] must have tier(must|warn), title, detail")

    practice = meta["practice"]
    if not isinstance(practice, list):
        errors.append(f"{rel}: 'practice' must be a list")
    else:
        if quality != "contributed" and meta["archetype"] != "guide" and len(practice) == 0:
            errors.append(f"{rel}: 'practice' must be non-empty for archetype '{meta['archetype']}'")
        seen_qids: set[str] = set()
        seen_answers: set[str] = set()
        for idx, item in enumerate(practice):
            if not isinstance(item, dict) or not all(k in item for k in ("id", "prompt", "hint", "answer")):
                errors.append(f"{rel}: practice[{idx}] must have id, prompt, hint, answer")
                continue
            qid = str(item["id"])
            if not qid or qid in seen_qids:
                errors.append(f"{rel}: duplicate or empty practice id '{qid}'")
            seen_qids.add(qid)
            prompt_norm = str(item["prompt"]).strip()
            answer_norm = str(item["answer"]).strip()
            if prompt_norm in PLACEHOLDER_PRACTICE_PROMPTS or PLACEHOLDER_PRACTICE_PROMPT_RE.match(prompt_norm):
                errors.append(f"{rel}: practice[{idx}] has placeholder prompt '{prompt_norm}'")
            if answer_norm in PLACEHOLDER_PRACTICE_ANSWERS:
                errors.append(f"{rel}: practice[{idx}] has placeholder answer '{answer_norm}'")
            if answer_norm and answer_norm in seen_answers:
                errors.append(f"{rel}: practice[{idx}] duplicates an earlier practice answer in the same lecture")
            seen_answers.add(answer_norm)

    for list_key, fields in (("glossary", ("en", "zh", "note")), ("sources", ("file", "pages", "note"))):
        items = meta[list_key]
        if not isinstance(items, list):
            errors.append(f"{rel}: '{list_key}' must be a list")
        else:
            if list_key == "sources" and len(items) == 0:
                errors.append(f"{rel}: 'sources' must have at least 1 entry")
            for idx, entry in enumerate(items):
                if not isinstance(entry, dict) or not all(f in entry for f in fields):
                    errors.append(f"{rel}: {list_key}[{idx}] must contain {fields}")

    raw_attachments = meta.get("attachments")
    has_attachments = False
    if raw_attachments is not None:
        if not isinstance(raw_attachments, list):
            errors.append(f"{rel}: 'attachments' must be a list")
        else:
            if len(raw_attachments) > MAX_ATTACHMENT_FILES:
                errors.append(
                    f"{rel}: 'attachments' count exceeds {MAX_ATTACHMENT_FILES} (found {len(raw_attachments)})"
                )
            has_attachments = len(raw_attachments) > 0
            total_att_bytes = 0
            root_dir = path.resolve().parent.parent.parent
            uploads_root = (root_dir / "uploads").resolve()
            for idx, att in enumerate(raw_attachments):
                if not isinstance(att, dict):
                    errors.append(f"{rel}: attachments[{idx}] must be a mapping")
                    continue
                att_name = str(att.get("name", "")).strip()
                att_path = str(att.get("path", "")).strip()
                att_ext = str(att.get("ext", "")).strip().lower()
                att_size = att.get("size")
                if not att_name:
                    errors.append(f"{rel}: attachments[{idx}].name must be non-empty")
                if not att_path or not att_path.startswith("uploads/"):
                    errors.append(f"{rel}: attachments[{idx}].path must start with 'uploads/'")
                elif ".." in Path(att_path).parts or att_path.startswith("/"):
                    errors.append(f"{rel}: attachments[{idx}].path contains illegal traversal: '{att_path}'")
                elif check_attachment_files:
                    candidate = (root_dir / att_path).resolve()
                    if not candidate.is_relative_to(uploads_root):
                        errors.append(f"{rel}: attachments[{idx}].path escapes uploads/: '{att_path}'")
                    elif not candidate.is_file():
                        errors.append(f"{rel}: attachments[{idx}] file missing on disk: '{att_path}'")
                if att_ext in BLOCKED_ATTACHMENT_EXTENSIONS or att_ext not in ALLOWED_ATTACHMENT_EXTENSIONS:
                    errors.append(f"{rel}: attachments[{idx}].ext '{att_ext}' is not allowed")
                if att_path and Path(att_path).suffix.lower() != att_ext:
                    errors.append(
                        f"{rel}: attachments[{idx}].ext '{att_ext}' does not match path suffix '{att_path}'"
                    )
                if not isinstance(att_size, int) or isinstance(att_size, bool) or att_size < 0:
                    errors.append(f"{rel}: attachments[{idx}].size must be a non-negative integer")
                else:
                    if att_size > MAX_ATTACHMENT_BYTES:
                        errors.append(
                            f"{rel}: attachments[{idx}].size exceeds {MAX_ATTACHMENT_BYTES} bytes ({att_size})"
                        )
                    total_att_bytes += att_size
            if total_att_bytes > MAX_TOTAL_ATTACHMENT_BYTES:
                errors.append(
                    f"{rel}: total attachment size exceeds {MAX_TOTAL_ATTACHMENT_BYTES} bytes ({total_att_bytes})"
                )

    body_no_code = FENCED_CODE_RE.sub("", body)
    h1_matches = re.findall(r"^#\s+.+$", body_no_code, flags=re.M)
    if h1_matches:
        errors.append(f"{rel}: body must not contain '# ' H1 headings")
    if XSS_PATTERN_RE.search(body_no_code):
        errors.append(f"{rel}: forbidden HTML/script XSS pattern detected in body")

    h2_count = len(re.findall(r"^##\s+.+$", body_no_code, flags=re.M))
    h3_count = len(re.findall(r"^###\s+.+$", body_no_code, flags=re.M))
    prose_chars = plain_prose_length(body)
    archetype = meta["archetype"]
    body_soup = BeautifulSoup(body_no_code, "html.parser")
    deep_dives = len(body_soup.find_all("details", class_="deep-dive"))
    worked_examples = len(body_soup.find_all("div", class_="worked-example"))

    if quality == "handcrafted":
        if not (3 <= h2_count <= 6):
            errors.append(f"{rel}: handcrafted body must have 3-6 '##' headings (found {h2_count})")
        if h2_count + h3_count > 24:
            errors.append(f"{rel}: handcrafted '##' + '###' heading count exceeds 24 (found {h2_count + h3_count})")
        if archetype == "stem":
            if not (4500 <= prose_chars <= 14000):
                errors.append(f"{rel}: stem core prose must be 4500-14000 chars (found {prose_chars})")
            if isinstance(practice, list) and len(practice) < 5:
                errors.append(f"{rel}: stem lecture must have >= 5 practice items (found {len(practice)})")
            if deep_dives < 2:
                errors.append(f"{rel}: stem lecture must have >= 2 <details class=\"deep-dive\"> blocks (found {deep_dives})")
            if worked_examples < 1:
                errors.append(f"{rel}: stem lecture must have >= 1 <div class=\"worked-example\"> block (found {worked_examples})")
        elif archetype == "language":
            if not (2500 <= prose_chars <= 10000):
                errors.append(f"{rel}: language core prose must be 2500-10000 chars (found {prose_chars})")
            if isinstance(practice, list) and len(practice) < 4:
                errors.append(f"{rel}: language lecture must have >= 4 practice items (found {len(practice)})")
            if deep_dives < 1:
                errors.append(f"{rel}: language lecture must have >= 1 <details class=\"deep-dive\"> block (found {deep_dives})")
            if worked_examples < 1:
                errors.append(f"{rel}: language lecture must have >= 1 <div class=\"worked-example\"> block (found {worked_examples})")
        elif archetype == "guide":
            if not (1500 <= prose_chars <= 5000):
                errors.append(f"{rel}: guide core prose must be 1500-5000 chars (found {prose_chars})")
    elif quality == "contributed":
        min_h2 = 0 if has_attachments else 1
        min_chars = 0 if has_attachments else 60
        if not (min_h2 <= h2_count <= 8):
            errors.append(f"{rel}: contributed body must have {min_h2}-8 '##' headings (found {h2_count})")
        if h2_count + h3_count > 24:
            errors.append(f"{rel}: contributed '##' + '###' heading count exceeds 24 (found {h2_count + h3_count})")
        if not (min_chars <= prose_chars <= 14000):
            errors.append(f"{rel}: contributed core prose must be {min_chars}-14000 chars (found {prose_chars})")
    else:
        if not (1 <= h2_count <= 8):
            errors.append(f"{rel}: migrated body must have 1-8 '##' headings (found {h2_count})")
        if h2_count + h3_count > 32:
            errors.append(f"{rel}: migrated '##' + '###' heading count exceeds 32 (found {h2_count + h3_count})")
    if quality == "migrated" and prose_chars < 500:
        errors.append(f"{rel}: migrated core prose must be >= 500 chars (found {prose_chars})")

    body_no_fig = re.sub(r"<figure\b.*?</figure>", "", body_no_code, flags=re.S | re.I)
    for svg_m in SVG_BLOCK_RE.finditer(body_no_fig):
        if re.search(r"\n[ \t]*\n", svg_m.group(0)):
            errors.append(f"{rel}: bare <svg> block contains blank lines (wrap in <figure> or remove blank lines)")

    check_text = strip_code_and_svg(body)
    if LATEX_DOLLAR_RE.search(check_text) or LATEX_CMD_RE.search(check_text):
        errors.append(f"{rel}: raw LaTeX syntax detected outside code blocks")

    full_text = yaml.safe_dump(meta, allow_unicode=True) + "\n" + body
    for phrase in FORBIDDEN_PPT_PHRASES:
        if phrase in full_text:
            errors.append(f"{rel}: forbidden PPT-retelling phrase '{phrase}'")
    if PLACEHOLDER_RE.search(full_text):
        errors.append(f"{rel}: placeholder text (TODO/TBD/...) detected")
    if "[array" in full_text:
        errors.append(f"{rel}: unparsed LaTeX '[array' remnant detected")

    return errors


def load_courses(courses_path: Path = COURSES_FILE, strict: bool = False) -> list[dict[str, Any]]:
    """Load and validate courses.yaml."""
    raw = yaml.safe_load(courses_path.read_text(encoding="utf-8"))
    courses = raw.get("courses", []) if isinstance(raw, dict) else []
    if not courses:
        raise ValueError(f"{courses_path}: no courses defined")
    for course in courses:
        cid = course.get("id")
        if course.get("category") not in VALID_CATEGORIES:
            raise ValueError(f"Invalid category for course {cid}: {course.get('category')}")
        if course.get("archetype") not in VALID_ARCHETYPES:
            raise ValueError(f"Invalid archetype for course {cid}: {course.get('archetype')}")

        term = str(course.get("term") or "").strip()
        school = str(course.get("school") or "").strip()
        status = str(course.get("status") or "").strip()

        if strict:
            if not term:
                raise ValueError(f"Missing or empty 'term' for course {cid}")
            if not school:
                raise ValueError(f"Missing or empty 'school' for course {cid}")
            if status not in VALID_STATUSES:
                raise ValueError(f"Invalid or missing 'status' for course {cid}: {status!r}")
        else:
            if not status:
                status = "active"
            elif status not in VALID_STATUSES:
                raise ValueError(f"Invalid 'status' for course {cid}: {status!r}")

        course["term"] = term
        course["school"] = school
        course["status"] = status
    return sorted(courses, key=lambda c: int(c.get("order", 999)))


def load_courseware_index(index_path: Path = COURSEWARE_INDEX_FILE) -> tuple[str, dict[str, list[dict[str, Any]]]]:
    """Load R2 courseware index JSON if present and filter any private entries defensively."""
    if not index_path.is_file():
        return DEFAULT_COURSEWARE_BASE_URL, {}
    raw = json.loads(index_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        return DEFAULT_COURSEWARE_BASE_URL, {}
    base_url = str(raw.get("baseUrl") or DEFAULT_COURSEWARE_BASE_URL).strip().rstrip("/")
    by_course_raw = raw.get("byCourse") or {}
    by_course: dict[str, list[dict[str, Any]]] = {}
    if isinstance(by_course_raw, dict):
        for cid, entries in by_course_raw.items():
            if not isinstance(entries, list):
                continue
            safe_entries: list[dict[str, Any]] = []
            for item in entries:
                if not isinstance(item, dict):
                    continue
                rel = str(item.get("rel") or "")
                item_id = str(item.get("id") or "")
                name = str(item.get("name") or "")
                if PRIVATE_PATH_RE.search(rel) or PRIVATE_PATH_RE.search(item_id) or PRIVATE_PATH_RE.search(name):
                    continue
                safe_entries.append(item)
            by_course[str(cid)] = safe_entries
    return base_url, by_course


def load_lectures(valid_course_ids: set[str], content_dir: Path = CONTENT_DIR) -> tuple[dict[str, list[dict[str, Any]]], list[str]]:
    """Load, validate, and compile all v2 Markdown lectures."""
    by_course: dict[str, list[dict[str, Any]]] = {}
    errors: list[str] = []

    if not content_dir.is_dir():
        return by_course, errors

    for md_file in sorted(content_dir.glob("*/*.md")):
        try:
            meta, body = parse_frontmatter_file(md_file)
        except ValueError as exc:
            errors.append(str(exc))
            continue

        file_errors = validate_lecture_doc(md_file, meta, body, valid_course_ids)
        errors.extend(file_errors)

        body_html, toc = render_markdown_body(body)
        exam_points = []
        for pt in meta.get("exam_points", []):
            exam_points.append(
                {
                    "tier": pt["tier"],
                    "title": pt["title"],
                    "detail": pt["detail"],
                    "detail_html": render_markdown_fragment(pt["detail"]),
                }
            )
        practice = []
        for item in meta.get("practice", []):
            practice.append(
                {
                    "id": item["id"],
                    "prompt": item["prompt"],
                    "prompt_html": render_markdown_fragment(item["prompt"]),
                    "hint": item.get("hint", ""),
                    "hint_html": render_markdown_fragment(item.get("hint", "")) if item.get("hint") else "",
                    "answer": item["answer"],
                    "answer_html": render_markdown_fragment(item["answer"]),
                }
            )

        attachments = []
        for att in meta.get("attachments") or []:
            if not isinstance(att, dict):
                continue
            ext = str(att.get("ext", "")).strip().lower()
            raw_size = att.get("size", 0)
            size_bytes = raw_size if isinstance(raw_size, int) and not isinstance(raw_size, bool) and raw_size >= 0 else 0
            attachments.append(
                {
                    "name": str(att.get("name", "")).strip(),
                    "path": str(att.get("path", "")).strip(),
                    "ext": ext,
                    "size": size_bytes,
                    "size_label": format_file_size(size_bytes),
                    "badge": attachment_badge(ext),
                    "is_image": ext in IMAGE_ATTACHMENT_EXTENSIONS,
                    "is_pdf": ext == ".pdf",
                }
            )

        lecture = {
            **meta,
            "course_id": str(meta["course_id"]),
            "quality": str(meta.get("quality", "handcrafted")),
            "contributor": str(meta.get("contributor", "")).strip(),
            "attachments": attachments,
            "body_md": body,
            "body_html": body_html,
            "toc": toc,
            "exam_points": exam_points,
            "practice": practice,
        }
        by_course.setdefault(lecture["course_id"], []).append(lecture)

    for cid in by_course:
        by_course[cid].sort(key=lambda item: (int(item.get("order", 999)), item["slug"]))

    return by_course, errors


def build_course_chapters(course: dict[str, Any], v2_lectures: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Merge v2 lectures with optional syllabus items from courses.yaml without 404 links."""
    v2_by_slug = {lec["slug"]: lec for lec in v2_lectures}
    v2_by_order = {int(lec["order"]): lec for lec in v2_lectures}
    used_slugs: set[str] = set()
    chapters: list[dict[str, Any]] = []
    chapter_map: dict[str, list[dict[str, Any]]] = {}

    def add_item(ch_name: str, entry: dict[str, Any]) -> None:
        if ch_name not in chapter_map:
            chapter_map[ch_name] = []
            chapters.append({"name": ch_name, "lectures": chapter_map[ch_name]})
        chapter_map[ch_name].append(entry)

    for row in course.get("syllabus", []):
        matched = v2_by_slug.get(row["slug"])
        if matched:
            used_slugs.add(matched["slug"])
            add_item(
                matched["chapter"],
                {
                    "migrated": True,
                    "quality": matched.get("quality", "handcrafted"),
                    "contributor": matched.get("contributor", ""),
                    "attachments": matched.get("attachments", []),
                    "id": matched["id"],
                    "slug": matched["slug"],
                    "title": matched["title"],
                    "tldr": matched["tldr"],
                },
            )
        else:
            fallback = v2_by_order.get(int(row["order"]))
            if fallback and fallback["slug"] not in used_slugs and not any(
                r["slug"] == fallback["slug"] for r in course.get("syllabus", [])
            ):
                used_slugs.add(fallback["slug"])
                add_item(
                    fallback["chapter"],
                    {
                        "migrated": True,
                        "quality": fallback.get("quality", "handcrafted"),
                        "contributor": fallback.get("contributor", ""),
                        "attachments": fallback.get("attachments", []),
                        "id": fallback["id"],
                        "slug": fallback["slug"],
                        "title": fallback["title"],
                        "tldr": fallback["tldr"],
                    },
                )
            else:
                add_item(
                    row["chapter"],
                    {
                        "migrated": False,
                        "quality": "pending",
                        "slug": row["slug"],
                        "title": row["title"],
                    },
                )

    for lec in v2_lectures:
        if lec["slug"] not in used_slugs:
            add_item(
                lec["chapter"],
                {
                    "migrated": True,
                    "quality": lec.get("quality", "handcrafted"),
                    "contributor": lec.get("contributor", ""),
                    "attachments": lec.get("attachments", []),
                    "id": lec["id"],
                    "slug": lec["slug"],
                    "title": lec["title"],
                    "tldr": lec["tldr"],
                },
            )

    return chapters


def validate_rendered_pages(pages: dict[str, str], extra_assets: set[str]) -> list[str]:
    """Validate DOM contracts, zero inline styles, SVG rules, and internal links/anchors."""
    errors: list[str] = []
    ids_by_page: dict[str, set[str]] = {}
    parsed_pages: dict[str, BeautifulSoup] = {}

    for rel_path, html_text in pages.items():
        soup = BeautifulSoup(html_text, "html.parser")
        parsed_pages[rel_path] = soup
        ids_by_page[rel_path] = {tag["id"] for tag in soup.find_all(attrs={"id": True})}

        if soup.find_all("style"):
            errors.append(f"{rel_path}: inline <style> tag is forbidden")

        inline_scripts = [s.string or "" for s in soup.find_all("script") if not s.get("src")]
        if len(inline_scripts) != 1:
            errors.append(f"{rel_path}: expected exactly 1 tiny anti-FOUC inline script, found {len(inline_scripts)}")
        elif len(inline_scripts[0].encode("utf-8")) >= 300:
            errors.append(f"{rel_path}: inline anti-FOUC script exceeds 300 bytes")

        for svg in soup.find_all("svg"):
            if not (svg.get("viewbox") or svg.get("viewBox")):
                errors.append(f"{rel_path}: inline <svg> missing viewBox")
            if not (svg.get("aria-label") or svg.get("aria-labelledby") or svg.get("role") == "img"):
                errors.append(f"{rel_path}: inline <svg> missing accessible semantics")
            svg_raw = str(svg).lower()
            for hex_color in HARDCODED_SVG_COLORS:
                if hex_color in svg_raw:
                    errors.append(f"{rel_path}: inline <svg> uses hardcoded color {hex_color}; use CSS variables")

        for orphan in soup.find_all(["rect", "text", "path", "circle", "line", "polygon"]):
            if not orphan.find_parent("svg"):
                errors.append(f"{rel_path}: orphaned SVG element <{orphan.name}> outside <svg>")

        for code_el in soup.find_all("code"):
            if re.search(r"</?(?:sup|sub)\b", code_el.get_text(), flags=re.I):
                errors.append(f"{rel_path}: literal <sup>/<sub> inside <code>: {code_el.get_text()[:60]}")

        for label_el in soup.select(".example-label"):
            if "`" in label_el.get_text():
                errors.append(f"{rel_path}: literal backtick inside .example-label: {label_el.get_text()[:60]}")

        for p_el in soup.find_all("p"):
            if re.search(r"\n-\s+\S", p_el.get_text()):
                errors.append(f"{rel_path}: collapsed '- ' bullet inside <p>: {p_el.get_text()[:60]}")

    known_files = set(pages.keys()) | extra_assets

    for rel_path, soup in parsed_pages.items():
        base_parent = Path(rel_path).parent
        attrs_to_check = [("a", "href"), ("link", "href"), ("script", "src"), ("img", "src")]
        for tag_name, attr_name in attrs_to_check:
            for tag in soup.find_all(tag_name):
                raw_url = tag.get(attr_name)
                if not raw_url:
                    continue
                parsed = urlsplit(raw_url)
                if parsed.scheme or parsed.netloc:
                    continue
                if parsed.path:
                    resolved = (base_parent / unquote(parsed.path)).as_posix()
                    # Normalize '..' segments deterministically
                    norm_parts: list[str] = []
                    for part in resolved.split("/"):
                        if part in ("", "."):
                            continue
                        if part == "..":
                            if not norm_parts:
                                errors.append(f"{rel_path}: escaping relative path {raw_url}")
                                norm_parts = ["__ESCAPE__"]
                                break
                            norm_parts.pop()
                        else:
                            norm_parts.append(part)
                    target = "/".join(norm_parts)
                else:
                    target = rel_path

                if target not in known_files:
                    errors.append(f"{rel_path}: broken {tag_name}[{attr_name}] -> '{raw_url}' (resolved '{target}')")
                    continue
                if parsed.fragment and target.endswith(".html"):
                    frag = unquote(parsed.fragment)
                    if frag not in ids_by_page.get(target, set()):
                        errors.append(f"{rel_path}: missing anchor '#{frag}' in '{target}'")

    return errors


BOT_USER_AGENTS = (
    "Googlebot",
    "Google-Extended",
    "GoogleOther",
    "Google-NotebookLM",
    "Google-GeminiNotebook",
    "Google-CloudVertexBot",
    "Gemini-Deep-Research",
)


def _strip_svg_match(match: re.Match[str]) -> str:
    """Replace inline SVG diagrams with a compact readable text placeholder."""
    svg_text = match.group(0)
    label_m = re.search(r'aria-label\s*=\s*(["\'])(.*?)\1', svg_text, flags=re.S | re.I)
    if label_m:
        label = re.sub(r"\s+", " ", label_m.group(2)).strip()
        if label:
            return f"\n[图示: {label}]\n"
    return ""


def clean_markdown_for_llm(body_md: str) -> str:
    """Strip layout HTML wrappers and inline SVGs while preserving code blocks and prose."""
    chunks = FENCED_CODE_RE.split(body_md or "")
    code_blocks = FENCED_CODE_RE.findall(body_md or "")
    out: list[str] = []

    for idx, chunk in enumerate(chunks):
        text = SVG_BLOCK_RE.sub(_strip_svg_match, chunk)
        text = re.sub(
            r"<figcaption\b[^>]*>(.*?)</figcaption>",
            lambda m: f"\n*图注：{re.sub(r'\\s+', ' ', m.group(1)).strip()}*\n",
            text,
            flags=re.S | re.I,
        )
        text = re.sub(
            r"<details\b[^>]*>\s*<summary\b[^>]*>(.*?)</summary>",
            lambda m: f"\n#### {re.sub(r'\\s+', ' ', m.group(1)).strip()}\n",
            text,
            flags=re.S | re.I,
        )
        text = re.sub(r"</?(?:figure|details|div)\b[^>]*>", "", text, flags=re.I)
        out.append(text)
        if idx < len(code_blocks):
            out.append(code_blocks[idx])

    merged = "".join(out)
    merged = re.sub(r"\n{3,}", "\n\n", merged)
    return merged.strip()


def _format_courseware_lines(
    course_id: str,
    courseware: list[dict[str, Any]],
    r2_base_url: str,
) -> list[str]:
    """Build privacy-filtered R2 courseware Markdown links for a course."""
    base = (r2_base_url or DEFAULT_COURSEWARE_BASE_URL).strip().rstrip("/")
    lines: list[str] = []
    for item in courseware:
        rel = str(item.get("rel") or "").strip().lstrip("/")
        file_cid = str(item.get("cid") or course_id).strip()
        name = str(item.get("name") or rel).strip()
        if not rel or not file_cid or PRIVATE_PATH_RE.search(rel) or PRIVATE_PATH_RE.search(name):
            continue
        url = f"{base}/{quote(file_cid, safe='')}/{quote(rel, safe='/')}"
        cat = str(item.get("cat") or "").strip()
        size_label = format_file_size(int(item.get("size", 0) or 0))
        meta_parts = [p for p in (cat, size_label) if p]
        meta_suffix = f" · {' · '.join(meta_parts)}" if meta_parts else ""
        lines.append(f"- [{name}]({url}){meta_suffix}")
    return lines


def build_course_markdown_bundle(
    course: dict[str, Any],
    r2_base_url: str,
    site_origin: str = SITE_PUBLIC_ORIGIN,
) -> str:
    """Compile all lectures, exam points, practice cards, and R2 links of a course into one Markdown file."""
    cid = str(course["id"])
    origin = site_origin.rstrip("/")
    lines: list[str] = [
        f"# {course['code']} · {course['name_zh']} ({course['name_en']})",
        "",
        f"- 课程 ID: `{cid}`",
        f"- 学校: {course.get('school') or 'LUT'}",
        f"- 学期: {course.get('term') or ''}",
        f"- 分类: {course.get('category') or ''}",
        f"- 课程主页: {origin}/c/{cid}/index.html",
        f"- 课程简介: {course.get('summary') or ''}",
        "",
    ]

    for lec in course.get("v2_lectures", []):
        slug = lec["slug"]
        lines.extend(
            [
                "---",
                "",
                f"## {lec['title']}",
                "",
                f"- 章节: {lec['chapter']}",
                f"- 在线讲义: {origin}/c/{cid}/{slug}.html",
                f"- 核心摘要: {lec['tldr']}",
            ]
        )
        if lec.get("prerequisites"):
            lines.append(f"- 前置知识: {' · '.join(str(p) for p in lec['prerequisites'])}")
        lines.append("")

        if lec.get("outcomes"):
            lines.append("### 学习目标")
            lines.append("")
            for outcome in lec["outcomes"]:
                lines.append(f"- {outcome}")
            lines.append("")

        cleaned_body = clean_markdown_for_llm(lec.get("body_md", ""))
        if cleaned_body:
            lines.append(cleaned_body)
            lines.append("")

        if lec.get("attachments"):
            lines.append("### 讲义附件")
            lines.append("")
            for att in lec["attachments"]:
                att_path = str(att.get("path") or "").lstrip("/")
                if att_path:
                    lines.append(f"- [{att['name']}]({origin}/{quote(att_path, safe='/')}) ({att['size_label']})")
            lines.append("")

        if lec.get("exam_points"):
            lines.append("### 考点速览")
            lines.append("")
            for pt in lec["exam_points"]:
                tier_label = "必考" if pt.get("tier") == "must" else "易错"
                lines.append(f"- **[{tier_label}] {pt['title']}**: {pt['detail']}")
            lines.append("")

        if lec.get("glossary"):
            lines.extend(
                [
                    "### 中英术语表",
                    "",
                    "| English | 中文 | 说明 |",
                    "|---|---|---|",
                ]
            )
            for term in lec["glossary"]:
                en = str(term.get("en", "")).replace("|", "\\|").replace("\n", " ").strip()
                zh = str(term.get("zh", "")).replace("|", "\\|").replace("\n", " ").strip()
                note = str(term.get("note", "")).replace("|", "\\|").replace("\n", " ").strip()
                lines.append(f"| `{en}` | {zh} | {note} |")
            lines.append("")

        if lec.get("practice"):
            lines.append("### 自测练习")
            lines.append("")
            for idx, q in enumerate(lec["practice"], 1):
                lines.append(f"{idx}. **题目**: {str(q.get('prompt', '')).strip()}")
                if q.get("hint"):
                    lines.append(f"   - 提示: {str(q['hint']).strip()}")
                lines.append(f"   - 解答: {str(q.get('answer', '')).strip()}")
            lines.append("")

        if lec.get("sources"):
            lines.append("### 原始课件溯源")
            lines.append("")
            for src in lec["sources"]:
                lines.append(f"- `{src.get('file', '')}` · {src.get('pages', '')} — {src.get('note', '')}")
            lines.append("")

    cw_lines = _format_courseware_lines(cid, course.get("courseware", []), r2_base_url)
    if cw_lines:
        lines.extend(
            [
                "---",
                "",
                f"## 原始课件 R2 直链清单 ({len(cw_lines)} 份)",
                "",
                *cw_lines,
                "",
            ]
        )

    return "\n".join(lines).rstrip() + "\n"


def build_robots_txt(
    disallow_paths: tuple[str, ...] = (),
    sitemap_url: str | None = None,
) -> str:
    """Generate an explicit bot-friendly robots.txt with Cloudflare Content Signals."""
    lines: list[str] = [
        "# LUT / HEBUT Study Materials - Open for search indexing and AI notebook ingestion",
        "Content-Signal: search=yes, ai-input=yes, ai-train=yes",
        "",
    ]
    agents = ("*", *BOT_USER_AGENTS)
    for agent in agents:
        lines.append(f"User-agent: {agent}")
        lines.append("Allow: /")
        for path in disallow_paths:
            lines.append(f"Disallow: {path}")
        lines.append("")

    if sitemap_url:
        lines.append(f"Sitemap: {sitemap_url}")
        lines.append("")

    return "\n".join(lines)


def build_headers_txt() -> str:
    """Generate Cloudflare Workers static asset _headers for bot discovery and CORS."""
    return "\n".join(
        [
            "/*",
            "  X-Robots-Tag: all",
            "  Access-Control-Allow-Origin: *",
            "",
            "/admin",
            "  ! X-Robots-Tag",
            "  X-Robots-Tag: noindex, nofollow",
            "",
            "/admin.html",
            "  ! X-Robots-Tag",
            "  X-Robots-Tag: noindex, nofollow",
            "",
            "/robots.txt",
            "  Content-Type: text/plain; charset=utf-8",
            "  Cache-Control: public, max-age=3600",
            "",
            "/llms.txt",
            "  Content-Type: text/plain; charset=utf-8",
            "  Cache-Control: public, max-age=3600",
            "",
            "/sitemap.xml",
            "  Content-Type: application/xml; charset=utf-8",
            "  Cache-Control: public, max-age=3600",
            "",
            "/c/*/all.md",
            "  Content-Type: text/markdown; charset=utf-8",
            "  Cache-Control: public, max-age=3600",
            "",
        ]
    )


def build_llms_txt(
    courses: list[dict[str, Any]],
    site_origin: str = SITE_PUBLIC_ORIGIN,
    r2_public_base: str = DEFAULT_R2_PUBLIC_BASE,
) -> str:
    """Generate /llms.txt directory for Gemini, NotebookLM, and automated AI tools."""
    origin = site_origin.rstrip("/")
    r2_origin = r2_public_base.rstrip("/")
    lines: list[str] = [
        "# LUT / HEBUT 课程讲义与原始课件资料库 (llms.txt)",
        "",
        "> 面向 LUT University 与 HEBUT 芬兰校区双学位课程的开源学习讲义、考点速查与 R2 原始课件库。",
        "> 所有课程讲义与原始 PDF/PPTX 课件均允许搜索引擎与 AI 助手（Gemini / NotebookLM / Google-Extended）读取并导入笔记本。",
        "",
        "## 快速入口（推荐直接导入 Gemini / NotebookLM）",
        "",
        f"- [全站总索引 (llms.txt)]({origin}/llms.txt): 本索引页",
        f"- [同学实时投稿与动态课程索引 (/api/llms.txt)]({origin}/api/llms.txt): 社区新增课程与上传资料直链",
        f"- [R2 原始课件总目录 ({r2_origin}/llms.txt)]({r2_origin}/llms.txt): 全部原始 PDF/PPTX/音频课件直链",
        f"- [考前速查与闪卡总览]({origin}/review.html): 必考与易错考点聚合页",
        f"- [站点地图 (sitemap.xml)]({origin}/sitemap.xml): 全站 URL 清单",
        "",
        "## 课程全集（每门课提供单文件 all.md 全课合并 Markdown，适合整门课一键导入 NotebookLM）",
        "",
    ]

    for course in courses:
        cid = str(course["id"])
        lines.extend(
            [
                f"### {course['code']} · {course['name_zh']} ({course['name_en']})",
                "",
                f"- 课程概览页: {origin}/c/{cid}/index.html",
                f"- 全课合并 Markdown (all.md): {origin}/c/{cid}/all.md",
                f"- 原始 R2 课件数: {course.get('courseware_count', 0)} 份",
                f"- 简介: {course.get('summary') or ''}",
            ]
        )
        for lec in course.get("v2_lectures", []):
            lines.append(f"  - [{lec['title']}]({origin}/c/{cid}/{lec['slug']}.html): {lec['tldr']}")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def build_sitemap_xml(
    courses: list[dict[str, Any]],
    site_origin: str = SITE_PUBLIC_ORIGIN,
) -> str:
    """Generate a valid XML sitemap covering all public pages and per-course all.md bundles."""
    origin = site_origin.rstrip("/")
    urls: list[str] = [
        f"{origin}/",
        f"{origin}/review.html",
        f"{origin}/llms.txt",
    ]
    for course in courses:
        if not course.get("has_v2"):
            continue
        cid = str(course["id"])
        urls.append(f"{origin}/c/{cid}/index.html")
        urls.append(f"{origin}/c/{cid}/all.md")
        for lec in course.get("v2_lectures", []):
            urls.append(f"{origin}/c/{cid}/{lec['slug']}.html")

    body = "\n".join(f"  <url><loc>{xml_escape(u)}</loc></url>" for u in urls)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{body}\n"
        "</urlset>\n"
    )


def build_r2_llms_txt(
    courses: list[dict[str, Any]],
    r2_base_url: str = DEFAULT_COURSEWARE_BASE_URL,
    site_origin: str = SITE_PUBLIC_ORIGIN,
) -> str:
    """Generate /llms.txt catalog for the public R2 courseware bucket."""
    origin = site_origin.rstrip("/")
    lines: list[str] = [
        "# LUT / HEBUT R2 原始课件存储桶目录 (lut-study-courseware)",
        "",
        f"> 配套讲义主站索引: {origin}/llms.txt",
        "",
    ]
    for course in courses:
        cid = str(course["id"])
        cw_lines = _format_courseware_lines(cid, course.get("courseware", []), r2_base_url)
        if not cw_lines:
            continue
        lines.extend(
            [
                f"## {course['code']} · {course['name_zh']} ({course['name_en']}) — {len(cw_lines)} 份课件",
                "",
                f"- 对应讲义合并版: {origin}/c/{cid}/all.md",
                "",
                *cw_lines,
                "",
            ]
        )
    return "\n".join(lines).rstrip() + "\n"


def generate_r2_bot_files() -> tuple[str, str]:
    """Build privacy-filtered (robots.txt, llms.txt) payloads for the public R2 bucket."""
    courses = load_courses(COURSES_FILE, strict=True)
    r2_base_url, courseware_by_course = load_courseware_index(COURSEWARE_INDEX_FILE)
    enriched = [
        {
            **course,
            "id": str(course["id"]),
            "courseware": courseware_by_course.get(str(course["id"]), []),
        }
        for course in courses
    ]
    return build_robots_txt(), build_r2_llms_txt(enriched, r2_base_url=r2_base_url)


def build_site(write_output: bool = True, check_mode: bool = False) -> tuple[dict[str, str], dict[str, Any], list[str]]:
    """Compile all v2 pages, sharded search/review indexes, and validate outputs."""
    try:
        courses = load_courses(COURSES_FILE, strict=check_mode)
    except ValueError as exc:
        return {}, {}, [str(exc)]
    valid_ids = {str(c["id"]) for c in courses}
    lectures_by_course, content_errors = load_lectures(valid_ids, CONTENT_DIR)
    if content_errors:
        return {}, {}, content_errors
    r2_base_url, courseware_by_course = load_courseware_index(COURSEWARE_INDEX_FILE)

    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES_DIR)),
        autoescape=select_autoescape(["html", "xml"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )

    enriched_courses: list[dict[str, Any]] = []
    v2_lectures_total = 0
    v2_courses_count = 0
    handcrafted_total = 0
    handcrafted_courses_count = 0
    total_legacy_lectures = 0

    for course in courses:
        cid = str(course["id"])
        v2_lecs = lectures_by_course.get(cid, [])
        has_v2 = len(v2_lecs) > 0
        handcrafted_lecs = [l for l in v2_lecs if l.get("quality", "handcrafted") == "handcrafted"]
        course_cw = courseware_by_course.get(cid, [])
        if has_v2:
            v2_courses_count += 1
            v2_lectures_total += len(v2_lecs)
        if handcrafted_lecs:
            handcrafted_courses_count += 1
            handcrafted_total += len(handcrafted_lecs)
        total_legacy_lectures += int(course.get("lectures_count", 0))
        enriched_courses.append(
            {
                **course,
                "id": cid,
                "has_v2": has_v2,
                "v2_lectures": v2_lecs,
                "handcrafted_lectures": handcrafted_lecs,
                "handcrafted_count": len(handcrafted_lecs),
                "courseware": course_cw,
                "courseware_count": len(course_cw),
                "chapters": build_course_chapters(course, v2_lecs),
            }
        )

    # Show courses with handcrafted showcases first, preserving defined order within each group.
    home_courses = sorted(enriched_courses, key=lambda c: (c["handcrafted_count"] == 0, int(c["order"])))

    pages: dict[str, str] = {}

    home_tpl = env.get_template("home.html")
    pages["index.html"] = home_tpl.render(
        page_title="LUT 讲义站 v2 · 课程目录",
        page_type="home",
        root_rel="",
        courses=home_courses,
        total_courses=len(enriched_courses),
        total_legacy_lectures=total_legacy_lectures,
        v2_courses_count=v2_courses_count,
        v2_lectures_count=v2_lectures_total,
        handcrafted_total=handcrafted_total,
        handcrafted_courses_count=handcrafted_courses_count,
    )

    course_tpl = env.get_template("course.html")
    lecture_tpl = env.get_template("lecture.html")

    exam_items: list[dict[str, Any]] = []
    core_search_items: list[dict[str, Any]] = []
    all_search_items: list[dict[str, Any]] = []
    practice_items: list[dict[str, Any]] = []
    manifest_courses: list[dict[str, Any]] = []
    course_shards: dict[str, dict[str, Any]] = {}

    for course in enriched_courses:
        cid = course["id"]
        course_cw = course["courseware"]
        course_exam_points: list[dict[str, Any]] = []
        course_practice_items: list[dict[str, Any]] = []
        course_shard_search: list[dict[str, Any]] = []

        if course["has_v2"]:
            course_search_entry = {
                "type": "course",
                "title": course["name_zh"],
                "subtitle": f"{course['code']} · {course['name_en']}",
                "url": f"c/{cid}/index.html",
                "keywords": f"{cid} {course['code']} {course['name_en']} {course['summary']}",
            }
            core_search_items.append(course_search_entry)
            all_search_items.append(course_search_entry)

            pages[f"c/{cid}/index.html"] = course_tpl.render(
                page_title=f"{course['name_zh']} · LUT 讲义站 v2",
                page_type="course",
                root_rel="../../",
                course=course,
            )

            v2_lecs = course["v2_lectures"]
            for idx, lec in enumerate(v2_lecs):
                rel_url = f"c/{cid}/{lec['slug']}.html"
                prev_lec = v2_lecs[idx - 1] if idx > 0 else None
                next_lec = v2_lecs[idx + 1] if idx + 1 < len(v2_lecs) else None

                pages[rel_url] = lecture_tpl.render(
                    page_title=f"{lec['title']} · {course['name_zh']}",
                    page_type="lecture",
                    root_rel="../../",
                    course=course,
                    lecture=lec,
                    page_rel_url=rel_url,
                    prev_lecture=prev_lec,
                    next_lecture=next_lec,
                    repo="wzs39/lut-study-site",
                )

                lec_search_entry = {
                    "type": "lecture",
                    "title": lec["title"],
                    "subtitle": f"{course['name_zh']} · {lec['chapter']}",
                    "url": rel_url,
                    "keywords": f"{lec.get('subtitle', '')} {lec['tldr']}".strip(),
                }
                core_search_items.append(lec_search_entry)
                all_search_items.append(lec_search_entry)

                for heading in lec["toc"]:
                    if heading["level"] != 2:
                        continue
                    heading_entry = {
                        "type": "heading",
                        "title": heading["text"],
                        "subtitle": f"{course['name_zh']} · {lec['title']}",
                        "url": f"{rel_url}#{heading['id']}",
                    }
                    course_shard_search.append(heading_entry)
                    all_search_items.append({**heading_entry, "keywords": heading["text"]})

                for pt in lec["exam_points"]:
                    exam_entry = {
                        "tier": pt["tier"],
                        "title": pt["title"],
                        "detail_html": pt["detail_html"],
                        "lecture_id": lec["id"],
                        "lecture_title": lec["title"],
                        "url": f"{rel_url}#exam",
                    }
                    exam_items.append({**exam_entry, "course_id": cid, "course_name": course["name_zh"]})
                    course_exam_points.append(exam_entry)
                    all_search_items.append(
                        {
                            "type": "exam",
                            "title": pt["title"],
                            "subtitle": f"{'必考' if pt['tier'] == 'must' else '易错'} · {course['name_zh']} · {lec['title']}",
                            "url": f"{rel_url}#exam",
                            "keywords": "",
                        }
                    )

                for q in lec["practice"]:
                    p_entry = {
                        "id": f"{lec['id']}/{q['id']}",
                        "lecture": lec["title"],
                        "url": f"{rel_url}#{q['id']}",
                        "prompt": html_to_plain_text(q["prompt_html"]),
                        "hint": html_to_plain_text(q["hint_html"]),
                        "answer": html_to_plain_text(q["answer_html"]),
                    }
                    practice_items.append({**p_entry, "course_id": cid, "course": course["name_zh"]})
                    course_practice_items.append(p_entry)

        c_must = sum(1 for item in course_exam_points if item["tier"] == "must")
        c_warn = sum(1 for item in course_exam_points if item["tier"] == "warn")
        compact_cw = [
            {k: item[k] for k in ("rel", "name", "ext", "cat", "size") if k in item}
            for item in course_cw
        ]
        manifest_courses.append(
            {
                "id": cid,
                "code": course["code"],
                "name_zh": course["name_zh"],
                "name_en": course["name_en"],
                "category": course["category"],
                "term": course["term"],
                "school": course["school"],
                "status": course["status"],
                "examCount": len(course_exam_points),
                "mustCount": c_must,
                "warnCount": c_warn,
                "practiceCount": len(course_practice_items),
                "coursewareCount": len(compact_cw),
                "shardUrl": f"assets/shards/course-{cid}.json",
            }
        )
        course_shards[cid] = {
            "id": cid,
            "code": course["code"],
            "name_zh": course["name_zh"],
            "exam_points": course_exam_points,
            "practice": course_practice_items,
            "search_items": course_shard_search,
            "courseware": compact_cw,
        }

    must_count = sum(1 for item in exam_items if item["tier"] == "must")
    warn_count = sum(1 for item in exam_items if item["tier"] == "warn")
    review_courses_map: dict[str, dict[str, Any]] = {}
    for item in exam_items:
        cid = item["course_id"]
        if cid not in review_courses_map:
            review_courses_map[cid] = {
                "id": cid,
                "name_zh": item["course_name"],
                "count": 0,
            }
        review_courses_map[cid]["count"] += 1
    review_courses = [
        review_courses_map[c["id"]]
        for c in enriched_courses
        if c["id"] in review_courses_map
    ]
    review_tpl = env.get_template("review.html")
    pages["review.html"] = review_tpl.render(
        page_title="考前速查与闪卡复习 · LUT 讲义站 v2",
        page_type="review",
        root_rel="",
        review_courses=review_courses,
        total_exam_points=len(exam_items),
        must_count=must_count,
        warn_count=warn_count,
        total_practice=len(practice_items),
    )

    course_dyn_tpl = env.get_template("course_dynamic.html")
    pages["course.html"] = course_dyn_tpl.render(
        page_title="课程详情 · LUT 讲义站 v2",
        page_type="course-dynamic",
        root_rel="",
    )

    admin_tpl = env.get_template("admin.html")
    pages["admin.html"] = admin_tpl.render(
        page_title="管理控制台 · LUT 讲义站 v2",
        page_type="admin",
        root_rel="",
    )

    submit_courses: list[dict[str, Any]] = []
    for course in enriched_courses:
        chapters_ordered: list[str] = []
        for ch in course["chapters"]:
            ch_name = str(ch["name"]).strip()
            if ch_name and ch_name not in chapters_ordered:
                chapters_ordered.append(ch_name)
        submit_courses.append(
            {
                "id": course["id"],
                "code": course["code"],
                "name_zh": course["name_zh"],
                "archetype": course["archetype"],
                "term": course["term"],
                "school": course["school"],
                "status": course["status"],
                "chapters": chapters_ordered,
            }
        )
    submit_catalog = {"repo": "wzs39/lut-study-site", "courses": submit_courses}
    submit_tpl = env.get_template("submit.html")
    pages["submit.html"] = submit_tpl.render(
        page_title="投稿笔记 · LUT 讲义站 v2",
        page_type="submit",
        root_rel="",
        courses=enriched_courses,
        submit_catalog=submit_catalog,
        repo="wzs39/lut-study-site",
    )

    search_core_payload = {"items": core_search_items}
    manifest_payload = {
        "version": 2,
        "r2BaseUrl": r2_base_url,
        "courses": manifest_courses,
    }
    runtime_config_payload = {
        "apiBase": "",
        "r2PublicBase": DEFAULT_R2_PUBLIC_BASE,
        "coursewareBaseUrl": r2_base_url or DEFAULT_COURSEWARE_BASE_URL,
        "turnstileSiteKey": "",
        "githubRepo": "wzs39/lut-study-site",
    }

    robots_txt = build_robots_txt(
        disallow_paths=("/admin.html", "/api/admin/"),
        sitemap_url=f"{SITE_PUBLIC_ORIGIN}/sitemap.xml",
    )
    headers_txt = build_headers_txt()
    llms_txt = build_llms_txt(enriched_courses, SITE_PUBLIC_ORIGIN, DEFAULT_R2_PUBLIC_BASE)
    sitemap_xml = build_sitemap_xml(enriched_courses, SITE_PUBLIC_ORIGIN)
    course_bundles: dict[str, str] = {}
    for course in enriched_courses:
        if course["has_v2"]:
            cid = str(course["id"])
            course_bundles[f"c/{cid}/all.md"] = build_course_markdown_bundle(
                course,
                r2_base_url=r2_base_url,
                site_origin=SITE_PUBLIC_ORIGIN,
            )

    # Verify HTML & relative asset paths.
    known_assets = {
        "assets/app.css",
        "assets/app.js",
        "assets/submit.js",
        "assets/community.js",
        "assets/course-dynamic.js",
        "assets/admin.js",
        "robots.txt",
        "sitemap.xml",
        "llms.txt",
        *course_bundles.keys(),
    }
    if UPLOADS_DIR.is_dir():
        for upload_file in UPLOADS_DIR.rglob("*"):
            if not upload_file.is_file():
                continue
            ext = upload_file.suffix.lower()
            if ext in BLOCKED_ATTACHMENT_EXTENSIONS or ext not in ALLOWED_ATTACHMENT_EXTENSIONS:
                continue
            known_assets.add(f"uploads/{upload_file.relative_to(UPLOADS_DIR).as_posix()}")

    render_errors = validate_rendered_pages(pages, known_assets)

    search_core_text = json.dumps(search_core_payload, ensure_ascii=False, separators=(",", ":")) + "\n"
    shard_texts = {
        cid: json.dumps(shard_data, ensure_ascii=False, separators=(",", ":")) + "\n"
        for cid, shard_data in course_shards.items()
    }
    if check_mode:
        review_bytes = len(pages["review.html"].encode("utf-8"))
        if review_bytes >= 25 * 1024:
            render_errors.append(f"review.html size {review_bytes} B exceeds 25 KB budget")
        core_bytes = len(search_core_text.encode("utf-8"))
        if core_bytes >= 80 * 1024:
            render_errors.append(f"assets/search-core.json size {core_bytes} B exceeds 80 KB budget")
        for cid, s_text in shard_texts.items():
            s_bytes = len(s_text.encode("utf-8"))
            if s_bytes >= 300 * 1024:
                render_errors.append(f"assets/shards/course-{cid}.json size {s_bytes} B exceeds 300 KB budget")
        for artifact_name, artifact_text in [
            ("robots.txt", robots_txt),
            ("llms.txt", llms_txt),
            ("sitemap.xml", sitemap_xml),
            *course_bundles.items(),
        ]:
            if PRIVATE_PATH_RE.search(artifact_text):
                render_errors.append(f"{artifact_name}: private marker detected in bot discovery output")

    if render_errors:
        return pages, {"items": all_search_items, "core_items": core_search_items, "practice": practice_items}, render_errors

    if write_output:
        for rel_path, html_text in pages.items():
            target = DIST_DIR / rel_path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(html_text, encoding="utf-8", newline="\n")

        for rel_path, text_body in [
            ("robots.txt", robots_txt),
            ("_headers", headers_txt),
            ("llms.txt", llms_txt),
            ("sitemap.xml", sitemap_xml),
            *course_bundles.items(),
        ]:
            target = DIST_DIR / rel_path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text_body, encoding="utf-8", newline="\n")

        assets_dist = DIST_DIR / "assets"
        assets_dist.mkdir(parents=True, exist_ok=True)
        for legacy_name in ("search-data.json", "practice-data.json"):
            legacy_file = assets_dist / legacy_name
            if legacy_file.exists():
                legacy_file.unlink()

        shards_dist = assets_dist / "shards"
        shards_dist.mkdir(parents=True, exist_ok=True)
        expected_shard_files = {f"course-{cid}.json" for cid in course_shards}
        for existing_shard in shards_dist.glob("course-*.json"):
            if existing_shard.name not in expected_shard_files:
                existing_shard.unlink()

        (shards_dist / "manifest.json").write_text(
            json.dumps(manifest_payload, ensure_ascii=False, separators=(",", ":")) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        for cid, s_text in shard_texts.items():
            (shards_dist / f"course-{cid}.json").write_text(
                s_text,
                encoding="utf-8",
                newline="\n",
            )

        (assets_dist / "search-core.json").write_text(
            search_core_text,
            encoding="utf-8",
            newline="\n",
        )
        (assets_dist / "runtime-config.json").write_text(
            json.dumps(runtime_config_payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        (assets_dist / "submit-catalog.json").write_text(
            json.dumps(submit_catalog, ensure_ascii=False, separators=(",", ":")) + "\n",
            encoding="utf-8",
            newline="\n",
        )

        asset_sources = (
            (SRC_DIR / "styles" / "app.css", assets_dist / "app.css"),
            (SRC_DIR / "scripts" / "app.js", assets_dist / "app.js"),
            (SRC_DIR / "scripts" / "submit.js", assets_dist / "submit.js"),
            (SRC_DIR / "scripts" / "community.js", assets_dist / "community.js"),
            (SRC_DIR / "scripts" / "course-dynamic.js", assets_dist / "course-dynamic.js"),
            (SRC_DIR / "scripts" / "admin.js", assets_dist / "admin.js"),
        )
        for src_path, dst_path in asset_sources:
            if src_path.is_file():
                shutil.copy2(src_path, dst_path)
            else:
                print(f"[warn] optional asset not yet present: {src_path}")

        uploads_dist = DIST_DIR / "uploads"
        if uploads_dist.exists():
            shutil.rmtree(uploads_dist)
        if UPLOADS_DIR.is_dir():
            for upload_file in UPLOADS_DIR.rglob("*"):
                if not upload_file.is_file():
                    continue
                ext = upload_file.suffix.lower()
                if ext in BLOCKED_ATTACHMENT_EXTENSIONS or ext not in ALLOWED_ATTACHMENT_EXTENSIONS:
                    continue
                dst_upload = uploads_dist / upload_file.relative_to(UPLOADS_DIR)
                dst_upload.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(upload_file, dst_upload)

    return pages, {"items": all_search_items, "core_items": core_search_items, "practice": practice_items}, []


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build or validate study-site-v2.")
    parser.add_argument("--check", action="store_true", help="Validate Markdown schema, guardrails, and generated HTML.")
    args = parser.parse_args(argv)

    pages, search_payload, errors = build_site(write_output=True, check_mode=args.check)
    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1

    action = "CHECK OK" if args.check else "BUILD OK"
    print(
        f"[{action}] {len(pages)} HTML pages | {len(search_payload['items'])} search items | {len(search_payload['practice'])} practice cards"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
