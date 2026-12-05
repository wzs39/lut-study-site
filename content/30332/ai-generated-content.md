---
id: 30332/ai-generated-content
course_id: '30332'
slug: ai-generated-content
chapter: 第 3 章 AI 生成内容与使用规范
order: 5
archetype: stem
quality: migrated
title: 第 5 讲 · 各类 AI 生成内容（音乐、图像、视频）
subtitle: 'Content Produced by Various AIs: Music, Images and Video'
tldr: 第 2–4 讲用的都是“学校批准的工具”
prerequisites:
- 已掌握「学习工具与 AI」前面章节核心内容
outcomes:
- 列出使用 AI 生成内容时必须遵守的七条责任规则
- 写出包含主体、风格、光线、背景、画幅五要素的图像提示词
- 解释为什么视频生成比图像与音乐更贵、更慢
- 判断某个工具是否允许商用或公开发布，并知道存疑时怎么做
exam_points:
- tier: must
  title: “你对自己发布的内容负责”；七条责任规则；Copilot 能生成图像但不能生成音乐（不支持
  detail: “你对自己发布的内容负责”；七条责任规则；Copilot 能生成图像但不能生成音乐（不支持插件）；图像提示五要素；视频难的三条原因；Runway 25 秒、Luma 8 段草稿、Pika 带水印。
- tier: warn
  title: 易错 1
  detail: 以为 LUT Copilot 什么都能生成。它可以做图像，不能做音乐（无插件），也不在 Word/Excel 内。
- tier: warn
  title: 易错 2
  detail: 直接模仿在世艺术家的风格。课件明确要求避免过度模仿他人风格。
- tier: warn
  title: 易错 3
  detail: 把 AI 图当真实照片发布。课件禁止暗示 AI 内容是真实纪实证据。
- tier: warn
  title: 进阶
  detail: 能用“帧数 × 候选数 × 分辨率”估算一次视频生成的算力成本，并据此选择方案。
practice:
- id: q1
  prompt: 列出使用 AI 生成内容的七条责任规则，并指出哪两条与“公开发布”最相关。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 七条见正文；与公开发布最相关的是“确认工具允许发布生成内容（有些限制商业或公开使用）”与“存疑时注明 AI 工具并说明制作方式”。
- id: q2
  prompt: 为一个“课程项目封面图”写提示词，必须包含主体、风格、光线、背景、画幅五要素。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 示例：“A square illustration of a laptop and a stack of books on a desk, flat vector style, soft daylight from the left, plain light-grey background, square orientation, no text.”
- id: q3
  prompt: 解释为什么 10 秒 AI 视频比 10 张 AI 图像贵得多（至少三点）。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: ①帧数：30 fps × 10 s = 300 帧，需保证运动一致性与插帧；②算力与云计费：GPU 时间、内存、存储；③免费档限制：短片额度或水印；④重试成本：每次候选都要重新生成。
- id: q4
  prompt: LUT 的 M365 Copilot 能生成音乐吗？为什么？替代方案是什么？
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 不能。M365 Copilot 不支持插件，因此 LUT 支持的 Copilot 无法创作音乐。替代：Suno、Udio、Stable Audio（课件列出的免费档工具），并用 AI 聊天写提示词与歌词。
- id: q5
  prompt: 你打算把 AI 生成的图用在公开博客上，需要依次确认哪四件事？
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: ①工具条款是否允许公开发布/商用；②是否含可识别真实人物（需同意）；③是否过度模仿他人风格；④是否需要标注“AI-generated”与声明工具。
glossary:
- en: generative AI
  zh: 生成式 AI
  note: AI that produces text, images, music or video.
- en: copyright
  zh: 版权
  note: Legal protection of original works; AI output may resemble protected works.
- en: intellectual property
  zh: 知识产权
  note: Rights over creations; style imitation can raise concerns.
- en: consent
  zh: 同意
  note: Permission from a real person before generating their image.
