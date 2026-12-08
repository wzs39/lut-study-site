#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Decoupled v2 Moodle incremental sync reading courses.yaml directly.

No dependency on ../study-site/content/*.json. Supports:
- --dry-run (safe offline/CI preview writing incremental sync manifest JSON)
- --course-id (filter one or more course IDs)
- SHA-256 deduplication against local archives
- Strict privacy filtering (Submissions/, zishuo|004027128)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any
from urllib.parse import urljoin

import yaml

for _stream in (sys.stdout, sys.stderr):
    reconfigure = getattr(_stream, "reconfigure", None)
    if reconfigure is not None:
        try:
            reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError, OSError):
            pass

V2_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = V2_ROOT.parent
DEFAULT_COURSES_YAML = V2_ROOT / "courses.yaml"
DEFAULT_ARCHIVE_DIR = REPO_ROOT / "学习资料"
DEFAULT_OUTPUT_DIR = REPO_ROOT / "moodle_sync_out_v2"
DEFAULT_MANIFEST_PATH = DEFAULT_OUTPUT_DIR / "moodle-sync-manifest.json"

PRIVATE_SUBMISSIONS_RE = re.compile(r"(?:^|/)submissions(?:/|$)", re.IGNORECASE)
PRIVATE_IDENTITY_RE = re.compile(r"zishuo|004027128", re.IGNORECASE)


def sha256_bytes(payload: bytes) -> str:
    """Compute SHA-256 hex digest of raw bytes."""
    return hashlib.sha256(payload).hexdigest()


def is_private_member(member_path: str) -> bool:
    """Exclude personal submissions and identity-bearing paths case-insensitively."""
    normalized = (member_path or "").replace("\\", "/").strip()
    if not normalized:
        return False
    return bool(PRIVATE_SUBMISSIONS_RE.search(normalized) or PRIVATE_IDENTITY_RE.search(normalized))


def safe_parts(name: str) -> list[str]:
    """Sanitize archive member relative path and reject traversal."""
    normalized = name.replace("\\", "/")
    path = PurePosixPath(normalized)
    if path.is_absolute() or ".." in path.parts:
        raise ValueError(f"Unsafe archive path: {name!r}")
    table = str.maketrans({c: "_" for c in ':*?"<>|'})
    return [part.translate(table).rstrip(" .") for part in path.parts if part not in ("", ".")]


def load_courses_from_yaml(
    courses_path: Path = DEFAULT_COURSES_YAML,
    course_ids: list[str] | None = None,
) -> list[dict[str, Any]]:
    """Read courses exclusively from courses.yaml and optionally filter by course IDs."""
    raw = yaml.safe_load(courses_path.read_text(encoding="utf-8"))
    courses = raw.get("courses", []) if isinstance(raw, dict) else []
    if not courses:
        raise ValueError(f"{courses_path}: no courses defined")

    by_id = {str(c["id"]): c for c in courses if isinstance(c, dict) and "id" in c}
    if course_ids:
        selected: list[dict[str, Any]] = []
        for cid in course_ids:
            cid_str = str(cid).strip()
            if cid_str not in by_id:
                raise ValueError(f"Unknown course ID {cid_str!r} in {courses_path}")
            selected.append(by_id[cid_str])
        return selected
    return sorted(by_id.values(), key=lambda c: int(c.get("order", 999)))


def find_local_archive_dir(course: dict[str, Any], archive_root: Path) -> Path | None:
    """Locate local course archive directory under archive_root using id or course code."""
    if not archive_root.is_dir():
        return None
    cid = str(course["id"]).strip()
    code = str(course.get("code", "")).strip()
    matches = [
        p
        for p in sorted(archive_root.iterdir())
        if p.is_dir() and ((code and code.lower() in p.name.lower()) or cid in p.name)
    ]
    return matches[0] if len(matches) == 1 else None


def collect_local_hashes(
    course: dict[str, Any],
    archive_root: Path,
    output_dir: Path,
) -> tuple[set[str], int, int]:
    """Collect SHA-256 digests from local archive and prior output directory, skipping private paths."""
    hashes: set[str] = set()
    scanned = 0
    filtered_private = 0
    cid = str(course["id"]).strip()

    dirs_to_scan: list[Path] = []
    local_dir = find_local_archive_dir(course, archive_root)
    if local_dir is not None:
        dirs_to_scan.append(local_dir)
    synced_dir = output_dir / "materials" / cid
    if synced_dir.is_dir():
        dirs_to_scan.append(synced_dir)

    for base in dirs_to_scan:
        for path in sorted(base.rglob("*")):
            if not path.is_file():
                continue
            rel = path.relative_to(base).as_posix()
            if is_private_member(rel):
                filtered_private += 1
                continue
            hashes.add(sha256_bytes(path.read_bytes()))
            scanned += 1
    return hashes, scanned, filtered_private


def process_archive_zip(
    zip_path: Path,
    course: dict[str, Any],
    known_hashes: set[str],
    output_dir: Path,
    *,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Process a downloaded or local ZIP archive with privacy filtering and SHA-256 deduplication."""
    cid = str(course["id"]).strip()
    new_or_changed: list[dict[str, Any]] = []
    unchanged = 0
    filtered_private = 0

    with zipfile.ZipFile(zip_path) as bundle:
        for item in bundle.infolist():
            if item.is_dir():
                continue
            if is_private_member(item.filename):
                filtered_private += 1
                continue
            parts = safe_parts(item.filename)
            if not parts:
                continue
            payload = bundle.read(item)
            digest = sha256_bytes(payload)
            if digest in known_hashes:
                unchanged += 1
                continue
            destination = (output_dir / "materials" / cid).joinpath(*parts)
            if not dry_run:
                if destination.exists():
                    if sha256_bytes(destination.read_bytes()) != digest:
                        raise RuntimeError(f"Conflicting incremental destination: {destination}")
                else:
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    destination.write_bytes(payload)
            known_hashes.add(digest)
            new_or_changed.append(
                {
                    "archive_member": item.filename,
                    "path": destination.as_posix(),
                    "bytes": len(payload),
                    "sha256": digest,
                }
            )

    return {
        "course_id": cid,
        "code": str(course.get("code", "")),
        "school": str(course.get("school", "")),
        "term": str(course.get("term", "")),
        "dry_run": dry_run,
        "archive_bytes": zip_path.stat().st_size,
        "unchanged_files": unchanged,
        "filtered_private_files": filtered_private,
        "new_or_changed": new_or_changed,
    }


def _download_course_zip(client: Any, host: str, cid: str, archive_path: Path) -> list[str]:
    """Download course teaching materials archive via Moodle downloadcenter."""
    from bs4 import BeautifulSoup

    response = client.get(f"{host}/local/downloadcenter/index.php?courseid={cid}", timeout=60)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    form = soup.select_one('form[action*="downloadcenter"]')
    if form is None:
        raise RuntimeError(f"Download center form missing for course {cid}")

    fields: dict[str, str] = {}
    selected: list[str] = []
    for item in form.select("input[name]"):
        name = item["name"]
        kind = item.get("type", "").lower()
        if kind == "hidden":
            fields[name] = item.get("value", "")
        elif kind == "checkbox" and name.startswith(("item_topic_", "item_resource_", "item_page_")):
            fields[name] = item.get("value", "1")
            selected.append(name)

    fields["submitbutton"] = "Create ZIP archive"
    target = urljoin(response.url, form.get("action", ""))
    if not target.startswith(host + "/"):
        raise RuntimeError("Refusing to send session form fields to an external host")

    archive_path.parent.mkdir(parents=True, exist_ok=True)
    with client.post(target, data=fields, timeout=(30, 420), stream=True) as result:
        result.raise_for_status()
        content_type = result.headers.get("Content-Type", "").lower()
        if "zip" not in content_type and "octet-stream" not in content_type:
            raise RuntimeError(f"Expected ZIP response for {cid}, got {content_type!r}")
        with archive_path.open("wb") as stream:
            for chunk in result.iter_content(131072):
                stream.write(chunk)
    return selected


def run_sync(
    *,
    courses_path: Path = DEFAULT_COURSES_YAML,
    course_ids: list[str] | None = None,
    archive_dir: Path = DEFAULT_ARCHIVE_DIR,
    output_dir: Path = DEFAULT_OUTPUT_DIR,
    manifest_out: Path = DEFAULT_MANIFEST_PATH,
    zip_dir: Path | None = None,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Run incremental Moodle sync (or dry-run / offline ZIP verification) and emit manifest JSON."""
    courses = load_courses_from_yaml(courses_path, course_ids)
    client: Any = None
    common_host = ""

    if not dry_run and zip_dir is None:
        if str(REPO_ROOT) not in sys.path:
            sys.path.insert(0, str(REPO_ROOT))
        import moodle_refresh as common

        client = common.authenticated_session()
        common_host = common.HOST

    course_reports: list[dict[str, Any]] = []
    for course in courses:
        cid = str(course["id"]).strip()
        known_hashes, scanned_local, skipped_local_private = collect_local_hashes(course, archive_dir, output_dir)

        candidate_zip = (zip_dir / f"{cid}-materials.zip") if zip_dir is not None else None
        if candidate_zip is not None and candidate_zip.is_file():
            report = process_archive_zip(candidate_zip, course, known_hashes, output_dir, dry_run=dry_run)
            report["local_archive_files"] = scanned_local
            report["filtered_private_files"] += skipped_local_private
            report["status"] = "dry_run_zip" if dry_run else "synced_zip"
        elif dry_run:
            report = {
                "course_id": cid,
                "code": str(course.get("code", "")),
                "school": str(course.get("school", "")),
                "term": str(course.get("term", "")),
                "dry_run": True,
                "status": "dry_run",
                "local_archive_files": scanned_local,
                "known_sha256_count": len(known_hashes),
                "filtered_private_files": skipped_local_private,
                "unchanged_files": scanned_local,
                "new_or_changed": [],
            }
        else:
            assert client is not None
            archive_path = output_dir / f"{cid}-materials.zip"
            selected = _download_course_zip(client, common_host, cid, archive_path)
            report = process_archive_zip(archive_path, course, known_hashes, output_dir, dry_run=False)
            report["local_archive_files"] = scanned_local
            report["filtered_private_files"] += skipped_local_private
            report["selected_teaching_items"] = selected
            report["status"] = "synced_live"

        course_reports.append(report)

    manifest = {
        "version": 2,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "dry_run": dry_run,
        "courses_yaml": courses_path.as_posix(),
        "course_count": len(course_reports),
        "total_new_or_changed": sum(len(r["new_or_changed"]) for r in course_reports),
        "total_filtered_private": sum(int(r.get("filtered_private_files", 0)) for r in course_reports),
        "courses": course_reports,
    }
    manifest_out.parent.mkdir(parents=True, exist_ok=True)
    manifest_out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Decoupled v2 Moodle incremental sync using courses.yaml.")
    parser.add_argument("--dry-run", action="store_true", help="Plan sync without downloading from Moodle.")
    parser.add_argument("--course-id", action="append", dest="course_ids", help="Limit sync to one or more course IDs.")
    parser.add_argument("--courses", type=Path, default=DEFAULT_COURSES_YAML, help="Path to courses.yaml.")
    parser.add_argument("--archive-dir", type=Path, default=DEFAULT_ARCHIVE_DIR, help="Local archive root directory.")
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR, help="Output directory for synced files.")
    parser.add_argument("--zip-dir", type=Path, default=None, help="Optional directory containing <cid>-materials.zip.")
    parser.add_argument(
        "--manifest-out",
        type=Path,
        default=DEFAULT_MANIFEST_PATH,
        help="Path to write incremental sync manifest JSON.",
    )
    args = parser.parse_args(argv)

    manifest = run_sync(
        courses_path=args.courses,
        course_ids=args.course_ids,
        archive_dir=args.archive_dir,
        output_dir=args.output_dir,
        manifest_out=args.manifest_out,
        zip_dir=args.zip_dir,
        dry_run=args.dry_run,
    )
    print(
        f"[MOODLE SYNC V2] courses={manifest['course_count']} dry_run={manifest['dry_run']} "
        f"new_or_changed={manifest['total_new_or_changed']} "
        f"filtered_private={manifest['total_filtered_private']} "
        f"manifest={args.manifest_out.as_posix()}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
