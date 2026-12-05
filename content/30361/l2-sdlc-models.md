---
id: 30361/l2-sdlc-models
course_id: "30361"
slug: l2-sdlc-models
chapter: 第 1 章 导论与过程模型
order: 2
archetype: stem
title: 软件生命周期（SDLC）与过程模型选择
subtitle: SDLC Phases, Plan-Driven Models, Agile (XP/Scrum) & Selection Framework
tldr: 掌握 SDLC 六阶段与 60% 维护经济学，深剖瀑布/V/螺旋/RAD/XP/Scrum 机制并按九维约束选型。
prerequisites:
  - 软件工程基本目标与质量属性（Lecture 1）
outcomes:
  - 按顺序列出 SDLC 六阶段的核心产物（SRS/SDD/Alpha-Beta-UAT）及占总投入约 60% 的三类维护
  - 对比 Waterfall、V-Model、Spiral、Iterative 与 RAD 的控制流、优势与失效条件
  - 阐述敏捷宣言四价值观与 XP（TDD/重构/结对/现场客户）、Scrum（角色/Backlog/Sprint/速率）工程实践
  - 运用九维评估框架论证不同项目约束下的最优过程模型，并识别敏捷规模化障碍
exam_points:
  - tier: must
    title: SDLC 六阶段关键交付物与 60% 维护占比
    detail: 阶段顺序为需求（可行性 + SRS 合同）→ 设计（HLD/LLD + SDD）→ 开发（编码 + 单元测试 + 增量集成）→ 测试（Alpha 内部 / Beta 友好客户 / Acceptance 验收）→ 部署（UAT + 培训）→ 维护（占全周期投入 60%，含纠错 Corrective、完善 Perfective、适应 Adaptive）。
  - tier: must
    title: Waterfall vs V-Model（验证与确认配对）
    detail: 瀑布单向推进、无反馈环、缺陷发现滞后但文档完备；V 模型（Verification & Validation）为每个左侧开发阶段绑定右侧测试层级（需求↔验收、HLD↔系统、LLD↔集成、编码↔单元），适合高合规安全关键系统。
  - tier: must
    title: Barry Boehm 螺旋模型四象限
    detail: 每轮迭代依次完成：① 确定目标与备选方案；② 识别并化解风险（产出原型）；③ 开发与测试本版软件；④ 客户评审并规划下轮。项目经理依风险动态定轮数，高风险大项目适用但成本高、工期难估。
  - tier: must
    title: Scrum 三角色分工与 ScrumMaster 红线
    detail: Product Owner 管理并排序 Product Backlog；开发团队自组织（≤ 7 人）负责交付增量；ScrumMaster 负责维护 Scrum 流程与屏蔽外界干扰，绝不能被当作指派任务的项目经理。
  - tier: warn
    title: 敏捷落地的三大现实限制与 Brownfield 障碍
    detail: ① 与按固定规范计价的传统法务合同冲突；② 重代码轻文档导致长期维护（原团队离开后）困难；③ 大型遗留集成（Brownfield）与跨时区分布式大团队难以靠非正式口头沟通协作。
  - tier: warn
    title: TDD（测试先于代码）的双重局限
    detail: TDD 虽能澄清需求并用自动化框架（如 JUnit）即时防回归，但复杂 GUI 界面逻辑难以编写单元测试，且“大量测试用例全部通过”并不保证测试覆盖率完备。
  - tier: warn
    title: RAD 模型生效的前提条件
    detail: IBM 1980s 提出的 RAD 虽周期极短，但仅在“需求已被充分理解”且“采用可复用组件化构建”时才有效；需求模糊的高探索项目使用 RAD 极易返工。
