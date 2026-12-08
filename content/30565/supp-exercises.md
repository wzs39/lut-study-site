---
id: "30565/supp-exercises"
course_id: "30565"
slug: "supp-exercises"
chapter: "第 5 章 矩阵、布尔矩阵与线性方程组"
order: 15
archetype: "stem"
quality: "handcrafted"
title: "补充 · 12 套习题课题目与解答册：六类题型与标准写法"
subtitle: "Exercise Sets 1-12 and the Solutions Booklet: Six Problem Types and Standard Wording"
tldr: "按题干触发信号拆解六类习题标准写法、解答册得分句式与练习库检索导航。"
prerequisites:
  - "第 1–6 讲：集合运算、关系合成、命题逻辑、证明范式与双射基数"
  - "第 7–11 讲：组合四模型、数学归纳法、整除定义、欧几里得算法与同余"
  - "第 12–13 讲：矩阵乘法、逆矩阵、Gauss–Jordan 消元与布尔积"
outcomes:
  - "把任意习题准确判入六大题型之一，并第一时间写出对应定义与第一步动作"
  - "熟练套用双向包含五步模板完成集合等式证明，说明为何不能拿特例充当证明"
  - "严格区分原命题、逆命题、逆否命题与反证法，准确判定一段书面证明是否有效（sound）"
  - "依据官方解答册高频句式重写个人推导，避免跨步代数与隐含假定被扣过程分"
  - "理清习题编号偏移勘误、-WB 板书资料局限与 routine-exercises-solutions 的分节自测用法"
exam_points:
  - tier: "must"
    title: "集合等式双向包含模板与 De Morgan 逐元素展开"
    detail: "证明 `X = Y` 须完整证明 `X ⊆ Y` 与 `Y ⊆ X`：写明 `Let x ∈ X be arbitrary`，展开 `∉ (A ∩ B)` 为 `x ∉ A 或 x ∉ B`（`∉ (A ∪ B)` 为 `x ∉ A 且 x ∉ B`），收尾写 `Since x was arbitrary, X ⊆ Y`。"
  - tier: "must"
    title: "数学归纳法必须闭合三段：基例、Assume 假设与公因子合并"
    detail: "缺一即不完整：(1) 验证最小 `n` 的 Base Case；(2) 写 `Assume the claim is true for some k`（绝不能写“真”作陈述结论）；(3) 从 `k + 1` 左端拆出前 `k` 项并写清提取公因子化简步骤。"
  - tier: "must"
    title: "逻辑证明有效性（Soundness）判据：严防逆命题谬误"
    detail: "把待证命题符号化为 `P ⇒ Q`。若论证假设 `¬Q` 推出 `¬P`（逆否）或假设 `P ∧ ¬Q` 导出矛盾 `F`（反证），则论证有效；若假设 `Q` 推出 `P`（如“从 6 整除 `a` 推出 3 整除 `a`”），证的是逆命题，完全无效。"
  - tier: "warn"
    title: "嵌套集合 ∈ 与 ⊆ 混淆及关系合成 RS 顺序颠倒"
    detail: "集合 `{1, {1, 2, 3}}` 的元素只有 `1` 和 `{1, 2, 3}`，因此 `2 ∉ Y`；只有直接列在逗号间顶层项才属于集合。二元关系合成 `RS` 定义为**先 `R` 后 `S`**（与函数复合 `f∘g` 相反），写反全错。"
  - tier: "warn"
    title: "整数整除漏掉负因数与组合数硬乘阶乘算错"
    detail: "求解 `n ∣ (3n + 2)` 时，常数 `2` 的全部整数因数有 `{−2, −1, 1, 2}`，只答正数会丢一半解。计算 `C(n, k)` 应先按任意配对约去分母再乘，切勿先算 `n!`。"
