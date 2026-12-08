# LUT / HEBUT 学习站 v2（Cloudflare 全栈生产架构与运维手册）

面向 **LUT University（芬兰拉彭兰塔-拉赫蒂工业大学）** 与 **HEBUT（河北工业大学）芬兰校区双学位体系** 的跨学期教材级讲义、考前复习与社区共建平台。全站将 **15 门核心课程、143 篇 100% 教材级深度精修（`handcrafted`）讲义** 与 **802 份 R2 原始课件索引** 编译为按课分片（Sharded）的高性能静态站点，并由 **Cloudflare Workers + D1 + R2 + Turnstile** 提供站内秒发建课、27 种多格式资料直传、讲义讨论区、跨设备云同步及管理后台。

## 线上生产环境入口

| 入口 | 地址 | 说明 |
|---|---|---|
| **主站首页** | <https://lut-study-site.lut-study-site.workers.dev/> | 跨学期/跨校课程总览、在修/归档筛选、`Ctrl+K` 渐进式全局搜索、动态新建课程挂载 |
| **考前速查与闪卡** | <https://lut-study-site.lut-study-site.workers.dev/review.html> | 按课按需加载分片、必考/易错/待复习/错题四维筛选、SM-2 间隔重复闪卡、A4 双栏速查单打印 |
| **投稿与新建课程** | <https://lut-study-site.lut-study-site.workers.dev/submit.html> | 支持「站内立即发布（直传 R2 + D1）」「新建课程（`?mode=new-course`）」与「GitHub Issue 离线投稿」双轨工作流 |
| **维护者管理后台** | <https://lut-study-site.lut-study-site.workers.dev/admin.html> | `sessionStorage` 令牌鉴权、R2 容量与每日流量监控、班级口令一键开关、未审队列、一键硬删除（D1+R2 同步清理）与 IP 封禁 |
| **GitHub Pages 自动跳转** | <https://wzs39.github.io/lut-study-site/> | 零内联样式的路径保留重定向页（`index.html` + `404.html`），自动将旧域名及深层讲义链接无缝导向 Cloudflare 生产站 |

---

## 目录与全栈架构

```text
study-site-v2/
├── courses.yaml                       # 15 门课程主账本（含 term / school / status 跨学期与跨校元数据）
├── content/<course_id>/*.md           # 143 篇 UTF-8 Markdown + YAML Frontmatter 讲义真源（100% handcrafted）
├── data/courseware-index.json         # 802 份 R2 原始课件索引（706.6 MB，经隐私与提交目录严格清洗）
├── templates/                         # Jinja2 纸墨风格（Paper-and-Ink）模板（base / home / course / lecture / review / submit / course_dynamic / admin）
├── src/
│   ├── styles/app.css                 # 明暗双主题自适应设计令牌（零 linear-gradient、390px 零溢出）与 @media print A4 打印样式
│   └── scripts/
│       ├── app.js                     # LUTStore 状态与 SM-2 引擎、分片加载器、渐进式搜索、R2 课件抽屉与本地 JSON 备份合并
│       ├── community.js               # 静默 API 探测、动态课程挂载、讲义讨论区（引用回复/自删/举报）、云同步码与纯前端 SVG 二维码
│       ├── submit.js                  # 27 种格式校验、站内 multipart 直传发布、新建课程模式与 GitHub Issue 离线回退
│       ├── course-dynamic.js          # 同学自建动态课程详情页（course.html?id=<cid>）渲染器
│       └── admin.js                   # 维护者后台控制器（配额仪表、口令保护开关、审阅流、一键下架与 IP 封禁）
├── ssg/build.py                       # 静态站点编译器与质量门禁（--check）：输出 <15 KB review.html、search-core.json 与按课分片 assets/shards/course-*.json
├── worker/
│   ├── src/                           # Cloudflare Workers TypeScript API（index.ts / storage.ts / security.ts / webhook.ts / env.ts）
│   └── tests/worker.test.ts           # 基于 node:sqlite 真 SQLite D1 模拟与 R2 模拟的 Vitest 单元与安全契约套件
├── migrations/0001_init.sql           # Cloudflare D1 数据库 Schema（9 张表、索引与初始配额种子）
├── tools/
│   ├── new_course.py                  # 一键注册新课程并生成合规导论讲义脚手架 CLI
│   ├── moodle_sync_v2.py              # 解耦版 Moodle 增量同步 CLI（直读 courses.yaml、SHA-256 去重、隐私过滤、--dry-run 清单）
│   ├── courseware_index_v2.py         # R2 课件索引构建与零隐私泄漏校验器（--validate / --rebuild-from-v1）
│   ├── ingest_note_issue.py           # GitHub Issue「收录笔记」标签驱动的安全附件拉取、XSS 清洗与原子回滚入库工具
│   ├── migrate_from_v1.py             # 旧版 v1 JSON 幂等迁移工具（只读读取 ../study-site/）
│   └── setup_github_cf_secret.ps1     # 零泄漏交互式配置 GitHub Actions CLOUDFLARE_API_TOKEN 的 PowerShell 向导
├── redirect-pages/                    # GitHub Pages 保留路径跳转模板（index.html & 404.html）
├── tests/                             # Pytest + Playwright 全链路自动化测试（test_site_v2.py / test_phase0_tools.py / test_submit_and_ingest.py / test_community_e2e.py）
├── wrangler.jsonc                     # Cloudflare Workers + Assets + D1 (lut-study-db) + R2 (lut-study-courseware) 生产绑定配置
├── MIGRATION_SPEC.md                  # “双层深度（Two-Layer Depth）”教材级写作契约与门禁规范
└── .github/
    ├── ISSUE_TEMPLATE/                # submit-note.yml（笔记/资料投稿）与 errata.yml（单讲一键勘误反馈）
    └── workflows/                     # ci.yml、deploy-cloudflare.yml、deploy.yml（跳转页发布）、ingest-note.yml
```

