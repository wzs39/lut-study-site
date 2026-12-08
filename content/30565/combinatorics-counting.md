---
id: 30565/combinatorics-counting
course_id: '30565'
slug: combinatorics-counting
chapter: 第 3 章 计数与归纳
order: 8
archetype: stem
quality: migrated
title: 第 7 讲 · 组合计数：四公式、Pascal 三角与二项式定理
subtitle: 'Combinatorics: Four Counting Formulas, Pascal’s Triangle and the Binomial Theorem'
tldr: 前置：有限集合、函数与基本乘法原理
prerequisites:
- 已掌握「数学 A」前面章节核心内容
outcomes:
- 用“顺序是否重要、是否重复、对象有无标签”区分四类计数。
- 从乘法原理和等价排列推导公式，并处理k=0、k>n边界。
- 用隔板法建立多重集与非负整数解的双射。
- 证明Pascal递推并从逐因子选择推出二项式定理。
- 辨析圆排列的旋转/镜像等价约定并检查计算。
exam_points:
- tier: warn
  title: 以下为本站学习建议，不保证官方考试范围或分值
  detail: 以下为本站学习建议，不保证官方考试范围或分值。
- tier: warn
  title: 基础：四种选择模型与边界；组合数除以排列数；星与隔板；Pascal和二项式展开
  detail: 基础：四种选择模型与边界；组合数除以排列数；星与隔板；Pascal和二项式展开。
- tier: warn
  title: 易错：圆排列忘记说明旋转/镜像；相同物品误按顺序计数；非递减序列误当子集；k>n使用负阶乘；隔板忽略
  detail: 易错：圆排列忘记说明旋转/镜像；相同物品误按顺序计数；非递减序列误当子集；k>n使用负阶乘；隔板忽略空类别；把“26字母区分大小写”字符集数量默认为唯一答案。
- tier: warn
  title: 进阶：用互斥分类证明递推、将带限制计数拆成补集/分情况，先明确规则再算
  detail: 进阶：用互斥分类证明递推、将带限制计数拆成补集/分情况，先明确规则再算。
practice:
- id: q1
  prompt: 某网站密码要求 8 位，每位可取 26 个字母或 10 个数字，区分大小写，有多少种密码？
  hint: 先判字母大小写算一个符号还是两个符号；各位顺序重要且可重复。
  answer: 若“区分大小写”表示26个字母的大小写版本都可输入，则字母字符为52个，加10个数字共62种，每位独立，答案62⁸=218,340,105,584,896。若题目中的“26个字母”明确指总共26个字符而非大小写两套，则为36⁸=2,821,109,907,456。原题措辞不足以唯一选择这两种字符集解释；应以网站实际允许字符为准。
- id: q2
  prompt: 从 10 人中选 3 人组成小组（不分职务），有多少种？若分别担任组长、记录员、计时员呢？
  hint: 先按不分职务计组，再把三个不同职务分配给组员。
  answer: 不分职务的三人组数C(10,3)=120。三个职位彼此不同，给每组选一名组长、记录员、计时员有3!=6种排列，故有序任职数120·6=720，也可用10·9·8=720。职位不能把同一人重复安排；不同组员构成不同结果。
- id: q3
  prompt: 用 4 种颜色给 7 个相同的球上色，只计每种颜色的球数，有多少种？
  hint: 设每色球数为非负整数，检查是否允许某色为0。
  answer: 令x_i为第i种颜色的球数，x₁+x₂+x₃+x₄=7且x_i≥0。对应7颗星与3条隔板的唯一序列，故C(10,3)=120。若把“给相同球上色”理解成球实际有编号，则每球4种会是4⁷；但题面明确只计每种颜色数量，因此用多重集模型。
- id: q4
  prompt: 8 人围成一圈就座，有多少种坐法？（提示：圆排列先固定一个人）
  hint: 按题面提示固定一人，只消除旋转重复；再明确镜像是否等价。
  answer: 固定一个指定的人作为圆周参照，剩余7人排成线，得到7!=5040。整体旋转不再生成新结果；镜像（顺/逆时针次序反转）按通常圆排列约定仍视为不同。若额外说明镜像也等价，则不同人的安排成对对应，数量为2520。
