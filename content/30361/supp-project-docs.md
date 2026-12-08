---
id: 30361/supp-project-docs
course_id: '30361'
slug: supp-project-docs
chapter: 第 4 章 实践、案例与课程项目
order: 15
archetype: stem
quality: handcrafted
title: 补充 · 项目文档模板、Honor Code 与案例讨论
subtitle: Project Templates, the Honor Code, and the Case Discussion Questions
tldr: 拆解 Proposal 与 Status Report 模板规范、Ventura 反馈纠偏、斯坦福版 Honor Code 与六周案例讨论矩阵。
prerequisites:
  - 软件工程伦理准则与学术规范（Lecture 1）
  - 案例研究证据分析法（Lecture 12）
  - CT60A4050 课程项目与报告写作（Lecture 13）
outcomes:
  - 准确默写 Proposal 四节与 Status Report 七节加附录的官方模板骨架及各节必答问题
  - 严格隔离“利益相关者（Stakeholders）”与“用户组（User Groups）”，各列 5–10 条且拒绝复用描述
  - 按“日期 / 动机 / 描述 / 影响”四要素撰写变更记录，并规避 Ventura 范例暴露的六类扣分坑点
  - 阐明斯坦福版 Honor Code 的五条落地要求、七类违规行为（含 AI 未申报）及整门课清零后果
  - 运用“立场 + 案例证据 + 反方回应 + 评估指标”四句结构高质量参与六周核心案例讨论
exam_points:
  - tier: must
    title: Proposal 四节与 Status Report 七节加附录模板结构
    detail: Proposal 含 Introduction、Customer Needs（拆为 Stakeholders 与 Needs）、Team、References 四节；Status Report 含 Introduction（Overview + Status/变更表）、Project Goals、Stakeholders、User Groups、Application Description、Team、References 七节加 Appendix 1 Reflection。
  - tier: must
    title: Status Report 三大表格列头与变更记录四要素
    detail: Goals、Stakeholders、User Groups 均须写成表格，后两者各自独立识别 **5–10 条**；变更表须写全**日期、动机（用户侧理由）、描述、影响（回挂迭代计划）**四要素。
  - tier: must
    title: Honor Code 五条落地要求与“整门课清零”违规后果
    detail: 改编自斯坦福荣誉守则，要求独立完成作业、提交前不讨论测验答案、引用含教材在内的全部来源，并**阅读 LUT AI 政策及按规申报使用**；违规将直接**导致整门课不及格并失去此前已获得的全部得分**（losing all points awarded so far），而非仅扣单次作业分。
  - tier: must
    title: 案例教学法三阶段与六周五类讨论题型骨架
    detail: 案例讨论按个人阅读准备 → 小组讨论 → 全班理解性讨论三步推进，信息故意不完整；所有案例讨论均归结为过程模型、质量诊断、分布式协作、伦理偏见与需求对齐五类问题，需以“立场 + 证据 + 反方 + 指标”作答。
  - tier: warn
    title: 复用 Stakeholders 与 User Groups 描述或误填 Goals 提交日
    detail: 真实 Ventura 状态报告因复用两张表描述被直接扣一半分数（0.5/1），且把报告提交日 `14.11.2026` 填作 Goals 截止日被助教点名提醒——Goals 表日期必须是**未来的目标截止日**。
  - tier: warn
    title: 反思前后矛盾、遗留机翻/作者名或误判“AI 未申报”性质
    detail: 反思前称“沟通顺畅”后怪“沟通差”被扣至 0.75/1.5；同时把 AI 生成内容未申报即提交，会同时触发“未遵守 AI 披露政策”与“抄袭（Plagiarism）”两条违规；此外须注意课程反馈中的 `8.25/10` 仅为视觉参考分而非正式成绩。
