---
id: 30331/cv-assignment
course_id: "30331"
slug: cv-assignment
chapter: 第 2 章 学位规划与求职材料
order: 4
archetype: guide
quality: handcrafted
title: 第 4 讲 · CV 作业：结构、写法与提交
subtitle: 'The CV Assignment: Structure, Writing and Submission'
tldr: 掌握 11 项 CV 核心结构、10 秒可读与 ATS 单栏硬规则、LUT 英芬样板差异，以及无实习学生用项目填补实战经历法。
prerequisites:
  - 已完成第 1 讲对软件工程岗位分类与 12 月起暑期实习招聘节奏的认知
  - 梳理好个人教育背景、课程软件项目、语言成绩及课外技术成果清单
outcomes:
  - 准确梳理 CV 的 11 个标准组成部分，区分 7 项必备模块与 4 项“有才写（if you have some）”模块
  - 严格执行九项格式硬指标（10 秒规则、1–2 页、≥9–10 pt 字号、单栏 ATS 友好友好关键词及全篇一致等级词）
  - 依据 LUT 英芬双语样板规避“使用学校邮箱”等常见硬伤，按本地习惯规范本地化表达
  - 针对零正式实习背景，运用“强动词 + 技术栈 + 对象规模 + 量化产出”重构个人项目与竞赛成果，导出规范 PDF 提交
exam_points:
  - tier: must
    title: CV 的 11 个组成部分（7 必备 + 4 可选）与 10 月底 PDF 提交要求
    detail: Assignment 3 要求结合 LUT Career Services 与 TEK 范例制作英文或芬兰文 CV，于 **10 月底以 PDF 格式上传**。必备七项：**Headline、Personal information、Short profile、Education（学生阶段置于工作经历之前）、Work experience、Language skills、IT skills**；可选四项（if you have some）：**Projects、Positions of trust、Competence certificates、References**。
  - tier: must
    title: 九条格式硬要求（10 秒可读规则、1–2 页与 ATS 机器解析兼容）
    detail: CV 须做到让雇主在 **10 秒内**抓取关键信息：标准 **1–2 页**、标题显眼、**字号 ≥ 9–10**、全篇采用**要点句（bullet points）**、日期与技能等级写法全文一致、按岗位匹配度排序（突出 **3–5 段**最相关经历）、单栏排版兼容 **ATS 招聘扫描机器人**并零拼写语法错。
  - tier: warn
    title: 在求职简历中使用 `@student.lut.fi` 学校邮箱或分栏图文简历
    detail: >-
      LUT 官方样板用醒目红字标明 **`Email: Not LUT or LAB address!`**（芬兰文版 *Ei LUT/LAB s-posti!*），求职必须填写毕业后不失效的个人规范邮箱；同时禁止使用花哨多栏、文本框与图形化技能进度条，以免 ATS 读取乱码。
  - tier: warn
    title: 技能栏乱写“熟悉/精通”而不给统一分级，或无经验者干脆留空工作经历
    detail: 技能必须统一使用可比照等级（如 `Native / Excellent / Good / Intermediate / Basics` 或芬兰语 *Äidinkieli / Erinomainen / Hyvä / Perusteet*）；无全职实习的本科生应坦诚注明暂无正式雇佣经历并立即指向自研开源项目、黑客松与课程大作业成果。