- id: q5
  prompt: 展开 (2x − 1)⁴，并写出各项系数之和。
  hint: 用二项式定理展开，再令x=1求系数和。
  answer: 由二项式定理，(2x−1)⁴=16x⁴−32x³+24x²−8x+1。系数和将x=1代入多项式得(2−1)⁴=1；逐项相加16−32+24−8+1=1也核对一致。
glossary:
- en: multiplication principle
  zh: 乘法原理
  note: 连续独立阶段的结果数相乘
- en: permutation
  zh: 排列
  note: 顺序重要，不重复
- en: combination
  zh: 组合
  note: 不重复且无序
- en: multiset
  zh: 多重集
  note: 可重复、只计各类数量
- en: stars and bars
  zh: 星与隔板
  note: 非负整数解；类别有标签
- en: binomial coefficient
  zh: 二项式系数
  note: C(n,k)，越界约定为0
- en: Pascal rule
  zh: Pascal递推
  note: 按是否含指定元素分类
- en: circular permutation
  zh: 圆排列
  note: 先声明旋转/镜像的等价规则
- en: binomial theorem
  zh: 二项式定理
  note: C(n,k)a^(n-k)b^k逐项求和
sources:
- file: 07-lesson.pdf
  pages: p3–p5
  note: 四公式总表、Pascal 三角速览、第 7 周学习目标 8.1–8.2
- file: 07-lesson.pdf
  pages: p8–p12
  note: 组合数学的历史例子（Bhagabadi Sutra、易经）、三问框架、密码锁例子
- file: 07-lesson.pdf
  pages: p13–p17
  note: 可重复且顺序重要 nᵏ、Ex1–Ex3、笛卡尔积元素个数、函数个数 nᵏ
- file: 07-lesson.pdf
  pages: p19–p25
  note: 不重复且顺序重要 n!/(n−k)!、冰球奖牌 2730、Ex4–Ex6、单射与双射个数、满射为何难
- file: 07-lesson.pdf
  pages: p27–p31
  note: 不重复且顺序无关 C(n,k)、味道例子、Ex7–Ex9、子集个数公式
- file: 07-lesson.pdf
  pages: p33–p39
  note: 马卡龙问题的点线编码、可重复且顺序无关 C(k+n−1,k)、Ex10–Ex11、多重集定义
- file: 07-lesson.pdf
  pages: p41–p43
  note: 四格表总结、C(10,5) 辨析题
- file: 07-lesson.pdf
  pages: p44–p46
  note: Pascal 三角与递推、二项式定义与二项式定理的组合证明
- file: 08-exercise.pdf
  pages: 全篇
  note: 计数与排列组合的配套练习（含两行记号与置换）
- file: （跳过）
  pages: p6–p7、p26、p32、p43
  note: 目录页与讨论页，内容已并入正文
- file: （补充拓展）
  pages: —
  note: 本站推导四种选择模型、星与隔板双射、Pascal递推、二项式定理；新增可访问SVG；原5题保留题面和顺序并修正字符集歧义说明。对照07-lesson和08-exercise-solutions归档。
---

## 四种选择与代数展开

### 1. 计数先定义“不同结果”

若两个过程结果何时算同一种没有说清，公式也无从选择。设有n种带标签选项，连续选择k次。问：每次的位置/角色是否可区分？同一选项能否重复？答案依赖这些约定。

| 重复？ | 顺序重要？ | 对象模型 | 数量（常见条件） |
| --- | --- | --- | --- |
| 允许 | 重要 | 长度k的有序k元组 | nᵏ；n,k≥0，0⁰按空函数唯一计1 |
| 不允许 | 重要 | k个互异对象的有序排列 | n!/(n−k)!；0≤k≤n，否则0 |
| 不允许 | 不重要 | k元子集 | C(n,k)；0≤k≤n，否则0 |
| 允许 | 不重要 | n类带标签对象的多重集 | C(n+k−1,k)，n≥1；k=0为1 |

