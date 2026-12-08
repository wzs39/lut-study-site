---
id: 30352/appendix-course-map
course_id: '30352'
slug: appendix-course-map
chapter: 附录 A 课程全景
order: 17
archetype: stem
quality: migrated
title: 附录 A · 课程全景、评分与视频索引
subtitle: Course Map, Grading and Video Index
tldr: 前面 14 讲讲语法与代码，这一讲补的是「课程本身」：Moodle 上 39 个栏目到底有什么、分数怎么算、每章配了哪些视频、练习与考试怎么组织
prerequisites:
- 已掌握「编程基础」前面章节核心内容
outcomes:
- 说出课程总分公式与 1–5 级的分数区间
- 算清练习、辅导课出勤、项目、考试各自的分值来源
- 按 11 章顺序找到每章的主题视频与课件，区分已补齐的Chapter12与仍待核实的Chapter13
- 区分「学习材料区的 Chapter N」与「练习区的 Chapter N」
- 明白 CodeGrade 提交次数上限与只准用课内语法的限制
exam_points:
- tier: must
  title: 必考（课程规则类）
  detail: 总分公式与三个组成部分的权重 等级 1–5 的分数区间 每周练习 20 分、每题 17 次提交上限 考试为电子考试、无外网与 CodeGrade
- tier: warn
  title: 把学习材料区的 Chapter N 与练习区同名栏目混淆 以为 quiz 可以随便点开看题
  detail: 把学习材料区的 Chapter N 与练习区同名栏目混淆 以为 quiz 可以随便点开看题（会消耗作答） 以为视频会打包进离线包（实为流媒体链接）
- tier: warn
  title: 进阶
  detail: 能用分数公式反推「每多对一个 C-T 任务值多少最终等级」，据此安排每周投入，而不是平均用力。
practice:
- id: q1
  prompt: 1. 写出课程总分公式，并说明为什么 0.5 的考试权重意味着「练习满分也救不了考试崩」。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: CourseGrade = 0.25E + 0.25P + 0.5X；考试每降 1 级直接损失 0.5，而练习从 5 降到 1 只损失 1.0。
- id: q2
  prompt: 2. 学习材料区第 3 章与练习区第 3 章分别有什么？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 材料区：Chapter 3 主题标签（bool、条件、match-case 的 slides+video）与 Code Examples 文件夹；练习区：C3-Q1–Q4 小测与 C3-T1–T4 编程任务。
- id: q3
  prompt: 3. Chapter 12与Chapter 13当前有哪些不同的资料状态？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 两章现已全部开放：Chapter 12 的课件（Part 1–4）与 Code Examples 已入库，Chapter 13 的五份 slides（Recursion、Time complexity、Analysing recursion、Two sorting methods、Analyzing sorting）与 Example codes 也已入库，分别见「Chapter 12 · 网络数据、命令行、Web UI 与游戏」与「Chapter 13」三讲。
- id: q4
  prompt: 4. CodeGrade 的 17 次上限对复习策略有什么影响？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 不能靠反复提交试错；先在本地用 IDLE-Mod 跑通样例，再提交，把次数留给边界情况。
- id: q5
  prompt: 补充训练 1 · 为何只按权重算总分不能证明课程通过？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 课程还可能要求各组成部分分别合格。必须先核查门槛，再计算权重，并使用相同尺度。
- id: q6
  prompt: 补充训练 2 · 怎样区分讲义补充题与官方题？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 保留原题文件名/页码与改编标签；本站新增题标为自编迁移训练，不声称来自考试。
- id: q7
  prompt: 补充训练 3 · 制定三天复习计划应先记录哪些证据？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 各知识点自测结果、各评分部分门槛、剩余截止日期，再按薄弱项和权重安排；不单按页面长度分配时间。
glossary:
- en: CourseGrade
  zh: 课程总分
  note: 0.25·Exercise + 0.25·Project + 0.5·Exam
- en: ExerciseGrade
  zh: 练习等级
  note: 每周 20 分
- en: ProjectGrade
  zh: 项目等级
  note: 三周项目
- en: ExamGrade
  zh: 考试等级
  note: 电子考试，无外网
- en: CodeGrade
  zh: 自动判分平台
  note: 每题最多提交 17 次
- en: tutorial
  zh: 辅导课
  note: 出勤 5 分，第一周 20 分
- en: participation points
  zh: 出勤分
  note: Assignment 形式登记
