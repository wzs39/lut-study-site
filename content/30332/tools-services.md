---
id: 30332/tools-services
course_id: '30332'
slug: tools-services
chapter: 第 1 章 学习工具与办公软件
order: 1
archetype: stem
quality: migrated
title: 第 1 讲 · 学习工具与服务
subtitle: Tools and Services for Studying
tldr: CT30A1000 的第一讲不教软件操作，而是先把“学校给你配了哪些系统、每个系统管什么”讲清楚
prerequisites:
- 已掌握「学习工具与 AI」前面章节核心内容
outcomes:
- 说出“查课表 / 交作业 / 找论文 / 开会 / 存文件”各应打开哪个系统
- 用 LUT 邮箱与 DuoMobile 完成两步验证登录
- 在 Teams 里建课程频道并发起带议程的会议
- 按线上课堂礼仪参加 Zoom 讲座（摄像头、静音、举手、聊天）
- 用 Primo 与 LUTPub 找到一篇论文或一份学位论文
exam_points:
- tier: must
  title: 四个对应关系：教室→TimeEdit、提交→Moodle、论文→Primo 与 LUTPu
  detail: 四个对应关系：教室→TimeEdit、提交→Moodle、论文→Primo 与 LUTPub、会议→Teams、文件→OneDrive；LUT 邮箱格式与 2FA；Zoom 加入不需要账号。
- tier: warn
  title: 易错 1
  detail: 用私人邮箱联系教师。课件写明教师只回复 LUT 邮箱的来信，私人邮箱不会得到回复。
- tier: warn
  title: 易错 2
  detail: 把作业用邮件发给教师。所有课程作业与提交都在 Moodle，除非教师明确要求邮件。
- tier: warn
  title: 易错 3
  detail: 去 Moodle 找教室。地点只在 TimeEdit，且可能开课后变动。
- tier: warn
  title: 进阶
  detail: 能解释“为什么学校坚持统一工具”：安全标准、数据隐私、许可证与支持成本，四者共同构成不使用个人工具的理由。
practice:
- id: q1
  prompt: 列出“查教室、交作业、找论文、开小组会、存共享文件”分别该用哪个系统，并说明理由。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 查教室 → TimeEdit（地点只在这里给出）；交作业 → Moodle（所有提交在 Moodle，除非教师明确指示）；找论文 → Primo（先登录，一站式检索）与 LUTPub（学位论文全文）；开小组会 → Teams（频道 + 会议 + 议程）；存共享文件 → OneDrive（与 Office 集成、5 TB、可设权限）。
- id: q2
  prompt: 写出用 LUT 邮箱登录的两步验证流程，并解释为什么不能把学校邮件转发到私人邮箱。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 用 firstname.surname@student.lut.fi 登录 Outlook 网页版，密码之后再通过 DuoMobile 应用确认。不转发的原因：隐私与数据保护；转发后邮件离开了学校控制的通道，且教师只回复 LUT 邮箱，转发件容易丢上下文与附件权限。
- id: q3
  prompt: 设计一场 30 分钟小组会议的 Teams 议程（至少 4 项，每项对应一个决定或交付物）。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 示例：0–5 分钟确认上次行动项；5–15 分钟定本周交付物与分工（决定：谁在周五前交哪一节）；15–25 分钟解决一个阻塞（决定：采用方案 A/B）；25–30 分钟定下次会议与记录人。每项都写“要决定什么”。
- id: q4
  prompt: 线上讲座中，你要在分组讨论里发言并在主会场提问。写出你会用到的 Zoom 功能与礼仪动作。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 分组讨论：用 breakout room 进入小组，打开摄像头与麦克风；回主会场后先静音，用 Raise hand 请求发言，被点名后再开麦；需要指屏幕时用 annotation；聊天区只写与问题相关的内容。
- id: q5
  prompt: TimeEdit 与 LUT Calendar 都能显示时间，为什么教室信息必须以 TimeEdit 为准？
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 因为 TimeEdit 是官方排课与预约系统，课程时间与教室的变动会自动更新在那里；Calendar 只是你个人的日程副本，订阅同步可能有延迟，手动添加的条目更不会自动改。
glossary:
- en: eLUT
  zh: 学生信息门户
  note: 'The info page for LUT students: news, events, quick links to all services.'
- en: Student IT Guide
  zh: 学生 IT 指南
  note: Instructions on how to use the study tools and systems.
- en: LUT ID
  zh: LUT 账号
  note: The account used to sign in to LUT services.
- en: two-factor authentication (2FA)
  zh: 两步验证
  note: Sign-in requires DuoMobile in addition to the password.
