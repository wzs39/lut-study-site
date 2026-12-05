---
id: 62/t3-derivatives-rules
course_id: '62'
slug: t3-derivatives-rules
chapter: 第 2 章 导数与微分
order: 3
archetype: stem
quality: migrated
title: 第 2 章 · 导数定义与求导法则
subtitle: Definition of the Derivative and Differentiation Rules
tldr: 先修：函数、极限、三角函数、区间与定义域
prerequisites:
- 先修：函数、极限、三角函数、区间与定义域。学习路径是“差商→导数定义→局部线性→代数法则→三角导数”。完成后应能用定义求基本导数，按条件组合乘积/商/复合函数，写切线法线，并在定义
outcomes:
- 解释有限导数何以对应切线斜率。
- 从差商推导法则，而不是只背口诀。
- 给每条导数公式标明有效点集。
- 区分不可导、竖直切线和不同的切线约定。
exam_points:
- tier: warn
  title: “可导”包含无穷斜率
  detail: 导数定义要求有限实数；x^(1/3)在0无有限导数 — 竖直切线另行描述
- tier: warn
  title: 尖点就无切线
  detail: 无向割线可趋一条竖直线；有向商可能两侧异号 — 先声明切线约定并分析方向
- tier: warn
  title: 商法则允许分母为0
  detail: 商在该点不可定义；约分函数可能是延拓 — 保留原函数定义域
- tier: warn
  title: 复合求导像分数直接约分
  detail: Δu可能为0 — 用余项/链式定理证明
- tier: warn
  title: 根式导数全实数成立
  detail: √x只在x≥0；有限导数公式x>0 — 端点另算单侧差商
- tier: warn
  title: 角度用度数
  detail: sin导数多出π/180 — 用弧度，检查三角极限
practice:
- id: q1
  prompt: 求 y = 1/x 在 x = 2 处的切线方程与法线方程。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 在定义域x≠0上y′=−1/x²；点(2,1/2)斜率−1/4。切线y−1/2=−(x−2)/4，化简y=−x/4+1。法线斜率4，y−1/2=4(x−2)，即y=4x−15/2。代入x=2两式均给y=1/2，且斜率乘积−1。
- id: q2
  prompt: 求 y = x³ 在 (1, 1) 处的法线方程。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 导数3x²，切线斜率3，法线斜率−1/3。点斜式y−1=−(x−1)/3，故y=−x/3+4/3。与切线方向(1,3)点积：(1,3)·(3,−1)=0。
- id: q3
  prompt: 用定义求 f(x) = x³ 的导数。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 差商=[(x+h)³−x³]/h=3x²+3xh+h²；h→0得f′(x)=3x²。二项式展开中h≠0只在约分前要求；最后极限变量可正可负。
- id: q4
  prompt: 求导数：f(x) = x³ + 4x² − 5x − 9；y = x⁴/8 − 2x^{5/2}。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 第一式逐项得3x²+8x−5。第二式的实定义域为x≥0；x>0时导数x³/2−5x^(3/2)，在x=0右导数也为0，故该式可延伸到闭域右导数。不能声称x<0的实函数导数。
- id: q5
  prompt: 求导数：1/(x² + 1)；x/(x² + 1)；(1 − x²)/(1 + x²)。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 逐个核验：第一式倒数法则−2x/(x²+1)²；第二式商法则[(x²+1)−2x²]/(x²+1)²=(1−x²)/(x²+1)²；第三式[(−2x)(1+x²)−(1−x²)2x]/(1+x²)²=−4x/(1+x²)²。三式定义域均为ℝ。代x=0分别得0、1、0，检查前两者不可混淆。
- id: q6
  prompt: 求导数：y = sin(3x)cos x；y = tan(2x)；y = sec(1 − x²)。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 第一式乘积加链式：3cos(3x)cosx−sin(3x)sinx。第二式2sec²(2x)，定义域cos(2x)≠0。第三式−2x sec(1−x²)tan(1−x²)，定义域cos(1−x²)≠0。每一内函数导数都已计入；可用x=0分别复算第一项3、第二项2、第三项0。
