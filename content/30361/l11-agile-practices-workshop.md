---
id: 30361/l11-agile-practices-workshop
course_id: '30361'
slug: l11-agile-practices-workshop
chapter: 第 4 章 实践、案例与课程项目
order: 11
archetype: stem
quality: handcrafted
title: 第 11 讲 · 习题课：Scrum、冲刺、探针与规划扑克的实践
subtitle: 'Agile Practices in Action: Scrum, Sprints, Spikes, Poker and CI'
tldr: 掌握 Scrum 冲刺仪式链、燃尽图与速率、探针与规划扑克，结合 Telerik、Pearson 与 CI 落地工程实践。
prerequisites:
  - SDLC 模型与 XP / Scrum 基础（Lecture 2）
  - 软件项目管理与敏捷规划（Lecture 9）
  - 软件质量与配置管理（Lecture 10）
outcomes:
  - 完整描述一个冲刺的五个核心仪式，界定团队自组织与管理者旁听边界及其产物
  - 解读燃尽图异常波形与速率（Velocity），阐明故事点作为相对度量的工程本质
  - 设计并主持一轮无锚定干扰的规划扑克（Planning Poker）与时间盒探针（Spike）
  - 结合 Telerik 四件套与 Pearson 转型阵痛，对比 Scrum 与 Kanban（WIP 限制/吞吐量）的适用边界
  - 绘制遵循 Martin Fowler 标准的持续集成（CI）事件链，并运用 API 皮下测试清偿技术测试债
exam_points:
  - tier: must
    title: 冲刺五仪式链、燃尽图波形与故事点/速率属性
    detail: 冲刺计划、每日站会（约 15 分钟、全员站立、管理者可旁听但绝不替团队做决策）、开发与集成、冲刺评审、回顾；燃尽图长期高于理想线说明进度落后，阶跃下降表明任务拆分过大或冲刺末突击集成；故事点是相对工作量（跨队不可比），Velocity 是估测而非承诺。
  - tier: must
    title: 规划扑克（Planning Poker）与时间盒探针（Spike）规则
    detail: 规划扑克要求每人独立思考、面朝下选牌并**同时亮牌**，随后先请最高与最低离群值说明隐含风险与假设并重投收敛；Spike 用于对技术不确定特性做低成本基础原型（时间盒 1–3 天），其产出是可行性结论与估算知识，而非生产级代码。
  - tier: must
    title: Scrum 时间盒 vs Kanban 拉动系统与 WIP 限制
    detail: Scrum 以固定冲刺（1–4 周）限定单轮承诺并度量 Velocity；Kanban 源自丰田生产系统（TPS）拉动原则，不设时间盒，通过限制各列在制品数量（WIP Limit）暴露瓶颈并减少浪费（muda），以吞吐量（Throughput）与周期时间（Cycle Time）度量。
  - tier: must
    title: 持续集成（CI）Fowler 定义、八步事件链与皮下测试
    detail: Fowler 定义强调“每人至少每日集成一次，每次集成由含测试的自动化构建验证”；事件链遵循快速失败原则依次执行变更检测、拉源码、编译/检查、单测、干净环境部署、验收测试、发制品与通知；通过 **xUnit + API 皮下测试（Subcutaneous Test）** 自动化接近 100% 验收测试，避免手工回归形成技术测试债。
  - tier: warn
    title: 把每日站会异化为经理进度汇报，或将故事点暗中折算为人日
    detail: 站会是团队内部每日同步与暴露障碍的自组织机制，变为汇报会只会诱导成员“表演忙碌”；故事点一旦强行绑定“1 点 = X 人日”，独立估算优势便被锚定彻底摧毁。
  - tier: warn
    title: 将 Kanban 误解为“没有节奏的 Scrum”或忽略 Pearson QA 角色危机
    detail: Kanban 用严格的 WIP 限流与延迟承诺（进入开发时才承诺）取代时间盒，并不比 Scrum 散漫；Pearson 案例显示只做流程“闪切（Flash-cut）”而不重新界定 QA 共同交付责任、放任管理者介入任务分派，会导致速度暴跌与回退瀑布。
  - tier: warn
    title: 认为部署一台构建服务器就算落地 CI，低估“痛苦驼峰”
    detail: 若缺乏每日多次向主干集成与自动化单元/皮下验收测试，构建机只是定时打包脚本；搭建 CI 初期没有额外工时往往遭遇“痛苦驼峰（Pain Hump）”，需通过测试与开发并行及可见自动化收益推动团队跨过拐点。
