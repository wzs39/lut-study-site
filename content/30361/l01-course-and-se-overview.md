---
id: 30361/l01-course-and-se-overview
course_id: "30361"
slug: l01-course-and-se-overview
chapter: 第 1 章 导论与过程模型
order: 1
archetype: stem
quality: handcrafted
title: 第 1 讲 · 课程导论与软件工程概览
subtitle: Course Introduction, Software Attributes, Engineering Drivers & Ethics
tldr: 掌握 CT60A4050 考核规则、通用与定制产品差异、好软件四属性、四驱动力及 ACM/IEEE 职业伦理。
prerequisites:
  - 具备至少一门编程语言的基础程序设计经验（如 Python 或面向对象编程）
  - 了解基本的计算机系统组成与算法逻辑概念
outcomes:
  - 依据 CT60A4050 课程大纲规划 6 ECTS 学习节奏并避开课程项目与期末双 50% 及格红线
  - 用 IEEE 2010 定义区分软件工程与单纯编程及计算机科学、系统工程的边界
  - 区分通用产品与定制产品的需求规格归属及变更决策权
  - 运用好软件四本质属性、四项基本活动与八种应用类型分析真实软件系统
  - 依据四项专业责任与 ACM/IEEE 八项伦理准则判定并处理工程伦理冲突
exam_points:
  - tier: must
    title: IEEE 2010 软件工程定义与学科边界
    detail: IEEE 2010 强调三个核心词：**systematic（系统化）**、**disciplined（守纪律）**、**quantifiable（可度量）**，覆盖开发、运行与维护全过程；软件工程不仅包含编程，还涵盖规格、验证、演化、项目管理与工具支撑，区别于偏重计算理论的计算机科学（CS）与涵盖硬件/人员/流程的系统工程（SEng）。
  - tier: must
    title: 通用产品（Generic）vs 定制产品（Customized）
    detail: 通用产品面向公开市场销售，**开发者**拥有规格并决定变更（如 CAD、SaaS 办公软件）；定制产品受特定客户委托开发，**客户**拥有规格并决定变更（如空管系统、医院定制控制软件）。可配置界面并不改变通用产品的规格归属。
  - tier: must
    title: 好软件四本质属性与四项基本过程活动
    detail: 四本质属性为**可维护性（Maintainability，最关键）**、**可靠性与安全性（Dependability & Security）**、**效率（Efficiency）**、**可接受性（Acceptability）**；四项基本活动为**规格（Specification）→ 开发（Development）→ 验证（Validation）→ 演化（Evolution）**，存在于所有过程模型中。
  - tier: must
    title: 工程四驱动力联动规律与八种应用类型
    detail: "**客户与用户**、**约束与情境**、**产品与技术**、**过程与团队**四股力量高度耦合，任一维度的显著变化都会波及项目全局。八种应用类型包括独立应用、交互式事务型、嵌入式控制（数量最多）、批处理、娱乐、建模仿真、数据采集及系统的系统（Systems of Systems）。"
  - tier: warn
    title: Validation 与 Verification 区分及伦理底线
    detail: 本讲侧重 **Validation**（确认软件是否满足客户真实需求），**Verification**（核对是否按规格实现）将在第 7 讲系统展开；职业伦理不仅限于“不违法”（more than simply upholding the law），即使未签保密协议也须履行保密、胜任力、IP 保护与防计算机误用四项责任。
  - tier: warn
    title: CT60A4050 课程项目与考核双门槛红线
    detail: 全课 6 ECTS（162 小时、约 14 周），课程项目只产出需求规格说明书（SRS）而**不写代码**；总评中课程项目（25%*）与闭卷期末考试（30%*）均设有**最低 50 分门槛**，单项不达标则整门课不通过。
