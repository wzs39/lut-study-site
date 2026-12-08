---
id: "30565/l03-proving-theorems"
course_id: "30565"
slug: "l03-proving-theorems"
chapter: "第 2 章 证明、函数与基数"
order: 3
archetype: "stem"
title: "数学定理证明方法：直接、逆否、反证与常见谬误"
subtitle: "Proving Mathematical Theorems: Direct, Contrapositive, Contradiction & Fallacies"
tldr: "掌握全称与存在量词的证明义务，熟练运用直接、逆否、反证、分情况四类证明范式并识破常见逻辑谬误。"
prerequisites:
  - "集合运算（∩、∪、⊆）与笛卡尔积基本定义"
  - "命题逻辑联结词（¬、∧、∨、⇒、⇔）与真值表等价判定"
outcomes:
  - "准确区分全称（∀）与存在（∃）命题的证明义务及反例证伪方式"
  - "规范书写直接证明、逆否证明与反证法，处理奇数/偶数、整除性与无理性命题"
  - "运用循环蕴含链（i ⇒ ii ⇒ iii ⇒ i）证明多条等价命题"
  - "识别逆命题谬误、隐含除以零、特例代替全称与单向平方增根等伪证明"
exam_points:
  - tier: "must"
    title: "全称命题（∀）绝对不能靠特例证明，但只需一个反例即可证伪"
    detail: "如欧拉多项式 f(n) = n<sup>2</sup> + n + 41 对 n ∈ {0,…,39} 全为素数，但 f(40) = 41·41 为合数，故 (∀n ∈ ℕ) f(n) 为素数不成立；证明全称命题必须引入任意元素 x。"
  - tier: "must"
    title: "逆否证明与原蕴含严格等价：(P ⇒ Q) ≡ (¬Q ⇒ ¬P)"
    detail: "当假设 P 为二次方或乘积形式（如 n<sup>2</sup> 为偶数、ab 为偶数）难以直接开方或拆解时，转向逆否命题 ¬Q ⇒ ¬P（如 n 为奇数 ⇒ n<sup>2</sup> 为奇数）可直接代数展开。"
  - tier: "must"
    title: "双向等价命题 P ⇔ Q 必须证明两个方向（或闭合循环链）"
    detail: "证明 P ⇔ Q 需同时给出 P ⇒ Q 与 Q ⇒ P；证明三条命题等价 (i) ⇔ (ii) ⇔ (iii) 最紧凑的写法是证闭环 (i) ⇒ (ii) ⇒ (iii) ⇒ (i)。"
  - tier: "must"
    title: "反证法模板：假设 ¬P 成立，推导出矛盾式 Q ∧ ¬Q（即 ¬P ⇒ F）"
    detail: "√2 无理性证明与素数无穷性证明均依赖此结构；务必在分数化简处写明“gcd(a, b) = 1（a、b 不全为偶）”等前提，否则无法触发矛盾。"
  - tier: "warn"
    title: "严防“逆命题谬误”与“否命题谬误”"
    detail: "要证“ab 为偶 ⇒ a 或 b 为偶”，若假设“a 或 b 为偶”推出“ab 为偶”，证明的是逆命题 Q ⇒ P，与原命题并不等价（P ⇒ Q ≠ Q ⇒ P）。"
  - tier: "warn"
    title: "隐含除以零与条件丢失导致的伪证明"
    detail: "在 a = b 前提下两边同除 (a<sup>2</sup> − ab) 相当于除以 0；代数变形每次同除含字母的表达式前，必须先分情况讨论该因子是否为 0。"
  - tier: "warn"
    title: "单向蕴含链（平方、去根号）求解方程必须回代验根"
    detail: "方程两边平方只是单向推出（A = B ⇒ A<sup>2</sup> = B<sup>2</sup>，逆向不成立），如 (1/2)√(x+2) = 3x 平方后会产生增根 x = −2/9，必须代回原方程检验。"
