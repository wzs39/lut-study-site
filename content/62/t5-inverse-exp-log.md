---
id: 62/t5-inverse-exp-log
course_id: '62'
slug: t5-inverse-exp-log
chapter: 第 3 章 超越函数与极限技巧
order: 5
archetype: stem
quality: handcrafted
title: 第 3 章 · 反函数、指数与对数
subtitle: Inverse Functions, Exponential and Logarithmic Functions
tldr: "建立反函数可逆判别与导数公式、指数与对数的面积及反演定义、对数求导法、增长阶对比与三大动态模型。"
prerequisites:
  - "函数单射判别（水平线检验）及定义域与值域转换"
  - "链式法则、隐函数求导、夹逼定理与一阶微分方程初值问题"
outcomes:
  - "证明函数一一对应并求解反函数及其在给定点处的导数（先找原像再取倒数）"
  - "严格区分指数函数 aˣ 与幂函数 xᵃ，熟练应用六组指数与对数运算法则"
  - "理解 ln x 的面积定义、e 的定义及互逆恒等式，掌握 ∫dx/x = ln|x| + C"
  - "运用对数求导法处理变底变指数函数，并应用对数/幂/指数增长阶极限"
  - "建立指数增长衰减、牛顿冷却定律与 Logistic 模型并求精确时间与稳态容量"
exam_points:
  - tier: must
    title: "反函数导数公式 (f⁻¹)′(y₀) = 1/f′(x₀) 必须先解原像 f(x₀) = y₀"
    detail: "先用 `f′ > 0`（或 `f′ < 0`）证明严格单调故可逆，再试算或解出满足 `f(x₀) = y₀` 的 `x₀`，最后算 `1/f′(x₀)`；直接把 `y₀` 代进 `f′` 必错。"
  - tier: must
    title: "严格区分指数函数 aˣ（底固定、变指）与幂函数 xᵃ（底变化、定指）"
    detail: "两者求导法则截然不同：`d/dx(x²) = 2x`、d/dx(x^π) = π x<sup>π−1</sup>，而 `d/dx(2ˣ) = 2ˣ ln 2`、`d/dx(πˣ) = πˣ ln π`；底与指同变则须用对数求导法。"
  - tier: must
    title: "对数积分公式必须保留绝对值：∫ dx/x = ln|x| + C（x ≠ 0）"
    detail: "因为对数真数仅接受正数，在负区间 `x < 0` 上 `(ln(−x))′ = (−1)/(−x) = 1/x`；同理 `∫ dx/(ax + b) = (1/a)ln|ax + b| + C`，漏绝对值会丢失负半轴解。"
  - tier: must
    title: "牛顿冷却与指数增长应用题须分辨“总共经历时间”与“还需额外时间”"
    detail: "统一模板 dy/dt = k(y − a) ⇒ y = a + (y₀ − a)e<sup>kt</sup>。先由已知时刻定出 `k`（保留 `ln` 精确式），再求目标时刻 `t`，若题目问“再过多久”必须减去已过时长。"
  - tier: warn
    title: "f⁻¹(x) 表示反函数而非倒数 1/f(x)，且绘制同图须统一以 x 为自变量"
    detail: "原函数图像 `(a, b)` 对应反函数 `(b, a)`，几何上关于直线 `y = x` 反射；水平渐近线 `y = 0` 反射后成为对数的竖直渐近线 `x = 0`。"
  - tier: warn
    title: "增长阶极限 lim (ln x)/xᵃ = 0 与 lim xᵃ/eˣ = 0（a > 0）可直接引用"
    detail: "对任意正指数 `a > 0`，对数永远慢于正幂、正幂永远慢于指数；在无计算器考试中遇到 x e<sup>−x</sup> 或 `(ln x)/x` 极限可直接引用该定理。"