practice:
  - id: "q1"
    prompt: "（set 3 Ex2 变体）已知集合 `C` 的幂集 `P(C)` 元素个数满足 `5 ≤ |P(C)| ≤ 10`，求 `|C|` 并说明为什么只有这一个可能。"
    hint: "先写出有限集合幂集基数公式 `|P(C)| = 2^|C|`，再考察指数函数 `2ⁿ` 的单调性逐个排查区间边界。"
    answer: "由幂集定理 `|P(C)| = 2^|C|`。逐一试验非负整数 `n = |C|`：`n = 2` 得 `2² = 4 < 5`（过小）；`n = 3` 得 `2³ = 8 ∈ [5, 10]`（**满足**）；`n = 4` 得 `2⁴ = 16 > 10`（过大）。因为 `f(n) = 2ⁿ` 随 `n` 严格递增，其余取值绝不可能落入 `[5, 10]`，故唯一解为 **`|C| = 3`**（`C` 可取任意三元集如 `{1, 2, 3}`）。"
  - id: "q2"
    prompt: "（set 2 Ex5 变体）设 `A, B` 为全集 `U` 的子集，请用完整双向包含模板证明 De Morgan 定律 `(A ∩ B)∁ = A∁ ∪ B∁`。"
    hint: "把证明拆为 `(A ∩ B)∁ ⊆ A∁ ∪ B∁` 与 `A∁ ∪ B∁ ⊆ (A ∩ B)∁` 两个独立方向；每个方向均从 `Let x ∈ … be arbitrary` 起步。"
    answer: "**方向一（`⊆`）**：任取 `x ∈ (A ∩ B)∁`。由补集定义，`x ∈ U` 且 `x ∉ A ∩ B`。“不同时在 `A` 和 `B` 中”等价于 `x ∉ A` 或 `x ∉ B`，即 `x ∈ A∁` 或 `x ∈ B∁`，故 `x ∈ A∁ ∪ B∁`。因 `x` 任意，`(A ∩ B)∁ ⊆ A∁ ∪ B∁`。**方向二（`⊇`）**：任取 `x ∈ A∁ ∪ B∁`，则 `x ∈ U` 且（`x ∉ A` 或 `x ∉ B`）。无论哪支成立，`x` 都不可能同时属于 `A` 与 `B`，因此 `x ∉ A ∩ B`，即 `x ∈ (A ∩ B)∁`。故 `A∁ ∪ B∁ ⊆ (A ∩ B)∁`。双向包含成立，原等式得证。□"
  - id: "q3"
    prompt: "（set 10 Ex1(b)）求满足整除关系 `n ∣ (3n + 2)` 的全部整数 `n ∈ ℤ`，并逐一代回验算。"
    hint: "用乘法定义 `3n + 2 = k·n (k ∈ ℤ)` 消去左侧常数外的所有含 `n` 项，再列出常数 `2` 的全体**整数**因数（含负因数）。"
    answer: "由整除定义，存在 `k ∈ ℤ` 使 `3n + 2 = k·n`，移项得 `2 = (k − 3)n`。因 `k − 3 ∈ ℤ`，这表明 `n` 必为 `2` 的因数。整数 `2` 的全部因数共有四个：`1, 2, −1, −2`，故 **`n ∈ {−2, −1, 1, 2}`**。逐一验算：`−2 ∣ −4`（商 `2`）、`−1 ∣ −1`（商 `1`）、`1 ∣ 5`（商 `5`）、`2 ∣ 8`（商 `4`），全部成立。"
  - id: "q4"
    prompt: "（set 9 Ex3）用数学归纳法证明：对一切整数 `n ≥ 2`，恒有 `1/(1·2) + 1/(2·3) + … + 1/((n − 1)n) = (n − 1)/n`。"
    hint: "基例从 `n = 2` 起算；在归纳步中把新项 `1/(k(k + 1))` 与归纳假设 `(k − 1)/k` 通分至 `k(k + 1)`。"
    answer: "**Base Case（`n = 2`）**：左侧只有一项 `1/(1·2) = 1/2`；右侧 `(2 − 1)/2 = 1/2`，左右相等，基例成立。**Induction Assumption**：设对某个整数 `k ≥ 2` 原等式成立，即 `1/(1·2) + … + 1/((k − 1)k) = (k − 1)/k`。**Induction Step（`n = k + 1`）**：左边 `= [1/(1·2) + … + 1/((k − 1)k)] + 1/(k(k + 1)) = (k − 1)/k + 1/(k(k + 1))`。通分至公分母 `k(k + 1)`：`= [(k − 1)(k + 1) + 1] / [k(k + 1)] = (k² − 1 + 1) / [k(k + 1)] = k² / [k(k + 1)] = k / (k + 1) = ((k + 1) − 1) / (k + 1)`，恰好等于 `n = k + 1` 的右边。由数学归纳法得证。□"
  - id: "q5"
    prompt: "（set 9 Ex2）审阅下方一段归纳证明草稿，逐条指出其中缺失的三处关键逻辑与代数环节：“The claim is true when n = k. Then (sum to k+1) = (sum to k) + (k+1)(k+2) = … = (1/3)(k+1)(k+2)(k+3), so the claim is true.”"
    hint: "从三段结构逐层排查：最小起点验证了吗？归纳假设的表述语气合法吗？从加项到目标形态的公因子提取写出来了吗？"
    answer: "共存在三处典型扣分缺陷：(1) **缺失基础情形（Base Case）**：未验证最小自然数 `n` 时左右两边相等，整个多米诺骨牌没有第一块推倒；(2) **假设措辞逻辑错误**：`The claim is true when n = k` 写成了断定真假的陈述句，必须明确写作 **假设** `Assume that the claim holds for some k`；(3) **跳过核心代数化简**：在 `(1/3)k(k + 1)(k + 2) + (k + 1)(k + 2)` 到 `(1/3)(k + 1)(k + 2)(k + 3)` 之间省略了关键一步——**提取公因子 `(k + 1)(k + 2)`**，并将括号内 `k/3 + 1` 通分化为 `(k + 3)/3`。"
  - id: "q6"
    prompt: "（set 11 Ex6 奇偶纠错法）不用计算器，快速判定乘积 `485,845,416,843,583 × 5,414,518,454,648,546,841` 的正确结果末位数字有没有可能是 `2`？说明通用多位数验算流水线。"
    hint: "考察两个乘数各自的末位数字（奇偶性，即模 `2` 同余），再配合模 `9` 与模 `11` 说明互补性。"
    answer: "**绝不可能**。第一个因子末位为 `3`（奇数，模 `2` 余 `1`），第二个因子末位为 `1`（奇数，模 `2` 余 `1`）。两个奇数之积必为奇数（`1 × 1 ≡ 1 (mod 2)`），末位只能是 `1, 3, 5, 7, 9` 中的一个（实际 `3 × 1 = 3`，末位必为 **`3`**），绝对不可能是偶数 `2`。通用多位数纠错三道防线：(1) 先做弃九法（模 `9` 数字和，快但漏掉换位错）；(2) 再用奇偶/末位模 `10` 一眼定格末位；(3) 必要时补做模 `11` 交错和交叉核验。"