practice:
  - id: q1
    prompt: 按时间顺序写出一个 Scrum 冲刺（Sprint）的五个核心仪式及各自关键产出；若燃尽图出现“长期高于理想线”和“长时间走平后突然阶跃下降”两种异常波形，分别揭示了什么工程问题？
    hint: 关注每日站会的“谁可以参加、谁不能决策”红线，并从任务拆解粒度与集成频率诊断阶跃波形。
    answer: 五个仪式及产出：① 冲刺计划（输出冲刺目标与从产品待办挑选的冲刺待办列表）；② 每日站会（全员站立约 15 分钟，输出当日协作计划与障碍清单；管理者可旁听但不得干预团队层面决策）；③ 开发与集成（输出可工作的软件增量与通过测试的构建）；④ 冲刺评审（面向干系人演示增量，输出产品反馈与待办调整）；⑤ 冲刺回顾（输出下一冲刺可执行的过程改进项）。燃尽图诊断：实际线长期高于理想线表明团队产能落后于计划（常因估算偏低或外部阻塞未及时清零）；阶跃式下降说明任务没有持续流动和每日小步关闭，典型根因是用户故事拆分过大、集成滞后或拖到冲刺末突击验收。
  - id: q2
    prompt: 在主持一轮规划扑克（Planning Poker）时，为什么严格要求“所有成员同时亮牌”且“优先请最高估值者发言”？何时必须先开一个探针（Spike），它的合法产出与禁忌产出各是什么？
    hint: 联系 Jørgensen 关于“估算锚定”的结论，区分“用最小成本买信息”与“半成品上线”。
    answer: 规则原理：同时亮牌保证每位开发者基于独立思考估算，防止资深员工先报数字制造“估算锚定”；若出牌分歧悬殊，优先请出最高值者发言，旨在第一时间把多数人忽略的隐藏复杂度、外部依赖或技术风险摆上桌面，避免被低值乐观情绪带偏。Spike 适用条件：当特性存在显著技术未知性、直接排期极可能击穿冲刺承诺时，应先开 1–3 天时间盒探针。其合法产出是**知识与决策依据**（可行/不可行结论、推荐方案、预估范围、风险清单）；禁忌产出是把缺乏异常保护与测试的原型代码直接充当生产级功能上线。
  - id: q3
    prompt: 结合 Telerik 案例的组织实践，论证“敏捷本质上是系统性的组织设计，而不仅是开发流程工具”；同时指出快速扩张下该模式面临的潜在张力。
    hint: 从 Telerik 的流程、团队结构、物理空间与人力资本政策四个维度展开，并联系“分布式办公（Scaling Out）”难点。
    answer: Telerik 的成功并非单靠 Scrum 仪式，而是四维组织设计协同发力：① **流程维度**：落地每日站会、结对编程、重构、设计模式、TDD、FDD 与规划扑克、1–2 周冲刺与探针，维持每年 3 次可预期发布节奏；② **团队结构**：每组 7–10 人跨职能闭环并对自己产品的开发、交付与客户支持负全责，配资深技术 Team Leader 与对外协调的 Unit Manager（免除技术骨干行政干扰）；③ **物理空间**：开放式簇状工作区与专用晨会区，取消高管独立办公室，两位联席 CEO 轮流驻扎不同团队区；④ **人力政策**：严控高技能准入（英语流利、学位与 Geek 文化），入职配 Coach、Mentor 与 Leader，将年离职率压低至 5%（对比行业平均近 75%）。张力在于：当业务扩展到澳大利亚等跨时区新办公室时，依赖面对面非正式交流与同地紧密文化的敏捷底座面临稀释与复制难题。
  - id: q4
    prompt: 在 Pearson SuccessMaker 案例中，原先投入 3000 万美元的瀑布模式为何失灵？在采用“闪切（Flash-cut）”转向敏捷后，团队遭遇了哪三大成长阵痛与遗留隐患？
    hint: 梳理瀑布时期的决策驱动者、离岸冻结与路线图陷阱；转型后注意 QA 责任边界、管理者行为以及特性上下文切换。
    answer: 瀑布失灵三大病根：① 开发团队而非产品管理主导决策且缺乏与客户直接沟通，做出大量偏离需求的功能；② 需求在周期初即文档冻结并外包给印度离岸团队，跨国误解多且受合同约束极难变更；③ 多年路线图预设与预算把一切变更视作“范围蔓延（Scope creep）”。“闪切”转型通过三段培训（讲透底层原则 → 演练框架实操 → 主动收集并化解“为什么在我们这行不通”的质疑）、收回亚利桑那内部团队及合并 Dev/QA 并推进后，虽使代码库减半、功能提升 75%、人数缩减逾 1/3，但暴露三大阵痛与隐患：① **QA 角色危机**：脱离独立详细文档与“只管报 bug”舒适区后，QA 感到缺少问责并试图把瀑布习惯带回；② **管理者越位**：管理者在站会后直接介入任务分派，破坏团队自组织；③ **Velocity 滑坡与上下文切换**：退回瀑布习惯叠加同冲刺内在不同特性间频繁切换，导致开发者反复熟悉模块拉低速率。
  - id: q5
    prompt: 某团队负责 20 个内部运营系统，每天平均涌入 6 个临时故障与小改需求，测试列常年积压 3 天，两周 Scrum 冲刺屡屡被插单冲垮。请论证为何应切换至 Kanban，并设计看板规则与核心度量指标。
    hint: 对比 Scrum（时间盒 + 速率）与 Kanban（WIP 上限 + 延迟承诺 + 吞吐/周期时间）的限流机制。
    answer: 切换理由：需求到达极不均匀、插单密集且局部环节（测试）长期拥堵，固定时间盒与冲刺初承诺在这种流式运维场景下必然反复失守。Kanban 方案设计：① 可视化全价值流列（待办 → 开发 → 评审 → 测试 → 发布）；② 设立严格 **WIP Limit（在制品限制）**，尤其是收紧“测试列”WIP 上限，一旦测试积压达上限立即停止向开发列拉入新卡片，倒逼开发人员协助清测或修阻塞；③ 将承诺时点推迟到卡片真正进入开发列时，为极少数紧急故障单设独立加急通道（限同时仅 1 项）。度量指标：停用 Scrum Velocity，改用**吞吐量（Throughput，每周完成项数）**与**周期时间（Cycle Time，从进开发到上线的中位耗时）**，并通过累积流量图（CFD）监控各列带宽变化识别真实瓶颈。
  - id: q6
    prompt: 写出持续集成（CI）的八步标准事件链与 Martin Fowler 核心定义，并说明测试人员如何借助“皮下测试（Subcutaneous Test）”与七项敏捷测试实践摆脱“技术测试债”。
    hint: 注意“快速失败”排序逻辑，并解释 API 层自动化相对于脆弱 GUI 自动化的性价比优势。
    answer: Fowler 核心定义：团队成员频繁集成各自工作（通常每人至少每日一次、全队每日多次），每次集成都必须经过含自动化测试在内的构建验证以尽快捕捉集成错误。八步事件链（贯彻“快速失败”——最快最便宜检查排最前，任一环节报错即阻断）：① 检测仓库变更 → ② 拉取最新源码 → ③ 编译与静态 lint 检查 → ④ 运行全量单元测试 → ⑤ 部署至干净的类生产测试环境 → ⑥ 运行自动化验收测试 → ⑦ 发布构建制品至公共仓 → ⑧ 通知团队并输出详细测试报告。清偿技术测试债（积压到冲刺末跑不完的手工回归）的关键在于落地七项实践中的“**刚好够的验收测试（Just-enough）**”与**皮下测试**：绕开极易因布局微调而报错的 GUI 界面层，直接利用 xUnit 框架调用应用 API 接口实现接近 100% 验收测试自动化，在每次构建（10–15 分钟内）全量跑完单元与回归套件，实现测试与开发并行。
