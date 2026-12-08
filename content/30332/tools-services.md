---
id: 30332/tools-services
course_id: "30332"
slug: tools-services
chapter: 第 1 章 学习工具与办公软件
order: 1
archetype: stem
quality: handcrafted
title: 第 1 讲 · 学习工具与服务
subtitle: Tools and Services for Studying
tldr: 厘清 eLUT、LUT 邮箱/2FA、OneDrive、Teams、Zoom、Moodle、TimeEdit、Primo 与 LUTPub 四大核心闭环。
prerequisites:
  - 已激活 LUT 学生账号（LUT ID）与校园邮箱
  - 已完成手机端 DuoMobile 应用安装准备
outcomes:
  - 准确区分查教室（TimeEdit）、交作业（Moodle）、检索论文（Primo/LUTPub）、团队协作（Teams）与云存储（OneDrive）的系统边界
  - 使用 firstname.surname@student.lut.fi 与 DuoMobile 完成两步验证登录并遵守官方通信保密规定
  - 在 Teams 中搭建课程频道、配置 OneDrive 精细权限并发起带明确议程的小组会议
  - 遵循 Zoom 线上课堂与分组讨论室（breakout room）礼仪规范，完成会前设备自检
  - 结合 Primo 与 LUTPub 获取被外部平台设为付费墙的期刊论文与本校学位论文全文
exam_points:
  - tier: must
    title: 核心系统职责映射（教室→TimeEdit、提交→Moodle、论文→Primo/LUTPub）
    detail: 课程时间与**教室地点仅在 TimeEdit** 公布且开课后仍可能动态调整；**所有课程作业与考核提交必须在 Moodle 完成**（除非教师另有明确邮件指示）；期刊与图书检索用 **Primo**（先登录），本校学位论文与课题灵感检索用 **LUTPub**。
  - tier: must
    title: LUT 官方邮箱唯一通信原则与 DuoMobile 两步验证
    detail: 学生邮箱固定格式为 `firstname.surname@student.lut.fi`，经 Outlook 网页版登录并配合 **DuoMobile** 完成 2FA 验证。教师与教职工**只回复来自 LUT 邮箱的邮件**，且严禁将校内邮件自动转发至私人邮箱，以防数据泄露与上下文丢失。
  - tier: warn
    title: 误在 Moodle 或静态日历寻找教室，或用私人邮件提交作业
    detail: Calendar 仅作个人日程提醒与副本，不能替代 TimeEdit 作为教室真源；用个人邮箱联系教师或直接邮件发送作业均违反课程规则，可能导致消息无回复或作业未计入成绩。
  - tier: warn
    title: Zoom 参会免账号机制与桌面客户端功能边界
    detail: 加入教师发起的 Zoom 讲座**无需注册 Zoom 账号**（凭链接、Meeting ID 与密码即可进入），但浏览器端可能缺失分组讨论室（breakout room）或标注（annotation）功能，正式课堂应优先使用桌面客户端。
  - tier: must
    title: 校方强制使用统一批准工具链的四大底层理由
    detail: 围绕统一协作流畅度、官方技术支持可达性、**学生数据隐私与信息安全标准**，以及**学校已统一采购有效许可证（零个人额外付费）**四项工程与合规考量，禁止将学习材料迁移至未经批准的个人第三方工具。
