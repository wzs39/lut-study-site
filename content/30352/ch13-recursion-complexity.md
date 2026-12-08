---
id: 30352/ch13-recursion-complexity
course_id: "30352"
slug: ch13-recursion-complexity
chapter: 第 13 章 递归、复杂度与排序
order: 15
archetype: stem
quality: handcrafted
title: 第 13 章（上）· 递归算法、调用栈与时间复杂度分析
subtitle: Recursion, Call Stack Trace, Time Complexity Growth Rates & Linear Recurrences
tldr: 掌握递归两大铁律、阶乘与字符串反转调用栈、T(n) 增长率量级及迭代代换求解线性递归。
prerequisites:
  - 函数定义、参数传递与局部作用域（Chapter 5）
  - 循环结构与列表/字符串索引切片（Chapter 2 / Chapter 4 / Chapter 6）
outcomes:
  - 准确识别任何递归函数中的基准情形（Base Case）与向基准收敛的递归步（Recursive Case）
  - 完整推演 factorial(n) 与 reverse_string(s) 在 Python 调用栈上的压栈与回溯计算过程
  - 区分输入规模 n、实测秒数与渐近增长率（n、n lg n、n²、n³），解释嵌套循环的平方级性能悬崖
  - 运用迭代代换法（Iterative Substitution）将线性递推式 T(n) = T(n - 1) + d 求解为显式复杂度表达式
exam_points:
  - tier: must
    title: 递归必具的两大铁律（Base Case 与收敛性）
    detail: 每个合法递归函数必须包含：① 至少一个不触发递归调用的基准情形（如 factorial 的 n == 0 返回 1，或 reverse_string 的 len(s) <= 1 返回 s）；② 每次递归调用必须把输入规模严格推向基准情形（如 n - 1 或 s[1:]），否则会无限压栈直至触发 RecursionError。
  - tier: must
    title: 阶乘与字符串反转的调用栈回溯顺序
    detail: 递归执行分为“向下展开（压栈）”与“向上返回（出栈求值）”两阶段。例如 reverse_string("LUT") 先逐层剥离首字符压栈，直到命中 len("T") <= 1 返回 "T"，再自底向上执行 "T" + "U" + "L" 完成拼接。
  - tier: must
    title: 嵌套循环与 T(n) = c·n² 平方增长规律
    detail: two_loops.py 实测显示：输入规模 n 扩大 10 倍（1,000 → 10,000），运行时间从 0.070 s 暴增至 8.211 s（约 117 倍）；扩大到 50,000 时飙升至 192.962 s。n 翻 10 倍而耗时翻 100 倍是 O(n²) 的典型指纹。
  - tier: must
    title: 迭代代换法求解 T(n) = T(n - 1) + d
    detail: 连续展开可得 k 步通式 T(n) = T(n - k) + k·d；令自变量撞上基准 n - k = 0（即 k = n），代入 T(0) = c 得闭式解 T(n) = d·n + c，证明 factorial(n) 属于线性时间复杂度 O(n)。
  - tier: warn
    title: Python 切片 s[1:] 带来的隐藏线性开销
    detail: reverse_string(s) 的基准判断看似常数操作，但每次计算 s[1:] 都会在内存中复制长度递减的子串。若单层切片耗时 cn，总递推式就会从 T(n-1) + d 退化为 T(n-1) + cn，累计成为平方级开销。
  - tier: warn
    title: 符号 lg(n) 的底数与硬件加速误区
    detail: 课程复杂度表中 lg(n) 特指以 2 为底的对数（log₂ n）。把 CPU 换快 10 倍只能把常数因子 c 除以 10，完全无法抵消 n 从 1,000 增至 100,000 时 n² 与 n³ 带来的千万级乃至亿级操作跃升。
