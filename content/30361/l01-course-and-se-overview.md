---
id: 30361/l01-course-and-se-overview
course_id: '30361'
slug: l01-course-and-se-overview
chapter: 第 1 章 导论与过程模型
order: 1
archetype: stem
quality: migrated
title: 第 1 讲 · 课程导论与软件工程概览
subtitle: Course Introduction and Introduction to Software Engineering
tldr: 这是全课的第一讲，把两件事合并起来讲：一是这门课怎么组织、怎么评分、项目要交付什么（原 Lecture 0）；二是软件工程这门学科的基本框架——软件是…
prerequisites:
- 已掌握「软件工程基础」前面章节核心内容
outcomes:
- 用 IEEE 2010 的定义准确说出软件工程是什么，并指出它与「写程序」的区别
- 区分通用产品（generic product）与定制产品（customized product），并判断需求规格由谁拥有
- 说出好软件的四个本质属性，并解释为什么可维护性最关键
- 把任意一个软件系统归入八种应用类型之一，并说明理由
- 在具体情境中识别违反 ACM/IEEE 伦理准则的行为，并指出对应的原则条款
exam_points:
- tier: must
  title: 软件工程的定义（IEEE 2010 三个形容词）、好软件四属性、四项基本活动、通用/定制产
  detail: 软件工程的定义（IEEE 2010 三个形容词）、好软件四属性、四项基本活动、通用/定制产品差异、八种应用类型、ACM/IEEE 八项原则。这些是选择题与简答题的高频点。
- tier: warn
  title: 易错 1
  detail: 把 validation 与 verification 混为一谈。本讲只出现 validation（确认做的是客户要的东西）；verification（是否按规格做对）在第 7 讲才系统对比。
- tier: warn
  title: 易错 2
  detail: 把「可维护性」解释成「系统能正常运行」。可维护性指的是能被修改以适应用户需求变化，与「能跑」无关。
- tier: warn
  title: 易错 3
  detail: 认为伦理只与「违法」有关。课件明确说 ethical behaviour is more than simply upholding the law。
- tier: warn
  title: 进阶
  detail: 能用一个具体案例把「四个驱动力」串起来（需求变 → 技术选型变 → 排期变 → 合同与法规受触碰），是简答题拿满分的关键；第 12 讲的 IBM 案例可以整段引用。
practice:
- id: q1
  prompt: 软件工程与计算机科学、系统工程的区别是什么？请各用一句话说明，并举一个例子。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 计算机科学关注算法与计算的理论基础（如复杂度、可计算性）；软件工程关注在约束下经济地生产可靠软件的全部活动（含管理）；系统工程关注包含硬件、软件、人员与流程的整体系统。例子：证明排序下界属 CS；为医院排班系统定需求与测试计划属 SE；设计机场行李系统（传送带 + 软件 + 人员）属系统工程。
- id: q2
  prompt: 判断：通用产品的需求规格由客户拥有。（对/错，说明理由）
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 错。通用产品的规格由开发者拥有，变更也由开发者决定；定制产品才由客户拥有规格。
- id: q3
  prompt: 某银行要在每天夜间批量处理上百万笔交易并生成对账单，应归入哪种应用类型？若该银行要求「处理失败时不得产生重复扣款」，这属于四属性中的哪一个（或哪几个）？
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 批处理系统（batch processing systems）。「不得重复扣款」首先是可靠性/正确性问题（dependability），同时涉及数据一致性；若失败会造成经济损失，则 dependability 的定义（不得造成经济损失）直接命中。
- id: q4
  prompt: 写出软件生产的四项基本活动，并说明在瀑布模型中它们的排列方式。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: specification → development → validation → evolution，瀑布模型把它们排成严格顺序，且每个阶段完成后才进入下一阶段，阶段之间没有反馈路径（第 2 讲详述其代价）。
- id: q5
  prompt: 情境设计：你所在的团队要为一家医院开发预约系统，客户提出「下个月必须上线」。请列出至少三项你会用来判断「该不该答应」的工程依据（提示：从四属性、驱动力、过程活动角度）。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 可用的依据包括：需求是否已明确到可验收（否则规格活动无法完成）；上线日期与验证活动所需时间是否冲突（验证不可跳过）；系统的 dependability 要求（医疗场景失效代价高，不能以「先上线」妥协）；团队能力与资源约束（competence 与 constraints）；变更由谁决策（定制产品由客户决策，但工程判断必须独立）。
