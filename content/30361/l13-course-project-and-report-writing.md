---
id: 30361/l13-course-project-and-report-writing
course_id: '30361'
slug: l13-course-project-and-report-writing
chapter: 第 4 章 实践、案例与课程项目
order: 13
archetype: stem
quality: handcrafted
title: 第 13 讲 · 课程项目与状态报告写作
subtitle: 'The Course Project: Requirements Specification, Status Report and Project Plan'
tldr: 掌握 CT60A4050 课程项目三次提交、100 分评分权重、50+ 需求与 4 用例规范及七段项目计划编写。
prerequisites:
  - 需求工程、用例与非功能需求（Lecture 4）
  - UML 系统建模与界面线框原型（Lecture 5）
  - 软件项目管理、成本与风险表编制（Lecture 9）
outcomes:
  - 梳理课程项目 100 分（占总评 25%）的三次交付节奏、两项硬性通过门槛与 X Software 模拟背景
  - 按模板编写 ≥50 条可验证需求（含非功能需求与四档优先级）、4 个非琐碎用例及被拒绝需求表
  - 严格区分干系人（Stakeholders）与用户群（User Groups）两张表，并完成需求可追溯的 5 屏界面设计
  - 编制数字自洽的项目计划（€143,053 预算基准参照），定义含评审标准的检查点与五列风险表
  - 按五列四要素编写状态报告变更表，输出具体不矛盾的反思，并按哈佛格式规范学术引用与双演示
exam_points:
  - tier: must
    title: 项目设定、三次提交分值（100 分）与两项硬性通过条件
    detail: 模拟 X Software（Lahti Science Park 10 人移动应用公司，6 人组、6 个月周期、无需编程）；三次提交：提案（5 分，9/25）、状态报告+5 分钟演示（10+8 分，10/30 与 10/31–11/1）、终期报告+7 分钟演示（需求 25 + 界面 15 + 计划 25 + 演示 12 = 77 分，12/11 与 12/12–13）。占课程成绩 25%，必须**总分 ≥ 50 且完成两次演示**方可通过。
  - tier: must
    title: 需求规格 ≥50 条、四档优先级与 4 个用例八字段规范
    detail: 需求表五列为 ID、日期、短名、描述（`"The app should …"`）、优先级（`Very important / Important / Quite important / Optional`），必须包含量化非功能需求（加载 `< 3s`、可用率 `99.5%`、`1000 req/s`）；≥4 个非琐碎用例须写全八字段（ID/名称版本/参与者/前置条件/描述/异常/结果/其他需求）并配全用例图。
  - tier: must
    title: 界面 5 视图追溯、被拒绝需求与项目计划数字自洽性
    detail: 5 个界面视图须标注对应需求 ID 并解释按钮图标；被拒绝需求表记录 ID、拒绝日期、需求与理由（超预算/模糊/定位冲突/替代方案）；项目计划须使“6 人 × 6 个月 × 成本构成（€143,053 参照）× 任务依赖 × 检查点 × 5–10 条风险”严丝合缝。
  - tier: must
    title: 状态报告变更表（日期/动机/描述/影响）与哈佛引用格式
    detail: 状态报告变更表须讲清变更、日期、用户侧动机、范围描述与**对计划/需求/界面/任务的连锁影响**；终期报告正文与 References 须使用 LUT 哈佛学术引用格式（文内作者+年份，文末参考文献列表）。
  - tier: warn
    title: 混用干系人（Stakeholders）与用户群（User Groups）或目标日期写错
    detail: 两张表必须有实质差异——干系人是受影响/出资/监管者，用户群是实际屏幕使用者；Goals 表的 Date 必须填写**未来的目标截止日**，绝不能写成报告提交日（如 `14.11.2026`）。
  - tier: warn
    title: 需求写成不可测愿望或检查点只列日期无评审标准
    detail: “应用应易于使用”等模糊表述与检查点只写日期均属典型失分；合格检查点必须写清“某日期由谁评审哪些产物、以何指标判过”；用例前置条件不可写成“用户打开应用”。
  - tier: warn
    title: 反思泛泛且自相矛盾，或应用介绍忽略竞品对比
    detail: 前段写“沟通顺畅”后段怪“沟通不畅”会被直接扣分；定位描述必须对照真实竞品说明迁移价值；注意终期报告提交前把目录与正文的 Appendix 1–4 编号统一。