---

## 课程覆盖总览（15 门课程 / 143 篇 100% `handcrafted` 教材级讲义）

全站 **143 篇讲义** 全部升级为 `quality: handcrafted` 教材级“双层深度”标准（参见 [MIGRATION_SPEC.md](MIGRATION_SPEC.md)），配套可折叠深水推导（`.deep-dive`）、完整分步例题（`.worked-example`）、主题自适应矢量图（CSS 变量驱动 SVG）、中英术语表、原始课件页码溯源、必考/易错考点与分步解析闪卡题库。

| 课程 ID | 课程代码 | 院校 | 学期 | 分类 | 课程名称 | 讲义数（`handcrafted` 精修） |
|---|---|---|---|---|---|---|
| `86` | `HDD5020` | `HEBUT` | `2025-2026` | `stem-cs` | 信息处理基础 | **14 (14)** |
| `30361` | `CT60A4050` | `LUT` | `2025-2026` | `stem-cs` | 软件工程基础 | **15 (15)** |
| `30565` | `BM20A9200` | `LUT` | `2025-2026` | `stem-math` | 数学 A | **18 (18)** |
| `30352` | `CT60A0250` | `LUT` | `2025-2026` | `stem-cs` | 编程基础 | **19 (19)** |
| `30332` | `CT30A1000` | `LUT` | `2025-2026` | `stem-cs` | 学习工具与 AI | **6 (6)** |
| `62` | `HDD4010` | `HEBUT` | `2025-2026` | `stem-math` | 工程数学 I | **8 (8)** |
| `80` | `HDD4020` | `HEBUT` | `2025-2026` | `stem-math` | 工程数学 II | **11 (11)** |
| `33295` | `K200DJ96` | `LUT` | `2025-2026` | `lang` | 芬兰语 1 | **12 (12)** |
| `34583` | `K200DJ99` | `LUT` | `2025-2026` | `lang` | 芬兰语 2 | **13 (13)** |
| `32632` | `KE00DA03` | `LUT` | `2025-2026` | `lang` | 大学英语 | **11 (11)** |
| `32667` | `KE00BX35` | `LUT` | `2025-2026` | `lang` | 英语语音 | **4 (4)** |
| `29428` | `ORIENT` | `LUT` | `2025-2026` | `guide` | LUT 数字导览 | **2 (2)** |
| `29911` | `BH60A7201` | `LUT` | `2025-2026` | `guide` | 循环经济 | **3 (3)** |
| `29913` | `BH60A7400` | `LUT` | `2025-2026` | `guide` | Climate.Now 气候 | **3 (3)** |
| `30331` | `CT10A9900` | `LUT` | `2025-2026` | `guide` | 学习导论 | **4 (4)** |
| **合计** | — | **LUT + HEBUT** | **2025-2026** | **4 大类别** | **15 门核心课程** | **143 / 143（100% `handcrafted`）** |

---

## 本地开发、构建校验与自动化测试

环境要求：**Python 3.12+** 与 **Node.js 22+**。

