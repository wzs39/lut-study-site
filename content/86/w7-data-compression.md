---
id: 86/w7-data-compression
course_id: "86"
slug: w7-data-compression
chapter: 第 3 章 数字编码与压缩
order: 7
archetype: stem
quality: handcrafted
title: Week 7 · 数据压缩：RLE、Huffman、无损与有损
subtitle: Data Compression
tldr: 掌握冗余原理、无损与有损权衡、RLE 与 Huffman 前缀码构建、压缩比公式及 Shannon 熵下界。
prerequisites:
  - 未压缩图像、音频与视频的数据量级规律（Week 5–6）
  - 字符编码与二进制位数容量公式（Week 1, 4）
outcomes:
  - 区分编码与压缩的职责，并说明文本、图像、音频、视频各自可利用的冗余类型
  - 依据可逆性判据区分无损与有损压缩，并准确计算压缩比与大小缩减百分比
  - 对序列执行 RLE 游程编码并判断其失效膨胀条件，简述 LZ 字典压缩思路
  - 按四步自底向上构建 Huffman 树、验证前缀性质、计算平均码长并对比定长编码
  - 结合 Shannon 熵 H 下界理解压缩极限，为不同媒体与业务场景选配合适压缩方法
exam_points:
  - tier: must
    title: 无损（Lossless）vs 有损（Lossy）判据与代表格式
    detail: 判据是“能否逐比特精确还原”。文本、源代码、医学影像必须无损（ZIP、PNG、FLAC）；照片、流媒体音视频容忍感知微损以换取高倍缩减（JPEG、MP3、H.264/AV1）。PNG 压缩绝不降低画质。
  - tier: must
    title: 压缩比与大小缩减百分比的精确区别
    detail: 压缩比 = 原始大小 / 压缩后大小（写成 n:1）；大小缩减 = 1 − 压缩后 / 原始 = 1 − 1/压缩比（写成百分比）。例如 100 MB → 25 MB 为 4:1（缩减 75%），绝不能误读为“缩减 400%”。
  - tier: must
    title: Huffman 编码四步法、前缀性质与平均码长分母
    detail: 建树每次必须合并当前频率最小的两个节点；左 0 右 1 读出的码字天然满足前缀性质（任一码字非另一码字前缀，解码无歧义）。平均码长 = Σ(频率×码长) / 总频率，切忌除以符号种类数。
  - tier: must
    title: 游程编码（RLE）适用边界与膨胀反例
    detail: RLE 将连续重复值记为 (次数, 符号)（如 6A 3B 4C）。仅在存在长游程时有效；遇到频繁跳变串（如 ABACDBACD）会翻倍成 1A 1B 1A 1C...，反而使体积膨胀约一倍。
  - tier: warn
    title: Huffman 编码无法有效压缩的退化情形
    detail: 当所有符号出现概率完全相等或接近均匀分布，且符号数恰为 2 的幂时，所有符号获得相同长度码字，Huffman 退化为定长编码，压缩率为 1:1（不压缩）。
  - tier: warn
    title: 视频压缩的二维冗余与有损代际损失
    detail: 视频同时利用单帧内空间冗余（相邻像素相似）与跨帧时间冗余（背景静止只存差异）。有损压缩不可逆，对同一张 JPEG 反复编辑重存会引发累计代际损失。
  - tier: warn
    title: Shannon 信息熵 H 作为无损压缩理论极限
    detail: 熵公式 H = −Σ P(xᵢ) log₂ P(xᵢ) 给出任意无损编码平均码长的理论下界（L_avg ≥ H）。平均码长越贴近 H，说明编码越接近最优极限。
