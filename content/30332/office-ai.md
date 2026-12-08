---
id: 30332/office-ai
course_id: '30332'
slug: office-ai
chapter: 第 1 章 学习工具与办公软件
order: 2
archetype: stem
quality: migrated
title: 第 2 讲 · 办公软件与 AI（Word、Excel、Copilot）
subtitle: 'Office Software and AI: Word, Excel and M365 Copilot'
tldr: 第 1 讲把“去哪找”讲完了，本讲讲“找到之后用什么写”
prerequisites:
- 已掌握「学习工具与 AI」前面章节核心内容
outcomes:
- 用 Word 的样式与引用工具写出格式一致的长文档，并导出 PDF
- 按“可编辑 / 可审阅 / 可查看 / 不可下载”设置共享权限
- 用 Excel 做一张表、一个透视汇总与一张图表
- 判断 Copilot 能做什么、不能做什么（它不在 Word/Excel 里）
- 用 Copilot 建一个可重复使用的 Agent
exam_points:
- tier: must
  title: Word 共享的四种权限；导出 PDF 的路径（File → Export → Downl
  detail: Word 共享的四种权限；导出 PDF 的路径（File → Export → Download as PDF）；Excel 图表的四步；Copilot 是网页/手机应用且不在 Word/Excel 内；Copilot Agent 的作用。
- tier: warn
  title: 易错 1
  detail: 以为 Copilot 在 Word 里。课件原文：works alongside Office tools, but not directly inside Word/Excel。
- tier: warn
  title: 易错 2
  detail: 共享时默认给“可编辑”。发给教师应用 View 或 Review，否则对方误改会让版本混乱。
- tier: warn
  title: 易错 3
  detail: 用合并单元格与文本型数字做表。透视表与图表都会失败。
- tier: warn
  title: 进阶
  detail: 能解释“为什么官方模板能省时间”：它把格式规范固化成样式，样式又驱动目录与编号，改动内容时结构自动更新。
practice:
- id: q1
  prompt: 写出 Word 中“可编辑 / 可审阅 / 可查看 / 不可下载”四种权限各自适用的场景。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: Can edit：小组共同撰写；Review：请教师或同学提意见但不改正文；View：只让对方看进度；Can’t download：含个人信息、访谈原文或未公开数据的材料。
- id: q2
  prompt: 把一份 30 页的 Word 文档导出为 PDF，列出导出前必须检查的三件事。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 检查目录与页码是否更新、图表编号与交叉引用是否连续、字体与页边距是否被替换；另外确认 PDF 里图片清晰、没有空白页。
- id: q3
  prompt: 给定一张“班级 / 姓名 / 成绩”的表，说明如何用透视表算出每班平均分，并选一种合适的图表。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 选中整表 → Insert → PivotTable；行放“班级”，值放“成绩”并设为平均值；图表选柱状图（比较各班），不用饼图（饼图适合占比）。
- id: q4
  prompt: Copilot 能做什么、不能做什么？各写三条，并说明“不在 Word/Excel 内”对工作流的影响。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 能：总结长文、改写、生成想法/提纲/清单、准备邮件与计划、读文件（用 + 号加文件）。不能：直接在 Word/Excel 内部改文档、保证事实正确、替代你自己的核对与判断。影响：需要在 Copilot 与 Office 之间复制粘贴，产出要人工校对后再进文档。
- id: q5
  prompt: 设计一个用于“每周检查作业格式”的 Copilot Agent：写出它的角色、目标与三条规则。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 角色：“You are a formatting checker for LUT course reports.” 目标：“Find formatting inconsistencies against the official template.” 规则：①只列问题与位置，不改写内容；②按“标题层级 / 图表编号 / 参考文献 / 页边距”四类输出；③不确定时标注“needs human check”。
glossary:
- en: Microsoft 365
  zh: 微软 365 套件
  note: Word, Excel, PowerPoint, OneDrive, Teams and Copilot for all LUT students.
- en: style
  zh: 样式
  note: A named set of formatting rules applied to headings and body text.
- en: heading level
  zh: 标题层级
  note: H1/H2/H3 structure that also feeds the table of contents.
- en: citation tool
  zh: 引用工具
  note: Built-in Word feature for references and bibliographies.