```bash
cd study-site-v2

# 1. 安装 Python 与 Node 依赖
pip install jinja2 markdown pyyaml beautifulsoup4 pytest playwright
python -m playwright install chromium
npm ci

# 2. 编译静态站点并运行全站门禁校验（Frontmatter Schema、LaTeX 残留、占位符、断链、SVG 变量、分片体积）
python -X utf8 ssg/build.py --check

# 3. 校验 R2 课件索引（802 份文件、有效课程 ID、零隐私路径）
python -X utf8 tools/courseware_index_v2.py --validate

# 4. 运行 Cloudflare Worker 类型检查与 Vitest 后端契约测试
npm run typecheck && npm test

# 5. 运行全量 Pytest 套件（工具链测试 + 投稿入库测试 + Playwright 双视口与社区全流程 E2E）
pytest -q tests/
```

### 本地全栈联调（Wrangler Dev）

```bash
# 首次本地联调可从模板创建 .dev.vars（已在 .gitignore 中忽略，切勿提交）
cp .dev.vars.example .dev.vars

# 初始化本地 D1 SQLite 数据库并启动 Worker + 静态资源服务
npx wrangler d1 migrations apply lut-study-db --local
npx wrangler dev
```

若仅需在纯静态模式下预览 `dist/`（所有社区接口会自动静默降级为离线模式且零控制台报错）：

```bash
python -m http.server -d dist 8000
```

---

## 跨学期课程扩展与 Moodle 增量同步工具

### 1. 一键开设新学期课程（`tools/new_course.py`）

无需手改模板或构建脚本，运行 CLI 即可向 `courses.yaml` 追加通过严格校验的课程条目，并在 `content/<id>/l01-overview.md` 自动生成合规导论讲义脚手架：

```bash
python -X utf8 tools/new_course.py \
  --id 35100 \
  --code CT60A5100 \
  --name-zh "分布式系统导论" \
  --name-en "Introduction to Distributed Systems" \
  --category stem-cs \
  --archetype stem \
  --term "2026-2027" \
  --school LUT \
  --status active \
  --summary "逻辑时钟、Raft 共识协议、复制状态机与容错存储。"
```

### 2. 解耦版 Moodle 课件增量同步（`tools/moodle_sync_v2.py`）

直接读取 `courses.yaml`（完全解耦旧版 v1 JSON），内置本地归档 SHA-256 字节级去重与严格隐私过滤（自动剔除 `Submissions/` 及学号/姓名敏感路径），并输出增量同步清单 JSON：

```bash
# 离线预检全部 15 门课程的本地归档哈希与隐私过滤统计（零网络请求）
python -X utf8 tools/moodle_sync_v2.py --dry-run

# 指定单门课程执行增量预检或同步
python -X utf8 tools/moodle_sync_v2.py --dry-run --course-id 30565
```

---

## 社区共建、安全防护与管理后台机制

1. **站内秒发共建（先发后审，零登录门槛）**：
   - **同学自建课程**：在 `submit.html?mode=new-course` 填写课程代码、中英文名称、院校与学期，通过 Turnstile 校验后立即写入 D1，首页实时挂载「同学建课」卡片并生成 `course.html?id=<cid>` 专属课程页。
   - **多格式学习资料与笔记直传**：支持向已有或新开章节直接上传 `.pdf`、`.pptx`、`.ppt`、`.docx`、`.doc`、`.xlsx`、`.xls`、`.csv`、`.md`、`.txt`、`.py`、`.ipynb`、`.json`、`.yaml`、`.yml`、`.sql`、`.tex`、`.png`、`.jpg`、`.jpeg`、`.webp`、`.gif`、`.mp3`、`.m4a`、`.wav`、`.mp4`、`.zip` 共 **27 种白名单格式**（单文件 ≤ **25 MiB**，单次总计 ≤ **100 MiB**，最多 **10 个文件**）。
   - **高危载荷硬拦截**：前后端双重拒绝 `.html`、`.htm`、`.xhtml`、`.svg`、`.js`、`.mjs`、`.cjs`、`.exe`、`.dll`、`.bat`、`.cmd`、`.ps1`、`.sh`、`.jar` 等 **20 种高危扩展名**；Worker `/api/files/*` 下载流强制附加 `X-Content-Type-Options: nosniff`、`Content-Security-Policy: sandbox` 与安全 `Content-Disposition`（仅 PDF/图片允许 `inline`，其余一律强制 `attachment`）。