practice:
  - id: q1
    prompt: 使用游程编码（RLE）处理序列 `ABACDBACDABACD`，并说明为何结果比原串更差。
    hint: 统计每一段连续相同字符的长度；对比原始字符数与编码后的符号总数。
    answer: 由于没有相邻重复字符，每段游程长度均为 1，编码结果为 `1A 1B 1A 1C 1D 1B 1A 1C 1D 1A 1B 1A 1C 1D`。原串仅 14 个字符，编码后变为 14 组共 28 个符号，体积反而膨胀至约 2 倍。原因是 RLE 假设数据存在长段重复，与该高熵跳变序列结构相悖。
  - id: q2
    prompt: 一个数据文件从 100 MB 压缩至 25 MB，分别计算压缩比、压缩后占比与大小缩减百分比。
    hint: 区分“原始÷压缩后”（比值）与“1 − 压缩后÷原始”（百分比）；不要混淆倍数与百分比。
    answer: ① 压缩比 = 100 / 25 = 4:1；② 压缩后占原体积比例 = 25 / 100 = 25%；③ 大小缩减百分比 = 1 − 25/100 = 75%（共节省了 75 MB）。注意 4:1 对应缩减 75%，不可错写成缩减 4 倍或 400%。
  - id: q3
    prompt: 对单词 `abracadabra`（11 个字符）统计频率、构造 Huffman 编码，并计算平均码长及相对定长编码的压缩比。
    hint: 频率为 a:5, b:2, r:2, c:1, d:1；5 个不同符号的定长编码需要 ⌈log₂5⌉ = 3 位。
    answer: 合并步骤：① c(1)+d(1)=2；② b(2)+r(2)=4；③ (cd)(2)+(br)(4)=6；④ a(5)+6=11。按“左 0 右 1”得码表：a=0（1 位，5×1=5）、c=100（3 位，3）、d=101（3 位，3）、b=110（3 位，6）、r=111（3 位，6）。总位数 = 23 位（码流 `01101110100010101101110`）。平均码长 = 23 / 11 ≈ 2.09 位/字符；定长需 3 位（共 33 位），压缩比 = 33 / 23 ≈ 1.43:1。
  - id: q4
    prompt: 一张 800 × 600、8 位灰度图像未压缩为 480,000 字节，压缩后变为 60,000 字节。求压缩比与缩减比例，并推测可能采用了哪类格式？
    hint: 先用 480,000 与 60,000 做除法，再从图像内容特征讨论无损 PNG 与有损 JPEG 的适用性。
    answer: 压缩比 = 480,000 / 60,000 = 8:1；大小缩减 = 1 − 60,000/480,000 = 87.5%。若该图是包含大面积纯色块的流程图或界面截图，无损 PNG 即可轻易达到 8:1；若是细腻光影的自然风景照片，通常需要有损 JPEG 才能压至 60 KB 量级。
  - id: q5
    prompt: "已知五个符号概率分布为 A: 0.4, T: 0.2, B: 0.15, Y: 0.15, Z: 0.1。构建 Huffman 树求平均码长，并解释什么情况下 Huffman 无法实现压缩？"
    hint: 每次取概率最小的两项合并（0.1+0.15=0.25，其次 0.15+0.2=0.35...）；思考等概率均匀分布时的码长特点。
    answer: ① 合并步骤：Z(0.1)+Y(0.15)=0.25；B(0.15)+T(0.2)=0.35；0.25+0.35=0.60；A(0.4)+0.60=1.0。② 得码长：A 1 位、B/T/Y/Z 各 3 位（如 A=0, Z=100, Y=101, B=110, T=111）。③ 平均码长 = 0.4×1 + (0.2+0.15+0.15+0.1)×3 = 0.4 + 1.8 = 2.2 位/符号（相比 3 位定长缩减 26.7%）。④ 无法压缩的情形：当各符号出现概率均匀相等（尤其符号数为 2ⁿ，如 4 个符号各 0.25）时，Huffman 树完全平衡，所有码字等长，无法获得任何缩短。
  - id: q6
    prompt: 为什么纯文本文档与程序源码几乎从不采用有损压缩？什么是视频中的“空间冗余”与“时间冗余”？
    hint: 从“微小比特差异对语义的破坏”切入文本需求；从“帧内像素相似”与“帧间画面相似”切分视频冗余。
    answer: 文本是精确离散符号，哪怕改动 1 个比特把 `cat` 变成 `bat`、把 `1000` 变成 `100` 或把 `>` 变成 `=`，都会彻底颠覆语义或程序逻辑，故必须 100% 无损恢复。视频冗余分两类：① 空间冗余指单帧内部相邻像素高度相近（如整片蓝天或纯白墙面）；② 时间冗余指相邻视频帧之间绝大部分背景静止不动（如固定机位演讲只有人物口型变化）。同时消除两者是视频可达百倍压缩比的原因。
