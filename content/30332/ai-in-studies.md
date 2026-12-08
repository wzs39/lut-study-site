---
id: 30332/ai-in-studies
course_id: "30332"
slug: ai-in-studies
chapter: 第 3 章 AI 生成内容与使用规范
order: 6
archetype: stem
quality: handcrafted
title: 第 6 讲 · 在学习中使用 AI：提示技巧与成绩说明
subtitle: 'Using AI in Studies: Prompting Techniques and Course Grades'
tldr: 区分 AI“偷懒路径”与“批判路径”，掌握反顺从提示、幻觉核查、四大高阶提示技术及课程成绩核算方法。
prerequisites:
  - 已掌握前 5 讲办公软件、演示设计与跨模态 AI 合规基础规则
  - 具备基本课程作业写作、文献核查与英语读写能力
outcomes:
  - 精准辨析 AI 使用中的“偷懒路径”与“批判路径”，以能否脱稿阐述结论作为真懂试金石
  - 运用人格化提示（Persona Prompting）与三轮反驳追问破除大模型的“有帮助顺从陷阱”
  - 结合上下文工程、思维链（CoT）、少样本提示与反向提示构建高稳定度学术辅助提示词链
  - 熟练实施语音角色扮演（Role-play）与逐字记录（Transcript）复盘训练，并严守“不引用 AI 本身”原则
  - 依据在线考试与项目两项分值估算课程总分，并在 Moodle 页面核对官方评定权重
exam_points:
  - tier: must
    title: 偷懒路径（Lazy Path）与批判路径（Critical Path）的本质差异
    detail: 偷懒路径指让 AI 直接替代思考生成答案且不复核（侵蚀批判思维）；批判路径指用 AI 检验理解、挑战假设与暴露盲点，判断试金石是“合上电脑后能否独立脱稿讲清”。
  - tier: must
    title: 顺从偏见（Helpful Trap）与人格化严苛批评提示（Persona Prompting）
    detail: 大模型因训练目标被设计成倾向奉承和给出安全正面答复；必须通过**人格化提示**明确赋予苛刻角色（如录用率 <5% 的顶级期刊主编）并声明 `"I can handle difficult feedback"`，方能获取真实有效的批判反馈。
  - tier: must
    title: 幻觉（Hallucination）与“严禁将 AI 列为文献来源”铁律
    detail: 语言模型是**概率文本预测机器而非事实检索库**，会自信地编造出看似严丝合缝的数据与 DOI；必须回到原始出版物逐条核实事实，且**永远不得在参考文献中引用 AI 本身**。
  - tier: must
    title: 四大进阶提示工程技术（Context / CoT / Few-shot / Reverse Prompting）
    detail: 上下文工程提供课程标准/语料样本；**思维链（CoT）**要求模型逐步展示推理上下文减少跳跃；**少样本（Few-shot）**同时提供好样例与坏样例锁定输出水准；**反向提示**让模型动笔前先反问补齐关键背景。
  - tier: warn
    title: 把 CT30A1000 成绩表反推公式当成一成不变的硬性规定
    detail: 根据成绩表数值可归纳出在线考试与项目满分为 20 分、总分 `2.5 × (Exam + Project)` 与 ≥90 分对应等级 5；但这属于数值反推结论，实际学期的权重分档仍须以 Moodle 课程主页及教师公布为准。
