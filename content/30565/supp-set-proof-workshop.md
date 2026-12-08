---
id: "30565/supp-set-proof-workshop"
course_id: "30565"
slug: "supp-set-proof-workshop"
chapter: "补充专题与习题训练"
order: 18
archetype: "stem"
quality: "handcrafted"
title: "补充专题 · 集合证明工作坊：从定义到完整论证"
subtitle: "Set Proof Workshop: Definitions, Cases and Double Inclusion"
tldr: "以元素视角为核心，系统训练集合论证的假设表、目标树、分类讨论、双向包含与双条件嵌套写作。"
prerequisites:
  - "第 1–2 讲中的集合运算（∪、∩、∖、∆）、幂集 P(B) 与外延性概念"
  - "第 3–4 讲中的逻辑联结词、量词与基本证明格式"
outcomes:
  - "能将子集、并、交、差、对称差与幂集断言精准翻译为元素层面的假设或待证目标"
  - "能严格区分“已知条件如何使用”与“待证目标如何展开”两套方向不同的操作规则"
  - "能运用“假设表 + 目标树”结构组织多分支分类讨论，不遗漏也不强加互斥假设"
  - "能规范拆分集合相等（双向包含）与双条件命题（正向/反向独立假设隔离）"
  - "能诊断并修复混用 ∈/⊆、从或条件擅挑分支、画图代证与循环论证等常见失误"
exam_points:
  - tier: "must"
    title: "元素视角铁律：集合由元素唯一决定，证包含必先引入任意元素 x"
    detail: "写“任取 x ∈ S”时只能使用 x ∈ S 这一公共前提，不可挑选特定或最小元素；若 S = ∅，空真使 S ⊆ T 自动成立，绝不需要假设 S 非空。"
  - tier: "must"
    title: "“作为已知条件”与“作为待证目标”两套展开规则不可反向混用"
    detail: "已知 x ∈ S ∪ T 必须分两支讨论（不可擅自认定 x ∈ S）；目标为 x ∈ S ∩ T 必须同时完成两半。使用假设 B ⊆ D 时直接作用于已引入的同一个元素 x。"
  - tier: "must"
    title: "双向包含（S = T）与双条件（P ↔ Q）的多层嵌套必须隔离局部假设"
    detail: "如证明 A ∩ B = A ↔ A ∈ P(B)，正向假设 A ∩ B = A 推 A ⊆ B；反向必须清空正向假设，重新设 A ⊆ B 并完成 A ∩ B ⊆ A 与 A ⊆ A ∩ B 共三个包含论证。"
  - tier: "must"
    title: "幂集桥梁规则：A ∈ P(B) 在逻辑上完全等价于 A ⊆ B"
    detail: "检查对象类型避免层级错位：若 x 是原子元素则写 x ∈ B 而非 x ⊆ B；P(B) 的成员是子集，故 ∅ ∈ P(B) 恒真，且有限集 |P(S)| = 2ⁿ。"
  - tier: "warn"
    title: "分类讨论不需要人为附加“互斥前提”如 B ∩ C = ∅"
    detail: "已知 x ∈ B ∪ C 按 x ∈ B 与 x ∈ C 分两支讨论时，即使两支存在重叠（x 同时属于 B 和 C），只要两支均各自覆盖全部可能且都推出目标，论证就完全有效。"
  - tier: "warn"
    title: "Venn 图不能作为证明，且“∀ 推出 ∃”不能替代具体见证构造"
    detail: "Venn 图只负责直观排查，图上漏画空集或不相交区域往往隐藏反例；证存在性必须给出明确对象，证“不成立”必须列出全部集合元素并指明违例元素。"