practice:
  - id: "q1"
    prompt: "判断命题 (∀x, y ∈ ℝ) x < y ⇒ x<sup>2</sup> < y<sup>2</sup> 与 (∃x ∈ ℝ) x<sup>2</sup> + 2x − 3 = 0 的真假，并分别给出证明或反例。"
    hint: "全称命题优先试负数反例；存在命题只需构造一个满足方程的实数见证。"
    answer: "第一句为**假**：取反例 x = −3, y = 1，满足 −3 < 1，但 x<sup>2</sup> = 9 > 1 = y<sup>2</sup>（未限定 x, y ≥ 0）。第二句为**真**：取见证 x = 1，代入得 1<sup>2</sup> + 2·1 − 3 = 0。"
  - id: "q2"
    prompt: "用直接证明法证明：对任意整数 n ∈ ℤ，n<sup>3</sup> − n 能被 3 整除。"
    hint: "把 n<sup>3</sup> − n 因式分解为三个连续整数的乘积，再按除以 3 的余数分成 3k、3k+1、3k+2 三种情况。"
    answer: "分解得 n<sup>3</sup> − n = n(n − 1)(n + 1)。任意整数 n 必为 3k、3k + 1 或 3k + 2（k ∈ ℤ）之一：(1) 若 n = 3k，原式含因子 3k；(2) 若 n = 3k + 1，则 n − 1 = 3k；(3) 若 n = 3k + 2，则 n + 1 = 3(k + 1)。三种情况均含因子 3，故 3 ∣ (n<sup>3</sup> − n)。□"
  - id: "q3"
    prompt: "给定整数 a, b，下面这段论证试图证明“若 ab 为偶数，则 a 或 b 为偶数”。请判断它是否正确并说明逻辑原因：『假设 a 或 b 为偶数（不妨设 a = 2k），则 ab = (2k)b = 2(kb)，故 ab 为偶数。』"
    hint: "把命题写成符号 E<sub>ab</sub> ⇒ (E<sub>a</sub> ∨ E<sub>b</sub>)，对照论证的假设与结论。"
    answer: "**不正确（逆命题谬误）**。原命题是 E<sub>ab</sub> ⇒ (E<sub>a</sub> ∨ E<sub>b</sub>)，该论证实际证明的是逆命题 (E<sub>a</sub> ∨ E<sub>b</sub>) ⇒ E<sub>ab</sub>。正确做法应改用逆否命题（假设 a = 2k+1 且 b = 2m+1 均为奇数，推出 ab = 2(2km+k+m)+1 为奇数）或反证法。"
  - id: "q4"
    prompt: "用反证法证明 √3 不是有理数。"
    hint: "先说明“若 3 ∣ a<sup>2</sup> 则 3 ∣ a”（可通过逆否证明：a = 3k+1 或 3k+2 时 a<sup>2</sup> 均不被 3 整除），再与 √3 = a/b 的最简分数假设构造矛盾。"
    answer: "假设 √3 为有理数，写成最简分数 √3 = a/b（a, b ∈ ℤ, b ≠ 0, gcd(a, b) = 1）。平方得 a<sup>2</sup> = 3b<sup>2</sup>，故 3 ∣ a<sup>2</sup>。由逆否可知 3 ∣ a（若 a = 3k+1 则 a<sup>2</sup> = 3(3k<sup>2</sup>+2k)+1；若 a = 3k+2 则 a<sup>2</sup> = 3(3k<sup>2</sup>+4k+1)+1），于是设 a = 3d，代入得 3b<sup>2</sup> = 9d<sup>2</sup> ⇒ b<sup>2</sup> = 3d<sup>2</sup>，进而 3 ∣ b。a、b 同被 3 整除，与 gcd(a, b) = 1 矛盾，故 √3 为无理数。□"
  - id: "q5"
    prompt: "设 U 为全集，A, B ⊆ U。请用闭合循环蕴含链证明 (i) A ∩ B = A ⇔ (ii) A ⊆ B ⇔ (iii) A ∪ B = B。"
    hint: "依次证明 (i) ⇒ (ii)、(ii) ⇒ (iii)、(iii) ⇒ (i)，每一步均从任意元素 x 出发。"
    answer: "(i)⇒(ii)：设 A ∩ B = A。对任意 x ∈ A，由假设得 x ∈ A ∩ B，故 x ∈ B，即 A ⊆ B。(ii)⇒(iii)：设 A ⊆ B。B ⊆ A ∪ B 恒成立；对任意 x ∈ A ∪ B，若 x ∈ B 则成立，若 x ∈ A 则由 A ⊆ B 亦有 x ∈ B，故 A ∪ B ⊆ B，即 A ∪ B = B。(iii)⇒(i)：设 A ∪ B = B。A ∩ B ⊆ A 恒成立；对任意 x ∈ A，由 A ⊆ A ∪ B = B 得 x ∈ B，故 x ∈ A ∩ B，即 A ⊆ A ∩ B。□"
  - id: "q6"
    prompt: "指出下面方程求解过程在哪个逻辑环节必须额外校验，并求出在 [−2, ∞[ 上的真实解集：(1/2)√(x + 2) = 3x ⇒ (1/4)(x + 2) = 9x<sup>2</sup> ⇒ 36x<sup>2</sup> − x − 2 = 0 ⇒ x<sub>1</sub> = −2/9, x<sub>2</sub> = 1/4。"
    hint: "检查第一步平方操作是否为双向等价（⇔）还是仅单向蕴含（⇒）。"
    answer: "第一步两边平方只是**单向蕴含**（⇒），它丢失了原方程右边 3x ≥ 0 的隐含符号约束，因此 −2/9 与 1/4 只是“候选解”。代回检验：x<sub>1</sub> = −2/9 时左边 (1/2)√(16/9) > 0 而右边 3x = −2/3 < 0，舍去；x<sub>2</sub> = 1/4 时两边均为 3/4，成立。真实解集为 { 1/4 }。"
