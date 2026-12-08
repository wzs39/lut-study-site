---
id: 30332/ai-generated-content
course_id: "30332"
slug: ai-generated-content
chapter: 第 3 章 AI 生成内容与使用规范
order: 5
archetype: stem
quality: handcrafted
title: 第 5 讲 · 各类 AI 生成内容（音乐、图像、视频）
subtitle: 'Content Produced by Various AIs: Music, Images and Video'
tldr: 掌握 AI 内容发布的七条责任红线、M365 Copilot 的音乐插件限制与五要素出图技巧，以及视频算力成本模型。
prerequisites:
  - 已熟悉 M365 Copilot 网页版基本对话界面与数据隐私边界
  - 理解个人学术输出须由本人承担审核责任的基本原则
outcomes:
  - 逐条运用 AI 内容发布七大责任规则，准确规避版权近似、风格过度模仿与真实人物肖像侵权风险
  - 阐明 LUT 版 M365 Copilot 不支持插件从而无法生成音乐的技术限制，并选用 Suno/Udio/Stable Audio 等替代方案
  - 构建包含“主体、风格、光线、背景、画幅”五要素及否定约束的图像提示词，完成四维失真质检
  - 从帧率（30 fps）、运动一致性、插帧放大与云端 GPU 计费角度量化解释视频生成高成本原因，制定分镜省额策略
exam_points:
  - tier: must
    title: 发布者第一责任原则与七条 AI 内容合规底线
    detail: 核心铁律：**Remember that you are responsible for the content you publish!** 七条规则涵盖版权潜在雷同、透明不冒充原作、**避免过度模仿他人风格**、**真实人物肖像须获同意（consent）**、核查工具商用/公开发布许可、存疑时注明制作方式、严禁冒充或伪造纪实证据。
  - tier: must
    title: M365 Copilot 跨模态能力边界：可出图、不可做音乐
    detail: LUT 官方提供的 M365 Copilot **支持在新建聊天中生成并下载图像**，但由于其**不支持插件（plugins）**，因此**不能直接创作音乐**，音乐生成须转向 Suno AI、Udio 或 Stable Audio 等专门工具。
  - tier: must
    title: AI 图像提示五要素结构与否定约束技巧
    detail: 高质量图像提示词应明确写入五项要素：**Subject（主体）、Style（风格）、Lighting（光线）、Background（背景）、Orientation（画幅方向：portrait/landscape/square）**，并辅以“不要文字/人物”等排除条件减少失真返工。
  - tier: must
    title: AI 视频生成的三大高门槛成因与免费档额度边界
    detail: 视频难且贵的三大原因：每秒需连续生成多帧（如 30 fps）并计算**运动一致性、插帧（interpolation）与放大（upscaling）**；云端按 **GPU 时间、内存与存储**计费极快耗尽额度；免费档限制严苛（如 Runway 仅测试 25 秒、Luma 草稿模式 8 段、Pika 带水印且限额）。
  - tier: warn
    title: 混淆“AI 平台合规声明”与“课程学术 AI 声明”或伪造真人肖像
    detail: 视频平台上的“含 AI 生成内容”标签仅面向公众防误导，不能替代课程作业要求的 **Declaration of AI usage**；此外未经本人书面同意生成真实师友可识别头像并发布，直接触犯隐私与人格权红线。
