---
id: 29913/c3-ai-disclosure
course_id: '29913'
slug: c3-ai-disclosure
chapter: 第 2 章 学术诚信与 AI 使用声明
order: 3
archetype: guide
quality: migrated
title: 第 3 讲 · AI 使用声明与学术诚信操作流程
subtitle: Disclosure of AI Use and Academic Integrity Workflow
tldr: 这门课与同目录另一门 MOOC 最大的差别就在这里：那门完全禁止 AI 与翻译工具，这门允许使用——但前提是如实披露到你用了什么、怎么生成、用了什么提…
prerequisites:
- 已掌握「Climate.Now 气候」前面章节核心内容
outcomes:
- 复述政策的三条核心判据：如实披露、25% 门槛、教师最终裁定
- 按四要素（技术、生成方式、提示、用途）写出一份合规声明
- 区分「轻度使用（声明即可）」与「重度依赖（引号 + 引用 + 条目）」两种处理
- 说明翻译工具在什么情况下被视为引用、什么情况下不必
- 保存可核查的证据链：提示、原始提交文本、被工具改善的草稿
exam_points:
- tier: must
  title: 未恰当披露即 FAIL；四要素（技术、生成方式、提示、用途）；超过 25% 可能 FAIL
  detail: 未恰当披露即 FAIL；四要素（技术、生成方式、提示、用途）；超过 25% 可能 FAIL 或需补充评估；重度使用须引号 + 引用 + 条目；翻译工具整段视为引用；幻觉核实义务在学生。
- tier: warn
  title: ① 声明写成「I used ChatGPT」，缺四项具体信息；② 只声明不加引号，把生成文
  detail: ① 声明写成「I used ChatGPT」，缺四项具体信息；② 只声明不加引号，把生成文本当自己的写作；③ 把 25% 当成安全配额，认为以内不必披露；④ 保留输出却不保留提示，无法自证；⑤ 把 AI 编造的文献写进参考文献表，引用项直接 0 分；⑥ 把另一门 MOOC 的「完全禁止 AI」搬到这里，或反过来。
- tier: warn
  title: 进阶
  detail: 把披露写成可核查的证据链：工具可识别、方法可复现、提示可查、用途可定位。做到这一步，AI 使用就从「风险」变成「可解释的方法」——这也是政策真正想训练的能力。
practice:
- id: q1
  prompt: 复述政策的 25% 门槛，并说明「may」这个词为什么重要。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 超过 25% 的 AI 使用可能判 fail，也可能要求先做补充评估再决定是否给及格分；目的是确认学生能以课程官方语言达成学习成果。「may」重要在于它不是自动 fail，而是触发审查；但披露义务与 25% 无关，全覆盖。
- id: q2
  prompt: 写出披露的四个要素，并给每个要素配一个不合格写法。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: ① 技术：须写工具名、版本与入口，不合格写法是「一个 AI 工具」；② 生成方式：须说明是生成段落、解释概念还是改写，不合格是「帮了点忙」；③ 提示：须抄原文并带日期，不合格是「问了几个问题」；④ 用途：须说明用在哪一段、怎么改，不合格是「参考了一下」。
- id: q3
  prompt: 轻度使用与重度依赖在处理上有什么不同？各举一例。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 轻度（背景研究、理解概念、列提纲）：按四要素写声明即可，因无生成文本进入作业而无需引号。重度（大段生成文本进入作业）：除声明外还要加引号、给文内引用与文末条目，并保存所有提示与草稿。
- id: q4
  prompt: 翻译工具在什么情况下算引用、什么情况下不必？
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 整段或成段的翻译视为引用，需加引号并标注来源；单词、单句的翻译或自己改写工具输出则不必。若多段都靠翻译，可能被判断为无法以课程语言达成学习目标。
- id: q5
  prompt: 为什么「保存提示与原始草稿」是义务而不是建议？
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 因为披露的可信度取决于证据：提示能证明你问了什么，原始草稿能证明你改了什么、改了多少。没有这些材料，声明只是一句话；教师在审查时无法验证「你只是用它理解概念」这一说法。
- id: q6
  prompt: 练 · 判断题（政策应用） — 以下四种情形哪些必须披露？①用 DeepL 翻译了两段芬兰语新闻再引用；②用 ChatGPT 生成了提纲后全文自己重写；③拼写检查器自动更正；④让 AI 写了结论段原文照搬。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: ①必须披露——翻译工具明文在列；②建议披露（提纲属生成内容，保险起见写明 brainstorm outline）；③不需要（常规拼写工具不在范围内）；④必须披露且大概率触发 25% 规则——结论段核心论证不能外包。
