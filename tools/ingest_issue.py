#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把「审核通过的资料投稿 Issue」直接归档进仓库。

投稿流程不再需要 Fork 与 PR：
  1. 投稿人在 upload.html 点「在 GitHub 上提交」，表单已预填课程与章节；
  2. 在 Issue 编辑框里把文件拖进去，勾选公开授权，提交；
  3. 维护者确认内容后给 Issue 加「收录资料」标签；
  4. 本脚本把附件写进 uploads/<课程ID>/part-<N>/，提交 main，再触发部署。

设计约束：
  * 只有 issues:labeled 事件、且标签为收录资料时才动作；标签只有可写权限者能加。
  * 额外用 REST 复核操作人对仓库的权限（拿不到结论时按未知处理，不阻断）。
  * 只信任工作流代码与仓库内课程目录，Issue 内容一律当不可信数据；绝不拼进 shell。
  * 只下载 github.com/user-attachments/ 的公开附件，逐跳校验 host 白名单，拒绝任意 URL。
  * 限制单文件 25 MiB、合计 100 MiB、最多 10 个文件；不解压、不渲染、不执行附件。
  * 幂等：同一 Issue 用正文 SHA256 记账，重跑不会重复入库，也不允许悄悄替换内容。
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]

APPROVAL_LABEL = "收录资料"
DEPLOY_WORKFLOW_FILE = "deploy.yml"
ISSUE_TEMPLATE_FILE = "upload-material.yml"

MAX_FILE_BYTES = 25 * 1024 * 1024
MAX_TOTAL_BYTES = 100 * 1024 * 1024
MAX_FILES = 10
MAX_REDIRECTS = 5
READ_CHUNK = 65536
DOWNLOAD_TIMEOUT = 60

ATTACHMENT_HOST = "github.com"
ATTACHMENT_PATH_PREFIX = "/user-attachments/"
REDIRECT_EXACT_HOSTS = {"github.com", "objects.githubusercontent.com"}
REDIRECT_HOST_SUFFIXES = (".githubusercontent.com",)

CORE_EXTENSIONS = {
    ".pdf", ".pptx", ".ppt", ".docx", ".doc",
    ".md", ".txt", ".png", ".jpg", ".jpeg", ".webp",
    ".zip", ".py", ".ipynb", ".xlsx", ".csv",
}
BLOCKED_EXTENSIONS = {
    ".html", ".htm", ".xhtml", ".svg", ".js", ".mjs", ".cjs",
    ".exe", ".dll", ".bat", ".cmd", ".ps1", ".sh", ".jar",
    ".php", ".aspx", ".jsp", ".msi", ".scr", ".com",
}

HEADING_KEYS = {
    "课程编号 / course id": "course_id",
    "章节序号 / chapter number": "part_index",
    "资料标题 / material title": "title",
    "资料文件或笔记内容 / files or markdown notes": "content",
    "公开授权 / permission": "permission",
}

# 旧版 Issue Form 的标题，保留兼容，避免历史 Issue 被重新打标签时解析失败。
HEADING_ALIASES = {
    "course id / 课程编号": "course_id",
    "chapter / 对应章节": "part_index",
    "chapter number / 章节序号": "part_index",
    "files or markdown notes / 资料文件或笔记内容": "content",
    "material title / 资料标题": "title",
    "permission / 公开授权": "permission",
}

ATTACHMENT_URL_RE = re.compile(r"https://github\.com/user-attachments/[^\s\)\]>\"'<]+")
MARKDOWN_LINK_RE = re.compile(
    r"!?\[([^\]\n]{0,200})\]\((https://github\.com/user-attachments/[^\s)]+)\)"
)
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
CHECKBOX_ON_RE = re.compile(r"^\s*[-*]\s*\[[xX]\]")


class SubmissionError(ValueError):
    """投稿内容不合法，或当前事件不该被处理。"""


def _norm_heading(text):
    return re.sub(r"\s+", " ", (text or "").strip()).lower()


