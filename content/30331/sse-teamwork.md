---
id: 30331/sse-teamwork
course_id: "30331"
slug: sse-teamwork
chapter: 第 1 章 学习环境与团队协作
order: 2
archetype: guide
quality: handcrafted
title: 第 2 讲 · 团队协作与多元文化团队
subtitle: Teamwork and Multicultural Teams
tldr: 界定编程课“禁止 vibe coding”与 AI 导师审查边界，掌握心理安全七问、HBR 跨文化干预、Scrum 三角色及待办拆解。
prerequisites:
  - 已理解第 1 讲中软件工程系全课程通用的 AI 透明声明原则
  - 准备参与本学期双学位多元文化课程小组项目协作
outcomes:
  - 清晰划定“No vibe coding”禁令与允许将 AI 用作代码导师、审查者及报错分析助手的边界
  - 运用 APA 心理安全感七个自检问题与五项建设句式诊断小组氛围并打破群体思维（Groupthink）
  - 结合 HBR 四类跨文化挑战、芬兰职场四特征与四种干预策略处理失联（Ghosting）与沟通风格冲突
  - 按敏捷与 Scrum 规范（三角色、6–8 人、任务 ≤3 天与状态追踪）主持高效项目启动会
exam_points:
  - tier: must
    title: 编程课 AI 红线：“No vibe coding”与 Tutor/Reviewer 合规边界
    detail: 绝不允许不理解代码逻辑靠盲试提示词碰运行（**No vibe coding**）或直接提交 AI 代码；但允许把 AI 当**导师（逐行解释代码）**、**代码审查者（Code reviewer）**及**报错分析助手**。凡作业有独立 AI 规则者，**课程说明优先级覆盖一切**。
  - tier: must
    title: HBR 跨文化四类挑战、四种干预策略与芬兰职场四特征
    detail: 跨文化挑战含直接/间接沟通冲突、口音与流利度、层级权威观念及决策速度差异；芬兰职场基线为**低层级、高信任、简洁直率（沉默常代表同意）、快决策**；应对按**适应（Adaptation）→ 结构干预（Structural intervention）→ 退出（Exit）→ 管理干预（Managerial）**推进。
  - tier: must
    title: Scrum 三角色职责、≤3 天拆解粒度与结对编程分工
    detail: Scrum 典型 6–8 人且**内部无子团队与层级**：**Product Owner** 排优先级、**Scrum Master** 作服务型领导（servant-leader，**不指挥队员做什么**）、**Developers**（含测试设计）协作交付。任务须拆至 **≤3 天**并追踪 `Not started / In progress / Done`；结对编程（Pair programming）由 **Driver** 写码、**Navigator** 审查并频繁轮换。
  - tier: warn
    title: 误把沉默当反对、把 Scrum Master 当“组长”，或未在会前谈妥 AI 约定
    detail: 在芬兰文化语境下沉默多意为“没有问题可继续”；若组内就 AI 使用意见分裂（全用 vs 反对），须在立项会即敲定**折中妥协或直接重组换队**，切忌拖到交稿夜爆雷。