glossary:
  - en: "exercise set"
    zh: "习题集"
    note: "每周共 6 道题的作业题单；第 1 套在课上当堂完成，第 2–12 套每周提交展示"
  - en: "exercise class"
    zh: "习题课"
    note: "在助教和小组同伴面前于白板展示解题步骤并赢取平时加分的研讨课"
  - en: "hints and notes"
    zh: "解答册末尾提示"
    note: "每套解答册末页总结的最易丢分陷阱（如 ∈ 与 ⊆ 混淆、双向包含漏一半）"
  - en: "set equality"
    zh: "集合相等"
    note: "证明 A = B 必须同时完成 A ⊆ B 与 B ⊆ A 两个方向（外延公理）"
  - en: "double inclusion"
    zh: "双向包含模板"
    note: "分别从左右两侧取任意元素展开集合定义推至另一侧的标准证明结构"
  - en: "arbitrary element"
    zh: "任意元素"
    note: "写下 Let x ∈ A be arbitrary，确保推导不依赖任何额外数字特例"
  - en: "contrapositive"
    zh: "逆否命题"
    note: "¬Q ⇒ ¬P，与原蕴含 P ⇒ Q 在逻辑上完全等价"
  - en: "converse fallacy"
    zh: "逆命题谬误"
    note: "错把证明 Q ⇒ P 当作证明了 P ⇒ Q（set 10 中著名的 Juha 错例）"
  - en: "proof by contradiction"
    zh: "反证法"
    note: "假设 P ∧ ¬Q 成立并推导出显式矛盾 F，进而断定 P ⇒ Q 成立"
  - en: "counterexample"
    zh: "反例"
    note: "推翻全称命题的单个具体实例，必须实际算出两边不等而非仅说“显然”"
  - en: "binomial cancellation"
    zh: "组合数先约后乘"
    note: "计算 C(n, k) 时自由调换分子分母除法配对顺序，大幅降低算术复杂度"
  - en: "with repetition"
    zh: "允许重复无序"
    note: "从 n 类中选 k 个且只看各类数量，公式 C(k + n − 1, k)"
  - en: "induction step"
    zh: "归纳步"
    note: "将 k + 1 表达式拆为前 k 项加新增项，代入归纳假设并提取公因式化简"
  - en: "base case"
    zh: "归纳基础情形"
    note: "检验命题在最小合法整数（如 n = 0, 1 或 2）处直接成立"
  - en: "divisibility definition"
    zh: "整除乘法定义"
    note: "a ∣ b 当且仅当存在整数 k ∈ ℤ 使 b = k·a，所有整除题的首行起点"
  - en: "Euclidean back-substitution"
    zh: "欧几里得反向回代"
    note: "从最后一个非零余数等式逐层上代消去较大余数，写出 gcd 的整数线性组合"