glossary:
  - en: Sprint Ceremonies
    zh: 冲刺五大仪式
    note: 冲刺计划、15 分钟每日站会、开发与集成、冲刺评审与回顾，构成 Scrum 迭代交付节拍。
  - en: Burn-down Chart
    zh: 燃尽图
    note: 每日更新冲刺剩余工作量曲线；长期高于理想线提示落后，阶跃下降揭示大批量集成或拆分过大。
  - en: Story Point & Velocity
    zh: 故事点与速率
    note: 故事点是相对工作量度量，不可直接折算工时；Velocity 是估算未来产能的基准而非承诺。
  - en: Spike
    zh: 探针
    note: 用严格时间盒（如 1–3 天）构造基础原型买取技术知识，产出可行性结论与估算而非生产代码。
  - en: Planning Poker
    zh: 规划扑克
    note: 独立暗选后同时翻牌、先邀最高与最低离群值阐述假设并多轮收敛的结构化群体估算。
  - en: Flash-Cut Transition
    zh: 闪切转型
    note: 选定版本节点后在组织内立即 100% 切换至敏捷模式，需配合三阶段心理与技能培训化解阻力。
  - en: Context Switching
    zh: 上下文切换
    note: 同一迭代内频繁跨越不同特性与系统模块，迫使开发者反复重建脑内模型并显著拉低 Velocity。
  - en: Kanban & WIP Limit
    zh: 看板与在制品限制
    note: 源自丰田拉动系统，不设时间盒，靠限制各阶段在制品上限消除浪费（muda）并暴露瓶颈。
  - en: Throughput & Cycle Time
    zh: 吞吐量与周期时间
    note: Kanban 核心流动指标：单位时间交付特性数及单特性从启动到交付的流逝时长。
  - en: Continuous Integration (CI)
    zh: 持续集成
    note: 成员至少每日集成一次，每次集成由含自动化测试的构建快速验证以尽早捕获集成缺陷。
  - en: Technical Testing Debt
    zh: 技术测试债
    note: 随迭代积累且在冲刺末来不及手工执行完毕的回归测试负债，必须靠测试自动化清偿。
  - en: Subcutaneous Test
    zh: 皮下测试
    note: 使用 xUnit 框架直连应用 API 层自动执行验收测试，绕开脆弱 GUI 层实现高效稳定回归。
  - en: Just-Enough Acceptance Test
    zh: 刚好够的验收测试
    note: 由客户与团队共同界定、刚好足以证实用户故事按预期完整工作的核心验收测试集合。
  - en: Pain Hump
    zh: 自动化痛苦驼峰
    note: 团队在无额外时间预算时搭建首批 CI 与自动化测试环境须跨越的前期投入阻力门槛。
