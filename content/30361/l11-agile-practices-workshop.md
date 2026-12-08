---
id: 30361/l11-agile-practices-workshop
course_id: '30361'
slug: l11-agile-practices-workshop
chapter: 第 4 章 实践、案例与课程项目
order: 11
archetype: stem
quality: migrated
title: 第 11 讲 · 习题课：Scrum、冲刺、探针与规划扑克的实践
subtitle: 'Agile Practices in Action: Scrum, Sprints, Spikes, Poker and CI'
tldr: 前几讲把敏捷讲成了「模型与原则」，这一讲把它落成「每天怎么过、每个冲刺怎么开、估算怎么做、集成分支怎么管」
prerequisites:
- 已掌握「软件工程基础」前面章节核心内容
outcomes:
- 描述一个冲刺从计划到回顾的完整仪式链，并说清每个仪式的产出
- 用 burn-down chart 与 velocity 判断团队进展，并解释故事点为何是相对度量
- 设计并主持一轮规划扑克，说明「同时亮牌」与「讨论离群值」的作用
- 对比 Scrum 与 Kanban 的适用条件，说明 WIP 限制与吞吐量的含义
- 画出并解释一条 CI 流水线（从代码提交到测试报告的每一步）
exam_points:
- tier: must
  title: 冲刺仪式链、燃尽图读法、故事点与 velocity 的性质、规划扑克规则、spike 的用
  detail: 冲刺仪式链、燃尽图读法、故事点与 velocity 的性质、规划扑克规则、spike 的用途、Scrum 与 Kanban 的差别、CI 定义（Fowler 原句）与事件链、皮下测试与技术测试债。
- tier: warn
  title: 易错 1
  detail: 把故事点当工时。故事点是相对度量，跨团队不可比。
- tier: warn
  title: 易错 2
  detail: 把每日站会当汇报会。它是团队自我协调的机制，管理者旁听但不决策。
- tier: warn
  title: 易错 3
  detail: 认为 CI 就是「有个构建服务器」。CI 的核心是「频繁集成 + 每次集成都由含测试的自动化构建验证」。
- tier: warn
  title: 易错 4
  detail: 把 Kanban 当成「没有节奏的 Scrum」。Kanban 用 WIP 限制与流动度量替代时间盒与 velocity。
- tier: warn
  title: 进阶
  detail: 能用 Telerik 的「流程 + 结构 + 空间 + 人力政策」四件套论证「敏捷是组织设计」，并用 Pearson 的 QA 角色危机说明「只改流程不改角色定义会导致回退」，是本讲最高阶的答法。
practice:
- id: q1
  prompt: 写出一个冲刺的五个仪式及各自产出。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 冲刺计划（冲刺目标与冲刺待办）；每日站会（当天计划与障碍）；开发与集成（可工作增量）；冲刺评审（干系人反馈与待办调整）；回顾（改进项）。
- id: q2
  prompt: 燃尽图长期高于理想线说明什么？出现阶跃式下降又说明什么？
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 长期高于理想线 = 进度落后于计划（可能估算偏低或障碍未清除）。阶跃式下降 = 任务被批量完成而非持续流动，常见于任务拆分过大、集成不及时、或「冲刺末突击」。
- id: q3
  prompt: 规划扑克为什么要同时亮牌？为什么要先请估值最高的人发言？
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 同时亮牌保证估算独立，避免第一个人说出来后形成锚定；先请最高值发言是为了把「别人没看到的风险」先摆上桌，避免团队被低值锚定。
- id: q4
  prompt: 什么情况下应该做 spike？spike 的产出是什么，不应是什么？
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 存在技术不确定性、且直接排期可能导致冲刺承诺失败时应做 spike。产出是知识（可行/不可行、方案建议、估算范围、风险清单），不应是生产级功能。
- id: q5
  prompt: Scrum 与 Kanban 在「限制什么」上的根本差别是什么？
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: Scrum 限制「一个时间盒内承诺多少」（时间盒 + 冲刺范围）；Kanban 限制「每一步的在制品数量」（WIP limit），不设时间盒，按吞吐与周期时间度量。
- id: q6
  prompt: 写出 CI 事件链的八个步骤，并说明「快速失败」如何体现。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 检测变更 → 取源码 → 编译/静态检查 → 单元测试 → 部署测试环境 → 验收测试 → 发布制品 → 通知与报告。「快速失败」体现在：任何阶段失败立即停止，且最便宜最快的检查排在最前。