practice:
  - id: q1
    prompt: 一份工程学生英文 CV 草稿在核查时发现以下四处问题：① 联系信息栏填了 `firstname.surname@student.lut.fi`；② 使用了精美的双栏排版配左侧深蓝技能星级进度条；③ 工作经历写着“熟悉 Python，擅长团队合作”；④ 教育背景排在高中之前、页数共 3 页（含大量高中社团）。请逐项指出隐患并给出可直接修改的方案。
    hint: 对照 LUT 官方样板的邮箱禁忌、ATS 纯文本解析机制、强动词量化写法以及 1–2 页相关度筛选规则作答。
    answer: ① **邮箱错误**：学校邮箱存在毕业失效与转发受限风险且违反官方样板 `Not LUT or LAB address!` 警示，须改为 `firstname.surname@gmail.com` 等稳定个人规范邮箱；② **ATS 解析崩溃**：双栏与星级图形条会导致 ATS 机器人将文本读成错乱碎片或漏掉技能关键词，须重构为**纯单栏线性版式**并采用标准纯文本列表；③ **空洞措辞**：去掉“熟悉/擅长”主观形容词，技能拆成 `Python — Proficient` 等统一等级词，团队能力改写为“在 5 人 6 周项目中协调周会与 Trello backlog”；④ **篇幅超标冗余**：高中经历缩为“学校、时间、毕业年份”一行甚至略去无关社团，把整份 CV 精准压缩在 **1–2 页**并仅突出与软件岗匹配的 3–5 段重点经历与项目。
  - id: q2
    prompt: 请将以下平淡无奇的学生自述改写为符合“动作动词 + 技术栈 + 对象规模 + 可核查结果”的英文 CV 要点句：“我在软件工程大一团队项目里负责后端开发，写了数据库和几个接口，最后我们组圆满完成了演示。”
    hint: 挑选用强动词（如 Built / Designed / Implemented）开头，补全团队人数、技术组件名与具体交付量词（如接口数或测试结果）。
    answer: 规范改写示例：`"Built and documented the RESTful backend for a 5-person university timetable project using Python (FastAPI) and SQLite; designed 10 API endpoints, implemented unit tests covering 90% of conflict-detection cases, and delivered the live prototype in the final review."`（动词 **Built/designed** 起手，清晰交代团队规模、具体技术栈、接口数量与验证结果，满足 HR 10 秒扫读与 ATS 关键词抓取）。
  - id: q3
    prompt: 如果你是一名没有任何正式公司实习经历的双学位一年级软件工程新生，如何在“Profile”与“Work Experience / Projects”板块诚实展示自身竞争力，从而既不编造经历又能打动 12 月开放申请的暑期实习招聘官？
    hint: 参考课程真实一年级学生 CV 布局：突出在读双学位身份、可工作时间段（Availability）、自驱代码作品集（GitHub）与黑客松实践。
    answer: ① **Profile 四句式定调**：写明双学位大一身份、已掌握核心开发技术栈（Python/TypeScript/Git 等）、明确的暑期实习求职目标及**关键可用时间线**（如 `Available part-time during term, full-time in summer 2027`）；② **Work Experience 诚实转化**：坦诚注明暂无正式全职/实习头衔，但紧接着明示实战能力源于个人开源工具、课程大型项目及行业黑客松（如 `Energy Hackathon`）并强调**可迁移技能**（问题解决、快速自学与敏捷协作）；③ **将 Projects 推至核心视觉区**：附上可访问的 GitHub 仓库链接，每项用 1–2 行写清技术栈与解决痛点；④ 补充语言考级（如 IELTS / 芬兰语 A1）与团队信任职务。
glossary:
  - en: Curriculum Vitae (CV) vs Resume
    zh: 履历与简历
    note: 欧洲学术与职场常称 CV（或 Resume），本课程标准作业要求控制在 1–2 页且以 PDF 提交。
  - en: 10-Second Rule
    zh: 10 秒速读法则
    note: 招聘官通常在 10 秒内扫完姓名头衔、最近教育/经历与关键词，要求版式清晰、重点一眼跳出。
  - en: Applicant Tracking System (ATS)
    zh: 申请人自动跟踪筛选系统
    note: 网申时先于人工读取简历的解析程序，要求采用单栏纯文本逻辑、规范标准章节标题与岗位关键词。
  - en: Short Profile
    zh: 个人简介摘要
    note: 置于顶部的 3–4 句高度浓缩自述：身份背景、核心能力方向、佐证成果及目标/可用工作时间。
  - en: Transferable Skills
    zh: 可迁移通用技能
    note: LUT 样板特别强调的非纯编程软实力（问题解决、团队协同、时间管理），哪怕非 IT 打工亦能证明可靠性。
  - en: Skill Level Scale
    zh: 统一技能等级体系
    note: 全文须统一使用清晰档位（如 Native / Excellent / Good / Intermediate / Basics）标定工具与语言水平。
  - en: Position of Trust
    zh: 信任职务
    note: 社团理事、学生组织干事或比赛队长等担责履历，对缺乏正式工作经验的在校生极具背书价值。
  - en: References
    zh: 推荐人栏
    note: 可写 "References available upon request"（应要求提供）或附作品集/GitHub 入口，勿未经许可公开他人手机号。
sources:
  - file: 5_Assignments/2_Upload your CV/intro/intro.html
    pages: 全文
    note: 作业说明、Career Services 与 TEK 样板链接、CV 11 个组成部分清单、九条格式规范与 PDF 提交要求
  - file: FYC CV (EN).pdf / FYC CV (FI).pdf
    pages: p1
    note: LUT 官方英芬样板对比：禁用学校邮箱警示、Profile 结构、教育前置于工作、等级词汇及可迁移技能提醒
  - file: 课程匿名一年级双学位学生 CV 样例
    pages: p1
    note: 零正式实习学生通过可用时间声明、Python/Web 项目、黑客松、竞赛及 GitHub 作品集呈现工程实战能力的示范架构
