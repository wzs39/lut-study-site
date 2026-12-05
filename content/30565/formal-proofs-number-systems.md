---
id: 30565/formal-proofs-number-systems
course_id: '30565'
slug: formal-proofs-number-systems
chapter: 第 2 章 证明、函数与基数
order: 5
archetype: stem
quality: migrated
title: 第 4 讲 · 一阶逻辑、三类证明与数系进制
subtitle: First-Order Logic, Three Proof Types and Number Systems
tldr: 前置：前3讲的任意元素法、真值与蕴含
prerequisites:
- 已掌握「数学 A」前面章节核心内容
outcomes:
- 能正确否定量词并说明变量依赖顺序。
- 能完成直接、逆否、反证三类证明并定位逻辑漏洞。
- 能双向转换进制，解释除二取余为何逆序读。
- 能固定全集顺序，用0/1向量表示子集并做逐位运算。
exam_points:
- tier: warn
  title: 以下为本站学习建议，不是教师保证的考点或评分细则
  detail: 以下为本站学习建议，不是教师保证的考点或评分细则。
- tier: warn
  title: 基础：量词否定、三类证明骨架、位值展开、除二取余和位向量
  detail: 基础：量词否定、三类证明骨架、位值展开、除二取余和位向量。
- tier: warn
  title: 易错：量词只翻一半；把逆命题当逆否；反证不指出矛盾；约去零因子；从n²=2k直接说n偶；余数正序读
  detail: 易错：量词只翻一半；把逆命题当逆否；反证不指出矛盾；约去零因子；从n²=2k直接说n偶；余数正序读；数字串无底数。
- tier: warn
  title: 迁移：逻辑量词能说明算法输入与存在性，集合位图连接第12讲布尔矩阵。先掌握证明义务，再增加技巧
  detail: 迁移：逻辑量词能说明算法输入与存在性，集合位图连接第12讲布尔矩阵。先掌握证明义务，再增加技巧。
practice:
- id: q1
  prompt: 用直接证明证明：若 A ⊆ B 且 B ⊆ C，则 A ⊆ C。
  hint: 从A中任取同一个元素，连续使用两个包含定义。
  answer: 假设A⊆B且B⊆C。任取x∈A，由第一个包含得x∈B，再由第二个包含得x∈C。因此每个A成员都属于C，故A⊆C。整个过程未选定某个特殊x；A为空时也没有反例，不需额外非空条件。
- id: q2
  prompt: 用逆否证明证明：若 x² 是偶数（x ∈ Z），则 x 是偶数。
  hint: 将目标改成“x奇⇒x²奇”，使用整数奇数定义。
  answer: 取任意x∈Z。假设x不是偶数，则x=2k+1（k∈Z）。计算x²=4k²+4k+1=2(2k²+2k)+1，括号内为整数，所以x²奇，不是偶数。该式证明原命题的逆否，从而原命题成立；不是只证明了逆命题。
- id: q3
  prompt: 用反证法证明：不存在整数 x, y 使 x² − 9y = 3。
  hint: 先看平方模3的余数，推出x被3整除，再代回原式。
  answer: 假设存在整数x,y使x²−9y=3。则x²=9y+3是3的倍数。整数除3余0、1、2，平方余数分别为0、1、1，因此只有余0可能，写x=3k。代回得9k²−9y=3，即3(k²−y)=1。左侧是3的整数倍，右侧不是，矛盾。所以不存在整数解。模3初检只得必要条件，真正矛盾在代回后的模9或上式。
- id: q4
  prompt: 把 238510 写成二进制，把 1011 1110₂ 写成十进制与十六进制。
  hint: 先辨认238510的底数歧义；逐位回代，而不是信任旧数字串。
  answer: 原题保留“238510”写法，但缺少底数下标。按字面十进制整数238510解释，正确二进制为111010001110101110₂；其非零位为2¹⁷+2¹⁶+2¹⁵+2¹³+2⁹+2⁸+2⁷+2⁵+2³+2²+2¹=238510。若原意是2385₁₀被压平，则对应100101010001₂=2048+256+64+16+1=2385；应先向题面原版核对下标。本轮不擅改已有题面，解析同时注明两种读法。 第二项没有歧义：10111110₂=128+32+16+8+4+2=190₁₀。四位一组1011/1110分别为B/E，因此为BE₁₆。旧答案111010001111011110₂实际为238558，已纠正。
