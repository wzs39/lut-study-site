#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ingest an approved GitHub Issue note / multi-format file submission into study-site-v2.

Supports:
- Submitting notes and/or file attachments into an existing chapter (`chapter_mode == "existing"`)
- Opening a brand-new chapter in `courses.yaml` (`chapter_mode == "new"`)
- Multi-format attachment extraction from GitHub `user-attachments` URLs with strict host & redirect-hop checks
- Injectable `fetcher` for offline unit tests, atomic rollback on validation failure, and SHA-256 ledger idempotency
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable
from urllib.parse import unquote, urljoin, urlsplit

import yaml

for _stream in (sys.stdout, sys.stderr):
    reconfigure = getattr(_stream, "reconfigure", None)
    if reconfigure is not None:
        try:
            reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError, OSError):
            pass

V2_ROOT = Path(__file__).resolve().parents[1]
if str(V2_ROOT) not in sys.path:
    sys.path.insert(0, str(V2_ROOT))

ALLOWED_EXTENSIONS = {
    ".pdf", ".pptx", ".ppt", ".docx", ".doc", ".xlsx", ".xls", ".csv",
    ".md", ".txt", ".py", ".ipynb", ".json", ".yaml", ".yml", ".sql", ".tex",
    ".png", ".jpg", ".jpeg", ".webp", ".gif",
    ".mp3", ".m4a", ".wav", ".mp4", ".zip",
}

BLOCKED_EXTENSIONS = {
    ".html", ".htm", ".xhtml", ".svg", ".js", ".mjs", ".cjs",
    ".exe", ".dll", ".bat", ".cmd", ".ps1", ".sh", ".jar",
    ".php", ".aspx", ".jsp", ".msi", ".scr", ".com",
}

MAX_FILE_BYTES = 25 * 1024 * 1024
MAX_TOTAL_BYTES = 100 * 1024 * 1024
MAX_FILES = 10
MAX_REDIRECTS = 5

FIELD_HEADING_MAP: list[tuple[str, tuple[str, ...]]] = [
    ("course_id", ("course_id", "课程 id", "课程id", "课程")),
    ("chapter_mode", ("chapter_mode", "章节模式", "投稿模式")),
    ("chapter_name", ("chapter_name", "章节名称", "章节名")),
    ("note_title", ("note_title", "笔记标题")),
    ("tldr", ("tldr", "一句话摘要", "摘要")),
    ("author", ("author", "署名")),
    ("note_body", ("note_body", "笔记正文", "正文")),
    ("attachments", ("attachments", "文件附件", "附件上传", "附件")),
    ("consent", ("consent", "发布确认", "确认")),
]

SVG_BLOCK_RE = re.compile(r"<svg\b.*?</svg>", re.S | re.I)
HTML_TAG_RE = re.compile(r"<[^>]+>")
MD_LINK_RE = re.compile(r"!?\[([^\]]*)\]\((https?://[^)\s]+)\)")
IMG_SRC_RE = re.compile(r'<img\b[^>]*\bsrc=["\'](https?://[^"\']+)["\']', re.I)
RAW_URL_RE = re.compile(r"https?://[^\s<>)\"']+")


def _match_field_heading(heading_text: str) -> str | None:
    norm = re.sub(r"\s+", " ", heading_text).strip().lower()
    for key, aliases in FIELD_HEADING_MAP:
        for alias in aliases:
            if norm == alias or alias in norm:
                return key
    return None


def parse_issue_form_body(body: str) -> dict[str, str]:
    """Parse GitHub Issue Form Markdown body into canonical field dictionary."""
    fields: dict[str, list[str]] = {}
    current_key: str | None = None

    for line in (body or "").replace("\r\n", "\n").splitlines():
        m = re.match(r"^###\s+(.+?)\s*$", line)
        if m:
            matched_key = _match_field_heading(m.group(1))
            if matched_key is not None and (current_key != "note_body" or matched_key not in fields):
                current_key = matched_key
                fields.setdefault(current_key, [])
                continue
        if current_key is not None:
            fields[current_key].append(line)

    out: dict[str, str] = {}
    for key, lines in fields.items():
        val = "\n".join(lines).strip()
        if val == "_No response_":
            val = ""
        out[key] = val
    return out


