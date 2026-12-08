---
id: 30565/families-cartesian-relations
course_id: '30565'
slug: families-cartesian-relations
chapter: 第 1 章 集合、关系与逻辑
order: 2
archetype: stem
quality: migrated
title: 第 2 讲 · 集合族、幂集、笛卡尔积与二元关系
subtitle: Families of Sets, Power Sets, Cartesian Products and Binary Relations
tldr: 前置：第1讲的成员、子集、集合相等，以及且/或/非
prerequisites:
- 已掌握「数学 A」前面章节核心内容
outcomes:
- 列幂集并用二进制选择验证2ⁿ。
- 计算集合族的并交，解释空族交集必须指定全集。
- 证明包含的单调/反向规律及族版德摩根律。
- 用投影与缺失配对判定是否为笛卡尔积。
- 在列举、表格、箭头图与有向图间转换。
exam_points:
- tier: must
  title: 以下为学习建议，不构成必考范围或分值承诺
  detail: 以下为学习建议，不构成必考范围或分值承诺。
- tier: warn
  title: 基础：幂集不漏∅；集合族两层成员；有序对按坐标比较；关系表格和箭头互转
  detail: 基础：幂集不漏∅；集合族两层成员；有序对按坐标比较；关系表格和箭头互转。
- tier: warn
  title: 易错：空族与含空集的族混淆；交集随族增加反而缩小；积的一个因子为空时错误反推；仅见投影就判定为积
  detail: 易错：空族与含空集的族混淆；交集随族增加反而缩小；积的一个因子为空时错误反推；仅见投影就判定为积。
- tier: warn
  title: 进阶：逐元素证明族恒等式；解释投影判定的必要性；将布尔表格连接到下一讲关系合成
  detail: 进阶：逐元素证明族恒等式；解释投影判定的必要性；将布尔表格连接到下一讲关系合成。
practice:
- id: q1
  prompt: 设 S = {1, 2, 3}。写出 P(S)，并验证元素个数为 2³。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 按大小分组：0元素子集∅；1元素{1},{2},{3}；2元素{1,2},{1,3},{2,3}；3元素{1,2,3}。因此P(S)={∅,{1},{2},{3},{1,2},{1,3},{2,3},{1,2,3}}，共1+3+3+1=8=2³。别把空集漏掉，也不要把数字1直接作为幂集成员。
- id: q2
  prompt: 设 F = { {1,2}, {2,3}, {1,2,3} }，求 ⋃F 与 ⋂F；再设 G = ∅，求 ⋃G 与 ⋂G（U = {1,2,3}）。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: F的成员有3个集合。并集收任何一个集合含有的成员，得{1,2,3}；交集只有2同时出现在三个集合中，得{2}。G没有成员集合：并集不存在见证，故⋃G=∅；对任意x∈U，没有G成员反驳“所有成员都含x”，所以⋂G=U={1,2,3}。不是“两个结果都为空”。
- id: q3
  prompt: 写出 {a, b} × {1, 2} 与 {1, 2} × {a, b}，它们相等吗？
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 前者={(a,1),(a,2),(b,1),(b,2)}；后者={(1,a),(1,b),(2,a),(2,b)}。把a,b视为与1,2不同的符号，则(a,1)在前者而不在后者，所以不相等；两者均4个元素。这里用具体反例说明一般不交换，但A=B时两积当然相等，不能改写成“永远不相等”。
- id: q4
  prompt: 判断 S = {(1,1), (1,2), (2,1), (2,2), (3,1)} ⊆ {1,2,3}² 是否为笛卡尔积，用投影法说明。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 第一投影S₁={1,2,3}，第二投影S₂={1,2}。若S为一个非空笛卡尔积，因子只能是这两个投影。候选积还包含(3,2)，而原S不含它，故不是笛卡尔积。候选有3·2=6对，S只有5对，也可作为等价的有限大小检验。
