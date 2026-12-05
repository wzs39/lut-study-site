# LUT 讲义站 v2 (`study-site-v2`)

面向 LUT / Saimaa 课程体系的静态讲义与考前复习站：将 **15 门课程、143 篇讲义**（13 篇深度手写示范 + 130 篇规范化迁移）编译为 **160 个静态 HTML 页面**，配套本地全文索引、考前速查与闪卡练习系统。

## 目录结构

```text
study-site-v2/
├── courses.yaml                 # 15 门课程清单、分类与章节大纲顺序
├── content/<course_id>/*.md     # UTF-8 Markdown + YAML Frontmatter 讲义源文件（143 篇）
├── templates/                   # Jinja2 模板（base / home / course / lecture / review）
├── src/
│   ├── styles/app.css           # 明暗双主题自适应样式与打印样式
│   └── scripts/app.js           # 搜索弹层、目录高亮、练习闪卡与快捷键
├── ssg/build.py                 # 静态站点生成器与结构/质量校验门禁（--check）
├── tools/migrate_from_v1.py     # 从 ../study-site/content/*.json 幂等迁移工具
├── tests/test_site_v2.py        # Pytest 回归与构建产物测试套件
├── dist/                        # 构建产物目录（Git 忽略，由 build.py 生成）
├── MIGRATION_SPEC.md            # “双层深度”内容契约与模板规范
└── .github/workflows/deploy.yml # GitHub Pages 自动构建与发布工作流
```

## 课程覆盖总览（15 门课程 / 143 讲）

| 课程 ID | 课程代码 | 分类 | 课程名称 | 讲义数（手写示范） |
|---|---|---|---|---|
| `86` | `HDD5020` | `stem-cs` | 信息处理基础 | 14 (3) |
| `30361` | `CT60A4050` | `stem-cs` | 软件工程基础 | 15 (2) |
| `30565` | `BM20A9200` | `stem-math` | 数学 A | 18 (3) |
| `30352` | `CT60A0250` | `stem-cs` | 编程基础 | 19 (2) |
| `30332` | `CT30A1000` | `stem-cs` | 学习工具与 AI | 6 (0) |
| `62` | `HDD4010` | `stem-math` | 工程数学 I | 8 (0) |
| `80` | `HDD4020` | `stem-math` | 工程数学 II | 11 (0) |
| `33295` | `K200DJ96` | `lang` | 芬兰语 1 | 12 (1) |
| `34583` | `K200DJ99` | `lang` | 芬兰语 2 | 13 (1) |
| `32632` | `KE00DA03` | `lang` | 大学英语 | 11 (0) |
| `32667` | `KE00BX35` | `lang` | 英语语音 | 4 (0) |
| `29428` | `ORIENT` | `guide` | LUT 数字导览 | 2 (1) |
| `29911` | `BH60A7201` | `guide` | 循环经济 | 3 (0) |
| `29913` | `BH60A7400` | `guide` | Climate.Now 气候 | 3 (0) |
| `30331` | `CT10A9900` | `guide` | 学习导论 | 4 (0) |

## 本地构建、校验与预览

环境要求：Python 3.12+。

```bash
cd study-site-v2
pip install jinja2 markdown pyyaml beautifulsoup4 pytest

# 1. 构建并运行全站门禁校验（Schema、LaTeX 残留、占位符/重复答案、断链、SVG 契约）
python -X utf8 ssg/build.py --check

# 2. 运行自动化测试
python -m pytest -q

# 3. 本地静态服务器预览 dist/
python -m http.server -d dist 8000
```

访问 `http://127.0.0.1:8000/` 即可浏览首页、`c/<course_id>/<slug>.html` 讲义页与 `review.html` 考前闪卡页。

## 内容迁移、投稿与审核入库

### 1. v1 内容迁移

- `content/<course_id>/<slug>.md` 是唯一内容真源，遵循 [MIGRATION_SPEC.md](MIGRATION_SPEC.md) 的 Frontmatter 与双层深度约定。
- 若需从旧版 `../study-site/content/*.json` 重新同步带 `quality: migrated` 标记的讲义，可运行：
  ```bash
  python -X utf8 tools/migrate_from_v1.py
  ```
  脚本对 `../study-site/` 严格只读，且会自动跳过 `HANDCRAFTED_SLUGS` 及所有非 `migrated`（含 `contributed`）的讲义。

### 2. 同学投稿流程（`submit.html` → GitHub Issue）

1. 访问站点顶栏 **投稿笔记**（`submit.html`，或在课程页点击「投稿本课笔记 / 新开章节 →」、讲义页点击「补充本章节笔记」自动预填课程与章节）。
2. 选择「提交到已有章节」或「新开一个章节」，填写笔记标题、≤80 字摘要（TL;DR）、可选署名及不少于 60 字的 Markdown 正文（支持实时预览与推荐模板）。
3. 勾选发布确认后，点击 **在 GitHub 上提交投稿 ↗** 跳转预填 Issue Form（`.github/ISSUE_TEMPLATE/submit-note.yml`），也可下载 `.md` 文件或复制完整 YAML+Markdown。

### 3. 维护者审核与自动入库（`收录笔记`）

- 维护者在 GitHub Issue 页面审核内容无误后，为其添加 **`收录笔记`** 标签，即自动触发 `.github/workflows/ingest-note.yml`：
  1. 运行 `python -X utf8 tools/ingest_note_issue.py --event-path "$GITHUB_EVENT_PATH"` 解析 Issue 表单字段。
  2. 执行参数合法性与 XSS 清洗校验，生成确定性 `contrib-...` slug（写入 `content/<course_id>/<slug>.md`，标记 `quality: contributed` 与 `contributor`）；若为新开章节则同步追加至 `courses.yaml` 并更新章节与讲义计数。
  3. 通过 `.github/note-ingest-ledger.json` 记录 SHA-256 防止重复入库，运行 `python -X utf8 ssg/build.py --check` 校验全站，校验失败自动回滚，校验通过则自动提交推送并触发 GitHub Pages 重新部署。

## GitHub Pages 部署

仓库包含 `.github/workflows/deploy.yml`：推送至 `main` 分支或手动触发 `workflow_dispatch` 时，CI 会安装依赖、执行 `python -X utf8 ssg/build.py --check`，并仅上传构建产物 `dist/` 至 GitHub Pages 完成发布（需在仓库 **Settings → Pages → Build and deployment → Source** 中选择 **GitHub Actions**）。