def sanitize_note_body(raw_body: str) -> str:
    """Strip XSS vectors, ensure valid headings, and normalize spacing."""
    s = (raw_body or "").replace("\r\n", "\n").strip()
    if not s:
        return ""
    for tag in ("script", "iframe", "object", "embed"):
        s = re.sub(rf"<\s*{tag}\b[^>]*>.*?<\s*/\s*{tag}\s*>", "", s, flags=re.I | re.S)
        s = re.sub(rf"</?\s*{tag}\b[^>]*>", "", s, flags=re.I)
    s = re.sub(r"javascript\s*:", "", s, flags=re.I)
    s = re.sub(r'\bon[a-z]+\s*=\s*(?:"[^"]*"|\'[^\']*\'|[^\s>]+)', "", s, flags=re.I)
    s = re.sub(r"\n{3,}", "\n\n", s).strip()

    out_lines: list[str] = []
    in_code = False
    has_h2 = False
    for line in s.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            out_lines.append(line)
            continue
        if not in_code:
            m1 = re.match(r"^#\s+(.+)$", line)
            if m1:
                line = "## " + m1.group(1)
            if re.match(r"^##\s+.+$", line):
                has_h2 = True
        out_lines.append(line)

    cleaned = "\n".join(out_lines).strip()
    if cleaned and not has_h2:
        cleaned = f"## 笔记正文\n\n{cleaned}"
    return cleaned


def _plain_prose_chars(body: str) -> int:
    no_svg = SVG_BLOCK_RE.sub("", body)
    no_tags = HTML_TAG_RE.sub(" ", no_svg)
    return len(re.sub(r"\s+", " ", no_tags).strip())


def _is_allowed_initial_url(url: str) -> bool:
    parsed = urlsplit(url)
    host = (parsed.hostname or "").lower().rstrip(".")
    return parsed.scheme.lower() == "https" and host == "github.com" and parsed.path.startswith("/user-attachments/")


def _is_allowed_download_host(hostname: str | None) -> bool:
    if not hostname:
        return False
    h = hostname.lower().rstrip(".")
    return h == "github.com" or h == "objects.githubusercontent.com" or h.endswith(".githubusercontent.com")


def _extract_attachment_candidates(attachments_txt: str, note_body_txt: str) -> list[tuple[str, str]]:
    """Return ordered unique [(url, label_hint)] from attachments and note_body."""
    found: list[tuple[str, str]] = []
    seen_urls: set[str] = set()

    def _add(url: str, hint: str = "") -> None:
        clean_url = url.rstrip(".,;:)")
        if clean_url not in seen_urls:
            seen_urls.add(clean_url)
            found.append((clean_url, hint.strip()))

    # 1. Inspect attachments section: every HTTP(S) URL here MUST be a valid github.com/user-attachments/ link
    for label, url in MD_LINK_RE.findall(attachments_txt):
        if not _is_allowed_initial_url(url):
            raise ValueError(f"Disallowed attachment URL in attachments section: {url}")
        _add(url, label)
    for url in IMG_SRC_RE.findall(attachments_txt):
        if not _is_allowed_initial_url(url):
            raise ValueError(f"Disallowed attachment img URL in attachments section: {url}")
        _add(url, "")
    for url in RAW_URL_RE.findall(attachments_txt):
        if not _is_allowed_initial_url(url):
            raise ValueError(f"Disallowed attachment URL in attachments section: {url}")
        _add(url, "")

    # 2. Inspect note_body: collect user-attachments URLs & reject spoofed attachment links
    for label, url in MD_LINK_RE.findall(note_body_txt):
        parsed = urlsplit(url)
        host = (parsed.hostname or "").lower()
        if "user-attachments" in url or "githubusercontent.com" in host:
            if not _is_allowed_initial_url(url):
                raise ValueError(f"Disallowed attachment URL in note_body: {url}")
            _add(url, label)
    for url in IMG_SRC_RE.findall(note_body_txt):
        parsed = urlsplit(url)
        host = (parsed.hostname or "").lower()
        if "user-attachments" in url or "githubusercontent.com" in host:
            if not _is_allowed_initial_url(url):
                raise ValueError(f"Disallowed attachment img URL in note_body: {url}")
            _add(url, "")
    for url in RAW_URL_RE.findall(note_body_txt):
        parsed = urlsplit(url)
        host = (parsed.hostname or "").lower()
        if "user-attachments" in url or "githubusercontent.com" in host:
            if not _is_allowed_initial_url(url):
                raise ValueError(f"Disallowed attachment URL in note_body: {url}")
            _add(url, "")

    return found


