---
id: 30565/proof-strategy-functions
course_id: '30565'
slug: proof-strategy-functions
chapter: 第 2 章 证明、函数与基数
order: 6
archetype: stem
quality: migrated
title: 第 5 讲 · 证明策略选择与函数
subtitle: Choosing a Proof Type; Functions, Injections and Bijections
tldr: 前置为关系、量词、直接/逆否/反证
prerequisites:
- 已掌握「数学 A」前面章节核心内容
outcomes:
- 先试反例，再选择能展开定义的证明路线。
- 检查关系是否对每个输入恰有一个输出。
- 用任意目标y的原像数量判断单射、满射和双射。
- 计算复合与逆时核对方向、类型及两侧恒等式。
- 在根式、对数和Iverson分段中保留全部适用条件。
exam_points:
- tier: must
  title: 以下是本站学习建议，不是必考或评分承诺
  detail: 以下是本站学习建议，不是必考或评分承诺。
- tier: warn
  title: 基础：函数存在唯一性、单满射定义及反例、复合类型、双侧逆验证、根式和对数定义域
  detail: 基础：函数存在唯一性、单满射定义及反例、复合类型、双侧逆验证、根式和对数定义域。
- tier: warn
  title: 易错：相同解析式忽略陪域差异；只看一部分y就判满射；逆函数当倒数；f∘g=h消去时换错侧；只验证左逆
  detail: 易错：相同解析式忽略陪域差异；只看一部分y就判满射；逆函数当倒数；f∘g=h消去时换错侧；只验证左逆；√(x²)写成x；对数先合并再漏负真数；Iverson重叠区间只取一项。
- tier: warn
  title: 拓展：左逆/右逆与可逆的差异；下一讲用双射研究基数。Gödel不完备性不作为本讲证明策略的简单结论
  detail: 拓展：左逆/右逆与可逆的差异；下一讲用双射研究基数。Gödel不完备性不作为本讲证明策略的简单结论，亦不据此声称某一道具体题无解法。
practice:
- id: q1
  prompt: '判断 f: [0, ∞[ → [0, ∞[、f(x) = x² + 1 是否为单射、满射。'
  hint: 把陪域中y<1的情况与定义域x≥0一起检查。
  answer: 若f(a)=f(b)，则a²+1=b²+1，即(a−b)(a+b)=0。a,b≥0；若a+b=0则a=b=0，否则a−b=0。因此是单射。值域是[1,∞)：任意y≥1有x=√(y−1)≥0，而y<1无原像。陪域仍是[0,∞)，其中0无原像，所以非满射。若改陪域为[1,∞)才是双射。
- id: q2
  prompt: '求 g: R → R、g(x) = 3x − 5 的逆函数，并说明 g 是双射。'
  hint: 对任意目标y解3x−5=y，并核验两个方向。
  answer: 3x−5=y ⇔ x=(y+5)/3，为每个y∈R给唯一实数原像，所以g为双射。g⁻¹:R→R，g⁻¹(y)=(y+5)/3。g⁻¹(g(x))=(3x−5+5)/3=x；g(g⁻¹(y))=3(y+5)/3−5=y。逆的定义域和陪域也都是R。
- id: q3
  prompt: 化简 √(x²) 与 (√x)²，说明两者的定义域差异。
  hint: 平方根默认取非负主值；分别写原表达式的定义域。
  answer: x²≥0对所有实数成立，所以√(x²)有实数值且等于|x|；x<0时等于−x而非x。(√x)²的内层要求x≥0，因而只在[0,∞)上定义，在此域等于x。二者并非定义在同一个全集上的同一个表达式；不能先消掉平方根再忽略定义域。
