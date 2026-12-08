---
id: 30332/presentation-tools
course_id: '30332'
slug: presentation-tools
chapter: 第 2 章 演示与设计工具
order: 3
archetype: stem
quality: migrated
title: 第 3 讲 · 演示工具与 AI
subtitle: Presentation Tools and AI
tldr: 第 2 讲解决“写”，本讲解决“讲”
prerequisites:
- 已掌握「学习工具与 AI」前面章节核心内容
outcomes:
- 按“引言—要点—结论”的结构在 10 分钟内讲清一个项目
- 用模板、字号、留白与图表把一页幻灯片的信息量控制在可读范围
- 用 Speaker Notes 写讲稿，并做一次带计时的彩排
- 完成现场技术检查：投影、声音、翻页器、屏幕共享
- 判断 Copilot 生成的演示需要改什么、声明什么
exam_points:
- tier: must
  title: 设计七规则（结构、简洁、视觉支持、一致、可读、少干扰、标来源）；讲好六条；三项技术检查；桌
  detail: 设计七规则（结构、简洁、视觉支持、一致、可读、少干扰、标来源）；讲好六条；三项技术检查；桌面版可录制并导出视频；Copilot 生成 pptx 的流程。
- tier: warn
  title: 易错 1
  detail: 把幻灯片当提词器。课件明确：Use slides to support your talk, not to repeat what you say。
- tier: warn
  title: 易错 2
  detail: 动画与切换越多越“专业”。课件把 excessive animations / transitions 列为干扰。
- tier: warn
  title: 易错 3
  detail: 不标图片来源。课件要求 cite sources for images, data, or quotes。
- tier: warn
  title: 进阶
  detail: 能解释“为什么录音回看比反复练习更有效”：它把语速、口头禅与超时变成可观察的证据。
practice:
- id: q1
  prompt: 把一份 20 页报告压成 8 页演示：写出每页的标题句（完整句子，不是名词）。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 示例标题句：“现有借阅流程平均耗时 4 分钟”“我们把查询与续借合并到一步”“测试组把错误率降到 2%”“剩余风险是并发借同一本书”“下一步接入校园卡”。
- id: q2
  prompt: 列出设计幻灯片的七条规则，并指出你自己最常违反的两条。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 七条见正文；最常见的两条是“幻灯片写成整段文字”与“模板/字号不统一”。
- id: q3
  prompt: 说明 Speaker Notes 与幻灯片正文的分工，并给一页写三行示例。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 正文给听众看（短句、图、数字）；Notes 给讲者看（结论、证据、过渡）。示例：“记住：返工率 18%→6%。证据：三周缺陷数。过渡：接下来讲做法。”
- id: q4
  prompt: 用 Copilot 生成演示的提示词必须包含哪五类信息？各举一例。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 主题与目的、听众、时长与页数、必须包含的内容、格式要求（语言/模板/讲稿）。
- id: q5
  prompt: 现场演示前必须测试哪五项？分别说明失败后果。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 屏幕共享（共享错窗口）、投影与比例（图表变形）、声音（视频无声）、翻页器（无法翻页）、Speaker Notes（看不见稿）。
glossary:
- en: slide deck
  zh: 幻灯片组
  note: The full set of slides for one presentation.
- en: template
  zh: 模板
  note: A predefined layout, colour and font set; LUT provides official templates.
- en: placeholder
  zh: 占位框
  note: Boxes in a layout where text, images or charts go.
- en: speaker notes
  zh: 演讲者备注
  note: Notes visible to the presenter, not to the audience.
- en: slide show
  zh: 放映
  note: The full-screen presentation mode.
- en: presentation tools
  zh: 演示工具
  note: Pointer, annotation and zoom tools available while presenting.
- en: transition
  zh: 切换效果
  note: Animation between slides; use sparingly.
- en: animation
  zh: 动画
  note: Movement of objects within a slide; avoid clutter.
- en: screen sharing
  zh: 屏幕共享
  note: Sharing a window or screen in an online presentation.