sources:
  - file: 10_Week 4/2_Exercise Sessions/data/Scrums, Sprints, Spikes and Poker.pdf
    pages: p.1–p.15
    note: Telerik 背景、团队结构与空间设计、七项敏捷具体实践、规划扑克与探针、人才政策与文化
  - file: 11_Week 5/2_Exercise Sessions/data_Pearsons Successmaker.pdf
    pages: p.1–p.13
    note: Pearson SuccessMaker 瀑布失灵原因、闪切与三段培训、QA 角色危机、敏捷原则与 Scrum vs Kanban
  - file: Enabling Agile Testing Through Continuous Integration.pdf
    pages: p.1–p.6
    note: 技术测试债、七项敏捷测试实践、Martin Fowler CI 定义与十项成熟度对照、皮下测试与复盘经验
---

敏捷宣言与框架术语极易背诵，但真实研发团队往往在落地细节上卡壳：每日站会开成向上级汇报进度的审讯会、估算变成资深员工先喊价的拍脑袋谈判、集成拖成两周一次的合并灾难。本讲通过 **Telerik（组织设计）**、**Pearson SuccessMaker（转型阵痛）**与**持续集成经验报告（工程测试闭环）**三个一线实证案例，还原敏捷实践每天如何真正运转。

---

## 1. Scrum 冲刺仪式链、度量工具与估算实践

### 1.1 五大冲刺仪式与每日站会红线

一个标准的 Scrum 冲刺（Sprint，通常 1–4 周）依靠五个节拍咬合的仪式维持协作透明度：

| 冲刺仪式 | 核心参与者 | 核心规则与工程产出 |
| :--- | :--- | :--- |
| **冲刺计划（Sprint Planning）** | 产品负责人 + 开发团队 | 从产品待办（Product Backlog）选取特性构成**冲刺待办（Sprint Backlog）**，明确冲刺目标与任务拆分 |
| **每日站会（Daily Scrum）** | 开发团队（ScrumMaster 主持；管理者可旁听） | **全员站立约 15 分钟**，依托任务板（Scrum Board）同步昨日完成、今日计划与阻塞；产出**当日协作计划与障碍清单** |
| **开发与集成（Development）** | 开发团队 | 持续编码、结对与每日多次集成构建；产出**可工作软件增量** |
| **冲刺评审（Sprint Review）** | 团队 + 干系人/客户 | 演示本轮可运行增量，讨论质量表现；产出**干系人反馈与待办优先级重排** |
| **冲刺回顾（Retrospective）** | 开发团队 | 复盘流程卡点与工程效率；产出 **1–2 项下一冲刺落地的具体改进动作** |

> **团队自组织红线**：每日站会必须守住“全员站着简短对齐、除团队成员外任何人不得干预团队层面决策”的边界。一旦管理者把站会当作个人进度汇报会甚至当场指派任务，团队就会立刻转向“表演忙碌”，真实技术障碍将被掩盖。

### 1.2 燃尽图诊断、故事点与速率（Velocity）

Telerik 通常以 **1–2 周**为一个冲刺，并在工作区张贴**每日更新的燃尽图（Burn-down Chart）**直观暴露剩余工作量。图表的横轴为迭代天数，纵轴为剩余工作量（故事点或任务数），理想下降轨迹是一条由左上至右下的斜线：

- **实际线长期高于理想线**：说明当前消耗速率落后于承诺（可能由于初期估算偏乐观、技术复杂度低估或障碍长期未清除）；
- **长时间走平后呈现阶跃式陡降**：揭示任务被大批量滞后完成而非持续流动，常见诱因是用户故事拆分过大、代码集成拖延或团队“冲刺末突击验收”。

Pearson 案例进一步阐明了**速率（Velocity）**与**故事点（Story Points）**的度量逻辑：先将各用户故事折算为相对规模单位（故事点），再统计单个冲刺实际完成的总点数作为估算后续产能的基线。**务必警惕**：故事点是受团队技术栈与默契度影响的**相对度量**，绝不能跨团队对比或直接折算为“人日工时”；而 Velocity 本质是用于预测规划的**历史统计估计值**，绝非管理者强加的绩效考核指标或硬性承诺。

### 1.3 探针（Spike）与规划扑克（Planning Poker）

当团队面临高不确定性的新特性时，盲目将其直接塞进正式冲刺极易导致迭代承诺崩溃。工程上应先启动**探针（Spike）**：用严格限定的短时间盒（如 1–3 天）快速搭建一个**基础原型（Basic Prototype）**，以最低成本“买取技术信息”。探针的合法交付物是**知识结论**（可行/不可行判断、架构推荐、工作量预估区间与风险清单），绝不是缺乏异常保护与测试的“半成品生产代码”。

