---
id: 30352/ch13-sorting-analysis
course_id: "30352"
slug: ch13-sorting-analysis
chapter: 第 13 章 递归、复杂度与排序
order: 16
archetype: stem
quality: handcrafted
title: 第 13 章（下）· 插入排序、快速排序与分治递归复杂度推导
subtitle: Insertion Sort, Quicksort, Benchmark Comparison & T(n) = 2T(n/2) + cn
tldr: 对比插入排序与快速排序实现与实测差异，推导均值平方和及分治递归 O(n lg n) 闭式解。
prerequisites:
  - 递归算法与调用栈回溯（Chapter 13 上）
  - 时间复杂度函数 T(n) 与迭代代换法（Chapter 13 上）
outcomes:
  - 阐述排序问题的形式化输入输出，并手工推演插入排序（Insertion Sort）与快速排序（Quicksort）的执行轨迹
  - 读懂 sort_comparison.py 的公平基准测试设计及 10,000 至 50,000 规模下的实测性能差距
  - 运用等差数列求和推导插入排序平均时间 (1/4)n² - (1/4)n，验证其 O(n²) 平方增长规律
  - 运用迭代代换法求解平衡快速排序递推式 T(n) = 2T(n/2) + c·n，并解释枢轴失衡退化条件
exam_points:
  - tier: must
    title: 插入排序平均比较次数的精确推导
    detail: 外层 i 从 1 到 n - 1，内层平均移动并比较 i / 2 次。总比较次数为 (1/2)(1 + 2 + ... + n - 1) = (1/4)n(n - 1) = (1/4)n² - (1/4)n，主导项决定其平均运行时间为平方级 O(n²)。
  - tier: must
    title: 快速排序划分开销为何是线性 c·n
    detail: 课程教学版 quicksort 每层执行切片 li[1:]（复制 n - 1 个元素，线性时间）、对 n - 1 个元素逐一执行常数时间的 append，以及最终列表拼接 quicksort(below) + [pivot] + quicksort(above)（线性时间），因此每层合并开销记为 c·n。
  - tier: must
    title: 平衡快速排序递推式 T(n) = 2T(n/2) + c·n 的迭代求解
    detail: 展开 k 步得通式 T(n) = 2^k · T(n / 2^k) + k·c·n；令子规模缩至基准 n / 2^k = 1 解得递归树高 k = lg n；回代 2^(lg n) = n 与 T(1) = d，得 T(n) = n·d + c·n lg n，由主导项得平均复杂度 O(n lg n)。
  - tier: must
    title: 实测数据中的增长指纹验证（10,000 → 50,000）
    detail: sort_comparison.py 实测显示：n 从 10,000 增至 50,000（5 倍），插入排序耗时从 1.57 s 飙升至 42.35 s（约 27 倍 ≈ 5²）；而快速排序仅从 0.01 s 增至 0.07 s（约 7 倍），5 万规模下快约 605 倍。
  - tier: warn
    title: 原地修改 vs 返回新列表的接口陷阱
    detail: 课程代码中 insertionSort(li) 直接原地修改原列表、无返回值；而 quicksort(li) 返回拼接后的新列表。调用时若写成 x = insertionSort(test1) 会得到 None，若漏接 quicksort(test2) 的返回值则 test2 仍无序。
  - tier: warn
    title: 固定取首元素 pivot[0] 在有序输入下的 O(n²) 退化
    detail: 当列表原本已有序或逆序时，每次取 li[0] 作枢轴会导致一侧为空、另一侧剩 n - 1 个元素，递推式退化为 T(n) = T(n - 1) + c·n（即 O(n²)），同时在 n > 1,000 时极易触发 Python RecursionError。