- en: version history
  zh: 版本历史
  note: OneDrive keeps older versions so you can restore them.
- en: document privileges
  zh: 文档权限
  note: Can edit, review, view, or can’t download.
- en: collaboration
  zh: 协作
  note: Real-time co-editing and commenting in Word and Excel.
- en: export as PDF
  zh: 导出 PDF
  note: File → Export → Download as PDF.
- en: pivot table
  zh: 透视表
  note: Summarises large tables by rows, columns and values.
- en: chart type
  zh: 图表类型
  note: Pie for proportions, bar for comparison, line for trends.
- en: M365 Copilot
  zh: 微软 Copilot
  note: AI assistant in web and mobile apps; works alongside, not inside, Word/Excel.
- en: prompt
  zh: 提示词
  note: The instruction you give the AI; output quality reflects input quality.
- en: Copilot Agent
  zh: Copilot 智能体
  note: A reusable assistant that remembers its role, goals and rules.
- en: free version
  zh: 免费版
  note: Available with a LUT account.
- en: OneDrive sync
  zh: OneDrive 同步
  note: Files sync automatically across devices.
sources:
- file: Lecture 2 Office software and AI.pdf.txt
  pages: p3
  note: Office 365 的组成、跨平台、OneDrive 同步、安全环境
- file: Lecture 2 Office software and AI.pdf.txt
  pages: p4
  note: Word 的定位、引用工具、协作、样式与模板、版本历史、论文模板提示
- file: Lecture 2 Office software and AI.pdf.txt
  pages: p5
  note: 共享文档的步骤与四种权限
- file: Lecture 2 Office software and AI.pdf.txt
  pages: p6
  note: 导出 PDF 的四步与 “Your document is ready” 对话框
- file: Lecture 2 Office software and AI.pdf.txt
  pages: p7–p8
  note: Excel 的用途、透视表、模板；Insert → 选数据 → 选图表 → Format
- file: Lecture 2 Office software and AI.pdf.txt
  pages: p9–p10
  note: Copilot 的定义、能力清单、免费版、AI Chat 与 + 号加文件
- file: Lecture 2 Office software and AI.pdf.txt
  pages: p11
  note: Copilot Agents 的定义与创建步骤
- file: （跳过）
  pages: p1、p12
  note: 封面与结束空白页
- file: （补充）
  pages: —
  note: “报告流水线”的五阶段与导出前检查项，属于基于原文功能的流程化整理
---

## 一、Microsoft 365 在 LUT 是什么

它是一整套面向所有 LUT 学生的生产力工具：提供 Word、Excel、PowerPoint、OneDrive、Teams 与 Copilot AI；可在桌面、浏览器与手机上使用；文件通过 OneDrive 自动同步；支持实时协作与 AI 辅助的工作流；是经学校批准、可用于学习与研究的安全环境。

这句话里有两个容易被忽略的词：**自动同步**与**安全环境**。前者意味着你不需要“记得保存”，后者意味着你不应该把课程材料搬到未经批准的个人网盘。

## 二、Word：写作的主工具

Word 是写报告、论文、文档与学位论文的主工具：多数书面作业要求用它提交；它支持学术写作的引用与参考文献工具；支持实时协作编辑与评论，能保证小组作业与长文档的格式一致；内置样式、标题、引用与模板；与 OneDrive 完全集成，提供自动保存与版本历史；桌面、浏览器、手机都能用。

### 2.1 一个省时间的技巧：官方论文模板

课件给了一个非常实用的提示：用搜索工具在 eLUT 上找到**官方且最新的 LUT 学位论文 Word 模板**；这个模板稍作修改就能用于课程作业。它的价值在于：页边距、字体、标题层级、封面与参考文献格式已经符合学校要求，你只需要替换内容。

### 2.2 共享文档：四种权限

共享的步骤是：找到要共享的人，或直接输入邮箱地址；**设置文档权限**——可编辑（can edit）、可审阅（review）、可查看（view）、或不可下载（can’t download）；加一句消息说明这份文档是什么；“复制链接”会生成可分享的链接（记得同时设对权限）；“发送”会把链接与消息发给选定的人。

| 权限 | 对方能做什么 | 什么时候用 |
| --- | --- | --- |
| Can edit | 直接改正文 | 小组共同撰写 |
| Review | 用修订/批注提意见，不直接改 | 请同学或教师评审 |
| View | 只能看 | 发给教师确认进度 |
| Can’t download | 能看但不能下载 | 含敏感或个人数据的材料 |

