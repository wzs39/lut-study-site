---
id: 62/t7-integration-techniques
course_id: '62'
slug: t7-integration-techniques
chapter: 第 4 章 积分
order: 7
archetype: stem
quality: handcrafted
title: 第 4 章 · 微积分基本定理与积分方法
subtitle: Fundamental Theorem of Calculus and Techniques of Integration
tldr: "建立微积分基本定理（FTC），系统掌握换元换限、分部积分与递推、三角积分代换及有理函数部分分式五大技术。"
prerequisites:
  - "基本求导法则、反三角函数导数出口与指数/对数原函数表"
  - "黎曼和定积分定义、有向面积性质与积分中值定理"
outcomes:
  - "陈述并证明 FTC 两部分定理，计算定积分、分段连续积分与区间平均值"
  - "熟练应用换元法求解复合积分，并在定积分换元时同步改换上下限"
  - "运用分部积分与 LIATE 选 u 优先级求解乘积、循环型积分与高次幂递推公式"
  - "依据幂次奇偶选择三角积分代换或倍角降幂，并运用三类直角三角形三角代换"
  - "先做多项式除法消除假分式，再按四类分母因子展开部分分式并逐项积分"
exam_points:
  - tier: must
    title: "微积分基本定理（FTC）连接了导数与定积分，并直接处理变上限求导"
    detail: "`d/dx ∫ₐˣ f(t)dt = f(x)`（连续前提）；定积分计算 `∫ₐᵇ f(x)dx = F(b) − F(a)`；变上下限复合须用链式法则，如 (∫<sub>x</sub><sup>x²</sup> e<sup>t²</sup> dt)′ = 2x e<sup>x⁴</sup> − e<sup>x²</sup>。"
  - tier: must
    title: "定积分换元法必须同步改换积分上下限，不得混用旧限与新变量"
    detail: "令 `u = g(x)` 后立即把 `x = a, b` 替换为 `u = g(a), g(b)` 并直接算出结果；否则必须完整换回原变量 `x` 再代原限，切忌张冠李戴。"
  - tier: must
    title: "有理函数积分遇到 deg P ≥ deg Q 必须第一步先做多项式长除法"
    detail: "直接对假分式套部分分式会漏掉多项式商 `S(x)` 而整题全错；只有化为 `S + R/Q`（`deg R < deg Q`）后，才能对真分式部分分式分解。"
  - tier: must
    title: "分部积分与三角积分选型策略：LIATE 优先级与“奇次拆留”法则"
    detail: "分部积分选 `u` 优先级为反三角 → 对数 → 幂 → 三角 → 指数；`sinᵐ cosⁿ` 中谁是奇数次幂就拆出一个配 `dx`，令 `u` 等于另一个；全偶则必须倍角降幂。"
  - tier: warn
    title: "两曲线间面积永远是“上函数减去下函数”，交叉区间必须分段拆开"
    detail: "若曲线在积分区间内相交，不分段直接积分会导致正负有向面积互相抵消；求面积前必先解交点并取测试点比较高低。"
  - tier: warn
    title: "三角代换回代原变量时必须借助直角三角形，且显式处理吸并常数"
    detail: "如 `∫ dx/√(4 + x²)` 得 `ln|(√(4 + x²) + x)/2| + C`，拆分出 `−ln 2` 后须明示 `C₁ = C − ln 2`，避免形式与标准答案不符导致困惑。"
