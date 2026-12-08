---
id: 30332/office-ai
course_id: "30332"
slug: office-ai
chapter: 第 1 章 学习工具与办公软件
order: 2
archetype: stem
quality: handcrafted
title: 第 2 讲 · 办公软件与 AI（Word、Excel、Copilot）
subtitle: 'Office Software and AI: Word, Excel and M365 Copilot'
tldr: 掌握 Word 样式模板与四级权限控制、Excel 规范表与透视图表，以及 M365 Copilot 与 Agent 的外部协同边界。
prerequisites:
  - 已激活 LUT Microsoft 365 学生许可与 OneDrive 同步环境
  - 掌握第 1 讲中 OneDrive 文件分层存储与官方邮箱沟通原则
outcomes:
  - 利用 Word 样式、引用工具、分节符与官方论文模板撰写结构严谨且格式统一的长文档，并规范导出 PDF
  - 精准区分 Can edit、Review、View 与 Can’t download 四级文档权限，避免多人协作版本覆写事故
  - 构建“一行一记录、一列一字段”的 Excel 规范表，完成基础函数汇总、透视表（PivotTable）分析与图表美化
  - 阐明 M365 Copilot 独立于 Word/Excel 外部协同的架构边界，设计四段式提示词并创建可复用的 Copilot Agent
exam_points:
  - tier: must
    title: Word 四级文档共享权限与 PDF 标准导出路径
    detail: 共享权限分为 `Can edit`（共同撰写）、`Review`（仅批注修订不改原文）、`View`（只读看进度）与 `Can’t download`（禁止下载）；标准导出路径为 `File → Export → Download as PDF`（弹出 `Your document is ready` 后下载），避免图片化丢失目录结构。
  - tier: must
    title: M365 Copilot 架构边界：并肩协同而非内嵌编辑
    detail: LUT 学生免费版 **M365 Copilot** 以网页端和移动端独立应用形式运行，**并不直接内嵌在桌面版或网页版 Word/Excel 内部**；需要通过 `+` 号上传本地或 OneDrive 文件，并将经人工核验的结果手动回填至 Office 文档。
  - tier: warn
    title: Excel 非规范表（合并单元格/文本带单位）导致透视与图表失败
    detail: 若表格第一行非唯一字段表头、使用合并单元格或把单位写进数值单元格（如 `"25 °C"`），透视表与求和/均值公式会直接失效或退化为计数。数据区必须保持纯数值与一维结构。
  - tier: warn
    title: 向教师共享草稿时误开可编辑权限或使用文件附件多版本流转
    detail: 发邮件附带 `.docx` 文件会产生多个失控副本；正确做法是发 **OneDrive 共享链接**，交由教师评审时仅给 `Review` 或 `View` 权限，保留主作者的修订控制权。
  - tier: must
    title: Copilot Agent 核心机制：固化角色、目标与规则
    detail: Copilot Agent 用于将重复性任务（如每周格式审查、学习计划更新）固化为可重用智能体，记住固定角色、目标与输出规范，避免每次对话重新输入冗长背景提示。