glossary:
- en: daily scrum
  zh: 每日站会
  note: A short stand-up meeting, about 15 minutes, to share progress, plans and obstacles.
- en: sprint backlog
  zh: 冲刺待办列表
  note: The features selected from the product backlog for one sprint.
- en: burn-down chart
  zh: 燃尽图
  note: Shows work remaining in a sprint, updated daily in the team area.
- en: spike
  zh: 探针
  note: A basic prototype built to learn about a feature and how to develop it.
- en: planning poker
  zh: 规划扑克
  note: Estimators choose cards face down and reveal simultaneously, then discuss outliers.
- en: story point
  zh: 故事点
  note: A relative measure of effort used to size user stories.
- en: velocity
  zh: 速率
  note: Story points completed per sprint; an estimate, not a commitment.
- en: feature-driven development
  zh: 特性驱动开发
  note: Incremental development organised around features chosen to give the client extra functionality.
- en: Kanban
  zh: 看板
  note: A pull system with work-in-progress limits and no timebox; uses throughput.
- en: WIP limit
  zh: 在制品限制
  note: A cap on items in progress at a step, used to expose and relieve bottlenecks.
- en: continuous integration
  zh: 持续集成
  note: Integrating at least daily, with every integration verified by an automated build including tests.
- en: technical testing debt
  zh: 技术测试债
  note: Accumulated manual regression tests the team has no time to run.
- en: subcutaneous test
  zh: 皮下测试
  note: Acceptance tests automated through the application API with an xUnit framework rather than the GUI.
- en: flash-cut
  zh: 闪切
  note: Immediate, complete switch from one methodology to another.
- en: context switching
  zh: 上下文切换
  note: Moving between features within an iteration, which reduces velocity.
- en: just-enough acceptance test
  zh: 刚好够的验收测试
  note: Acceptance tests defined by the customer to confirm a story is complete and functional.
sources:
- file: 10_Week 4/2_Exercise Sessions/data/Scrums, Sprints, Spikes and Poker.pdf
  pages: p1
  note: Telerik 背景、每日 scrum 与 scrum board、敏捷管理哲学
- file: 10_Week 4/2_Exercise Sessions/data/Scrums, Sprints, Spikes and Poker.pdf
  pages: p2–p6
  note: 保加利亚软件业、Telerik 历史与规模、工作环境、产品与技术、敏捷方法的价值与批评
- file: 10_Week 4/2_Exercise Sessions/data/Scrums, Sprints, Spikes and Poker.pdf
  pages: p7–p10
  note: 团队规模与角色、七项具体实践（scrum、结对、重构、设计模式、TDD、FDD 与规划扑克、冲刺与探针）、客户支持、发布节奏、人力资本
- file: 10_Week 4/2_Exercise Sessions/data/Scrums, Sprints, Spikes and Poker.pdf
  pages: p11–p15
  note: 奖项、Telerik 价值观、招聘文案（组织文化证据）
- file: 11_Week 5/2_Exercise Sessions/data_Pearsons Successmaker.pdf
  pages: p1–p8
  note: SuccessMaker 背景、瀑布失败机制、闪切与三段培训、团队重组、QA 角色危机、管理者越位、velocity 下降、成果与遗留问题、上下文切换、Scrum 与 Kanban
- file: 11_Week 5/2_Exercise Sessions/data_Pearsons Successmaker.pdf
  pages: p9–p13
  note: 瀑布小结、敏捷十二原则与 Scrum 概述、Kanban 的定义与度量
- file: Enabling Agile Testing Through Continuous Integration.pdf
  pages: p1–p3
  note: 测试人员转型、技术测试债、七项敏捷测试实践、问题诊断、CI 定义与事件链、实现布局与工具
- file: （跳过）10_Week 4/2 与 11_Week 5/2 的 Exercise Sessions 页面
  pages: 全篇
  note: Telerik 与 Pearson 两份案例讨论说明页，讨论题已并入 11.3–11.7