glossary:
  - en: "Predicate"
    zh: "谓词"
    note: "含自由变量的断言 P(x)，真假随变量取值而变化"
  - en: "Universal Quantifier (∀)"
    zh: "全称量词"
    note: "表示“对论域中任意 x 均成立”，证明须取任意元素"
  - en: "Existential Quantifier (∃)"
    zh: "存在量词"
    note: "表示“至少存在一个 x”，证明只需构造一个见证"
  - en: "Counterexample"
    zh: "反例"
    note: "使全称命题 ¬P(x₀) 成立的单个实例，足以推翻全称命题"
  - en: "Direct Proof"
    zh: "直接证明法"
    note: "从已知假设出发通过合法推理链直达结论（P ⇒ … ⇒ Q）"
  - en: "Contrapositive"
    zh: "逆否命题"
    note: "¬Q ⇒ ¬P，与原蕴含 P ⇒ Q 真值完全等价"
  - en: "Converse"
    zh: "逆命题"
    note: "Q ⇒ P，与原命题 P ⇒ Q 不等价，混用即逆命题谬误"
  - en: "Proof by Contradiction"
    zh: "反证法（归谬法）"
    note: "假设 ¬P 成立并导出矛盾 Q ∧ ¬Q（即 ¬P ⇒ F）"
  - en: "Proof by Cases"
    zh: "分情况讨论"
    note: "将论域划分为互斥且穷尽的子情形逐一证明"
  - en: "Uniqueness Proof"
    zh: "唯一性证明"
    note: "假设满足条件的元素有两个 x₁, x₂，继而推出 x₁ = x₂"
  - en: "Extraneous Solution"
    zh: "增根"
    note: "由单向蕴含变形（如两边平方）引入、不满足原方程的假解"
  - en: "Q.E.D. / □"
    zh: "证毕符号"
    note: "拉丁语 quod erat demonstrandum 的缩写或方框结束标记"
sources:
  - file: "Lecture3_Proving mathematical theorems.pdf"
    pages: "p.1-11"
    note: "量词、直接证明、逆否命题、循环等价链、√2 无理性与 2=1 谬误"
  - file: "04-exercise-solutions.pdf"
    pages: "p.3-4"
    note: "Exercise 3 含根号方程的单向蕴含与回代验根"
  - file: "05-exercise-solutions.pdf"
    pages: "p.2-3"
    note: "Exercise 3“ab 为偶则 a 或 b 为偶”的四种论证辨析"
---

## 1. 数学证明结构、公理与量词证明义务

数学定理的真伪不依赖权威或经验归纳，而依赖从**公理（Axioms）**、**定义（Definitions）**与已证定理出发的严密逻辑推导。要构造合法证明，首先要分清语句能否直接判真，以及不同**量词（Quantifiers）**对应的证明责任。

- **闭语句（Closed Statement）**：不含自由变量，真值唯一确定，例如 `0 < 1`（真）与 `2 = 1`（假）。
- **开语句与谓词（Predicate）**：含未定变量，真假取决于变量取值，记作 `P(x)`。例如 `x² + 2x − 4 = 0` 或 `dog(x)`。引入量词后，开语句才成为可判定真伪的命题。

| 命题目标 | 含义 | 证明（证真）义务 | 证伪（推翻）义务 |
|---|---|---|---|
| `(∀x ∈ D) P(x)` | 论域 D 中**所有**元素均满足 P | 引入**任意** `x ∈ D`，仅用 D 的公共性质推出 `P(x)` | 构造**至少 1 个反例** `x₀ ∈ D` 使 `¬P(x₀)` 成立 |
| `(∃x ∈ D) P(x)` | 论域 D 中**至少 1 个**元素满足 P | 给出**1 个具体见证** `x₀ ∈ D` 并验证 `P(x₀)` | 证明等价全称否定 `(∀x ∈ D) ¬P(x)` |