practice:
  - id: q1
    prompt: "在课程示例 factorial.py 中，如果把条件 if n == 0: 错写为 if n == 1:，当用户分别输入 5 与 0 时程序会发生什么？"
    hint: 思考输入 0 时 n - 1 的变化轨迹，以及它是否还能命中 n == 1。
    answer: 当输入 n = 5 时，递归依次调用 5 → 4 → 3 → 2 → 1 并命中基准返回 1，仍能正确算出 120；但当输入 n = 0 时，条件 0 == 1 为假，程序会进入 else 分支调用 factorial(-1)、factorial(-2)……永远跨过 1 无法终止，最终因超出 Python 最大递归深度而抛出 RecursionError。因此 0! = 1 是阶乘数学定义与程序安全的双重底线。
  - id: q2
    prompt: 请手工写出 reverse_string("CODE") 的完整调用栈展开与返回结果，并说明为什么基准条件写作 len(s) <= 1 比 len(s) == 1 更安全。
    hint: 尝试传入空字符串 ""，分别检验两个基准条件的行为。
    answer: 展开与回溯过程：reverse_string("CODE") = reverse_string("ODE") + "C" = (reverse_string("DE") + "O") + "C" = ((reverse_string("E") + "D") + "O") + "C" = (("E" + "D") + "O") + "C" = "EDOC"。若基准只写 len(s) == 1，当外部直接传入空字符串 "" 时会跳过基准并执行 s[1:] + s[0]，立即在 s[0] 处触发 IndexError；而 len(s) <= 1 能同时安全兜住长度 0 与 1。
  - id: q3
    prompt: 已知 two_loops.py 在某台机器上对 n = 10,000 运行耗时 8.211 秒。若保持同一算法不变，将 n 提高到 30,000，预计运行时间大约是多少秒？
    hint: 该算法为双层嵌套循环 T(n) = c·n²，先算规模放大倍数 k = 30,000 / 10,000。
    answer: 输入规模扩大为原来的 3 倍。由于 T(n) = c·n² 呈平方级增长，运行时间将放大约 3² = 9 倍：8.211 × 9 ≈ 73.9 秒（实际约 74 秒量级）。相比之下，如果是单层循环 T(n) = c·n，时间只会变成 3 倍约 24.6 秒。
  - id: q4
    prompt: 参照讲义复杂度增长表，当输入规模 n = 100,000 时，n lg n 与 n² 的运算次数大约相差多少倍？（提示：lg 100,000 ≈ 16.6）
    hint: 分别计算 100,000 × 16.6 与 100,000²，再求比值。
    answer: 当 n = 100,000 时，n lg n ≈ 100,000 × 16.61 ≈ 1.66 × 10⁶ 次，而 n² = 10¹⁰ 次。两者比值为 10¹⁰ / (1.66 × 10⁶) ≈ 6,024 倍——也就是说，即便硬件完全相同，O(n²) 算法也会比 O(n lg n) 算法慢上大约 6,000 倍，这直接解释了下一讲排序算法选型的决定性差异。
  - id: q5
    prompt: 某递归函数每次把输入规模减 2，单层自身耗时为常数 d，递推式为 T(n) = T(n - 2) + d（已知偶数基准 T(0) = c）。请用迭代代换法求出偶数 n 对应的闭式解。
    hint: 先写出第 2 步、第 3 步与第 k 步通式 T(n - 2k) + k·d，再令括号内等于 0。
    answer: 第 1 步 T(n) = T(n - 2) + d；第 2 步 T(n) = T(n - 4) + 2d；归纳第 k 步得 T(n) = T(n - 2k) + k·d。令 n - 2k = 0，解得 k = n / 2。代入得 T(n) = T(0) + (n / 2)·d = (d / 2)·n + c。虽然递归深度减半，但去掉常数系数后它仍属于线性时间复杂度 O(n)。
  - id: q6
    prompt: 在分析递归时，为什么“每层做一点常数工作、共递归 n 层”的函数是 O(n)，而“每层做 c·i（线性于当前规模）工作、共递归 n 层”的函数却会变成 O(n²)？
    hint: 比较两种情形在迭代展开后累加的项是 d + d + ... + d 还是 c·1 + c·2 + ... + c·n。
    answer: 若每层工作量恒为常数 d，展开 n 层后相加的是 n 个 d，总和为 dn（线性 O(n)）；但若第 i 层还要付出与当前子规模成正比的工作量 c·i（例如每次对剩余字符串做全量切片或无意义遍历），展开求和就会变成 c·(1 + 2 + ... + n) = c·n(n + 1)/2，最高次项为 n²，总时间因此从线性退化为平方级 O(n²)。
