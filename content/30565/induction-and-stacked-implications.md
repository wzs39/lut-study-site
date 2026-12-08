---
id: "30565/induction-and-stacked-implications"
course_id: "30565"
slug: "induction-and-stacked-implications"
chapter: "第 3 章 计数与归纳"
order: 9
archetype: "stem"
quality: "handcrafted"
title: "第 8 讲 · 堆叠蕴含与数学归纳法"
subtitle: "Stacked Implications and Mathematical Induction"
tldr: "掌握多层嵌套的堆叠蕴含证明框架，精通基例、归纳步、步长变形、强归纳、无穷递降与良序图广义归纳。"
prerequisites:
  - "第 1–4 讲中的集合运算、一阶量词、蕴含逻辑与 Modus Ponens 推理规则"
  - "第 7 讲中的组合数 C(n, k) 与帕斯卡递推基础概念"
outcomes:
  - "能将“若 A 则（若 B 则 C）”等堆叠蕴含命题规范拆写为逐层缩进的假设与收束框架"
  - "能结合多米诺骨牌直观与 Modus Ponens 推理规则严格阐明数学归纳法的逻辑有效性"
  - "能按“基例 → 归纳假设 → 左端拆项代入 → 化简至右端”完整证明和式、整除与帕斯卡恒等式"
  - "能处理起始值不为 0、步长为 2（双基例）的变形归纳，以及强归纳与无穷递降问题"
  - "能精准识破“缺基例”“基例错”“步长断裂（如鹦鹉同色）”与“循环假设 P(k+1)”四类归纳谬误"
exam_points:
  - tier: "must"
    title: "归纳法 proof 模板三步得分点：基例、归纳假设编号与左端拆项化简"
    detail: "期末 8 分归纳题（和式、整除、三角形数或帕斯卡法则）要求：(1) 代入最小允许 n 分别算 LHS 与 RHS；(2) 声明“对某个 k ≥ 起点假设 P(k) 成立”；(3) 将 P(k+1) 的左端拆出 P(k) 并代入化简至目标右端。"
  - tier: "must"
    title: "归纳假设是假设“某一个 k”成立以推 P(k+1)，绝非假设“对所有 k 成立”"
    detail: "把条件写成“对所有 k 成立”等于循环假设了结论；归纳步证明的是全称条件 ∀k (P(k) ⇒ P(k+1))，随后与基例通过 Modus Ponens 逐步递推出无限多命题。"
  - tier: "must"
    title: "步长为 2 或跨度大于 1 的归纳必须匹配足够数量的基例"
    detail: "如证明“n ≥ 5 时 n = 2x + 5y”采用步长 2（P(k) ⇒ P(k+2)），必须同时验证 P(5)（奇数链起点）与 P(6)（偶数链起点）两个基例，缺一就会漏掉半数整数。"
  - tier: "must"
    title: "无穷递降法与良序图广义归纳的本质结构"
    detail: "无穷递降通过“由一个正整数解推出更小正整数解”与自然数良序性矛盾来证明无解；广义归纳只需验证所有无入边起点成立且每条有向边保持真值。"
  - tier: "warn"
    title: "严防“鹦鹉同色”类传递缺口：归纳步必须在最小 k 处也无缝衔接"
    detail: "“所有鹦鹉同色”在归纳步用交集 A ∩ B = {2, …, k} 传递颜色，但当 k = 1 时交集为空集，导致 k = 1 → k = 2 断裂。找错题必须指出最小 k 处哪一步推理失效。"
  - tier: "warn"
    title: "易错细节：LHS/RHS 目标右端忘把 n 换成 k+1，或漏写强归纳声明"
    detail: "化简前先在草稿纸写出把 n 替换为 k+1 后的目标右端式；若证明 P(k+1) 需要用到比 k 更早的多个前项（而非仅 P(k)），必须明确声明使用“强归纳（Strong Induction）”。"