- id: q5
  prompt: 设 U = {p, q, r, s}，V = (p, q, r, s)，A = {p, r}。写出 V_A，并用逐位运算求 A∁ 的向量。
  hint: 坐标对应p,q,r,s；补集只翻固定4位。
  answer: A含p,r，所以V_A=(1,0,1,0)。A∁相对于U={p,q,r,s}是{q,s}，向量为(0,1,0,1)，恰为逐位非。若把顺序改成(q,p,r,s)，A向量将为(0,1,1,0)，所以顺序是表示定义的一部分，不是可省略标签。
- id: q6
  prompt: 否定整数命题“对所有n，存在整数m使m>n”，并说明否定式为何为假。
  hint: 全称与存在按原顺序各翻转，并否定不等式。
  answer: 否定为∃n∈Z∀m∈Z（m≤n）。若这样的n存在，取m=n+1便违背m≤n，所以否定式为假。原命题可直接给见证m=n+1证明。新题追加第6题，不改变旧5题顺序。
glossary:
- en: predicate / domain
  zh: 谓词 / 论域
  note: 变量允许取哪些对象
- en: universal / existential quantifier
  zh: 全称 / 存在量词
  note: 任意元素 / 明确见证
- en: direct proof
  zh: 直接证明
  note: 从A到C
- en: contraposition
  zh: 逆否证明
  note: 从¬C到¬A
- en: contradiction
  zh: 反证
  note: 指出与哪个条件冲突
- en: sound proof
  zh: 可靠证明
  note: 前提恰当且推理有效
- en: positional notation / base
  zh: 位值制 / 底数
  note: 位权为b的幂
- en: quotient / remainder
  zh: 商 / 余数
  note: N=2q+r且r为0或1
- en: bit vector
  zh: 位向量
  note: 固定长度与坐标顺序
sources:
- file: 04-lesson.pdf
  pages: p2–p6
  note: 真值表复习（五种运算符）、S 的两种排版、课堂练习 xor 展开
- file: 04-lesson.pdf
  pages: p7–p12
  note: 第 4 周学习目标、一阶逻辑记号（谓词、∃、∀）、A ⊆ B 的逻辑写法、量词否定
- file: 04-lesson.pdf
  pages: p14–p17
  note: 为什么需要证明、数学事实的形式、好证明的三条标准、读证明的收益
- file: 04-lesson.pdf
  pages: p19–p24
  note: 两个模型问题（Goldbach、Euclid）、直接证明的结构与集合范例
- file: 04-lesson.pdf
  pages: p26–p30
  note: 逆否证明的结构与真值表、n⁹ 为奇的范例、Ex1–Ex3
- file: 04-lesson.pdf
  pages: p32–p35
  note: 反证法的两种形式、2x+6y=1、√2 无理、棋盘染色
- file: 04-lesson.pdf
  pages: p39–p43
  note: 计数、象形、罗马、十进制、位值制、二进制与十六进制示例
- file: 04-lesson.pdf
  pages: p45–p46
  note: 二进制按权展开、1001 1110 = 158、术语来源与底数记号
- file: 04-lesson.pdf
  pages: p47–p49
  note: 0/1 向量表示子集、逐位 ∧ ∨ ¬ 实现集合运算
- file: 04-lesson.pdf
  pages: p51–p52
  note: 除二取余算法（152 例）、Ex6–Ex8 进制计算
- file: 05-exercise.pdf
  pages: Ex3、Ex4
  note: 判断证明是否 sound、整除的传递性直接证明
- file: （跳过）
  pages: p8–p9、p13、p16、p21、p25、p31、p37–p38
  note: 目录页与课堂讨论页，内容已并入正文
---

## 从逻辑义务到可靠计算

### 1. 谓词与量词：先声明论域

谓词P(x)含待赋值变量，例如x为整数时“x为偶数”。∀x∈D，P(x)要求D中每个元素都满足；∃x∈D，P(x)要求至少一个见证。写A⊆B可用∀x（x∈A⇒x∈B），也可写∀x∈A，x∈B。空论域的全称为真、存在为假，仍与第2讲空族逻辑一致。

量词否定：¬∀x∈D P(x) ⇔ ∃x∈D ¬P(x)，¬∃x∈D P(x) ⇔ ∀x∈D ¬P(x)。翻转量词且否定谓词，不能只做一半。“并非所有石头是绿色”只要求有一块非绿石头；“没有石头是绿色”要求所有石头非绿，含义不同。自然语言有歧义时写出公式。