practice:
  - id: q1
    prompt: 在准备将一张 AI 生成的校园海报图公开发布到学生活动网站之前，依据七条发布责任规则，你必须依次核查哪五项合规条件？
    hint: 从工具许可条款、版权与风格模仿、真实人物肖像同意、是否构成纪实误导以及公开署名五个维度梳理。
    answer: （1）**核查工具条款**：确认所用出图工具的当前许可是否允许公开发布（部分免费档禁止公开或商用）；（2）**排查版权与风格模仿**：确认画面未复制受版权保护的标识或过度模仿某位在世艺术家的标志性画风；（3）**真实人物同意审查**：确认图中不含可识别的真实教师、同学或公众人物面孔（若含必须事先取得书面同意 consent）；（4）**防误导核验**：确保配文不暗示这是现场实拍纪实照片；（5）**透明署名**：在图注标明 `"AI-generated image"` 及具体工具名称与制作方式。
  - id: q2
    prompt: LUT 的 M365 Copilot 能否直接为你生成一段 30 秒的工程演示片头配乐？请说明技术原因，并写出一个合规且可执行的替代制作方案（含提示词结构与歌词禁忌）。
    hint: 回忆 Copilot 与插件的关系，对照 Suno AI / Udio / Stable Audio 替代清单以及版权歌词限制作答。
    answer: 不能。因为 LUT 部署的 M365 Copilot **不支持插件（no plugins supported）**，无法直接合成音频音乐。**替代方案**：（1）先在 M365 Copilot 文本对话中构思与优化音乐提示词（按“风格 + 情绪 + 乐器 + 速度 + 结构”格式，如 `"calm ambient electronic, hopeful, soft piano and synth pads, 90 BPM, clear 3-second intro and gentle fade-out, instrumental"`）；（2）将提示词输入专业 AI 音乐工具（如 **Suno AI、Udio 或 Stable Audio** 的免费档）生成 2–3 个纯音乐或原创歌词版本（严禁把受版权保护的现成歌词作为输入）；（3）试听无缝循环、结尾淡出及人声压制效果，并在视频发布说明与课程声明中如实标注所用音乐工具。
  - id: q3
    prompt: 你需要为“软件工程课程项目报告封面”用 M365 Copilot 生成一张插画，要求构图留白以便叠加标题、不含错乱文字、适配横版 A4 顶部横幅。请用英文写出包含五要素与否定约束的完整提示词，并列出下载后必须检查的四类常见图像失真。
    hint: 提示词须逐项涵盖 Subject、Style、Lighting、Background、Orientation；检查维度对照手部、文字、透视与物理一致性。
    answer: 五要素提示词示例：`"A minimalist flat-vector illustration of a laptop, clean code blocks, and architectural blueprint nodes on a wooden desk (Subject), modern editorial flat vector style (Style), soft morning daylight from the upper left (Lighting), plain off-white background with generous empty space on the left for title overlay (Background), landscape orientation (Orientation). No text, no readable letters, no people, no logos."` **四维失真检查**：（1）**手部与肢体**（若含人物需查手指数量与关节自然度）；（2）**画面文字**（书脊、屏幕、标牌是否出现扭曲乱码）；（3）**几何透视**（桌沿、屏幕边框与建筑平行线是否畸变）；（4）**物理常识**（阴影朝向、物体接触悬浮与倒影是否矛盾）。
  - id: q4
    prompt: 某同学计划用文生视频工具直接生成一段 12 秒、30 fps 的高清动画作为作业全部画面，并打算为每个镜头抽卡 4 个候选版本。请定量计算所需总帧数规模，结合主流工具免费档限制解释为什么这种做法大概率失败，并给出更经济的分镜替代策略。
    hint: 用“帧率 × 时长 × 候选倍率”计算基础图像帧数，并对比 Runway ML、Luma Labs 与 Pika 的免费额度特点。
    answer: 帧数估算如下：单次生成 12 秒 × 30 fps = **360 帧**；生成 4 个候选版本即至少涉及 **1,440 帧**的连续生成、运动一致性维持、插帧（interpolation）与超分放大（upscaling），云端 GPU 时间与存储额度会迅速耗尽。**免费档对照**：如 Runway ML 仅支持测试一段约 25 秒片段、Luma Labs 草稿模式限 8 段免费视频、Pika 输出带水印且每日/每月额极少，全片重抽极易触发限额锁死。**分镜替代策略**：先编写 6–8 镜头分镜表，把 80% 静态解说或流程展示改用 **AI 高清静态图 + 剪辑推拉缩放 + 屏幕实录**完成，仅把最关键的 1–2 个不可替代动态镜头留给文生视频工具，并先跑 3 秒草稿验证运动连贯性再成片。
  - id: q5
    prompt: 某小组制作了一段宣传短片，内部包含了 AI 生成的片头音乐与背景配图。组长认为“我们在视频平台上传时已经勾选了平台提供的 AI-generated 内容标签，所以提交到 Moodle 课程作业时不用再写说明”。请指出该想法的逻辑漏洞。
    hint: 区分“平台公众披露（面向观众防误导）”与“课程学术声明（面向教师评估个人能力与合规）”两个独立体系。
    answer: 该想法混淆了**平台公众披露**与**课程学术诚信声明**两种完全不同的合规轨道。视频平台的 AI 标签旨在告知外部观众画面/音频非实拍或人工原创，避免虚假纪实误导；而课程提交时的 **Declaration of AI usage** 是为了向授课教师完整披露在作品研发过程中使用了何种工具、用于哪些环节以及作者如何完成了人工校验与创意整合。两者各自独立、互不替代，**面向公众的平台已标注不代表免除 Moodle 作业内的学术使用声明**。