glossary:
- en: disclosure of AI use
  zh: AI 使用披露
  note: A statement of exactly how and where AI was used to generate text.
- en: AI-generated text
  zh: AI 生成文本
  note: Any text produced by a tool; must be documented, and quoted if it enters the work.
- en: prompt
  zh: 提示词
  note: The input you gave the tool; list it verbatim, with the date.
- en: translation tool
  zh: 翻译工具
  note: Treated like AI use; whole-paragraph output counts as a quotation.
- en: hallucination
  zh: 幻觉
  note: Confidently stated but false output; verification is the student duty.
- en: misconduct
  zh: 不端行为
  note: Plagiarism and undisclosed AI use both fall here.
- en: plagiarism
  zh: 抄袭
  note: Presenting others text or ideas as your own.
- en: fail grade
  zh: 不及格
  note: The consequence when AI use is not properly disclosed.
- en: supplementary assessment
  zh: 补充评估
  note: A possible requirement above the 25% AI-use threshold.
- en: quotation marks
  zh: 引号
  note: Used to mark text that a tool generated and that stays in the work.
- en: acknowledgement
  zh: 致谢式声明
  note: 'The opening formula: I acknowledge the use of ... to ...'
- en: verification
  zh: 核实
  note: Checking every claim against a reliable, openable source.
- en: official language
  zh: 课程官方语言
  note: The language in which learning outcomes must be demonstrated.
- en: learning outcomes
  zh: 学习成果
  note: What the 25% threshold is designed to protect.
- en: record keeping
  zh: 记录保存
  note: Keeping prompts, submitted inputs and improved drafts for inspection.
sources:
- file: Disclosure of AI Use LES.pdf
  pages: p1 第 1–4 段
  note: 学院监控所有提交、未恰当披露即 FAIL、所有 AI 生成文本须记录（含翻译工具）、须保存原始文本、超过 25% 可能 FAIL 或需补充评估、教师最终裁定
- file: Disclosure of AI Use LES.pdf
  pages: p1「How to disclose」四要点
  note: 披露四要素：技术、生成方式、提示、用途
- file: Disclosure of AI Use LES.pdf
  pages: p1 Monash 模板 + ChatGPT 示例
  note: 声明句式四个槽位、含日期的提示示例、输出被改编修改的说明
- file: Disclosure of AI Use LES.pdf
  pages: p1 末段 — p2 首段
  note: 过度使用的警告、重度情形须引号 + 引用 + 条目的要求、须保留提示与草稿
- file: Disclosure of AI Use LES.pdf
  pages: p2 热泵示例与参考条目
  note: 作者—年份文内引用、[Large language model] 方括号说明、访问日期
- file: Disclosure of AI Use LES.pdf
  pages: p2 翻译工具段
  note: 整段翻译视为引用、单词句与自行改写不必、多段引用暗示语言能力不足
- file: Disclosure of AI Use LES.pdf
  pages: p2「Be careful when using AI」
  note: 幻觉风险、看似可信但可能全错、核实义务与来源引用要求
- file: 3_AI Use Policy/1_Disclosure of AI Use LES.pdf
  pages: 同上（另一路径副本）
  note: 内容与前一份一致，用于确认政策原文未随路径不同而变化
- file: （跳过）Trailblazer 2020.jpg
  pages: —
  note: 极地夜景与极光宣传图，无可读文字，不含政策条款，未从中提取事实
---

### 3.1 政策的三条核心判据

文件标题是 Disclosure of AI Use，副标题标明它是 LUT School of Energy Systems Policy。开篇三句就把规则立住了：学院监控所有提交作业中的 AI 使用；显示出 AI 使用却没有恰当披露「究竟如何、在哪里」用 AI 生成文本的作业（无论以口头还是书面形式呈现）将判 fail；所有 AI 生成文本的实例都必须记录，包括翻译工具的使用。

第二句里有两个容易被略读的细节。第一，「exactly how and where」——披露要精确到位置与方法，不是一句「我用了 AI」。第二，「presented by students in spoken or written form」——说明披露可以是口头的，答辩或面谈时的说明同样算数，但同样要求具体。

| 判据 | 原文表述 | 操作含义 |
| --- | --- | --- |
| 如实披露 | 未披露具体如何、在哪里用 AI 生成文本 → FAIL | 声明要能定位到段落与方法 |
| 25% 门槛 | AI 使用超过 25% 的文本可能 FAIL 或需补充评估 | 「可能」不是自动，但足以触发审查 |
| 教师裁定 | AI 使用是否适当由 LES 课程负责教师最终决定 | 不存在「按模板填了就安全」的保证 |

