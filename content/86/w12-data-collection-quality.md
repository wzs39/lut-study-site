---
id: 86/w12-data-collection-quality
course_id: "86"
slug: w12-data-collection-quality
chapter: 第 12 周 · 数据采集与质量
order: 13
archetype: stem
quality: handcrafted
title: Week 12 · 数据采集、质量维度与验证
subtitle: Data Collection and Data Quality
tldr: 掌握问题驱动的六步采集流程、五大质量维度区分、验证与真实性边界及 Notebook API 审校实战。
prerequisites:
  - 数据数字化表示、文本编码与文件格式基础（Week 4–5, 8）
  - Python 基础语法与 JSON / CSV 结构化数据概念
outcomes:
  - 依据任务目标、粒度、频率与隐私最小化原则，在问卷、传感器、应用日志与开放 API 间选配采集方案
  - 精确区分准确性、完整性、一致性、有效性、唯一性五大质量维度及各自判定边界
  - 构造反例证明“通过有效性校验 ≠ 数据准确”，并在报告完整率/有效率时显式交代分母与业务主键
  - 编写严谨的数据类型、范围、格式与有限值验证函数，避免将缺失填零或盲删异常值
  - 对随堂 API 采集代码（`weather_collection.ipynb`）完成经纬度、日期跨度、异常捕获与语义审校
exam_points:
  - tier: must
    title: 数据质量五大正交维度（准、全、一、效、唯一）
    detail: Accuracy（是否符合真实）、Completeness（必需字段是否非空）、Consistency（单位/格式/命名是否统一）、Validity（是否满足预设类型/范围/正则规则）、Uniqueness（按业务主键是否非必要重复）。
  - tier: must
    title: 有效性不蕴含准确性（Valid ≠ Accurate）
    detail: 即使温度规则允许 [−50, 50] °C，实际 22 °C 被错记为 28 °C 时依然通过有效性校验，却完全不准确。判断准确性必须对照可信外部参照，规则校验绝不等于真实性证明。
  - tier: must
    title: 量化质量指标必须写明观测单位与分母口径
    detail: 如 100 条记录中 20 条缺失，仅当明确“每条代表一个独立观测且该字段必填”时完整率才是 80/100 = 80%。若分母掺杂未去重的重复行，指标便失去独立观测覆盖意义。
  - tier: warn
    title: 清洗三大误区：缺失填 0、同名去重、异常直接删
    detail: 0 °C 是有物理意义的温度，填 0 会严重拉偏均值；同名同姓不等于同一人，必须先定义包含站点/学号/时间的业务键；异常值（如工业炉温 500 °C）可能是真实极端事件，须溯源核实。
  - tier: warn
    title: 随堂 weather_collection.ipynb 源码三大常见工程陷阱
    detail: ① 注释写 Lahti 却设经度 −25.6503（西经落在大西洋而非芬兰东经 +25.6503）；② end_date − 10 天含首尾共 11 个日历日；③ Open-Meteo Archive 属气象再分析网格数据而非本站实测值。
