---
id: 62/t6-inverse-trig-lhopital-riemann
course_id: '62'
slug: t6-inverse-trig-lhopital-riemann
chapter: 第 3 章 超越函数与极限技巧
order: 6
archetype: stem
quality: handcrafted
title: 第 3 章 · 反三角、双曲函数、洛必达与定积分
subtitle: Inverse Trigonometric and Hyperbolic Functions, L’Hôpital’s Rule, Riemann Sums
tldr: "构建反三角主值与双曲函数体系，掌握柯西中值与七类未定式洛必达解法，并从黎曼和严格定义定积分。"
prerequisites:
  - "弧度制单位圆、三角诱导公式及反函数单调可逆前提"
  - "罗尔定理、拉格朗日中值定理（MVT）及指数对数基本极限"
outcomes:
  - "写出 arcsin、arccos、arctan 的主值区间、渐近线、导数及其配套不定积分公式"
  - "结合主值区间与诱导公式正确计算反三角复合表达式及开方符号"
  - "掌握双曲函数定义、恒等式 cosh² x − sinh² x = 1 及无负号互导关系"
  - "辨别七种未定式并灵活联合洛必达法则、恒等化简与对数化法（严禁用于非未定式）"
  - "利用黎曼和与下上和逼近计算定积分，并运用有向面积与奇偶对称性简化积分"
exam_points:
  - tier: must
    title: "反三角导数与两条核心不定积分出口（三角代换必用）"
    detail: "熟记 `(sin⁻¹ x)′ = 1/√(1 − x²)`、`(cos⁻¹ x)′ = −1/√(1 − x²)`、`(tan⁻¹ x)′ = 1/(1 + x²)`，以及积分出口 `∫dx/√(a² − x²) = sin⁻¹(x/a) + C`（`a > 0`）与 `∫dx/(a² + x²) = (1/a)tan⁻¹(x/a) + C`。"
  - tier: must
    title: "反三角复合绝不可直接抵消，必须先把角折算回主值区间"
    detail: "`sin⁻¹` 主值区间 `[−π/2, π/2]`、`cos⁻¹` 主值区间 `[0, π]`、`tan⁻¹` 主值区间 `(−π/2, π/2)`；如 `sin⁻¹(sin 4π/5) = sin⁻¹(sin π/5) = π/5`。"
  - tier: must
    title: "七种未定式分类转换模板：统一化为 0/0 或 ∞/∞ 方可使用洛必达"
    detail: "`0·∞` 改写成商、`∞ − ∞` 通分或乘共轭、0⁰ / ∞⁰ / 1<sup>∞</sup> 先取 `ln y` 求出极限 `L` 后务必还原 **lim y = e<sup>L</sup>**（切忌答成 `L`）。"
  - tier: must
    title: "洛必达法则严禁套用于非未定式，且越导越繁时须改用代数/三角化简"
    detail: "如 lim<sub>x→1</sub> (x + 1)/x = 2 若误用洛必达会算出错误值 `1`；`4 tan x/(1 + sec x)` 连续求导停在 `∞/∞`，化简为 `4/sin x` 立即得 `4`。"
  - tier: warn
    title: "双曲函数已知 cosh x 反求 sinh 2x 必须保留 ± 符号（除非给出 x 符号）"
    detail: "`cosh x` 为偶函数，已知 `cosh x = 5/4` 时 `x` 可正可负，故 `sinh 2x = ±15/8`；另外双曲互导 `(cosh x)′ = sinh x`、`(sinh x)′ = cosh x` 均无负号。"
  - tier: warn
    title: "黎曼和求和必须包含子区间宽度 Δx = (b − a)/n 并核准求和上下限"
    detail: "矩形面积是“高 × 宽”，常见丢分是漏乘 `b/n`；右端点 Σ<sub>i=1…n</sub> i² 与左端点 Σ<sub>i=0…n−1</sub> i² 在 `n → ∞` 时趋同，但中间有限和式不同。"