practice:
  - id: q1
    prompt: 某团队正在开发医院 ICU 生命体征监护软件，功能规格由临床医学专家预先冻结，且上线前必须通过国家医疗器械法规审计。应选哪种 SDLC 模型？请从至少三个维度论证。
    hint: 结合“需求稳定性”“外部合规与安全关键性”“文档可追溯性”三个核心约束比较计划驱动与敏捷。
    answer: 应选 V-Model 或 Waterfall。论证：① 需求明确且冻结，无频繁变更压力，能发挥定义先于设计、设计先于编码的有序优势；② 属于安全关键（Safety-Critical）且受外部严格监管系统，法规要求提交完备的 SRS、SDD 与安全论证文档（Safety Case），而敏捷“重代码轻文档”不达标；③ V-Model 将左侧需求与各层设计直接对应右侧单元、集成、系统与验收测试，提供了最强的验证（Verification）与确认（Validation）可追溯链。
  - id: q2
    prompt: 某大型金融集团计划引入未经验证的新一代反欺诈图算法重构核心风控引擎，技术风险极高且监管口径仍在演变，但资金预算较充足。应选何种模型？写出每轮迭代四个象限的具体任务。
    hint: 关注“高技术与商业风险”“原型验证必要性”，对应 Barry Boehm 提出的模型。
    answer: 应选 Spiral（螺旋）模型。每轮四象限任务：① 确定目标与方案：收集风控目标并提出多种算法/架构备选；② 风险识别与化解：评估备选方案的延迟与误报风险，通过构建原型验证可行性；③ 开发与验证：实现并严格测试本轮选定的产品增量；④ 评审与下轮规划：由风控业务方评估当前版本并决定下一轮迭代范围与轮数。代价是模型复杂、管理开销大且高度依赖资深风险分析专家。
  - id: q3
    prompt: 一套已上线运行的 ERP 系统经历了三次变更：（A）修复结账时偶发的四舍五入 bug；（B）将后端数据库与服务端从旧版 Linux 迁移至新云原生容器平台；（C）应客户要求新增多币种报表导出功能。分别属于哪三类维护？此外系统测试中的 Alpha、Beta 与 UAT 由谁执行？
    hint: 回忆维护占比 60% 的三大分类（Corrective / Adaptive / Perfective）及测试执行主体。
    answer: （A）属于纠错维护（Corrective Maintenance，修复开发阶段遗漏缺陷）；（B）属于适应维护（Adaptive Maintenance，移植至新硬件/操作系统或运行环境）；（C）属于完善维护（Perfective Maintenance，响应用户需求增强新功能）。测试主体：Alpha 测试由开发团队在内部环境完成；Beta 测试由友好的外部客户群体试用反馈；UAT（用户验收测试）在部署至客户真实环境后由最终用户验证业务期望。
  - id: q4
    prompt: 在 XP 团队中，开发者常主张“不必提前花精力做过度设计，靠持续重构和 TDD 就够了”。请指出该做法的工程前提及两项实际风险。
    hint: 考虑系统架构级重构成本、GUI 测试难度以及测试覆盖盲区。
    answer: 工程前提：小规模同地团队、需求快速变化、具备自动化测试套件与高水平工程师。两项风险：① 局部代码重构成本低，但一旦涉及核心架构变动（Architecture Refactoring），事后推倒重来的代价极高；② 测试先行在复杂图形界面（GUI 屏幕流与显示逻辑）中难以增量编写单元测试，且程序员在赶进度时容易抄近路跳过异常分支测试，导致测试虽多却覆盖不完备。
  - id: q5
    prompt: 对比 Scrum 中的 Product Owner、ScrumMaster 与 Development Team 职责。为什么传统企业的固定范围外包合同很难直接套用 Scrum / 敏捷？
    hint: 区分“需求优先级决策权”与“流程服务权”，并分析合同依据 SRS 与敏捷交织开发的冲突。
    answer: 职责区分：Product Owner 负责识别需求并排定 Product Backlog 优先级；Development Team（≤ 7 人）自组织完成开发与交付；ScrumMaster 负责引导团队遵守 Scrum 规则并消除外部干扰，绝不是分配任务的项目经理。与传统外包合同冲突的原因：传统合同以预先签死的 SRS 规格书作为交付与付款依据，而敏捷将需求细化、设计与实现交织在每次迭代中，必须按开发工时而非预先锁定的功能清单签约，法务部门往往认为交付范围不可控、风险过高。
  - id: q6
    prompt: 某跨国银行有 6 个分布在不同时区的研发小组共同改造一套运行 20 年的遗留核心账务系统（需与十余个外部系统对接）。若要引入敏捷，面临哪些天然障碍？可采用哪些多团队 Scrum 协调机制？
    hint: 涉及大型“棕地（Brownfield）”系统特性、文档寿命及 Multi-team Scrum 四项机制。
    answer: 天然障碍：① 遗留系统属大型棕地系统（Brownfield），大量需求取决于既有多系统接口交互与配置集成，难以独立小步灵活变更；② 长寿命系统维护强依赖设计文档传递意图，而团队人员在长周期内必然流动；③ 跨时区分布式团队削弱了面对面非正式沟通优势。协调机制（Multi-team Scrum）：① 角色复制（每组设独立 PO 与 ScrumMaster）；② 产品架构师协同（各组架构师共同维护全局架构演化）；③ 发布对齐（同步各组可演示交付日期）；④ 每日 Scrum of Scrums（各组代表每日碰头同步进展与依赖）。