- en: OneDrive
  zh: 云盘
  note: The main platform for saving, accessing and sharing files; 5 TB for students.
- en: Teams channel
  zh: Teams 频道
  note: A workspace inside a team for a course or project, with files and conversations.
- en: agenda
  zh: 议程
  note: A written list of what a meeting must decide or deliver.
- en: Zoom breakout room
  zh: Zoom 分组讨论室
  note: Small sub-meetings inside a Zoom session.
- en: Raise hand
  zh: 举手
  note: A Zoom/Teams tool used before speaking to keep order.
- en: Moodle
  zh: 在线学习平台
  note: The main online learning environment for materials, submissions and exams.
- en: TimeEdit
  zh: 排课系统
  note: The official scheduling system; lecture locations appear only here.
- en: LUTPub
  zh: 出版仓库
  note: Stores theses, dissertations, research datasets and teaching materials.
- en: Primo
  zh: 图书馆检索
  note: One-stop search for books, e-books, articles and databases.
- en: annotation
  zh: 标注
  note: Drawing on a shared screen during an online session.
- en: subscription (calendar)
  zh: 日历订阅
  note: Adding a timetable feed to Outlook so updates appear automatically.
sources:
- file: Lecture 1 Tools and services for studying.pdf.txt
  pages: p2
  note: 课程标题与十个工具清单
- file: Lecture 1 Tools and services for studying.pdf.txt
  pages: p3–p4
  note: eLUT 与 Student IT Guide；为何使用学校工具；只回复官方平台消息
- file: Lecture 1 Tools and services for studying.pdf.txt
  pages: p5
  note: LUT 邮箱地址格式、DuoMobile 2FA、不转发到私人邮箱
- file: Lecture 1 Tools and services for studying.pdf.txt
  pages: p6
  note: LUT Calendar 的六项功能
- file: Lecture 1 Tools and services for studying.pdf.txt
  pages: p7
  note: OneDrive 的定义、五项好处、5 TB 存储
- file: Lecture 1 Tools and services for studying.pdf.txt
  pages: p8–p10
  note: Teams 的定义、好处、频道与聊天、发起会议与议程
- file: Lecture 1 Tools and services for studying.pdf.txt
  pages: p11–p12
  note: Zoom 的功能、加入方式、线上课堂礼仪
- file: Lecture 1 Tools and services for studying.pdf.txt
  pages: p13
  note: Moodle 的用途与“提交都在 Moodle”的规定
- file: Lecture 1 Tools and services for studying.pdf.txt
  pages: p14
  note: TimeEdit 的功能、地点只在此、变动自动更新、订阅日历
- file: Lecture 1 Tools and services for studying.pdf.txt
  pages: p15–p16
  note: LUTPub 收录范围与选题提示；Primo 登录与付费文章提示
- file: （跳过）
  pages: p1、p17
  note: 封面与结束空白页
- file: （补充）
  pages: —
  note: 四个“真实闭环”、共享权限建议与第一周五分钟检查，属于基于原文功能的操作化整理
---

## 一、eLUT 与 Student IT Guide：所有入口的总入口

eLUT 是 LUT 学生的信息页：所有与学习有关的信息、新闻、活动都在这里；它有一个强力的搜索引擎用来找信息；首页给出最常用服务与工具的快捷链接（Quick links）；主菜单（Main menu）则链接到全部服务与工具。

主菜单下有一个关键分支：**Student IT Guide → Study systems**，那里放的是 IT 相关信息，以及“学生可用的学习工具怎么用”的说明。也就是说，eLUT 负责“告诉你有什么”，Student IT Guide 负责“教你怎么用”。

### 1.1 为什么必须用学校提供的工具

课件给了七条理由，逐条都指向成本与风险：使用同一套工具能避免混乱、省下配置时间；不必为了配合不同小组去学多个应用；小组作业在同一个系统上更顺畅；学校工具附带官方支持与指导；工具经过学校批准，并考虑了学生数据隐私；软件由学校付费，学生不用自己买；而替代工具或个人工具可能达不到学校的安全标准，从而把你的文件、个人数据或研究置于风险中。

> **一条硬规则**：课件的 Important Notice 写得很明确：教师与教职工只对“经批准的学校工具”提供指导，也只回复通过学校官方工具与平台发送的消息；这些软件的许可证有效且由学校付费，所以请坚持使用这些工具。

### 1.2 eLUT 搜索怎么用才快

eLUT 的搜索引擎是找“规则类信息”的最快入口：考试说明、报名截止、IT 指南、表格模板都在里面。有效的做法是用“系统名 + 动作”做关键词，例如“TimeEdit calendar”“Sisu enrolment”“turnitin thesis”，而不是用一句自然语言提问。