practice:
  - id: q1
    prompt: 请分别指出“查询本周教室变更、提交实验报告 PDF、查找一篇付费期刊全文、召开 4 人小组周会、存储 10 GB 实验原始数据”各自唯一对应的 LUT 官方系统，并说明选择依据。
    hint: 区分“排课与地点真源”“正式提交入口”“馆藏检索”“Teams 频道协作”与“5 TB 云盘”五种职能。
    answer: 查教室变更 → **TimeEdit**（教室地点仅在此发布并自动更新）；交实验报告 → **Moodle**（所有正式提交必须在 Moodle 完成）；查付费期刊 → **Primo**（右上角登录后可解锁学校已订阅数据库全文）；开小组周会 → **Teams**（支持课程频道、会议纪要与 M365 协同）；存 10 GB 实验数据 → **OneDrive**（提供免费且安全的 5 TB 存储并与 M365 集成）。
  - id: q2
    prompt: 简述 LUT 邮箱两步验证（2FA）的完整登录步骤，并从隐私与工单处理两个维度解释为什么严禁将学校邮件转发至私人邮箱。
    hint: 结合 Outlook 网页版入口、DuoMobile 认证以及数据控制边界与教师回复政策回答。
    answer: 登录步骤：打开 LUT Outlook 网页版，输入 `firstname.surname@student.lut.fi` 及密码，随后在手机端 **DuoMobile** 应用批准推送验证即可进入。严禁转发的原因：（1）**隐私与数据保护**：学校邮件可能包含学籍信息、成绩与课程内部通知，转发会使数据脱离校方安全边界；（2）**官方回复机制**：教师只回复 LUT 官方邮箱来信，从私人邮箱回复极易丢失原始线索、附件权限甚至直接被拒收。
  - id: q3
    prompt: 为一场 30 分钟的小组课程项目会议设计一份 Teams 会议议程（至少包含 4 个时间段），要求每项都明确写出需要做出的决定或交付物。
    hint: 参考议程“决策导向”原则：用具体时间块搭配“决定/交付物”动词短语，避免空泛主题词。
    answer: 0–5 分钟：核对上周行动项完成状态（交付物：更新任务完成勾选状态）；5–15 分钟：敲定实验报告第 2–3 节分工与页数分配（决定：明确各成员负责章节与草稿截止时间）；15–25 分钟：解决数据图表单位不统一问题（决定：统一采用 SI 单位并指定一人在 OneDrive 校对母表）；25–30 分钟：确定下次会议时间、议程负责人及待上传 Teams 频道的会议纪要（交付物：置顶会议结论）。
  - id: q4
    prompt: 在一次 Zoom 线上专题课中，你需要先在分组讨论室（breakout room）与同学共创，回到主会场后向教师提问并指出共享屏幕中的一处错误。请按时间顺序列出应使用的功能与礼仪动作。
    hint: 区分进入客户端方式、分组室音视频开启要求、主会场举手（Raise hand）顺序与标注（annotation）礼仪。
    answer: （1）提前 5 分钟用 **Zoom 桌面客户端**（避免浏览器端功能缺失）通过链接或 ID+密码入会并测试耳机麦克风；（2）在分组讨论室内开启摄像头与麦克风积极参与；（3）返回主会场后立即将麦克风设为静音；（4）使用 **Raise hand** 举手排队，待教师点名后再开麦提问；（5）获准后使用 **annotation（标注）**功能精准圈出共享屏幕位置，讨论结束后在聊天区仅保留与课题直接相关的补充链接。
  - id: q5
    prompt: 某同学在 Google Scholar 发现一篇高度相关的期刊论文但页面提示需付费 $39.95；同时他还想了解往届 LUT 学长针对同一课题写过哪些硕士论文。请给出完整的双系统检索路径。
    hint: 记住 Google Scholar 付费墙在 Primo 中的破解方式，以及 LUTPub 专门收录本校学位论文的特性。
    answer: （1）记录该期刊论文的完整**标题**与 **DOI / 出版物编号**；（2）打开图书馆检索 **Primo** 并务必先在**右上角登录 LUT 账号**，随后用标题或 DOI 检索，通过“在线访问”入口下载校方已购买的免费电子全文；（3）打开 **LUTPub**，输入课题英文关键词检索近三年硕士论文与研究数据集，查看论文目录结构、参考文献与指导教师信息，从而顺藤锁定校内潜在导师与相关课题组。
glossary:
  - en: eLUT
    zh: LUT 学生信息门户
    note: 汇总校内新闻、政策通知、搜索引擎、Quick links 与 Student IT Guide 的统一门户入口。
  - en: Student IT Guide
    zh: 学生 IT 指南
    note: 位于 eLUT 主菜单下的官方操作说明书，系统解答各学习软件与系统的使用方法。
  - en: Two-Factor Authentication (2FA)
    zh: 两步验证
    note: 使用 LUT 邮箱密码后须经 DuoMobile 手机验证确认身份的安全登录机制。
  - en: OneDrive
    zh: 微软云盘
    note: LUT 为学生提供免费 5 TB 安全存储空间，支持 M365 实时同步与精细权限共享。
  - en: Teams Channel
    zh: Teams 课程频道
    note: 在团队内按课程或项目划分的工作区，集中沉淀文件、讨论与带议程的会议记录。
  - en: Breakout Room
    zh: 分组讨论室
    note: Zoom 线上课堂中将全班拆分为若干小组独立讨论的临时子会场功能。
  - en: Annotation
    zh: 屏幕标注
    note: 线上会议期间直接在共享屏幕画面上画框、加箭头或标记重点的互动工具。
  - en: Moodle
    zh: 在线学习平台
    note: 课程讲义下载、测验、讨论区及所有正式作业提交的唯一指定环境。
  - en: TimeEdit
    zh: 官方排课系统
    note: 实时同步课程时间、考场与教室编号的唯一权威来源，支持日历订阅。
  - en: Primo
    zh: 图书馆一站式检索
    note: 登录后可免费检索并下载校方已订阅的期刊文章、电子书及学术数据库资源。
  - en: LUTPub
    zh: LUT 学术出版仓库
    note: 收录本校学士/硕士/博士论文、研究数据集与教学资源的开放仓储平台。