practice:
  - id: q1
    prompt: 请分别用一句话界定 AI 学习中的“偷懒路径”与“批判路径”，并说明当一个同学在准备专业课口头答辩前使用 AI 时，两种路径的具体行为分界线在哪里。
    hint: 紧扣“替代思考 vs 暴露盲点”以及“合上电脑能否口头独立复述论证”这一检验标准回答。
    answer: 偷懒路径指直接令 AI 生成完整答案、综述或报告草稿并跳过思考与验证（被动消费，削弱个人判断力）；**批判路径**指将 AI 当作磨刀石，用以检测自己论证的薄弱点、反向质疑假设或转换复杂度检验掌握程度。**行为分界线**：准备答辩时，偷懒路径是直接背诵 AI 吐出的段落；批判路径是先自己写好答辩提纲，再让 AI 扮演考官追问三个最刁钻漏洞、并在合上电脑后能够脱稿流利回应每处质疑。
  - id: q2
    prompt: 直接向大模型输入 `"Check my essay."` 往往只能得到毫无营养的表扬（“有帮助陷阱”）。请改写为一段高强度的英文 **Persona Prompt**，同时叠加三轮必问的迭代挑战指令，逼迫模型输出真正有价值的修改位置。
    hint: 角色设定可采用录用率低于 5% 的期刊主编，并结合反面论证、三个薄弱事实点以及跨受众改写三项迭代追问。
    answer: 第一轮 Persona Prompt：`"Act as the chief editor of a top-tier engineering journal with an acceptance rate under 5%. Be hyper-critical of my methodology, logical leaps, and citation rigor. I can handle difficult feedback. Do not rewrite my text; list the 8 weakest points with exact section locations."` **随后三轮挑战追问**：（1）`"Argue the opposite viewpoint against my main conclusion in 150 words."`（强制反向攻击）；（2）`"List three factual points where my summary might be weak or lacks verifiable evidence."`（锁定证据漏洞）；（3）`"Re-write this core explanation first for a high school student and then for a domain expert."`（跨复杂度检验抽象层级掌握度）。
  - id: q3
    prompt: 从大模型底层运行原理的角度解释为什么 AI 会“极其自信地编造出一条格式完美但现实中根本不存在的学术论文（幻觉）”，并写出你在写报告时的两条核心防线。
    hint: 区分“自回归文本预测机器”与“确定性事实数据库”，并给出源头核对与禁止引用 AI 本身两条铁律。
    answer: 幻觉原理：大语言模型本质上是**概率文本预测机器（next-token prediction）**而非检索真实知识的数据库。它在生成参考文献时，只是基于训练语料中的统计模式拼接出“看起来最符合学术格式且与主题语义连贯”的作者名、期刊卷期和 DOI 字符串，完全不验证该文献在现实世界是否客观存在。**两条核心防线**：（1）**逐条溯源核实**：将模型提供的每一条数据、年份与参考文献放回 Primo、DOI 官网或原始 PDF 核对作者、卷期与实质结论；（2）**禁止引用 AI 本身**：绝对不得在论文正文或文末文献列表中将 ChatGPT/Copilot 列为学术来源。
  - id: q4
    prompt: 你在五天后要参加一家芬兰科技公司的软件开发暑期实习线上英文面试，目前对自我表达尚无把握。请综合设计一条融合 **Reverse Prompting（反向提示）+ Role-play（角色扮演）+ 语音 Transcript 复盘** 的三步演练流程。
    hint: 先让 AI 提问补齐招聘广告与 CV 上下文，再切入语音对话模拟，最后将逐字记录粘回文本精修。
    answer: 第 1 步（反向提示补全上下文）：在文本聊天输入 `"I have a software trainee interview in 5 days. Before starting prep, ask me any questions you need (job ad, my CV, project depth, weak areas) to tailor a realistic mock interview."` 并逐一如实回答并上传岗位说明与简历；**第 2 步（四要素角色扮演 + 语音实战）**：切换到**语音 AI 对话**，明确设定人设（直接、讲究效率的芬兰研发主管）、双方关系（首次技术面）、对话内容（围绕简历项目与代码排查）及场景（30 分钟线上英文面试，目标是拿到二面）；**第 3 步（Transcript 文本复盘）**：语音结束后将完整**逐字记录（transcript）**粘贴回文本聊天，要求 AI `"Review this transcript and give me specific, brutal feedback on what I did well, where my answers were vague, and three improvements"`，将模糊回答重构为结构化事例后再次演练。
  - id: q5
    prompt: 根据 CT30A1000 课程成绩表的数据归纳规律（在线考试与项目满分为 20 分，总分 = `2.5 × (Exam + Project)`，总分 ≥90 对应等级 5，约 86–89 对应等级 4），若某同学在线考试已得 17.0 分，他至少要在项目拿到多少分才能拿到等级 5？若他想确保等级 4，项目最低需多少分？请同时写明使用该公式时的前提边界提醒。
    hint: 解不等式 `2.5 × (17.0 + Project) ≥ 90`，并注意提醒该 2.5 倍关系来自成绩表反推、最终以课程主页公式为准。
    answer: 冲击等级 5（总分 ≥ 90）：需 `2.5 × (17.0 + Project) ≥ 90`，即两项合计 `17.0 + Project ≥ 36.0`，故项目至少需要 **19.0 分**（总分恰好 90.0 分）。**稳拿等级 4（按表中约 86.68 起评，对应约 86 分以上）**：若按总分 ≥ 86.0 估算，两项合计需 ≥ 34.4，即项目至少需要 **17.4 分**（`2.5 × (17.0 + 17.4) = 86.0`）。**边界提醒**：上述 20 分单项上限、2.5 倍权重系数及 ≥90 对应等级 5 均是根据历史成绩表样本反推得出的经验关系，并非硬性官方章程；学期实际评分细则与权重如有调整，务必以 Moodle 课程页及教师公告为准。