- id: q4
  prompt: 用反例说明“若 f ∘ g = h 则 g = h ∘ f⁻¹”需要 f 可逆。
  hint: 先审查复合顺序；即使f可逆，题面结论的顺序也错。
  answer: 原题保留原句，但需纠正：由f∘g=h，f可逆时应得g=f⁻¹∘h，而非h∘f⁻¹。用全为R→R的可逆反例：f(x)=x+1，g(x)=2x，h(x)=2x+1，则f∘g=h。f⁻¹(x)=x−1，所以h∘f⁻¹(x)=2x−1，不等于g(x)=2x；反之f⁻¹∘h(x)=2x，才是正确答案。故“加可逆条件”也不足修复题面公式。 可逆性本身为什么重要：若f:R→R为常零函数，g₁(x)=x、g₂(x)=−x，则f∘g₁=f∘g₂均为常零，却g₁≠g₂，不能左消f。这与错误复合顺序是两个不同问题。旧解析使用了另一条等式且未检验类型，现不沿用。
- id: q5
  prompt: 解方程 log₂ x + log₂(x − 1) = 5。
  hint: 原式要求x>1；合并后求根仍需筛掉负根。
  answer: 定义域为x>0且x−1>0，即x>1。此域内log₂x+log₂(x−1)=5 ⇔ log₂(x(x−1))=5 ⇔ x²−x=32 ⇔ x²−x−32=0。两根(1±√129)/2，负号根<0排除，正号根>1合法。令r=(1+√129)/2，其r(r−1)=32且两因子均正，代回对数和为log₂32=5，所以解集{r}。
- id: q6
  prompt: 设N₀={0,1,2,…}，f(n)=n+1。构造g:N₀→N₀使g∘f=id，但f∘g≠id，并判断f的单射与满射。
  hint: 从g(0)无法由g(f(n))约束这一点入手。
  answer: 取g(0)=0，n≥1时g(n)=n−1。任意n≥0有g(f(n))=g(n+1)=n，所以左逆成立。但f(g(0))=f(0)=1≠0，所以右逆失败。若f(a)=f(b)，a+1=b+1给a=b，故f单射；0无原像，故非满射。新增第6题只追加，不移动原题索引。
glossary:
- en: domain / codomain / image
  zh: 定义域 / 陪域 / 像
  note: 允许输入 / 声明目标 / 实际输出
- en: function
  zh: 函数
  note: 每个输入存在唯一输出
- en: injection
  zh: 单射
  note: 相同输出迫使相同输入
- en: surjection
  zh: 满射
  note: 每个陪域元素至少一个原像
- en: bijection
  zh: 双射
  note: 每个目标恰好一个原像
- en: composition
  zh: 复合
  note: f∘g先g后f，中间类型匹配
- en: inverse / left inverse
  zh: 逆 / 左逆
  note: 双侧恒等 / 仅g∘f=id
- en: principal square root
  zh: 主平方根
  note: 非负值，√(x²)=|x|
- en: Iverson bracket
  zh: Iverson括号
  note: 条件为真1，为假0
sources:
- file: 05-lesson.pdf
  pages: p2–p3
  note: 第 3 周关键词回顾、本章目录
- file: 05-lesson.pdf
  pages: p6–p9
  note: 解释的价值、假证明 2 = 1 的错因、A × B ⊆ C × D 的空集反例、反例与量词否定、Ex1
- file: 05-lesson.pdf
  pages: p11–p16
  note: Gödel 事实、选证明类型的准则、Ex2–Ex5
- file: 05-lesson.pdf
  pages: p19–p22
  note: 运算顺序、多项式与 P(a) = P(b) 的单向性、绝对值定义与性质、Iverson 括号
- file: 05-lesson.pdf
  pages: p23–p27
  note: 幂与幂法则、根的定义与存在条件、分数指数与负底数反例、对数四条法则、求和记号
- file: 05-lesson.pdf
  pages: p29–p34
  note: 函数的关系定义（存在性与唯一性）、定义域与陪域、正例与非例、Ex6–Ex7