glossary:
  - en: Data Compression
    zh: 数据压缩
    note: 利用数据冗余与统计结构，以更少的比特数保留所需信息的技术过程。
  - en: Redundancy
    zh: 冗余
    note: 数据集中重复出现、高度相关或统计上可预测的多余表示成分，是压缩得以成立的基础。
  - en: Lossless Compression
    zh: 无损压缩
    note: 解压后可逐比特 100% 精确重建原始数据的压缩方法（如 ZIP、PNG、FLAC）。
  - en: Lossy Compression
    zh: 有损压缩
    note: 不可逆地舍弃人眼/人耳不敏感细节以换取高倍体积缩减的方法（如 JPEG、MP3、H.264）。
  - en: Compression Ratio
    zh: 压缩比
    note: 原始文件大小与压缩后文件大小之比（Original / Compressed），通常记作 n:1。
  - en: Size Reduction
    zh: 大小缩减百分比
    note: 被节省体积占原体积的比例，计算式为 1 − (Compressed / Original)。
  - en: Run-Length Encoding (RLE)
    zh: 游程编码
    note: 将连续重复出现的相同符号序列记录为“(重复次数, 符号值)”的简单无损算法。
  - en: Dictionary Compression
    zh: 字典压缩
    note: 建立重复短语或字节模式映射字典并用短索引代替重复串的算法族（如 LZ77、LZ78、LZW）。
  - en: Huffman Coding
    zh: 霍夫曼编码
    note: 依据符号出现频率分配变长码字的最优前缀无损编码：高频给短码、低频给长码。
  - en: Prefix Property
    zh: 前缀性质
    note: 码表中任意合法码字均不是其他任何码字的前缀，确保变长比特流可从左到右唯一即时解码。
  - en: Spatial & Temporal Redundancy
    zh: 空间冗余与时间冗余
    note: 空间冗余指单帧内相邻像素高度相似；时间冗余指视频连续帧之间的背景与内容高度重复。
  - en: Shannon Entropy
    zh: 香农信息熵
    note: H = −Σ P(xᵢ) log₂ P(xᵢ)，衡量信源不确定度及一切无损压缩平均码长的理论最低极限。
sources:
  - file: Week7- Data Compression/Lecture7.pdf
    pages: p2–p48
    note: 压缩与编码边界、冗余定义、RLE、无损/有损对照、压缩比与缩减率、LZ 字典、Huffman 四步与前缀性、多媒体压缩
  - file: Week7- Data Compression/Exercise 4.pdf
    pages: p1 Q1–Q5
    note: 无损/有损选型、AAAAABBBCCCCDDDDDD 游程编码、800→200 KB 比值、A60/U30/T6/Y3/L1 Huffman 构造
  - file: Exam/HDD5020_SampleExamQuestions.pdf
    pages: p2 Q4
    note: 概率分布 Huffman 建树、退化不压缩情形及 Shannon 熵评价理论下限
---

## 1. 压缩动机、冗余本质与两大核心指标

前两讲的计算揭示了一个严峻事实：未压缩的多媒体体积大得惊人——单张 `1080p` 真彩色图约 `5.93 MiB`，一秒 CD 立体声约 `176.4 KB`，一秒 `1080p` 视频高达 `178 MiB`。**数据压缩（Data Compression）**的目标正是**用更少的比特，保留应用所需的信息**。

注意**压缩 ≠ 编码**：**编码（Encoding）**负责把信息转成数字位串（如 `128 → 10000000`），而**压缩**着眼于消除**冗余（Redundancy）**——即数据中重复出现或统计上可预测的低效表示。不同媒介拥有不同形态的冗余：文本含有高频字母与重复短语；图像存在邻域像素相近（空间冗余）；音频存在频谱预测性与听觉掩蔽；视频则兼具帧内空间冗余与帧间时间冗余。