sources:
  - file: "01–10-exercise-solutions.pdf"
    pages: "全 10 套（各 4–7 页）"
    note: "覆盖数集代数、集合证明、关系逻辑、证明有效性、归纳三步、整除与欧几里得等 60 题官方示范解答"
  - file: "Homework 11–13 solutions.pdf"
    pages: "Set 11–13"
    note: "补充数论大数分解、7²⁰²⁶ 末位、RSA 加密求私钥及矩阵乘法/求逆/邻接路径官方解答"
  - file: "02–12-exercise.pdf & 13_Week 11_1_12-exercise.pdf"
    pages: "Set 2–12 题面"
    note: "含文件命名与页眉集号偏移对照记录及重复副本核查"
  - file: "02/03/04/05/07-lesson-WB.pdf"
    pages: "板书版 PDF"
    note: "无文字层的课堂白板照片合集，内容与对应 lesson 一致，不含额外新考点"
  - file: "routine-exercises-solutions.pdf"
    pages: "全 62 页（12 节）"
    note: "按主题归类的自学刷题库，含完整解答与自查提示"
---

## 1. 习题架构、编号偏移勘误与计分规则

整套课程练习体系围绕 **12 套核心习题集（Exercise Sets 1–12）** 与一份 **62 页例行自学题库（`routine-exercises-solutions.pdf`）** 展开。在整理文件时，必须先厘清几处极易让人混淆的编号与快照勘误：

1. **文件编号与页眉集号偏移**：最初题面目录包含 `02-exercise.pdf` 至 `12-exercise.pdf`（共 11 份，第 1 套在首周习题课当堂纸质发放）。其中 `02-exercise.pdf` 页眉已写 `Exercise set 2`，而 **`12-exercise.pdf` 的页眉仍印着 `Exercise set 11`**——但对照其文件名与提交周次（`23.–27.11.`）确认它实质属于 **Exercise set 12**（`13_Week 11_1_12-exercise.pdf` 与其内容完全一致，仅首行 `SOURCE` 标记不同）。判断归属应结合“页眉 + 提交日期”共同确认。
2. **解答册覆盖与分节小瑕疵**：原始归档收录了 `01` 到 `10` 套解答册（每套固定 6 题；其中 `08-exercise-solutions.pdf` 因 `(n + 1) over 2` 断行排版被误拆成第 7 个小标题，实际仍为 6 题）；后续 Moodle 更新补齐了 `Homework 11 solutions.pdf`、`Homework 12 solutions.pdf` 与 `Homework 13 solutions.pdf`（以及第 14 套练习题面）。
3. **发布节奏与计分机制**：每周一 `08:00` 提前发布下周题目。常规得分规则为：**出勤小组 1 分 + 白板讲解 1 分 + 每道标为 `done` 的题 1 分**（满分 6 分/周）。原文对 `done` 采取极宽松的探索鼓励政策——*“哪怕是一半的尝试或走偏了的草稿，只要在白板上敢写就算 done”*。在 AI 使用规范上遵循 Arene 红绿灯原则：**禁止直接让 AI 代写最终提交解答**，但鼓励用 AI 对练或检验理解。
4. **解答册末页“Hints”的宝藏价值**：每套解答册最后一页的 `Hints and things to pay attention to` 浓缩了出题助教最关心的失分雷区（如 `∈` 与 `⊆` 差异、双方向包含不可漏写），复习时先读 Hint 再复盘错题往往比盲刷更高效。