验证有限多特例永远不能证明全称命题。例如欧拉观察到表达式 `f(n) = n² + n + 41` 对 `n ∈ {0, 1, …, 39}` 全部生成素数（`41, 43, 47, …, 1601`），但只需一个反例 `f(40) = 40² + 40 + 41 = 40·41 + 41 = 41·41`（合数），就足以推翻 `(∀n ∈ ℕ) f(n) 为素数`。同理，哥德巴赫猜想“每个大于 2 的偶数都是两个素数之和”尽管已通过计算机验证到极高上界，在没有一般性演绎证明前仍只是猜想。

<figure class="diagram">
<svg viewBox="0 0 740 310" role="img" aria-label="数学定理证明策略决策流程图：按命题形式选择见证构造、反例、直接证明、逆否证明、反证法或循环蕴含链">
  <rect x="8" y="8" width="724" height="294" rx="10" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <rect x="245" y="22" width="250" height="40" rx="6" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="370" y="47" text-anchor="middle" font-size="14" font-weight="700" fill="var(--ink)">识别待证 / 待判命题的逻辑骨架</text>
  <line x1="370" y1="62" x2="370" y2="84" stroke="var(--line)" stroke-width="1.5"/>
  <line x1="95" y1="84" x2="645" y2="84" stroke="var(--line)" stroke-width="1.5"/>
  <line x1="95" y1="84" x2="95" y2="104" stroke="var(--line)" stroke-width="1.5"/>
  <line x1="278" y1="84" x2="278" y2="104" stroke="var(--line)" stroke-width="1.5"/>
  <line x1="462" y1="84" x2="462" y2="104" stroke="var(--line)" stroke-width="1.5"/>
  <line x1="645" y1="84" x2="645" y2="104" stroke="var(--line)" stroke-width="1.5"/>
  <rect x="20" y="104" width="150" height="46" rx="6" fill="var(--surface-alt)" stroke="var(--line)" stroke-width="1.2"/>
  <text x="95" y="124" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">存在 / 证伪全称</text>
  <text x="95" y="141" text-anchor="middle" font-size="11" fill="var(--muted)">∃x P(x) 或 推翻 ∀x P(x)</text>
  <rect x="203" y="104" width="150" height="46" rx="6" fill="var(--surface-alt)" stroke="var(--line)" stroke-width="1.2"/>
  <text x="278" y="124" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">条件蕴含 P ⇒ Q</text>
  <text x="278" y="141" text-anchor="middle" font-size="11" fill="var(--muted)">∀x (P(x) ⇒ Q(x))</text>
  <rect x="387" y="104" width="150" height="46" rx="6" fill="var(--surface-alt)" stroke="var(--line)" stroke-width="1.2"/>
  <text x="462" y="124" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">否定性 / 无穷性</text>
  <text x="462" y="141" text-anchor="middle" font-size="11" fill="var(--muted)">如“无理数”“无最大”</text>
  <rect x="570" y="104" width="150" height="46" rx="6" fill="var(--surface-alt)" stroke="var(--line)" stroke-width="1.2"/>
  <text x="645" y="124" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">等价命题 P ⇔ Q</text>
  <text x="645" y="141" text-anchor="middle" font-size="11" fill="var(--muted)">或 (i) ⇔ (ii) ⇔ (iii)</text>
  <line x1="95" y1="150" x2="95" y2="196" stroke="var(--accent)" stroke-width="1.5"/>
  <line x1="278" y1="150" x2="278" y2="174" stroke="var(--accent)" stroke-width="1.5"/>
  <line x1="218" y1="174" x2="338" y2="174" stroke="var(--accent)" stroke-width="1.5"/>
  <line x1="218" y1="174" x2="218" y2="196" stroke="var(--accent)" stroke-width="1.5"/>
  <line x1="338" y1="174" x2="338" y2="196" stroke="var(--accent)" stroke-width="1.5"/>
  <line x1="462" y1="150" x2="462" y2="196" stroke="var(--warn)" stroke-width="1.5"/>
  <line x1="645" y1="150" x2="645" y2="196" stroke="var(--accent)" stroke-width="1.5"/>
  <rect x="20" y="196" width="150" height="84" rx="6" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="95" y="218" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--accent)">构造见证 / 举反例</text>
  <text x="95" y="238" text-anchor="middle" font-size="11" fill="var(--ink)">给出 1 个 x₀ 并代入验证</text>
  <text x="95" y="256" text-anchor="middle" font-size="11" fill="var(--muted)">例：f(40)=41·41</text>
  <rect x="176" y="196" width="96" height="84" rx="6" fill="var(--surface-alt)" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="224" y="218" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">直接证明</text>
  <text x="224" y="238" text-anchor="middle" font-size="11" fill="var(--ink)">P ⇒ V₁ ⇒ Q</text>
  <text x="224" y="256" text-anchor="middle" font-size="10.5" fill="var(--muted)">代数展开/分情况</text>
  <rect x="282" y="196" width="106" height="84" rx="6" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="335" y="218" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">逆否证明</text>
  <text x="335" y="238" text-anchor="middle" font-size="11" fill="var(--ink)">¬Q ⇒ ¬P</text>
  <text x="335" y="256" text-anchor="middle" font-size="10.5" fill="var(--muted)">P 难拆而 ¬Q 易写</text>
  <rect x="398" y="196" width="132" height="84" rx="6" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.2"/>
  <text x="464" y="218" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--warn)">反证法（归谬）</text>
  <text x="464" y="238" text-anchor="middle" font-size="11" fill="var(--ink)">假设 ¬P ⇒ Q ∧ ¬Q</text>
  <text x="464" y="256" text-anchor="middle" font-size="10.5" fill="var(--muted)">例：√2 ∉ ℚ、素数无穷</text>
  <rect x="550" y="196" width="170" height="84" rx="6" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.2"/>
  <text x="635" y="218" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--accent)">双向拆分 / 循环链</text>
  <text x="635" y="238" text-anchor="middle" font-size="11" fill="var(--ink)">证 P⇒Q 与 Q⇒P</text>
  <text x="635" y="256" text-anchor="middle" font-size="10.5" fill="var(--muted)">或 (i)⇒(ii)⇒(iii)⇒(i)</text>