评价压缩效果有两个严禁混淆的量化指标：

- **压缩比（Compression Ratio）**：`压缩比 = 原始大小 / 压缩后大小`。例如 `80 MB` 压成 `20 MB`，压缩比为 `80 / 20 = 4:1`（说明压缩后体积仅占原来的 `25%`）。
- **大小缩减百分比（Size Reduction）**：`缩减比例 = 1 − (压缩后大小 / 原始大小) = 1 − 1 / 压缩比`。例如 `100 MB → 25 MB` 对应压缩比 `4:1`，大小缩减为 **`75%`**。切勿把 `4:1` 错说成“缩减 4 倍”或“缩减 400%”。

## 2. 无损与有损压缩：不可逆边界与场景选型

依据**解压后能否与原始数据逐比特 100% 一致**，压缩分成两大阵营：

| 对比维度 | 无损压缩（Lossless） | 有损压缩（Lossy） |
|---|---|---|
| **还原精度** | 解压结果 `=` 原始数据（零失真、完全可逆） | 解压结果 `≈` 原始数据（**不可逆**丢弃细节） |
| **核心原理** | 消除统计重复与可逆结构冗余 | 剔除人眼/人耳感知不敏感的高频或掩蔽细节 |
| **压缩潜力** | 中等（通常 `1.5:1` 至 `5:1`） | 极高（照片常 `10:1` 以上，视频可达百倍） |
| **典型格式** | **ZIP、PNG、FLAC** | **JPEG、MP3、AAC、H.264 / H.265 / AV1** |
| **适用数据** | 文本、程序源码、表格账目、科研档案、医学影像 | 自然风景照、在线音乐流、影视与视频通话 |

选型总纲是**“压缩是应用相关的（Application-Dependent）”**：① **纯文本、代码与数值账目必须无损**，因为哪怕 `1` 个字符变成 `cat → bat` 或 `>` 变成 `=`，语义便彻底崩塌；② **PNG 属于无损图像压缩**，缩小体积的同时像素值丝毫不减（适合 UI 截图与锐利线条图形），绝不等于“画质变糊”；③ **JPEG 与 MP3 属于有损且不可逆压缩**，丢掉的频段再也找不回，每次重新保存 JPEG 都会叠加新的块状伪影（**代际损失**）。

## 3. 游程编码（RLE）与字典压缩（LZ 家族）

**游程编码（Run-Length Encoding, RLE）**是最直观的无损压缩：扫描输入序列，把连续重复出现的同一字符压缩为**`（重复次数, 符号值）`**，例如 `AAAAABBBCCCC → 5A 3B 4C`（12 字节缩减为 6 个记号）。

RLE 印证了一条普适定律：**只有当算法假设契合数据结构时，压缩才有效**。若输入数据包含长游程（如黑白传真扫描线、纯色背景图标），RLE 压缩极佳；一旦遇到频繁跳变的高随机序列（如 `ABACDBACDABACD`），每个字符游程均为 `1`，编码成 `1A 1B 1A 1C...` 后符号数量反而暴涨至原始的 **2 倍**。

当冗余不是单字符连续重复，而是整段词汇反复出现（如文件中多次出现 `"information processing"`）时，可采用**字典压缩（Dictionary Compression）**：为高频重复模式建立短编号映射（如 `1 → "information processing"`），正文只需存储 `1 1 1`。工业界常用的 **LZ77、LZ78 与 LZW** 即是动态维护滑动窗口或模式字典的高级算法，广泛嵌入于 ZIP、GIF 与 PNG 标准内部。

## 4. 霍夫曼编码（Huffman）：最优变长前缀码

定长编码（如 ASCII 或 3 位定长码）把相同的比特预算分给罕见字符与高频字符，造成巨大浪费。**霍夫曼编码（Huffman Coding）**采用**变长码**思想：为高频字符分配**短码字**，为罕见字符分配**长码字**，通过四步确定最优码表：

