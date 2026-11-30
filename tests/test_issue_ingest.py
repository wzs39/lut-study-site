# -*- coding: utf-8 -*-
"""tools/ingest_issue.py 的单元测试：投稿表单解析、安全边界、入库幂等。"""

import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import ingest_issue as ingest  # noqa: E402

APPROVAL = ingest.APPROVAL_LABEL
URL_A = "https://github.com/user-attachments/assets/aaaa-1111"
URL_B = "https://github.com/user-attachments/assets/bbbb-2222"

CATALOG = {"id": "CS101", "parts": [{"index": 1, "name": "第 1 章"}, {"index": 2, "name": "第 2 章"}]}


# --------------------------------------------------------------------------- 辅助

def form_body(course_id="CS101", part=1, title="期中复习提纲", content=None,
              checked=True):
    if content is None:
        content = "[lecture.pdf](%s)" % URL_A
    box = "X" if checked else " "
    return (
        "### 课程编号 / Course ID\n\n%s\n\n"
        "### 章节序号 / Chapter Number\n\n%d\n\n"
        "### 资料标题 / Material Title\n\n%s\n\n"
        "### 资料文件或笔记内容 / Files or Markdown Notes\n\n%s\n\n"
        "### 公开授权 / Permission\n\n- [%s] 我确认可以公开\n"
    ) % (course_id, part, title, content, box)


class FakeStream:
    def __init__(self, data):
        self._buf = io.BytesIO(data)

    def read(self, size=-1):
        return self._buf.read(size)

    def close(self):
        pass


def make_opener(routes):
    """routes: {url: (status, headers, body_bytes)}，记录访问过的地址。"""
    calls = []

    def opener(url):
        calls.append(url)
        if url not in routes:
            raise AssertionError("unexpected url: %s" % url)
        status, headers, body = routes[url]
        lowered = {str(k).lower(): v for k, v in headers.items()}
        return status, lowered, FakeStream(body or b"")

    opener.calls = calls
    return opener


def pdf_route(url=URL_A, name="lecture.pdf", data=b"%PDF-1.4 test"):
    return (url, (200, {"content-disposition": 'attachment; filename="%s"' % name}, data))


class TempRootMixin:
    def make_root(self, catalog=None):
        tmp = tempfile.mkdtemp(prefix="ingest-test-")
        self.addCleanup(shutil.rmtree, tmp, True)
        root = Path(tmp)
        (root / "data").mkdir(parents=True, exist_ok=True)
        payload = catalog if catalog is not None else [CATALOG]
        (root / "data" / "catalog.json").write_text(
            json.dumps(payload, ensure_ascii=False), encoding="utf-8"
        )
        return root


# --------------------------------------------------------------------------- 解析

class ParseTests(unittest.TestCase):
    def test_parses_issue_form_sections(self):
        fields = ingest.parse_issue_body(form_body())
        self.assertEqual(fields["course_id"], "CS101")
        self.assertEqual(fields["part_index"], "1")
        self.assertEqual(fields["title"], "期中复习提纲")
        self.assertIn(URL_A, fields["content"])

    def test_legacy_headings_still_parse(self):
        body = (
            "### Course ID / 课程编号\n\nCS101\n\n"
            "### Chapter / 对应章节\n\n2\n\n"
            "### Material Title / 资料标题\n\n旧表单标题\n\n"
            "### Permission / 公开授权\n\n- [X] ok\n"
        )
        fields = ingest.parse_issue_body(body)
        self.assertEqual(fields["course_id"], "CS101")
        self.assertEqual(fields["part_index"], "2")
        self.assertEqual(fields["title"], "旧表单标题")
        self.assertTrue(ingest.permission_confirmed(fields["permission"]))

    def test_permission_requires_ticked_box(self):
        self.assertTrue(ingest.permission_confirmed("- [x] 我确认"))
        self.assertTrue(ingest.permission_confirmed("- [X] 我确认"))
        self.assertFalse(ingest.permission_confirmed("- [ ] 我确认"))
        self.assertFalse(ingest.permission_confirmed("没有复选框"))

    def test_extract_and_strip_attachments(self):
        content = "记得看第三节\n\n[notes.pdf](%s)\n\n![截图](%s)" % (URL_A, URL_B)
        found = ingest.extract_attachments(content)
        self.assertEqual([url for url, _ in found], [URL_A, URL_B])
        self.assertEqual(found[0][1], "notes.pdf")
        notes = ingest.strip_attachments(content)
        self.assertEqual(notes, "记得看第三节")

    def test_part_index_takes_leading_digits(self):
        self.assertEqual(ingest.parse_part_index("2 字符串"), 2)
        self.assertEqual(ingest.parse_part_index("第 3 章"), 0)
        self.assertEqual(ingest.parse_part_index(""), 0)