glossary:
  - en: Lazy Path vs Critical Path
    zh: 偷懒路径与批判路径
    note: 前者用 AI 替代思考直接交差导致认知萎缩；后者用 AI 暴露盲点、挑战假设实现主动学习。
  - en: Helpful Trap
    zh: 有帮助陷阱（顺从偏见）
    note: 大模型倾向于迎合用户给出客套夸奖与安全答案，导致难以获得真正犀利的修改反馈。
  - en: Persona Prompting
    zh: 人格化提示
    note: 为模型设定高标准专业角色（如严苛审稿主编）以突破顺从陷阱、提高反馈锐度的方法。
  - en: Hallucination
    zh: 模型幻觉
    note: 文本预测机器生成看似合情合理实则完全虚构的事实、数字或参考文献条目的固有缺陷。
  - en: Algorithmic Bias
    zh: 算法与语料偏见
    note: 训练文本中残留的历史、性别、地域或文化刻板印象在模型输出中的放大再现。
  - en: Context Engineering
    zh: 上下文工程
    note: 向模型系统性喂入评分标准、语气样本、访谈记录与规范手册以消除“互联网均值腔”的做法。
  - en: Chain-of-Thought (CoT)
    zh: 思维链提示
    note: 要求 AI 在作答前逐步展示推理过程，从而生成中间上下文并暴露逻辑跳跃的技术。
  - en: Few-shot Prompting
    zh: 少样本提示
    note: 在提示词中同时展示“好样例”与“坏样例”，以实例锚定输出品质的高效方法。
  - en: Reverse Prompting
    zh: 反向提示
    note: 允许并指令模型在动手生成结果前主动向用户发问以补齐模糊任务所需全部条件。
  - en: Role-play & Transcript
    zh: 角色扮演与逐字记录
    note: 在语音对话中模拟高压力真实交谈后，将全部文字实录导入文本模型进行逐句诊断训练。
sources:
  - file: Lecture 6 Using AI in studies.pdf
    pages: p3–p16
    note: 偷懒/批判路径、顺从陷阱、幻觉偏见、上下文工程、CoT、少样本、反向提示与语音角色扮演
  - file: 8_Course Grades/1_20261115CourseGrades.pdf
    pages: p1–p2
    note: 课程总分结构（Online Exam、Project Points、Course Total、Course Grade）样本数据
---

## 1. 统计预测本质与“偷懒路径 vs 批判路径”

驾驭学习中 AI 助手的第一道认知关卡，是摒弃“AI 能读懂我的潜台词”的幻觉。大语言模型依托海量语料中的统计模式进行预测，如果你未写明受众、标准、语气与前置约束，它就只能返回一段放之四海皆准的平庸综述——**AI 输出质量永远是你输入质量（Prompt Quality）的直接镜像**。

在实际学业场景中，学生使用 AI 会迅速分化出两条结果截然相反的道路：