practice:
  - id: q1
    prompt: 在编程与软件工程课上，“Do not use AI in learning programming”这一要求在实战中具体禁止什么、又允许什么？请针对初学者最容易混淆的两种情形给出合规与违规判定。
    hint: 紧扣“能否逐行讲清原理与是否替代你交付代码”分界线，对照 `No vibe coding` 与 `AI as tutor / code reviewer` 作答。
    answer: 绝对禁止的行为：① **No vibe coding**——不读懂底层逻辑、盲目向 AI 连发提示词直到凑出一份刚好能编译通过的程序；② 直接把 AI 编写的代码当个人作业提交。**允许辅助**：① 请 AI 当**导师**（如 `"Explain what my code does in detail"`）；② 让 AI 扮演 **code reviewer** 针对你亲自手写的代码提出边界缺陷建议；③ 粘入编译器报错信息请 AI 分析原因后再由本人修复。**注意**：若具体某门课明确完全禁用 AI，则必须无条件服从该课程页面自身规定。
  - id: q2
    prompt: 在一个 5 人跨国小组中，两周后出现“两位母语直爽组员接管讨论、另三位成员极少在语音会发言、且有一名成员对消息连续三天未回复（ghosting）”的困局。请运用本讲“APA 心理安全 + HBR 结构干预 + 失联升级”给出一套可执行整治方案。
    hint: 先以 Miro/便签将“实时抢答”改造为“先写后说”，并明确失联上报时限与 Scrum 状态追踪。
    answer: 第 1 步（结构干预消除口音与直率压制）：将每次 60 分钟自由语音讨论改为“会前 24 小时共享书面议程 + 会议前 5 分钟用 **Miro 便签静默并行输入**”，赋予间接沟通及非母语组员平等发表权重，并宣布“只对事与缺陷探讨，不对人贴标签”。**第 2 步（心理安全回溯与角色切小）**：做一次匿名 1–5 分 APA 七问体检，将所有积压大块任务拆分为 **≤3 天**的卡片置入 Trello（`Not started / In progress / Done`）。**第 3 步（失联分级处理）**：当天私聊关切 → 48 小时无应答则于频道公开 @ 指出阻塞风险并由他人先行接管拆分任务 → 仍无效留存截图记录请求教师/辅导员实施**管理干预**。
  - id: q3
    prompt: 启动会议上组员发现：两人希望广泛使用 AI 辅助生成部分设计稿与文本，另外三人坚持完全不用 AI。按本讲指引应当如何解决，并说明为什么必须在启动阶段而非交稿前解决这一分歧？
    hint: 对照本讲“妥协约定 vs 拆队重组”两项官方建议，结合 Declaration of AI usage 整组连带责任分析。
    answer: 官方提供的两条可行解法：（1）**达成书面妥协契约**：全组共同对齐一条最严格的共同底线（例如约定仅允许用 AI 解释代码与校验拼写，严禁生成任何正文或核心代码段入稿，并明确指派一人在交稿前审核统一撰写 **Declaration of AI usage**）；（2）**果断重组拆队**：若理念完全不可调和，在正式启动前向教师报备并按 AI 偏好重新拆分成新小组。**必须前置解决的原因**：课程所有设计报告与代码受 Turnitin 同等审验，只要组内一人私下夹带未申报 AI 文本，整组作业将一同承受挂科风险，启动会解决的代价远小于截止日前夜返工重来。
glossary:
  - en: Vibe Coding
    zh: 凭感觉盲试编程
    note: 不理解实现原理、全靠反复试探提示词让 AI 碰运气生成可运行代码的做法，在本专业编程课明令禁止。
  - en: Psychological Safety
    zh: 团队心理安全感
    note: 成员普遍相信敢于承认未知、提出异议、温和试错和求助不会被嘲笑或秋后算账的共享氛围。
  - en: Groupthink & Ghosting
    zh: 群体思维与失联
    note: 前者指为求表面和谐不敢质疑他人谬误；后者指队员突然停止响应消息、脱离任务推进的常见故障。
  - en: Multicultural Team Strategies (HBR)
    zh: 跨文化四维应对策略
    note: 应对跨文化摩擦的四大手段：Adaptation（适应）、Structural intervention（结构干预）、Exit 与 Managerial。
  - en: Finnish Workplace Culture
    zh: 芬兰职场文化四特征
    note: 低层级直呼姓名、高信任自主决策、简洁直率沟通（沉默常意为同意）及偏好快速拍板决策。
  - en: Agile & Scrum
    zh: 敏捷开发与 Scrum 框架
    note: 强调“在做中学”的自适应规划体系；Scrum 6–8 人无层级运作，含 PO、Scrum Master 与 Developers。
  - en: Servant-Leader (Scrum Master)
    zh: 服务型领导
    note: Scrum Master 负责消除障碍与促进会议流转，绝不扮演传统“组长”去命令队员干活。
  - en: Pair Programming (Driver / Navigator)
    zh: 结对编程（驾驶员与领航员）
    note: 两名开发者共用一机，Driver 专注敲代码，Navigator 同步审查漏洞并提出思路，双方高频互换角色。
sources:
  - file: 3_Lectures/2_SSE-teamwork (5).pptx
    pages: slides 3–25
    note: 编程 AI 边界、APA 心理安全感七问、学生团队八问题六成因、HBR 跨文化及芬兰职场特征、敏捷 Scrum 与启动会指南
---

## 1. 编程学习的 AI 红线与团队心理安全底座

本讲开篇即给软件工程新生划定编程学习的清晰 AI 边界：课程强调的“不依赖 AI 学编程”绝不等于因噎废食，而是严厉禁止 **No vibe coding**（自己看不懂原理、全靠反复试提示词碰运气跑通程序）与**直接提交 AI 编写的作业代码**；同时明确**允许将 AI 作为私人导师**（要求它逐行拆解解释你自己写的函数逻辑）、**代码审查者（Code reviewer）**或**报错原因分析助手**——前提依然是**各门课自身的 AI 说明享有最高优先级**。

团队协作（Teamwork）并非与生俱来的性格天赋，而是一门可通过刻意训练掌握的工程技能。研究表明，学生小组最常爆发八大症状（一人垄断或包揽全部工作、被动搭便车、被当成局外人、**失联 Ghosting**、害怕暴露能力不足、不敢反驳引发**群体思维 Groupthink**，以及组员私用 AI 毁掉整份报告），其背后归根结底源于六大结构病灶：**目标含糊、时间高压、沟通风格冲突、角色分工不明、心理期待落差与心理安全缺失**。

