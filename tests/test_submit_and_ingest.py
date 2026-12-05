#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Isolated tests for student note submission ingestion (tools/ingest_note_issue.py)."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest
import yaml

V2_ROOT = Path(__file__).resolve().parents[1]
if str(V2_ROOT) not in sys.path:
    sys.path.insert(0, str(V2_ROOT))

from tools import ingest_note_issue as ingest  # noqa: E402


def _make_issue_body(
    *,
    course_id: str = "86",
    chapter_mode: str = "existing",
    chapter_name: str = "第 2 章 数制与数据表示",
    note_title: str = "补码加减法溢出速判技巧",
    tldr: str = "用最高位进位与符号位进位异或判断补码加减法是否溢出。",
    author: str = "测试同学",
    note_body: str | None = None,
    attachments: str = "",
    consent: str = "- [x] 我确认此笔记为原创或课堂整理，不含侵权/敏感信息，并同意公开发布到课程复习站点。",
) -> str:
    if note_body is None:
        note_body = (
            "## 核心结论\n\n"
            "在二进制补码运算中，判断加减法是否产生溢出，可以通过比较符号位产生的进位与最高有效数值位产生的进位是否一致来完成。"
            "如果两者不相等则发生溢出，相等则结果处于可表示范围内。\n\n"
            "## 常见误区\n\n"
            "- 仅看到最高位有进位就误判为溢出，实际上无符号数与有符号数判据不同。\n"
            "- 减法需要先取补码转化为加法，再统一套用判别规则。\n"
        )
    parts = [
        f"### 课程 ID\n\n{course_id}",
        f"### 章节模式\n\n{chapter_mode}",
        f"### 章节名称\n\n{chapter_name}",
        f"### 笔记标题\n\n{note_title}",
        f"### 一句话摘要 (TL;DR)\n\n{tldr}",
        f"### 署名（可选）\n\n{author}",
        f"### 笔记正文（Markdown）\n\n{note_body}",
    ]
    if attachments:
        parts.append(f"### 文件附件\n\n{attachments}")
    parts.append(f"### 发布确认\n\n{consent}")
    return "\n\n".join(parts)


def _write_event(tmp_path: Path, body: str, issue_number: int = 101) -> Path:
    event_path = tmp_path / f"issue-{issue_number}.json"
    payload = {
        "issue": {
            "number": issue_number,
            "html_url": f"https://github.com/wzs39/lut-study-site/issues/{issue_number}",
            "body": body,
        }
    }
    event_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return event_path


@pytest.fixture()
def isolated_site(tmp_path: Path) -> Path:
    """Create an isolated copy of study-site-v2 scoped to course 86 for fast build checks."""
    site_root = tmp_path / "site"
    site_root.mkdir(parents=True, exist_ok=True)

    for folder in ("ssg", "templates", "src"):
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
    return site_root


def _load_course_86(site_root: Path) -> dict[str, Any]:
    data = yaml.safe_load((site_root / "courses.yaml").read_text(encoding="utf-8"))
    return data["courses"][0]


def test_ingest_existing_chapter_renders_contrib_badge(isolated_site: Path, tmp_path: Path) -> None:
    before_course = _load_course_86(isolated_site)
    before_chapters = before_course["chapters_count"]
    before_lectures = before_course["lectures_count"]

    event_path = _write_event(
        tmp_path,
        _make_issue_body(
            chapter_mode="existing",
            chapter_name="第 2 章 数制与数据表示",
            author="林同学",
        ),
        issue_number=201,
    )
    rc = ingest.main(
        ["--event-path", str(event_path), "--root", str(isolated_site), "--no-push"]
    )
    assert rc == 0

    after_course = _load_course_86(isolated_site)
    assert after_course["chapters_count"] == before_chapters
    assert after_course["lectures_count"] == before_lectures + 1

    new_entry = after_course["syllabus"][-1]
    assert new_entry["chapter"] == "第 2 章 数制与数据表示"
    md_path = isolated_site / "content" / "86" / f"{new_entry['slug']}.md"
    assert md_path.exists()
    md_text = md_path.read_text(encoding="utf-8")
    assert "quality: contributed" in md_text
    assert "contributor: 林同学" in md_text

    html_path = isolated_site / "dist" / "c" / "86" / f"{new_entry['slug']}.html"
    assert html_path.exists()
    html_text = html_path.read_text(encoding="utf-8")
    assert "contrib-badge" in html_text
    assert "同学投稿 · 林同学" in html_text