对于明确要实现的用户故事，Telerik 落地了符合 Jørgensen 独立估算原则的**规划扑克**：① 产品负责人说明特性边界与验收标准后团队提问澄清；② 每位开发者从特制扑克牌（如斐波那契数列或天数序列）中**私下选牌并面朝下扣在桌上**；③ 全员**同时翻牌亮出估算**以彻底杜绝领先报价形成的锚定效应；④ 重点邀请估值**最高**与**最低**的成员解释各自判断（尤其是高值者预见的隐藏风险与低值者的简化假设）；⑤ 澄清认知盲区后重复出牌直至团队达成合理共识。

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 主持课表导出规划扑克与离线同步探针设计</div>

**场景 A（规划扑克分歧处理）**：5 人团队估算故事“学生可在 App 查看本学期课表并导出为 ICS 日历文件”。同时亮牌后结果分别为 `3、5、8、8、21`。请给出正确的主持与收敛步骤。

- **主持流程**：① 拒绝直接取平均值（`9`）拍板，那会掩盖关键技术信息；② **优先邀请出 `21` 的成员发言**（他可能预见到多教务系统源数据分散、跨时区与夏令时转换及 ICS 循环重复规则的深坑）；③ 再请出 `3` 的成员说明前提假设（可能误以为后台已有现成导出接口）；④ 澄清真实接口现状与规则边界后，全员再次独立扣牌重投；若仍存在系统性分歧，则将该故事拆分为“基础课表导出”与“复杂循环规则支持”两个小故事。

**场景 B（探针设计）**：冲刺计划拟纳入“离线填写表单并在联网后自动同步”，但队内无人实现过本地冲突合并。应如何设计 Spike？

- **探针边界**：设立 **2 天时间盒**，唯一目标为验证“两名用户离线修改同一条记录后，联网自动合并的策略可行性与存储上限”。合格验收标准：① 可运行的双客户端 + 单服务端最小原型演示；② 记录三类典型冲突场景的合并表现；③ 输出正式用户故事的重估点数区间（如 8 点或 13 点）与遗留风险清单，**禁止将探针代码直接并入主干发布**。

</div>

---

## 2. 敏捷作为组织设计：Telerik 与 Pearson 转型案例

### 2.1 Telerik：流程、结构、空间与人力资本四位一体

2002 年在保加利亚索菲亚由四名大学生创立的 Telerik，于 2006 年全面转型敏捷，至 2011 年成长为跨 3 大洲 9 地、400 余人的领先 .NET UI 控件厂商（2012 年产品线超 160 项、覆盖 94 个国家逾 10 万家组织）。其案例有力证明：**敏捷不是孤立的几张白板与站会流程，而是一套系统性的组织设计**：

| 组织设计维度 | Telerik 具体落地实践 | 产生的工程协同效应 |
| :--- | :--- | :--- |
| **团队结构** | 每队 **7–10 人**混合分析、设计与编程专长；设资深技术 **Team Leader**，另配 **Unit Manager** 承担进度保障与跨队协调 | 全职能小组对产品的开发、交付与客户支持**端到端负全责（Ownership）**；行政协调剥离后，技术骨干专注工程质量 |
| **物理空间** | 开放式簇状工作区与专用晨会区；**取消高管独立办公室**；两位联席 CEO 每 6–9 个月轮流进驻不同团队区 | 极大压缩信息衰减路径，管理者身处一线实时感知真实卡点而非依赖过滤后的报表 |
| **研发实践** | 结合每日站会、结对编程、持续重构、设计模式、TDD、FDD 与规划扑克、1–2 周冲刺/探针；多数产品**每年 3 次可预期发布** | 形成短反馈、强工程纪律的内部闭环；CEO 经验规律为“6 个月团队达产、12 个月上市、18 个月获市场牵引（Traction）” |
| **人力资本** | 高门槛招聘（学位、流利英语、写入“Alpha Geek”文化）；入职配 Coach、Mentor 与 Leader；年**离职率仅 5%**（行业均近 75%） | 高技能密度叠加极低人员流失率，保障高度依赖默契与非正式沟通的敏捷实践长期稳健 |

然而案例结尾也直指规模化（Scaling Out）的深层张力：随着公司在澳大利亚等海外设立新办公室，创始团队敏锐担忧高度依托“同处一室、共情文化”的敏捷流程能否在跨时区地理扩张中被无损复制。

### 2.2 Pearson SuccessMaker：闪切转型、三段培训与成长阵痛