- en: remote clicker
  zh: 遥控翻页器
  note: A device to change slides away from the laptop.
- en: record presentation
  zh: 录制演示
  note: The desktop version can record and export the presentation as video.
- en: pptx
  zh: PowerPoint 演示文件格式
  note: 演示文件格式
- en: audience
  zh: 听众
  note: The people the presentation is tailored to.
- en: logical flow
  zh: 逻辑流
  note: Introduction, main points, conclusion.
- en: citation of visuals
  zh: 图表来源标注
  note: Credit the source of images, data and quotes.
sources:
- file: Lecture 3 Presentation tools.pdf.txt
  pages: p3
  note: PowerPoint 的功能与在学习中的四个作用
- file: Lecture 3 Presentation tools.pdf.txt
  pages: p4
  note: 设计幻灯片的七条规则
- file: Lecture 3 Presentation tools.pdf.txt
  pages: p5
  note: 讲好的六条与技术检查三项
- file: Lecture 3 Presentation tools.pdf.txt
  pages: p6
  note: Office 365 与 M365 Copilot 入口、官方 LUT 模板
- file: Lecture 3 Presentation tools.pdf.txt
  pages: p7
  note: Speaker Notes、Start slide show、Presentation tools、录制并导出视频
- file: Lecture 3 Presentation tools.pdf.txt
  pages: p8–p9
  note: Copilot 生成演示：新 chat、描述性提示词、要求 pptx 下载、结果
- file: （跳过）
  pages: p1、p10
  note: 封面与结束空白页
- file: （补充）
  pages: —
  note: 字号与每页行数的具体数值、10 分钟演示的九页结构，属于把“简洁 + 可读”落成操作标准的推算，非课件原文
---

## 一、PowerPoint 是什么

PowerPoint 用来制作含文字、图片、图表与多媒体内容的幻灯片（slide decks）；提供专业版式的模板；可以整合 Word、Excel 与 OneDrive 的内容；可以与同学或教师实时协作。

它在学习中的四个作用（课件原文）：清晰、专业地呈现想法；总结研究、项目或作业；为口头报告提供视觉辅助；为学术与职业场景做准备。

### 1.1 一页幻灯片的三件套

把每页拆成三件套，设计就有了抓手：**标题**写结论（一句完整的话）、**证据**放一张图或一组数字、**落点**用一行字说明“所以呢”。三件套齐全，听众不需要你念稿也能读懂这一页。

如果一页里有两张图、三段文字、四个颜色，说明你想讲两个观点。拆成两页，或者把次要内容移到附录——附录不是浪费，它让你在被追问时有东西可翻。

### 1.2 从报告目录到幻灯片结构

最省力的做法不是“重新想一套结构”，而是把报告的目录映射过来：引言对应“问题与动机”，方法对应“我们怎么做”，结果对应 2–3 页证据，讨论对应“局限与下一步”，结论对应最后一页。映射完再删：报告里为评审写的细节（参数、推导、完整表格）在演示里通常只需要一句结论加一个附录入口。

映射的好处是内容不会漏，页数也不会失控：一份 6 章的报告大约对应 9–12 页演示，超过 15 页通常说明你把附录搬上了台。

### 1.3 幻灯片的“可读距离”

判断字号够不够，不必猜磅数：把幻灯片缩到 40% 左右看屏幕，如果标题仍能读出、正文仍能辨认，投影到教室后排通常也能看清。缩到 25% 就完全糊掉的，现场一定看不清。

这个测试同时能测出信息量：缩略图状态下每页只剩标题与一块图像，说明结构清楚；缩略图里仍是一片文字，说明你还停留在“文档”而不是“演示”。

## 二、设计好幻灯片：七条规则

课件的七条规则几乎覆盖了学生演示的所有扣分点：

1. 有清晰的结构与逻辑流：引言、主要观点、结论。
2. 幻灯片保持简洁，用短句或要点，而不是整段文字。
3. 用图片、图表、示意图或图标支持你的观点。
4. 统一使用同一套模板、颜色、字体与版式。
5. 文字易读：字体清晰、字号足够大。
6. 减少干扰：避免过多动画、切换效果与堆砌。
7. 为图片、数据与引用标注来源，保持可信度。