构建高安全感团队可直接用 **APA 七项匿名自检（1–5 分制）**排查痛点（如“犯错会不会被秋后算账”“向他人求助难不难”“大家能否摊开棘手问题”），并用五类高情商句式破冰——例如少追责个人、多问 *“What can we all do to help solve this problem?”*，以及主动征询意见 *“I'd love to get your feedback on that idea.”*。

## 2. 跨文化协作摩擦、芬兰基线与四级干预策略

软件工程双学位小组天然处于跨国多元文化环境中。借鉴 HBR 研究框架与 Aalto 芬兰职场调研基线，理解摩擦根源远比道德指责有效：

| 跨文化摩擦维度（HBR 框架） | 芬兰本地基线特征（Aalto 材料） | 可落地的结构干预化解策略 |
|---|---|---|
| **直接 vs 间接沟通** | 简洁直率（Concise）、就事论事；**沉默多代表“同意、可继续”** | 先以一句 *“Can I ask what you meant?”* 核实意图，避免直接沟通者被误判粗鲁而孤立 |
| **口音与语言流利度** | 鼓励所有成员自主直接沟通 | 减少无准备即时语音抢答，多采用**共享文档评论或 Miro 静默写便签**让每个人思考发声 |
| **对层级与权威的态度** | **极低层级（Low hierarchies）**：直呼教师与 CEO 名字，全员平等 | 平等团队忌讳等“组长”派活，须在启动会明确每个成员平等的自治交付边界 |
| **决策节奏与分析偏好** | **高信任、强自主、偏好快速推进**，不做微观管理 | 用明确议程锚定每轮会议：“哪些事今日拍板试错，哪些须先写分析报告后再定” |

当文化冲突或消极怠工持续恶化时，团队应按从轻到重的四级策略依序应对：**适应主流沟通习惯（Adaptation）→ 主动改变开会与分工流程（Structural intervention）→ 不可调和时退出换组（Exit）→ 保留证据向教师或辅导员求助（Managerial intervention）**。

## 3. 软件开发反馈环、Scrum 三角色与结对编程

软件工程本质上是依托持续反馈环推进的协作活动：开发者每日都会接收来自同伴 **Code review（代码审查）**、测试员缺陷定位、Product Owner 对规格偏差的质疑乃至线上故障的 **Bug reports**。正因如此，行业普遍采用拥抱变化、在试错迭代中“在做中学（learning while doing）”的 **Agile（敏捷）**理念（覆盖 Scrum、Kanban、Scrumban、XP 与 SAFe 等实践框架）。

作为最经典的敏捷组织形式，**Scrum** 强调将宏大项目切成小块渐进交付，标准团队维持 **6–8 人、内部绝对扁平（无子团队与层级）**且单轮只聚焦一个共同目标：

- **Product Owner（PO）**：管理并动态调整 **Product Backlog** 优先级顺序（但并非分配任务工时的传统监工）。
- **Scrum Master（SM）**：团队的**服务型领导（Servant-leader）**，负责扫清协作障碍并主持流程会议，**绝不直接发号施令或越俎代庖定技术方案**。
- **Developers**：包含写代码、测试与交互设计的全部实干成员，共同对交付增量负责。

在日常编码提质上，建议高难度模块采用**结对编程（Pair programming）**——一人担任 **Driver** 执笔写码，另一人担任 **Navigator** 实时审查逻辑漏洞并提示重构方向，两人**高频互换角色**以同步消除知识孤岛。