glossary:
- en: software engineering
  zh: 软件工程
  note: The application of a systematic, disciplined, quantifiable approach to the development, operation and maintenance of software.
- en: generic product
  zh: 通用产品
  note: Stand-alone system marketed and sold to any customer; the developer owns the specification.
- en: customized product
  zh: 定制产品
  note: Software commissioned by a specific customer; the customer owns the specification.
- en: maintainability
  zh: 可维护性
  note: Software can evolve to meet changing customer needs.
- en: dependability
  zh: 可靠性（含安全）
  note: Reliability, security and safety; no physical or economic damage on failure.
- en: acceptability
  zh: 可接受性
  note: Understandable, usable and compatible with other systems the users rely on.
- en: software specification
  zh: 软件规格
  note: Defining what the system should do and the constraints on its operation.
- en: software validation
  zh: 软件验证
  note: Checking that the software is what the customer requires.
- en: software evolution
  zh: 软件演化
  note: Modifying software to reflect changing customer and market requirements.
- en: heterogeneity
  zh: 异构性
  note: Systems must operate as distributed systems across different types of device and network.
- en: embedded control system
  zh: 嵌入式控制系统
  note: Software that controls and manages hardware devices; numerically the most common type.
- en: system of systems
  zh: 系统的系统
  note: A system composed of a number of other software systems.
- en: confidentiality
  zh: 保密
  note: Respect client confidentiality even without a signed agreement.
- en: computer misuse
  zh: 计算机误用
  note: Using technical skills to misuse other people’s computers, from trivial to serious.
sources:
- file: 07_Week 1/1_SE - Lecture 0 - 2026.pdf
  pages: p1–p7
  note: 课程人员、教学目标、每周讲座与作业形式、6 ECTS 工作量
- file: 07_Week 1/1_SE - Lecture 0 - 2026.pdf
  pages: p8–p15
  note: 模块日程、评分结构与等级、作业截止、课程项目目的与教材
- file: 07_Week 1/1_SE - Lecture 0 - 2026.pdf
  pages: p16–p25
  note: 软件的经济现实、软件失败的两类原因、两个软件工程定义、四个驱动力
- file: 08_Week 2/2_SE - Lecture 1 - 2026.pdf
  pages: p5–p10
  note: 软件定义、软件类型、通用与定制产品、规格归属
- file: 08_Week 2/2_SE - Lecture 1 - 2026.pdf
  pages: p11–p15
  note: 四个本质属性、IEEE 定义、软件工程史、工程学科与「所有方面」
- file: 08_Week 2/2_SE - Lecture 1 - 2026.pdf
  pages: p16–p22
  note: 四项过程活动、四个一般问题、多样性、八种应用类型
- file: 08_Week 2/2_SE - Lecture 1 - 2026.pdf
  pages: p23–p32
  note: 职业伦理、四项专业责任、ACM/IEEE 八项原则与准则依据
- file: 08_Week 2/2_SE - Lecture 1 - 2026.pdf
  pages: p33–p34
  note: Key points 汇总
- file: 08_Week 2/1_Why Software Is Easting The World.pdf
  pages: p1–p6
  note: 软件重塑经济的论据、启动成本下降、三类挑战（拓展阅读）
- file: （跳过）07_Week 1/3_Honor code
  pages: 全篇
  note: 课程诚信政策（考试纪律），属行政页，未纳入讲义
- file: （拓展）
  pages: —
  note: 软件吞噬世界的成本对比（15 万美元/月 → 1500 美元/月）与 Borders/Amazon 案例属背景补充，不构成考点
- file: （跳过）07_Week 1/2_Exercise Sessions
  pages: 全篇
  note: 练习课时间地点与项目启动安排，属行政页
---

### 1.1 这门课怎么组织、怎么算分

课程是 6 ECTS。按芬兰学制，1 ECTS 对应 27 小时工作量，因此全课约 6 × 27 = 162 小时；课程跨度约 14 周，平均每周约 10 小时。课件的建议很直接：**每周持续投入，不要期末突击**。

评分结构（Lecture 0 与 Lecture 1 的幻灯片一致）如下：

