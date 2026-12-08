---
id: 30565/relations-inverse-composition-logic
course_id: '30565'
slug: relations-inverse-composition-logic
chapter: 第 1 章 集合、关系与逻辑
order: 4
archetype: stem
quality: migrated
title: 第 3 讲 · 逆关系与合成、命题逻辑与真值表
subtitle: Inverse and Composition of Relations, Propositions and Truth Tables
tldr: 前置是第2讲的有序对、关系R⊆X×Y与箭头方向，以及第1讲的集合运算
prerequisites:
- 已掌握「数学 A」前面章节核心内容
outcomes:
- 严格按本站“先R后S”计算RS，并为结果提供中间点。
- 用成员等价链证明(RS)⁻¹=S⁻¹R⁻¹。
- 区分命题、自由变量公式与量化命题；能构建2ⁿ行真值表。
- 解释⇒、⇔、逆否与自然语言unless，避免条件方向反转。
- 求解平方根方程时先写定义域与符号条件，再回代核验。
exam_points:
- tier: must
  title: 下列是本站学习建议，不是必考或分值承诺
  detail: 下列是本站学习建议，不是必考或分值承诺。
- tier: warn
  title: 基础：逆关系与合成、中间点见证、基本真值表、平方根方程完整检验
  detail: 基础：逆关系与合成、中间点见证、基本真值表、平方根方程完整检验。
- tier: warn
  title: 易错：函数与关系复合顺序混用；逆关系反序漏反转；无路径也写输出；蕴含0⇒0误判；把逆命题当逆否；把开
  detail: 易错：函数与关系复合顺序混用；逆关系反序漏反转；无路径也写输出；蕴含0⇒0误判；把逆命题当逆否；把开放公式处处假误说为变量可令其真；只看根号定义域漏右侧非负。
- tier: warn
  title: 进阶：合成与布尔积；将数据库连接与集合去重对照；用真值表或约束分析简单逻辑谜题
  detail: 进阶：合成与布尔积；将数据库连接与集合去重对照；用真值表或约束分析简单逻辑谜题。
practice:
- id: q1
  prompt: 设 R = {(1,2), (2,3), (3,1)} ⊆ {1,2,3}²。写出 R⁻¹ 与 R²（即 RR），并说明 R³ 是什么。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 逐对翻转得R⁻¹={(2,1),(3,2),(1,3)}。两段路径为1→2→3、2→3→1、3→1→2，故R²={(1,3),(2,1),(3,2)}，恰为R⁻¹。再走一段分别回到起点，所以R³={(1,1),(2,2),(3,3)}，是此3元素集合上的单位关系。该结论依赖这个3环，不能推广为任意R都有R³=I。
- id: q2
  prompt: 设 R = {(a,1), (b,1), (b,2)}、S = {(1,x), (2,y)}。计算 RS 与 S⁻¹R⁻¹，并验证 (RS)⁻¹ = S⁻¹R⁻¹。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 先R后S：a→1→x；b→1→x；b→2→y，所以RS={(a,x),(b,x),(b,y)}。翻转得(RS)⁻¹={(x,a),(x,b),(y,b)}。另S⁻¹={(x,1),(y,2)}，R⁻¹={(1,a),(1,b),(2,b)}。先S⁻¹后R⁻¹：x经1可到a、b；y经2可到b，得到相同的三个有序对。定义域与陪域也匹配：两边都由{x,y}到{a,b}。
- id: q3
  prompt: 判断下列句子是否为命题：(a) 2 + 2 = 5；(b) 请关上门；(c) 存在实数 x 使 x² = −1；(d) x² = −1。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: (a) 是命题，真值为假；错误陈述仍有真值。(b) 是祈使句，没有断言真假，不是命题。(c) 是带存在量词的闭合命题；在实数域平方非负，所以为假。(d) 按课程语法分类为开放公式，因为x自由，尚未量化或赋值。即使在实数域所有赋值都使它为假，也应区分“处处为假的开放公式”和“已闭合命题”，不能说它会随实数x变为真。
- id: q4
  prompt: 写出 (A ⇒ B) ∧ (B ⇒ A) 的真值表，并说明它与 A ⇔ B 的关系。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: ABA⇒BB⇒A两者合取A⇔B 001111 011000 100100 111111 四行结果依次为1,0,0,1，最后两列逐行相同，所以两式逻辑等值。只检查一行一致不能证明等值；任一行不同则足够否定等值。
- id: q5
  prompt: 解方程 √(x + 3) = x − 3，并说明为什么要检验。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 根式要求x≥−3；等式右边又要求x−3≥0，因此合并为x≥3。在该约束下平方得x+3=(x−3)²=x²−6x+9，整理x²−7x+6=0，即(x−1)(x−6)=0。候选1和6；1不在x≥3范围，且代回左2右−2，确为增根。6代回左√9=3、右3，成立。解集{6}。条件与回代共同确保未引入增根。