def test_ingest_new_chapter_updates_counts_and_passes_build_check(
    isolated_site: Path, tmp_path: Path
) -> None:
    before_course = _load_course_86(isolated_site)
    before_chapters = before_course["chapters_count"]
    before_lectures = before_course["lectures_count"]

    event_path = _write_event(
        tmp_path,
        _make_issue_body(
            chapter_mode="new",
            chapter_name="第 10 章 补充真题与高阶练习",
            note_title="进制转换易错真题汇总",
            author="_No response_",
        ),
        issue_number=202,
    )
    event_data = json.loads(event_path.read_text(encoding="utf-8"))
    result = ingest.ingest_event(event_data, root=isolated_site, no_push=True)
    assert result["status"] == "ingested"

    after_course = _load_course_86(isolated_site)
    assert after_course["chapters_count"] == before_chapters + 1
    assert after_course["lectures_count"] == before_lectures + 1
    assert after_course["syllabus"][-1]["chapter"] == "第 10 章 补充真题与高阶练习"

    check_proc = subprocess.run(
        [sys.executable, "-X", "utf8", str(isolated_site / "ssg" / "build.py"), "--check"],
        cwd=isolated_site,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    assert check_proc.returncode == 0, check_proc.stdout + "\n" + check_proc.stderr

    course_index_html = (isolated_site / "dist" / "c" / "86" / "index.html").read_text(
        encoding="utf-8"
    )
    assert "第 10 章 补充真题与高阶练习" in course_index_html
    assert "同学投稿 · 匿名同学" in course_index_html


@pytest.mark.parametrize("bad_course_id", ["../evil", "86/../../etc", "99999", ""])
def test_ingest_rejects_path_traversal_and_unknown_course(
    isolated_site: Path, tmp_path: Path, bad_course_id: str
) -> None:
    before_yaml = (isolated_site / "courses.yaml").read_text(encoding="utf-8")
    before_files = sorted(p.name for p in (isolated_site / "content" / "86").glob("*.md"))

    event_path = _write_event(
        tmp_path,
        _make_issue_body(course_id=bad_course_id),
        issue_number=203,
    )
    rc = ingest.main(
        ["--event-path", str(event_path), "--root", str(isolated_site), "--no-push"]
    )
    assert rc == 1
    assert (isolated_site / "courses.yaml").read_text(encoding="utf-8") == before_yaml
    assert sorted(p.name for p in (isolated_site / "content" / "86").glob("*.md")) == before_files


def test_ingest_rejects_missing_consent(isolated_site: Path, tmp_path: Path) -> None:
    before_yaml = (isolated_site / "courses.yaml").read_text(encoding="utf-8")
    event_path = _write_event(
        tmp_path,
        _make_issue_body(consent="- [ ] 我尚未勾选发布确认"),
        issue_number=204,
    )
    rc = ingest.main(
        ["--event-path", str(event_path), "--root", str(isolated_site), "--no-push"]
    )
    assert rc == 1
    assert (isolated_site / "courses.yaml").read_text(encoding="utf-8") == before_yaml


def test_ingest_sanitizes_xss_payload_before_write_and_build(
    isolated_site: Path, tmp_path: Path
) -> None:
    sanitized_md_link = ingest.sanitize_note_body(
        "补充说明段落，至少需要超过六十个字符才能通过严格正文长度校验规则的限制要求，请保留完整描述。\n\n[链接](javascript:alert(2))"
    )
    assert "javascript:" not in sanitized_md_link.lower()

    xss_body = (
        "# 顶部一级标题将被降级\n\n"
        "这是合法的课程复习说明文本，解释了 IEEE 754 单精度浮点数由符号位、指数位和尾数位三部分组成，"
        "并且偏置常数 127 用于统一表示正负指数范围。\n\n"
        "<script>alert('xss')</script>\n\n"
        '<iframe src="https://evil.example"></iframe>\n\n'
        '<span onclick="alert(1)">安全行内文本</span>\n\n'
        '<a href="javascript:https://example.com" onmouseover="alert(2)">外部参考</a>\n'
    )
    event_path = _write_event(
        tmp_path,
        _make_issue_body(note_body=xss_body),
        issue_number=205,
    )
    event_data = json.loads(event_path.read_text(encoding="utf-8"))
    result = ingest.ingest_event(event_data, root=isolated_site, no_push=True)
    assert result["status"] == "ingested"

    md_text = Path(result["path"]).read_text(encoding="utf-8")
    html_text = (
        isolated_site / "dist" / "c" / "86" / f"{result['slug']}.html"
    ).read_text(encoding="utf-8")

    for forbidden in ("<script", "<iframe", "javascript:", "onclick=", "onmouseover="):
        assert forbidden not in md_text.lower()

    assert "alert('xss')" not in html_text
    assert "<script>alert" not in html_text.lower()
    for forbidden_html in ("<iframe", "javascript:", "onclick=", "onmouseover=", "evil.example"):
        assert forbidden_html not in html_text.lower()
    assert "## 顶部一级标题将被降级" in md_text


def test_ingest_idempotency_skips_duplicate_sha256(
    isolated_site: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    event_path = _write_event(tmp_path, _make_issue_body(), issue_number=206)

    rc1 = ingest.main(
        ["--event-path", str(event_path), "--root", str(isolated_site), "--no-push"]
    )
    assert rc1 == 0
    after_first_yaml = (isolated_site / "courses.yaml").read_text(encoding="utf-8")
    after_first_files = sorted(p.name for p in (isolated_site / "content" / "86").glob("*.md"))

    capsys.readouterr()
    rc2 = ingest.main(
        ["--event-path", str(event_path), "--root", str(isolated_site), "--no-push"]
    )
    captured = capsys.readouterr()
    assert rc2 == 0
    assert "[SKIP]" in captured.out
    assert (isolated_site / "courses.yaml").read_text(encoding="utf-8") == after_first_yaml
    assert sorted(p.name for p in (isolated_site / "content" / "86").glob("*.md")) == after_first_files


def _build_mock_fetcher(mapping: dict[str, tuple[bytes, str, str]]):
    def _fetch(url: str) -> tuple[bytes, str, str]:
        if url not in mapping:
            raise AssertionError(f"Unexpected attachment URL requested: {url}")
        return mapping[url]

    return _fetch


def test_ingest_file_only_existing_chapter_dist_uploads_and_inline_image(
    isolated_site: Path, tmp_path: Path
) -> None:
    pdf_url = "https://github.com/user-attachments/files/1001/Lecture3_Notes.pdf"
    pptx_url = "https://github.com/user-attachments/files/1002/Slides_W3.pptx"
    png_url = "https://github.com/user-attachments/assets/1234abcd-5678-90ef-1234-567890abcdef"

    att_md = (
        f"- [Lecture3_Notes.pdf]({pdf_url})\n"
        f"- [Slides_W3.pptx]({pptx_url})\n"
        f"- ![diagram]({png_url})\n"
    )
    event = json.loads(
        _write_event(
            tmp_path,
            _make_issue_body(
                chapter_mode="existing",
                chapter_name="第 2 章 数制与数据表示",
                note_title="第三周课件与图解资料包",
                note_body="",
                attachments=att_md,
            ),
            issue_number=301,
        ).read_text(encoding="utf-8")
    )

    mock_data = {
        pdf_url: (b"%PDF-1.4\n%lecture notes", "Lecture3_Notes.pdf", "https://objects.githubusercontent.com/r1"),
        pptx_url: (b"PK\x03\x04pptx-slides", "Slides_W3.pptx", "https://objects.githubusercontent.com/r2"),
        png_url: (b"\x89PNG\r\n\x1a\nfakepng", "diagram.png", "https://objects.githubusercontent.com/r3"),
    }
    result = ingest.ingest_event(
        event,
        root=isolated_site,
        no_push=True,
        fetcher=_build_mock_fetcher(mock_data),
    )
    assert result["status"] == "ingested"
    slug = result["slug"]

    md_text = Path(result["path"]).read_text(encoding="utf-8")
    assert "## 资料说明" in md_text
    assert "Lecture3_Notes.pdf" in md_text
    assert "diagram.png" in md_text

    for fname in ("Lecture3_Notes.pdf", "Slides_W3.pptx", "diagram.png"):
        assert (isolated_site / "uploads" / "86" / slug / fname).is_file()
        assert (isolated_site / "dist" / "uploads" / "86" / slug / fname).is_file()

    lecture_html = (isolated_site / "dist" / "c" / "86" / f"{slug}.html").read_text(encoding="utf-8")
    assert 'id="attachments"' in lecture_html
    assert f"../../uploads/86/{slug}/Lecture3_Notes.pdf" in lecture_html
    assert f"../../uploads/86/{slug}/Slides_W3.pptx" in lecture_html
    assert "在线查看" in lecture_html
    assert f'<img alt="diagram.png" loading="lazy" src="../../uploads/86/{slug}/diagram.png"' in lecture_html or (
        f'<img src="../../uploads/86/{slug}/diagram.png"' in lecture_html
    )

    course_html = (isolated_site / "dist" / "c" / "86" / "index.html").read_text(encoding="utf-8")
    assert "附 3 文件" in course_html


def test_ingest_hybrid_markdown_py_zip_docx_new_chapter(
    isolated_site: Path, tmp_path: Path
) -> None:
    before_chapters = _load_course_86(isolated_site)["chapters_count"]
    py_url = "https://github.com/user-attachments/files/2001/solver.py"
    zip_url = "https://github.com/user-attachments/files/2002/lab_kit.zip"
    docx_url = "https://github.com/user-attachments/files/2003/LabGuide.docx"

    hybrid_body = (
        "## 实验思路与代码说明\n\n"
        "本篇包含进制转换验算脚本与实验压缩包，适用于第二周和第三周所有有符号补码与浮点运算练习，"
        "建议先阅读文档指南再运行校验程序对照标准输出。\n\n"
        f"- 参考脚本：[solver.py]({py_url})\n"
    )
    att_md = f"- [lab_kit.zip]({zip_url})\n- [LabGuide.docx]({docx_url})\n"

    event = json.loads(
        _write_event(
            tmp_path,
            _make_issue_body(
                chapter_mode="new",
                chapter_name="第 11 章 综合实验代码与资料",
                note_title="补码验算工具与实验套件",
                note_body=hybrid_body,
                attachments=att_md,
            ),
            issue_number=302,
        ).read_text(encoding="utf-8")
    )

    mock_data = {
        py_url: (b"print(42)\n", "solver.py", "https://objects.githubusercontent.com/p1"),
        zip_url: (b"PK\x03\x04zipdata", "lab_kit.zip", "https://objects.githubusercontent.com/p2"),
        docx_url: (b"PK\x03\x04docxdata", "LabGuide.docx", "https://objects.githubusercontent.com/p3"),
    }
    result = ingest.ingest_event(
        event,
        root=isolated_site,
        no_push=True,
        fetcher=_build_mock_fetcher(mock_data),
    )
    assert result["status"] == "ingested"
    slug = result["slug"]

    after_course = _load_course_86(isolated_site)
    assert after_course["chapters_count"] == before_chapters + 1
    assert after_course["syllabus"][-1]["chapter"] == "第 11 章 综合实验代码与资料"

    for fname in ("solver.py", "lab_kit.zip", "LabGuide.docx"):
        assert (isolated_site / "dist" / "uploads" / "86" / slug / fname).is_file()

    check_proc = subprocess.run(
        [sys.executable, "-X", "utf8", str(isolated_site / "ssg" / "build.py"), "--check"],
        cwd=isolated_site,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    assert check_proc.returncode == 0, check_proc.stdout + "\n" + check_proc.stderr


@pytest.mark.parametrize("bad_ext", [".exe", ".html", ".svg", ".js"])
def test_ingest_rejects_blocked_extensions_and_rolls_back(
    isolated_site: Path, tmp_path: Path, bad_ext: str
) -> None:
    before_yaml = (isolated_site / "courses.yaml").read_text(encoding="utf-8")
    before_files = sorted(p.name for p in (isolated_site / "content" / "86").glob("*.md"))

    bad_url = f"https://github.com/user-attachments/assets/abcd-ef01{bad_ext}"
    event = json.loads(
        _write_event(
            tmp_path,
            _make_issue_body(
                note_body="",
                attachments=f"- [payload{bad_ext}]({bad_url})",
            ),
            issue_number=303,
        ).read_text(encoding="utf-8")
    )

    with pytest.raises(ValueError, match="Blocked dangerous file extension"):
        ingest.ingest_event(
            event,
            root=isolated_site,
            no_push=True,
            fetcher=lambda _u: (b"bad", f"payload{bad_ext}", "https://objects.githubusercontent.com/bad"),
        )

    assert (isolated_site / "courses.yaml").read_text(encoding="utf-8") == before_yaml
    assert sorted(p.name for p in (isolated_site / "content" / "86").glob("*.md")) == before_files
    uploads_dir = isolated_site / "uploads"
    assert not uploads_dir.exists() or not any(uploads_dir.rglob("*"))


def test_ingest_rejects_disallowed_and_lookalike_hosts(
    isolated_site: Path, tmp_path: Path
) -> None:
    before_yaml = (isolated_site / "courses.yaml").read_text(encoding="utf-8")

    # 1. Disallowed initial host
    evil_event = json.loads(
        _write_event(
            tmp_path,
            _make_issue_body(
                note_body="",
                attachments="- [a.pdf](https://evil.example.com/user-attachments/files/1/a.pdf)",
            ),
            issue_number=304,
        ).read_text(encoding="utf-8")
    )
    with pytest.raises(ValueError, match="Disallowed"):
        ingest.ingest_event(evil_event, root=isolated_site, no_push=True, fetcher=lambda _u: b"")

    # 2. Lookalike redirect suffix spoofing in fetcher result
    valid_url = "https://github.com/user-attachments/assets/1234-5678"
    spoof_event = json.loads(
        _write_event(
            tmp_path,
            _make_issue_body(note_body="", attachments=f"- [a.pdf]({valid_url})"),
            issue_number=305,
        ).read_text(encoding="utf-8")
    )
    with pytest.raises(ValueError, match="Disallowed download/redirect target URL"):
        ingest.ingest_event(
            spoof_event,
            root=isolated_site,
            no_push=True,
            fetcher=lambda _u: (b"%PDF", "a.pdf", "https://githubusercontent.com.evil.com/steal.pdf"),
        )

    assert (isolated_site / "courses.yaml").read_text(encoding="utf-8") == before_yaml


def test_ingest_rejects_oversize_and_too_many_files(
    isolated_site: Path, tmp_path: Path
) -> None:
    before_yaml = (isolated_site / "courses.yaml").read_text(encoding="utf-8")

    # 1. Single file > 25 MiB
    big_url = "https://github.com/user-attachments/files/9001/huge.pdf"
    big_event = json.loads(
        _write_event(
            tmp_path,
            _make_issue_body(note_body="", attachments=f"- [huge.pdf]({big_url})"),
            issue_number=306,
        ).read_text(encoding="utf-8")
    )
    with pytest.raises(ValueError, match="exceeds max size"):
        ingest.ingest_event(
            big_event,
            root=isolated_site,
            no_push=True,
            fetcher=lambda _u: (b"x" * (25 * 1024 * 1024 + 1), "huge.pdf", "https://objects.githubusercontent.com/huge"),
        )

    # 2. More than 10 files
    many_att = "\n".join(
        f"- [f{i}.pdf](https://github.com/user-attachments/files/{9100 + i}/f{i}.pdf)"
        for i in range(11)
    )
    many_event = json.loads(
        _write_event(
            tmp_path,
            _make_issue_body(note_body="", attachments=many_att),
            issue_number=307,
        ).read_text(encoding="utf-8")
    )
    with pytest.raises(ValueError, match="Too many attachments"):
        ingest.ingest_event(many_event, root=isolated_site, no_push=True, fetcher=lambda _u: b"%PDF")

    assert (isolated_site / "courses.yaml").read_text(encoding="utf-8") == before_yaml