practice:
  - id: q1
    prompt: "求导数 `(tan⁻¹(3x))′` 并计算不定积分 `∫ dx/(x² + 9)`。"
    hint: "第一问用复合链式法则别漏内导数 `3`；第二问套用含参数 `a = 3` 的反正切积分公式。"
    answer: "链式求导得 `d/dx[tan⁻¹(3x)] = 3 / (1 + (3x)²) = 3 / (1 + 9x²)`。由公式 `∫ dx/(a² + x²) = (1/a)tan⁻¹(x/a) + C`（取 `a = 3`），得 `∫ dx/(x² + 9) = (1/3)tan⁻¹(x/3) + C`（求导回检完全吻合）。"
  - id: q2
    prompt: "已知 `cosh x = 5/4`，计算 `cosh 2x` 与 `sinh 2x` 的全部可能值。"
    hint: "利用倍角恒等式 `cosh 2x = 2 cosh² x − 1` 与基本恒等式 `cosh² 2x − sinh² 2x = 1`，注意 `cosh` 是偶函数。"
    answer: "`cosh 2x = 2(5/4)² − 1 = 50/16 − 1 = 17/8`。再由 `sinh² 2x = cosh² 2x − 1 = 289/64 − 1 = 225/64`，开方得 `sinh 2x = ±15/8`。因题未限定 `x` 正负号，`±` 不可省略。"
  - id: q3
    prompt: "用洛必达法则求极限 lim<sub>x→0</sub> (sin x − x) / x³。"
    hint: "代入验证为 `0/0` 型后，每求导一次重新确认分子分母是否仍同趋于 `0`。"
    answer: "连续检验并使用洛必达法则：lim<sub>x→0</sub> (sin x − x)/x³ = lim<sub>x→0</sub> (cos x − 1)/(3x²) = lim<sub>x→0</sub> (−sin x)/(6x) = lim<sub>x→0</sub> (−cos x)/6 = −1/6（最后一步已非未定式，直接代值终止）。"
  - id: q4
    prompt: "求极限 lim<sub>x→0</sub> (tan x − x) / x³，比较一次洛必达后直接化简与硬求导的差异。"
    hint: "第一次洛必达得到 `(sec² x − 1)/(3x²)`，立刻使用恒等式 `sec² x − 1 = tan² x` 并拆出已知极限 `(tan x)/x → 1`。"
    answer: "属 `0/0` 型。用一次洛必达得 lim<sub>x→0</sub> (sec² x − 1)/(3x²) = lim<sub>x→0</sub> tan² x / (3x²) = (1/3) · lim<sub>x→0</sub> [(sin x / x)·(1/cos x)]² = 1/3。"
  - id: q5
    prompt: "求 `∞ − ∞` 型极限 lim<sub>x→1⁺</sub> [1/(ln x) − 1/(x − 1)]。"
    hint: "先通分合并为单个 `0/0` 型分式，再按步骤执行两次洛必达法则（每次注意整理繁分式）。"
    answer: "通分为 lim<sub>x→1⁺</sub> (x − 1 − ln x) / [(x − 1)ln x]（`0/0` 型）。第一次洛必达：`[1 − 1/x] / [ln x + (x − 1)/x] = (x − 1) / (x ln x + x − 1)`（仍为 `0/0`）。第二次洛必达：`1 / (ln x + 2) → 1/2`。"
  - id: q6
    prompt: "在 `x ∈ [−π, π]` 范围内写出 `arcsin(sin x)` 的完整分段解析式。"
    hint: "因为 `arcsin` 的值域限定在 `[−π/2, π/2]`，把 `[−π, π]` 切为三段，超出主值区的角用诱导公式 `sin(±π − x) = sin x` 折回。"
    answer: "① 当 `−π/2 ≤ x ≤ π/2` 时已在主值区间，直接得 `x`；② 当 `π/2 < x ≤ π` 时，`π − x ∈ [0, π/2]` 且 `sin(π − x) = sin x`，故为 `π − x`；③ 当 `−π ≤ x < −π/2` 时，`−π − x ∈ [−π/2, 0]` 且 `sin(−π − x) = sin x`，故为 `−π − x`。"
  - id: q7
    prompt: "识别极限 lim<sub>n→∞</sub> Σ<sub>k=1…n</sub> (1/n)(1 + k/n)² 所对应的定积分并求其精确值。"
    hint: "把 `1/n` 认作区间 `[0, 1]` 的步长 `Δx`，将 `k/n` 认作右端点样本点 `xₖ`，还原出被积函数。"
    answer: "取区间 `[0, 1]`、等分步长 `Δx = 1/n` 与右端点 `xₖ = k/n`，该和式正是 `f(x) = (1 + x)²` 在 `[0, 1]` 上的右黎曼和极限，即 `∫₀¹ (1 + x)² dx = [(1 + x)³/3]₀¹ = (8 − 1)/3 = 7/3`。"
  - id: q8
    prompt: "利用定积分性质迅速计算 ∫<sub>−2</sub>² (x³ + x + cos x) dx（已知 `cos` 原函数为 `sin`）。"
    hint: "按线性拆分成奇函数部分与偶函数部分，分别套用对称区间 `[−a, a]` 上的奇偶积分规律。"
    answer: "`x³ + x` 为奇函数，在对称区间 `[−2, 2]` 上积分为 `0`；`cos x` 为偶函数，故原积分等于 `2 ∫₀² cos x dx = 2[sin x]₀² = 2 sin 2`。"