glossary:
  - en: Generative AI
    zh: 生成式人工智能
    note: 能够基于提示词合成全新文本、音频、图像或视频多模态内容的 AI 模型家族。
  - en: Consent
    zh: 本人知情同意
    note: 使用生成工具合成真实人物可识别肖像前必须预先取得该当事人的明确许可。
  - en: Intellectual Property & Style Imitation
    zh: 知识产权与风格模仿
    note: 提示词中刻意模仿在世艺术家标志性个人画风可能引发侵权与伦理争议。
  - en: Plugin Restriction
    zh: 插件支持限制
    note: LUT M365 Copilot 因不支持外部插件而无法直接生成音乐，需借助专门音频平台。
  - en: Orientation (Portrait / Landscape / Square)
    zh: 画幅方向
    note: 图像提示词核心要素之一，决定出图是竖屏、横屏还是正方形构图比例。
  - en: Frame Rate (fps)
    zh: 帧率
    note: 每秒连续显示的图像帧数；30 fps 意味着 10 秒视频需连续维持 300 帧画面。
  - en: Motion Consistency
    zh: 运动一致性
    note: AI 视频生成中确保主体外形、纹理与光影在连续帧之间不发生突变闪烁的核心难点。
  - en: Interpolation & Upscaling
    zh: 插帧与超分放大
    note: 在关键帧之间补齐中间过渡帧并提升画面分辨率的高算力视频后处理步骤。
  - en: Free Tier & Watermark
    zh: 免费档额度与水印
    note: 视频工具免费体验计划的典型限制，如总段数上限、时长截断及强行叠加平台水印。
  - en: Dual-Track Disclosure
    zh: 平台与课程双轨声明
    note: 公开发布须遵守平台 AI 标注规范，课程提交同时须附交学术 AI 使用声明，不可相互替代。
sources:
  - file: Lecture 5 Content produced by various AIs.pdf
    pages: p3–p7
    note: AI 内容发布七条责任红线、Copilot 音乐限制与生图五要素、图像/视频免费档工具清单及视频成本三大原因
---

## 1. 发布者第一责任与七条合规红线

当学习工具从 Office 办公套件转向跨模态生成式 AI（音乐、图像、视频）时，往往会脱离校方受控软件生态进入第三方云服务。因此，本讲确立的第一条不可动摇的铁律是：**“你必须对自己公开发布的所有内容承担最终责任（Remember that you are responsible for the content you publish!）”**。

围绕这一总原则，使用任何 AI 生成媒介产出时必须逐条遵守七项责任准则：

1. **防范无意版权雷同**：AI 模型受训练语料影响，可能有意或无意地生成与他人受版权保护作品高度相似的构图、旋律或片段。
2. **保持创作归属透明**：严禁将 AI 直接生成的多模态成品冒充为完全由个人独立创作的原始作品。
3. **禁止过度模仿他人风格**：避免在提示词中指定模仿特定在世创作者或设计师的标志性风格（如点名某当代插画师），以免触犯知识产权或学术伦理准则；优先使用通用美学流派词汇（如“扁平矢量插画”）。
4. **真实人物肖像须获同意（Consent）**：涉及生成任何真实可识别人物（如教师、同学、公众人物）的图像或音视频时，隐私权与知情同意规则完全适用；缺书面许可一律改用虚构人物或背影/剪影。
5. **先审条款再出图（商用/公开界限）**：许多工具的免费档禁止商业使用甚至限制公开发布。**正确决策顺序是“先定用途（课堂内部 / 公开发布 / 商业用途）→ 核对平台许可条款 → 再投入时间生成”**，切忌先做出成品才发现条款禁止发布。
6. **存疑时主动标注**：只要存在受众误判风险，务必在图注或说明中写明所使用的 AI 工具名称及制作方式（如 `AI-generated image via M365 Copilot, cropped by author`）。
7. **绝不伪造纪实与冒充他人**：严禁用 AI 生成的内容误导他人、冒充他人身份发言，或暗示生成图像/视频是真实发生的纪实新闻或实验照片。

<details class="deep-dive" markdown="1">
<summary>深水解析：为什么“通用风格描述”安全而“点名在世艺术家”高危？且看两种披露的本质差异</summary>

