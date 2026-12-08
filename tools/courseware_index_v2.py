#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Port and validate the v2 R2 courseware index (data/courseware-index.json)."""

from __future__ import annotations

import argparse
import json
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
DEFAULT_V1_INDEX_JS = V2_ROOT.parent / "study-site" / "data" / "courseware-index.js"
DEFAULT_V2_INDEX_JSON = V2_ROOT / "data" / "courseware-index.json"
DEFAULT_COURSES_YAML = V2_ROOT / "courses.yaml"
COURSEWARE_BASE_URL = "https://pub-38a7790f275347929341e0a0a8d5f151.r2.dev/courseware"

PRIVATE_IDENTITY_RE = re.compile(r"zishuo|004027128", re.IGNORECASE)
PRIVATE_SUBMISSIONS_RE = re.compile(r"(?:^|/)submissions(?:/|$)", re.IGNORECASE)
REQUIRED_ENTRY_KEYS = ("id", "rel", "name", "ext", "cat", "size", "lectures")


def is_private_path(value: str) -> bool:
    """Return True when a path or filename contains excluded submission or PII markers."""
    normalized = (value or "").replace("\\", "/").strip()
    if not normalized:
        return False
    if PRIVATE_SUBMISSIONS_RE.search(normalized):
        return True
    if PRIVATE_IDENTITY_RE.search(normalized):
        return True
    return False


def load_valid_course_ids(courses_path: Path = DEFAULT_COURSES_YAML) -> set[str]:
    """Load valid course IDs from courses.yaml."""
    raw = yaml.safe_load(courses_path.read_text(encoding="utf-8"))
    courses = raw.get("courses", []) if isinstance(raw, dict) else []
    return {str(c["id"]) for c in courses if isinstance(c, dict) and "id" in c}


def parse_v1_courseware_js(v1_path: Path = DEFAULT_V1_INDEX_JS) -> dict[str, Any]:
    """Read v1 courseware-index.js (read-only) and parse the JSON payload."""
    text = v1_path.read_text(encoding="utf-8").strip()
    prefix = "window.LUT_COURSEWARE_INDEX="
    if prefix in text:
        payload = text.split(prefix, 1)[1].strip()
    elif "=" in text:
        payload = text.split("=", 1)[1].strip()
    else:
        raise ValueError(f"{v1_path}: missing window.LUT_COURSEWARE_INDEX= assignment")
    if payload.endswith(";"):
        payload = payload[:-1].strip()
    data = json.loads(payload)
    if not isinstance(data, dict) or not isinstance(data.get("files"), list):
        raise ValueError(f"{v1_path}: invalid courseware index structure")
    return data


def build_v2_index_from_v1(
    v1_path: Path = DEFAULT_V1_INDEX_JS,
    courses_path: Path = DEFAULT_COURSES_YAML,
) -> tuple[dict[str, Any], int]:
    """Transform v1 courseware index into privacy-filtered v2 schema grouped by course."""
    v1_data = parse_v1_courseware_js(v1_path)
    valid_cids = load_valid_course_ids(courses_path)
    by_course: dict[str, list[dict[str, Any]]] = {cid: [] for cid in sorted(valid_cids, key=lambda x: (len(x), x))}
    excluded_count = 0

    for item in v1_data.get("files", []):
        if not isinstance(item, dict):
            continue
        cid = str(item.get("cid", "")).strip()
        file_id = str(item.get("id", "")).strip()
        rel = str(item.get("rel", "")).strip()
        name = str(item.get("name", "")).strip()
        if any(is_private_path(val) for val in (file_id, rel, name)):
            excluded_count += 1
            continue
        if cid not in valid_cids:
            continue
        lectures = item.get("lectures", [])
        if not isinstance(lectures, list):
            lectures = []
        clean_lectures = [
            {"slug": str(lec.get("slug", "")), "title": str(lec.get("title", ""))}
            for lec in lectures
            if isinstance(lec, dict) and lec.get("slug")
        ]
        by_course.setdefault(cid, []).append(
            {
                "id": file_id,
                "rel": rel,
                "name": name,
                "ext": str(item.get("ext", "")).lower(),
                "cat": str(item.get("cat", "")),
                "size": int(item.get("size", 0)),
                "lectures": clean_lectures,
            }
        )

    # Remove courses with zero entries only if not present? Keep all 15 valid courses or non-empty.
    # Actually keeping empty list for courses with 0 files is safe, or only keeping courses with files.
    # Let's check: all 15 courses have files in v1! Keeping sorted keys preserves deterministic output.
    total_files = sum(len(entries) for entries in by_course.values())
    total_bytes = sum(int(entry["size"]) for entries in by_course.values() for entry in entries)

    v2_data = {
        "version": 2,
        "baseUrl": COURSEWARE_BASE_URL,
        "totalFiles": total_files,
        "totalBytes": total_bytes,
        "byCourse": by_course,
    }
    return v2_data, excluded_count