practice:
  - id: "q1"
    prompt: "用数学归纳法证明：对一切整数 n ≥ 1，1 + 2 + … + n = n(n + 1)/2。"
    hint: "基例取 n = 1；归纳步将 1 + … + k + (k + 1) 的前 k 项替换为 k(k + 1)/2 后提取公因子 (k + 1)。"
    answer: "**基例 n = 1**：LHS = 1，RHS = 1·(1 + 1)/2 = 1，成立。**归纳步**：设对某个 k ≥ 1 有 1 + 2 + … + k = k(k + 1)/2。考虑 n = k + 1：LHS = (1 + … + k) + (k + 1) = k(k + 1)/2 + (k + 1) = (k + 1)(k/2 + 1) = (k + 1)(k + 2)/2 = (k + 1)((k + 1) + 1)/2 = RHS。故 P(k) ⇒ P(k + 1)，由数学归纳法对一切 n ≥ 1 成立。□"
  - id: "q2"
    prompt: "用数学归纳法证明：对一切正整数 n ∈ ℤ⁺，2 + 4 + 6 + … + 2n = n(n + 1)。"
    hint: "基例 n = 1；归纳步把第 k + 1 项 2(k + 1) 拆出并与假设 k(k + 1) 合并提公因式。"
    answer: "**基例 n = 1**：LHS = 2，RHS = 1·(1 + 1) = 2，成立。**归纳步**：假设对某个 k ∈ ℤ⁺ 有 2 + 4 + … + 2k = k(k + 1)。则 2 + 4 + … + 2k + 2(k + 1) = k(k + 1) + 2(k + 1) = (k + 1)(k + 2) = (k + 1)((k + 1) + 1)，恰好等于目标右端。由归纳法对所有 n ∈ ℤ⁺ 成立。□"
  - id: "q3"
    prompt: "用数学归纳法证明：对一切自然数 n ∈ ℕ₀，n³ − n 能被 6 整除。"
    hint: "基例取 n = 0；归纳步展开 (k + 1)³ − (k + 1) 并重组为 (k³ − k) + 3k(k + 1)，利用连续两整数之积必为偶数。"
    answer: "**基例 n = 0**：0³ − 0 = 0 = 6·0，故 6 ∣ 0 成立。**归纳步**：假设对某个 k ∈ ℕ₀ 有 6 ∣ (k³ − k)，即 k³ − k = 6m（m ∈ ℤ）。计算 (k + 1)³ − (k + 1) = k³ + 3k² + 3k + 1 − k − 1 = (k³ − k) + 3k(k + 1)。其中 k(k + 1) 为两个连续整数之积，必有一数为偶，故 k(k + 1) = 2t（t ∈ ℤ），从而 3k(k + 1) = 6t。因此原式 = 6m + 6t = 6(m + t)，能被 6 整除。由归纳法对一切 n ∈ ℕ₀ 成立。□"
  - id: "q4"
    prompt: "用数学归纳法证明等比数列和公式：对一切整数 n ≥ 0，3⁰ + 3¹ + … + 3ⁿ = (3ⁿ⁺¹ − 1)/2（2022 Exam 2 真题）。"
    hint: "基例取 n = 0（注意 3⁰ = 1）；归纳步在假设式两端加 3ᵏ⁺¹ 并通分合并同类项。"
    answer: "**基例 n = 0**：LHS = 3⁰ = 1，RHS = (3¹ − 1)/2 = 1，成立。**归纳步**：假设对某个 k ≥ 0 有 3⁰ + 3¹ + … + 3ᵏ = (3ᵏ⁺¹ − 1)/2。则 3⁰ + … + 3ᵏ + 3ᵏ⁺¹ = (3ᵏ⁺¹ − 1)/2 + 3ᵏ⁺¹ = (3ᵏ⁺¹ − 1 + 2·3ᵏ⁺¹)/2 = (3·3ᵏ⁺¹ − 1)/2 = (3ᵏ⁺² − 1)/2 = (3⁽ᵏ⁺¹⁾⁺¹ − 1)/2，成立。□"
  - id: "q5"
    prompt: "指出伪命题“1 + 2 + … + n = n(n + 1)/2 + 1（∀n ≥ 1）”的“归纳证明”漏洞所在，并解释为何仅凭归纳步成立不能保证结论为真。"
    hint: "先检验它的归纳步 P(k) ⇒ P(k + 1) 是否合法成立，再把最小正整数 n = 1 代入验证基例。"
    answer: "该伪命题的**归纳步完全成立**：若假设 1 + … + k = k(k + 1)/2 + 1，两侧同加 (k + 1) 得 k(k + 1)/2 + (k + 1) + 1 = (k + 1)(k + 2)/2 + 1，确实能推出 P(k + 1)。**漏洞在于基例失效**：当 n = 1 时，LHS = 1，而 RHS = 1·2/2 + 1 = 2，LHS ≠ RHS！没有基例启动多米诺连锁，仅靠传递性无法让任何一项为真。"
  - id: "q6"
    prompt: "（2025 Exam 3 真题）设三角形数 T_k = k(k + 1)/2。用数学归纳法证明对一切 n ∈ ℤ⁺ 都有 T₁ + T₂ + … + Tₙ = n(n + 1)(n + 2)/6。"
    hint: "基例 n = 1（T₁ = 1）；归纳步把 T_{k+1} = (k + 1)(k + 2)/2 加到归纳假设上，提取公因子 (k + 1)(k + 2)/6。"
    answer: "**基例 n = 1**：LHS = T₁ = 1·2/2 = 1，RHS = 1·2·3/6 = 1，成立。**归纳步**：设对某个 k ≥ 1 有 T₁ + … + Tₖ = k(k + 1)(k + 2)/6。当 n = k + 1 时，LHS = k(k + 1)(k + 2)/6 + (k + 1)(k + 2)/2 = (k + 1)(k + 2)[k/6 + 3/6] = (k + 1)(k + 2)(k + 3)/6，正是目标右端。由归纳法对一切 n ∈ ℤ⁺ 成立。□"
