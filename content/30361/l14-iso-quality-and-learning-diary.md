---
id: 30361/l14-iso-quality-and-learning-diary
course_id: "30361"
slug: l14-iso-quality-and-learning-diary
chapter: 第 4 章 实践、案例与课程项目
order: 14
archetype: stem
quality: handcrafted
title: 第 14 讲 · 软件质量标准（ISO/IEC 25000 & 29110）与学习日记写作
subtitle: ISO/IEC 25000 SQuaRE, ISO/IEC 29110 for VSEs, Industry Cases & Reflective Learning Diary
tldr: 掌握 SQuaRE 25000 六大分区、面向 VSE 的 ISO/IEC 29110 四阶路线图与反思型学习日记规范。
prerequisites:
  - 软件测试与质量管理（Lecture 7）
  - 软件质量与配置管理（Lecture 10）
outcomes:
  - 区分 ISO/IEC 25000 SQuaRE 六大分区的职责边界，并将质量需求、度量和独立评估串联成工程闭环
  - 解释 VSE（≤ 25 人）的定义、采用标准的主要障碍以及 ISO/IEC 29110 四级配置文件（Entry/Basic/Intermediate/Advanced）的演进逻辑
  - 结合 IEEE Software 实证案例论证 ISO/IEC 29110 与敏捷开发（Scrum/TDD/CI）的兼容性及对返工率（Rework）的抑制作用
  - 按 LUT 学术规范撰写兼具事实基础与个人分析声音的反思型学习日记（Learning Diary）
exam_points:
  - tier: must
    title: ISO/IEC 25000 SQuaRE 六大分区精准分工
    detail: 2500n 管通用模型与术语（Quality Management）；2501n 管产品/使用中/数据质量模型（Quality Model）；2502n 管度量参考模型与数学定义（Quality Measurement）；2503n 管质量需求规约（Quality Requirements）；2504n 管评估指南与 Evaluation Module（Quality Evaluation）；25050–25099 管特定领域扩展（Extension）。
  - tier: must
    title: VSE（Very Small Entity）的精确阈值与误区
    detail: ISO/IEC 29110 将 VSE 定义为不超过 25 人的企业、组织、部门或项目。注意“大公司里 ≤ 25 人的项目组或独立事业部”同样属于 VSE，可直接使用 Entry 或 Basic Profile，并非只有初创小微公司才适用。
  - tier: must
    title: ISO/IEC 29110 的适用范围与生命周期中立性
    detail: 该标准提供 Entry、Basic、Intermediate、Advanced 四阶路线图，从 ISO/IEC/IEEE 12207 / 15288 / 15289 中裁剪必需元素，适用于绝大多数“非安全关键（non-critical）”系统，并明确支持瀑布、迭代、增量、演化或敏捷（如 Scrum）等任意生命周期。
  - tier: must
    title: Basic Profile（ISO/IEC 29110-5）双主过程与工作产品状态
    detail: 核心由项目管理（PM：接收 Statement of Work → Planning → Execution → Evaluation → Closure）与软件实现（SI：Initiation → Requirements analysis → Architecture & design → Construction → Integration & tests → Product delivery，辅以配置管理）构成；需求规约在任务 SI.2.4 中需先 verified 再由客户（CUS）validated 批准。
  - tier: warn
    title: 敏捷实践与过程标准并非对立面
    detail: 常见误解认为 ISO 标准等价于官僚文档与瀑布模型。实证案例显示，秘鲁初创团队（Scrum+TDD+CI，900 小时项目返工仅 18%）与公共事业 11 人 Scrum 团队（预防投入 8.5%，返工仅 9.6%）均成功将 ISO/IEC 29110 Basic Profile 适配到敏捷工作流中。
  - tier: warn
    title: 学习日记（Learning Diary）严禁写成“纯课堂摘要”
    detail: 每讲约 1 页 / 450 词（12 号字体、1.5 倍行距），最后另附 1/4 页全课总结与课程反馈。高分关键在于“用自己的声音”分析、质疑与联系既有经验——只复述教师讲义要点的摘要拿不到反思分。