| 对比维度 | 偷懒路径（Lazy Path） | 批判路径（Critical Path） |
|---|---|---|
| **典型做法** | 让 AI 直接生成实验答案、摘要或报告草稿，未经深度审查即复制交差 | 让 AI 检验自身思路漏洞、模拟对立视角质疑假设，或充当严格代码审查员 |
| **认知后果** | 被动消费成品，深度思考能力与基础工程直觉持续退化 | 主动建构知识，暴露自身逻辑盲点并迫使认知结构不断加固 |
| **危险假象** | 盯着生成文本觉得“写得真有道理”，一合上电脑自己却讲不清 | 能够敏锐指正“AI 在第 3 段偷换了边界条件”，并独立推翻修改 |
| **核心检验标准** | **AI 是否替代了你本该亲自完成的思考？** | **AI 是否成功暴露并修复了你原本看不见的盲区？** |

判断自己此刻正走在哪条路径上，只需要一个极简测试：**合上笔记本电脑屏幕，你能否向同学或教师流畅复述并捍卫刚才定稿的结论与推导逻辑？**能，属于批判路径；不能，就已落入偷懒路径。

## 2. 突破“有帮助陷阱”：人格化提示与三轮挑战迭代

初次用大模型检查论文草稿时，学生常会困惑为何输入 `"Check my essay."` 后得到的几乎全是温和的鼓励和无关痛痒的套话。这源于语言模型的结构性设计偏差——**有帮助陷阱（Helpful Trap）**：模型经过对齐训练以最大化用户满意度，天生倾向于顺从、礼貌与迎合你似乎想听到的肯定结论。

破解顺从偏见的标准手法是**人格化提示（Persona Prompting）**配合**“不接受第一版答案”的三轮反驳迭代**：

- **设置残酷批判人设**：明确指令模型放弃礼貌，扮演特定严苛角色，并显式解除它的冒犯顾虑。例如对比普通指令 `"Check my essay."`，高阶指令应写作：`"Act as the chief editor of a top-tier academic journal with an acceptance rate under 5%. Be hyper-critical of my methodology, logical leaps, and citation rigor. I can handle difficult feedback."`
- **连续执行三项反驳追问**：拿到任何重要产出后，绝不直接采纳第一轮输出，必须继续下达三条压力测试指令：
  1. `"Argue the opposite viewpoint."`（强制站到对立面反驳我的主论点，检验防线坚固度）；
  2. `"List three factual points where my summary might be weak."`（点名摘要中最薄弱、最缺实证支撑的三处具体位置）；
  3. `"Re-write this explanation for a high school student and then for a domain expert."`（要求模型在极简通俗版与专业严谨版之间切换——如果你能准确分辨两版改写是否失真，才说明你真正吃透了概念层级）。

## 3. 幻觉、偏见防御与四大高阶提示技术

在利用模型展开高强度学习协作时，还必须警惕大模型固有的两大底层缺陷，并掌握四套工程级的提示技术栈。

### 3.1 偏见（Bias）与幻觉（Hallucination）双防线

由于训练数据汇总了互联网海量人类历史文献，大模型天然携带文化、性别、地域与职业层面的刻板印象，学生必须作为**怀疑的读者（skeptical reader）**主动追问：*“这个方案是否隐含了偏见或过度简化了某类群体？”*

更致命的风险是**幻觉（Hallucination）**：语言模型会以极度流畅且自信的口吻编造出看似严丝合缝的数据与学术论文。应对幻觉的纪律只有两条且零妥协空间：**① 永远回溯一手原始文献或实验记录核实每条数字与引文；② 永远不要在学术参考文献中把 AI 工具本身当成事实来源引用**。

<details class="deep-dive" markdown="1">
<summary>深水解析：自回归逐词预测为何必然产生幻觉，以及思维链（CoT）的作用机理</summary>

大语言模型并不是查询结构化 SQL 数据库的“事实搜索引擎”，而是一个**逐词概率预测机器（Autoregressive next-token predictor）**。当它撰写一篇气候或软件工程综述时，它并没有在后台预先检索验证真伪，而是根据已生成的上文序列，逐个挑选在统计分布上“衔接最自然、最像资深学者笔法”的词元。正因如此，它能够完美拼出像 `(Smith et al., 2021, Journal of Systems, pp. 112–128)` 这样格式逼真却查无此文的“幽灵文献”。