- file: 05-lesson.pdf
  pages: p36–p40
  note: 单射、满射、双射的定义与否定的量词形式、x³ 与 x² 的对照、解方程法、Ex8
- file: 05-lesson.pdf
  pages: p42–p45
  note: 复合函数的定义与顺序、与关系合成的对比、两个复合例子、逆函数定义与双射定理、Ex9–Ex10
- file: 06-exercise.pdf
  pages: Ex3、Ex4、Ex5、Ex6
  note: 定义域与解方程、函数与单满射判定、x/(2−x) 的性质、复合与逆
- file: （跳过）
  pages: p30、p39–p40
  note: 课堂投票与图示页，结论已并入正文
- file: （补充拓展）
  pages: —
  note: 本站展开：函数/单满射与逆的严格证明、原像判定、非双侧逆例、复合顺序纠错、Iverson重叠、SVG、原5题提示解析与新增第6题；归档Ex9/Ex10及06解答对照
---

## 用定义控制推导

### 1. 从反例与条件开始选策略

对∀x P(x)的否定只需一个反例，但证明它成立需要任意x。先试0、负数、空集、边界和重复输出可帮助发现隐藏条件；有限样例全成功仍不是证明。直接证明适合假设能展开成具体对象；逆否适合否定结论后更容易展开；反证适合“假设失败”能与已知限制冲突的情形。这些是启发式，不是保证每题机械成功的算法。

<details class="deep-dive" markdown="1">
<summary>审查证明所用条件：A×B包含反推</summary>

由A×B⊆C×D推出A⊆C，需要B非空以固定b₀∈B。若B=∅，取A={1},C=∅，积包含可以成立而A⊆C不成立。看到某个条件未使用，值得重新审查，但“未使用”并不自动说明证明错误，也可能是定理给出了更强的充分条件。

</details>

### 2. 函数是“每个输入恰好一个输出”的关系

f:X→Y必须满足∀x∈X，存在唯一y∈Y使(x,y)∈f。存在性排除漏掉输入，唯一性排除一个输入连到两个不同输出。允许不同输入有相同输出。定义域X、陪域Y和对应规则均是函数说明的一部分；实际像集f(X)={f(x):x∈X}是Y的子集，未必等于Y。

<details class="deep-dive" markdown="1">
<summary>有限关系判定（对照06-exercise-solutions第4题）</summary>

固定X={1,2,3,4}、Y={a,b,c,d}。R={(1,a),(2,b),(3,c),(4,c)}是函数，因为每个输入出现且恰有一个输出；但3、4同像，非单射，且d无原像，非满射。若删去(4,c)，则4无输出，不再是X上的函数；若另给3添加(3,d)，则3有两个不同输出，也不是函数。单射/满射分类必须在先确认函数之后进行。

</details>

<figure class="diagram">
<svg aria-labelledby="function-map-title function-map-desc" role="img" style="max-width:100%;height:auto" viewbox="0 0 600 300" xmlns="http://www.w3.org/2000/svg"><title id="function-map-title">函数可以同时非单射与非满射</title><desc id="function-map-desc">定义域1、2、3、4分别映到陪域a、b、c、c。每个输入恰好一条箭头，所以是函数；3和4同像使它非单射，d无原像使它非满射。</desc><defs><marker id="function-map-arrow" markerheight="6" markerwidth="6" orient="auto" refx="9" refy="5" viewbox="0 0 10 10"><path d="M0 0L10 5L0 10Z" fill="#334155"></path></marker></defs><rect fill="var(--surface-alt)" height="290" rx="8" stroke="#334155" width="590" x="5" y="5"></rect><g fill="none" stroke="var(--muted)"><ellipse cx="110" cy="150" rx="70" ry="125"></ellipse><ellipse cx="490" cy="150" rx="70" ry="125"></ellipse></g><g marker-end="url(#function-map-arrow)" stroke="#334155" stroke-width="2"><path d="M130 65H465M130 120H465M130 175H465M130 230L465 179"></path></g><g fill="var(--ink)" font-size="20" text-anchor="middle"><text x="110" y="72">1</text><text x="110" y="127">2</text><text x="110" y="182">3</text><text x="110" y="237">4</text><text x="490" y="72">a</text><text x="490" y="127">b</text><text x="490" y="182">c</text><text x="490" y="237">d</text><text x="300" y="270">3、4同像；d没有原像</text></g></svg>
<figcaption>检查输出恰好一次针对输入端，满射检查针对陪域端，不能混在一起。</figcaption>
</figure>