practice:
  - id: q1
    prompt: 请对比 Word 文档共享的四种权限（Can edit、Review、View、Can’t download），并分别为每种权限匹配一个大学课程学习中的真实使用场景。
    hint: 从“能否直接修改正文”“能否批注建议”“能否离线保存副本”三个维度拆解权限边界。
    answer: Can edit（可直接修改正文与排版）用于课程小组多名成员共同分工撰写同一份项目报告；Review（仅能通过批注与修订模式提出修改意见，不能直接改动定稿文本）用于请指导教师或同伴审阅论文第 2–3 章草稿；View（仅浏览，无修改与批注权）用于向教师展示阶段性进度或供其他组参考；Can’t download（在线可见但禁止下载本地副本）用于共享含访谈原始录音文本、未公开实验数据或个人隐私信息的受保护资料。
  - id: q2
    prompt: 将一份 30 页的 Word 课程论文通过 File → Export → Download as PDF 导出交付前，必须执行哪四项核查以防止排版崩坏或学术扣分？
    hint: 关注自动编号目录、交叉引用、字体兼容性以及最终页面物理渲染结果。
    answer: （1）全选文档按 `F9` 或右键更新**自动目录（TOC）与页码**，确认标题与页码严格一致；（2）检查所有**图表编号（Figure/Table）与正文交叉引用**是否连续，无 `Error! Reference source not found` 断链；（3）确认使用了官方模板规定字体且导出后未被系统默认字体替换导致换行跑版；（4）逐页预览生成的 PDF，核查图片清晰度、表格跨页断行以及是否意外留出空白页。
  - id: q3
    prompt: 现有一张包含“实验组别 / 样本编号 / 反应温度 / 产率(%)”的四列实验记录表，某同学在产率列填入了“82.5%”但部分行写了“约 80%”并合并了相同组别的单元格。指出问题并写出利用透视表计算各组平均产率及绘制对比图的完整步骤。
    hint: 先依据规范表原则清洗文本混杂与合并单元格，再按“Insert → PivotTable → 行/值区域 → 图表选型”作答。
    answer: 存在问题——混合文本 `"约 80%"` 使单元格退化为文本型，无法求平均值；合并单元格会破坏行记录完整性导致透视表识别出错。**修正与分析步骤**：（1）取消所有合并单元格并补齐每行组别名称，将产率列统一清洗为纯数值（如 `0.825` 或 `82.5`）；（2）选中整张连续数据表（含首行表头），点击 `Insert → PivotTable`；（3）将“实验组别”拖入 **Rows（行）**区域，将“产率”拖入 **Values（值）**区域并将汇总方式由默认 Sum 改为 **Average（平均值）**；（4）基于透视结果选择**柱状图（Bar/Column chart）**对比各组均值差异（切忌选用仅适合整体占比的饼图），右键 `Format` 补充坐标轴单位与标题。
  - id: q4
    prompt: 针对“M365 Copilot 与 Word/Excel 并肩工作但不在其内部”这一架构特点，说明它能完成哪三类任务、不能替代哪三类工作，并给出将 Copilot 产出安全融入报告的操作路径。
    hint: 回忆 Copilot 的网页/手机应用定位、`+` 号文件读取功能，以及人工事实核查与格式重排版要求。
    answer: 能做的三类任务包括总结上传的长篇文献或报告、按指定视角改写/梳理大纲与清单、通过 `+` 号读取本地或 OneDrive 文档进行结构对比与要点提炼。**不能替代的工作**：无法直接在桌面/网页 Word 内部自动修改正文排版、无法保证生成数据或参考文献的事实真实性、不能替代作者本人的实验推导与学术责任声明。**安全融入路径**：在 Copilot 获取骨架或校对意见后，先经人工逐条核对事实与引文，再以**纯文本粘贴**回 Word 并手动套用正文/标题样式（或下载生成的表格骨架放入同一 OneDrive 课程文件夹），最后在文末补充 AI 使用声明。
  - id: q5
    prompt: 设计一个专门用于“每周检查课程报告规范性”的 Copilot Agent，写出其角色定位（Role）、核心目标（Goal）以及至少三条可执行的约束规则（Rules）。
    hint: 参考角色+目标+禁止改写原文+结构化输出+不确定性标记的智能体配置范式。
    answer: 角色（Role）设为 `"You are an academic formatting and compliance checker for LUT engineering course reports."`；**目标（Goal）**设为 `"Identify structural, citation, and figure-numbering inconsistencies against the official LUT report template without altering the author's meaning."`；**三条约束规则**：（1）只指出问题条目、所在章节位置与修改建议，严禁擅自整段重写正文；（2）固定按“标题层级 / 图表编号与单位 / 文内与文末引用对应 / 页边距与分页”四类表格化输出报告；（3）凡涉及具体学术数据真伪或课程特殊豁免条款，必须标注 `[Needs human verification against Moodle syllabus]`，禁止自行编造结论。