glossary:
  - en: SDLC
    zh: 软件开发生命周期
    note: 将软件研发划分为需求、设计、开发、测试、部署、维护六阶段的结构化框架。
  - en: SRS / SDD
    zh: 软件需求规格 / 软件设计文档
    note: SRS 消除需求缺失与矛盾并作契约依据；SDD 记录高层（HLD）与详细设计（LLD）。
  - en: Alpha / Beta / UAT
    zh: 内测 / 公测 / 用户验收测试
    note: Alpha 由开发组执行；Beta 由友好客户试用；UAT 在部署后由终端用户验证。
  - en: Corrective / Perfective / Adaptive Maintenance
    zh: 纠错 / 完善 / 适应维护
    note: 维护占全周期投入约 60%，分别对应修 bug、加功能、迁新环境。
  - en: V-Model
    zh: V 模型（验证与确认模型）
    note: 每个开发阶段都与右侧对应测试阶段绑定，强调早期测试设计与合规追溯。
  - en: Spiral Model
    zh: 螺旋模型
    note: Barry Boehm 提出，以“目标→风险与原型→开发测试→评审规划”四象限循环控险。
  - en: RAD (Rapid Application Development)
    zh: 快速应用开发
    note: IBM 1980s 提出，依靠清晰需求与自动化组件组装实现极短周期交付。
  - en: Extreme Programming (XP)
    zh: 极限编程
    note: 典型实践含用户故事、简单设计、TDD、持续重构、结对编程、持续集成与现场客户。
  - en: ScrumMaster / Product Owner
    zh: Scrum 引导者 / 产品负责人
    note: PO 排序 Product Backlog；ScrumMaster 服务并保护团队，而非项目经理。
  - en: Velocity
    zh: 团队速率
    note: 衡量 Scrum 团队单个 Sprint（2–4 周）可消化 Backlog 工作量的估算指标。
  - en: Brownfield System
    zh: 棕地系统（遗留集成系统）
    note: 需与大量既有系统交互且受配置约束的大型系统，纯敏捷灵活度受限。
sources:
  - file: 09_Week 3/1_SE - Lecture 2 - 2026.pdf
    pages: p1–p74
    note: SDLC 六阶段、瀑布/螺旋/V/迭代/RAD、敏捷宣言、XP/Scrum 实践、多团队规模化与九维选型表
---

## 1. SDLC 六阶段全流程、核心产物与维护经济学

软件开发生命周期（SDLC）最早源于 Winston N. Royce 等人的工程化思想，旨在通过分阶段规划与验证，在预算和工期约束内交付高质量、可维护的软件。标准 SDLC 由六个顺序衔接的阶段组成：