glossary:
  - en: inverse sine (arcsin / sin⁻¹)
    zh: 反正弦函数
    note: 将 `sin x` 限制在 `[−π/2, π/2]` 得到，定义域 `[−1, 1]`、值域 `[−π/2, π/2]`
  - en: inverse cosine (arccos / cos⁻¹)
    zh: 反余弦函数
    note: 限制在 `[0, π]` 得到，满足互补恒等式 `cos⁻¹ x + sin⁻¹ x = π/2`
  - en: inverse tangent (arctan / tan⁻¹)
    zh: 反正切函数
    note: 定义域全实轴 `ℝ`、值域 `(−π/2, π/2)`，具备两条水平渐近线 `y = ±π/2`
  - en: hyperbolic functions (cosh / sinh)
    zh: 双曲余弦与双曲正弦
    note: "cosh x = (eˣ + e<sup>−x</sup>)/2 偶、sinh x = (eˣ − e<sup>−x</sup>)/2 奇，满足 `cosh² − sinh² = 1`"
  - en: indeterminate forms
    zh: 七种未定式
    note: "`0/0, ∞/∞, 0·∞, ∞−∞, 0⁰, ∞⁰, 1<sup>∞</sup>`，仅前两类可直接用洛必达"
  - en: Cauchy mean-value theorem
    zh: 柯西中值定理
    note: "`[f(b) − f(a)]/[g(b) − g(a)] = f′(c)/g′(c)`，洛必达法则的证明根基"
  - en: L'Hôpital's rule
    zh: 洛必达法则
    note: 严格针对 `0/0` 或 `∞/∞` 型极限将商转换为导数之商，非未定式禁用
  - en: partition & norm
    zh: 分割与分割范数
    note: 有限划分 `a = x₀ < x₁ < … < xₙ = b`，其范数 `||P|| = max Δxᵢ`
  - en: Riemann sum
    zh: 黎曼和
    note: "矩形面积和 `Σ f(xᵢ*)Δxᵢ`，当 `||P|| → 0` 收敛于同一数即定积分"
  - en: lower & upper sums
    zh: 下和与上和
    note: 分别取子区间最小值与最大值作高，夹住一切黎曼和与真实面积
  - en: definite integral & integrability
    zh: 定积分与可积性
    note: 唯一夹在所有 `L(f, P)` 与 `U(f, P)` 之间的数 `I = ∫ₐᵇ f(x)dx`
  - en: mean-value theorem for integrals
    zh: 积分中值定理
    note: 闭区间连续函数必存在一点使 `f(c)` 等于其区间平均值
sources:
  - file: Topic 6/EMI_Week6_Lecture1.pdf
    pages: p1–p15
    note: 考试规则提示、反三角函数主值区间、复合化简、导数及 `∫dx/√(a²−x²)`、`∫dx/(a²+x²)`
  - file: Topic 6/EMI_Week6_Lecture1.pdf
    pages: p16–p19
    note: 双曲正余弦定义、图像渐近行为、基本恒等式、导数及倍角例题
  - file: Topic 6/EMI_Week6_Lecture1.pdf
    pages: p20–p32
    note: 七种未定式、柯西中值定理证明、洛必达法则证明、0/0 例题及禁用警示
  - file: Topic 6/EMI_Week6_Lecture2.pdf
    pages: p2–p13
    note: "`∞/∞`、`0·∞`、`∞ − ∞` 及三大幂型未定式 `0⁰, ∞⁰, 1<sup>∞</sup>` 统一解法"
  - file: Topic 6/EMI_Week6_Lecture2.pdf
    pages: p14–p24
    note: 面积逼近、黎曼和、`∫₀ᵇ x² dx` 求和极限、下上和与定积分严格定义
  - file: Topic 6/EMI_Week6_Lecture2.pdf
    pages: p25–p28
    note: 定积分有向面积解释、八大基本性质、连续必可积及积分中值定理
