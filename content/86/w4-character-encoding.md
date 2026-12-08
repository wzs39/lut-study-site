---
id: 86/w4-character-encoding
course_id: "86"
slug: w4-character-encoding
chapter: 第 3 章 数字编码与压缩
order: 4
archetype: stem
title: 字符与文本编码：ASCII、Unicode 与 UTF-8
subtitle: Character Sets, ASCII, Unicode Code Points, UTF-8 & Mojibake
tldr: 分清字符集与编码（Unicode ≠ UTF-8），掌握 ASCII 规律、UTF-8 变长前缀模板与乱码（Mojibake）成因。
prerequisites:
  - 二进制与十六进制表示及字节单位（Week 2）
outcomes:
  - 区分“字符 vs 数值”“字符集 vs 字符编码”，解释为何同一字节串在不同编码下含义不同
  - 熟记 ASCII 关键码位（控制符、Space、'0'、'A'、'a'）与大小写 0x20 位差规律，阐明扩展 ASCII 的乱码成因
  - 区分 Unicode 码点（U+XXXX）与具体字节编码（UTF-8 / UTF-16 / UTF-32）的职责边界
  - 运用 UTF-8 1–4 字节前缀位模板完成编码解码计算，并对比文本文件字节数与换行符（LF/CRLF）差异
exam_points:
  - tier: must
    title: Unicode 是字符集，UTF-8/16/32 才是编码方案
    detail: Unicode 为全球文字和符号分配唯一码点（U+0000 至 U+10FFFF），它本身不直接规定文件里存成几个字节；UTF-8/UTF-16/UTF-32 定义了如何把码点序列化为字节。
  - tier: must
    title: UTF-8 四档前缀模板与自同步机制
    detail: 1 字节 0xxxxxxx（兼容 ASCII）；2 字节 110xxxxx 10xxxxxx；3 字节 1110xxxx 10xxxxxx 10xxxxxx（常用汉字如 '你' U+4F60 → E4 BD A0）；4 字节 11110xxx 10xxxxxx...（Emoji 如 U+1F602）。后续字节恒以 10 开头，不会与首字节混淆。
  - tier: must
    title: ASCII 核心码位与大小写 0x20 规律
    detail: "标准 ASCII 用 7 位表示 128 个字符（0–127）：Space=32(0x20)，'0'=48(0x30)，'A'=65(0x41)，'a'=97(0x61)。小写字母比对应大写字母恒多 32（0x20，即第 5 位为 1）。"
  - tier: warn
    title: 乱码（Mojibake）的根本成因
    detail: 字节序列本身不携带编码标签。若文本以 UTF-8 编码保存（如“你好”存为 6 字节），却被解码器误按 ISO-8859-1 等单字节编码逐字节解释，就会显示“ä½ å¥½”类乱码。
  - tier: warn
    title: 字符数 ≠ 字节数（Number of Characters ≠ Number of Bytes）
    detail: UTF-8 下英文占 1 字节、汉字通常占 3 字节、Emoji 占 4 字节。“Hello” 5 字符占 5 字节，而“你好” 2 字符占 6 字节，切忌用字节长度直接当字符数。
  - tier: warn
    title: 跨平台文本换行符（LF vs CR vs CRLF）
    detail: Unix/Linux/macOS 使用 LF（\n, 0x0A），Windows 使用 CRLF（\r\n, 0x0D 0x0A），经典 Mac OS 曾用 CR（\r, 0x0D），跨系统打开可能出现折行异常或额外字节。