<details class="deep-dive" markdown="1">
<summary>量词顺序的完整例证</summary>

整数上∀x∃y（y>x）为真：任给x，取y=x+1。这里y允许依赖x。∃y∀x（y>x）为假：若先固定y，再取x=y，要求y>y而矛盾。第二式的否定是∀y∃x（y≤x），对每个y取x=y即可证明。不能把“每个人各有一个选择”误读成“有同一个选择适合所有人”。

</details>

### 2. 三类证明的起点与终点

| 目标A⇒C | 允许暂时假设 | 必须到达 |
| --- | --- | --- |
| 直接证明 | A | C |
| 逆否证明 | ¬C | ¬A |
| 反证法 | A且¬C | 明确矛盾，例如0=1 |

对没有额外假设的命题C，反证法只需假设¬C。逆否法与“证逆命题C⇒A”不同。证明技巧是尝试路线，并无“遇到不存在一定只能反证”的硬规则；先把条件展开再判断哪条路线能推进。

### 3. 直接证明：把定义中的整数见证写出来

<details class="deep-dive" markdown="1">
<summary>证明整数整除传递性（对照05-exercise-solutions第4题）</summary>

设a,b,c∈Z，假设a|b且b|c。由定义存在k,m∈Z，使b=ka且c=mb。因此c=m(ka)=(mk)a。由于mk仍为整数，按整除定义得到a|c。证明没有除以a或b，因此即使其中有0也不引入除零漏洞。关键是说明倍数系数属于整数，而不只是写c/a=某表达式。

</details>

### 4. 逆否证明：用否定后更容易展开的定义

<details class="deep-dive" markdown="1">
<summary>证明若n²为偶数，则n为偶数</summary>

取任意整数n，改证n非偶数⇒n²非偶数。整数非偶数即奇数，所以存在k∈Z使n=2k+1。于是n²=(2k+1)²=4k²+4k+1=2(2k²+2k)+1，括号内为整数，故n²为奇数。逆否命题成立，因此原命题成立。若直接写n²=2k再开平方，并不能说明n是2的整数倍。

</details>

### 5. 反证法：矛盾必须落到已知条件上

<details class="deep-dive" markdown="1">
<summary>√2无理的完整证明</summary>

假设√2有理，取既约表示√2=a/b，其中a,b为互素整数且b≠0。平方得a²=2b²，故a²偶。由上面已证明的引理，a偶，写a=2k。代入得4k²=2b²，所以b²=2k²为偶；再用引理得b偶。于是a,b均可被2整除，与互素假设矛盾。因此√2无理。若一开始不要求既约，最后“两者都偶”就不是矛盾。

</details>

<details class="deep-dive" markdown="1">
<summary>审查假证明：从a=b推出2=1</summary>

若a=b，则a²=ab，减去b²可写(a−b)(a+b)=b(a−b)。此时a−b=0，不能除掉这个因子；约分所得a+b=b没有合法依据。反例取a=b=1，原等式0=0成立，约分后2=1不成立，精确定位非法步骤。审查时从第一处不保真变形开始，而不只说最终结论荒谬。

</details>

### 6. 位值制：数字串必须与底数一起读

b进制（b≥2）的每位d_i必须满足0≤d_i<b，数字串d_k…d₀表示Σd_i b^i。十进制、二进制、十六进制分别取b=10,2,16。十六进制用A至F表示10至15。罗马数字等历史记数法并不遵循同一位值规则，不能机械按位权展开。

二进制1011₂=1·8+0·4+1·2+1=11₁₀。二进制转十六进制，从最低位向左每4位一组，必要时最高组补0，因为16=2⁴。补前导0不改数值，但在固定长度位图中长度仍有意义。

<details class="deep-dive" markdown="1">
<summary>除二取余为什么从下往上读？</summary>

任意非负整数N有N=2q+r，其中r∈{0,1}，因此r正是最低位。对q重复：q=2q₁+r₁，代入得N=4q₁+2r₁+r，下一次余数是高一位。一直到商为0，依序得到的是从低位到高位的数字，所以书写需逆序。N=0需单独写0，而不是空串。余数小于2且商严格减小，保证非负整数过程终止。

</details>

### 7. 有序全集让集合成为位图