- en: quiz
  zh: 小测
  note: C1-Q1 形式
- en: LTI
  zh: 外部工具集成
  note: CodeGrade 任务以 LTI 嵌入
- en: Echo360
  zh: 视频平台
  note: 每主题一个视频
- en: section
  zh: 课程栏目
  note: 0–38 共 39 个
- en: Generate Submission
  zh: 生成提交包
  note: IDLE-Mod 的打包按钮
- en: AI tutor
  zh: AI 助教
  note: 仅 Chrome 可用，不能代做题
- en: electronic exam
  zh: 电子考试
  note: EXAM 环境
sources:
- file: General / Personnel / Communication / Grading
  pages: 0–3
  note: 第 1–2 节：组织、名单、通知、评分
- file: Tutorials
  pages: '4'
  note: 第 2 节：辅导课出勤分值
- file: Learning materials
  pages: '5'
  note: 第 3 节：材料构成说明
- file: Chapter 1–11
  pages: 6–16
  note: 第 4 节：59 个主题视频索引与课件清单
- file: Chapter 12–13
  pages: 17–18, 33–34
  note: 第 3、7 节：空栏目说明
- file: Exercises / Exercise grade / CodeGrade
  pages: 19–21
  note: 第 5 节：练习规则与平台
- file: Chapter 1–11 练习区
  pages: 22–32
  note: 第 5 节：C-Q 小测与 C-T 任务矩阵
- file: IDLE-Mod / AI tutor
  pages: 35–36
  note: 第 6–7 节：定制 IDE 与 AI 助教
- file: Project work
  pages: '37'
  note: 第 6 节：项目要求、文件、提交
- file: Exam
  pages: '38'
  note: 第 6 节：三次电子考试与练习考试
---

### 1. 课程组织

课程同时在 Lahti 与 Lappeenranta 两个校区开设，教学由课堂讲座、学习视频、课件、每周练习与项目工作组成，结束时必须通过期末考试。官方语言是英语。每周练习、项目与考试都必须在本年度内完成。

| 角色 | Lahti | Lappeenranta |
| --- | --- | --- |
| 负责教师 | Jouni Järvinen | Janne Parkkila（10 月前由 Eero Suomalainen 代课） |
| CodeGrade 管理 | Lilla Bagossi | — |
| 助教 | Lilla Bagossi、Fabiha Bushra、Hamidur Khan、Cristian Taietu、Rareș-Cristian Radu | Rose Brennan、Artúr Kiss、Kanishka Ashok Kumar、Vladislav Levinschi、Máté Molnár |

通知渠道：公告论坛（Announcements）的帖子会同步发到邮箱，必须自行关注；技术问题先查 Discord，不要在 Moodle 里发联系人请求。

### 2. 分数怎么算

| 组成 | 权重 | 说明 |
| --- | --- | --- |
| ExerciseGrade | 25% | 每周 CodeGrade 练习，每周 20 分 |
| ProjectGrade | 25% | 汽车租赁项目，CodeGrade 自动检查语法范围 |
| ExamGrade | 50% | 期末考试（三次考试机会） |
| CourseGrade | — | 0.25×练习 + 0.25×项目 + 0.5×考试，四舍五入，.5 一律进位 |

三个部分各自按 0（不合格）、1–5（通过）评定；只有三部分都通过才得到课程等级。最终等级按总分区间：

| 等级 | 分数区间 |
| --- | --- |
| 1 | 140–184 |
| 2 | 185–229 |
| 3 | 230–274 |
| 4 | 275–319 |
| 5 | 320 及以上 |

> **策略含义**：考试占 50%：练习拿满 5 级（权重 25%，贡献 1.25 课程分）也只抵得上考试 2.5 级（0.5×2.5 = 1.25）。先把练习与项目做到稳定通过，再把时间压到考试题型上。

练习规则：提交到 CodeGrade，只能使用课程教过的语法与结构；每道题最多提交 17 次；每周练习共 20 分；正确答案在每周辅导课（Tutorials）上讲评；自愿上台讲题可加 2 分。

辅导课出勤：参加一次辅导课得 5 分（第一周 20 分），每周只能参加一次；为尚未抵达芬兰的学生安排线上场次，9 月后合并。

### 3. 39 个栏目全景

Moodle 课程页按 section 编号 0–38，前 19 个是「学习材料区」，后 19 个是「练习区」。注：Chapter 12/13 在早期快照曾为空，2026-11-27 / 2026-12-04 更新后两章均已开放并收录于对应讲次。