1. **需求（Requirements）**：包含两部分核心活动。先开展**可行性研究（Feasibility Study）**，比较不同技术策略的利弊并锁定最优路径；再进行需求收集、分析与规格化——分析阶段重点消除需求的**不完整性（Incompleteness）**与**不一致性（Inconsistency）**，最终沉淀为 **SRS（软件需求规格说明书）**。SRS 具有法律契约效力，是后续客户与开发方解决范围争议的唯一基准。
2. **设计（Design）**：将 SRS 的业务需求转化为可编码的软件蓝图，拆分为**高层设计 / 架构设计（HLD）**与**详细设计（LLD）**，统一记录在 **SDD（软件设计文档）** 中。
3. **开发与集成（Development & Integration）**：按模块用编程语言实现 SDD，并对每个独立模块先行**单元测试（Unit Testing）**；随后采取**增量集成（Incremental Integration）**——分步将已测模块合入半成品系统并即时测试，避免所有模块同时拼接导致的灾难性排错。
4. **测试（Testing）**：全模块集成后进入系统级测试，依次涵盖三类活动：**Alpha 测试**（开发团队内部模拟运行）、**Beta 测试**（交由友好客户在真实场景试用）、**验收测试（Acceptance Testing）**（交付后由客户正式决定接收或拒收）。
5. **部署（Deployment）**：将软件上线至客户生产服务器并验证实际运行性能，开展**用户验收测试（UAT）**与终端用户操作培训。
6. **维护与演化（Maintenance & Evolution）**：这是软件生命周期中周期最长、成本最高的阶段——**约占软件全周期总工作量的 60%**。按动因分为三类：
   - **纠错维护（Corrective）**：修复开发与测试阶段漏检的软件缺陷；
   - **完善维护（Perfective）**：响应客户新业务诉求，增强或新增系统功能；
   - **适应维护（Adaptive）**：将软件移植到新硬件平台、新操作系统或新运行环境。

## 2. 计划驱动模型：Waterfall 与 V-Model 深度解析

计划驱动（Plan-Driven）模型主张在编码前把需求与架构完全规划清楚，强调流程纪律与完备文档。

**经典瀑布模型（Classical Waterfall）**采用严格线性、单向推进的阶段流：

- **七项核心优势**：① 结构简单易懂；② 阶段逐一独立处理；③ 各阶段职责边界清晰；④ 里程碑明确可查；⑤ 过程与产物高度文档化；⑥ 强化“先定义后设计、先设计后编码”的工程习惯；⑦ 对需求明确的小中型项目运行稳健。
- **七项固有缺陷**：① **无逆向反馈路径**，后段发现前段失误代价高昂；② 极难响应中途变更请求；③ 阶段不可重叠导致团队等待；④ 灵活性低；⑤ 利益相关方在早期规划后极少介入；⑥ **缺陷发现极度滞后**（需求/设计错误往往拖到系统测试才暴露）；⑦ 整体交付周期漫长。

**V 模型（V-Shaped / Verification & Validation Model）**是瀑布模型的严密演进：它同样按顺序执行，但在流程上折成 V 字形，把左侧的每一层开发产物与右侧对应的测试层级**一一强制配对**，确保编码前就同步规划验收标准：

| V 形左侧（定义与构建阶段） | 对应验证与确认关系 | V 形右侧（测试执行阶段） | 核心检查目标 |
|---|---|---|---|
| **需求分析与 SRS** | ◀── 确认（Validation） ──▶ | **验收测试（Acceptance）** | 系统是否满足真实业务期望与合同 |
| **高层架构设计（HLD）** | ◀── 验证（Verification） ──▶ | **系统测试（System）** | 整体功能、性能与外部接口是否达标 |
| **详细模块设计（LLD）** | ◀── 验证（Verification） ──▶ | **集成测试（Integration）** | 各模块间数据流与调用契约是否正确 |
| **代码实现（Coding）** | ◀── 验证（Verification） ──▶ | **单元测试（Unit）** | 单个函数/类内部逻辑与分支是否正确 |

因此，当项目需求清晰稳定、变更极少、资源受限，或属于**航空航天、医疗器械、国防与政府**等强监管安全关键领域时，计划驱动模型凭借可审计的基线文档依然是首选。

## 3. 迭代与风险驱动模型：Spiral、Iterative 与 RAD

为了打破瀑布“不回头”的僵局，工程界发展出循环演进与原型驱动方案：