practice:
  - id: q1
    prompt: "计算不定积分 `∫ dx/(x² − 9)`。"
    hint: "先因式分解分母 `x² − 9 = (x − 3)(x + 3)`，利用互异线性部分分式拆分（或直接套用公式 `∫ dx/(x² − a²) = (1/(2a))ln|(x − a)/(x + a)| + C`）。"
    answer: "分解 `1/(x² − 9) = (1/6)[1/(x − 3) − 1/(x + 3)]`，逐项积分得 `(1/6)ln|(x − 3)/(x + 3)| + C`（求导还原完全一致）。"
  - id: q2
    prompt: "计算不定积分 `∫ (2x − 3)/√(x² − 3x + 1) dx`。"
    hint: "观察分子 `2x − 3` 恰好等于根号内二次表达式 `x² − 3x + 1` 的导数，可直接凑微分换元。"
    answer: "令 `u = x² − 3x + 1`，则 `du = (2x − 3)dx`。原式化为 ∫ u<sup>−1/2</sup> du = 2√u + C = 2√(x² − 3x + 1) + C。"
  - id: q3
    prompt: "计算三角积分 `∫ sin³ x cos⁸ x dx`。"
    hint: "由于 `sin x` 的幂次 `3` 为奇数，保留一个 `sin x` 与 `dx` 配对，把其余 `sin² x` 换成 `1 − cos² x`，令 `u = cos x`。"
    answer: "令 `u = cos x`，则 `du = −sin x dx`。原式化为 `−∫ (1 − u²)u⁸ du = ∫ (u¹⁰ − u⁸)du = u¹¹/11 − u⁹/9 + C = (1/11)cos¹¹ x − (1/9)cos⁹ x + C`。"
  - id: q4
    prompt: "用三角代换求不定积分 `∫ dx / [x² √(16 − x²)]`（`0 < |x| < 4`）。"
    hint: "看到根式 `√(16 − x²)` 令 `x = 4 sin θ`（`θ ∈ (−π/2, π/2)` 且 `θ ≠ 0`），用直角三角形把 `cot θ` 换回 `x`。"
    answer: "令 `x = 4 sin θ`，则 `dx = 4 cos θ dθ`、`√(16 − x²) = 4 cos θ`。原式化为 `∫ (4 cos θ dθ)/(16 sin² θ · 4 cos θ) = (1/16)∫ csc² θ dθ = −(1/16)cot θ + C`。由直角三角形对边 `x`、斜边 `4`、邻边 `√(16 − x²)` 得 `cot θ = √(16 − x²)/x`，故结果为 `−√(16 − x²)/(16x) + C`。"
  - id: q5
    prompt: "用分部积分求 `∫ x² cos(πx) dx`。"
    hint: "按 LIATE 选 `u = x²`、`dv = cos(πx) dx`，连续执行两次分部积分把 `x²` 降幂至常数。"
    answer: "第一次：`u = x², dv = cos(πx)dx ⇒ v = (1/π)sin(πx)`，得 `(x²/π)sin(πx) − (2/π)∫ x sin(πx)dx`。第二次：`u = x, dv = sin(πx)dx ⇒ v = −(1/π)cos(πx)`，故 `∫ x sin(πx)dx = −(x/π)cos(πx) + (1/π²)sin(πx)`。合并得 `(x²/π)sin(πx) + (2x/π²)cos(πx) − (2/π³)sin(πx) + C`。"
  - id: q6
    prompt: "利用正割递推关系计算定积分 ∫<sub>0</sub><sup>π/4</sup> sec⁵ x dx。"
    hint: "对 `sec⁵ x = sec³ x · sec² x` 做分部积分（令 `u = sec³ x, dv = sec² x dx`）导出 `sec⁵` 与 `sec³` 的递推式。"
    answer: "由递推式 `∫ sec⁵ x dx = (1/4)sec³ x tan x + (3/4)∫ sec³ x dx` 与 `∫ sec³ x dx = (1/2)sec x tan x + (1/2)ln|sec x + tan x|`。代入上下限：在 `x = 0` 处各项均为 `0`；在 `x = π/4` 处 `sec = √2, tan = 1`，得 `(1/4)(2√2) + (3/8)√2 + (3/8)ln(1 + √2) = 7√2/8 + (3/8)ln(1 + √2)`。"
  - id: q7
    prompt: "已知累积变限函数 G(x) = ∫<sub>x</sub><sup>x²</sup> e<sup>t²</sup> dt，求导数 G′(x)。"
    hint: "虽然被积函数没有初等原函数，把积分拆成从 `0` 到 `x²` 减去从 `0` 到 `x`，再结合 FTC 第一部分与链式法则即可。"
    answer: "写成 G(x) = ∫₀<sup>x²</sup> e<sup>t²</sup> dt − ∫₀ˣ e<sup>t²</sup> dt。由 FTC 第一部分及链式法则直接得 G′(x) = e<sup>(x²)²</sup>·(2x) − e<sup>x²</sup>·1 = 2x e<sup>x⁴</sup> − e<sup>x²</sup>，无需先求出原函数。"
  - id: q8
    prompt: "计算反常极限积分 `∫₀¹ x ln x dx`，并说明为什么不能直接套用闭区间连续 FTC。"
    hint: "由于 `ln x` 在 `x = 0` 无定义，先取下限 `ε > 0` 用分部积分算出表达式，再令 `ε → 0⁺` 并用洛必达求 `ε² ln ε` 极限。"
    answer: "`ln x` 在 `x = 0` 无界且无定义，须改写为 lim<sub>ε→0⁺</sub> ∫<sub>ε</sub>¹ x ln x dx。分部取 `u = ln x, dv = x dx` 得 [x²(ln x)/2 − x²/4]<sub>ε</sub>¹ = −1/4 − ε²(ln ε)/2 + ε²/4。由洛必达法则 lim<sub>ε→0⁺</sub> ε² ln ε = 0，故极限为 `−1/4`。"