practice:
  - id: q1
    prompt: 软件工程与计算机科学（CS）、系统工程（Systems Engineering）的核心关注点有何不同？请各举一个典型工程活动说明。
    hint: 分别从“理论基础 vs 经济可控的软件生产 vs 软硬件与人员流程整体系统”三个抽象层次作对比。
    answer: 计算机科学关注计算理论、算法复杂度与可计算性（例如证明比较排序的下界）；软件工程关注在组织和预算约束下，采用系统化、守纪律、可度量的方法经济地生产并维护可靠软件（例如为医院预约系统制定需求规格、测试策略与迭代排期）；系统工程关注包括硬件、软件、人员与业务流程在内的整体计算机化系统（例如设计机场行李分拣系统中的传送带机械、嵌入式软件与调度员操作规程）。
  - id: q2
    prompt: 判断正误并说明理由：“一款面向全国诊所销售的牙科预约 SaaS 软件支持各诊所自定义 logo 与营业时间，因此它属于定制产品（Customized Product），其需求变更由单家诊所决定。”
    hint: 区分“界面/参数可配置”与“规格所有权及受众范围”的本质差异。
    answer: 错误。该系统面向任意愿意购买的诊所公开销售，属于通用产品（Generic Product）。通用产品的核心判据是软件规格（What the software should do）由**开发者**拥有，功能演进与变更决策也由开发者掌握；允许客户在预设范围内配置 logo 或营业时间，并不等于客户拥有产品规格所有权。
  - id: q3
    prompt: 某城市地铁部署了数千个温湿度与客流传感器，数据经中心平台汇聚并预测拥堵后，实时推送给列车调度系统。请判断该系统所属的应用类型，并说明好软件四属性中最关键的一项是什么。
    hint: 先识别“传感器采集 + 跨系统组合”特征，再依据后期成本规律定位最关键的本质属性。
    answer: 该系统以**数据采集系统（Data Collection System）**为核心，同时因为由采集端、预测分析平台与列车调度系统等多个独立软件系统集成而成，整体上构成**系统的系统（System of Systems）**。在好软件四属性中，最关键的是**可维护性（Maintainability）**，因为业务环境、硬件传感器与调度接口持续变化，且软件投入使用后的维护成本远高于初始开发成本（占全生命周期大头）。
  - id: q4
    prompt: 一款医院预约软件即将按原定日期上线，但开发团队刚发现一个在特定并发边界下会导致预约记录静默丢失的缺陷。客户方负责人表示“先上线赶工期，出问题我们自己承担”。请依据 ACM/IEEE 职业道德准则分析工程师应如何应对。
    hint: 从 Public、Product、Judgment、Client and Employer 四项原则切入，区分法律免责与职业伦理责任。
    answer: 工程师不能同意带致命数据丢失缺陷直接上线。依据 ACM/IEEE 准则：① **Public（公众利益）**：医疗场景数据丢失可能危害患者就诊与安全，公众利益高于商业进度；② **Product（产品质量）**：工程师有责任确保产品达到最高专业标准；③ **Judgment（独立判断）**：必须在专业技术判断上保持正直与独立，不能因客户施压放弃质量底线；④ **Client and Employer（客户最佳利益）**：带病上线造成的信任崩塌与事故追责从长远看同样损害客户利益。正确做法是书面记录缺陷复现路径与影响面，提供限制并发路径、临时校验或延期修复等备选方案，交由有权决策者正式签字留痕，并拒绝隐瞒缺陷。
  - id: q5
    prompt: 结合 CT60A4050 评分规则与学习工作量，计算：6 ECTS 对应多少总学时？若某同学平时个人作业（20%）、小测（10%）、练习课（10%）、出勤（5%）与客座讲座（5%）拿满 50 分，但课程项目（25%）得 40/100、期末考试（30%）得 60/100，最终能否通过课程？
    hint: 分别核算总加权分与课程结构中标有星号（*）的单项最低分数门槛。
    answer: 按芬兰 LUT 学制（1 ECTS = 27 小时），6 ECTS 对应 6 × 27 = **162 小时**（跨 14 周约 10 小时/周）。该同学加权总分为 50 + 25×0.40 + 30×0.60 = 50 + 10 + 18 = **78 分**，表面上达到 4 等级分数线；但依据 CT60A4050 考核红线，课程项目（25%*）与期末考试（30%*）**均要求单项至少达到 50 分（50%）**。因其课程项目仅 40 分未达 50 分门槛，最终判定为**不通过（0 = Failed）**。
  - id: q6
    prompt: 客户要求“在原定预算和下月上线时间不变的前提下，新增离线本地存储与多端冲突合并功能”。请运用“工程四驱动力”模型分析该变更将如何波及项目全局。
    hint: 围绕“客户与用户、产品与技术、过程与团队、约束与情境”四个节点追踪连锁反应。
    answer: 工程四驱动力中任一节点发生显著变化都会牵动全盘：① **客户与用户（需求源）**：提出离线同步与冲突解决新期望；② **产品与技术**：被迫引入本地数据库、变更追踪与冲突解决算法，架构复杂度跃升；③ **过程与团队**：需重做规格评审、集成测试与冲突场景验证，开发团队原排期与技能结构承压；④ **约束与情境**：工期锁死在“下月”且预算不变，导致技术可行性与合同条款剧烈冲突。若不调整工期/预算或削减其他范围，系统可靠性与可维护性将直接失守。