如果搜索结果指向 Student IT Guide，就说明这是一条“操作说明”；如果指向某门课程页，就说明这是“课程特定规则”。两者的优先级不同：课程页的说明覆盖通用指南。

## 二、LUT 邮箱：官方通信的唯一通道

入口是 LUT 的 Outlook 网页版。用学生邮箱登录，格式为 **firstname.surname@student.lut.fi**，并配合 **DuoMobile** 两步验证（2FA）应用。关于 LUT ID 与登录的说明在 Student IT Guide 的 “LUT ID and signing in” 页面。

课件特别标注：教师与教职工**只回复你用 LUT 邮箱发出的消息**；用私人邮箱发的邮件不会得到回复，这是为了隐私与数据保护。还有一条容易被忽略：**不要把学校邮件转发到私人邮箱地址**。

> **实际用法**：把 LUT 邮箱加到手机邮件客户端，并开启通知；给教师写信时用“课程代码 + 事由”做主题（例如 “CT30A1000 — question about Assignment 2”），回复会快很多。

## 三、LUT Calendar：把课表、会议与截止日放在一处

日历与邮箱是集成的：可以直接从 Outlook 邮件里安排事件与会议；可以设提醒，避免忘记任务或约会；可以把日历分享给同学，用于小组项目或与学习伙伴协调时间；与 Microsoft Teams 同步后，可以从日历一键加入线上课程或会议；手机、平板、电脑都能查看与更新；可以用颜色区分事件类型（例如课程、个人、截止日），让安排一眼可读。

对学生的用法建议：把四个作业截止、考试报名、12 月春季选课这些“只出现一次但后果严重”的日期全部建成全天事件，并设两周前与三天前两次提醒。

## 四、OneDrive：文件的主平台

OneDrive 是保存、访问与在线共享文件的主平台；与 Microsoft 365（Word、Excel、PowerPoint 等）集成；任何联网设备都能访问；是与教师和学校工作人员共享文档的主要方式；也推荐用于团队或学习小组内部共享。

课件列出的好处：自动备份——设备丢失或损坏时学习材料仍在；在任何设备（手机、平板、笔记本）上访问并同步文档、作业与演示；易于协作——与同学实时共享并共同编辑；用文件夹把课程作业、笔记与项目整理清楚；**免费且安全的 5 TB 存储**。

> **共享前先想权限**：OneDrive 的共享链接默认可能是“有链接即可编辑”。发给教师时应改为“可查看”，发给小组时才给“可编辑”，并对敏感材料关闭下载。

## 五、Teams：课程与项目的主场

Teams 是给学生与教师的沟通协作平台，属于 Microsoft 365，与 OneDrive、Word、Excel、PowerPoint 集成；把聊天、视频会议、文件共享与团队协作放在一处；桌面、手机、网页都能用；课件称它是“每个人都有的推荐协作工具”。

好处：与同学和教师即时聊天或开会；为课程或项目创建团队（team）与频道（channel）；共同编辑文档、共享文件、使用共享笔记；把对话、会议与文件都留在同一处；任何设备都能入会并获取材料。

### 5.1 频道、聊天与文件

课件第 2 页展示三件事：为小组作业与课程建立 Teams 频道；单独或分组聊天；发起新聊天；访问并共享文件。实践上的分工是：**频道**放“属于这门课/这个项目”的讨论与文件，**聊天**放临时的两人或小组对话。

### 5.2 发起一场会议

课件第 3 页的操作要点：点 Teams 会议（Tap the Teams meeting）；添加参会人；**写清议程（agenda）**。议程不是礼貌，它决定会议能否在 30 分钟内结束。

1. 在课程频道里点“会议”，选时间
2. 添加参会人（同学、教师）
3. 在描述里写议程：每条对应一个决定或一个交付物
4. 附上会前材料（文档、链接、上次会议记录）
5. 会前 10 分钟测试麦克风与共享屏幕

## 六、Zoom：教师侧的线上课堂

Zoom 是教师用于线上讲座与会议的交互式视频会议工具；支持视频、音频、屏幕共享、聊天，以及标注（annotations）与分组讨论室（breakout rooms）等互动工具；**加入会议不需要 Zoom 账号**——教师会提供链接、会议 ID 与密码；可以通过浏览器、桌面客户端或手机应用参加（要完整功能建议用桌面客户端）。