1. **统计频率**：计算每个符号的出现次数或概率；
2. **自底向上建树**：每次从候选池中挑选**当前频率最小的两个节点**合并为父节点（父节点频率为两者之和），重复直至合成单一根节点；
3. **分配比特分支**：按约定从根向下左分支标 `0`、右分支标 `1`；
4. **读取码字与评估**：从根到每个叶子节点的路径即为其变长码字；计算加权平均码长 **`L_avg = Σ(频率 × 码长) / 总频率`**（或 `Σ P(xᵢ)·lᵢ`）。

以经典字符串 `abracadabra`（共 `11` 个字符：`a:5, b:2, r:2, c:1, d:1`）为例：若用定长码，5 种符号至少需 `⌈log₂5⌉ = 3` 位/字符（共 `33` 位）。经 Huffman 合并得 `a=0`（1 位）、`c=100, d=101, b=110, r=111`（各 3 位），全文仅需 `5×1 + 2×3 + 2×3 + 1×3 + 1×3 = 23` 位（`01101110100010101101110`），平均码长降为 `23 / 11 ≈ 2.09` 位/字符，压缩比 `33 / 23 ≈ 1.43:1`。

<figure class="diagram">
<svg viewBox="0 0 640 215" width="100%" role="img" aria-label="abracadabra 的 Huffman 编码树与前缀码分配">
  <rect x="8" y="8" width="624" height="199" rx="10" fill="var(--surface)" stroke="var(--line)"/>
  <text x="24" y="30" font-size="13" font-weight="600" fill="var(--ink)">abracadabra 的 Huffman 树构建（左 0 右 1 · 每次合并两个最小值）</text>
  <line x1="320" y1="54" x2="170" y2="96" stroke="var(--line-strong)" stroke-width="1.5"/>
  <line x1="320" y1="54" x2="430" y2="96" stroke="var(--line-strong)" stroke-width="1.5"/>
  <line x1="430" y1="96" x2="335" y2="138" stroke="var(--line-strong)" stroke-width="1.5"/>
  <line x1="430" y1="96" x2="525" y2="138" stroke="var(--line-strong)" stroke-width="1.5"/>
  <line x1="335" y1="138" x2="290" y2="178" stroke="var(--line-strong)" stroke-width="1.5"/>
  <line x1="335" y1="138" x2="380" y2="178" stroke="var(--line-strong)" stroke-width="1.5"/>
  <line x1="525" y1="138" x2="480" y2="178" stroke="var(--line-strong)" stroke-width="1.5"/>
  <line x1="525" y1="138" x2="570" y2="178" stroke="var(--line-strong)" stroke-width="1.5"/>
  <rect x="295" y="40" width="50" height="24" rx="5" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="320" y="56" font-size="11" font-weight="700" text-anchor="middle" fill="var(--ink)">根:11</text>
  <text x="232" y="72" font-size="11" font-weight="700" fill="var(--accent)">0</text>
  <text x="388" y="72" font-size="11" font-weight="700" fill="var(--accent)">1</text>
  <rect x="128" y="84" width="84" height="28" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="170" y="102" font-size="12" font-weight="700" text-anchor="middle" fill="var(--ink)">a(5) → 0</text>
  <rect x="405" y="84" width="50" height="24" rx="5" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="430" y="100" font-size="11" font-weight="700" text-anchor="middle" fill="var(--ink)">内部:6</text>
  <text x="372" y="116" font-size="11" font-weight="700" fill="var(--accent)">0</text>
  <text x="486" y="116" font-size="11" font-weight="700" fill="var(--accent)">1</text>
  <rect x="310" y="126" width="50" height="24" rx="5" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="335" y="142" font-size="11" font-weight="700" text-anchor="middle" fill="var(--ink)">节点:2</text>
  <rect x="500" y="126" width="50" height="24" rx="5" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="525" y="142" font-size="11" font-weight="700" text-anchor="middle" fill="var(--ink)">节点:4</text>
  <rect x="255" y="166" width="70" height="26" rx="5" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="290" y="183" font-size="11" font-weight="700" text-anchor="middle" fill="var(--ink)">c(1):100</text>
  <rect x="345" y="166" width="70" height="26" rx="5" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="380" y="183" font-size="11" font-weight="700" text-anchor="middle" fill="var(--ink)">d(1):101</text>
  <rect x="445" y="166" width="70" height="26" rx="5" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="480" y="183" font-size="11" font-weight="700" text-anchor="middle" fill="var(--ink)">b(2):110</text>
  <rect x="535" y="166" width="70" height="26" rx="5" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="570" y="183" font-size="11" font-weight="700" text-anchor="middle" fill="var(--ink)">r(2):111</text>