practice:
  - id: q1
    prompt: 设温度传感器验证规则为 −50 °C 至 50 °C，某条记录测得 28 °C 并顺利通过检验，为什么它依然可能是不准确的？
    hint: 区分“满足系统内预先写死的合法区间”（Validity）与“符合客观物理真实值”（Accuracy）。
    answer: 有效性只检查数值是否落在预设的合法类型与允许区间内，并不与真实世界核对。若当时室内真实温度其实是 22 °C，而因传感器漂移或阳光直射记录成 28 °C，该值虽然完全合法（Valid），却严重偏离真实（Inaccurate）。验证外部准确性必须借助校准参照源。
  - id: q2
    prompt: 一份天气表共包含 100 条记录，其中 20 条记录的温度字段为空值（Missing）。温度字段的完整率是多少？能否为了方便计算把空值填充为 0 °C？
    hint: 给出“非空数 / 应填总数”的清晰分母前提；思考 0 °C 在温度统计中的物理含义。
    answer: 在“每条记录代表一次独立观测且温度均属于必填字段”的约定下，完整率为 `(100 − 20) / 100 = 80%`（80/100）。绝对不能直接用 `0` 填充缺失温度——`0 °C` 是一个具有明确冰点含义的真实温度观测值，擅自填零会系统性拉低或扭曲全样本均值与方差。应当先排查缺失原因，标记缺失或保留为空再按依据处理。
  - id: q3
    prompt: 分析数据表时发现“同一城市、同一时间戳”出现了两条温度记录，能否不加核对直接删除其中一条？应按什么流程处置？
    hint: 思考同一城市下可能存在多个不同来源、测站编号或不同量纲，以及“业务主键”的界定。
    answer: 不能直接删除！表面相同的城市与时间可能源自同一城市内不同的气象监测站点、不同的采集设备版本，或者一条为摄氏度另一条为华氏度（或是修正重传记录）。正确流程：先核对站点 ID、单位与来源字段以界定**业务主键（Business Key）**；确认为同一主键下的完全冗余拷贝后再去重，若同一主键出现冲突数值则应隔离核查原始日志。
  - id: q4
    prompt: 将学生表国家列中的 `"FI"` 统一改写为 `"Finland"`，这一步骤修复了哪个数据质量维度？又有哪些质量问题它完全解决不了？
    hint: 对照五维度定义逐一排查：一致性、准确性、完整性、唯一性与有效性。
    answer: 在确认 `"FI"` 与 `"Finland"` 确系等价映射的前提下，该操作提升了**一致性（Consistency）**，使分组统计与筛选不再分裂。但它**完全不能证明**：① 该学生真实国籍就是芬兰（准确性）；② 表里其余字段是否缺漏（完整性）；③ 同一名学生是否被重复录入了两次（唯一性）。
  - id: q5
    prompt: "编写或审校 Python 温度范围检查函数 `temperature_valid(val)` 时，为什么要专门加上 `if isinstance(val, bool): return False` 以及 `math.isfinite(val)`？"
    hint: 回忆 Python 中布尔型 `True / False` 与整数 `int` 的继承关系，以及 IEEE 754 特殊值 `NaN` 和 `inf` 的比较行为。
    answer: ① 在 Python 中，`bool` 是 `int` 的子类（`isinstance(True, int)` 返回 `True`，且 `True == 1` 恰好落在 `[-50, 50]` 内）；若不显式排除布尔值，误传入 `True` 会错误通过温度校验！② 浮点数中的 `float('nan')` 与 `inf` 同样属于 `float` 类型，通过 `math.isfinite(val)` 可同步拦截 NaN 与无穷大异常值。
  - id: q6
    prompt: 举出一个“完全通过格式与日历校验（Valid），但实际上依然错误（Inaccurate）”的日期记录例子，并说明如何排查发现它。
    hint: 构造一个符合 YYYY-MM-DD 标准且在日历上真实存在、却与事实发生日错位的日期。
    answer: 例如：实验观测实际发生于 `2026-11-27`，但操作员手动录入成了 `2026-11-26`。这两个日期均严格遵循 `YYYY-MM-DD` 文本格式且均属于 2026 年 11 月真实存在的合法日期，任何代码里的格式正则或日历检查都无法抓出错误；只有追溯仪器原始时间戳日志或比对外部交叉记录，才能识别该准确性缺陷。
glossary:
  - en: Data Collection
    zh: 数据采集
    note: 将物理世界或应用交互中的观测、事件与记录收集并转化为计算机可处理数字数据的起点环节。
  - en: Structured vs Semi-Structured Data
    zh: 结构化与半结构化数据
    note: 结构化数据遵循严格预定义二维表（CSV/SQL）；半结构化含层级标签却不拘泥于固定列（JSON/XML）；自由文本与媒体属非结构化。
  - en: Accuracy
    zh: 准确性
    note: 采集值是否忠实反映现实物理量或真实事实（常需外部校准参照判定，规则合法不等于准确）。
  - en: Completeness
    zh: 完整性
    note: 业务任务所需的必填属性与观测记录是否齐全非空（需指明分母约定，缺失绝不等于零）。
  - en: Consistency
    zh: 一致性
    note: 跨记录、跨数据源在日期格式（ISO vs DD/MM）、计量单位（m vs cm）与类别命名（FI vs Finland）上保持语义与表达统一。
  - en: Validity
    zh: 有效性
    note: 数据是否符合预设的数据类型、数值区间（0 ≤ GPA ≤ 5）、日历合法性与正则模式约束。
  - en: Uniqueness
    zh: 唯一性
    note: 依据明确业务主键界定的每个独立实体或事件在数据集中仅出现一次，避免重复计数拉偏统计结果。
  - en: Provenance
    zh: 来源与处理沿革
    note: 完整记录原始数据来源、API 请求参数、采集时间戳及历次清洗变换依据的元数据链路。