- id: q6
  prompt: 设X={1,2}，R={(1,1),(2,1)}。计算RR⁻¹与R⁻¹R，判断它们是否等于X上的单位关系。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: R⁻¹={(1,1),(1,2)}。RR⁻¹中，两来源1、2都先到1，接着可到1或2，因此得到X²四对。R⁻¹R中，第一步只有来源1，经过中间1或2最终都到1，去重得{(1,1)}。二者均不等于单位关系{(1,1),(2,2)}。这既展示合成不交换，也说明关系求逆不是可直接相消的数值逆元。本题为本站追加第6题。
glossary:
- en: inverse relation
  zh: 逆关系
  note: 逐对翻转，不保证是函数
- en: composition
  zh: 合成
  note: 本站RS先R后S
- en: intermediate witness
  zh: 中间点见证
  note: 存在同一个y接上两段
- en: proposition / open formula
  zh: 命题 / 开放公式
  note: 有真值陈述 / 含自由变量
- en: conjunction / disjunction
  zh: 合取 / 析取
  note: 且 / 至少一真
- en: exclusive or
  zh: 排他或
  note: 恰好一真
- en: implication / equivalence
  zh: 蕴含 / 等价
  note: 唯一假行10 / 同真同假
- en: contrapositive
  zh: 逆否
  note: ¬Q⇒¬P，与原蕴含等值
- en: tautology / contradiction
  zh: 重言式 / 矛盾式
  note: 所有行真 / 所有行假
sources:
- file: 03-lesson.pdf
  pages: p2–p3
  note: 第 2 周关键词回顾、本章目录
- file: 03-lesson.pdf
  pages: p6–p13
  note: 逆关系与合成的定义、箭头图与图例、父母与兄弟的语言解释、Ex1–Ex3
- file: 03-lesson.pdf
  pages: p13–p14
  note: n 元关系（拓展）、关系数据库与 SQL（拓展）
- file: 03-lesson.pdf
  pages: p17–p20
  note: 命题的定义、非命题例句、A–E 判断、开放公式与解释
- file: 03-lesson.pdf
  pages: p22–p28
  note: ∧ ∨ ¬ xor 的定义与真值表、解释规则的写法
- file: 03-lesson.pdf
  pages: p30–p34
  note: 蕴含的承诺模型与四情形、⇒ ⇐ ⇔ 的真值表
- file: 03-lesson.pdf
  pages: p35–p37
  note: 矛盾式、重言式、等值、逆否/逆/否、⇒ 与 ⇔ 在解方程中的区别、Ex4
- file: 03-lesson.pdf
  pages: p37
  note: unless 与 neither…nor 的翻译
- file: 03-lesson.pdf
  pages: p39–p42
  note: 原子命题的独立性、真值表的两种排版、2ⁿ 行规则
- file: 03-lesson.pdf
  pages: p43–p44
  note: Ex5–Ex8：等值证明、真值表、集合运算与逻辑运算对照、骑士与无赖、Boolos 谜题
- file: 04-exercise.pdf
  pages: Ex2、Ex4
  note: 关系合成的图形计算、P ⇒ (Q ⇔ R) 的真值表练习
- file: （跳过）
  pages: p6、p18、p23、p30、p36
  note: 课堂活动与投票页，结论已并入正文
---

## 关系的路径与逻辑的真值

### 1. 逆关系：翻的是每一个有序对

若R⊆X×Y，定义R⁻¹={(y,x)∈Y×X:(x,y)∈R}。例如R={(1,a),(2,a)}，则R⁻¹={(a,1),(a,2)}。它始终是一个关系，未必是函数；“求逆关系”不要求双射。逆两次恢复原关系：(R⁻¹)⁻¹=R，因为(x,y)属于左侧当且仅当(y,x)∈R⁻¹，当且仅当(x,y)∈R。

### 2. 合成的定义与顺序必须同时给出

设R⊆X×Y、S⊆Y×Z。本课程RS={(x,z)∈X×Z:存在y∈Y使(x,y)∈R且(y,z)∈S}，即先R再S。常见函数记号g∘f表示先f再g，书写顺序相反；不能从别的教材直接搬记号。每个输出必须能找到中间点，重复路径生成同一有序对时只记录一次。

<details class="deep-dive" markdown="1">
<summary>完整计算：同一结果的两条路径如何去重</summary>

令R={(1,a),(1,b),(2,b)}，S={(a,u),(b,u),(b,v)}。从1经a可到u，经b可到u、v，因此输出(1,u),(1,v)；从2经b到u、v，输出(2,u),(2,v)。所以RS={(1,u),(1,v),(2,u),(2,v)}，不是5对。普通矩阵积可计路径条数，布尔积仅判断是否至少有一条路径，后者才对应关系的成员真值。