glossary:
  - en: Recursion
    zh: 递归
    note: 函数直接或间接调用自身、把大问题归约为同结构小问题的算法范式
  - en: Base Case
    zh: 基准情形 / 递归出口
    note: 不再继续自我调用、直接给出已知答案的边界条件，是防止死循环的必要保障
  - en: Recursive Case
    zh: 递归步
    note: 将当前问题拆解并把输入参数严格推向基准情形的分支逻辑
  - en: Call Stack
    zh: 调用栈
    note: 运行时用于保存每层未完成函数调用的参数、局部变量与返回地址的后进先出（LIFO）栈区
  - en: Time Complexity T(n)
    zh: 时间复杂度函数
    note: 把算法所需基本运算次数表示为输入规模 n 的函数，用于剥离硬件与语言细节比较效率
  - en: Input Size (n)
    zh: 输入规模
    note: 衡量问题大小的参数（如列表元素个数、字符串长度或循环上限），是复杂度分析的自变量
  - en: Growth Rate
    zh: 增长率 / 渐近量级
    note: 当 n 趋向很大时 T(n) 随 n 膨胀的主导速率，如线性 n、线性对数 n lg n、平方 n²、立方 n³
  - en: Recurrence Relation
    zh: 递推关系式
    note: 用更小规模子问题的时间开销 T(n - 1) 等来表达当前规模开销 T(n) 的方程
  - en: Iterative Substitution
    zh: 迭代代换法
    note: 反复把递推式向右展开 k 步归纳通式，再用基准条件消去 k 从而求出显式复杂度解的数学方法
  - en: lg(n)
    zh: 以 2 为底的对数
    note: 计算机科学中常用记号，表示 log₂(n)，常见于二分切分与树高分析
sources:
  - file: Chapter 13 / 69_Recursion.pdf
    pages: "1–10"
    note: 递归定义、数学阶乘、5! 调用回溯图、factorial(n) 与 reverse_string(s) 解析
  - file: Chapter 13 / 70_Time_complexity.pdf
    pages: "1–8"
    note: 输入规模 n、T(n) 定义、单循环 vs 双重嵌套循环实测时间（0.070 s / 8.211 s / 192.962 s）与增长率对比表
  - file: Chapter 13 / 68_Analysing_recursion.pdf
    pages: "1–5"
    note: 递推方程 T(n) = T(n - 1) + d（T(0) = c）的迭代代换逐步求解推导
  - file: Chapter 13/Example codes/factorial.py
    pages: "1"
    note: Python 阶乘递归基准实现源码
  - file: Chapter 13/Example codes/reverse_string.py
    pages: "1"
    note: Python 字符串切片递归反转源码
  - file: Chapter 13/Example codes/two_loops.py
    pages: "1"
    note: 验证 O(n²) 嵌套循环运行时间的 time.time() 基准脚本
---

学会了循环和函数之后，程序员面对复杂问题时还会遇到一类天然带有“自我嵌套”结构的问题——大问题里嵌着一模一样、只是尺寸小一号的小问题。第 13 章上半部分先把**递归（Recursion）**的运行时执行模型彻底拆解清楚，再引入计算机科学用来评估程序快慢的通用标尺——**时间复杂度 `T(n)`**，并教你用数学上的**迭代代换法**算出一个递归函数究竟跑得有多快。

---

## 1. 递归算法的数学根基与两大结构要素

**递归算法（Recursive Algorithm）**通过调用自身来求解一个规模更小的同类子问题，直到子问题小到可以直接写出答案为止。它和数学里的递推定义天然同构。以阶乘 `n!` 为例：

- **基准定义**：当 `n = 0` 时，规定 `0! = 1`；
- **递推定义**：当 `n > 0` 时，`n! = n × (n - 1)!`。

把这条数学规则直接翻译成 Python，就得到课程标准示例 `factorial.py`：

```python
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

num = int(input("Enter a non-negative integer: "))
print(f"Factorial of {num} is {factorial(num)}")
```

任何一个能正确终止的递归函数，都必须严守两条铁律：

1. **基准情形（Base Case）**：至少有一个**不再调用自身**、直接 `return` 的出口（此处为 `if n == 0: return 1`）。没有它，函数会无限自我调用，直到耗尽栈空间触发 `RecursionError`。
2. **向基准收敛的递归步（Recursive Case）**：每次自我调用时传入的参数必须比当前规模严格更接近基准（此处 `n - 1` 每次严格减 1，保证所有非负整数最终都会落到 `0`）。