practice:
  - id: q1
    prompt: 按顺序列出 Status Report 官方模板的七个正文章节名称与附录名称，指出哪三节要求使用表格以及各自的数量或格式约束。
    hint: 对照 Proposal 的四节框架，回忆 Status Report 多出的 Goals、User Groups 与 Application Description 三节，并留意模板示例行字段。
    answer: 正文七节依次为：`1 Introduction`、`2 Project Goals`、`3 Stakeholders`、`4 User Groups`、`5 Application Description`、`6 Team`、`7 References`，文末附 `Appendix 1 Reflection`。其中第 2、3、4 节强制要求制表：`Project Goals` 表列头为 `ID | Date | Goal | Description of the goal | Notes`，每行须包含类似真实项目的可检验判据（未来时间节点 + 数值区间如利润目标）；`Stakeholders` 与 `User Groups` 表均采用 `E 01` 式连续编号，各自要求独立识别 **5–10 条**且描述角度不可重复。
  - id: q2
    prompt: 在 Ventura 状态报告中，Goals 表四行全写了 `14.11.2026`，而助教反馈同时指出了“对比不足（0.5/1）”和“日期口径错误”。这两项问题为何失分，应当如何具体整改？
    hint: 区分封面“报告提交日期”与 Goals 表“目标达成截止日”的时间语义，并用竞品视角重构“新在哪里”。
    answer: ① 日期口径错误：`14.11.2026` 正好是状态报告的提交日，写在 Goals 表的 `Date` 列意味着全部商业目标当天到期，令评审无法追踪未来里程碑进度。整改方法：把提交日留在封面，Goals 表按每个目标的真实计划分别填入未来目标截止日（如上线注册目标定于 2027 春季、市场扩张定于更晚季度），并在 `Notes` 列保留注册量或利润区间判据。② 对比不足整改：在 `Introduction` 的“新在哪里（Novelty）”与 `Application Description` 中，不能只罗列自家功能，而须点名真实竞品并逐条对照写清差异优势（例如为何用户愿从传统 PDF 路演包迁移过来）。
  - id: q3
    prompt: 用核心判定问题区分“利益相关者（Stakeholders）”与“用户组（User Groups）”；如果某所高校既是出资扶持方又有工作人员日常使用系统后台，它能否同时出现在两张表中而不被算作“内容复用”？
    hint: 分别用“谁受影响/出钱/维护”和“谁坐在屏幕前执行日常操作”两个视角构建描述，自查两表是否存在逐字相同行。
    answer: 判定问题区分：Stakeholders 回答“**谁与项目成败存在利益纠葛**”（出资方、客户 IT 接入运维、合规监管机构、合作方）；User Groups 回答“**谁每天直接坐在屏幕前使用产品、用它完成什么任务**”（按场景与熟练度划分的终端使用者）。同一家高校完全可以同时出现在两张表中且不算违规复用，前提是**描述视角严格分离**：在 Stakeholders 表中写“某大学创业中心：项目出资与赞助方，关心区域创业孵化 KPI 与合规安全”；在 User Groups 表中写“高校就业服务专员：每周登录后台筛选并追踪本校团队路演进度，需要批量导出与标签过滤功能”。两表并排核对不得出现任何逐字雷同的表述。
  - id: q4
    prompt: 已知斯坦福改编版 Honor Code 规定了五条落地守则与两条违规后果。为什么许多同学会严重低估违规代价？面对“先和同学讨论出答案再各自写”以及“用 AI 解释报错并按政策申报”两种做法，分别如何定性？
    hint: 精确回忆 Consequences 第一条英文原意 `losing all points awarded so far`，并核查提交前讨论限制与 AI 申报规则。
    answer: 低估后果的原因是学生往往把平时作业、测验当成彼此孤立的计分项，误以为作弊至多“本次作业记零分”。而 Honor Code 第一条明文规定：**Fail the course, losing all points awarded so far**——一旦违规，不仅当门课直接挂科，而且**此前已辛苦累积的全部平时分与阶段分瞬间清零**，并同时移交大学学术违规官方机构惩处。情形定性：① “未获明确允许前与同学讨论并得出答案后再各自写”违反落地第三条“提交自己答案前不得与他人讨论”，构成**未经允许的合作（Unpermitted collaboration）**；正确顺序是各自独立写完提交后再行讨论；② “用 AI 理解一段报错信息、自己动手改错并在提交时按 LUT AI 政策申报使用”符合规则，不构成违规。
  - id: q5
    prompt: 将“我会支持在 Catalise 案例中先做两周偏差修正再有条件发布”改写为一段符合课程案例讨论评分标准的四句发言稿，要求逐句落实立场、案例证据、反方回应与考核指标。
    hint: 紧扣“只给立场不给证据”与“只列事实不给立场”均无法得分的评判机制，精准嵌入数据与指标。
    answer: ① **立场句**：我主张不直接全量发布当前版本，而是先用一至两周执行数据重采样与阈值修正，再以辅助提示形态有条件发布。② **案例证据句**：内部验证显示模型把女性语音误诊为重度抑郁的假阳性率高达 19%，是男性（2.1%）的近九倍，在真实诊疗场景中会导致大量不必要的精神药物处方，违背 ACM/IEEE 公众利益准则。③ **反方回应句**：虽然 CEO 担忧推迟将丧失先发窗口，但通过先做低成本阈值微调与界面强制临床复核，无需耗尽完整的 6 周等待，同时能避免“知情强发”曝光后摧毁 3 亿美元风投所依仗的医疗信任。④ **验收指标句**：上线后必须持续追踪“按性别分层的假阳性率差距收窄幅度”与“总体抑郁症召回率不低于原基线”两项指标作为放行门槛。
  - id: q6
    prompt: 在对比 `Project Proposal Ventura.pdf` 与 `Ventura status report.pdf` 时，除了内容质量本身，有哪些跨文档一致性、日期格式与语言规范细节暴露了“交付前未校对”的工程疏漏？
    hint: 回顾两份文档在封面课程代码、日期格式规范、正文机翻错句以及目录残留方面的具体失误。
    answer: 暴露交付前缺乏通读校对的四类细节错误：① **跨文档课程编号冲突**：提案封面误沿用模板上的旧课号 `CT60A4002`，状态报告又改写为实际课号 `CT60A4050`，缺乏统一元数据管理；② **日期格式混用**：提案写 `10/13/2026`（在芬兰 `DD/MM/YYYY` 体系下属于不存在的第 13 月，只能按美式理解），而状态报告又写 `12/11/2026`，口径混乱；③ **机翻残留与拼写失误**：正文出现“The Russian news is to reduce screening friction”“our minpages”“ammunition the experience”等语义不通机翻句及 `Develope`/`Spesifying` 拼写错误；④ **内部协作痕迹与断行排版**：目录章节标题保留了内部负责成员名标记（如 `1 INTRODUCTION (成员名)`），且提案中直接把模板英文问句当小标题导致问答视觉断开。