1. **螺旋模型（Spiral Model，Barry Boehm 提出）**：将瀑布的结构化严谨与迭代的灵活性结合，把**风险管理**置于核心。项目经理依据项目风险动态决定循环轮数，每一圈螺旋都包含四个象限：
   - **象限 1（定目标与备选方案）**：收集客户需求，明确本轮目标并提出多种可行技术方案；
   - **象限 2（评估并化解风险）**：逐一评估备选方案的风险并制定对策，在本象限末尾**构建原型（Prototype）**验证可行性；
   - **象限 3（开发与验证本版产品）**：实施编码与测试，交付本轮可运行软件版本；
   - **象限 4（评审与下轮规划）**：由客户评估当前版本，并启动下一轮螺旋规划。
   - **权衡**：极擅长大型高风险、需求模糊复杂且经济优先级可能调整的项目，但过程复杂、费用高昂、不适合小项目，且由于总轮数未知，工期估算极难，一旦缺乏资深风险分析专家极易失败。
2. **迭代模型（Iterative Model）**：在保留瀑布有序步骤的同时，允许在每个阶段内部持续改进与调整，不必等到整个项目收尾才修正偏差。
3. **快速应用开发（RAD，IBM 1980s 提出）**：通过四个紧凑阶段（需求规划 → 用户描述与原型反馈 → 自动化工具构建 → 切换上线与接口测试）实现极短开发周期。**前提红线**：RAD 并非万能加速器，它要求**需求已完全理解**且系统可采用**组件化构建（Component-Based Construction）**，否则将沦为失控的草率拼凑。

<figure class="diagram">
<svg viewBox="0 0 640 175" width="100%" role="img" aria-label="瀑布模型与螺旋迭代模型结构对比">
  <rect x="8" y="8" width="624" height="159" rx="10" fill="var(--surface)" stroke="var(--line)"/>
  <text x="24" y="32" font-size="13" font-weight="600" fill="var(--ink)">流程结构对比：单向顺推（Waterfall） vs 风险驱动闭环（Spiral 四象限）</text>
  <rect x="24" y="48" width="286" height="104" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="36" y="68" font-size="12" font-weight="600" fill="var(--ink)">Waterfall（无逆向反馈环）</text>
  <rect x="36" y="82" width="54" height="24" rx="4" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="63" y="98" font-size="10" text-anchor="middle" fill="var(--ink)">需求 SRS</text>
  <text x="98" y="98" font-size="11" fill="var(--accent)">→</text>
  <rect x="108" y="82" width="54" height="24" rx="4" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="135" y="98" font-size="10" text-anchor="middle" fill="var(--ink)">设计 SDD</text>
  <text x="170" y="98" font-size="11" fill="var(--accent)">→</text>
  <rect x="180" y="82" width="54" height="24" rx="4" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="207" y="98" font-size="10" text-anchor="middle" fill="var(--ink)">编码测试</text>
  <text x="242" y="98" font-size="11" fill="var(--accent)">→</text>
  <rect x="252" y="82" width="46" height="24" rx="4" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="275" y="98" font-size="10" text-anchor="middle" fill="var(--ink)">部署</text>
  <text x="36" y="134" font-size="11" fill="var(--muted)">阶段完工才可推进；中后期改需求成本呈指数放大</text>
  <rect x="326" y="48" width="290" height="104" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="338" y="68" font-size="12" font-weight="600" fill="var(--ink)">Spiral（每轮 4 象限动态控险）</text>
  <rect x="338" y="80" width="124" height="26" rx="4" fill="var(--surface)" stroke="var(--line)"/><text x="400" y="97" font-size="10" text-anchor="middle" fill="var(--ink)">1. 定目标与备选方案</text>
  <rect x="478" y="80" width="124" height="26" rx="4" fill="var(--warn-soft)" stroke="var(--warn)"/><text x="540" y="97" font-size="10" text-anchor="middle" fill="var(--warn)">2. 评估风险 + 做原型</text>
  <rect x="478" y="114" width="124" height="26" rx="4" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="540" y="131" font-size="10" text-anchor="middle" fill="var(--ink)">3. 开发与验证版本</text>
  <rect x="338" y="114" width="124" height="26" rx="4" fill="var(--surface)" stroke="var(--line)"/><text x="400" y="131" font-size="10" text-anchor="middle" fill="var(--ink)">4. 客户评审并规划下轮</text>
  <text x="470" y="96" font-size="11" text-anchor="middle" fill="var(--accent)">→</text>
  <text x="540" y="112" font-size="11" text-anchor="middle" fill="var(--accent)">↓</text>
  <text x="470" y="130" font-size="11" text-anchor="middle" fill="var(--accent)">←</text>