glossary:
  - en: Software Engineering (IEEE 2010)
    zh: 软件工程
    note: 将系统化、守纪律、可度量的方法应用于软件的开发、运行与维护及对其研究。
  - en: Generic vs Customized Product
    zh: 通用产品与定制产品
    note: 通用产品面向大众市场，开发者掌握规格；定制产品受特定客户委托，客户掌握规格。
  - en: Maintainability
    zh: 可维护性
    note: 软件能够演化以适应不断变化的客户需求的程度，被视为最核心的本质属性。
  - en: Dependability & Security
    zh: 可靠性与安全性
    note: 涵盖可靠性（Reliability）、信息安全（Security）与功能安全（Safety），失效不得致损。
  - en: Acceptability
    zh: 可接受性
    note: 目标用户觉得软件可理解、易使用，且与其日常依赖的其他系统兼容。
  - en: Software Specification
    zh: 软件规格
    note: 客户与工程师共同定义系统应提供的功能及运行、开发约束的活动。
  - en: Software Validation
    zh: 软件确认
    note: 核查所构建的软件是否符合客户真正想要的结果。
  - en: Heterogeneity
    zh: 异构性
    note: 系统需在包含不同硬件、操作系统与移动终端的分布式网络上协同运行。
  - en: Embedded Control System
    zh: 嵌入式控制系统
    note: 控制并管理物理硬件设备的软件，在现实数量上通常是最多的一类软件。
  - en: System of Systems
    zh: 系统的系统
    note: 由若干独立软件子系统互相连接协同组成的复杂系统。
  - en: Confidentiality & Competence
    zh: 保密与胜任力
    note: 无协议亦须守秘；不夸大能力且不明知力所不及仍强行承接工作。
  - en: Computer Misuse
    zh: 计算机误用
    note: 利用技术能力不当使用他人计算机资源，范围涵盖上班摸鱼玩游戏至传播恶意代码。
sources:
  - file: 07_Week 1/1_SE - Lecture 0 - 2026.pdf
    pages: p1–p26
    note: CT60A4050 课程结构、6 ECTS 工作量、评分占比与双 50% 红线、无代码 SRS 项目定位、四驱动力
  - file: 08_Week 2/2_SE - Lecture 1 - 2026.pdf
    pages: p1–p34
    note: 软件概念与自然性、通用/定制产品规格归属、四本质属性、IEEE 定义、SE 历史、八类应用与 ACM/IEEE 伦理
  - file: 08_Week 2/1_Why Software Is Easting The World.pdf
    pages: p1–p6
    note: Marc Andreessen 拓展阅读：云计算降低启动门槛、软件重构产业经济及三项人才与商业挑战
---

软件不再只是计算机屏幕里的辅助工具，而是驱动现代医疗、金融、交通与社会治理的核心基础设施。第 1 讲合并了课程导论（Lecture 0）与学科概览（Lecture 1），建立全课程的两条底座：**第一，CT60A4050 的课程契约、学分节奏与考核红线；第二，软件工程作为一门工程学科的核心定义、产品形态、本质属性、四驱动力与职业伦理边界。**

## 1. CT60A4050 课程契约、工作量核算与评分红线