美学风格本身（如“赛博朋克霓虹色调”“北欧极简木版画风”）属于公共艺术词汇；但一旦在提示词中点名模仿某位特定在世商业插画师或音乐人的专属风格（`"in the exact style of Artist X"`），模型往往会直接激活该作者受版权作品的局部特征拼贴，不仅在法律上极易构成侵权或不正当竞争，在高校设计伦理评审中也会被直接判定为越界。

同时务必区分**平台公众声明**与**课程学术声明**：视频平台或博客上的 `"AI-generated"` 标签旨在防止误导普通受众（对应第 7 条规则）；而作业提交时附带的 **Declaration of AI usage** 旨在向教师交代工程制作链路与个人智力贡献比例。两者目的不同、受体不同，在 YouTube 或社团公众号打过标签，绝不免除在 Moodle 交作业时提交课程声明的义务。

</details>

## 2. AI 音乐生成：Copilot 插件限制与替代工作流

尽管 LUT 账号提供的 **M365 Copilot** 功能强大，但在音频领域存在一项明确的技术边界：**由于 M365 Copilot 不支持插件（plugins），校方支持的 Copilot 无法生成音乐**。若课程视频片头、播客背景或交互原型需要配乐，必须转向具备免费试用额度（free tier）的专门 AI 音频工具，典型代表包括 **Suno AI、Udio** 与 **Stable Audio**。

制作可用配乐的工程工作流讲究“先结构提示、再生成剪辑”：

- **提示词协作法**：可先用 M365 Copilot 文本对话辅助撰写音频提示词与原创歌词大纲，格式推荐 **`风格 + 情绪 + 核心乐器 + 速度（BPM） + 段落结构`**（例如 `"calm ambient electronic, hopeful, soft piano and warm synth pads, 90 BPM, 3-second clear intro, steady loop, smooth fade-out, instrumental"`），明确结构能防止音乐在第 10 秒突然剧烈转调。
- **歌词版权红线**：切勿将他人受版权保护的现成歌词输入歌词生成框；用于伴奏的背景音轨宜提示为纯器乐（`instrumental`），避免人声旋律与讲解旁白冲突。
- **三项合成试听检查**：音乐导入剪辑软件后必须用耳机与外放各测一遍——**音量压制**（背景乐一般低于人声旁白 15–20 dB 以不抢戏为准）、**循环接缝**（长视频循环拼接处是否出现“咔哒”断音）以及**结尾淡出**（最后 2–3 秒渐弱收尾，避免生硬截断）。

## 3. AI 图像生成：M365 Copilot 五要素提示与失真排查

与音乐不同，**LUT 官方提供的 M365 Copilot 明确支持生成并下载图像**。此外，主流具备免费体验额度的图像工具还包括 **Google Gemini (Nano Banana)、ChatGPT、Stable Diffusion、Bing Image Creator (DALL-E 3)** 与 **Flux AI**。

用 M365 Copilot 出图的标准流程为：开启一个新的对话（Start a new chat）→ 撰写结构化图像提示词 → 挑选满意变体下载至本地 → 核查并标注来源后嵌入报告或幻灯片。要让生成结果一次性精准匹配学术排版需求，提示词必须覆盖五大基本要素，并视情况补充**否定约束（Negative constraints）**：

| 提示要素 | 英文标签 | 可操作写法示例 | 学术排版实用技巧 |
|---|---|---|---|
| **主体** | **Subject** | `a clean architectural diagram of a solar microgrid` | 明确单一核心主体，避免一次塞入过多复杂人物与物体 |
| **风格** | **Style** | `flat editorial vector illustration` / `realistic` / `HDR` | 避免出现任何在世艺术家姓名，优先采用通用渲染术语 |
| **光线** | **Lighting** | `soft natural morning daylight from the left` / `studio lighting` | 统一全套报告配图的光源情绪；打印图避免高对比度大黑块 |
| **背景** | **Background** | `plain light-grey studio background, empty space on left` | 为报告封面或 PPT 预设纯色留白区域，方便后续叠加标题文字 |
| **画幅方向** | **Orientation** | `landscape`（横屏）/ `portrait`（竖屏）/ `square`（正方形） | 横幅封面务必指定 `landscape`，方形图标指定 `square` |

拿到初版生成图后，执行**单变量迭代**（每次仅固定主体、微调光线或风格之一，并保留文件名与提示词日志），同时在放大至 100% 后逐项检查四类高频 AI 失真：**① 手部结构**（手指数量与关节弯曲方向）；**② 画面文字**（招牌、书脊、屏幕字迹常出现扭曲伪字符，最稳妥做法是在提示词要求 `no text` 后用 PPT/Word 后期叠加清晰矢量字）；**③ 几何透视**（桌沿、门窗平行线是否扭曲）；**④ 物理常识**（投影方向一致性、悬空物体与不合逻辑的镜面反射）。