</details>

<figure class="diagram">
<svg aria-labelledby="composition-title composition-desc" role="img" style="max-width:100%;height:auto" viewbox="0 0 600 245" xmlns="http://www.w3.org/2000/svg"><title id="composition-title">合成关系需要同一中间点衔接</title><desc id="composition-desc">左列1和2，中列a和b，右列u和v。R有1到a、1到b、2到b，S有a到u、b到u、b到v。输出按两段路径生成并去重。</desc><defs><marker id="composition-arrow" markerheight="6" markerwidth="6" orient="auto-start-reverse" refx="9" refy="5" viewbox="0 0 10 10"><path d="M0 0L10 5L0 10Z" fill="#334155"></path></marker></defs><rect fill="var(--surface-alt)" height="237" rx="8" stroke="#334155" width="592" x="4" y="4"></rect><g marker-end="url(#composition-arrow)" stroke="#334155" stroke-width="2"><path d="M99 79L276 79M97 88L277 158M99 169L276 169M319 79L496 79M318 159L497 89M319 169L496 169"></path></g><g fill="#dbeafe" stroke="#1d4ed8"><circle cx="80" cy="79" r="19"></circle><circle cx="80" cy="169" r="19"></circle><circle cx="299" cy="79" r="19"></circle><circle cx="299" cy="169" r="19"></circle><circle cx="519" cy="79" r="19"></circle><circle cx="519" cy="169" r="19"></circle></g><g fill="var(--ink)" font-size="18" text-anchor="middle"><text x="80" y="85">1</text><text x="80" y="175">2</text><text x="299" y="85">a</text><text x="299" y="175">b</text><text x="519" y="85">u</text><text x="519" y="175">v</text><text x="190" y="35">R</text><text x="410" y="35">S</text><text x="300" y="225">1→a→u 与 1→b→u 都只生成 (1,u)</text></g></svg>
<figcaption>必须连续走完两段；只有一段的箭头不能成为RS的成员。</figcaption>
</figure>

### 3. 反序公式：不是机械翻转字母

<details class="deep-dive" markdown="1">
<summary>逐步证明(RS)⁻¹=S⁻¹R⁻¹</summary>

任取(z,x)∈Z×X。它属于(RS)⁻¹ ⇔ (x,z)∈RS ⇔ 存在y∈Y使(x,y)∈R且(y,z)∈S ⇔ 存在y∈Y使(z,y)∈S⁻¹且(y,x)∈R⁻¹ ⇔ (z,x)∈S⁻¹R⁻¹。每步均可逆，因此两个包含同时完成。中间点仍是同一个y，只是沿路径倒走，必然先S⁻¹后R⁻¹。

反例防错：R={(1,2)}、S={(2,3)}，则RS={(1,3)}，逆为{(3,1)}；而R⁻¹S⁻¹因2→1后不能接3→2而为空。因此把结果写成R⁻¹S⁻¹一般不对。

</details>

### 4. 语言解释不能替代形式定义

若xPy表示x是y的父母，xBy表示x是y的兄弟，则xPBy严格指存在z，x是z的父母且z是y的兄弟；xBPy指存在z，x是z的兄弟且z是y的父母，后者可理解为叔伯舅。这里固定先P后B的约定。若兄弟特指男性，B不一定对称；xB⁻¹y只是y是x的兄弟，不能擅自说x也是y的兄弟。家庭结构还可能涉及半同胞等情况，故“父母且有兄弟”等简写需要额外共享父母假设。

### 5. 命题与自由变量：先说解释环境

命题是已给定含义和解释下具有确定真假的陈述句，不要求我们已经知道真假。“2+2=5”虽假仍是命题；“请关门”没有断言真值，不是命题。带自由变量的x²=−1按本课程语法分类为开放公式，尚未指定x；加上“存在实数x”才成为闭合命题。即使能证明某开放公式对所有允许赋值都假，语法上的自由变量也不会自动消失。

必须区分变量自由、陈述是否已解释、我们是否知道答案三件事。“存在实数x使x²=−1”为假；改成复数论域则为真。论域和解释是句子意义的一部分。

### 6. 基本运算符和完整真值表

用0表示假、1表示真。∧要求两真；∨为至少一真；xor为恰好一真；¬翻转真假。A⇒B只在A真且B假时为假，因为只有这时违背“只要A就B”；它不自动表达因果、时间先后或B⇒A。A⇔B要求同真同假。

| A | B | ¬A | A∧B | A∨B | A xor B | A⇒B | A⇔B |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 |

### 7. 等值、逆否与自然语言