CT60A4050（Fundamentals of Software Engineering）采用混合式教学（Blended Teaching），遵循芬兰 LUT 大学学分体制：**1 ECTS 对应 27 小时学习工作量**，因此 6 ECTS 合计 **162 小时**；整个课程横跨秋学期约 14 周（Module 1 与 Module 2），平均每周需稳定投入约 **10 小时**。课程明确要求持续推进，反对期末突击；在正式修读前还必须先通过 **Honor Code 学术诚信测验**。

课程的核心实践载体是**无代码课程项目（Course Project）**。项目目标是为一个自选通用软件产品撰写完整的**软件需求规格说明书（SRS）**，学生**不需要编写任何程序代码**，而是从客户与开发者双重视角把产品需求打磨到“可直接交付开发”的严谨程度。教材统一采用 **Ian Sommerville《Software Engineering》第 10 版全球版**（PRIMO 电子书及 LUT 图书馆馆藏），所有随堂小测与练习均以其概念口径为准。

| 考核模块 | 权重占比 | 关键交付与时间/门槛要求 |
|---|---|---|
| 每周个人作业与同伴评审 | 20% | 共 11 次个人视频展示作业；提交截止周一 10:00，同伴评审（3:1 互评）截止周日 23:59 |
| 每周随堂小测（In-class Quizzes） | 10% | 基于 Sommerville 第 10 版教材核心概念随堂考核 |
| 校内练习课（Exercise Sessions） | 10% | 小组案例研讨、建模与需求文档实战打磨 |
| 课程项目（报告 + 路演） | **25%*** | 三阶段交付：项目提案、状态报告 + 5 分钟 Pitch、终期报告 + 7 分钟 Pitch |
| 期末闭卷笔试（Final Exam） | **30%*** | 闭卷纸笔作答（Pen and Paper），覆盖全课理论与情景分析 |
| 客座讲座与出勤加分 | 5% + 5% bonus | 客座讲座占 5%，课堂出勤另计 5% 加分 |

> **双 50% 硬门槛**：总评按 `5 (85–100%)`、`4 (75–84%)`、`3 (65–74%)`、`2 (55–64%)`、`1 (45–54%)`、`0 (<45%)` 分级。表中标星号（`*`）的**课程项目**与**期末考试**各自必须**至少拿到该项满分的 50%**；任意一项低于 50% 即判整门课不通过，平时分再高也无法弥补。

## 2. 软件本体、产品分类与好软件的四个本质属性

工程上，“软件”绝非仅仅是可执行的程序代码，而是**计算机程序及与之关联的文档（Computer programs and associated documentation）**。按运行层级与用途，软件可分为五类：**系统软件**（操作系统与设备管理）、**应用软件**（面向用户具体任务，如办公与订票）、**中间件**（连接异构系统，如消息队列）、**驱动软件**（控制具体硬件设备）以及**编程软件**（编译器、调试器、解释器）。此外，Hindle 等人（2016）提出软件具有**“自然性”（Naturalness）**——由于代码由人类在工程约束下编写，其语法结构呈现与自然语言类似的重复性与统计可预测性，这也是现代代码补全与 AI 辅助编程得以成立的基石。

在商业与需求工程语境中，比技术分类更关键的是按“为谁开发”划分两类软件产品，这直接决定了需求规格的主导权：

| 比较维度 | 通用产品（Generic Products） | 定制产品（Customized Products） |
|---|---|---|
| **市场形态** | 独立系统，面向公开市场打包销售给任意购买者 | 受特定客户明确委托开发，满足其专属业务或硬件需求 |
| **典型实例** | 图形处理软件、项目管理工具、CAD、牙医预约 SaaS | 嵌入式控制软件、空中交通管制系统、交通监控系统 |
| **规格所有权** | **软件开发者**拥有“系统应做什么”的规格定义权 | **客户**拥有系统规格定义权并写入合同基线 |
| **变更决策权** | 开发者依据市场判断自主决定是否及何时变更 | 客户决定需要做哪些变更，开发方按合同评审与实施 |

无论是通用产品还是定制产品，评判一款软件是否“合格”的通用标尺是**四个本质属性（Essential Attributes）**：