- id: q7
  prompt: 分层计算：求 y=(x²+1)sin(3x) 的导数。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 乘积法则得2x sin(3x)+(x²+1)·3cos(3x)。在x=0，函数导数3；把表达式代0同得3。
- id: q8
  prompt: 反例：f′(a)=0 是否意味着局部极值？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 否。f(x)=x³在0导数0，但对任意x，x<0时f(x)<0，x>0时f(x)>0，函数穿过水平切线继续递增。驻点只是可导内部点局部极值的必要候选，不是充分条件；x³也没有极值。
glossary:
- en: secant slope
  zh: 割线斜率
  note: '[f(a+h)−f(a)]/h，h≠0'
- en: difference quotient
  zh: 差商
  note: 观察输入增量趋0的平均变化率
- en: derivative
  zh: 导数
  note: 有限差商极限；是函数值，不是原函数值
- en: differentiability
  zh: 可导性
  note: 有限双侧导数存在；端点另用单侧导数
- en: tangent line
  zh: 切线
  note: 有限导数给斜切线；无限斜率按课程约定讨论竖直线
- en: normal line
  zh: 法线
  note: 方向与切线垂直；水平/竖直分别处理
- en: differential
  zh: 微分
  note: dy=f′(x)dx是局部线性项
- en: product / quotient / chain rule
  zh: 乘积／商／链式法则
  note: 公式各有点态可导及非零分母条件
- en: radian
  zh: 弧度
  note: sin x导数公式成立的角度单位
sources:
- file: Topic 3/EMI_Week3_Lecture1.pdf
  pages: 2–7
  note: 圆切线定义的局限、割线、差商与切线极限
- file: 同上
  pages: 8–12
  note: 抛物线切线、截距和面积（图页p8–10按原图定位）
- file: 同上
  pages: 13–18
  note: 斜率、法线、竖直切线与尖点
- file: 同上
  pages: 19–26
  note: 导数定义、微分、定义求导、幂法则
- file: 同上
  pages: 27–32
  note: 可导连续、单侧导数、表与和差倍法则
- file: Topic 3/EMI_Week3_Lecture2.pdf
  pages: 2–10
  note: 乘积、倒数、商法则及条件
- file: 同上
  pages: 11–16
  note: 链式法则与复合次序
- file: 同上
  pages: 17–23
  note: 三角基本极限和sin/cos导数
- file: 同上
  pages: 24–31
  note: tan/sec/cot/csc定义域与导数
---

### 1. 切线从割线极限而来

对图像y=f(x)，固定P=(a,f(a))，取邻点Q=(a+h,f(a+h))，h≠0。割线斜率为 m<sub>sec</sub>(h)=[f(a+h)−f(a)]/h。若h→0时该商趋有限实数m，则称f在a可导，f′(a)=m；切线为y−f(a)=m(x−a)。定义中的连续性不是另加前提：有限差商极限会推出连续。

圆的欧几里得定义（切线与圆只交于一点）不能用作所有曲线的定义。例f(x)=x²(x−1)，在x=0处f(0)=f′(0)=0，切线为y=0；曲线还在x=1再次与这条切线相交。因此“再与曲线相交”不否定切线性，切线应由局部割线方向定义。

令Δy=f(a+h)−f(a)，导数定义等价于 Δy=f′(a)h+o(h)，即残差除以h趋0。这是局部线性近似的严格含义；“微分”dy=f′(a)dx表示这个线性部分，不是说真实增量恒等于微分。可导点取dx=h时，真实增量与线性预测的误差是o(h)。