sources:
  - file: Lecture 1 Tools and services for studying.pdf
    pages: p2–p16
    note: 十大官方学习工具与服务定义、安全合规要求、操作边界及检索提示
---

## 1. 门户入口与官方通信规范

CT30A1000 第一讲建立的核心认知不是单一软件按钮，而是**校方数字基础设施的职能分工**。所有学习与教务信息均围绕 **eLUT** 门户展开：首页通过快捷链接（Quick links）直达高频服务，主菜单（Main menu）则收纳全部系统入口；其中的 **Student IT Guide → Study systems** 专门提供系统操作文档。简言之，**eLUT 负责“告知服务在哪与规则为何”，Student IT Guide 负责“手把手教怎么操作”**。

### 1.1 强制使用校方批准工具链的工程与合规依据

校方明确要求学生使用学校统一配置并经审核的软件平台，教师与教职工**仅对经批准的工具提供支持，且只回复通过官方渠道发出的消息**。这并非僵化限制，而是基于四项实际风险与成本考量：

1. **协同零摩擦与跨组一致**：全校使用同一套工具链，可消除跨小组切换应用的学习成本，避免文件格式错乱与版本分裂。
2. **官方支持与可追溯**：学校 IT 部门与教师只熟悉校内授权软件的故障排查流程，个人第三方软件出现崩溃或权限锁死无法获得官方兜底。
3. **数据隐私与安全标准**：经批准的系统通过了校方安全审查与 GDPR 合规评估，防止课堂资料、访谈数据或个人身份信息暴露于未经审计的外部云端。
4. **有效许可证全额覆盖**：Microsoft 365、云存储与学术数据库均由学校统一购买许可，学生无需自费订阅替代工具。

### 1.2 eLUT 检索策略与 LUT 邮箱通信红线

在 eLUT 搜索引擎查找教务或系统规则时，采用**“系统名 + 核心动作”**短语（如 `TimeEdit calendar`、`Sisu enrolment`、`Turnitin thesis`）远比长句自然语言提问精确。若结果指向 Student IT Guide，代表这是通用软件操作指南；若指向具体课程页，则代表课程专属规则——**课程专属规定优先级高于通用指南**。

学生官方通信的唯一通道是 **LUT Outlook 网页版**，邮箱格式固定为 `firstname.surname@student.lut.fi`，登录时必须配合 **DuoMobile** 完成两步验证（2FA）。日常通信必须严守两条红线：

- **禁止用私人邮箱联系教师**：为了保障隐私与身份核验，教师不会回复来自 Gmail、QQ 等私人邮箱的来信；写信时建议在主题标明“课程代码 + 事由”（如 `CT30A1000 — Question about Assignment 2`）。
- **禁止将学校邮件自动转发至私人邮箱**：转发行为会将受保护的校内学术通信与附件导出至校外不可控服务器，同时导致后续回复失去官方邮箱上下文。

<details class="deep-dive" markdown="1">
<summary>深水解析：为什么高校对邮件转发与个人网盘实行严格隔离？</summary>

高校数字环境受欧盟《通用数据保护条例》（GDPR）与校内信息安全政策双重约束。当课程报告、同伴互评记录、成绩单或企业合作项目资料进入 LUT 邮箱与 OneDrive 时，数据驻留在学校受控的租户域（Tenant）内，具备加密传输、访问审计与两步验证保护。一旦学生将其自动转发至个人免费邮箱，或将团队源码/实验数据上传至未经审核的个人网盘，校方即丧失访问控制权与数据擦除能力，若发生数据泄露或账号被盗，将直接触发合规风险与学业评估失效。