1. **可维护性（Maintainability）**：软件编写必须支持其持续演化以满足客户变化的需求。由于软件投入使用后的维护开销远大于初期开发，这是最核心的关键属性。
2. **可靠性与安全性（Dependability & Security）**：涵盖可靠性（Reliability）、信息安全（Security）与功能安全（Safety）。系统失效时不得造成人身伤害或重大经济损失，同时必须抵御恶意访问与破坏。
3. **效率（Efficiency）**：系统不应浪费内存、处理器周期与网络带宽等资源，体现在响应时间、吞吐处理能力与资源占用率。
4. **可接受性（Acceptability）**：对目标用户群体而言必须**可理解、易使用（Usable）**，并且能与用户日常依赖的其他既有系统顺畅兼容。

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么“软件正在吞噬世界”更离不开严谨的软件工程？</summary>

Marc Andreessen（2011）在拓展阅读《Why Software Is Eating The World》中论证：传统实体行业（如图书零售 Borders 败给 Amazon、光盘租赁 Blockbuster 败给 Netflix，乃至汽车、金融与医疗）正全面被软件重塑。其底层推力来自技术条件的质变——全球宽带与数十亿智能手机普及，以及云计算使初创应用的月度基础设施运行成本从 2000 年（Loudcloud 时代）的约 **15 万美元/月**暴跌至 2011 年（Amazon AWS 时代）的约 **1,500 美元/月**（下降两个数量级）。

然而，部署成本暴跌并不等于工程难度降低。相反，当软件深入到医疗诊断、金融清算与供应链调度时，面临三重严峻挑战：① 宏观经济逆风下的商业生存压力；② 具备工程素养的软件人才严重供不应求；③ 必须凭可靠性、可维护性与用户体验赢得挑剔客户。这解释了课程开篇的警示：随着系统规模膨胀，许多仅靠“手艺编程”起家的公司因缺乏软件工程方法而陷入交付延期、成本失控与高缺陷率泥潭——**软件经济价值越高，对系统化工程纪律的依赖就越强。**

</details>

## 3. 软件工程定义、历史坐标与工程四驱动力

早期软件工程先驱（如 1969 年北约会议定义及 Sommerville 教材引述）强调“经济地获取在真实机器上可靠高效运行的软件”；而 **IEEE（2010）** 给出了行业标准定义：*“将系统化（Systematic）、守纪律（Disciplined）、可度量（Quantifiable）的方法应用于软件的开发、运行与维护——即把工程学应用于软件，以及对这些方法的研究。”* 这三个形容词划定了软件工程与“即兴写代码”的分水岭：有章法可循、按规程执行、用量化指标校验。

从学科边界看，**计算机科学（CS）**侧重算法理论与计算复杂性；**系统工程（Systems Engineering）**关注包含硬件、软件、人员与操作流程的整体社会技术系统；而**软件工程**是一门在组织与财务约束下，覆盖**软件生产全方面（All aspects of software production）**——从早期需求规格到上线后长期维护，既包含技术研发也涵盖项目管理与工具方法——的工程学科。

回顾软件工程演进史（1940s–2030s），每一次范式跃迁本质上都是工程方法对不断攀升的软件复杂度的回应：

- **语言符号化与危机爆发（1942–1970s）**：从 Zuse 的 Plankalkül（1942）、汇编（1947）到 FORTRAN/ALGOL/COBOL/LISP（1950s），高级语言释放了表达力，却在 1960–1970 年代引发**软件危机（Software Crisis）**——项目普遍成本超支、严重延期。Böhm 与 Jacopini（1966）提出结构化编程，面向对象（OOP）与早期 SDLC 方法随之萌芽。
- **重型流程规范与轻量反击（1980s–2000s）**：1985 年美国国防部正式采用瀑布模型将流程文档化；1990 年代互联网爆发催生 XP（1990s）、Scrum（1995）、UML（1997）及现代脚本语言（Python/Java/JavaScript），并在 2001 年由 17 位实践者凝结为《敏捷宣言》。
- **智能时代的架构演进（2010s–至今）**：SOA、云计算推动超大规模分布式系统兴起，如今 **AI4SE（AI 赋能软件工程）与 SE4AI（AI 系统工程化）**使软件既是被工程管理的对象，也成为加速工程实践的工具。

