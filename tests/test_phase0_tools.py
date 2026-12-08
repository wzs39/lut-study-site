#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests for Phase 0 CLI tools: courseware_index_v2.py, new_course.py, moodle_sync_v2.py."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest
import yaml

V2_ROOT = Path(__file__).resolve().parents[1]
if str(V2_ROOT) not in sys.path:
    sys.path.insert(0, str(V2_ROOT))

from tools import courseware_index_v2, moodle_sync_v2, new_course  # noqa: E402


def test_courseware_index_v2_validate_cli_and_privacy(tmp_path: Path) -> None:
    proc = subprocess.run(
        [sys.executable, "-X", "utf8", str(V2_ROOT / "tools" / "courseware_index_v2.py"), "--validate"],
        cwd=str(V2_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    assert proc.returncode == 0, f"courseware_index_v2 --validate failed:\n{proc.stdout}\n{proc.stderr}"
    assert "802 files" in proc.stdout
    assert "0 private paths" in proc.stdout

    errors, data = courseware_index_v2.validate_v2_index()
    assert errors == []
    assert data is not None
    assert data["version"] == 2
    assert data["totalFiles"] == 802
    assert len(data["byCourse"]) == 15

    # Ensure validator catches leaked private paths
    bad_index = tmp_path / "bad-courseware-index.json"
    tampered = json.loads(json.dumps(data))
    first_cid = next(iter(tampered["byCourse"]))
    tampered["byCourse"][first_cid].append(
        {
            "id": "leak-1",
            "rel": "Submissions/zishuo_004027128/hw1.pdf",
            "name": "hw1.pdf",
            "ext": ".pdf",
            "cat": "submissions",
            "size": 123,
            "lectures": [],
        }
    )
    tampered["totalFiles"] += 1
    tampered["totalBytes"] += 123
    bad_index.write_text(json.dumps(tampered, ensure_ascii=False), encoding="utf-8")

    bad_errors, _ = courseware_index_v2.validate_v2_index(bad_index)
    assert any("Private path leaked" in err for err in bad_errors)


def test_new_course_on_temp_copy_passes_build_check(tmp_path: Path) -> None:
    site_root = tmp_path / "site"
    site_root.mkdir(parents=True, exist_ok=True)
    for folder in ("ssg", "templates", "src", "data"):
        shutil.copytree(V2_ROOT / folder, site_root / folder)

    (site_root / "content").mkdir(parents=True, exist_ok=True)
    shutil.copytree(V2_ROOT / "content" / "86", site_root / "content" / "86")

    raw_courses = yaml.safe_load((V2_ROOT / "courses.yaml").read_text(encoding="utf-8"))
    course_86 = [c for c in raw_courses["courses"] if str(c["id"]) == "86"]
    assert len(course_86) == 1
    (site_root / "courses.yaml").write_text(
        yaml.safe_dump({"courses": course_86}, allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )

    proc = subprocess.run(
        [
            sys.executable,
            "-X",
            "utf8",
            str(V2_ROOT / "tools" / "new_course.py"),
            "--id",
            "99001",
            "--code",
            "CT60A9901",
            "--name-zh",
            "分布式系统基础",
            "--name-en",
            "Distributed Systems Basics",
            "--category",
            "stem-cs",
            "--archetype",
            "stem",
            "--term",
            "2025-2026",
            "--school",
            "LUT",
            "--summary",
            "共识协议、复制状态机与分布式存储基础",
            "--status",
            "active",
            "--root",
            str(site_root),
        ],
        cwd=str(site_root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    assert proc.returncode == 0, f"new_course.py failed:\n{proc.stdout}\n{proc.stderr}"
    assert "[NEW COURSE]" in proc.stdout

    starter_md = site_root / "content" / "99001" / "l01-overview.md"
    assert starter_md.is_file()
    updated_courses = yaml.safe_load((site_root / "courses.yaml").read_text(encoding="utf-8"))
    ids = {str(c["id"]) for c in updated_courses["courses"]}
    assert ids == {"86", "99001"}

    # Duplicate course ID must be rejected
    with pytest.raises(ValueError, match="already exists"):
        new_course.create_course(
            course_id="99001",
            code="CT60A9901",
            name_zh="重复课程",
            name_en="Duplicate Course",
            category="stem-cs",
            archetype="stem",
            summary="Should fail",
            root=site_root,
        )

    build_proc = subprocess.run(
        [sys.executable, "-X", "utf8", str(site_root / "ssg" / "build.py"), "--check"],
        cwd=str(site_root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    assert build_proc.returncode == 0, f"build.py --check failed after new_course:\n{build_proc.stdout}\n{build_proc.stderr}"
    assert "[CHECK OK]" in build_proc.stdout
    assert (site_root / "dist" / "c" / "99001" / "index.html").is_file()
    assert (site_root / "dist" / "c" / "99001" / "l01-overview.html").is_file()
    assert (site_root / "dist" / "assets" / "shards" / "course-99001.json").is_file()


def test_moodle_sync_v2_dry_run_and_privacy_filter(tmp_path: Path) -> None:
    manifest_out = tmp_path / "moodle-sync-manifest.json"
    proc = subprocess.run(
        [
            sys.executable,
            "-X",
            "utf8",
            str(V2_ROOT / "tools" / "moodle_sync_v2.py"),
            "--dry-run",
            "--manifest-out",
            str(manifest_out),
        ],
        cwd=str(V2_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    assert proc.returncode == 0, f"moodle_sync_v2.py --dry-run failed:\n{proc.stdout}\n{proc.stderr}"
    assert "[MOODLE SYNC V2]" in proc.stdout
    assert "dry_run=True" in proc.stdout

    manifest = json.loads(manifest_out.read_text(encoding="utf-8"))
    assert manifest["version"] == 2
    assert manifest["dry_run"] is True
    assert manifest["course_count"] == 15

    # Offline ZIP + local archive test confirming private paths are filtered and identical SHA-256 is deduped
    courses_yaml = tmp_path / "courses.yaml"
    courses_yaml.write_text(
        yaml.safe_dump(
            {
                "courses": [
                    {
                        "id": "86",
                        "code": "COMP101",
                        "order": 1,
                        "category": "stem-cs",
                        "archetype": "stem",
                        "name_zh": "计算机导论",
                        "name_en": "Intro CS",
                        "summary": "Test",
                        "term": "2025-2026",
                        "school": "HEBUT",
                        "status": "active",
                    }
                ]
            },
            allow_unicode=True,
            sort_keys=False,
        ),
        encoding="utf-8",
    )

    archive_dir = tmp_path / "archive"
    local_course_dir = archive_dir / "86_COMP101"
    local_course_dir.mkdir(parents=True)
    (local_course_dir / "existing.pdf").write_bytes(b"%PDF-1.4\nexisting\n")
    (local_course_dir / "Submissions").mkdir()
    (local_course_dir / "Submissions" / "004027128_zishuo_hw.pdf").write_bytes(b"private")

    zip_dir = tmp_path / "zips"
    zip_dir.mkdir()
    zip_path = zip_dir / "86-materials.zip"
    with zipfile.ZipFile(zip_path, "w") as zf:
        zf.writestr("existing.pdf", b"%PDF-1.4\nexisting\n")
        zf.writestr("week03/new_slides.pdf", b"%PDF-1.4\nnew slides\n")
        zf.writestr("Submissions/zishuo_004027128/assignment1.pdf", b"secret")
        zf.writestr("notes/004027128_draft.txt", b"secret2")

    zip_manifest = tmp_path / "zip-manifest.json"
    out_dir = tmp_path / "out"
    res = moodle_sync_v2.run_sync(
        courses_path=courses_yaml,
        course_ids=["86"],
        archive_dir=archive_dir,
        output_dir=out_dir,
        manifest_out=zip_manifest,
        zip_dir=zip_dir,
        dry_run=True,
    )
    assert res["total_new_or_changed"] == 1
    assert res["total_filtered_private"] >= 3
    report = res["courses"][0]
    assert report["unchanged_files"] == 1
    assert [item["archive_member"] for item in report["new_or_changed"]] == ["week03/new_slides.pdf"]
    assert not out_dir.exists()