- en: free tier
  zh: 免费档
  note: A limited free plan, e.g. a few clips per day.
- en: watermark
  zh: 水印
  note: A visible mark on free-tier outputs.
- en: frame rate
  zh: 帧率
  note: Frames per second; 30 fps means 30 images per second.
- en: motion consistency
  zh: 运动一致性
  note: Keeping objects coherent across frames.
- en: interpolation
  zh: 插帧
  note: Generating intermediate frames between key frames.
- en: upscaling
  zh: 放大
  note: Increasing resolution of generated frames.
- en: GPU time
  zh: GPU 时间
  note: Computing time billed by cloud providers.
- en: draft mode
  zh: 草稿模式
  note: A lower-quality mode that uses fewer credits.
- en: orientation
  zh: 画幅方向
  note: Portrait, landscape or square.
- en: impersonation
  zh: 冒充
  note: Presenting AI content as a real person or event.
- en: plugin
  zh: 插件
  note: Add-on capability; M365 Copilot does not support plugins.
sources:
- file: Lecture 5 Content produced by various AIs.pdf.txt
  pages: p3
  note: AI 生成内容的七条责任规则
- file: Lecture 5 Content produced by various AIs.pdf.txt
  pages: p4
  note: Copilot 不支持插件、不能做音乐；Suno / Udio / Stable Audio
- file: Lecture 5 Content produced by various AIs.pdf.txt
  pages: p5
  note: Copilot 可生成图像；提示五要素；五个有免费档的图像工具
- file: Lecture 5 Content produced by various AIs.pdf.txt
  pages: p6
  note: Copilot 生成图像的操作：新 chat、提示词、下载、粘贴
- file: Lecture 5 Content produced by various AIs.pdf.txt
  pages: p7
  note: 视频难的三条原因；Runway / Whisk / VEO / Luma / Pika 的免费条件
- file: （跳过）
  pages: p1、p8
  note: 封面与结束空白页
- file: （补充）
  pages: —
  note: 帧数估算（30 fps × 10 s = 300 帧）与合规检查表，属于基于原文事实的推算与操作化整理
---

## 一、第一原则：你对自己发布的内容负责

课件开头只有一句加粗的话：**“Remember that you are responsible of the content you publish!”** 后面七条是它的展开，每条都对应一种真实风险。

1. AI 工具可能有意或无意地产出与他人受版权保护作品相似的内容；
2. 不要把 AI 生成内容完全当作你自己的创作成果；要透明；
3. 避免生成过度模仿他人风格的内容，这可能违反知识产权或伦理准则；
4. 生成真实人物的图像要谨慎，同意（consent）与隐私规则仍然适用；
5. 确认你使用的工具允许发布生成内容（有些工具限制商业或公开使用）；
6. 存疑时，注明 AI 工具并说明内容是如何制作的；
7. 绝不用 AI 生成内容误导、冒充他人，或暗示它是真实的纪实证据。

> **两条最容易踩的线**：一是“风格模仿”——模仿某位在世艺术家的标志性风格并公开发布，风险高于“模仿一种通用风格”（如“扁平插画”）；二是“真实人物”——未经同意生成可识别的人像，即使不商用也可能侵犯人格权与隐私。

### 1.1 三种用途，三种合规强度

同一张 AI 图，用在不同地方，风险不同：**课堂内部**（作业、小组讨论）风险最低；**公开发布**（博客、社团公众号、视频平台）要看工具条款与平台声明；**商用**（收费课程、外包项目、周边售卖）风险最高，必须确认许可证。

判断顺序是：先定用途，再选工具，最后才写提示词。反过来做（先生成再看能不能用）往往白做，因为工具条款不允许时，图再好看也不能发。

## 二、AI 音乐：LUT 的 Copilot 做不了

课件给了一个具体限制：**M365 Copilot 不支持插件**，因此 LUT 支持的 M365 Copilot **不能创作音乐**。音乐要用专门的工具。

