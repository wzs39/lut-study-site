#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Stateful Playwright E2E tests for Phase 1 community, sync, upload, and admin flows."""

from __future__ import annotations

import functools
import http.server
import json
import re
import socketserver
import subprocess
import sys
import threading
from email.parser import BytesParser
from email.policy import default as email_policy
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, unquote, urlparse

import pytest
from playwright.sync_api import Route, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
ADMIN_SECRET = "test-admin-secret-2026"
BLOCKED_EXTS = {
    ".html", ".htm", ".xhtml", ".svg", ".js", ".mjs", ".cjs", ".exe",
    ".dll", ".bat", ".cmd", ".ps1", ".sh", ".jar", ".php", ".aspx",
    ".jsp", ".msi", ".scr", ".com",
}


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:  # noqa: A002
        return


@pytest.fixture(scope="module")
def site_url() -> str:
    res = subprocess.run(
        [sys.executable, "-X", "utf8", str(ROOT / "ssg" / "build.py"), "--check"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert res.returncode == 0, f"build.py --check failed:\n{res.stdout}\n{res.stderr}"
    handler = functools.partial(_QuietHandler, directory=str(DIST))
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as httpd:
        port = httpd.server_address[1]
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{port}"
        finally:
            httpd.shutdown()


class StatefulCommunityApi:
    """In-memory stateful Worker API simulator matching worker/src/index.ts contracts."""

    def __init__(self) -> None:
        self.passcode_enabled = False
        self.baseline_bytes = 688905642
        self.uploads_bytes = 0
        self.max_bytes = 9126805504
        self.max_daily_bytes = 524288000
        self.courses: list[dict[str, Any]] = []
        self.uploads: list[dict[str, Any]] = []
        self.comments: list[dict[str, Any]] = []
        self.comment_tokens: dict[str, str] = {}
        self.reports: list[dict[str, Any]] = []
        self.sync_profiles: dict[str, dict[str, Any]] = {}
        self.r2_files: dict[str, tuple[bytes, str, str]] = {}
        self.banned_ips: list[dict[str, Any]] = []
        self._seq = 0

    def _next_id(self, prefix: str) -> str:
        self._seq += 1
        return f"{prefix}-{self._seq:04d}"

    def _quota(self) -> dict[str, Any]:
        used = self.baseline_bytes + self.uploads_bytes
        return {
            "baselineBytes": self.baseline_bytes,
            "uploadsBytes": self.uploads_bytes,
            "usedBytes": used,
            "maxBytes": self.max_bytes,
            "dailyUsedBytes": self.uploads_bytes,
            "maxDailyBytes": self.max_daily_bytes,
            "uploadsPaused": False,
        }

    def _json(self, route: Route, payload: dict[str, Any], status: int = 200) -> None:
        route.fulfill(
            status=status,
            content_type="application/json; charset=utf-8",
            body=json.dumps(payload, ensure_ascii=False),
        )

    def _parse_multipart(self, content_type: str, body: bytes) -> tuple[dict[str, str], list[tuple[str, bytes, str]]]:
        raw_hdr = f"Content-Type: {content_type}\r\nMIME-Version: 1.0\r\n\r\n".encode("utf-8")
        msg = BytesParser(policy=email_policy).parsebytes(raw_hdr + body)
        fields: dict[str, str] = {}
        files: list[tuple[str, bytes, str]] = []
        for part in msg.iter_parts():
            name = part.get_param("name", header="content-disposition") or ""
            filename = part.get_filename()
            payload = part.get_payload(decode=True) or b""
            if filename:
                files.append((filename, payload, part.get_content_type() or "application/octet-stream"))
            elif name:
                fields[name] = payload.decode("utf-8", errors="replace")
        return fields, files

    def _is_admin(self, headers: dict[str, str]) -> bool:
        auth = headers.get("authorization") or headers.get("Authorization") or ""
        return auth == f"Bearer {ADMIN_SECRET}"

    def _merge_sync_payload(self, existing: dict[str, Any], incoming: dict[str, Any]) -> dict[str, Any]:
        def merge_map(a: dict[str, Any], b: dict[str, Any]) -> dict[str, Any]:
            out = dict(a or {})
            for k, v in (b or {}).items():
                if not isinstance(v, dict):
                    continue
                prev = out.get(k)
                prev_ts = float(prev.get("updatedAt", 0)) if isinstance(prev, dict) else 0
                new_ts = float(v.get("updatedAt", 0))
                if prev is None or new_ts >= prev_ts:
                    out[k] = v
            return out

        merged_lec = merge_map(existing.get("lectures", {}), incoming.get("lectures", {}))
        merged_prac = merge_map(existing.get("practice", {}), incoming.get("practice", {}))
        last = existing.get("lastLecture")
        inc_last = incoming.get("lastLecture")
        if isinstance(inc_last, dict):
            if not isinstance(last, dict) or float(inc_last.get("updatedAt", 0)) >= float(last.get("updatedAt", 0)):
                last = inc_last
        return {"version": 2, "lectures": merged_lec, "practice": merged_prac, "lastLecture": last}

    def handle(self, route: Route) -> None:
        req = route.request
        parsed = urlparse(req.url)
        path = parsed.path
        method = req.method.upper()
        headers = req.headers

        if path == "/api/health" and method == "GET":
            self._json(
                route,
                {
                    "ok": True,
                    "online": True,
                    "turnstileSiteKey": "",
                    "passcodeEnabled": self.passcode_enabled,
                    "uploadsPaused": False,
                    "quota": self._quota(),
                },
            )
            return

        if path == "/api/courses" and method == "GET":
            self._json(route, {"ok": True, "courses": list(self.courses)})
            return

        if path == "/api/courses" and method == "POST":
            body = json.loads(req.post_data or "{}")
            code = str(body.get("code", "")).strip()
            name_zh = str(body.get("name_zh", "")).strip()
            category = str(body.get("category", "stem-cs")).strip()
            if len(code) < 2 or len(name_zh) < 2:
                self._json(route, {"ok": False, "error": "Missing course fields"}, 400)
                return
            cid = f"dyn-{re.sub(r'[^a-z0-9]+', '-', code.lower()).strip('-') or 'course'}-{len(self.courses) + 1}"
            course = {
                "id": cid,
                "code": code,
                "name_zh": name_zh,
                "name_en": str(body.get("name_en", "")).strip(),
                "category": category,
                "archetype": str(body.get("archetype", "stem")).strip(),
                "term": str(body.get("term", "2025-2026")).strip() or "2025-2026",
                "school": str(body.get("school", "LUT")).strip() or "LUT",
                "status": "active",
                "summary": str(body.get("summary", "")).strip(),
                "author": str(body.get("author", "")).strip() or "匿名同学",
                "reviewed": 0,
                "created_at": "2026-12-08T10:00:00Z",
            }
            self.courses.insert(0, course)
            self._json(route, {"ok": True, "course": course}, 201)
            return

        m_comm = re.fullmatch(r"/api/courses/([^/]+)/community", path)
        if m_comm and method == "GET":
            cid = unquote(m_comm.group(1))
            course = next((c for c in self.courses if c["id"] == cid), None)
            uploads = [u for u in self.uploads if u["course_id"] == cid]
            self._json(route, {"ok": True, "courseId": cid, "course": course, "chapters": [], "uploads": uploads})
            return

        if path == "/api/uploads" and method == "POST":
            ct = headers.get("content-type") or headers.get("Content-Type") or ""
            raw_buf = req.post_data_buffer or b""
            fields, files = self._parse_multipart(ct, raw_buf)
            for fname, _, _ in files:
                ext = Path(fname).suffix.lower()
                if ext in BLOCKED_EXTS:
                    self._json(route, {"ok": False, "error": f"Blocked extension {ext}"}, 400)
                    return

            uid = self._next_id("upl")
            cid = fields.get("course_id", "").strip()
            chapter = fields.get("chapter", "").strip()
            title = fields.get("title", "").strip()
            tldr = fields.get("tldr", "").strip()
            body_md = fields.get("body_md", "").strip()
            author = fields.get("author", "").strip() or "匿名同学"

            stored_files = []
            total_bytes = 0
            for idx, (fname, data, f_ct) in enumerate(files):
                key = f"uploads/{cid}/{uid}/{idx}-{fname}"
                self.r2_files[key] = (data, f_ct, fname)
                total_bytes += len(data)
                stored_files.append(
                    {
                        "key": key,
                        "name": fname,
                        "ext": Path(fname).suffix.lower(),
                        "size": len(data),
                        "contentType": f_ct,
                        "url": f"/api/files/{key}",
                    }
                )
            self.uploads_bytes += total_bytes

            upload = {
                "id": uid,
                "course_id": cid,
                "chapter": chapter,
                "title": title,
                "tldr": tldr,
                "body_md": body_md,
                "author": author,
                "files": stored_files,
                "total_bytes": total_bytes,
                "reviewed": 0,
                "created_at": "2026-12-08T10:05:00Z",
            }
            self.uploads.insert(0, upload)
            self._json(route, {"ok": True, "upload": upload}, 201)
            return

        if path.startswith("/api/files/") and method == "GET":
            key = unquote(path[len("/api/files/"):])
            if key not in self.r2_files:
                self._json(route, {"ok": False, "error": "Not found"}, 404)
                return
            data, f_ct, fname = self.r2_files[key]
            route.fulfill(
                status=200,
                headers={
                    "Content-Type": f_ct,
                    "X-Content-Type-Options": "nosniff",
                    "Content-Security-Policy": "sandbox",
                    "Content-Disposition": f'inline; filename="{fname}"',
                },
                body=data,
            )
            return

        if path == "/api/comments" and method == "GET":
            qs = parse_qs(parsed.query)
            target = qs.get("target", [""])[0]
            matching = [c for c in self.comments if c["target_key"] == target]
            self._json(route, {"ok": True, "target": target, "comments": matching})
            return

        if path == "/api/comments" and method == "POST":
            body = json.loads(req.post_data or "{}")
            cid = self._next_id("cmt")
            del_token = f"del-{cid}-secret"
            comment = {
                "id": cid,
                "target_key": str(body.get("target_key", "")),
                "parent_id": str(body.get("parent_id", "")),
                "quote_author": str(body.get("quote_author", "")),
                "quote_snippet": str(body.get("quote_snippet", "")),
                "author": str(body.get("author", "")).strip() or "匿名同学",
                "body": str(body.get("body", "")).strip(),
                "reviewed": 0,
                "created_at": "2026-12-08T10:10:00Z",
            }
            self.comments.append(comment)
            self.comment_tokens[cid] = del_token
            self._json(route, {"ok": True, "comment": comment, "deleteToken": del_token}, 201)
            return

        m_del_cmt = re.fullmatch(r"/api/comments/([^/]+)", path)
        if m_del_cmt and method == "DELETE":
            cid = unquote(m_del_cmt.group(1))
            token = headers.get("x-delete-token") or headers.get("X-Delete-Token") or ""
            if self.comment_tokens.get(cid) != token:
                self._json(route, {"ok": False, "error": "Invalid delete token"}, 403)
                return
            self.comments = [c for c in self.comments if c["id"] != cid]
            self._json(route, {"ok": True, "deleted": True})
            return

        if path == "/api/reports" and method == "POST":
            body = json.loads(req.post_data or "{}")
            rid = self._next_id("rep")
            report = {
                "id": rid,
                "item_type": "report",
                "item_type_target": body.get("item_type"),
                "item_id": body.get("item_id"),
                "reason": body.get("reason"),
                "detail": body.get("detail", ""),
                "reviewed": 0,
                "created_at": "2026-12-08T10:12:00Z",
            }
            self.reports.insert(0, report)
            self._json(route, {"ok": True, "report": report}, 201)
            return

        if path == "/api/sync/create" and method == "POST":
            body = json.loads(req.post_data or "{}")
            sync_key = "LUT-2026-TEST-9001"
            payload = body.get("payload") or {"version": 2, "lectures": {}, "practice": {}, "lastLecture": None}
            updated_at = int(body.get("updatedAt") or 1700000000000)
            self.sync_profiles[sync_key] = {"payload": payload, "updatedAt": updated_at}
            self._json(route, {"ok": True, "syncKey": sync_key, "payload": payload, "updatedAt": updated_at}, 201)
            return

        m_sync = re.fullmatch(r"/api/sync/([^/]+)", path)
        if m_sync:
            sync_key = unquote(m_sync.group(1)).upper()
            if method == "GET":
                prof = self.sync_profiles.get(sync_key)
                if not prof:
                    self._json(route, {"ok": False, "error": "Sync Key not found"}, 404)
                    return
                self._json(route, {"ok": True, "syncKey": sync_key, **prof})
                return
            if method == "PUT":
                body = json.loads(req.post_data or "{}")
                incoming = body.get("payload") or {}
                inc_ts = int(body.get("updatedAt") or 0)
                prev = self.sync_profiles.get(sync_key, {"payload": {}, "updatedAt": 0})
                merged = self._merge_sync_payload(prev["payload"], incoming)
                new_ts = max(int(prev.get("updatedAt", 0)), inc_ts)
                self.sync_profiles[sync_key] = {"payload": merged, "updatedAt": new_ts}
                self._json(route, {"ok": True, "syncKey": sync_key, "payload": merged, "updatedAt": new_ts})
                return

        if path.startswith("/api/admin/"):
            if not self._is_admin(headers):
                self._json(route, {"ok": False, "error": "Unauthorized"}, 401)
                return

            if path == "/api/admin/feed" and method == "GET":
                qs = parse_qs(parsed.query)
                tab = qs.get("tab", ["unreviewed"])[0]
                tagged_courses = [dict(c, item_type="course") for c in self.courses]
                tagged_uploads = [dict(u, item_type="upload") for u in self.uploads]
                tagged_comments = [dict(c, item_type="comment") for c in self.comments]
                tagged_reports = [dict(r, item_type="report") for r in self.reports]
                all_items = tagged_courses + tagged_uploads + tagged_comments + tagged_reports
                unreviewed = [x for x in all_items if int(x.get("reviewed", 0)) == 0]
                tab_map = {
                    "unreviewed": unreviewed,
                    "courses": tagged_courses,
                    "uploads": tagged_uploads,
                    "comments": tagged_comments,
                    "reports": tagged_reports,
                }
                counts = {k: len(v) for k, v in tab_map.items()}
                self._json(
                    route,
                    {
                        "ok": True,
                        "quota": self._quota(),
                        "passcodeEnabled": self.passcode_enabled,
                        "counts": counts,
                        "items": tab_map.get(tab, unreviewed),
                        "courses": tagged_courses,
                        "uploads": tagged_uploads,
                        "comments": tagged_comments,
                        "reports": tagged_reports,
                        "bannedIps": list(self.banned_ips),
                    },
                )
                return

            if path == "/api/admin/settings" and method == "POST":
                body = json.loads(req.post_data or "{}")
                self.passcode_enabled = bool(body.get("passcode_enabled"))
                self._json(route, {"ok": True, "passcodeEnabled": self.passcode_enabled})
                return

            if path == "/api/admin/review" and method == "POST":
                body = json.loads(req.post_data or "{}")
                itype = body.get("item_type")
                iid = body.get("id")
                for col in (self.courses, self.uploads, self.comments, self.reports):
                    for item in col:
                        if item["id"] == iid:
                            item["reviewed"] = 1 if body.get("reviewed", True) else 0
                self._json(route, {"ok": True, "item_type": itype, "id": iid})
                return

            if path == "/api/admin/item" and method == "DELETE":
                qs = parse_qs(parsed.query)
                itype = qs.get("item_type", [""])[0]
                iid = qs.get("id", [""])[0]
                if not itype or not iid:
                    body = json.loads(req.post_data or "{}")
                    itype = body.get("item_type", itype)
                    iid = body.get("id", iid)
                if itype == "course":
                    self.courses = [c for c in self.courses if c["id"] != iid]
                elif itype == "upload":
                    for u in self.uploads:
                        if u["id"] == iid:
                            self.uploads_bytes = max(0, self.uploads_bytes - int(u.get("total_bytes", 0)))
                            for f in u.get("files", []):
                                self.r2_files.pop(f.get("key", ""), None)
                    self.uploads = [u for u in self.uploads if u["id"] != iid]
                elif itype == "comment":
                    self.comments = [c for c in self.comments if c["id"] != iid]
                elif itype == "report":
                    self.reports = [r for r in self.reports if r["id"] != iid]
                self._json(route, {"ok": True, "deleted": True, "item_type": itype, "id": iid})
                return

        self._json(route, {"ok": False, "error": f"Unhandled mock route {method} {path}"}, 404)


def test_community_full_e2e_flows(site_url: str, tmp_path: Path) -> None:
    api = StatefulCommunityApi()

    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            ctx = browser.new_context(viewport={"width": 1440, "height": 900})
            ctx.route("**/api/**", api.handle)
            page = ctx.new_page()
            errors: list[str] = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)

            # 1. Create a new course via submit.html?mode=new-course -> index.html -> course.html?id=...
            page.goto(f"{site_url}/submit.html?mode=new-course", wait_until="networkidle")
            page.wait_for_function("() => !document.getElementById('submit-direct-btn').hidden")
            page.fill("#new-course-code", "CT60A9800")
            page.select_option("#new-course-category", "stem-cs")
            page.fill("#new-course-name-zh", "分布式共识实践")
            page.fill("#new-course-name-en", "Distributed Consensus Lab")
            page.fill("#new-course-school", "LUT")
            page.fill("#new-course-term", "2026-2027")
            page.fill("#new-course-summary", "Raft 与 Paxos 状态机实验与考前串讲")
            page.fill("#submit-author", "张同学")
            page.check("#submit-consent")
            page.wait_for_function("() => !document.getElementById('submit-direct-btn').disabled")
            page.click("#submit-direct-btn")
            page.wait_for_function(
                "() => (document.getElementById('submit-status')?.textContent || '').includes('课程创建成功')"
            )
            created_course_id = api.courses[0]["id"]

            page.goto(f"{site_url}/index.html", wait_until="networkidle")
            page.wait_for_selector(f'#dynamic-courses-mount .course-row[data-course-id="{created_course_id}"]')
            dyn_row = page.locator(f'#dynamic-courses-mount .course-row[data-course-id="{created_course_id}"]')
            assert "同学建课" in dyn_row.inner_text()
            dyn_row.locator("a").first.click()
            page.wait_for_url(f"**/course.html?id={created_course_id}")
            page.wait_for_function("() => (document.getElementById('dyn-course-root')?.textContent || '').includes('分布式共识实践')")

            # 2. Upload .pdf + note to course 86 chapter & verify .exe/.html blocked
            pdf_file = tmp_path / "raft_cheatsheet.pdf"
            pdf_file.write_bytes(b"%PDF-1.4\n%community test pdf\n")
            exe_file = tmp_path / "bad.exe"
            exe_file.write_bytes(b"MZ")
            html_file = tmp_path / "xss.html"
            html_file.write_text("<script>alert(1)</script>", encoding="utf-8")

            target_chapter = "第 2 章 数制与数据表示"
            page.goto(f"{site_url}/submit.html?course=86&chapter={target_chapter}", wait_until="networkidle")
            page.wait_for_function("() => !document.getElementById('submit-direct-btn').hidden")

            page.set_input_files("#submit-files", [str(exe_file), str(html_file)])
            assert page.locator("#submit-file-error").is_visible()
            assert "bad.exe" in page.locator("#submit-file-error").inner_text()
            assert "xss.html" in page.locator("#submit-file-error").inner_text()

            page.set_input_files("#submit-files", [str(pdf_file)])
            assert page.locator("#submit-file-error").is_hidden()
            page.fill("#submit-title", "数制快速转换与补码速查")
            page.fill("#submit-tldr", "整理二/八/十六进制短除法与补码符号位扩展规律")
            page.fill("#submit-body", "## 快速短除法\n\n连续除以目标基数并逆序取余即可完成整数部分进制转换，小数部分则连续乘基取整，注意精度截断误差。")
            page.fill("#submit-author", "王同学")
            page.check("#submit-consent")
            page.click("#submit-direct-btn")
            page.wait_for_function(
                "() => (document.getElementById('submit-status')?.textContent || '').includes('站内发布成功')"
            )

            # Live appearance on static course & lecture pages
            page.goto(f"{site_url}/c/86/index.html", wait_until="networkidle")
            page.wait_for_function("() => !document.getElementById('community-chapters-section').hidden")
            assert "数制快速转换与补码速查" in page.locator("#community-chapters-list").inner_text()
            assert "raft_cheatsheet.pdf" in page.locator("#community-chapters-list").inner_text()

            page.goto(f"{site_url}/c/86/w2-number-systems.html", wait_until="networkidle")
            page.wait_for_function("() => !document.getElementById('community-attachments').hidden")
            assert "raft_cheatsheet.pdf" in page.locator("#community-attachments-list").inner_text()

            # 3. Lecture comments: post, quote-reply, self-delete with local token, and report via #report-modal
            page.fill("#comment-author", "李同学")
            page.fill("#comment-body", "第一条评论：补码减法可以统一转为加法计算！")
            page.click("#comment-submit-btn")
            page.wait_for_function(
                "() => (document.getElementById('comments-list')?.textContent || '').includes('第一条评论')"
            )
            tokens_map = page.evaluate("() => JSON.parse(localStorage.getItem('lut-v2-comment-tokens') || '{}')")
            assert len(tokens_map) == 1

            # Quote-reply to first comment
            page.locator('#comments-list .comment-item >> nth=0 >> button:has-text("引用回复")').click()
            assert page.locator("#comment-reply-banner").is_visible()
            page.fill("#comment-author", "赵同学")
            page.fill("#comment-body", "赞同！还要注意双符号位判溢出。")
            page.click("#comment-submit-btn")
            page.wait_for_function(
                "() => document.querySelectorAll('#comments-list .comment-item').length === 2"
            )
            assert "回复 李同学" in page.locator("#comments-list .comment-item").nth(1).inner_text()

            # Report second comment via #report-modal
            page.locator('#comments-list .comment-item >> nth=1 >> button:has-text("举报")').click()
            assert page.locator("#report-modal").evaluate("el => el.open")
            page.select_option("#report-reason", "inaccurate")
            page.fill("#report-detail", "测试举报工单流转")
            page.click("#report-submit-btn")
            page.wait_for_function(
                "() => (document.getElementById('report-status')?.textContent || '').includes('举报已提交')"
            )
            page.click('#report-modal [data-close-modal]')
            assert len(api.reports) == 1

            # Self-delete first comment using localStorage delete token
            first_cmt_id = page.locator("#comments-list .comment-item").nth(0).get_attribute("data-comment-id")
            page.locator('#comments-list .comment-item >> nth=0 >> button:has-text("删除")').click()
            page.wait_for_function(
                "() => document.querySelectorAll('#comments-list .comment-item').length === 1"
            )
            assert page.locator(f'#comments-list .comment-item[data-comment-id="{first_cmt_id}"]').count() == 0
            assert "第一条评论" not in page.locator("#comments-list .comment-item .comment-body").inner_text()

            # 4. Sync modal: create Sync Key, render SVG QR, pull & merge newer remote progress
            page.goto(f"{site_url}/index.html", wait_until="networkidle")
            page.click('[data-open-sync]')
            assert page.locator("#sync-modal").evaluate("el => el.open")
            page.wait_for_function("() => !document.getElementById('sync-create-btn').disabled")
            page.click("#sync-create-btn")
            page.wait_for_function(
                "() => /^LUT-[A-Z0-9]{4}-[A-Z0-9]{4}-[A-Z0-9]{4}$/.test((document.getElementById('sync-key-input')?.value || '').trim())"
            )
            sync_key = page.locator("#sync-key-input").input_value().strip()
            assert page.locator("#sync-qr-box svg path").count() == 1
            assert page.locator("#sync-qr-box").get_attribute("data-qr-value") == sync_key

            # Seed a newer remote lecture record on the server and pull + merge
            api.sync_profiles[sync_key]["payload"]["lectures"]["86/w4-character-encoding"] = {
                "status": "mastered",
                "title": "第 4 周 · 字符编码",
                "url": "c/86/w4-character-encoding.html",
                "courseName": "计算机基础与数字逻辑",
                "updatedAt": 9999999999999,
            }
            page.click("#sync-pull-btn")
            page.wait_for_function(
                "() => (document.getElementById('sync-status')?.textContent || '').includes('已拉取并按最新时间戳合并')"
            )
            merged_store = page.evaluate("() => window.LUTStore.readStore()")
            assert merged_store["lectures"]["86/w4-character-encoding"]["status"] == "mastered"
            page.click('#sync-modal [data-close-modal]')

            # 5. Admin login on admin.html, inspect quota bar & feed, toggle passcode, hard delete item
            page.goto(f"{site_url}/admin.html", wait_until="networkidle")
            page.fill("#admin-token-input", ADMIN_SECRET)
            page.click("#admin-login-btn")
            page.wait_for_function("() => !document.getElementById('admin-dashboard').hidden")
            assert "688" in page.locator("#admin-quota-bar").inner_text() or "GB" in page.locator("#admin-quota-bar").inner_text()
            assert page.locator("#admin-feed-list .admin-feed-item").count() >= 3

            # Toggle passcode setting
            assert not api.passcode_enabled
            page.click("#admin-passcode-toggle")
            page.wait_for_function(
                "() => (document.getElementById('admin-passcode-status')?.textContent || '').includes('已开启班级口令保护')"
            )
            assert api.passcode_enabled

            # Switch to uploads tab and hard delete the uploaded PDF note
            page.click('[data-feed-tab="uploads"]')
            page.wait_for_selector('#admin-feed-list .admin-feed-item[data-item-type="upload"]')
            upload_row = page.locator('#admin-feed-list .admin-feed-item[data-item-type="upload"]').first
            upload_id = upload_row.get_attribute("data-item-id")
            upload_row.locator('button:has-text("彻底删除")').click()
            page.wait_for_function(
                "(uid) => !document.querySelector('#admin-feed-list .admin-feed-item[data-item-id=\"' + uid + '\"]')",
                arg=upload_id,
            )
            assert all(u["id"] != upload_id for u in api.uploads)
            assert api.uploads_bytes == 0

            assert not errors, f"Community E2E console/page errors: {errors}"
            ctx.close()
        finally:
            browser.close()