## 2. 六类习题总览：判别信号与第一动作

虽然 60 多道练习题横跨整个学期，但按“**读到什么信号就立刻写出什么定义**”的标准，全部题目可精准切分为**六大核心题型**：

<figure class="diagram">
<svg viewBox="0 0 700 264" width="700" height="264" role="img" aria-label="六类习题题干触发信号与首步标准动作决策路由图">
  <rect x="16" y="16" width="668" height="232" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="350" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">习题六大题型路由：看到触发词 → 第一时间写出底层定义</text>
  <rect x="34" y="56" width="200" height="84" rx="6" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="134" y="77" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">1. 集合与逻辑 (Set 2–4)</text>
  <text x="134" y="96" text-anchor="middle" font-size="10.5" fill="var(--ink)">信号：⊆, ∈, ∩, ∆, P(C), 真值表</text>
  <text x="134" y="114" text-anchor="middle" font-size="10.5" fill="var(--ink)">首步：去重列举顶层元素</text>
  <text x="134" y="130" text-anchor="middle" font-size="10.5" fill="var(--muted)">区分 X ∈ Y 与 X ⊆ Y</text>
  <rect x="250" y="56" width="200" height="84" rx="6" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="350" y="77" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">2. 证明与辨伪 (Set 2, 5, 6, 9)</text>
  <text x="350" y="96" text-anchor="middle" font-size="10.5" fill="var(--ink)">信号：Prove, sound proof?, false</text>
  <text x="350" y="114" text-anchor="middle" font-size="10.5" fill="var(--ink)">首步：写明策略（双向/逆否/反证）</text>
  <text x="350" y="130" text-anchor="middle" font-size="10.5" fill="var(--muted)">严禁以特例或逆命题代证</text>
  <rect x="466" y="56" width="200" height="84" rx="6" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="566" y="77" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">3. 组合计数 (Set 8)</text>
  <text x="566" y="96" text-anchor="middle" font-size="10.5" fill="var(--ink)">信号：how many ways, C(n,k)</text>
  <text x="566" y="114" text-anchor="middle" font-size="10.5" fill="var(--ink)">首步：判重复与顺序两开关</text>
  <text x="566" y="130" text-anchor="middle" font-size="10.5" fill="var(--muted)">约分后再乘；无标签除对称</text>
  <rect x="34" y="152" width="200" height="84" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="134" y="173" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">4. 数学归纳 (Set 9)</text>
  <text x="134" y="192" text-anchor="middle" font-size="10.5" fill="var(--ink)">信号：for any n ≥ n₀, induction</text>
  <text x="134" y="210" text-anchor="middle" font-size="10.5" fill="var(--ink)">首步：Base Case → Assume n=k</text>
  <text x="134" y="226" text-anchor="middle" font-size="10.5" fill="var(--muted)">拆 k+1 项提公因式合并</text>
  <rect x="250" y="152" width="200" height="84" rx="6" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="350" y="173" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">5. 整除与模 (Set 5, 10–12)</text>
  <text x="350" y="192" text-anchor="middle" font-size="10.5" fill="var(--ink)">信号：a ∣ b, gcd, ax+by=c, mod</text>
  <text x="350" y="210" text-anchor="middle" font-size="10.5" fill="var(--ink)">首步：写 b = k·a 或 Euclid 竖式</text>
  <text x="350" y="226" text-anchor="middle" font-size="10.5" fill="var(--muted)">勿忘负因数与余数非负</text>
  <rect x="466" y="152" width="200" height="84" rx="6" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="566" y="173" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">6. 函数、关系与矩阵 (Set 3–7, 13)</text>
  <text x="566" y="192" text-anchor="middle" font-size="10.5" fill="var(--ink)">信号：injection, RS, R⁻¹, 置换</text>
  <text x="566" y="210" text-anchor="middle" font-size="10.5" fill="var(--ink)">首步：RS 先 R 后 S；f(a)=f(b)</text>
  <text x="566" y="226" text-anchor="middle" font-size="10.5" fill="var(--muted)">置换对齐或双射/对角线构造</text>