glossary:
  - en: Project Proposal Template
    zh: 项目提案模板
    note: 包含封面与 4 个固定章节（Introduction、Customer Needs、Team、References）及内置必答提问。
  - en: Status Report Template
    zh: 状态报告模板
    note: 扩展为 7 个正文章节与 Appendix 1 Reflection，要求 Goals、Stakeholders 与 User Groups 制表。
  - en: Stakeholder vs User Group
    zh: 利益相关者与用户组
    note: 前者关注谁受影响/出资/监管，后者关注谁日常操作应用，各自需独立列出 5–10 条且严禁描述复用。
  - en: Change Table (4 Elements)
    zh: 状态报告变更四要素
    note: 记录变更时必须写全日期、用户侧动机、范围描述与对后续迭代计划的连锁影响。
  - en: Primary Customer
    zh: 主要客户
    note: 位于开发团队之外的核心买单或目标代表对象，须在 Proposal 干系人首段明确指明。
  - en: Goal Evaluation
    zh: 项目目标评估
    note: Goals 表要求像真实项目一样附带未来截止日期与可验证数值判据（如利润与注册量区间）。
  - en: Honor Code
    zh: 课程荣誉守则
    note: 改编自斯坦福大学版本，确立独立作业、引用致谢与 AI 使用合规申报的学术诚信基准。
  - en: Plagiarism
    zh: 抄袭定义
    note: 未经恰当出处标注或致谢而使用他人代码、公式、想法、语言、研究、策略或文字作为己有。
  - en: Academic Violation Consequences
    zh: 违规双重后果
    note: 不仅当门课程直接不及格且此前所获全部得分清零，还须接受学校官方学术纪律机构处罚。
  - en: Evidence-Based Position
    zh: 证据支撑立场
    note: 案例课不存在单一客观标答，高分发言靠精准数据证据、反方权衡与可检验后续指标支撑。