| 考核项 | 占比 | 说明 |
| --- | --- | --- |
| 每周个人作业 + 同伴评审（3:1） | 20% | 11 次个人作业，周一 10:00 前提交；同伴评审周日 23:59 前提交 |
| 每周课堂小测 | 10% | 随堂测验，基于教材第 10 版全球版 |
| 出勤加分 | 5% | 课堂参与 |
| 每周校内练习 | 10% | Exercise Sessions，案例讨论与小组任务 |
| 课程项目（报告 + 演示） | 25% | 三次提交：项目提案、状态报告 + 5 分钟 pitch、终期报告 + 7 分钟 pitch |
| 客座讲座 | 5% | Guest Lecture |
| 期末考试 | 30% | 闭卷笔试（pen and paper） |

幻灯片另有一条容易被忽略的硬性规定：**课程项目与期末考试各需至少 50 分**（表中标 * 的两项）。也就是说，总分再高，项目或期末不及格仍然不能通过。评分等级为 5 = 85–100%、4 = 75–84%、3 = 65–74%、2 = 55–64%、1 = 45–54%、0 = 0–44%。

课程项目只写**需求规格说明书**，不要求写代码。课件原话是：

“The purpose of the project is to create requirements specification document for a software product … You do not need to code/develop anything.”（项目的目的是产出一份软件产品的需求规格说明书……你不需要写任何代码。）

教材是 Ian Sommerville 的《Software Engineering》第 10 版全球版，所有小测与练习都基于该版本；Moodle 每周另配阅读与视频材料。

### 1.2 软件是什么

课件给出的定义是：

“Computer programs and associated documentation. Software products that may be developed for a particular customer or may be developed for a general market.”（计算机程序及与之相关的文档。软件产品既可以是为特定客户开发的，也可以是为通用市场开发的。）

这句话有两个要点。第一，**软件 = 程序 + 文档**，不是只有可执行文件；第二，软件产品按「为谁开发」分成两类，这一点直接决定需求由谁说了算（见 1.3）。

软件按用途可分为五种：

| 类型 | 作用 | 例子 |
| --- | --- | --- |
| 系统软件 system software | 管理硬件、提供运行平台 | 操作系统、设备管理程序 |
| 应用软件 application software | 完成用户的具体任务 | 办公软件、订票系统 |
| 中间件 middleware | 连接不同系统、屏蔽异构性 | 应用服务器、消息队列 |
| 驱动软件 driver software | 让操作系统控制具体硬件 | 打印机驱动、显卡驱动 |
| 编程软件 programming software | 辅助开发与调试 | 汇编器、编译器、调试器、解释器 |

课件还补充了一个有趣的观点：软件具有「自然性」（naturalness）——它由人在各种约束下写成，因而和自然语言一样具有重复性与可预测性（Hindle 等，《On the naturalness of software》，Communications of the ACM，2016）。这不是考点，但它解释了为什么代码补全、代码克隆检测这类技术能奏效。

### 1.3 通用产品与定制产品：规格归谁所有

这是本节最容易被低估、但在项目与考试中反复出现的区分。

| 维度 | 通用产品 generic products | 定制产品 customized products |
| --- | --- | --- |
| 定义 | 独立系统，卖给任何愿意购买的客户 | 受特定客户委托、满足其自身需求 |
| 例子 | 图形软件、项目管理工具、CAD、牙医预约系统 | 嵌入式控制系统、空管软件、交通监控系统 |
| 规格由谁拥有 | 开发者（developer）拥有「软件该做什么」的规格 | 客户（customer）拥有规格 |
| 变更由谁决定 | 开发者决定是否以及如何变更 | 客户决定需要哪些变更 |

课件原文：“The specification of what the software should do is owned by the software developer and decisions on software change are made by the developer.”（通用产品的规格归开发者所有，变更决策由开发者做出。）定制产品则相反：规格归客户，变更也由客户决定。

> **常见误解**：很多同学把「定制产品」理解成「界面可以定制」或「可以配置」。这里的定制指的是由一个特定客户委托、为其自身业务专门开发，因此需求来源单一、验收标准由该客户掌握。SaaS 产品即使允许换主题，只要规格由厂商拥有，仍然是通用产品。

### 1.4 好软件的四个本质属性

课件列出四个 essential attributes，并且给出了英文定义，考试常要求逐条解释：