<figure class="diagram">
<svg aria-label="抛物线上的定点P和移动点Q形成割线，Q趋近P时割线趋于切线；横纵变化量分别为h和f(a+h)-f(a)" role="img" style="max-width:100%;height:auto" viewbox="0 0 620 260" xmlns="http://www.w3.org/2000/svg"><rect fill="var(--surface-alt)" height="260" width="620"></rect><g fill="none" stroke="var(--muted)"><path d="M48 220H590 M90 238V18"></path><path d="M130 195 Q300 195 520 30" stroke="#2563eb" stroke-width="3"></path><path d="M300 111L385 78" stroke="#be123c" stroke-dasharray="6 4" stroke-width="3"></path><path d="M300 111L390 74" stroke="#0f766e" stroke-width="3"></path><path d="M300 111V195 M385 78V195 M300 195H385" stroke="var(--muted)" stroke-dasharray="4 4"></path></g><g fill="var(--ink)" font-size="15"><circle cx="300" cy="111" fill="var(--ink)" r="5"></circle><circle cx="385" cy="78" fill="#be123c" r="5"></circle><text x="282" y="103">P=(a,f(a))</text><text x="391" y="75">Q</text><text x="335" y="217">h</text><text x="306" y="161">Δy</text><text fill="#be123c" x="420" y="112">割线斜率 Δy/h</text><text fill="#0f766e" x="420" y="136">切线斜率 f′(a)</text><text x="565" y="239">x</text><text x="75" y="30">y</text></g></svg>
<figcaption>割线方向由差商决定。只有差商在h→0时有有限极限，才得到有限导数；几何直线的极限还可在某些不可导点成为竖直线。</figcaption>
</figure>

### 2. 斜率、切线和法线的边界

若m有限，法线方向可选(m,−1)，故斜率为−1/m仅在m≠0时成立。m=0时切线水平、法线竖直；切线竖直时法线水平。例y=1/x在x=2处，点(2,1/2)，m=−1/4，切线y=−x/4+1，法线y=4x−15/2。

若有向差商两侧都趋+∞或都趋−∞，按本课定义可称竖直切线x=a，但导数不存在（导数必须是有限实数）。若两侧趋向不同符号无穷，本课讲义按有向斜率约定判为“没有统一有向切线”；从无向直线方向看，斜率±∞代表同一竖直方向，割线仍可能趋于x=a。图形是否尖、导数是否有限、无向切线是否存在，要分别说明。

<figure class="diagram">
<svg aria-label="三个局部曲线对照：绝对值尖角没有唯一切线斜率，立方根曲线有竖直切线，三分之二次幂尖点的无向割线趋于竖直线但有向差商两侧异号" role="img" style="max-width:100%;height:auto" viewbox="0 0 720 255" xmlns="http://www.w3.org/2000/svg"><rect fill="var(--surface-alt)" height="255" width="720"></rect><g fill="none" stroke="#94a3b8"><path d="M25 125H225 M125 235V20 M260 125H460 M360 235V20 M495 125H695 M595 235V20"></path></g><g fill="none" stroke="#2563eb" stroke-width="3"><path d="M60 60L125 125L190 60"></path><path d="M327 215 C346 191 360 155 360 125 C360 95 374 57 400 34"></path><path d="M535 50 C560 72 595 95 595 125 C595 95 630 72 655 50"></path></g><g stroke="#be123c" stroke-dasharray="5 4"><path d="M360 220V30"></path><path d="M595 220V30"></path></g><g fill="var(--ink)" font-size="15"><text x="67" y="24">y=|x|</text><text x="306" y="24">y=∛x</text><text x="540" y="24">y=|x|^(2/3)</text><text x="32" y="250">两侧斜率−1与1</text><text x="279" y="250">差商→+∞</text><text x="502" y="250">无向割线竖直；有向符号相反</text></g></svg>
<figcaption>“导数有限”“有竖直切线”“尖点”是不同判断。源课件对有向差商符号不一致时称无切线；按无向直线极限，右图的尖点仍有竖直切线。</figcaption>
</figure>

例如f(x)=x^(1/3)，a=0时商h^(−2/3)在两侧都趋+∞，有竖直切线。f(x)=|x|^(2/3)，a=0时商右侧为h^(−1/3)→+∞、左侧为−|h|^(−1/3)→−∞，图像尖点。把割线方向视为无向直线时，两侧都趋竖直线x=0；因此不能把“课堂有向导数不存在”误写成“几何上不存在切线”。f(x)=|x|则左右有限斜率−1、1，连唯一无向切线也没有。