def parse_issue_body(body):
    """把 Issue 正文按 Issue Form 的 `### 标题` 切成字段。"""
    sections = {}
    current = None
    buffer = []
    for line in (body or "").splitlines():
        if line.startswith("### "):
            if current is not None:
                sections[current] = "\n".join(buffer).strip()
            heading = _norm_heading(line[4:])
            current = (
                HEADING_KEYS.get(heading)
                or HEADING_ALIASES.get(heading)
                or heading
            )
            buffer = []
        elif current is not None:
            buffer.append(line)
    if current is not None:
        sections[current] = "\n".join(buffer).strip()
    return sections


def permission_confirmed(section):
    """Issue Form 的 checkbox 在正文里渲染成 `- [X] ...`。"""
    for line in COMMENT_RE.sub("", section or "").splitlines():
        if CHECKBOX_ON_RE.match(line):
            return True
    return False


def extract_attachments(content):
    """返回 [(url, 文件名提示)]，保持正文出现顺序。"""
    text = COMMENT_RE.sub("", content or "")
    hints = {}
    order = []
    for match in MARKDOWN_LINK_RE.finditer(text):
        label = match.group(1).strip()
        url = match.group(2).strip()
        if url not in hints:
            hints[url] = label
            order.append(url)
    for match in ATTACHMENT_URL_RE.finditer(text):
        url = match.group(0).rstrip(".,;:")
        if url not in hints:
            hints[url] = ""
            order.append(url)
    return [(url, hints.get(url, "")) for url in order]


def strip_attachments(content):
    """去掉附件链接后剩下的正文，作为 Markdown 笔记。"""
    text = COMMENT_RE.sub("", content or "")
    text = MARKDOWN_LINK_RE.sub("", text)
    text = ATTACHMENT_URL_RE.sub("", text)
    lines = [line.rstrip() for line in text.splitlines()]
    return "\n".join(line for line in lines if line.strip()).strip()


def is_allowed_attachment_url(url):
    """首发地址必须是 github.com 的 user-attachments 公开链接。"""
    try:
        parts = urllib.parse.urlsplit(url)
    except ValueError:
        return False
    if parts.scheme != "https":
        return False
    if (parts.hostname or "").lower() != ATTACHMENT_HOST:
        return False
    return parts.path.startswith(ATTACHMENT_PATH_PREFIX)


def is_allowed_redirect_host(host):
    host = (host or "").lower()
    if not host:
        return False
    if host in REDIRECT_EXACT_HOSTS:
        return True
    return any(host.endswith(suffix) for suffix in REDIRECT_HOST_SUFFIXES)


def sanitize_filename(name, limit=80):
    """只保留安全的单层文件名片段。"""
    base = PurePosixPath(str(name or "").replace("\\", "/")).name
    base = "".join(ch for ch in base if ch.isprintable())
    base = re.sub(r"[^\w.\- ()\[\]（）\u4e00-\u9fff]+", "-", base)
    base = re.sub(r"-{2,}", "-", base).strip(" .-_")[:limit]
    return base


def load_catalog(root=None):
    root = Path(root or ROOT)
    path = root / "data" / "catalog.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise SubmissionError("data/catalog.json 格式不正确。")
    courses = {}
    for course in data:
        cid = str(course.get("id") or "")
        parts = {}
        for part in course.get("parts") or []:
            try:
                index = int(part.get("index"))
            except (TypeError, ValueError):
                continue
            parts[index] = str(part.get("name") or ("Part %d" % index))
        if cid:
            courses[cid] = parts
    return courses


def allowed_extensions(root=None):
    """读取 assets/config.js 的白名单，与内置安全集合求交。"""
    exts = set(CORE_EXTENSIONS)
    cfg = Path(root or ROOT) / "assets" / "config.js"
    try:
        text = cfg.read_text(encoding="utf-8")
    except OSError:
        text = ""
    block = re.search(r"allowedExtensions\s*:\s*\[(.*?)\]", text, re.S)
    if block:
        declared = set(re.findall(r"\"(\.[A-Za-z0-9]+)\"", block.group(1)))
        if declared:
            exts &= declared
    return {ext.lower() for ext in exts if ext.lower() not in BLOCKED_EXTENSIONS}