不论时代与方法论如何变化，软件生产始终包含四项基本过程活动：**软件规格（Specification）**、**软件开发（Development：设计与编程）**、**软件确认（Validation：核对软件是否符合客户需要）**与**软件演化（Evolution：响应变更需求）**。在实际工程项目中，这四项活动受到**四个强耦合驱动力（Drivers / Forces）**的共同制约，如下图所示：

<figure class="diagram">
<svg viewBox="0 0 760 270" width="100%" role="img" aria-label="软件工程四驱动力耦合模型与通用定制产品规格归属对照图">
  <defs>
    <marker id="arrow-l1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
  </defs>
  <rect x="8" y="8" width="744" height="254" rx="10" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="380" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">工程四驱动力耦合环（牵一发动全身）与规格所有权对比</text>
  <rect x="24" y="52" width="440" height="194" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <rect x="38" y="68" width="184" height="46" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="130" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">客户与用户</text>
  <text x="130" y="105" text-anchor="middle" font-size="10" fill="var(--muted)">Customers &amp; Users（驱动需求）</text>
  <rect x="266" y="68" width="184" height="46" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="358" y="88" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">约束与情境</text>
  <text x="358" y="105" text-anchor="middle" font-size="10" fill="var(--muted)">Constraints &amp; Context（施压）</text>
  <rect x="38" y="182" width="184" height="46" rx="6" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="130" y="202" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">过程与团队</text>
  <text x="130" y="219" text-anchor="middle" font-size="10" fill="var(--muted)">Processes &amp; Teams（组织交付）</text>
  <rect x="266" y="182" width="184" height="46" rx="6" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="358" y="202" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">产品与技术</text>
  <text x="358" y="219" text-anchor="middle" font-size="10" fill="var(--muted)">Products &amp; Tech（构建交付）</text>
  <line x1="224" y1="91" x2="262" y2="91" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-l1)" marker-start="url(#arrow-l1)"/>
  <line x1="224" y1="205" x2="262" y2="205" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-l1)" marker-start="url(#arrow-l1)"/>
  <line x1="130" y1="116" x2="130" y2="178" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-l1)" marker-start="url(#arrow-l1)"/>
  <line x1="358" y1="116" x2="358" y2="178" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-l1)" marker-start="url(#arrow-l1)"/>
  <line x1="222" y1="114" x2="266" y2="180" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="4 3"/>
  <line x1="266" y1="114" x2="222" y2="180" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="4 3"/>
  <rect x="176" y="135" width="136" height="26" rx="5" fill="var(--surface)" stroke="var(--accent)"/>
  <text x="244" y="152" text-anchor="middle" font-size="10" font-weight="600" fill="var(--accent)">任一维度剧变 = 全局受影响</text>
  <rect x="478" y="52" width="258" height="194" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="607" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">产品形态决定规格归属</text>
  <rect x="492" y="92" width="230" height="62" rx="6" fill="var(--surface)" stroke="var(--accent)"/>
  <text x="607" y="113" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent)">通用产品 Generic Product</text>
  <text x="607" y="131" text-anchor="middle" font-size="10" fill="var(--ink)">面向大众市场 · 开发者拥有规格</text>
  <text x="607" y="146" text-anchor="middle" font-size="10" fill="var(--muted)">变更由开发团队按市场决策</text>
  <rect x="492" y="168" width="230" height="62" rx="6" fill="var(--surface)" stroke="var(--warn)"/>
  <text x="607" y="189" text-anchor="middle" font-size="11" font-weight="700" fill="var(--warn)">定制产品 Customized Product</text>
  <text x="607" y="207" text-anchor="middle" font-size="10" fill="var(--ink)">特定客户委托 · 客户拥有规格</text>
  <text x="607" y="222" text-anchor="middle" font-size="10" fill="var(--muted)">变更须经客户审批与合同评估</text>
</svg>
<figcaption>图 1：软件工程四驱动力耦合模型（任一因素变动波及全局）与通用/定制产品的规格所有权界定。</figcaption>
</figure>