Pearson 数字学习部门的 *SuccessMaker*（面向中小学生的数学与阅读教育软件）在 2005 年斥资约 **3,000 万美元**启动向互联网架构升级，上线 6–8 个月却遭早期用户吐槽“几乎不满足任何真实需求”。其前期瀑布失败暴露出三大组织病灶：**开发团队而非产品管理驱动全部决策**且极少接触用户；需求在立项初即书面冻结并交由**印度离岸外包**开发，导致跨国误解且修改受合同锁死；**多年路线图预算机制**将一切变更污名化为负面的“范围蔓延（Scope Creep）”，无人核查预设功能是否依然契合市场。

管理层遂在第二版刻盘发布后实施彻底的**闪切（Flash-cut）**——周五瀑布、周一 100% 敏捷，并配套执行极具参考价值的**三阶段心理与技能培训**：① 讲透敏捷方法的**底层商业与工程理由**；② 演练**如何在敏捷框架内日常工作**；③ 正面邀请 SuccessMaker 员工坦诚提出“**为什么敏捷在我们这里行不通**”并逐一回应消解疑虑（避免压抑怀疑在数周后演变为消极怠工）。同时，公司收回开发至亚利桑那内部团队（裁撤高通信开销的离岸外包）、合并原先割裂的 Dev 与 QA 团队、赋予产品管理优先级主导权并按 Release 3 拆分为四个专职小组（2 个 Java 组、1 个报表逻辑组、1 个 Flash 动画组）。

虽然转型取得了**代码库减半、功能数最多增长 75%、开发编制缩减逾三分之一**且客户好评度跃升的战果，但同样经历了尖锐的成长阵痛：部分不适应成员离职；外部内容团队仍留瀑布且端到端自动测试滞后，偶发退化为“迷你瀑布”；更关键的是，同冲刺内在不同特性间频繁切换导致**上下文切换（Context Switching）**损耗严重，团队不得不着手绘制“特性与系统构件映射图”来稳住速率。

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么说“只改流程不重塑角色与空间，敏捷就会退回瀑布”？</summary>

对比 Telerik 的稳态运转与 Pearson 的初期跌宕，可以提炼出敏捷转型的两条核心组织规律：

1. **QA 角色边界危机是转型的头号暗礁**：在 Pearson 原瀑布体系下，QA 只在编码结束后依据详细需求文档按表验收，发现缺陷“丢回开发”即可免责。转入敏捷后既没有详尽书面规格，整个全职能团队又须对冲刺增量共同担责，原 QA 感到“失去问责凭证与可追溯性”，本能地试图把老一套瀑布签字流带回来。如果不同步重定义 QA 为嵌入式质量协作者（与开发共写验收标准与自动化测试），团队必然隐性退回迷你瀑布。
2. **管理者越位是团队自组织的隐形杀手**：Scrum 允许管理者旁听每日站会，但 Pearson 多位经理因焦虑习惯性直接指派或调配任务，迫使产品副总反复干预重申“团队自我管理日常计划”。叠加 Release 3 初期的回退习惯，团队 Velocity 显著滑坡，甚至引发部分开发者提出换用 Kanban 来逃避时间盒压力。由此可见，**用换方法掩盖角色与自管理病灶，只会换来同一种症状的不同表现**。

</details>

---

## 3. 流动模式选择：Scrum 与 Kanban 的工程对比

当 Pearson 遭遇 Velocity 波动与维护干扰时，团队内部触发了“继续坚守 Scrum 还是切换至 Kanban”的争论。二者同属精益敏捷谱系，但控制流动的物理机制截然不同：

| 对比维度 | Scrum（时间盒迭代框架） | Kanban（精益拉动流动系统） |
| :--- | :--- | :--- |
| **工作节拍** | **时间盒（Timebox）**：固定长度冲刺（通常 2–4 周），周期末交付增量 | **无时间盒**：需求按优先级持续单件或小批量流动，随时发布 |
| **核心限制对象** | 限制“**一个冲刺时间盒内承诺的工作总量**” | 限制“**工作流中每个步骤的在制品数量（WIP Limit）**” |
| **核心度量指标** | **速率（Velocity）**：每冲刺完成的故事点 | **吞吐量（Throughput）**与**周期时间（Cycle Time）** |
| **需求承诺时点** | 冲刺计划会上一次性锁定本轮冲刺待办承诺 | **延迟承诺**：直至卡片真正被下游空位拉入开发时才开始承诺 |
| **理论渊源** | 敏捷软件开发与迭代增量工程 | 丰田生产系统（TPS）准时制（JIT）拉动系统，旨在消除浪费（*muda*） |

Kanban（日语“看板 / Signboard”）的核心精神是**下游按需向上游拉动（Pull System）**与全局瓶颈消除：当“测试列”的卡片数量触及设定的 WIP 上限时，开发列即使空闲也严禁继续向下推送新代码，而是全员合力疏通测试堵塞点，从而避免半成品在队列中积压腐烂。

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 高频插单运维团队的 Scrum vs Kanban 架构裁决</div>

**场景**：某运维与二线支撑团队维护 20 个内部业务系统，每天平均涌入 6 个线上故障与临时小改单，其中测试环节常年排队积压 3 天。团队此前强行运行两周 Scrum 冲刺，但几乎每次冲刺目标都在第 3 天被紧急插单击碎。请给出方法选型与可视化看板落地方案。