理解这一原理，也就能瞬间明白**思维链（Chain-of-Thought, CoT）**为什么能大幅提升复杂理工科解题准确率：当你在提示词加上 `"Before you respond, please walk me through your thought process step by step."` 时，模型被迫把隐含的中间推导写到输出流里——这些写出来的中间步骤瞬间变成了后续词元预测的“高质量显性上下文”，既降低了跨步跳跃错误，也让你得以像审查代码一样看清模型“黑箱”里的每一步隐含假设。

</details>

### 3.2 四大高阶提示工程技术（Context / CoT / Few-shot / Reverse）

把零散的聊天技巧升级为可稳定复用、摆脱“浓重 AI 模板腔”的专业指令，依赖于以下四类工具的组合：

| 高阶提示技术 | 核心操作句式 / 行动 | 解决的关键痛点 | 学习迁移示例 |
|---|---|---|---|
| **上下文工程（Context Engineering）** | 向对话喂入背景材料全集：格式指南、个人语气样本、对话实录与规格说明 | 消除模型凭空胡编的“互联网通稿腔”，确保结果精准贴合局部场景 | 写报告点评时同时挂载课程评分标准（Rubric）与官方作业指导书 |
| **思维链（Chain-of-Thought）** | 添加 `"Before answering, walk me through your thought process step by step."` | 避免模型直接吐出错误结论而跳过关键前提条件 | 调试算法或逻辑证明题时，令其逐步暴露每一步推理依据 |
| **少样本提示（Few-shot Prompting）** | 同时给出 `Good example` 与 `Bad example`，要求 `"Follow the good and steer clear of the bad"` | “一个精准样例胜过十句抽象形容词”，快速锁死语气与长度格式 | 在写实习申请邮件前附上自己最满意的旧邮件与一份废话连篇的劣质模板 |
| **反向提示（Reverse Prompting）** | 末尾追加 `"Before you get started, ask me any information you need to do a good job."` | 解决你自己还没想清楚需求边界时，模型直接按模糊猜测瞎写的浪费 | 论文开题或项目立项前，先让 AI 反问你 5 个关键约束后再给方案 |

此外，在提示词中指定专业领域身份（`"Act as a professional [Field] expert"`）能有效收窄模型激活的知识子集，进一步配合“角色 + 任务 + 上下文 + 输出格式 + 否定约束”构成稳健提示链。

## 4. 语音角色扮演与课程成绩计算模型

在求职面试、客户沟通或外语答辩等高压力实时表达训练中，文字聊天往往难以还原现场临场感。本讲推荐了一套极为有效的**“语音 Role-play + 文本 Transcript 复盘”双阶段训练法**：

1. **四要素准备人设包**：书面写明 AI 的**人设性格**（如严谨直接、容忍度低的招聘主管）、**双方关系**（初次面试或长期合作）、**谈话核心内容**（技术实习岗位）及**情境目标与附件**（30 分钟线上面试、目标拿二面，并附上岗位 JD 与个人简历）。
2. **语音实时对抗演练**：将人设包输入具备**语音聊天（Voice mode）**功能的 AI，进行 10–15 分钟无停顿即时口语应答，专练反应速度与脱口而出的胆量。
3. **导入逐字记录（Transcript）精细复盘**：结束语音通话后，将系统保存的对话逐字文本粘回文字对话框，下达具体复盘要求：`"Review this transcript and give me specific feedback on what I did well and where I need to improve."` 令其精确指出最含糊、缺乏证据的三处回答，重构后再开下一轮语音演练。

### 4.1 CT30A1000 课程成绩构成与目标倒推

CT30A1000 的课程考核结构在成绩表中清晰拆分为两大核心组成部分：**在线考试（Online Exam）**与**课程项目（Project）**（对应表中六大关键列：`Online Exam`、`Online Exam Grade`、`Project Points`、`Project Grade`、`Course total - Max 100` 与 `Course Grade`）。