practice:
  - id: q1
    prompt: "证明函数 `f(x) = x³ + x` 在 `ℝ` 上存在反函数，并求反函数在 `2` 处的导数 `(f⁻¹)′(2)`。"
    hint: "先求 `f′(x)` 判断严格单调性以证一一对应；再观察或解出使 `f(x₀) = 2` 的实数原像 `x₀`。"
    answer: "因 `f′(x) = 3x² + 1 > 0` 对一切 `x ∈ ℝ` 成立，故 `f` 严格递增从而一一对应，反函数存在。令 `f(x₀) = x₀³ + x₀ = 2`，试得唯一原像 `x₀ = 1`。因此 `(f⁻¹)′(2) = 1/f′(1) = 1/(3·1² + 1) = 1/4`。"
  - id: q2
    prompt: "不使用计算器化简下列对数与指数式：(a) `log₂ 10 + log₂ 12 − log₂ 15`；(b) 3<sup>log₉ 4</sup>；(c) log<sub>√2</sub>(2⁵)。"
    hint: "综合运用对数和差法则 `log(ab/c)` 与换底公式 `log_b x = (ln x)/(ln b)` 统一底数。"
    answer: "(a) `log₂(10 × 12 / 15) = log₂ 8 = 3`；(b) 因 `log₉ 4 = (ln 4)/(ln 9) = (2 ln 2)/(2 ln 3) = log₃ 2`，故 3<sup>log₉ 4</sup> = 3<sup>log₃ 2</sup> = 2；(c) ln(2⁵)/ln(2<sup>1/2</sup>) = (5 ln 2)/((1/2)ln 2) = 10。"
  - id: q3
    prompt: "求下列函数的导数并指明定义域：(a) `y = log₁₀(cos x)`；(b) `f(x) = xᵃ − aˣ`（`a > 0`）；(c) y = x<sup>ln x</sup>（`x > 0`）。"
    hint: "(a) 要求 `cos x > 0`；(b) 注意区分幂函数与指数函数；(c) 先写成 e<sup>(ln x)²</sup> 或两边取对数求导。"
    answer: "(a) `y′ = (−sin x)/(cos x · ln 10) = −tan x / ln 10`（要求 `cos x > 0`）；(b) f′(x) = a x<sup>a−1</sup> − aˣ ln a（`x > 0`）；(c) 取对数 `ln y = (ln x)²`，求导 `y′/y = 2(ln x)/x`，故 y′ = x<sup>ln x</sup> · (2 ln x)/x（`x > 0`）。"
  - id: q4
    prompt: "求下列不定积分：(a) ∫ e<sup>3x</sup> dx；(b) `∫ dx/(2x)`；(c) `∫ 2ˣ dx`。"
    hint: "注意第二题对数积分必须带绝对值，第三题别漏除以底数的自然对数 `ln 2`。"
    answer: "(a) (1/3)e<sup>3x</sup> + C；(b) `(1/2)∫ dx/x = (1/2)ln|x| + C`（`x ≠ 0`）；(c) 由 `∫ aˣ dx = aˣ/ln a + C` 得 `2ˣ/ln 2 + C`。"
  - id: q5
    prompt: "某放射性物质每小时衰变 10%（每小时保留 90%），求其半衰期的精确表达式。"
    hint: "以小时为单位建立比例模型 y(t) = 0.9<sup>t</sup>，令 `y(t) = 1/2` 两边取自然对数。"
    answer: "设初始量为 `1`，`t` 小时后剩余比例 y(t) = 0.9<sup>t</sup>。半衰期满足 0.9<sup>t</sup> = 1/2，两边取自然对数得 `t ln(9/10) = −ln 2`，故精确半衰期 `t = ln 2 / ln(10/9)` 小时（数值约 `6.58` 小时）。"
  - id: q6
    prompt: "解指数方程 3<sup>x−1</sup> = 2ˣ，并写出两种等价的对数表达形式。"
    hint: "两边同取自然对数把指数拉到系数位置整理成一次方程；或先把含 `x` 项集中成 `(3/2)ˣ = 3`。"
    answer: "方法一：两边取 `ln` 得 `(x − 1)ln 3 = x ln 2 ⇒ x(ln 3 − ln 2) = ln 3 ⇒ x = ln 3 / ln(3/2)`。方法二：改写为 `(3/2)ˣ = 3`，直接得等价形式 x = log<sub>3/2</sub> 3。"
  - id: q7
    prompt: "已知 f(x) = e<sup>2x</sup> + x，说明它可逆并计算 `(f⁻¹)′(1)`。"
    hint: "检查 `f′(x)` 符号以确定单射性，再试算 `x₀ = 0` 验证 `f(0) = 1`。"
    answer: "f′(x) = 2e<sup>2x</sup> + 1 > 0 在 `ℝ` 上恒正，故 `f` 严格递增且可逆。注意到 `f(0) = e⁰ + 0 = 1`，即 `1` 的原像为 `x₀ = 0`。由反函数求导公式得 `(f⁻¹)′(1) = 1/f′(0) = 1/(2 + 1) = 1/3`。"
  - id: q8
    prompt: "运用对数求导法计算 `y = xˣ` 在实数域 `x > 0` 上的导数，并说明为什么不能直接用幂法则。"
    hint: "由于底数与指数同时含变量 `x`，先对等式取 `ln` 化为乘积 `x ln x`，再对 `x` 隐式求导。"
    answer: "对 `x > 0` 恒有 `y = xˣ > 0`。两边取自然对数得 `ln y = x ln x`，两边对 `x` 求导得 `y′/y = 1·ln x + x·(1/x) = ln x + 1`，回代 `y` 得 `y′ = xˣ(ln x + 1)`。幂法则要求指数为常数、指数法则要求底数为常数，两者均不适用。"