### 2.3 导出 PDF

操作只有四步：打开 File 菜单 → 选择 Export → Download as PDF → Word 弹出 “Your document is ready” 对话框后按 Download。导出前先检查三件事：目录页码是否更新、图表编号是否连续、字体是否被替换。

### 2.4 长文档靠三件事维持秩序

第一，**样式驱动结构**：标题 1/2/3 用样式而不是手动加粗，目录与编号才会自动更新；第二，**分节符控制页眉页脚**：封面、目录、正文各一节，页码从正文重新开始；第三，**版本历史**：OneDrive 会保留旧版本，改坏了可以回到上一版，不必靠“final_v2”这种文件名。

### 2.5 协作冲突怎么处理

两人同时改同一段时，Word 会保留双方的修订。处理顺序是：先看版本历史确认谁改了什么，再逐条接受或拒绝；评审阶段统一用 Review 权限收意见，定稿阶段只留一个人有编辑权。这一步能避免“最后一份文件是谁的”这种典型小组事故。

### 2.6 为什么用链接而不是附件

把 Word 文件作为附件发给五个人，你会得到五个版本；发共享链接，只有一份文件。课件强调 OneDrive 是“与教师共享文档的主要方式”，原因就在这里：链接指向同一份真源，权限可以随时收回，版本历史可以追溯。

判断标准很简单：需要对方**改**，给可编辑链接；需要对方**看**，给只读链接；需要对方**评**，给 Review 链接。附件只用于“必须留一份不可改的快照”，例如提交到 Moodle 的最终 PDF。

### 2.7 引用工具到底替你做了什么

Word 的引用与参考文献工具做三件事：把你输入的来源（作者、年份、标题、出版信息）存成一条记录；在正文插入引用标记；在文末按选定样式自动生成参考文献列表。它的价值不是“帮你查资料”，而是“保证正文标记与文末条目一一对应，并且在改动顺序后自动重排”。

因此有两个操作纪律：来源信息必须自己核对（工具不会验证真伪）；样式一经确定就全文统一，不要手工改某一条的格式，否则自动重排会把它改回去。

课程报告常见的要求是“正文有引用、文末有列表、格式统一”。三者都做到，才算“按学术格式报告”——这正是本课程学习成果里的一条。

## 三、Excel：数据、计算与图表

Excel 能做的事：创建与编辑表格、计算与结构化数据；用公式、函数与**透视表（pivot tables）**分析数据；用图表把信息可视化；通过 OneDrive 实时协作编辑；使用预算、计划、数据跟踪等模板；尤其适合实验报告、研究数据、统计与项目工作。

课件还给了一句很坦诚的建议：请通过搜索网上适合自己学习风格的教程来掌握 Excel 基础。换句话说，课堂不讲函数语法，但作业会用到。

### 3.1 从数据到图表

课件给的四步是：选 Insert 选项卡 → 选中数据 → 选图表类型（示例用的是饼图 Pie chart）→ 右键点图表并选 Format 进行编辑。

1. 把原始数据整理成“一行一条记录、一列一个字段”的规范表
2. 选中数据区域（含表头）
3. Insert → 选择图表类型（比较用柱状、趋势用折线、占比用饼图）
4. 右键图表 → Format，改标题、坐标轴、数据标签
5. 把图表复制到报告时，保留数据来源与单位

> **先规范再分析**：透视表与图表都依赖“规范表”。如果第一行不是表头、或同列混了数字与文字，后面每一步都会出错。

### 3.2 三个最基本的计算

课件只要求会用公式、函数与透视表，没有列具体函数。作为操作补充（非课件原文），学生最常用的是三个：`SUM` 求和、`AVERAGE` 求平均、`COUNTIF` 条件计数（例如统计不及格人数）。它们的共同前提仍是规范表：一行一条记录、一列一个字段。

写公式时用单元格引用而不是手打数字，表格增删行后结果才会自动更新；做完后用一两个手算结果抽查，避免整列引用错位。

### 3.3 透视表的四步

