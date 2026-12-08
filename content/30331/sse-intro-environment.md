---
id: 30331/sse-intro-environment
course_id: "30331"
slug: sse-intro-environment
chapter: 第 1 章 学习环境与团队协作
order: 1
archetype: guide
quality: handcrafted
title: 第 1 讲 · 软件工程系、学习环境与课程要求
subtitle: Software Engineering at LUT, Study Environment and Course Requirements
tldr: 掌握 LUT 软件工程双校区与三段学位体制、60 学分与先修链纪律、三类支持窗口及强制 AI 使用声明规范。
prerequisites:
  - 已完成 LUT 学生账号激活及数字导览基础系统配置
  - 已在 Sisu 查看软件与系统工程双学位培养方案基本模块
outcomes:
  - 区分软件工程系两校区（Lappeenranta 与 Lahti）、学位阶梯年限（学士 3 年/180 cr、副博士 2 年、博士 3–4 年/30 cr）及三类职业去向
  - 理解“学得快不等于早毕业”的先修链约束，掌握每学年 60 ECTS 与 Periods 1–4 节奏及暑期补修策略
  - 精准分流三类学术支持窗口（Study counsellor Lotta、Study advisor Liam 与 Teacher tutor Siiri）
  - 按照“即使未用也必须声明”原则写出合规的 Declaration of AI usage，并落实本课四项必做作业时间线
exam_points:
  - tier: must
    title: 关键培养数字（1 ECTS ≈ 27h、60 cr/年、≥180 cr）与四项作业节点
    detail: 本科按 3 年共至少 180 学分设计，推荐**每学年 60 credits**（贯穿 **Periods 1–4**，**1 ECTS ≈ 27 小时**）；博士阶段由 LUT Doctoral School 统筹（3–4 年全日制、30 ECTS cr，副博士 Licentiate 2 年）。本课四项必做作业：9 月底信息安全、**9 月 16 日 PSP（9.9 辅导课）**、10 月底 CV、1 月学术伦理。
  - tier: must
    title: Declaration of AI usage 强制覆盖“未使用”且受 Turnitin 双查
    detail: 软件工程系所有含设计与写作的任务均须附 **Declaration of AI usage**（芬兰语 *Ilmoitus tekoälyn käytöstä*）：要么逐项说明工具与用途，要么明确写出**未使用任何 AI**；漏附即判不完整，且声明“未用”但 Turnitin AI 检测偏高亦足以导致不合格。
  - tier: warn
    title: 误以为“提前多修课就能提前毕业”或忽略 Sisu 先修链
    detail: 课程明确警告 **Studying faster does not mean you can graduate faster**——毕业受模块学分、开课周期与先修课限制（如修读 *Object-Oriented Programming* 须先完成 *Fundamentals of Programming* 与 *Software Engineering*）。
  - tier: warn
    title: 混淆三类支持人员职责，或错过毕业奖学金与暑期补修窗口
    detail: 学分认定与 PSP 找 **counsellor（Lotta）**，Sisu 选课报错找 **advisor（Liam）**，职业规划找 **teacher tutor（Siiri）**；非强制夏季学期（6.1–7.31）主要作关键先修课挂科补救。