practice:
  - id: q1
    prompt: 在 sort_comparison.py 的测试准备阶段，为什么作者把同一个随机数 N 同时 append 进 test1 和 test2，而不是各生成一套随机数？
    hint: 思考输入数据的初始逆序程度是否会影响插入排序与快速排序的比较次数。
    answer: 这是为了控制变量，确保插入排序与快速排序面对的是完全一致的数据集（相同的数值分布与初始乱序程度）。如果两份列表随机内容不同，测试结果可能混入局部刚好接近有序带来的偏差，无法公平对比两种算法本身的渐近效率。
  - id: q2
    prompt: 请手工写出 insertionSort([8, 3, 5, 2]) 每一轮外层循环（i = 1, 2, 3）结束后的列表状态，并统计总共发生了多少次“元素后移赋值 li[j+1] = li[j]”。
    hint: 注意 i = 1 时 key = 3，i = 2 时 key = 5，i = 3 时 key = 2；只有 key < li[j] 成立时才触发后移。
    answer: ① i = 1，key = 3：8 后移 1 次，插入得 [3, 8, 5, 2]（移动 1 次）；② i = 2，key = 5：8 后移 1 次，3 < 5 停止，得 [3, 5, 8, 2]（移动 1 次）；③ i = 3，key = 2：8、5、3 依次后移 3 次，插入首位得 [2, 3, 5, 8]（移动 3 次）。总计发生 1 + 1 + 3 = 5 次元素后移；若初始就是升序 [2, 3, 5, 8]，则移动 0 次（最佳情况 O(n)）。
  - id: q3
    prompt: 针对课程实现的 quicksort(li)，手工追踪列表 [29, 10, 14, 37, 14] 的第一层划分结果（pivot、below、above），并说明重复元素 14 会如何处理。
    hint: "查看分支条件 if i < pivot: 和 else:，看等于 pivot 的元素落入哪个子列表。"
    answer: 取首元素 pivot = 29，遍历切片 li[1:] = [10, 14, 37, 14]：① 10 < 29 进入 below；② 14 < 29 进入 below；③ 37 >= 29 进入 else 即 above；④ 14 < 29 进入 below。第一层划分产出 below = [10, 14, 14]、pivot = 29、above = [37]。随后对 below 递归时，首元素 10 将两个 14 都分入右侧 above = [14, 14]，重复元素被放入 above 分支并在后续继续正确归位。
  - id: q4
    prompt: 实测表中，当 n = 20,000 时插入排序耗时 6.41 秒。请利用平均复杂度的平方律预测 n = 40,000 时插入排序大致需要多少秒，并与实测表 n = 50,000（42.35 秒）交叉检验该预测是否合理。
    hint: 规模从 20,000 翻倍到 40,000，平方关系下耗时乘以 2² = 4。
    answer: 规模从 20,000 增至 40,000 扩大了 2 倍，按 O(n²) 平方规律预计耗时放大 2² = 4 倍：6.41 × 4 = 25.64 秒。同样对比 n = 50,000（相对于 20,000 为 2.5 倍），理论倍数 2.5² = 6.25，6.41 × 6.25 ≈ 40.06 秒，与讲义实测 42.35 秒高度吻合。
  - id: q5
    prompt: 在快速排序递推式推导中，为什么迭代通式 T(n) = 2^k · T(n / 2^k) + k·c·n 在达到基准条件 n / 2^k = 1 时，能够得到 k = lg n 以及 2^k = n？
    hint: 利用以 2 为底的对数与指数互逆定义：若 2^k = n，则两边取 log₂。
    answer: 当子问题长度缩小到 1 时触发基准 T(1) = d，此时 n / 2^k = 1 等价于 2^k = n。对等式两边取以 2 为底的对数，立即得到递归展开层数 k = log₂(n) = lg n。把 2^k 替换为 n、把 k 替换为 lg n 后，通式直接化简为 n·d + c·n lg n。
  - id: q6
    prompt: 如果你把一段包含 2,000 个元素的完全升序列表 [0, 1, 2, ..., 1999] 分别交给 sort_comparison.py 中的 insertionSort 和 quicksort 处理，哪一个反而可能更快或更安全？为什么？
    hint: 检查 insertionSort 的 while 条件何时直接跳过，以及 quicksort 固定选 li[0] 作枢轴时的递归深度。
    answer: insertionSort 反而会压倒性地更快更安全。原因有二：① 对已升序列表，insertionSort 每次内层判断 key < li[j] 都立刻为假，while 循环一次都不执行，总耗时退化为极快的线性 O(n)；② 而教学版 quicksort 每次都选最小的首元素 li[0] 当枢轴，导致 below 永远为空、above 每次只少 1 个元素，递归深度达到 2,000 层，在默认最大递归深度约 1,000 的 Python 环境下直接抛出 RecursionError 崩溃。