# --------------------------------------------------------------------------- 安全边界

class PolicyTests(unittest.TestCase):
    def test_attachment_url_must_be_github_user_attachments(self):
        self.assertTrue(ingest.is_allowed_attachment_url(URL_A))
        self.assertFalse(ingest.is_allowed_attachment_url("http://github.com/user-attachments/x"))
        self.assertFalse(ingest.is_allowed_attachment_url("https://evil.com/user-attachments/x"))
        self.assertFalse(ingest.is_allowed_attachment_url("https://github.com/wzs39/repo/raw/main/a.pdf"))

    def test_redirect_host_whitelist(self):
        allowed = ingest.is_allowed_redirect_host
        self.assertTrue(allowed("github.com"))
        self.assertTrue(allowed("objects.githubusercontent.com"))
        self.assertTrue(allowed("release-assets.githubusercontent.com"))
        self.assertFalse(allowed("evil.com"))
        self.assertFalse(allowed("githubusercontent.com.evil.com"))
        self.assertFalse(allowed(""))

    def test_sanitize_filename_blocks_traversal_and_control_chars(self):
        self.assertEqual(ingest.sanitize_filename("../../etc/passwd"), "passwd")
        self.assertEqual(ingest.sanitize_filename("a\\b\\c.pdf"), "c.pdf")
        self.assertNotIn("/", ingest.sanitize_filename("x/y/z.pdf"))
        self.assertNotIn("\n", ingest.sanitize_filename("a\nb.pdf"))
        self.assertLessEqual(len(ingest.sanitize_filename("标" * 200)), 80)

    def test_download_rejects_offsite_redirect(self):
        opener = make_opener({
            URL_A: (302, {"location": "https://evil.example.com/x.pdf"}, b""),
        })
        with self.assertRaises(ingest.SubmissionError) as ctx:
            ingest.download_attachment(URL_A, open_url=opener)
        self.assertIn("不允许的主机", str(ctx.exception))

    def test_download_follows_allowed_redirect(self):
        opener = make_opener({
            URL_A: (302, {"location": "https://objects.githubusercontent.com/blob/1"}, b""),
            "https://objects.githubusercontent.com/blob/1": (
                200, {"content-disposition": 'attachment; filename="a.pdf"'}, b"data"
            ),
        })
        data, name = ingest.download_attachment(URL_A, open_url=opener)
        self.assertEqual(data, b"data")
        self.assertEqual(name, "a.pdf")

    def test_download_stops_on_redirect_loop(self):
        routes = {URL_A: (302, {"location": URL_A}, b"")}
        with self.assertRaises(ingest.SubmissionError) as ctx:
            ingest.download_attachment(URL_A, open_url=make_opener(routes))
        self.assertIn("重定向", str(ctx.exception))

    def test_download_rejects_declared_oversize(self):
        opener = make_opener({
            URL_A: (200, {"content-length": str(ingest.MAX_FILE_BYTES + 1)}, b""),
        })
        with self.assertRaises(ingest.SubmissionError) as ctx:
            ingest.download_attachment(URL_A, open_url=opener)
        self.assertIn("上限", str(ctx.exception))

    def test_download_rejects_streamed_oversize(self):
        opener = make_opener({URL_A: (200, {}, b"x" * 40)})
        with self.assertRaises(ingest.SubmissionError):
            ingest.download_attachment(URL_A, open_url=opener, max_bytes=32)

    def test_download_rejects_http_error(self):
        opener = make_opener({URL_A: (404, {}, b"")})
        with self.assertRaises(ingest.SubmissionError) as ctx:
            ingest.download_attachment(URL_A, open_url=opener)
        self.assertIn("404", str(ctx.exception))