def _validate_filename_and_ext(raw_name: str, fallback_url: str) -> tuple[str, str]:
    """Return (safe_filename, ext) or raise ValueError if extension is blocked/disallowed."""
    candidate = unquote(raw_name or "").strip()
    if not candidate or "." not in candidate:
        url_base = unquote(posixpath.basename(urlsplit(fallback_url).path))
        candidate = url_base or "attachment"
    base = Path(candidate).name
    base = re.sub(r"[\x00-\x1f/\\<>:\"|?*]+", "_", base).strip(". ")
    if not base or ".." in base:
        raise ValueError(f"Unsafe attachment filename: {raw_name!r}")
    ext = Path(base).suffix.lower()
    if ext in BLOCKED_EXTENSIONS:
        raise ValueError(f"Blocked dangerous file extension {ext!r} for {base!r}")
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError(f"Unsupported file extension {ext!r} for {base!r}")
    return base, ext


class _NoAutoRedirectHandler(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req: urllib.request.Request, fp: Any, code: int, msg: str, headers: Any, newurl: str) -> None:
        return None


def _default_network_fetcher(url: str) -> tuple[bytes, str, str]:
    """Download URL with strict hop-by-hop HTTPS + host allowlist redirect checks."""
    opener = urllib.request.build_opener(_NoAutoRedirectHandler)
    current = url
    for _hop in range(MAX_REDIRECTS + 1):
        parsed = urlsplit(current)
        if parsed.scheme.lower() != "https" or not _is_allowed_download_host(parsed.hostname):
            raise ValueError(f"Redirected to disallowed host or scheme: {current}")
        req = urllib.request.Request(current, headers={"User-Agent": "lut-study-site-v2-ingest/1.0"})
        try:
            with opener.open(req, timeout=30) as resp:
                status = getattr(resp, "status", 200)
                if status in (301, 302, 303, 307, 308):
                    loc = resp.headers.get("Location")
                    if not loc:
                        raise ValueError(f"Redirect response missing Location header from {current}")
                    current = urljoin(current, loc)
                    continue
                chunks: list[bytes] = []
                total = 0
                while True:
                    chunk = resp.read(65536)
                    if not chunk:
                        break
                    total += len(chunk)
                    if total > MAX_FILE_BYTES:
                        raise ValueError(f"Attachment exceeds max size of {MAX_FILE_BYTES} bytes: {current}")
                    chunks.append(chunk)
                cd = resp.headers.get("Content-Disposition") or ""
                cd_name = ""
                m_cd = re.search(r'filename\*?=(?:UTF-8\'\')?"?([^";\r\n]+)"?', cd, flags=re.I)
                if m_cd:
                    cd_name = unquote(m_cd.group(1).strip())
                return b"".join(chunks), cd_name, current
        except urllib.error.HTTPError as exc:
            if exc.code in (301, 302, 303, 307, 308):
                loc = exc.headers.get("Location")
                if not loc:
                    raise ValueError(f"Redirect response missing Location header from {current}") from exc
                current = urljoin(current, loc)
                continue
            raise ValueError(f"HTTP error {exc.code} downloading attachment {current}") from exc
    raise ValueError(f"Exceeded max redirects ({MAX_REDIRECTS}) for {url}")