practice:
  - id: "q1"
    prompt: "已知 A ⊆ B 且 B ⊆ C，用逐元素追踪法（Element Chasing）严格证明 A ⊆ C。"
    hint: "从“任取任意元素 x ∈ A”出发，对同一个 x 依次套用假设 A ⊆ B 与 B ⊆ C 的定义，并以任意性收束。"
    answer: "假设 A ⊆ B 且 B ⊆ C。为证 A ⊆ C，任取元素 x ∈ A。由 A ⊆ B 的定义得 x ∈ B；再由 B ⊆ C 的定义对同一元素 x 推出 x ∈ C。因为 x 是 A 中任意元素，故 A ⊆ C。（注意不能只写“包含关系具有传递性”，且 A = ∅ 时空真成立无需特判。）□"
  - id: "q2"
    prompt: "证明交集的单调性：若 A ⊆ B，则对任意集合 C 都有 A ∩ C ⊆ B ∩ C。"
    hint: "任取 x ∈ A ∩ C 拆解出 x ∈ A ∧ x ∈ C，只对第一项应用已知条件 A ⊆ B，保留第二项再合并。"
    answer: "假设 A ⊆ B。任取 x ∈ A ∩ C，由交集定义得 x ∈ A 且 x ∈ C。由假设 A ⊆ B 与 x ∈ A 推出 x ∈ B；同时保留 x ∈ C，故 x ∈ B ∧ x ∈ C，即 x ∈ B ∩ C。因 x 任意，得 A ∩ C ⊆ B ∩ C。□"
  - id: "q3"
    prompt: "设 B = {1, 2}，写出 P(B) 并逐一判断真假与理由：∅ ∈ P(B)、{1} ∈ P(B)、1 ∈ P(B)、{{1}} ⊆ P(B)。"
    hint: "利用 A ∈ P(B) ⇔ A ⊆ B 转换前几项；对 {{1}} ⊆ P(B) 检查其唯一成员 {1} 是否在 P(B) 中。"
    answer: "P(B) = {∅, {1}, {2}, {1, 2}}。逐项判断：(1) **∅ ∈ P(B) 为真**（因 ∅ ⊆ B 恒成立）；(2) **{1} ∈ P(B) 为真**（因 {1} ⊆ B）；(3) **1 ∈ P(B) 为假**（数字 1 不是集合，也不是 B 的子集）；(4) **{{1}} ⊆ P(B) 为真**（检查 {{1}} 的唯一元素 {1}，确实满足 {1} ∈ P(B)）。"
  - id: "q4"
    prompt: "证明双条件命题：对任意集合 A, B，有 A ∖ B = A 当且仅当 A ∩ B = ∅。"
    hint: "拆成正向（设 A ∖ B = A 用反证推 A ∩ B = ∅）与反向（设 A ∩ B = ∅ 用双向包含推 A ∖ B = A）两个隔离方向。"
    answer: "**正向（⇒）**：假设 A ∖ B = A。反设 A ∩ B ≠ ∅，则存在 x ∈ A ∩ B，即 x ∈ A 且 x ∈ B。由 A = A ∖ B 得 x ∈ A ∖ B，故 x ∉ B，矛盾！因此 A ∩ B = ∅。**反向（⇐）**：假设 A ∩ B = ∅。一方面 A ∖ B ⊆ A 按差集定义恒成立；另一方面任取 x ∈ A，因 A ∩ B = ∅ 不可能有 x ∈ B（否则 x ∈ A ∩ B），故 x ∉ B，从而 x ∈ A ∖ B，得 A ⊆ A ∖ B。双向包含合起来 A ∖ B = A。□"
  - id: "q5"
    prompt: "审查并修复以下错误论证：“取 x ∈ A ∪ B，则 x ∈ A，所以 A ∪ B ⊆ A。”指出逻辑漏洞、给出反例并补充使其成立的充要条件。"
    hint: "并集给出的是“或”而非“且”；反例可让 B 拥有一个不属于 A 的元素。"
    answer: "**漏洞**：x ∈ A ∪ B 只保证 x ∈ A **或** x ∈ B，不能擅自钦定 x ∈ A。**反例**：取 A = ∅，B = {1}，则 A ∪ B = {1} ⊄ ∅ = A（元素 1 在左侧却不在右侧）。**修复**：若增加前提 **B ⊆ A**，则分情况讨论：x ∈ A 直接成立，x ∈ B 由 B ⊆ A 亦可推出 x ∈ A，结论方才成立。"
  - id: "q6"
    prompt: "判断命题“对任意集合 A, B, C，总有 A ∩ (B ∪ C) ⊆ B”是否成立；若成立给出证明，若不成立给出完整反例。"
    hint: "当元素属于 A 与 C 的交集却不属于 B 时，是否依然落在左侧 A ∩ (B ∪ C) 内？"
    answer: "**不成立**。**反例**：取 A = {1}，B = ∅，C = {1}。此时 B ∪ C = {1}，左侧 A ∩ (B ∪ C) = {1} ∩ {1} = {1}，而右侧 B = ∅。元素 1 属于左侧却不属于右侧，即 {1} ⊄ ∅，推翻原全称命题。"