### 3. 用定义求导：保留定义域

**平方函数**

[(x+h)²−x²]/h=2x+h，h→0得(x²)′=2x（x∈ℝ）。

**倒数函数**

当x≠0且h足够小时x+h≠0。差商=[1/(x+h)−1/x]/h=−1/[x(x+h)]，故(1/x)′=−1/x²，定义域x≠0。

**平方根**

对x>0且|h|足够小，有[√(x+h)−√x]/h=1/[√(x+h)+√x]→1/(2√x)。在x=0仅能从定义域右侧取h>0，商√h/h=1/√h→+∞；没有有限右导数，几何上有竖直切线。

常数函数导数为0，x′=1。对正整数n，二项式展开得[(x+h)ⁿ−xⁿ]/h=nxⁿ⁻¹+Σ<sub>k=2…n</sub>C(n,k)xⁿ⁻ᵏhᵏ⁻¹；有限和后项趋0，故幂法则(n∈ℕ)成立于全实数。负整数幂用倒数/商法则并排除零点。实指数xᵅ通常在x>0定义并可借助xᵅ=e^(αln x)证明；某些有理指数能扩展到负x或0，但须按指数分母与边界逐项定义。不得不加条件把一个导数表套到整条实轴。

函数x^(5/2)的实定义域含0；在x>0导数为(5/2)x^(3/2)，在0的右差商x^(3/2)→0，因此右导数为0。全实数双侧可导的说法不适用，因为函数未定义于x<0。

### 4. 规则来自差商，而非口诀

若f,g在a可导，则由定义拆分差商直接得(f+g)′=f′+g′及(cf)′=cf′。求值一定先求函数导数，再代点；“把点先代进原函数再求导”只会求一个常数。

**乘积法则**

写f(a+h)g(a+h)−f(a)g(a)=[f(a+h)−f(a)]g(a+h)+f(a)[g(a+h)−g(a)]。除以h后，第一商趋f′(a)，且由g可导知g(a+h)→g(a)；第二项趋f(a)g′(a)。故(fg)′=f′g+fg′，不是f′g′。例如(x²−1)(x³+3)可用乘积法则，亦可展开，两者都给5x⁴−3x²+6x。

**倒数与商法则**

g(a)≠0时，连续性保证a附近g(a+h)≠0；对1/g的差商通分，得(1/g)′=−g′/g²。再用乘积法则于f·(1/g)，得(f/g)′=(f′g−fg′)/g²。原定义域中g≠0的限制必须保留，即使化简后的表达式可延拓到零点。

**链式法则（含内层导数为零）**

设g在a可导，f在b=g(a)可导。写f(b+u)−f(b)=f′(b)u+uε(u)，其中u→0时ε(u)→0（定义ε(0)=0）。再令u=g(a+h)−g(a)=g′(a)h+o(h)。于是复合差商为f′(b)·u/h+ε(u)·u/h，第一项趋f′(b)g′(a)，第二项趋0，故(f∘g)′(a)=f′(g(a))g′(a)。证明不需除以u，因此适用于g′(a)=0或局部反复回到b的情形。Leibniz记号dy/dx=(dy/du)(du/dx)是此定理的速记，不是无条件约分规则。

### 5. 微分与局部误差

固定x，令输入增量dx=h。微分dy=f′(x)h是函数在此点的最佳线性增量；实际变化Δy=f(x+h)−f(x)=dy+o(h)。例f(x)=x²，在x=3、h=0.1时dy=0.6，实际Δy=0.61，误差0.01=h²。对|h|≤r，二次函数误差恰h²≤r²；一般误差估计还需要导数连续性或更强的余项控制，不能仅凭“h小”指定误差上界。

### 6. 三角导数的根：弧度制基本极限

单位圆中对0<θ<π/2比较内接直角三角形、扇形、外切三角形面积，得到sinθ<θ<tanθ。除以正sinθ并取倒数，cosθ<sinθ/θ<1；两端在θ→0⁺趋1。由sinθ/θ为偶函数，左极限相同，故lim sinθ/θ=1。这里扇形面积θ/2仅在θ用弧度时成立。