glossary:
  - en: "stacked implications"
    zh: "堆叠蕴含"
    note: "形如 A ⇒ (B ⇒ C) 的多层嵌套蕴含，每层缩进假设并从内向外逐层收束"
  - en: "mathematical induction"
    zh: "数学归纳法"
    note: "通过验证基例与归纳步 P(k) ⇒ P(k+1)，从而覆盖全体自然数的严格演绎方法"
  - en: "base case"
    zh: "基例（基础情形）"
    note: "归纳链的起点，取论域最小允许值（如 P(0)、P(1) 或 P(2)）直接算证"
  - en: "induction step"
    zh: "归纳步"
    note: "对任意允许范围内的 k 证明条件命题 P(k) ⇒ P(k+1)"
  - en: "inductive hypothesis"
    zh: "归纳假设"
    note: "在归纳步中临时假定某一个具体 k 满足 P(k)，作为推导 P(k+1) 的已知条件"
  - en: "modus ponens"
    zh: "肯定前件式"
    note: "由 P 为真且 P ⇒ Q 为真推出 Q 为真，是归纳链无限延伸的逻辑引擎"
  - en: "infinite descent"
    zh: "无穷递降法"
    note: "Fermat 提出的反证形式：假设正整数解存在必能导出严格更小的解，与良序性矛盾"
  - en: "well-ordered graph"
    zh: "良序图"
    note: "每个顶点要么是无入边起点，要么可从某个起点经有限条有向边到达的有向图"
  - en: "generalised induction"
    zh: "广义归纳法"
    note: "在良序图上验证起点全部成立且每条有向边保真的结构化归纳推广"
  - en: "strong induction"
    zh: "强归纳法"
    note: "归纳步允许假设所有满足 起点 ≤ j ≤ k 的 P(j) 均成立，再推导 P(k+1)"
  - en: "Pascal's rule"
    zh: "帕斯卡递推法则"
    note: "组合恒等式 C(n, k−1) + C(n, k) = C(n+1, k)，兼有代数展开与组合双射两类证法"
  - en: "Nicomachus's theorem"
    zh: "尼科马库斯定理"
    note: "前 n 个正整数的立方和等于前 n 个正整数和的平方：Σ j³ = (Σ j)²"
sources:
  - file: "08-lesson.pdf"
    pages: "p.7–p.36"
    note: "堆叠蕴含嵌套框架、多米诺直观与 Modus Ponens、和式归纳、鹦鹉悖论、无穷递降与良序图"
  - file: "09-exercise-solutions.pdf"
    pages: "p.1–p7"
    note: "Week 8 裂项和 1/((n−1)n)、Nicomachus 定理、Fibonacci 和及良序图广义归纳解答"
  - file: "2023-exam1.pdf"
    pages: "p.2–p.3"
    note: "Exam 1 第 4 题 1·2 + … + n(n+1) = n(n+1)(n+2)/3 评分拆解标准"
  - file: "2025-exam3.pdf"
    pages: "p.1"
    note: "Exam 3 第 4 题三角形数前 n 项和公式归纳证明"