| section | 栏目 | 内容 |
| --- | --- | --- |
| 0 | General | 课程说明、时间表、两校区信息 |
| 1 | Personnel | 负责教师与助教名单 |
| 2 | Communication | 公告论坛与 Discord |
| 3 | Grading | 总分公式与等级说明 |
| 4 | Tutorials | 辅导课选时段（Lahti / Lappeenranta）与教师页 |
| 5 | Learning materials | 说明：材料 = 视频 + 课件，按概念成对 |
| 6–16 | Chapter 1–11 | 每章一个主题标签（slides + video）+ 代码示例文件夹 |
| 17–18 | Chapter 12–13 | 已开放（见 ch12-dicts-sets-json、ch12-slide-decks、ch13-*） |
| 19 | Exercises | 练习提交规则（CodeGrade、17 次上限、每周 20 分） |
| 20 | Exercise grade | 等级 1–5 的分数区间 |
| 21 | CodeGrade | 平台入口、第一周出勤分、Tutorial 1 的 4 个任务 |
| 22–32 | Chapter 1–11（练习区） | 每章 C-Q 小测 + C-T 编程任务 |
| 33–34 | Chapter 12–13（练习区） | 已开放（同步收录于第 12–13 章讲次） |
| 35 | IDLE-Mod | 定制 IDE 安装与 Generate Submission |
| 36 | AI tutor | AI 助教说明（仅 Chrome） |
| 37 | Project work | 项目说明、时间表、概念回顾、文件与提交 |
| 38 | Exam | 三次考试、练习考试预约 |

> **别混淆**：学习材料区的 Chapter N 里有 slides 和 video；练习区的 Chapter N 里是 C-Q 小测与 C-T 任务。两者同名但内容完全不同。

### 4. 每章主题与视频索引（59 个）

每个主题都配一个 Echo360 视频；下面按章列出。视频是流媒体，不在离线包里，点链接会打开浏览器。