> **一页一个观点**：把每页标题写成一句完整的话（“需求变更导致 30% 返工”），而不是一个名词（“需求变更”）。听众读标题就懂，正文只是证据。

### 2.1 字号与信息量的经验规则

课件要求“可读的字体与足够的字号”，但没有给具体数字。可操作的做法是：正文不小于 20–24 pt，标题不小于 28–32 pt；每页不超过 6 行、每行不超过约 10 个词；图表只保留支撑结论的那一条信息，其余移入附录。这些是从“简洁 + 可读”两条规则推出的操作标准，不是课件原文。

### 2.2 图表怎么选

课件要求“用图片、图表、示意图或图标支持观点”，选错图表会让观点变模糊。操作规则是：比较大小用柱状图，看趋势用折线图，看占比用饼图（类别不超过 5 个），看两个变量的关系用散点图，看流程用流程图。

无论选哪种，只保留支撑结论的那一条信息：删掉网格线、删掉图例中不用的系列、把要强调的那根柱子换颜色。图表不是数据的展览，是论点的证据。

### 2.3 套用官方模板而不破坏版式

拿到 Copilot 或旧文档的内容后，不要直接整页粘贴。正确顺序是：先在官方模板里新建页，选择对应版式（标题页、标题+内容、两栏、图表页），再把内容**以纯文本**粘进占位框，最后用模板的主题字体与颜色重新排版。

这样做的原因是：直接粘贴会把原文档的字体、行距、项目符号一起带进来，后面每一页都要手工修；用占位框则一次成型。判断标准是“改完全部页后，字体面板里只出现模板规定的两种字体”。

## 三、讲好：六条与三个技术检查

课件给的六条：用关键观点、例子或故事吸引听众；幻灯片是**支持**你的讲述，不是复述你要说的话；用 Speaker Notes 引导讲述，同时不把幻灯片塞满；按听众的水平与兴趣调整内容；练习讲述以控制时间与建立信心；提前测试技术设置。

技术检查三项：练习屏幕共享；测试投影仪、声音与遥控翻页器（remote clicker）；练习如何使用 Speaker Notes。

| 准备项 | 检查什么 | 失败后果 |
| --- | --- | --- |
| 屏幕共享 | 能否只共享窗口、字体是否可读 | 听众看到通知或看不清代码 |
| 投影与比例 | 16:9/4:3、颜色是否发白 | 图表变形、深色背景看不清 |
| 声音 | 视频音量、麦克风 | 开场十分钟在调设备 |
| 翻页器 | 电池、连接、下一页键 | 讲到一半要回电脑按键 |
| Speaker Notes | 是否在演讲者视图可见、字号够大 | 现场低头看稿、失去眼神交流 |

### 3.1 现场讲述的三个动作

讲述时可以只用三个动作控制节奏：**指**（说到图表的某一点时用手或指针明确指过去）、**停**（说完结论后停两秒，让听众消化）、**问**（在过渡处抛一个问题，把注意力拉回你身上）。三个动作都不需要额外准备，但能显著减少“念幻灯片”的感觉。

如果紧张，把第一页的前三句写进 Notes 并背下来。开场稳住了，后面通常就顺了。

### 3.2 线上演示与线下演示的差别

线上演示多两个变量：共享方式与延迟。共享整个屏幕会把通知、私聊、桌面文件暴露给听众；共享单个窗口更安全。切换窗口时会有 1–2 秒延迟，所以每次切换前先说一句“接下来看第二张图”，让听众知道画面要变。

线下演示多两个变量：光线与距离。投影会把深色背景与细线冲淡，正文对比度要比在笔记本上看到的更高；后排距离决定字号，最后一排能看清的最小字号就是你的下限。

两种场景的共同点是：都要提前到场测试。课件把“测试技术设置”列为讲好的第六条，不是可选项。

## 四、在 LUT 找到 PowerPoint 与官方模板