practice:
  - id: q1
    prompt: 某同学为了早毕业打算第一学年冲刺 85 学分，并在 PSP 中把 Object-Oriented Programming 排在大一下学期，把 Fundamentals of Programming 排在大二上学期。请指出该计划的两处制度性错误并给出修正方案。
    hint: 结合 `"Studying faster does not mean you can graduate faster"`、每学年 60 学分设计及 OOP 的 Sisu 先修条件作答。
    answer: 两处错误如下：（1）**先修链倒置**：Sisu 中 *Object-Oriented Programming* 明确要求先修完 *Fundamentals of Programming* 与 *Software Engineering*，排在其前将导致根本无法选课；（2）**盲目超负荷违背默认节奏**：按每年 60 credits 设计是为保障休息、生活管理、同行社交与实习申请，超量选课不等于早毕业，反而易致挂科断链。**修正**：把两门先修基础课排入大一 Periods 1–4，OOP 顺延至大二，并按 timing template 控制每学期约 30 credits。
  - id: q2
    prompt: 针对以下三个具体问题，分别指出应当联系 LUT 哪一位支持人员（给出职务与邮箱定位），并说明理由：① 交换期间修的学分能否替换选修模块；② Sisu 里错过了一门专业课的考试报名截止时间；③ 困惑毕业后该走产品管理还是博士深造路线。
    hint: 精确匹配 Study counsellor（Lotta）、Study advisor（Liam）与 Teacher tutor（Siiri）三层分工。
    answer: ① **Study counsellor（Lotta Meriläinen, `lotta.merilainen@lut.fi`）**：负责先前学习或校外学分认定（credit transfer inclusion/replacement）、PSP 审阅及学习权延期；② **Study advisor（Liam Hallanoro, `liam.hallanoro@lut.fi`）**：作为 LUT 在校生顾问，专司 Sisu 选课与考试报名、逾期补报及排课操作实务；③ **Teacher tutor（Siiri Leppälampi, `siiri.leppalampi@lut.fi`）**：由本专业教师担任，负责长期专业发展方向与职业路径咨询。
  - id: q3
    prompt: 小组在一份课程设计报告中未使用 AI 撰写正文，但用 M365 Copilot 对摘要缩句并用工具生成了一张系统草图底稿（后由作者重绘核验）。请写出合格的英文 Declaration of AI usage，并指出哪两种错误做法会直接导致不合格。
    hint: 涵盖系统名、具体位置与功能、人工复核声明，对照“未声明/声明未用却被检出/直接复制粘贴”风险。
    answer: >-
      合格声明示例：`"Declaration of AI usage: Microsoft M365 Copilot was used (1) to condense the abstract wording while all technical claims remained author-written, and (2) to draft an initial concept layout for Figure 2, which was manually redrawn and verified by the team. No AI was used to generate code, results, or references."` **两种致挂错误**：① 完全漏写或口头写信未写入提交文档（视为不完整不予评分）；② 谎称 `"No AI was used"` 但正文或摘要有直接粘贴的 AI 文本被 Turnitin 检出高相似/高 AI 占比，直接触发学术不端不合格。
glossary:
  - en: ECTS Credit (≈ 27 h)
    zh: 欧洲学分转换系统学分
    note: LUT 计量工作量标准，1 学分约对应 27 小时学习投入，本科标准节奏每年 60 学分（共 ≥180）。
  - en: Periods 1–4
    zh: 四教学期制
    note: LUT 每学年划分秋两期（P1–P2）与春两期（P3–P4），本导论课即贯穿全年四期。
  - en: Prerequisite
    zh: 先修课程要求
    note: 在 Sisu 选修进阶课前必须先行通过的前置课程，是保障三年准时毕业的核心约束链。
  - en: LUT Doctoral School (LUT DS)
    zh: LUT 博士研究生院
    note: 校级统筹博士项目平台（博士约 3–4 年及 30 ECTS 学分阶段学习，副博士约 2 年）。
  - en: Product vs Consulting Company
    zh: 产品公司与咨询公司
    note: 软件业两类典型雇主：前者研发维护自有软件产品，后者承接外部项目或输出顾问工程师。
  - en: Study Counsellor / Advisor / Teacher Tutor
    zh: 学习辅导员 / 学习顾问 / 教师导师
    note: 三层分工支持体系，依次主责学分与 PSP 审批、Sisu 报名实务操作，以及专业职业规划。
  - en: Declaration of AI Usage
    zh: AI 使用声明（Ilmoitus tekoälyn käytöstä）
    note: 软件工程系含设计写作任务必附板块；须写明具体工具与位置，未用时亦须明确申报未使用。
  - en: PHP Foundation & Timely Graduation Scholarship
    zh: 企业论文奖学金与按时毕业奖
    note: 按时毕业可经 `LUT.graduation@lut.fi` 申领奖励；在企业完成软件本科毕设可获 500 欧元专项资助。
sources:
  - file: 3_Lectures/1_SSEIntro2026.pptx
    pages: slides 2–35
    note: 软件工程系双校区与学位体系、职业地图、Katja 路径、60 学分与先修纪律、三层支持、AI 声明与四项作业节点
---

## 1. 院系架构、学位阶梯与职业去向全景

CT10A9900《软件与系统工程双学位学习导论》（授课教师 Katja Karhu 与 Maria Paasivaara，Lahti 面授并贯穿 **Periods 1–4** 全学年）旨在为新生建立从入学到求职的完整制度地图。LUT 软件工程系成立于 **2020 年**，横跨 **Lappeenranta 与 Lahti** 双校区运行——因此每次核对 TimeEdit 课表时必须同步确认城市、教室与时间。

高等教育阶梯与工作量基准由一组硬指标锚定：**1 ECTS ≈ 27 小时学习投入**；学士按 **3 年（≥ 180 credits，每年 60 credits）**设计；其后衔接软件工程硕士，以及由 **LUT Doctoral School（LUT DS）**统筹的副博士（Licentiate，通常 2 年全日制）与博士（通常 3–4 年全日制，含 30 ECTS 博士阶段学习）。