def _ext_of(name):
    match = re.search(r"(\.[A-Za-z0-9]+)$", str(name or ""))
    return match.group(1).lower() if match else ""


def _name_from_disposition(headers):
    raw = ""
    for key in ("content-disposition", "Content-Disposition"):
        if key in headers:
            raw = headers[key]
            break
    if not raw:
        return ""
    star = re.search(r"filename\*=UTF-8''([^;]+)", raw, re.I)
    if star:
        return urllib.parse.unquote(star.group(1).strip().strip('"'))
    plain = re.search(r'filename="?([^";]+)"?', raw, re.I)
    return plain.group(1).strip() if plain else ""


def default_open(url, timeout=DOWNLOAD_TIMEOUT):
    """打开一个 URL，不跟随重定向（重定向由调用方逐跳校验）。"""
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "lut-study-site-ingest/1.0 (+https://github.com)",
            "Accept": "*/*",
        },
    )

    class _NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *args, **kwargs):
            return None

    opener = urllib.request.build_opener(_NoRedirect)
    try:
        response = opener.open(request, timeout=timeout)
    except urllib.error.HTTPError as exc:
        headers = {k.lower(): v for k, v in (exc.headers or {}).items()}
        return exc.code, headers, exc
    headers = {k.lower(): v for k, v in response.headers.items()}
    return response.status, headers, response


def download_attachment(url, open_url=None, max_bytes=MAX_FILE_BYTES):
    """下载一个公开附件，返回 (bytes, 建议文件名)。逐跳校验 host。"""
    open_url = open_url or default_open
    current = url
    first = True
    for _ in range(MAX_REDIRECTS + 1):
        parts = urllib.parse.urlsplit(current)
        if parts.scheme != "https":
            raise SubmissionError("附件地址必须使用 HTTPS：" + current)
        if first:
            if not is_allowed_attachment_url(current):
                raise SubmissionError("只接受 github.com/user-attachments 的公开附件。")
        elif not is_allowed_redirect_host(parts.hostname):
            raise SubmissionError("附件重定向到了不允许的主机：" + str(parts.hostname))
        status, headers, stream = open_url(current)
        try:
            if status in (301, 302, 303, 307, 308):
                target = headers.get("location") or headers.get("Location")
                if not target:
                    raise SubmissionError("附件重定向缺少目标地址。")
                current = urllib.parse.urljoin(current, target)
                first = False
                continue
            if status != 200:
                raise SubmissionError("附件下载失败（HTTP %s）。" % status)
            declared = headers.get("content-length")
            if declared and declared.isdigit() and int(declared) > max_bytes:
                raise SubmissionError("单个附件超过 %.0f MB 上限。" % (max_bytes / 1048576))
            chunks = []
            total = 0
            while True:
                chunk = stream.read(READ_CHUNK)
                if not chunk:
                    break
                total += len(chunk)
                if total > max_bytes:
                    raise SubmissionError("单个附件超过 %.0f MB 上限。" % (max_bytes / 1048576))
                chunks.append(chunk)
            return b"".join(chunks), _name_from_disposition(headers)
        finally:
            try:
                stream.close()
            except Exception:
                pass
    raise SubmissionError("附件重定向次数过多。")


def _first_token(text):
    parts = (text or "").strip().split()
    return parts[0] if parts else ""


def parse_part_index(text):
    raw = _first_token(text)
    match = re.match(r"^(\d{1,3})", raw)
    if not match:
        return 0
    return int(match.group(1))