glossary:
  - en: fundamental theorem of calculus (FTC)
    zh: 微积分基本定理
    note: 揭示“先积后导还原”与“由任一原函数端值差计算定积分”的核心桥梁
  - en: average value of a function
    zh: 函数区间平均值
    note: "`f̄ = (1/(b − a))∫ₐᵇ f(x)dx`，即总有向面积除以区间长度"
  - en: piecewise continuous
    zh: 分段连续
    note: 有限闭区间内仅有有限个跳跃/可去间断点且单侧极限均有限，必可积
  - en: u-substitution & change of limits
    zh: 换元法与换上下限
    note: "∫ₐᵇ f(g(x))g′(x)dx = ∫<sub>g(a)</sub><sup>g(b)</sup> f(u)du，换元必同步改限"
  - en: integration by parts
    zh: 分部积分法
    note: "`∫ u dv = uv − ∫ v du`，按反/对/幂/三/指优先级选取 `u`"
  - en: reduction formula
    zh: 递推公式
    note: 经分部积分将高次幂三角积分降阶为同族低两阶积分
  - en: trigonometric substitution
    zh: 三角代换
    note: 分别用 `a sin θ`、`a tan θ`、`a sec θ` 消去三类二次根式
  - en: improper rational function
    zh: 假分式
    note: 分子多项式次数大于等于分母次数，部分分式分解前必先长除
  - en: partial fractions
    zh: 部分分式分解
    note: 按分母实数因子类型拆为互异/重线性及不可约二次简单分式之和
  - en: irreducible quadratic factor
    zh: 不可约二次因子
    note: 判别式 `Δ < 0` 的二次因子，对应部分分式分子须设为一次式 `Ax + B`
sources:
  - file: Topic 7/EMI_Week7_Lecture.pdf
    pages: p2–p13
    note: FTC 两部分定理证明、函数平均值、分段连续积分与两曲线间面积
  - file: Topic 7/EMI_Week7_Lecture.pdf
    pages: p14–p16
    note: 定积分换元定理证明、`∫₀⁸` 例题及不定积分拆项换元任务
  - file: Topic 7/EMI_Week7_Lecture.pdf
    pages: p17–p24
    note: 四个基础三角积分、三角幂奇偶配对与倍角降幂、积化和差积分
  - file: Topic 7/EMI_Week7_Lecture.pdf
    pages: p25–p28
    note: 三类根式三角代换三角形图解法及两道典型例题
  - file: Topic 7/EMI_Week7_Lecture.pdf
    pages: p29–p37
    note: 分部积分推导与四类例题、循环积分及 `∫ sinⁿ x dx` 递推公式
  - file: Topic 7/EMI_Week7_Lecture.pdf
    pages: p38–p50
    note: 假分式长除法、四类部分分式分解通式、`∫ dx/(x³ + 1)` 及综合训练
---

## 1. 微积分基本定理（FTC）、平均值与区域面积