# --------------------------------------------------------------------------- 入库计划

class BuildPlanTests(TempRootMixin, unittest.TestCase):
    EXTS = {".pdf", ".md", ".txt"}

    def plan(self, body, routes=None, root=None, **kwargs):
        root = root or self.make_root()
        catalog = ingest.load_catalog(root)
        opener = make_opener(routes or dict([pdf_route()]))
        return ingest.build_plan(
            body, catalog, extensions=self.EXTS, open_url=opener, **kwargs
        )

    def test_unknown_course_is_rejected(self):
        with self.assertRaises(ingest.SubmissionError) as ctx:
            self.plan(form_body(course_id="NOPE"))
        self.assertIn("不在仓库课程目录里", str(ctx.exception))

    def test_missing_part_is_rejected(self):
        with self.assertRaises(ingest.SubmissionError) as ctx:
            self.plan(form_body(part=9))
        self.assertIn("没有第 9 章", str(ctx.exception))

    def test_missing_title_is_rejected(self):
        with self.assertRaises(ingest.SubmissionError) as ctx:
            self.plan(form_body(title="   "))
        self.assertIn("资料标题", str(ctx.exception))

    def test_unticked_permission_is_rejected(self):
        with self.assertRaises(ingest.SubmissionError) as ctx:
            self.plan(form_body(checked=False))
        self.assertIn("公开授权", str(ctx.exception))

    def test_empty_content_is_rejected(self):
        with self.assertRaises(ingest.SubmissionError) as ctx:
            self.plan(form_body(content="   \n  "))
        self.assertIn("没有附件也没有笔记", str(ctx.exception))

    def test_notes_only_still_works(self):
        plan = self.plan(form_body(content="只写笔记，不传文件"))
        self.assertEqual(len(plan["files"]), 1)
        self.assertEqual(plan["files"][0]["ext"], ".md")
        self.assertTrue(plan["files"][0]["name"].endswith(".md"))

    def test_attachment_plus_notes(self):
        body = form_body(content="[lecture.pdf](%s)\n\n附注：第 4 页有勘误" % URL_A)
        plan = self.plan(body)
        names = [item["name"] for item in plan["files"]]
        self.assertEqual(len(names), 2)
        self.assertTrue(names[0].endswith(".pdf"))
        self.assertTrue(names[1].endswith("-notes.md"))
        self.assertIn("勘误", plan["files"][1]["data"].decode("utf-8"))

    def test_blocked_extension_is_rejected(self):
        route = pdf_route(name="lecture.html")
        with self.assertRaises(ingest.SubmissionError) as ctx:
            self.plan(form_body(), routes=dict([route]))
        self.assertIn("不允许的文件类型", str(ctx.exception))

    def test_too_many_attachments(self):
        urls = ["https://github.com/user-attachments/assets/f%d" % i
                for i in range(ingest.MAX_FILES + 1)]
        body = form_body(content="\n".join("[f%d.pdf](%s)" % (i, u) for i, u in enumerate(urls)))
        with self.assertRaises(ingest.SubmissionError) as ctx:
            self.plan(body)
        self.assertIn("最多", str(ctx.exception))

    def test_total_size_cap(self):
        route = pdf_route(data=b"x" * 100)
        with self.assertRaises(ingest.SubmissionError) as ctx:
            self.plan(form_body(), routes=dict([route]), max_total_bytes=50)
        self.assertIn("合计超过", str(ctx.exception))


# --------------------------------------------------------------------------- 写盘