</svg>
<figcaption>图 1 · 按命题量词与结构选择最优证明策略（全部路线均等价还原为公理与定义演绎）</figcaption>
</figure>

## 2. 直接证明法（Direct Proof）与集合/整除范式

在蕴含命题 `(P₁ ∧ P₂ ∧ … ∧ Pₙ) ⇒ Q` 中，把合取假设简记为 `P`。**直接证明法**是从假设 `P` 出发，完全依赖已知定义与公理，构造一条合法的中间推理链：

`P ⇒ V₁,  V₁ ⇒ V₂,  …,  Vₘ ⇒ Q`

在整数与集合证明中，必须严格回归底层定义：

- **偶数与奇数定义**：`n ∈ ℤ` 为偶数当且仅当 `(∃k ∈ ℤ) n = 2k`；`n` 为奇数当且仅当 `(∃k ∈ ℤ) n = 2k + 1`。注意书写时**不同变量必须配不同字母**（如 `x = 2a, y = 2b`），绝不能写成 `x = 2k, y = 2k`，否则暗中强加了 `x = y` 的额外假设。
- **集合包含与相等定义**：证明 `A ⊆ B` 必须取任意 `x ∈ A` 推出 `x ∈ B`；证明 `A = B` 可证明互为子集（`A ⊆ B` 且 `B ⊆ A`），或直接写出元素级双向充要链 `x ∈ A ⇔ … ⇔ x ∈ B`。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 直接证明三类标准范式（奇偶性、整除分情况、集合相等）</div>

**1. 奇偶性直接证明**：证明 `(∀n ∈ ℤ) n 为奇数 ⇒ n² 为奇数`。

- **Proof**：任取奇数 `n ∈ ℤ`。由奇数定义，存在整数 `k ∈ ℤ` 使 `n = 2k + 1`。两侧平方得：
  `n² = (2k + 1)² = 4k² + 4k + 1 = 2(2k² + 2k) + 1`。
  因 `k ∈ ℤ`，整数对加法与乘法封闭，故 `m = 2k² + 2k ∈ ℤ`。因此 `n² = 2m + 1`，即 `n²` 为奇数。□

**2. 整除性与余数分情况**：证明 `(∀n ∈ ℤ) 3 ∣ (n³ − n)`。