glossary:
  - en: inverse function
    zh: 反函数
    note: "满足 `y = f⁻¹(x) ⟺ x = f(y)`，仅对一一对应函数存在，非倒数 `1/f`"
  - en: horizontal line test
    zh: 水平线检验
    note: 任意水平线至多交图像一点，等价于函数单射（可逆前提）
  - en: cancellation identities
    zh: 消去恒等式
    note: "`f⁻¹(f(x)) = x`（`x ∈ dom f`）且 `f(f⁻¹(x)) = x`（`x ∈ range f`）"
  - en: derivative of inverse
    zh: 反函数导数
    note: "`(f⁻¹)′(y) = 1/f′(x)`（`y = f(x)` 且 `f′(x) ≠ 0`），切线斜率互为倒数"
  - en: algebraic vs transcendental
    zh: 代数函数与超越函数
    note: 代数函数由多项式有限次四则与开方构成；指数、对数、三角均为超越函数"
  - en: exponential vs power function
    zh: 指数函数与幂函数
    note: "`aˣ` 变量在指数（导数含 `ln a`）；`xᵃ` 变量在底数（导数用幂法则）"
  - en: natural logarithm (ln x)
    zh: 自然对数
    note: 曲线 `y = 1/t` 在 `[1, x]` 下的有向面积，导数为 `1/x`（`x > 0`）"
  - en: Euler's number (e)
    zh: 欧拉数 e
    note: "满足 `ln e = 1` 的唯一底数，`e ≈ 2.71828…`，`eˣ` 为 `ln x` 的反函数"
  - en: logarithmic differentiation
    zh: 对数求导法
    note: 两边取 `ln` 化乘除幂为加减乘再隐式求导，专治变底变指与多因子连乘"
  - en: Newton's law of cooling
    zh: 牛顿冷却定律
    note: "`dy/dt = k(y − a)` 描述温差按指数逼近环境温度 `a` 的过程"
  - en: logistic model
    zh: Logistic 有限增长模型
    note: "`dy/dt = k(1 − y/L)y`，在环境容量 `L` 限制下由 `S` 形曲线逼近上限"
sources:
  - file: Topic 5/EMI_Week5_Lecture1.pdf
    pages: p2–p11
    note: 反函数定义与五条性质、镜像反射及反函数导数证明（`x³ + x` 例题）
  - file: Topic 5/EMI_Week5_Lecture1.pdf
    pages: p12–p19
    note: 代数与超越函数判别、指数与幂函数对比、对数函数定义与渐近行为
  - file: Topic 5/EMI_Week5_Lecture1.pdf
    pages: p20–p31
    note: "`ln x` 面积定义、夹逼证 `(ln x)′ = 1/x`、`ln(xy)` 恒等式及 `eˣ` 反函数推导"
  - file: Topic 5/EMI_Week5_Lecture2.pdf
    pages: p2–p13
    note: 指数对数六法则、欧拉数 `e`、一般底导数、对数求导法与核心积分表
  - file: Topic 5/EMI_Week5_Lecture2.pdf
    pages: p14–p16
    note: 链式不等式与对数、幂函数、指数函数增长阶极限及证明
  - file: Topic 5/EMI_Week5_Lecture2.pdf
    pages: p17–p28
    note: 指数增长/衰减、广义模型、牛顿冷却定律与 Logistic 模型参数求解