固定U={u₁,…,u_n}及顺序V=(u₁,…,u_n)，定义V_A第i位为1当且仅当u_i∈A。A∩B对应逐位且，A∪B对应逐位或，A∁对应固定n位逐位取反，A∆B对应xor。若两张位图采用不同元素顺序，直接运算会把不同对象当作同一坐标。

<figure class="diagram">
<svg aria-labelledby="bitmap-proof-title bitmap-proof-desc" role="img" style="max-width:100%;height:auto" viewbox="0 0 600 255" xmlns="http://www.w3.org/2000/svg"><title id="bitmap-proof-title">同一全集顺序下的集合位图</title><desc id="bitmap-proof-desc">列按p、q、r、s固定。A位图1010，B位图0110，交集0010，并集1110。每列表示同一元素，不能调换后直接运算。</desc><rect fill="var(--surface-alt)" height="247" stroke="#334155" width="592" x="4" y="4"></rect><g fill="var(--ink)" font-size="20" text-anchor="middle"><text x="65" y="40">集合</text><text x="230" y="40">p</text><text x="330" y="40">q</text><text x="430" y="40">r</text><text x="530" y="40">s</text><text x="65" y="85">A</text><text x="230" y="85">1</text><text x="330" y="85">0</text><text x="430" y="85">1</text><text x="530" y="85">0</text><text x="65" y="130">B</text><text x="230" y="130">0</text><text x="330" y="130">1</text><text x="430" y="130">1</text><text x="530" y="130">0</text><text x="65" y="175">A∩B</text><text x="230" y="175">0</text><text x="330" y="175">0</text><text x="430" y="175">1</text><text x="530" y="175">0</text><text x="65" y="220">A∪B</text><text x="230" y="220">1</text><text x="330" y="220">1</text><text x="430" y="220">1</text><text x="530" y="220">0</text></g><path d="M170 15V235M15 52H580" stroke="var(--muted)"></path></svg>
<figcaption>固定列就是固定对象身份；并集与交集可直接由本讲真值规则逐列计算。</figcaption>
</figure>

已读取本机归档文字：04-lesson.pdf.txt、05-exercise-solutions.pdf.txt。下面的展开证明、SVG及新增题为本站编写，不冒充官方新增题或考试承诺；抽取文字无法复原的原图不作逐页已核验声明。

## 例题：有理由的每一步

例1：将课件的152₁₀转换成二进制，并回代。

<details class="deep-dive" markdown="1">
<summary>除二表与回代</summary>

| 被除数 | 商 | 余数 |
| --- | --- | --- |
| 152 | 76 | 0 |
| 76 | 38 | 0 |
| 38 | 19 | 0 |
| 19 | 9 | 1 |
| 9 | 4 | 1 |
| 4 | 2 | 0 |
| 2 | 1 | 0 |
| 1 | 0 | 1 |

余数逆读10011000₂。回代128+16+8=152，故正确。这与归档04-lesson的152例一致。

</details>

例2：证明正直角三角形两直角边a,b与斜边c满足a+b>c。

<details class="deep-dive" markdown="1">
<summary>反证法与平方条件</summary>

a,b,c是正长度。假设a+b≤c，因为两侧均非负，平方保序：(a+b)²≤c²。展开a²+2ab+b²≤c²，再代勾股定理a²+b²=c²，得2ab≤0；但a,b>0给2ab>0，矛盾。若允许a或b为0，就不再是此处非退化三角形，严格不等式也可能失败。对应归档05-exercise-solutions第5题。

</details>

例3：否定“每个整数n都有一个偶整数m大于n”，并判断原命题。

<details class="deep-dive" markdown="1">
<summary>先保持顺序再翻转</summary>

原式∀n∈Z∃m∈Z（2|m 且 m>n）。否定为∃n∈Z∀m∈Z（2∤m 或 m≤n）。原命题为真：任给n，取m=2(|n|+1)，它是偶数，若n≥0则m−n=n+2>0；若n<0则m>0>n。于是不存在否定式所需的n。注意否定合取时还要用德摩根律。

</details>

## 写完后的检查

- 论域、变量依赖与量词顺序是否明确？
- 当前是在证明A⇒C、¬C⇒¬A还是假设A且¬C？
- 每个整数倍、非零除数、平方条件是否写出？
- 矛盾是否真实违反了一个已声明条件？
- 进制是否标底数，余数是否逆读，能否回代？
- 位向量是否使用同一有序全集和固定长度？