课件列出 2025 年 12 月仍有免费档（free-tier）的选择：**Suno AI**、**Udio**、**Stable Audio**。使用建议是：先试、先探索，并用 AI 聊天来写**提示词与歌词**，这样结果质量更高。

实务提醒：用歌词生成功能时，注意不要直接提交受版权保护的歌词；发布到视频平台时，平台通常要求你声明使用了 AI 生成音乐。

### 2.1 音乐用在哪儿、要多长

课程里需要音乐的场合通常是视频片头、播客背景与演示过渡，长度多在 15–60 秒。生成时把“用途”写进提示词，比只写风格更有用：片头要“前 3 秒有记忆点、结尾可淡出”，背景要“无突出旋律、不抢人声”。

拿到音乐后要试听三件事：循环是否无缝、音量是否盖过人声、有没有突然的鼓点打断讲述。任何一项不合格，就回去改提示词而不是在剪辑里硬修。

### 2.2 歌词与提示词：先写结构再写词

音乐提示词可以按“风格 + 情绪 + 乐器 + 速度 + 结构”写，例如“calm ambient electronic, hopeful, soft piano and pads, 90 BPM, intro–build–fade out”。结构写清楚，生成结果才不会在 10 秒内突然转调。

需要歌词时，先把主题、叙事视角与押韵要求写给自己看，再让 AI 扩写；直接用受版权保护的歌词做输入，是明确不能做的事。

### 2.3 音乐与视频的合成：三个技术点

把 AI 音乐放进视频，要处理三件事：**音量**（背景音乐通常比人声低 15–20 dB，具体以听感为准）、**循环**（30 秒音乐配 2 分钟视频要无缝循环，接缝处会有“咔哒”声）、**淡出**（结尾 2–3 秒渐弱，避免突然截断）。

这三点都不需要专业软件，剪辑工具里都有对应参数。做完用耳机与手机外放各听一遍：耳机能听出接缝，外放能听出人声是否被盖住。

## 三、AI 图像：LUT 的 Copilot 可以做

课件明确：**LUT 支持的 M365 Copilot 可以创建图像**。要做出想要的图，提示词要尽可能清楚地描述场景，包含五类细节：

| 要素 | 英文 | 示例 |
| --- | --- | --- |
| 主体 | Subject | a person, an object, a landscape |
| 风格 | Style | realistic, cinematic, HDR |
| 光线 | Lighting | natural light, sunset, studio lighting |
| 背景 | Background | forest, city, beach |
| 画幅 | Orientation | portrait, landscape, square |

课件还列出 2025 年 12 月有免费档的其他图像工具：**Google Gemini 3 Nano Banana**、**ChatGPT**、**Stable Diffusion**、**Bing Image Creator（DALL-E 3）**、**Flux AI**。

用 Copilot 生成图像的操作：开始一个新的 M365 Copilot 聊天 → 写提示词（也可以让 AI 聊天帮你写提示词）→ 把图像下载到电脑 → 复制粘贴到演示、文档、聊天中。

1. 写清主体与用途（“用于课程报告封面，不要文字”）
2. 补风格、光线、背景、画幅
3. 生成 2–4 个变体，挑最接近的一个
4. 检查手部、文字、透视等常见失真
5. 下载并在文件名或图注里记录工具与提示词

### 3.2 迭代提示词：一次只改一个变量

生成图像最常见的浪费是“一次改五个词，然后不知道是哪一句起了作用”。有效做法是固定主体与构图，只改一个变量：先只调风格，再只调光线，再只调画幅。每次保留文件名与提示词，最后能复现出满意的那一张。

另一个技巧是先让 AI 聊天帮你把一句话扩成结构化提示词（主体、风格、光线、背景、画幅），再拿去生成；这比自己在生成框里反复试要快。

### 3.3 图像失真的四类检查