</svg>
<figcaption>图 1：12 套习题课六类题型触发信号、首步核心动作与高危扣分点总览</figcaption>
</figure>

这张分类图不仅帮你看题找方向，更是白板展示的标准开局：看到触发词就把第一行的定义或策略声明写出来，后半段的推演自然水到渠成。

## 3. 集合、证明与函数关系的标准模板

**1. 集合元素、嵌套集合与笛卡尔积快速判据**：遇到 `{10, {20, {2}, {}, 2}, 3}` 这类多层花括号，核心法则只有一句——**集合的元素是由顶层逗号分隔开的对象，元素内部的成员绝不是原集合的成员**（因此上面集合仅有 `3` 个元素：`10`、内层集合与 `3`）。由此区分 `⊆`（逐一核对每个成员）与 `∈`（比对顶层列表里是否有完全相等的那一项）。检验某集合 `P` 是否为笛卡尔积 `A × B` 时，可用交叉判据：只要 `(a, b₁) ∈ P` 且 `(a′, b₂) ∈ P`，就必定要求 `(a, b₂) ∈ P`；找出一对缺失元素即可直接证伪（如 set 3 Ex3(a)）。

**2. 证明四大标准模板与有效性（Soundness）检查**：

- **集合相等（双向包含 5 步）**：(1) 声明要证 `X ⊆ Y` 与 `Y ⊆ X`；(2) 写 `Let x ∈ X be arbitrary`；(3) 按定义展开成“且/或”；(4) 推得 `x ∈ Y`；(5) 收尾 `Since x was arbitrary, X ⊆ Y`，然后对称完成反方向。仅当每步变换都严格可逆时（如 `A × (B ∩ C)` 展开），才允许一条 `⇔` 链到底。
- **逆否与反证**：要证“若 `ab` 偶则 `a` 或 `b` 偶”，改用逆否命题假设 `a = 2k + 1` 且 `b = 2m + 1`（两个奇数）导出 `ab = 2(2km + k + m) + 1` 为奇；判断“某方程如 `x² = 4y + 2` 无整数解”用反证法导出 `2k² = 2y + 1`（左偶右奇矛盾）。
- **反例证伪**：证明 `(RS)⁻¹ = R⁻¹S⁻¹` 一般不成立时，必须写 `It is enough to find some example…`，并取简单关系如 `R = {(0, 1)}, S = {(1, 2)}` 把左边 `{(2, 0)}` 与右边 `∅` 都完整算出来。
- **Soundness 机械检验**：把待证命题写成 `P ⇒ Q`。只有推导建立的是 `P ⇒ Q`、`¬Q ⇒ ¬P` 或 `(P ∧ ¬Q) ⇒ F` 时才有效；若从 `Q` 推出 `P`（如 set 10 的经典错误论证：从 `6 ∣ a` 推出 `3 ∣ a` 却想证明“能被 3 整除则能被 6 整除”），属于**逆命题谬误**，证明完全无效。

**3. 关系合成、单满射与基数工具**：切记关系合成 `RS` 是**先 `R` 后 `S`**（与函数复合 `f∘g` 先 `g` 后 `f` 方向相反），画三栏箭头图最不易错；判断单射写 `Assume f(a) = f(b)` 推 `a = b`；判断满射先取任意 `c`，解 `f(x) = c` 并核查解是否总落在定义域内（如 `f(x) = x/(2 − x)` 解得 `x = 2c/(1 + c)`，暴露 `c = −1` 无解从而非满射）。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 嵌套集合辨析与 De Morgan 双向包含示范（set 2 Ex4 & Ex5）</div>

**1. 嵌套集合同时判别 `⊆` 与 `∈`（set 2 Ex4(e)）**：设 `X = {1, 2}`，`W = {2, 3}`，`Y = (X \ W) ∪ {X ∪ W}`，判断 `X ⊆ Y` 与 `X ∈ Y`。