---

## 1. 反函数存在性、几何对称与反函数求导

若函数 `f` 在定义域 `D` 上是**一一对应（One-to-One / 单射）**的（即图像通过水平线检验，且可通过单调性 f′ &gt; 0 或 f′ &lt; 0 充分判别），则值域 `R` 中每个 `x` 唯一对应 `D` 中的 `y`，由此定义**反函数（Inverse Function）** `f⁻¹`：

`y = f⁻¹(x) ⟺ x = f(y)`

务必时刻警惕记号陷阱：`f⁻¹(x)` 绝非倒数 `1/f(x)`。反函数的五大性质直接源于交换输入与输出角色：① `dom f⁻¹ = range f`；② `range f⁻¹ = dom f`；③ 消去恒等式 `f⁻¹(f(x)) = x`（`x ∈ D`）与 `f(f⁻¹(x)) = x`（`x ∈ R`）；④ `(f⁻¹)⁻¹ = f`；⑤ 若将反函数自变量改记为 `x`，其图像正是 `f` 图像关于直线 `y = x` 的**镜像反射**（因点 `(a, b)` 在 `f` 上等价于 `(b, a)` 在 `f⁻¹` 上）。例如 `f(x) = √(2x + 1)`（`x ≥ −1/2`，值域 `[0, ∞)`）的反函数必须限制为 `f⁻¹(x) = (x² − 1)/2`（**`x ≥ 0`**），丢掉定义域限制就会变成非单射抛物线全支。

当 `f` 在区间 `I` 上可导且 `f′(x) ≠ 0` 时，由定义 `f(f⁻¹(x)) = x` 两边对 `x` 用链式法则求导得 `f′(f⁻¹(x))·(f⁻¹)′(x) = 1`，立得**反函数导数公式**：

`(f⁻¹)′(y₀) = 1 / f′(x₀)`，其中 `y₀ = f(x₀)`。

几何上，关于 `y = x` 对称的两点切线倾角互余（和为 `90°`），斜率恰互为倒数 `dx/dy = 1/(dy/dx)`。**计算核心步骤是“先解原像”**：要求 `(f⁻¹)′(2)` 必须先解出 `f(x₀) = 2` 的输入 `x₀`（不可直接把 `2` 代入 `f′`）。例如 `f(x) = x³ + x` 因 `f′(x) = 3x² + 1 > 0` 处处可逆，令 `x₀³ + x₀ = 2` 试得唯一原像 `x₀ = 1`，于是 `(f⁻¹)′(2) = 1/f′(1) = 1/4`。

由反演视角可将初等函数划分为两大阵营：**代数函数**（由多项式经有限次四则运算与开方构成）与**超越函数**（无法满足任何以 `x` 多项式为系数的非零方程 `pₙ(y)xⁿ + … + p₀(y) = 0`，如 `sin x, aˣ, ln x`；该术语由 Leibniz 于 1682 年引入，Euler 于 1748 年系统化分类）。

## 2. 指数函数、对数函数与自然对数 ln x 的面积起源

给定固定底数 `a > 0`，指数函数 `f(x) = aˣ` 在整数、有理数指数基础上，对无理数 `x` 通过有理数逼近极限 aˣ = lim<sub>r→x, r∈ℚ</sub> a^r 连续延拓至全实轴 `ℝ`。必须与幂函数严格区分：

| 类别 | 表达式特征 | 变量所在位置 | 定义域与值域（`a > 0, a ≠ 1`） | 求导法则 |
|---|---|---|---|---|
| 指数函数 | `f(x) = aˣ` | 变量在**指数**上 | 定义域 `(−∞, ∞)`，值域 `(0, ∞)` | `aˣ ln a` |
| 幂函数 | `g(x) = xᵃ` | 变量在**底数**上 | `x > 0`（随 `a` 而定） | a x<sup>a−1</sup> |

当 `a > 0` 且 `a ≠ 1` 时，`aˣ` 严格单调（`a > 1` 递增、`0 < a < 1` 递减）且过 `(0, 1)`，故存在反函数——**以 `a` 为底的对数函数** `y = log_a x ⟺ x = aʸ`，定义域 `(0, ∞)`、值域 `(−∞, ∞)`，图像过 `(1, 0)`。指数函数以 `x` 轴 `y = 0` 为水平渐近线（无竖直渐近线），经 `y = x` 反射后，对数函数恰好以 `y` 轴 `x = 0` 为竖直渐近线（`x → 0⁺` 时趋 `−∞` 或 `+∞`，无水平渐近线）。