glossary:
  - en: Sorting Problem
    zh: 排序问题
    note: 将输入列表中的 n 个可比较元素按升序或降序重新排列的基础计算任务
  - en: Insertion Sort
    zh: 插入排序
    note: 维护已排好序的前缀，每轮取出下一个元素 key 并向左寻找位置插入的算法，平均 O(n²)
  - en: Quicksort
    zh: 快速排序
    note: 基于分治与递归的排序算法，选取枢轴 pivot 划分 below/above 两子表并分别递归排序
  - en: Pivot
    zh: 枢轴 / 基准元素
    note: 快速排序每轮用来把其余元素拆分为“更小”与“不小于”两半的参考元素
  - en: Partitioning
    zh: 划分
    note: 快速排序把除 pivot 外的元素分别归入 below 与 above 子列表的线性扫描步骤
  - en: In-place Sorting
    zh: 原地排序
    note: 直接在原列表内存中交换或移动元素而无需返回整份新列表（如 insertionSort）
  - en: Quadratic Complexity O(n²)
    zh: 平方时间复杂度
    note: 输入规模翻 k 倍时运行时间大约放大 k² 倍的复杂度量级（如平均情况下的插入排序）
  - en: Linearithmic Complexity O(n lg n)
    zh: 线性对数时间复杂度
    note: 每次将问题对半划分成 lg n 层、每层合共花费线性 c·n 时间的典型高效分治复杂度
  - en: Iteration Method
    zh: 迭代展开法
    note: 将 T(n) = 2T(n/2) + c·n 连续展开第 1、2、3 轮找出 2^k 与 k·c·n 通式后再代换基准的证明技巧
  - en: Best vs Worst Case
    zh: 最佳与最坏情况
    note: 同一个算法在不同输入序态下的极端表现：如插入排序在已排序列上为 O(n)，快排选首元素遇有序则退化为 O(n²)
sources:
  - file: Chapter 13 / 71_Two_sorting _methods.pdf
    pages: "1–8"
    note: 排序问题定义、插入排序与快速排序概述，以及 n = 10,000..50,000 实测耗时对照表
  - file: Chapter 13 / 67_5_Analyzing_sorting.pdf
    pages: "1–7"
    note: 插入排序均值比较次数 (1/4)n² - (1/4)n 推导，以及快速排序 T(n) = 2T(n/2) + cn 迭代代换完整证明
  - file: Chapter 13/Example codes/sort_comparison.py
    pages: "1–2"
    note: insertionSort、quicksort 完整 Python 实现与随机数性能对比基准脚本
  - file: Chapter 13/pseudo_words.txt
    pages: "1–2224"
    note: 包含 2,224 个随机字符串（如 gjdkbmuz、jsgvulme）的排序测试数据集
---

上一讲我们用“递推式 + 迭代代换”算出了简单线性递归的时间复杂度，却还没真正见识到算法量级之间“天壤之别”的工程威力。排序问题（Sorting Problem）是计算机科学中研究最深的基础问题之一：给定一个包含 `n` 个**可比较元素**（整数、浮点数或 `pseudo_words.txt` 中的字符串）的列表，把它们重新排列为升序或降序。第 13 章下半部分通过两段经典算法——**插入排序（Insertion Sort）**与**快速排序（Quicksort）**——把上讲学到的复杂度理论直接拉进真实性能测试场。

---

## 1. 排序问题与插入排序（Insertion Sort）

**插入排序**的思路就像整理手里的扑克牌：默认最左侧第 1 张牌（下标 `0`）已经排好序；随后从下标 `i = 1` 开始，每次抽起下一张牌 `key = li[i]`，向左扫描已排好序的前缀 `li[0..i-1]`，把比 `key` 大的牌依次向右挪一格，再把 `key` 插入空出的正确位置。