practice:
  - id: q1
    prompt: 某团队想制定可量化的“接口响应延迟与内存占用”验收条款，并希望由第三方测评机构出具标准化的评估模块报告。应分别查阅 ISO/IEC 25000 SQuaRE 的哪几个分区？
    hint: 按“写需求 → 选质量特性 → 定义数学度量公式 → 独立评估执行与模板”四个动作对应 2500n–2504n 编号。
    answer: 依次涉及四个分区：① ISO/IEC 2503n（Quality Requirements Division）用于规范化编写质量需求；② ISO/IEC 2501n（Quality Model Division）用于从产品/使用质量模型中确定对应特性（如性能效率等）；③ ISO/IEC 2502n（Quality Measurement Division）提供质量度量的参考模型与数学定义；④ ISO/IEC 2504n（Quality Evaluation Division）规定独立评估员或买方执行评估的指南，并支持将度量打包记录为 Evaluation Module。
  - id: q2
    prompt: 一家 400 人的工程公司拥有完善的敏捷与重型项目管理规范，但内部 95% 以上的项目不到 2 个月且团队不超过 4 人（工程预算 5,000–70,000 加元）。该公司适合引入 ISO/IEC 29110 吗？为什么？
    hint: 回顾 VSE 对“部门/项目”的定义，以及材料中加拿大电力传输与分配部门的实践经验。
    answer: 非常适合。ISO/IEC 29110 对 VSE 的定义不仅包含独立小微企业，也明确覆盖大型组织内部不超过 25 人的“部门或项目（department or project）”。材料中该 400 人公司即为此真实案例：小型项目采用 Entry Profile、中型项目采用 Basic Profile，3 年实施维护成本约 159,800 加元，预计净收益达 785,500 加元，同时降低了质量控制中的返工。
  - id: q3
    prompt: 在 ISO/IEC 29110 Basic Profile 的需求分析任务 SI.2.4 中，[verified] 与 [validated] 状态的 Requirements Specification 有何区别？最终由谁签字批准？
    hint: 区分技术内部核对与客户需求确认，注意角色缩写 AN（Analyst）与 CUS（Customer）。
    answer: Requirements Specification [verified] 是分析员（AN）侧完成内部一致性和规范性验证后的输入工作产品；任务 SI.2.4 则执行确认（Validate），核查需求规约是否满足客户业务需要与约定预期（包括用户界面可用性 UI usability），把发现的问题记入 Validation Results 并持续修改，直到由客户（CUS）正式批准，产出 Requirements Specification [validated]。
  - id: q4
    prompt: 如果某初创团队正在开发一款需要满足严格航空或汽车功能安全认证（如直接面向 ISO 26262 最高安全等级）的生命关键控制系统，能否仅靠 ISO/IEC 29110 认证即宣称满足所有合规要求？
    hint: 结合 ISO/IEC 29110 一页简介中对“critical systems”的边界声明，以及汽车动力总成厂商案例的表述作答。
    answer: 不能仅靠 ISO/IEC 29110 替代领域功能安全标准。ISO/IEC 29110 官方导读明确指出，其配置文件主要面向“不开发关键系统或关键软件（don't develop critical systems or critical software）”的大多数 VSE。不过在汽车动力总成厂商案例中，ISO/IEC 29110 Basic Profile 可作为扎实的过程基石（good foundation），为后续衔接 ISO 26262 功能安全要求打下基础。
  - id: q5
    prompt: 对比“只投入开发、不设专职评审”的作坊式敏捷团队，为什么 IEEE Software 案例中采用 ISO/IEC 29110 + Scrum 的公共事业团队能将返工（Rework）压低到 9.6%？
    hint: 观察该 1,511 小时项目在“预防任务（prevention tasks）”上的工时占比，并联系 SOW、SI.2.4 与配置管理的作用。
    answer: 该 11 人团队在 1,511 小时项目中专门投入了约 8.5% 的工时用于预防性活动（如明确的 Statement of Work 边界、项目计划与监控、需求确认与测试文档、软件配置与版本控制），从而把缺陷拦截在需求与架构阶段，使最终返工占比降至仅 9.6%。这证明轻量级的规范化预防投入能以极低代价换取整个交付周期的返工下降。
  - id: q6
    prompt: 按照 LUT《How to write a learning diary》要求，若你本周为第 14 讲写了一篇 450 词的全文中文/英文逐字讲义提纲，教师评分时会给出什么主要扣分理由？应如何补救？
    hint: 对照“reflection tool”“own voice”以及文档末尾列出的三个核心反思自问。
    answer: 主要扣分理由是“仅仅复述教师所讲内容，缺乏个人分析与反思声音（mere summary is not enough）”。补救方法：① 在保留核心概念（如 SQuaRE 与 29110）的基础上，用“自己的视角”分析哪些观点颠覆了原有认知（例如“ISO 标准未必反敏捷”）；② 诚实剖析尚未完全理解或感到困惑的环节（例如 2502n 数学度量如何落地到课程项目）；③ 结合课程项目或未来软件工程师职业发展，写出具体应用场景，并确认格式符合约 1 页 / 450 词（12 号字、1.5 倍行距）且期末附有 1/4 页全课总结。
