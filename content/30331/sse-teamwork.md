---
id: 30331/sse-teamwork
course_id: '30331'
slug: sse-teamwork
chapter: 第 1 章 学习环境与团队协作
order: 2
archetype: guide
quality: migrated
title: 第 2 讲 · 团队协作与多元文化团队
subtitle: Teamwork and Multicultural Teams
tldr: 第 1 讲讲的是“你一个人在什么制度里学习”；本讲讲“你和别人一起怎么把事做成”
prerequisites:
- 已掌握「学习导论」前面章节核心内容
outcomes:
- 说清“不用 AI 学编程”在实践中的边界：什么算 vibe coding，什么算允许的 AI 辅导
- 用心理安全感的七个问题给一个团队做体检
- 识别学生团队里八种典型问题及其六个成因
- 用 HBR 的四类挑战分析多元文化团队，并选出适应、退出、结构干预或管理干预
- 按课件流程开第一次团队会议：谈期待、定目标、拆 backlog、约 status meeting
exam_points:
- tier: must
  title: 团队定义（Merriam-Webster）；心理安全感七问；八种典型问题与六个成因；HBR
  detail: 团队定义（Merriam-Webster）；心理安全感七问；八种典型问题与六个成因；HBR 四类跨文化挑战与四种应对策略；Scrum 三角色与 6–8 人、无子团队；pair programming 的 driver / navigator；任务 ≤3 天；三种任务状态。
- tier: warn
  title: 易错 1
  detail: 把 Scrum Master 当“组长”。课件明确写 servant-leader、does not tell the team what to do；他促进会议，不做技术决定。
- tier: warn
  title: 易错 2
  detail: 把“直接沟通”判为不礼貌。课件说直接沟通“可能被视为粗鲁”，但那是一种感知，不是事实；解决方式是约定沟通规则，而不是让一方闭嘴。
- tier: warn
  title: 易错 3
  detail: 只拆任务不设状态。课件把“列出、分配、跟踪状态”作为工具的三种用途；没有状态就没有跟进。
- tier: warn
  title: 进阶
  detail: 能把“现象—成因—干预（adaptation / structural / managerial）”连成一条链，用来分析任意一个真实小组案例。
practice:
- id: q1
  prompt: 用自己的话解释“No vibe coding”，并举一个允许的与一个不允许的 AI 用法。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: No vibe coding 指不理解代码、靠反复试提示词“碰”出能跑的版本。允许：让 AI 解释自己写的代码、做代码审查、解释报错。不允许：让 AI 生成作业代码并提交，或不看代码只靠试错交付。
- id: q2
  prompt: 给一个 5 人小组做心理安全感体检：设计 7 个问题的匿名打分方式，并说明如何从结果选出本周要改的一件事。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 用在线表单匿名收集，七题各 1–5 分；计算均分与最低分题；挑最低分且最影响交付的一题，设一个两周内可完成的动作（例如“每次会议前 24 小时发议程”“错误只讨论修复方案，不追责个人”），两周后重测同七题。
- id: q3
  prompt: 一个团队里有人偏好直接沟通、有人偏好间接沟通，已经出现“直接的人被孤立”。按本讲框架给出两步干预。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 第一步结构干预：把“口头即时讨论”改为“书面提案 + 会议确认”，给间接沟通者表达通道；会议规则写明“对事不对人”。第二步适应：直接沟通者练习先问“我能给一个直接的意见吗？”，间接沟通者练习用一句话给出明确结论。若仍恶化，再考虑退出或请教师介入。
- id: q4
  prompt: 把“完成课程项目”拆成 6 条 ≤3 天的任务，并为每条写负责人角色与状态。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 示例：需求提纲（0.5 天，产品角色）；用例图（1 天，设计角色）；数据模型（1 天，开发角色）；界面草图（1 天，设计角色）；原型主流程（2 天，开发角色）；测试与文档（1 天，测试角色）。状态统一用 Not started / In progress / Done。