practice:
  - id: q1
    prompt: CT60A4050 课程项目的三次正式提交分别是什么、对应多少分值（总计 100 分）？通过课程项目的两项硬性门槛及 X Software 背景设定如何约束你的计划编制？
    hint: 列出提案、状态报告与演示、终期报告与演示的具体分值，并联系 6 人、6 个月与通用市场产品定位。
    answer: 三次提交与分值：① 项目提案（9 月 25 日，5 分）；② 状态报告（10 月 30 日，10 分）+ 5 分钟状态演示（10 月 31 日/11 月 1 日，8 分）；③ 终期报告（12 月 11 日，需求规格 25 + 界面设计 15 + 项目计划 25 = 65 分）+ 7 分钟终期演示（12 月 12/13 日，12 分），共 100 分（占课程总成绩 25%）。硬性门槛：**累计 ≥ 50 分，且必须完成状态与终期两次演示**。背景设定（位于 Lahti Science Park 的 10 人移动应用公司 X Software 拟投入 6 人在 6 个月内打造增收新应用、无需实际编程）直接锁死了三大计划边界：工期必须控制在 6 个月、人力预算严格按 6 名全职编制核算、且因属面向大众市场的通用产品（Generic Product），必须写明商业增收目标与市场验证来源。
  - id: q2
    prompt: 在课程项目文档中，“干系人（Stakeholders）”与“用户群（User Groups）”有何本质区别？为什么将同一批人写进两张表或将 Goals 表日期写成报告提交日会被课程反馈直接扣分？
    hint: 区分“谁出钱/受影响/监管”与“谁直接操作屏幕”，并阐明 Goals 日期的未来里程碑语义。
    answer: 本质区分：干系人指对项目成功有正当利益关系、受系统影响或握有约束权的个人与组织（如公司投资人、高校 IT 部门、第三方支付接口商、隐私合规监管机构），关注投资回报、接口规范与合规；用户群指实际坐在屏幕前操作应用的人群（如本校在读生、教职工、校外买家），关注功能效率与体验。哪怕同一机构同时出现（如某大学），两表角度也截然不同，直接复制复用说明未做受众分析。Goals 表的 Date 字段代表“实现该商业或用户里程碑的**未来目标截止日**”，填成报告提交日（如反馈点名的 14.11.2026）会使全部目标显示为当日到期，完全丧失进度评估意义。
  - id: q3
    prompt: 将用户故事“作为经常出差的旅客，我希望行前离线保存一份两日城市行程，以便下飞机无网时也能顺畅游览”拆解为 4 条符合课程格式的需求（含 1 条量化非功能需求），并示范一条高分“被拒绝需求”写法。
    hint: 按“能否独立验收”拆分原子能力，使用 `"The app should …"` 句式与四档优先级；被拒绝需求避免只写“不想做”。
    answer: 拆解需求（含 ID、短名、描述与优先级）：① `R01 创建行程`："The app should allow the user to create a two-day itinerary with a title and start/end dates."（`Very important`）；② `R02 添加地点`："The app should allow the user to add attractions, restaurants, and hotels to a specific day of an itinerary."（`Very important`）；③ `R03 离线浏览`："The app should enable the user to view saved itinerary places, addresses, and notes without an internet connection."（`Important`）；④ `R04 同步时延与冲突`："The app should synchronize offline edits within 30 seconds after reconnecting to a network and resolve conflicts via last-write-wins with user notification."（`Quite important`，可验证非功能条款）。高分被拒绝需求示范：`Rej-01 | 应用内直接预订全球酒店 | 功能复杂度远超 6 人团队预算且偏离行程规划定位，用户可通过应用内外部链接跳转至成熟 OTA 酒店网站完成预订`（点明预算可行性与定位边界，并提供替代路径）。
  - id: q4
    prompt: 写出状态报告中“变更表”的五列结构与四项核心要素，并为“第 6 周决定用课程代码筛选取代智能书籍推荐”撰写一条合格变更记录；此外如何避免“反思（Reflection）”部分自相矛盾？
    hint: 变更影响必须具体追回需求表、界面视图、迭代任务与风险表；反思需绑死具体事件与数据。
    answer: 变更表五列结构（含模板四要素）：变更名称（Change）、日期（Date）、动机（Motivation）、描述（Description）、影响（Implications）。示例行：`用课程代码筛选取代书籍推荐 | 第 6 周（具体日期）| 冷启动阶段交易数据稀疏导致推荐失真，而“找同门教材”刚需高频且开发成本可控 | 需求表删 2 条推荐需求、增 1 条筛选需求；调整界面第 3 屏；第 3 迭代原“推荐服务”任务改为“筛选索引”节省约 4 人日用于补回归测试；风险表新增“课程代码源不稳定”，预防为提供手动录入兜底`。避免反思自相矛盾的铁律是**全链条绑定可验证事实**：严禁在第一问夸“团队沟通极顺畅”却在第三问写“延期因为沟通不畅”；正确做法是把顺利项归因到“每日 15 分钟站会+共享看板使 R01–R06 按期冻结”，把偏差归因到“第 2 周末才冻结需求导致第 3 屏返工 3 人日、R12 顺延”，并给出下一迭代前冻结基线的具体动作。
  - id: q5
    prompt: 参照 `Example_project1.pdf` 的合格基准，说明项目计划应当涵盖哪些核心段落；如何确保“团队人数、工期、€143,053 成本、检查点与风险表”达成评审眼中的自洽性？
    hint: 对照模板十项结构、检查点双要素定义、芬兰基准人工与工具费拆解以及五列风险表。
    answer: 项目计划须先选定 Waterfall 或 Agile 模型，涵盖背景、项目目标、任务、进度表、检查点、成本、风险分析、质量管理、变更管理与项目组织十块（核心七段扩展）。自洽性逻辑（以 `Example_project1` 为标杆）：① **规模与成本对齐**：6 名全职 × 6 个月（1 名资深工程师 €29,376 + 5 名开发者 €104,558 = €133,934 人力）+ 工作站工具与双商店上架费（€6,000 + €3,000 + Apple €94 + Google €25 = €9,119）= **€143,053**，每一欧元均有来路；② **任务与检查点联动**：T00–T12 显式标明依赖（如 T05/T06 依赖基础地图 T04），且每个检查点写明**评审对象与通过判据**（如 T01 检查点验证工作站工具符合公司标准）；③ **风险与组织对齐**：5 条以上风险写清概率、严重性、具体原因与可落地预防措施，并由 3 人组成项目板统筹优先级与质量控制。
  - id: q6
    prompt: 如果某项目终期报告正面临最后两小时定稿自查，按 100 分评分权重哪三类瑕疵最易导致大面积失分？7 分钟终期演示应如何分配时间以确保清晰守时？
    hint: 聚焦“需求 25 + 界面 15 + 计划 25”合计 65 分的追溯链条，以及演示“易懂、简明、守时”三原则。
    answer: 终期最致命的三大高分失分项：① **需求缺乏非功能条或不可测**（直接扣需求 25 分大头，须补全加载/可用率/容量度量并核对 ≥50 条）；② **界面与需求脱节**（占 15 分，必须给 5 屏不同界面补齐实现的 `Rxx` 编号及按钮说明）；③ **项目计划数字断层与检查点空洞**（占 25 分，确保成本表加总与 6 人 6 月匹配、每条任务和检查点都有具体产出物与验收判据，且全篇通过 `需求 ID ↔ 用例 ↔ 界面 ↔ 任务` 互相勾连）。7 分钟终期演示推荐切分：**1 分钟**痛点与干系人/用户定位 → **2 分钟**以 5 屏界面演示核心业务流 → **1.5 分钟**项目计划（团队、任务、€成本与高优风险） → **1 分钟**质量保障与被拒范围取舍 → **1 分钟**反思与总结 → **0.5 分钟**防超时缓冲，严禁试图读完所有需求明细。