sources:
  - file: Week12- Data Collection and Data Quality/Lecture12.pdf
    pages: p1–p38
    note: 采集定义与三源五法、结构化/半结构化对比、六步流程、隐私最小化、五大质量维度、类型/范围/格式校验及清洗原则
  - file: Week12- Data Collection and Data Quality/weather_collection.ipynb
    pages: Cells 0–3
    note: Open-Meteo 历史天气 API 请求示例代码（含 Lahti 经度符号偏差、日期区间与再分析语义审计案例）
---

## 1. 问题先行：数据源分类、结构形态与六步采集流程

**数据采集（Data Collection）**是将物理测量、人类反馈或软件交互转化为计算机可处理数字数据的枢纽（`现实事件 → 采集工具 → 数字化表示 → 存储与分析`）。采集并非“先抓一堆数再看能干嘛”，而是必须先锁定**分析问题、目标人群、观测单位（一行代表什么）、必需字段、计量单位、时间跨度与采集频率**——例如教室温度每小时采 1 次足以观察日间走势，却会漏掉开窗通风时的短暂骤降峰值；采样越密，存储、噪声过滤与算力开销也水涨船高。

| 采集渠道 | 常见代表与载体 | 突出优势 | 固有工程局限 |
|---|---|---|---|
| **人工填报（Human-based）** | 问卷、访谈、手工录入表单 | 能获取传感器测不出的主观评价与体验 | 主观偏差、理解歧义、漏填与抽样偏斜 |
| **物理传感器（Sensor-based）** | 温度/湿度/光敏/GPS 传感器 | 自动化、连续输出高精度数值流 | 需定期校准维护，多小数位消不掉系统误差 |
| **多媒体设备（Media）** | 相机、麦克风、监控摄像头 | 保留海量高维视觉与声学现场细节 | 存储与计算体积庞大（须经第 5–7 讲编码压缩） |
| **应用日志（Application Logs）** | 网购点击流、Moodle 提交记录 | 自动沉淀大规模真实行为轨迹 | “日志里没记”绝不等于现实没发生；涉及隐私 |
| **已有源与 API（Existing / API）** | 政府开放平台、科研库、Web API | 复用现成历史序列、省时高效 | 须先核查来源权威性、更新频次、单位及授权条款 |

不同来源产出的文件在格式规整度上分三层：**结构化数据**（二维表格、CSV、关系数据库，字段类型严格固定）、**半结构化数据**（JSON、XML，带键值或标签结构但字段可嵌套缺省，注意 JSON 语法解析成功不代表业务必填字段齐全）以及**非结构化数据**（图片、音视频、自由文本）。规范采集遵循**六步闭环**：① 明确研究目的与必需字段 → ② 评估相关度、准确度、成本、可达性与时效性选源 → ③ 确定采样字段与频率 → ④ 采集并妥善保存**原始响应与采集时间戳** → ⑤ 核验五维质量并隔离可疑记录 → ⑥ 选开放格式存盘并留存处理沿革（Provenance）。涉及个人身份、住址、位置轨迹或音像时，须严格贯彻**数据最小化（如城市级天气勿抓精确 GPS）、告知目的、合法授权同意与访问控制**。