def validate_v2_index(
    index_path: Path = DEFAULT_V2_INDEX_JSON,
    courses_path: Path = DEFAULT_COURSES_YAML,
) -> tuple[list[str], dict[str, Any] | None]:
    """Validate data/courseware-index.json for UTF-8, schema, valid course IDs, and zero private paths."""
    errors: list[str] = []
    if not index_path.is_file():
        return [f"Missing courseware index file: {index_path}"], None

    try:
        raw_text = index_path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        return [f"{index_path}: not valid UTF-8 ({exc})"], None

    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        return [f"{index_path}: invalid JSON ({exc})"], None

    if not isinstance(data, dict):
        return [f"{index_path}: root must be a JSON object"], None

    if data.get("version") != 2:
        errors.append(f"Expected version == 2, got {data.get('version')!r}")
    if data.get("baseUrl") != COURSEWARE_BASE_URL:
        errors.append(f"Expected baseUrl == {COURSEWARE_BASE_URL!r}, got {data.get('baseUrl')!r}")

    by_course = data.get("byCourse")
    if not isinstance(by_course, dict):
        errors.append("byCourse must be a JSON object")
        return errors, data

    valid_cids = load_valid_course_ids(courses_path)
    computed_files = 0
    computed_bytes = 0

    for cid, entries in by_course.items():
        if cid not in valid_cids:
            errors.append(f"Unknown course ID in byCourse: {cid!r}")
        if not isinstance(entries, list):
            errors.append(f"byCourse[{cid!r}] must be a list")
            continue
        for idx, entry in enumerate(entries):
            if not isinstance(entry, dict):
                errors.append(f"byCourse[{cid!r}][{idx}] must be an object")
                continue
            for key in REQUIRED_ENTRY_KEYS:
                if key not in entry:
                    errors.append(f"byCourse[{cid!r}][{idx}] missing required key {key!r}")
            for path_key in ("id", "rel", "name"):
                val = str(entry.get(path_key, ""))
                if is_private_path(val):
                    errors.append(f"Private path leaked in byCourse[{cid!r}][{idx}].{path_key}: {val!r}")
                if ".." in val.replace("\\", "/").split("/"):
                    errors.append(f"Path traversal in byCourse[{cid!r}][{idx}].{path_key}: {val!r}")
            size = entry.get("size")
            if not isinstance(size, int) or isinstance(size, bool) or size < 0:
                errors.append(f"byCourse[{cid!r}][{idx}].size must be a non-negative integer")
            else:
                computed_bytes += size
            if not isinstance(entry.get("lectures"), list):
                errors.append(f"byCourse[{cid!r}][{idx}].lectures must be a list")
            computed_files += 1

    if data.get("totalFiles") != computed_files:
        errors.append(f"totalFiles mismatch: header={data.get('totalFiles')!r}, actual={computed_files}")
    if data.get("totalBytes") != computed_bytes:
        errors.append(f"totalBytes mismatch: header={data.get('totalBytes')!r}, actual={computed_bytes}")

    return errors, data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build and validate study-site-v2 R2 courseware index.")
    parser.add_argument("--rebuild-from-v1", action="store_true", help="Rebuild data/courseware-index.json from v1 JS.")
    parser.add_argument("--validate", action="store_true", help="Validate data/courseware-index.json.")
    parser.add_argument("--v1-path", type=Path, default=DEFAULT_V1_INDEX_JS, help="Path to v1 courseware-index.js.")
    parser.add_argument("--output", type=Path, default=DEFAULT_V2_INDEX_JSON, help="Path to v2 courseware-index.json.")
    parser.add_argument("--courses", type=Path, default=DEFAULT_COURSES_YAML, help="Path to courses.yaml.")
    args = parser.parse_args(argv)

    if not args.rebuild_from_v1 and not args.validate:
        args.validate = True

    if args.rebuild_from_v1:
        v2_data, excluded = build_v2_index_from_v1(args.v1_path, args.courses)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(v2_data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(
            f"[REBUILT] {args.output.as_posix()} | {v2_data['totalFiles']} files | "
            f"{v2_data['totalBytes']} bytes | excluded_private={excluded}"
        )

    if args.validate:
        errors, data = validate_v2_index(args.output, args.courses)
        if errors:
            for err in errors:
                print(f"[ERROR] {err}", file=sys.stderr)
            return 1
        assert data is not None
        courses_count = len(data["byCourse"])
        print(
            f"[COURSEWARE OK] {data['totalFiles']} files | {data['totalBytes']} bytes | "
            f"{courses_count} courses | 0 private paths"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