sources:
  - file: 20_Course Project/1_Course Project Proposal/intro/files/Project Proposal Template.docx
    pages: 封面 + 4 节
    note: 提案封面字段与四节内置引导提问（注：在 Proposal/Status/Final 三处目录存在内容相同的副本）
  - file: 20_Course Project/2_Course Project Status Report/intro/files/Project Status Report Template.docx
    pages: 封面 + 7 节 + Appendix 1
    note: 状态报告骨架、Goals/Stakeholders/User Groups 三张表的列头与示例行及反思五问
  - file: 20_Course Project/1_Course Project Proposal/Project Proposal Ventura.pdf
    pages: p.1–p.8
    note: Ventura 提案实作范例：4 条竞品差异、5 类利益相关者、5 人分工及课程号/日期/引用少等问题
  - file: 20_Course Project/2_Course Project Status Report/Ventura status report.pdf
    pages: p.1–p.12
    note: Ventura 状态报告实作与 Feedback comments.html 五段反馈（0.5/1、0.75/1.5 及 8.25/10 视觉参考分）
  - file: 07_Week 1/3_Honor code/3_Honor code.html
    pages: 整页
    note: 斯坦福改编版荣誉守则两条承诺、五条落地细则（含 LUT AI 政策入口）、七类违规与两条严重后果
  - file: Week 1 / 3 / 4 / 5 Exercise Sessions.html & Week 10 / 11 / 12 Case Study.html
    pages: 整页
    note: 第 1 周排课页与六周案例讨论问题矩阵（IBM、Telerik、Pearson、EXCEED、Catalise、Sasken）
---

课程文档模板、真实作业反馈、学术荣誉守则与每周案例讨论题，共同构成了 CT60A4050 课程的“实战操作手册”。模板不是形式主义装饰，而是评分评审按图索骥的打分骨架；而真实文档范例与助教反馈，则把“怎样写拿满分、踩中哪三坑直接扣半数分”暴露得一清二楚。

---

## 1. 官方模板架构：Proposal 四节与 Status Report 七节

### 1.1 两份模板的封面统一字段与 Proposal 四节框架

官方 `Project Proposal Template.docx`（在 Proposal、Status Report 与 Final Report 目录中出现的三份副本去重后实为同一文件）与 `Project Status Report Template.docx` 共用完全一致的封面规范：学校学院（LUT School of Engineering Science）、课程名与编号（注意模板原印旧号 `CT60A4002 Software Engineering` 与旧学期 `Fall 2023`，实作时须统一更新为当前 `CT60A4050` 与实际学期）、文档类型、应用名称、提交日期、组号及成员列表（学号、姓名、邮箱）。

**Project Proposal** 仅有四个核心章节，每一节下方直接在模板里印好了必须逐条作答的问题清单：

- **1 Introduction**：开发什么应用？长什么样？解决什么需求、为何而做？创新差异点（Novelty）在哪里？项目的商业与非商业目标是什么？
- **2 Customer Needs**（**刻意拆分为两个子标题**）：
  - **Stakeholders**：团队之外的**主要客户（Primary customer）**是谁？次级利益相关者有哪些？各自想要什么、为什么想要？
  - **Needs**：聚焦解决哪个具体客户问题？应用带来何种用户收益？如何支撑客户期望的整体体验？你如何验证客户确实获得了该收益？
- **3 Team**：成员背景、过往软件开发实习或项目经历，以及每人计划承担的具体项目角色；
- **4 References**：支撑市场、竞品与技术论断的参考文献列表。

### 1.2 Status Report 七节加附录与三表标准列头

状态报告扩充为 **7 个正文章节 + Appendix 1 Reflection**。其中第 1 节拆为 `Overview`（延续提案核心问题并补充“客户期望的整体体验”）与 `Project Status`（本迭代原计划、实际完成及相对提案的重大变更——每条变更强制写出**日期、动机、描述、影响**）；第 5 节 `Application Description` 阐述应用概况、主要挑战、设计理由及外部系统交互；第 6 节 `Team` 明确各人本迭代职责及具体贡献；第 2、3、4 节则强制以**标准表格**呈现：

| 表格所在章节 | 模板固定列头 | 模板示范行与关键填写语义 |
| :--- | :--- | :--- |
| **2 Project Goals** | `ID \| Date \| Goal \| Description of the goal \| Notes` | `Example 01 \| 1.10.2021 \| Profits \| 靠高级订阅与广告盈利 \| 首年利润目标 40,000€`（像真实项目一样带未来日期与量化判据） |
| **3 Stakeholders** | `ID \| Date \| Stakeholder \| Description and role \| Notes` | `E 01 \| 1.11.2021 \| 应用使用者 \| 日常使用该应用 \| 重要群体`（独立列出 **5–10 条**受影响或出资组织） |
| **4 User Groups** | `ID \| Date \| User group \| Description and role \| Notes` | `E 01 \| 1.11.2021 \| 高级用户 \| 付费享额外权益 \| 3,99 €/月；E 02 \| 学生 \| 同伴交流`（独立列出 **5–10 条**使用群） |

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 拆分 Proposal Customer Needs 与编写合规 Status 变更行</div>