- file: （拓展）
  pages: —
  note: Kanban 源自丰田生产系统与精益制造的「拉动」与 muda 概念，属背景拓展
- file: Enabling Agile Testing Through Continuous Integration.pdf
  pages: p4–p6
  note: Fowler 十项实践前后对比、七项实践验收、复盘经验（并行测试、皮下测试、痛苦驼峰）
---

### 11.1 为什么要有这一讲

敏捷宣言与 Scrum 术语都很容易背，但真实团队卡住的往往不是定义，而是细节：每日站会开成汇报会、冲刺计划会开成讨价还价、估算变成拍脑袋、集成变成每两周一次的痛苦合并。这一讲用三个真实组织把这些细节摊开。

三个案例的分工：**Telerik** 展示「敏捷作为组织设计」——物理空间、团队结构、人力资本政策如何支撑敏捷；**Pearson** 展示「转型」——瀑布的具体失败、闪切的执行、以及 Scrum 与 Kanban 的选择；**CI 经验报告** 展示「工程实践」——测试如何通过持续集成嵌入开发循环。

### 11.2 一个冲刺的完整仪式链

| 仪式 | 英文 | 参与者 | 产出 |
| --- | --- | --- | --- |
| 冲刺计划 | sprint planning | 产品负责人 + 团队 | 冲刺目标、冲刺待办列表（sprint backlog）、任务拆分 |
| 每日站会 | daily scrum | 团队（ScrumMaster 主持，管理者可旁听但不得替团队决策） | 当天计划、障碍清单 |
| 开发与集成 | development & integration | 团队 | 可工作的增量、通过测试的构建 |
| 冲刺评审 | sprint review | 团队 + 干系人 | 对增量的反馈、待办列表调整 |
| 回顾 | retrospective | 团队 | 改进项（下个冲刺执行） |

Telerik 的每日站会只有约 **15 分钟**：成员报告昨天的开发、当前目标与遇到的问题；站会旁边是「scrum board」（任务板）。Pearson 的案例补充了一个关键细节：**站会时所有人站着**，目的是让人简洁、把会议控制在 15 分钟内；并且「除团队成员外，任何人不得参与团队层面的决策」——管理者可以旁听，但不能替团队决定当天怎么做。

> **易错**：把每日站会开成「向经理汇报进度」。站会的目的是团队自我协调：谁需要帮助、今天怎么分工、什么阻碍了进展。一旦变成汇报，团队就会开始「表演忙碌」，障碍也不会被暴露。

### 11.3 冲刺、待办列表与燃尽图

Telerik 的项目通常以 **1–2 周**为一个冲刺；从产品待办列表（product backlog）中选入某冲刺的软件特性称为**冲刺待办列表**（sprint backlog）。冲刺的配套工具是**燃尽图**（burn-down chart）：描绘该冲刺中「还剩多少工作要完成」，张贴在团队工作区，**每天更新**。开发以迭代方式持续，直到产品功能完整。

燃尽图的读法：横轴是时间（天），纵轴是剩余工作量（故事点或任务数）；理想线是从左上到右下的直线；实际线若长期高于理想线，说明进度落后；若出现「阶跃式下降」，说明任务被批量完成而不是持续流动——后者常是任务拆分过大或集成不及时的信号。

Pearson 案例给出另一种度量：**velocity** 由「把每个用户故事折算成标准的工作量单位（story points），再统计每个冲刺完成了多少点」得到。课件特别指出，velocity 的作用是帮助团队估计「一个冲刺能覆盖多少」，并作为衡量绩效改进的基准。

> **必考**：故事点是相对度量，不是工时；velocity 是估计，不是承诺。把两者混用会导致「点 = 人日」的隐性换算，最终退化为工时估算。

### 11.4 探针与规划扑克

**探针（spike）**：若开发者对某个特性没有把握，可以先实现一个**基础原型**（basic prototype），以便更多地了解该特性以及它应如何被正确开发。探针的本质是「用最小成本买信息」，其产出通常是知识而非可交付功能；因此它应当有时间盒（例如 1–3 天），结束时必须给出结论：可行/不可行、预估范围、风险清单。