PowerPoint 从 Office 365 进入，也可以从 M365 Copilot 侧进入；LUT 提供**官方模板**（Official LUT Templates），用于课程与学位演示，能保证配色、字体与标志符合学校规范。

使用官方模板的额外好处：模板已经处理好标题层级与占位框，你把内容填进去即可，不必从空白页调格式。

## 五、放映、讲稿与录制

课件的界面示意标出三处：Speaker Notes（讲稿区）、Start slide show（开始放映）、Presentation tools（演示工具，如指针、标注、放大）。

还有一个常被忽略的能力：**桌面版可以录制演示，并把录制导出为视频**。用途包括：提交“录播式”作业、提前彩排看自己的语速与口头禅、给不能到场的组员看。

1. 在 Speaker Notes 里写“每页 3 句”：结论、证据、过渡
2. 用 Start slide show 进入演讲者视图，确认 Notes 可见
3. 用手机计时完整讲一遍，记录每页实际用时
4. 回看录制，删掉重复词与口头禅
5. 按 80% 的时间余量准备（10 分钟的报告准备 8 分钟内容）

### 5.1 演讲者视图里的三块信息

放映时的演讲者视图通常给三块信息：当前页、下一页预览、Speaker Notes。它的价值是让你在看观众的同时知道下一句讲什么；练习时要专门练“看一眼 Notes 就抬头”的动作，而不是低头念完。

### 5.2 录像回看检查什么

回看录制时只看四项：**语速**（是否越讲越快）、**填充词**（嗯、那个、然后）、**页面切换**（是否在讲完前就翻页）、**时间分配**（前 3 页是否占了 40% 的时间）。每项记一个具体数字，下次才有改进目标。

### 5.3 排练的时间安排

一次 10 分钟的演示，至少排三遍：第一遍不看时间，只求讲完，记录每页卡住的地方；第二遍计时，标出超时的页；第三遍只练超时页与被追问的三个问题。三遍的总投入约 40 分钟，比临场加快语速有效得多。

组队演示还要多一遍“交接排练”：谁讲完把话交给谁、翻页由谁负责、两人之间不重复内容。交接不顺，听众会立刻感觉到团队没准备。

### 5.4 录制演示的三种用途与一个边界

三种用途：给自己回看语速与填充词；给缺席的组员补看；作为“录播式”作业提交。桌面版可以直接录制并导出视频，这比用手机拍屏幕清晰得多。

一个边界：录制会同时拍下画面与声音，如果画面里有同学的头像、聊天窗口或未公开的数据，导出前要确认对方同意，必要时只共享幻灯片窗口再录。

## 六、用 M365 Copilot 生成一份演示

课件的流程是：开始一个新的 chat（Start a new chat）；写一段描述性的提示词（descriptive prompt），说明你要做什么主题的演示；**并要求它以 pptx 文件提供下载**；生成后会给出一个可下载的链接（Downloadable link to the presentation that was generated）。课件注明使用的是 GPT-5。

提示词里至少要写清五件事：主题与目的、听众（同学/教师/企业）、时长与页数、必须包含的内容（数据、案例、结论）、格式要求（语言、模板、是否需要讲稿）。

> **生成之后必须做的事**：Copilot 生成的幻灯片只是骨架：事实要核对、数据要补来源、版式要套官方模板、图片版权要确认；提交前按课程要求写 AI 使用声明。

## 八、问答与突发情况

演示的最后一分钟往往决定印象。课件没有展开问答，但可以用它的两条原则推导：幻灯片是支持而不是讲稿，所以问答时不要回去翻页找答案；为图片与数据标注来源，所以被问“这个数字哪来的”时能立刻答出出处。

- 准备三个最可能被问的问题，各写一句答案与一个证据
- 被问到不会的，先说“我没有这个数据”，再说“我会在什么时候补给你”
- 设备故障时切到 PDF 备份，并口头继续讲结论
- 超时被提醒时，直接跳到结论页，不解释“我还有几页”

## 七、一次 10 分钟项目汇报的完整设计