def _unpack_fetcher_result(res: Any, initial_url: str, hint: str) -> tuple[bytes, str, str]:
    """Normalize injectable fetcher return values and validate final URL host."""
    final_url = initial_url
    fname_hint = hint
    if isinstance(res, (bytes, bytearray)):
        data = bytes(res)
    elif isinstance(res, dict):
        raw = res.get("content", res.get("data", res.get("body", b"")))
        data = bytes(raw)
        if res.get("filename"):
            fname_hint = str(res["filename"])
        if res.get("final_url") or res.get("url"):
            final_url = str(res.get("final_url") or res.get("url"))
    elif isinstance(res, (tuple, list)):
        data = bytes(res[0])
        if len(res) >= 2 and res[1]:
            s1 = str(res[1])
            if "." in Path(s1).name:
                fname_hint = s1
        if len(res) >= 3 and res[2]:
            s2 = str(res[2])
            if s2.startswith(("http://", "https://")):
                final_url = s2
            elif "." in Path(s2).name:
                fname_hint = s2
    else:
        raise ValueError(f"Unsupported fetcher return type: {type(res).__name__}")

    parsed = urlsplit(final_url)
    if parsed.scheme.lower() != "https" or not _is_allowed_download_host(parsed.hostname):
        raise ValueError(f"Disallowed download/redirect target URL: {final_url}")
    return data, fname_hint, final_url


def _format_size_human(size_bytes: int) -> str:
    if size_bytes < 1024:
        return f"{size_bytes} B"
    if size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    return f"{size_bytes / (1024 * 1024):.2f} MB"


def _make_ascii_slug(issue_number: int | None, course_id: str, chapter_name: str, note_title: str, raw_body: str) -> str:
    ascii_part = re.sub(r"[^a-z0-9]+", "-", note_title.lower()).strip("-")[:24]
    digest = hashlib.sha256(
        f"{issue_number or 0}|{course_id}|{chapter_name}|{note_title}|{raw_body}".encode("utf-8")
    ).hexdigest()[:8]
    parts = ["contrib"]
    if issue_number is not None:
        parts.append(str(issue_number))
    if ascii_part:
        parts.append(ascii_part)
    parts.append(digest)
    return "-".join(parts)[:64].rstrip("-")