- id: q5
  prompt: 组内对 AI 使用意见分裂：两人想全用、三人反对。给出两个可执行方案，并说明各自的代价。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 方案 A（妥协）：约定“AI 只用于解释、审查、生成图表初稿，正文与人名、引用、结论必须人工写”，并指定一人负责 AI 声明。代价：想全用的人觉得受限，需要一次明确投票。方案 B（拆队）：按 AI 偏好重新分组，代价是重新磨合、进度重置，且要向教师说明。课件把这两个选项并列给出，选择依据是“哪种代价更小”。
glossary:
- en: vibe coding
  zh: 凭感觉编程
  note: Generating code with AI without understanding it; forbidden in programming courses here.
- en: teamwork
  zh: 团队协作
  note: Work done by a group acting together so each member contributes to the efficiency of the whole.
- en: psychological safety
  zh: 心理安全感
  note: The shared belief that it is safe to take risks, speak up, and ask for help.
- en: groupthink
  zh: 群体思维
  note: Reluctance to challenge other members’ opinions and ideas.
- en: ghosting
  zh: 失联
  note: A team member stops responding and disappears from the work.
- en: multicultural team
  zh: 多元文化团队
  note: A team whose members differ in communication style, hierarchy norms and decision practices.
- en: adaptation
  zh: 适应策略
  note: Team members adapt to the prevalent ways of working and communicating.
- en: structural intervention
  zh: 结构干预
  note: Members try different approaches to working, e.g. new meeting formats or task splits.
- en: agile
  zh: 敏捷
  note: The ability to create and respond to change; adaptive planning, learning while doing.
- en: Scrum
  zh: Scrum 框架
  note: A framework for getting work done in small pieces with continuous feedback loops.
- en: product backlog
  zh: 产品待办列表
  note: The prioritised list of work; the Product Owner sets the order.
- en: servant-leader
  zh: 服务型领导
  note: The Scrum Master facilitates and supports but does not tell the team what to do.
- en: pair programming
  zh: 结对编程
  note: Driver writes code, Navigator reviews and suggests; roles switch often.
- en: code review
  zh: 代码审查
  note: A structured feedback practice on code before it is accepted.
- en: status meeting
  zh: 状态会议
  note: A short recurring meeting on what was done and what is blocking.
- en: bug report
  zh: 缺陷报告
  note: Feedback arriving from production defects.
sources:
- file: 3_Lectures_2_SSE-teamwork (5).pptx.txt
  pages: slide 3
  note: AI 使用边界：no vibe coding、AI as tutor / code reviewer、课程说明优先
- file: 3_Lectures_2_SSE-teamwork (5).pptx.txt
  pages: slide 4–5
  note: 团队定义、共同目标、可学习的技能、为什么这么多团队作业
- file: 3_Lectures_2_SSE-teamwork (5).pptx.txt
  pages: slide 6–8
  note: 成功团队三要素、心理安全感七问与五种培养做法
- file: 3_Lectures_2_SSE-teamwork (5).pptx.txt
  pages: slide 9–10
  note: 八种典型问题与六个成因
- file: 3_Lectures_2_SSE-teamwork (5).pptx.txt
  pages: slide 11–13
  note: HBR 四类跨文化挑战、芬兰职场特征、四种应对策略
- file: 3_Lectures_2_SSE-teamwork (5).pptx.txt
  pages: slide 14–19
  note: 软件开发中的反馈类型、agile、Scrum 三角色、pair programming
- file: 3_Lectures_2_SSE-teamwork (5).pptx.txt
  pages: slide 20–24
  note: 会前谈期待与 AI、定目标、backlog 与 status meeting、沟通与协作工具
- file: 3_Lectures_2_SSE-teamwork (5).pptx.txt
  pages: slide 25
  note: TL/DR 六条
- file: （跳过）
  pages: slide 1、26
  note: 空白页
- file: （补充）
  pages: —
  note: Scrum 循环（backlog → 迭代 → 增量 → 回顾）在课件中只有示意图，无文字，故在正文标为拓展背景，不作为考点
---

## 一、先划边界：这门课里 AI 能做什么、不能做什么