---

## 1. 作业规格、11 个核心模块与学生排序原则

**Assignment 3（10 月底截止，提交 PDF）**要求结合 LUT Career Services 通用指南与 TEK / FYC 样板打造个人第一份标准化求职 CV。课程作业规范明确列出简历的 **11 个标准板块**——其中前七项为无论有无经历均须具备的基石模块，后四项标有 *“if you have some”*（有则展示）：

| 编号 | 英文模块名 | 中文模块与归属 | 在读学生排版要领与样板规则 |
|---|---|---|---|
| **1–3** | **Headline / Personal Info / Short Profile** | 标题行、个人信息、简短自述（必备） | 标题明写 `CV`；**严禁用 LUT/LAB 邮箱**（`Not LUT or LAB address!`），贴个性化 LinkedIn 或 GitHub 链接；Profile 用 **3–4 句**交代身份、技术主攻方向与可工作时段（如学期兼职+暑期全职） |
| **4** | **Education** | 教育经历（必备，**学生置于工作前**） | 倒序排列：仅保留**最高与最近在读学位**，标明专业项目、已获学分比例及毕业论文方向/核心专业课；高中可缩至一行 |
| **5** | **Work Experience** | 工作经历（必备） | 每份申请优选最相关的 **3–5 段**；若暂无正式软件公司实习，切勿编造或留一片空白，应说明实践经验源于开源/竞赛/校内项目，或将兼职零售、客服等经历放进 *More experience* 突出**可迁移技能** |
| **6–7** | **Language Skills / IT Skills** | 语言与 IT 技能（必备） | 采用“工具/语种 + 等级”两列对齐；等级词汇全篇严禁混搭（如统一选用 `Native / Excellent / Good / Intermediate / Basics`） |
| **8–11** | **Projects / Positions of Trust / Certificates / References** | 项目、信任职务、证书与推荐人（有则写） | 零实习新生应将 **Projects** 推为视觉核心（写清技术栈与功能产出）；内容精简时可将职务/证书/爱好合并收拢为单栏标题以防版面破碎；推荐人一般写 **`References available upon request`**（须先征得同意） |

## 2. 九条格式铁律、10 秒法则与 ATS 机器解析防线

精美的视觉模板不能挽救杂乱的内容结构。任务说明给出九项直接对标招聘官与自动筛选系统的硬指标：**10 秒内快速读懂、篇幅 1–2 页、小标题清晰抢眼、正文 ≥ 9–10 pt 字号、全面采用要点句（Bullet points）替代长段文字、时间线（如 `09/2026–`）与技能等级全局一致、紧扣岗位需求排序、充分兼容 ATS 招聘系统解析，以及零拼写语法差错**。

投递芬兰语岗位时还需留意**本地化（而非直接机翻）**细节：章节对应改用 `KOULUTUS`（教育）、`TYÖKOKEMUS`（工作）、`TAIDOT`（技能）、`KIELITAITO`（语言）、`SUOSITTELIJAT`（推荐人），等级改用芬兰职场习惯词 `Äidinkieli / Erinomainen / Hyvä / Perusteet`，同样附有勿填学校邮箱警示（*Ei LUT/LAB s-posti!*）。