### 3. 单射、满射与否定形式

| 性质 | 定义 | 否定见证 |
| --- | --- | --- |
| 单射 | ∀a,b∈X，f(a)=f(b)⇒a=b | 不同a,b却f(a)=f(b) |
| 满射 | ∀y∈Y ∃x∈X，f(x)=y | 某个y∈Y没有原像 |
| 双射 | 同时单射与满射 | 任一条件失败 |

统一解题法：固定任意y∈Y，求f(x)=y在X内的解。至多一个解对应单射，至少一个解对所有y成立对应满射，恰好一个对应双射。只有某些y有唯一解不够证明满射；陪域中一个遗漏值足以否定满射。

<details class="deep-dive" markdown="1">
<summary>相同解析式、不同论域陪域：x²</summary>

f:R→R，f(x)=x²：f(1)=f(−1)否定单射；−1没有实原像，否定满射。若改成f:[0,∞)→[0,∞)，从a²=b²得(a−b)(a+b)=0；a,b≥0时无论a=b或a+b=0均可得a=b，所以单射。任意y≥0选x=√y即有原像，所以满射，逆为√y。若仅限制定义域却保留陪域R，负数仍无原像，仍非满射。

</details>

### 4. 复合函数：先检查值能否作为下个输入

若g:Z→X、f:X→Y，定义f∘g:Z→Y为f(g(z))，先g后f。实际使用时只要g的像包含于f定义域就能逐值复合；课程常以陪域和定义域匹配的形式保证该条件。切勿只代解析式忽略中间值是否有意义。与关系RS先R后S的本站约定相比，函数复合符号的执行顺序从右向左。

<details class="deep-dive" markdown="1">
<summary>完整例证：复合不交换</summary>

取f:R→R，f(x)=2x，g:R→R，g(x)=x+1。f∘g(x)=2(x+1)=2x+2，g∘f(x)=2x+1。代x=0前者2后者1，故不相等。若g(x)=√x，定义域为[0,∞)，则g∘f在给定f:R→R的全部定义域上不成立，因为x<0时2x不是平方根的允许输入；可以限制到x≥0再定义。

</details>

### 5. 双射与逆函数：两侧都要核验

逆函数f⁻¹:Y→X要求f⁻¹∘f=id_X且f∘f⁻¹=id_Y。它不是数值倒数1/f(x)。若f双射，对任意y∈Y取唯一原像x即可定义f⁻¹(y)。反之若有双侧逆，则f(a)=f(b)两侧作用f⁻¹得a=b，故单射；任意y都有原像f⁻¹(y)，故满射。因此“可逆当且仅当双射”。

<details class="deep-dive" markdown="1">
<summary>只有左逆为什么仍可能没有双侧逆？</summary>

设N₀={0,1,2,…}，f:N₀→N₀，f(n)=n+1；g(0)=0，g(n)=n−1（n≥1）。则g(f(n))=n，g是左逆，f因此单射。但f没有0的原像，非满射；f(g(0))=1≠0，所以g不是双侧逆。证明中不能只核验一个复合方向就宣布可逆。与05-lesson Ex9的判断主题一致。

</details>

若f∘g=h且f可逆，正确求解是左复合f⁻¹：g=f⁻¹∘h。写成h∘f⁻¹通常连定义域都不匹配；即使都是R→R也一般错误。非交换运算必须在同一侧消去。