</svg>
<figcaption>图 1：Waterfall 单向流水线与 Spiral 四象限风险驱动循环对比</figcaption>
</figure>

## 4. 敏捷开发体系：宣言原则、XP 工程实践与 Scrum 框架

在商业需求剧烈波动的环境下，预先写死全套 SRS 几乎不可能。敏捷方法（Agile Methods）于 1990 年代末兴起，核心特征是**规格说明、设计、实现与测试交织进行**，以高频版本交付响应变化、降低过程开销。《敏捷宣言》确立了四组核心取舍（左侧优先于右侧）：**个体与互动 > 流程与工具**、**可工作的软件 > 详尽的文档**、**客户合作 > 合同谈判**、**响应变化 > 遵循计划**；并落实为五项指导原则：**客户全程深度参与**、**按增量快速交付**、**以人而非僵化流程为核心**、**设计上拥抱变更**、**在代码与过程中主动消除复杂性**。

### 4.1 极限编程（XP）的工程实践与边界

XP 聚焦开发技术层面，把迭代推向极致（每日可多次构建、每 2 周向客户交付增量）：

- **用户故事与增量规划**：需求以场景卡（Story Cards）记录，按优先级与工作量排入近期发布。
- **简单设计与持续重构（Refactoring）**：只做满足当前故事的足够设计，反对臆测未来变化；通过持续改进代码可读性降低文档依赖。*边界*：局部重构廉价，但**架构级重构**依然非常昂贵。
- **测试先行 / 测试驱动开发（TDD）**：在写功能代码前，先用 JUnit 等自动化框架编写可执行测试（含验收测试），每次合入新代码即运行全套回归测试拦截破坏。*边界*：① 开发者赶进度时易写不完整测试跳过异常分支；② 复杂 GUI 显示逻辑与屏幕流难做单元测试；③ 测试量大不代表覆盖率完备。
- **结对编程（Pair Programming）与集体所有权**：两人同机动态结对编码，形成非正式即时评审、消除“知识孤岛”（降低人员离职风险）并促进重构；搭配**持续集成（CI）**、**现场客户（On-site Customer）**（常受限于客户时间精力不足）与**可持续工作节奏（Sustainable Pace）**（反对长期加班损害代码质量）。

### 4.2 Scrum 敏捷管理框架

Scrum 侧重于管理迭代交付节奏而非绑定特定编码技巧，生命周期分**概要规划（定目标与架构）→ 多轮 Sprint 迭代（每轮 2–4 周）→ 项目收尾（补齐手册与复盘）**三阶段：

| Scrum 要素 | 核心职责与定义 | 高频考场辨析点 |
|---|---|---|
| **Product Owner（PO）** | 识别业务特征并持续排定 **Product Backlog** 优先级 | 唯一拥有需求优先级决策权 |
| **Development Team** | 自组织跨职能开发团队，规模**不超过 7 人** | 自主决定如何拆解实现 Sprint 任务 |
| **ScrumMaster** | 辅导团队遵循 Scrum 规范、追踪进度并屏蔽外部干扰 | **绝非传统项目经理**，不直接发号施令派活 |
| **Daily Scrum & Velocity** | 每日全员短会同步进展与障碍；**速率（Velocity）**估算单 Sprint 产能 | 交付物追求“潜在可交付增量”，但实践中未必总能直接上线 |

