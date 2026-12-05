---
id: 30565/cardinality-countable-sets
course_id: '30565'
slug: cardinality-countable-sets
chapter: 第 2 章 证明、函数与基数
order: 7
archetype: stem
quality: migrated
title: 第 6 讲 · 基数、可数集与对角线法
subtitle: Cardinality, Countable Sets and Diagonalisation
tldr: 前置：函数、单射、满射、逆函数
prerequisites:
- 已掌握「数学 A」前面章节核心内容
outcomes:
- 用双射定义等势，区分可数无限与至多可数。
- 构造N₀与Z、偶数集及N₀×N₀之间的双射。
- 解释满房旅馆如何接纳有限或可数客人。
- 用对角构造证明P(N₀)与(0,1)不可数，并说明集合的严格比较依据。
- 从定义核验[0,1]与(0,1)等势的分段映射。
exam_points:
- tier: warn
  title: 此处是本站学习建议，不是考试范围或分值承诺
  detail: 此处是本站学习建议，不是考试范围或分值承诺。
- tier: warn
  title: 基础：双射构造与逆验证；明确N₀编号；可数枚举；对角线矛盾
  detail: 基础：双射构造与逆验证；明确N₀编号；可数枚举；对角线矛盾。
- tier: warn
  title: 易错：枚举序列与公式错位；满射只证明了非小却声称严格大；无限旅馆比喻省略房号分区；小数对角未排双表示
  detail: 易错：枚举序列与公式错位；满射只证明了非小却声称严格大；无限旅馆比喻省略房号分区；小数对角未排双表示；把连续/密集误当基数大小；将有限/可数集合的显式选择推广到任意集合而忽视选择公理。
- tier: warn
  title: 进阶：证明N₀²的显式双射，或逐步追踪区间分段双射的像集
  detail: 进阶：证明N₀²的显式双射，或逐步追踪区间分段双射的像集。
practice:
- id: q1
  prompt: '判断 f: R → R、f(x) = 2x + 1 的单射与满射性，并求逆。'
  hint: 把“同像则同输入”和“任取目标构造原像”分开验证。
  answer: 由f(x₁)=f(x₂)得2x₁+1=2x₂+1，故x₁=x₂，f单射。任取y∈R，取x=(y−1)/2∈R，则f(x)=y，f满射。因此f双射且f⁻¹(y)=(y−1)/2。复合核验：f⁻¹(f(x))=x，f(f⁻¹(y))=y。
- id: q2
  prompt: 证明 N 与 Z 基数相同（构造双射）。
  hint: 先明确N采用0起点，再检查你的公式和枚举顺序一一对应。
  answer: 按N₀={0,1,…}定义f(0)=0，f(2k−1)=k、f(2k)=−k（k≥1）。正整数k的唯一原像是2k−1；负整数−k的唯一原像是2k；0的唯一原像为0。故单射且满射。注意这一定义产生0,1,−1,2,−2,…；不要与相反奇偶分段的另一种枚举公式混用。
- id: q3
  prompt: '判断 g: [0, ∞[ → [0, ∞[、g(x) = x² 是否为双射，并求逆。'
  hint: 非负定义域排除负根；对任意目标写出非负原像。
  answer: 若x₁²=x₂²且x₁,x₂≥0，则(x₁−x₂)(x₁+x₂)=0；若和为0两者同为0，否则差为0，因此x₁=x₂，单射。任取y≥0，取x=√y≥0，有g(x)=y，满射。逆函数g⁻¹(y)=√y；非负约束是唯一性的关键。
- id: q4
  prompt: 说明为什么“存在满射 P(N) → N”意味着 P(N) 不比 N 小。
  hint: 先解释满射对应的基数比较方向，再区分“不小于”和“严格大于”。
  answer: 在本讲比较约定中，若有满射q:P(N₀)→N₀，则每个自然数都至少由一个子集映到，故P(N₀)基数不小于N₀。具体可见满射q(A)=|A|（A有限）或0（A无限），有限A到N₀每个n都有见证{0,…,n−1}，n=0时见证∅。但“非小”本身不是严格大于。另有单射i:N₀→P(N₀)，i(n)={n}；Cantor对角证明不存在N₀→P(N₀)满射，因而不存在双射，故P(N₀)严格大于N₀。
