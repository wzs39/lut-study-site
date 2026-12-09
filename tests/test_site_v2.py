"""Contract and Playwright E2E tests for study-site-v2."""
from __future__ import annotations

import functools
import http.server
import json
import re
import socketserver
import subprocess
import sys
import threading
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest
import yaml
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
CONTENT = ROOT / "content"
CSS_PATH = ROOT / "src" / "styles" / "app.css"


def _hex_to_rgb(hex_color: str) -> tuple[float, float, float]:
    h = hex_color.lstrip("#")
    return tuple(int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4))  # type: ignore[return-value]


def _rel_luminance(rgb: tuple[float, float, float]) -> float:
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (lin(x) for x in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _contrast_ratio(c1: str, c2: str) -> float:
    l1 = _rel_luminance(_hex_to_rgb(c1))
    l2 = _rel_luminance(_hex_to_rgb(c2))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


class _QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:  # noqa: A002
        return


@pytest.fixture(scope="module")
def built_site() -> Path:
    res = subprocess.run(
        [sys.executable, str(ROOT / "ssg" / "build.py"), "--check"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert res.returncode == 0, f"build.py --check failed:\n{res.stdout}\n{res.stderr}"
    assert DIST.is_dir(), "dist/ was not generated"
    return DIST


@pytest.fixture(scope="module")
def site_url(built_site: Path):
    handler = functools.partial(_QuietHandler, directory=str(built_site))
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as httpd:
        port = httpd.server_address[1]
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{port}"
        finally:
            httpd.shutdown()


def test_build_check_and_html_contracts(built_site: Path) -> None:
    assert (built_site / "submit.html").is_file(), "Missing built submit.html"
    assert (built_site / "course.html").is_file(), "Missing built dynamic course.html shell"
    assert (built_site / "admin.html").is_file(), "Missing built admin.html shell"
    assert (built_site / "review.html").is_file(), "Missing built review.html"
    assert (built_site / "review.html").stat().st_size < 35 * 1024, (
        f"review.html too large: {(built_site / 'review.html').stat().st_size} B (budget < 35 KB)"
    )

    assert (built_site / "assets" / "submit-catalog.json").is_file(), "Missing submit-catalog.json"
    assert (built_site / "assets" / "runtime-config.json").is_file(), "Missing runtime-config.json"
    assert (built_site / "assets" / "submit.js").is_file(), "Missing assets/submit.js"
    assert (built_site / "assets" / "community.js").is_file(), "Missing assets/community.js"
    assert (built_site / "assets" / "course-dynamic.js").is_file(), "Missing assets/course-dynamic.js"
    assert (built_site / "assets" / "admin.js").is_file(), "Missing assets/admin.js"

    # Legacy monolithic JSON assets must be retired
    assert not (built_site / "assets" / "search-data.json").exists(), "Legacy search-data.json must not exist"
    assert not (built_site / "assets" / "practice-data.json").exists(), "Legacy practice-data.json must not exist"

    html_files = sorted(built_site.rglob("*.html"))
    assert len(html_files) >= 150, f"Expected >=150 HTML files in dist/, got {len(html_files)}"

    sizes = [p.stat().st_size for p in html_files]
    avg_size = sum(sizes) / len(sizes)
    assert avg_size < 75 * 1024, f"Average HTML size {avg_size:.0f} B exceeds 75 KB budget"

    for p in html_files:
        text = p.read_text(encoding="utf-8")
        assert "待迁移" not in text, f"Found leftover placeholder '待迁移' in {p.relative_to(built_site)}"
        soup = BeautifulSoup(text, "html.parser")
        assert not soup.find("style"), f"Inline <style> found in {p.relative_to(built_site)}"

        inline_scripts = [s for s in soup.find_all("script") if not s.get("src")]
        assert len(inline_scripts) == 1, (
            f"Expected exactly 1 anti-FOUC inline script in {p.relative_to(built_site)}, got {len(inline_scripts)}"
        )
        inline_bytes = len((inline_scripts[0].string or inline_scripts[0].get_text()).encode("utf-8"))
        assert inline_bytes < 300, (
            f"Inline script in {p.relative_to(built_site)} is {inline_bytes} B (>= 300 B)"
        )

        nav_links = soup.select("header.topbar .nav-link")
        assert len(nav_links) == 3, (
            f"Expected 3 .nav-link items in {p.relative_to(built_site)}, got {len(nav_links)}"
        )

        assert soup.find("link", rel="stylesheet", href=re.compile(r"assets/app\.css$")), (
            f"Missing external app.css link in {p.relative_to(built_site)}"
        )
        assert soup.find("script", src=re.compile(r"assets/app\.js$"), defer=True), (
            f"Missing deferred app.js script in {p.relative_to(built_site)}"
        )
        assert soup.find("script", src=re.compile(r"assets/community\.js$"), defer=True), (
            f"Missing deferred community.js script in {p.relative_to(built_site)}"
        )

        submit_script = soup.find("script", src=re.compile(r"assets/submit\.js$"))
        if p == built_site / "submit.html":
            assert submit_script and submit_script.get("defer") is not None, (
                "submit.html must load deferred assets/submit.js"
            )
        else:
            assert submit_script is None, f"submit.js should only load on submit.html, found in {p.relative_to(built_site)}"

        dyn_script = soup.find("script", src=re.compile(r"assets/course-dynamic\.js$"))
        if p == built_site / "course.html":
            assert dyn_script and dyn_script.get("defer") is not None, (
                "course.html must load deferred assets/course-dynamic.js"
            )
        else:
            assert dyn_script is None, f"course-dynamic.js should only load on course.html, found in {p.relative_to(built_site)}"

        admin_script = soup.find("script", src=re.compile(r"assets/admin\.js$"))
        if p == built_site / "admin.html":
            assert admin_script and admin_script.get("defer") is not None, (
                "admin.html must load deferred assets/admin.js"
            )
        else:
            assert admin_script is None, f"admin.js should only load on admin.html, found in {p.relative_to(built_site)}"

        # Reject literal HTML sup/sub leaked into <code> spans and literal backticks in .example-label
        for code_el in soup.find_all("code"):
            txt = code_el.get_text()
            assert "<sup" not in txt and "<sub" not in txt, (
                f"Literal <sup>/<sub> inside <code> in {p.relative_to(built_site)}: {txt!r}"
            )
        for lbl in soup.select(".example-label"):
            txt = lbl.get_text()
            assert "`" not in txt, (
                f"Literal backtick inside .example-label in {p.relative_to(built_site)}: {txt!r}"
            )

        # Reject orphaned SVG child elements rendered outside <svg>
        for svg_child in soup.find_all(["rect", "text", "path", "circle", "line", "polygon"]):
            assert svg_child.find_parent("svg") is not None, (
                f"Orphaned <{svg_child.name}> outside <svg> in {p.relative_to(built_site)}"
            )

        # Verify every internal relative href/src resolves inside dist/
        for tag in soup.find_all(["a", "link", "script", "img"]):
            attr = "href" if tag.name in ("a", "link") else "src"
            val = tag.get(attr)
            if not val or val.startswith(("http://", "https://", "mailto:", "javascript:", "#", "data:")):
                continue
            target_path = val.split("#", 1)[0].split("?", 1)[0]
            if not target_path:
                continue
            resolved = (p.parent / target_path).resolve()
            assert resolved.exists(), f"Broken link {val!r} in {p.relative_to(built_site)}"


def test_content_guardrails() -> None:
    md_files = sorted(CONTENT.rglob("*.md"))
    assert len(md_files) >= 135, f"Expected >=135 v2 markdown files, got {len(md_files)}"
    banned_phrases = ("课件指出", "课件称它为", "课件列了", "本机核验", "TODO", "TBD", "// ...")
    latex_re = re.compile(r"(?<!\\)\$[^$\n]{1,120}\$|\$\$|\\(?:frac|Delta|ln|text)\b")
    svg_re = re.compile(r"<svg\b.*?</svg>", re.S | re.I)
    tag_re = re.compile(r"<[^>]+>")
    code_re = re.compile(r"```.*?```|`[^`\n]+`", re.S)
    seen_archetypes: set[str] = set()
    handcrafted_count = 0
    migrated_files: list[str] = []

    for p in md_files:
        raw = p.read_text(encoding="utf-8").replace("\r\n", "\n")
        assert raw.startswith("---\n"), f"Missing opening YAML frontmatter in {p}"
        end = raw.find("\n---\n", 4)
        assert end > 0, f"Missing closing YAML frontmatter in {p}"
        meta = yaml.safe_load(raw[4:end])
        assert isinstance(meta, dict), f"Invalid frontmatter in {p}"
        body = raw[end + 5 :].strip()

        archetype = meta.get("archetype")
        quality = meta.get("quality", "handcrafted")
        seen_archetypes.add(str(archetype))
        practice = meta.get("practice") or []
        prose_only = re.sub(r"\s+", " ", tag_re.sub(" ", svg_re.sub("", body))).strip()
        prose_len = len(prose_only)

        h2_count = len(re.findall(r"^##\s+", body, flags=re.M))
        h3_count = len(re.findall(r"^###\s+", body, flags=re.M))

        if quality == "migrated":
            migrated_files.append(str(p.relative_to(ROOT)))
            assert 1 <= h2_count <= 8, f"Expected 1-8 h2 sections in migrated {p}, got {h2_count}"
            assert h2_count + h3_count <= 32, f"Too many headings ({h2_count + h3_count}) in migrated {p}"
            assert prose_len >= 500, f"Migrated prose too short ({prose_len}) in {p}"
        else:
            handcrafted_count += 1
            assert 3 <= h2_count <= 6, f"Expected 3-6 h2 sections, got {h2_count} in {p}"
            assert h2_count + h3_count <= 24, f"Too many headings ({h2_count + h3_count}) in {p}"
            if archetype == "stem":
                assert 4500 <= prose_len <= 14000, f"STEM prose {prose_len} out of [4500, 14000] in {p}"
                assert len(practice) >= 5, f"STEM practice count {len(practice)} < 5 in {p}"
                assert len(re.findall(r'class=["\']deep-dive["\']', body)) >= 2, f"STEM needs >=2 deep-dive blocks in {p}"
                assert len(re.findall(r'class=["\']worked-example["\']', body)) >= 1, f"STEM needs >=1 worked-example in {p}"
            elif archetype == "language":
                assert 2500 <= prose_len <= 10000, f"Language prose {prose_len} out of [2500, 10000] in {p}"
                assert len(practice) >= 4, f"Language practice count {len(practice)} < 4 in {p}"
                assert len(re.findall(r'class=["\']deep-dive["\']', body)) >= 1, f"Language needs >=1 deep-dive block in {p}"
                assert len(re.findall(r'class=["\']worked-example["\']', body)) >= 1, f"Language needs >=1 worked-example in {p}"
            elif archetype == "guide":
                assert 1500 <= prose_len <= 5000, f"Guide prose {prose_len} out of [1500, 5000] in {p}"
            else:
                raise AssertionError(f"Unknown archetype {archetype!r} in {p}")

        checkable = code_re.sub("", svg_re.sub("", body))
        assert not latex_re.search(checkable), f"Raw LaTeX found in {p}"
        for phrase in banned_phrases:
            assert phrase not in raw, f"Banned phrase {phrase!r} found in {p}"

        # Regression guardrails for Stage 1 & Stage 2 migration/errata fixes
        assert "[array" not in raw, f"Unconverted [array TeX matrix remnant in {p}"
        assert "HCHCP" not in raw, f"Line-wrap typo 'HCHCP' found in {p}"

        placeholder_prompt_re = re.compile(r"^(?:练习\s*\d+|(?:参考)?答案与思路)$")
        placeholder_answer_re = re.compile(r"^请对照本讲例题与讲义正文核对。?$")
        seen_answers: set[str] = set()
        for idx, item in enumerate(practice, 1):
            prompt = str(item.get("prompt") or "").strip()
            ans = str(item.get("answer") or "").strip()
            assert prompt and not placeholder_prompt_re.match(prompt), (
                f"Placeholder or empty practice prompt in {p} q{idx}: {prompt!r}"
            )
            assert ans and not placeholder_answer_re.match(ans), (
                f"Placeholder or empty practice answer in {p} q{idx}: {ans!r}"
            )
            assert ans not in seen_answers, (
                f"Duplicate practice answer in {p} q{idx}: {ans[:60]!r}"
            )
            seen_answers.add(ans)

    assert len(migrated_files) == 0, f"Expected 0 lectures with quality == 'migrated', got {migrated_files}"
    assert handcrafted_count >= 143, f"Expected >=143 handcrafted lectures, got {handcrafted_count}"
    assert seen_archetypes == {"stem", "language", "guide"}, f"Missing archetypes: {seen_archetypes}"


def test_css_tokens_and_no_slop_gradients(built_site: Path) -> None:
    css = CSS_PATH.read_text(encoding="utf-8")
    assert "linear-gradient" not in css, "Forbidden linear-gradient in app.css"
    assert "@media print" in css, "Missing @media print rules in app.css"
    assert "@page" in css and "A4" in css, "Missing @page A4 print rule in app.css"

    assert (built_site / "assets" / "app.css").is_file()
    assert (built_site / "assets" / "app.js").is_file()
    search_core = built_site / "assets" / "search-core.json"
    manifest_file = built_site / "assets" / "shards" / "manifest.json"
    assert search_core.is_file(), "Missing assets/search-core.json"
    assert search_core.stat().st_size < 80 * 1024, (
        f"search-core.json too large: {search_core.stat().st_size} B (budget < 80 KB)"
    )
    assert manifest_file.is_file(), "Missing assets/shards/manifest.json"

    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    courses = manifest.get("courses", [])
    assert len(courses) == 15, f"Expected 15 courses in shards manifest, got {len(courses)}"
    for entry in courses:
        cid = entry["id"]
        shard_path = built_site / "assets" / "shards" / f"course-{cid}.json"
        assert shard_path.is_file(), f"Missing course shard: {shard_path}"
        assert shard_path.stat().st_size < 300 * 1024, (
            f"course-{cid}.json too large: {shard_path.stat().st_size} B (budget < 300 KB)"
        )
        shard_data = json.loads(shard_path.read_text(encoding="utf-8"))
        for cw in shard_data.get("courseware", []):
            rel = str(cw.get("rel", ""))
            name = str(cw.get("name", ""))
            assert not re.search(r"(?:^|/)submissions(?:/|$)|zishuo|004027128", rel + " " + name, re.I), (
                f"Private path leaked into shard course-{cid}.json: {rel!r}"
            )

    # Check key WCAG AA contrast pairs (>= 4.5:1)
    assert _contrast_ratio("#18181b", "#fafaf8") >= 12.0
    assert _contrast_ratio("#1d4ed8", "#ffffff") >= 6.0
    assert _contrast_ratio("#92400e", "#fef3c7") >= 6.0
    assert _contrast_ratio("#e4e4e7", "#111317") >= 12.0
    assert _contrast_ratio("#60a5fa", "#181b21") >= 5.5
    assert _contrast_ratio("#fbbf24", "#2e2310") >= 7.0


def test_e2e_user_flows_desktop_and_mobile(site_url: str, built_site: Path, tmp_path: Path) -> None:
    search_core = json.loads((built_site / "assets" / "search-core.json").read_text(encoding="utf-8"))
    manifest = json.loads((built_site / "assets" / "shards" / "manifest.json").read_text(encoding="utf-8"))
    assert search_core.get("items"), "search-core.json has no items"
    total_practice = sum(int(c.get("practiceCount", 0)) for c in manifest.get("courses", []))
    assert total_practice >= 100, f"Expected >= 100 practice cards across shards, got {total_practice}"

    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            # 1. Desktop 1440x900
            ctx = browser.new_context(viewport={"width": 1440, "height": 900}, accept_downloads=True)
            page = ctx.new_page()
            errors: list[str] = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)

            page.goto(f"{site_url}/index.html", wait_until="networkidle")
            assert page.locator(".course-row").count() == 15
            first_row = page.locator(".course-row").first
            assert first_row.is_visible()
            box = first_row.bounding_box()
            assert box is not None and box["y"] < 900, f"Course row pushed below fold on desktop: {box}"
            assert "HEBUT" in first_row.inner_text() or "LUT" in first_row.inner_text()
            assert "2025-2026" in first_row.inner_text()

            # Home status x category filters
            page.click('[data-status-filter="archived"]')
            assert page.locator(".course-row:visible").count() == 0
            page.click('[data-status-filter="active"]')
            assert page.locator(".course-row:visible").count() == 15
            page.click('.filter-btn[data-cat="v2"]')
            assert page.locator(".course-row:visible").count() == 15
            page.click('[data-status-filter="all"]')
            page.click('.filter-btn[data-cat="all"]')
            assert page.locator(".course-row:visible").count() == 15

            # Ctrl+K command palette (core + sharded exam/heading items)
            page.keyboard.press("Control+k")
            assert page.locator("#cmd-modal").evaluate("el => el.open")
            page.fill("#cmd-input", "补码")
            page.wait_for_function(
                "() => document.querySelectorAll('#cmd-results a').length >= 1 && "
                "Array.from(document.querySelectorAll('#cmd-results a')).some(a => a.textContent.includes('必考') || a.textContent.includes('易错') || a.textContent.includes('补码'))"
            )
            page.keyboard.press("Escape")

            # Offline Local JSON backup export + import merge in #sync-modal
            page.click('[data-open-sync]')
            assert page.locator("#sync-modal").evaluate("el => el.open")
            with page.expect_download() as dl_info:
                page.click("#backup-export-btn")
            download = dl_info.value
            assert download.suggested_filename.startswith("lut-study-backup-")
            exported_path = tmp_path / "exported_backup.json"
            download.save_as(str(exported_path))
            exported_data = json.loads(exported_path.read_text(encoding="utf-8"))
            assert "lectures" in exported_data and "practice" in exported_data

            import_payload = {
                "schema": "lut-v2-learning-1",
                "version": 2,
                "lectures": {
                    "86/w2-number-systems": {
                        "status": "review",
                        "title": "第 2 周 · 数制与进制转换",
                        "url": "c/86/w2-number-systems.html",
                        "courseName": "计算机基础与数字逻辑",
                        "updatedAt": 9999999999999,
                    }
                },
                "practice": {},
                "lastLecture": None,
            }
            import_file = tmp_path / "import_backup.json"
            import_file.write_text(json.dumps(import_payload, ensure_ascii=False), encoding="utf-8")
            page.set_input_files("#backup-import-input", str(import_file))
            page.wait_for_function(
                "() => (document.getElementById('backup-status')?.textContent || '').includes('已成功合并导入')"
            )
            stored_after_import = page.evaluate("() => window.LUTStore.readStore()")
            assert stored_after_import["lectures"]["86/w2-number-systems"]["status"] == "review"
            page.click('#sync-modal [data-close-modal]')
            assert not page.locator("#sync-modal").evaluate("el => el.open")

            # Dark mode toggle
            assert page.locator("html").get_attribute("data-theme") == "light"
            page.click("#theme-toggle")
            assert page.locator("html").get_attribute("data-theme") == "dark"
            assert page.evaluate("localStorage.getItem('lut-v2-theme')") == "dark"

            # Prev/Next lecture navigation in c/86 (w2 -> w3 -> w4 -> w3) & #read-progress & print/errata strip
            page.goto(f"{site_url}/c/86/w2-number-systems.html", wait_until="networkidle")
            page.locator(".lecture-pager a.is-next").click()
            page.wait_for_url("**/c/86/w3-signed-numbers-and-float.html")
            assert page.locator("html").get_attribute("data-theme") == "dark"
            errata_href = page.locator("#errata-btn").get_attribute("href") or ""
            assert "template=errata.yml" in errata_href
            assert "lecture_id=86/w3-signed-numbers-and-float" in errata_href or "lecture_id=86%2Fw3-signed-numbers-and-float" in errata_href
            page.evaluate("(() => { window.__printed = 0; window.print = () => { window.__printed += 1; }; })()")
            page.click("#print-cheat-btn")
            assert page.evaluate("window.__printed") == 1

            page.evaluate("window.scrollTo(0, 600)")
            page.wait_for_function("parseFloat(document.getElementById('read-progress').style.width || '0') > 0")
            page.click('[data-lecture-status="mastered"]')
            page.click('.practice-item >> nth=0 >> [data-q-status="wrong"]')
            page.click("#focus-toggle")
            assert page.locator("html").evaluate("el => el.classList.contains('focus-reading')")
            page.keyboard.press("Escape")
            assert not page.locator("html").evaluate("el => el.classList.contains('focus-reading')")
            page.keyboard.press("]")
            page.wait_for_url("**/c/86/w4-character-encoding.html")
            page.keyboard.press("[")
            page.wait_for_url("**/c/86/w3-signed-numbers-and-float.html")

            # Homepage continue bar & course progress hydration
            page.goto(f"{site_url}/index.html", wait_until="networkidle")
            assert page.locator("#continue-bar").is_visible()
            assert "已掌握 1 / " in page.locator('[data-course-progress="86"]').inner_text()

            # Course overview page + #courseware-hub R2 drawer
            page.goto(f"{site_url}/c/86/index.html", wait_until="networkidle")
            assert page.locator(".chapter-item a").count() >= 14
            page.click("#courseware-hub summary")
            page.wait_for_selector("#courseware-list .cw-item a")
            cw_hrefs = page.eval_on_selector_all(
                "#courseware-list .cw-item a.cw-name",
                "els => els.map(e => e.getAttribute('href') || '')",
            )
            assert len(cw_hrefs) >= 10
            for href in cw_hrefs:
                assert href.startswith("https://pub-38a7790f275347929341e0a0a8d5f151.r2.dev/courseware/"), (
                    f"Unexpected courseware R2 href: {href}"
                )
                assert not re.search(r"submissions|zishuo|004027128", href, re.I), (
                    f"Private marker in courseware link: {href}"
                )

            # Sampled upgraded handcrafted lectures across all newly upgraded courses (desktop dark & light)
            upgraded_samples = (
                "/c/62/t1-preliminaries-functions.html",
                "/c/80/ch1-parametric-curves.html",
                "/c/30332/ai-in-studies.html",
                "/c/30352/ch01-env-basics.html",
                "/c/30352/ch09-files-csv.html",
                "/c/30352/ch13-recursion-complexity.html",
                "/c/30352/ch13-sorting-analysis.html",
                "/c/30361/l01-course-and-se-overview.html",
                "/c/30361/l09-project-management-and-planning.html",
                "/c/30361/l14-iso-quality-and-learning-diary.html",
                "/c/30565/cardinality-countable-sets.html",
                "/c/30565/combinatorics-counting.html",
                "/c/30565/l12-self-explanation-boolean-matrices.html",
                "/c/30565/l13-linear-systems-inverse.html",
                "/c/86/w1-introduction.html",
                "/c/33295/t1-tervehdykset.html",
                "/c/34583/t1-intro-numbers.html",
                "/c/34583/t7-verb-types-1-6.html",
                "/c/32632/l1-launch-self-intro.html",
                "/c/32667/p1-course-ipa.html",
                "/c/29911/c1-mooc-path.html",
                "/c/29913/c1-course-essay-task.html",
                "/c/30331/degree-structure-psp.html",
            )
            for expected_theme in ("dark", "light"):
                if page.locator("html").get_attribute("data-theme") != expected_theme:
                    page.click("#theme-toggle")
                for slug_path in upgraded_samples:
                    page.goto(f"{site_url}{slug_path}", wait_until="networkidle")
                    assert page.locator("html").get_attribute("data-theme") == expected_theme
                    assert page.locator("article.prose h2").count() >= 3
                    overflow = page.evaluate("document.documentElement.scrollWidth > window.innerWidth")
                    assert not overflow, f"Desktop ({expected_theme}) horizontal overflow at {slug_path}"
                    topbar_h = page.locator("header.topbar").bounding_box()["height"]
                    assert topbar_h <= 62, f"Desktop ({expected_theme}) topbar too tall at {slug_path}: {topbar_h}px"

            # Review page: sharded Course x Tier x due x wrong filters, SM-2 flashcard progression, & print button
            page.goto(f"{site_url}/review.html", wait_until="networkidle")
            assert page.locator(".review-course-filters [data-course-filter]").count() >= 10
            page.wait_for_function("() => document.querySelectorAll('#review-exam-list .exam-item').length >= 100")
            total_exam = page.locator("#review-exam-list .exam-item").count()
            assert total_exam >= 100

            page.click('[data-course-filter="86"]')
            page.wait_for_function(
                "() => document.querySelectorAll('#review-exam-list .exam-item').length >= 10 && "
                "document.querySelectorAll('#review-exam-list .exam-item[data-course-id=\"30361\"]').length === 0"
            )
            page.click('[data-tier-filter="must"]')
            page.wait_for_function(
                "() => document.querySelectorAll('#review-exam-list .exam-item[data-course-id=\"86\"][data-tier=\"must\"]').length >= 1 && "
                "document.querySelectorAll('#review-exam-list .exam-item[data-tier=\"warn\"]').length === 0"
            )
            page.click('[data-course-filter="33295"]')
            page.click('[data-tier-filter="warn"]')
            page.wait_for_function(
                "() => document.querySelectorAll('#review-exam-list .exam-item[data-course-id=\"33295\"][data-tier=\"warn\"]').length >= 1 && "
                "document.querySelectorAll('#review-exam-list .exam-item[data-course-id=\"86\"]').length === 0"
            )

            # Print button
            page.evaluate("(() => { window.__revPrinted = 0; window.print = () => { window.__revPrinted += 1; }; })()")
            page.click("#review-print-btn")
            assert page.evaluate("window.__revPrinted") == 1

            # Due & wrong filters
            page.click('[data-course-filter="all"]')
            page.click('[data-tier-filter="due"]')
            page.wait_for_selector("#wrong-practice-list .exam-item")
            assert page.locator("#wrong-practice-list .exam-item").count() >= 1
            page.click('[data-tier-filter="wrong"]')
            page.wait_for_selector("#wrong-practice-list .exam-item")
            assert page.locator("#wrong-practice-list .exam-item").count() >= 1

            # Flashcard modal opens, flips, and writes SM-2-lite interval/nextReviewAt
            page.click("#flashcard-launch")
            assert page.locator("#flashcard-modal").evaluate("el => el.open")
            page.wait_for_function("document.querySelector('#fc-prompt') && document.querySelector('#fc-prompt').textContent.trim().length > 0")
            assert page.locator("#fc-hint").is_hidden()
            page.click('#flashcard-modal [data-fc="hint"]')
            assert page.locator("#fc-hint").is_visible()
            assert page.locator("#fc-answer").is_hidden()
            page.click('#flashcard-modal [data-fc="answer"]')
            assert page.locator("#fc-answer").is_visible()
            page.click('#flashcard-modal [data-fc="mastered"]')
            sm2_ok = page.evaluate(
                """() => {
                    const st = window.LUTStore.readStore();
                    return Object.values(st.practice || {}).some(e => e && e.status === 'mastered' && e.reps >= 1 && e.intervalDays >= 1 && e.nextReviewAt > Date.now());
                }"""
            )
            assert sm2_ok, "Flashcard mastered action did not persist SM-2-lite fields"
            page.click('#flashcard-modal [data-fc="close"] >> nth=1')
            assert not page.locator("#flashcard-modal").evaluate("el => el.open")

            # Note submission flow: unselected placeholder, prefill, file upload, existing <-> new toggle, preview & Issue URL
            submit_catalog = json.loads((built_site / "assets" / "submit-catalog.json").read_text(encoding="utf-8"))
            course_86 = next(c for c in submit_catalog["courses"] if c["id"] == "86")
            target_chapter = course_86["chapters"][0]

            # Unselected course chapter placeholder check
            page.goto(f"{site_url}/submit.html", wait_until="networkidle")
            page.wait_for_function(
                "() => document.querySelector('#submit-chapter-select').textContent.includes('请先选择目标课程')"
            )

            page.goto(f"{site_url}/submit.html?course=86&chapter={target_chapter}", wait_until="networkidle")
            assert page.locator("header.topbar .nav-link").count() == 3
            assert page.locator("header.topbar").bounding_box()["height"] <= 62
            assert not page.evaluate("document.documentElement.scrollWidth > window.innerWidth")
            assert page.locator("#submit-course").input_value() == "86"
            page.wait_for_function(
                "(expected) => document.querySelector('#submit-chapter-select').value === expected",
                arg=target_chapter,
            )
            assert page.locator("#submit-github-btn").get_attribute("aria-disabled") == "true"

            # Toggle existing <-> new chapter + duplicate chapter warning
            page.check("#mode-new")
            assert page.locator("#new-chapter-wrap").is_visible()
            page.fill("#submit-new-chapter", target_chapter)
            assert page.locator("#chapter-dup-hint").is_visible()
            page.fill("#submit-new-chapter", "第 99 章 测试新章节")
            assert page.locator("#chapter-dup-hint").is_hidden()

            page.check("#mode-existing")
            assert page.locator("#existing-chapter-wrap").is_visible()
            page.fill("#submit-title", "二进制补码快速验算")
            page.fill("#submit-tldr", "用补码取反加一验证溢出边界")
            page.fill("#submit-author", "测试同学")
            page.check("#submit-consent")
            assert page.locator("#submit-github-btn").get_attribute("aria-disabled") == "true"

            # Multi-format upload: valid .pdf + .py enables submission without 60-char body
            pdf_file = tmp_path / "Lecture3_Notes.pdf"
            pdf_file.write_bytes(b"%PDF-1.4\n%fake pdf\n")
            py_file = tmp_path / "binary_check.py"
            py_file.write_text("print(bin(42))\n", encoding="utf-8")
            md_file = tmp_path / "extra_note.md"
            md_file.write_text("## 导入补充说明\n\n这是从本地 Markdown 文件导入的测试段落。\n", encoding="utf-8")
            exe_file = tmp_path / "malware.exe"
            exe_file.write_bytes(b"MZfake")

            page.set_input_files("#submit-files", [str(pdf_file), str(py_file)])
            assert page.locator("#submit-file-list .file-chip").count() == 2
            assert page.locator("#submit-file-error").is_hidden()
            assert page.locator("#submit-github-btn").get_attribute("aria-disabled") == "false"
            file_issue_href = page.locator("#submit-github-btn").get_attribute("href") or ""
            assert "attachments=" in file_issue_href
            assert "Lecture3_Notes.pdf" in file_issue_href
            assert "binary_check.py" in file_issue_href

            # Blocked extension shows #submit-file-error and rejects the file
            page.set_input_files("#submit-files", [str(exe_file)])
            assert page.locator("#submit-file-error").is_visible()
            assert "malware.exe" in page.locator("#submit-file-error").inner_text()
            assert "malware.exe" not in page.locator("#submit-file-list").inner_text()

            # .md file chip import button loads text into #submit-body (async File.text())
            page.set_input_files("#submit-files", [str(md_file)])
            page.locator(".file-import-btn").first.click()
            page.wait_for_function(
                "() => document.querySelector('#submit-body').value.includes('导入补充说明')"
            )

            page.click("#fill-template-btn")
            page.click("#tab-preview")
            assert page.locator("#submit-preview").is_visible()
            assert page.locator("#submit-preview h2").count() >= 1

            assert page.locator("#submit-github-btn").get_attribute("aria-disabled") == "false"
            issue_href = page.locator("#submit-github-btn").get_attribute("href") or ""
            assert issue_href.startswith("https://github.com/wzs39/lut-study-site/issues/new?")
            for expected_param in (
                "template=submit-note.yml",
                "course_id=86",
                "chapter_mode=existing",
                "chapter_name=",
                "note_title=",
                "tldr=",
                "author=",
            ):
                assert expected_param in issue_href, f"Missing {expected_param!r} in {issue_href}"
            assert not page.locator("#submit-download-btn").is_disabled()
            assert not page.locator("#submit-copy-btn").is_disabled()

            assert not errors, f"Desktop console/page errors: {errors}"
            ctx.close()

            # 2. Mobile 390x844
            mctx = browser.new_context(viewport={"width": 390, "height": 844})
            mpage = mctx.new_page()
            merrors: list[str] = []
            mpage.on("pageerror", lambda e: merrors.append(str(e)))
            mpage.on("console", lambda m: merrors.append(m.text) if m.type == "error" else None)

            for path in (
                "/index.html",
                "/c/62/index.html",
                "/c/62/t1-preliminaries-functions.html",
                "/c/80/index.html",
                "/c/80/ch1-parametric-curves.html",
                "/c/30332/ai-in-studies.html",
                "/c/86/w1-introduction.html",
                "/c/86/w2-number-systems.html",
                "/c/86/w3-signed-numbers-and-float.html",
                "/c/86/w4-character-encoding.html",
                "/c/30361/l01-course-and-se-overview.html",
                "/c/30361/l09-project-management-and-planning.html",
                "/c/30361/l2-sdlc-models.html",
                "/c/30361/l14-iso-quality-and-learning-diary.html",
                "/c/30352/ch01-env-basics.html",
                "/c/30352/ch09-files-csv.html",
                "/c/30352/ch13-recursion-complexity.html",
                "/c/30565/cardinality-countable-sets.html",
                "/c/30565/combinatorics-counting.html",
                "/c/30565/l03-proving-theorems.html",
                "/c/30565/l12-self-explanation-boolean-matrices.html",
                "/c/33295/t1-tervehdykset.html",
                "/c/33295/t2-3-phonetics-vowel-harmony.html",
                "/c/34583/t1-intro-numbers.html",
                "/c/34583/t7-verb-types-1-6.html",
                "/c/32632/l1-launch-self-intro.html",
                "/c/32667/p1-course-ipa.html",
                "/c/29911/c1-mooc-path.html",
                "/c/29913/c1-course-essay-task.html",
                "/c/30331/degree-structure-psp.html",
                "/c/29428/digital-orientation.html",
                "/review.html",
                "/submit.html",
                "/course.html",
                "/admin.html",
            ):
                mpage.goto(f"{site_url}{path}", wait_until="networkidle")
                overflow = mpage.evaluate("document.documentElement.scrollWidth > window.innerWidth")
                assert not overflow, f"Horizontal overflow on 390px viewport at {path}"
                topbar_h = mpage.locator("header.topbar").bounding_box()["height"]
                assert topbar_h <= 62, f"Topbar wrapped/too tall on 390px at {path}: {topbar_h}px"
                assert mpage.locator("header.topbar .nav-link").count() == 3

            mpage.goto(f"{site_url}/index.html", wait_until="networkidle")
            m_row_box = mpage.locator(".course-row").first.bounding_box()
            assert m_row_box is not None and m_row_box["y"] < 844, (
                f"First course row not visible above the fold on 390x844 mobile: {m_row_box}"
            )
            btn_overflow = mpage.evaluate(
                """() => Array.from(document.querySelectorAll('.course-row')).flatMap(row => {
                    const rr = row.getBoundingClientRect();
                    return Array.from(row.querySelectorAll('.course-row-actions .btn')).filter(b => {
                        const br = b.getBoundingClientRect();
                        return br.width > 0 && br.right > rr.right + 1;
                    }).map(b => b.textContent.trim());
                })"""
            )
            assert not btn_overflow, f"Mobile course action button(s) clipped outside card: {btn_overflow}"
            assert not merrors, f"Mobile console/page errors: {merrors}"
            mctx.close()
        finally:
            browser.close()


def test_bot_crawler_and_llm_discovery_artifacts(built_site: Path) -> None:
    robots_path = built_site / "robots.txt"
    assert robots_path.is_file(), "Missing dist/robots.txt"
    robots = robots_path.read_text(encoding="utf-8")
    assert "Content-Signal: search=yes, ai-input=yes, ai-train=yes" in robots
    assert "User-agent: *" in robots
    assert "Allow: /" in robots
    assert "Disallow: /admin.html" in robots
    assert "Disallow: /api/admin/" in robots
    for ua in (
        "Googlebot",
        "Google-Extended",
        "GoogleOther",
        "Google-NotebookLM",
        "Google-GeminiNotebook",
        "Google-CloudVertexBot",
        "Gemini-Deep-Research",
    ):
        assert f"User-agent: {ua}" in robots, f"Missing User-agent stanza for {ua} in robots.txt"
    assert "Sitemap: https://lut-study-site.lut-study-site.workers.dev/sitemap.xml" in robots

    headers_path = built_site / "_headers"
    assert headers_path.is_file(), "Missing dist/_headers"
    headers_txt = headers_path.read_text(encoding="utf-8")
    assert "/*" in headers_txt
    assert "X-Robots-Tag: all" in headers_txt
    assert "Access-Control-Allow-Origin: *" in headers_txt
    assert "/admin\n" in headers_txt
    assert "/admin.html" in headers_txt
    assert "! X-Robots-Tag" in headers_txt
    assert "X-Robots-Tag: noindex, nofollow" in headers_txt

    sitemap_path = built_site / "sitemap.xml"
    assert sitemap_path.is_file(), "Missing dist/sitemap.xml"
    sitemap_root = ET.fromstring(sitemap_path.read_text(encoding="utf-8"))
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = [el.text.strip() for el in sitemap_root.findall(".//sm:loc", ns) if el.text]
    assert "https://lut-study-site.lut-study-site.workers.dev/" in locs
    assert "https://lut-study-site.lut-study-site.workers.dev/review.html" in locs
    assert "https://lut-study-site.lut-study-site.workers.dev/llms.txt" in locs
    assert not any("admin.html" in u for u in locs), "admin.html must not appear in sitemap.xml"

    manifest = json.loads((built_site / "assets" / "shards" / "manifest.json").read_text(encoding="utf-8"))
    courses = manifest.get("courses", [])
    assert len(courses) == 15

    llms_path = built_site / "llms.txt"
    assert llms_path.is_file(), "Missing dist/llms.txt"
    llms_txt = llms_path.read_text(encoding="utf-8")
    assert "/api/llms.txt" in llms_txt
    assert "https://pub-38a7790f275347929341e0a0a8d5f151.r2.dev/llms.txt" in llms_txt
    assert not re.search(r"submissions|zishuo|004027128", llms_txt, re.I), "Private marker leaked into llms.txt"

    lecture_locs = [
        u for u in locs
        if re.match(r"^https://lut-study-site\.lut-study-site\.workers\.dev/c/[^/]+/[^/]+\.html$", u)
        and not u.endswith("/index.html")
    ]
    assert len(lecture_locs) >= 143, f"Expected >= 143 lecture URLs in sitemap.xml, got {len(lecture_locs)}"

    for entry in courses:
        cid = str(entry["id"])
        assert f"https://lut-study-site.lut-study-site.workers.dev/c/{cid}/index.html" in locs
        assert f"https://lut-study-site.lut-study-site.workers.dev/c/{cid}/all.md" in locs
        assert f"c/{cid}/all.md" in llms_txt
        assert entry["name_zh"] in llms_txt

        bundle_path = built_site / "c" / cid / "all.md"
        assert bundle_path.is_file(), f"Missing per-course markdown bundle: {bundle_path}"
        bundle_txt = bundle_path.read_text(encoding="utf-8")
        assert bundle_txt.strip()
        assert entry["name_zh"] in bundle_txt
        assert entry["code"] in bundle_txt
        assert "\n## " in bundle_txt
        if int(entry.get("coursewareCount", 0)) > 0:
            assert f"https://pub-38a7790f275347929341e0a0a8d5f151.r2.dev/courseware/{cid}/" in bundle_txt
        assert "<svg" not in bundle_txt.lower(), f"Raw <svg tag leaked into {bundle_path}"
        assert not re.search(r"submissions|zishuo|004027128", bundle_txt, re.I), (
            f"Private marker leaked into {bundle_path}"
        )

    home_soup = BeautifulSoup((built_site / "index.html").read_text(encoding="utf-8"), "html.parser")
    home_robots = home_soup.find("meta", attrs={"name": "robots"})
    assert home_robots and home_robots.get("content") == "index, follow"
    home_alt = home_soup.find("link", attrs={"rel": "alternate", "href": "llms.txt"})
    assert home_alt is not None, "index.html missing <link rel='alternate' href='llms.txt'>"

    admin_soup = BeautifulSoup((built_site / "admin.html").read_text(encoding="utf-8"), "html.parser")
    admin_robots = admin_soup.find("meta", attrs={"name": "robots"})
    assert admin_robots and admin_robots.get("content") == "noindex, nofollow"

    c86_soup = BeautifulSoup((built_site / "c" / "86" / "index.html").read_text(encoding="utf-8"), "html.parser")
    c86_alt = c86_soup.find("link", attrs={"rel": "alternate", "href": "all.md"})
    assert c86_alt is not None, "c/86/index.html missing <link rel='alternate' href='all.md'>"
    c86_btn = c86_soup.find("a", attrs={"href": "all.md"})
    assert c86_btn is not None, "c/86/index.html missing <a href='all.md'>"