---

## 1. 堆叠蕴含（Stacked Implications）：多层嵌套证明框架

在离散数学中，定理常常包含不止一个前提，呈现为**堆叠蕴含（Stacked Implications）**结构，即“若 `A`，则（若 `B`，则 `C`）”。例如第 1、3 讲常见的：

> 设 `X` 是全集，`A, B ⊆ X`。证明：**若 `B ⊆ A`，则 `X ⊆ A ∪ B∁`**。

注意外层结论 `X ⊆ A ∪ B∁` 展开后本身又是一层蕴含 `∀x ∈ X (x ∈ X ⇒ x ∈ A ∪ B∁)`！标准证明骨架采用**逐层缩进（Nested Proof Framing）**：每遇到一个 `P ⇒ Q`，就缩进一层、临时假设 `P` 成立，专心在内部证出 `Q`，完成后再收回该层假设。

1. **外层假设**：`Assume B ⊆ A.`（目标转为证明 `X ⊆ A ∪ B∁`）
   - **内层假设**：`Let x ∈ X be arbitrary.`（目标转为证明 `x ∈ A ∪ B∁`）
   - **分情形展开**：由于目标是并集（“或”），按 `x` 是否属于 `A` 分两类讨论：
     - 若 `x ∈ A`，由并集定义立即得 `x ∈ A ∪ B∁`；
     - 若 `x ∉ A`，由外层假设 `B ⊆ A` 的逆否得出 `x ∉ B`，故 `x ∈ B∁`，进而 `x ∈ A ∪ B∁`。
   - **内层收束**：两种情况穷尽且结果一致，因 `x` 任意，得 `Hence X ⊆ A ∪ B∁.`
2. **外层收束**：`Hence, if B ⊆ A then X ⊆ A ∪ B∁.` □

这一框架从逻辑上依赖等值式 `(A ∧ B) ⇒ C ≡ A ⇒ (B ⇒ C)`，使复杂证明始终层次分明、不漏前提。

## 2. 数学归纳法原理：多米诺效应与肯定前件式（Modus Ponens）

要证明命题 `P(n)` 对**所有**自然数 `n ∈ ℕ₀` 成立，我们无法逐个验证无穷多项。**数学归纳法（Mathematical Induction）**把无限条证明压缩为有限的两步：

1. **基例（Base Case）**：直接验证最小允许值成立（例如 `P(0)` 或 `P(1)` 为真）；
2. **归纳步（Induction Step）**：证明全称蕴含 `∀k ∈ ℕ₀ (P(k) ⇒ P(k + 1))`——即引入**任意**满足范围的 `k`，临时做出**归纳假设（Inductive Hypothesis）**“设 `P(k)` 成立”，由此推出 `P(k + 1)` 成立。

**为什么归纳法既不是“经验猜测”也不是“循环论证”？**
其背后是推理规则**肯定前件式（Modus Ponens）**：若 `P` 真且 `P ⇒ Q` 真，则 `Q` 必真。我们证出了 `P(0)` 为真，又证出了 `P(0) ⇒ P(1)`，故 `P(1)` 必真；再结合 `P(1) ⇒ P(2)` 得 `P(2)` 为真……正如推倒第一块多米诺骨牌且每块倒下必碰倒下一块，给定任意有限的 `n`，只需经 `n` 次 Modus Ponens 就能严格抵达 `P(n)`！归纳步只对**某一个** `k` 暂时假设 `P(k)`，并不是假设所有自然数都成立。