课程文件 `sort_comparison.py` 给出了标准实现：

```python
def insertionSort(li):
    for i in range(1, len(li)):
        key = li[i]
        # Move elements of li[0..i-1] that are greater than key one step back
        j = i - 1
        while j >= 0 and key < li[j]:
            li[j + 1] = li[j]
            j = j - 1
        li[j + 1] = key    # put key into right position
```

这段代码的两个细节非常值得注意：

1. **单向后移而非两两交换**：内层 `while` 循环只做一次赋值 `li[j + 1] = li[j]`（向后挪位置），直到跳出循环后才一次性把 `key` 放到 `j + 1`；这比每次用临时变量交换两个数省了一半以上的赋值操作。
2. **原地（In-place）修改**：函数内部直接改写传入列表 `li`，没有 `return` 语句。

<div class="worked-example" markdown="1">
<div class="example-label">精讲案例 1 · 手工跟踪 insertionSort([29, 10, 14, 37, 14]) 的每轮移动</div>

初始列表为 `[29, 10, 14, 37, 14]`（共 `5` 个元素，外层 `i` 依次取 `1, 2, 3, 4`）：

1. **`i = 1`, `key = 10`**：左侧有序段为 `[29]`。`10 < 29`，将 `29` 右移到下标 `1`，`j` 变为 `-1` 退出；写入 `li[0] = 10`。列表变为 **`[10, 29, 14, 37, 14]`**（移动 1 次）。
2. **`i = 2`, `key = 14`**：左侧为 `[10, 29]`。`14 < 29` 将 `29` 右移；接着 `14 < 10` 为假停止；写入 `li[1] = 14`。列表变为 **`[10, 14, 29, 37, 14]`**（移动 1 次）。
3. **`i = 3`, `key = 37`**：左侧为 `[10, 14, 29]`。一上来 `37 < 29` 就为假，`while` 循环 0 次执行，原地写入。列表保持 **`[10, 14, 29, 37, 14]`**（移动 0 次）。
4. **`i = 4`, `key = 14`**：左侧为 `[10, 14, 29, 37]`。`37`、`29` 依次右移；遇到下标 `1` 的 `14` 时，因条件是严格小于 `14 < 14` 为假而停止（保留原有相对顺序，即稳定性）。写入 `li[2] = 14`，最终有序结果 **`[10, 14, 14, 29, 37]`**（移动 2 次）。

</div>

---

## 2. 快速排序（Quicksort）的分治思想与递归实现

插入排序一次只消化 1 个元素，当数据量大到几万条时就力不从心。**快速排序（Quicksort）**换用**分治（Divide and Conquer）+ 递归**策略：每轮先选一个**枢轴（Pivot）**，一趟扫描把其余元素划进“小于枢轴”的 `below` 和“大于等于枢轴”的 `above` 两个子列表，再把左右两半分别交给递归排好序，最后拼成一条完整有序列表。

`sort_comparison.py` 中的教学版快速排序只有短短 12 行：

```python
def quicksort(li):
    if len(li) <= 1:  # base case
        return li
    else:
        pivot = li[0]  # first element
        below = []
        above = []

        for i in li[1:]:     # partitioning
            if i < pivot:
                below.append(i)
            else:
                above.append(i)

        return quicksort(below) + [pivot] + quicksort(above)
```

为了看清它在规模 `n` 下为什么远快于插入排序，我们可以把平衡划分时的递归结构画成一棵**深度为 `lg n` 的分治递归树**，如下图所示：