glossary:
  - en: SQuaRE (ISO/IEC 25000)
    zh: 系统与软件质量需求与评价系列标准
    note: Systems and software Quality Requirements and Evaluation，包含 2500n–25099 六个分区
  - en: ISO/IEC 2501n (Quality Model Division)
    zh: 质量模型分区
    note: 定义系统与软件产品质量、使用中质量（quality in use）与数据质量的详细模型（含 ISO/IEC 25010）
  - en: Evaluation Module (2504n)
    zh: 评估模块
    note: ISO/IEC 2504n 支持将可重复使用的质量度量方法打包文档化，供独立评估员、买方或开发方执行评估
  - en: VSE (Very Small Entity)
    zh: 超小型实体
    note: ISO/IEC 29110 定义为员工或成员不超过 25 人的企业、组织、部门或项目
  - en: ISO/IEC 29110 Profiles
    zh: 29110 四级配置文件
    note: Entry → Basic → Intermediate → Advanced，从初创（Start-ups）到成熟（Grown-ups）的裁剪路线图
  - en: Statement of Work (SOW)
    zh: 工作说明书
    note: 客户提交给 VSE 管理层的项目输入文件，决定是否立项并启动项目管理规划
  - en: Software Implementation (SI)
    zh: 软件实现过程
    note: ISO/IEC 29110-5 的两大核心过程之一，涵盖需求、架构设计、构建、集成测试与交付
  - en: Verification vs Validation
    zh: 验证与确认
    note: SI.2.4 中体现区别：verified 侧重规范与内部审查，validated 须经客户（CUS）确认满足业务预期与可用性
  - en: Rework
    zh: 返工
    note: 用于修正前期遗漏、误解或缺陷的重复工作；实证案例中引入 Basic Profile 后返工率可压至 9.6%–18%
  - en: Learning Diary
    zh: 学习日记
    note: LUT 要求的学术反思工具：约 450 词/讲（12 号字、1.5 倍行距）外加 1/4 页全课总结与反馈
sources:
  - file: Week 15/ISO Standard Software Quality 1 page.pdf
    pages: "1"
    note: ISO/IEC 25000 SQuaRE 系列六大分区（2500n–25050/25099）官方概览
  - file: Week 15/ISOIEC 29110  1 page.pdf
    pages: "1"
    note: 面向 VSE 的 ISO/IEC 29110 四级配置文件路线图、12207/15288/15289 基础与生命周期无关性
  - file: Week 15/Pre Guest Lecture reading material 5pages.pdf
    pages: "1–5"
    note: Laporte et al. (IEEE Software, 2018) ISO/IEC 29110 Basic Profile 流程图、SI.2.4 任务表与 11 家 VSE 实证数据
  - file: Week 15/How to write a learning diary.pdf
    pages: "1"
    note: 学习日记格式标准（450 词、12 号字、1.5 倍行距、1/4 页全课总结）、三大反思问题与截止要求
---

软件工程发展到今天，“代码能跑”只是工程交付的起点——真正决定客户是否愿意付费、系统能否长期演进的，是**可度量的产品质量**与**可重复的团队过程**。然而，传统国际标准往往动辄数百页，让只有几个人到二十几人的小团队望而却步。第 14 讲聚焦 Week 15 的四份核心文献：从宏观的 **ISO/IEC 25000 SQuaRE** 质量体系出发，落地到专为 25 人以下团队裁剪的 **ISO/IEC 29110** 标准与工业界实证案例，最后收束到课程考核关键工具——**反思型学习日记（Learning Diary）**的写作方法。