- **Proof**：先作因式分解 `n³ − n = n(n² − 1) = (n − 1)n(n + 1)`。任取整数 `n ∈ ℤ`，按除以 `3` 的余数必属以下三种情况之一：
  - 若 `n = 3k`（`k ∈ ℤ`），原式 `= 3k(3k − 1)(3k + 1)`，显含因子 `3`；
  - 若 `n = 3k + 1`，则 `n − 1 = 3k`，原式 `= 3k(3k + 1)(3k + 2)`，显含因子 `3`；
  - 若 `n = 3k + 2`，则 `n + 1 = 3(k + 1)`，原式 `= (3k + 1)(3k + 2)·3(k + 1)`，显含因子 `3`。
  三种情形均能被 `3` 整除，命题成立。□

**3. 集合等式元素级直证**：证明 `A × (B ∩ C) = (A × B) ∩ (A × C)`。

- **Proof**：对任意有序对 `(a, b)`，逐层展开定义：
  `(a, b) ∈ A × (B ∩ C) ⇔ a ∈ A ∧ b ∈ (B ∩ C)` （笛卡尔积定义）
  `⇔ a ∈ A ∧ (b ∈ B ∧ b ∈ C)` （交集定义）
  `⇔ (a ∈ A ∧ b ∈ B) ∧ (a ∈ A ∧ b ∈ C)` （合取幂等与结合律）
  `⇔ (a, b) ∈ (A × B) ∧ (a, b) ∈ (A × C)` （笛卡尔积定义）
  `⇔ (a, b) ∈ (A × B) ∩ (A × C)`。□

</div>

## 3. 逆否证明法（Proof by Contrapositive）

由真值表可知，原蕴含 `P ⇒ Q` 与其**逆否命题（Contrapositive）** `¬Q ⇒ ¬P` 逻辑等价：

`(P ⇒ Q) ≡ (¬Q ⇒ ¬P)`

当假设 `P` 是一个“整体结论型”条件（例如 `n²` 为偶数、`ab` 为偶数、`x + y ≥ 10`），而结论 `Q` 的否定 `¬Q` 反而能拆成清晰的具体代数表达式时，直接证明往往卡在如何把 `n² = 2k` 开方而不离开整数域；此时转向逆否命题 `¬Q ⇒ ¬P`，难度会瞬间降维。

**核心辨析**：若原命题为 `P ⇒ Q`，其余三种变体与原命题的关系如下：

- **逆否命题 `¬Q ⇒ ¬P`**：与原命题**恒等价**，可替代原命题证明。
- **逆命题 `Q ⇒ P`**：与原命题**不等价**（例如 `P: x = 2`, `Q: x² = 4`）。
- **否命题 `¬P ⇒ ¬Q`**：与原命题**不等价**（它是逆命题的逆否命题）。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 逆否证明与闭合循环等价链</div>

**1. 证明 `(∀n ∈ ℤ) n² 为偶数 ⇒ n 为偶数`**：

- **难点**：直接设 `n² = 2k`，无法直接说明 `n = √(2k)` 为整数。
- **逆否改写**：原命题等价于 `¬(n 为偶数) ⇒ ¬(n² 为偶数)`，即“若 `n` 为奇数，则 `n²` 为奇数”。这正是第 2 节例题 1 已直接证毕的结论！结合正反两向，顺便得到充要结论：`(∀n ∈ ℤ) n² 为偶数 ⇔ n 为偶数` 与 `n² 为奇数 ⇔ n 为奇数`。□

**2. 证明 `(∀a, b ∈ ℤ) ab 为偶数 ⇒ a 为偶数或 b 为偶数`**：

- **逆否改写**：`¬(a 为偶 ∨ b 为偶) ⇒ ¬(ab 为偶)`。记 E<sub>a</sub> 为“a 为偶”、E<sub>b</sub> 为“b 为偶”，由德摩根律 ¬(E<sub>a</sub> ∨ E<sub>b</sub>) ≡ ¬E<sub>a</sub> ∧ ¬E<sub>b</sub>，即假设 **`a` 为奇数且 `b` 为奇数**，欲证 **`ab` 为奇数**。
- **Proof**：设 `a = 2k + 1`、`b = 2m + 1`（`k, m ∈ ℤ`），则：
  `ab = (2k + 1)(2m + 1) = 4km + 2k + 2m + 1 = 2(2km + k + m) + 1`。
  因 `2km + k + m ∈ ℤ`，故 `ab` 为奇数。逆否命题成立，原命题得证。□

**3. 闭合循环蕴含链**：设 `A, B ⊆ U`，证明 `(i) A ∩ B = A ⇔ (ii) A ⊆ B ⇔ (iii) A ∪ B = B`。