glossary:
  - en: "element chasing"
    zh: "逐元素追踪法"
    note: "引入代表元素 x 并跟踪其在集合表达式之间的归属推导"
  - en: "axiom of extensionality"
    zh: "外延公理"
    note: "集合完全且仅由其成员决定，拥有相同元素的两个集合必定相等"
  - en: "arbitrary element"
    zh: "任意元素"
    note: "只携带所属集合公共前提、不施加任何额外特例限制的符号变量"
  - en: "assumption vs. goal"
    zh: "假设规则与目标规则"
    note: "拆解已知条件可提取信息，拆解待证目标指明必须完成的子任务"
  - en: "proof by cases"
    zh: "分类证明"
    note: "将“或”条件拆为穷尽所有可能的分支，每一支均须独立抵达同一目标"
  - en: "double inclusion"
    zh: "双向包含"
    note: "通过分别证明 S ⊆ T 与 T ⊆ S 来确立集合相等 S = T"
  - en: "biconditional proof"
    zh: "双条件证明"
    note: "对 P ↔ Q 分别证明 (⇒) 与 (←) 两个独立方向并隔离局部假设"
  - en: "vacuous truth"
    zh: "空集真（空真）"
    note: "因空集无反例存在，∀x ∈ ∅ P(x) 自动为真，故无需假设集合非空"
  - en: "type checking"
    zh: "类型检查"
    note: "在草稿旁标注变量是元素、集合还是幂集成员，防止 ∈ 与 ⊆ 混写"
sources:
  - file: "070 Guide to Set Theory Proofs.pdf"
    pages: "p.1–p.10"
    note: "元素视角原则、假设与目标规则对照、分类证明、双向包含、幂集定义与双条件嵌套例题"
  - file: "01-lesson.pdf"
    pages: "p.26–p47"
    note: "集合包含证明两步法、空集逻辑与集合恒等式规范"
  - file: "02-lesson.pdf"
    pages: "p.10–p17"
    note: "集合族与幂集 P(S) 计数映射"
---

## 1. 元素决定集合（外延性公理）与两套操作规则

在集合证明工作坊中，贯穿始终的**原子公理（外延性公理）**只有一句话：**集合完全由其中的元素决定（All sets are made of elements, and they're completely defined by their elements）**。集合没有隐藏的“内在属性”；任何集合关系都必须翻译成**单个元素的归属关系**才能推进。

因此，证明 `S ⊆ T` 时虽然题面没有出现 `x`，我们必须在第一行主动引入代表元素：*“任取任意元素 `x ∈ S`（Let x ∈ S be arbitrary）”*。注意两点铁律：

- **不可偷偷挑特殊元素**：例如不能取“集合 `S` 中最小的元素”，它既可能无定义，也不能代表全体成员；
- **不需要假定 `S` 非空**：如果 `S = ∅`，不存在任何反例 `x ∈ ∅` 能破坏结论，**空真（Vacuous Truth）**直接保证 `∅ ⊆ T` 成立。

最容易卡壳的原因，是混淆**“已知条件能拆出什么”**和**“待证目标需要凑出什么”**：