**规划扑克（planning poker）** 是 Telerik 的估算方式，也是 Jørgensen 综述推荐的「保证独立性的结构化群体过程」。Telerik 的做法：决定下一阶段要做的特性后，请每位开发者估算所需时间；用一套写有不同天数的特制扑克牌；每人选一张**面朝下**放在桌上；所有人选完后**同时翻开**；开发者讨论各自的估算并解释选择，尤其是估值最低与最高的人；过程重复若干轮，理想情况下估算收敛。其哲学是「让开发者以合理的方式达成共识」。

为什么这些细节重要：同时亮牌保证**独立性**（避免锚定）；讨论离群值是把「隐性假设」变成「共享知识」；多轮收敛避免「取平均」掩盖分歧。Jørgensen 指出，独立估算的平均值通常比多数单个估算更准，而群体过程还能因知识共享而增值。

### 11.5 Telerik：把敏捷做成组织设计

背景：Telerik 2002 年由四位大学毕业生在索菲亚创立，做 Microsoft .NET 的 UI 控件；2011 年已是全球领先的 .NET UI 控件供应商，400 多名员工、9 个地点、3 个大洲；2012 年控件产品线超过 160 个产品，10 万多家组织在 94 个国家使用。2006 年起全面采用敏捷开发。

组织设计的关键特征：

| 维度 | 做法 | 作用 |
| --- | --- | --- |
| 团队结构 | 每队 7–10 人，混合分析、设计、编程专长；每队有 team leader（通常是资深技术员工）与独立的 unit manager（履行项目经理职能，保证进度并负责跨团队沟通） | 团队对「开发、交付、支持自己的产品」负全责，产生 ownership；unit manager 承担对外协调，让技术 leader 专注团队 |
| 物理空间 | 开放式办公、簇状工作区、专门的团队协作与晨会区域；无高管独立办公室；两位联席 CEO 在不同团队区域办公并每 6–9 个月轮换 | 缩短沟通路径，管理者「在前线」获得信息 |
| 自主权 | 团队被赋予高度自主与决策权 | 与「人重于过程」原则一致 |
| 人力资本 | 只招有学位、英语流利、具备相关技能者；招聘广告甚至写入「Alpha Geek behavior」；入职配 coach（领域专家）、mentor（资深员工）与 team leader；离职率 5%，行业平均接近 75% | 高技能 + 低流动是敏捷能运转的前提 |
| 发布节奏 | 多数产品线每年 3 个发布日（前三季度各一次），具体日期由高管与 team leader 根据工作量、节假日确定 | 给客户可预期的节奏，同时保留调整空间 |

团队使用的具体实践：每日 scrum；结对编程（一人写、一人评论建议，提升生产率并减少错误）；重构（持续改善设计以提升可读性、可维护性、可扩展性）；设计模式（复用经过验证的设计，加快开发并获得健壮设计）；测试驱动开发（每几行代码就被充分测试）；特性驱动开发（FDD，按特性增量迭代，用规划扑克估算）；冲刺与探针；以客户为导向的支持（电话、邮件、博客、问卷、投票、支持反馈）；短周期（产品 3–9 个月，团队同时负责修错、扩展功能与客户支持）。

课件给出一组很有用的经验数字：CEO 估计「约 6 个月让一个团队达到生产力阶段，12 个月让产品上市，18 个月让产品获得 traction」；公司只做项目计划，不做更长期的业务战略。

案例末尾的张力：公司快速扩张（新增澳大利亚办公室），创始人担心「作为成功关键的文化与团队过程能否在地理扩张中被复制」。这正好对应第 2 讲的 scaling out 问题：敏捷的成功很大程度来自「大家在一起」，一旦分布式，非正式沟通的优势会消失。

> **分析角度**：回答「敏捷是软件设计工具还是组织设计工具」时，最有力的论证是 Telerik：它同时改了流程（scrum、TDD、结对）、结构（7–10 人全职能团队、team leader + unit manager）、空间（开放簇状、无高管办公室）与人力政策（招聘、导师、低流动）。四者缺一，敏捷就退化为「每天开个站会」。