- **思路**：不必两两互证 6 次，只需按闭环 `(i) ⇒ (ii) ⇒ (iii) ⇒ (i)` 证 3 步：
  - **(i) ⇒ (ii)**：假设 `A ∩ B = A`。对任意 `x ∈ A`，有 `x ∈ A ∩ B`，从而 `x ∈ B`，故 `A ⊆ B`。
  - **(ii) ⇒ (iii)**：假设 `A ⊆ B`。`B ⊆ A ∪ B` 恒成立；另取 `x ∈ A ∪ B`，若 `x ∈ B` 则已成立，若 `x ∈ A` 则由 `A ⊆ B` 得 `x ∈ B`，故 `A ∪ B ⊆ B`，从而 `A ∪ B = B`。
  - **(iii) ⇒ (i)**：假设 `A ∪ B = B`。`A ∩ B ⊆ A` 恒成立；另取 `x ∈ A`，有 `x ∈ A ⊆ A ∪ B = B`，故 `x ∈ A ∩ B`，从而 `A ⊆ A ∩ B`，即 `A ∩ B = A`。□

</div>

## 4. 反证法（Proof by Contradiction）

**反证法**（又名归谬法，*reductio ad absurdum*）利用逻辑等价式 `(¬P ⇒ F) ≡ P`：

1. 假设待证命题 `P` 为假，即 `¬P` 为真；
2. 从 `¬P` 与已知公理出发进行合法演绎，推导出两个互相矛盾的断言 `Q` 与 `¬Q`（即推出永假 `F`）；
3. 由于逻辑系统内不允许 `Q ∧ ¬Q` 成立，说明假设 `¬P` 必错，因此 `P` 必为真。

反证法特别适合证明**“不存在性”**（如 `√2` 不能表示为分数）、**“无穷性”**（如不存在最大的素数）或目标结构本身没有明显方向感的问题。

<div class="worked-example" markdown="1">
<div class="example-label">例题 · √2 无理性与素数无穷性的标准反证法</div>

**1. 证明 `√2` 不是有理数（`√2 ∉ ℚ`）**：

- **Proof**：假设相反，即 `√2` 是有理数。则存在整数 `a, b ∈ ℤ`（`b ≠ 0`）使 `√2 = a / b`。把该分数约分至**最简形式**，即 `gcd(a, b) = 1`——特别地，**`a` 与 `b` 不可能同时为偶数**。
  两边平方得 `2 = a² / b²`，即 `a² = 2b²`。因为 `b ∈ ℤ`，所以 `a²` 是偶数；由第 3 节已证引理“若 `a²` 为偶则 `a` 为偶”，可知 `a` 必为偶数，设 `a = 2d`（`d ∈ ℤ`）。
  代回原式得 `2b² = (2d)² = 4d²`，消去 2 得 `b² = 2d²`。同理 `b²` 为偶，推出 `b` 也必为偶数。于是 `a` 与 `b` 同时为偶数，与“分数已约至最简（不可同为偶数）”矛盾。故假设不成立，`√2` 为无理数。□

**2. 证明素数有无穷多个（欧几里得定理）**：

- **Proof**：假设素数只有有限多个，记全部素数为 `p₁, p₂, …, pₖ`。构造新整数 `N = p₁ · p₂ · … · pₖ + 1`。显然 `N > 1`，由算术基本定理（每个大于 1 的整数至少有一个素因子），`N` 必有某个素因子 `q`。
  因为列表包含所有素数，`q` 必等于某个 `pᵢ`，从而 `q ∣ (p₁p₂⋯pₖ)`。但同时 `q ∣ N`，故 `q` 必须整除差值 `N − p₁p₂⋯pₖ = 1`。然而不存在能整除 `1` 的素数（`q ≥ 2`），矛盾！因此素数有无穷多个。□

</div>

<details class="deep-dive" markdown="1">
<summary>深水辨析：同为间接证明，何时优先选“逆否”而非“反证”？</summary>

虽然任何能用逆否证明的 `P ⇒ Q` 都可以强行改写成反证法（假设 `P ∧ ¬Q` 推出矛盾），但在数学写作中二者有明确优劣之分：