<figure class="diagram">
<svg viewBox="0 0 640 175" width="100%" role="img" aria-label="六步数据采集与五大质量维度核验门禁流程">
  <rect x="8" y="8" width="624" height="159" rx="10" fill="var(--surface)" stroke="var(--line)"/>
  <text x="24" y="32" font-size="13" font-weight="600" fill="var(--ink)">从需求到可信数据：采集流水线与质量五维度交叉审查</text>
  <rect x="24" y="46" width="132" height="46" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="90" y="65" font-size="11" font-weight="700" text-anchor="middle" fill="var(--accent)">① 定目标与单位</text>
  <text x="90" y="82" font-size="10" text-anchor="middle" fill="var(--ink)">问题 · 字段 · 频率</text>
  <text x="168" y="73" font-size="14" font-weight="700" text-anchor="middle" fill="var(--accent)">→</text>
  <rect x="180" y="46" width="132" height="46" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="246" y="65" font-size="11" font-weight="700" text-anchor="middle" fill="var(--accent)">② 选源与采集</text>
  <text x="246" y="82" font-size="10" text-anchor="middle" fill="var(--ink)">保存 raw 响应 + 时间</text>
  <text x="324" y="73" font-size="14" font-weight="700" text-anchor="middle" fill="var(--accent)">→</text>
  <rect x="336" y="46" width="144" height="46" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="408" y="65" font-size="11" font-weight="700" text-anchor="middle" fill="var(--warn)">③ 五维质量门禁</text>
  <text x="408" y="82" font-size="10" text-anchor="middle" fill="var(--ink)">准 · 全 · 一 · 效 · 唯一</text>
  <text x="492" y="73" font-size="14" font-weight="700" text-anchor="middle" fill="var(--accent)">→</text>
  <rect x="504" y="46" width="112" height="46" rx="6" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="560" y="65" font-size="11" font-weight="700" text-anchor="middle" fill="var(--ok)">④ 隔离与存档</text>
  <text x="560" y="82" font-size="10" text-anchor="middle" fill="var(--ink)">clean 数据 + 日志</text>
  <rect x="24" y="108" width="592" height="42" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="320" y="133" font-size="12" text-anchor="middle" fill="var(--ink)">核心红线：通过范围/格式规则 (Valid) ≠ 符合客观事实 (Accurate)；缺失绝不当零，异常不盲删</text>
</svg>
<figcaption>图 1：问题驱动的采集管线将原始数据与质量校验分离，避免直接覆盖污染原始证据</figcaption>
</figure>

## 2. 数据质量五大正交维度与量化陷阱

**数据质量**不是抽象的“看起来顺眼”，而是指**数据满足特定预期用途的适用程度**——城市天气仅需城市名，导航却必须高精度 GPS；本科统计报表记整数年龄即可，临床医学研究则需精确月龄。评估脏数据依赖**五个互相独立、不能替代的核心维度**：

| 质量维度 | 核心审查问题 | 典型故障案例 | 固有局限（绝不可替代他项） |
|---|---|---|---|
| **准确性（Accuracy）** | 数值是否真实对应客观现实？ | 室温 `22 °C` 错录成 `28 °C` | 核实准确通常需可信外部参照，单靠范围校验抓不住错 |
| **完整性（Completeness）** | 任务所需的必填字段是否齐全？ | 学生记录 `S003` 年龄空缺 | 缺失仅代表“缺信息”，绝不等同于数值 `0` |
| **一致性（Consistency）** | 格式、单位与类别称谓是否统一？ | 日期混用 `2026-11-16` 与 `11/16/2026`；国家混写 `FI` / `Finland` | 把 `FI` 全改成 `Finland` 只修了一致性，不保证国籍真实 |
| **有效性（Validity）** | 是否遵守预设类型、区间与格式？ | `Age = -5`、`GPA = 6.5`（限 `0–5`）、`Date = 2026-13-45` | 满足合法规则的值照样可能填错（**Valid ≠ Accurate**） |
| **唯一性（Uniqueness）** | 按业务主键该唯一的对象是否重复？ | `S004` 完全相同的记录出现两次 | 同名同姓未必重复；同时间两条读数可能来自不同传感器 |

**必须牢记“有效性不蕴含准确性”反例**：设允许温度区间为 `[-50, 50] °C`，真值 `22 °C` 被错录为 `28 °C` 时，它 100% 通过了类型与范围规则，却是不准确的脏数据！此外，计算完整率、有效率等量化指标**必须显式给出观测粒度与分母**——例如 100 行中 80 行非空虽看似 `80%`，若该 100 行里混入了 20 行未去重的重复记录，那么用 `100` 作分母算出的比例便无法反映独立实体的真实覆盖率。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 学生档案表五维联合诊断与清洗处置决策（Lecture 12 同型）</div>