课件第一页就处理一个具体问题：**“do not use AI in learning programming”在实践里到底是什么意思？**答案分两半。不允许的是：**No vibe coding**（靠感觉让 AI 写、自己不理解的代码）；**不要把 AI 生成的代码作为作业提交**。允许的是：把 AI 当**导师**（例如让它“Explain what my code does in detail”）；把 AI 当**代码审查者**；在自己代码不工作又不知道为什么时，用 AI 分析并解释错误信息。

基本规则一句话：**你可以为自己的学习生成 AI 输出，但不应该把 AI 生成的输出当作自己的成果提交。**并且每门课、每个作业可能有自己的 AI 说明，**它们覆盖其他所有说明**——包括这一条。

| 用法 | 是否允许 | 课件依据 |
| --- | --- | --- |
| 让 AI 逐行解释自己的代码 | 允许（AI as a tutor） | “Explain what my code does in detail” |
| 让 AI 当 code reviewer 提改进 | 允许 | AI as a code reviewer |
| 把报错贴给 AI 请它解释原因 | 允许 | analysing and explaining error messages |
| 让 AI 写完整个作业直接提交 | 不允许 | Do not submit AI-generated code as your assignment |
| 不看代码、靠反复试提示词“碰”出能跑的版本 | 不允许（vibe coding） | No vibe coding |

> **优先级**：课程/作业自己的 AI 说明优先于本讲的一般规则。做小组作业前，先读作业页面的 AI 说明，再讨论组内约定。

## 二、团队是什么

课件引用 Merriam-Webster 的定义：团队工作是 **“work done by a group acting together so that each member does a part that contributes to the efficiency of the whole”**——一群人共同行动，每个人承担一部分，从而提升整体的效率。定义里有四个要素：有**共同目标**；成员都朝这个目标工作；成功的团队协作**需要付出**；团队协作是**可以学习和发展的技能**。

最后一点最重要：它把“我不擅长团队合作”从性格判断改写成技能判断。技能意味着可以拆解、可以练习、可以观察到进步。

## 三、为什么这门课有这么多团队作业

课件给了四条理由：软件工程本身就是团队工作；你有机会与不同背景的人练习协作；你能看清自己需要提升哪些技能才能成为更好的团队成员；你能认识同伴（第 1 讲已说，同伴是最有价值的职业网络）。

换句话说，团队作业的评分对象不只是“交付物”，还包括“你在团队里的行为”。这也是为什么本讲后半部分几乎都在讲沟通与冲突，而不是讲工具。

## 四、什么让团队成功

课件的三条结论：有效的团队协作依赖**清晰的沟通、相互尊重与共享目标**，它们提升协作与生产力；团队内的**心理安全感（psychological safety）**让成员感到被重视与被理解，从而敢于冒险与创新；定期的**团队建设活动与反馈环节**能强化团队动力、提升整体表现。

### 4.1 心理安全感的七个自检问题

课件引用 APA 的七个问题，可以直接拿来给团队做体检：

1. 如果你在这个团队犯了错，会被记在心里、以后拿来对付你吗？
2. 团队成员能不能把问题和棘手的事摆到桌面上？
3. 成员有时会因为别人“不一样”而排斥他吗？
4. 在这个团队里冒险是安全的吗？
5. 向其他成员求助是不是很难开口？
6. 团队里有人会故意做出削弱大家努力的行为吗？
7. 在这个团队工作，独特的技能与天赋是否被重视并使用？

用法：七个问题各打 1–5 分，最低的那两题就是本周要处理的团队问题。注意这些问题问的是**感受**，不是事实，所以匿名收集比举手表决更真实。

### 4.2 如何培养心理安全感

课件的五个做法都给了可直接照抄的句式：把注意力放在找解法上，问“what can we all do to help solve this problem?”；主动要意见，“I’d love to get your feedback on that idea.”；认真听同事的想法并提出尊重的问题；即使不同意，也要对分享想法的人保持善意与尊重；给反馈时用尊重、经过思考的方式。

> **句式即技能**：这五句可以直接背下来。团队里最缺的往往不是意愿，而是“开口的那句话”。

## 五、学生团队里的典型问题

### 5.1 八种现象