glossary:
  - en: Microsoft 365
    zh: 微软 365 套件
    note: LUT 为全校学生提供正版许可的云端协同办公生态，涵盖 Word、Excel、OneDrive 与 Copilot。
  - en: Style
    zh: 文档样式
    note: 预定义的标题层级与正文格式集合，是驱动自动目录（TOC）与长文档全局排版一致的核心。
  - en: Document Privileges
    zh: 文档共享权限
    note: 控制协作者能力边界的四档设置：可编辑、可审阅、可查看与禁止下载。
  - en: Version History
    zh: 版本历史
    note: OneDrive 自动保留的历史修改快照，用于误删回滚与追踪多人协作修改记录。
  - en: Export as PDF
    zh: 规范导出 PDF
    note: 通过 File → Export → Download as PDF 保留可选文本层与超链接目录的标准交付途径。
  - en: PivotTable
    zh: 数据透视表
    note: Excel 中按行、列与筛选维度对大批量规范表记录进行动态分组汇总（求和、均值、计数）的工具。
  - en: Chart Type
    zh: 图表选型
    note: 依据表达目的选择图形：柱状图看组间比较、折线图看时间趋势、饼图看少量类别占比。
  - en: M365 Copilot
    zh: 微软 Copilot 助手
    note: LUT 账号免费可用的商业数据保护版 AI 聊天工具，以独立网页/应用形式与 Office 并肩协同。
  - en: Copilot Agent
    zh: Copilot 智能体
    note: 固化了特定角色、工作目标、参考文件与输出约束的可复用专属 AI 助手。
  - en: Context Upload (+)
    zh: 上下文文件挂载
    note: 在 Copilot 对话框通过“+”号直接挂载本地或 OneDrive 文档，令回答紧扣具体作业背景。
sources:
  - file: Lecture 2 Office software and AI.pdf
    pages: p3–p11
    note: Microsoft 365 套件生态、Word 模板与四级权限、PDF 导出、Excel 透视表与图表四步、Copilot 协同边界及 Agent 创建
---

## 1. Microsoft 365 安全生态与 Word 长文档架构

LUT 为所有注册学生提供正版 **Microsoft 365** 套件，包含 Word、Excel、PowerPoint、OneDrive、Teams 与免费版 Copilot AI，跨桌面客户端、浏览器与移动端统一运行。这套体系最易被忽视的两个底层特性是**自动同步（Auto-save via OneDrive）**与**经校方安全认证的受控环境**：前者保证写作过程实时留痕并生成可回溯的版本历史，后者则确保课程作业与研究数据始终留在学校批准的数据边界内。

在理工科课程中，**Word** 承担实验报告、课程论文与毕业论文的正式排版交付职责。写好 10 页以上的长文档不靠逐行手工调字号，而是靠三套结构机制维持全局秩序：

1. **样式驱动层级（Styles）**：全部章节标题必须套用 `Heading 1 / 2 / 3` 等内置样式，而非手动选中文字加粗放大。唯有如此，自动目录（TOC）、PDF 书签导航以及标题编号才能在增删章节时一键联动更新。
2. **官方论文模板复用**：在 eLUT 搜索并下载最新的 **LUT 官方学位论文 Word 模板**，仅作微调即可直接用于普通课程报告。官方模板已预设好符合校方规范的页边距、行距、封面格式、字体族与参考文献样式，省去大量从零调试时间。
3. **分节符与内置引用工具**：通过分节符（Section Breaks）将封面、摘要目录与正文隔离，确保页码从正文第 1 页重新起算；借助 Word 内置的 **Citations & Bibliography（引用与文献工具）**录入来源字段，实现正文标记与文末文献列表自动同步与顺序重排（注意：工具仅负责格式对齐，作者仍须自行核实文献元数据的真实性）。

<details class="deep-dive" markdown="1">
<summary>深水解析：为什么长文档协作必须告别“final_v2.docx”附件流转？</summary>

将 `.docx` 文档作为邮件附件同时发给五位组员，会瞬间分裂出五份彼此孤立的本地副本，合并修改极易丢失段落或覆盖他人公式。依托 **OneDrive 唯一真源链接** 协同写作时，所有人指向同一份云端文件：Word 会记录每位作者的修改时间戳并自动留存 **Version History（版本历史）**。当出现排版崩坏或两人同时改写同一段导致的冲突时，主作者只需打开版本历史对比差异并逐条接受/拒绝修订即可安全回滚，完全无需保留满桌面的 `v1`、`v2_final`、`v3_really_final` 文件。