在职业去向上，学士学位通向三大岗位族：**开发与架构**（Developer、DevOps、Tester、Test Automation、UX、Solution/Enterprise/Technical Architect）、**产品与支持**（Product Owner、Product/Service Designer、信息安全、IT 运维与技术销售）及**领导与前沿方向**（Team Leader、Agile Coach/Scrum Master、AI Specialist、Data Scientist、研究员及创业）。雇主形态主要分为研发自有软件的**产品公司**、按合同交付项目的**咨询公司**以及传统非 IT 企业的内部数字化部门。教师 Katja 的亲历路径（历经互联网泡沫、裁员、创业反思无互补团队、再回职场与请假读博）也印证了三点实战策略：**暑期实习早在每年 12 月便开放申请**、零售/客服等非软件经历同样受雇主看重，以及**同伴永远是最宝贵的职业网络（Your peers are your most valuable network）**。

## 2. 60 学分节奏、先修链约束与三层支持窗口

新生极易陷入“疯狂提前抢课就能早毕业”的误区，但本课明确告诫：**Studying faster does not mean you can graduate faster**。由于学位受模块学分、开课周期与先修关系三重锁定，遵守**每学年 60 credits**（留出精力顾及休息、独立生活、社交网络与求职）才是稳妥之路。夏季学期（5–8 月，多数课 6 月 1 日至 7 月 31 日）并非强制，而是当关键先修课挂科时**唯一不拖慢后续链条的补救窗口**；按时毕业者还可于毕业后两个月内凭 `LUT.graduation@lut.fi` 邮件问卷申领校级按时毕业奖学金（企业完成学士论文另有 PHP Foundation 提供的 **500 欧元**资助）。

遇事切忌乱问耗费一周等待，必须精准匹配**三层官方支持人员**：

| 支持角色 | 负责教师与联系邮箱 | 核心受理范围（精准分流依据） |
|---|---|---|
| **Study counsellor（学习辅导员）** | Lotta Meriläinen · `lotta.merilainen@lut.fi` | 常规学习指导、**PSP 审阅批准**、跨校学分认定（credit transfer）与学习权延期（含每周四 Lahti A142 线下及 Teams 预约） |
| **Study advisor（学习顾问）** | Liam Hallanoro · `liam.hallanoro@lut.fi` | 由 LUT 在校生担任，专门处理 **Sisu 课程与考试报名实务**、逾期补报及排课操作故障 |
| **Teacher tutor（教师导师）** | Siiri Leppälampi · `siiri.leppalampi@lut.fi` | 本学位项目专任教师，负责长期专业能力成长、选课方向取舍与职业规划咨询 |

## 3. 全系强制 AI 声明与全年四项必做任务

软件工程系将透明原则确立为不可越界的底线：**始终如实披露 AI 使用（Always be transparent of your AI usage!）**。所有包含设计与书面写作的课程提交物，正文均**必须附带 `Declaration of AI usage`（芬兰语 *Ilmoitus tekoälyn käytöstä*）**——要么逐条列出使用的 AI 系统及其具体作用位置（插图、校对、灵感等），要么显式声明**未使用任何 AI 工具**。遗漏声明视为文件不完整不予评分；而嘴上写着“未使用”却被 **Turnitin**（同时扫描 AI 文本率与全局文字抄袭率）判出高比例 AI 痕迹，亦足以导致该门课直接挂科并拖累准时毕业。在技术能力上，企业需要的是**精通编程基础、能读懂并审查缺陷代码且善用 AI 提效**的工程师，而非盲从工具输出。