practice:
  - id: q1
    prompt: "判断字符 '5' 与整数 5 在计算机内部表示上的区别；并写出单词 \"Cat\" 的标准 ASCII 十进制、十六进制与 7 位二进制编码。"
    hint: "记住 'A'=65, 'a'=97（大写+32=小写）；'C' 是第 3 个大写字母，'t' 是第 20 个小写字母。"
    answer: "① 整数 5 表示可做算术运算的数值（如 8 位二进制 0000 0101）；字符 '5' 是文字符号，在 ASCII 中编码为十进制 53（'0'=48 加 5，二进制 0110101）。② \"Cat\" 编码：'C'=67 (0x43, 1000011)；'a'=97 (0x61, 1100001)；'t'=97+19=116 (0x74, 1110100)。"
  - id: q2
    prompt: 一段 UTF-8 编码文本被某个旧程序读取后，原本的汉字“你好”显示成了“ä½ å¥½”（Mojibake）。请解释为什么会产生乱码，并说明“字节本身知道自己的编码吗”。
    hint: 统计“你好”在 UTF-8 下的字节数与“ä½ å¥½”（含空格共 6 个字符）的关系。
    answer: 字节序列本身不包含任何编码元数据，完全依赖软件用匹配的解码器解读。“你好”在 UTF-8 中编码为 6 个字节（E4 BD A0 E5 A5 BD）。若接收程序误按单字节编码（如 ISO-8859-1 / Latin-1）读取，会把每个字节各自译成一个欧洲字符（0xE4→ä, 0xBD→½, 0xA0→不间断空格, 0xE5→å, 0xA5→¥, 0xBD→½），从而产生乱码。
  - id: q3
    prompt: 已知汉字“你”的 Unicode 码点为 U+4F60，按 UTF-8 编码模板写出将 U+4F60 转为十六进制字节 E4 BD A0 的完整比特拆分与填充步骤。
    hint: U+4F60 落在 U+0800–U+FFFF（3 字节区间），展开为 16 位二进制并按 4 + 6 + 6 切分填入 1110xxxx 10xxxxxx 10xxxxxx。
    answer: ① 0x4F60 展开为 16 位二进制：0100 1111 0110 0000。② 从右向左按 6-6-4 切分：0100 | 111101 | 100000。③ 填入 3 字节模板：第 1 字节 1110 + 0100 = 11100100 (0xE4)；第 2 字节 10 + 111101 = 10111101 (0xBD)；第 3 字节 10 + 100000 = 10100000 (0xA0)。④ 拼接结果：E4 BD A0。
  - id: q4
    prompt: 收到一段十六进制 UTF-8 字节流：48 69 E4 B8 AD F0 9F 98 82。在不查整张表的前提下，利用首字节前缀位把这段字节切分成独立字符，并指出每个字符占几字节、对应字符或含义是什么。
    hint: 首字节 0xxxxxxx 占 1 字节，1110xxxx 占 3 字节，11110xxx 占 4 字节；0x48='H'，U+4E2D='中'，U+1F602='😂'。
    answer: ① 0x48 (01001000，0 开头) → 1 字节字符 'H' (U+0048)；② 0x69 (01101001，0 开头) → 1 字节字符 'i' (U+0069)；③ 0xE4 (11100100，1110 开头) → 连读 3 字节 E4 B8 AD，解码为 U+4E2D（'中'）；④ 0xF0 (11110000，11110 开头) → 连读 4 字节 F0 9F 98 82，还原 3+6+6+6=21 位码点 0001 1111 0110 0000 0010 = U+1F602（'😂'）。整串共 4 个字符、9 个字节。
  - id: q5
    prompt: 某文本文件仅含纯文字 "Hi, 你好!"（不含 BOM）。分别计算该文件在 UTF-8、UTF-16（无代理对）和 UTF-32 编码下各占多少字节？若末尾加上 Windows 换行符会增加几字节？
    hint: 先逐个统计字符（'H','i',',',' ','你','好','!' 共 7 个字符，其中 5 个 ASCII + 2 个汉字）；CRLF 为 2 个 ASCII 控制字符。
    answer: ① UTF-8：5 个 ASCII 字符各占 1 字节 + 2 个汉字各占 3 字节 = 5 + 6 = 11 字节。② UTF-16：7 个字符均在 BMP（U+0000–U+FFFF）内，各占 2 字节 = 14 字节。③ UTF-32：固定每字符 4 字节 = 28 字节。④ Windows 换行符 CRLF（\r\n）含 2 个 ASCII 控制字符（0x0D, 0x0A），在 UTF-8/16/32 下分别增加 2、4、8 字节。
  - id: q6
    prompt: 有说法认为“ASCII 与 UTF-8 完全无关，把字符 0x2F ('/') 用 2 字节模板写成 C0 AF 也应算合法 UTF-8”。请指出该说法的两处错误。
    hint: 回顾 UTF-8 前 128 码位的兼容性，以及“最短长度编码”与安全边界原则。
    answer: ① UTF-8 对 U+0000–U+007F 的前 128 个码位使用与标准 ASCII 完全相同的单字节编码（0xxxxxxx），故任何仅含标准 ASCII 的文件同时也是合法 UTF-8。② 0xC0 0xAF 将 U+002F（本应 1 字节编码）强行拉长为 2 字节，属于非法“过长编码（Overlong Encoding）”。UTF-8 标准严格禁止过长编码（且 0xC0/0xC1 在 UTF-8 中永不出现），否则攻击者可借 C0 AF 绕过只检查 ASCII 0x2F 的路径穿越安全过滤。