<figure class="diagram">
<svg viewBox="0 0 860 325" width="100%" role="img" aria-label="平衡快速排序的分治递归树示意图：共 lg n 层，每层对所有子数组执行总共 c·n 的线性划分与拼接工作">
  <defs>
    <marker id="arr-qs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
  </defs>
  <rect x="8" y="8" width="844" height="309" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="330" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">平衡划分下的 Quicksort 递归树（每次规模对半拆分为 n/2）</text>
  <text x="742" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="var(--accent)">本层总工作量</text>
  <!-- Level 0 -->
  <rect x="240" y="50" width="180" height="36" rx="7" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="330" y="73" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">T(n)：长度 n</text>
  <text x="742" y="73" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">c · n</text>
  <!-- Level 1 -->
  <rect x="115" y="114" width="145" height="34" rx="7" fill="var(--surface-alt)" stroke="var(--line)" stroke-width="1.3"/>
  <text x="187" y="135" text-anchor="middle" font-size="11.5" fill="var(--ink)">T(n/2)</text>
  <rect x="400" y="114" width="145" height="34" rx="7" fill="var(--surface-alt)" stroke="var(--line)" stroke-width="1.3"/>
  <text x="472" y="135" text-anchor="middle" font-size="11.5" fill="var(--ink)">T(n/2)</text>
  <text x="742" y="135" text-anchor="middle" font-size="12" fill="var(--ink)">2 × c(n/2) = c · n</text>
  <line x1="290" y1="86" x2="205" y2="112" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arr-qs)"/>
  <line x1="370" y1="86" x2="455" y2="112" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arr-qs)"/>
  <!-- Level 2 -->
  <rect x="52" y="178" width="106" height="32" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="105" y="198" text-anchor="middle" font-size="11" fill="var(--ink)">T(n/4)</text>
  <rect x="192" y="178" width="106" height="32" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="245" y="198" text-anchor="middle" font-size="11" fill="var(--ink)">T(n/4)</text>
  <rect x="358" y="178" width="106" height="32" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="411" y="198" text-anchor="middle" font-size="11" fill="var(--ink)">T(n/4)</text>
  <rect x="498" y="178" width="106" height="32" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="551" y="198" text-anchor="middle" font-size="11" fill="var(--ink)">T(n/4)</text>
  <text x="742" y="198" text-anchor="middle" font-size="12" fill="var(--ink)">4 × c(n/4) = c · n</text>
  <line x1="160" y1="148" x2="115" y2="176" stroke="var(--muted)" stroke-width="1.2" marker-end="url(#arr-qs)"/>
  <line x1="215" y1="148" x2="240" y2="176" stroke="var(--muted)" stroke-width="1.2" marker-end="url(#arr-qs)"/>
  <line x1="445" y1="148" x2="416" y2="176" stroke="var(--muted)" stroke-width="1.2" marker-end="url(#arr-qs)"/>
  <line x1="500" y1="148" x2="545" y2="176" stroke="var(--muted)" stroke-width="1.2" marker-end="url(#arr-qs)"/>
  <!-- Dots & Base Level -->
  <text x="330" y="232" text-anchor="middle" font-size="13" fill="var(--muted)">⋮   共展开 k = lg n 层   ⋮</text>
  <rect x="64" y="248" width="532" height="36" rx="8" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="330" y="271" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">基准层：n 个长度为 1 的子列表 T(1) = d</text>
  <text x="742" y="271" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">n · d</text>
  <!-- Summary bar -->
  <line x1="636" y1="22" x2="636" y2="292" stroke="var(--line)" stroke-dasharray="4 4"/>
  <text x="742" y="298" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">合计 = c·n lg n + n·d</text>
</svg>
<figcaption>平衡划分下的快速排序递归树：共 lg n 层、每层工作量和为 c·n，总复杂度为 O(n lg n)。</figcaption>
</figure>

<details class="deep-dive">
<summary>深入解析：接口返回值差异（原地 vs 新表）与枢轴退化的潜在风险</summary>

1. **接口语义别用混**：观察 `sort_comparison.py` 主程序的调用方式——对 `test1` 写的是 `insertionSort(test1)`（原地修改，调用完直接打印 `test1`），而对 `test2` 写的是 `out = quicksort(test2)`（返回全新列表，原来的 `test2` 仍未排序）。混用接口是作业中最常见的逻辑错。
2. **教学版代码的两个工程隐患**：
   - `pivot = li[0]` 永远挑首元素，一旦输入数据本身已经接近升序或降序，`below` 和 `above` 极度失衡（一边 0 个、另一边 `n - 1` 个）；
   - 每层创建新列表 `below`、`above` 和切片 `li[1:]` 带来了额外内存分配；工业级原地快排（如 Hoare/Lomuto 划分）和 Python 内置的 **Timsort** 会用原地指针交换以及随机枢轴/小数组切回插入排序来压榨常数因子。