- id: q5
  prompt: '设 R = {(x, y) ∈ {1,2,3,4}² : x + y = 5}。用列举法写出 R，并画有向图。'
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 按第一坐标1,2,3,4依次令y=5−x，得到R={(1,4),(2,3),(3,2),(4,1)}。画4个顶点，添加1→4、4→1、2→3、3→2四条箭头，无自环，因为x+x=5无整数解。有向边数是4；若另改成无向表示才是2条边。
- id: q6
  prompt: 令U={1,2,3}，F₁={{1,2}}，F₂={{1,2},{2,3}}。证明族包含后，交集包含方向为何反转，并算出两族的交集。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: F₁⊆F₂。若x∈⋂F₂，就满足F₂里所有集合的条件，因此当然满足较少的F₁条件，故⋂F₂⊆⋂F₁。实际⋂F₂={2}、⋂F₁={1,2}，为严格包含；反向不成立，1就是反例。这是本站新增训练，追加为第6题。
glossary:
- en: family of sets
  zh: 集合族
  note: 成员本身为集合
- en: power set
  zh: 幂集P(S)
  note: 全部子集组成的集合
- en: union / intersection of a family
  zh: 族并 / 族交
  note: 存在 / 对所有
- en: ordered pair / tuple
  zh: 有序对 / 元组
  note: 相等须逐坐标相等
- en: Cartesian product
  zh: 笛卡尔积
  note: 所有跨因子配对
- en: projection
  zh: 投影
  note: 实际出现的第一/第二坐标
- en: binary relation
  zh: 二元关系
  note: 积的任意子集
- en: loop / directed edge
  zh: 自环 / 有向边
  note: (x,x) / 有序对
sources:
- file: 02-lesson.pdf
  pages: p5–p6
  note: 集合论的历史动因：罗素悖论、理发师悖论、ZFC 公理清单
- file: 02-lesson.pdf
  pages: p7–p9
  note: 第 2 周学习目标 1.4–1.5、2.1–2.3、本章目录
- file: 02-lesson.pdf
  pages: p10–p12
  note: '集合族的定义与正反例、子集族定义与 { A ⊆ U : … } 记号、字体约定'
- file: 02-lesson.pdf
  pages: p13–p17
  note: 幂集、族的并与交、空族的结果、四条恒等式 (a)–(d)
- file: 02-lesson.pdf
  pages: p20–p21
  note: 有序对与 n 元组、与集合的性质对照表、扑克牌模型
- file: 02-lesson.pdf
  pages: p22–p25
  note: 笛卡尔积定义、A² 与 R²、Z²、n 元积、R³ 与超立方体顶点
- file: 02-lesson.pdf
  pages: p26–p27
  note: 投影法与判定定理、Ex6–Ex8
- file: 02-lesson.pdf
  pages: p29–p35
  note: 二元关系定义与正反例、表格与箭头图、有向图定义、无向图与简单图
- file: 02-lesson.pdf
  pages: p36
  note: Ex9–Ex11：由箭头图与条件式写关系、画图
- file: 03-exercise.pdf
  pages: 全篇
  note: 集合族判定、族的并与交、笛卡尔积判定、关系的图形表示等练习
- file: （跳过）
  pages: p14、p16、p25、p30
  note: 课堂投票与小组活动页，结论已并入正文
- file: （补充拓展）
  pages: —
  note: 本站展开：族恒等式证明、非空条件反例、投影定理证明、静态SVG缺角图、原5题独立解析与新增第6题；已对照02-lesson及03-exercise-solutions归档文本
---

## 从成员层级到二维配对

### 1. 集合族与幂集：先检查层级

集合族F是成员本身均为集合的集合。固定全集U时，F⊆P(U)表示F的每个成员都是U的子集。区分A∈F（A是族的一个成员）与x∈A（x属于其中一个集合）；不能由x∈A、A∈F推出x∈F。

幂集P(S)={A:A⊆S}收集全部子集，包括∅与S自身。若S={a,b}，P(S)={∅,{a},{b},{a,b}}。它的成员是集合，不是数字a、b。∅作为空族合法；{∅}也合法但含一个集合成员。

<details class="deep-dive" markdown="1">
<summary>为什么有限集合的幂集有2ⁿ个成员？</summary>

设S={s₁,…,s_n}且这些元素两两不同。每个子集A对应长度n的0/1串：第i位为1当且仅当s_i∈A。不同子集至少有一位不同；反向每个0/1串也决定唯一子集。因此建立双射。n位各有2种独立选择，共2ⁿ个。n=0时唯一空串对应唯一子集∅，所以P(∅)={∅}而非∅，大小2⁰=1。

</details>