### 11.6 Pearson：一次闪切与它的成长阵痛

背景：Pearson 数字学习部门的 SuccessMaker 是帮助中小学生学数学与阅读的软件；2005 年开始一次重大升级（从客户端-服务器转向互联网交付，并全面重做教学内容），投入约 3000 万美元；但上线 6–8 个月后市场接受度差，早期采用者抱怨「不满足任何需求」。

瀑布失败的具体机制（案例列得很清楚）：

- **开发团队驱动一切决策**，而非产品管理；开发与客户之间几乎没有直接沟通，导致许多「用心良苦」的功能完全偏离需求；
- **需求在周期开始时被正式文档冻结**，而大部分软件在印度离岸开发，美印团队间误解常见；受合同约束，开发中期修改功能要么昂贵要么不可能；
- **多年路线图承诺**：功能被单独预算并写进业务单元战略计划，任何变更都被视为负面的「scope creep」（范围蔓延）；这使内部规划容易，却几乎不投入精力去确认「承诺的功能是否真的满足客户需要」。

转型的执行（闪切 flash-cut）：周五还在瀑布，周一就 100% 敏捷；时机选在第二版发布到制造（刻盘）之后；部分成员因不适应而离职。课件强调这「既是流程变革，也是文化变革」。

培训分三阶段（这个结构很适合答题）：① 讲清敏捷方法的**底层理由**，确保所有人理解核心原则；② 讲**如何在敏捷框架内工作**，讨论具体工作实践；③ 聚焦 SuccessMaker 团队，请成员说出「为什么敏捷在我们这里行不通」，主动回应这些担忧——教练指出，若不主动处理，残留的疑虑会在数周甚至数月后以行为形式表现出来。

组织与角色的调整：先把离岸开发全部转回内部（在亚利桑那招聘开发者），因为敏捷要求几乎每日的紧密协作；开发与 QA 原本是两个独立自治团队，转为**合并**并互相交叉培训；产品管理从「被动救火」变为**驱动**开发与特性优先级；每个团队设 scrum master 帮助移除障碍；开发团队按 Release 3 拆成四个组（两个 Java 组、一个报表与课程逻辑组、一个 Flash 动画组）。

成长阵痛（案例的核心冲突）：

- **QA 的角色危机**：过去 QA 不接触开发，只等代码完成，按独立于详细需求文档的测试用例检查，发现缺陷只负责「报回去」；新模式下没有需求文档，整个团队（开发 + QA）共同对「冲刺结束时交付可工作代码」负责，职责边界模糊，QA 感到「缺少问责与可追踪性」，并试图把瀑布做法带回来；
- **管理者的越位**：scrum 允许管理者参加每日站会，但规定「除团队成员外，任何人不得参与团队层面的决策」；案例中管理者越来越多地介入任务管理，产品副总不得不反复提醒「团队要自我管理日常计划」；
- **velocity 下降**：Release 3 的前几个冲刺 velocity 显著下降；副总认为这与团队「回归瀑布习惯」同时发生，并非巧合；关键开发者因此建议从 Scrum 改为 Kanban。

转型的量化结果（可作为「敏捷收益」的论据）：代码库减半，功能数增加最多 75%，新功能受客户好评；开发团队规模缩小至少三分之一（主要通过取消离岸团队）。

仍存在的问题：只有软件开发团队转了敏捷，内容团队等仍用瀑布；端到端集成测试与测试完全自动化仍是「进行中」，需要时仍会退化为「迷你瀑布」；产品负责人能准确规划「每个开发团队两个冲刺」，希望随着成熟度提高规划到三到四个迭代，但这要求 velocity 更稳定、迭代目标更可预测；团队对「自己的 velocity 是多少」理解不一致，难以向客户承诺发布；**上下文切换**（context switching）——同一迭代内从一个特性切到另一个特性，导致反复熟悉系统构件、velocity 下降，需要建立「特性与系统构件的映射」；维护发布仍不顺畅。

### 11.7 Scrum 还是 Kanban

案例把两种方法的差别讲得很清楚：