注意：在 `factorial(n)` 返回之前，当前的乘法 `n * ...` 并没有算出来，Python 只能先把这一层未完成的算式暂存进**调用栈（Call Stack）**，等下一层返回结果后再逐层唤醒计算。因此递归版本不仅有 `n + 1` 次函数调用的时间成本，还额外占用与递归深度成正比的**调用栈内存空间（`O(n)` 空间）**；若直接用 `for` 循环累乘，时间同样是 `O(n)`，但空间只需几个变量（`O(1)`）。此外，Python 默认将最大递归深度限制在约 `1,000` 层，输入过大时会触发 `RecursionError` 保护机制防止程序崩溃。下图左侧展示了 `factorial(5)` 的压栈与回溯过程，右侧同步预览了第 3 节的复杂度曲线对比：

<figure class="diagram">
<svg viewBox="0 0 860 330" width="100%" role="img" aria-label="左图展示 factorial(5) 调用栈向下压栈与向上回溯出栈求值过程，右图对比 n、n lg n、n² 与 n³ 随输入规模增长的分化趋势">
  <defs>
    <marker id="arr-rec" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--warn)"/>
    </marker>
  </defs>
  <rect x="8" y="8" width="844" height="314" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <!-- Left Panel: Call Stack -->
  <text x="220" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">factorial(5) 调用栈展开与回溯</text>
  <!-- Downward winding frames -->
  <rect x="28" y="52" width="166" height="32" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="111" y="72" text-anchor="middle" font-size="11.5" fill="var(--ink)">5 × factorial(4)</text>
  <rect x="28" y="94" width="166" height="32" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="111" y="114" text-anchor="middle" font-size="11.5" fill="var(--ink)">4 × factorial(3)</text>
  <rect x="28" y="136" width="166" height="32" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="111" y="156" text-anchor="middle" font-size="11.5" fill="var(--ink)">3 × factorial(2)</text>
  <rect x="28" y="178" width="166" height="32" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="111" y="198" text-anchor="middle" font-size="11.5" fill="var(--ink)">2 × factorial(1)</text>
  <rect x="28" y="220" width="166" height="32" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="111" y="240" text-anchor="middle" font-size="11.5" fill="var(--ink)">1 × factorial(0)</text>
  <rect x="135" y="266" width="174" height="36" rx="8" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.5"/>
  <text x="222" y="288" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">Base Case: factorial(0) = 1</text>
  <!-- Upward evaluation frames -->
  <rect x="252" y="220" width="158" height="32" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="331" y="240" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--ink)">1 × 1 = 1</text>
  <rect x="252" y="178" width="158" height="32" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="331" y="198" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--ink)">2 × 1 = 2</text>
  <rect x="252" y="136" width="158" height="32" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="331" y="156" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--ink)">3 × 2 = 6</text>
  <rect x="252" y="94" width="158" height="32" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="331" y="114" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--ink)">4 × 6 = 24</text>
  <rect x="252" y="52" width="158" height="32" rx="6" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="331" y="72" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent)">5 × 24 = 120</text>
  <line x1="111" y1="84" x2="111" y2="93" stroke="var(--muted)" stroke-width="1.3" marker-end="url(#arr-warn)"/>
  <line x1="111" y1="126" x2="111" y2="135" stroke="var(--muted)" stroke-width="1.3" marker-end="url(#arr-warn)"/>
  <line x1="111" y1="168" x2="111" y2="177" stroke="var(--muted)" stroke-width="1.3" marker-end="url(#arr-warn)"/>
  <line x1="111" y1="210" x2="111" y2="219" stroke="var(--muted)" stroke-width="1.3" marker-end="url(#arr-warn)"/>
  <line x1="111" y1="252" x2="155" y2="265" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arr-warn)"/>
  <line x1="288" y1="266" x2="320" y2="253" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arr-rec)"/>
  <line x1="331" y1="220" x2="331" y2="211" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arr-rec)"/>
  <line x1="331" y1="178" x2="331" y2="169" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arr-rec)"/>
  <line x1="331" y1="136" x2="331" y2="127" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arr-rec)"/>
  <line x1="331" y1="94" x2="331" y2="85" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arr-rec)"/>
  <!-- Divider -->
  <line x1="436" y1="26" x2="436" y2="304" stroke="var(--line)" stroke-dasharray="4 4"/>
  <!-- Right Panel: Growth Rates -->
  <text x="646" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">复杂度量级分化示意图（T(n) vs n）</text>
  <line x1="482" y1="268" x2="824" y2="268" stroke="var(--ink)" stroke-width="1.5"/>
  <line x1="482" y1="268" x2="482" y2="54" stroke="var(--ink)" stroke-width="1.5"/>
  <text x="824" y="286" text-anchor="end" font-size="11" fill="var(--muted)">输入规模 n</text>
  <text x="466" y="64" font-size="11" fill="var(--muted)">T(n)</text>
  <!-- Curves -->
  <path d="M 482 268 Q 520 190 546 62" fill="none" stroke="var(--warn)" stroke-width="2.2"/>
  <text x="556" y="72" font-size="11.5" font-weight="700" fill="var(--warn)">n³（极速爆炸）</text>
  <path d="M 482 268 Q 590 230 662 72" fill="none" stroke="var(--warn)" stroke-width="2" stroke-dasharray="5 3"/>
  <text x="670" y="84" font-size="11.5" font-weight="700" fill="var(--warn)">n²（平方崖）</text>
  <path d="M 482 268 Q 640 242 812 184" fill="none" stroke="var(--accent)" stroke-width="2.2"/>
  <text x="748" y="176" font-size="11.5" font-weight="700" fill="var(--accent)">n lg n</text>
  <line x1="482" y1="268" x2="812" y2="232" stroke="var(--muted)" stroke-width="2"/>
  <text x="762" y="250" font-size="11.5" font-weight="600" fill="var(--muted)">n（线性）</text>