<figure class="diagram">
<svg viewBox="0 0 680 215" width="100%" role="img" aria-label="10秒规则与 ATS 单栏兼容版 CV 视觉排版及要点 STAR/动作公式架构">
  <rect x="8" y="8" width="664" height="199" rx="10" fill="var(--surface)" stroke="var(--line)"/>
  <text x="24" y="34" font-size="13" font-weight="700" fill="var(--ink)">ATS 兼容型学生 CV 双检架构：10 秒黄金第一屏 + 强动词要点句公式</text>
  <rect x="24" y="52" width="298" height="114" rx="7" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="173" y="72" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">单栏版式解剖（1–2 页 / ≥9–10 pt）</text>
  <text x="36" y="92" font-size="11" fill="var(--ink)">[顶部] 姓名 + 岗位头衔 + 个人邮箱 + GitHub</text>
  <text x="36" y="110" font-size="11" fill="var(--ink)">[摘要] 3–4 句 Profile（含暑期可到岗时间）</text>
  <text x="36" y="128" font-size="11" fill="var(--ink)">[主干] Education(在读居前) → Projects / Exp</text>
  <text x="36" y="146" font-size="11" fill="var(--ink)">[底部] IT/Language 统一等级表 + 证书/推荐</text>
  <text x="173" y="160" font-size="9" text-anchor="middle" fill="var(--bad)">✗ 禁多栏、文本框、技能星级图、学校邮箱</text>
  <rect x="338" y="52" width="318" height="114" rx="7" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="497" y="72" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">经历与项目提炼公式（替代平庸自述）</text>
  <text x="350" y="94" font-size="11" font-weight="600" fill="var(--ink)">强动词开头 + 技术栈 + 对象规模 + 量化结果</text>
  <text x="350" y="113" font-size="10" fill="var(--bad)">弱：Worked on a team project using Python.</text>
  <text x="350" y="131" font-size="10" fill="var(--ok)">强：Built a subtitle tool (Python, FastAPI) in</text>
  <text x="362" y="146" font-size="10" fill="var(--ok)">a 4-person team; exported SRT &amp; Anki decks.</text>
  <text x="497" y="160" font-size="9" text-anchor="middle" fill="var(--accent)">配合 STAR 法则压缩，让每条经历都可被面试官追问</text>
  <rect x="24" y="176" width="632" height="22" rx="4" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="340" y="191" font-size="11" font-weight="600" text-anchor="middle" fill="var(--warn)">交稿前必测：10 秒扫读能否抓准专业与三大工具？PDF 复制到记事本后结构文字是否完整不乱码？</text>
</svg>
<figcaption>图 1：兼顾招聘官 10 秒速读第一屏设计与 ATS 机器纯文本解析兼容性的学生 CV 蓝图</figcaption>
</figure>

<details class="deep-dive" markdown="1">
<summary>深水解析：无实习经历的大一双学位新生如何靠“自驱作品集 + 明确档期”突围</summary>

查看课程匿名高分大一新生真实简历范例可以看到“零公司经历”破局的四大法宝：**① 明确写死可工作时段**（在联系栏直写 `Part-time during term, full-time summer 2027` 极大减少招聘官筛人顾虑）；**② 在工作经历处坦诚交代实战来源**（明确标示虽无正式雇佣头衔，但具备独立开源 Python 工具、本地 LLM 部署及企业黑客松实战）；**③ 用具体课程名与自研项目支撑技术栈**（将数据结构、数字逻辑、UML 建模与 GitHub 可验证代码链接并列）；**④ 用定量证书锚定语言门槛**（如英语标出 IELTS 6.0、芬兰语标明 A1 Basics），整页饱满有力却不越过 1–2 页红线。

</details>

## 3. 要点句重构演练与交稿前双检清单

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 对一份学生技术简历执行“10 秒规则 + ATS 纯文本”双检与精简</div>

1. **ATS 剥离验证**：将导出的 `Firstname_Lastname_CV.pdf` 全选复制粘贴到纯文本记事本。若发现教育和工作板块顺序乱跳或技能词消失，立即删除图形时间轴与隐形表格嵌套，改用标准单栏段落流重写。
2. **10 秒与关键词校准**：把纸面或屏幕展示给不了解你项目的同学 10 秒后收起，检验对方能否立刻答出“主修专业、最近核心项目、最强的 3 个技术工具”以及可实习时段。若不能，精简次要校园琐事并把最匹配目标岗位的 **3–5 段**经历与关键技术栈（Python/TypeScript/Docker/Test Automation 等）顶到第一页上半屏。

</div>

### CV 作业提交前七项核对清单

- [ ] **标题与合规邮箱**：顶部显眼标明 `CV`，使用**非 LUT/LAB** 的稳定个人规范邮箱并附 GitHub / 个性化 LinkedIn
- [ ] **教育前置于工作**：学生阶段将 Education（含双学位项目、已修学分与核心课程）放在 Work Experience 之前
- [ ] **1–2 页与字号达标**：全文压缩在 1–2 页内，正文字号 ≥ 9–10 pt，日期形式与四档技能等级词全程严格一致
- [ ] **强动词要点句**：所有项目与经历采用 `动作 + 技术 + 规模 + 结果` 要点句，完全清除无依据空泛形容词
- [ ] **ATS 纯单栏可解析**：零双栏嵌套、零文本框、零星级图形条，已通过复制进纯文本编辑器验证字序完美可读
- [ ] **无误导出规范命名**：人工核实拼写与语法零失误，以 `Firstname_Lastname_CV.pdf` 单文件 PDF 按 10 月底截止要求提交