**场景 A（回答 Customer Needs 六问不漏项）**：模板在 `Customer Needs` 下并列列出六个细分问题，若揉成一团散文极易导致评审漏看失分。**高分组织法**是严格沿用模板双小标题分层：① 在 **Stakeholders** 下首句点明唯一团队外部主要客户角色，再分条列举 3–6 类次级利益相关者并落回其日常工作场景（例如“创业导师：需随时定位团队卡点，否则无法给出精准辅导”）；② 在 **Needs** 下按“目标痛点 → 可检验用户收益（而非功能按钮列表） → 如何嵌入客户完整体验流 → 可观察验证指标（如投资人主动发起预约次数）”四段直陈。

**场景 B（规范四要素变更记录）**：对照 Ventura 范例中的真实高分记录——`Investment Ask Filter（22/10/2026）`，动机写用户侧需求（“让投资人按拟投金额直接筛选机会，免去看完冗长路演”），描述一句话界定范围，**影响一栏明确写清“下一迭代须为筛选器追加研发工时”**（其另一条 `01/11/2026` 变更亦写明“归属 Feed 页并在第二迭代落地”）。切忌把动机写成“我们觉得更好”或把影响写成“无影响”。

</div>

---

## 2. Ventura 范例剖析与 Feedback 评分权重反推

Ventura 第 1 组提交的 8 页提案、12 页状态报告与助教逐条批注的 `Feedback comments.html`，是将抽象模板要求翻译成具体评分标准的最佳实证样本：

| 评估维度 | Ventura 做对了什么（可复用亮点） | Ventura 暴露的扣分坑点与助教批注 |
| :--- | :--- | :--- |
| **产品差异与竞品** | 提案提炼出 4 条可验证差异：视频即路演取代 30 页 deck、活档案随成长更新、无需熟人引荐、覆盖完整转化漏斗 | 总体与竞品正面对比不足（**扣分 0.5/1**）；提案把模板提问原样充当小标题导致视觉断裂 |
| **受众与目标表** | 提案分 5 类写明“想要什么及原因”；状态报告列齐 `S01–S09`、`E01–E06`（均在 5–10 条内）及带 25k€–10M€ 利润与 1,500 注册量的 `LE01–LE04` | **致命扣分 0.5/1**：Stakeholders 与 User Groups 描述发生复用；Goals 表四行全错写为提交日 `14.11.2026`（被点名须改为**未来目标截止日**） |
| **变更、反思与原型** | 变更表日期/动机/描述/影响四要素齐全；应用介绍配真实可交互原型赢得高度表扬 | **反思扣分 0.75/1.5**：回答泛泛且前后矛盾（先称沟通极佳后怪沟通不畅导致未达标） |
| **引用与文本规范** | 提案逐人列出 5 位成员的技能与精准分工（UML/UI/需求/规格/客户满意度） | 提案仅 1 条官网引用（被催补文献）；提案写旧课号 `CT60A4002` + 美式日期 `10/13/2026` 与报告 `CT60A4050` + `12/11/2026` 冲突；出现机翻错句（*our minpages* / *ammunition the experience*）、拼写错（`Develope` / `Spesifying`）及目录残留作者名标记 |

> **阅读反馈须知**：助教批注末尾声明 `8.25/10 - this score is just for visual purposes and is not a part of grading`，表明该展示分数不计入正式总评；复盘重点应锁定具体扣分点与改进建议。

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 修复“Stakeholders 与 User Groups 内容复用”扣分</div>

**问题**：状态报告中利益相关者表与用户组表列出了相同机构和近乎一致的描述文本，助教按“复用失实”直接扣掉一半分数（0.5/1）。