glossary:
  - en: Character Set
    zh: 字符集
    note: 定义“有哪些字符被收录”，如 ASCII 字符集（128 个）或 Unicode 字符集。
  - en: Character Encoding
    zh: 字符编码
    note: 定义“字符如何映射为数值与二进制字节序列”，如 UTF-8、UTF-16、ISO-8859-1。
  - en: ASCII
    zh: 美国信息交换标准代码
    note: 7 位定长编码（0–127，128 字符），覆盖英文大小写、数字、标点与控制符。
  - en: Extended ASCII
    zh: 扩展 ASCII
    note: 将位宽扩至 8 位（0–255），但 128–255 区域各地区互不兼容，易引发乱码。
  - en: Mojibake
    zh: 乱码
    note: 用与编码时不同的解码方案解读同一串字节导致的错误字符显示（如“ä½ å¥½”）。
  - en: Unicode Code Point
    zh: Unicode 码点
    note: 写入 U+XXXX 的唯一字符编号，范围为 U+0000 至 U+10FFFF（共 17 个平面）。
  - en: BMP (Basic Multilingual Plane)
    zh: 基本多文种平面
    note: Unicode 第 0 平面（U+0000–U+FFFF），收录绝大多数现代常用文字与汉字。
  - en: UTF-8
    zh: 8 位 Unicode 转换格式
    note: 1–4 字节变长编码；前 128 字符完全兼容 ASCII，Web 与源码默认标准。
  - en: Continuation Byte
    zh: 续字节
    note: UTF-8 多字节序列中的第 2–4 个字节，恒以二进制 10xxxxxx 开头，提供自同步能力。
  - en: BOM (Byte Order Mark)
    zh: 字节序标记
    note: 文件开头的特殊码点 U+FEFF，用于标识 UTF-16/32 的大端/小端序（或标记 UTF-8）。
  - en: LF / CR / CRLF
    zh: 换行控制符约定
    note: 分别指 \n (0x0A, Unix/macOS)、\r (0x0D, 旧 Mac) 与 \r\n (0x0D 0x0A, Windows)。
sources:
  - file: Week4- Character and Text Encoding/Lecture4.pdf
    pages: p1–p38
    note: 字符/文本概念、字符集与编码区分、ASCII、Unicode 码点、UTF-8 前缀结构、乱码、存储与换行符
---

## 1. 字符、文本、字符集与字符编码的区分

计算机内部只处理二进制比特，文字必须经过映射才能存储与传输。学习文本编码前必须厘清三组极易混淆的概念：

1. **字符（Character）≠ 数值（Number）**：字符是书写系统的基本符号单元（字母 `A, a`、数字 `'5'`、标点 `?`、汉字 `你`、Emoji `😂`），而文本是字符的有序序列（`"Hello"` = `H, e, l, l, o`）。在内存中，数字字符 `'5'`（ASCII `53`，即 `0110101`）与可参与加减运算的整数 `5`（`00000101`）是完全不同的二进制模式。
2. **字符集（Character Set）≠ 字符编码（Character Encoding）**：**字符集**回答“**有哪些字符**”（例如收录 A–Z 与汉字的集合）；**字符编码**回答“**这些字符如何表示成字节**”（即定义 `字符 → 编号 → 二进制字节` 的映射规则）。
3. **编码（Encoding）与解码（Decoding）对称协议**：编码是将字符序列转为字节序列以便存储/传输；解码是将字节序列还原为文本。**字节本身不知道自己属于哪种编码**，因此编码器与解码器必须达成一致协议。

## 2. ASCII 7 位编码与扩展 ASCII 的乱码根源

**ASCII（American Standard Code for Information Interchange）**最初为英文电传打字机设计。标准 ASCII 使用 **7 个比特**，可表示 `2⁷ = 128` 个字符（码值 `0–127`），包含五类内容：