用黎曼和定义求定积分在计算上极度受限——除了幂函数等极少数情形外，求和公式并不存在。**微积分基本定理（Fundamental Theorem of Calculus, FTC）** 彻底打通了微分与积分的互逆通道：

- **FTC 第一部分（求导还原原函数）**：若 `f` 在包含 `a` 的区间 `I` 上连续，则累积函数 `F(x) = ∫ₐˣ f(t)dt` 在 `I` 上处处可导，且 **`F′(x) = f(x)`**。直观上若 `x′(t)` 是速度表读数，累积面积 `∫ₐᵇ x′(t)dt` 恰等于位移增量。
- **FTC 第二部分（牛顿–莱布尼茨求值公式）**：若 `F` 是 `f` 在区间 `I` 上的**任意**一个原函数（即 `F′ = f`），则 **`∫ₐᵇ f(x)dx = [F(x)]ₐᵇ = F(b) − F(a)`**。

基于 FTC 第二部分，定义 `f` 在 `[a, b]` 上的**平均值**为 **`f̄ = (1/(b − a)) ∫ₐᵇ f(x)dx`**（如 `√x` 在 `[1, 5]` 上平均值为 (1/4)∫₁⁵ x<sup>1/2</sup> dx = (5√5 − 1)/6，切勿误当成两端点函数值平均）。若 `f` 在 `[a, b]` 上仅**分段连续**（即至多有限个间断点且单侧极限有限），依然可积并按区间可加性分段求和——例如某分段函数在 `[0, 1]` 取 `√(1 − x²)`（四分之一圆面积 `π/4`）、在 `(1, 2]` 取常数 `2`（面积 `2`）、在 `(2, 3]` 取 `x − 2`（三角形面积 `1/2`），总积分为 `π/4 + 5/2`。

求两曲线之间的平面面积时，永远遵循**“上函数减去下函数”**：若区域由 `y = 5/(x² + 1)` 与 `y = 1` 在 `[−2, 2]` 围成（交点 `x = ±2` 且内点满足 `5/(x² + 1) ≥ 1`），面积 A = ∫<sub>−2</sub>² [5/(x² + 1) − 1]dx = 2 ∫₀² [5/(x² + 1) − 1]dx = 2(5 tan⁻¹ 2 − 2)。**若两曲线在区间内部有交叉，必须以交点拆成多段分别大减小**，否则正负面积会相互抵消。

<details class="deep-dive" markdown="1">
<summary>深水推导：利用积分中值定理严格证明 FTC 第一与第二部分</summary>

1. **证明 FTC 第一部分**：对 `h ≠ 0`，利用定积分可加性写出差商：
   [F(x + h) − F(x)]/h = (1/h) ∫<sub>x</sub><sup>x+h</sup> f(t)dt。
   因为 `f` 连续，由第六讲积分中值定理必存在介于 `x` 与 `x + h` 之间的点 `ξ`，使该积分恰好等于 `h · f(ξ)`。消去 `h` 后，令 `h → 0` 迫使 `ξ → x`，再由 `f` 的连续性得 `f(ξ) → f(x)`，故 `F′(x) = f(x)`。

2. **证明 FTC 第二部分**：设 `G(x) = ∫ₐˣ f(t)dt`，而 `F` 是任一原函数。由第一部分知 `(F − G)′ = F′ − G′ = f − f = 0`，故 `F(x) − G(x) ≡ C` 为常数。令 `x = a` 得 `C = F(a) − G(a) = F(a)`；再令 `x = b` 即得 `G(b) = F(b) − F(a)`。□

</details>

## 2. 换元积分与分部积分（含递推公式）

**第一类换元（凑微分）**本质上是链式法则的逆向读取：若 `u = g(x)` 可导且 `g′` 连续，对不定积分须在积出 `F(u) + C` 后换回原变量 `x`（例如拆项处理 `∫ (2x − 1)/√(1 − x²) dx = 2∫ x/√(1 − x²) dx − ∫ dx/√(1 − x²) = −2√(1 − x²) − sin⁻¹ x + C`；以及配方处理 `∫ dx/√(6x − x²) = ∫ dx/√(9 − (x − 3)²) = sin⁻¹((x − 3)/3) + C`）。而对于**定积分换元**，定理表明：