- 先按定义求 `Y`：`X \ W = {1}`；而 `X ∪ W = {1, 2, 3}`，加上外层花括号构成单元素集合 `{X ∪ W} = {{1, 2, 3}}`。合并得 **`Y = {1, {1, 2, 3}}`**，共有 `2` 个顶层元素。
- **判 `X ⊆ Y`**：`X` 的成员是 `1` 和 `2`。`1 ∈ Y`，但数字 `2` 并不等于 `1` 也不等于集合 `{1, 2, 3}`（`2 ∉ Y`），故 **`X ⊈ Y`**。
- **判 `X ∈ Y`**：`Y` 的两个元素分别是 `1` 和 `{1, 2, 3}`，都不等于 `{1, 2}`，故 **`X ∉ Y`**。

**2. 双向包含完整证 `(A ∪ B)∁ = A∁ ∩ B∁`（set 2 Ex5）**：

- **方向一（`(A ∪ B)∁ ⊆ A∁ ∩ B∁`）**：任取 `x ∈ (A ∪ B)∁`，即 `x ∈ U` 且 `x ∉ A ∪ B`。既然不在并集中，说明 `x ∉ A` **且** `x ∉ B`，从而 `x ∈ A∁` 且 `x ∈ B∁`，即 `x ∈ A∁ ∩ B∁`。由任意性，左包右成立。
- **方向二（`A∁ ∩ B∁ ⊆ (A ∪ B)∁`）**：任取 `x ∈ A∁ ∩ B∁`，则 `x ∈ U` 且 `x ∉ A` 且 `x ∉ B`，故 `x` 不可能属于 `A ∪ B`，即 `x ∉ A ∪ B`，因此 `x ∈ (A ∪ B)∁`。两方向皆成立，等式得证。∎

</div>

## 4. 计数、数学归纳与数论模运算实战

**1. 组合计数先答两问再先约后乘**：面对任意计数问题先判定“是否允许重复”与“顺序是否重要”。算 `C(n, k)` 绝不要先硬算阶乘——如 set 8 Ex1 求 `C(70, 5) = (70·69·68·67·66)/(5·4·3·2·1)` 时，利用乘法除法可自由配对：`70/5 = 14`、`69/3 = 23`、`68/4 = 17`、`66/2 = 33`，五个数相乘立即得到 `12,103,014`。同源数字在 set 8 Ex5 里给出三种截然不同的答案：4 位 PIN 码是 `10⁴ = 10,000`；允许重复的非递减序列 `x₁ ≤ x₂ ≤ x₃ ≤ x₄` 等价于“可重复无序”多重集 `C(13, 4) = 715`；4 元子集为 `C(10, 4) = 210`。

**2. 数学归纳法与堆叠蕴含条件**：三步标准结构（Base Case → Induction Assumption `Assume for some k` → Induction Step）中，最易被扣分的是跳过从“拆出前 `k` 项 + 第 `k + 1` 项”到目标右侧之间的公因式合并步骤。遇到带谓词的堆叠蕴含证明（如 set 9 Ex1 证 `A × B ⊆ C × D ⇒ A ⊆ C`），必须显式用到题目给出的 **`B` 非空**前提来构造见证元素 `(x, y)`，否则推理链条中断。

**3. 整除、欧几里得回代与模运算**：所有整除证明第一行写 `a ∣ b ⇔ ∃k ∈ ℤ, b = k·a`；求 `gcd` 竖式必须把带余除法一直写到余数 `0` 为止并圈出倒数第二行的非零余数；回代构造 `ax + by = g` 时**每层只代换一个余数并立即合并同类项**；模运算求 `7²⁰²⁶` 末位（set 12 Ex1）找模 `10` 周期 `7⁴ ≡ 1` 得 `7² ≡ 9`；多项式代入如 `x ≡ 9 (mod 24)` 求 `7x + 4 mod 24` 直接代 `9` 得 `67 ≡ 19`。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 多重集计数与六位数级欧几里得回代规范书写（set 8 Ex2 & set 10 Ex4）</div>

**1. 寿司多重集计数（set 8 Ex2）**：从 `5` 种寿司中任选 `10` 块（每种数量不限、只关心各选几块），共有多少种买法？