### 3.2 25% 门槛的确切含义

原文：Texts that show greater than 25% AI use may likewise receive a grade of FAIL or require a supplemental assessment before a passing grade is given, to ensure students are able to achieve the course learning outcomes in the official language of the course.

这句话有三层。第一层是数字：超过 25% 的 AI 使用进入审查区间。第二层是「may」——它给的是两种可能后果（fail，或先补充评估再决定是否给及格分），不是自动 fail。第三层是目的：确保学生能以课程官方语言达成学习成果。

第三层最容易被忽略，但它解释了整条政策为什么存在。如果大段文本由 AI 生成，教师无法判断你是否具备用课程语言（这里是英语）写出这些内容的能力；25% 就是一条「能力无法被验证」的警戒线。

> **易错**：把 25% 当成「安全配额」：以为只要控制在 25% 以内就没问题。政策说的是超过 25% 会触发审查，从未说过 25% 以内无需披露——披露义务是全覆盖的。

### 3.3 披露四要素

原文列出四个必答项。逐条给出写法：

| 要素 | 原文 | 写法要求 | 不合格写法 |
| --- | --- | --- | --- |
| 用了什么技术 | What technology was used | 工具名 + 版本 + 链接或平台 | 「一个 AI 工具」 |
| 信息如何生成 | How information was generated | 是让它生成段落、解释概念、还是改写句子 | 「用它帮了点忙」 |
| 用了什么提示 | What prompts or inputs were used | 列出提示原文，含日期 | 「问了几个问题」 |
| 输出如何用在作业里 | How the output was used in the work | 说明用在哪一段、怎么改的 | 「参考了一下」 |

四要素的结构其实是一份证据链：工具可识别、方法可复现、输入可核查、用途可定位。任何一项含糊，都会让教师无法判断这算不算「恰当披露」。

### 3.4 官方模板：逐槽位解释

文件给出一个可直接套用的通用格式，并说明它来自 Monash University，是一个好用的起点：

*I acknowledge the use of [insert AI system(s) and link] to [specific use of generative artificial intelligence]. The prompts used include [list of prompts]. The output from these prompts was used to [explain use].*

四个方括号正好对应四要素：第一个填系统与链接，第二个填具体用途，第三个列提示，第四个解释输出用途。这不是形式主义——它把「我说我用了」变成「我证明我怎么用的」。

文件还给了一个完整示例：承认使用 ChatGPT 生成背景研究材料，于 2023 年 8 月 24 日输入提示「How does a heat pump work?」，并说明输出被改编与修改后用于最终回答。注意示例里连日期都写了：日期是证据的一部分，它让「什么时候问的」可被核对。

### 3.5 两种使用强度，两套处理

政策把使用分成两种情形，处理方式不同。这是本讲最重要的分岔点。

| 情形 | 特征 | 处理方式 |
| --- | --- | --- |
| 轻度使用 | 用工具做背景研究、理解概念、列提纲 | 按四要素写声明，不必给生成文本加引号（因为没有生成文本进入作业） |
| 重度依赖 | 大段生成文本进入作业，或工具明显在替你完成写作 | 用引号标出生成文本，按科学写作要求给文内引用与文末条目 |

原文对重度依赖的措辞是警告式的：Overuse of this should be avoided as it may be evidence that the tool is doing the work for the student instead of a student using the tool to supplement or improve their own work. 也就是说，过度使用本身就是「能力无法被验证」的证据，与 25% 门槛互为呼应。

重度情形还要多做三件事：按 LUT 学术研究伦理指南引用工具输出；用引号标明哪几句是生成的；保留所有提示，包括那些「只是让长文本更流畅」的草稿。第三条最容易被忽略，但它恰恰是证明「改了什么」的唯一材料。

### 3.6 重度情形的引用怎么写

文件给了一个完整例子：一段关于热泵的说明文字，句末用括号标注 (Open AI, 2023)，文末给出条目 OpenAI. (2023) ChatGPT (August 3 Version) [Large language model] 加可获取地址与访问日期。

这个例子的结构值得记住：文内是作者—年份，文末是「作者 + 年份 + 版本 + 方括号说明工具类型 + 地址 + 访问日期」。其中「[Large language model]」这个方括号说明很关键——它告诉读者这不是一篇论文，而是一个模型。缺少它，条目会被误读为文献。