对任意 `a, b > 0`（且底数不等于 `1`）、`x, y > 0`，必须熟记六条指数律（`a⁰ = 1`, a<sup>x+y</sup> = aˣaʸ, a<sup>−x</sup> = 1/aˣ, a<sup>x−y</sup> = aˣ/aʸ, (aˣ)ʸ = a<sup>xy</sup>, `(ab)ˣ = aˣbˣ`）与六条对数律（`log_a 1 = 0`, `log_a(xy) = log_a x + log_a y`, `log_a(x/y) = log_a x − log_a y`, `log_a(1/y) = −log_a y`, `log_a(xʳ) = r log_a x`, 换底公式 `log_b x = (log_a x)/(log_a b)`）。它们把乘除与幂运算降级为加减与乘法。

微积分采用最自然的底数——通过**有向面积**定义自然对数：**自然对数 `ln x`**（`x > 0`）定义为曲线 `y = 1/t`、`t` 轴与竖线 `t = 1, t = x` 所围成的面积 `Aₓ`（当 `x ≥ 1` 时取正 `+Aₓ`，当 `0 < x < 1` 时取负 `−Aₓ`，使 `ln 1 = 0` 且严格递增）。使面积恰好等于 `1`（即 `ln e = 1`）的右端点定义**欧拉数 `e`**（`e = 2.7182818284… = 1 + 1/1! + 1/2! + 1/3! + …`），而 `ln x` 的反函数正是自然指数函数 `eˣ`（`y = eˣ ⟺ x = ln y`）。

<figure class="diagram">
<svg viewBox="0 0 680 256" role="img" aria-label="双面板图：左面板展示自然指数函数 eˣ 与自然对数 ln x 关于直线 y = x 对称以及水平与竖直渐近线互补；右面板展示自然对数面积定义下 (ln(x+h)−ln x) 被两个矩形夹逼证明导数为 1/x">
  <rect x="16" y="16" width="648" height="224" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <line x1="340" y1="28" x2="340" y2="228" stroke="var(--line)" stroke-dasharray="4 4" stroke-width="1.2"/>
  <text x="178" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">镜像对称：y = eˣ 与 y = ln x</text>
  <line x1="42" y1="164" x2="316" y2="164" stroke="var(--line-strong)" stroke-width="1.5"/>
  <line x1="128" y1="224" x2="128" y2="54" stroke="var(--line-strong)" stroke-width="1.5"/>
  <line x1="68" y1="224" x2="246" y2="56" stroke="var(--muted)" stroke-dasharray="5 4" stroke-width="1.4"/>
  <path d="M48 160 Q112 156 128 136 Q152 104 176 58" fill="none" stroke="var(--accent)" stroke-width="2.8"/>
  <path d="M132 222 Q136 176 156 164 Q192 142 302 108" fill="none" stroke="var(--ok)" stroke-width="2.8"/>
  <circle cx="128" cy="136" r="4" fill="var(--accent)"/>
  <circle cx="156" cy="164" r="4" fill="var(--ok)"/>
  <text x="108" y="132" text-anchor="end" font-size="11" fill="var(--accent)">(0, 1)</text>
  <text x="158" y="182" font-size="11" fill="var(--ok)">(1, 0)</text>
  <text x="186" y="72" font-size="12" font-weight="700" fill="var(--accent)">eˣ</text>
  <text x="276" y="102" font-size="12" font-weight="700" fill="var(--ok)">ln x</text>
  <text x="252" y="66" font-size="11.5" fill="var(--muted)">y = x</text>
  <text x="510" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">面积夹逼：y = 1/t 求导 (ln x)′</text>
  <line x1="364" y1="204" x2="646" y2="204" stroke="var(--line-strong)" stroke-width="1.5"/>
  <line x1="384" y1="220" x2="384" y2="54" stroke="var(--line-strong)" stroke-width="1.5"/>
  <rect x="468" y="114" width="66" height="90" fill="var(--warn-soft)" stroke="var(--warn)" stroke-dasharray="4 3" stroke-width="1.3"/>
  <rect x="468" y="142" width="66" height="62" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.4"/>
  <path d="M402 66 Q438 96 468 114 Q500 132 534 142 Q582 158 634 168" fill="none" stroke="var(--ink)" stroke-width="2.6"/>
  <text x="468" y="220" text-anchor="middle" font-size="11.5" fill="var(--ink)">x</text>
  <text x="534" y="220" text-anchor="middle" font-size="11.5" fill="var(--ink)">x+h</text>
  <text x="546" y="112" font-size="11" fill="var(--warn)">上界高 1/x</text>
  <text x="546" y="138" font-size="11" fill="var(--accent)">下界高 1/(x+h)</text>