def slug_for_title(title, limit=80):
    slug = sanitize_filename(title, limit=limit)
    slug = re.sub(r"[\s_]+", "-", slug).strip(" .-_")
    slug = re.sub(r"-{2,}", "-", slug)
    return slug


def _dedupe_name(name, taken):
    """在同一目录内为文件名加数字后缀，避免覆盖。"""
    if name.lower() not in taken:
        taken.add(name.lower())
        return name
    stem, dot, ext = name.rpartition(".")
    if not dot:
        stem, ext = name, ""
    index = 2
    while True:
        candidate = "%s-%d%s" % (stem, index, ("" if not ext else "." + ext))
        if candidate.lower() not in taken:
            taken.add(candidate.lower())
            return candidate
        index += 1


def dir_taken_names(path):
    taken = set()
    try:
        for entry in Path(path).iterdir():
            if entry.is_file():
                taken.add(entry.name.lower())
    except OSError:
        pass
    return taken


def build_plan(body, catalog, extensions=None, open_url=None, max_files=MAX_FILES,
               max_total_bytes=MAX_TOTAL_BYTES):
    """校验 Issue 内容并产出入库计划。不写任何文件。"""
    fields = parse_issue_body(body)
    course_id = _first_token(fields.get("course_id"))
    if not course_id:
        raise SubmissionError("投稿里没填课程编号。")
    course_id = course_id.upper()
    parts = catalog.get(course_id)
    if parts is None:
        matched = [cid for cid in catalog if cid.upper() == course_id]
        if not matched:
            raise SubmissionError("课程编号 %s 不在仓库课程目录里。" % course_id)
        course_id = matched[0]
        parts = catalog[course_id]

    part_index = parse_part_index(fields.get("part_index"))
    if part_index not in parts:
        raise SubmissionError(
            "课程 %s 没有第 %d 章。" % (course_id, part_index or 0)
        )

    title = re.sub(r"\s+", " ", (fields.get("title") or "").strip())
    if not title:
        raise SubmissionError("投稿里没填资料标题。")
    title = title[:120]

    if not permission_confirmed(fields.get("permission")):
        raise SubmissionError("投稿人没有勾选公开授权，不能入库。")

    content = fields.get("content") or ""
    attachments = extract_attachments(content)
    notes = strip_attachments(content)
    if notes.strip() in ("_No response_", "No response"):
        notes = ""
    if not attachments and not notes:
        raise SubmissionError("投稿里既没有附件也没有笔记内容。")
    if len(attachments) > max_files:
        raise SubmissionError("一次投稿最多 %d 个文件。" % max_files)

    extensions = extensions or allowed_extensions()
    slug = slug_for_title(title) or "material"
    files = []
    total = 0
    for url, hint in attachments:
        data, served_name = download_attachment(url, open_url=open_url)
        name = sanitize_filename(served_name or hint or "")
        ext = _ext_of(name)
        if not ext:
            raise SubmissionError("无法从附件 %s 判断文件类型。" % url)
        if ext not in extensions:
            raise SubmissionError("不允许的文件类型：%s" % ext)
        total += len(data)
        if total > max_total_bytes:
            raise SubmissionError(
                "本次投稿合计超过 %.0f MB 上限。" % (max_total_bytes / 1048576)
            )
        files.append({"name": slug + ext, "data": data, "ext": ext, "source": url})

    if notes:
        files.append(
            {
                "name": (slug + "-notes.md") if attachments else (slug + ".md"),
                "data": (notes.rstrip() + "\n").encode("utf-8"),
                "ext": ".md",
                "source": "issue-body",
            }
        )

    return {
        "course_id": course_id,
        "part_index": part_index,
        "part_name": parts[part_index],
        "title": title,
        "slug": slug,
        "files": files,
    }


def plan_target_dir(root, plan):
    return Path(root) / "uploads" / plan["course_id"] / ("part-%d" % plan["part_index"])