</details>

## 2. 日程、存储与实时协作生态

日常时间管理与文件流转主要依托与 LUT 邮箱深度集成的三套工具：**LUT Calendar**、**OneDrive** 与 **Microsoft Teams**。它们共同构成个人备忘与小组协同的底座。

### 2.1 LUT Calendar 与 OneDrive 权限治理

**LUT Calendar** 直接内嵌于 Outlook，支持由邮件一键生成日程、按颜色分类事件（如课程、个人、硬性截止日）、设置多级提醒，并与 Teams 会议无缝同步实现“日程直连入会”。对于全年仅出现一次但后果严重的节点（如期中作业截止、考试报名窗口、12 月春季选课），建议建立全天事件并设置提前两周与提前三天两次提醒。

**OneDrive** 是 LUT 学生保存、同步与分享学习文件的核心平台，向每位学生提供 **5 TB 免费且受校方安全保护的云端存储空间**，并与 Word、Excel、PowerPoint 实时双向同步，自动防止设备损毁导致数据丢失。分享文档前务必主动收敛默认权限，防止版本被误改或数据外泄：

| 共享对象 | 推荐权限级别 | 下载控制建议 | 典型使用场景 |
|---|---|---|---|
| **小组成员** | 可编辑（Can edit） | 允许下载本地备份 | 多人实时合写课程报告、协同更新实验数据表 |
| **课程教师或助教** | 可查看（View）或可审阅（Review） | 视提交要求开放 | 发送阶段性草稿供教师查看进度或批注反馈 |
| **含受试者隐私材料** | 仅可查看（View） | 关闭允许下载（Block download） | 包含访谈原始录音、问卷个人信息的项目共享 |

### 2.2 Teams 频道分层与高效率会议议程

**Microsoft Teams** 属于 Microsoft 365 套件，集成了即时聊天、音视频会议、OneDrive 文件库与共享笔记。为防止小组消息淹没关键文件，团队空间应严格划分**频道（Channel）**与**聊天（Chat）**的边界：项目交付物、阶段决策和共享文档目录固定放在课程专属频道内，临时两三句沟通才使用私聊或群聊。

发起线上或混合小组会议时，切忌只发链接不写议程。标准操作顺序为：在目标频道点击发起 **Teams 会议** → 添加全体参会成员 → 在会议描述中逐条写明**议程（Agenda）**（每条议程必须对应一个待做决定或待审交付物）→ 提前附上参考文档链接 → 会前 10 分钟自检麦克风与屏幕共享。

## 3. 线上课堂、教学平台与权威课表

除 Microsoft 365 内部协作生态外，LUT 教学运行由 **Zoom**（线上实时课堂）、**Moodle**（学习与交付中心）与 **TimeEdit**（课表真源）三大系统支撑。新手最常踩的坑在于混淆这三者与个人日历的信息权威性。

| 核心系统 | 唯一职责定位 | 必须使用的操作规范 | 常见高频误区 |
|---|---|---|---|
| **Zoom** | 教师侧线上互动讲座与小组讨论 | 优先安装**桌面客户端**；加入无需个人注册账号，凭教师所给链接与 ID/密码进入 | 使用网页版入会，导致缺失分组讨论室（breakout room）或屏幕标注功能 |
| **Moodle** | 全部课程资料获取、测验与作业提交环境 | **所有课程作业与成绩活动必须在 Moodle 提交**，除非教师明确书面要求邮件 | 擅自把 PDF 作业通过邮件发给教师，造成系统内显示“未提交” |
| **TimeEdit** | 学校官方排课与教室预约系统 | **上课地点（教室编号）仅在此系统公布**；支持订阅动态日历至 Outlook | 仅在 Moodle 页面或学期初静态截图中查教室，开课后教室变动却不知情 |

在 **Zoom** 线上课堂与小组会议中，遵守统一的互动礼仪能大幅降低沟通摩擦：进会前先测试耳机与麦克风，**默认保持麦克风静音**；参与问答或进入 **breakout room（分组讨论室）** 时应开启摄像头与麦克风展现投入度；在主会场准备发言前须点击 **Raise hand（举手）**等待教师点名；需要指出共享屏幕特定区域时善用 **annotation（标注）**工具；聊天区（Chat）仅用于发布与课堂主题直接相关的提问或资料链接。