---

## 1. ISO/IEC 25000 SQuaRE 软件质量框架与模型视角

在团队讨论“这个系统质量好不好”时，开发可能关心代码可维护性，运维关心吞吐与故障恢复，用户只在乎界面好不好用。**ISO/IEC 25000 SQuaRE**（*Systems and software Quality Requirements and Evaluation*）系列标准的核心作用，就是把模糊的“质量体感”拆解成一套彼此咬合、可按需组合的工程规范。

SQuaRE 并非要求团队一次套用全套文档，而是由六个功能明确的分区（Division）按使用场景组合而成：

| 分区编号 | 分区名称 | 核心职责与工程产出 |
| :--- | :--- | :--- |
| **ISO/IEC 2500n** | **Quality Management Division**（质量管理分区） | 定义整套 SQuaRE 系列共同引用的通用质量模型、核心术语与基础定义，是其他分区的词汇底座。 |
| **ISO/IEC 2501n** | **Quality Model Division**（质量模型分区） | 给出系统与软件**产品质量**、**使用中质量（Quality in Use）**及**数据质量**的详细层次模型与实用指南（该分区即包含业界常用的 ISO/IEC 25010 质量特性体系）。 |
| **ISO/IEC 2502n** | **Quality Measurement Division**（质量度量分区） | 提供质量度量的参考模型、各项质量指标的**数学公式定义**以及实际测量操作指南，解决“怎么算才客观”的问题。 |
| **ISO/IEC 2503n** | **Quality Requirements Division**（质量需求分区） | 指导架构师与需求分析员在项目早期把非功能性质量目标精确写进需求规约（SRS），避免写出“系统要快且安全”这类无法验收的空话。 |
| **ISO/IEC 2504n** | **Quality Evaluation Division**（质量评估分区） | 规范由**独立评估员、买方（Acquirer）或开发方**执行产品评估的流程要求，并支持将具体度量封装成可复用的**评估模块（Evaluation Module）**。 |
| **ISO/IEC 25050–25099** | **Extension Division**（扩展分区） | 专门承载面向特定应用领域或补充核心 SQuaRE 标准的国际标准与技术报告。 |

理解 SQuaRE 最重要的不是死记六个数字，而是看清一条从“定义目标”到“客观签收”的依赖链：**先在 `2503n` 中参照 `2501n` 的质量维度声明需求，再用 `2502n` 的数学度量将其量化为阈值，最后依照 `2504n` 的流程实施评估并验收。**

<details class="deep-dive">
<summary>深入解析：如何把 ISO/IEC 2501n 的质量特性落成可验收的工程指标？</summary>

1. **区分“内部/外部产品质量”与“使用中质量（Quality in Use）”**：开发阶段测出的静态代码复杂度、单元测试覆盖率或压测吞吐量，反映的是软件产品本身的属性；但软件上线后，真实业务人员能否在无误操作的情况下高效完成工作、是否产生信任感与安全感，取决于“使用中质量”以及底层“数据质量”。`2501n` 同时覆盖这三层视角，防止出现“压测全绿、用户不会用”的割裂。
2. **用 SQuaRE 四步闭环替换口头约定**：假设课程项目需要验收“API 可靠且易维护”，单写 `Reliability` 无法测试。工程上应按 SQuaRE 链路拆解：
   - 依 **2501n** 锁定 *Reliability（可用性/容错性）* 与 *Maintainability（模块化/可测试性）*；
   - 依 **2503n** 写出可验证条款（例如“单节点异常重启后 30 秒内自动恢复服务”）；
   - 依 **2502n** 绑定测量公式（如 `MTBF` 平均无故障时间、缺陷密度）；
   - 依 **2504n** 形成独立测试报告与 Evaluation Module，由甲方或同伴评审签收。

</details>

---

## 2. 面向超小型实体（VSE）的 ISO/IEC 29110 标准路线图