拿到图先按四类检查：**手部**（指头数量与关节方向）、**文字**（招牌、书脊、屏幕上的字）、**透视**（桌边、窗框是否平行）、**物理**（阴影方向、反射、物体接触）。四类里任何一类出错，缩略图可能看不出，放大就会被发现。

课程报告里的图会被打印，所以还要检查对比度与留白：深色图在黑白打印时会糊成一块，浅色文字在白底上会消失。

### 3.4 图像提示里的“不要什么”

课件给的五要素是“要什么”，实践里还要写“不要什么”：不要文字、不要多余人物、不要品牌标志、不要特定艺术家风格。这些否定条件能显著减少返工，也降低误撞他人作品的风险。

注意不同工具对否定条件的支持不同：有的用单独字段，有的只能写在提示词里。写之前先看该工具的说明，不要把某个工具的写法套到另一个工具上。

## 四、AI 视频：为什么更贵、更慢

课件专门解释“为什么生成视频不像其他 AI 任务那么容易”。原因有三层：

1. **计算量大、复杂度高 → 迭代慢。**视频是每秒很多帧（30 fps = 每秒 30 张图）。生成一段 10 秒、分辨率尚可的片段，可能需要**数百张图**，还要处理运动一致性、插帧（interpolation）与放大（upscaling）。
2. **云服务按 GPU 时间、内存与存储计费。**即使很短的片段也会很快耗尽免费额度。
3. **免费档限制多。**工具通常只给每天或每月很少的短片额度，或者输出带水印。

课件给出 2025 年 12 月可试的工具与各自的免费条件：**Runway ML**（可免费测试一段 25 秒视频）、**Google Gemini Whisk / VEO**、**Luma Labs**（草稿模式可免费用 8 段视频）、**Pika**（带水印、额度有限）。

> **先算一笔账**：10 秒 × 30 fps = 300 帧；若分辨率提高、需要重试 3 次，就是上千帧的生成量。这解释了为什么“免费额度只够试两次”，也解释了为什么课程作业更适合用图像 + 剪辑，而不是全片文生视频。

### 4.1 先写分镜，再决定要不要生成

视频生成的额度很贵，所以顺序要反过来：先写 6–8 个镜头的分镜表（镜号、画面、时长、是否需要人物），再判断哪些镜头必须生成、哪些可以用静态图加运动、哪些可以用屏幕录制。通常只有 1–2 个镜头真的需要文生视频。

- 镜号 / 画面描述 / 时长（秒）/ 运动方式（推、拉、摇、静）/ 素材来源（生成、拍摄、截图）
- 先做 3 秒测试片段，确认风格与运动一致性再批量生成
- 保留每次生成的提示词与版本号，便于替换单镜头

### 4.2 免费额度的现实用法

免费额度不适合“边想边试”，适合“想清楚再试”。可执行的策略是：先用静态图与文字把分镜定下来，只对最关键的 1–2 个镜头用视频生成；每个镜头只生成一次，失败就改分镜而不是反复抽卡。

另外要预留“导出与拼接”的时间：生成只是素材，剪辑、配乐、字幕、导出往往比生成更花时间，而免费额度不覆盖这些。

### 5.1 图注与署名的写法

合规的做法不是“什么都不写”，而是写清楚。图注可以是一句：“Figure 3. Campus at dawn. AI-generated image (M365 Copilot), prompt: autumn lakeside campus, soft morning light; no real persons depicted.” 这一句同时交代了来源、工具与“不含真实人物”。

如果图经过二次编辑（裁切、调色、拼接），在图注里补一句“cropped and colour-adjusted by the author”。透明度越高，被质疑时越容易解释。

### 4.3 平台声明与课程声明的区别

平台声明是给观众的：说明这条内容含 AI 生成元素，避免误导。课程声明是给评分的：说明你用了哪个系统、用在哪、你怎么核对。两者不能互相替代——在平台上标了，不等于作业里可以不写 Declaration of AI usage。

同一份作品可能同时需要两种声明：视频发布到平台要标注，提交到 Moodle 要写课程声明。两者都做，才既合规又可评分。

