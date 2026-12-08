# `study-site-v2` 内容迁移与“双层深度”写作规范（MIGRATION_SPEC）

本规范取代旧版 `BRIEF.md` 与 `SPEC.md`，约束所有迁移至 `study-site-v2/content/<course_id>/<slug>.md` 的讲义文档，执行 **Two-Layer Depth（主干详实清晰 + 深度推导完备）** 教材级编写标准。

## 1. 目录与构建架构

- **课程元数据**：`courses.yaml`（唯一课程清单、分类与大纲顺序）。
- **讲义源文件**：`content/<course_id>/<slug>.md`（UTF-8 Markdown + YAML Frontmatter，唯一内容真源）。
- **模板与静态资源**：`templates/*.html`（Jinja2）、`src/styles/app.css`、`src/scripts/app.js`。
- **构建产物**：`dist/`（由 `python ssg/build.py` 生成，**禁止**手改产物或把构建产物提交至 Git）。

## 2. YAML Frontmatter 必填契约

```yaml
id: "86/w3-signed-numbers-and-float"
course_id: "86"
slug: "w3-signed-numbers-and-float"
chapter: "第 2 章 数制与数据表示"
order: 3
archetype: "stem" # stem | language | guide
title: "有符号数、补码与 IEEE 754 浮点数"
subtitle: "Signed Integers, Two's Complement & Floating Point"
tldr: "一句话核心摘要（不超过 80 字符）"
prerequisites:
  - "二进制与十六进制位置记数法"
outcomes:
  - "2 到 5 条可检验的学习目标"
exam_points:
  - tier: "must" # must（必考）| warn（易错）
    title: "考点标题"
    detail: "精炼结论与判分要点（可用 Unicode 上下标）"
practice:
  - id: "q1"
    prompt: "题干文本"
    hint: "可选思路提示"
    answer: "分步解析与答案"
glossary:
  - en: "Two's Complement"
    zh: "二进制补码"
    note: "以 -2^(n-1) 作为最高位权重的有符号表示"
sources:
  - file: "Week3- Digital Data Encoding_Lecture3.pdf"
    pages: "p.1-24"
    note: "补码与 IEEE 754 主讲义"
```

## 3. “双层深度”内容约定（`md_in_html` 已启用）

1. **主干层（清晰、完整、直接可读）**
   - 完整展开核心定理/机制/工作流、完整编解码或求解步骤、对比表格与典型工程边界，不得把核心大纲（如 Agile/XP/Scrum 主体）藏入折叠框。
   - 关键例题使用 `.worked-example` 模块（支持内嵌 Markdown 列表/表格/代码块）：
     ```html
     <div class="worked-example" markdown="1">
     <div class="example-label">例题 · 标题</div>

     题目、分步演算与关键结论……

     </div>
     ```
2. **深水层（折叠进阶推导，不打断主干阅读）**
   - 数学证明、历史兼容细节或高级工程扩展放入 `<details class="deep-dive" markdown="1">`：
     ```html
     <details class="deep-dive" markdown="1">
     <summary>深水推导：标题</summary>

     完整证明或底层细节……

     </details>
     ```

## 4. 三类课程原型与硬性门禁（`python ssg/build.py --check`）

| 原型 (`archetype`) | 核心正文长度（不含 SVG/HTML 标签） | 模块数 (`##`) | `##` + `###` 总数 | `practice` 题数 | 必备结构块 |
|---|---|---|---|---|---|
| **`stem`** | **4,500–14,000 字符** | 3–6 | <= 24 | >= 5 | >= 1 `.worked-example`、>= 2 `.deep-dive`、>= 1 主题自适应 SVG |
| **`language`** | **2,500–10,000 字符** | 3–6 | <= 24 | >= 4 | 语法规则对比表、高频句型模板与易错纠偏 |
| **`guide`** | **1,500–5,000 字符** | 3–6 | <= 24 | 可选（可 `[]`） | 行动清单、速查表与支持路径（`exam_points` 可 `[]`） |

全站通用红线：
- **禁止 `#` 一级标题**进入正文（`<h1>` 由模板从 `title` 渲染）。
- **数学格式**：禁用 `$...$`、`$$...$$` 与 `\frac`、`\Delta` 等原始 LaTeX；统一使用 Unicode 数学符号（`≤ ≥ ≠ ∈ ∀ ∃ → × −`）与 `<sup>`/`<sub>`。
- **禁用腔调与空桩**：禁止出现 `课件指出`、`课件称它为`、`课件列了`、`本机核验` 等流水账表达，禁止 `TODO`、`TBD`、`// ...`。
- **主题自适应 SVG**：`<figure class="diagram"><svg viewBox="..." role="img" aria-label="...">` 仅允许使用 CSS 变量（`var(--surface)`、`var(--surface-alt)`、`var(--ink)`、`var(--muted)`、`var(--line)`、`var(--accent)`、`var(--accent-soft)`、`var(--warn)`、`var(--warn-soft)`），严禁写死 `#ffffff`、`#f8fafc`、`#0f172a` 等色值。
- **渲染校验**：零内联 `<style>`、反闪烁 `<script>` < 300 字节、全部相对链接与锚点必须真实可解析。