</svg>
<figcaption>图 1 · 左图：eˣ 与 ln x 关于 y = x 反射，渐近线由水平互换为竖直；右图：利用矩形面积夹逼证得 (ln x)′ = 1/x</figcaption>
</figure>

<details class="deep-dive" markdown="1">
<summary>深水推导：由面积夹逼证明 (ln x)′ = 1/x 及恒等式 ln(xy) = ln x + ln y</summary>

**1. 导数证明**：对 `x > 0` 与 `h > 0`，`ln(x + h) − ln x` 等于曲线 `1/t` 在 `[x, x + h]` 下的面积。因 `1/t` 严格递减，该曲边梯形面积严格介于右端点内接矩形与左端点外接矩形面积之间：

`h / (x + h) < ln(x + h) − ln x < h / x`。

三边同除以 `h > 0` 得 `1/(x + h) < [ln(x + h) − ln x]/h < 1/x`。令 `h → 0⁺`，左端 `1/(x + h) → 1/x`，由夹逼定理得右导数为 `1/x`（对 `h < 0` 对称翻转不等号亦得左导数 `1/x`）。

**2. 乘积变加法证明**：固定 `y > 0`，构造函数 `g(x) = ln(xy) − ln x`（`x > 0`）。由链式法则求导得 `g′(x) = (1/(xy))·y − 1/x = 0`，由 MVT 推论 `g(x)` 必为常数！代入特值 `x = 1` 得该常数 `g(1) = ln y − ln 1 = ln y`，故 `ln(xy) = ln x + ln y`。

</details>

## 3. 指数对数求导积分表与对数求导法

由于 `ln x` 仅在 `x > 0` 有定义，考察 `ln|x|`（`x ≠ 0`）在负半轴上的导数：`x < 0` 时 `ln|x| = ln(−x)`，链式法则给 `(1/(−x))·(−1) = 1/x`，从而得到含绝对值的核心公式 **`d/dx ln|x| = 1/x`** 与 **`∫ dx/x = ln|x| + C`**（`x ≠ 0`）。利用任意底数换写 aˣ = e<sup>x ln a</sup> 与 `log_a x = ln x / ln a`，立即推导一般求导与积分表（并顺带用 xᵃ = e<sup>a ln x</sup> 严格证明了任意实数指数幂法则 (xᵃ)′ = e<sup>a ln x</sup> · (a/x) = a x<sup>a−1</sup>）：

| 原函数导数公式 | 对应基础积分公式（不可省略常数 `C` 与绝对值） |
|---|---|
| `(ln\|x\|)′ = 1/x`（`x ≠ 0`） | `∫ dx/x = ln\|x\| + C` |
| `(log_a \|x\|)′ = 1/(x ln a)` | `∫ dx/(x ln a) = log_a\|x\| + C` |
| (e<sup>kx</sup>)′ = k e<sup>kx</sup> | ∫ e<sup>kx</sup> dx = e<sup>kx</sup>/k + C（`k ≠ 0`） |
| (a<sup>kx</sup>)′ = k a<sup>kx</sup> ln a | ∫ a<sup>kx</sup> dx = a<sup>kx</sup>/(k ln a) + C（`k ≠ 0, a > 0, a ≠ 1`） |

面对**变底变指数函数** y = f(x)<sup>g(x)</sup>（要求 `f(x) > 0`），既不能套幂法则也不能套指数法则。两条等效标准路径是：**路径 A（指数改写）**写成 y = e<sup>g(x) ln f(x)</sup> 后直接链式求导；**路径 B（对数求导法）**两边先取 `ln y = g(x) ln f(x)` 再对 `x` 隐式求导 `y′/y = g′ ln f + g(f′/f)`，最后乘回 `y`。例如对 y = x<sup>ln x</sup>（`x > 0`），取对数 `ln y = (ln x)²` 得 y′ = x<sup>ln x</sup> · (2 ln x)/x。对含多因子连乘连除的复杂分式，对数求导法同样能把乘除拆为加减。