class ApplyPlanTests(TempRootMixin, unittest.TestCase):
    def test_writes_into_course_part_directory(self):
        root = self.make_root()
        plan = {
            "course_id": "CS101",
            "part_index": 2,
            "part_name": "第 2 章",
            "title": "板书",
            "slug": "board",
            "files": [{"name": "board.pdf", "data": b"pdf", "ext": ".pdf", "source": URL_A}],
        }
        written = ingest.apply_plan(root, plan)
        self.assertEqual(written, ["uploads/CS101/part-2/board.pdf"])
        self.assertEqual((root / written[0]).read_bytes(), b"pdf")

    def test_duplicate_name_gets_suffix(self):
        root = self.make_root()
        target = root / "uploads" / "CS101" / "part-1"
        target.mkdir(parents=True)
        (target / "board.pdf").write_bytes(b"old")
        plan = {
            "course_id": "CS101", "part_index": 1, "part_name": "第 1 章",
            "title": "板书", "slug": "board",
            "files": [{"name": "board.pdf", "data": b"new", "ext": ".pdf", "source": URL_A}],
        }
        written = ingest.apply_plan(root, plan)
        self.assertEqual(written, ["uploads/CS101/part-1/board-2.pdf"])
        self.assertEqual((target / "board.pdf").read_bytes(), b"old")

    def test_apply_keeps_old_file_until_removed(self):
        # 契约：apply_plan 只写不删，删除交给校验通过后的 remove_paths。
        # 先删后写的话，一旦新内容把构建搞坏，旧版本已经没了。
        root = self.make_root()
        plan = {
            "course_id": "CS101", "part_index": 1, "part_name": "第 1 章",
            "title": "新", "slug": "new",
            "files": [{"name": "new.pdf", "data": b"n", "ext": ".pdf", "source": URL_A}],
        }
        stale_rel = "uploads/CS101/part-1/old.pdf"
        stale = root / stale_rel
        stale.parent.mkdir(parents=True)
        stale.write_bytes(b"old")
        written = ingest.apply_plan(root, plan, previous_paths=[stale_rel])
        self.assertEqual(written, ["uploads/CS101/part-1/new.pdf"])
        self.assertTrue(stale.exists())
        self.assertTrue((root / "uploads/CS101/part-1/new.pdf").exists())

        removed = ingest.remove_paths(root, [stale_rel], keep=written)
        self.assertEqual(removed, [stale_rel])
        self.assertFalse(stale.exists())
        self.assertTrue((root / "uploads/CS101/part-1/new.pdf").exists())

    def test_remove_paths_keeps_freshly_written_namesake(self):
        # 同标题重投：新旧同名，remove_paths 不能把刚写好的文件当旧文件删掉。
        root = self.make_root()
        rel = "uploads/CS101/part-1/board.pdf"
        target = root / rel
        target.parent.mkdir(parents=True)
        target.write_bytes(b"old")
        plan = {
            "course_id": "CS101", "part_index": 1, "part_name": "第 1 章",
            "title": "板书", "slug": "board",
            "files": [{"name": "board.pdf", "data": b"new", "ext": ".pdf", "source": URL_A}],
        }
        written = ingest.apply_plan(root, plan, previous_paths=[rel])
        self.assertEqual(written, [rel])
        removed = ingest.remove_paths(root, [rel], keep=written)
        self.assertEqual(removed, [])
        self.assertEqual(target.read_bytes(), b"new")

    def test_resubmit_same_title_does_not_append_suffix(self):
        root = self.make_root()
        rel = "uploads/CS101/part-1/board.pdf"
        target = root / rel
        target.parent.mkdir(parents=True)
        target.write_bytes(b"old")
        plan = {
            "course_id": "CS101", "part_index": 1, "part_name": "第 1 章",
            "title": "板书", "slug": "board",
            "files": [{"name": "board.pdf", "data": b"new", "ext": ".pdf", "source": URL_A}],
        }
        written = ingest.apply_plan(root, plan, previous_paths=[rel])
        self.assertEqual(written, [rel])
        self.assertFalse((target.parent / "board-2.pdf").exists())

    def test_previous_paths_outside_root_are_ignored(self):
        root = self.make_root()
        plan = {
            "course_id": "CS101", "part_index": 1, "part_name": "第 1 章",
            "title": "x", "slug": "x",
            "files": [{"name": "x.txt", "data": b"x", "ext": ".txt", "source": URL_A}],
        }
        ingest.apply_plan(root, plan, previous_paths=["../../escape.txt"])
        self.assertFalse((root.parent / "escape.txt").exists())