课件列出的现象几乎覆盖所有课程小组：一个人主导团队；有些成员完全被动；一个人干了所有活；某个成员被当成局外人；**ghosting**（失联、不回消息）；感觉自己缺乏必要技能；难以表达自己的意见；有人用了 AI，把最终报告搞砸了。

### 5.2 六个成因

目标不清晰；时间压力；沟通风格不同；对角色与责任理解不清；期待不同；**groupthink**（群体思维：成员不愿挑战他人的意见与想法）。

把现象与成因对上，才知道该改什么：**“一个人干了所有活”**常常不是因为他强，而是因为目标没拆细、角色没定义；**“有人用 AI 搞砸报告”**常常不是技术问题，而是团队从未约定 AI 规则。

| 现象 | 最可能的成因 | 先改什么 |
| --- | --- | --- |
| 一个人主导 | 角色与责任不清 | 把任务拆到人、到日期 |
| 成员被动 / 局外人 | 目标不清、期待不同 | 第一次会议明确目标与分工 |
| 一个人干所有活 | 任务没拆小、没有状态跟踪 | backlog 拆到 3 天以内并设 status meeting |
| ghosting | 时间压力、缺乏跟进机制 | 固定短会 + 明说“失联即视为阻塞，需要上报” |
| 不敢表达 / groupthink | 心理安全感低 | 先用便签或 Miro 匿名写想法再讨论 |
| AI 搞砸报告 | 未约定 AI 使用 | 写清 AI 约定与声明责任 |

## 六、多元文化团队的四类挑战

课件引用 HBR 的框架，把跨文化团队的摩擦归为四类，每一类都给了具体机制：

### 6.1 直接沟通 vs 间接沟通

直接沟通可能被视为粗鲁，于是“冒犯者”被排除在沟通之外；而习惯直接沟通的人，又常常读不懂间接表达。判断标准不是哪种更礼貌，而是**团队是否把两种风格都当作有效表达**。

### 6.2 口音与流利度

课件给了一个很实用的反问：**在某些情况下，书面沟通是不是更有效？**把口头讨论改成共享文档 + 书面评论，可以让非母语成员有时间组织语言，也让结论留痕。

### 6.3 对层级与权威的态度不同

在按地位区别对待的文化里，成员在“扁平团队”里会不舒服。如果他们服从高地位成员，在多数人来自层级文化的团队里会被视为得体；但如果多数人来自平等主义文化，这种行为反而会损害其地位与可信度，甚至带来羞辱。

### 6.4 决策规范冲突

各文化在决策上差异极大，尤其是**该多快做决定**与**事前需要多少分析**。一个团队里同时有人要“先分析清楚再定”、有人要“先定再迭代”，冲突就会出现在每次会议上。

## 七、芬兰职场的四个典型特征

课件引用 Aalto 的材料，列出四条。了解它们不是为了“入乡随俗”，而是为了理解为什么芬兰同学在团队里的默认行为是这样的。

| 特征 | 具体表现 |
| --- | --- |
| 低层级（low hierarchies） | 不论职位，所有人以名字相称；学校里教师也用名字；人人平等；咖啡壶空了，即使你是 CEO 也得自己去煮 |
| 高信任（high trust） | 重视自主与独立决策；通常没有微观管理 |
| 简洁沟通（concise communication） | “芬兰人常常直率、直接、以问题为中心，因此可能显得不礼貌或爱批评”；“做得好的事可以不说、视为理所当然”；“谦逊是核心美德，沉默常被视为金”；偏好快速决策 |
| （课件同页） | 以上三条共同构成“芬兰工作生活的典型特征”，是与多元文化团队对照的基线 |

> **别把“沉默”读成“没意见”**：在低层级 + 简洁沟通的文化里，沉默常常表示“没有问题、可以继续”。如果你在等一个明确的“我同意”，会议会一直开下去。反过来，如果你的文化里沉默表示保留，就要主动说明。

## 八、多元文化团队的四种应对策略

课件引用 HBR 给出四条路径，从轻到重：**Adaptation**（适应）——成员选择适应主流的做事与沟通方式；**Exit**（退出）——离开团队；**Structural intervention**（结构干预）——成员尝试不同的工作方式（改流程、改会议形式、改分工）；**Managerial intervention**（管理干预）——由上级介入。