世界上开发软件的组织，绝大多数并不是上千人的跨国巨头，而是**超小型实体（VSE, Very Small Entity）**。在 ISO/IEC 29110 中，VSE 被明确定义为：**成员或雇员不超过 25 人的企业、组织、部门或项目**（*an enterprise, an organization, a department, or a project having up to 25 people*）。换言之，即使是在一家几百甚至上千人的大企业里，只要某个项目组或子部门规模不超过 25 人，它依然是一个典型的 VSE。

然而在工业界，标准“叫好不叫座”的现象长期存在：

- **认知壁垒**：小团队普遍认为传统标准（如完整版 `ISO/IEC/IEEE 12207` 软件生命周期标准）是为大公司设计的，文档繁琐、官僚气重、学习与实施成本太高；
- **商业痛点**：没有成文流程与第三方认证，VSE 就难以向大客户证明自己具备交付高质量软件的能力，从而错失高价值订单。

为此，ISO 与 IEC 联合发布了专为“从初创走向成熟（Start-ups to Grown-ups）”的 VSE 打造的 **ISO/IEC 29110** 系列标准与免费指南。它的设计有四项核心工程智慧：

1. **四阶渐进配置文件（Four Profiles）**：提供 **Entry（入门）→ Basic（基础）→ Intermediate（中级）→ Advanced（高级）** 四条阶梯，从 `ISO/IEC/IEEE 12207`（软件生命周期）、`15288`（系统生命周期）与 `15289`（信息产物）中只裁剪出完成特定目标所必需的最小元素集合。
2. **非关键系统边界**：配置文件面向绝大多数**不开发关键系统或关键软件（non-critical systems/software）**的 VSE；在硬件+软件组合系统中同样适用。
3. **即插即用（Ready-to-use）**：管理与工程指南（尤其是 `ISO/IEC 29110-5`）直接给出开箱即用的过程、活动、任务、角色分工以及输入/输出工作产品模板，大幅降低专家门槛。
4. **生命周期中立性（Lifecycle Agnostic）**：明确支持**瀑布、迭代、增量、演化或敏捷（Agile）**等任何开发生命周期，只规定“必须有哪些工程事实被受控地完成”，而不强迫团队写重型瀑布文档。

以最常用于首次认证的 **Basic Profile** 为例，它仅围绕两大核心过程协同运转——**项目管理过程（PM）**与**软件实现过程（SI）**，如下图所示：