| 集合形式 | **作为已知条件**（拆出供推理使用） | **作为待证目标**（必须完成的证明任务） |
|---|---|---|
| `S ⊆ T` | 若已有 `x ∈ S`，**直接推出** `x ∈ T`（不新设变量） | 写“任取任意 `x ∈ S`”，进而证明 `x ∈ T` |
| `x ∈ S ∪ T` | 得到 `x ∈ S` **或** `x ∈ T`，**必须分类讨论** | 只需证明 `x ∈ S` 或 `x ∈ T` 中**至少其一** |
| `x ∈ S ∩ T` | **同时获得** `x ∈ S` 与 `x ∈ T` 两条信息 | 必须**分别证明** `x ∈ S` 和 `x ∈ T` 两项 |
| `x ∈ S ∖ T` | 获得 `x ∈ S` 且 `x ∉ T` | 既要证 `x ∈ S`，又要排除 `x ∈ T` |
| `x ∈ S ∆ T` | `x` 恰好属于 `S`、`T` 其中之一 | 证“属于其一且不属于另一” |
| `S = T` | 两集合成员资格可双向互换 | 完成**双向包含**：`S ⊆ T` 与 `T ⊆ S` |
| `A ∈ P(B)` | 按幂集定义立即得到 `A ⊆ B` | 转而证明 `A ⊆ B`（即任取 `x ∈ A` 证 `x ∈ B`） |

## 2. “假设表 + 目标树”双向推进与分类讨论

面对复合已知条件（例如 `A ⊆ B ∪ C, B ⊆ D, C ⊆ E`，欲证 `A ⊆ D ∪ E`），专业做法是在草稿纸上画一张**双向推进图**：左边从假设**向前拆解**，右边把目标**向后退步**，直到两股箭头在中间接通。

<figure class="diagram">
<svg viewBox="0 0 660 260" role="img" aria-label="集合证明的假设表向前推导与目标树向后拆解汇合示意图">
  <rect x="8" y="8" width="644" height="244" rx="10" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <rect x="20" y="20" width="620" height="220" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)" stroke-width="1"/>
  <defs>
    <marker id="ws-arrow" markerWidth="7" markerHeight="7" refX="8" refY="3.5" orient="auto">
      <path d="M0,0 L7,3.5 L0,7 Z" fill="var(--accent)"/>
    </marker>
    <marker id="ws-warn" markerWidth="7" markerHeight="7" refX="8" refY="3.5" orient="auto">
      <path d="M0,0 L7,3.5 L0,7 Z" fill="var(--warn)"/>
    </marker>
  </defs>
  <text x="170" y="44" text-anchor="middle" font-size="14" font-weight="700" fill="var(--accent)">前向推进（利用已知假设）</text>
  <text x="490" y="44" text-anchor="middle" font-size="14" font-weight="700" fill="var(--warn)">后向拆解（拆解待证目标）</text>
  <line x1="330" y1="28" x2="330" y2="232" stroke="var(--line-strong)" stroke-dasharray="4 4"/>
  <rect x="36" y="60" width="264" height="36" rx="6" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="168" y="83" text-anchor="middle" font-size="13.5" fill="var(--ink)">设 A ⊆ B∪C, B ⊆ D, C ⊆ E；任取 x ∈ A</text>
  <line x1="168" y1="96" x2="168" y2="118" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#ws-arrow)"/>
  <rect x="36" y="122" width="264" height="34" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="168" y="144" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--accent)">得 x ∈ B ∪ C ⇒ 分支：x ∈ B 或 x ∈ C</text>
  <line x1="100" y1="156" x2="100" y2="178" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#ws-arrow)"/>
  <line x1="236" y1="156" x2="236" y2="178" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#ws-arrow)"/>
  <rect x="36" y="182" width="124" height="38" rx="6" fill="var(--surface)" stroke="var(--accent)"/>
  <text x="98" y="206" text-anchor="middle" font-size="13" fill="var(--ink)">由 B⊆D 得 x ∈ D</text>
  <rect x="176" y="182" width="124" height="38" rx="6" fill="var(--surface)" stroke="var(--accent)"/>
  <text x="238" y="206" text-anchor="middle" font-size="13" fill="var(--ink)">由 C⊆E 得 x ∈ E</text>
  <rect x="360" y="60" width="264" height="36" rx="6" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="492" y="83" text-anchor="middle" font-size="13.5" fill="var(--ink)">总目标：A ⊆ D ∪ E</text>
  <line x1="492" y1="96" x2="492" y2="118" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#ws-warn)"/>
  <rect x="360" y="122" width="264" height="34" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="492" y="144" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--warn)">子目标：对任意 x ∈ A 证 x ∈ D ∪ E</text>
  <line x1="492" y1="156" x2="492" y2="178" stroke="var(--warn)" stroke-width="1.8" marker-end="url(#ws-warn)"/>
  <rect x="360" y="182" width="264" height="38" rx="6" fill="var(--surface)" stroke="var(--warn)"/>
  <text x="492" y="206" text-anchor="middle" font-size="13" fill="var(--ink)">只需在每支中证明 x ∈ D 或 x ∈ E（汇合!）</text>