∫ₐᵇ f(g(x))g′(x)dx = ∫<sub>g(a)</sub><sup>g(b)</sup> f(u)du

只要把上下限同步更换为 `u = g(a)` 与 `u = g(b)`，就可以直接算出定积分数值，**无须再换回 `x`**，从而避免回代失误。

由乘积法则 `(uv)′ = u′v + uv′` 积分移项得出**分部积分公式（Integration by Parts）**：`∫ u dv = uv − ∫ v du`。选取 `u` 的实战优先级（LIATE 顺口溜）为：**反三角函数 → 对数函数 → 幂函数/多项式 → 三角函数 → 指数函数**（求导能降次或消去超越结构者优先作 `u`，余下全体作 `dv` 须易积分出 `v`）。面对形如 `∫ eˣ cos x dx` 的“指数 × 三角”**循环型**积分，连续两次分部后右端重新出现原积分 `−I`，只需把它移至方程左侧解出 `2I`，立即得 `(1/2)eˣ(sin x + cos x) + C`。

<details class="deep-dive" markdown="1">
<summary>深水推导：定积分换元定理与 ∫ sinⁿ x dx 递推公式推导</summary>

1. **定积分换元证明**：设 `F` 是 `f` 的原函数，由链式法则 `(F ∘ g)′(x) = f(g(x))g′(x)`。根据 FTC 第二部分直接得：
   ∫ₐᵇ f(g(x))g′(x)dx = F(g(b)) − F(g(a)) = ∫<sub>g(a)</sub><sup>g(b)</sup> f(u)du。

2. **三角高次幂递推公式**：考察 `Iₙ = ∫ sinⁿ x dx`（`n ≥ 2`）。取 u = sin<sup>n−1</sup> x、`dv = sin x dx`（`v = −cos x`）：
   Iₙ = −cos x sin<sup>n−1</sup> x + (n − 1)∫ cos² x sin<sup>n−2</sup> x dx。
   把 `cos² x = 1 − sin² x` 代入拆开得 (n − 1)I<sub>n−2</sub> − (n − 1)Iₙ，把 `−(n − 1)Iₙ` 移至左侧合并成 `n Iₙ`，即得递推式：
   ∫ sinⁿ x dx = −(1/n)cos x sin<sup>n−1</sup> x + ((n − 1)/n) ∫ sin<sup>n−2</sup> x dx。
   应用举例：`n = 4` 时降阶为 `−(1/4)cos x sin³ x + (3/4)[−(1/2)sin x cos x + x/2] + C`，展开倍角与用 `cos²` 降幂完全等价。

</details>

## 3. 三角幂次积分与三类三角代换

先把四个基础非平庸三角积分收入囊中（注意 `sec` 积分依靠分子分母同乘 `sec x + tan x` 构造出分母导数）：

| 基础积分 | 精确原函数公式 | 构造代换思路 |
|---|---|---|
| `∫ tan x dx` | `ln\|sec x\| + C` | 写成 `sin x / cos x`，令 `u = cos x` |
| `∫ cot x dx` | `ln\|sin x\| + C` | 写成 `cos x / sin x`，令 `u = sin x` |
| `∫ sec x dx` | `ln\|sec x + tan x\| + C` | 上下同乘 `sec x + tan x` 后令其为 `u` |
| `∫ csc x dx` | `−ln\|csc x + cot x\| + C` | 上下同乘 `csc x − cot x` 后令其为 `u` |

对于三角乘积幂 **`∫ sinᵐ x cosⁿ x dx`**：**哪个幂是奇数，就拆出它的一个因子与 `dx` 凑微分，令 `u` 等于另一个函数**（例如 `∫ sin³ x cos⁸ x dx` 拆 `sin x dx`，令 `u = cos x`）；若 `m, n` **全是偶数**，则禁止硬代换，必须用倍角降幂 `sin² x = (1 − cos 2x)/2` 与 `cos² x = (1 + cos 2x)/2` 逐层降阶（如 `∫ cos⁴ x dx = (3/8)x + (1/4)sin 2x + (1/32)sin 4x + C`）。对于 `secᵐ x tanⁿ x`：若 `sec` 幂 `m` 为偶数，留出 `sec² x dx` 令 `u = tan x`；若 `tan` 幂 `n` 为奇数，留出 `sec x tan x dx` 令 `u = sec x`（利用 `sec² = 1 + tan²`；`csc/cot` 完全对称）。不同频率乘积（如 `∫ sin 2x cos 3x dx`）用积化和差公式拆分。