- **归类**：从 `n = 5` 类选项中选 `k = 10` 次，允许重复，只计每种数量说明顺序无关，适用星与隔板公式 `C(n + k − 1, k)`；
- **先约后乘**：`C(5 + 10 − 1, 10) = C(14, 10) = C(14, 4) = (14·13·12·11)/(4·3·2·1)`。把 `12/(4·3) = 1` 与 `14/2 = 7` 约掉，得 `7 × 13 × 11 = 1001` 种（若改成按摆盘顺序区分，则立刻变成 `5¹⁰`）。

**2. 求 `gcd(2023, 1428)` 并解 `2023x − 1428y = gcd(2023, 1428)`（set 10 Ex4）**：

- **竖式计算**：
  `2023 = 1·1428 + 595`；
  `1428 = 2·595 + 238`；
  `595 = 2·238 + 119`；
  `238 = 2·119 + 0`。故 `gcd = 119`。
- **单层回代**：从 `119 = 595 − 2·238` 起步，代 `238 = 1428 − 2·595` 得 `119 = 5·595 − 2·1428`；再代 `595 = 2023 − 1428` 得 `119 = 5·2023 − 7·1428`。对照符号读出特解 `(x, y) = (5, 7)`（验算：`5×2023 − 7×1428 = 10115 − 9996 = 119`）。通解可补写 `x = 5 + 12k, y = 7 + 17k (k ∈ ℤ)`。

</div>

## 5. 解答册高分英文句式、板书与自学题库导航

助教批改英语答卷时，以下固定句式能直接锁定步骤得分：

- **双向包含两翼**：`Let x ∈ A be arbitrary.` …… `Since x was arbitrary, A ⊆ B.`
- **反例与反证起手**：`It is enough to find some example such that …` / `Suppose, for contradiction, that …`
- **归纳合并显式声明**：`Assume that the claim holds for some k.` …… `Taking (k + 1)(k + 2) as a common factor, we obtain …`
- **整除与有效性收尾**：`We have a | b if and only if there is k ∈ Z such that b = k·a.` / `This is the contrapositive of P ⇒ Q and hence equivalent to it.`

<details class="deep-dive" markdown="1">
<summary>深水导航：-WB 板书资料核查结论与 routine-exercises-solutions 12 节对表</summary>

1. **白板照片版（`-WB` PDF）无需单刷**：`02/03/04/05/07-lesson-WB.pdf`（及 `06/10/11` 中的重复副本）为无文字层白板照片合集，仅留存课堂手写推导影像，内容完全与对应 `lesson` 讲义重合且无法文本检索，复习时直接跳读正式讲义即可。
2. **62 页自学题库（`routine-exercises-solutions.pdf`）12 节精准映射**：按课程主线依次对应：第 1 节集合、第 2 节序对关系与图、第 3 节命题逻辑、第 4 节进制与证明、第 5 节函数、第 6 节基数、第 7 节组合计数、第 8 节数学归纳、第 9 节整除与欧几里得、第 10 节同余与 RSA、第 11 节矩阵运算、第 12 节高斯消元与 Gauss–Jordan。建议每复盘完一讲，挑对应章节的**奇数题**自测并核对解析。

</details>

<details class="deep-dive" markdown="1">
<summary>深水自查：白板展示与交卷前的七步防错检查清单</summary>

1. **首行抄定义**：动笔前把题干符号（`∈, ⊆, ∣, 偶/奇, ≡`）的严格数学定义先写出来；
2. **先定题型再动手**：对照第 2 节六类路由确定首步动作（列举、双向包含、两开关归类、Base Case、竖式）；
3. **写明策略宣言**：先写一句 `We prove both directions` 或 `We prove the contrapositive`；
4. **单步改写标依据**：每次变形只改一处并在旁边标注依据（如 De Morgan、吸收律、传递性）；
5. **边界全排查**：检查负整数因数、空集 `∅`、`n = 0` 或 `1`、分母为零及单向平方增根；
6. **多位数交叉纠错**：先算模 `9` 数字和，再看末位奇偶（模 `2`/`10`），必要时补模 `11` 交错和；
7. **用 Hint 反省错因**：若写不出某步依赖哪条定义，说明靠直觉蒙对而非真正掌握，须把该 Hint 记入小抄。

</details>