透视表的价值是把几百行数据压成几张汇总。四步是：选中规范表 → Insert → PivotTable → 在字段面板把字段拖到四个区域：**行**（分类维度）、**列**（第二维度）、**值**（要计算的数字，默认求和，可改为平均/计数）、**筛选**（用于切片）。

常见错误是“值”区放了文本字段，结果只能计数；或行区放了唯一值（如姓名），汇总等于没汇总。判断标准：透视后的行数应明显少于原始行数，否则说明维度选错了。

## 四、M365 Copilot：AI 助手，但不在 Word/Excel 里

Copilot 是 AI 助手，有网页版与手机应用；帮做通用任务：写作、总结、解释、头脑风暴；能生成文本、想法、大纲、邮件与学习笔记；适合做规划、调研与理解复杂主题；**它与 Office 工具并肩工作，但并不直接在 Word/Excel 里面**；用 LUT 账号可以使用免费版。

它能帮你做的事（课件清单）：总结长文档或文章；重写或改进你的文本；为项目或作业生成想法；创建解释、示例、图表或清单；准备邮件、报告或学习计划。

### 4.1 怎么用：聊天与“+”号

打开 Copilot 后，在 AI Chat 里直接打字或说话即可；它能读取并分析不同类型的文档与文件；用 **“+”号**可以把内容加给它——从你的电脑，或从 OneDrive 云端。

### 4.2 Copilot Agents：把重复的指令变成助手

Agent 是可定制的 AI 助手，你可以创建一个来**重复或自动执行特定任务**。它的意义是：不必每次都给同样的指令，而是建一个记得自己角色、目标与规则的助手。

创建步骤：直接输入你的想法，或浏览现成的 Agent；Copilot 会引导你完成流程；在配置页可以修改，或从零创建你想要的 Agent；**技巧**是看看现成 Agent 是怎么做的，从中学；如果卡住，就问 Copilot 下一步怎么做。

> **Copilot 的两个边界**：第一，它不在 Word/Excel 内部，所以“在文档里点一下自动改全文”这种操作不要期待；第二，它生成的内容仍需要核对，并按各课程要求写 Declaration of AI usage。

### 4.3 给 Copilot 的提示词写成四段

可复用的结构是：**角色**（你是谁、按什么标准判断）→ **任务**（要产出什么）→ **上下文**（课程要求、受众、已有材料，用 + 号上传）→ **输出格式**（几段、多长、要不要清单）。四段齐全，产出才稳定；缺哪一段，就等着返工哪一部分。

- 角色：Act as a thesis supervisor in software engineering.
- 任务：Review Section 3 and list three weaknesses with locations.
- 上下文：上传课程评分标准与本节草稿。
- 格式：A table with columns Issue / Location / Suggested fix, max 8 rows.

### 4.4 Copilot 的三种安全用法与三种危险用法

安全用法：让它解释一段你没读懂的方法；让它按评分标准列出你草稿的薄弱点；让它把长表格改写成三行摘要（你再核对数字）。这三种都发生在“你已经有一份自己的工作”之后。

危险用法：让它直接写出你还没想的结论；让它生成参考文献（极易编造）；让它把整段英文改写成“看起来专业”的句子而你无法核对。判断标准仍是第 6 讲那条：用完能不能脱稿讲出来。

### 4.5 把 Copilot 的产出搬进文档的三条路径

第一条是复制文本：适合短清单与提纲，粘进 Word 后必须套用本文章的样式，否则字体会突然变样。第二条是让 Copilot 生成文件再下载：适合表格与演示骨架，下载后放在 OneDrive 同一文件夹，避免出现“桌面版”和“云端版”两个真源。

第三条是手工转录：听起来最笨，但对“必须自己负责的结论”最安全——你读一遍、写一遍、核一遍，错误会在这一步暴露。三种路径可以混用：骨架用第二条，措辞用第一条，结论用第三条。

## 五、三个工具如何配合：一份报告的流水线

| 阶段 | 工具 | 产出 |
| --- | --- | --- |
| 收集与整理数据 | Excel | 规范表、透视汇总、1–2 张图表 |
| 列提纲与写初稿 | Word（可用 Copilot 生成提纲） | 带标题层级的草稿 |
| 排版与引用 | Word 样式 + 引用工具 + 官方模板 | 格式一致的正文与参考文献 |
| 评审与修改 | Word 共享（Review 权限）+ 评论 | 带批注的版本 |
| 提交 | Word → Export → PDF；Moodle 提交 | PDF 文件 |