- **控制字符（`0–31` 与 `127`）**：不可打印格式符，如换行（LF）、回车（CR）、制表符（Tab）。
- **可打印字符（`32–126`）**：空格 `Space = 32`（`0x20`）、数字 `'0'–'9'`（`48–57`，即 `0x30–0x39`）、大写 `'A'–'Z'`（`65–90`，即 `0x41–0x5A`）、小写 `'a'–'z'`（`97–122`，即 `0x61–0x7A`）及标点符号。

> **巧记规律**：ASCII 中大写与小写字母相差 **`32`（`0x20`）**。观察二进制 `'A' = 100 0001` 与 `'a' = 110 0001`，两者仅第 5 位（`2⁵ = 32`）不同，把大写字母第 5 位置 `1` 即得小写。

标准 ASCII 的 128 个位置装不下中文（`你好`）、俄文（`Привет`）、日文（`こんにちは`）与韩文（`안녕하세요`）。早期各方利用字节剩下的第 8 位（`128–255`）推出了各种互不兼容的**扩展 ASCII（Extended ASCII）**与地区编码（如西欧 ISO-8859-1、中文 GBK）。一旦软件用错误解码表读取这些字节，就会产生**乱码（Mojibake）**。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · ASCII 编码 "CAT" 与 "你好" 发生 Mojibake 乱码追踪</div>

1. **标准 ASCII 编码 `"CAT"`**：
   `'C' → 67 (1000011)`，`'A' → 65 (1000001)`，`'T' → 84 (1010100)`，连写即 `1000011 1000001 1010100`（按 8 位字节存储时最高位补 0：`0x43 0x41 0x54`）。
2. **乱码成因追踪**：
   源文本 `"你好"` 用 **UTF-8** 正确编码为 6 个字节：`E4 BD A0 E5 A5 BD`。若另一程序误以为它是单字节扩展 ASCII（如 ISO-8859-1），会逐字节查表：`0xE4→ä`、`0xBD→½`、`0xA0→ `、`0xE5→å`、`0xA5→¥`、`0xBD→½`，屏幕最终显示 **`ä½ å¥½`**。错误不在字节损坏，而在解码方案不匹配。

</div>

## 3. Unicode 字符集：码点（Code Point）与平面结构

为了终结各地区编码混战，**Unicode** 构建了一个通用字符集，将全球几乎所有文字、历史符号与 Emoji 统一收录，并为每个字符分配唯一编号，称为**码点（Code Point）**，书写格式为十六进制 **`U+XXXX`**。

| 字符 | Unicode 码点 | 所属平面 | 说明 |
|---|---|---|---|
| `A` / `a` | `U+0041` / `U+0061` | BMP（Plane 0） | 前 128 个码点与标准 ASCII 数值完全相同 |
| `你` / `好` | `U+4F60` / `U+597D` | BMP（Plane 0） | 常用汉字位于基本多文种平面（`U+0000–U+FFFF`） |
| `😂` | `U+1F602` | 辅助平面（Plane 1） | 超出 `U+FFFF` 的 5 位十六进制码点 |

**关键辨析（`Unicode ≠ UTF-8`）**：Unicode 整个码点空间跨越 **`U+0000` 到 `U+10FFFF`**（共 `17` 个平面，其中第 0 平面称**基本多文种平面 BMP**，`U+0000–U+FFFF`）。记住：**Unicode 只负责给字符发“身份证号（码点）”，并不规定文件里存成几个字节**；把码点真正变成磁盘或网络中的字节序列，是 **UTF-8、UTF-16、UTF-32** 这些编码器的工作（`字符 → Unicode 码点 → UTF-8/16/32 → 字节`）。

## 4. UTF-8 变长前缀编码规则与 UTF-16/UTF-32 对比

**UTF-8（Unicode Transformation Format – 8-bit）**是目前网页、源码（JSON/HTML/Python）与跨平台数据交换的绝对主流编码，采用 **1 至 4 字节变长编码**：

| 码点范围（十六进制） | 有效码点比特 | 字节数 | 首字节与续字节比特模板（`x` 依次填入码点比特） |
|---|---|---|---|
| `U+0000` – `U+007F` | 7 bits | **1 字节** | `0xxxxxxx`（与标准 ASCII 100% 字节一致） |
| `U+0080` – `U+07FF` | 11 bits | **2 字节** | `110xxxxx 10xxxxxx` |
| `U+0800` – `U+FFFF` | 16 bits | **3 字节** | `1110xxxx 10xxxxxx 10xxxxxx` |
| `U+10000` – `U+10FFFF` | 21 bits | **4 字节** | `11110xxx 10xxxxxx 10xxxxxx 10xxxxxx` |