</details>

## 2. 文档共享权限模型与 PDF 规范导出

当课程报告需要跨组员合写或提交教师审阅时，精准配置 **Document Privileges（文档共享权限）**是防止内容被误删或未授权传播的第一道防线。在 Word 右上角发起共享、输入对方邮箱或生成链接时，必须在四种权限间做出清晰区隔：

| 权限级别 | 接收方操作权限 | 适用协作阶段与对象 | 错误授权风险 |
|---|---|---|---|
| **Can edit（可编辑）** | 直接修改正文、排版与图表 | 仅限小组成员共同起草与合写阶段 | 发给教师或外人可能导致定稿被意外改动 |
| **Review（可审阅）** | 仅限插入批注（Comments）与修订建议 | 发给导师、助教或同伴执行同行评议 | 接收方常误以为可自由改写原文，需在附言说明 |
| **View（可查看）** | 仅可在线阅读，无编辑与批注权限 | 向教师汇报当前进度、跨组展示参考范例 | 无法在文档内直接留下修改标注 |
| **Can’t download（不可下载）** | 仅可在网页浏览，禁用本地下载与另存 | 包含访谈原稿、个人隐私或未公开数据 | 若未关闭下载，敏感原始资料可能脱离受控域 |

完成定稿并收敛权限后，多数 Moodle 课程要求以 **PDF** 格式提交，以锁定跨操作系统与跨设备的渲染版面。Word 网页版与桌面端的标准导出流程为：打开 **`File` 菜单 → 选择 `Export` → 点击 `Download as PDF` → 在弹出 `Your document is ready` 对话框后点击下载**。在点击上传 Moodle 前，务必核查导出后的 PDF：自动目录页码是否已更新、图表编号是否连续无断链、字体是否被替换导致表格错行，以及正文末尾是否存在多余空白页。

## 3. Excel 规范表、函数计算与透视表可视化

**Excel** 是课程实验数据分析、预算管理与统计建模的主力工具，涵盖公式计算、**透视表（PivotTables）**与可视化图表三大核心环节。所有自动化分析能否顺利运行，取决于原始数据表是否严格遵守**“规范表（Tidy Table）”三原则**：第一行为唯一字段名表头、每行对应一条独立观测记录、每列保持单一纯数据类型（严禁出现合并单元格，严禁把 `"°C"` 或 `"约"` 等文字单位直接混入数值单元格中）。

在规范表基础上，高频计算与分析可按两步展开：

- **基础公式核验**：利用单元格区域引用编写 `SUM`（求和）、`AVERAGE`（均值）与 `COUNTIF`（条件计数，如统计某阈值以下样本数）公式，严禁将手工计算出的硬数字写死在单元格内，并用一两组手算结果抽查引用区域是否错位。
- **透视表四步分组汇总**：选中整张规范表 → 点击 `Insert → PivotTable` → 在右侧字段面板中，将分类字段拖入 **Rows（行）**或 **Columns（列）**，将待统计数值字段拖入 **Values（值）**（注意默认常为求和，需按需切换为 Average 或 Count），必要时拖入 **Filters（筛选）**切片。若发现透视结果行数与原表接近，通常说明把唯一编号误放进了行区；若数值列只能计数，说明源数据混入了文本字符。

构建可视化图表遵循明确的四步操作：**选中规范数据或透视表汇总区 → `Insert` 选项卡选择匹配图表类型 → 生成图形 → 右键单击图表选择 `Format` 调整标题、坐标轴单位与数据标签**。选型应严格服务于论证意图：**比较组间高低用柱状图（Bar/Column），展示时间或连续变化趋势用折线图（Line），表达少量类别占总体比例时才使用饼图（Pie）**。

## 4. M365 Copilot 协同边界与定制化 Agent

使用 LUT 学生账号即可免费登录带商业数据保护的 **M365 Copilot**，它能协助总结长篇文献、改写段落清晰度、头脑风暴大纲、生成学习检查清单并准备专业邮件。但高效运用 Copilot 的前提是认清其物理与逻辑边界：