</svg>
<figcaption>图 1：所有编码符号均处于叶子节点，确保无任何码字成为另一码字前缀（总长 23 位，平均 2.09 位/字符）</figcaption>
</figure>

Huffman 编码能够无歧义解压的关键是**前缀性质（Prefix Property）**：所有字符均落在二叉树叶子节点上，互不为祖先，因此**没有任何码字是另一个码字的前缀**。解码器只需从左向右逐比特沿树游走，一旦抵达叶子便立刻输出字符并跳回根节点，无需额外分隔符。需要注意：**当所有符号出现概率完全均等且数目为 `2^k` 时**，Huffman 树各叶子深度完全一致，此时它无法缩短任何比特。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · RLE 编码、压缩指标计算与 Huffman 树构建全套演练</div>

1. **RLE 编码（Exercise 4 Q2）**：将 `AAAAABBBCCCCDDDDDD` 写成 `(count, symbol)` 格式。
   - 扫描游程：`5` 个 A、`3` 个 B、`4` 个 C、`6` 个 D → **`(5, A)(3, B)(4, C)(6, D)`**。原串 18 字节，若每组占 2 字节仅需 8 字节（压缩比 `2.25:1`，无损可逆）。
2. **压缩比与缩减率（Exercise 4 Q3）**：文件从 `800 KB` 压缩至 `200 KB`。
   - 压缩比 = `800 / 200 = 4:1`；压缩后占比 `25%`；大小缩减 = `1 − 200 / 800 = 75%`（节省 `600 KB`）。
3. **Huffman 构建（Exercise 4 Q5）**：已知频率 `A: 60, U: 30, T: 6, Y: 3, L: 1`（总频次 `100`）。
   - ① 逐次合并两最小节点：`L(1)+Y(3)=4` → `T(6)+4=10` → `U(30)+10=40` → `A(60)+40=100`。
   - ② 左 0 右 1 得码字：`A = 0`（1 位）、`U = 10`（2 位）、`T = 110`（3 位）、`Y = 1110`（4 位）、`L = 1111`（4 位）。检查前缀性：任一码字均不以他者开头。
   - ③ 加权平均码长 = `(60×1 + 30×2 + 6×3 + 3×4 + 1×4) / 100 = 154 / 100 = 1.54` 位/符号。
   - ④ 对比定长：5 个符号需 `⌈log₂5⌉ = 3` 位定长编码，Huffman 节省了 `1 − 1.54 / 3 ≈ 48.7%`（压缩比 `3 / 1.54 ≈ 1.95:1`）。

</div>

<details class="deep-dive" markdown="1">
<summary>深水推导：香农信息熵 H 理论极限与平均码长的“内部节点求和”速算定理</summary>

1. **香农信息熵（Shannon Entropy）下界**：对于概率分布为 `P(x₁), ..., P(xₙ)` 的无记忆信源，其信息熵定义为 **`H = −Σ P(xᵢ) log₂ P(xᵢ)`**（单位：bit/符号）。香农信源编码定理证明：任何无损前缀编码的平均码长 `L_avg` 不可能低于信源熵，且 Huffman 编码总满足 **`H ≤ L_avg < H + 1`**。工程中可用 `H / L_avg` 评估当前压缩方案距离理论极限还有多近；若各符号概率恰为 `2⁻ᵏ`（如 `0.5, 0.25, 0.25`），Huffman 码长刚好击中 `L_avg = H`。
2. **内部节点频率和速算验证**：不乘树深也能校验总位数——**Huffman 编码的总比特数精确等于树中所有非叶子内部节点权重之和**！回看 `abracadabra` 图 1：四个内部节点权重分别为 `2 + 4 + 6 + 11 = 23` 位；再看例题 3：`4 + 10 + 40 + 100 = 154` 位。考场用此定理 3 秒即可核对是否算错总位数！