### 3.7 翻译工具属于同一类

原文明确：使用翻译工具（如 Google Translate）也归入这一类。规则分三档：

- 整段翻译（例如整段材料译成写作语言）→ 视为引用，要加引号并按规范引用参考；
- 单词、单句的翻译，或你自己改写工具输出 → 不必引用；
- 若作业里出现多段这类引用 → 可能说明你无法以课程官方语言达成学习目标。

第三档是政策真正的用意：翻译工具不是禁忌，但连续多段依赖翻译，等于承认这些段落不是你能用课程语言写出来的。这与 25% 门槛的判断逻辑完全一致。

### 3.8 记录：证据链要自己保存

原文要求：学生必须保存所有提交给 AI 工具的原始文本，并准备在教师要求时提供。这不是建议，是义务。

可操作的保存清单：

1. 建一个作业专用文件夹，按日期命名子目录
2. 每次与工具交互后，把提示与完整输出粘贴进一个文本文件（含时间戳）
3. 保留你提交给工具的原始草稿（尤其是被「改善流畅度」的那一版）
4. 在作业正文旁留一份声明草稿，随时可粘到提交处
5. 提交前把上述材料打包备份，确保教师要求时能当场给出

### 3.9 幻觉：核实义务在你

文件用一整节警告幻觉：AI 工具（包括 ChatGPT）可能生成虚假信息，这种现象常被称为 hallucinations；任何工具给出的回答都可能部分或完全错误，即使看起来很有说服力；用于学习或教育目的时，谨慎与从可靠来源核实至关重要；学生必须确保所获信息的准确与可靠，并用适当的来源引用加以证明。

这一节与第 1 讲评分表的 0 分档直接咬合：不当使用 AI 生成的参考文献 → 引用项 0 分。AI 编造文献的特征是「格式完美、内容合理、但查不到」——所以核实方法不是读一遍觉得像，而是打开原始来源逐项对。

### 3.10 与另一门 MOOC 的对照

同一学期另一门 MOOC（BH60A7201 循环经济）的写作任务写着：禁止用 AI 生成文本，连改善文本或翻译也不行；使用任何翻译工具都被禁止；检测到即判 fail 且不能重交。本课则是「允许，但必须披露」。

两套政策并存，说明了一件事：AI 规则是按课程定的，不是全校一条线。写作业前先确认该课程的政策文件，不要用一门课的规则去推另一门课。

> **必考**：同一所学校里两门课可以给出相反的 AI 规则；判断依据是课程自己的政策文件，而不是「学校一般允许/禁止」。

### 3.11 一次完整的合规流程

把整讲压成一条流程，就是这门课实际的作业纪律：

1. 动笔前先读课程 AI 政策，确认本课是「禁止」还是「允许但披露」
2. 决定用途：只用于理解概念与找线索，还是让生成文本进入作业
3. 每次交互后立刻保存提示与输出（含日期）
4. 把生成的句子改写成自己的语言，并记录改了哪些部分
5. 按四要素写声明：工具、生成方式、提示、用途
6. 若有生成文本进入作业：加引号 + 文内引用 + 文末条目
7. 逐条核实所有事实与文献，尤其是看起来「太顺」的数字与引用
8. 提交前复查：声明是否具体到段落、证据是否齐全、有无超过 25% 的段落依赖

这条流程的重心在第三、五、七步：保存、声明、核实。写作技巧只影响分数高低，这三步决定是否 fail。

> **怎么表述科学不确定性**：学术写作里「不确定」不等于「不知道」：要写成**有范围的估计**。规范句式：*Projections indicate X of roughly A–B (likely range, IPCC 2021)*；避免 *maybe / possibly / I think*。让 AI 润色时可以要求 «preserve hedging accuracy»，但最终由你核对每个区间与出处——声明表里如实注明 AI 用于语言润色即可，不需要为不确定度本身道歉。

### 3.x 政策硬规则落地（School of Energy Systems 原文）

| English | 中文 | 说明 / 例句 |
| --- | --- | --- |
| FAIL without disclosure | 不披露 = 不及格 | 凡提交作业监测到 AI 使用而未如实披露 how & where，直接 FAIL |
| document everything | 全程留痕 | AI 生成文本的一切使用都要记录，**翻译工具也算** |
| save originals | 保存原始输入 | 交给 AI 的原始文本要保存，老师要求时必须能拿出来 |
| >25% AI use | AI 占比超限 | AI 份额过 25% 可能 FAIL，或要求补充考核以确认达到课程语言能力目标 |
| final say | 教师裁定 | AI 使用是否恰当最终由教师判定——有疑虑先问，不要先交 |
| spoken or written | 口头发言也管 | 政策覆盖书面与口头两种呈现形式 |