<figure class="diagram">
<svg viewBox="0 0 860 320" width="100%" role="img" aria-label="ISO/IEC 29110 Basic Profile 双过程工作流图：项目管理过程 PM 与软件实现过程 SI 的信息流与交付闭环">
  <defs>
    <marker id="arrow-vse" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arrow-muted" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--muted)"/>
    </marker>
  </defs>
  <rect x="8" y="8" width="844" height="304" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <!-- Customer & Management -->
  <rect x="26" y="42" width="128" height="58" rx="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="90" y="67" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">客户 Customer</text>
  <text x="90" y="85" text-anchor="middle" font-size="11" fill="var(--muted)">提出 SOW 与验收</text>
  <rect x="26" y="196" width="128" height="58" rx="8" fill="var(--surface-alt)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="90" y="221" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">VSE 管理层</text>
  <text x="90" y="239" text-anchor="middle" font-size="11" fill="var(--muted)">立项决策与监督</text>
  <!-- PM Box -->
  <rect x="210" y="28" width="618" height="96" rx="10" fill="var(--surface-alt)" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="228" y="50" font-size="13" font-weight="700" fill="var(--accent)">项目管理过程 Project Management (PM)</text>
  <rect x="228" y="64" width="120" height="44" rx="6" fill="var(--surface)" stroke="var(--line)"/>
  <text x="288" y="90" text-anchor="middle" font-size="12" fill="var(--ink)">Planning 规划</text>
  <rect x="374" y="64" width="128" height="44" rx="6" fill="var(--surface)" stroke="var(--line)"/>
  <text x="438" y="90" text-anchor="middle" font-size="12" fill="var(--ink)">Execution 执行控制</text>
  <rect x="528" y="64" width="132" height="44" rx="6" fill="var(--surface)" stroke="var(--line)"/>
  <text x="594" y="90" text-anchor="middle" font-size="12" fill="var(--ink)">Evaluation 评估控制</text>
  <rect x="686" y="64" width="124" height="44" rx="6" fill="var(--surface)" stroke="var(--line)"/>
  <text x="748" y="90" text-anchor="middle" font-size="12" fill="var(--ink)">Closure 项目收尾</text>
  <!-- PM inner arrows -->
  <line x1="348" y1="86" x2="372" y2="86" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-vse)"/>
  <line x1="502" y1="86" x2="526" y2="86" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-vse)"/>
  <line x1="660" y1="86" x2="684" y2="86" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-vse)"/>
  <!-- SI Box -->
  <rect x="210" y="152" width="618" height="140" rx="10" fill="var(--surface-alt)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="228" y="175" font-size="13" font-weight="700" fill="var(--ink)">软件实现过程 Software Implementation (SI)</text>
  <rect x="226" y="190" width="90" height="46" rx="6" fill="var(--surface)" stroke="var(--line)"/>
  <text x="271" y="210" text-anchor="middle" font-size="11" fill="var(--ink)">Initiation</text>
  <text x="271" y="226" text-anchor="middle" font-size="11" fill="var(--muted)">启动</text>
  <rect x="328" y="190" width="96" height="46" rx="6" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.5"/>
  <text x="376" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ink)">Requirements</text>
  <text x="376" y="226" text-anchor="middle" font-size="11" fill="var(--muted)">需求分析(SI.2.4)</text>
  <rect x="436" y="190" width="92" height="46" rx="6" fill="var(--surface)" stroke="var(--line)"/>
  <text x="482" y="210" text-anchor="middle" font-size="11" fill="var(--ink)">Arch &amp; Design</text>
  <text x="482" y="226" text-anchor="middle" font-size="11" fill="var(--muted)">架构与设计</text>
  <rect x="540" y="190" width="88" height="46" rx="6" fill="var(--surface)" stroke="var(--line)"/>
  <text x="584" y="210" text-anchor="middle" font-size="11" fill="var(--ink)">Construction</text>
  <text x="584" y="226" text-anchor="middle" font-size="11" fill="var(--muted)">编码构建</text>
  <rect x="640" y="190" width="88" height="46" rx="6" fill="var(--surface)" stroke="var(--line)"/>
  <text x="684" y="210" text-anchor="middle" font-size="11" fill="var(--ink)">Int. &amp; Tests</text>
  <text x="684" y="226" text-anchor="middle" font-size="11" fill="var(--muted)">集成与测试</text>
  <rect x="740" y="190" width="76" height="46" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="778" y="210" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ink)">Delivery</text>
  <text x="778" y="226" text-anchor="middle" font-size="11" fill="var(--muted)">产品交付</text>
  <rect x="226" y="248" width="590" height="30" rx="6" fill="var(--surface)" stroke="var(--line)" stroke-dasharray="4 3"/>
  <text x="521" y="267" text-anchor="middle" font-size="11" font-weight="600" fill="var(--muted)">贯穿全程的软件配置与版本控制 Software Configuration（基线、变更与版本追踪）</text>
  <!-- Cross edges -->
  <line x1="154" y1="71" x2="208" y2="71" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-vse)"/>
  <text x="181" y="64" text-anchor="middle" font-size="10" fill="var(--muted)">SOW</text>
  <line x1="90" y1="100" x2="90" y2="194" stroke="var(--muted)" stroke-width="1.3" marker-end="url(#arrow-muted)"/>
  <line x1="154" y1="225" x2="208" y2="115" stroke="var(--muted)" stroke-width="1.3" marker-end="url(#arrow-muted)"/>
  <line x1="438" y1="124" x2="438" y2="150" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-vse)"/>
  <line x1="594" y1="150" x2="594" y2="126" stroke="var(--muted)" stroke-width="1.3" marker-end="url(#arrow-muted)"/>
</svg>
<figcaption>ISO/IEC 29110 Basic Profile（ISO/IEC 29110-5）双过程协同模型：项目管理（PM）与软件实现（SI）的输入输出闭环。</figcaption>
</figure>

<div class="worked-example" markdown="1">
<div class="example-label">精讲案例 1 · ISO/IEC 29110 Basic Profile 需求确认任务 SI.2.4 拆解</div>