**分步纠偏操作**：
1. **重置筛选问题**：Stakeholders 表回答“谁出资、谁受项目结果影响、谁维护或监管”；User Groups 表只回答“谁操作界面、按使用频率与技能分成哪几类使用者、需要什么界面能力”。
2. **同主体双视角改写**：允许同一组织出现在两表但角度必须截然不同——例如“客户企业”在 Stakeholders 表描述为“出资采购方：关注项目总拥有成本与 6 个月上线交付回报”；在 User Groups 表则拆为“运营审核专员（重度用户）：每天登录管理后台批量审核路演视频并打标，需要快捷审批与异常过滤视图”。
3. **交稿自查**：将两张表并排比对，只要发现任意一行存在逐字相同或仅替换主语的描述，立即重写该行。

</div>

---

## 3. 学术诚信红线：Honor Code 五条落地要求与 AI 申报

课程 `Honor code.html` 明确声明改编自斯坦福大学荣誉守则，要求所有选课学生个体与集体共同承诺：**不在考试中给予或接受帮助，不在作业、报告或任何计分任务中给予或接受未经允许的帮助，并主动维护守则精神。**

在日常学习中，守则落地为五条刚性执行纪律，以及七类典型违规认定：

- **五条落地细则**：① 除非明确允许合作，所有作业必须独立完成；② 必须阅读理解大学 AI 政策，并**按学校规定如实申报 AI 工具使用**；③ 作业与测验在自己提交前严禁与他人讨论；④ 须要小组协作的任务会单独明示；⑤ 必须对所有外部引用标注出处，**包括课程指定教材在内**。
- **七类明确违规**：未经允许的合作；**抄袭（Plagiarism）**——未经恰当致谢与引注而使用他人原创代码、公式、想法、语言、研究、策略或文字；未经教师知情同意修改测验或考卷并要求重评；在带回家考试中收受未经允许的帮助；冒名提交他人成果；在理性人应当知晓不被允许的情形下提供或接受帮助；抄袭或提供考卷给他人抄写。
- **两条毁灭性后果**：一旦查实违规（包括提供帮助方与受助方），将面临：① **Fail the course, losing all points awarded so far（直接挂科，且此前在整门课已获得的全部得分清零）**；② 移交 LUT 官方学术违规处理机构追加纪律处分。

<div class="worked-example" markdown="1">
<div class="example-label">例题 3 · 三种日常学习场景的 Honor Code 合规判定</div>

- **情形 A（做个人习题前先与同学讨论透彻再各自落笔）**：**违规**。违反“在提交自己的答案之前不得与他人讨论”细则（除非该任务明确标明允许合作），属于未经允许的合作。合规顺序是各自独立完成提交后再复盘讨论。
- **情形 B（把写好的源码发给同学参考，对方改掉变量名后提交）**：**双方均违规**。发送方属于在理性人明知不可行的情形下“给予未经允许的帮助”；提交方虽替换变量名仍属于未致谢使用他人原创逻辑并冒充个人作品，踩中抄袭红线。
- **情形 C（利用 AI 解释终端报错原理，随后自行修复代码并在提交时按 LUT AI 政策申报）**：**完全合规**。守则允许在理解并遵照校方 AI 政策的前提下合规辅助，关键在于**独立产出最终作品并如实披露 AI 使用记录**。

</div>

---

## 4. 习题课与六大案例讨论题型全景

### 4.1 行政页面甄别与案例法三步流程

各周页面按功能分为三类：**第 1 周 `Exercise Sessions`** 属排课信息（列明周一线上、周三在 `M19_D247` 教室——其中 `10:00–26:00` 系原文时间笔误——及周五教室/Zoom 共四个时段与 `Example_project1.pdf` 启动主题）；**第 3–5 周**为“习题课 + 案例”；**第 10–12 周**专注决策型长案例。此外 `Online text.html` 仅为小组提交演示视频链接的行政留言板；全课原始材料中并无“某章节不考（not in exam）”的豁免标注。

所有案例课均严格遵循 **个人准备（分析刻意不完整信息）→ 小组讨论 → 全班理解性讨论** 三步法，核心目标是形成**有最强证据支撑的立场**。下表汇总了六周核心案例的讨论焦点与应对矩阵：