<figure class="diagram">
<svg viewBox="0 0 660 250" role="img" aria-label="普通归纳单链与步长为 2 双基例良序图传递对比图">
  <rect x="8" y="8" width="644" height="234" rx="10" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <rect x="20" y="20" width="620" height="210" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)" stroke-width="1"/>
  <defs>
    <marker id="ind-arrow" markerWidth="7" markerHeight="7" refX="8" refY="3.5" orient="auto">
      <path d="M0,0 L7,3.5 L0,7 Z" fill="var(--accent)"/>
    </marker>
    <marker id="ind-warn-arrow" markerWidth="7" markerHeight="7" refX="8" refY="3.5" orient="auto">
      <path d="M0,0 L7,3.5 L0,7 Z" fill="var(--warn)"/>
    </marker>
  </defs>
  <text x="36" y="48" font-size="14" font-weight="700" fill="var(--accent)">普通归纳 (步长 +1)：1 个基例 P(0) + ∀k [P(k) ⇒ P(k+1)]</text>
  <rect x="36" y="64" width="76" height="36" rx="6" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.6"/>
  <text x="74" y="87" text-anchor="middle" font-size="14" font-weight="700" fill="var(--accent)">P(0) 基例</text>
  <line x1="112" y1="82" x2="156" y2="82" stroke="var(--accent)" stroke-width="2" marker-end="url(#ind-arrow)"/>
  <rect x="160" y="64" width="64" height="36" rx="6" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="192" y="87" text-anchor="middle" font-size="14" font-weight="700" fill="var(--ink)">P(1)</text>
  <line x1="224" y1="82" x2="268" y2="82" stroke="var(--accent)" stroke-width="2" marker-end="url(#ind-arrow)"/>
  <rect x="272" y="64" width="64" height="36" rx="6" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="304" y="87" text-anchor="middle" font-size="14" font-weight="700" fill="var(--ink)">P(2)</text>
  <line x1="336" y1="82" x2="380" y2="82" stroke="var(--accent)" stroke-width="2" marker-end="url(#ind-arrow)"/>
  <rect x="384" y="64" width="126" height="36" rx="6" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="447" y="87" text-anchor="middle" font-size="13.5" fill="var(--ink)">… → P(k) → P(k+1)</text>
  <text x="530" y="87" font-size="13" fill="var(--muted)">覆盖全部 ℕ₀</text>
  <line x1="36" y1="118" x2="624" y2="118" stroke="var(--line)" stroke-width="1.2"/>
  <text x="36" y="142" font-size="14" font-weight="700" fill="var(--warn)">步长 +2 变形 (n ≥ 5, n = 2x + 5y)：必须 2 个基例覆盖两条奇偶链</text>
  <rect x="36" y="154" width="76" height="30" rx="5" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.5"/>
  <text x="74" y="174" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--warn)">P(5) 奇</text>
  <line x1="112" y1="169" x2="156" y2="169" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#ind-warn-arrow)"/>
  <rect x="160" y="154" width="58" height="30" rx="5" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="189" y="174" text-anchor="middle" font-size="13.5" fill="var(--ink)">P(7)</text>
  <line x1="218" y1="169" x2="262" y2="169" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#ind-warn-arrow)"/>
  <rect x="266" y="154" width="58" height="30" rx="5" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="295" y="174" text-anchor="middle" font-size="13.5" fill="var(--ink)">P(9)</text>
  <text x="342" y="174" font-size="13.5" fill="var(--muted)">→ 11 → 13 → …</text>
  <rect x="36" y="192" width="76" height="30" rx="5" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.5"/>
  <text x="74" y="212" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--warn)">P(6) 偶</text>
  <line x1="112" y1="207" x2="156" y2="207" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#ind-warn-arrow)"/>
  <rect x="160" y="192" width="58" height="30" rx="5" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="189" y="212" text-anchor="middle" font-size="13.5" fill="var(--ink)">P(8)</text>
  <line x1="218" y1="207" x2="262" y2="207" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#ind-warn-arrow)"/>
  <rect x="266" y="192" width="64" height="30" rx="5" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="298" y="212" text-anchor="middle" font-size="13.5" fill="var(--ink)">P(10)</text>
  <text x="348" y="212" font-size="13.5" fill="var(--muted)">→ 12 → 14 → …</text>
</svg>
<figcaption>图 1 · 归纳传递链与起点数量必须匹配：步长为 1 只需 1 个起点，步长为 2 必须分别点燃两条奇偶链</figcaption>
</figure>

## 3. 求和、裂项、几何倍增与标准写作模板

历年考试几乎必出一道 `8` 分归纳大题。掌握标准六步写作骨架后，核心计算往往只是“提出公因式 + 通分”：