glossary:
  - en: Requirements Specification
    zh: 需求规格说明书
    note: 正式定义系统开发人员必须交付什么（WHAT 而非 HOW），需涵盖 ≥50 条可验证功能与非功能需求。
  - en: Project Proposal
    zh: 项目提案
    note: 课程项目首次交付（5 分），包含应用创意、客户干系人需求定位与团队分工。
  - en: Status Report
    zh: 状态报告
    note: 中期交付（10 分+5 分钟演示），核查首轮迭代进展、目标表、干系人与用户群表、变更与反思。
  - en: Use Case Table (8 Fields)
    zh: 用例表八字段
    note: ID、名称与版本、参与者、前置条件、流程描述、异常分支、结果及关联其他需求，至少编写 4 个。
  - en: Requirement Priority
    zh: 需求优先级四档
    note: 分为 Very important、Important、Quite important、Optional，支撑迭代范围裁剪。
  - en: Rejected Requirement
    zh: 被拒绝的需求
    note: 刻意剔除在第一版范围外的功能清单，必须说明预算、模糊度、定位冲突或替代路径理由。
  - en: Checkpoint
    zh: 里程碑检查点
    note: 计划中不能只写日期，必须明确该日期由谁评审哪些具体交付物及判定通过的标准。
  - en: Risk Table (5 Columns)
    zh: 五列风险表
    note: 包含风险、发生概率、严重性、诱发原因与事前预防动作，课程计划一般需列 5–10 条。
  - en: Reflection
    zh: 项目反思
    note: 基于具体事件与数据剖析顺利项、卡点、未达目标根因与下一迭代改进，严禁泛化或前后矛盾。
  - en: Harvard Referencing
    zh: 哈佛引用格式
    note: LUT 要求的学术引用规范，由正文内“作者 + 年份”标注与文末完整 References 列表构成。
  - en: Traceability Chain
    zh: 需求追溯链
    note: 将需求编号贯穿至用例、界面视图、任务拆解与测试验收，是评审眼中最具工程感的高分标志。