| 属性 | 英文定义（课件原句） | 中文解释 |
| --- | --- | --- |
| 可维护性 maintainability | Software should be written in such a way so that it can evolve to meet the changing needs of customers. | 软件应能被修改以适应用户需求变化。课件强调这是 critical attribute，因为业务环境变化使软件变更不可避免。 |
| 可靠性与安全性 dependability and security | Software dependability includes a range of characteristics including reliability, security and safety. Dependable software should not cause physical or economic damage in the event of system failure. | 包含可靠性、安全性（security）与功能安全（safety）。系统失效时不得造成人身或经济损失，恶意用户不得访问或破坏系统。 |
| 效率 efficiency | Software should not make wasteful use of system resources such as memory and processor cycles. | 不浪费内存与处理器周期，包括响应速度、处理时间、内存占用等。 |
| 可接受性 acceptability | Software must be acceptable to the type of users for which it is designed. This means that it must be understandable, usable and compatible with other systems that they use. | 对目标用户而言可理解、可使用，并与其使用的其他系统兼容。 |

为什么可维护性被放在第一位？因为软件成本的大头在投入使用之后。课件反复强调：“software costs more to maintain than it does to develop”（维护比开发更贵），第 8 讲会用 2 到 100 倍这个量级再展开。

> **记忆方法**：四个属性可以记成「改得动、靠得住、跑得省、用得顺」：maintainability 改得动，dependability & security 靠得住，efficiency 跑得省，acceptability 用得顺。

### 1.5 软件工程的定义

课件给了两个定义，考试可能要求同时写出并比较：

Definition 1：“[SE is] the establishment and use of sound engineering principles in order to obtain economically software that is reliable and works efficiently on real machines.”（建立并使用可靠的工程原则，以便经济地获得在真实机器上可靠、高效运行的软件。）

Definition 2（IEEE）：“Software engineering: (1) The application of a systematic, disciplined, quantifiable approach to the development, operation, and maintenance of software; that is, the application of engineering to software. (2) The study of approaches as in (1).”（把系统化、守纪律、可度量的方法应用于软件的开发、运行与维护，即把工程用于软件；以及对上述方法的研究。）

IEEE 定义里有三个形容词值得拆开：**systematic**（有章法，不是凭灵感）、**disciplined**（守纪律，按既定流程执行）、**quantifiable**（可度量，能用数据说话）。第 10 讲的质量度量、第 9 讲的估算，都是「quantifiable」的具体化。

课件还给出一个更贴近实践的四段式定义：软件工程**满足客户需求**，**通过应用系统化、可度量的过程**，**进行软件产品与服务的开发与演化**，**并受资源及其他外部约束的限制**。这四段正好对应四个驱动力（见 1.6）。

最后是「工程学科」的完整表述：

“Software engineering is an engineering discipline that is concerned with all aspects of software production from the early stages of system specification through to maintaining the system after it has gone into use.”（软件工程是一门工程学科，关注从系统规格的早期阶段直到系统投入使用后维护的软件生产的所有方面。）

课件对这句话作了两点解释：**engineering discipline** 指在组织与财务约束下，用恰当的理论与方法解决问题；**all aspects of software production** 指不只是技术开发过程，还包括项目管理，以及支撑软件生产的工具与方法的开发。

> **易错**：把软件工程等同于「编程」是最常见的错误。编程只是 development 活动的一部分；规格、验证、演化，以及项目管理、配置管理、质量管理，都属于软件工程。

### 1.6 四个驱动力：改一个，动全身

课件用一张图说明项目的四个力：**客户与用户**（customers, users）、**约束与情境**（constraints, context）、**产品与技术**（products, technology）、**过程与团队**（processes, teams）。关键结论是：

“A significant change related to any one of them affects all aspects of a project.”（其中任何一个发生显著变化，都会影响项目的所有方面。）

四者的关系可以记成一句话：**需求驱动、约束施压、产品被构建、过程去满足**。例如客户临时要求支持离线模式（需求变），会牵动技术选型（产品与技术）、排期与人力（过程与团队），并可能触碰合同与法规（约束与情境）。第 12 讲 IBM 案例中「开发末期插入 4000 万美元需求」就是这条规律的教科书式演示。

### 1.7 软件工程的历史坐标

课件用一条时间轴把软件工程史串起来，理解这条线有助于解释「为什么会有今天这些方法」：

