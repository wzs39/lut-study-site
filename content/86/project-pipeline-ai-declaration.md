---
id: 86/project-pipeline-ai-declaration
course_id: "86"
slug: project-pipeline-ai-declaration
chapter: 项目实践
order: 14
archetype: stem
quality: handcrafted
title: 项目 · 数据流水线、报告与AI使用声明
subtitle: Project pipeline and AI declaration
tldr: 掌握 HDD5020 五段项目交付规范、Week 13 清洗/缩放/One-Hot 算法及如实 AI 使用声明。
prerequisites:
  - 数据采集渠道、五维质量核验与 Python 验证规则（Week 12）
  - 基础描述统计（均值、中位数、方差）与 Python / Excel 表格操作
outcomes:
  - 按照 Project Part 1–5 设计并实现端到端可复现数据流水线，拒绝“直接下载现成数据集”或“爬练习网站”
  - 综合运用 Week 13 清洗技术（缺失值 Mean/Median/Mode、主键去重、格式统一与异常核查）并保留审计记录
  - 熟练计算类别变量的 One-Hot 编码与数值特征的 Min-Max 归一化、Z-score 标准化及数据聚合
  - 针对研究问题配齐至少三类互补可视化图表，并在解释发现时严守“相关不蕴含因果”边界
  - 依据课程强制规范撰写完整、可核验且不遗漏的 AI 使用声明（AI Usage Declaration）
exam_points:
  - tier: must
    title: Part 1 真实采集红线与完整项目交付目录结构
    detail: 必须用爬虫、API 或工具自行采集真实数据（严禁直接下载现成数据集，严禁使用 quotes.toscrape.com 等练习站充数）。标准交付含 data/（原始与清洗 CSV）、scripts/（Python 脚本）与 report.pdf。
  - tier: must
    title: Week 13 数据清洗（Mean / Median / Mode 选用依据与去重）
    detail: 数值分布均衡无极值时可用均值（Mean）填补，存在极端离群值时中位数（Median）更稳健，类别数据常用众数（Mode）或 "Unknown"；去除重复前必须先确定唯一标识业务主键。
  - tier: must
    title: Week 13 特征变换公式：One-Hot、Min-Max 与 Z-score
    detail: 无序类别（如国家）须用 One-Hot 独热二进制列，不可编为 1, 2, 3 引入虚假大小顺序；Min-Max 缩放到 [0,1]：x' = (x − x_min)/(x_max − x_min)；Z-score 标准化：z = (x − μ)/σ。
  - tier: warn
    title: 可视化三图型互补要求与“相关 ≠ 因果”红线
    detail: 至少三种不同类型图表（如时间折线 + 分布直方图 + 分组箱线图/散点/热图），三张不同颜色折线图不满足要求。两列呈统计学相关可能是混杂因素或共同时间趋势所致，无因果识别设计不得写因果结论。
  - tier: warn
    title: 强制 AI 使用声明（缺失直接不评分，虚报可判不及格）
    detail: 必须在报告中列明所用全部 AI 系统名称及其具体用途和章节位置，或明确声明未使用任何 AI。缺漏该声明视为作品不完整不予评分；声称未用但 Turnitin AI 检测高风险足以单独导致挂科。