sources:
  - file: ProjectIntroduction2025.pdf
    pages: p.2–p.15
    note: 项目设定（X Software 6 人 6 月）、三次交付与 100 分评分细则、≥50 条需求与 5 屏界面要求
  - file: FinalProjectTips.pdf
    pages: p.3–p.11
    note: 终期报告结构、用例图与被拒需求、Miro/Figma 工具建议、哈佛引用格式与终期演示规范
  - file: 07_Week 1/2_Exercise Sessions/data/Example_project1.pdf
    pages: p.1–p.19
    note: 标杆示范项目：59 条需求（含 NFR）、4 用例、5 屏界面、12 任务与检查点、€143,053 成本明细及风险表
  - file: 20_Course Project（三份官方模板与 Ventura 实作文档）
    pages: 全篇
    note: Proposal/Status/Final 模板目录顺序、五列变更表、反思五问及助教真实扣分反馈对照
---

前十二讲构建了软件工程的理论、建模、质量与管理武器库；第 13 讲将全学期知识收束为 **CT60A4050 课程团队项目**的实战交付：不要求编写代码，而是像真实软件公司立项一样，产出一套内部自洽、经得起客户与工程审视的**需求规格说明书、界面线框设计、项目计划**以及两次限时演示。

---

## 1. 课程项目全景：设定背景、三次提交与评分权重

### 1.1 X Software 模拟背景与硬性通过门槛

课程项目由预先分配的 **5–6 人小组**完成，在全课总成绩中占 **25%（满分 100 分）**。课程规定了两项不可绕过的硬性及格底线：**项目累计得分 ≥ 50 分，且必须完成全部两次现场/在线演示**。

编写全部文档时必须代入课程给定的统一商业背景：**你们就职于位于拉赫蒂科学园（Lahti Science Park）的 10 人小型移动应用公司 X Software；公司拟投入一支 6 人开发团队在 6 个月内打造一款新移动应用以开拓收入并支撑扩招；你的核心工作是从零定义该应用并规划交付项目（无需编码，但须兼顾客户与开发者视角写到可直接交付开发的精度）。**

这一背景锁定了三个工程写作边界：所有排期与工时必须对齐 **6 人 × 6 个月**；因公司着眼增收且没有单一预设甲方，应用属于**通用市场产品（Generic Product）**，必须在商业目标中论证盈利路径与市场切入点；若暂无创意，可参考旅行导览、食谱烹饪或健康饮食运动三大方向，回答清“应用如何运转、用户能做什么、何时何地使用、具体需求、界面形态以及如何组织开发”六个根本问题。

### 1.2 三次交付时间线与 100 分评分结构

| 提交里程碑 | 核心交付产物 | 截止与演示安排 | 分值权重（共 100 分） |
| :--- | :--- | :--- | :--- |
| **项目提案（Proposal）** | 应用定位创意、初始干系人与用户诉求、成员角色（套用官方模板） | 9 月 25 日 | **5 分**（模板规范、思路清晰、初始群体合理） |
| **状态报告（Status Report）** | 进度状态、目标表、干系人与用户群表、应用概述、变更与反思 | 10 月 30 日；10 月 31 日/11 月 1 日 **5 分钟演示** | **10 分 + 演示 8 分** |
| **终期报告（Final Report）** | 完整需求规格（≥50 条）+ 5 屏界面设计 + 项目计划 + 四大附录 | 12 月 11 日；12 月 12/13 日 **7 分钟演示** | **需求 25 + 界面 15 + 计划 25 + 演示 12 = 77 分** |

要在满分 100 分体系中稳拿高分，最核心的工程秘诀不是盲目堆砌文字，而是建立一条肉眼可见的**端到端追溯链（Traceability Chain）**：让每一条需求 ID 能够一路贯穿至用例、界面屏幕、工作任务、里程碑检查点与风险预防措施。