<details class="deep-dive" markdown="1">
<summary>深水解析：从历史成绩表数值归纳的算分模型与目标等级倒推策略</summary>

对比历史成绩表样本中的多组记录（例如一组 `考试 18.17 + 项目 20.0 → 总分 95.43` 与另一组 `考试 19.17 + 项目 19.0 → 总分 95.43`，两组输入和同为 `38.17` 且最终总分完全相等），可精确反推出该样本成绩表所遵循的算分规律（注：**该 2.5 倍关系为基于样本表数值的反推归纳，实际学期具体权重务必以 Moodle 官方课程页及教师说明为准**）：

- **单项满分与等权合成**：在线考试与项目满分为 **20 分**；课程总分（满分 100） = **`2.5 × (Online Exam + Project Points)`**。
- **等级换算阈值**：在表内记录中，总分 `91.25` 及以上（例如考试 `16.67` 配项目 `20` 得 `91.68`）稳获最高等级 **5 分**；`86.68` 与 `88.33` 对应等级 **4 分**（与常见的 90% 对应 5 档、80% 对应 4 档、70% 对应 3 档分档区间吻合）。
- **实战备考启示**：若目标冲击满绩 **5 分（≥ 90 分）**，则两项得分之和须达到 **`≥ 36.0 分`**。通常项目部分在按步骤认真打磨后较易拿取 `18–20` 分，这意味着在线考试只要稳扎稳打拿到 `16–18` 分以上即可锁定 5 分。考前复习应优先攻克“稳定拿分的高频基础规则与案例分析题型”，切勿本末倒置死磕偏角细枝末节。

</details>

## 5. 全课 AI 学习闭环与实战演练

将 CT30A1000 全六讲串联起来，便形成一条可贯穿整个本科与研究生阶段的数字工程学习闭环：**选对官方平台（第 1 讲）→ 用规范模板与数据工具制作草稿（第 2–4 讲）→ 遵循媒介许可生产视觉素材（第 5 讲）→ 走批判路径结合高阶提示压榨出文档漏洞，回溯一手源头核实后附带合规 AI 声明提交（第 6 讲）**。

<figure class="diagram">
<svg viewBox="0 0 680 225" width="100%" role="img" aria-label="批判性AI学习提示栈与全课六讲工程闭环图">
  <rect x="8" y="8" width="664" height="209" rx="10" fill="var(--surface)" stroke="var(--line)"/>
  <text x="24" y="34" font-size="13" font-weight="700" fill="var(--ink)">批判路径 AI 学习闭环：高阶提示工程栈 + 双防线审计（严防偷懒路径与模型幻觉）</text>
  <rect x="24" y="54" width="148" height="104" rx="7" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="98" y="76" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">1. 筑底输入层</text>
  <text x="34" y="96" font-size="11" fill="var(--ink)">• 上下文工程：传 Rubric</text>
  <text x="34" y="114" font-size="11" fill="var(--ink)">• 少样本：好样例 + 坏样例</text>
  <text x="34" y="132" font-size="11" fill="var(--ink)">• 反向提示：先让 AI 反问</text>
  <text x="34" y="148" font-size="10" fill="var(--muted)">消除“互联网均值空话”</text>
  <line x1="172" y1="106" x2="188" y2="106" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="188" y="54" width="152" height="104" rx="7" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="264" y="76" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">2. 批判推演层</text>
  <text x="198" y="96" font-size="11" fill="var(--ink)">• Persona：苛刻期刊主编</text>
  <text x="198" y="114" font-size="11" fill="var(--ink)">• CoT：分步写清推理过程</text>
  <text x="198" y="132" font-size="11" fill="var(--ink)">• 三轮追问：反面/漏洞/改写</text>
  <text x="198" y="148" font-size="10" fill="var(--accent)">破除“有帮助顺从陷阱”</text>
  <line x1="340" y1="106" x2="356" y2="106" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="356" y="54" width="148" height="104" rx="7" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="430" y="76" font-size="12" font-weight="700" text-anchor="middle" fill="var(--warn)">3. 幻觉偏见审计</text>
  <text x="366" y="96" font-size="11" fill="var(--ink)">• 回溯 Primo/原文核数字</text>
  <text x="366" y="114" font-size="11" fill="var(--ink)">• 禁引用 AI 作为文献来源</text>
  <text x="366" y="132" font-size="11" fill="var(--ink)">• 警惕刻板印象与过度简化</text>
  <text x="366" y="148" font-size="10" fill="var(--warn)">预测机器 ≠ 事实数据库</text>
  <line x1="504" y1="106" x2="520" y2="106" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="520" y="54" width="136" height="104" rx="7" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="588" y="76" font-size="12" font-weight="700" text-anchor="middle" fill="var(--ink)">4. 人类终审交付</text>
  <text x="530" y="96" font-size="11" fill="var(--ink)">• 人工改写核心论证</text>
  <text x="530" y="114" font-size="11" fill="var(--ink)">• 合上屏幕能脱稿讲清</text>
  <text x="530" y="132" font-size="11" fill="var(--ink)">• 附清晰 AI 使用声明</text>
  <text x="530" y="148" font-size="10" fill="var(--muted)">Moodle 正式提交</text>
  <rect x="24" y="172" width="632" height="34" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="340" y="193" font-size="11" font-weight="600" text-anchor="middle" fill="var(--ink)">语音实战补充环：四要素人设 → 语音 Role-play 即时应答 → 粘回 Transcript 文本聊查漏重构</text>