面对无法直接凑微分的根式 `√(a² − x²)`、`√(a² + x²)`、`√(x² − a²)`（`a > 0`），按**直角三角形毕达哥拉斯关系**实施三类**三角代换**：

| 根式特征 | 标准代换 | 根式化简结果 | 主值角度区间（保证开方非负） |
|---|---|---|---|
| `√(a² − x²)` | `x = a sin θ` | `a cos θ` | `θ ∈ [−π/2, π/2]` |
| `√(a² + x²)` | `x = a tan θ` | `a sec θ` | `θ ∈ (−π/2, π/2)` |
| `√(x² − a²)` | `x = a sec θ` | `±a tan θ` | `x ≥ a` 取 `[0, π/2)`；`x ≤ −a` 取 `(π/2, π]` |

<figure class="diagram">
<svg viewBox="0 0 720 236" role="img" aria-label="三类三角代换对应的直角三角形参考图：分别为 x = a sin θ 对边 x 斜边 a；x = a tan θ 对边 x 邻边 a；x = a sec θ 斜边 x 邻边 a">
  <rect x="16" y="16" width="688" height="204" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <line x1="245" y1="28" x2="245" y2="208" stroke="var(--line)" stroke-dasharray="4 4" stroke-width="1.2"/>
  <line x1="475" y1="28" x2="475" y2="208" stroke="var(--line)" stroke-dasharray="4 4" stroke-width="1.2"/>
  <text x="130" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="var(--accent)">x = a sin θ</text>
  <polygon points="56,162 192,162 192,72" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="2.2"/>
  <polyline points="178,162 178,148 192,148" fill="none" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="86" y="153" font-size="12" font-weight="700" fill="var(--ink)">θ</text>
  <text x="116" y="110" text-anchor="end" font-size="12" fill="var(--ink)">斜边 a</text>
  <text x="200" y="122" font-size="12" fill="var(--ink)">x</text>
  <text x="124" y="182" text-anchor="middle" font-size="11.5" fill="var(--ok)">√(a² − x²)</text>
  <text x="130" y="204" text-anchor="middle" font-size="11" fill="var(--muted)">cos θ = √(a² − x²)/a</text>
  <text x="360" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="var(--accent)">x = a tan θ</text>
  <polygon points="286,162 422,162 422,72" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="2.2"/>
  <polyline points="408,162 408,148 422,148" fill="none" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="316" y="153" font-size="12" font-weight="700" fill="var(--ink)">θ</text>
  <text x="346" y="110" text-anchor="end" font-size="11.5" fill="var(--ok)">√(a² + x²)</text>
  <text x="430" y="122" font-size="12" fill="var(--ink)">x</text>
  <text x="354" y="182" text-anchor="middle" font-size="12" fill="var(--ink)">邻边 a</text>
  <text x="360" y="204" text-anchor="middle" font-size="11" fill="var(--muted)">sec θ = √(a² + x²)/a</text>
  <text x="590" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="var(--accent)">x = a sec θ</text>
  <polygon points="516,162 652,162 652,72" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="2.2"/>
  <polyline points="638,162 638,148 652,148" fill="none" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="546" y="153" font-size="12" font-weight="700" fill="var(--ink)">θ</text>
  <text x="576" y="110" text-anchor="end" font-size="12" fill="var(--ink)">斜边 x</text>
  <text x="658" y="122" text-anchor="middle" font-size="11.5" fill="var(--ok)">√(x²−a²)</text>
  <text x="584" y="182" text-anchor="middle" font-size="12" fill="var(--ink)">邻边 a</text>
  <text x="590" y="204" text-anchor="middle" font-size="11" fill="var(--muted)">tan θ = √(x² − a²)/a</text>