再由cosθ−1=−2sin²(θ/2)，有(cosθ−1)/θ=−[sin(θ/2)/(θ/2)]sin(θ/2)→0。两极限代入和角公式的差商，得(sin x)′=cos x；用cos x=sin(π/2−x)及链式法则得(cos x)′=−sin x。若用角度，基本极限不是1，导数须含π/180因子。

tan=sin/cos、cot=cos/sin、sec=1/cos、csc=1/sin。商/倒数法则给tan′=sec²，cot′=−csc²，sec′=sec·tan，csc′=−csc·cot；这些公式只在各自分母非零处成立。tan、sec排除x=π/2+kπ；cot、csc排除x=kπ（k∈ℤ）。

### 7. 例题连接与原图

旧例1的抛物线切线、定义求导和乘积/链式例题在下方保留原顺序；图形表示几何含义，代数证明仍是判断的依据。

## 四组例题与可检查解法

<div class="worked-example" markdown="1">
<div class="example-label">例1（原Lecture1文件p8–p12）：用定义求y=x²在(1,1)的切线，并算切线与坐标轴围成面积。</div>

<details class="deep-dive" markdown="1">
<summary>提示、逐步解析与检查</summary>

差商=[(1+h)²−1]/h=2+h，故导数2。切线y−1=2(x−1)，即y=2x−1；截距x=1/2、y=−1，三角形面积为(1/2)|1/2|·|−1|=1/4。一般切点(a,a²)：斜率2a、切线y=2ax−a²，截距x=a/2、y=−a²。若a≠0，面积=|a|³/4；a=0时切线与坐标轴重合，不围成非退化三角形，面积按退化面积记0。源页p10的“面积a³/4”隐含a>0；一般实a须取绝对值。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例2（原Lecture1文件p24–p25）：用定义分别求x²、1/x、√x的导数。</div>

<details class="deep-dive" markdown="1">
<summary>提示、逐步解析与检查</summary>

x²的差商化为2x+h，极限2x（全实数）。1/x的差商化为−1/[x(x+h)]，得−1/x²（x≠0）。√x对x>0有理化后为1/[√(x+h)+√x]，极限1/(2√x)。在x=0只存在右定义域，右差商趋+∞，无有限导数但有竖直切线。三题分别展示展开、通分、共轭；是这三题的策略，不宣称覆盖所有初等求导。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例3（原Lecture2文件p2–p4）：求[(x²−1)(x³+3)]′，用乘积和展开两法核对。</div>

<details class="deep-dive" markdown="1">
<summary>提示、逐步解析与检查</summary>

乘积法则给2x(x³+3)+(x²−1)3x²=5x⁴−3x²+6x。独立展开为x⁵−x³+3x²−3，再逐项求导同样得到5x⁴−3x²+6x。误用f′g′会得到6x³；取x=1，错误值6、正确值8。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例4（原Lecture2文件p16、p26、p30）：求√(1+x²)、(6x−7)⁵、x²sin x的导数。</div>

<details class="deep-dive" markdown="1">
<summary>提示、逐步解析与检查</summary>

分别是x/√(1+x²)，30(6x−7)⁴，2x sinx+x²cosx。第一式x=0得0，与偶函数图像在原点水平相切一致；第二式由内层导数6产生乘数；第三式把两个乘积因子轮流求导相加。

</details>

</div>

## 求导与几何题检查表

1. 先写函数定义域，复合根式/分母尤其要检查。
2. 识别所求对象：导数、单侧导数、切线还是法线。
3. 有限斜率用点斜式；斜率0或竖直时显式写水平/竖直直线。
4. 乘积、商、链式逐层标注；商分母不为0。
5. 根式或端点在原定义域内取相对单侧极限。
6. 将切点代回直线，并用方向向量点积检验法线。
7. 若用微分近似，说明误差是o(dx)，不擅自给误差上界。