加入步骤：提前安装 Zoom 客户端；点击链接或输入会议 ID 与密码（来自 Moodle 或教师）；也可以用浏览器加入，但部分功能受限；加入前测试扬声器与麦克风。

### 6.1 线上课堂礼仪

| 项目 | 讲座（lecture） | 会议（meeting） |
| --- | --- | --- |
| 摄像头 | 发言、提问或小组工作时打开 | 通常应打开，以显示投入与专业 |
| 麦克风 | 轮到你说话前保持静音 | 同左 |
| 举手 | 发言前用 Raise hand，维持秩序、避免打断 | 同左 |
| 聊天 | 只用于相关问题或讨论，避免离题 | 同左 |
| 屏幕共享 | 即使不打算演示，也提前练习一次 | 同左 |
| 设备 | 会前测试耳机与麦克风 | 同左 |

> **提前五分钟**：线上课堂最常见的事故不是内容，而是“听不到”“看不到共享屏”。提前五分钟进会，测试音频与共享，比会中抢救便宜得多。

## 七、Moodle：所有课程的学习环境

Moodle 是所有课程的主要在线学习环境：用它获取课程材料、提交作业、完成考试；浏览器或手机应用都能访问；支持测验（quizzes）、论坛（forums）与反馈等互动学习。

课件的 Important Notice 是一条纪律：**所有课程作业与提交都应在 Moodle 完成**；除非教师明确指示，不要把作业或课程完成情况用邮件发送。

## 八、TimeEdit：唯一权威的课表与教室

TimeEdit 是学校官方的在线排课与预约系统：显示课程时间表、上课地点与考试安排；**上课地点的详细信息只在 TimeEdit 里给出**；课程时间与教室可能变动，甚至开课之后也会变；所有更新会自动出现在 TimeEdit；你可以订阅自己的课表并加入 Outlook 日历；浏览器或手机应用都能随时查看。

> **最容易被考的一句**：“Lecture location details are available only in TimeEdit.” 教室信息不在 Moodle、不在邮件里，只在 TimeEdit。

### 九、LUTPub：学位论文与研究材料的仓库

LUTPub 是 LUT 的出版仓库：收录学士与硕士论文、licentiate 论文、博士论文以及摘要；也包含其他出版物、研究数据集、教学材料与演示资源；可以在线检索、阅读与下载。

课件的实用提示：LUTPub 是找**论文题目灵感、潜在导师与相关研究**的好地方。用法是先按关键词找近三年的硕士论文，看它们的目录结构与研究方法，再顺着参考文献找导师与课题组。

### 十、Primo：图书馆的一站式检索

Primo 是图书馆检索工具：提供对图书与电子书、文章、数据库等的一站式检索；记得先在右上角登录，登录后才能看到完整的可用资源与权限。

课件的 tip 很实用：**在 Google Scholar 里显示为付费的文章，可能在 Primo 里可以免费获取**；用标题或出版物编号去 Primo 搜。

### 10.1 Primo 的三种检索入口

Primo 支持三种入口，用途不同：**关键词**适合探索一个主题，先用宽词看有哪些文献；**标题**适合你已经知道要哪一篇；**出版物编号**（DOI、ISBN 或期刊卷期）最快命中唯一记录。检索不到时，先减少限定词（年份、语言、文献类型），再换编号；仍然不到，就换到 LUTPub 或去问图书馆员。

- 用引号把短语固定住，避免词被拆开检索
- 先宽后窄：先看结果量，再加年份与文献类型
- 结果页先看“在线访问”是否有全文，再看纸本馆藏位置
- 导出引用前核对作者、年份与期刊名，机器生成的引用常有小错

### 10.2 LUTPub 与 Primo 的分工

两个系统都“能搜到论文”，但覆盖范围不同：Primo 覆盖图书馆订购的图书、期刊与数据库，适合找期刊论文与教材；LUTPub 覆盖本校产生的学位论文、研究数据集与教学材料，适合找选题、看本校的研究方向与导师。找“别人怎么写这个题目”用 Primo，找“本校谁做过这个题目”用 LUTPub。

一个高效的顺序是：先用 Primo 找 3 篇综述建立框架，再用 LUTPub 找 2 篇本校硕士论文看结构与本地数据，最后回到 Primo 补齐引用。三步都做完，再动笔。

### 十一、十个入口怎么配合：四个真实闭环