给定原始采集学生表（约定业务规范：`GPA ∈ [0, 5]`，`Student ID` 为唯一学生主键）：

| ID | Age | Country | GPA | 暴露出的质量问题与规范处置决策 |
|---|---|---|---|---|
| `S001` | `19` | `Finland` | `3.5` | 表面五维均合格，但仍缺少外部成绩单以最终确认准确性 |
| `S002` | `20` | `FI` | `3.2` | **一致性缺陷**：`FI` 与其它行的 `Finland` 写法分裂；核实 ISO 映射后统一规范为 `Finland` |
| `S003` | `（空）` | `Finland` | `3.8` | **完整性缺陷**：若年龄是必填研究字段，禁止擅自填 0，应标记缺失或向源头追补 |
| `S004` | `21` | `Finland` | `6.5` | **有效性违规 + 唯一性违规**：① `6.5` 越界 `[0, 5]`，应核查原卷而非硬截断为 `5.0`；② 该行完整重复出现两次，确认主键冲突后剔除冗余副本并记入审计日志 |
| `S004` | `21` | `Finland` | `6.5` | （同上，若不做去重将导致样本总数虚高并双重拉偏均值） |

</div>

## 3. 验证规则、清洗边界与数据隐私保护

在工程流水线上必须区分三步职责：**数据验证（Validation）**自动执行**数据类型、区间范围、正则格式、必填非空、主键唯一**检查，拦截明显不合格输入；**数据清洗（Cleaning）**在人工或规则核查后处理缺失、重复与异常；**数据变换（Transformation）**统一单位、日期和尺度（详见第 13 周与项目讲义）。核心纪律是**永远保留只读原始数据（raw），将修复结果写入新文件（clean）并附逐行变更依据**。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 编写无盲区的 Python 温度有效性校验器并拦截边界类型漏洞</div>

```python
import math

def temperature_valid(value):
    # 关键防坑：Python 中 bool 是 int 的子类（True == 1），必须先拦截
    if isinstance(value, bool):
        return False
    # 同步检查数值类型、有限性（拦截 NaN / Inf）与教学物理区间
    return isinstance(value, (int, float)) and math.isfinite(value) and -50 <= value <= 50

assert temperature_valid(22.1) is True
assert temperature_valid(None) is False
assert temperature_valid(float("nan")) is False
assert temperature_valid(float("inf")) is False
assert temperature_valid(True) is False
```

**为什么这样写才合格？** 若只写 `isinstance(value, (int, float)) and -50 <= value <= 50`，传入布尔值 `True` 会因 `True == 1` 悄然返回 `True` 放行！此外该函数仅证明输入值满足“合法区间规则”，绝不能替代传感器物理校准去断言现场温度准确。

</div>

## 4. 随堂 Notebook 代码审校：`weather_collection.ipynb`

随堂示例 Notebook `weather_collection.ipynb` 演示了如何调用 Open-Meteo 历史天气接口并绘制温度折线、降水柱状与湿度柱状图（Cell 0 配置坐标与日期；Cell 1 发 `requests.get`；Cell 2 构建带时间索引的 `DataFrame`；Cell 3 出图）。然而逐格代码审查立刻暴露出五个极具教学警示意义的工程缺陷——**代码能跑通且能画出漂亮图表，绝不等于研究结论正确**：