1. **流派裁决与依据**：症状完全命中 Kanban 的黄金适用条件——**需求到达高度不可预测、插单频率高、且单步队列（测试）形成显著瓶颈**。在此场景下强行锁定两周冲刺承诺只会持续制造挫败感与无效的重规划开销；而 Pearson 若仅因人员回归瀑布习惯导致速率下滑就盲目换用 Kanban 则属于误诊。
2. **Kanban 看板与 WIP 设计**：建立五列看板（`待办队列 → 开发中 → 代码评审 → 测试验证 → 已发布`），为“测试验证”列设定严格的 **WIP 上限**（如最多允许 3 项并行），迫使积压暴露后开发人员立即介入协作写自动化或补测；同时将承诺延迟至卡片进入“开发中”的那一刻，并为真正的生产宕机事故开辟一条限制容量为 `1` 的加急泳道（Expedite Lane）。
3. **度量体系切换**：废弃无意义的冲刺 Velocity，改为跟踪**每周吞吐量（Throughput）**与**中位周期时间（Cycle Time）**，利用**累积流量图（CFD）**监控测试列色带是否停止持续变宽以验证瓶颈解除效果。

</div>

---

## 4. 持续集成（CI）与敏捷自动化测试体系

对于在瀑布模式下工作了八年的传统测试工程师而言，2007 年首次步入敏捷迭代往往会遭遇剧烈冲击：继续沿用“写完庞大测试计划 → 手工逐条设计用例 → 冲刺末集中手工跑全量回归”的老办法，结果必然是时间远远不够，未跑完的手工回归用例越滚越大，最终演变为压垮迭代节奏的**技术测试债（Technical Testing Debt）**。

破局的工程基座正是**持续集成（Continuous Integration, CI）**。引用 Martin Fowler 的经典定义：*CI 是一种软件开发实践，团队成员频繁地集成各自的工作（通常每人至少每天集成一次，从而全队每天产生多次集成），每次集成都通过包含测试在内的自动化构建进行验证，以尽可能快地检测出集成错误。*

<figure class="diagram">
<svg viewBox="0 0 860 310" width="100%" role="img" aria-label="持续集成八步快速失败流水线与 API 皮下测试分层策略图">
  <defs>
    <marker id="arrow-ci" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arrow-ci-bad" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--bad)"/>
    </marker>
  </defs>
  <rect x="8" y="8" width="844" height="294" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="26" y="34" font-size="13" font-weight="700" fill="var(--ink)">CI 八步“快速失败”事件链与皮下测试策略（目标闭环 ≤ 10–15 分钟）</text>
  <rect x="26" y="54" width="90" height="58" rx="6" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="71" y="79" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ink)">1. 变更检测</text>
  <text x="71" y="96" text-anchor="middle" font-size="10" fill="var(--muted)">每日多次触发</text>
  <line x1="116" y1="83" x2="128" y2="83" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arrow-ci)"/>
  <rect x="130" y="54" width="88" height="58" rx="6" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="174" y="79" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ink)">2. 拉取源码</text>
  <text x="174" y="96" text-anchor="middle" font-size="10" fill="var(--muted)">单一主干仓</text>
  <line x1="218" y1="83" x2="230" y2="83" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arrow-ci)"/>
  <rect x="232" y="54" width="94" height="58" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="279" y="79" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ink)">3. 编译/Lint</text>
  <text x="279" y="96" text-anchor="middle" font-size="10" fill="var(--muted)">静态检查</text>
  <line x1="326" y1="83" x2="338" y2="83" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arrow-ci)"/>
  <rect x="340" y="54" width="96" height="58" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="388" y="79" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ink)">4. 单元测试</text>
  <text x="388" y="96" text-anchor="middle" font-size="10" fill="var(--muted)">全量快速回归</text>
  <line x1="436" y1="83" x2="448" y2="83" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arrow-ci)"/>
  <rect x="450" y="54" width="96" height="58" rx="6" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="498" y="79" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ink)">5. 洁净部署</text>
  <text x="498" y="96" text-anchor="middle" font-size="10" fill="var(--muted)">类生产 VM/容器</text>
  <line x1="546" y1="83" x2="558" y2="83" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arrow-ci)"/>
  <rect x="560" y="54" width="102" height="58" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="611" y="79" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ink)">6. 验收测试</text>
  <text x="611" y="96" text-anchor="middle" font-size="10" fill="var(--muted)">API 皮下自动化</text>
  <line x1="662" y1="83" x2="674" y2="83" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arrow-ci)"/>
  <rect x="676" y="54" width="84" height="58" rx="6" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="718" y="79" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ink)">7. 发制品</text>
  <text x="718" y="96" text-anchor="middle" font-size="10" fill="var(--muted)">公共可获取</text>
  <line x1="760" y1="83" x2="770" y2="83" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arrow-ci)"/>
  <rect x="772" y="54" width="66" height="58" rx="6" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="805" y="79" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ink)">8. 通知</text>
  <text x="805" y="96" text-anchor="middle" font-size="10" fill="var(--muted)">构建报告</text>
  <line x1="279" y1="112" x2="279" y2="144" stroke="var(--bad)" stroke-width="1.3" stroke-dasharray="3 2" marker-end="url(#arrow-ci-bad)"/>
  <line x1="388" y1="112" x2="388" y2="144" stroke="var(--bad)" stroke-width="1.3" stroke-dasharray="3 2" marker-end="url(#arrow-ci-bad)"/>
  <line x1="611" y1="112" x2="611" y2="144" stroke="var(--bad)" stroke-width="1.3" stroke-dasharray="3 2" marker-end="url(#arrow-ci-bad)"/>
  <rect x="232" y="146" width="430" height="32" rx="6" fill="var(--bad-soft)" stroke="var(--bad)"/>
  <text x="447" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="var(--bad)">快速失败阻断门禁：任一步失败立即中止流水线、禁止合入并通知提交者</text>
  <rect x="26" y="196" width="394" height="86" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="42" y="218" font-size="12" font-weight="700" fill="var(--ink)">七项敏捷测试落地支柱</text>
  <text x="42" y="238" font-size="11" fill="var(--muted)">• 定义“刚好够的验收测试”并自动化近 100% 回归集</text>
  <text x="42" y="256" font-size="11" fill="var(--muted)">• 所有新代码写单元测试；每次构建运行全部单测与验收</text>
  <text x="42" y="274" font-size="11" fill="var(--muted)">• 每日多次构建演练最新主干，让测试与开发并行</text>
  <rect x="440" y="196" width="394" height="86" rx="8" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="456" y="218" font-size="12" font-weight="700" fill="var(--ink)">为什么用 API 皮下测试替代重度 GUI 自动化？</text>
  <text x="456" y="238" font-size="11" fill="var(--muted)">• 绕开极易因前端样式微调崩溃的 GUI 录制脚本</text>
  <text x="456" y="256" font-size="11" fill="var(--muted)">• 直接借 xUnit 框架（如 NUnit/JUnit）驱动业务 API</text>
  <text x="456" y="274" font-size="11" fill="var(--muted)">• 兼顾高覆盖置信度与 10–15 分钟内快速回归反馈</text>