| 场景 | 顺序 | 判断标准 |
| --- | --- | --- |
| 今天上什么、在哪上 | TimeEdit → LUT Calendar → Moodle | 时间、教室、材料三者一致；教室以 TimeEdit 为准 |
| 交作业 | Moodle → OneDrive（附件）→ LUT 邮箱（仅沟通） | 作业在 Moodle 提交；邮件只用于问问题 |
| 找一篇论文 | Primo（先登录）→ LUTPub（学位论文） | 能下载全文，或找到可申请的馆藏 |
| 小组协作 | Teams 团队/频道 → OneDrive 文件夹 → Calendar 会议 | 文件在频道里，会议有议程，记录可追溯 |

### 典型例题与解析

<div class="worked-example" markdown="1">
<div class="example-label">例 1 周一早上用 10 分钟确认“今天上什么、在哪、要交什么”</div>

**第 1 步：**打开 TimeEdit，看今天的课程块，记下**时间、教室、课程代码**。教室信息只在这里有，所以先看它。

**第 2 步：**打开 LUT Calendar，确认有没有与课程冲突的会议或截止提醒；如果课表有变动，把 TimeEdit 的新时间手动更新到日历（或确认订阅已同步）。

**第 3 步：**打开 Moodle 的课程页，看本周要交的作业与材料，确认提交入口是否已开放。

**第 4 步：**若课程是线上，回到 Calendar 点会议链接（Teams 或 Zoom），提前 5 分钟测试音频。

**判断标准：**三处信息一致（时间、地点、任务），且你知道“万一教室变了要去哪看”（TimeEdit）。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 2 参加一场 Zoom 线上讲座的完整准备</div>

**会前：**提前安装 Zoom 客户端（浏览器版功能受限）；从 Moodle 或教师邮件拿到链接、会议 ID 与密码；测试扬声器与麦克风；把手机静音，准备好笔记位置。

**入会：**点链接或输入 ID + 密码；若被要求，输入显示名（用真名，便于教师识别）；加入后先静音。

**会中：**发言、提问或进入分组讨论时打开摄像头；用 Raise hand 再说话；聊天区只发与内容相关的问题；需要时用标注指出屏幕上的位置。

**会后：**把笔记存入 OneNote 或 OneDrive；如需提问，用 LUT 邮箱写给教师，主题写课程代码。

**常见错误：**用浏览器入会却发现不能分组；全程开麦导致回声；在聊天区发与课程无关的内容。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 3 小组要共同写一份报告：Teams + OneDrive 怎么搭</div>

**第 1 步：**在 Teams 里为这门课建一个团队（或使用教师已建好的课程团队），再建一个频道，命名如 “Project report”。

**第 2 步：**在频道的“文件”标签里新建文件夹（如 01_outline、02_drafts、03_figures），把 Word 文档放在 02_drafts。

**第 3 步：**共享时给组员“可编辑”，给教师“可查看”；需要时关闭“可下载”。

**第 4 步：**在频道里发起会议，写清议程（本周要定大纲、分工、截止），并把会议记录置顶。

**判断标准：**任何人打开频道就能看到“最新版本在哪、谁负责哪节、下次什么时候开会”。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 4 找一篇“Google Scholar 要付费”的论文</div>

**第 1 步：**在 Google Scholar 记下论文**标题**与**出版物编号（DOI 或期刊卷期）**。

**第 2 步：**打开 Primo，先在右上角登录（不登录看不到完整权限）。

**第 3 步：**用标题或出版物编号检索；若显示有电子全文，直接下载；若只有纸本，记下馆藏位置与索书号。

**第 4 步：**若这是一篇学位论文，改到 LUTPub 按关键词检索，通常能直接下载 PDF，并用它顺藤找到导师与相关研究。

**判断标准：**你拿到的是全文而不是摘要；引用时记录 DOI 与访问日期。

</div>

### 第一周系统配置清单

- 用 LUT 邮箱 + DuoMobile 完成首次登录，并在手机上配置邮件
- 把 LUT Calendar 加到手机，创建“课程 / 截止 / 个人”三种颜色
- 在 TimeEdit 订阅自己的课表，确认已出现在 Outlook 日历中
- 在 OneDrive 建“课程/学年/课程代码”三级文件夹
- 在 Teams 里找到本学期课程团队，打开通知
- 安装 Zoom 桌面客户端并测试麦克风、扬声器、屏幕共享
- 在 Moodle 打开每门课，确认作业入口与材料位置
- 在 Primo 登录一次，确认能下载一篇电子全文
- 在 LUTPub 检索一个自己感兴趣的主题，保存两篇论文

### 每次线上课前的五分钟检查

- 摄像头可用、背景整洁
- 麦克风默认静音，耳机已连接
- 知道 Raise hand 与聊天区在哪里
- 会前材料已下载到本地（防止共享时找不到）
- 会议链接来自 Moodle 或教师，而不是转发的旧链接