| 章 | 主题 | 视频（Echo360） |
| --- | --- | --- |
| Chapter 1 · 入门 | CHAPTER 1: Getting started with programming Data types | [video 1](https://echo360.org.uk/media/6340dd94-983a-41c3-9585-b3f940b927a4/public) |
| Chapter 1 · 入门 | Basic math on ints and floats | [video 2](https://echo360.org.uk/media/6554e7be-9576-4216-a8a5-a2284e30b981/public) |
| Chapter 1 · 入门 | Variables | [video 3](https://echo360.org.uk/media/a146eee7-beb5-4e57-a418-88b9b283c5ae/public) |
| Chapter 1 · 入门 | Inputting and outputting. Type conversions | [video 4](https://echo360.org.uk/media/43a93c25-0e21-4a91-b75c-b4c42757aedc/public) |
| Chapter 2 · 字符串与打印 | CHAPTER 2: Strings and Printing Commenting code | [video 1](https://echo360.org.uk/media/87308e24-b9d9-4c66-80f5-f2f3912e31d0/public) |
| Chapter 2 · 字符串与打印 | Strings | [video 2](https://echo360.org.uk/media/9cfd8f9c-d89f-408c-802b-29ed0490428f/public) |
| Chapter 2 · 字符串与打印 | More on strings | [video 3](https://echo360.org.uk/media/34ecef0b-c15a-46d1-a762-6cf7cf93b194/public) |
| Chapter 2 · 字符串与打印 | Modify printing | [video 4](https://echo360.org.uk/media/2090a733-0626-4d77-a201-ced15702c4ee/public) |
| Chapter 2 · 字符串与打印 | Converting numbers | [video 5](https://echo360.org.uk/media/7fe8b8e2-e1c0-4447-b41c-5eeaa148c543/public) |
| Chapter 2 · 字符串与打印 | （本节视频） | [video 6](https://echo360.org.uk/media/4a0243b2-6bca-4310-8cae-76ed5f3bc471/public) |
| Chapter 3 · 条件与布尔 | Conditional statements and Boolean logic New data type: bool | [video 1](https://echo360.org.uk/media/a3c066ac-dcad-4d2e-a9e9-22b85fc5851d/public) |
| Chapter 3 · 条件与布尔 | Boolean operators | [video 2](https://echo360.org.uk/media/f378eb90-c264-462c-b970-494a7b4df8a3/public) |
| Chapter 3 · 条件与布尔 | （本节视频） | [video 3](https://echo360.org.uk/media/3e26864e-dab7-4de4-bad3-ef7ec0d793ab/public) |
| Chapter 3 · 条件与布尔 | （本节视频） | [video 4](https://echo360.org.uk/media/c0e691de-db76-46ca-b0f0-448b4e1071a1/public) |
| Chapter 3 · 条件与布尔 | （本节视频） | [video 5](https://echo360.org.uk/media/af54a095-b8d3-4405-baee-72a5a3be9038/public) |
| Chapter 4 · 循环 | Mastering loops in programming Theory on loops | [video 1](https://echo360.org.uk/media/a30c9467-40d8-493f-a6b9-2c568b849fa2/public) |
| Chapter 4 · 循环 | For loop | [video 2](https://echo360.org.uk/media/84641e9a-2007-4f3f-bb03-e579b1755164/public) |
| Chapter 4 · 循环 | While loop | [video 3](https://echo360.org.uk/media/6cae9483-8a9f-4143-a85d-a4f9974f9367/public) |
| Chapter 4 · 循环 | Controlling loops | [video 4](https://echo360.org.uk/media/d4271b15-9996-4ee5-b600-9aef6983970d/public) |
| Chapter 4 · 循环 | Nested loops | [video 5](https://echo360.org.uk/media/1b5e74f0-68b3-48db-ade2-ae70077569dc/public) |
| Chapter 5 · 函数 | Everything about functions What is a function? | [video 1](https://echo360.org.uk/media/14b45d92-4d43-4e50-b9b2-47dd226a4401/public) |
| Chapter 5 · 函数 | Build-in functions | [video 2](https://echo360.org.uk/media/3bde7e6e-f9f0-4d25-b867-78e3e3c07da8/public) |
| Chapter 5 · 函数 | Self-defined functions | [video 3](https://echo360.org.uk/media/ac273f7c-ffb6-4b3f-acc3-7f8800a062c3/public) |
| Chapter 5 · 函数 | Example: Writing a function | [video 4](https://echo360.org.uk/media/fe033323-0809-415b-82d7-68b9bc4fcc93/public) |
| Chapter 5 · 函数 | Parameters | [video 5](https://echo360.org.uk/media/5eb005e8-2d3f-418d-bd6d-7cff90456ff5/public) |
| Chapter 5 · 函数 | Mutable vs immutable types | [video 6](https://echo360.org.uk/media/85e991b3-3317-42f5-a8f5-a97596929c0a/public) |
| Chapter 5 · 函数 | The structure of a program | [video 7](https://echo360.org.uk/media/3b4f26d8-a714-4c8f-9c30-83eb15391e86/public) |
| Chapter 5 · 函数 | New type: None | [video 8](https://echo360.org.uk/media/0e9e3e42-c6f5-4b2c-b105-7b16571e2b58/public) |
| Chapter 6 · 类、列表与矩阵 | Class, List & Matrix Introduction to Object-Oriented Programming | [video 1](https://echo360.org.uk/media/12d35593-1b9f-4ab4-92a0-5d1be6527172/public) |
| Chapter 6 · 类、列表与矩阵 | More on Classes | [video 2](https://echo360.org.uk/media/d23ce27c-aec1-4f40-bfff-22831233edcd/public) |
| Chapter 6 · 类、列表与矩阵 | Code example on Classes | [video 3](https://echo360.org.uk/media/8d00a978-5b25-4281-a94f-2c72fff491ec/public) |
| Chapter 6 · 类、列表与矩阵 | Lists | [video 4](https://echo360.org.uk/media/6098f4e4-2582-4f19-a2b0-00a2dae96f7f/public) |
| Chapter 6 · 类、列表与矩阵 | List Build-in Methods & Functions | [video 5](https://echo360.org.uk/media/081bdbda-a93d-44bb-8cba-3905ccb4fb3e/public) |
| Chapter 6 · 类、列表与矩阵 | Matrix | [video 6](https://echo360.org.uk/media/44e1cb79-637c-4997-8458-f0d23b3cd621/public) |
| Chapter 7 · 文本文件 | Dealing with text files Files in general | [video 1](https://echo360.org.uk/media/14b590a7-3f84-4679-b605-fc31c41f23ba/public) |
| Chapter 7 · 文本文件 | Reading from a file | [video 2](https://echo360.org.uk/media/36e5097f-d0f6-4f2f-8463-7a83b727019d/public) |
| Chapter 7 · 文本文件 | Writing to a file | [video 3](https://echo360.org.uk/media/533ac48b-527b-4377-bb9d-a8e4ffd5bdd4/public) |
| Chapter 7 · 文本文件 | Appending to a file | [video 4](https://echo360.org.uk/media/0b008ea3-a375-458b-b7d4-0a33c0cfe018/public) |
| Chapter 7 · 文本文件 | CSV files | [video 5](https://echo360.org.uk/media/aefaa52f-d71e-49ef-a3a1-87cf42f59cc2/public) |
| Chapter 8 · 模块 | Python modules Modules introduction | [video 1](https://echo360.org.uk/media/33e4f9dc-3b38-43a2-aebf-df1c0cf74c6d/public) |
| Chapter 8 · 模块 | Module: math | [video 2](https://echo360.org.uk/media/20ea20f1-eac4-4bf8-aff6-4dad93d3167c/public) |
| Chapter 8 · 模块 | Module: random | [video 3](https://echo360.org.uk/media/86ad8646-9191-46e4-9fe1-716828a073c9/public) |
| Chapter 8 · 模块 | Module: datetime | [video 4](https://echo360.org.uk/media/2e5c9f61-c490-442e-b435-84257ddaffe1/public) |
| Chapter 8 · 模块 | Formating dates | [video 5](https://echo360.org.uk/media/03fa9d21-b0cf-4c2b-a97a-84800c30defa/public) |
| Chapter 8 · 模块 | Module: time | [video 6](https://echo360.org.uk/media/a6bb3060-ff08-4b8a-8741-be94fa2e502e/public) |
| Chapter 9 · 错误与异常 | Handling errors and exceptions Errors | [video 1](https://echo360.org.uk/media/3d1794d8-becf-43a0-8cec-e574a43eb66f/public) |
| Chapter 9 · 错误与异常 | Runtime-errors | [video 2](https://echo360.org.uk/media/07ae05b8-57aa-431d-a7d2-2fb24e167f16/public) |
| Chapter 9 · 错误与异常 | Exception handling | [video 3](https://echo360.org.uk/media/09c5efd8-3ec7-43cf-b761-f9277b1209d1/public) |
| Chapter 10 · 数据、字典、CSV、JSON | Data, Dictionaries, CSV, JSON & Own Modules About Data | [video 1](https://echo360.org.uk/media/5726e4e2-ecc5-4f55-8656-579892b329be/public) |
| Chapter 10 · 数据、字典、CSV、JSON | Dictionaries | [video 2](https://echo360.org.uk/media/321fa1d4-0ff5-4a92-8446-305c8b1fafb2/public) |
| Chapter 10 · 数据、字典、CSV、JSON | CSV | [video 3](https://echo360.org.uk/media/c85b2a7d-99db-42bd-9063-f9f96efb91ea/public) |
| Chapter 10 · 数据、字典、CSV、JSON | JSON | [video 4](https://echo360.org.uk/media/e9e8ed83-c920-461b-9ec2-d56f4a49539d/public) |
| Chapter 10 · 数据、字典、CSV、JSON | Own Modules | [video 5](https://echo360.org.uk/media/5833163e-30d9-4f7a-bcdb-ebb8acf471c2/public) |
| Chapter 11 · 数据结构与库 | Tuples | [video 1](https://echo360.org.uk/media/8b354f76-32d3-4f76-b33d-3722ac3ce362/public) |
| Chapter 11 · 数据结构与库 | Sets | [video 2](https://echo360.org.uk/media/4a70c410-5e64-401d-9ac0-ab9586de2579/public) |
| Chapter 11 · 数据结构与库 | Type conversions | [video 3](https://echo360.org.uk/media/3693a831-efb8-45ca-af98-e9921683cc5a/public) |
| Chapter 11 · 数据结构与库 | Packages | [video 4](https://echo360.org.uk/media/7f43a38e-87f7-4f28-89bc-ca9cb2ffca5b/public) |
| Chapter 11 · 数据结构与库 | Installing NumPy | [video 5](https://echo360.org.uk/media/a39ab6a6-6b45-42b9-8b38-2195b8a3b4b5/public) |
| Chapter 11 · 数据结构与库 | Using NumPy | [video 6](https://echo360.org.uk/media/2109397a-8098-49bf-bb95-cda5b8bce82e/public) |

> **怎么用视频**：先读对应 PDF 课件，再用视频补「老师怎么讲这一步」；1.5 倍速看，遇到代码演示暂停跟敲。同一主题的 slides 与 video 是配套的，不要只看视频不读课件。

### 5. 练习与测验的结构

每章练习区固定两类：C-Q 小测（Moodle quiz）与 C-T 编程任务（CodeGrade LTI）。以第 1 章为例：

| 名称 | 类型 | 作用 |
| --- | --- | --- |
| C1-Q1 … C1-Q5 | Quiz | 概念小测，题量小，用于自检 |
| C1-T1 … C1-T3 | CodeGrade LTI | 编程任务，自动判分 |
| Chapter N tutorials participation points | Assignment | 辅导课出勤与讲题加分 |
| First week tutorial participation points | Assignment | 第一周出勤 20 分 |

各章题目数量不同：第 1 章 5 个 quiz + 3 个任务；第 2–5 章 4 个 quiz + 4–5 个任务；第 6–8 章 3 个 quiz + 5 个任务；第 9–11 章 2 个 quiz + 4–5 个任务。quiz 题目需要开始作答才可见，且作答会留下记录，所以本页只登记题目位置，不代替你点开。

> **不要代做**：自动打开 quiz 会消耗一次作答机会，可能影响成绩。复习时请用本页归纳的语法点，再去 quiz 做自测。

### 6. 项目与考试

项目工作在第二学段开始，持续约三周。代码由 CodeGrade 自动检查，确保只使用课程教过的语法与概念；项目本身不自动评分。项目页包含：About project work（要求与时间表）、概念回顾视频与代码、Car rental management system 说明、四个数据文件、提交与重交入口。

考试共三次，均为电子考试（EXAM 环境）：没有 CodeGrade，也不能访问外网。可在 EXAM 预约练习考试熟悉环境。考试信息 10 月后公布。

IDLE-Mod 是定制版 IDLE，课程后半段使用；提交前要点「Generate Submission」打包，它会强制技术限制（例如禁止某些语法），所以平时就用它写作业，避免最后改代码。

### 7. 哪些内容无法放进离线包

- 59 个 Echo360 视频是流媒体，离线包里只保留链接，不下载视频文件；
- quiz 题目需登录并开始作答才显示，本页只列题号，不复制题目；
- CodeGrade 任务在 LTI 平台内，题目与判分都在线；
- Chapter 12/13 在早期抓取中曾为空，现已于 2026-11-27 / 2026-12-04 开放并分别收录进对应讲次；
- 公告、Discord、AI tutor 属于动态内容，只保留入口说明。

### 8. Moodle Chapter ↔ 课件 ↔ 本站讲次

下表把每个 Chapter 的全部课件文件与本站讲次对上，可以直接核对「某个 PDF 收在哪里」。例如 Chapter 11 的 tuples.pdf 收在第 8 讲的 8.1–8.4 节。

| Moodle 章 | 课件文件（本地均已收录） | 本站对应讲次 |
| --- | --- | --- |
| Chapter 1 | Arithmetic_operations.pdf Data_types.pdf Input_output.pdf Variables.pdf | ch01-env-basics |
| Chapter 2 | Ch 2 - Part 1 - Comments.pdf Ch 2 - Part 2 - Strings.pdf Ch 2 - Part 3 - More on strings.pdf Ch 2 - Part 4 - Modify Printing.pdf Ch 2 - Part 5 - Converting ints and floats.pdf Extra reading.pdf F-strings.pdf HowToUseAI.pdf | ch02-operators-io、ch03-strings-comments |
| Chapter 3 | Bool.pdf Boolean_operators.pdf if.pdf if_else.pdf match_case.pdf | ch04-conditionals |
| Chapter 4 | Chapter 4 - Part 1 - Loop Theory.pdf Chapter 4 - Part 2 - For Loop.pdf Chapter 4 - Part 3 - While Loop.pdf Chapter 4 - Part 4 - Controlling Loops.pdf Chapter 4 - Part 5 - Nested For.pdf | ch05-loops |
| Chapter 5 | Build_in_functions.pdf Example_writing_a_function.pdf Mutable_vs _immutable .pdf New_type_None.pdf Parameters.pdf Self_defined_functions.pdf The_structure_of_program.pdf What_is_ a_funtion.pdf | ch06-functions |
| Chapter 6 | Chapter 6 - Part 3 - More Code Examples on Classes.pdf Chapter 6 - Part 4 - List.pdf Chapter 6 - Part 5 - List Builtins and Methods.pdf Chapter 6 - Part 6 - Matrix.pdf Chapter 6 Part 1 - Introduction to Classes.pdf Chapter 6 Part 2 - More on classes.pdf String_methods.pdf | ch07-classes、ch08-lists-tuples |
| Chapter 7 | Appending_.pdf CSV.pdf Files.pdf Reading_from_file.pdf Writing_to_file.pdf | ch09-files-csv |
| Chapter 8 | Chapter 8 - Part 1 - Introduction to modules.pdf Chapter 8 - Part 2 - Math.pdf Chapter 8 - Part 3 - Random.pdf Chapter 8 - Part 4 - Dates.pdf Chapter 8 - Part 5 - Formating datetime.pdf Chapter 8 - Part 6 - Time.pdf | ch10-modules |
| Chapter 9 | Errors.pdf Handling_exceptions.pdf Run-time_errors.pdf | ch11-errors |
| Chapter 10 | Chapter 10 - Part 1 - About data.pdf Chapter 10 - Part 2 - Dictionaries.pdf Chapter 10 - Part 3 - CSV.pdf Chapter 10 - Part 4 - JSON.pdf Chapter 10 - Part 5 - Own modules.pdf | ch12-dicts-sets-json |
| Chapter 11 | installing_numpy.pdf packages.pdf sets.pdf tuples.pdf type_conversions.pdf using_numpy.pdf | ch08-lists-tuples（元组）、ch12-dicts-sets-json（集合）、ch10-modules（包与 NumPy） |

说明：Chapter 11 同时包含 tuples / sets / packages / NumPy，因此分散在第 8、10、12 讲；Chapter 6 同时包含类与列表，分散在第 7、8 讲。这是按主题合并的结果，不是漏抓。

### 过程精讲：用证据管理复习优先级

课程评分、项目规则与教学材料是三类不同信息。评分规则必须保留原始出处和日期；学习计划则可按掌握程度调整。不能从某章资料未出现推断“不考”，也不能把个人拓展题当官方往年题。本页历史目录关于Chapter12为空的说法已被11月27日代码包更新，现以新Chapter12讲次为学习入口。

```python
def weighted(exercise, project, exam):
    return .25 * exercise + .25 * project + .5 * exam
print(weighted(4, 3, 2))
```

输出2.75。这只是按页面列出的等级权重做的算术练习，不代替各部分合格门槛、官方总分换级或最终进位规则；勿混用不同计分尺度。

> **自测方式**：先遮住输出，按语句写下状态变化，再运行验证；出现差异时先检查类型、边界与副作用。

## 例题 1：算一次总分

<div class="worked-example" markdown="1">
<div class="example-label">练习 4 级、项目 3 级、考试 5 级，课程等级是多少？</div>

按公式：0.25×4 + 0.25×3 + 0.5×5 = 1 + 0.75 + 2.5 = 4.25，四舍五入为 4 级。

若考试掉到 3 级：0.25×4 + 0.25×3 + 0.5×3 = 3.25 → 3 级。考试权重决定了它是最敏感的一项。

</div>

## 例题 2：练习分怎么变成等级

<div class="worked-example" markdown="1">
<div class="example-label">某学生每周拿满 20 分，共 11 周，总 220 分；等级区间是 230–274 为 3 级、185–229 为 2 级，他几级？</div>

220 落在 185–229 → 2 级。差 10 分到 3 级，相当于多做对半周练习或上台讲 5 次题（每次 2 分）。

</div>

## 例题 3：该先复习哪一块

<div class="worked-example" markdown="1">
<div class="example-label">只剩两周，练习已 3 级、项目未开始、考试未准备，时间怎么分？</div>

先把项目做到能通过（占 25%，且三周任务可压缩为最小可用版本），再用剩余时间刷考试题型（占 50%）。练习边际收益最低，维持即可。

</div>

## 方法清单

1. 先确认本周 section 属于材料区还是练习区
2. 读 slides → 看 video → 在 IDLE-Mod 跟敲示例
3. 练习先在本地跑通样例，再进 CodeGrade 提交
4. 每周记录练习得分，对照 140/185/230/275/320 的等级线
5. 项目与考试优先于刷练习（权重 25% + 50%）
6. 复习时用本页视频索引定位薄弱主题，而不是从头看所有视频