</svg>
<figcaption>图 1 · 三角代换辅助直角三角形：用 θ 定义反解其余三角比，确保代回变量 x 零失误</figcaption>
</figure>

例如计算 `∫ dx/√(4 + x²)`：令 `x = 2 tan θ` 得 `∫ sec θ dθ = ln|sec θ + tan θ| + C = ln|√(4 + x²)/2 + x/2| + C = ln(√(4 + x²) + x) + C₁`（显式记 `C₁ = C − ln 2`，且因 `√(4 + x²) > |x|` 可去掉绝对值）。

## 4. 有理函数积分：先除法，再部分分式

处理任意有理分式 `∫ P(x)/Q(x) dx`，第一步先核查次数：**只要 `deg P ≥ deg Q`（假分式），立即先用多项式除法化为 `S(x) + R(x)/Q(x)`（`deg R < deg Q`）**。如 `∫ (x³ + 3x²)/(x² + 1) dx = ∫ [x + 3 − (x + 3)/(x² + 1)]dx = x²/2 + 3x − (1/2)ln(x² + 1) − 3 tan⁻¹ x + C`。四条基础线性/二次分母公式是收尾积木：

| 基本分母类型 | 不定积分结果 |
|---|---|
| `∫ dx / (ax + b)` | `(1/a) ln\|ax + b\| + C` |
| `∫ x dx / (x² ± a²)` | `(1/2) ln\|x² ± a²\| + C` |
| `∫ dx / (x² + a²)` | `(1/a) tan⁻¹(x/a) + C` |
| `∫ dx / (x² − a²)` | `(1/(2a)) ln\|(x − a)/(x + a)\| + C` |

对真分式 `R(x)/Q(x)`，先将分母 `Q` 在实数域分解为一次因子与不可约二次因子（`Δ < 0`）的乘积，再按因子结构写部分分式展开（通分后用“代入特征根”与“比较同次项系数”求解待定字母）：
1. **互异线性因子** `(x − a)(x − b)`：拆为 `A/(x − a) + B/(x − b)`；
2. **重复线性因子** `(x − a)ᵏ`：须写出全幂次 `A₁/(x − a) + A₂/(x − a)² + … + Aₖ/(x − a)ᵏ`（如 `1/(x(x − 1)²) = 1/x − 1/(x − 1) + 1/(x − 1)²`）；
3. **不可约二次因子** `ax² + bx + c`（`Δ < 0`）：分子设为一次式 `(Ax + B)/(ax² + bx + c)`；
4. **重复不可约二次因子** `(ax² + bx + c)ᵏ`：对应 `k` 项 `(Aᵢx + Bᵢ)/(ax² + bx + c)ⁱ`。

遇到不可约二次项时，典型技法是“**拆凑分母导数得 `ln`，余项配方套 `tan⁻¹`**”：例如 `∫ dx/(x³ + 1)` 分解为 `(1/3)/(x + 1) + (−x/3 + 2/3)/(x² − x + 1)`；把二次项分子改写为 `−(1/6)(2x − 1) + 1/2` 且把分母配方为 `(x − 1/2)² + (√3/2)²`，立即积出 `(1/3)ln|x + 1| − (1/6)ln(x² − x + 1) + (1/√3)tan⁻¹((2x − 1)/√3) + C`。

## 5. 典型例题精讲与积分决策清单

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · FTC 第二部分计算定积分的代限防错操作</div>

计算定积分：(a) `∫₀² (x² − x)dx`；(b) ∫<sub>−1</sub>² (x² − 3x + 2)dx。

1. **(a) 标准计算**：原函数 `F(x) = x³/3 − x²/2`。代入两端点：`F(2) − F(0) = (8/3 − 2) − 0 = 2/3`。
2. **(b) 负下限括号防错**：原函数 `F(x) = x³/3 − 3x²/2 + 2x`。先独立算上端 `F(2) = 8/3 − 6 + 4 = 2/3`，再独立算下端 `F(−1) = −1/3 − 3/2 − 2 = −23/6`，最后整块相减：`2/3 − (−23/6) = 27/6 = 9/2`。切勿中途直接心算正负合并。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 定积分换元同时改换上下限的标准示范</div>