顺序不是随意的：先尝试适应与结构调整，仍无法解决才退出或上报。对课程小组来说，“上级”是教师或辅导员。

### 九、软件开发中的团队协作

课件把软件开发的协作特点讲得很直白：敏捷开发提供了团队协作的框架、工具与方法；沟通之所以重要，是因为作为团队成员你会大量接收与给出反馈。课件列出的反馈类型包括：**code review**（代码审查）；测试者给开发者的反馈；对 product owner 关于规格不清的反馈；生产环境的缺陷——你会收到 bug reports。

### 9.1 敏捷（agile）

定义：**“Agile is the ability to create and respond to change. It is a way of dealing with, and ultimately succeeding in, an uncertain and turbulent environment.”** 它的核心是**自适应规划（adaptive planning）：在做中学（learning while doing）**。

Agile 是一个伞形术语，覆盖一组协作式软件开发框架，课件举例：**Scrum、Kanban、Scrumban、Extreme Programming (XP)、SAFe (Scaled Agile Framework)**。重点不在框架名字，而在它把注意力放在**做事的人以及他们如何一起工作**：解决方案通过自组织、跨职能团队的协作逐步演化，团队选用适合自身情境的实践。

### 9.2 Scrum

Scrum 是最常见的组织软件开发的方式之一。课件的比喻是：把工作**一小块一小块地**交给团队完成，过程中不断实验与反馈，边做边学、边学边改。

Scrum Team 由三类角色组成：**Product Owner** 负责给 product backlog 排优先级；**Scrum Master** 是团队的 servant-leader（服务型领导，**不告诉团队该做什么**），负责主持/促进会议；**Developers** 为共同目标一起工作，可以包括测试者与设计者。典型团队规模 **6–8 人**；团队内部**没有子团队、没有层级**；它是一个凝聚的整体，一次聚焦一个目标。

| 角色 | 职责（课件原文要点） | 常见误解 |
| --- | --- | --- |
| Product Owner | 给 product backlog 排优先级 | 不是“项目经理”，不派活给人 |
| Scrum Master | 服务型领导；促进会议；不指挥团队 | 不是“组长”，不能决定技术方案 |
| Developers | 为共同目标一起工作，可含测试者、设计者 | 不是“只写代码的人” |

> **拓展：Scrum 的循环**：课件第 18 页只有一张“scrum process”示意图，未给文字。按 Scrum 的通用定义，循环是：backlog 排序 → 选出本轮要做的事项 → 在一个固定长度的迭代（sprint）内完成 → 产出可用的增量 → 回顾并调整。这一段属于背景补充，考试以课件文字为准：记住三角色、6–8 人、无子团队与层级、一次一个目标。

### 9.3 Pair programming（结对编程）

两名开发者在一台电脑上解决同一个问题：**Driver** 写代码；**Navigator / Observer** 审查代码并提出修复与改进的想法；两人**频繁交换角色**。收益是沟通与学习，以及更少的缺陷。

它同时是一种低成本的团队技能训练：讲清思路、接受即时反馈、在不伤自尊的前提下被纠正——这三件事在远程团队里同样要用。

### 十、开始团队作业之前：先谈，再做

### 10.1 必须谈开的期待

课程列出了一串问题，本质是把隐式期待变成显式约定：你们的目标分数是多少？偏好直接还是间接沟通？偏好面谈还是线上？想要一个明确分工的领导，还是扁平分工？风险有哪些、如何缓解？如果有人必须退出，备份方案是什么？团队出现冲突怎么解决？

还有一条专门针对 AI：**讨论你们的 AI 使用与作业的 AI 说明**。如果组内有人反对用 AI、有人想凡事都用 AI，课件给的选项是：**妥协，或者分成新的团队**。这不是玩笑——它比在截止日前夜发现报告是 AI 拼出来的要便宜得多。

### 10.2 设定清晰目标

只问两句：要达成什么？截止什么时候？目标必须能被写成一句可验收的话，例如“11 月 20 日前提交一份 10 页的需求规格，含 5 个用例图，通过教师的形式检查”，而不是“把项目做好”。