</details>

## 5. 多媒体压缩实践与工业流水线位置

在现代信息处理流水线中，压缩紧接在数字化编码之后、持久化存储或网络传输之前：**`真实信息 → 采样 → 量化 → 编码 → 数字数据 → 压缩 → 更小的数据 → 存储/传输`**。四类媒体的工业级压缩各司其职：

- **文本与代码**：严禁失真，工业标准如 **ZIP / gzip（DEFLATE）** 串联字典匹配与 Huffman 变长编码消除符号与词组重复。
- **图像压缩**：自然照片中相邻像素亮度高度接近，**JPEG** 先分块变换再舍弃高频细节达到十倍级压缩，代价是过度压缩会出现块状马赛克（Blocking）、边缘模糊与色彩失真；**PNG** 则利用像素预测滤波 + 无损编码保真保存截图、透明图标与工程图纸。
- **音频压缩**：人耳存在听觉极限与**频域掩蔽效应**（响声会掩盖邻近弱音），**MP3 / AAC** 切除人耳察觉不到的频段大幅瘦身；**FLAC** 利用线性预测与熵编码达成可逆无损压缩，专供母带归档。
- **视频压缩**：**H.264 / H.265 / AV1 / VP9** 等编解码器同时剥除单帧内空间冗余与跨帧时间冗余——例如只存储关键帧（I 帧）完整画面，后续帧仅编码“物体移动偏移与残差变化”，由此实现数十至数百倍码流压缩。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 四类典型场景的压缩策略抉择与判据陈述</div>

为以下四个工程场景选定无损或有损方案并写出判据：

1. **软件工程源代码库 → 必须无损（ZIP / tar.gz）**：单个字节变化就会引发语法报错或逻辑漏洞，且纯文本本身基数小，压缩比退居次要地位。
2. **手机日常旅行照 → 有损（JPEG）**：人眼对细微高频噪声不敏感，适度有损可把 `18 MB` 原始图压至约 `1.8 MB`，极大缓解相册空间与社交分享流量；若涉及专业后期修图才保留原始 RAW。
3. **医院放射科 CT 医学影像 → 必须无损（无损 DICOM / PNG）**：微小的灰度变化可能对应早期病灶，有损伪影会误导临床诊断，且医疗规范要求原始数据可精准追溯。
4. **高清视频流媒体平台 → 有损（H.264 / H.265 / AV1）**：原始 `1080p` 每秒约 `178 MiB`，任何家庭宽带都无法承载；利用空间与时间冗余的有损编码可将其压至 `3–8 Mbps`，画质依然流畅清晰。

</div>

<details class="deep-dive" markdown="1">
<summary>深水推导：工业界如何串联“字典 + Huffman”？以及为什么并列最小频率不影响压缩比？</summary>

1. **ZIP/PNG 底层的 DEFLATE 协同**：单靠 Huffman 只能压缩单字符分布，无法消除 `"information processing"` 这类跨字节词组重复；单靠 LZ77 又对非重复字符用固定位长编码。因此 DEFLATE（ZIP、gzip、PNG 核心算法）先用 LZ77 把重复长串替换成 `(距离, 长度)` 短指针，再对字面量与指针流施加 Huffman 编码，实现两重冗余叠加消除。
2. **并列最小值打破规则不影响平均码长**：建树遇到多个相同最小频率（如 `abracadabra` 中 `b(2), r(2), (cd)(2)` 三个 `2`）时，无论先合并哪两个，构造出的虽然可能对应不同的具体 `0/1` 码字分配方案，但所有叶子的带权路径长度和 `Σ fᵢ·lᵢ` 与平均码长严格相同——两套码表均为理论最优。

</details>