<figure class="diagram">
<svg viewBox="0 0 680 230" width="100%" role="img" aria-label="LUT十大官方工具在四大高频学习闭环中的协同关系图">
  <rect x="8" y="8" width="664" height="214" rx="10" fill="var(--surface)" stroke="var(--line)"/>
  <text x="24" y="34" font-size="13" font-weight="700" fill="var(--ink)">LUT 学习工具四大高频协同闭环（以 eLUT 与 Student IT Guide 为总索引）</text>
  <rect x="24" y="52" width="146" height="152" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="97" y="74" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">闭环 A · 每日上课</text>
  <rect x="36" y="86" width="122" height="28" rx="5" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="97" y="104" font-size="11" font-weight="600" text-anchor="middle" fill="var(--ink)">TimeEdit 查教室</text>
  <text x="97" y="128" font-size="11" text-anchor="middle" fill="var(--muted)">↓ 日历订阅同步</text>
  <rect x="36" y="136" width="122" height="26" rx="5" fill="var(--surface)" stroke="var(--line)"/>
  <text x="97" y="153" font-size="11" text-anchor="middle" fill="var(--ink)">LUT Calendar / Zoom</text>
  <text x="97" y="186" font-size="10" text-anchor="middle" fill="var(--muted)">地点唯一真源：TimeEdit</text>
  <rect x="184" y="52" width="146" height="152" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="257" y="74" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">闭环 B · 作业交付</text>
  <rect x="196" y="86" width="122" height="28" rx="5" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="257" y="104" font-size="11" font-weight="600" text-anchor="middle" fill="var(--ink)">OneDrive 云端撰写</text>
  <text x="257" y="128" font-size="11" text-anchor="middle" fill="var(--muted)">↓ 导出正本</text>
  <rect x="196" y="136" width="122" height="26" rx="5" fill="var(--surface)" stroke="var(--line)"/>
  <text x="257" y="153" font-size="11" text-anchor="middle" fill="var(--ink)">Moodle 正式提交</text>
  <text x="257" y="186" font-size="10" text-anchor="middle" fill="var(--muted)">答疑仅用 LUT 邮箱+2FA</text>
  <rect x="344" y="52" width="146" height="152" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="417" y="74" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">闭环 C · 小组协作</text>
  <rect x="356" y="86" width="122" height="28" rx="5" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="417" y="104" font-size="11" font-weight="600" text-anchor="middle" fill="var(--ink)">Teams 频道 + 议程</text>
  <text x="417" y="128" font-size="11" text-anchor="middle" fill="var(--muted)">↓ 文件权限管控</text>
  <rect x="356" y="136" width="122" height="26" rx="5" fill="var(--surface)" stroke="var(--line)"/>
  <text x="417" y="153" font-size="11" text-anchor="middle" fill="var(--ink)">OneDrive 共享目录</text>
  <text x="417" y="186" font-size="10" text-anchor="middle" fill="var(--muted)">会话与文档同区沉淀</text>
  <rect x="504" y="52" width="152" height="152" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="580" y="74" font-size="12" font-weight="700" text-anchor="middle" fill="var(--warn)">闭环 D · 文献检索</text>
  <rect x="516" y="86" width="128" height="28" rx="5" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="580" y="104" font-size="11" font-weight="600" text-anchor="middle" fill="var(--ink)">Primo 登录后检索</text>
  <text x="580" y="128" font-size="11" text-anchor="middle" fill="var(--muted)">↓ 本校论文与选题</text>
  <rect x="516" y="136" width="128" height="26" rx="5" fill="var(--surface)" stroke="var(--line)"/>
  <text x="580" y="153" font-size="11" text-anchor="middle" fill="var(--ink)">LUTPub 学位仓储</text>
  <text x="580" y="186" font-size="10" text-anchor="middle" fill="var(--muted)">破解外部论文付费墙</text>
</svg>
<figcaption>图 1：LUT 核心学习服务分工与四大闭环工作流，避免跨系统误找教室或漏交作业</figcaption>
</figure>

## 4. 学术文献检索双引擎（Primo 与 LUTPub）

写课程论文、项目综述或本科毕业论文时，校内提供了职责互补的双检索平台：**Primo** 与 **LUTPub**。