</svg>
<figcaption>左：factorial(5) 递归调用栈压栈与出栈求值；右：线性、线性对数与多项式时间复杂度随规模 n 的分化趋势。</figcaption>
</figure>

<div class="worked-example" markdown="1">
<div class="example-label">精讲案例 1 · 手工跟踪 factorial(5) 的 6 次函数调用与回溯</div>

不要把递归想象成“代码跳回第一行”。在内存里，每一次调用都会新建一个独立栈帧（各自拥有独立的局部变量 `n`）：

1. **向下压栈（6 个栈帧并存）**：调用 `factorial(5)` 挂起等待 `5 * factorial(4)` → 挂起 `4 * factorial(3)` → 挂起 `3 * factorial(2)` → 挂起 `2 * factorial(1)` → 挂起 `1 * factorial(0)` → 最顶层触发基准 `n == 0`，直接返回 `1`。
2. **向上出栈（按后进先出依次结算）**：`factorial(0)` 帧销毁并交出 `1` → `factorial(1)` 算出 `1 * 1 = 1` → `factorial(2)` 算出 `2 * 1 = 2` → `factorial(3)` 算出 `3 * 2 = 6` → `factorial(4)` 算出 `4 * 6 = 24` → 最底层的 `factorial(5)` 算出 `5 * 24 = 120` 并打印结果。

</div>

---

## 2. 字符串递归反转：切片缩减与基准边界

递归同样非常适合处理“去头加尾”的序列结构。课程示例 `reverse_string.py` 展示了如何用 5 行函数代码反转任意字符串：

```python
def reverse_string(s):
    if len(s) <= 1:
        return s
    else:
        return reverse_string(s[1:]) + s[0]

text = input("Enter a string: ")
print("Reversed string:", reverse_string(text))
```

这段代码的构思极其精巧：要反转字符串 `s`，只需要先把“去掉首字符后的子串 `s[1:]`”反转过来，再把首字符 `s[0]` 拼到末尾即可。需要注意两个工程细节：

- **基准条件为何写 `len(s) <= 1`**：当字符串只剩 1 个字符时，它自身的反转就是它自己；写成 `<= 1` 还能顺带兜住用户输入空字符串 `""` 的边界情况，避免 `s[0]` 越界报错 `IndexError`。
- **递归收敛方向**：每次调用传入 `s[1:]`，字符串长度严格减 `1`，只要输入长度有限，必然撞上 `len(s) <= 1`。

<div class="worked-example" markdown="1">
<div class="example-label">精讲案例 2 · 跟踪 reverse_string("LUT") 的拼接全过程</div>

以输入 `"LUT"` 为例，观察每一层是如何把首字符留到归来时再拼接的：