---

## 1. 反三角函数的主值区间、复合化简与导数积分

由于三角函数具有周期性，在全实数轴上并不单射。为了构造反函数，必须**将定义域限制在既覆盖完整值域、又保持严格单调的“主值区间”上**。在禁用计算器（但提供公式表）的考试环境中，必须对特殊角反三角值达到条件反射般的熟练度：

| 反三角函数 | 限制原函数区间（即反函数值域） | 反函数定义域 | 导数公式与关键性质 |
|---|---|---|---|
| `y = sin⁻¹ x`（`arcsin x`） | `[−π/2, π/2]`（严格递增） | `[−1, 1]` | `1 / √(1 − x²)`（`−1 < x < 1`），奇函数 |
| `y = cos⁻¹ x`（`arccos x`） | `[0, π]`（严格递减） | `[−1, 1]` | `−1 / √(1 − x²)`，满足互补 `cos⁻¹ x + sin⁻¹ x = π/2` |
| `y = tan⁻¹ x`（`arctan x`） | `(−π/2, π/2)`（严格递增） | `ℝ` | `1 / (1 + x²)`，两条水平渐近线 `y = ±π/2` |

反三角复合化简有两条铁律：① **绝不能把 `sin⁻¹(sin θ)` 机械约成 `θ`**——例如 `4π/5 ∉ [−π/2, π/2]`，必须先由补角公式改写 `sin(4π/5) = sin(π/5)`，再得 `sin⁻¹(sin 4π/5) = π/5`；② **开方取号完全由主值区间决定**——化简 `cos(sin⁻¹ x)` 时令 `θ = sin⁻¹ x ∈ [−π/2, π/2]`，因该区间内余弦非负，故 `cos θ = +√(1 − sin² θ) = √(1 − x²)`。

求导证明均借助反函数求导与链式法则（例如设 `x = tan y` 得 `1 = sec² y · y′ = (1 + x²)y′`）。由 `d/dx sin⁻¹(x/a) = 1/√(a² − x²)`（`a > 0`）与 `d/dx tan⁻¹(x/a) = a/(a² + x²)` 反推，得到第七讲三角代换与部分分式最重要的两条积分出口：

`∫ dx / √(a² − x²) = sin⁻¹(x/a) + C`（`a > 0`），`∫ dx / (a² + x²) = (1/a) tan⁻¹(x/a) + C`（`a ≠ 0`）

## 2. 双曲函数定义、基本恒等式与求导优势

利用自然指数函数定义两个基本双曲函数（全实数域 `ℝ` 上连续可导）：

cosh x = (eˣ + e<sup>−x</sup>)/2，sinh x = (eˣ − e<sup>−x</sup>)/2

四条基础特征与三角函数形成鲜明对比与呼应：① `cosh x` 是偶函数，在 `x = 0` 取全局最小值 `1`（值域 `[1, ∞)`）；② `sinh x` 是奇函数，过原点且处处严格递增（值域 `ℝ`）；③ 当 `x → +∞` 时两者皆渐近于 `eˣ/2`，当 `x → −∞` 时 `cosh x` 渐近于 e<sup>−x</sup>/2 而 `sinh x` 渐近于 −e<sup>−x</sup>/2；④ 展开平方差即得与单位双曲线 `x² − y² = 1` 同形的**基本恒等式**：

`cosh² x − sinh² x = 1`

求导时两者**直接互相转换且没有正负号切换**：`(cosh x)′ = sinh x`、`(sinh x)′ = cosh x`，对应积分 `∫ cosh x dx = sinh x + C`、`∫ sinh x dx = cosh x + C`。应用恒等式解题时务必留意偶函数带来的多值性：已知 `cosh x = 5/4`，可推得 `cosh 2x = 2 cosh² x − 1 = 17/8`，但再用 `sinh² 2x = cosh² 2x − 1 = 225/64` 开方时，因 `x` 正负未知，答案必须完整写为 **`sinh 2x = ±15/8`**。