| 页 | 内容 | 目标 |
| --- | --- | --- |
| 1 | 标题、姓名、项目名、日期 | 让人知道这是谁讲的什么 |
| 2 | 问题与动机（一张图或一个数字） | 30 秒内建立“为什么值得听” |
| 3 | 目标与范围（做了什么、不做什么） | 避免听众期待错位 |
| 4–6 | 方法、实现、关键结果（每页一个观点） | 用证据支撑结论 |
| 7 | 演示或截图（可选） | 让抽象结果可感知 |
| 8 | 局限与下一步 | 显示判断力 |
| 9 | 结论（一句话）+ 致谢/提问 | 留下可记住的句子 |

### 典型例题与解析

<div class="worked-example" markdown="1">
<div class="example-label">例 1 把 20 页的课程报告压成 9 页、10 分钟的演示</div>

**第 1 步：**先写结论句（一句话），再倒推需要哪三组证据；报告里的方法细节只留一页，其余进附录。

**第 2 步：**按第七节的结构排页：标题、问题、目标、方法、结果 2–3 页、演示、局限、结论。

**第 3 步：**每页只留一个观点：标题写成完整句子，正文最多 6 行；把长段落改成图或表。

**第 4 步：**统一模板与字号（正文 ≥20–24 pt），给每张图标注来源。

**第 5 步：**在 Speaker Notes 写“结论—证据—过渡”三句，计时讲一遍；超过 10 分钟就删页，而不是加快语速。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 2 用 Speaker Notes 写讲稿，而不是背稿</div>

每页 Notes 只写三行：**这一页要让人记住什么**（一句）、**支撑它的证据**（一个数字或一张图）、**过渡到下一页的话**（一句）。

例如结果页：“记住返工率从 18% 降到 6%——证据是这三周的缺陷数——接下来讲我们怎么做到的。”

好处：不背整段文字，现场可以看听众反应调整；忘词时看一眼三行就能接上；也便于组员轮流讲同一份稿。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 3 让 Copilot 生成骨架，再改造成可交付的演示</div>

**提示词：**“Create a 10-slide presentation (pptx) for a 10-minute course project demo. Audience: teacher and classmates. Topic: our library-loan system. Include: problem, scope, architecture diagram, three results with numbers, limitations, next steps. Use short bullet points, English, and leave space for a LUT template.”

**拿到文件后：**套用 LUT 官方模板；把示例数据换成自己的真实数据并补来源；把架构图重画成自己能讲清的样子；删掉多余页；在 Notes 写三行讲稿。

**合规：**按课程要求声明使用了 Copilot（生成骨架/初稿），并说明你改写了哪些部分。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 4 答辩或课堂演示前的 10 分钟技术检查</div>

① 打开投影，确认比例与颜色；② 播放一段含声音的视频，确认音量；③ 连上翻页器，测试下一页与黑屏键；④ 用演讲者视图确认 Notes 可见；⑤ 若线上，测试屏幕共享（只共享窗口）与麦克风；⑥ 准备一份 PDF 备份，防止字体或版本问题。

**判断标准：**你能在不看电脑的情况下翻页、看 Notes、切到视频再切回来。

</div>

### 做幻灯片

- 已确定一句话结论，并倒推出三组证据
- 每页标题是完整句子，正文不超过 6 行
- 使用同一套模板、字体与字号（正文 ≥20–24 pt）
- 图片、数据、引用都标了来源
- 动画与切换只保留必要的
- 长内容移入附录而不是硬塞

### 讲之前

- 每页 Speaker Notes 写了结论、证据、过渡三行
- 完整计时讲了一遍，留 20% 余量
- 看过一次录制，删掉重复词
- 测试投影、声音、翻页器、屏幕共享
- 准备 PDF 备份
- 线上会议提前 5 分钟进入并测试麦克风

### 用 Copilot 生成后

- 事实与数据已逐条核对
- 已套用 LUT 官方模板
- 架构图/示意图能自己讲清
- 删除与主题无关的页
- 按课程要求写了 AI 使用声明