### 10.3 团队建设

课件建议做一个 team building activity（课件另给了一份团队建设活动清单作参考）。目的不是娱乐，而是让成员在低风险情境下看到彼此的沟通风格。

### 十一、目标设定之后：backlog 与跟进

课件把执行拆成五步：准备 backlog（也就是 to-do 清单），写清为达成目标需要完成哪些任务；把任务**拆小**——在软件开发中，一个任务通常**少于 3 天**的工作量；把工作分给成员；用**状态会议**跟进，安排一个简短的周期性会议，讨论“做了什么、遇到什么问题”；用工具跟踪进度；再安排一次“一起做点好玩的事”的团队建设。

1. 写出目标（可验收的一句话 + 截止日期）
2. 列 backlog：为达成目标需要完成的所有任务
3. 拆到每个任务 ≤ 3 天工作量
4. 按技能与兴趣分配到人，并写明交付物
5. 为每个任务设状态：Not started / In progress / Done
6. 安排固定的短会（例如每周一 15 分钟）
7. 每次会议只回答：完成了什么、卡在哪里、下一步谁做什么

### 十二、沟通与协作工具

如果当面谈期待让你不舒服，课件建议用**便签或 Miro** 收集所有人的想法：每人用 5 分钟写下自己的想法，然后进入小组讨论。这个“先写后说”的顺序能显著降低表达门槛，也让安静的人的意见进入记录。

工具能帮你的三件事：列出任务；把任务分配给人；通过状态跟踪完成情况（**Not started / In progress / Done**）。课件推荐的免费工具：共享 Excel 或 Word 里的任务清单、**Trello**、**Miro**、线下用便签；沟通工具：**Teams**、**Discord** 等。

| 需求 | 可选工具 | 适用场景 |
| --- | --- | --- |
| 任务清单与状态 | 共享 Excel / Word、Trello、Miro、线下便签 | 课程小组、3–8 人、两周内交付 |
| 想法收集（匿名/并行） | 便签、Miro | 谈期待、做回顾、避免一个人主导 |
| 日常沟通 | Teams、Discord | 远程协作、快速问答 |
| 结对与代码审查 | 共享编辑器 + 语音、代码托管平台的 review 功能 | 编程作业、互相学习 |

### 十三、TL/DR

课件的收尾只有六句：讨论期待；设定清晰目标；倾听；对队友和自己都保持善意与尊重；遇到问题**尽早**沟通并求助；主动提供帮助。这六句没有一句需要工具，也几乎覆盖了本讲所有失败案例。

> **团队发展的四阶段与文化维度**：小组项目卡壳多数符合 Tuckman 四阶段：*forming（客气）→ storming（摩擦）→ norming（定规矩）→ performing（出活）*；storming 期出现分歧是正常信号而不是团队要散，关键是尽早把「怎么决策、怎么分工、怎么联系」写成显式规则。跨国团队里还要注意沟通风格差异：低语境文化（德国、芬兰）期待直说，高语境文化（中国、日本）期待留面子——用书面确认（会议纪要 + 责任人 + 截止日）能同时照顾两边。

### 原版 PPT 图片（SSE 团队协作 PPT）

> **PPT 原图**：以上图片提取自SSE-teamwork (5).pptx的内嵌媒体（已过滤主题装饰小图），文字要点在上方知识精讲中。

### 典型例题与解析

<div class="worked-example" markdown="1">
<div class="example-label">例 1 第一次团队会议只有 60 分钟，怎么开？</div>

**0–10 分钟：自我介绍 + 期待。**每人回答三个问题：目标分数、偏好直接还是间接沟通、偏好面谈还是线上。用便签或 Miro 并行写，避免被最能说的人带节奏。

**10–20 分钟：AI 约定。**读作业页面的 AI 说明；每人说自己打算怎么用 AI；形成一句可执行的约定，例如“允许用 AI 解释报错与做 code review，禁止把 AI 生成的段落直接写进报告；提交前由 X 统一写 Declaration of AI usage”。

**20–30 分钟：定目标。**写出一句可验收的目标 + 截止日期 + 交付物清单。