# --------------------------------------------------------------------------- 事件处理

class ProcessEventTests(TempRootMixin, unittest.TestCase):
    def event(self, body, label=APPROVAL, action="labeled", number=7,
              actor="maintainer", pr=False):
        return {
            "action": action,
            "label": {"name": label},
            "issue": {
                "number": number,
                "body": body,
                "pull_request": {"url": "https://api.github.com/"} if pr else None,
            },
            "sender": {"login": actor},
            "repository": {"full_name": "wzs39/lut-study-site"},
        }

    def run_event(self, root, event, routes=None):
        return ingest.process_event(
            event,
            root=root,
            token=None,
            do_push=False,
            open_url=make_opener(routes or dict([pdf_route()])),
        )

    def test_non_approval_label_is_skipped(self):
        root = self.make_root()
        status, _, paths = self.run_event(root, self.event(form_body(), label="material-upload"))
        self.assertEqual((status, paths), ("skip", []))
        self.assertFalse((root / "uploads").exists())

    def test_non_labeled_action_is_skipped(self):
        root = self.make_root()
        status, _, _ = self.run_event(root, self.event(form_body(), action="opened"))
        self.assertEqual(status, "skip")

    def test_pull_request_issue_is_skipped(self):
        root = self.make_root()
        status, _, _ = self.run_event(root, self.event(form_body(), pr=True))
        self.assertEqual(status, "skip")

    def test_happy_path_writes_files_and_ledger(self):
        root = self.make_root()
        status, message, paths = self.run_event(root, self.event(form_body()))
        self.assertEqual(status, "ingested")
        self.assertIn("CS101", message)
        target = root / "uploads" / "CS101" / "part-1"
        self.assertEqual(len(list(target.glob("*.pdf"))), 1)
        self.assertIn(ingest.LEDGER_PATH, paths)
        ledger = ingest.load_ledger(root)
        self.assertIn("7", ledger)
        self.assertEqual(ledger["7"]["course_id"], "CS101")
        self.assertEqual(ledger["7"]["actor"], "maintainer")

    def test_same_body_twice_is_idempotent(self):
        root = self.make_root()
        body = form_body()
        first = self.run_event(root, self.event(body))
        second = self.run_event(root, self.event(body))
        self.assertEqual(first[0], "ingested")
        self.assertEqual(second[0], "skip")
        self.assertIn("已入过库", second[1])
        self.assertEqual(len(list((root / "uploads" / "CS101" / "part-1").iterdir())), 1)

    def test_edited_body_replaces_old_file(self):
        # 文件名由「资料标题」的 slug 决定，附件原始文件名只用于判断类型，
        # 所以改变标题才能换名、也才能验证旧文件被清掉。
        root = self.make_root()
        self.run_event(root, self.event(form_body(title="期中复习提纲")))
        target = root / "uploads" / "CS101" / "part-1"
        self.assertEqual([p.name for p in target.iterdir()], ["期中复习提纲.pdf"])

        status, _, _ = self.run_event(root, self.event(form_body(title="修订版提纲")))
        self.assertEqual(status, "ingested")
        self.assertEqual([p.name for p in target.iterdir()], ["修订版提纲.pdf"])

        # 账本只记资料文件，不能把账本自己写进 paths，否则下次替换会删掉记账文件。
        ledger = ingest.load_ledger(root)
        self.assertEqual(ledger["7"]["paths"], ["uploads/CS101/part-1/修订版提纲.pdf"])

    def test_invalid_submission_raises_and_writes_nothing(self):
        root = self.make_root()
        with self.assertRaises(ingest.SubmissionError):
            self.run_event(root, self.event(form_body(checked=False)))
        self.assertFalse((root / "uploads").exists())
        self.assertEqual(ingest.load_ledger(root), {})

    def test_dry_run_does_not_touch_git(self):
        root = self.make_root()
        status, _, _ = ingest.process_event(
            self.event(form_body()), root=root, token=None, dry_run=True,
            do_push=False, open_url=make_opener(dict([pdf_route()])),
        )
        self.assertEqual(status, "dry-run")
        self.assertTrue((root / "uploads" / "CS101" / "part-1").is_dir())


    def test_build_failure_rolls_back_and_writes_nothing(self):
        # 校验不通过必须把刚写的文件撤掉，否则仓库里就多出半成品。
        root = self.make_root()
        (root / "build.py").write_text(
            "import sys\nsys.stderr.write('boom: content/x.json \u7f3a\u5b57\u6bb5')\nsys.exit(1)\n",
            encoding="utf-8",
        )
        with self.assertRaises(ingest.SubmissionError) as ctx:
            self.run_event(root, self.event(form_body()))
        self.assertIn("\u6784\u5efa\u5931\u8d25", str(ctx.exception))
        self.assertIn("boom", str(ctx.exception))
        leftovers = list((root / "uploads").rglob("*.pdf")) if (root / "uploads").exists() else []
        self.assertEqual(leftovers, [])
        self.assertEqual(ingest.load_ledger(root), {})

    def test_passing_build_check_still_ingests(self):
        root = self.make_root()
        (root / "build.py").write_text("import sys\nsys.exit(0)\n", encoding="utf-8")
        status, _, paths = self.run_event(root, self.event(form_body()))
        self.assertEqual(status, "ingested")
        self.assertTrue((root / "uploads/CS101/part-1/期中复习提纲.pdf").is_file())

    def test_missing_build_py_does_not_block(self):
        root = self.make_root()
        self.assertFalse((root / "build.py").exists())
        status, _, _ = self.run_event(root, self.event(form_body()))
        self.assertEqual(status, "ingested")