<figure class="diagram">
<svg viewBox="0 0 860 280" width="100%" role="img" aria-label="CT60A4050 课程项目从商业目标到需求、用例、界面、任务与风险的端到端追溯链图">
  <defs>
    <marker id="arrow-proj" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arrow-proj-ok" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--ok)"/>
    </marker>
  </defs>
  <rect x="8" y="8" width="844" height="264" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="26" y="34" font-size="13" font-weight="700" fill="var(--ink)">课程项目高分核心：端到端工程追溯链（Traceability）与 100 分权重映射</text>
  <rect x="26" y="56" width="142" height="82" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="97" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">商业目标 &amp; 群体</text>
  <text x="97" y="99" text-anchor="middle" font-size="10" fill="var(--muted)">X Software 6人/6月</text>
  <text x="97" y="115" text-anchor="middle" font-size="10" fill="var(--muted)">干系人 ≠ 用户群</text>
  <text x="97" y="131" text-anchor="middle" font-size="10" fill="var(--accent)">未来目标截止日</text>
  <line x1="168" y1="97" x2="194" y2="97" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-proj)"/>
  <rect x="196" y="56" width="154" height="82" rx="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="273" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">需求规格 (25 分)</text>
  <text x="273" y="99" text-anchor="middle" font-size="10" fill="var(--muted)">≥50 条 + 四档优先级</text>
  <text x="273" y="115" text-anchor="middle" font-size="10" fill="var(--muted)">功能 + 可测 NFR</text>
  <text x="273" y="131" text-anchor="middle" font-size="10" fill="var(--accent)">+ 被拒绝需求表</text>
  <line x1="350" y1="97" x2="376" y2="97" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-proj)"/>
  <rect x="378" y="56" width="144" height="82" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="450" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">4 个用例 &amp; 用例图</text>
  <text x="450" y="99" text-anchor="middle" font-size="10" fill="var(--muted)">八字段非琐碎流程</text>
  <text x="450" y="115" text-anchor="middle" font-size="10" fill="var(--muted)">前置 / 异常 / 结果</text>
  <text x="450" y="131" text-anchor="middle" font-size="10" fill="var(--muted)">关联需求 ID</text>
  <line x1="522" y1="97" x2="548" y2="97" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-proj)"/>
  <rect x="550" y="56" width="136" height="82" rx="8" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.5"/>
  <text x="618" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">界面设计 (15 分)</text>
  <text x="618" y="99" text-anchor="middle" font-size="10" fill="var(--muted)">5 个不同核心视图</text>
  <text x="618" y="115" text-anchor="middle" font-size="10" fill="var(--muted)">标注实现的需求 ID</text>
  <text x="618" y="131" text-anchor="middle" font-size="10" fill="var(--warn)">逐屏解释按钮图标</text>
  <line x1="686" y1="97" x2="712" y2="97" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-proj)"/>
  <rect x="714" y="56" width="120" height="82" rx="8" fill="var(--ok-soft)" stroke="var(--ok)" stroke-width="1.5"/>
  <text x="774" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">项目计划 (25 分)</text>
  <text x="774" y="99" text-anchor="middle" font-size="10" fill="var(--muted)">任务 / 检查点评审标准</text>
  <text x="774" y="115" text-anchor="middle" font-size="10" fill="var(--muted)">€成本明细 / 5–10风险</text>
  <text x="774" y="131" text-anchor="middle" font-size="10" fill="var(--ok)">与需求用例完全自洽</text>
  <path d="M 273 138 L 273 176 L 774 176 L 774 140" fill="none" stroke="var(--ok)" stroke-width="1.4" stroke-dasharray="5 3" marker-end="url(#arrow-proj-ok)"/>
  <text x="524" y="169" text-anchor="middle" font-size="11" font-weight="600" fill="var(--ok)">状态报告 (10 分) 的变更表（日期/动机/描述/影响）实时同步更新上述四块资产</text>
  <rect x="26" y="196" width="808" height="58" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="42" y="218" font-size="11" font-weight="700" fill="var(--ink)">两次强制演示（5 分提案 + 18 分状态与演示 + 77 分终期与演示 = 100 分；缺任意演示即不通过）：</text>
  <text x="42" y="238" font-size="11" fill="var(--muted)">状态演示（5 分钟）：团队 + 概览 + 干系人/用户群 ｜ 终期演示（7 分钟）：核心界面流程 + 项目计划 + 质量取舍（忌事无巨细）</text>
</svg>
<figcaption>图 1：CT60A4050 课程项目从商业目标到需求、用例、界面与计划的追溯闭环及评分映射</figcaption>
</figure>

---

## 2. 需求规格说明书：50+ 条目、用例与被拒绝需求

### 2.1 终期报告骨架与 50 条可验证需求规范