| 年代 | 标志事件 | 意义 |
| --- | --- | --- |
| 1942 | Konrad Zuse 的 Plankalkül | 第一个高级程序设计语言 |
| 1947 | Kathleen Booth 的 ARC2 汇编语言 | 汇编语言出现，机器指令可被符号化表达 |
| 1950–1960 | AUTOCODE（Glennie, 1952）、FORTRAN（Backus, 1957）、ALGOL（Perlis, 1958）、COBOL（Hopper, 1959）、LISP（McCarthy, 1959） | 高级语言家族成型，后来的 Pascal、Ada、C、Java 都源自 ALGOL 一脉 |
| 1960–1970 | 软件危机（software crisis）：复杂度上升、成本超支、交付延期；结构化程序设计（Böhm & Jacopini, 1966） | 「写程序」第一次被当作需要工程方法的问题 |
| 1970–1980 | 软件危机延续；面向对象（OOP）引入；通过 SSADM 推广 SDLC | 过程模型与结构化方法成为主流 |
| 1980–1990 | 美国国防部 1985 年采用瀑布模型；Python（van Rossum, 1989） | 瀑布成为官方标准流程 |
| 1990–2000 | XP（Beck）、Ruby（Matsumoto, 1993）、PHP（Lerdorf, 1994）、Scrum（Schwaber, 1995）、Java（Gosling, 1995）、JavaScript（Eich, 1995）、UML（Booch, 1997）；互联网兴起 | 轻量方法与面向对象建模同时爆发 |
| 2000–2010 | Y2K 问题；轻量方法；敏捷宣言（2001，17 位实践者） | 敏捷从边缘实践变成行业主流 |
| 2010–2020 | SOA、云计算、AI4SE 与 SE4AI、LLM | 软件既是被工程化的对象，也成为工程化的工具 |
| 2020–2030 | 「你有机会塑造 SE 的版图」 | 课件把这一段留给学生 |

注意「软件危机」出现两次（1960s 与 1970s），说明它不是一次事件，而是一种长期状态：需求越来越复杂，而方法跟不上。第 2 讲的所有过程模型，都是对这场危机的不同回应。

### 1.8 软件生产的四项基本活动

这是全课出现频率最高的四个词，必须能背出英文并解释：

| 活动 | 英文定义（课件原句） | 产出 |
| --- | --- | --- |
| 软件规格 software specification | Customers and engineers define the software that is to be produced and the constraints on its operation. | 需求文档 / SRS |
| 软件开发 software development | The software is designed and programmed. | 设计文档 + 可执行系统 |
| 软件验证 software validation | The software is checked to ensure that it is what the customer requires. | 测试报告、缺陷记录 |
| 软件演化 software evolution | The software is modified to reflect changing customer and market requirements. | 新版本、补丁 |

关键的一句话是：这四项活动**存在于所有软件过程中**，区别只在于它们如何被编排。瀑布模型把它们排成顺序，增量开发把它们交织在一起（第 3 讲详述）。

### 1.9 影响软件的一般问题与应用类型

课件列出四个 general issues：

- **异构性 heterogeneity**：系统要在包含不同计算机与移动设备的网络上以分布式方式运行。
- **业务与社会变化 business and social change**：新兴经济体发展与新技术出现，使业务与社会变化极快，必须能改旧软件、快速造新软件。
- **安全与信任 security and trust**：软件与生活各方面交织，必须可被信任。
- **规模 scale**：从可穿戴设备中的极小嵌入式系统，到服务全球的互联网级云系统。

因为问题多样，课件强调「软件工程多样性」：**没有一套放之四海皆准的技术**；方法与工具的选择取决于应用类型、客户需求、团队背景。

八种应用类型（考试常以「给一个系统，判断属于哪类」的形式出现）：

| 应用类型 | 英文要点 | 典型例子 |
| --- | --- | --- |
| 独立应用 stand-alone applications | 在本机运行，包含全部功能，不需联网 | PC 上的图像处理软件 |
| 交互式事务型应用 interactive transaction-based applications | 在远端执行，用户通过终端访问 | 电子商务网站 |
| 嵌入式控制系统 embedded control systems | 控制和管理硬件设备；数量上可能多于任何其他类型 | 家电控制器、汽车 ECU |
| 批处理系统 batch processing systems | 大批量处理输入、生成对应输出 | 工资结算、账单生成 |
| 娱乐系统 entertainment systems | 主要供个人娱乐 | 游戏、流媒体播放器 |
| 建模与仿真系统 systems for modeling and simulation | 由科学家与工程师开发，模拟物理过程或情境，含大量相互作用的独立对象 | 气象模拟、流体仿真 |
| 数据采集系统 data collection systems | 用传感器从环境采集数据并送往其他系统处理 | 环境监测网 |
| 系统的系统 systems of systems | 由若干其他软件系统组合而成 | 智慧城市平台 |