在 `ISO/IEC 29110-5` 中，每一个活动都会精细到可执行的“任务-角色-输入-输出”卡片。以需求分析活动中的 **SI.2.4（Validate and obtain approval of the Requirements Specification）** 为例：

1. **参与角色**：客户（`CUS`）与分析员（`AN`）共同参与，拒绝团队闭门造车。
2. **输入工作产品**：`Requirements Specification [verified]`——即分析员团队已完成内部一致性检验、消除了二义性的需求文档。
3. **执行动作**：核查需求规约是否真正满足客户业务需求与约定预期，并专门检视**用户界面可用性（user interface usability）**；所有发现的偏差均记录进《确认结果》（*Validation Results*），反复修正直至获得 `CUS` 正式批准。
4. **输出工作产品**：状态跃迁为 `Requirements Specification [validated]`，连同 `Validation Results` 一起进入配置基线，作为后续架构设计与验收测试的合同依据。

</div>

---

## 3. 特邀讲座导读：工业界与高校 VSE 落地实证分析

Pre Guest Lecture 阅读材料（Laporte, Munoz, Miranda & O'Connor，发表于 *IEEE Software* 2018 年 1–2 月号）汇总了全球百余家 VSE 实施 ISO/IEC 29110 的一手田野数据。其中最有说服力的事实在于：**标准化不仅适用于泰国 350 多家持证机构或墨西哥萨卡特卡斯（Zacatecas）的小型软硬件公司，也同样能和现代敏捷团队无缝融合，并直接量化降低返工率（Rework）。**

| 实证组织 | 团队规模与方法论 | ISO/IEC 29110 适配方式 | 关键工程与经济效果 |
| :--- | :--- | :--- | :--- |
| **秘鲁 IT 初创公司** | 18 人；Scrum + TDD + CI | 将 Basic Profile 适配到敏捷实践，服务秘鲁第二大保险公司（900 小时项目） | 成为秘鲁首家持证 VSE；**返工仅占 18%**；审计费 1,500 美元 + 年审 1,200 美元即撬动大型商业客户 |
| **加拿大两人初创团队** | 仅 2 名开发者；旅行规划 Web 应用 | 直接应用 Basic Profile，总工时约 1,000 小时 | **返工占比压低至 12.6%**，证明两人小队也能达到成熟大厂的返工控制水平 |
| **公共事业大型 IT 部门小队** | 总部门 1,950 人 / 2,100 应用；其中 **11 人小队**做 Web 应用 | 部门已实施 CMMI 2/3 级，小队选用 Basic Profile + Scrum（1,511 小时） | **预防性任务（Prevention）占 8.5%** 工时，最终**返工仅占 9.6%** |
| **大型工程公司电力部门** | 全公司 400 人；95% 以上为中小型项目（其中小型项目 <2 个月、≤4 人，工程预算 5,000–70,000 加元） | 小项目用 **Entry Profile**，中型项目用 **Basic Profile** | 3 年实施与维护成本预计 159,800 加元，**预计净收益 785,500 加元**（约 4.9 倍回报） |
| **加拿大/突尼斯初创 & 动力总成厂商** | 20 人 App 公司 / 14 名嵌入式汽车开发者 | Basic Profile 作为演进踏板 | 分别用作迈向军工 **CMMI Level 2** 与汽车功能安全 **ISO 26262** 的过程基座 |
| **萨卡特卡斯 3–12 人 VSE 群** | 3 人医疗 IT、4 人电控固件、7 人车险比价、12 人门禁系统 | 引入明确角色、工作产品与变更/风险/版本表单 | 显著减少**非预期成本（unforeseen costs）**与工期延误，认证成为同业竞争差异化优势 |

<details class="deep-dive">
<summary>深入解析：为什么 8.5% 的“预防投入”能换回 9.6% 的超低返工率？</summary>