class VerifySiteTests(TempRootMixin, unittest.TestCase):
    def test_no_build_py_is_non_blocking(self):
        root = self.make_root()
        ok, detail = ingest.verify_site(root)
        self.assertTrue(ok)
        self.assertIn("\u8df3\u8fc7", detail)

    def test_passing_check(self):
        root = self.make_root()
        (root / "build.py").write_text("import sys\nsys.exit(0)\n", encoding="utf-8")
        ok, detail = ingest.verify_site(root)
        self.assertTrue(ok)
        self.assertIn("\u901a\u8fc7", detail)

    def test_failing_check_returns_tail_of_output(self):
        root = self.make_root()
        (root / "build.py").write_text(
            "import sys\nsys.stderr.write('X' * 4000 + 'BADTAIL')\nsys.exit(2)\n",
            encoding="utf-8",
        )
        ok, detail = ingest.verify_site(root)
        self.assertFalse(ok)
        self.assertIn("BADTAIL", detail)
        # 不能把整段构建日志塞进 Issue 回帖
        self.assertLessEqual(len(detail), 1500)

    def test_exception_is_non_blocking(self):
        root = self.make_root()
        (root / "build.py").write_text("import sys\nsys.exit(0)\n", encoding="utf-8")
        ok, detail = ingest.verify_site(root, timeout=0)
        # timeout=0 必然超时（或直接报错），两种都按不阻断处理
        self.assertTrue(ok)
        self.assertTrue(detail)


# ------------------------------------------------------- GitHub API 网络故障不止于 HTTP 错误

class ApiNetworkFailureTest(unittest.TestCase):
    """CI 里一次 DNS/连接失败不能把整条归档链拖崩。"""

    def test_unreachable_api_base_is_unknown_not_fatal(self):
        status, data = ingest.api_call(
            "GET", "/repos/o/r/collaborators/x/permission", "tok",
            api_base="http://127.0.0.1:9",
        )
        self.assertEqual(status, 0)
        self.assertIsNone(data)

    def test_actor_has_write_none_when_api_unreachable(self):
        verdict = ingest.actor_has_write(
            "tok", "o/r", "someone", api_base="http://127.0.0.1:9"
        )
        self.assertIsNone(verdict)

    def test_comment_and_dispatch_report_zero_not_raise(self):
        self.assertEqual(
            ingest.comment_on_issue(
                "tok", "o/r", 1, "hi", api_base="http://127.0.0.1:9"
            ),
            0,
        )
        self.assertEqual(
            ingest.dispatch_deploy("tok", "o/r", api_base="http://127.0.0.1:9"), 0
        )


if __name__ == "__main__":
    unittest.main()