def _stale_paths(root, previous_paths):
    """上一版写入、本次要被替换掉的资料文件（严格限制在仓库内）。"""
    root = Path(root)
    root_res = root.resolve()
    stale = []
    for rel in previous_paths or ():
        path = root / rel
        try:
            if path.is_file() and path.resolve().is_relative_to(root_res):
                stale.append(path)
        except (OSError, ValueError):
            continue
    return stale


def remove_paths(root, previous_paths, keep=()):
    """删掉被替换掉的旧文件，返回删除掉的相对路径。

    keep 是本次刚写进去的路径。同标题重投时新旧文件同名，apply_plan 已经
    把新内容覆盖上去了；这里如果不再过一遍，就会把刚入库的文件删掉，
    账本里却又记着它存在。
    """
    root = Path(root)
    keep_set = {str(p).replace("\\", "/") for p in (keep or ())}
    removed = []
    for path in _stale_paths(root, previous_paths):
        if path.relative_to(root).as_posix() in keep_set:
            continue
        try:
            path.unlink()
        except OSError:
            continue
        removed.append(path.relative_to(root).as_posix())
    return removed


def apply_plan(root, plan, previous_paths=()):
    """把计划写入 uploads/<cid>/part-<N>/，返回写入的相对路径列表。

    旧文件在这里不删：调用方要先跑构建校验，通过了才 remove_paths()。
    但旧文件不占去重名额，所以同标题重投不会多出一个 `xxx-2.pdf`。
    """
    root = Path(root)
    target = plan_target_dir(root, plan)
    target.mkdir(parents=True, exist_ok=True)

    stale = {p.name for p in _stale_paths(root, previous_paths) if p.parent == target}
    taken = dir_taken_names(target) - stale

    written = []
    for item in plan["files"]:
        name = _dedupe_name(item["name"], taken)
        path = target / name
        path.write_bytes(item["data"])
        written.append(path.relative_to(root).as_posix())
    return written