### 2. 族并、族交与空族

以下固定U，并设F⊆P(U)。族并⋃F={x∈U:存在A∈F使x∈A}；族交⋂F={x∈U:对每个A∈F均有x∈A}。并是“至少一个”，交是“所有”。这比只记“合并/取共同”更能处理边界。

<details class="deep-dive" markdown="1">
<summary>空族为何并为空、交为U？</summary>

F=∅时，族并要求挑到一个A∈∅，没有见证，所以没有成员。族交要求所有族成员均包含x；对任何x∈U，都不存在一个A∈∅来反驳该要求，所以每个x∈U均满足，交为U。这个结论依赖固定U；不能脱离全集宣称存在“所有对象组成的集合”。若F={∅}，则交是∅，因为唯一成员集合已经没有元素，不能与空族混淆。

</details>

### 3. 族增加时：并变大、交变小

<details class="deep-dive" markdown="1">
<summary>证明F₁⊆F₂时⋃F₁⊆⋃F₂且⋂F₂⊆⋂F₁</summary>

第一式：任取x∈⋃F₁，存在A∈F₁使x∈A；由族包含得A∈F₂，因此这个A也见证x∈⋃F₂。第二式：任取x∈⋂F₂，则x属于F₂中每个集合。任取A∈F₁，由F₁⊆F₂得A∈F₂，故x∈A。因A任意，所以x∈⋂F₁。并集使用存在见证，交集使用全称要求，正是方向不同的原因。

例：U={1,2,3}，F₁={{1,2}}，F₂={{1,2},{2,3}}。并从{1,2}扩大为U，交从{1,2}缩小为{2}。不能仅从这个例子推一般结论，前面的成员证明才覆盖所有族。

</details>

<details class="deep-dive" markdown="1">
<summary>族版德摩根律：补集与量词翻转</summary>

令H={A∁:A∈F}，所有补集相对同一U。任取x∈U：x∈(⋂F)∁ ⇔ 并非每个A∈F都含x ⇔ 存在A∈F使x∉A ⇔ x∈⋃H。另有x∈(⋃F)∁ ⇔ 不存在A∈F含x ⇔ 对每个A∈F，x∉A ⇔ x∈⋂H。每步双向成立，所以得到等式。F为空时，前式为U∁=∅，后式为∅∁=U，与空族规则一致。

</details>

### 4. 有序对与笛卡尔积

(a,b)=(c,d)当且仅当a=c且b=d。顺序是定义的一部分；(a,b)一般不等于(b,a)，即使无序集合{a,b}={b,a}。A×B={(a,b):a∈A且b∈B}包含所有允许配对，而非任意挑选几对。若A或B为空，积为空。有限时|A×B|=|A|·|B|；A²=A×A，R²为平面点集，Z²只取整数坐标。

### 5. 投影不是答案，而是唯一候选因子

给定有序对集合S，令S₁={a:存在b使(a,b)∈S}、S₂={b:存在a使(a,b)∈S}。总有S⊆S₁×S₂，但等号可能失败。S非空时，若S=A×B，则其投影恰为A、B，所以只需检验S是否填满S₁×S₂。S为空时也可写成∅×∅，但因子不唯一，不能由空积反推原因子。

<details class="deep-dive" markdown="1">
<summary>完整证明与缺失角反例</summary>

先证总有S⊆S₁×S₂：任取(a,b)∈S，则按投影定义a∈S₁、b∈S₂，所以(a,b)∈S₁×S₂。若S非空且S=A×B，则A、B非空。对任意a∈A，固定b₀∈B，有(a,b₀)∈S，故a∈S₁；反向由投影中一对的第一坐标属于A得S₁⊆A。因此A=S₁；同理B=S₂。

取S={(a,1),(a,2),(b,1)}。两投影为{a,b}与{1,2}，积还应包含(b,2)，但它缺失，所以S不是任何两个集合的笛卡尔积。有限时只比较|S|与|S₁|·|S₂|可用，是因为已知S包含于候选积；一般两个任意集合大小相等并不保证相等。

</details>