- **Primo（图书馆一站式检索）**：整合了学校馆藏纸质书、电子书、国际学术期刊文章及专业数据库。操作铁律是**必须先点击页面右上角登录 LUT 账号**，否则系统仅显示公开条目而屏蔽校方已付费的电子全文权限。如果在 Google Scholar 中看到某篇论文标价收费，切勿自费购买——记下论文完整标题或出版物编号（DOI/ISBN），回到已登录的 Primo 中检索往往可以直接免费下载全文。
- **LUTPub（LUT 学术出版仓储）**：专门收录本校学士论文、硕士论文、副博士（Licentiate）论文、博士论文及摘要，同时涵盖研究数据集与教学资源。在学术规划阶段，LUTPub 是**寻找论文选题灵感、摸清本校课题组方向与匹配潜在导师**的高效工具。

<details class="deep-dive" markdown="1">
<summary>深水解析：Primo 三大检索入口策略与 LUTPub 导师定位工作法</summary>

在 **Primo** 检索时应按信息确定度切换入口：**关键词检索**适合探索陌生主题，建议先输入宽泛英文短语（用英文双引号锁定专有名词防止被拆词），查看命中总量后再逐步叠加出版年份与文献类型过滤；**标题检索**与**出版物编号检索（DOI/ISBN/ISSN）**则适合从 Google Scholar 或课程文献清单精准定位唯一全文。若仍提示无电子全文，先检查右上角登录态，再尝试去掉多余年份限制词或转请图书馆员协助馆际互借。

在 **LUTPub** 寻找选题与导师时，推荐“三步顺藤法”：先输入目标领域关键词并限定近三年硕士论文（Master's thesis），阅读 2–3 篇高相关论文的目录结构与实验设计方法以建立工作量直觉；随后查看其致谢与指导教师（Supervisor）栏，即可直接锁定正在活跃指导该方向的本校教职团队。

</details>

## 5. 全平台协同闭环与实战演练

将上述工具串联为可复用的日常工作流，可以彻底消除“找错教室、丢版本、找不到全文”三类低级故障。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 周一早间 10 分钟课程与线上课堂核验闭环</div>

1. **确认时间与物理教室**：打开 **TimeEdit** 核对当日课程块，记下最新时间与教室号（若曾订阅至 **LUT Calendar**，核对日历是否有同步延迟；一切变动以 TimeEdit 为唯一准绳）。
2. **检查当日交付任务**：进入 **Moodle** 对应课程主页，下载本周讲义并确认是否有测验或作业临近截止。
3. **线上课提前 5 分钟自检**：若课程在线上举行，提前 5 分钟从 Moodle 或教师邮件提供的链接启动 **Zoom 桌面客户端**，测试耳机与麦克风，确认默认静音状态以及 **Raise hand** 与聊天面板位置。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 为 4 人课程项目搭建合规的 Teams + OneDrive 协作空间</div>

1. **建立专用工作区**：在 **Teams** 课程团队内创建以项目命名的独立频道（如 `Project-Report`），避免将报告文档散落在私人聊天窗。
2. **规范目录与分级授权**：在频道“文件（Files）”标签（底层自动同步至 **OneDrive**）内按 `01_outline`、`02_drafts`、`03_figures` 建好目录；向组员授予 `Can edit` 权限以便实时共创，向指导教师发送链接时明确切换为 `View` 或 `Review` 权限，含未公开数据时关闭下载权限。
3. **发起决策型会议**：在频道内直接发起 Teams 会议，描述栏写入带时间分配的议程（如前 10 分钟核对数据、中间 15 分钟定结构、最后 5 分钟派发任务），会后将结论记录置顶。

</div>

### 开学第一周系统配置检查清单

- [ ] 用 `firstname.surname@student.lut.fi` 与 **DuoMobile** 跑通 Outlook 网页版登录，确认不在手机或网页设置任何私人邮箱转发规则
- [ ] 在 **TimeEdit** 导出个人课表订阅并导入 **LUT Calendar**，用不同颜色区分课程、个人日程与硬性截止日
- [ ] 在 **OneDrive** 建立按“学年 / 课程代码”分层的文件夹，并检查重要报告的自动保存状态
- [ ] 安装 **Zoom 桌面客户端**并完成一次麦克风、扬声器与屏幕共享演练
- [ ] 在 **Primo** 右上角完成 LUT 身份登录测试，并在 **LUTPub** 检索一篇本专业往届学位论文作为写作参考样本