1. `reverse_string("LUT")` 等待 `reverse_string("UT") + "L"`
2. `reverse_string("UT")` 等待 `reverse_string("T") + "U"`
3. `reverse_string("T")` 命中 `len("T") <= 1`，直接返回 `"T"`
4. 回溯到第 2 层：`"T" + "U"` → 返回 `"TU"`
5. 回溯到第 1 层：`"TU" + "L"` → 最终返回 `"TUL"`

</div>

<details class="deep-dive">
<summary>深入解析：为什么 reverse_string 的写法优雅，但在超长字符串下隐藏了 O(n²) 陷阱？</summary>

1. **切片复制开销**：Python 字符串是不可变对象，`s[1:]` 并不是“移动一个下标指针”，而是**在内存中新建并复制剩余全部字符**。当字符串长度为 `n` 时，第 1 层切片复制 `n - 1` 个字符，第 2 层复制 `n - 2` 个字符，末尾 `+ s[0]` 同样创建新字符串。累加起来仅切片与拼接的字符搬运次数就达 `n(n - 1) / 2`，使原本看似线性递归的问题在时间上退化为 `O(n²)`，同时需要 `n` 层栈空间。
2. **对比 Pythonic 切片或迭代**：实战中如果需要反转超长文本，循环双指针或内置切片 `s[::-1]` 只需一次线性扫描（`O(n)` 时间、无递归栈溢出风险）；`reverse_string.py` 的教学意义在于训练**分解子问题与归纳递归结构**的思维。

</details>

---

## 3. 时间复杂度 T(n)、输入规模与实测增长率悬崖

评价一段代码“跑得快不快”，不能只看它在某台笔记本上跑了几秒——换一台更快的电脑，或者把数据量从 1,000 改成 50,000，秒数会剧烈跳变。算法分析采用的核心抽象工具是**输入规模 `n`（Input Size）**与**运行时间函数 `T(n)`**：把代码执行的基本操作次数表示为规模 `n` 的函数。

- **单层循环**：循环体执行 `n` 次、每次耗时常数 `c`，则 `T(n) = c·n`（**线性时间**）。
- **双层嵌套循环**：外层走 `n` 步、内层对每个外层都走 `n` 步，总操作呈方形面积增长，`T(n) = c·n²`（**平方时间**）。

课程脚本 `two_loops.py` 用 `time.time()` 对嵌套循环做了直接基准测量：

```python
import time

n = 10000
k = 0

timer1 = time.time()
for i in range(n):
    for j in range(n):
        k = k + i + j
timer2 = time.time()

duration = timer2 - timer1
print(f"Duration is {duration:.3f} seconds")
```

讲义 `70_Time_complexity.pdf` 给出的实测运行时间清楚揭示了平方增长的威力：

| 输入规模 `n` | 规模放大倍数（相对 `n = 1,000`） | `two_loops.py` 实测耗时 | 实测耗时放大倍数 |
| :--- | :--- | :--- | :--- |
| **1,000** | 1× | **0.070 秒** | 1× |
| **10,000** | 10× | **8.211 秒** | **约 117×**（理论 ≈ 100×） |
| **50,000** | 50× | **192.962 秒**（超 3 分钟） | **约 2,757×**（理论 ≈ 2,500×） |

为了在更大跨度上预判不同算法量级的生死差距，下表直接引自讲义的四种典型增长率对照数据（其中 `lg(n)` 代表以 2 为底的对数 `log₂(n)`）：

| 输入规模 `n` | `n`（线性） | `n lg n`（线性对数） | `n²`（平方） | `n³`（立方） |
| :--- | :--- | :--- | :--- | :--- |
| **10** | 10 | 33 | 100 | 1,000 |
| **100** | 100 | 664 | 10,000 | 1,000,000 |
| **1,000** | 1,000 | 9,966 | 1,000,000 | 10⁹ |
| **10,000** | 10,000 | 132,877 | 10⁸ | 10¹² |
| **100,000** | 100,000 | 1,660,964 | 10¹⁰ | 10¹⁵ |

<details class="deep-dive">
<summary>深入解析：为什么买更快的 CPU 救不了 O(n²) 与 O(n³) 算法？</summary>

假设一台计算机每秒可以执行 `10⁸`（1 亿）次基本运算，当需要处理 `n = 100,000` 条数据时：