官方模板规定了终期报告的十二个标准顺位段落：**1. Introduction**（概述与挑战）、**2. Project Goals**（目标表）、**3. Limitations**（限制表）、**4. Stakeholders**（干系人表）、**5. User Groups**（用户群表）、**6. Requirements**（≥50 条需求表）、**7. Use Cases**（概要与引用）、**8. Assumptions**（运行硬件与用户技能假设）、**9. Team**（背景与分工）、**10. Project Plan**（项目计划）、**11. References**（哈佛引用列表），以及**四大附录**（用例与用例图、界面设计、被拒绝需求、反思）。注意部分官方模板文件在目录中跳过序号 3 将“被拒绝需求”与“反思”写为 Appendix 4/5，而写作提示 `FinalProjectTips` 与正文中按 1–4 连续编号（早期示范 `Example_project1.pdf` 则将界面排作 Appendix 3），定稿前统一目录与正文附录编号即可。

需求表固定包含五列：**ID、日期、需求短名、需求描述、优先级**。示范项目（共 59 条需求）确立了可借鉴的工程标杆：连续编号，每条采用 `"The app should …"` 原子句式（严禁把登录与多方式注册塞进同一条需求，更严禁“界面友好”等不可测词汇），优先级统一使用四档——**Very important、Important、Quite important、Optional**（示范第 33 项中的 `Interested (e.g., phone number, website)` 系 `Description` 列的换行续文，其优先级仍属 `Important`）。尤其注意**第 17–22 条非功能需求必须显式量化**，如平均加载 `< 3 秒`、可用率 `99.5%`、并发容量 `1000 req/s`。

### 2.2 四大非琐碎用例、5 屏界面设计与被拒绝需求表

- **用例与用例图**：必须编写 **≥ 4 个非琐碎用例**（参照示范：登录注册 `UC-1`、浏览地图 `UC-6`、阅读反馈 `UC-8`、切换语言时区 `UC-26`），写全八个标准字段（ID、名称版本、参与者、前置条件、流程描述、异常分支、结果、其他需求）并绘制覆盖全部用例的 UML 用例图（参与者置于边界外，不画先后流转箭头）。切勿把“用户打开 App”当成前置条件或把异常写成“系统出错”。
- **5 屏界面设计**：使用 Miro 线框模板、Figma 等工具产出 **5 个差异化核心视图**（如登录、主地图、详情、个人中心、设置），终期报告放入截图并逐一解说**每个按钮/图标的功能及所实现的 `Rxx` 需求编号**。评审看的是“界面与需求严丝合缝”，而非纯视觉美工。
- **被拒绝需求表**：单独列明 ID、拒绝日期、需求及理由，直接证明团队执行了**范围协商与可行性裁剪**。参照示范的五类高分拒绝口径：超出产品范围（如地图强行加指南针）、描述含糊不可测（实时交通温度）、成本违背可行性（加载 `< 1 秒` 超预算）、存在低成本替代路径（应用内订酒店 → 跳转外部酒店官网）以及与产品定位冲突（缺乏支撑服务的强行付费会员）。

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 拆解出差行程用户故事与撰写高分“被拒绝需求”</div>

**情境**：用户故事为“作为频繁出差的顾问，我希望在飞抵陌生城市前保存一份离线两日行程，以便下飞机无网时也能按图索骥”。请拆分为 4 条可独立验收的需求（含 1 条量化非功能条款），并示范一条合格的被拒绝需求。

| 编号 | 需求短名 | 规范化需求描述（The app should ...） | 优先级 | 独立验收手段 |
| :--- | :--- | :--- | :--- | :--- |
| **R01** | 创建行程 | The app should allow the user to create a two-day itinerary with a title and start/end dates. | Very important | 单独演示新建表单与保存状态 |
| **R02** | 编排地点 | The app should allow the user to add restaurants, hotels, and attractions to a specific itinerary day. | Very important | 验证跨天添加与顺序展示 |
| **R03** | 离线查看 | The app should display saved place names, street addresses, and personal notes in offline mode. | Important | 开启飞行模式后核查渲染完整度 |
| **R04** | 同步时延 | The app should synchronize offline changes within 30 seconds of reconnection and alert the user on conflicts. | Quite important | 模拟断网修改并重连抓包计时 |

**被拒绝需求示范**：`Rej-01 | 应用内直连航司与酒店实时比价下单 | 理由：该能力涉及高昂第三方清结算合规与 API 采购成本，远超 6 人团队 6 个月预算；用户可通过应用内跳转按钮直接前往外部专业预订平台完成支付，核心行程体验不受影响。`

</div>

---

## 3. 项目计划编制：七段核心与数字自洽性基准

模板要求在项目计划开篇明确选择 **Waterfall** 或 **Agile**，随后展开全部计划构件，任何一项写虚都会被直接判定为缺乏工程现实感：