## 4. AI 视频生成：算力成本模型、免费档对比与分镜策略

许多同学在课程媒体制作中会发现，生成几张高清图片只需数秒且几乎不限次数，而尝试生成一段几秒钟的视频却极快耗尽额度甚至排队数十分钟。这是因为**视频生成的工程复杂度与资源开销比静态图像高出数个数量级**，主要受三大物理与经济机制制约：

1. **帧率乘数与跨帧一致性计算**：标准流畅视频通常为 **30 fps（每秒 30 帧）**，即使一段短短 10 秒钟的视频也对应至少 **300 张连续图像**；模型不仅要画好单帧，还必须耗费高昂计算维持物体跨帧的**运动一致性（Motion consistency）**，并执行**插帧（Interpolation）**与**分辨率放大（Upscaling）**。
2. **云端 GPU 时间与存储计费**：视频扩散或时序模型极度依赖云端昂贵的 GPU 算力时长、大显存与临时视频流存储，单次生成即产生显著现金成本。
3. **严格的免费档额度与水印封锁**：主流工具在免费层级（free tier）普遍设置了严苛的试用天花板：

| 视频工具 | 免费档典型条件与限制 | 适用课程作业策略 |
|---|---|---|
| **Runway ML** | 提供单段约 **25 秒** 免费测试额度 | 留给最核心、全片唯一不可替代的动态开场镜头 |
| **Luma Labs** | **草稿模式（Draft mode）** 可免费生成约 **8 段**视频 | 先用草稿模式低成本验证镜头运镜与运动连贯性 |
| **Google Gemini Whisk / VEO** | 按平台当前分配的免费生成配额体验 | 适合结合高质量参考图生成短促可控的局部动态切片 |
| **Pika** | 每日/每月额度有限且成品**自动带有平台水印** | 仅适合内部概念原型演示，带水印画面不宜用于正式汇报封面 |

<details class="deep-dive" markdown="1">
<summary>深水解析：算一笔视频生成帧算力账，以及“80/20 静态分镜混合剪辑法”</summary>

设想一名学生需要为课程交付一段 10 秒的 30 fps 演示片段。单次成功渲染对应 `10 s × 30 fps = 300 帧`；实际创作中因主体变形、动作崩坏平均需抽卡重试 3–4 个候选版本，直接消耗 `900–1,200 帧` 级别的 GPU 推理开销，若叠加 2 倍插帧与 4K 超分，算力需求呈指数攀升——这正是为什么“免费额度试两次就见底”的根本原因。

因此，在课程项目视频制作中，千万不要“边想边直接生成视频”，而应采用**“80/20 静态分镜混合剪辑法”**：先在纸面列出 6–8 个镜头的分镜表（镜号、时长、画面、运镜、素材来源），其中 80% 的解说画面用 **Copilot 生成高清静态配图 + 剪辑软件推拉缩放（Ken Burns 动效） + 清晰屏幕录屏**完成；仅将真正需要复杂流体或动态转场的 1–2 个镜头留给 Runway 或 Luma 先测 3 秒草稿、定稿后再拼接剪辑。

</details>

## 5. 跨媒介发布审计清单与实战演练