**为什么 UTF-8 能胜出？** ① **向后兼容 ASCII**：前 128 个码点编码为单字节，老式 C 字符串处理函数可无缝复用；② **空间高效**：英文仅 1 字节，无需像 UTF-32 一律浪费 4 字节；③ **自同步容错（Self-Synchronization）**：首字节前导 `1` 的个数直接声明本字符总字节数（`0` 表示 1 字节，`110` 表示 2 字节，`1110` 表示 3 字节，`11110` 表示 4 字节），所有**续字节（Continuation Byte）**恒以 `10xxxxxx` 开头，绝不与任何首字节冲突——即便字节流中间截断，解码器也能立刻找到下一个合法字符起点。

<figure class="diagram">
<svg viewBox="0 0 640 175" width="100%" role="img" aria-label="UTF-8变长前缀模板与汉字中编码路径">
  <rect x="8" y="8" width="624" height="159" rx="10" fill="var(--surface)" stroke="var(--line)"/>
  <text x="24" y="33" font-size="13" font-weight="600" fill="var(--ink)">UTF-8 前缀位模板与汉字“中”（U+4E2D）的 3 字节打包轨迹</text>
  <rect x="24" y="48" width="592" height="36" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="36" y="70" font-size="12" font-family="monospace" fill="var(--ink)">U+4E2D = 0100 1110 0010 1101 (16位)  ──按 4+6+6 从右切分──▶  [0100]  [111000]  [101101]</text>
  <rect x="24" y="96" width="184" height="54" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="116" y="115" font-size="11" font-weight="600" text-anchor="middle" fill="var(--accent)">Byte 1（前缀 1110 → 共3字节）</text>
  <text x="116" y="136" font-size="13" font-weight="700" font-family="monospace" text-anchor="middle" fill="var(--ink)">1110 0100 = 0xE4</text>
  <rect x="228" y="96" width="184" height="54" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="320" y="115" font-size="11" font-weight="600" text-anchor="middle" fill="var(--muted)">Byte 2（续字节前缀 10）</text>
  <text x="320" y="136" font-size="13" font-weight="700" font-family="monospace" text-anchor="middle" fill="var(--ink)">10 111000 = 0xB8</text>
  <rect x="432" y="96" width="184" height="54" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="524" y="115" font-size="11" font-weight="600" text-anchor="middle" fill="var(--muted)">Byte 3（续字节前缀 10）</text>
  <text x="524" y="136" font-size="13" font-weight="700" font-family="monospace" text-anchor="middle" fill="var(--ink)">10 101101 = 0xAD</text>
</svg>
<figcaption>图 1：UTF-8 首字节长度前缀、续字节 10xxxxxx 约束及 U+4E2D → E4 B8 AD 编码过程</figcaption>
</figure>

<div class="worked-example" markdown="1">
<div class="example-label">例题 · UTF-8 双向编码实战（'A'、'你' 与解码反推）</div>

1. **编码 `'A'`（`U+0041`）**：落在 `U+0000–U+007F`（1 字节），`0x41 = 0100 0001`，正好满足 `0xxxxxxx`，直接输出 **`0x41`**（与 ASCII 完全相同）。
2. **编码 `'你'`（`U+4F60`）**：落在 `U+0800–U+FFFF`（3 字节）。`0x4F60 = 0100 1111 0110 0000`，按 `4 + 6 + 6` 拆为 `0100 | 111101 | 100000`，填入 `1110xxxx 10xxxxxx 10xxxxxx` 得 `11100100 10111101 10100000` = **`E4 BD A0`**。
3. **反向解码 `E4 BD A0`**：首字节 `0xE4 = 11100100` 以 `1110` 开头（读 3 字节，负载 `0100`），提取两个续字节低 6 位 `111101` 与 `100000` 拼回 16 位 `0100 1111 0110 0000 = U+4F60` → `'你'`。

</div>