- **独立运行、并肩协同**：M365 Copilot 通过浏览器网页端与手机应用提供服务，**并不直接内嵌在学生版 Word 或 Excel 编辑器内部**，不存在“在 Word 里点一下就自动重排全篇论文”的魔法开关。
- **使用 `+` 号精准挂载上下文**：在 AI Chat 对话框点击 **`+`** 号，可直接从本地电脑或 **OneDrive** 云盘上传课程要求、草稿或表格，让模型基于真实文档回答而非凭空发挥。

### 4.1 定制可复用的 Copilot Agent

当同一类辅助任务每周重复出现（例如按固定评分标准审查实验报告格式、定期更新考试倒计时学习计划）时，应将其固化为 **Copilot Agent（智能体）**。创建流程分为四步：进入 Copilot 选择新建 Agent 或浏览官方现成 Agent 模板学习结构 → 用自然语言描述该助手的身份与目标 → 在配置页细化**角色、目标、输入要求与禁止越界条款** → 遇到卡顿时直接向 Copilot 追问下一步配置建议。一旦成型，后续每次使用只需上传最新草稿并输入简短触发词（如 `"Check draft v3"`），即可获得结构一致的高质量反馈。

<details class="deep-dive" markdown="1">
<summary>深水解析：M365 Copilot 的数据合规边界与三段式安全引入策略</summary>

尽管使用 LUT 账号登录网页版 M365 Copilot 享有商业数据保护（输入内容不会用于外部公开大模型训练），仍必须遵守 GDPR 与学校隐私红线：**绝对禁止将他人个人数据（同学姓名学号、未脱敏的受试者问卷信息、成绩单或身份证件）粘贴进任何 AI 对话框**。

将 Copilot 产出回填至 Word/Excel 报告时，建议依据内容风险采取三条差异化路径：（1）**结构骨架下载**：让 AI 生成表格框架或计划清单后导出保存至 OneDrive 课程文件夹，确保全组只保留一个真源；（2）**纯文本粘贴重排版**：复制短句建议后必须以“仅保留文本”粘贴进 Word 并重新套用正文样式，防止破坏官方模板字体；（3）**关键结论手工转录**：对于实验结论与论证主干，坚持人工读透后亲手重写一遍并核对原始数据——凡是无法在口头答辩中脱稿讲清的段落，一律不得留在提交稿中，且须按课程要求补充 AI 使用声明。

</details>

## 5. 五阶段课程报告流水线与实战演练

将 Word、Excel 与 Copilot 串成完整的工作流水线，可使长篇课程报告的产出效率与质量稳定性倍增。

<figure class="diagram">
<svg viewBox="0 0 680 210" width="100%" role="img" aria-label="Word、Excel 与 M365 Copilot 协同完成课程报告的五阶段流水线">
  <rect x="8" y="8" width="664" height="194" rx="10" fill="var(--surface)" stroke="var(--line)"/>
  <text x="24" y="34" font-size="13" font-weight="700" fill="var(--ink)">课程报告五阶段协同流水线（Copilot 外部并肩辅助，Word/Excel 内部精修交付）</text>
  <rect x="24" y="54" width="112" height="72" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="80" y="76" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">1. 数据清洗</text>
  <text x="80" y="96" font-size="11" text-anchor="middle" fill="var(--ink)">Excel 规范表</text>
  <text x="80" y="114" font-size="10" text-anchor="middle" fill="var(--muted)">透视汇总 + 制图</text>
  <line x1="136" y1="90" x2="152" y2="90" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="152" y="54" width="112" height="72" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="208" y="76" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">2. 提纲起草</text>
  <text x="208" y="96" font-size="11" text-anchor="middle" fill="var(--ink)">Word 官方模板</text>
  <text x="208" y="114" font-size="10" text-anchor="middle" fill="var(--muted)">Heading 样式结构</text>
  <line x1="264" y1="90" x2="280" y2="90" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="280" y="54" width="118" height="72" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="339" y="76" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">3. 排版与引用</text>
  <text x="339" y="96" font-size="11" text-anchor="middle" fill="var(--ink)">引用工具 + 图注</text>
  <text x="339" y="114" font-size="10" text-anchor="middle" fill="var(--muted)">嵌入 Excel 图表</text>
  <line x1="398" y1="90" x2="414" y2="90" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="414" y="54" width="112" height="72" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="470" y="76" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">4. 权限审阅</text>
  <text x="470" y="96" font-size="11" text-anchor="middle" fill="var(--ink)">OneDrive 共享</text>
  <text x="470" y="114" font-size="10" text-anchor="middle" fill="var(--muted)">Review 批注修订</text>
  <line x1="526" y1="90" x2="542" y2="90" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="542" y="54" width="114" height="72" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="599" y="76" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">5. 定稿交付</text>
  <text x="599" y="96" font-size="11" text-anchor="middle" fill="var(--ink)">Export as PDF</text>
  <text x="599" y="114" font-size="10" text-anchor="middle" fill="var(--muted)">Moodle 最终提交</text>
  <rect x="24" y="144" width="632" height="40" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="340" y="162" font-size="11" font-weight="700" text-anchor="middle" fill="var(--warn)">外部协同层：M365 Copilot / Agent（网页与手机端，经 + 号读入 OneDrive 文档）</text>
  <text x="340" y="177" font-size="10" text-anchor="middle" fill="var(--muted)">提供逻辑诊脉与大纲建议 → 人工核实事实与格式后回填 Word + 附 AI 声明</text>