- id: q5
  prompt: 用对角线法证明区间 (0, 1) 内的实数不可数（写出构造思路即可）。
  hint: 假设存在完整清单；每行第n位制造一个不同的新数，并处理小数双表示。
  answer: 假设存在清单x₀,x₁,…，每个用不以无限9结尾的十进制展开表示。令y第n位为：若x_n第n位是1则取2，否则取1。于是y=0.y₀y₁…位位只含1、2，确在(0,1)且展开唯一。对任意n，y与x_n第n位不同，所以y不在清单，矛盾。
glossary:
- en: cardinality
  zh: 基数
  note: 有限时为元素个数；无限时以映射比较
- en: bijection / equipotent
  zh: 双射 / 等势
  note: 一一且覆盖，定义同样大小
- en: countably infinite
  zh: 可数无限
  note: 本讲与N₀双射
- en: at most countable
  zh: 至多可数
  note: 有限或可数无限
- en: injection / surjection
  zh: 单射 / 满射
  note: 至多一个原像 / 至少一个原像
- en: diagonal argument
  zh: 对角线论证
  note: 构造第n位不同于第n行
- en: power set
  zh: 幂集
  note: P(A)为A的所有子集
- en: Hilbert hotel
  zh: 希尔伯特旅馆
  note: 用房间重编号安排可数来客
sources:
- file: 06-lesson.pdf
  pages: p5–p11
  note: 函数的实践含义、国籍与学号两例、C 与 Python 的对照、定义函数的三要素
- file: 06-lesson.pdf
  pages: p12–p16
  note: 单射/满射/双射回顾、单射与满射的证明策略、Ex1–Ex4、复合例
- file: 06-lesson.pdf
  pages: p18–p19
  note: 逆函数的双向检验、√(x²) = |x| 的反例
- file: 06-lesson.pdf
  pages: p22–p27
  note: '元素个数 #A、Ex5、用双射定义基数、可数/不可数、Cantor、密度与基数的区别'
- file: 06-lesson.pdf
  pages: p29–p34
  note: Hilbert 旅馆的两次扩容、可数集对并与积的封闭性
- file: 06-lesson.pdf
  pages: p36–p43
  note: 实数不可列表、不可数的定义与常见例子、两种证明策略、B(N) 的对角化证明、Cantor–Schröder–Bernstein 与选择公理
- file: 07-exercise.pdf
  pages: Ex1、Ex2
  note: 字符串拼接函数的单射/满射、置换与双射练习
- file: （跳过）
  pages: p6–p7、p13–p14、p29–p33
  note: 课堂活动与故事页，结论已并入正文
- file: （补充拓展）
  pages: —
  note: 本站严格展开N₀×N₀枚举、Cantor对角与十进制无双表示构造、Hilbert三巴士映射和区间双射；新增可访问对角SVG。旧5题题干/顺序保留。
---

## 定义、构造与不可数证明

### 1. 集合大小的定义

有限集合A的基数|A|是其不同元素个数。若存在双射f:A→B，称A与B等势，写A≈B；对有限集这与元素个数相同一致。无限时不靠“稠密”“区间更长”比较，而看映射。

本讲约定可数无限是与N₀存在双射的集合；至多可数包括有限集与可数无限集。课件有时把“countable”专指可数无限，需由上下文分辨。若存在单射A→B，记A基数不大于B；若存在满射A→B，记A基数不小于B（本课讲义的比较约定）。这不要求能给所有任意集合同时选原像；本讲具体构造会明确写出选择。

### 2. 无限集合也可以与真子集等势

<details class="deep-dive" markdown="1">
<summary>N₀与正偶数双射</summary>

f:N₀→E，令f(n)=2n+2，其中E={2,4,6,…}。若f(m)=f(n)，消去2并得m=n，故单射；任取E中2k（k≥1），令n=k−1≥0，f(n)=2k，故满射。这里“整体与真子集一样大”不违反有限集直觉，因为有限集不能用这种方法与真子集双射。

</details>

### 3. N₀与Z：交错枚举的双射

把整数按0,1,−1,2,−2,…排列。定义f(0)=0；对k≥1，f(2k−1)=k、f(2k)=−k。每个正整数k只在位置2k−1出现，每个负整数−k只在位置2k出现，0只在位置0出现，因此每个整数恰有一个原像。这同时证明单射和满射；逆映射为f⁻¹(0)=0，f⁻¹(k)=2k−1、f⁻¹(−k)=2k。