## 4. 软件工程多样性、八种应用类型与一般挑战

不存在放之四海皆准的“银弹”技术——软件工程的方法、建模深度与测试力度必须随应用领域、规模及外部环境动态调整（Software Engineering Diversity）。当代系统普遍面临四项共性工程挑战：**异构性**（跨越不同硬件与移动设备的分布式协同）、**业务与社会变化**（快速迭代旧系统与上线新业务）、**安全与信任**（社会高度依赖带来的信任门槛）以及**极端规模跨度**（从毫瓦级可穿戴设备到全球云端集群）。

工程上常按运行模式与交互特征把软件系统归入八种典型应用类型，用于快速匹配架构策略与质量重心：

| 应用类型 | 核心特征 | 典型系统与质量侧重 |
|---|---|---|
| **1. 独立应用（Stand-alone）** | 运行于本地计算机，包含全部功能、无需联网 | 图像编辑器、本地办公套件（侧重效率与可用性） |
| **2. 交互式事务型应用** | 远端服务器执行，用户通过浏览器或客户端交互 | 电商网站、网上银行（侧重并发事务一致性与安全） |
| **3. 嵌入式控制系统** | 控制与管理物理硬件设备，**数量上全球最多** | 汽车 ECU、家电固件、医疗输液泵（强实时与功能安全） |
| **4. 批处理系统（Batch Processing）** | 定时集中处理海量输入记录并批量输出对账结果 | 银行夜间清算、薪资结算系统（高吞吐与幂等正确性） |
| **5. 娱乐系统（Entertainment）** | 主要面向个人娱乐体验，强调沉浸交互与视觉流畅 | 电子游戏、流媒体播放器（低延迟渲染与用户体验） |
| **6. 建模与仿真系统** | 模拟复杂物理过程，包含大量相互作用的独立对象 | 气象预报模型、空气动力学仿真（数值精度与算力效率） |
| **7. 数据采集系统** | 通过传感器从外部物理环境采集数据并送往他处处理 | 环境监测网络、工业 IoT 网关（采样稳定性与防丢包） |
| **8. 系统的系统（Systems of Systems）** | 由若干原本独立的软件系统互联组合而成的复杂系统 | 智慧城市交通中枢、跨机构政务平台（接口治理与异构兼容） |

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 医疗软硬件系统的产品归属、应用类型与驱动力联动分析</div>

**情境**：一家医疗器械公司委托某软件团队为其新型智能输液泵编写控制固件；同时该软件团队还自研了一套面向所有连锁诊所订阅的通用排班 SaaS 系统。若器械公司突然要求在输液泵上线前 3 周增加“跨院区无线云端剂量同步”功能，请分别判定两套系统的产品类型、输液泵所属的应用类型，并用四驱动力模型预测该变更的连锁后果。

**分析与解答**：

1. **产品类型与规格归属**：智能输液泵固件是受单一医疗器械厂商委托开发的专属软件，属于**定制产品（Customized Product）**，规格与变更决策权归器械公司；通用排班 SaaS 面向公开市场多租户销售，属于**通用产品（Generic Product）**，规格与变更决策权归软件开发团队。
2. **应用类型归类**：输液泵固件直接控制泵体电机与给药流速硬件，核心属于**嵌入式控制系统（Embedded Control System）**；新增云端无线同步与多端数据汇集后，整体平台还演化出**数据采集**与**系统的系统**特征。
3. **四驱动力连锁影响**：客户临时提出云端同步（**客户与用户**维度变更）→ 迫使固件新增无线通信栈、加密传输与断网重传容错（**产品与技术**巨变）→ 必须重启安全认证、渗漏测试与现场联调（**过程与团队**工作量激增）→ 然而“3 周后上线”死线与医疗器械安全法规（**约束与情境**）无法让步。工程上必须拒绝“按原期硬上”，建议先按既定基线交付离线安全版本，将云端同步纳入二期合同变更评估。

</div>

## 5. 职业责任与 ACM/IEEE 软件工程伦理准则

软件工程师掌握直接影响公众安全、隐私与社会公平的技术杠杆，因此专业素养绝不止步于技术能力或“仅仅遵守成文法（upholding the law）”。在职业日常中，工程师必须履行四项核心专业责任：