### 1.10 职业伦理：不只是守法

课件明确指出：软件工程涉及的责任超出技术技能；工程师必须以诚实、负责任的方式行事，才能被当作专业人士尊重；伦理行为「more than simply upholding the law」，还要遵循一套道德上正确的原则。

四项专业责任：

| 责任 | 英文表述 | 含义 |
| --- | --- | --- |
| 保密 confidentiality | Respect the confidentiality of employers or clients irrespective of whether a formal confidentiality agreement has been signed. | 即使没有签保密协议，也应尊重雇主与客户的机密。 |
| 胜任力 competence | Should not misrepresent their level of competence; should not knowingly accept work which is not within their competence. | 不夸大自己的能力；不明知超出能力仍接下工作。 |
| 知识产权 intellectual property rights | Be aware of local laws governing patents, copyright; ensure the IP of employers and clients is protected. | 了解专利、版权等地方法律，保护雇主与客户的知识产权。 |
| 计算机误用 computer misuse | Should not use technical skills to misuse other people’s computers. | 从上班时间打游戏到传播病毒，都属于误用。 |

ACM/IEEE 软件工程职业道德准则包含八项原则，按对象排列，非常好记：

1. **Public**：与公众利益保持一致。
2. **Client and Employer**：以客户与雇主的最佳利益行事，但须与公众利益一致。
3. **Product**：确保产品及其修改达到可能的最高专业标准。
4. **Judgment**：在专业判断中保持正直与独立。
5. **Management**：管理者应支持并推广合乎伦理的开发与维护管理方式。
6. **Profession**：增进职业的正直与声誉，与公众利益一致。
7. **Colleagues**：公平对待同事并给予支持。
8. **Self**：终身学习，并推动职业实践的伦理取向。

课件还解释了准则的必要性（rationale）：计算在商业、工业、政府、医疗、教育、娱乐与社会中居于核心且日益重要的地位；软件工程师因此有大量「行善或致害」的机会，所以必须承诺让软件工程成为有益且受尊重的职业。准则分「短版」（aspirations，高层抱负）与「长版」（clauses，具体条款）：没有抱负，条款会变成琐碎的法律条文；没有条款，抱负会变成空洞的口号。

> **必考提醒**：八项原则的顺序（Public → Client and Employer → Product → Judgment → Management → Profession → Colleagues → Self）本身就是考点，常以「第 3 项是什么」「哪一项涉及终身学习」的形式出现。

### 1.11 为什么软件在「吞噬世界」

Andreessen 2011 年的文章是本讲的拓展阅读，用来回答一个朴素的问题：既然软件无处不在，为什么还要强调「工程化」？

他的核心论断是：我们正处在一场技术与经济的巨变中，软件公司正在接管大片经济领域；从电影到农业到国防，越来越多业务由软件运行、以在线服务交付。原因不是商业模式，而是**技术条件终于齐备**：宽带用户从十年前的约 5000 万增至 20 亿以上，未来十年至少 50 亿人将拥有智能手机；而启动成本急剧下降——2000 年在 Loudcloud 上运行一个基础互联网应用约需每月 15 万美元，今天在 Amazon 云上运行同样的应用约需每月 1500 美元。

他给的证据后来大多成了常识：Borders 2001 年把线上业务交给 Amazon，最终破产，而全球最大书店 Amazon 本质是一家软件公司；Netflix 击溃 Blockbuster；音乐、游戏、摄影、招聘、电信、汽车、零售物流（Wal-Mart、FedEx）、金融、农业、国防，都在被软件重写；医疗与教育在他看来是下一批。

但他也列出三项挑战：一是所有新公司都在经济逆风中创建；二是大量劳动者缺乏参与软件革命所需的教育与技能，而企业又极度缺人；三是新公司必须证明自己的价值——建立文化、取悦客户、建立竞争优势。

把这篇与 1.4、1.5 连起来看，结论很清楚：**软件越重要、规模越大、可靠性要求越高，「靠手艺写代码」就越不够用**。这正是软件工程存在的理由。

## 典型例题与解析