## 3. 七种未定式、柯西中值定理与洛必达法则

直接代入中心点若得出以下七类形式之一，则称极限为**未定式（Indeterminate Form）**——它们不是实数值，须按统一策略转化为可直接计算或满足洛必达条件的形式：

| 未定式类型 | 典型代表极限 | 标准转化策略 |
|---|---|---|
| `0/0` 与 `∞/∞` | lim<sub>x→0</sub> (sin x)/x；lim<sub>x→∞</sub> (x² + 1)/x | 唯一可直接启用**洛必达法则**或等价/主部化简 |
| `0 · ∞` | lim<sub>x→0⁺</sub> xᵃ ln x = 0（`a > 0`） | 改写为 `f/(1/g)` 或 `g/(1/f)` 化入 `0/0` 或 `∞/∞`（选易求导方向） |
| `∞ − ∞` | lim<sub>x→0</sub> (1/x − 1/sin x) = 0 | 通分合并成单分式或乘共轭有理化，化为 `0/0` 或 `∞/∞` |
| `0⁰`、`∞⁰`、1<sup>∞</sup> | lim<sub>x→0⁺</sub> xˣ = 1；lim<sub>x→∞</sub> x<sup>1/x</sup> = 1 | **四步对数模板**：令 y = f<sup>g</sup> → 求 `L = lim(g ln f)` → 还原 **lim y = e<sup>L</sup>** |

**洛必达法则（L'Hôpital's Rule）**指出：若 `f, g` 在 `c` 的去心邻域可导（`g′ ≠ 0`），且 `lim f/g` 呈 `0/0` 或 `∞/∞` 型，则当右端极限 `lim f′/g′` 存在（或为 `±∞`）时，`lim f(x)/g(x) = lim f′(x)/g′(x)`（对单侧极限及 `x → ±∞` 同样成立）。但必须死守**三条禁用警戒线**：
1. **非未定式绝对禁用**：如 lim<sub>x→1</sub> (x + 1)/x 直接代值为 `2`，误用洛必达会得出 `1` 的荒谬结果；
2. **每步求导前必须重检未定式**：一旦化为非未定式立即停止并代值；
3. **导数振荡或越导越繁时法则失效**：如 lim<sub>x→π/2⁻</sub> 4 tan x / (1 + sec x)（`∞/∞` 型）若盲目连用洛必达会陷入无限 `∞/∞` 循环；改在一次洛必达后用三角恒等式化简 `4 sec² x / (sec x tan x) = 4 / sin x → 4` 即可一步破局。

<details class="deep-dive" markdown="1">
<summary>深水推导：柯西中值定理证明与洛必达法则（0/0 型）的严格推导</summary>

**1. 柯西中值定理（Cauchy MVT）**：设 `f, g` 在 `[a, b]` 连续、在 `(a, b)` 可导且 `g′(x) ≠ 0`（由罗尔定理先保证 `g(b) ≠ g(a)`）。构造辅助函数：

`h(x) = [f(b) − f(a)]g(x) − [g(b) − g(a)]f(x)`。

验证 `h(a) = f(b)g(a) − f(a)g(b) = h(b)`，对 `h` 在 `[a, b]` 套用罗尔定理得 `c ∈ (a, b)` 使 `h′(c) = 0`，即 `[f(b) − f(a)]g′(c) = [g(b) − g(a)]f′(c)`，整理得 **`[f(b) − f(a)]/[g(b) − g(a)] = f′(c)/g′(c)`**（取 `g(x) = x` 即退化为普通 MVT）。

**2. 洛必达法则（`0/0` 型右侧证法）**：令 `f(c) = g(c) = 0` 使两函数在 `c` 右连续。对任意 `x > c` 在 `[c, x]` 上应用柯西中值定理，存在 `ξ ∈ (c, x)` 使 `f(x)/g(x) = [f(x) − f(c)]/[g(x) − g(c)] = f′(ξ)/g′(ξ)`。当 `x → c⁺` 时 `ξ → c⁺`，若 `lim f′/g′` 存在则左右极限相等。□

</details>

## 4. 面积问题、黎曼和与定积分基本性质