practice:
  - id: q1
    prompt: 在 HDD5020 课程项目中，能否直接从 Kaggle 或开放网站下载一个现成 CSV 文件作为全部 Part 1 数据采集工作？如果用爬虫练习网站代替呢？
    hint: 对照 Project_Instruction.pdf Part 1 的两条显性禁止条款作答。
    answer: 两者均明确禁止！Part 1 要求学生选择真实有意义的数据源，亲自编写或配置爬虫、API 请求或采集工具获取数据，并记录来源结构、请求方法与脚本。直接下载现成静态数据集或使用 `quotes.toscrape.com` 等纯教学练习站均不符合采集要求（静态公开数据集最多仅作辅助参照）。
  - id: q2
    prompt: 一份项目报告包含三张图：分别为 2024 年 1 月、2 月、3 月用红、蓝、绿三种颜色绘制的气温变化折线图。这是否满足 Part 4 “至少三种不同可视化”的要求？应当如何修改？
    hint: 区分“更换图形的数据子集/配色”与“使用不同统计表达能力的图形类型”。
    answer: 不满足！改变颜色或时间切片后，三张图依然全部属于同一类“时间折线图”，仅回答时间序列趋势。应当结合问题配齐三种结构互补的图形：例如用**折线图**追踪时间变化、用**直方图**揭示温度分布偏态、用**分组箱线图**比较不同月份或站点的中位数与离群范围（或用散点图探索双变量相关）。每张图均须配清晰标题、带单位坐标轴及文字解读。
  - id: q3
    prompt: 某采集表原始有 100 行，按主键去重后剩 90 个独立观测；这 90 个观测中又有 6 个温度缺失、4 个越界无效且二者互不重叠，最终剩 80 个有效值。为什么不能直接把有效率统称为 80% 而不作解释？
    hint: 对比以“去重后独立观测数 90”为分母和以“原始采集行数 100”为分母时各自衡量的工程意义。
    answer: 两个分母对应不同指标，必须分开标明：① 若评价**去重后独立观测的质量合格率**，分母应是 `90`，有效率为 `80 / 90 ≈ 88.9%`（完整率为 `84 / 90 ≈ 93.3%`）；② `80 / 100 = 80%` 衡量的则是“相对未经去重的原始行，最终保留数据的总占比”。混用分母会误导读者以为缺失与无效高达两成。此外若 4 个无效值与 6 个缺失有重叠，需先求集合并集再算余量。
  - id: q4
    prompt: 某两人合作小组在完成项目时，只提交了 `report.pdf` 和几张导出图表图片，认为“表格数据过程太乱就不交清洗后 CSV 和脚本了”。这会扣掉哪些核心交付要求？
    hint: 回顾 Project_Instruction.pdf Section 4 & 5 列明的各阶段 Deliverable 文件清单。
    answer: 团队人数（1 人或 2 人）不减免任何工程交付物！根据规范必须同时提交：**`data/` 目录**（含原始数据集与 Part 2 要求的清洗后 `clean.csv`）、**`scripts/` 目录**（使用 Python 时必须提交采集与清洗脚本，并在分析中呈现清洗前后对比），以及 **`report.pdf`**。缺失原始与清洗数据及脚本将直接破坏“预处理”与“可复现性”两项核心评分维度。
  - id: q5
    prompt: 已知数据集五个原始数值为 `10, 20, 30, 40, 50`，分别计算数值 `x = 30` 和 `x = 50` 经 Min-Max 归一化（目标区间 `[0, 1]`）后的结果；若另一组特征均值 `μ = 50`、标准差 `σ = 10`，将 `x = 70` 转换为 Z-score 并解释其含义。
    hint: 代入 Min-Max 公式 (x − x_min)/(x_max − x_min) 与 Z-score 公式 (x − μ)/σ；留意 x_min=10, x_max=50。
    answer: ① **Min-Max 归一化**：`x_min = 10, x_max = 50`，极差 `40`。`x = 30` → `(30 − 10) / (50 − 10) = 20 / 40 =` **`0.50`**；`x = 50` → `(50 − 10) / 40 =` **`1.00`**（全序列映射为 `0.00, 0.25, 0.50, 0.75, 1.00`）。② **Z-score 标准化**：`z = (70 − 50) / 10 =` **`+2.0`**，表明该观测值恰好高于样本均值 `2` 个标准差（`z = 0` 代表恰好等于均值，负值代表低于均值）。
  - id: q6
    prompt: 某同学全篇项目代码和统计完全自己手写，仅用大语言模型帮忙润色了报告引言里的几句英文语法，他是否可以在 AI Usage Declaration 里勾选“未使用任何 AI 工具”？
    hint: 对照 AI_Usage_Declaration.pdf 列举的四类典型使用场景以及违规惩罚条款。
    answer: 绝对不可以！官方声明明确将 **proofreading（语言润色校验）** 列为须申报的典型 AI 用途示例（与插图、构思、代码生成并列）。正确做法是在声明中如实写明所用 AI 系统名称，并说明仅用于“特定章节的英文语言润色与语法校对”，以及人工核对原意未变的步骤。隐瞒申报若在 Turnitin AI 检测中触发高风险，足以直接导致整份项目不及格。