## 4. 增长阶比较与三大指数动态模型

对于所有 `x > 0`，由函数凸凹切线位置关系成立基本链式不等式：

`ln x ≤ x − 1 < x < x + 1 ≤ eˣ`

（左边仅在 `x = 1` 取等，右边仅在 `x = 0` 取等）。当自变量趋向无穷大时，三种函数族的增长速度呈绝对层级差异：**对数永远输给任何正幂，任何正幂永远输给指数**：

- lim<sub>x→∞</sub> (ln x) / xᵃ = 0（对任意 `a > 0`）
- lim<sub>x→∞</sub> xᵃ / eˣ = 0（对任意 `a > 0`）

<details class="deep-dive" markdown="1">
<summary>深水推导：不用洛必达，直接由链式不等式证明两条增长阶极限</summary>

1. **证明 lim<sub>x→∞</sub> (ln x)/xᵃ = 0（`a > 0`）**：令正数 `α = a/2 > 0`。对 u = x<sup>α</sup> > 0 套用 `ln u ≤ u − 1 < u`，可得 α ln x = ln(x<sup>α</sup>) < x<sup>α</sup>。两边同除 `α xᵃ`（`x > 1` 时 `ln x > 0`）：
   0 < (ln x)/xᵃ < x<sup>α</sup> / (α xᵃ) = 1 / (α x<sup>a/2</sup>)。
   因 `a/2 > 0`，当 `x → ∞` 时右端趋 `0`，由夹逼定理直接得极限为 `0`。

2. **证明 lim<sub>x→∞</sub> xᵃ / eˣ = 0（`a > 0`）**：作代换 `t = eˣ → ∞`（即 `x = ln t`），则分式化为 (ln t)ᵃ / t = [(ln t) / t<sup>1/a</sup>]ᵃ。括号内由第一条结论（取指数 `1/a > 0`）趋于 `0`，再取 `a` 次正幂仍趋于 `0`。□

</details>

把一阶微分方程 `dy/dt` 串联起来，可以统一掌握课程全部三大连续时间模型：

- **纯指数增长/衰减**：dy/dt = ky, y(0) = y₀ ⇒ y(t) = y₀ e<sup>kt</sup>。`k > 0` 描述复利或无约束繁殖；`k < 0` 描述放射性衰变与药物代谢（`t → ∞` 时趋向水平渐近线 `y = 0`）。
- **广义稳态模型与牛顿冷却定律**：若变化率与当前值跟环境稳态值 `a` 之差成正比，即 `dy/dt = k(y − a), y(0) = y₀`，令 `u = y − a` 立即解得 y(t) = a + (y₀ − a)e<sup>kt</sup>。当 `k < 0` 时 `y → a`（例如室温 `a` 恒定下的物体冷却）。
- **Logistic 有限容量模型**：受环境承载上限 `L > 0` 约束时，变化率满足 `dy/dt = k(1 − y/L)y, y(0) = y₀`，其解析解为 **y(t) = L y₀ / [y₀ + (L − y₀)e<sup>−kt</sup>]**。当 `k > 0` 时无论初值高于或低于 `L`（只要 `y₀ > 0`），当 `t → ∞` 时均渐近趋向承载上限 `L`。

## 5. 典型例题精讲与解题核查清单

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 细胞指数增长模型：辨清总时间与增量时间</div>

某细菌培养以与当前细胞数成正比的速度增长。初始有 `500` 个细胞，经过 `24` 小时后增至 `800` 个，问**再过 `12` 小时**共有多少个细胞？

1. **列模型与定系数**：设 N(t) = 500 e<sup>kt</sup>。代入 `N(24) = 800` 得 500 e<sup>24k</sup> = 800 ⇒ e<sup>24k</sup> = 1.6。不急于把 `k` 算成小数，直接改写为 N(t) = 500 · 1.6<sup>t/24</sup>。
2. **定位目标时刻**：“再过 `12` 小时”对应 `t = 24 + 12 = 36`（切忌误代 `t = 12`）。代入得精确值 N(36) = 500 · 1.6<sup>36/24</sup> = 500 · 1.6<sup>3/2</sup>（约 `500 × 1.6 × 1.265 ≈ 1012` 个）。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 牛顿冷却定律：求冷却率与剩余等待时间</div>