公式必须与序列匹配。若写偶数n→n/2、奇数n→−(n+1)/2，会得到0,−1,1,−2,2,…而非上面交错顺序；虽然那也能形成另一种双射，但两种定义不能混写。

### 4. 可数对有限并与乘积封闭

<details class="deep-dive" markdown="1">
<summary>对角枚举N₀×N₀并证明不漏项</summary>

按m+n=d分层：和为0的一对(0,0)；和为1的(0,1),(1,0)；依此类推。每层有限，层号d最终会到达任意给定(m,n)，因为d=m+n。因此所有有序对可列出。沿每条反斜对角线固定从小m到大m的顺序不会重复，故得到可数枚举；可删去有限个前项获得N₀到N₀²的双射。

也可写闭式双射N₀²→正整数：先令s=m+n，再令T_s=s(s+1)/2，位置T_s+m+1。固定s时m=0,…,s恰占连续的s+1个新位置，三角数区间互不重叠且覆盖正整数。若目标坚持是N₀，只需将位置减1。

</details>

### 5. Hilbert旅馆：明确客人与房间映射

房间R₁,R₂,…已满，新来一位时将原客人n搬到Rₙ₊₁，空出R₁。新来一辆可数巴士A₁,A₂,…时，将原客人n搬到R₂ₙ，再安排Aₙ住R₂ₙ₋₁；偶数房与奇数房不相交且覆盖全部正整数房间。

<details class="deep-dive" markdown="1">
<summary>原客人与3辆无限巴士同时到达</summary>

设原客人Oₙ，三辆车旅客Aₙ,Bₙ,Cₙ，n≥1。把Oₙ移到R₄ₙ；Aₙ住R₄ₙ₋₃，Bₙ住R₄ₙ₋₂，Cₙ住R₄ₙ₋₁。每个正整数余数模4恰属一类，且各公式对n≥1产生该类所有房间。因此没有冲突也没有空房。无限旅馆比喻依赖可数无限房间及可搬动客人，不表示有限旅馆也能容纳更多人。

</details>

### 6. Cantor对角线：幂集不可与N₀双射

P(N₀)是N₀所有子集组成的集合。每个子集可用0/1序列表示：第n位为1当且仅当n属于该子集。

<details class="deep-dive" markdown="1">
<summary>完整证明P(N₀)不可数</summary>

反设存在满射s:N₀→P(N₀)，即每个子集都在清单某一行。构造D={n∈N₀:n∉s(n)}。由于s声称满射，存在k使s(k)=D。于是k∈D当且仅当k∉s(k)，而s(k)=D使它等价于k∉D，矛盾。故不存在从N₀到P(N₀)的满射，也不存在双射。

另一方面，n↦{n}是从N₀到P(N₀)的单射，所以N₀不大于P(N₀)；二者不等势，因此P(N₀)严格大于N₀。这里不需要把“没有单射P(N₀)→N₀”当作已证前提，也不从任意集合的满射随意选原像。

</details>

<figure class="diagram">
<svg aria-labelledby="cantor6-title cantor6-desc" role="img" style="max-width:100%;height:auto" viewbox="0 0 650 315" xmlns="http://www.w3.org/2000/svg"><title id="cantor6-title">对角线翻转产生清单之外的二进制序列</title><desc id="cantor6-desc">假想清单的前四行依次是0101、1110、0011、1000。彩色描边和对角文字标出每行第n位。新序列将这些对角位逐一翻转为1001，因此与第0至第3行分别在相应位置不同；无限情形对每一行同理。</desc><rect fill="var(--surface-alt)" height="305" stroke="#334155" width="642" x="4" y="4"></rect><g fill="var(--ink)" font-size="18" text-anchor="middle"><text x="120" y="35">行 / 位</text><text x="230" y="35">0</text><text x="310" y="35">1</text><text x="390" y="35">2</text><text x="470" y="35">3</text><text x="120" y="82">s₀</text><text x="120" y="127">s₁</text><text x="120" y="172">s₂</text><text x="120" y="217">s₃</text><text x="120" y="275">s新（翻转）</text></g><g fill="var(--ink)" font-size="20" text-anchor="middle"><text x="230" y="82">0</text><text x="310" y="82">1</text><text x="390" y="82">0</text><text x="470" y="82">1</text><text x="230" y="127">1</text><text x="310" y="127">1</text><text x="390" y="127">1</text><text x="470" y="127">0</text><text x="230" y="172">0</text><text x="310" y="172">0</text><text x="390" y="172">1</text><text x="470" y="172">1</text><text x="230" y="217">1</text><text x="310" y="217">0</text><text x="390" y="217">0</text><text x="470" y="217">0</text><text x="230" y="275">1</text><text x="310" y="275">0</text><text x="390" y="275">0</text><text x="470" y="275">1</text></g><g fill="none" stroke-width="3"><rect height="38" stroke="#b91c1c" width="40" x="210" y="54"></rect><rect height="38" stroke="#1d4ed8" width="40" x="290" y="99"></rect><rect height="38" stroke="#15803d" width="40" x="370" y="144"></rect><rect height="38" stroke="#a16207" width="40" x="450" y="189"></rect></g><text fill="#334155" font-size="15" x="520" y="145">各新位与对应行不同</text></svg>
<figcaption>图示前4位；证明对无限清单的每个索引n都翻转第n位，有限图只是展示规则。</figcaption>
</figure>