表中“可重复且无序”按最终每类数量区分；对象类别有标签、同类物件不可区分、允许某类取0件。若有“至少一件”等约束，应先改变量或减去必选部分，不能照表机械套。

### 2. 有序选择：乘法原理与不重复约束

<details class="deep-dive" markdown="1">
<summary>推导nᵏ与下降阶乘</summary>

每个位置都有n种选择且彼此不限制，逐位置使用乘法原理得到n×…×n=nᵏ。若不允许重复，第1位n种、第2位n−1种，依此第k位n−k+1种，乘积n(n−1)…(n−k+1)=n!/(n−k)!。若k>n，鸽笼原理说明不存在这样的选择，数量是0；阶乘表达式只在0≤k≤n时使用。

函数X→Y（|X|=k，|Y|=n）数量为nᵏ，因为每个输入都独立指定一个输出；单射数量为下降阶乘，要求k≤n；当k=n时双射数为n!。满射计数要排除遗漏目标，通常需容斥或Stirling数，不是上述四个直接公式。

</details>

### 3. 无序不重复：每个子集有k!种排列

<details class="deep-dive" markdown="1">
<summary>从有序排列除以k!得到组合数</summary>

先数有序选择n!/(n−k)。每个固定的k元素子集能以k!种顺序排列，且不同子集的排列组不重叠，所以除以k!：C(n,k)=n!/[k!(n−k)!]。边界C(n,0)=C(n,n)=1，若k越界则0；不写负阶乘。对称性C(n,k)=C(n,n−k)来自选出k个等价于指定n−k个不选。

</details>

### 4. 可重复无序：星与隔板

令x_i为第i类数量。选择k个同类不可区分对象等价于非负整数方程x₁+…+x_n=k。用k颗星表示对象、n−1条隔板分成n段；每一种排列唯一决定每类数量，反向也唯一。因此要从k+n−1个位置中选n−1个隔板位置，数量C(k+n−1,n−1)=C(k+n−1,k)。

<details class="deep-dive" markdown="1">
<summary>实例：4类颜色分7颗相同球</summary>

方程x₁+x₂+x₃+x₄=7，x_i≥0。表示为7颗星与3条隔板，共10个符号，选3个位置放隔板，C(10,3)=120。隔板相邻或在端点对应某一颜色0颗，仍合法。若要求每色至少1颗，则先令y_i=x_i−1，剩y₁+…+y₄=3，数量C(6,3)=20。

</details>

<figure class="diagram">
<svg aria-labelledby="stars7-title stars7-desc" role="img" style="max-width:100%;height:auto" viewbox="0 0 650 210" xmlns="http://www.w3.org/2000/svg"><title id="stars7-title">星与隔板表示四类颜色的数量</title><desc id="stars7-desc">序列为两颗星、一条隔板、零颗星、一条隔板、三颗星、一条隔板、两颗星，表示四类数量2、0、3、2，总计7颗球。类别按顺序标为红、蓝、绿、黄。</desc><rect fill="var(--surface-alt)" height="202" stroke="#334155" width="642" x="4" y="4"></rect><g font-size="26" text-anchor="middle"><text fill="#b91c1c" x="100" y="82">★ ★</text><text fill="#334155" x="210" y="82">│</text><text fill="#15803d" x="300" y="82">★ ★ ★</text><text fill="#334155" x="395" y="82">│</text><text fill="#a16207" x="485" y="82">★ ★</text><text fill="#334155" x="545" y="82">│</text></g><g fill="var(--ink)" font-size="17" text-anchor="middle"><text x="100" y="130">红：2</text><text x="210" y="130">蓝：0</text><text x="300" y="130">绿：3</text><text x="485" y="130">黄：2</text><text x="320" y="177">相邻隔板表示中间类别为空；类别顺序固定</text></g></svg>
<figcaption>同一串星和隔板唯一解码为(2,0,3,2)，反向也唯一，故是双射计数。</figcaption>
</figure>