def _validate_build(root: Path) -> None:
    build_script = root / "ssg" / "build.py"
    if build_script.is_file():
        proc = subprocess.run(
            [sys.executable, "-X", "utf8", str(build_script), "--check"],
            cwd=str(root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if proc.returncode != 0:
            detail = (proc.stderr or proc.stdout or "").strip()
            raise ValueError(f"Site build check failed:\n{detail}")
        return

    from ssg.build import load_courses, load_lectures

    courses = load_courses(root / "courses.yaml")
    valid_ids = {str(c["id"]) for c in courses}
    _, errors = load_lectures(valid_ids, root / "content")
    if errors:
        raise ValueError("Lecture validation failed:\n" + "\n".join(errors))


def ingest_event(
    event: dict[str, Any],
    root: Path = V2_ROOT,
    dry_run: bool = False,
    no_push: bool = False,
    fetcher: Callable[[str], Any] | None = None,
) -> dict[str, Any]:
    """Validate, ingest, and build-check a GitHub issue submission (notes and/or attachments)."""
    issue = event.get("issue") if isinstance(event, dict) else None
    if not isinstance(issue, dict):
        raise ValueError("Event JSON missing 'issue' object")

    issue_number = issue.get("number")
    if issue_number is not None:
        issue_number = int(issue_number)
    issue_url = str(issue.get("html_url") or "")
    fields = parse_issue_form_body(str(issue.get("body") or ""))

    course_id = fields.get("course_id", "").strip()
    if not course_id or any(bad in course_id for bad in ("..", "/", "\\", "\n", "\r")) or not re.fullmatch(r"[A-Za-z0-9_-]+", course_id):
        raise ValueError(f"Invalid or unsafe course_id: {course_id!r}")

    consent_txt = fields.get("consent", "")
    if not re.search(r"-\s*\[x\]", consent_txt, flags=re.I):
        raise ValueError("Submission rejected: required consent checkbox is not checked (- [x])")

    chapter_mode = fields.get("chapter_mode", "").strip().lower()
    if chapter_mode not in {"existing", "new"}:
        raise ValueError(f"Invalid chapter_mode {chapter_mode!r}; expected 'existing' or 'new'")

    chapter_name = re.sub(r"\s+", " ", fields.get("chapter_name", "")).strip()
    if not chapter_name or ".." in chapter_name or "/" in chapter_name or "\\" in chapter_name:
        raise ValueError(f"Invalid chapter_name: {chapter_name!r}")

    note_title = re.sub(r"\s+", " ", fields.get("note_title", "")).strip()
    if not note_title or len(note_title) > 100:
        raise ValueError(f"Invalid note_title (must be 1-100 chars): {note_title!r}")

    tldr = re.sub(r"\s+", " ", fields.get("tldr", "")).strip()
    if not tldr or len(tldr) > 80:
        raise ValueError(f"Invalid tldr (must be 1-80 chars): len={len(tldr)}")

    author = re.sub(r"\s+", " ", fields.get("author", "")).strip() or "匿名同学"
    raw_body = fields.get("note_body", "")
    raw_attachments = fields.get("attachments", "")

    # Extract & pre-validate attachment URLs before downloading
    attachment_candidates = _extract_attachment_candidates(raw_attachments, raw_body)
    if len(attachment_candidates) > MAX_FILES:
        raise ValueError(f"Too many attachments ({len(attachment_candidates)} > max {MAX_FILES})")

    sanitized_body = sanitize_note_body(raw_body)
    prose_chars = _plain_prose_chars(sanitized_body)
    if not attachment_candidates and not (60 <= prose_chars <= 14000):
        raise ValueError(f"Note body length out of bounds (60-14000 prose chars when no attachments, got {prose_chars})")
    if attachment_candidates and prose_chars > 14000:
        raise ValueError(f"Note body exceeds max length (14000 prose chars, got {prose_chars})")

    courses_path = root / "courses.yaml"
    if not courses_path.is_file():
        raise ValueError(f"Missing courses.yaml at {courses_path}")
    courses_raw = courses_path.read_text(encoding="utf-8")
    courses_cfg = yaml.safe_load(courses_raw)
    courses_list = courses_cfg.get("courses", []) if isinstance(courses_cfg, dict) else []

    target_course: dict[str, Any] | None = None
    for c in courses_list:
        if str(c.get("id")) == course_id:
            target_course = c
            break
    if target_course is None:
        raise ValueError(f"Unknown course_id {course_id!r} (not found in courses.yaml)")

    syllabus = target_course.setdefault("syllabus", [])
    existing_chapters = {str(r.get("chapter", "")).strip() for r in syllabus if r.get("chapter")}
    if chapter_mode == "existing" and chapter_name not in existing_chapters:
        raise ValueError(f"Existing chapter {chapter_name!r} not found in course {course_id!r}")

    payload_sha256 = hashlib.sha256(
        json.dumps(
            {
                "course_id": course_id,
                "chapter_mode": chapter_mode,
                "chapter_name": chapter_name,
                "note_title": note_title,
                "tldr": tldr,
                "author": author,
                "note_body": raw_body,
                "attachments": raw_attachments,
            },
            sort_keys=True,
            ensure_ascii=False,
        ).encode("utf-8")
    ).hexdigest()

    ledger_path = root / ".github" / "note-ingest-ledger.json"
    ledger_existed = ledger_path.is_file()
    ledger_raw = ledger_path.read_text(encoding="utf-8") if ledger_existed else ""
    ledger_data: dict[str, Any] = json.loads(ledger_raw) if ledger_existed and ledger_raw.strip() else {"entries": {}}
    entries = ledger_data.setdefault("entries", {})

    if payload_sha256 in entries:
        existing_entry = entries[payload_sha256]
        existing_md = root / str(existing_entry.get("path", ""))
        if existing_md.is_file():
            print(f"[SKIP] Duplicate submission already ingested (sha256={payload_sha256[:12]})")
            return {"status": "skipped", "sha256": payload_sha256, "path": str(existing_md), "slug": existing_entry.get("slug")}

    slug = _make_ascii_slug(issue_number, course_id, chapter_name, note_title, raw_body + "\n" + raw_attachments)

    # Download & validate attachments strictly before writing anything
    dl_func = fetcher if fetcher is not None else _default_network_fetcher
    downloaded_files: list[tuple[str, str, bytes]] = []
    used_names: set[str] = set()
    total_bytes = 0

    for url, hint in attachment_candidates:
        if not _is_allowed_initial_url(url):
            raise ValueError(f"Disallowed initial attachment URL: {url}")
        # Pre-check extension if present in hint or URL path before download
        hint_ext = Path(hint).suffix.lower() if hint else ""
        url_ext = Path(unquote(posixpath.basename(urlsplit(url).path))).suffix.lower()
        for pre_ext in (hint_ext, url_ext):
            if pre_ext in BLOCKED_EXTENSIONS:
                raise ValueError(f"Blocked dangerous file extension {pre_ext!r} in {url}")

        res = dl_func(url)
        data, fname_hint, final_url = _unpack_fetcher_result(res, url, hint)
        if len(data) > MAX_FILE_BYTES:
            raise ValueError(f"Attachment exceeds max size of {MAX_FILE_BYTES} bytes ({len(data)} bytes): {url}")
        total_bytes += len(data)
        if total_bytes > MAX_TOTAL_BYTES:
            raise ValueError(f"Total attachment size exceeds {MAX_TOTAL_BYTES} bytes ({total_bytes} bytes)")

        safe_name, ext = _validate_filename_and_ext(fname_hint, final_url)
        if safe_name in used_names:
            stem = Path(safe_name).stem
            idx = 2
            while f"{stem}_{idx}{ext}" in used_names:
                idx += 1
            safe_name = f"{stem}_{idx}{ext}"
        used_names.add(safe_name)
        downloaded_files.append((safe_name, ext, data))

    attachments_meta = [
        {
            "name": name,
            "path": f"uploads/{course_id}/{slug}/{name}",
            "ext": ext,
            "size": len(data),
        }
        for name, ext, data in downloaded_files
    ]

    if attachments_meta and prose_chars < 60:
        bullet_lines = [f"- `{att['name']}`（{_format_size_human(int(att['size']))}）" for att in attachments_meta]
        intro = sanitized_body.strip()
        if intro:
            intro = re.sub(r"^##\s+笔记正文\s*", "", intro).strip()
        parts = ["## 资料说明", "", tldr]
        if intro:
            parts.extend(["", intro])
        parts.extend(["", "本篇投稿包含以下附件资料，请在下方「附件资料」区下载或在线预览：", "", *bullet_lines])
        sanitized_body = "\n".join(parts).strip()

    target_dir = (root / "content" / course_id).resolve()
    content_root = (root / "content").resolve()
    if content_root not in target_dir.parents and target_dir != content_root:
        raise ValueError(f"Unsafe content directory resolved: {target_dir}")
    target_md = target_dir / f"{slug}.md"

    upload_dir = (root / "uploads" / course_id / slug).resolve()
    uploads_root = (root / "uploads").resolve()
    if uploads_root not in upload_dir.parents:
        raise ValueError(f"Unsafe upload directory resolved: {upload_dir}")

    max_order = max((int(r.get("order", 0)) for r in syllabus), default=0)
    next_order = max_order + 1
    archetype = str(target_course.get("archetype") or "stem")

    frontmatter: dict[str, Any] = {
        "id": f"{course_id}/{slug}",
        "course_id": course_id,
        "slug": slug,
        "chapter": chapter_name,
        "order": next_order,
        "archetype": archetype,
        "quality": "contributed",
        "contributor": author,
        "title": note_title,
        "subtitle": "Contributed Study Note",
        "tldr": tldr,
        "prerequisites": [f"已了解「{target_course.get('name_zh', course_id)}」相关基础内容"],
        "outcomes": [
            f"理解「{note_title}」梳理的核心思路与注意事项",
            "结合课程主讲义交叉核对例题与边界条件",
        ],
        "exam_points": [],
        "practice": [],
        "glossary": [],
        "sources": [
            {
                "file": f"GitHub Issue #{issue_number}" if issue_number is not None else "GitHub Issue Submission",
                "pages": issue_url or "在线投稿",
                "note": f"由 {author} 投稿至「{chapter_name}」",
            }
        ],
    }
    if attachments_meta:
        frontmatter["attachments"] = attachments_meta

    yaml_str = yaml.safe_dump(frontmatter, allow_unicode=True, sort_keys=False, width=1000).strip()
    md_content = f"---\n{yaml_str}\n---\n\n{sanitized_body}\n"

    if dry_run:
        from ssg.build import validate_lecture_doc

        doc_errors = validate_lecture_doc(target_md, frontmatter, sanitized_body, {course_id}, check_attachment_files=False)
        if doc_errors:
            raise ValueError("Dry-run validation failed:\n" + "\n".join(doc_errors))
        print(f"[DRY-RUN OK] {course_id}/{slug} ({chapter_mode}: {chapter_name}, attachments={len(attachments_meta)})")
        return {"status": "dry-run", "sha256": payload_sha256, "slug": slug, "path": str(target_md), "attachments": attachments_meta}

    syllabus.append({"order": next_order, "chapter": chapter_name, "slug": slug, "title": note_title})
    target_course["chapters_count"] = len({str(r.get("chapter", "")).strip() for r in syllabus if r.get("chapter")})
    target_course["lectures_count"] = len(syllabus)

    entries[payload_sha256] = {
        "issue_number": issue_number,
        "id": f"{course_id}/{slug}",
        "slug": slug,
        "path": f"content/{course_id}/{slug}.md",
        "attachments": [att["path"] for att in attachments_meta],
    }

    target_dir.mkdir(parents=True, exist_ok=True)
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    md_existed = target_md.is_file()
    old_md_raw = target_md.read_text(encoding="utf-8") if md_existed else ""
    upload_existed = upload_dir.exists()

    try:
        if downloaded_files:
            upload_dir.mkdir(parents=True, exist_ok=True)
            for name, _ext, data in downloaded_files:
                (upload_dir / name).write_bytes(data)

        target_md.write_text(md_content, encoding="utf-8", newline="\n")
        courses_path.write_text(
            yaml.safe_dump(courses_cfg, allow_unicode=True, sort_keys=False, width=1000),
            encoding="utf-8",
            newline="\n",
        )
        ledger_path.write_text(
            json.dumps(ledger_data, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
            newline="\n",
        )
        _validate_build(root)
    except Exception:
        courses_path.write_text(courses_raw, encoding="utf-8", newline="\n")
        if md_existed:
            target_md.write_text(old_md_raw, encoding="utf-8", newline="\n")
        elif target_md.exists():
            target_md.unlink()
        if ledger_existed:
            ledger_path.write_text(ledger_raw, encoding="utf-8", newline="\n")
        elif ledger_path.exists():
            ledger_path.unlink()
        if not upload_existed and upload_dir.exists():
            shutil.rmtree(upload_dir, ignore_errors=True)
        raise

    print(f"[INGEST OK] {course_id}/{slug} -> {target_md} (attachments={len(attachments_meta)})")

    if not no_push and (root / ".git").exists():
        rel_files = [
            f"content/{course_id}/{slug}.md",
            "courses.yaml",
            ".github/note-ingest-ledger.json",
        ]
        if downloaded_files:
            rel_files.append(f"uploads/{course_id}/{slug}")
        subprocess.run(["git", "add", *rel_files], cwd=str(root), check=True)
        msg = f"feat(notes): ingest {course_id}/{slug}" + (f" (#{issue_number})" if issue_number is not None else "")
        subprocess.run(["git", "commit", "-m", msg], cwd=str(root), check=True)
        subprocess.run(["git", "push"], cwd=str(root), check=True)

    return {
        "status": "ingested",
        "sha256": payload_sha256,
        "slug": slug,
        "path": str(target_md),
        "attachments": attachments_meta,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Ingest an approved note submission issue into study-site-v2.")
    parser.add_argument("--event-path", type=Path, default=None, help="Path to GitHub event JSON payload.")
    parser.add_argument("--root", type=Path, default=V2_ROOT, help="Root directory of study-site-v2.")
    parser.add_argument("--dry-run", action="store_true", help="Validate without modifying files.")
    parser.add_argument("--no-push", action="store_true", help="Skip git commit and push after ingestion.")
    args = parser.parse_args(argv)

    event_path = args.event_path
    if event_path is None:
        env_path = os.environ.get("GITHUB_EVENT_PATH")
        if not env_path:
            print("[FAIL] --event-path or GITHUB_EVENT_PATH is required", file=sys.stderr)
            return 1
        event_path = Path(env_path)

    if not event_path.is_file():
        print(f"[FAIL] Event file not found: {event_path}", file=sys.stderr)
        return 1

    try:
        event_data = json.loads(event_path.read_text(encoding="utf-8"))
        ingest_event(event_data, root=args.root.resolve(), dry_run=args.dry_run, no_push=args.no_push)
    except Exception as exc:
        print(f"[FAIL] {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