</svg>
<figcaption>图 2：利用 Word、Excel 与 M365 Copilot 分工推进长篇课程报告的标准工程流水线</figcaption>
</figure>

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 用 Excel 清洗实验数据并输出透视对比图</div>

1. **构建规范表**：新建两列（`Group`、`Yield_Pct`），取消任何合并单元格；将所有含文本后缀的记录（如 `"82.5%"` 或 `"~80%"`）拆分为纯数值列，表头不留空行。
2. **生成透视汇总**：选中整张表（含表头），点击 `Insert → PivotTable`；将 `Group` 拖入 **Rows**，将 `Yield_Pct` 拖入 **Values** 并把聚合方式由 `Sum` 改设为 `Average`，即时得出各组准确均值。
3. **绘制并美化图表**：点击透视表任意单元格，选择 `Insert → Clustered Column（簇状柱形图）`；右键图表选择 `Format`，补齐带单位的纵轴标题（`Mean Yield (%)`）与清晰图表标题，再以增强元文件或高清图片形式粘贴回 Word 并编入 `Figure 1`。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 设计兼具结构与安全边界的四段式 Copilot 学习助手提示词</div>

某同学准备在 12 天后参加考试，希望借助 M365 Copilot 制定复习计划并生成每周提醒代理。按“角色 + 任务 + 上下文 + 输出格式”四段式编写初始指令：

- **角色与约束**：`You are a strict study planner for LUT course CT30A1000. Do not invent course deadlines.`
- **上下文挂载**：通过 `+` 号上传课程大纲清单，并声明时间预算（工作日 90 分钟、周末 3 小时）。
- **明确任务**：`Build a 12-day active recall plan covering all 6 lectures, plus a fallback plan if I miss 2 days.`
- **结构化格式**：`Output a Markdown table with columns: Day / Topics / Active Recall Task / Verification Metric.`

拿到计划表后，回到 Moodle 核对真实考试时间与章节范围，随后将该配置保存为专属 **Copilot Agent**，此后每次只需输入 `"Update my plan for Day 5"` 即可快速重排进度。

</div>

### 报告交付前核验清单

- [ ] 文档已采用 **LUT 官方模板**或规范的 `Heading 1/2/3` 样式，目录与交叉引用已右键刷新
- [ ] 已使用 **OneDrive 共享链接**（而非附件副本）开展协作，且向教师分享时已将权限收敛为 `Review` 或 `View`
- [ ] Excel 源数据表无合并单元格与文本混杂数值，所有图表均含坐标轴名称与物理单位
- [ ] 经由 `File → Export → Download as PDF` 导出最终提交件，并逐页确认无断链与空白页
- [ ] 所有来自 M365 Copilot 的辅助内容均已完成人工核实，并按课程要求写入 **Declaration of AI usage**