glossary:
  - en: Data Pipeline
    zh: 数据处理流水线
    note: 将采集（Acquisition）、清洗预处理（Preprocessing）、探索分析（EDA）与可视化报告串联的自动化可复现流程。
  - en: Data Preprocessing
    zh: 数据预处理
    note: 包括数据清洗（修补缺漏、去重、纠错）与数据变换（格式、编码、缩放）在内的准备阶段，常需迭代执行。
  - en: Mean / Median / Mode Imputation
    zh: 均值、中位数与众数插补
    note: 替换缺失值的三类统计量；分布均衡用均值，存在极端离群值用稳健的中位数，类别字段用众数或 "Unknown"。
  - en: One-Hot Encoding
    zh: 独热编码
    note: 为无序类别（如国家、状态）的每个取值新建独立 0/1 二进制列，避免赋予 1/2/3 引入虚假数值大小排序。
  - en: Min-Max Normalization
    zh: 最小–最大归一化
    note: 按 x' = (x − x_min) / (x_max − x_min) 将连续数值特征线性映射到公共区间（常为 [0, 1]）。
  - en: Z-score Standardization
    zh: Z-score 标准化
    note: 按 z = (x − μ) / σ 将数值转换为距均值多少个标准差的无量纲尺度，消除量纲与极值压制。
  - en: Data Aggregation
    zh: 数据聚合
    note: 按分组键（如月份、班级、站点）将细粒度多行观测汇总为均值、总和或计数等宏观摘要指标。
  - en: Exploratory Data Analysis (EDA)
    zh: 探索性数据分析
    note: 通过描述统计、相关性与图形分布揭示数据模式与假设线索，其结论不能直接等同于因果证明。
  - en: Reproducibility
    zh: 可复现性
    note: 基于保留的原始采集数据、脚本与明确清洗规则，他人可完整重跑并得到一致表格与图表的能力。
  - en: AI Usage Declaration
    zh: AI 使用声明
    note: 课程项目报告强制附录，须如实写明项目中使用过的全部 AI 系统、具体用途与位置，或声明完全未使用。
sources:
  - file: Project/Project_Instruction.pdf
    pages: p1–p3
    note: 五阶段项目规范（采集/预处理/EDA/3+图/报告）、工具建议、交付目录、五维评分标准与七大参考选题
  - file: Project/AI_Usage_Declaration.pdf
    pages: p1
    note: LUT 合作课程强制 AI 声明三条清单、不申报不评分与 Turnitin 虚假声明挂科条款
  - file: Week13- Data Preprocessing and Transformation/Lecture13.pdf
    pages: p1–p34
    note: 数据清洗（缺失插补、Mean/Median/Mode、主键去重、离群值调查）与特征变换（数据类型、One-Hot、Min-Max、Z-score、聚合）
---

## 1. 从问题到可复现证据：项目五段规范与目录体系

课程项目（Team Project，占总评 `15%`，支持 `1` 人独立或 `2` 人组队完成）要求将第 12–13 周的理论落地为完整的真实数据工程流水线。开展前必须先写死**研究问题与观测单位**——例如“同一气象站在不同月份的日平均气温分布如何演变？”中，每一行严格代表“某站点的某一天”，绝不可把不同城市或小时级与日级混在同一个表里计算均值。