</svg>
<figcaption>图 1 · 假设表向前拆出分支条件，目标树向后还原原子成员目标，两者在中间汇合即成完整证明</figcaption>
</figure>

**分类讨论的关键提醒**：由 `x ∈ B ∪ C` 引出的两支 `x ∈ B` 与 `x ∈ C` **不要求互斥**！即使元素 `x` 同时属于 `B` 和 `C`，只要覆盖了全部可能且每一支都能独立推出 `x ∈ D ∪ E`，论证就完全严密——绝不要自己捏造 `B ∩ C = ∅`。另外，在已有 `x ∈ B` 且已知 `B ⊆ D` 时，直接把 `B ⊆ D` 用在**同一个 `x`** 上得出 `x ∈ D`，不要再另起炉灶取新变量 `y ∈ B`。

## 3. 集合相等、双条件嵌套与幂集类型检查

集合等式 `S = T` 与逻辑双条件 `P ↔ Q` 属于不同逻辑层级，嵌套出现时必须逐层拆解并严格**隔离局部假设**：

- **外层双条件 `P ↔ Q`**：拆成 `(→)` 假设 `P` 推 `Q` 与 `(←)` 假设 `Q` 推 `P`。在证明 `(←)` 时，**绝不能把 `(→)` 方向临时假设的 `P` 带进来**；
- **内层集合相等 `S = T`**：拆成 `S ⊆ T` 与 `T ⊆ S` 两个双向包含子目标；
- **类型标注检查**：写证明前在草稿边写明：`x` 是原子元素，`A, B` 是集合，`P(B)` 是集合族。一旦笔下写出 `x ⊆ B` 或 `A ∈ B`，立刻停下来检查层级是否写反！

<details class="deep-dive" markdown="1">
<summary>深水推导：双条件嵌套证明 A ⊆ B ↔ A ∩ B = A 与 A ⊆ B ↔ A ∪ B = B</summary>

**命题一：`A ⊆ B ↔ A ∩ B = A`**（共需完成 `3` 个包含子目标，两个方向局部假设完全隔离）：

1. **正向（`⇒`）**：假设 **`A ⊆ B`**，欲证 `A ∩ B = A`。
   - `A ∩ B ⊆ A`：任取 `x ∈ A ∩ B`，由交集定义即得 `x ∈ A`；
   - `A ⊆ A ∩ B`：任取 `x ∈ A`，由本方向假设 `A ⊆ B` 得 `x ∈ B`，合起来即 `x ∈ A ∩ B`。
2. **反向（`⇐`）**：清空上方假设，重新假设 **`A ∩ B = A`**，欲证 `A ⊆ B`。
   - 任取 `x ∈ A`，由本方向等式假设得 `x ∈ A ∩ B`，再由交集定义得 `x ∈ B`。□

**命题二：`A ⊆ B ↔ A ∪ B = B`**：