| 周次与案例 | 所属题型类别 | 课堂讨论核心追问 | 破题必引课程概念 |
| :--- | :--- | :--- | :--- |
| **W3 · IBM** | 需求对齐 / 迭代控险 | 末期 4000 万美元需求做不做？做了如何不拖垮发布日？ | 6 周（4+2）迭代、整体回退、代码冻结、功能开关隔离 |
| **W4 · Telerik** | 组织设计 / 规模化 | 敏捷是设计工具还是组织工具？地理扩张如何保住文化？ | 7–10 人全职能团队、开放空间、5% 低流动、Scaling Out |
| **W5 · Pearson** | 过程切换 / 度量选择 | 5 年路线图失效机制？闪切收益与代价？转不转 Kanban？ | 闪切与三段培训、QA 危机、上下文切换、WIP vs Velocity |
| **W10 · EXCEED** | 质量与生产率诊断 | 投诉性质与处理顺位？过程是否失控？网络延迟是否主因？ | 控制图波动判断、帕累托排序、机制性 vs 结构性原因 |
| **W11 · Catalise** | 算法伦理与公平 | 主角价值立场与多方风险？推迟发布纠偏的商业代价？ | 数据偏差两拐点、Precision/Recall、ACM/IEEE 与健康商业翻译 |
| **W12 · Sasken** | 分布式离岸协作 | 离岸如何补齐成熟度与纪律？如何应对隐性需求与高质标？ | 价值网络、固定价 vs T&M、日本 0.020 缺陷密度、RCA 闭环 |

### 4.2 一份稳拿高分的四句案例发言结构

在课堂讨论或考试论述题中，“只写观点不引证据”与“只抄案例背景不给决策”均难得分。应当固定采用四步结构组织输出：**① 立场句**（一刀切明选择及前提条件）→ **② 数据证据句**（精准引用案例中的百分数、金额或角色原话）→ **③ 反方回应句**（主动拆解对立方案的最强顾虑并提出折中隔离措施）→ **④ 验收指标句**（写明上线后用何量化指标追踪成败）。

<figure class="diagram">
<svg viewBox="0 0 860 280" width="100%" role="img" aria-label="课程项目文档合规、学术诚信与案例证据发言闭环体系图">
  <defs>
    <marker id="arrow-supp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
  </defs>
  <rect x="8" y="8" width="844" height="264" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="26" y="34" font-size="13" font-weight="700" fill="var(--ink)">CT60A4050 文档合规、诚信底线与高分案例发言协同框架</text>
  <rect x="26" y="56" width="184" height="106" rx="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.4"/>
  <text x="118" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">1. 官方模板骨架</text>
  <text x="118" y="99" text-anchor="middle" font-size="10" fill="var(--muted)">Proposal 4 节问答对齐</text>
  <text x="118" y="116" text-anchor="middle" font-size="10" fill="var(--muted)">Status 7 节 + 反思附录</text>
  <text x="118" y="133" text-anchor="middle" font-size="10" fill="var(--muted)">Stakeholders ≠ UserGroups</text>
  <text x="118" y="150" text-anchor="middle" font-size="10" fill="var(--accent)">变更表 4 要素挂回计划</text>
  <line x1="210" y1="109" x2="236" y2="109" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-supp)"/>
  <rect x="238" y="56" width="186" height="106" rx="8" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="331" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">2. Ventura 反馈避坑</text>
  <text x="331" y="99" text-anchor="middle" font-size="10" fill="var(--muted)">目标表填未来截止日</text>
  <text x="331" y="116" text-anchor="middle" font-size="10" fill="var(--muted)">竞品差异取代自夸功能</text>
  <text x="331" y="133" text-anchor="middle" font-size="10" fill="var(--muted)">反思绑定事件零矛盾</text>
  <text x="331" y="150" text-anchor="middle" font-size="10" fill="var(--warn)">消除机翻与封面课号冲突</text>
  <line x1="424" y1="109" x2="450" y2="109" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-supp)"/>
  <rect x="452" y="56" width="186" height="106" rx="8" fill="var(--bad-soft)" stroke="var(--bad)" stroke-width="1.4"/>
  <text x="545" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">3. Honor Code 红线</text>
  <text x="545" y="99" text-anchor="middle" font-size="10" fill="var(--muted)">独立作答提交前禁讨论</text>
  <text x="545" y="116" text-anchor="middle" font-size="10" fill="var(--muted)">全量来源（含教材）引用</text>
  <text x="545" y="133" text-anchor="middle" font-size="10" fill="var(--bad)">AI 使用必须如实申报</text>
  <text x="545" y="150" text-anchor="middle" font-size="10" fill="var(--bad)">违规即整门课分数清零</text>
  <line x1="638" y1="109" x2="664" y2="109" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arrow-supp)"/>
  <rect x="666" y="56" width="168" height="106" rx="8" fill="var(--ok-soft)" stroke="var(--ok)" stroke-width="1.4"/>
  <text x="750" y="79" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">4. 案例四句高分结构</text>
  <text x="750" y="99" text-anchor="middle" font-size="10" fill="var(--muted)">① 清晰决策立场与前提</text>
  <text x="750" y="116" text-anchor="middle" font-size="10" fill="var(--muted)">② 案例真实数字与原句</text>
  <text x="750" y="133" text-anchor="middle" font-size="10" fill="var(--muted)">③ 主动拆解反方最优理由</text>
  <text x="750" y="150" text-anchor="middle" font-size="10" fill="var(--ok)">④ 下一步动作与考核指标</text>
  <rect x="26" y="182" width="808" height="74" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="42" y="205" font-size="12" font-weight="700" fill="var(--ink)">交稿前 10 分钟极限三项纠偏（直接命中真实助教反馈全部分扣分项）：</text>
  <text x="42" y="226" font-size="11" fill="var(--muted)">[检查 1] 并排比对 Stakeholders 与 User Groups，确认无逐字雷同或视角错位；[检查 2] Goals 表日期全为未来截止日；</text>
  <text x="42" y="244" font-size="11" fill="var(--muted)">[检查 3] 反思五问每问紧扣真实迭代事件且前后逻辑自洽，并补齐教材与竞品来源及 AI 使用申报声明。</text>