| 计划核心段落 | 必须写清的实质内容 | 高频失分反模式 |
| :--- | :--- | :--- |
| **Background & Project Goal** | 公司现状与商业立项动因；带量化成功判据的终点与子目标 | 写成软件功能说明书；目标只喊“做好一个 App” |
| **Tasks & Schedule** | 覆盖全部需求与文档的 WBS 任务序列、前置依赖与甘特/时间表 | 任务名称与前期需求模块脱节，无前后置依赖 |
| **Checkpoints** | 里程碑时间节点 + **该节点具体评审什么产物 + 通过判据** | 只列一个日期（如 `10/15 Checkpoint 1`），无评审对象 |
| **Costs** | 人员薪资 + 硬件设备 + 软件工具 + 商店上架费的完整拆解 | 仅甩出一个拍脑袋总数，没有人月单价与构成依据 |
| **Risk Analysis** | 5–10 条五列风险（风险、概率、严重性、原因、事前预防） | 只有风险名，缺失诱因分析或预防只写“多加注意” |
| **Quality / Change / Org** | 测试分层与代码审查机制、版本控制与基线变更流、项目板角色 | 质量写成“认真测试”，变更写成“有需求随时改” |

以标杆示范 `Example_project1.pdf` 为参照，其高分密码在于全盘**数字互锁**：**12 项任务链路**（如 `T01` 工作站就绪检查点确保符合公司标准 → `T04` 基础地图解锁并行开发 `T05` 路线与 `T06` 过滤 → `T11` 终测无重大缺陷检查点 → `T12` 上架）与 6 人 6 个月预算完全对齐——1 名资深工程师 €29,376 + 5 名开发者 €104,558 = **€133,934 人力**，加上 6 台工作站 €6,000 + 工具许可 €3,000 + Apple 开发者 €94 + Google Play €25 = **€9,119 杂费**，严密加总至 **€143,053**；团队 6 人中指定 3 人组成项目板（PM、秘书、市场需求分析），与 5 条带具体预防策略的风险表完全呼应。

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 校园二手书交易 App 五列风险表与里程碑检查点设计</div>

**情境**：假设你的 6 人小组规划预算 ~€140,000 开发“校园二手书交易 App”。请写出 5 条合格五列风险表与 1 条符合规范的检查点定义。

| 风险事件 | 概率 | 严重性 | 诱发原因 | 具体可验证预防措施 |
| :--- | :--- | :--- | :--- | :--- |
| 双边冷启动失败，上架初期交易寥寥 | 高 | 严重 | 缺卖家书源导致买家流失的鸡生蛋僵局 | 先锁定单学院新生季试点导流，同步开放“求购心愿单”拉动供需 |
| 第三方校内支付/消息接口审批滞后 | 中 | 显著 | 校方信息部门合规审查与排期不可控 | 第 1 个月启动正式接口申请；首版备妥“线上预约+线下自提”兜底 |
| 核心成员期末考试周全员产能骤降 | 高 | 可控 | 6 个月项目工期与学期期末考高度重叠 | 在甘特图提前冻结考周缓冲，且核心模块强制双人熟悉消除单点 |
| 卖家嫌烦放弃录入，书籍元数据残缺 | 中 | 显著 | 手工填写长表单与 ISBN 门槛过高 | 实现条码扫码自动抓书目；缺 ISBN 时降级允许“书名+封面照”发布 |
| 学生手机号等个人隐私违规留存 | 低 | 严重 | 缺乏权限审计与最小化采集设计 | 质量计划强制执行 GDPR 最小化采集原则，上线前开展安全专项走查 |

**合格检查点示范**：`CP-02（第 12 周周五）：由项目板与 UI 负责人联合评审核心交易与离线草稿模块；通过判据——R01–R20 全部通过 API 集成测试无 P0/P1 缺陷、5 屏核心视图与需求表映射率 100%、平均界面加载耗时 ≤ 2.5 s。`

</div>

---

## 4. 状态报告、课程反馈纠偏与反思写作

状态报告相比提案新增了 **Project Status（首轮迭代原定计划、已完成项及自提案以来的重大变更）** 与 **Appendix 1 Reflection**。其中变更表通常列为五列：**变更名称（Change）、日期、动机（Motivation）、描述（Description）、影响（Implications）**（模板规定后四项核心要素，优秀实作增设首列变更名以便索引）。

对照课程助教给出的真实状态报告 `Feedback comments`，六条高危失分红线极易在冲刺前夜自查规避：