下表汇总了官方 `Project_Instruction.pdf` 的五阶段硬性规范及对应的可复核工程证据：

| 项目阶段 | 官方要求核心内容 | 推荐工具与可复核交付物 |
|---|---|---|
| **Part 1 · 数据采集** | 自选有意义主题，使用 **Web 爬虫、API 或工具**采集真实数据；**严禁直接下载现成静态数据集**，**严禁爬取 `quotes.toscrape.com` 等练习网站** | Python / Excel / Octoparse；脚本 + 原始请求参数与采集副本 |
| **Part 2 · 预处理** | 处理缺失值、转换数据类型（如字符串转日期/数字）、去重与消除不一致、按需归一化/缩放并派生新特征列 | 保存清洗后的 **`clean.csv`**，报告/笔记本须展示**处理前后对照示例** |
| **Part 3 · 数据分析** | 计算描述统计量（均值、中位数、方差等）、挖掘趋势与相关性、按关键字段分组聚合；可选配回归或聚类模型 | 统计摘要表，**写清每个指标的单位、样本数及缺失处置** |
| **Part 4 · 可视化** | 制作**至少三种不同类型图表**（如直方图/柱状图 + 散点/折线图 + 热图/箱线图）；**交互式仪表板为可选加分项** | 图表须带清晰标题、带单位坐标轴标签与简明文字解读 |
| **Part 5 · 报告总结** | 提交涵盖标题作者、数据描述、预处理摘要、主发现、图表解读与简短结论的报告，并附强制 **AI 使用声明** | 统一打包 **`data/`**（raw + clean）、**`scripts/`**（用 Python 时必交）、**`report.pdf`** |

评估维度涵盖采集有效性与规模、预处理严谨度、分析洞察力、图表丰富与清晰度以及整体文档可复现性。七个官方推荐方向包括：**气候**（10 年温度/降水走势）、**健康**（跨区疫苗接种率与感染率）、**交通**（城市拥堵模式）、**媒体**（IMDb/TMDB 电影热度与评分）、**金融**（股市或加密货币走势）、**环境**（各国 CO₂ 排放对比）及**电商**（购买行为分析）。