<figure class="diagram">
<svg viewBox="0 0 680 215" width="100%" role="img" aria-label="课程小组从破冰启动会、AI 契约、≤3天 Backlog 拆解到状态会议跟进的闭环图">
  <rect x="8" y="8" width="664" height="199" rx="10" fill="var(--surface)" stroke="var(--line)"/>
  <text x="24" y="34" font-size="13" font-weight="700" fill="var(--ink)">课程小组启动与敏捷协作落地闭环：先谈清规则，再拆小任务高频跟进</text>
  <rect x="24" y="54" width="146" height="92" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="97" y="75" font-size="11" font-weight="700" text-anchor="middle" fill="var(--warn)">1. 启动会先谈期待</text>
  <text x="34" y="95" font-size="10" fill="var(--ink)">• 目标分数 / 沟通偏好</text>
  <text x="34" y="112" font-size="10" fill="var(--ink)">• 成员退出与失联预案</text>
  <text x="34" y="129" font-size="10" fill="var(--warn)">• 定 AI 规则(妥协或拆队)</text>
  <line x1="170" y1="100" x2="186" y2="100" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="186" y="54" width="146" height="92" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="259" y="75" font-size="11" font-weight="700" text-anchor="middle" fill="var(--accent)">2. 锚定目标与破冰</text>
  <text x="196" y="95" font-size="10" fill="var(--ink)">• 一句可验收目标+截止</text>
  <text x="196" y="112" font-size="10" fill="var(--ink)">• 做 15min 团队建设活动</text>
  <text x="196" y="129" font-size="10" fill="var(--muted)">• 不便直说用 Miro 便签</text>
  <line x1="332" y1="100" x2="348" y2="100" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="348" y="54" width="152" height="92" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="424" y="75" font-size="11" font-weight="700" text-anchor="middle" fill="var(--accent)">3. 拆 ≤3 天 Backlog</text>
  <text x="358" y="95" font-size="10" fill="var(--ink)">• 单任务工作量 ≤ 3 天</text>
  <text x="358" y="112" font-size="10" fill="var(--ink)">• 每卡指定唯一责任人</text>
  <text x="358" y="129" font-size="10" fill="var(--accent)">• 设 Not started/Doing/Done</text>
  <line x1="500" y1="100" x2="516" y2="100" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="516" y="54" width="140" height="92" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="586" y="75" font-size="11" font-weight="700" text-anchor="middle" fill="var(--ink)">4. 周期短会防阻塞</text>
  <text x="526" y="95" font-size="10" fill="var(--ink)">• 15min Status meeting</text>
  <text x="526" y="112" font-size="10" fill="var(--ink)">• 核已做/待办/阻塞卡点</text>
  <text x="526" y="129" font-size="10" fill="var(--muted)">• 用 Trello/Excel + Teams</text>
  <rect x="24" y="160" width="632" height="32" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="340" y="180" font-size="11" text-anchor="middle" fill="var(--ink)">六句收尾心法：早谈期待 · 定清目标 · 倾听他人 · 保持善意尊重 · 遇卡早开口求助 · 主动伸出援手</text>
</svg>
<figcaption>图 1：多元文化软件工程小组从立项约定、任务拆解到短会追踪的标准化敏捷运行流</figcaption>
</figure>

<details class="deep-dive" markdown="1">
<summary>深水解析：用 Tuckman 四阶段视角平滑度过小组初期磨合冲突</summary>

几乎所有学生项目团队都会自然走过 **Forming（礼貌客气）→ Storming（观念磨合与分歧爆发）→ Norming（写明规则对齐）→ Performing（高效率产出）**四个演进阶段。第 2–3 周出现分工争议与节奏冲突恰恰属于正常的 **Storming** 信号，绝不代表团队失败。顺利跨入 Norming 的秘诀是尽早把隐性期待显性化：不仅口头达成共识，更要借助 Teams 频道置顶一份包含“目标成绩、失联阈值（如 48 小时未回即预警）、AI 允许清单与周例会时间”的书面团队契约。

</details>

## 4. 启动会演练与小组每周自检清单

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 主持 60 分钟课程小组第一次启动会（Kickoff）</div>

1. **0–15 min（期待与 AI 对齐）**：通过 **Miro 便签静默写**收集各人目标分、沟通偏好及风险预案；共同阅读课程页面 AI 说明并定下书面底线（若对 AI 用法产生根本对立，现场协商折中方案或趁早分拆重组）。
2. **15–35 min（定可验收目标与拆 Backlog）**：写出一句带交付死线的目标，将工程拆成若干 **≤3 天**工作量的子任务填入共享 **Trello / Excel** 三状态栏（`Not started / In progress / Done`），每人同时只认领一张正在推进的任务卡。
3. **35–60 min（定周期短会与破冰）**：敲定每周两次 15 分钟 **Status meeting**（仅汇报“做了什么、遇到什么阻碍”），附带一次 15 分钟轻量团队破冰，将全部纪要置顶于 Teams/Discord 频道。

</div>

### 小组启动与每周追踪六项检查清单

- [ ] 首次会议已用便签或文字明确谈妥目标分数、沟通偏好、失联替补方案与 **AI 使用书面约定**
- [ ] 已确定一句话可验收的阶段目标与死线，并将全部 Backlog 拆细到 **≤3 天**颗粒度
- [ ] 任务追踪板（Trello/Miro/Excel）已设置 `Not started / In progress / Done` 三态且责任到人
- [ ] 每周固定召开短平快 **Status meeting**，并及时将任何卡滞超 2 天的阻塞暴露在公开频道
- [ ] 保持结对编码与交叉 **Code review**，确保无人独自提交未经过同伴或自己彻底看懂的 AI 代码
- [ ] 坚持对同伴保持尊重倾听与善意，发生跨文化理解偏差时先中立提问确认而非主观臆断对方态度