1. **声明命题与范围**：写清 `P(n)` 的确切语句以及 `n` 的起始集合（如 `n ≥ 1` 或 `n ≥ 2`）。
2. **Base case**：取最小允许值代入，分别计算 `LHS` 与 `RHS` 并指出相等。
3. **Induction step**：写明“设对某个 `k ≥ 起点`，`P(k)` 成立”，给归纳假设式编号 `(1)`。
4. **左端拆项**：把 `P(k + 1)` 的左边拆成 `“P(k) 的左边 + 第 (k + 1) 新增项”`。
5. **代入化简**：用 `(1)` 替换前半部分，通过提公因式或通分化简。
6. **对标收束**：事先在草稿把目标式中的 `n` 替换为 `k + 1`，核对完全吻合后写“故 `P(k) ⇒ P(k + 1)`，由数学归纳法原命题成立。□”。

归纳法的常见起始与步长变形包括：`n ≥ 5`（基例取 `P(5)`）、仅偶数 `n`（基例 `P(0)` + 步长 `+2`）、以及双基例步长 `+2`（如 `n ≥ 5` 的 `n = 2x + 5y`）。

<details class="deep-dive" markdown="1">
<summary>深水推导：裂项分式和（n ≥ 2）与尼科马库斯立方和定理（Nicomachus）</summary>

**1. 裂项求和（Week 8 习题 3）**：证明对所有整数 `n ≥ 2`，有 `1/(1·2) + 1/(2·3) + … + 1/((n − 1)n) = (n − 1)/n`。

- **Base case `n = 2`**：`LHS = 1/(1·2) = 1/2`，`RHS = (2 − 1)/2 = 1/2`，成立。
- **Induction step**：设 `n = k ≥ 2` 时成立。当 `n = k + 1` 时：
  `LHS = (k − 1)/k + 1/(k(k + 1)) = [(k − 1)(k + 1) + 1] / [k(k + 1)] = (k² − 1 + 1) / [k(k + 1)] = k² / [k(k + 1)] = k / (k + 1) = ((k + 1) − 1) / (k + 1) = RHS`。□

**2. Nicomachus 定理（Al-Karaji 约公元 1000 年最早归纳证明，Week 8 习题 4）**：证明对一切 `n ∈ ℤ⁺`，`1³ + 2³ + … + n³ = (1 + 2 + … + n)²`。

- **Base case `n = 1`**：`1³ = 1 = 1²`，成立。
- **Induction step**：利用已知公式 `1 + … + k = k(k + 1)/2`。设 `n = k` 成立，则：
  `LHS(k + 1) = (1 + … + k)² + (k + 1)³ = [k(k + 1)/2]² + (k + 1)³ = (k + 1)² · (k²/4 + k + 1) = (k + 1)² · [(k + 2)/2]² = [(k + 1)(k + 2)/2]² = (1 + … + (k + 1))²`。□

</details>

<details class="deep-dive" markdown="1">
<summary>深水推导：几何幂和 2⁰ + … + 2ⁿ 与帕斯卡法则（Pascal's Rule）两种证明</summary>

**1. 2 的幂求和**：对一切整数 `n ≥ 0`，`2⁰ + 2¹ + … + 2ⁿ = 2ⁿ⁺¹ − 1`。

- `n = 0`：`2⁰ = 1 = 2¹ − 1`。
- 设 `k ≥ 0` 成立，则 `2⁰ + … + 2ᵏ + 2ᵏ⁺¹ = (2ᵏ⁺¹ − 1) + 2ᵏ⁺¹ = 2·2ᵏ⁺¹ − 1 = 2ᵏ⁺² − 1`。□

**2. 帕斯卡法则 `C(n, k) + C(n, k − 1) = C(n + 1, k)`（2022 Exam 3 必考原题）**：

- **代数通分法**：
  `n! / [k!(n − k)!] + n! / [(k − 1)!(n − k + 1)!]`
  `= n!·(n − k + 1) / [k!(n − k + 1)!] + n!·k / [k!(n − k + 1)!]`
  `= n!·(n + 1) / [k!(n − k + 1)!] = (n + 1)! / [k!(n + 1 − k)!] = C(n + 1, k)`。□
- **组合双射法**：从 `n + 1` 人中选 `k` 人，指定一位队长 `A`。按是否选中 `A` 分类：包含 `A` 需从其余 `n` 人中选 `k − 1` 人（`C(n, k − 1)` 种）；不含 `A` 需从其余 `n` 人中选 `k` 人（`C(n, k)` 种）。两类互斥穷尽，总方案数 `C(n + 1, k) = C(n, k − 1) + C(n, k)`。