求非负连续曲线 `y = f(x)` 在 `[a, b]` 下方的面积，首先构造区间**分割** `P = {x₀, x₁, …, xₙ}`（`a = x₀ < x₁ < … < xₙ = b`），记子区间长度 `Δxᵢ = xᵢ − xᵢ₋₁` 及**分割范数** `||P|| = max Δxᵢ`。在每段任取样本点 `xᵢ* ∈ [xᵢ₋₁, xᵢ]` 作矩形，求和得到**黎曼和（Riemann Sum）**：Sₙ = Σ<sub>i=1…n</sub> f(xᵢ*)Δxᵢ。

由闭区间连续性（EVT），每个子区间必取到最小值 `mᵢ` 与最大值 `Mᵢ`，分别构成**下和** `L(f, P) = Σ mᵢ Δxᵢ` 与**上和** `U(f, P) = Σ Mᵢ Δxᵢ`。任意黎曼和恒满足 `L(f, P) ≤ Sₙ ≤ U(f, P)`。若存在**唯一实数 `I`** 夹在所有分割的下和与上和之间（即 lim<sub>||P||→0</sub> L(f, P) = I = lim<sub>||P||→0</sub> U(f, P)），则称 `f` 在 `[a, b]` 上**可积（Integrable）**，并将 `I` 定义为**定积分** `∫ₐᵇ f(x)dx`（注意 `x` 为哑变量，更换字母不改积分值）。

<figure class="diagram">
<svg viewBox="0 0 680 254" role="img" aria-label="双面板图：左图展示正弦主值段 [−π/2, π/2] 与反函数 arcsin x 关于 y = x 对称；右图展示在 [0, b] 上用下和矩形与上和阶梯逼近抛物线 y = x² 下方真实面积">
  <rect x="16" y="16" width="648" height="222" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <line x1="340" y1="28" x2="340" y2="226" stroke="var(--line)" stroke-dasharray="4 4" stroke-width="1.2"/>
  <text x="178" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">主值映射：sin x 与 sin⁻¹ x 对称</text>
  <line x1="48" y1="138" x2="308" y2="138" stroke="var(--line-strong)" stroke-width="1.5"/>
  <line x1="178" y1="220" x2="178" y2="56" stroke="var(--line-strong)" stroke-width="1.5"/>
  <line x1="88" y1="220" x2="268" y2="56" stroke="var(--muted)" stroke-dasharray="4 4" stroke-width="1.3"/>
  <path d="M108 186 Q143 182 178 138 Q213 94 248 90" fill="none" stroke="var(--accent)" stroke-width="2.6"/>
  <path d="M130 208 Q134 173 178 138 Q222 103 226 68" fill="none" stroke="var(--ok)" stroke-width="2.6"/>
  <circle cx="248" cy="90" r="4" fill="var(--accent)"/>
  <circle cx="226" cy="68" r="4" fill="var(--ok)"/>
  <text x="255" y="95" font-size="11" fill="var(--accent)">(π/2, 1)</text>
  <text x="234" y="72" font-size="11" fill="var(--ok)">(1, π/2)</text>
  <text x="84" y="176" font-size="11.5" font-weight="700" fill="var(--accent)">sin x</text>
  <text x="108" y="214" font-size="11.5" font-weight="700" fill="var(--ok)">arcsin x</text>
  <text x="510" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">下和 L(f,P) ≤ ∫₀ᵇ x² dx ≤ U(f,P)</text>
  <line x1="364" y1="204" x2="644" y2="204" stroke="var(--line-strong)" stroke-width="1.5"/>
  <line x1="392" y1="220" x2="392" y2="56" stroke="var(--line-strong)" stroke-width="1.5"/>
  <rect x="442" y="182" width="50" height="22" fill="var(--warn-soft)" stroke="var(--warn)" stroke-dasharray="4 3" stroke-width="1.2"/>
  <rect x="492" y="144" width="50" height="60" fill="var(--warn-soft)" stroke="var(--warn)" stroke-dasharray="4 3" stroke-width="1.2"/>
  <rect x="542" y="86" width="50" height="118" fill="var(--warn-soft)" stroke="var(--warn)" stroke-dasharray="4 3" stroke-width="1.2"/>
  <rect x="442" y="196" width="50" height="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.2"/>
  <rect x="492" y="182" width="50" height="22" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.2"/>
  <rect x="542" y="144" width="50" height="60" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.2"/>
  <path d="M392 204 Q492 200 598 76" fill="none" stroke="var(--ink)" stroke-width="2.6"/>
  <text x="592" y="220" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">b</text>
  <text x="415" y="100" font-size="11.5" fill="var(--warn)">上和矩形 U</text>
  <text x="415" y="122" font-size="11.5" fill="var(--accent)">下和矩形 L</text>