> **Copilot 的数据边界：能贴什么不能贴什么**：校园版 Copilot 分两种入口：**网页聊天（带商业数据保护）**输入不会被用于训练模型，**Office 内嵌**只处理你当前文档。红线是：任何时候不要把**他人个人数据**（同学作业、成绩单、身份证件）贴进任何 AI 工具——这受 GDPR 与学校政策双重约束。小组项目里用 AI 生成初稿没问题，但提交前要能逐句解释内容（老师会当面问）。

## 典型例题与解析

<div class="worked-example" markdown="1">
<div class="example-label">例 1 用官方模板写一份 10 页课程报告并导出 PDF</div>

**第 1 步：**在 eLUT 搜索并下载最新的 LUT 学位论文 Word 模板；另存为课程报告文件名，放在 OneDrive 的课程文件夹。

**第 2 步：**用模板自带的标题样式写章节（不要手动加粗改字号）；写完后更新目录，检查页码。

**第 3 步：**用引用工具插入参考文献；正文中的引用与文末列表要能一一对应。

**第 4 步：**插入 Excel 生成的图表，统一图注编号（Figure 1、Figure 2）。

**第 5 步：**File → Export → Download as PDF；打开 PDF 检查分页、字体与图表清晰度。

**判断标准：**目录页码正确、图表编号连续、字体未被替换、参考文献格式统一。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 2 把文档发给教师评审，而不是直接给编辑权</div>

在 Word 里点共享，输入教师邮箱；权限选 **Review**（可提批注与修订，但不能直接改正文）；消息里写“Please review Section 2–3 by Friday; comments only, I will apply the changes.”；发送链接。

为什么这样选：教师需要能标注问题，但不需要改动你的正文；你保留修改权，版本不会被两个人同时改乱。

如果对方只是要看进度，选 View；如果材料含访谈原文或个人信息，勾选 can’t download。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 3 用 Excel 把实验数据变成一张图</div>

把数据整理成两列（例如“温度 / 产率”），第一行是表头；选中整个区域（含表头）；Insert → 选择散点图或折线图；右键图表 → Format，改坐标轴标题与单位，加上数据标签。

若要按组汇总，先插入透视表：行放“组别”，值放“产率”的平均值；再用透视结果做柱状图。

**常见错误：**把单位写进单元格（“25 °C”变成文本，无法计算）；表头有合并单元格；图表没有轴标题，读者不知道数字含义。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 4 用 Copilot 做“复习计划”，再把它固化成 Agent</div>

**第一次（聊天）：**给 Copilot 一段上下文：“I have a 6-lecture course on study tools and AI; exam in 12 days; I can study 90 minutes on weekdays and 3 hours on weekends. Build a day-by-day plan with active recall tasks, and list what to skip if I fall behind.”

**第二次（Agent）：**把这段需求变成 Agent 的角色与规则——“You are my study planner for CT30A1000. Always ask for my available hours first, then produce a day-by-day plan with active recall and a fallback plan.” 之后每次只需说“update my plan”。

**注意：**计划里的课程内容必须回到 Moodle 与课件核对；Copilot 不在 Word/Excel 内，产出要自己复制到文档；提交作业时按课程要求写 AI 声明。

</div>

## 写报告前

- 已从 eLUT 下载最新官方 Word 模板
- 文档已存在 OneDrive 课程文件夹（自动保存已开）
- 标题使用样式而非手动加粗
- 引用工具已设置为课程要求的引用格式
- 图表在 Excel 中生成，编号规则已确定

## 共享与提交前

- 共享权限按对象设置（教师 View/Review、组员 Edit）
- 共享消息写清“这是什么文件、需要对方做什么、什么时候”
- 版本历史中能看到今天的修改记录
- 导出 PDF 后逐页检查分页与图表
- 在 Moodle 提交的是 PDF（若课程要求）
- 按课程要求写了 Declaration of AI usage

### 用 Copilot 时

- 提示词里给了角色、任务、受众、格式与限制
- 上传的是必要文件（用 + 号从电脑或 OneDrive）
- 对产出逐条核对事实与引用
- 没有把 Copilot 产出直接当作自己的分析提交