1. **正向（`⇒`）**：假设 **`A ⊆ B`**。一方面 `B ⊆ A ∪ B` 恒成立；另一方面任取 `x ∈ A ∪ B`，若 `x ∈ A` 则由 `A ⊆ B` 得 `x ∈ B`，若 `x ∈ B` 则直接成立，故 `A ∪ B ⊆ B`，合并得 `A ∪ B = B`。
2. **反向（`⇐`）**：重新假设 **`A ∪ B = B`**。任取 `x ∈ A`，则 `x ∈ A ∪ B = B`，故 `x ∈ B`，即 `A ⊆ B`。（当 `A = ∅` 时两式仍恒成立，无需特判。）□

</details>

<details class="deep-dive" markdown="1">
<summary>深水推导：从集合元素视角到组合计数双射 |P(S)| = 2ⁿ</summary>

外延性原则同样是组合计数的底层支柱。设有限集 `|S| = n`（`S = {x₁, …, xₙ}`），欲证 `|P(S)| = 2ⁿ`：

1. **构造映射**：给每个子集 `A ⊆ S` 匹配一个长度 `n` 的 `0/1` 位串，第 `i` 位为 `1` 当且仅当 `xᵢ ∈ A`；
2. **证明双射**：由外延性“元素完全决定集合”，两个不同子集必至少有一个元素归属不同，从而位串不同（单射）；反之任意 `0/1` 位串 `{ xᵢ : 第 i 位为 1 }` 唯一决定一个子集（满射）；
3. **计数收束**：长度为 `n` 的 `0/1` 串共 `2ⁿ` 个，故 `|P(S)| = 2ⁿ`。

这一“双射 + 排除非法子集”套路在组合计数中极其通用：例如从 `5` 人小组选至少 `1` 人的委员会，等价于所有非空子集个数 `2⁵ − 1 = 31`（其中 `−1` 正是排除了空集 `∅` 这唯一不合法方案）。

</details>

## 4. 英文学术证明句型与“伪证明”校正清单

在 LUT 英文试卷中规范表达逐元素论证，可直接使用以下标准句式模板：

> *Let `x ∈ A` be arbitrary. By definition of union, `x ∈ B` or `x ∈ C`. We proceed by cases. In either case, `x ∈ D ∪ E`. Since `x` was arbitrary, `A ⊆ D ∪ E`. To prove equality, we prove both inclusions: (⊆) … (⊇) … To prove the biconditional, we prove both directions: (→) … (←) … Hence the claim holds. □*

交卷前用下面五条准则排查常见的“伪证明（Nonproofs）”：

- **画图代替证明**：Venn 图仅作直觉辅助，未画出的重叠或空集区域常藏反例，正式解答必须改写为任意元素逻辑链。
- **循环引用待证定理**：题目要求证明 `A ⊆ B ⇒ A ∩ B = A` 时，不能用“由已知吸收律得……”直接跳过双向包含。
- **从或条件擅选分支**：看到 `x ∈ S ∪ T` 就写“不妨取 `x ∈ S`”会直接丢分；必须列出全部情况并逐一推进。
- **层级符号错位**：写成 `A ⊆ B ⇒ A ∈ B` 属于类型错误；`A ⊆ B` 对应的是 `A ∈ P(B)`，而不是 `A ∈ B`。
- **把待证目标偷放进假设**：反证法之外，起始行只能假设蕴含前件的条件，绝不能“任取 `x` 并设它已满足结论”。

## 5. 工作坊例题精练与可迁移证明清单

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 集合指南核心两连练：并集子集链与等式-幂集嵌套双条件</div>

**1. 已知 `A ⊆ B ∪ C`、`B ⊆ D`、`C ⊆ E`，证明 `A ⊆ D ∪ E`（Guide 例 1）**：

- **证明**：任取任意元素 `x ∈ A`。由 `A ⊆ B ∪ C` 得 `x ∈ B ∪ C`，即 `x ∈ B` 或 `x ∈ C`。分情况：
  - **情况 1**：若 `x ∈ B`，由 `B ⊆ D` 得 `x ∈ D`，从而 `x ∈ D ∪ E`；
  - **情况 2**：若 `x ∈ C`，由 `C ⊆ E` 得 `x ∈ E`，从而 `x ∈ D ∪ E`。
  两种情况均得出 `x ∈ D ∪ E`。因 `x` 任意，故 `A ⊆ D ∪ E`。□