- **优先用逆否证明**：当命题本身就是 `P ⇒ Q` 时，逆否证明的起点是单一清晰的 `¬Q`，目标是明确的 `¬P`。例如证“`ab` 为偶 ⇒ `a` 或 `b` 为偶”，逆否只需把 `a = 2k+1, b = 2m+1` 相乘即直达 `ab` 为奇；而若用反证，还需引入额外变量 `ab = 2n` 并整理分数 `n = 2km + k + m + 1/2` 才能撞出矛盾，平添步骤。
- **必须用反证法**：当命题不是简单蕴含式（如 `√2 ∉ ℚ`、素数无穷），或者即使写出 `¬Q` 也看不到具体落脚点、必须同时借用 `P` 和 `¬Q` 才能碰撞出矛盾时，反证法能同时利用 `P` 与 `¬Q` 两条信息，威力更大。

</details>

## 5. 分情况讨论、唯一性证明与常见逻辑谬误

除上述三大主干范式外，离散数学与数论题还高频考查两类辅助技巧：

- **分情况讨论（Proof by Cases）**：把前提条件拆为若干个**互斥且穷尽（Exhaustive）**的子情形 `P ≡ C₁ ∨ C₂ ∨ … ∨ Cₘ`，再分别证明 `Cᵢ ⇒ Q`（如第 2 节按 `n = 3k, 3k+1, 3k+2` 覆盖全部整数）。若漏掉任何一种边界情形（如忘记 `n = 0` 或负数），整段证明即告失效。
- **唯一性证明（Uniqueness Proof）**：欲证“存在**唯一**的 `x` 满足 `P(x)`”，必须完成两步：① **存在性**（构造出 `x₀` 使 `P(x₀)` 成立）；② **唯一性**（假设 `x₁, x₂` 均满足 `P`，推出 `x₁ = x₂`；或用反证假设 `x₁ ≠ x₂` 导出矛盾）。

下面汇总考试与作业中极易隐蔽扣分的**四类伪证明（Nonproofs）**：

| 谬误类型 | 典型错误操作 | 失效根源 | 正确修复方式 |
|---|---|---|---|
| **隐含除以零** | 由 `a = b` 推得 `2(a² − ab) = a² − ab`，两侧同除 `(a² − ab)` 得 `2 = 1` | `a = b` 直接导致除数 `a² − ab = 0`，除法无定义 | 消去含字母公因式前，先分 `因子 = 0` 与 `因子 ≠ 0` 两类讨论 |
| **逆命题谬误** | 要证 `P ⇒ Q`，却从 `Q` 出发推出了 `P` | `(Q ⇒ P) ≠ (P ⇒ Q)`，如“若 `a` 或 `b` 偶则 `ab` 偶”不能反推原命题 | 改用直接法或逆否 `¬Q ⇒ ¬P` |
| **特例代替全称** | 验证 `n = 0, 1, 2` 成立就宣称 `(∀n ∈ ℕ)` 成立 | 有限个例子无法覆盖无穷论域 | 引入任意符号 `n`，只利用一般定义推理 |
| **单向变形产生增根** | 解 `(1/2)√(x + 2) = 3x` 时直接两边平方得 `x₁ = −2/9, x₂ = 1/4` 即作答 | `A = B ⇒ A² = B²` 仅单向成立，隐含前提 `3x ≥ 0` 在平方后丢失 | 列出候选解后逐一**代回原方程**检验符号与定义域，舍去 `x₁ = −2/9` |

<details class="deep-dive" markdown="1">
<summary>深水辨析：为什么“堆叠蕴含（⇒）”解方程必须验根，而等价链（⇔）不用？</summary>

在方程求解 `E(x)` 时，若写出的每一步推导 `E(x) ⇒ E₁(x) ⇒ E₂(x) ⇒ x ∈ {−2/9, 1/4}` 只是**单向蕴含**，它严格证明的是：*“凡是原方程的解，必定落在这个候选集合里”*（即真解集 `S ⊆ {−2/9, 1/4}`）。由于单向推理允许集合变大，可能混入不满足原式限制（如 `√(x+2) ≥ 0` 要求右侧 `3x ≥ 0`）的假解。

若希望不回代就直接下结论，则每一步变形都必须标明并验证为**双向充要等价（⇔）**：例如 `(1/2)√(x+2) = 3x ⇔ [ (1/4)(x+2) = 9x² ∧ 3x ≥ 0 ]`。在未显式保留符号约束的情况下，最稳妥的工程习惯是：用 `⇒` 求出全部候选根，最后显式写一段“**回代检验（Check）**”确认 `x = −2/9` 使右侧为负而舍去、`x = 1/4` 两端同为 `3/4` 成立，最后用 `□` 或 `Q.E.D.` 收尾。

</details>