> **合规披露模板**：AI use disclosure: I used [tool name] to [paraphrase / check grammar / brainstorm outline] in sections [X, Y] of this submission. The original prompts and outputs are attached as an appendix. All arguments and sources are my own.——按实际改写；别忘了附上原始 prompt。

## 典型例题与解析

<div class="worked-example" markdown="1">
<div class="example-label">例 1 填写一份合规的 AI 使用声明</div>

**情形：**你用 AI 解释「减缓与适应的区别」，并让它列出你所在城市可能的气候压力清单；正文全部由你自己写，没有一句生成文本进入作业。

**写法（逐槽位）：**① 技术：写出工具名与访问入口，并注明版本与日期；② 具体用途：说明用于「理解概念差异」与「列出可能的气候压力以自查覆盖面」；③ 提示：把两次提示原文抄下来，各带日期；④ 输出用途：说明清单只用于自查，正文表述由自己撰写，未采用生成句子。

**示范句：**「I acknowledge the use of [工具名与入口] to [解释 mitigation 与 adaptation 的区别，并列出可能适用于我所在城市的气候压力清单]. The prompts used include [提示一；提示二]. The output from these prompts was used to [核对我的答案覆盖面；正文由本人撰写，未直接采用工具生成的句子].」

**验收：**把声明给一个不了解情况的人看，他能否说出「用了什么、怎么用、问过什么、用在哪」——四项都能说出，才算合格；有一项说不出，就回去补。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 2 判断三种情形该怎么处理</div>

**情形 A：**你让 AI 写了一段关于碳足迹的引言，稍作修改放进第 1 题。→ 重度：这段文本进入作业，必须加引号、给文内引用与文末条目，并在声明里说明用在哪一段。仅写声明而不加引号，等于把生成文本冒充为自己的写作。

**情形 B：**你用翻译工具把一整段芬兰语材料译成英语，再改写进第 3 题。→ 整段翻译视为引用：改写后仍需标注来源；若连续多段如此，会触发「无法以课程语言达成学习目标」的判断。

**情形 C：**你用拼写检查修正了五个单词的拼写，没有改句子结构。→ 属于工具对单词层面的修正，通常不必引用；但仍建议在声明中说明，因为政策要求记录所有 AI 生成文本的实例，而透明度越高越安全。

**共同规则：**判断标准是「生成内容是否以句子形式进入了作业」，而不是「你是否觉得它帮了大忙」。进入就以引号加引用；没进入就写声明。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 3 核实一条 AI 给出的「文献」</div>

**情形：**AI 告诉你某期刊 2020 年有一篇关于城市热岛适应策略的论文，作者、期刊、卷期、页码都齐。

**核查步骤：**① 用标题在学术检索里查，看是否存在同名论文；② 打开期刊官网核对卷期页码与作者顺序；③ 读摘要，确认它讲的是「城市热岛适应策略」而不是「热岛机制模拟」；④ 确认它的结论能否支撑你要写的那句话（地域与尺度是否匹配）；⑤ 通过后才写进参考文献表，并把访问日期记下。

**判据：**四项都能对上才算可用。任一项对不上（查不到、页码不符、结论不对位），就不要写进去——评分表 0 分档明确写着「检测到不当使用 AI 生成的参考文献」。

**替代方案：**若查不到，换一个你能打开并读到的来源；宁可让断言变弱（改成有条件表述），也不要让参考文献表里出现一条无法核实的条目。

</div>

## 提交前的 AI 合规清单

- 已读本课程的 AI 政策，确认是「允许但披露」而非「完全禁止」
- 声明中写明了工具名称、版本与入口
- 声明中写明了用途属于背景研究、概念理解还是文本生成
- 声明中逐条列出了提示原文与日期
- 声明中说明了输出用在哪一部分、改了什么
- 凡有生成文本进入作业的句子，都已加引号
- 每段生成文本都有文内引用，并在参考文献表中有对应条目
- 条目中包含 [Large language model] 一类工具类型说明与访问日期
- 整段翻译已按引用处理，单词句翻译已在声明中说明
- 所有提示、原始提交文本与改善前后草稿已保存备份
- 所有事实与文献都已打开原始来源逐项核实
- 没有任何段落的生成比例高到可能超过 25% 而无法解释