| 维度 | Scrum | Kanban |
| --- | --- | --- |
| 节奏 | 时间盒（timebox）：固定长度冲刺，每冲刺交付一批 | 无时间盒：持续流动，按需拉取 |
| 限制对象 | 限制「一个冲刺内承诺多少」 | 限制「每一步在制品数量」（WIP limit） |
| 核心度量 | velocity（每冲刺完成的故事点） | throughput（单位时间完成的特性数）与周期时间 |
| 承诺时点 | 冲刺计划时承诺冲刺内容 | 把承诺推迟到特性真正进入开发时 |
| 看板 | 任务板（scrum board） | Kanban 板：可视化工作流与队列 |
| 来源 | 敏捷软件开发 | 精益制造 / 丰田生产系统（TPS），JIT 的「拉动」系统 |

Kanban 的原始含义：日语「看板」即「signboard」；下游工序需要更多部件时，通过看板卡向上游「拉取」，因此是**拉动系统**（pull system）；除卡片外，Kanban 还包括对生产流的分析与优化，通过限制系统与各工序的**在制品**来减少浪费（muda，無駄），提升整体吞吐。软件 Kanban 把这些原则用于「用户故事创建 → 开发 → 测试 → 部署」等步骤，用每步的 WIP 限制来优化整体流程，并聚焦系统瓶颈。

决策建议（答题框架）：若团队的问题是「承诺不准、节奏不稳」，Scrum 的时间盒与 velocity 更有帮助；若问题是「某一步骤长期堵塞（如测试排队）、需求到达不均匀、维护与插单频繁」，Kanban 的 WIP 限制与流动度量更合适。案例中的团队 velocity 下降伴随「回归瀑布习惯」，此时换方法可能只是换症状，真正要解决的是 QA 角色与自管理；这也是副总「想守住自己熟悉的方法」的合理之处，但他需要以数据（周期时间、在制品、缺陷逃逸率）而不是偏好来做决定。

### 11.8 持续集成：让测试进入开发循环

CI 经验报告的作者是一位做了八年瀑布测试的测试人员，2007 年转入敏捷团队。他最初两个冲刺仍用传统测试方法（测试计划、澄清需求、写用例、用例评审），结果每个迭代都时间不够、覆盖不足；「技术测试债」（technical testing debt）以「每个冲刺末要跑的手工回归测试」的形式累积，而 team 根本没时间跑。

他总结出七项必须落地的敏捷测试实践：

1. 定义并执行「刚好够」的验收测试（just-enough acceptance tests），让客户为团队定义外部质量，并让所有人相信故事在冲刺末是完整可用的；
2. 尽可能自动化接近 100% 的验收测试，防止手工回归集不断膨胀形成技术测试债；
3. 用 xUnit 框架 + 应用 API 做「皮下测试」（subcutaneous test），比 GUI 自动化更少脆弱、更易开发与维护回归套件；
4. 每次构建（至少每天）运行回归套件中的全部验收测试，快速反馈「既有功能是否被新代码破坏」；
5. 冲刺内为所有新代码开发单元测试，提升内部质量，并使「刚好够」的验收测试成为可能；
6. 每次构建运行全部单元测试，快速反馈单元级回归；
7. 每天多次构建，使最新代码与变更在整个工作日都被测试与演练，也让开发者更频繁集成、更快发现集成问题。

他们的问题：没有任何自动化框架；构建过程需要三次才能无错通过；没有单元与功能测试自动化。

解决方案是 CI。课件引用 Martin Fowler 的定义：

“a software development practice where members of a team integrate their work frequently, usually each person integrates at least daily – leading to multiple integrations per day. Each integration is verified by an automated build (including test) to detect integration errors as quickly as possible.”（团队成员频繁集成各自的工作，通常每人至少每天集成一次，从而每天有多次集成；每次集成都由自动化构建（含测试）验证，以尽快发现集成错误。）

CI 的典型事件链（这是「画流水线」题的標準答案骨架）：检测仓库变更 → 取最新源码 → 编译（解释型语言则做 lint 等检查）→ 编译失败即停止 → 运行单元测试 → 失败即停止 → 部署到测试环境 → 运行自动化验收测试 → 失败即停止 → 发布构建到公共位置 → 通知团队并生成报告（跑了哪些测试、多少、构建号、结果链接）。