2. **免费额度熔断与防刷护栏（零账单失控风险）**：
   - **R2 双重容量熔断**：总占用达到 **8.5 GiB**（含 706.6 MB 既有课件基线，预留 1.5 GiB 安全缓冲）或 UTC 当日上传量达到 **500 MiB** 时，自动熔断暂停新文件上传（`uploadsPaused: true`），不影响阅读、评论与 GitHub Issue 投稿。
   - **Turnstile + 速率限制 + 班级口令**：所有写接口强制校验 Cloudflare Turnstile 服务端令牌（限定生产域名与 action）并执行按 IP 哈希滑动窗口限流（建课 `2/24h`、上传 `5/h`、评论 `20/h`、举报 `10/h`）；遇到突发灌水可在后台一键开启「班级口令」门禁。
3. **讲义讨论区、一键纠错与跨设备云同步**：
   - 每篇讲义底部内置轻量讨论区（支持引用回复、基于本地随机令牌的作者自删、一键举报 `#report-modal`），讲义操作栏提供「打印 A4 速查单」与「一键纠错反馈 ↗」（自动预填 `.github/ISSUE_TEMPLATE/errata.yml`）。
   - 顶栏与首页「云同步 / 备份」支持一键生成 `LUT-XXXX-XXXX-XXXX` 同步码及纯前端零外部依赖 SVG 二维码，跨手机/电脑合并章节学习状态与 SM-2 闪卡复习进度，同时保留 100% 离线可用的本地 JSON 导入/导出。
4. **维护者管理后台（`/admin.html`）**：
   - 管理员令牌仅保存在浏览器当前会话 `sessionStorage['lut-v2-admin-token']`（不落入 `localStorage`）。本地运维人员可在被 Git 忽略的 `study-site-v2/.dev.vars` 中查看当前生产环境的 `ADMIN_TOKEN` 与 `CLASS_PASSCODE`。
   - 支持查看 R2 总容量与今日上传进度条、一键切换口令保护、分类审阅未审内容、**一键硬删除违规记录（自动同步删除 D1 行与关联 R2 对象并回收配额计数）**，以及按脱敏 IP 哈希一键封禁/解封。

---

## Cloudflare 生产部署与 CI/CD 运维指南

### 1. 本机 Wrangler 直接发布

已通过 `wrangler login` 授权的维护者可随时在本地构建并发布到 Cloudflare 全球边缘节点：

```bash
cd study-site-v2
python -X utf8 ssg/build.py --check
npm run cf-typegen && npm run typecheck && npm test
npx wrangler d1 migrations apply lut-study-db --remote
npx wrangler deploy
```

### 2. GitHub Actions 自动发布配置（`deploy-cloudflare.yml`）

仓库包含三条核心自动化流水线：
- **`.github/workflows/ci.yml`**：每次 `push` / `pull_request` 自动在 Ubuntu 上运行 Python 3.12 构建门禁、R2 索引校验、Pytest 单元测试、Playwright Chromium 双视口 E2E 以及 Node 22 Worker 类型与 Vitest 测试。
- **`.github/workflows/deploy.yml`**：将 `redirect-pages/` 发布至 GitHub Pages，保持旧链接永久平滑跳转至 Cloudflare 生产域名。
- **`.github/workflows/deploy-cloudflare.yml`**（以及 `ingest-note.yml` 审核入库后的自动触发）：当仓库配置了 `CLOUDFLARE_API_TOKEN` Secret 时，自动执行 `wrangler d1 migrations apply lut-study-db --remote` 与 `wrangler deploy`（未配置令牌时安全跳过并输出提示日志）。

仓库的 `CLOUDFLARE_ACCOUNT_ID`（`9fa91f44941cefd1b75100c91f63611d`）已配置完成。若需启用 GitHub Actions 全自动 Cloudflare 发布，请在本地 PowerShell 运行零泄漏交互式向导脚本配置 `CLOUDFLARE_API_TOKEN`：

```powershell
cd C:\Users\qwe\lut-moodle-review\study-site-v2
.\tools\setup_github_cf_secret.ps1
```

该脚本会引导你在 Cloudflare 控制台使用 *Edit Cloudflare Workers* 模板（附加 *Account → D1 → Edit* 权限）创建最小权限 API Token，以隐藏输入（`Read-Host -AsSecureString`）在内存中直接通过 `stdin` 写入 GitHub Actions Secret（全程不回显、不落盘、不进入命令行历史），并自动触发一次 `deploy-cloudflare.yml` 完成线上验证。