<figure class="diagram">
<svg viewBox="0 0 680 205" width="100%" role="img" aria-label="CT10A9900 四项强制任务全年节点及 Sisu 先修链与 AI 声明闭环">
  <rect x="8" y="8" width="664" height="189" rx="10" fill="var(--surface)" stroke="var(--line)"/>
  <text x="24" y="34" font-size="13" font-weight="700" fill="var(--ink)">CT10A9900 全年四项必做考核轴（Periods 1–4）与两条制度红线</text>
  <rect x="24" y="54" width="146" height="72" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="97" y="75" font-size="11" font-weight="700" text-anchor="middle" fill="var(--accent)">Assignment 1 · 9 月底</text>
  <text x="34" y="95" font-size="11" fill="var(--ink)">信息检索与信息安全</text>
  <text x="34" y="113" font-size="10" fill="var(--muted)">线上完成并达标通过</text>
  <line x1="170" y1="90" x2="186" y2="90" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="186" y="54" width="150" height="72" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="261" y="75" font-size="11" font-weight="700" text-anchor="middle" fill="var(--warn)">Assignment 2 · 9 月 16 日</text>
  <text x="196" y="95" font-size="11" fill="var(--ink)">Sisu 个人学习计划 PSP</text>
  <text x="196" y="113" font-size="10" fill="var(--warn)">9.9 线下课堂获 Lotta 指导</text>
  <line x1="336" y1="90" x2="352" y2="90" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="352" y="54" width="144" height="72" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="424" y="75" font-size="11" font-weight="700" text-anchor="middle" fill="var(--accent)">Assignment 3 · 10 月底</text>
  <text x="362" y="95" font-size="11" fill="var(--ink)">个人英文求职 CV 提交</text>
  <text x="362" y="113" font-size="10" fill="var(--muted)">1–2 页 PDF 备战 12 月实习</text>
  <line x1="496" y1="90" x2="512" y2="90" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="512" y="54" width="144" height="72" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="584" y="75" font-size="11" font-weight="700" text-anchor="middle" fill="var(--accent)">Assignment 4 · 1 月</text>
  <text x="522" y="95" font-size="11" fill="var(--ink)">学术伦理专题任务</text>
  <text x="522" y="113" font-size="10" fill="var(--muted)">结合 Moodle AI Quiz 巩固</text>
  <rect x="24" y="140" width="632" height="42" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="340" y="158" font-size="11" font-weight="600" text-anchor="middle" fill="var(--accent)">双红线守则：① 选进阶课前必查 Sisu 先修链（如 OOP 需先修编程基础与软工）；② 任何写作报告必附 AI 声明（含未使用）</text>
  <text x="340" y="174" font-size="10" text-anchor="middle" fill="var(--ink)">注意：所有作业均须通过考核方能拿到 1 ECTS 总学分；遇先修卡壳或挂科，善用 6–7 月夏季补修窗口保进度</text>
</svg>
<figcaption>图 1：CT10A9900 四项必做任务时间轴、Sisu 先修链与 AI 使用声明全学年闭环</figcaption>
</figure>

<details class="deep-dive" markdown="1">
<summary>深水解析：Sisu 选课先修检查与芬兰学术邮件沟通礼仪</summary>

当你想在下一学期报名类似 *Object-Oriented Programming* 的进阶课时，应在 Sisu 先行核对三项条件：① `Prerequisites` 列出的全部前置课是否显示为 **Completed**（正在修读不算已通过）；② Timeline 中前置课学期位置是否严格早于目标课；③ 该课在目标学期确实开设。三项齐备才执行报名。

与芬兰教职工发邮件（务必用 LUT 官方邮箱）保持直率高效四要素：主题标明“课程代码 + 事项”、首行一句切入正题（`I am writing to ask whether...`）、末尾附全名与学号；工作日等待 1–3 天答复，周末及 7 月全芬兰暑休期间合理提前规划。

</details>

## 4. 先修核查演练与开学启动清单

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 某核心先修课未通过时的夏季补救决策</div>

假设你在第一学年春季未通过 *Fundamentals of Programming*，而秋季高年级课 *Object-Oriented Programming* 依赖它作为先修课：
1. **识别影响链**：该课属后续核心链路先修前置，若拖到次年重修将直接卡住后续主线至少半年，动摇三年准时毕业与奖学金资格。
2. **启动非强制夏季补救**：核查夏季学期（5–8 月，多数课程 `6.1–7.31` 集中开设）是否提供重修班，利用暑期补过该先修课；若属非先修选修课，则优先保住暑期休息与实习，正常秋季重修即可。

</div>

### 开学前两周六项启动核对清单

- [ ] 在 Sisu 检查个人学习计划（PSP），对照 *timing template* 确认大一 Periods 1–4 均衡落在约 60 credits 且无先修倒置
- [ ] 将四项必做作业节点（9 月底、**9 月 16 日 PSP**、10 月底 CV、1 月伦理）与 **12 月暑期实习首波网申**写入 LUT Calendar
- [ ] 存好 **Lotta Meriläinen（PSP/学分）**、**Liam Hallanoro（Sisu 报名）** 与 **Siiri Leppälampi（职业发展）** 三位支持联系人邮箱
- [ ] 完成 Moodle 内的 **AI Quiz** 自测，摸清学校学术诚信与 Turnitin 查重边界
- [ ] 每次提交书面或设计作业前均嵌入 **`Declaration of AI usage`**，确保事实经人工核实且无整段直接复制粘贴