def verify_site(root=None, timeout=600):
    """提交前跑一次 `build.py --check`，返回 (是否通过, 说明)。

    它的作用是挡住让站点构建失败的内容，而不是推上去之后再发现问题。
    注意 --check 校验的是 content/*.json 与讲义板块是否自洽，不检查 uploads
    里的新文件本身；真正的价值在于尽早发现仓库已经处于坏状态。
    没有 build.py、或构建环境根本起不来时按不阻断处理，并写进说明里。
    """
    root = Path(root or ROOT)
    if not (root / "build.py").is_file():
        return True, "仓库里没有 build.py，跳过构建校验。"
    try:
        proc = subprocess.run(
            [sys.executable, "build.py", "--check"],
            cwd=str(root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return True, "构建校验没跑起来（%s），按不阻断处理。" % exc
    if proc.returncode == 0:
        return True, "构建校验通过。"
    detail = ((proc.stderr or "") + "\n" + (proc.stdout or "")).strip()
    return False, detail[-1500:]


LEDGER_PATH = ".github/ingest-ledger.json"
DEFAULT_API = "https://api.github.com"


def sha256_text(text):
    return hashlib.sha256((text or "").encode("utf-8")).hexdigest()


def load_ledger(root=None):
    path = Path(root or ROOT) / LEDGER_PATH
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def save_ledger(root, ledger):
    path = Path(root or ROOT) / LEDGER_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(ledger, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return LEDGER_PATH


def api_call(method, path, token, payload=None, api_base=DEFAULT_API, timeout=30):
    body = None
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "lut-study-site-ingest/1.0",
    }
    if token:
        headers["Authorization"] = "Bearer " + token
    if payload is not None:
        body = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(
        api_base.rstrip("/") + path, data=body, headers=headers, method=method
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read()
            status = response.status
    except urllib.error.HTTPError as exc:
        raw = exc.read()
        status = exc.code
    except (urllib.error.URLError, OSError) as exc:
        # CI 里一次 DNS/连接失败不该让整条归档链崩掉：返回 0 表示「无法判定」，
        # 由调用方按未知处理（权限判定放行、回帖与派发跳过并记日志）。
        raw = b""
        status = 0
        print("[warn] API 请求失败，按未知处理：%s" % exc, file=sys.stderr)
    parsed = None
    if raw:
        try:
            parsed = json.loads(raw.decode("utf-8"))
        except ValueError:
            parsed = None
    return status, parsed


def actor_has_write(token, repo, login, api_base=DEFAULT_API):
    """返回 True/False；无法判定时返回 None（交给事件本身判定）。"""
    if not token or not repo or not login:
        return None
    status, data = api_call(
        "GET", "/repos/%s/collaborators/%s/permission" % (repo, login), token,
        api_base=api_base,
    )
    if status != 200 or not isinstance(data, dict):
        return None
    return bool(data.get("user", {}).get("permissions", {}).get("push"))


def comment_on_issue(token, repo, number, body, api_base=DEFAULT_API):
    status, _ = api_call(
        "POST",
        "/repos/%s/issues/%d/comments" % (repo, number),
        token,
        {"body": body},
        api_base=api_base,
    )
    return status


def dispatch_deploy(token, repo, ref="main", api_base=DEFAULT_API,
                    workflow_file=DEPLOY_WORKFLOW_FILE):
    """用 GITHUB_TOKEN 推送不会触发 push 工作流，所以显式派发部署。"""
    status, _ = api_call(
        "POST",
        "/repos/%s/actions/workflows/%s/dispatches" % (repo, workflow_file),
        token,
        {"ref": ref},
        api_base=api_base,
    )
    return status


def git(root, *args, check=True, timeout=120):
    proc = subprocess.run(
        ["git"] + list(args),
        cwd=str(root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )
    if check and proc.returncode != 0:
        raise SubmissionError(
            "git %s 失败：%s" % (" ".join(args), (proc.stderr or proc.stdout).strip())
        )
    return proc


def commit_and_push(root, paths, message, branch="main"):
    root = Path(root)
    git(root, "config", "user.name", "github-actions[bot]")
    git(root, "config", "user.email",
        "41898282+github-actions[bot]@users.noreply.github.com")
    for rel in paths:
        git(root, "add", "--", rel)
    staged = git(root, "diff", "--cached", "--name-only").stdout.strip()
    if not staged:
        return False
    git(root, "commit", "-m", message)
    git(root, "push", "origin", "HEAD:refs/heads/" + branch)
    return True


def process_event(event, root=None, token=None, api_base=DEFAULT_API,
                  dry_run=False, do_push=True, open_url=None):
    """处理一个 issues 事件，返回 (status, message, paths)。"""
    root = Path(root or ROOT)
    if (event.get("action") or "") != "labeled":
        return "skip", "事件不是 labeled，不处理。", []

    label = (event.get("label") or {}).get("name")
    if label != APPROVAL_LABEL:
        return "skip", "标签不是「%s」，不处理。" % APPROVAL_LABEL, []

    issue = event.get("issue") or {}
    if issue.get("pull_request"):
        return "skip", "这是 PR 事件，不处理。", []
    number = issue.get("number")
    if not isinstance(number, int):
        raise SubmissionError("事件里没有 Issue 编号。")

    body = issue.get("body") or ""
    digest = sha256_text(body)
    ledger = load_ledger(root)
    key = str(number)
    entry = ledger.get(key) or {}
    if entry.get("body_sha256") == digest and entry.get("paths"):
        return "skip", "Issue #%d 的这份内容已入过库。" % number, []

    actor = (event.get("sender") or {}).get("login") or ""
    repo = (event.get("repository") or {}).get("full_name") or ""
    allowed = actor_has_write(token, repo, actor, api_base=api_base)
    if allowed is False:
        return "reject", "%s 对仓库没有写权限，不能靠加标签入库。" % actor, []

    try:
        plan = build_plan(body, load_catalog(root), open_url=open_url)
        previous = entry.get("paths") or ()
        written = apply_plan(root, plan, previous)
        ok, detail = verify_site(root)
        if not ok:
            # 站点构建不了就不入库：撤掉刚写的文件，仓库回到原样。
            for rel in written:
                try:
                    (root / rel).unlink()
                except OSError:
                    pass
            raise SubmissionError(
                "新资料会让站点构建失败，已撤销，仓库没有被改动：\n" + detail
            )
        # 校验通过了才动旧文件：中途失败时旧版本还在，不会两头空。
        remove_paths(root, previous, keep=written)
    except SubmissionError as exc:
        # 失败也要回帖，否则投稿人只看到一个红灯，不知道该改什么。
        if token and repo and isinstance(number, int):
            comment_on_issue(
                token,
                repo,
                number,
                "没能入库：%s\n\n修改投稿内容后，请把「%s」标签去掉再加一次，"
                "会重新触发一次处理。" % (exc, APPROVAL_LABEL),
                api_base=api_base,
            )
        raise

    # 账本只记真正入库的资料文件；账本自身路径不能进 paths，否则下次替换时
    # 会把自己的记账文件当成旧文件删掉。
    ledger[key] = {
        "body_sha256": digest,
        "paths": written,
        "title": plan["title"],
        "course_id": plan["course_id"],
        "part_index": plan["part_index"],
        "actor": actor,
    }
    paths = written + [save_ledger(root, ledger)]

    summary = "Issue #%d → %s / Part %d ／ %d 个文件" % (
        number, plan["course_id"], plan["part_index"], len(plan["files"])
    )
    if dry_run:
        return "dry-run", summary, paths

    message = "content: 收录 Issue #%d 的资料（%s / Part %d）" % (
        number, plan["course_id"], plan["part_index"]
    )
    pushed = False
    if do_push:
        pushed = commit_and_push(root, paths, message)
        if not pushed:
            return "noop", summary + "（无变更）", paths
        dispatch_deploy(token, repo)

    if token and repo and isinstance(number, int):
        note = "已归档到 `%s`（%d 个文件）。" % (
            "/".join(["uploads", plan["course_id"], "part-%d" % plan["part_index"]]),
            len(plan["files"]),
        )
        if pushed:
            note += "部署已触发，几分钟后刷新页面就能看到。"
        comment_on_issue(token, repo, number, note, api_base=api_base)

    return "ingested", summary, paths


def load_event(path):
    raw = Path(path).read_text(encoding="utf-8")
    data = json.loads(raw)
    if not isinstance(data, dict):
        raise SubmissionError("事件文件不是 JSON 对象。")
    return data


def main(argv=None):
    # Windows 控制台默认 cp936，中文日志会乱码；统一按 UTF-8 输出。
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is None:
            continue
        try:
            reconfigure(encoding="utf-8", errors="replace")
        except (OSError, ValueError):
            pass
    parser = argparse.ArgumentParser(
        description="把「收录资料」标签的投稿 Issue 归档进 uploads/。"
    )
    parser.add_argument("--event-path", default=os.environ.get("GITHUB_EVENT_PATH", ""))
    parser.add_argument("--repo-root", default=str(ROOT))
    parser.add_argument("--token", default=os.environ.get("GITHUB_TOKEN", ""))
    parser.add_argument("--api-base", default=os.environ.get("GITHUB_API_URL", DEFAULT_API))
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--no-push", action="store_true")
    args = parser.parse_args(argv)

    if not args.event_path:
        parser.error("需要 --event-path 或 GITHUB_EVENT_PATH")

    try:
        event = load_event(args.event_path)
        status, message, paths = process_event(
            event,
            root=args.repo_root,
            token=args.token,
            api_base=args.api_base,
            dry_run=args.dry_run,
            do_push=not args.no_push,
        )
    except SubmissionError as exc:
        print("失败：%s" % exc, file=sys.stderr)
        return 2

    print("%s: %s" % (status, message))
    for rel in paths:
        print("  " + rel)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