</svg>
<figcaption>图 2 · 左图：限制主值区间使 sin⁻¹ 与 sin 关于 y = x 严格镜像；右图：当分割加密时下和与上和夹逼出唯一面积</figcaption>
</figure>

<details class="deep-dive" markdown="1">
<summary>深水推导：由下和 L(f, P) 与上和 U(f, P) 收敛证明 ∫₀ᵇ x² dx = b³/3</summary>

把 `[0, b]`（`b > 0`）等分成 `n` 份，步长 `Δx = b/n`，分点 `xᵢ = ib/n`。因 `f(x) = x²` 在 `[0, b]` 严格递增，每段最小值在左端点 `(i − 1)b/n`、最大值在右端点 `ib/n`，借助公式 Σ<sub>i=1…n</sub> i² = n(n + 1)(2n + 1)/6 可得：

- **下和**：L(f, P) = Σ<sub>i=1…n</sub> [(i − 1)b/n]² (b/n) = (b³/n³) · [(n − 1)n(2n − 1)/6] = b³(n − 1)(2n − 1)/(6n²)；
- **上和**：U(f, P) = Σ<sub>i=1…n</sub> [ib/n]² (b/n) = (b³/n³) · [n(n + 1)(2n + 1)/6] = b³(n + 1)(2n + 1)/(6n²)。

当 `n → ∞`（`||P|| = b/n → 0`）时，分子分母同除 `n²` 得 `lim L(f, P) = b³(2/6) = b³/3` 且 `lim U(f, P) = b³/3`。两界夹逼收敛到同一个数 `b³/3`，不仅算出了面积，更严格证明了 `x²` 在 `[0, b]` 上可积。

</details>

几何上定积分代表**有向面积**（`x` 轴上方为正、下方为负，变号区域正负相抵）。在假设函数于相关区间可积前提下，定积分满足八大性质：① 零宽 `∫ₐᵃ f = 0`；② 反向变号 `∫ₐᵇ f = −∫ᵦᵃ f`；③ 线性组合 `∫(αf + βg) = α∫f + β∫g`；④ 区间可加 `∫ₐᶜ f + ∫꜀ᵇ f = ∫ₐᵇ f`；⑤ 保序比较（`a ≤ b` 且 `f ≤ g ⇒ ∫ₐᵇ f ≤ ∫ₐᵇ g`）；⑥ 绝对值不等式 `|∫ₐᵇ f| ≤ ∫ₐᵇ |f|`；⑦ **奇偶对称**：奇函数在 `[−a, a]` 积分为 `0`，偶函数在 `[−a, a]` 等于 `2 ∫₀ᵃ f`；⑧ **积分中值定理**：连续函数必存在 `c ∈ [a, b]` 使 `f(c) = (1/(b − a))∫ₐᵇ f(x)dx`。另外须知：**闭区间连续必可积，但可积函数允许有有限个跳跃间断点**。

## 5. 典型例题精讲与解题核查清单

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 反三角复合折角与主值区间开方符号判定</div>

(a) 计算 `sin⁻¹(sin(4π/5))`；(b) 化简 `cos(sin⁻¹ x)`（`−1 ≤ x ≤ 1`）。

1. **(a) 诱导公式折回主值区**：因为 `4π/5 > π/2`，不在 `sin⁻¹` 的主值区间 `[−π/2, π/2]` 内，绝不能直接约去写 `4π/5`。利用补角关系 `sin(4π/5) = sin(π − 4π/5) = sin(π/5)`，此时 `π/5 ∈ [−π/2, π/2]`，故精确结果为 `π/5`。
2. **(b) 几何角符号判定**：设 `θ = sin⁻¹ x`，即 `sin θ = x` 且 `θ ∈ [−π/2, π/2]`。在此第一、四象限区间内恒有 `cos θ ≥ 0`，因此开方取正号：`cos(sin⁻¹ x) = +√(1 − sin² θ) = √(1 − x²)`。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 洛必达 0/0 型重复应用与及时停机检验</div>