</svg>
<figcaption>图 1：持续集成（CI）八步快速失败事件链与皮下测试清偿技术测试债机制</figcaption>
</figure>

在经验报告的落地实践中，团队最初没有任何自动化框架，每次手工构建甚至需尝试三次才能勉强通过。通过两台物理机托管独立构建虚拟机与干净测试虚拟机（借助自动化构建调度、远程执行命令、源码库及 xUnit 测试框架）跑通上述八步事件链，最终在 **10–15 分钟内**实现全量单元与皮下验收测试反馈，并完整对齐了 Fowler 提出的十项 CI 成熟度标准（单一仓库、自动化构建、构建自测试、每日提交主干、每次提交集成机构建、保持构建迅速、类生产克隆环境测试、制品统一易获取、全员状态可见与自动化部署）。

<details class="deep-dive" markdown="1">
<summary>深水推导：跨越 CI 自动化“痛苦驼峰”与九步实践自查表</summary>

1. **为什么说服团队搭建 CI 需要跨越“痛苦驼峰（Pain Hump）”？**
   经验报告的作者指出，几乎所有开发者都口头赞同自动化测试很重要，但在真实小团队里永远没有预先拨付的“额外工时”来搭建基础设施。作者被迫利用午休、夜晚和周末做出首个自动触发构建与自动重置虚拟机的概念验证；直到开发者亲眼看到代码提交后 15 分钟内就收到带测试日志的构建结果邮件，团队才被真正吸引并主动将后续完善任务排入 Sprint Backlog。
2. **让测试与开发并行的角色跃迁**：采用 xUnit + API 皮下测试实现近 100% 验收自动化后，测试人员不再被动等待屏幕界面，而是必须阅读产品 API 并编写代码参与构建，彻底打破传统“开发写完丢过墙”的孤岛。
3. **日常敏捷工程九步运行清单**：① 按 Velocity 理性承诺冲刺并将故事拆至 1–2 天粒度；② 每日站立开 15 分钟对齐会且禁止管理者代做决定；③ 为看板每列设定 WIP 上限；④ 规划扑克独立暗选后同时亮牌并讨论离群值；⑤ 高未知技术先行开 1–3 天 Spike；⑥ 每日多次向主干集成并跑全量单测；⑦ 验收测试优先走 API 皮下层自动化以清偿测试债；⑧ 冲刺评审直面干系人演示，回顾收敛至 1–2 个可执行改进项；⑨ 严禁把 Velocity 或吞吐量用作个人绩效考核。

</details>