- **保密性（Confidentiality）**：尊重雇主与客户的商业及技术机密，**无论是否签署正式保密协议**。
- **胜任力（Competence）**：绝不虚报自身技术能力，也不得在明知超出能力边界的情况下强行承接高风险任务。
- **知识产权（Intellectual Property Rights）**：熟知并遵守专利与著作权地方法规，切实保护雇主与客户的 IP 资产。
- **计算机误用（Computer Misuse）**：不得利用技术专长滥用他人计算资源——从上班时间在公司服务器挂机娱乐，到制造传播恶意软件，均属违规。

**ACM/IEEE 软件工程职业道德与实践准则（Code of Ethics）**将上述责任系统化为八项原则，按服务对象由广至近排列，是考场高频记忆与案例论证依据：

1. **Public（公众）**：软件工程师的行为应始终与**公众利益**保持一致。
2. **Client and Employer（客户与雇主）**：以符合客户和雇主最佳利益的方式行事，但**前提是与公众利益一致**。
3. **Product（产品）**：确保软件产品及相关修改达到可能实现的最高专业标准。
4. **Judgment（独立判断）**：在专业技术判断中保持正直与独立。
5. **Management（管理）**：软件工程管理者和领导者应推行并支持合乎伦理的开发与维护方式。
6. **Profession（职业声誉）**：在与公众利益一致的前提下，维护并提升软件工程职业的正直性与声誉。
7. **Colleagues（同事）**：公平对待并积极支持自己的专业同事。
8. **Self（自我完善）**：终身学习职业实践，并积极推动软件工程实践中的伦理取向。

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么伦理准则必须同时包含“高层次抱负”与“具体条款”？</summary>

ACM/IEEE 伦理准则分为短版（高层抱负 Aspirations）与长版（详细条款 Clauses）。两者缺一不可：**只有具体条款而无高层抱负**，准则会沦为冰冷繁琐、容易被钻空子的法律条文；**只有宏大抱负而无具体条款**，准则则会变成无法指导一线取舍的空洞口号。

在工程实战（尤其是面对客户“先上线出了事算我的”施压时），原则 1（Public）与原则 2（Client and Employer）确立了清晰的优先级排序：**当雇主/客户的短期商业诉求与公众安全、数据隐私发生正面冲突时，公众利益拥有绝对优先权**。任何口头或书面的商业免责声明，都不能豁免软件工程师在原则 3（Product）与原则 4（Judgment）下的专业把关义务。

</details>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 职业伦理审查：面对“带缺陷上线”与“越权拷贝代码”的双重抉择</div>

**情境**：毕业入职三个月后，你在前任离职交接的物流调度系统中发现两点隐患：① 夜间批量任务在跨月零点会漏掉部分订单且不报错；② 同事为赶进度直接将上一家公司的私有路径规划算法模块拷贝进当前仓库，并建议你“先按客户要求明天上线，算法来源别写入评审记录”。请结合四项专业责任与 ACM/IEEE 八项原则给出合规处置方案。

**分析与解答**：

1. **识别违规维度**：
   - 隐瞒跨月漏单缺陷强行上线，直接违反 **Product**（未达最高专业标准）、**Judgment**（妥协独立技术判断）以及 **Client and Employer**（短期赶工将导致客户日后遭遇财务对账事故与声誉损失）。
   - 未经授权沿用前雇主私有算法模块，同时触犯**保密性（Confidentiality）**与**知识产权（IP Rights）**两项专业责任，也违背 **Profession**（损害职业正直声誉）与 **Self**（放弃伦理操守）。
2. **标准工程处置流程**：
   - 对漏单缺陷：立即复现并量化影响范围，向项目经理与客户书面汇报风险及缓解方案（如先加临时跨月校验脚本或短暂停批窗口修补），坚持不隐瞒已知关键缺陷。
   - 对侵权代码：通过原则 7（**Colleagues**）公平且坦诚地与同事沟通版权与法律风险，向管理层报告并立即隔离替换为合法开源协议或团队自研实现，确保交付基线清白可审计。

</div>