**30–50 分钟：拆 backlog。**把目标拆成 ≤3 天的任务，逐条分配负责人，标出依赖关系（谁先做、谁等谁）。

**50–60 分钟：定节奏与风险。**约固定短会（时间、时长、平台）；约定失联处理（48 小时无回应即视为阻塞，由谁上报）；指定一个备份人。

**产出：**一页会议记录（目标、分工表、AI 约定、下次会议时间），发到 Teams 频道置顶。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 2 把“做课程项目”拆成可执行 backlog 并跟踪</div>

先写目标：“第 6 周周五前提交 8 页设计文档 + 可运行原型 + 10 分钟演示”。

再拆任务（每条 ≤3 天）：需求访谈提纲（0.5 天）；用例图 5 张（1 天）；领域模型（1 天）；界面草图 3 页（1 天）；原型登录与主流程（2 天）；单元测试（1 天）；文档排版与引用（1 天）；演示脚本与彩排（0.5 天）。

然后把每条放进 Trello 的三列：**Not started / In progress / Done**，卡片上写负责人与截止日。规则：每人同时只有一张卡在 In progress（限制在制品数量），卡住超过 1 天就在频道里说出来。

每次 15 分钟短会只看三件事：昨天完成了哪张卡、今天做哪张、哪张卡被阻塞。会议不讨论技术细节，技术细节另开 30 分钟。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 3 队友连续一周不回消息（ghosting），按什么顺序处理？</div>

**第一步（当天）：**私聊一次，明确问“你还好吗？这周的 X 任务还需要你，什么时候能给？”——先确认是人出了问题还是沟通渠道出了问题。

**第二步（48 小时无回应）：**在团队频道公开 @ 他，并说明影响：“X 任务卡住会导致 Y 延期”，把问题从私人变成团队可见。

**第三步（仍无回应）：**做结构干预——把该任务拆成更小的部分，先由别人接手可做的部分，同时更新 backlog 与截止风险。

**第四步：**按课程规则联系教师或辅导员（管理干预），并保留沟通记录（日期、渠道、内容）。不要替队友“默默做完再抱怨”，那会让评估失真，也会让问题在下一门课重演。

**判断标准：**先归因（能力 / 意愿 / 情境），再选策略；四种策略的顺序是适应 → 结构干预 → 退出 → 管理干预。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 4 让 AI 当 code reviewer，而不是代写（符合本讲规则的做法）</div>

把**自己写的**一段函数贴给 AI，提示词写成：“You are a senior developer reviewing my code. Do not rewrite it. List: (1) three concrete bugs or edge cases; (2) one readability issue; (3) one question that tests whether I understand the logic.”

拿到回复后，逐条自己判断：哪条成立、哪条是误报、怎么改。改完再把 diff 贴回去问“did my fix address issue 1 without breaking anything else?”

这个过程满足三条：代码是你写的；AI 只做审查与解释；你能说出每一处修改的理由。提交时在报告里写清“AI used as a code reviewer for Section 4; all code written and verified by the author”。

</div>

### 团队启动清单（第一次会议前）

- 读完作业页面的 AI 说明，并准备好自己的 AI 使用立场
- 准备三个问题的答案：目标分数、沟通偏好、面谈/线上偏好
- 想好两个风险与对应的缓解办法
- 想好“如果有人退出”的备份方案
- 准备一个 15 分钟能做完的团队建设活动

### 第一次会议产出清单

- 一句可验收的目标 + 截止日期 + 交付物清单
- 一份 AI 使用约定（允许什么、禁止什么、谁写声明）
- backlog：每条 ≤3 天、有负责人、有依赖标注
- 固定短会的时间、时长、平台
- 失联与冲突的处理规则（多久算阻塞、找谁）
- 会议记录已发到共享频道并置顶

### 每周跟进清单

- 每张卡的状态是否更新（Not started / In progress / Done）
- 是否有人同时进行超过一张卡（限制在制品）
- 是否有卡停在同一状态超过 2 天
- 是否有人连续两次会议缺席或无回应
- 本周是否给出过一次具体、尊重的反馈
- 是否有人一直没发言（用便签或文字补充）