</svg>
<figcaption>图 1：项目模板规范、Ventura 真实反馈避坑、Honor Code 底线与案例发言结构总览</figcaption>
</figure>

---

## 5. 交付前终极自查与两类深水审校协议

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么“使用 AI 却未申报”会同时触发 Honor Code 两项重罪？</summary>

部分同学误认为只要“用 AI 润色或生成局部内容后自己稍微改写”便不算作弊，但对照 LUT `Honor code.html` 文本，未申报使用 AI 会在制度上直接引发**双重违规定性**：

1. **直接违反 AI 合规披露条款**：守则第二条落地要求把“阅读理解学校 AI 政策并按规定申报使用”设为强制履约义务；隐瞒不报即属程序违约。
2. **同时落入抄袭（Plagiarism）定义**：守则明文将抄袭界定为“*使用他人原创成果（无论是代码、公式、想法、语言、研究、策略还是文字）而未给予恰当出处或致谢，并将他人工作呈现为己有*”。未经声明而直接提交 AI 输出的大段内容，在评审机制上等同于将非本人独立创作的文本冒充为个人成果，触发“整门课分数清零并移交校级学术违规机构”的最高级别处置。

</details>

<details class="deep-dive" markdown="1">
<summary>深水推导：文档交付前十一步完整性核验表</summary>

在导出 PDF 提交 Proposal、Status Report 或 Final Report 前，按以下十一步逐项打勾验证：

1. **封面一致性**：两份及以上关联文档的课程编号（`CT60A4050`）与当前学期完全一致；
2. **日期格式与语义**：封面填报告提交日，Goals 表填**未来目标截止日**，全篇统一 `DD/MM/YYYY` 或 `MM/DD/YYYY` 之一；
3. **章节命名保留**：严格沿用 Proposal 四节或 Status Report 七节加附录的官方标题与顺序；
4. **双受众表隔离**：Stakeholders 与 User Groups 各列 5–10 条，经逐行比对确认零逐字复制；
5. **可检验目标**：Goals 表每行均附带未来时间节点与具体数值指标，绝不写空洞口号；
6. **变更表闭合**：变更记录具备日期、用户侧动机、范围描述及对后续迭代计划的实质影响；
7. **应用描述四维**：应用是什么、核心开发挑战、设计选型理由与外部系统交互四块齐备；
8. **反思零自相矛盾**：按反思五问绑定具体会议、返工工时或需求冻结事件，前后归因严丝合缝；
9. **完整哈佛引用**：每个外部数据、竞品参数与教材概念均在正文标明来源并汇总于 `References`；
10. **清除草稿痕迹**：通读全篇消除机器翻译僵硬句、拼写错误（如 `Develope`/`Spesifying`）及目录残留的成员分工标记；
11. **Honor Code 合规**：按课程要求如实披露全部协作者贡献与 AI 工具使用声明。

</details>
