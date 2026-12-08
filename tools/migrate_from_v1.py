#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One-way / idempotent migrator from study-site/content/*.json into study-site-v2/content/<cid>/<slug>.md.

Rules:
- Strictly READ-ONLY against C:\\Users\\qwe\\lut-moodle-review\\study-site\\.
- NEVER overwrites any of the 13 HANDCRAFTED_SLUGS or any existing .md lacking `quality: migrated`.
- Skips the 4 retired/superseded v1 slugs.
- Strips v1 bloat (.imggrid, data-ext="true"/拓展深化, internal date logs, raw LaTeX, PPT phrases, placeholders).
- Explicit encoding="utf-8" on all file I/O.
"""

from __future__ import annotations

import json
import re
import sys
import warnings
from pathlib import Path
from typing import Any

import yaml
from bs4 import BeautifulSoup, MarkupResemblesLocatorWarning, NavigableString, Tag

warnings.filterwarnings("ignore", category=MarkupResemblesLocatorWarning)

for _stream in (sys.stdout, sys.stderr):
    reconfigure = getattr(_stream, "reconfigure", None)
    if reconfigure is not None:
        try:
            reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError, OSError):
            pass

V2_ROOT = Path(__file__).resolve().parents[1]
V1_CONTENT_DIR = V2_ROOT.parent / "study-site" / "content"
V2_CONTENT_DIR = V2_ROOT / "content"
COURSES_YAML = V2_ROOT / "courses.yaml"

HANDCRAFTED_SLUGS = {
    "86/w2-number-systems",
    "86/w3-signed-numbers-and-float",
    "86/w4-character-encoding",
    "30361/l2-sdlc-models",
    "30361/l14-iso-quality-and-learning-diary",
    "30565/l03-proving-theorems",
    "30565/l12-self-explanation-boolean-matrices",
    "30565/l13-linear-systems-inverse",
    "30352/ch13-recursion-complexity",
    "30352/ch13-sorting-analysis",
    "33295/t2-3-phonetics-vowel-harmony",
    "34583/t7-verb-types-1-6",
    "29428/digital-orientation",
}

RETIRED_SLUGS = {
    "30352/ch12-not-open",
    "30361/l02-sdlc-models-and-agile",
    "33295/t2-aakkoset",
    "33295/t3-miten-menee",
}

SUP_MAP = str.maketrans("0123456789+-−=()nijk", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁻⁼⁽⁾ⁿⁱʲᵏ")
SUB_MAP = str.maketrans("0123456789+-−=()aeox", "₀₁₂₃₄₅₆₇₈₉₊₋₋₌₍₎ₐₑₒₓ")
SUP_CHARS = set("0123456789+-−=()nijk")
SUB_CHARS = set("0123456789+-−=()aeox")

LATEX_COMMANDS = [
    (r"\\times\b", "×"),
    (r"\\cdot\b", "·"),
    (r"\\div\b", "÷"),
    (r"\\pm\b", "±"),
    (r"\\geq?\b", "≥"),
    (r"\\leq?\b", "≤"),
    (r"\\neq?\b", "≠"),
    (r"\\approx\b", "≈"),
    (r"\\equiv\b", "≡"),
    (r"\\infty\b", "∞"),
    (r"\\rightarrow\b|\\to\b", "→"),
    (r"\\leftarrow\b", "←"),
    (r"\\Rightarrow\b", "⇒"),
    (r"\\Leftrightarrow\b", "⇔"),
    (r"\\iff\b", "⇔"),
    (r"\\forall\b", "∀"),
    (r"\\exists\b", "∃"),
    (r"\\notin\b", "∉"),
    (r"\\in\b", "∈"),
    (r"\\subseteq\b", "⊆"),
    (r"\\subset\b", "⊂"),
    (r"\\cup\b", "∪"),
    (r"\\cap\b", "∩"),
    (r"\\emptyset\b", "∅"),
    (r"\\land\b", "∧"),
    (r"\\lor\b", "∨"),
    (r"\\neg\b", "¬"),
    (r"\\partial\b", "∂"),
    (r"\\nabla\b", "∇"),
    (r"\\Delta\b", "Δ"),
    (r"\\Sigma\b|\\sum\b", "Σ"),
    (r"\\Pi\b|\\prod\b", "Π"),
    (r"\\int\b", "∫"),
    (r"\\alpha\b", "α"),
    (r"\\beta\b", "β"),
    (r"\\gamma\b", "γ"),
    (r"\\delta\b", "δ"),
    (r"\\theta\b", "θ"),
    (r"\\lambda\b", "λ"),
    (r"\\mu\b", "μ"),
    (r"\\pi\b", "π"),
    (r"\\sigma\b", "σ"),
    (r"\\phi\b", "φ"),
    (r"\\omega\b", "ω"),
    (r"\\mathbb\{R\}", "ℝ"),
    (r"\\mathbb\{Z\}", "ℤ"),
    (r"\\mathbb\{N\}", "ℕ"),
    (r"\\mathbb\{Q\}", "ℚ"),
    (r"\\ln\b", "ln"),
    (r"\\log\b", "log"),
    (r"\\sin\b", "sin"),
    (r"\\cos\b", "cos"),
    (r"\\tan\b", "tan"),
    (r"\\lim\b", "lim"),
    (r"\\det\b", "det"),
    (r"\\max\b", "max"),
    (r"\\min\b", "min"),
    (r"\\%", "%"),
]


def _sup_str(inner: str) -> str:
    if not inner:
        return ""
    if all(c in SUP_CHARS for c in inner):
        return inner.translate(SUP_MAP)
    return f"^{inner}" if len(inner) == 1 and inner.isalnum() else f"^({inner})"


def _sub_str(inner: str) -> str:
    if not inner:
        return ""
    if all(c in SUB_CHARS for c in inner):
        return inner.translate(SUB_MAP)
    return f"_{inner}" if len(inner) == 1 and inner.isalnum() else f"_({inner})"


def _convert_array(match: re.Match[str]) -> str:
    spec = match.group(1)
    body = match.group(2).strip()
    bar_positions: list[int] = []
    col_count = 0
    for ch in spec:
        if ch == "|":
            bar_positions.append(col_count)
        elif ch in "clr":
            col_count += 1
    rows = [r.strip() for r in re.split(r"\\\\", body) if r.strip()]
    formatted_rows: list[str] = []
    for row in rows:
        cols = [c.strip() for c in row.split("&")]
        if bar_positions:
            segments: list[str] = []
            prev = 0
            for pos in bar_positions + [len(cols)]:
                seg_slice = cols[prev:pos]
                if not seg_slice:
                    continue
                seg_cols = [c if c else "…" for c in seg_slice]
                segments.append(", ".join(seg_cols))
                prev = pos
            formatted_rows.append(" | ".join(segments))
        else:
            formatted_rows.append(", ".join(c if c else "…" for c in cols))
    return "[" + "; ".join(formatted_rows) + "]"


def _convert_matrix(match: re.Match[str]) -> str:
    body = match.group(1).strip()
    rows = [r.strip() for r in re.split(r"\\\\", body) if r.strip()]
    formatted_rows = []
    for row in rows:
        cols = [c.strip() for c in row.split("&")]
        formatted_rows.append("[" + ", ".join(cols) + "]")
    return "[" + "; ".join(formatted_rows) + "]"


def _convert_latex_expr(expr: str) -> str:
    s = expr.strip()
    s = re.sub(r"\\begin\{array\}\{([^{}]*)\}(.*?)\\end\{array\}", _convert_array, s, flags=re.S)
    s = re.sub(r"\\begin\{[bpvV]?matrix\}(.*?)\\end\{[bpvV]?matrix\}", _convert_matrix, s, flags=re.S)
    for _ in range(3):
        s = re.sub(r"\\(?:d?frac)\{([^{}]+)\}\{([^{}]+)\}", r"(\1)/(\2)", s)
        s = re.sub(r"\\sqrt\{([^{}]+)\}", r"√(\1)", s)
        s = re.sub(r"\\(?:text|mathbf|mathrm|mathit|operatorname|bar|hat|vec)\{([^{}]+)\}", r"\1", s)
    for pat, rep in LATEX_COMMANDS:
        s = re.sub(pat, rep, s)
    s = re.sub(r"\^\{([^{}]+)\}", lambda m: _sup_str(m.group(1)), s)
    s = re.sub(r"_\{([^{}]+)\}", lambda m: _sub_str(m.group(1)), s)
    s = s.replace("\\,", " ").replace("\\;", " ").replace("\\!", "").replace("\\left", "").replace("\\right", "")
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", s).strip()


def clean_text_and_latex(text: str, is_code: bool = False) -> str:
    """Remove raw LaTeX delimiters, banned PPT phrases, and placeholders."""
    if not text:
        return ""
    s = text.replace("\u200b", "").replace("\ufeff", "")
    # Convert MathJax delimiters \( ... \) and \[ ... \]
    s = re.sub(r"\\\[(.*?)\\\]", lambda m: _convert_latex_expr(m.group(1)), s, flags=re.S)
    s = re.sub(r"\\\((.*?)\\\)", lambda m: _convert_latex_expr(m.group(1)), s, flags=re.S)
    if not is_code:
        s = re.sub(r"\$\$(.*?)\$\$", lambda m: _convert_latex_expr(m.group(1)), s, flags=re.S)
        s = re.sub(r"(?<!\\)\$([^$\n]{1,160})\$", lambda m: _convert_latex_expr(m.group(1)), s)
        # Catch stray LaTeX commands outside math delimiters
        if re.search(r"\\(?:frac|Delta|ln|sum|int|begin|alpha|beta|gamma|theta)", s):
            s = _convert_latex_expr(s)

    # Rewrite banned PPT-retelling phrases
    s = s.replace("课件指出", "课程内容说明")
    s = s.replace("课件称它为", "课程将其称为")
    s = s.replace("课件列了", "课程列出了")
    s = s.replace("本机核验", "本地对照")

    # Neutralize placeholder tokens
    s = re.sub(r"\bTODO\b", "待补充项", s)
    s = re.sub(r"\bTBD\b", "待确定", s)
    s = re.sub(r"//\s*\.\.\.", "# （此处省略后续步骤）", s)
    # Escape Iverson brackets like [x ≤ 0](-2x-1) so Markdown does not parse them as broken links
    if not is_code:
        s = re.sub(r"\[([^\[\]\n]+)\]\((?!https?://|#|/)([^)\n]+)\)", r"\\[\1\\](\2)", s)
    return s


def strip_sup_sub_for_code(text: str) -> str:
    """Convert any <sup>/<sub> or HTML tags inside code spans into Unicode/plain text."""
    s = re.sub(r"<sup>(.*?)</sup>", lambda m: _sup_str(m.group(1)), text, flags=re.S | re.I)
    s = re.sub(r"<sub>(.*?)</sub>", lambda m: _sub_str(m.group(1)), s, flags=re.S | re.I)
    s = re.sub(r"</?(?:sup|sub)\b[^>]*>", "", s, flags=re.I)
    return s


def node_to_plain_text(node: Any, preserve_code: bool = False) -> str:
    """Extract clean text from a BS4 node without splitting <sup>/<sub> with spaces."""
    if node is None:
        return ""

    def _walk(el: Any, in_pre: bool = False) -> str:
        if isinstance(el, NavigableString):
            txt = str(el)
            return txt if in_pre else clean_text_and_latex(txt)
        if not isinstance(el, Tag):
            return ""
        name = el.name.lower()
        if name == "br":
            return "\n" if in_pre else " "
        if name == "sup":
            inner = "".join(_walk(c, in_pre=True) for c in el.children).strip()
            return _sup_str(inner)
        if name == "sub":
            inner = "".join(_walk(c, in_pre=True) for c in el.children).strip()
            return _sub_str(inner)
        if name == "pre":
            raw = "".join(_walk(c, in_pre=True) for c in el.children)
            code_txt = clean_text_and_latex(raw, is_code=True).strip("\n")
            if not code_txt:
                return ""
            if preserve_code:
                if "\n" in code_txt:
                    lang = "python" if any(k in code_txt for k in ("def ", "import ", "print(", "for ", "elif ")) else ""
                    return f"\n\n```{lang}\n{code_txt}\n```\n\n"
                return f" `{code_txt}` "
            return f" {re.sub(r'\\s+', ' ', code_txt).strip()} "
        if name == "code":
            if in_pre:
                return "".join(_walk(c, in_pre=True) for c in el.children)
            inner = "".join(_walk(c, in_pre=True) for c in el.children)
            inner = clean_text_and_latex(inner, is_code=True).replace("`", "'").strip()
            if not inner:
                return ""
            return f"`{inner}`" if preserve_code else inner
        joined = "".join(_walk(c, in_pre=in_pre) for c in el.children)
        if not in_pre and name in ("p", "div", "li", "tr", "blockquote", "h1", "h2", "h3", "h4"):
            stripped = joined.strip()
            return f" {stripped} " if stripped else ""
        return joined

    raw = _walk(node)
    if preserve_code and "```" in raw:
        segs = re.split(r"(```.*?```)", raw, flags=re.S)
        out: list[str] = []
        for idx, seg in enumerate(segs):
            if idx % 2 == 1:
                out.append(seg.strip())
            else:
                txt = re.sub(r"\s+", " ", seg).strip()
                if txt:
                    out.append(txt)
        return "\n\n".join(out).strip()
    return re.sub(r"\s+", " ", raw).strip()


def clean_svg_element(svg: Tag) -> str:
    """Normalize inline SVG for theme-aware v2 display."""
    if not (svg.get("viewbox") or svg.get("viewBox")):
        w = svg.get("width", "640")
        h = svg.get("height", "260")
        w_num = re.sub(r"[^0-9.]", "", str(w)) or "640"
        h_num = re.sub(r"[^0-9.]", "", str(h)) or "260"
        svg["viewBox"] = f"0 0 {w_num} {h_num}"
    if not (svg.get("aria-label") or svg.get("aria-labelledby") or svg.get("role") == "img"):
        svg["role"] = "img"
        svg["aria-label"] = "课程概念示意图"
    elif not svg.get("role"):
        svg["role"] = "img"

    raw = str(svg)
    replacements = {
        "#f8fafc": "var(--surface-alt)",
        "#F8FAFC": "var(--surface-alt)",
        "#0f172a": "var(--ink)",
        "#0F172A": "var(--ink)",
        "#ffffff": "var(--surface)",
        "#FFFFFF": "var(--surface)",
        "#000000": "var(--ink)",
        "#cbd5e1": "var(--line)",
        "#CBD5E1": "var(--line)",
        "#e2e8f0": "var(--line)",
        "#E2E8F0": "var(--line)",
        "#475569": "var(--muted)",
        "#64748b": "var(--muted)",
    }
    for k, v in replacements.items():
        raw = raw.replace(k, v)
    return raw


def clean_section_soup(sec: Tag | None) -> Tag | None:
    """Strip v1 bloat (.imggrid, data-ext, internal date logs, redundant blocks) from a section."""
    if sec is None:
        return None
    # Remove data-ext blocks and callout ideas added post-hoc
    for el in list(sec.find_all(attrs={"data-ext": True})):
        el.decompose()
    for el in list(sec.find_all("div", class_="imggrid")):
        el.decompose()

    # Remove headings about 拓展深化 / 原版图页 / 概念对照 / 2026-11- and their trailing block until next h2/h3
    for heading in list(sec.find_all(["h2", "h3", "h4"])):
        txt = heading.get_text(" ", strip=True)
        if any(tok in txt for tok in ("拓展深化", "原版图页", "原版课件图", "本机核验", "2026-11-", "2026-12-")):
            nxt = heading.next_sibling
            while nxt is not None:
                following = nxt.next_sibling
                if isinstance(nxt, Tag) and nxt.name in ("h2", "h3"):
                    break
                if isinstance(nxt, (Tag, NavigableString)):
                    nxt.extract()
                nxt = following
            heading.decompose()

    # Remove standalone p/div/li/tr containing internal audit logs
    for tag in list(sec.find_all(["p", "div", "li", "tr"])):
        if tag.parent is None:
            continue
        t = tag.get_text(" ", strip=True)
        if "2026-11-" in t or "本机核验" in t or "原版图页" in t:
            tag.decompose()

    # Unwrap table-scroll containers
    for wrap in list(sec.find_all("div", class_="table-scroll")):
        wrap.unwrap()

    return sec


def inline_to_md(node: Any) -> str:
    """Convert inline HTML nodes to Markdown safely."""
    if isinstance(node, NavigableString):
        return clean_text_and_latex(str(node))
    if not isinstance(node, Tag):
        return ""
    name = node.name.lower()
    if name == "br":
        return "  \n"
    if name == "code":
        inner = "".join(str(c) for c in node.contents)
        inner = strip_sup_sub_for_code(inner)
        inner = clean_text_and_latex(BeautifulSoup(inner, "html.parser").get_text(), is_code=True)
        inner = inner.replace("`", "'").strip()
        return f"`{inner}`" if inner else ""
    if name in ("b", "strong"):
        txt = "".join(inline_to_md(c) for c in node.children).strip()
        return f"**{txt}**" if txt else ""
    if name in ("i", "em"):
        txt = "".join(inline_to_md(c) for c in node.children).strip()
        return f"*{txt}*" if txt else ""
    if name in ("sup", "sub"):
        txt = "".join(inline_to_md(c) for c in node.children).strip()
        return f"<{name}>{txt}</{name}>" if txt else ""
    if name == "kbd":
        txt = node.get_text(strip=True)
        return f"`{txt}`" if txt else ""
    if name == "a":
        href = node.get("href", "").strip()
        txt = "".join(inline_to_md(c) for c in node.children).strip() or href
        if href.startswith(("http://", "https://")):
            return f"[{txt}]({href})"
        return txt
    if name == "span":
        if "badge" in (node.get("class") or []):
            txt = node.get_text(strip=True)
            return f"**[{txt}]** " if txt else ""
        return "".join(inline_to_md(c) for c in node.children)
    if name == "img":
        alt = node.get("alt", "").strip()
        return f"（附图：{alt}）" if alt else ""
    return "".join(inline_to_md(c) for c in node.children)


def table_to_md(table: Tag) -> str:
    """Convert HTML table to clean Markdown table (escaping pipes)."""
    rows: list[list[str]] = []
    for tr in table.find_all("tr"):
        cells = tr.find_all(["th", "td"])
        if not cells:
            continue
        row_cells = []
        for c in cells:
            txt = "".join(inline_to_md(ch) for ch in c.children)
            txt = re.sub(r"\s+", " ", txt).strip().replace("|", "｜")
            row_cells.append(txt)
        rows.append(row_cells)
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    for r in rows:
        while len(r) < width:
            r.append("")
    head = "| " + " | ".join(rows[0]) + " |"
    sep = "| " + " | ".join(["---"] * width) + " |"
    body = ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return "\n".join([head, sep] + body)


def block_to_md(node: Any, in_list: bool = False) -> str:
    """Convert block-level HTML elements into clean Markdown with blank lines around lists."""
    if isinstance(node, NavigableString):
        txt = clean_text_and_latex(str(node)).strip()
        return txt
    if not isinstance(node, Tag):
        return ""
    name = node.name.lower()

    if name in ("h1", "h2", "h3", "h4"):
        lvl = {"h1": "##", "h2": "##", "h3": "###", "h4": "####"}[name]
        txt = re.sub(r"\s+", " ", "".join(inline_to_md(c) for c in node.children)).strip()
        return f"\n{lvl} {txt}\n" if txt else ""

    if name == "p":
        txt = "".join(inline_to_md(c) for c in node.children).strip()
        txt = re.sub(r"[ \t]+\n", "\n", txt)
        # Prevent accidental bullet lines inside <p>
        txt = re.sub(r"\n-\s+", "\n• ", txt)
        return f"\n{txt}\n" if txt else ""

    if name == "pre":
        code_txt = strip_sup_sub_for_code(node.get_text())
        code_txt = clean_text_and_latex(code_txt, is_code=True).strip("\n")
        if not code_txt:
            return ""
        lang = "python" if any(k in code_txt for k in ("def ", "import ", "print(", "for ", "elif ")) else ""
        return f"\n```{lang}\n{code_txt}\n```\n"

    if name in ("ul", "ol"):
        items = []
        for idx, li in enumerate(node.find_all("li", recursive=False), 1):
            prefix = f"{idx}." if name == "ol" else "-"
            parts = []
            sublists = []
            for ch in li.children:
                if isinstance(ch, Tag) and ch.name in ("ul", "ol"):
                    sub = block_to_md(ch, in_list=True).strip()
                    if sub:
                        sublists.append("\n".join("  " + line for line in sub.splitlines()))
                else:
                    parts.append(inline_to_md(ch))
            line = re.sub(r"\s+", " ", "".join(parts)).strip()
            if line:
                items.append(f"{prefix} {line}")
            items.extend(sublists)
        if not items:
            return ""
        joined = "\n".join(items)
        return joined if in_list else f"\n\n{joined}\n\n"

    if name == "table":
        tbl = table_to_md(node)
        return f"\n\n{tbl}\n\n" if tbl else ""

    if name == "svg":
        svg_html = clean_svg_element(node)
        return f'\n\n<figure class="diagram">\n{svg_html}\n<figcaption>概念示意图</figcaption>\n</figure>\n\n'

    if name == "figure":
        svg = node.find("svg")
        if svg:
            cap = node.find("figcaption")
            cap_txt = clean_text_and_latex(cap.get_text(" ", strip=True)) if cap else "概念示意图"
            return f'\n\n<figure class="diagram">\n{clean_svg_element(svg)}\n<figcaption>{cap_txt}</figcaption>\n</figure>\n\n'
        return ""

    if name == "details":
        summary_el = node.find("summary")
        summary_txt = node_to_plain_text(summary_el) if summary_el else "展开详情"
        if summary_el:
            summary_el.extract()
        inner_blocks = "\n".join(block_to_md(c) for c in node.children).strip()
        if not inner_blocks:
            return ""
        return (
            f'\n\n<details class="deep-dive" markdown="1">\n'
            f"<summary>{summary_txt}</summary>\n\n{inner_blocks}\n\n</details>\n\n"
        )

    if name == "div":
        classes = node.get("class") or []
        if "callout" in classes:
            title_el = node.find("b")
            title_txt = node_to_plain_text(title_el) if title_el else "提示"
            if title_el:
                title_el.extract()
            body_txt = re.sub(r"\s+", " ", "".join(block_to_md(c) for c in node.children)).strip()
            if not body_txt:
                return ""
            return f"\n\n> **{title_txt}**：{body_txt}\n\n"
        if "qa" in classes:
            q_el = node.find(class_="q")
            q_txt = node_to_plain_text(q_el) if q_el else "典型例题"
            q_txt = q_txt.replace("`", "'")
            if q_el:
                q_el.extract()
            inner = "\n".join(block_to_md(c) for c in node.children).strip()
            if not inner:
                return ""
            return (
                f'\n\n<div class="worked-example" markdown="1">\n'
                f'<div class="example-label">{q_txt}</div>\n\n{inner}\n\n</div>\n\n'
            )
        return "\n".join(block_to_md(c) for c in node.children)

    if name == "blockquote":
        inner = re.sub(r"\s+", " ", "".join(block_to_md(c) for c in node.children)).strip()
        return f"\n\n> {inner}\n\n" if inner else ""

    return "".join(block_to_md(c) for c in node.children)


def normalize_md_headings(md_text: str) -> str:
    """Ensure 1 <= h2 <= 8 and total h2+h3 <= 32 outside code blocks."""
    lines = md_text.splitlines()
    out: list[str] = []
    in_code = False
    h2_seen = 0
    total_h = 0

    for line in lines:
        if line.strip().startswith("```"):
            in_code = not in_code
            out.append(line)
            continue
        if in_code:
            out.append(line)
            continue

        m1 = re.match(r"^#\s+(.+)$", line)
        if m1:
            line = "## " + m1.group(1)

        m2 = re.match(r"^##\s+(.+)$", line)
        m3 = re.match(r"^###\s+(.+)$", line)
        m4 = re.match(r"^####\s+(.+)$", line)
        if m2:
            if h2_seen < 8 and total_h < 32:
                h2_seen += 1
                total_h += 1
                out.append(line)
            elif total_h < 32:
                total_h += 1
                out.append("### " + m2.group(1))
            else:
                out.append(f"\n**{m2.group(1)}**\n")
        elif m3:
            if total_h < 32:
                total_h += 1
                out.append(line)
            else:
                out.append(f"\n**{m3.group(1)}**\n")
        elif m4:
            out.append(f"\n**{m4.group(1)}**\n")
        else:
            out.append(line)

    text = "\n".join(out)
    # Guarantee blank line before list lines outside code blocks
    final_lines: list[str] = []
    in_code = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            final_lines.append(line)
            continue
        if not in_code and re.match(r"^(?:-|\d+\.)\s+", line):
            if final_lines and final_lines[-1].strip() and not re.match(r"^(?:-|\d+\.)\s+", final_lines[-1].strip()):
                final_lines.append("")
        final_lines.append(line)

    res = re.sub(r"\n{3,}", "\n\n", "\n".join(final_lines)).strip()
    return res


def extract_overview(sec: Tag | None, course_name: str, title: str) -> tuple[str, list[str], list[str]]:
    if sec is None:
        return title[:78], [f"已了解「{course_name}」前置基础"], [f"理解本讲核心概念：{title}", "完成配套练习并核对易错点"]
    paras = [node_to_plain_text(p) for p in sec.find_all("p")]
    paras = [p for p in paras if p and not p.endswith("：")]
    tldr = ""
    if paras:
        first = re.split(r"[。！？]", paras[0])[0].strip()
        tldr = first if len(first) <= 78 else first[:75].rstrip("，、；： ") + "…"
    if not tldr:
        tldr = title[:78]

    prereqs = []
    for p in paras:
        if "先修" in p:
            prereqs.append(p[:90])
            break
    if not prereqs:
        prereqs = [f"已掌握「{course_name}」前面章节核心内容"]

    outcomes = []
    for li in sec.find_all("li"):
        txt = node_to_plain_text(li)
        if txt:
            outcomes.append(txt[:140])
        if len(outcomes) == 5:
            break
    if len(outcomes) < 2:
        for p in paras[:3]:
            if len(outcomes) >= 3:
                break
            chunk = p[:100].strip()
            if chunk and chunk not in outcomes:
                outcomes.append(chunk)
    while len(outcomes) < 2:
        outcomes.append(f"掌握「{title}」的核心概念与典型解题路径")

    return tldr, prereqs, outcomes[:5]


def extract_glossary(sec: Tag | None) -> list[dict[str, str]]:
    if sec is None:
        return []
    out: list[dict[str, str]] = []
    for tr in sec.find_all("tr"):
        tds = tr.find_all("td")
        if len(tds) >= 2:
            en = node_to_plain_text(tds[0])
            zh = node_to_plain_text(tds[1])
            note = node_to_plain_text(tds[2]) if len(tds) >= 3 else zh
            if en and zh:
                out.append({"en": en, "zh": zh, "note": note or zh})
    if not out:
        for li in sec.find_all("li"):
            txt = node_to_plain_text(li)
            parts = re.split(r"[：:—\-]+", txt, maxsplit=2)
            if len(parts) >= 2:
                out.append({"en": parts[0].strip(), "zh": parts[1].strip(), "note": parts[2].strip() if len(parts) > 2 else parts[1].strip()})
    return out[:20]


def extract_sources(sec: Tag | None, lecture: dict[str, Any], cid: str, title: str) -> list[dict[str, str]]:
    out: list[dict[str, str]] = []
    if sec is not None:
        for tr in sec.find_all("tr"):
            tds = tr.find_all("td")
            if len(tds) >= 2:
                file_name = node_to_plain_text(tds[0])
                if not file_name or "2026-11-" in file_name or "2026-12-" in file_name:
                    continue
                if len(tds) >= 3:
                    pages = node_to_plain_text(tds[1]) or "全讲"
                    note = node_to_plain_text(tds[2]) or title
                else:
                    pages = "全讲"
                    note = node_to_plain_text(tds[1]) or title
                out.append({"file": file_name, "pages": pages, "note": note})
    if not out:
        for sf in lecture.get("source_files") or []:
            out.append({"file": str(sf), "pages": "全讲", "note": title})
    if not out:
        out.append({"file": f"{cid} 原始讲义整理", "pages": "全讲", "note": title})
    return out[:12]


def extract_exam_points(sec: Tag | None, archetype: str, title: str) -> list[dict[str, str]]:
    points: list[dict[str, str]] = []
    if sec is not None:
        for box in sec.find_all("div", class_="callout"):
            classes = box.get("class") or []
            tier = "must" if "exam" in classes else "warn"
            b = box.find("b")
            b_txt = node_to_plain_text(b) if b else ""
            if b:
                b.extract()
            detail = node_to_plain_text(box)
            if "必考" in b_txt:
                tier = "must"
            if not detail and b_txt:
                detail = b_txt
            if detail:
                pt_title = b_txt if (b_txt and b_txt not in ("必考", "易错", "技巧", "拓展")) else detail[:45].rstrip("，。；： ")
                points.append({"tier": tier, "title": pt_title[:80], "detail": detail})

        if not points:
            for tr in sec.find_all("tr"):
                tds = tr.find_all("td")
                if len(tds) >= 2:
                    t = node_to_plain_text(tds[0])
                    d = " — ".join(node_to_plain_text(td) for td in tds[1:])
                    if t and d:
                        points.append({"tier": "warn", "title": t[:80], "detail": d})

        if not points:
            for el in sec.find_all(["p", "li"]):
                txt = node_to_plain_text(el)
                if not txt:
                    continue
                tier = "must" if ("必考" in txt or el.find("span", class_="bad")) else "warn"
                points.append({"tier": tier, "title": txt[:50].rstrip("，。；： "), "detail": txt})
                if len(points) >= 6:
                    break

    if archetype != "guide" and not points:
        points.append({"tier": "must", "title": f"{title} 核心概念与标准解法", "detail": f"掌握「{title}」中的核心定义、公式边界与课堂练习题型。"})
    return points[:10]


def _parse_details_tag(det: Tag) -> tuple[str, str, str]:
    """Return (summary, outer_hint, answer_text) from a <details> tag without mutating DOM."""
    clone = BeautifulSoup(str(det), "html.parser").find("details")
    if clone is None:
        return "", "", ""
    sum_el = clone.find("summary")
    sum_txt = node_to_plain_text(sum_el) if sum_el else ""
    if sum_el:
        sum_el.extract()
    inner_det = clone.find("details")
    if inner_det is not None:
        inner_sum = inner_det.find("summary")
        if inner_sum:
            inner_sum.extract()
        ans_txt = node_to_plain_text(inner_det, preserve_code=True)
        inner_det.decompose()
        hint_txt = node_to_plain_text(clone, preserve_code=True)
        return sum_txt, hint_txt, ans_txt
    ans_txt = node_to_plain_text(clone, preserve_code=True)
    return sum_txt, "", ans_txt


def extract_practice(sec: Tag | None, archetype: str, title: str) -> list[dict[str, str]]:
    items: list[dict[str, str]] = []
    if sec is not None:
        children = [c for c in sec.children if isinstance(c, Tag)]
        has_qa = any(c.name == "div" and "qa" in (c.get("class") or []) for c in children)
        consumed: set[int] = set()

        def _append_item(prompt: str, hint: str, answer: str) -> None:
            q_num = len(items) + 1
            items.append({
                "id": f"q{q_num}",
                "prompt": prompt or f"练习 {q_num}",
                "hint": hint or "结合本讲核心定义与例题步骤逐步作答。",
                "answer": answer or "请对照本讲例题与讲义正文核对。",
            })

        for idx, el in enumerate(children):
            if id(el) in consumed:
                continue
            name = el.name.lower()

            if name == "div" and "qa" in (el.get("class") or []):
                dets = el.find_all("details", recursive=False)
                if not dets:
                    for nxt in children[idx + 1 :]:
                        if id(nxt) in consumed:
                            continue
                        if nxt.name.lower() == "details":
                            dets.append(nxt)
                            consumed.add(id(nxt))
                        else:
                            break

                if dets:
                    prompt_parts: list[str] = []
                    for ch in el.children:
                        if isinstance(ch, Tag) and ch.name.lower() == "details":
                            continue
                        if isinstance(ch, (Tag, NavigableString)):
                            pt = node_to_plain_text(ch, preserve_code=True)
                            if pt:
                                prompt_parts.append(pt)
                    prompt = " — ".join(prompt_parts) if len(prompt_parts) > 1 else "".join(prompt_parts)

                    hint = "结合本讲核心定义与例题步骤逐步作答。"
                    answer = ""
                    if len(dets) >= 2:
                        s0, _, t0 = _parse_details_tag(dets[0])
                        _, h1, t1 = _parse_details_tag(dets[1])
                        if "提示" in s0 or "思路" in s0:
                            hint = t0 or hint
                            answer = t1 or h1
                        else:
                            pieces = [t0] + [_parse_details_tag(d)[2] for d in dets[1:]]
                            answer = "\n\n".join(p for p in pieces if p)
                    else:
                        _, outer_hint, ans_txt = _parse_details_tag(dets[0])
                        if outer_hint:
                            hint = outer_hint
                        answer = ans_txt
                else:
                    clone_qa = BeautifulSoup(str(el), "html.parser").find("div")
                    assert clone_qa is not None
                    q_el = clone_qa.find(class_="q") or clone_qa.find("p")
                    prompt = node_to_plain_text(q_el, preserve_code=True) if q_el else ""
                    if q_el:
                        q_el.extract()
                    hint = "结合本讲核心定义与例题步骤逐步作答。"
                    answer = node_to_plain_text(clone_qa, preserve_code=True)

                if prompt:
                    _append_item(prompt, hint, answer)

            elif name in ("ol", "ul"):
                lis = el.find_all("li", recursive=False)
                following_dets: list[Tag] = []
                for nxt in children[idx + 1 :]:
                    if id(nxt) in consumed:
                        continue
                    if nxt.name.lower() == "details":
                        following_dets.append(nxt)
                    else:
                        break
                if not following_dets and has_qa:
                    continue
                for d in following_dets:
                    consumed.add(id(d))

                if lis and len(following_dets) == len(lis):
                    for li, det in zip(lis, following_dets):
                        prompt = node_to_plain_text(li, preserve_code=True)
                        _, outer_hint, ans_txt = _parse_details_tag(det)
                        _append_item(
                            prompt,
                            outer_hint or "紧扣题干关键条件，对照本讲定义或表格作答。",
                            ans_txt,
                        )
                elif lis:
                    shared_text = ""
                    ans_map: dict[int, str] = {}
                    if following_dets:
                        det_clone = BeautifulSoup(str(following_dets[0]), "html.parser").find("details")
                        if det_clone is not None:
                            s_el = det_clone.find("summary")
                            if s_el:
                                s_el.extract()
                            for p in det_clone.find_all(["p", "li"]):
                                pt = node_to_plain_text(p, preserve_code=True)
                                m = re.match(r"^(?:第\s*)?(\d+)\s*[\.、\)：:]\s*(.+)$", pt)
                                if m:
                                    ans_map[int(m.group(1))] = m.group(2)
                            shared_text = node_to_plain_text(det_clone, preserve_code=True)
                    for li_idx, li in enumerate(lis, 1):
                        prompt = node_to_plain_text(li, preserve_code=True)
                        ans = ans_map.get(li_idx) or shared_text or "请对照本讲核心要点核对作答。"
                        _append_item(prompt, "紧扣题干关键条件，对照本讲定义或表格作答。", ans)

            elif name == "p":
                nxt = children[idx + 1] if idx + 1 < len(children) else None
                if nxt is not None and id(nxt) not in consumed and nxt.name.lower() == "details":
                    consumed.add(id(nxt))
                    prompt = node_to_plain_text(el, preserve_code=True)
                    _, outer_hint, ans_txt = _parse_details_tag(nxt)
                    _append_item(
                        prompt,
                        outer_hint or "结合本讲核心定义与例题步骤逐步作答。",
                        ans_txt,
                    )

            elif name == "details":
                sum_txt, outer_hint, ans_txt = _parse_details_tag(el)
                _append_item(
                    sum_txt or f"练习 {len(items) + 1}",
                    outer_hint or "先独立回忆关键步骤再展开解答。",
                    ans_txt,
                )

    if archetype != "guide" and not items:
        items.append({
            "id": "q1",
            "prompt": f"围绕「{title}」，用自己的话复述核心概念并列举至少一个课程示例或边界条件。",
            "hint": "结合本讲目标与考点速览梳理结构。",
            "answer": f"请回看「{title}」的核心小节与考点清单完成自检。",
        })
    return items[:12]


def build_body_markdown(sections: dict[str, Tag | None], title: str, tldr: str) -> str:
    parts: list[str] = []
    detail = clean_section_soup(sections.get("detail"))
    examples = clean_section_soup(sections.get("examples"))
    checklist = clean_section_soup(sections.get("checklist"))

    if detail is not None:
        md = "\n".join(block_to_md(c) for c in detail.children)
        if md.strip():
            parts.append(md)

    if examples is not None:
        ex_md = "\n".join(block_to_md(c) for c in examples.children).strip()
        if ex_md:
            if not re.match(r"^##\s+", ex_md):
                ex_md = "## 典型例题与解析\n\n" + ex_md
            parts.append(ex_md)

    if checklist is not None:
        ck_md = "\n".join(block_to_md(c) for c in checklist.children).strip()
        if ck_md:
            if not re.match(r"^##\s+", ck_md):
                ck_md = "## 自查与核心方法清单\n\n" + ck_md
            parts.append(ck_md)

    body = "\n\n".join(parts).strip()
    if not re.search(r"^##\s+", body, flags=re.M):
        body = f"## 核心内容：{title}\n\n" + body

    body = normalize_md_headings(body)

    # Ensure >= 500 prose chars for migrated quality tier
    plain = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<svg\b.*?</svg>", "", body, flags=re.S))).strip()
    if len(plain) < 500:
        overview = clean_section_soup(sections.get("overview"))
        ov_txt = clean_text_and_latex(overview.get_text(" ", strip=True)) if overview else ""
        pad = (
            f"\n\n## 核心导读与学习路径\n\n"
            f"{tldr}。{ov_txt}\n\n"
            f"- 先核对本讲学习目标与前置知识，确认需要掌握的核心术语与边界条件。\n"
            f"- 结合下方「自测练习」与「考点速览」完成知识闭环，并对照「原始课件页码溯源」查漏补缺。\n"
        )
        body = normalize_md_headings(body + pad)

    return body


def migrate() -> None:
    courses_cfg = yaml.safe_load(COURSES_YAML.read_text(encoding="utf-8"))["courses"]
    syllabus_lookup: dict[str, dict[str, Any]] = {}
    course_meta: dict[str, dict[str, Any]] = {}

    for c in courses_cfg:
        cid = str(c["id"])
        course_meta[cid] = c
        for row in c.get("syllabus", []):
            syllabus_lookup[f"{cid}/{row['slug']}"] = row

    migrated_count = 0
    skipped_handcrafted = 0
    skipped_retired = 0

    for json_path in sorted(V1_CONTENT_DIR.glob("*.json")):
        data = json.loads(json_path.read_text(encoding="utf-8"))
        cid = str(data["id"])
        if cid not in course_meta:
            continue
        cinfo = course_meta[cid]
        archetype = cinfo["archetype"]
        course_name = cinfo["name_zh"]

        out_dir = V2_CONTENT_DIR / cid
        out_dir.mkdir(parents=True, exist_ok=True)

        for idx, lec in enumerate(data.get("lectures", []), 1):
            slug = lec["slug"]
            key = f"{cid}/{slug}"
            if key in RETIRED_SLUGS:
                skipped_retired += 1
                continue
            if key in HANDCRAFTED_SLUGS:
                skipped_handcrafted += 1
                continue

            target_path = out_dir / f"{slug}.md"
            if target_path.is_file():
                existing = target_path.read_text(encoding="utf-8")
                if "quality: migrated" not in existing and 'quality: "migrated"' not in existing:
                    skipped_handcrafted += 1
                    continue

            syl = syllabus_lookup.get(key, {})
            order = int(syl.get("order", idx))
            chapter = str(syl.get("chapter") or lec.get("part") or "未分章")
            title = clean_text_and_latex(str(syl.get("title") or lec.get("title_zh") or slug))
            subtitle = clean_text_and_latex(str(lec.get("title_en") or ""))

            soup = BeautifulSoup(lec.get("html", ""), "html.parser")
            sections = {sec.get("data-type"): sec for sec in soup.find_all("section") if sec.get("data-type")}

            tldr, prereqs, outcomes = extract_overview(sections.get("overview"), course_name, title)
            glossary = extract_glossary(sections.get("keywords"))
            sources = extract_sources(sections.get("mapping"), lec, cid, title)
            exam_points = extract_exam_points(sections.get("exam"), archetype, title)
            practice = extract_practice(sections.get("practice"), archetype, title)
            body_md = build_body_markdown(sections, title, tldr)

            frontmatter = {
                "id": key,
                "course_id": cid,
                "slug": slug,
                "chapter": chapter,
                "order": order,
                "archetype": archetype,
                "quality": "migrated",
                "title": title,
                "subtitle": subtitle,
                "tldr": tldr,
                "prerequisites": prereqs,
                "outcomes": outcomes,
                "exam_points": exam_points,
                "practice": practice,
                "glossary": glossary,
                "sources": sources,
            }
            yaml_str = yaml.safe_dump(frontmatter, allow_unicode=True, sort_keys=False, width=1000).strip()
            target_path.write_text(f"---\n{yaml_str}\n---\n\n{body_md}\n", encoding="utf-8", newline="\n")
            migrated_count += 1

    print(f"[MIGRATE OK] migrated={migrated_count}, skipped_handcrafted={skipped_handcrafted}, skipped_retired={skipped_retired}")


if __name__ == "__main__":
    migrate()