</details>

---

## 3. 实测性能对决：sort_comparison.py 数据分析

在 `sort_comparison.py` 中，作者首先在 `test1` 与 `test2` 两个列表中填入**完全相同**的随机整数（范围 `0` 到 `10 * size`），从而排除数据分布差异造成的干扰；随后分别用 `time.time()` 测出 `insertionSort` 与 `quicksort` 的净排序耗时。

讲义 `71_Two_sorting _methods.pdf` 汇总了规模从 `10,000` 到 `50,000` 时的实测结果：

| 列表规模 `n` | 规模放大倍数（相对 10,000） | Insertion Sort 耗时（秒） | Quicksort 耗时（秒） | 速度差距（Insertion / Quicksort） |
| :--- | :--- | :--- | :--- | :--- |
| **10,000** | 1× | **1.57 秒** | **0.01 秒** | 约 **157×** |
| **15,000** | 1.5× | **3.60 秒** | **0.02 秒** | 约 **180×** |
| **20,000** | 2× | **6.41 秒** | **0.02 秒** | 约 **321×** |
| **25,000** | 2.5× | **10.03 秒** | **0.03 秒** | 约 **334×** |
| **50,000** | 5× | **42.35 秒** | **0.07 秒** | 约 **605×** |

对照上表里的规律可以一眼看出两种算法根本不在同一量级：当输入规模扩大 **5 倍**（`10,000 → 50,000`）时，插入排序耗时从 `1.57 s` 暴涨至 `42.35 s`（扩大 **26.97 倍**，紧贴理论平方值 `5² = 25`）；而快速排序仅仅从 `0.01 s` 变成 `0.07 s`，即便处理 5 万条随机整数（或者 `pseudo_words.txt` 这类多字母字符串数据集）仍不到十分之一秒。

---

## 4. 复杂度数学证明：平方级求和 vs 分治迭代代换

为什么实测表会精确呈现出 `5²` 倍和接近线性对数的差异？下面按照讲义 `67_5_Analyzing_sorting.pdf` 给出两者的数学证明。

### 4.1 插入排序平均时间复杂度推导

1. 观察结构：`insertionSort` 包含外层 `for` 与内层 `while` 两重嵌套循环。
2. 平均比较次数：当输入元素随机排列时，第 `i` 个待插入元素（前面已有 `i` 个元素，下标 `0..i-1`）在平均情况下大概会与前面**一半**的元素发生比较，即内层循环平均执行 `i / 2` 次。
3. 累加求和（`i` 从 `1` 走到 `n - 1`）：
   - 总比较次数 `= (1/2) · (1 + 2 + ... + (n - 1))`
   - 代入等差数列求和公式 `1 + 2 + ... + (n - 1) = (1/2) · n(n - 1)`，得：
     **总比较次数 `= (1/2) · (1/2) · n(n - 1) = (1/4)n² - (1/4)n`**
4. 结论：当 `n` 较大时，`(1/4)n²` 主导增长趋势，因此插入排序的平均运行时间与 `n²` 同阶，属于**平方时间复杂度 `O(n²)`**。

### 4.2 快速排序平衡划分推导（迭代展开法）

假设列表元素随机分布，每次划分都“比较理想”，`below` 和 `above` 大约各占一半（各约 `n / 2` 个元素）。先计算**单层划分开销**：

- 切片 `li[1:]` 耗时线性 `O(n)`；
- 循环中对约 `n` 个元素执行 `append`（每次常数时间），耗时线性 `O(n)`；
- 返回时的列表拼接 `quicksort(below) + [pivot] + quicksort(above)` 也需要线性时间 `O(n)`。