<details class="deep-dive">
<summary>深度剖析：UTF-16 代理对（Surrogate Pairs）、字节序 BOM 与 UTF-8 禁用过长编码</summary>
<ul>
  <li><strong>UTF-16 与代理对</strong>：UTF-16 对 BMP 内字符（<code>U+0000–U+FFFF</code>）使用定长 2 字节；对于辅助平面字符（如 <code>U+1F602</code>），先减去 <code>0x10000</code> 得 20 比特，拆成高 10 位与低 10 位，分别加上 <code>0xD800</code>（高代理区 <code>D800–DBFF</code>）和 <code>0xDC00</code>（低代理区 <code>DC00–DFFF</code>），组成 4 字节代理对。</li>
  <li><strong>字节序（Endianness）与 BOM</strong>：UTF-16/UTF-32 以 2 字节或 4 字节为基本单元，在内存中存在大端（Big-Endian，高字节在前）与小端（Little-Endian，低字节在前）之分，文件常在开头加 <strong>BOM（U+FEFF）</strong> 区分（<code>FE FF</code> 为 UTF-16BE，<code>FF FE</code> 为 UTF-16LE）。而 UTF-8 以单字节为单元，天然不存在字节序问题。</li>
  <li><strong>最短形式原则（拒绝过长编码 Overlong Encoding）</strong>：UTF-8 规定每个码点必须使用能容纳它的<strong>最短字节数</strong>。例如 <code>'/' (U+002F)</code> 必须用 1 字节 <code>0x2F</code>，若强行填入 2 字节模板写成 <code>0xC0 0xAF</code> 会被严格解码器拒绝——否则攻击者可利用过长编码绕过只拦截单字节 <code>'/'</code> 的路径安全检查。</li>
</ul>
</details>

## 5. 文本文件存储、换行符差异与端到端链路

在实际文本文件（`.txt`、`.csv`、`.html`、`.xml`、`.json`）中，字节总数取决于**字符数、编码方案与具体字符分布**。因此**字符数 ≠ 字节数**：在 UTF-8 中，`"Hello"` 含 5 个 ASCII 字符占 **`5` 字节**，而 `"你好"` 仅 2 个字符却占 **`6` 字节**（每个汉字 3 字节）。

除了可见文字，文本还包含**换行控制字符**：Unix / Linux / 现代 macOS 使用 **LF（`\n`, `0x0A`）**，Windows 使用 **CRLF（`\r\n`, `0x0D 0x0A`）**，经典 Mac 系统曾用 **CR（`\r`, `0x0D`）**。跨操作系统交换文本文件时，若未做行尾转换，可能导致整篇文本挤成一行或出现 `^M` 符号。

从你在键盘敲下 `"你好"` 到屏幕上显示出来，完整链路经过四次映射：`键盘输入 → 字符序列 → Unicode 码点 (U+4F60 U+597D) → UTF-8 编码 (E4 BD A0 E5 A5 BD) → 磁盘/网络字节 → UTF-8 解码 → 字形渲染显示`。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 计算混合文本文件 "Hello, 你好!\r\n" 在三种 UTF 编码下的精确字节数</div>

逐字符拆解该文本：`H, e, l, l, o, ,, 空格, !, \r, \n` 共 **10 个 ASCII 字符**（含 `CRLF` 2 个控制符），外加 `你, 好` **2 个汉字**，合计 **12 个字符**：

- **UTF-8**：`10 × 1 + 2 × 3` = **`16` 字节**。
- **UTF-16（无 BOM）**：12 个字符全位于 BMP，`12 × 2` = **`24` 字节**。
- **UTF-32（无 BOM）**：固定每字符 4 字节，`12 × 4` = **`48` 字节**。

</div>

<details class="deep-dive">
<summary>误区排查：字符编码四大高频认知陷阱</summary>
<ol>
  <li><strong>误区“Unicode 是一种字节编码”</strong>：Unicode 定义字符集与码点，UTF-8/16/32 才是字节编码规则。</li>
  <li><strong>误区“一个字符永远占 1 个字节”</strong>：仅在标准/扩展 ASCII 中成立；UTF-8 随字符占 1–4 字节。</li>
  <li><strong>误区“ASCII 与 UTF-8 互不兼容”</strong>：UTF-8 刻意把前 128 个码点设计成与标准 ASCII 完全同字节。</li>
  <li><strong>误区“拿到字节就能自动确定字符”</strong>：没有外部编码声明或 BOM 时，程序只能靠上下文猜测，猜错即成乱码。</li>
</ol>
</details>