<div class="worked-example" markdown="1">
<div class="example-label">例 1 判断产品类型与规格归属</div>

情境：某医疗器械公司委托一家软件公司，为其新型输液泵开发控制软件；同一家软件公司另有面向所有医院销售的排班系统。请判断两者的产品类型，并说明需求规格与变更由谁决定。

**分析：**先看「为谁开发」。输液泵控制软件是为一个特定客户（医疗器械公司）专门开发、满足其自身产品需求，属于**定制产品**；排班系统是打包销售给任何愿意购买的医院，属于**通用产品**。

再看规格归属。定制产品的规格由客户拥有，客户决定需要哪些变更——课件原句是 “The specification of what the software should do is owned by the customer”。通用产品的规格由开发者拥有，由开发者决定是否变更。

最后看后果：定制产品的验收标准写在合同与 SRS 里，需求变更要走变更单（第 4 讲）；通用产品要做市场调研、自己判断哪些功能值得做，需求来自产品经理而非单一客户。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 2 把系统归入应用类型</div>

情境：某城市在地铁站、公交站部署了数千个传感器，实时采集客流与环境数据，汇总到中心平台做拥堵预测，并把预测结果推送给另一个调度系统。请归类并说明理由。

**分析：**第一步看数据来源——系统通过一组传感器从环境中采集数据，这是 data collection system 的定义特征；第二步看输出——数据被送往其他系统处理，而不是直接面向终端用户；第三步看整体结构——它由采集子系统、分析子系统、调度接口组合而成，符合 systems of systems 的「由若干其他软件系统组成」。

因此最准确的描述是：**以数据采集系统为核心的系统的系统**。若题目只允许选一个，选 data collection systems，并把「与其他系统集成」作为补充说明。

**通用思路：**先判「数据/事件由谁产生」，再判「是否有硬件控制」，再判「是否由多个独立系统组合」，最后判「是否面向个人娱乐」。四步足以覆盖八类。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 3 伦理判断：客户要求「先上线，缺陷以后再说」</div>

情境：你负责的定制产品已通过内部测试，但你知道一个边界条件下会导致数据丢失。客户要求按期上线，并说「出了问题我们自己承担」。你该怎么做？请用 ACM/IEEE 原则说明。

**分析：**第一步识别受影响方——用户（病患、乘客等最终使用者）、客户、雇主、公众。第二步匹配原则：**Product** 要求产品达到最高专业标准，明知有数据丢失缺陷仍交付不符合；**Public** 要求与公众利益一致，若缺陷可能造成人身或经济损失，公众利益优先；**Judgment** 要求保持专业判断的独立，不能因商业压力放弃技术判断；**Client and Employer** 要求以客户最佳利益行事——短期上线未必是客户的最佳利益，声誉与法律责任才是。

第三步给出行动：书面记录缺陷、影响范围与复现条件；提出可选方案（限制功能上线、加临时校验、灰度发布、延期）；把决定提交给有权限的人并留痕；若被要求隐瞒，则援引 Professional 与 Public 两条原则拒绝。

**注意：**「客户说他们承担」不能免除工程师的责任，这是课件所说 ethical behaviour is more than upholding the law 的具体含义。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 4 算一算工作量</div>

情境：课程为 6 ECTS。若你每周只能投入 6 小时，14 周共投入多少小时？与课程要求相差多少？

**解：**课程要求 6 × 27 = 162 小时。你的投入为 6 × 14 = 84 小时。差额 162 − 84 = 78 小时，仅达要求的 84/162 ≈ 52%。

**结论：**每周约需 10 小时（162 ÷ 14 ≈ 11.6，课件取整为 10）。这类计算题的关键是先统一口径——ECTS 是「工作量」而非「课时」。

</div>

## 分析一个软件系统的清单

1. 判定产品类型：为特定客户开发（定制）还是面向市场销售（通用）
2. 判定规格归属与变更决策权：客户还是开发者
3. 判定应用类型：本机／事务型／嵌入式／批处理／娱乐／仿真／采集／系统的系统
4. 对照四属性逐条评估：可维护、可靠安全、效率、可接受
5. 对照四项活动检查项目是否覆盖规格、开发、验证、演化
6. 识别四个驱动力中当前最不稳定的一项，评估其对排期与范围的影响
7. 做一次伦理扫描：保密、胜任力、知识产权、计算机误用，以及八项原则中受影响最大的两三项