<figure class="diagram">
<svg aria-labelledby="product-title product-desc" role="img" style="max-width:100%;height:auto" viewbox="0 0 520 245" xmlns="http://www.w3.org/2000/svg"><title id="product-title">投影形成的积中缺少一角</title><desc id="product-desc">横坐标为a和b，纵坐标为1和2。a1、a2、b1是实心点，b2是空心缺失点；完整积应有四点。</desc><rect fill="var(--surface-alt)" height="235" stroke="#334155" width="510" x="5" y="5"></rect><g stroke="var(--muted)"><path d="M100 50V190H460"></path><path d="M215 65V190M385 65V190M100 95H440M100 165H440" stroke-dasharray="4 5"></path></g><g fill="#1d4ed8"><circle cx="215" cy="165" r="9"></circle><circle cx="215" cy="95" r="9"></circle><circle cx="385" cy="165" r="9"></circle></g><circle cx="385" cy="95" fill="white" r="11" stroke="#b91c1c" stroke-width="3"></circle><g fill="var(--ink)" font-size="18"><text x="207" y="215">a</text><text x="377" y="215">b</text><text x="70" y="173">1</text><text x="70" y="103">2</text><text x="350" y="65">缺(b,2)</text></g></svg>
<figcaption>投影出现a、b和1、2，不代表所有组合都已出现。</figcaption>
</figure>

### 6. 二元关系与图形表示

从X到Y的二元关系就是R⊆X×Y，可写xRy当且仅当(x,y)∈R。表格以X为行、Y为列；箭头图从第一坐标指向第二坐标。当X=Y时可画在同一组顶点上，(x,x)要画自环。关系并不要求每个输入有输出，也不要求输出唯一，这些是后续函数的附加条件。

无向图把边视为无序端点对；若用对称的有向关系编码，每条无向边通常对应两条反向有序对，不能把两种计数混用。简单图还排除自环与重边；集合式关系本身不会重复存储相同有序对。

<details class="deep-dive" markdown="1">
<summary>非空条件：由A×B⊆C×D能否推出A⊆C？</summary>

若B非空，固定b₀∈B。任取a∈A，则(a,b₀)∈A×B⊆C×D，所以a∈C，得到A⊆C。若B=∅则不成立，例如A={1}、C=∅，两侧积可为空，但A⊄C。要同时推出B⊆D，可要求A也非空；两条结论各依赖哪一个非空条件必须说清。

</details>

来源核验：已对照工作区text/30565归档文字；定义和题目范围沿用原资料，展开的证明、SVG及新增训练由本站编写，不构成教师出题承诺。文字抽取无法完整恢复图形时不猜测原图。

## 完整例题

例1：F={{1,2},{2,3},∅}，固定U={1,2,3,4}，求并交。

<details class="deep-dive" markdown="1">
<summary>成员条件求解</summary>

1在第一集合，2在前两集合，3在第二集合，4不在任何成员中，所以⋃F={1,2,3}。交集要求同时在全部成员中；族含∅，任何x都无法属于这个成员，因此⋂F=∅。这与空族不同，F本身有3个成员。

</details>

例2：是否存在集合T使|P(T)|介于5和10（含边界）？

<details class="deep-dive" markdown="1">
<summary>先反推幂集大小</summary>

有限时幂集大小必须是2的幂。2²=4太小，2³=8合适，2⁴=16太大，所以任何3元素集合均可，例如T={a,b,c}。无限T的幂集不可能只有至多10个元素，故也不能遗漏其他可能。

</details>

例3：证明A×(B∩C)=(A×B)∩(A×C)。

<details class="deep-dive" markdown="1">
<summary>逐有序对证明</summary>

任取有序对(x,y)：(x,y)∈A×(B∩C) ⇔ x∈A且y∈B且y∈C ⇔（x∈A且y∈B）且（x∈A且y∈C）⇔ (x,y)∈(A×B)∩(A×C)。链中每步可逆，因此两个包含均成立，也无需非空假设。此例与归档03-exercise-solutions的乘积恒等式主题对应，证明为本站展开。

</details>

## 方法清单

- 先固定U，再检查F⊆P(U)；注意集合族成员的层级。
- 列幂集按大小分组，用2ⁿ核验。
- 族并找见证，族交检查所有成员，空族用量词解释。
- 积先核对顺序与空因子；判定先算投影再找缺失配对。
- 证明从积反推因子时写出挑选另一坐标所需的非空条件。
- 图中有序对对应有向边，自环与双向边单独检查。