<figure class="diagram">
<svg viewBox="0 0 640 175" width="100%" role="img" aria-label="HDD5020五阶段可复现数据工程流水线与交付目录映射">
  <rect x="8" y="8" width="624" height="159" rx="10" fill="var(--surface)" stroke="var(--line)"/>
  <text x="24" y="32" font-size="13" font-weight="600" fill="var(--ink)">端到端可复现项目流水线：从原始响应到洁净特征表与报告交付</text>
  <rect x="24" y="48" width="108" height="48" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="78" y="67" font-size="11" font-weight="700" text-anchor="middle" fill="var(--accent)">1. 真实采集</text>
  <text x="78" y="84" font-size="10" text-anchor="middle" fill="var(--ink)">API/爬虫 → raw/</text>
  <text x="142" y="75" font-size="13" font-weight="700" text-anchor="middle" fill="var(--accent)">→</text>
  <rect x="152" y="48" width="114" height="48" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="209" y="67" font-size="11" font-weight="700" text-anchor="middle" fill="var(--accent)">2. 清洗变换</text>
  <text x="209" y="84" font-size="10" text-anchor="middle" fill="var(--ink)">去重·插补·缩放</text>
  <text x="276" y="75" font-size="13" font-weight="700" text-anchor="middle" fill="var(--accent)">→</text>
  <rect x="286" y="48" width="104" height="48" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="338" y="67" font-size="11" font-weight="700" text-anchor="middle" fill="var(--accent)">3. EDA 统计</text>
  <text x="338" y="84" font-size="10" text-anchor="middle" fill="var(--ink)">聚合 · 相关性</text>
  <text x="400" y="75" font-size="13" font-weight="700" text-anchor="middle" fill="var(--accent)">→</text>
  <rect x="410" y="48" width="104" height="48" rx="6" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="462" y="67" font-size="11" font-weight="700" text-anchor="middle" fill="var(--ok)">4. 三类绘图</text>
  <text x="462" y="84" font-size="10" text-anchor="middle" fill="var(--ink)">折线·直方·箱线</text>
  <text x="524" y="75" font-size="13" font-weight="700" text-anchor="middle" fill="var(--accent)">→</text>
  <rect x="534" y="48" width="82" height="48" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="575" y="67" font-size="11" font-weight="700" text-anchor="middle" fill="var(--warn)">5. 报告提交</text>
  <text x="575" y="84" font-size="10" text-anchor="middle" fill="var(--ink)">含 AI 声明</text>
  <rect x="24" y="110" width="592" height="40" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="320" y="134" font-size="11" font-family="monospace" text-anchor="middle" fill="var(--ink)">交付标准包：project/{ data/(raw + clean.csv), scripts/*.py, report.pdf (含 AI Declaration) }</text>
</svg>
<figcaption>图 1：五阶段操作必须保留 raw 副本与前后转化对比证据，保证审阅者能由原始数据重跑全部图表</figcaption>
</figure>

## 2. 数据清洗技术（Week 13）：缺失、重复与离群值策略

真实世界抓回的数据绝非即插即用，**数据预处理（Data Preprocessing）**是连接原始响应与可靠统计的必经桥梁，且常伴随**`原始数据 → 探查（Inspection） → 清洗（Cleaning） → 变换（Transformation） → 成品数据`**的迭代循环。核心清洗决策必须基于业务语义而非粗暴自动化删改：

1. **缺失值处置三选一**：
   - **删除含缺失行**：仅适用于极少数行受损、剩余样本充足且不会引入选择偏斜时；
   - **统计或定值替代**：数值型可选**均值（Mean）**、**中位数（Median）**或**众数（Mode）**；类别型可用 `"Unknown"` 或有依据的众数（记住替换值仅是估算，并非学生真实成绩！）。**极值稳健选型**：看数据集 `2, 3, 3, 4, 18`——均值 `Mean = 6` 被极端值 `18` 严重拉偏，而 **`Median = 3`** 与 **`Mode = 3`** 稳健不受极值干扰；
   - **保留原状**：若所用统计或分组接口支持直接跳过 `NaN`，切忌随意填 `0`。
2. **业务键去重与格式归一**：两行数据相似未必是重复，必须先锁定业务主键（如交易号 `Transaction ID` 或 `(站点, 日期)`）后再剔除确认冗余行；同步统一混杂的日期（如 `23/11/2026` 与 `11/23/2026` 统一为 ISO `YYYY-MM-DD`）、大小写与度量衡单位（厘米换米）。
3. **离群值（Outlier）调查与字段精简**：偏离主分布的数据点既可能是录入笔误（`Age = -5`, `GPA = 6.5`），也可能是**真实罕见事件**（工业炉窑测出 `500 °C`）——先溯源核实再决定保留、修正或剔除；在隐私允许前提下删除分析任务完全不需要的冗余个人字段（如做“按年龄统计 GPA”时剔除邮箱与家庭住址）。

## 3. 数据变换算法（Week 13）：独热编码、归一化与标准化

清洗洁净后，**数据变换（Data Transformation）**将数据转换为适配建模与可视化对比的数学结构（**类型转换 → 格式/单位统一 → 类别编码 → 数值缩放 → 聚合汇总**）：

- **无序类别变换：One-Hot 独热编码**：Grades（`A=4, B=3, C=2, D=1`）具有天然高低次序，可直接映射有序整数；但国家名（`Finland, Sweden, Germany`）**毫无大小先后关系**！若强行赋值为 `1, 2, 3` 会误导距离或线性模型以为“德国 = 3 × 芬兰”。**One-Hot 编码**为每种类别生成独立 `0/1` 二进制列（`Finland → [1, 0, 0]`、`Sweden → [0, 1, 0]`、`Germany → [0, 0, 1]`），彻底消除人为序关系。
- **消除量纲支配：Min-Max 与 Z-score**：当“年龄（`18–60`）”与“年收入（`20,000–100,000`）”同表运算时，后者动辄上万的绝对值会彻底淹没年龄变化。两种经典缩放公式对比如下：
  - **Min-Max 归一化**：压缩到 `[0, 1]` 固定闭区间：**`x' = (x − x_min) / (x_max − x_min)`**；
  - **Z-score 标准化**：对齐为均值 `0`、标准差 `1`：**`z = (x − μ) / σ`**（`z = 0` 即等于均值，`z > 0` 表示高于均值多少个标准差）。
- **数据聚合（Aggregation）**：按组汇总计算月总销售额、每日平均气温或院系人数统计，提炼高维宏观规律。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · Week 13 特征缩放与 One-Hot 计算 + 百行清洗审计计数追踪</div>

1. **数值变换三连算（Lecture 13 原题）**：
   - **One-Hot**：三名学生国家分别为 `S001: Finland, S002: Sweden, S003: Germany` → 拆成三列 `(Finland, Sweden, Germany)` 依次编码为 `(1, 0, 0)`、`(0, 1, 0)`、`(0, 0, 1)`。
   - **Min-Max**：序列 `10, 20, 30, 40, 50`（`x_min = 10, x_max = 50`），当 `x = 30` 时，`x' = (30 − 10) / (50 − 10) =` **`0.50`**；`x = 20` 得 `0.25`。
   - **Z-score**：已知样本均值 `μ = 50`、标准差 `σ = 10`，当 `x = 70` 时，`z = (70 − 50) / 10 =` **`+2.0`**（高于均值两个标准差）。
2. **清洗日志审计追踪（合成教学例）**：设原始采集集合 `|R| = 100` 行，按业务键去重剔除 10 条完全重复得 `|D| = 90` 个独立观测；其中 `6` 条气温缺失、`4` 条违反合法范围（假设两类互不重叠），有效子集 `|V| = 80`。报告绝不可只写一句“有效均值 `X`”，而须完整写出：原始 `100` → 独立 `90` → 完整率 `84/90 (93.3%)` → 有效率 `80/90 (88.9%)`，并交代基于这 `80` 条计算均值的缺失潜在偏差。

</div>

## 4. 可视化互补原则、统计论证与合成审计演练

图表的存在是为了**回答研究问题**，而非机械凑够 3 张截图。时间折线图揭示演进趋势，分布直方图刻画偏态与集中区间，分组箱线图比较类间分布与离群点——三张图型各自提供完全正交的信息视角。在绘图实现上，**遇到连续时间序列中的缺失日期应保留断线空隙**，切忌偷偷插值连接制造连续观测的假象；而在探索性分析（EDA）中发现某两个特征同步变化时，必须警惕**混杂变量（Confounders）、共同季节趋势与样本偏差**，绝不将“相关性”写成“因果导致（Causation）”。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 9 行合成气象数据冲突隔离与无偏分组均值审计</div>

考虑一组由教学构造的 9 行混合气象记录（业务键为 `(station, date)`，有效教学范围 `[-50, 50] °C`）：

- 包含：1 条与前完全一致的重复行、1 条温度 `NaN` 缺失、1 条明显越界离群值 `99 °C`，以及某站点在同一天出现两份冲突温度读数。
- **规范流水线处理逻辑**：
  1. 先按 `(station, date)` 检查重复：完全一致的多余拷贝安全去重（`9 → 8` 行）；若出现**同键不同温度**，脚本应将整组冲突记录全数隔离进人工审校清单，绝不能武断采取“默认保留第一条（`keep='first'`）”；
  2. 过滤 `NaN` 与 `99 °C` 越界行后，假定站点 A 与 B 各剩 3 个有效观测（`A` 组有效均值为 `34/3 °C`、`B` 组为 `41/3 °C`）；
  3. 出图时折线图对缺失日断线留白，箱线图旁叠加散点揭示“每组仅 `n = 3` 个有效点”，坦诚说明尚不足以得出长期气候结论。

</div>

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么 Min-Max 对极端异常值极度敏感，而 Z-score 更耐离群点？</summary>

Min-Max 的分母是全局跨度 `x_max − x_min`。假若一组正常年龄分布在 `18–25` 岁，仅混入一条未检出的脏数据 `x_max = 150`，分母瞬间膨胀为 `132`，导致全部正常样本全被死死挤压进 `[0.00, 0.05]` 狭小缝隙里丧失分辨力！而 **Z-score** 使用全体样本计算的均值 `μ` 与标准差 `σ`，单一离群值对全局方差的拉伸远温和得多，因此在特征工程（如距离聚类或线性回归前处理）前若怀疑存在未知轻度偏离值，优先清洗后再用 Z-score 通常更稳健。

</details>

## 5. 强制 AI 使用声明与提交终检清单

依据 LUT 合作课程准则（`AI_Usage_Declaration.pdf`），所有包含设计与写作的提交物**必须**在报告中内嵌**AI 使用声明（Declaration of AI Usage / 芬兰语 *Ilmoitus tekoälyn käytöstä*）**。该条款绝非形式主义摆设：

1. **如实列出**：点名报告与项目开发全过程使用的**全部 AI 系统名称**，并具体写清**用途与所在章节/文件**（例如构思大纲、插图生成、代码调试、英文语法润色等）；
2. **或明确无使用**：若全程零借助 AI，必须写下明确声明（如“本项目未借助任何 AI 辅助工具”）；
3. **严肃红线**：**遗漏该声明意味着提交不完整，直接不予评分**；更严重的是，若声明“未使用 AI”却在 **Turnitin AI 检测**中被判定存在高比例 AI 生成痕迹，**单凭这一条虚假声明即可直接导致整门项目不及格**。同时记住 AI 辅助绝不能免除作者核验数据、代码运行结果与参考文献真实性的责任。

> **合规填报参考模板（仅在完全属实时按实际修改填报）**：  
> `AI usage declaration: [系统名称与版本] was used for [具体用途，如 Python plotting debugging and English proofreading] in [具体模块或章节]. We independently verified [核验动作，如 executed all scripts against raw data and checked every numeric output and reference].`

**最终提交前六步自查清单**：

- Part 1 数据源自真实 API/爬虫或合规采集工具，非直接打包下载或练习靶场站点；
- `data/` 完整包含只读原始数据集与清洗后的 `clean.csv`，且有清洗前后对比展示；
- 所有统计指标写清单位、缺失处理策略与去重前后准确分母，未把探索相关写成因果；
- 至少三类真正不同的图表，标题、带单位坐标轴、解读与样本限制说明齐全；
- `scripts/`（Python 代码）可执行重现图表与 `clean.csv`；
- `report.pdf` 作者信息真实无误，且内含完整如实的 **AI 使用声明**。

<details class="deep-dive" markdown="1">
<summary>深水推导：项目报告中如何规范撰写“相关性与研究局限（Limitations）”以拿满论证分？</summary>

审阅教师评估 Part 3 与 Part 5 时极为看重分析边界感。写发现时建议采用固定学术表达模板：**`In the observed dataset ([时间范围], [样本数 n]), feature X and Y show a positive/negative association (r = ...); however, due to [缺失机制 / 未控制混杂因子如季节或站点差异], this exploratory analysis does not establish causation.`** 这两句话比浮夸地宣称“证明了 X 决定 Y”得分高出整整一档，且直接对应 Part 5“清晰阐释局限性”的评分细则。

</details>