### 5. Pascal递推：按是否包含指定元素分类

<details class="deep-dive" markdown="1">
<summary>证明C(n,k)+C(n,k−1)=C(n+1,k)</summary>

从n+1个不同元素中选k个，固定一个特殊元素a。若不选a，则从其余n个选k个，有C(n,k)种；若选a，则还需从其余n个选k−1个，有C(n,k−1)种。两类互斥且覆盖所有k子集，故总数是两者之和，也等于C(n+1,k)。计数证明自然包含端点：k=0或k=n+1时把越界项定义为0，结果仍正确。

代数验证在1≤k≤n可用阶乘通分；端点用组合解释或零约定，不能代入负阶乘。

</details>

### 6. 二项式定理：选择因子位置

<details class="deep-dive" markdown="1">
<summary>逐因子选择证明(a+b)ⁿ</summary>

(a+b)ⁿ是n个相同二项因子的乘积。展开一个单项式时，每个因子选a或b。若恰有k个因子选b，产生aⁿ⁻ᵏbᵏ；选哪些k个因子共有C(n,k)种。因此(a+b)ⁿ=Σₖ₌₀ⁿ C(n,k)aⁿ⁻ᵏbᵏ。这个论证把“系数”解释为选择位置的数量，不依赖背诵三角形。

</details>

### 7. 圆排列与对称性约定

8个不同的人围成一圈，若只把整体旋转视为同一种、镜像仍算不同，固定一个人的位置作为参照，剩下7人任意排列，得到7!=5040。若座位有编号则为8!；若还把顺时针与逆时针镜像视为同一种，本例每种有两种镜像排列，数量为7!/2=2520。对有重复对象或特殊小群体，镜像可能固定某些安排，不能一概除2。

### 8. 计数校验习惯

先用小参数枚举：两类选两次，有序重复应有四结果AA,AB,BA,BB；无序重复是AA,AB,BB，共三类。再检查公式边界k=0、k=1、k=n及重复/对称约定。展开式系数和可令变量取1核验，但不能代替逐项展开。

已对照本机07-lesson和08-exercise-solutions归档文本；组合证明、SVG和训练解释由本站编写，不声称所有原版插图均已视觉核对。

## 例题与完整解法

例1：从5类寿司选10件，只看各类数量。

<details class="deep-dive" markdown="1">
<summary>多重集与隔板</summary>

x₁+…+x₅=10，x_i≥0。将10颗星与4条隔板排列，选4个隔板位置，C(14,4)=C(14,10)=1001种。结果不按取餐顺序区分；同类寿司可重复。

</details>

例2：4位PIN、非递减4位数列和4元素子集有何区别？（对照08-exercise-solutions第5题）

<details class="deep-dive" markdown="1">
<summary>逐项判断重复与顺序</summary>

PIN：10⁴=10000，位置重要、数字可重复，前导0允许。非递减序列：每个多重集有唯一排序，所以C(10+4−1,4)=C(13,4)=715。4元素子集：不可重复且无序，C(10,4)=210。三个数字相近的说法，结果不同源自对象定义而非公式记忆。

</details>

例3：展开(2+x)⁸并核验。

<details class="deep-dive" markdown="1">
<summary>Pascal系数乘以2的幂</summary>

系数行是1,8,28,56,70,56,28,8,1。第k项为C(8,k)2^(8−k)x^k，因此展开为256+1024x+1792x²+1792x³+1120x⁴+448x⁵+112x⁶+16x⁷+x⁸，按降幂重排为x⁸+16x⁷+112x⁶+448x⁵+1120x⁴+1792x³+1792x²+1024x+256，与归档解答一致。

</details>

## 计数前核对

- 一个结果的对象到底是什么？同一组选法何时算重复？
- 顺序是否重要？重复是否允许？元素是否有标签？
- 每个公式的n、k及0、越界条件是否满足？
- 多重集类别是否带标签、是否允许空类？
- 圆桌是否把旋转或镜像视为相同？
- 用小n枚举或代入变量值复查公式/展开。