**2. 证明 `A ∩ B = A` 当且仅当 `A ∈ P(B)`（Guide 例 2）**：

- **正向（`⇒`）**：假设 `A ∩ B = A`。任取 `x ∈ A`，由等式得 `x ∈ A ∩ B`，按交集定义得 `x ∈ B`。因 `x` 任意，故 `A ⊆ B`，由幂集定义即得 `A ∈ P(B)`。
- **反向（`⇐`）**：重新假设 `A ∈ P(B)`，由幂集定义得 `A ⊆ B`。现证 `A ∩ B = A`：
  - **`A ∩ B ⊆ A`**：任取 `x ∈ A ∩ B`，由交集定义直接有 `x ∈ A`；
  - **`A ⊆ A ∩ B`**：任取 `y ∈ A`，由本方向前提 `A ⊆ B` 得 `y ∈ B`，故 `y ∈ A ∩ B`。
  双向包含完成，得 `A ∩ B = A`。两方向合并证毕。□

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 · 吸收律 A ∪ (A ∩ B) = A 与分配律双向包含示范</div>

**1. 证明吸收律 `A ∪ (A ∩ B) = A`**：

- **`(⊆)`**：任取 `x ∈ A ∪ (A ∩ B)`，则 `x ∈ A` 或 `x ∈ A ∩ B`。若 `x ∈ A` 则已成立；若 `x ∈ A ∩ B`，由交集定义得 `x ∈ A` 且 `x ∈ B`，同样有 `x ∈ A`。故 `A ∪ (A ∩ B) ⊆ A`。
- **`(⊇)`**：任取 `x ∈ A`，由并集定义立即有 `x ∈ A ∪ (A ∩ B)`，故 `A ⊆ A ∪ (A ∩ B)`。双向包含合起来得 `A ∪ (A ∩ B) = A`。□

**2. 证明分配律 `A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C)`**：

- **`(⊆)`**：任取 `x ∈ A ∩ (B ∪ C)`，得 `x ∈ A` 且（`x ∈ B` 或 `x ∈ C`）。若 `x ∈ B` 则 `x ∈ A ∩ B`；若 `x ∈ C` 则 `x ∈ A ∩ C`。两支均有 `x ∈ (A ∩ B) ∪ (A ∩ C)`。
- **`(⊇)`**：任取 `y ∈ (A ∩ B) ∪ (A ∩ C)`。若 `y ∈ A ∩ B` 则 `y ∈ A` 且 `y ∈ B ⊆ B ∪ C`；若 `y ∈ A ∩ C` 则 `y ∈ A` 且 `y ∈ C ⊆ B ∪ C`。两支均有 `y ∈ A ∩ (B ∪ C)`。□

</div>

### 可迁移的集合证明八步检查清单

1. **定骨架**：圈出结论最外层符号（`⊆`、`=`、`↔` 或 `∈ P(B)`），决定几层拆分。
2. **列假设**：单列全局条件；每切入一个方向（`⇒` 或 `⇐`）就隔离并刷新局部假设。
3. **引元素**：证子集必以“任取来源任意元素 `x`”开头，全链条保持追踪同一变量。
4. **译连接词**：将并、交、差、补逐步还原为“或”“且”“非”，遇“或”必分情况讨论。
5. **用子集**：用已知 `B ⊆ D` 时直接把已有 `x ∈ B` 推向 `x ∈ D`，不再重复引入新变量。
6. **关分支**：确保所有情况、双向包含两个方向与双条件两个方向全部闭合。
7. **查类型与空集**：复核 `∈` 与 `⊆` 的对象层级、全集声明以及空集是否需特判。
8. **写收束**：显式写明“因 `x` 任意故包含成立”或“由双向包含故两集合相等”。□