P、Q等值表示对所有原子真值组合结果一致，即P⇔Q恒真。P∨¬P为重言式，P∧¬P为矛盾式。P⇒Q等值于¬P∨Q，也等值于¬Q⇒¬P（逆否）；逆命题Q⇒P与否命题¬P⇒¬Q一般不等值于原式。

<details class="deep-dive" markdown="1">
<summary>用一个赋值定位逆命题错误</summary>

令P=0,Q=1，则P⇒Q=1，而Q⇒P=0，足以否定它们总等值。另一方面¬Q⇒¬P为0⇒1，仍为1。要证明逆否总等值，可以把它展开为Q∨¬P，与原式¬P∨Q仅交换或的顺序。

</details>

归档课件对“A unless B”的约定是¬B⇒A：B为假时保证A，B为真时不作保证。例如“我会早到，除非公交晚点”不保证公交晚点时一定不早到。“neither A nor B”是¬A∧¬B。先写含义再写公式，不逐词猜连接符。

### 8. 真值表的步骤与变量依赖

n个不同原子符号的完整形式真值表有2ⁿ行；按二进制顺序列完，每个子公式开一列，从里到外计算。若语境还有依赖条件，应把它明确写为约束或用同一原子加否定表示。例如“下雨”用R，“不下雨”用¬R，不另造可以独立取值的X。本课程强调独立原子，是为了不把互为否定的事件误当独立事实；形式逻辑本身仍可以研究带约束的原子赋值。

### 9. 解方程：蕴含只保方向，等价保解集

由a=b可推出a²=b²，但反向可能a=−b。平方根方程√g(x)=h(x)中，先要求g(x)≥0与h(x)≥0，在这些条件下平方才是等价变形。乘除含x的式子、取对数或平方时，写明非零/正值等条件；不说明可逆条件就需回代候选。

### 10. 拓展：从n元关系到数据库

n元关系是A₁×…×A_n的子集，每行是一个n元组。角色权限表合成可被理解为在中间角色上做连接再投影到“人、权限”。数学关系自动去重，而SQL通常使用多重集语义，重复行可能保留；要完全对应集合关系，须考虑DISTINCT。此处只建立概念桥梁，未把数据库查询细节当作本讲考核要求。

已对照归档03-lesson与04-exercise-solutions文本；表格、逐步解析和SVG由本站展开。Boolos谜题等延伸阅读不冒充本讲必考内容。

## 例题与完整解法

例1：R={(4,a),(5,b),(5,c),(6,c)}，S={(a,l),(a,m),(b,l),(b,m),(b,n),(c,m),(c,n)}。计算RS与RR⁻¹（对应归档04-exercise-solutions第1题）。

<details class="deep-dive" markdown="1">
<summary>逐来源追踪并去重</summary>

4经a到l,m；5经b到l,m,n，经c到m,n，合并仍为l,m,n；6经c到m,n。因此RS={(4,l),(4,m),(5,l),(5,m),(5,n),(6,m),(6,n)}。

RR⁻¹在X上把共享同一中间目标的人连接：4只与自己共享a，给(4,4)；5与自己共享b或c，与6共享c，给(5,5),(5,6)；6与5和自己共享c，给(6,5),(6,6)。故结果与归档解答一致。RR⁻¹一般不是单位关系，也不能当成普通数乘逆元相消。

</details>

例2：写出P⇒(Q⇔R)的真值表（对应归档04-exercise-solutions第4题）。

<details class="deep-dive" markdown="1">
<summary>先算内层，再算蕴含</summary>

| P | Q | R | Q⇔R | P⇒(Q⇔R) |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 1 | 1 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 | 1 |

前四行P=0，外层蕴含恒为1；后四行P=1，结果等于内层Q⇔R。只有(1,0,1)、(1,1,0)两行是假。逐行与归档表核对，不能只给最后一句结论。

</details>

例3：解√(2x+12)=x+2。

<details class="deep-dive" markdown="1">
<summary>条件、平方与回代</summary>

根号定义域为x≥−6，但右侧还必须非负，因此x≥−2。此范围内平方等价于2x+12=(x+2)²，即x²+2x−8=0=(x+4)(x−2)，候选−4或2。−4不满足x≥−2，不能保留；2代回两侧都是4。所以解集{2}。只写定义域x≥−6不够，因为它允许右侧为负。

</details>

## 方法清单

- 写出关系源集合、目标集合与合成约定。
- 每个输出标一条完整两段路径；合并重复对。
- 求逆每对翻转，合成求逆还要反转顺序。
- 判断命题先看句式、自由变量、论域及解释。
- 真值表列2ⁿ行、内层先算、抽查真⇒假。
- 自然语言翻译先写保证条件；明确语境约束。
- 解方程先写定义域与符号条件；候选回代原式。