- 使用 `n lg n` 算法只需约 `1.66 × 10⁶` 次操作，**不到 0.02 秒**就能出结果；
- 换成 `n²` 算法需要 `10¹⁰` 次操作，大约耗时 **100 秒**；
- 换成 `n³` 算法则会飙到 `10¹⁵` 次操作，单核连续运行需要 **`10⁷` 秒（约 115 天）**。

即便你花重金升级一台**快 100 倍**的超级计算机（本质上只是把常数系数 `c` 缩小为 `c / 100`），`n³` 依然要算超过 **1 天**；而把算法本身从 `n²` 改进为 `n lg n`，哪怕用最普通的旧电脑，也能瞬间把耗时打下来 **6,000 多倍**。这就是“**算法量级压倒硬件红利**”的根本原因。

</details>

---

## 4. 递推关系分析：用迭代代换法求解递归时间复杂度

普通循环可以直接数嵌套层数，但递归函数自己调用自己，该怎么算出它的 `T(n)`？讲义 `68_Analysing_recursion.pdf` 给出了核心建模方法：**先把一次调用的开销写成递推关系式（Recurrence Relation），再用迭代代换法（Iterative Substitution）展开求解。**

以 `factorial(n)` 为例，设处理规模 `n` 的总时间为 `T(n)`：

- **递归情形（`n > 0`）**：函数本身执行一次判断 `n == 0`、一次减法 `n - 1`、一次乘法 `n * ...` 和一次返回——这些非递归步骤加起来是与 `n` 无关的常数耗时 `d`；其余工作全部委托给 `factorial(n - 1)`，耗时 `T(n - 1)`。因此列出方程：
  **`T(n) = T(n - 1) + d`**
- **基准情形（`n = 0`）**：直接判断并返回 `1`，耗时为常数 `c`，即 **`T(0) = c`**。

接下来执行**迭代代换法**四步消元：

1. **第 1 步代换**：把 `n` 替换为 `n - 1`，得知 `T(n - 1) = T(n - 2) + d`，代回原式得
   `T(n) = (T(n - 2) + d) + d = T(n - 2) + 2d`
2. **第 2 步代换**：再用 `T(n - 2) = T(n - 3) + d` 替换，得
   `T(n) = T(n - 3) + 3d`
3. **归纳第 `k` 步通式**：观察规律，连续展开 `k` 次后得到通用表达式
   **`T(n) = T(n - k) + k·d`**
4. **命中基准消去 `k`**：当展开到基准 `T(0)` 时停止，此时必须满足 `n - k = 0`，即 **`k = n`**。把 `k = n` 和 `T(0) = c` 一并代入通式：
   **`T(n) = T(0) + n·d = d·n + c`**

最终结果 `T(n) = d·n + c` 最高次项为 `n` 的一次方——这就从数学上严格证明了：`factorial(n)` 与单层 `for` 循环一样，拥有**线性时间复杂度 `O(n)`**。

<div class="worked-example" markdown="1">
<div class="example-label">精讲案例 3 · 用迭代代换法求解单层线性工作递推式 T(n) = T(n - 1) + c·n</div>

还记得第 2 节深剖中提到“如果递归每一层还要做 `c·n` 的切片复制，总复杂度会退化成什么样”吗？我们来亲手解出方程 **`T(n) = T(n - 1) + c·n`**（设 `T(1) = d`）：

1. **第 1 次展开**：`T(n) = T(n - 1) + c·n`
2. **第 2 次展开**：代入 `T(n - 1) = T(n - 2) + c·(n - 1)`，得 `T(n) = T(n - 2) + c·(n - 1) + c·n`
3. **归纳第 `k` 次通式**：`T(n) = T(n - k) + c·[(n - k + 1) + ... + (n - 1) + n]`
4. **命中基准 `n - k = 1`（即 `k = n - 1`）**：
   `T(n) = T(1) + c·(2 + 3 + ... + n) = d + c·[n(n + 1) / 2 - 1]`
5. **读出主导量级**：展开括号后最高次项为 `(c / 2)·n²`，因此该递归的总运行时间属于**平方时间复杂度 `O(n²)`**。

掌握了“递推式建模 + 迭代代换”这套标准武器，下一讲我们就能立刻用它破解排序算法的核心对决：为什么插入排序慢在 `n²`，而分治归约的快速排序却能跑出 `n lg n`？

</div>