<details class="deep-dive">
<summary>深度剖析：敏捷落地的三大现实困境与大型多团队规模化（Scaling Up / Out）</summary>
<ul>
  <li><strong>三大现实冲突</strong>：① <em>法务合同冲突</em>：大型企业外包合同习惯以固定 SRS 规范验收，而敏捷需求与实现交织，往往需按工时付费，法务认为交付范围缺乏法律保障；② <em>维护文档赤字</em>：组织 60%+ 成本在维护，敏捷精简文档且高度依赖原始团队脑内认知，长寿命系统在原成员离职后极难维护；③ <em>分布式与合规受限</em>：原生敏捷假设同地小团队非正式沟通，难以直接套用跨时区分布式大团队或需完整安全论证的强监管系统。</li>
  <li><strong>大型棕地系统（Brownfield）与规模化</strong>：大型系统往往由多个既有子系统互联集成，工作重点在于配置与接口约束而非从零写新代码。<strong>Scaling Up</strong>（多团队造大系统）与 <strong>Scaling Out</strong>（大组织推广敏捷）需在守住灵活规划、持续集成与 TDD 底线的基础上引入四项机制：<strong>角色复制</strong>（每子团队自配 PO 与 ScrumMaster）、<strong>产品架构师协同</strong>（各组架构师共管整体架构）、<strong>发布日历对齐</strong>（同步可演示系统集成点）与每日 <strong>Scrum of Scrums</strong> 跨组协调会。</li>
</ul>
</details>

## 5. 九维工程选型框架与考试案例论证

没有“绝对最好”的过程模型，选型必须与项目的九维现实约束严密匹配：

| 评估维度 | 倾向计划驱动（Waterfall / V-Model） | 倾向敏捷 / 风险驱动（Agile / Scrum / Spiral / RAD） |
|---|---|---|
| **1. 需求稳定性** | 需求明确清晰、变更极少 | 需求模糊或持续演化（Agile / Iterative） |
| **2. 项目规模与复杂度** | 边界清楚的小中型项目（或高规范大型工程） | 高复杂度、需灵活应变（Agile / Spiral / DevOps） |
| **3. 风险水平** | 技术成熟、风险极低 | 中高风险、需原型验证可行性（Spiral） |
| **4. 团队经验** | 经验较浅、需明确文档和步骤指引 | 高技能自组织团队（Agile / Scrum） |
| **5. 客户参与度** | 客户仅在前期签约与里程碑验收露面 | 客户能高频反馈甚至常驻参与（Agile / RAD） |
| **6. 时间与预算** | 严格固定工期与固定总价预算 | 允许随迭代动态调整范围与预算（Agile / Spiral） |
| **7. 发布周期** | 无紧迫分段上线压力 | 需极快发布 MVP 并高频迭代（Agile / RAD） |
| **8. 后期维护寿命** | 上线后极少改动、重长期合规归档 | 需持续演进与在线迭代支持（Agile / DevOps） |
| **9. 监管与利益方** | 受外部强监管（安全论证）、多方只看里程碑 | 内部业务/商业产品，利益方期望持续介入 |

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 三类考试场景的模型选型与高分论证模板</div>

- **场景 A（嵌入式医疗监护仪）** → **选 V-Model**：① 临床监测指标清晰冻结（需求稳定）；② 属安全关键系统且受医疗器械法规强监管，必须交付可追溯的 SRS/SDD 与安全论证文档；③ V 模型把右侧系统测试、验收测试与左侧开发逐层绑定，能及早发现设计瑕疵。
- **场景 B（全新 AI 欺诈图计算核心）** → **选 Spiral**：① 算法可行性与延迟风险极高且业务口径尚不明确；② 螺旋模型第二象限强制做风险分析与原型探路，可用最小成本暴露不可行方案；③ 缺点是费用高、总周期难预估，须配备资深风险评估专家。
- **场景 C（创业团队校园二手交易 App）** → **选 Scrum / Agile**：① 同地小团队（≤ 7 人）且核心用户就在身边，反馈极快；② 商业产品需求随用户使用迅速演变，需每 2 周发布新版本抢占窗口，不适合把时间耗在冗长前期 SRS 文档上。

</div>

<details class="deep-dive">
<summary>考场避坑：SDLC 选型论述题的常见失分点</summary>
<p><strong>1. 切忌空喊“敏捷最好”：</strong>脱离需求稳定性、合规文档、客户可用时间和团队经验谈模型必然扣分；若题目明示“政府强监管/固定范围合同/分布式遗留系统”，盲目选 Scrum 会直接失分。</p>
<p><strong>2. 必须点出所选模型的代价：</strong>高分回答不仅要说明为什么匹配（正面约束），还要主动补一句“该模型可能带来的风险（如 Waterfall 发现缺陷晚 / Spiral 成本高 / Scrum 缺乏维护文档）及缓解措施”。</p>
</details>