1. **与竞品对比不足（0.5/1）**：只自夸功能而未对着具体竞争产品说明“用户为什么愿意迁移”。
2. **干系人与用户群被混用（0.5/1）**：将同一批人复制粘贴进两张表，这是最冤枉的失分——记住干系人看“受影响/出资/监管”，用户群看“日常谁在屏幕上操作什么任务”。
3. **目标表日期填成报告提交日（直接点名警示）**：Goals 表 `Date` 栏必须填写未来的目标截止日（如 2027 春季），绝不能填报告提交当天日期（如 `14.11.2026`）。
4. **反思泛泛且自相矛盾（0.75/1.5）**：在总结优点时夸“团队沟通极好”，在分析未达目标原因时却怪罪“沟通不畅”。
5. **参考文献严重不足**：仅挂一个产品官网链接必然被提醒补全；须严格遵守 LUT **哈佛引用格式（文内作者 + 年份，文末完整列表，包括课程教材）**。
6. **文字与原型细节**：务必通读消除机翻错字与未填封面，而一旦具备真实可交互原型（Working Prototype），往往能直接赢得评审的高度赞誉。

<details class="deep-dive" markdown="1">
<summary>深水推导：如何写出互锁计划的“变更表影响列”与零矛盾迭代反思？</summary>

1. **变更行示例（拒绝写“无影响”）**：
   - **变更名称与日期**：`用课程代码筛选取代智能书籍推荐（第 6 周，具体决策日）`；
   - **动机**：聚焦用户真实痛点——冷启动期交易样本稀疏导致协同过滤失真，而“按课程号搜二手教材”是校园刚需且实现成本低；
   - **描述**：在搜索结果页增设课程代码下拉过滤器，移除原首页推荐位；
   - **影响**：需求表删除 `R18–R19` 推荐条款并新增 `R51` 筛选需求；重构界面第 3 屏线框；第 3 迭代原分配给“推荐引擎”的工时改为“筛选索引”，净节省约 4 人日并调拨补强系统测试；风险表追加“教务课表代码源变动风险”。
2. **零矛盾反思写作对比**：
   - **反面典型**：“本迭代团队氛围融洽、沟通顺畅……部分功能延期的核心原因是组员间沟通不畅。”
   - **高分范本**：“第一迭代坚持每日 15 分钟站会与共享任务板，使依赖阻塞均在当日暴露，从而保障 `R01–R06` 按期定稿；但因核心需求直到第 2 周末才完成评审基线化，导致第 3 屏界面与数据模型中途返工约 3 人日，直接挤占了 `R12` 顺延至第二迭代。下一轮我们将强制要求在迭代计划启动前完成书面需求冻结与同伴签核，并将接口 Mock 提前至第 1 周。”

</details>

---

## 5. 两次演示策略与交稿前 100 分自查门禁

状态演示限时 **5 分钟**（聚焦团队介绍、产品差异定位、核心干系人与用户群）；终期演示限时 **7 分钟**（按 **1 分钟痛点与定位 → 2 分钟核心界面流演示 → 1.5 分钟项目计划与成本风险 → 1 分钟质量与被拒取舍 → 1 分钟反思收获 → 30 秒缓冲** 分配，绝不逐条朗读 50 条需求）。评分标准只认三个词：**易懂、简明、守时**，正式上台前至少计时演练三遍并提前预约时段。

<details class="deep-dive" markdown="1">
<summary>深水推导：终期报告交稿前 100 分权威自查十一项门禁</summary>

1. **需求规模与可测性**：需求总量 ≥ 50 条，同时覆盖功能与量化非功能需求（加载、可用率、容量），零模糊形容词。
2. **两张受众表隔离**：干系人 5–10 条、用户群 5–10 条，并排核查确保无逐字复制与视角混同。
3. **非琐碎用例图闭环**：≥ 4 个用例写全八大字段（含可判定前置与异常分支），并附涵盖全部用例的系统边界用例图。
4. **界面追溯映射**：5 张不同核心屏幕截图清晰标注对应的 `Rxx` 需求 ID，并逐一阐明按钮与图标交互逻辑。
5. **项目计划数字自洽**：7/10 段结构齐全，人数、月数、任务依赖、检查点评审判据与成本明细严丝合缝。
6. **风险登记表**：5–10 条风险均有概率、严重性、诱发原因及落地预防动作。
7. **被拒绝需求表**：每条拒绝均附带预算可行性、不可测性、定位冲突或外部替代方案证据。
8. **变更链闭合**：状态报告变更表五列四要素齐全，影响列显式联动需求、界面、任务与风险。
9. **具体无矛盾反思**：因果绑定具体会议与工时事件，下一迭代改进项 ≤ 2 条且可验证。
10. **学术规范与版面**：全部外部论断与竞品数据执行哈佛引用格式；封面课程号、日期格式、目录页码与 Appendix 编号完全统一。
11. **演示彩排**：7 分钟终期演示带原型截图或可点线框实测计时演练 ≥ 3 次，留足 30 秒提问余量。

</details>