三部分合并，单层非递归工作总共花费 **`c·n`**。而两个子问题各自递归处理一半规模，于是列出分治递推方程（设基准 `T(1) = d`）：

**`T(n) = 2T(n / 2) + c·n`**

利用迭代法逐轮展开：

1. **第 1 轮**：`T(n) = 2T(n / 2) + c·n`
2. **第 2 轮**：把 `T(n / 2) = 2T(n / 4) + c·(n / 2)` 代入上式：
   `T(n) = 2 · [2T(n / 4) + c·(n / 2)] + c·n = 4T(n / 4) + 2c·n`
3. **第 3 轮**：把 `T(n / 4) = 2T(n / 8) + c·(n / 4)` 代入上式：
   `T(n) = 4 · [2T(n / 8) + c·(n / 4)] + 2c·n = 8T(n / 8) + 3c·n`
4. **归纳第 `k` 轮通式**：
   **`T(n) = 2^k · T(n / 2^k) + k·c·n`**
5. **命中基准条件**：当子问题规模缩减到 `1` 时停止，即 `n / 2^k = 1` ⇔ `n = 2^k` ⇔ **`k = lg n`**。
6. **回代化简**：将 `k = lg n`、`2^k = n` 以及基准 `T(1) = d` 全部代回通式：
   **`T(n) = n·d + c·n lg n`**

由于 `c·n lg n` 在 `n` 增大时严格压倒线性项 `n·d`，快速排序在平均（平衡）情况下的时间复杂度为 **`T(n) = c · n lg n`（即 `O(n lg n)`）**。

<div class="worked-example" markdown="1">
<div class="example-label">精讲案例 2 · 为什么同一份 quicksort 遇到完全有序输入会退化成 O(n²)？</div>

如果把一个已经升序排列的列表 `[1, 2, 3, ..., n]` 直接交给 `pivot = li[0]` 的快速排序：

1. **每层划分失衡**：`pivot = 1` 比后面所有数都小，结果 **`below = []`（0 个元素）**，**`above = [2, 3, ..., n]`（`n - 1` 个元素）**！
2. **递推方程异变**：方程不再是 `2T(n/2) + c·n`，而是变成了上一讲精讲案例 3 的单枝线性缩减：
   `T(n) = T(0) + T(n - 1) + c·n` ≈ **`T(n - 1) + c·n`**
3. **退化结果**：共需展开 `n` 层（不再是 `lg n` 层！），各层开销相加为 `c·(n + (n - 1) + ... + 1) = c·n(n + 1)/2`，时间复杂度跌回 **`O(n²)`**，且在 Python 中只要 `n` 超过约 1,000 就会因递归栈过深而触发 `RecursionError`。

</div>

<details class="deep-dive">
<summary>深入解析：为什么教学版切片版 quicksort 依然快 600 倍？工程库还会做什么优化？</summary>

1. **量级决定胜负**：虽然教学版 `quicksort` 为了代码可读性付出了 `li[1:]` 与 `+` 拼接的内存拷贝常数代价（`c` 较大），但只要划分基本均衡，`lg(50,000) ≈ 15.6`，`n lg n` 仅约 `7.8 × 10⁵` 次基本操作；相比之下插入排序需要 `n² / 4 ≈ 6.25 × 10⁸` 次比较，量级差距达 **800 倍**，因此即使带上切片开销依然稳快 **605 倍**。
2. **工业级排序的三项典型优化**：
   - **改善枢轴选择**：改用 `random.choice` 随机选枢轴或“首、中、尾三数取中（Median-of-three）”，几乎消除有序输入触发 `O(n²)` 退化的概率；
   - **原地双指针划分（In-place Partition）**：用左右索引交换元素替代 `below`/`above` 新建列表，彻底省去 `O(n lg n)` 级别的内存分配；
   - **混合小数组切换**：当子数组长度降到阈值（例如 16 或 32）以下时，利用插入排序常数极小、对近有序序列接近 `O(n)` 的特性切回插入排序（Python 内置的 `list.sort()` 与 `sorted()` 采用的 **Timsort** 就结合了归并思想与插入排序）。

</details>