<figure class="diagram">
<svg viewBox="0 0 680 230" width="100%" role="img" aria-label="多模态AI内容（音乐、图像、视频）选型与合规发布决策流">
  <rect x="8" y="8" width="664" height="214" rx="10" fill="var(--surface)" stroke="var(--line)"/>
  <text x="24" y="34" font-size="13" font-weight="700" fill="var(--ink)">多模态 AI 内容生产与合规发布四步决策流（先定用途与条款，再入模态制作）</text>
  <rect x="24" y="52" width="144" height="148" rx="7" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="96" y="74" font-size="12" font-weight="700" text-anchor="middle" fill="var(--warn)">Step 1 · 用途与红线</text>
  <text x="34" y="96" font-size="11" fill="var(--ink)">• 定场景：内部分析 /</text>
  <text x="42" y="112" font-size="11" fill="var(--ink)">公开发布 / 商业用途</text>
  <text x="34" y="132" font-size="11" fill="var(--ink)">• 查许可条款是否允许</text>
  <text x="34" y="150" font-size="11" fill="var(--ink)">• 禁模仿在世作者画风</text>
  <text x="34" y="168" font-size="11" fill="var(--ink)">• 真人肖像必取同意书</text>
  <line x1="168" y1="126" x2="184" y2="126" stroke="var(--muted)" stroke-width="1.5"/>
  <rect x="184" y="52" width="144" height="148" rx="7" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="256" y="74" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">Step 2 · 音频配乐</text>
  <text x="194" y="96" font-size="11" fill="var(--ink)">⚠ M365 Copilot 不支持</text>
  <text x="206" y="112" font-size="11" fill="var(--ink)">插件，无法直接作曲</text>
  <text x="194" y="132" font-size="11" fill="var(--ink)">→ Suno / Udio /</text>
  <text x="206" y="148" font-size="11" fill="var(--ink)">Stable Audio 免费档</text>
  <text x="194" y="168" font-size="11" fill="var(--ink)">• 禁输入受版权保护歌词</text>
  <rect x="342" y="52" width="152" height="148" rx="7" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="418" y="74" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">Step 3 · 图像生成</text>
  <text x="352" y="96" font-size="11" fill="var(--ink)">✓ M365 Copilot 可出图</text>
  <text x="352" y="114" font-size="11" fill="var(--ink)">• 提示含五要素：主体/</text>
  <text x="362" y="130" font-size="11" fill="var(--ink)">风格/光线/背景/画幅</text>
  <text x="352" y="148" font-size="11" fill="var(--ink)">• 必加否定条件(no text)</text>
  <text x="352" y="168" font-size="11" fill="var(--ink)">• 查手/字/透视/物理失真</text>
  <rect x="508" y="52" width="148" height="148" rx="7" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="582" y="74" font-size="12" font-weight="700" text-anchor="middle" fill="var(--accent)">Step 4 · 视频与声明</text>
  <text x="518" y="96" font-size="11" fill="var(--ink)">• 先定 6–8 镜分镜表</text>
  <text x="518" y="114" font-size="11" fill="var(--ink)">• 30fps 高成本→仅关键</text>
  <text x="528" y="130" font-size="11" fill="var(--ink)">1–2 镜用 Runway/Luma</text>
  <text x="518" y="150" font-size="11" fill="var(--ink)">• 平台标签 ≠ 课程声明</text>
  <text x="518" y="168" font-size="11" fill="var(--ink)">• 图注标明工具与改写</text>
</svg>
<figcaption>图 1：多模态 AI 工具的跨媒体适配边界、算力控制与双轨合规披露工作流</figcaption>
</figure>

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 制作带 AI 配乐与封面图的 60 秒课程项目宣传短片</div>

1. **合规前提锁定**：短片将在课堂内展示并可能上传至开放视频平台，因此选用工具须允许公开非商用发布；画面不出现真实师友面部与在世艺术家特定画风。
2. **音乐合成与音量工程**：因 M365 Copilot 无法做音乐，先让 Copilot 协助编写英文提示词 `"uplifting minimal tech ambient, soft marimba and clean synth, 100 BPM, instrumental, smooth fade-out"`，投入 **Stable Audio** 或 **Suno AI** 生成 2 段备选并检查循环衔接无爆音，导出后在剪辑轨压低至比人声低 18 dB。
3. **五要素出图 + 局部动效替代文生视频**：用 M365 Copilot 生成 3 张 `landscape` 横屏矢量场景图（加入 `no text` 约束），放大查验透视与物理阴影无误后，在剪辑软件中对静态图叠加缓慢推进（Zoom-in）与清晰矢量字幕，省下视频生成的全部付费额度。
4. **双轨透明标注**：视频片尾字幕注明音乐与配图所用具体 AI 工具及提示词方向，并在 Moodle 提交的书面报告中另附 **Declaration of AI usage**。

</div>

### 跨媒介生成前后自检清单

- [ ] **用途先于生成**：已明确“课堂内部 / 公开发布 / 商用”边界，并确认所选工具条款支持该用途
- [ ] **人员与风格边界**：确认画面不含未授权真实人物面部，提示词未模仿特定在世艺术家签名风格
- [ ] **提示完整度与质检**：出图包含五要素与否定约束；已放大检查手部、文字乱码、透视与光影物理一致性
- [ ] **视频算力精打细算**：已先写分镜表再决定生成镜头，静态图混合剪辑优先，严防免费额度提前耗尽
- [ ] **双轨声明完备**：图注或片尾已标明 `"AI-generated"` 工具来源，且 Moodle 作业内已按规定附上学术 AI 声明