1. **错误传播放大定律**：在没有 SOW（工作说明书）边界与 `SI.2.4` 客户签字确认的情况下，需求理解偏差会在架构、编码与集成阶段不断被放大；到了上线后才发现界面可用性或核心业务规则出错，往往需要推翻重做。
2. **轻量级过程资产的杠杆效应**：上述公共事业 11 人 Scrum 团队并没有把时间浪费在写冗长官样文章上，而是把约 **8.5%** 的工时精准投入需求确认、版本配置控制与测试文档，结果把原本在中小团队常见的高额返工压缩到了 **9.6%**——几乎每投入 1 小时的前期预防，都直接省下了数小时的后期救火。
3. **全球教育联动**：由于 `ISO/IEC 29110` 的管理与工程指南免费公开并已有多种语言译本，目前全球已有超过 **18 个国家**在高校软件质量保证（SQA）、过程改进或 Capstone 毕业设计课程中直接引入该标准。

</details>

---

## 4. LUT 学习日记（Learning Diary）学术写作规范与实操

进入期末阶段，学习日记（Learning Diary）不仅是一份作业（本学期资料注明截止日期为 **9 December 2025**，务必按时提交），更是检验学生能否把课程内容转化为工程判断力的核心工具。LUT 提供的《How to write a learning diary》指南明确给出以下硬性标准与高分原则：

- **篇幅与排版规范**：每讲撰写**约 1 页或约 450 词（about 450 words）**，正文使用 **12 号字体（font size 12）、1.5 倍行距（line spacing 1.5）**；全篇日记末尾还需附加一段 **1/4 页的全课总结（course conclusion）**，概括整门课对你的意义并提供课程反馈。
- **核心定位（Analysis > Summary）**：学习日记是**反思工具（tool of reflection）**，目标是对讲座进行**概括、分析与评论**。教师**不希望**看到把 PPT 或讲义重抄一遍的“纯摘要”，而希望看到**你自己的声音（own voice）**、课程引发的思路延伸（trains of thought），以及你对教师如何传达观点的观察。
- **文体与时间管理**：可按时间顺序写日记体，也可采用**议论文体（essay form）**——散文议论文体往往更能体现知识组织与分析能力（但仍必须立足课堂笔记并包含讲义核心内容）。最佳策略是**课后尽快写下简短思考草稿**，切忌拖到几个月后遗忘课堂语境；补充学术文献非强制要求，如引用需注明出处。
- **三大必答反思主轴**：
  1. **认知增量**：我学到了什么新东西？哪些观点改变了我原有的软件工程认知，为什么？
  2. **困惑与冲突**：有哪些内容我没听懂，或者与我直觉相反？卡点与分歧究竟在哪里？
  3. **工程迁移**：这些内容对我作为未来软件工程师（software engineer）的实际开发有什么相关性？我该如何把它们落地到项目实践中？

<div class="worked-example" markdown="1">
<div class="example-label">精讲案例 2 · 把“流水账摘要”改写为高分反思型学习日记</div>

**反面示范（仅复述讲义要点，缺乏个人声音）**：
> In Lecture 14, we learned about ISO/IEC 25000 SQuaRE and ISO/IEC 29110. SQuaRE has six divisions from 2500n to 25050–25099. ISO/IEC 29110 is for Very Small Entities up to 25 people and has four profiles: Entry, Basic, Intermediate, and Advanced. In the Peruvian company, rework was 18 percent.

**正面改写（立足讲义 + 质疑反思 + 项目迁移，英文示范片段约 125 词）**：
> Before reading Laporte et al. (2018), I assumed ISO standards belonged exclusively to bureaucratic waterfall teams. Discovering that an 11-person Scrum team achieved 9.6% rework by allocating just 8.5% of project effort to prevention under ISO/IEC 29110 overturned that assumption. What still puzzles me is how to map ISO/IEC 2502n's mathematical quality metrics onto small coursework projects without over-engineering test harnesses. Reflecting on our own group project, we skipped formal requirement validation like task SI.2.4, which forced us to rewrite two UI screens after peer review. Adopting a lightweight Validation Results checklist and versioned configuration baseline next time is a concrete habit I will carry into my work as a software engineer.

这段改写只用寥寥几句就同时击中了讲义事实（`29110`、`9.6%` 返工、`8.5%` 预防、`2502n`、`SI.2.4`）、**认知反转**、**真实困惑**以及**课程项目迁移**四项评分锚点；在正式提交时将其按 12 号字、1.5 倍行距扩充至每讲约 450 词，并在文末附上 1/4 页全课总结即可。

</div>