</details>

## 4. 无穷递降、良序图与广义归纳（含强归纳）

归纳法不仅适用于一维自然数序列，还可以推广到更丰富的离散结构：

1. **强归纳（Strong Induction）**：普通归纳步只允许使用 `P(k)` 推导 `P(k + 1)`；强归纳则在归纳步假设 **`P(起点), …, P(k)` 全部成立**，继而推导 `P(k + 1)`（例如每次减 `2` 或减 `3` 的递推、以及“每个大于 `1` 的整数皆有素因子”的算术基本定理证明）。
2. **Fermat 无穷递降（Infinite Descent）**：是归纳法的逆否/反证变体——若能证明“只要存在正整数解，就必定能构造出严格更小的正整数解 `x₁ > x₂ > x₃ > …`”，则与自然数不可能无限严格递减（良序性）矛盾，从而原方程**无正整数解**。
3. **良序图（Well-Ordered Graph）与广义归纳**：若一个有向图 `(V, E)` 中每个顶点 `v ∈ V` 要么没有入边（称为**起始点**），要么存在一条从某个起始点到 `v` 的**有限长有向路径**，则称其为良序图。欲证 `P(v)` 对所有 `v ∈ V` 成立，只需：(a) 对所有起始点验证 `P(v)` 为真；(b) 对每条有向边 `v₁ → v₂` 证明 `P(v₁) ⇒ P(v₂)`。
   - 这也是软件工程里**模块依赖程序正确性**以及有理数 **Calkin–Wilf 树**（以 `1` 为根，分支 `a/b → a/(a+b)` 与 `(a+b)/a`）上的证明基础（Calkin–Wilf 树作拓展视野，不列入考场要求）。

<details class="deep-dive" markdown="1">
<summary>深水推导：Fermat 无穷递降证明 x³ + 2y³ = 4z³ 无正整数解，及良序图断裂排查</summary>

**1. 证明 `x³ + 2y³ = 4z³` 在 `ℤ⁺` 中无解**：
反设存在正整数解 `(x₁, y₁, z₁)`。于是 `x₁³ = 2(2z₁³ − y₁³)` 为偶数，故 `x₁` 为偶，设 `x₁ = 2x₂`。代入并两边除以 `2` 得 `4x₂³ + y₁³ = 2z₁³`，同理迫使 `y₁ = 2y₂`；再代回除以 `2` 得 `2x₂³ + 4y₂³ = z₁³`，迫使 `z₁ = 2z₂`；最后化简出 **`x₂³ + 2y₂³ = 4z₂³`**！即 `(x₂, y₂, z₂)` 也是正整数解且严格满足 `x₂ = x₁/2 < x₁`。无限重复得到无穷递降正整数列 `x₁ > x₂ > x₃ > …`，矛盾！故无解。□

**2. 良序图断裂排查（Week 8 习题 6）**：若已知 `Q(0)`、`Q(1)` 与 `∀k ∈ ℕ₀ (Q(k) ⇒ Q(k + 3))`，能否推出 `∀n ∈ ℕ₀ Q(n)`？
**不能！**在以 `+3` 为有向边的图中，起始点共有 `0, 1, 2` 三个。已知条件只覆盖了 `0 → 3 → 6 → …` 与 `1 → 4 → 7 → …` 两条链，**起始点 `2` 及其整条链 `2 → 5 → 8 → …` 均未获证**。

</details>

## 5. 典型归纳陷阱与高频考题精讲

在审查一份“看似合理”的归纳论证时，重点追查三类致命陷阱：

- **陷阱一（缺基例）**：如“证明 `10 + n = n + 5`”，虽然 `10 + k = k + 5 ⇒ 10 + (k + 1) = (k + 1) + 5` 完全合法，但 `n = 0` 时 `10 ≠ 5`，没有基例则全盘皆空。
- **陷阱二（最小 `k` 处传递断裂）**：如下面经典的“鹦鹉同色”谬误。
- **陷阱三（循环/错位）**：在归纳步偷偷假定 `P(k + 1)` 成立，或把右端公式的 `n` 忘记替换成 `k + 1`。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 历年考题三连练：平方和、乘积和（2023 真题）与双基例组合</div>