### 7. (0,1)的安全十进制对角构造

<details class="deep-dive" markdown="1">
<summary>避免二进制/十进制双表示问题</summary>

反设(0,1)中实数可列为x₀,x₁,…。给每个数选定十进制展开，不用以无限9结尾的表示。令第n位y_n在x_n的第n位为1时取2，否则取1，定义y=0.y₀y₁y₂…。y的每位只为1或2，所以y严格在(0,1)，且不以无限0或9结束；十进制表示唯一。对每个n，y第n位不同于x_n，故y≠x_n，矛盾。关键是不能只说二进制取反并“挑一个非终止展开”：双表示可能使序列差异没有落实为不同实数。

</details>

### 8. 闭区间与开区间仍可等势

<details class="deep-dive" markdown="1">
<summary>构造[0,1]到(0,1)的双射</summary>

令C={0}∪{2⁻ᵏ:k∈N₀}={0,1,1/2,1/4,…}。定义f(0)=1/2；对k≥0，f(2⁻ᵏ)=2⁻(k+2)；对x∈[0,1]∖C，令f(x)=x。特殊部分C一一映到D={2⁻ᵏ:k≥1}，其余部分保持恒等并映到(0,1)∖D；两部分目标互不相交且合起来恰为(0,1)。因此f既单射又满射。这个例子用可数改配修补端点差异，不表示区间端点相同。

</details>

本讲也介绍Cantor–Schröder–Bernstein定理：若A、B之间双向各有单射，则存在双射。它可帮助比较基数；不需要在此课件自学范围里展开完整证明。关于任意集合的满射比较和选择公理，结论可能依赖额外公理，不能把有限/可数构造无条件推广。

## 例题与完整解法

例1：证明正偶数集合E={2,4,6,…}与N₀等势。

<details class="deep-dive" markdown="1">
<summary>构造、单射、满射</summary>

取f(n)=2n+2。若f(m)=f(n)，则2m+2=2n+2，故m=n。任取E中元素2k（k≥1），取n=k−1即可得到f(n)=2k。双射成立。

</details>

例2：三辆无限巴士到达已满的可数旅馆，给出房间安排。

<details class="deep-dive" markdown="1">
<summary>按模4分配互不重叠房间</summary>

原客人Oₙ住R₄ₙ；Aₙ、Bₙ、Cₙ分别住R₄ₙ₋₃、R₄ₙ₋₂、R₄ₙ₋₁。任意正整数房号除以4的余数唯一确定乘客类别，商唯一确定编号，因此每房恰一位且无空房。

</details>

例3：构造闭区间到开区间的双射。

<details class="deep-dive" markdown="1">
<summary>核对特殊点和固定点</summary>

0↦1/2，1↦1/4，1/2↦1/8，1/4↦1/16，以此类推；其他点保持不变。特殊像恰为所有正的2的负整数次幂；恒等部分避开这些像。因此值域覆盖整个(0,1)，且分支像集不交保证单射。

</details>

## 核验清单

- 双射两方向都证明，或明确证明单射与满射。
- 公式写清定义域、陪域与0起点约定。
- 构造枚举时说明每个对象何时出现、为何不重复。
- 对角线对象属于目标集合，且对每一清单行有可定位差异。
- 严格基数比较要说明不等势，不能只说至少一样大。
- 映射分段时核对分支定义域互斥、像集覆盖且相交为空。