该团队的具体实现（可作为「落地细节」的例证）：两台物理机 + 两台虚拟机，一台物理机托管构建虚拟机、另一台托管测试虚拟机；工具包括 Automated Build Studio（构建与 CI）、STAF（跨机远程命令）、Visual Studio 2008（编译）、Surround（源码仓库）、VBScript（重置测试虚拟机）、三个 C# 辅助程序（Test Distributor / Test Runner / Test Results Processor）、NUnit（单元与验收测试框架）。

用 Fowler 的十项实践做前后对比，可以看到 CI 的成熟度模型：单一源码仓库；自动化构建；构建自测试；每人每天提交；每次提交都在集成机上构建主干；保持构建快速（他们的构建 10–15 分钟，并指出「重构要尽早做」）；在类生产环境的克隆中测试（用干净的虚拟机测试客户端）；让任何人容易获得最新可执行版本（统一构建输出位置 + 构建邮件附链接）；让所有人看到发生了什么（Web 界面 + 邮件状态）；自动化部署。

作者的三条复盘经验值得记住：① 让测试与开发**并行**，打破了测试与开发之间传统的割裂关系；② 「自动化接近 100% 验收测试」听起来可怕，但「皮下测试 + xUnit」让它变得可行，代价是测试人员要写更多代码、学习产品 API；③ 说服开发者「自动化测试是好主意」不难，难的是让他们愿意经历搭建 CI 的「痛苦驼峰」——在小团队里没有「额外时间」，作者只能用午休、晚上与周末做概念验证，等构建能自动触发、测试虚拟机自动启动后，开发者才被吸引并同意把剩余任务排进冲刺待办。

## 典型例题与解析

<div class="worked-example" markdown="1">
<div class="example-label">例 1 主持一轮规划扑克</div>

情境：团队 5 人估算故事「学生可在 App 上查看本学期课表并导出为日历文件」。前三位分别出 3、5、8，第四位出 21。请写出你的主持步骤，并分析 21 可能反映什么。

**步骤：**① 让产品负责人读完故事与验收标准（含支持的日历格式、时区处理、课表数据来源），团队提问；② 五人同时亮牌；③ 请出 21 的人先说明理由（通常是他看到了别人没看到的复杂性）；④ 再请出 3 的人说明其假设（可能假设课表数据已有现成 API）；⑤ 澄清后重投；⑥ 若仍分歧，取共识或拆小故事；⑦ 记录估算与关键假设。

**21 可能反映：**课表数据分散在三个系统且无统一 API；需要处理跨时区与夏令时；日历格式（ICS）的重复规则复杂；权限与隐私（谁能看谁的课表）。这些恰恰是「出低值者看不到的风险」。

**要点：**先请高值者发言是刻意的——它把风险摆到桌面上，避免团队被低值锚定。这与 Jørgensen 的「避免锚定」建议一致。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 2 spike 还是直接排期</div>

情境：团队要在冲刺中实现「离线模式下提交表单，恢复网络后自动同步」。无人做过离线冲突合并。请判断是否应该做 spike，并给出 spike 的验收标准。

**判断：**应当做 spike。理由：存在**技术不确定性**（冲突合并策略、本地存储容量、同步顺序），若直接排进冲刺，很可能到冲刺末才发现方案不可行，导致承诺失败。探针的作用正是「用最小成本买信息」。

**spike 设计：**时间盒 2 天；目标只验证一件事——「两人同时离线修改同一条记录，恢复后能否以可接受的方式合并」；产出是「可行/不可行 + 推荐策略 + 预估范围 + 风险清单」，**不要求生产级代码**。

**验收标准：**① 有一个可运行的演示（两个客户端、一个服务端）；② 记录三种冲突场景的结果；③ 给出对正式故事的估算（例如 8 点还是 13 点）；④ 明确未解决的风险（如大数据量下的存储上限）。

**常见错误：**把 spike 做成「半个正式实现」并直接上线——探针代码通常缺少错误处理、测试与性能考量。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 3 设计一条 CI 流水线</div>