计算极限：(a) lim<sub>x→1</sub> (ln x)/(x² − 1)；(b) lim<sub>x→0</sub> (eˣ + e<sup>−x</sup> − 2)/(1 − cos 2x)；(c) lim<sub>x→π/2⁻</sub> (2x − π)/cos x。

1. **(a) 一次洛必达**：代入得 `0/0`。求导一次得 `(1/x)/(2x) = 1/(2x²) → 1/2`。
2. **(b) 两次洛必达（或等价主部）**：代入得 `0/0`。一次求导得 (eˣ − e<sup>−x</sup>)/(2 sin 2x)，重检仍为 `0/0`；二次求导得 (eˣ + e<sup>−x</sup>)/(4 cos 2x)，代入 `x = 0` 得 `(1 + 1)/(4·1) = 1/2`（等价量验证：分子 `≈ x²`、分母 `≈ 2x²`）。
3. **(c) 单侧未定式**：代入得 `0/0`（分母 `cos x → 0⁺`）。求导一次得 `2/(−sin x)`，已非未定式，立刻代 `π/2` 得 `2/(−1) = −2`。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 3 · 幂型未定式（1<sup>∞</sup> 与 0⁰）统一对数化求解模板</div>

计算：(a) lim<sub>x→0</sub> (1 + 3x)<sup>1/(2x)</sup>；(b) lim<sub>x→0⁺</sub> xˣ；(c) lim<sub>x→∞</sub> (1 + sin(3/x))ˣ。

1. **(a) 1<sup>∞</sup> 型**：设 y = (1 + 3x)<sup>1/(2x)</sup>，取对数 `ln y = ln(1 + 3x)/(2x)`（`0/0` 型）。由洛必达得 `[3/(1 + 3x)]/2 → 3/2`。务必取指数还原得 **lim y = e<sup>3/2</sup>**。
2. **(b) `0⁰` 型**：设 `y = xˣ`，`ln y = x ln x`（`0·∞` 型）。由 lim<sub>x→0⁺</sub> x ln x = 0（前面已证），得 `lim y = e⁰ = 1`。
3. **(c) 含三角 1<sup>∞</sup> 型**：`ln y = x ln(1 + sin(3/x))`。令 `u = 1/x → 0⁺`，用 `ln(1 + sin 3u)/u` 求导或等效主部 `sin 3u ≈ 3u` 得 `ln y → 3`，还原得 **`lim y = e³`**。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 4 · 用等分黎曼和计算抛物线下方精确面积</div>

用黎曼和定义求 `y = x²` 在 `[0, b]`（`b > 0`）下的面积，并做特例与量纲检验。

1. **构造等分与右端点样本**：`Δx = b/n`，分点 `xᵢ = ib/n`，取右端点 `xᵢ* = ib/n`，矩形高 `(ib/n)²`。
2. **代入求和公式**：Sₙ = Σ<sub>i=1…n</sub> (ib/n)²(b/n) = (b³/n³) Σ<sub>i=1…n</sub> i² = (b³/n³) · [n(n + 1)(2n + 1)/6] = b³(n + 1)(2n + 1)/(6n²)。
3. **取极限与双重核验**：令 `n → ∞` 得 `Sₙ → b³ · (2/6) = b³/3`。检验特例：`b = 1` 得 `1/3`、`b = 3` 得 `9`；量纲方面，`x` 与 `y = x²` 面积乘积确应正比于 `b³`，形态完全合理。

</div>

### 独立完成检查清单

1. **反三角复核两关**：先检查输入是否在定义域 `[−1, 1]` 或 `ℝ` 内，复合必先将角折回主值区间再抵消。
2. **未定式严防三大坑**：用洛必达前确认确实是 `0/0` 或 `∞/∞`；每步求导后重检；幂型最后切勿忘记写 e<sup>L</sup>。
3. **黎曼和防漏宽与限**：把 `Δx = (b − a)/n` 单独提出来核对，再代 `Σ1 = n, Σi, Σi²`；可用奇偶性质交叉核对对称积分。