</svg>
<figcaption>图 1：遵循批判路径的高阶提示工程栈、幻觉核验防线与人工终审闭环</figcaption>
</figure>

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 用“上下文工程 + 少样本 + 人格化批改”闭环撰写与审计求职邮件</div>

1. **上下文工程与少样本锁定语气**：上传目标公司实习招聘 JD、个人简历以及两段自己曾写过的正式英文邮件作为 `Good example`，同时贴一段满篇空话的模板腔作为 `Bad example`，要求模型 `"Match the direct, factual tone of the good sample and strictly avoid clichés from the bad sample."`
2. **下达结构任务并核查幻觉**：生成 120 词的软件实习自荐信初稿后，逐行检查是否有模型自行捏造的项目经历或技术栈名词，删改后用个人真实现有项目替换。
3. **切换苛刻人设自检**：新建对话以 `"Act as a cynical technical recruiter screening 200 applicants in 30 minutes"` 进行反驳审计，删去一切毫无信息增量的形容词，确认整封信能脱稿口头讲清再行发出。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 基于历史成绩表数据核算单科目标分数</div>

已知某同学在本学期在线考试环节取得 `17.5` 分，项目报告取得 `19.0` 分。套用从历史成绩表数值归纳的关系 `Total = 2.5 × (Exam + Project)` 计算：`2.5 × (17.5 + 19.0) = 2.5 × 36.5 = 91.25` 分，落在 **Course Grade 5** 区间（表内 91.25 及以上均为 5）。

若另一名同学在线考试失误仅得 `15.5` 分、项目取得 `19.0` 分，则总分为 `2.5 × 34.5 = 86.25` 分，对应等级 **4**。若该生想借项目拿满 `20.0` 分来弥补，则 `2.5 × (15.5 + 20.0) = 88.75` 分，依然位于 4 分段。由此可见**想稳拿 5 分，两项合计须达到 ≥ 36 分**，切忌在单一模块严重失分。

</div>

### 每次学术借助 AI 前后核对清单

- [ ] **路径自省**：明确本次是利用 AI 暴露认知盲区（批判路径），而非图省事直接代写（偷懒路径）
- [ ] **提示工程四件套**：指令中提供了充足上下文（评分标准/范例）、苛刻审查角色、思维链或反向发问授权
- [ ] **多轮压力测试**：至少追问过一轮对立观点、三处薄弱点定位或跨受众重述，未盲目采纳第一版回答
- [ ] **溯源与零引用 AI**：所有引用数字、案例与参考文献已回查原始出处，文末绝对没有出现把 AI 列为参考文献的条目
- [ ] **合规披露与分值确认**：作业附带符合课程规则的 **Declaration of AI usage**，并已核对 Moodle 公布的最新考试与项目评分权重