情境：某团队做 Java Web 应用，仓库用 Git，测试用 JUnit，部署到 Kubernetes。要求「每次提交 15 分钟内给出反馈」。请设计流水线阶段与失败策略。

**流水线：**

| 阶段 | 动作 | 时长目标 | 失败策略 |
| --- | --- | --- | --- |
| 触发 | 监听 main 与 PR 分支的 push | 即时 | — |
| 构建 | 拉取源码、编译、静态检查（lint/格式） | ≤ 3 min | 失败即停止并通知提交者 |
| 单元测试 | 运行全部单元测试（并行分片） | ≤ 5 min | 失败即停止；标记该提交不可合并 |
| 打包 | 生成制品并打版本号/提交哈希 | ≤ 1 min | 失败即停止 |
| 部署到测试环境 | 用干净环境部署（等价于生产镜像） | ≤ 2 min | 失败即停止并回滚环境 |
| 验收测试 | API 级（皮下）验收测试 + 少量端到端 | ≤ 4 min | 失败即停止；保留日志与截图 |
| 发布与通知 | 制品归档到公共位置；邮件/IM 通知结果与链接 | 即时 | — |

**关键设计判断：**① 快速失败——把最便宜、最快的检查放前面；② 环境洁净——每次用干净容器/虚拟机，避免「上次残留」造成的假通过；③ 测试分层——大量皮下测试 + 少量端到端，兼顾速度与信心；④ 保持构建快（案例中 10–15 分钟，并指出「重构要尽早做」）；⑤ 失败必须阻断合并（never break the build）。

**与课件对应：**这条流水线正是 Fowler 十项实践中「自动化构建、构建自测试、每次提交构建主干、保持构建快、在类生产环境克隆中测试、自动化部署、让所有人看到」的组合。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 4 Scrum 还是 Kanban</div>

情境：某运维团队负责 20 个内部系统，工作内容是「修故障 + 小改动 + 临时请求」，每天插入的新请求平均 6 个，测试环节经常排队 3 天。团队试过两周冲刺，但冲刺目标几乎每次都被插单打断。请给出建议与度量方案。

**分析：**症状匹配 Kanban 的适用条件：需求到达不均匀、插单频繁、某一环节（测试）长期堵塞。Scrum 的时间盒与冲刺承诺在这种环境下会不断被破坏，团队挫败感强。

**建议：**改用 Kanban：① 可视化工作流（待办 → 开发 → 代码评审 → 测试 → 发布）；② 为每列设 WIP 限制，尤其把「测试」列的 WIP 压到团队能消化的数量，让排队显性化；③ 把承诺推迟到「进入开发」时（Kanban 的这一特性正好适配插单）；④ 设立「 expedite 通道」但限制同时只允许一个紧急项。

**度量：**用 throughput（每周完成项数）与 cycle time（从进入到完成的中位时间）；用累积流量图（cumulative flow diagram）看哪一列在变宽（即瓶颈）；不要用 velocity（那是 Scrum 的度量）。

**何时回 Scrum：**若后续工作转为「有明确版本目标的产品开发」，且插单减少、团队稳定，Scrum 的时间盒与冲刺评审更利于聚焦与干系人对齐。方法可以换，但换方法必须由数据驱动，而不是由「不顺手」驱动。

</div>

## 运行敏捷实践的清单

1. 冲刺计划：只承诺 velocity 能覆盖的范围，并把故事拆到 1–2 天粒度
2. 每日站会：站着、15 分钟、只谈昨天/今天/障碍，管理者不替团队决策
3. 看板/任务板：每列设 WIP 限制，阻塞项标红并当天处理
4. 估算：先澄清验收标准，再用规划扑克同时亮牌，讨论离群值后重投
5. 不确定性高时先开 spike（时间盒 1–3 天），产出结论与估算而非功能
6. 每日多次构建，每次构建跑全部单元测试，合并前跑验收测试
7. 验收测试走 API（皮下测试），尽量自动化，避免手工回归债
8. 冲刺评审请真实干系人看增量，回顾只产出 1–2 个可执行改进项
9. 度量用 velocity（Scrum）或 throughput/cycle time（Kanban），不用来考核个人