### 6. 基本函数运算的条件

绝对值|x|在x≥0时为x、x<0时为−x，所以√(x²)=|x|对所有实数成立，而(√x)²=x只在x≥0定义。对数log_a x要求a>0、a≠1、x>0；log_a x+log_a y=log_a(xy)仅能在两个原真数都正时使用，不能只以xy>0取代。负底数的实数分数幂并非总有定义，不能不检查条件就套(a^b)^c=a^(bc)。

求和Σ(i=1到n)a_i表示按索引相加；哑变量可改名，但上下界必须保留。Iverson括号[P(x)]在P真时为1、假时为0；[P]u+[Q]v中P,Q可能同时真，不能自动当互斥分段。先把数轴按所有断点切开再计算。

<details class="deep-dive" markdown="1">
<summary>Iverson的重叠区间必须相加</summary>

F(x)=\[x≤0\](−2x−1)+[x≥−1]x²。若x<−1，只有第一条件真，F=−2x−1；若−1≤x≤0，两条件都真，F=x²−2x−1；若x>0，只有第二条件真，F=x²。两个端点落在重叠段。要解F(x)=2，可在三段分别解并筛范围，不能把重叠段误删。

</details>

已对照本机05-lesson.pdf.txt与06-exercise-solutions.pdf.txt。以下证明展开、SVG、补充训练为本站编写，非新增官方题目；函数论域以定义声明为准，不沿用归档个别解释行将整数k误标为实数的笔误。

## 完整例题与核验

例1：f:R∖{2}→R，f(x)=x/(2−x)，判断单满射（对照06-exercise-solutions第5题）。

<details class="deep-dive" markdown="1">
<summary>解任意目标值的原像方程</summary>

固定y∈R。在x≠2下，x/(2−x)=y ⇔ x=2y−xy ⇔ (1+y)x=2y。若y=−1，方程变0=−2，无解；若y≠−1，唯一候选x=2y/(1+y)。该候选不可能为2，否则2y=2+2y矛盾，因此确在定义域中。每个y至多一个原像，故单射；−1没有原像，故非满射。像为R∖{−1}，若把陪域限制为该像，则成为双射，逆为2y/(1+y)。

</details>

例2：s:[0,∞)→[1,∞)，s(t)=√(t²+1)，求逆（对应05-lesson Ex10）。

<details class="deep-dive" markdown="1">
<summary>存在唯一原像与双侧验证</summary>

固定y≥1，方程√(t²+1)=y可等价平方，因为两侧非负。得t²=y²−1≥0，且t≥0，故唯一t=√(y²−1)。因此s为双射，s⁻¹(y)=√(y²−1)。s⁻¹(s(t))=√(t²)=t利用t≥0；s(s⁻¹(y))=√(y²)=y利用y≥1。两个范围条件都不可省。

</details>

例3：解归档中的log₄x+log₄(x−6)=2。

<details class="deep-dive" markdown="1">
<summary>先写原定义域再合并</summary>

原式要求x>0且x−6>0，即x>6。在此域内，合并成log₄(x(x−6))=2 ⇔ x(x−6)=16 ⇔ x²−6x−16=0 ⇔ (x−8)(x+2)=0。−2被定义域排除，8代回为log₄8+log₄2=3/2+1/2=2。解集{8}。若只检查乘积为正，会把−2这样的非法真数带回。

</details>

## 方法清单

- 写X、Y与对应规则，先确认每个输入恰有一个输出。
- 固定任意y∈Y，解f(x)=y并筛x∈X。
- 区分至多一、至少一、恰好一，寻找碰撞或遗漏值作反例。
- 复合检查内层输出、外层允许输入及执行顺序。
- 求逆同时标交换后的论域陪域，并代回两个复合。
- 变形前写对数/根式/分母条件，之后核验原式。
- 分段与Iverson列出全部断点和可能重叠区域。