计算定积分 `∫₀⁸ cos(√(x + 1)) / √(x + 1) dx`。

1. **设新变量并求微分**：令 `u = √(x + 1)`（即 `u² = x + 1`），两边微分得 `2u du = dx`，故 `dx / √(x + 1) = 2 du`。
2. **同步换上下限**：当 `x = 0` 时 `u = 1`；当 `x = 8` 时 `u = 3`。
3. **直接求值（无需回代 x）**：原式 `= ∫₁³ 2 cos u du = 2[sin u]₁³ = 2(sin 3 − sin 1)`。无计算器考试必须保留精确符号表达式（若要求估算，`sin 3 ≈ 0.141, sin 1 ≈ 0.841 ⇒ ≈ −1.40`）。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 3 · 分部积分两次降幂与含反正切乘积拆项</div>

求不定积分：(a) `∫ x² eˣ dx`；(b) `∫ x tan⁻¹ x dx`。

1. **(a) 两次分部降幂**：第一次取 `u = x², dv = eˣ dx` 得 `x² eˣ − 2∫ x eˣ dx`；第二次取 `u = x, dv = eˣ dx` 得 `∫ x eˣ dx = x eˣ − eˣ`。合并整理为 `eˣ(x² − 2x + 2) + C`。
2. **(b) 反三角先作 u 配合分式拆项**：依 LIATE 取 `u = tan⁻¹ x, dv = x dx`（故 `du = dx/(1 + x²), v = x²/2`），得 `(x²/2)tan⁻¹ x − (1/2)∫ x²/(1 + x²) dx`。分子加减 `1` 拆项：`x²/(1 + x²) = 1 − 1/(1 + x²)`，积分为 `x − tan⁻¹ x`。回代整理为 `((x² + 1)/2)tan⁻¹ x − x/2 + C`。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 4 · 有理函数四步全流程与独立求导验算</div>

计算 `∫ (x³ + 2)/(x³ − x) dx`。

1. **多项式除法**：因为分子次数等于分母次数，先拆分 `(x³ + 2)/(x³ − x) = (x³ − x + x + 2)/(x³ − x) = 1 + (x + 2)/(x³ − x)`。
2. **分母分解与部分分式**：`x³ − x = x(x − 1)(x + 1)`（互异线性），设 `(x + 2)/(x(x − 1)(x + 1)) = A/x + B/(x − 1) + C/(x + 1)`。去分母得 `x + 2 = A(x − 1)(x + 1) + Bx(x + 1) + Cx(x − 1)`。分别代 `x = 0, 1, −1` 解得 `A = −2, B = 3/2, C = 1/2`。
3. **逐项积分**：原式 `= x − 2 ln|x| + (3/2)ln|x − 1| + (1/2)ln|x + 1| + C`。
4. **独立验算（不可拿单点值对比）**：绝对不能把 `F(2)` 去和 `f(2) = 10/6` 比大小，必须对结果求导还原被积函数：`1 − 2/x + 3/(2(x − 1)) + 1/(2(x + 1))` 通分合并分子得 `x(x² − 1) − 2(x² − 1) + (3/2)x(x + 1) + (1/2)x(x − 1) = x³ + 2` ✓。

</div>

### 积分方法五步决策清单

1. **先扫基本表与直接换元**：检查是否为 `f′/f`、`f(g)g′` 或反三角公式；定积分换元务必当场改换上下限。
2. **异族乘积用分部**：按反/对/幂/三/指选取 `u`；指数乘三角连用两次后移项解方程。
3. **纯三角幂看奇偶**：有奇次幂就拆留一个配 `dx`，全偶用倍角降幂，`sec/tan` 看 `sec` 偶或 `tan` 奇。
4. **二次根式三角代换**：无现成一次项导数配凑时，画直角三角形选 `a sin θ, a tan θ, a sec θ` 并留意吸收常数。
5. **有理分式先长除**：`deg P ≥ deg Q` 先除后拆，部分分式求导还原检查全对后再定稿。