室温恒为 `20` ℃，一杯咖啡从 `80` ℃ 降到 `50` ℃ 用了 `5` 分钟，问继续冷却到 `40` ℃ **还需要多久**？

1. **建立温差公式**：T(t) = 20 + (80 − 20)e<sup>kt</sup> = 20 + 60e<sup>kt</sup>。
2. **求衰减常数**：由 `T(5) = 50` 得 30 = 60 e<sup>5k</sup> ⇒ e<sup>5k</sup> = 1/2，故 `k = −(ln 2)/5`。
3. **求总时间与还需时间**：令 `T(t) = 40` 得 20 = 60 e<sup>kt</sup> ⇒ e<sup>kt</sup> = 1/3，取对数得 `kt = −ln 3`，代入 `k` 解出总时间 `t = 5 ln 3 / ln 2 = 5 log₂ 3` 分钟（约 `7.92` 分钟）。减去已过的 `5` 分钟，**还需精确时间 `5(ln 3 / ln 2 − 1)` 分钟**（约 `2.92` 分钟）。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 3 · Logistic 模型利用等间隔采样数据反求承载容量 L</div>

已知 Logistic 群体满足 `y(0) = 3`、`y(1) = 5`、`y(2) = 6`，求环境承载容量 `L`。

1. **代入解析解**：由 `y₀ = 3` 写出 y(t) = 3L / [3 + (L − 3)e<sup>−kt</sup>]。
2. **分别解出 e<sup>−k</sup> 与 e<sup>−2k</sup>**：
   - 代 `t = 1`：5[3 + (L − 3)e<sup>−k</sup>] = 3L ⇒ e<sup>−k</sup> = 3(L − 5) / [5(L − 3)]；
   - 代 `t = 2`：6[3 + (L − 3)e<sup>−2k</sup>] = 3L ⇒ e<sup>−2k</sup> = (L − 6) / [2(L − 3)]。
3. **消去指数参数并检验**：利用 (e<sup>−k</sup>)² = e<sup>−2k</sup> 列方程 `9(L − 5)² / [25(L − 3)²] = (L − 6) / [2(L − 3)]`，交叉相乘展开得 `18L² − 180L + 450 = 25L² − 225L + 450`，常数项 `450` 恰好抵消，化为 `7L² − 45L = 0`。因容量 `L > 0`，舍去退化根 `L = 0`，得精确上限 **`L = 45/7 ≈ 6.429`**。合理性检查：数据 `3 → 5 → 6` 增量从 `2` 减至 `1`，上限略大于 `6` 吻合单调逼近形态。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 4 · 指数方程求解与变底变指数对数求导</div>

(a) 解方程 3<sup>x−1</sup> = 2ˣ；(b) 在 `(0, π)` 上求 `y = (sin x)ˣ` 的导数。

1. **(a) 同取对数降阶**：两边取自然对数得 `(x − 1)ln 3 = x ln 2`，整理得 `x(ln 3 − ln 2) = ln 3`，故 x = ln 3 / ln(3/2) = log<sub>3/2</sub> 3（另一种等价途径：两边同除 `3ˣ` 得 `(2/3)ˣ = 1/3`，答案完全一致）。
2. **(b) 对数求导法**：因 `0 < x < π` 保证 `sin x > 0`，两边取对数 `ln y = x ln(sin x)`。两边对 `x` 隐式求导：`y′/y = ln(sin x) + x·(cos x / sin x)`，乘回 `y` 得 `y′ = (sin x)ˣ [ln(sin x) + x cot x]`。

</div>

### 独立完成检查清单

1. **反函数求导先找原像**：证完 `f′` 保号单射后，先解 `f(x₀) = y₀`，再计算 `1/f′(x₀)`。
2. **求导分清底指类型**：常量底指数带 `ln a`，常量指幂用幂法则，双变函数必用 `ln y` 拆乘。
3. **模型提问核查时间起点与单位**：保留 `ln` 与 `e` 精确表达式，区分“总计耗时”与“还需额外时间”，确认稳态极限与合理性。