1. **地理坐标正负号致命错位**：Cell 0 注释标明示例城市为芬兰拉赫蒂（Lahti），却把 `longitude` 设成了 **`-25.6503`**（西经 `25.65° W`，实际落在大西洋海域亚速尔群岛附近，而芬兰 Lahti 位于东经 **`+25.6503`**）。若只看折线图标题“Lahti”而不核查参数与返回体 `longitude`，整篇研究便彻底张冠李戴。
2. **日期跨度差一天**：`end_date = 昨天`，`start_date = end_date - timedelta(days=10)`，注释写“last 10 days”。但闭区间 API 若包含首尾两天，实际请求横跨 **`11` 个日历日**，并非 `10` 天，且还受目标时区与夏令时小时对齐影响。
3. **缺少 HTTP 与载荷健壮性校验**：`requests.get(url, params=params)` 既未设置 `timeout`，也未调用 `response.raise_for_status()`；哪怕 API 返回报错 JSON，后续读取 `data["hourly"]` 也会直接崩溃或存入错位数组，必须先校验响应状态码、字段齐全性、各列数组等长以及单位声明。
4. **数据源真实语义偏差**：查阅 Open-Meteo 官方历史天气 API 文档可知，其提供的是基于气象模型与网格融合生成的**再分析（Reanalysis）估算数据**，绝不可在报告中笼统宣称其为“某地实测气象站温度计直接读数”。
5. **可视化图型单一**：Cell 3 虽然画了 3 张图，但本质只使用了“折线图”与“柱状图”**两种**图形类别。若直接套用至课程项目，并不满足“至少三种不同类型可视化”的要求（应补充分布直方图或分组箱线图）。

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么气象“再分析数据（Reanalysis）”与“地面气象站实测”不能混为一谈？</summary>

地面气象站（In-situ Station）记录的是某栋楼旁百叶箱温度计在局部微气候下的单点读数，可能受附近沥青路面热岛或传感器遮挡影响；而 Open-Meteo Archive 等网格**再分析数据集（如 ERA5）**是利用全球卫星、探空气球、地面观测与物理大气动力学模型同化重构出的数十公里网格平均估值。它的优势是全球时空连续、几乎无缺测，但对局部极端微气候峰值（如城市局地暴雨或山谷霜冻）往往会有平滑削峰效应。规范的数据溯源声明必须如实注明“采用 Open-Meteo 网格再分析数据，参数为经纬度与采集时间戳”。

</details>

## 5. 采集偏差、缺失机理与执行检查清单

脱离采样与缺失机制谈数据清洗极易制造虚假结论：例如仅向“到课学生”发放课程满意度问卷，所得结论必然存在严重的**选择偏差（Selection Bias）**，无法代表未出勤或已退课同学；同样在传感器断网丢数期间，若恰好是高温过载导致设备宕机，简单删除缺失行便会把所有最高温峰值悄悄抹去。在交付任意采集数据时，可执行下述六项审校：

- **目标与粒度写清**：明确每行观测单位（1 个站点 1 小时 / 1 名学生 1 学期）、字段物理单位与采样频率；
- **可追溯存底**：锁定原始响应副本、API 参数与精确采集日期，不覆盖 raw 文件；
- **五维校验分明**：写明必填项、数据类型、数值范围、格式正则与防重业务键；
- **指标带分母汇报**：分别报告去重前后样本量与字段完整率/有效率；
- **异常先查后改**：区分“输入笔误”与“真实极端事件”，变更留存日志；
- **诚实披露局限**：在结论中交代抽样偏差、再分析/传感器固有误差及未获外部核验的边界。

<details class="deep-dive" markdown="1">
<summary>深水推导：缺失数据的三大统计学机理（MCAR / MAR / MNAR）与业务键设计原则</summary>

1. **三类缺失机理决定能否直接删行**：
   - **完全随机缺失（MCAR）**：缺失纯属随机偶发（如网络偶发丢包），删掉缺失行虽减少样本量但不引入系统偏差；
   - **随机缺失（MAR）**：缺失概率依赖其他已观测字段（如夜间传感器省电模式休眠），可在控制时间字段后分析或分层插补；
   - **非随机缺失（MNAR）**：缺失本身与未测值大小直接相关（如高收入人群拒填收入、温度计超过 50 °C 高温烧毁掉线），此时盲目删行或均值填补都会导致严重的均值低估偏差！
2. **先定业务键（Business Key），再去重**：永远不要仅按姓名、城市或时间单列盲目去重；先在业务层回答“究竟哪几个字段的组合唯一定义一个独立观测？”（例如 `(station_id, observed_at_utc)` 或 `(student_id, term)`），再以此复合键识别真正重复，碰到“同键异值”则全部隔离审计，切忌武断“保留第一行”。

</details>