**1. 前 `n` 个非负整数平方和**：证明对一切 `n ∈ ℕ₀`，`0² + 1² + … + n² = n(n + 1)(2n + 1)/6`。

- **Base case `n = 0`**：`LHS = 0`，`RHS = 0`，成立。
- **Induction step**：设 `0² + … + k² = k(k + 1)(2k + 1)/6`。则：
  `LHS(k + 1) = k(k + 1)(2k + 1)/6 + (k + 1)² = (k + 1)[k(2k + 1) + 6(k + 1)] / 6 = (k + 1)(2k² + 7k + 6) / 6`。
  因式分解 `2k² + 7k + 6 = (k + 2)(2k + 3)`，故结果等于 `(k + 1)(k + 2)(2k + 3)/6 = (k + 1)((k + 1) + 1)(2(k + 1) + 1)/6`。□

**2. 连续整数乘积之和（2023 Exam 1 真题 8 分）**：证明对一切 `n ∈ ℤ⁺`，`1·2 + 2·3 + … + n(n + 1) = n(n + 1)(n + 2)/3`。

- **Base case `n = 1`**：`LHS = 1·2 = 2`，`RHS = 1·2·3/3 = 2`，成立。
- **Induction step**：设 `1·2 + … + k(k + 1) = k(k + 1)(k + 2)/3`。则：
  `LHS(k + 1) = k(k + 1)(k + 2)/3 + (k + 1)(k + 2) = (k + 1)(k + 2)[k/3 + 1] = (k + 1)(k + 2)(k + 3)/3`。□

**3. 步长为 2 的双基例问题**：证明对一切整数 `n ≥ 5`，存在 `x, y ∈ ℕ₀` 使得 `n = 2x + 5y`。

- **两个基例**：`P(5)`: `5 = 2·0 + 5·1`；`P(6)`: `6 = 2·3 + 5·0`。
- **步长 `+2` 归纳步**：设 `P(k)` 对某个 `k ≥ 5` 成立，即 `k = 2x + 5y`（`x, y ∈ ℕ₀`）。则 `k + 2 = 2x + 5y + 2 = 2(x + 1) + 5y`（其中 `x + 1 ∈ ℕ₀`），故 `P(k + 2)` 成立。两条独立链 `5 → 7 → 9 → …` 与 `6 → 8 → 10 → …` 覆盖所有 `n ≥ 5`。□

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 经典归纳谬误剖析：“所有鹦鹉颜色相同”错在哪里？</div>

某“证明”宣称任意 `n ≥ 1` 只鹦鹉必定同色：

- **基例 `n = 1`**：只有 1 只鹦鹉，显然全部同色。
- **归纳步**：设任意 `k` 只鹦鹉同色。考察 `k + 1` 只鹦鹉 `{1, 2, …, k + 1}`，取子集 `A = {1, …, k}`（由假设全为颜色 `C₁`）与 `B = {2, …, k + 1}`（由假设全为颜色 `C₂`）。于是交集 `A ∩ B = {2, …, k}` 中的鹦鹉既是 `C₁` 又是 `C₂`，故 `C₁ = C₂`，全集同色。

**精准排错**：该推理对 **`k ≥ 2`** 确实成立，然而当 **`k = 1`** 时，`A = {1}`、`B = {2}`，其交集 **`A ∩ B = ∅` 为空集**！根本找不到任何一只“共同鹦鹉”来传递 `C₁ = C₂`。因此 `P(1) ⇒ P(2)` 这一步完全断裂，归纳链在第一环就断掉了。

</div>

### 写完归纳证明的五项自检

1. **起点吻合**：题写 `n ≥ 2` 就从 `n = 2` 开始算基例，不可照抄 `n = 0` 或 `n = 1`。
2. **假设单点**：只写“设对某个 `k` 成立”，绝不写成“对所有 `k`”或假设 `P(k + 1)`。
3. **最小 `k` 检验**：把基例的最小 `k`（如 `k = 1`）单独代回归纳步，检查是否有除零、空交集或越界。
4. **步长匹配**：步长为 `d` 时，必须验证 `d` 个连续起点的基例。
5. **右端对标**：把公式右端的 `n` 全部替换成 `k + 1` 并核对代数等价，最后以 `□` 收束。