## 五、合规使用的一张检查表

| 问题 | 若答“是” | 动作 |
| --- | --- | --- |
| 要公开发布或商用？ | 查工具条款是否允许 | 不允许就换工具，或只用于课堂内部 |
| 含可识别的真实人物？ | 需要本人同意 | 改用虚构人物或侧影/背影 |
| 明显模仿某位艺术家风格？ | 可能侵犯知识产权/伦理 | 改为通用风格描述 |
| 可能被当成真实照片/记录？ | 误导风险 | 在图注写明“AI-generated image” |
| 用了 AI 生成音乐/视频？ | 平台要求声明 | 在发布说明中标注工具 |

## 典型例题与解析

<div class="worked-example" markdown="1">
<div class="example-label">例 1 为课程报告封面生成一张配图（合规流程）</div>

**提示词：**“A wide-angle photograph of a Finnish lakeside campus in early autumn, soft morning light, realistic style, no people, no text, landscape orientation, space on the left for a title.”（主体 + 光线 + 风格 + 画幅 + 留白要求）。

**生成后：**挑一张没有失真（手、文字、透视）的图；下载并把文件名写成 “cover_ai_copilot_v1.png”；在图注写 “Image generated with M365 Copilot (prompt: …)”。

**合规检查：**不含真实人物；不模仿特定艺术家；用于课程报告（非商用）；已注明工具。

**若要用在公开博客：**先确认工具条款允许公开发布，再决定是否使用。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 2 做 30 秒片头音乐（Copilot 做不了，换工具）</div>

**第 1 步：**确认 LUT 的 M365 Copilot 不支持插件，无法生成音乐——不要在这条路上耗时。

**第 2 步：**从课件列出的免费档工具中选一个（Suno、Udio、Stable Audio），先用 AI 聊天写提示词：风格（如 “calm ambient electronic”）、情绪、时长、是否有鼓点、结尾是否淡出。

**第 3 步：**生成 2–3 个版本，选一个；下载并记录工具与提示词。

**第 4 步：**若视频要公开发布，按平台要求声明使用了 AI 生成音乐；不要使用受版权保护的现成歌词。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 3 估算一段 10 秒 AI 视频的成本</div>

**计算：**30 fps × 10 s = **300 帧**；若生成 3 个候选版本，约 900 帧；若再做一次放大（upscaling）与插帧，实际计算量更高。

**对照免费额度：**课件说 Runway ML 可免费测试一段 25 秒视频、Luma Labs 草稿模式可免费用 8 段、Pika 带水印且额度有限。

**结论：**课程作业里，用“AI 图像 + 剪辑/转场 + 文字动画”通常比全片文生视频更可控；若必须用视频生成，先写分镜、只生成必要镜头、保留重试余量。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 4 可以用 AI 生成一位老师的形象做课程宣传吗？</div>

**不能直接做。**课件明确：生成真实人物的图像要谨慎，同意与隐私规则仍然适用；也禁止用 AI 内容冒充他人或暗示其为真实记录。

**可行做法：**改用虚构人物、背影/侧影、或纯图形化插画；若确实需要本人形象，先取得书面同意，并在图注说明“AI-generated illustration based on a photo used with permission”。

**判断标准：**被生成的人看到这张图，会不会觉得被冒犯或被误导？会，就不要发。

</div>

## 生成前

- 明确用途：课堂内部 / 公开发布 / 商用
- 已读工具条款中关于发布与商用的限制
- 提示词包含主体、风格、光线、背景、画幅
- 不含可识别的真实人物（或已取得同意）
- 没有过度模仿特定艺术家风格

## 生成后

- 检查失真：手部、文字、透视、多余肢体
- 下载并命名，记录工具与提示词
- 在图注写明 “AI-generated”
- 公开发布前再次确认平台与工具的声明要求
- 课程作业按需写入 Declaration of AI usage
