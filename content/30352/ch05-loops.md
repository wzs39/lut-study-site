---
id: 30352/ch05-loops
course_id: '30352'
slug: ch05-loops
chapter: 第 4 章 循环
order: 5
archetype: stem
quality: handcrafted
title: ⑤ 循环与迭代
subtitle: Loops and Iteration
tldr: 掌握 for/while 选型、range 半开展开、循环不变量与终止变式、哨兵先判及 break/continue 陷阱。
prerequisites:
  - 掌握条件分支控制流与布尔表达式求值规则（第 4 讲）
  - 熟悉变量更新绑定、字符串序列遍历及基本整数取余运算（第 1–3 讲）
outcomes:
  - 根据已知有限枚举与状态依赖条件正确选择 for 或 while，并准确预测零次执行边界
  - 手工展开含正负步长的 range(start, stop, step) 序列，明确累加器初值 0 与累乘器初值 1
  - 运用循环不变量（Invariant）与有界递减变式（Variant）证明循环的正确性与终止性
  - 正确布置哨兵拦截、continue 前的状态推进及嵌套循环中的单层 break 退出范围
exam_points:
  - tier: must
    title: 循环可能执行零次，严禁依赖循环体内才首次绑定的变量
    detail: "当 `for x in \"\"` 或 `while n > 0:` 初始条件就为假时，循环体一次都不会执行。如果在循环结束之后才读取循环内部首次赋值的变量（如在循环后直接 `print(last_x)`），零次迭代情形会直接抛出 `NameError`。"
  - tier: must
    title: 累加初值 0、累乘初值 1，极值必须取首个有效样本而非 0
    detail: 求和初始化 `total = 0`（加法单位元），阶乘或序列连乘初始化 `prod = 1`（乘法单位元，初值 `0` 会导致结果恒为 `0`）。而寻找最大/最小值时必须初始化为 `None` 或首个有效元素，若初始化为 `0`，遇到全负数输入 `[-9, -3, -5]` 会错误返回 `0`！
  - tier: must
    title: 哨兵控制循环必须“先识别控制信号，再做类型转换与统计”
    detail: "以课程 `L4E4.py` 为例，当用 `\"-1\"` 或 `\"quit\"` 结束输入时，必须在调用 `float(score)` 前先判断 `if score == \"quit\": break`，否则一旦输入 `\"quit\"` 会在 `float()` 阶段立即抛出 `ValueError`。同时若首项就是哨兵，必须报告“无有效数据”而非伪造均值或极值 `0`。"
  - tier: must
    title: while 中使用 continue 前必须确保进度变量已完成更新
    detail: "`continue` 只跳过本轮剩余代码并直接回到条件检查（或 `for` 的下一项）。在 `while` 循环里如果把 `n += 1` 或下一次 `input()` 放在 `continue` 之后，命中 `continue` 后进度量停滞不前，会立刻陷入死循环。"
  - tier: warn
    title: break 只退出最近一层循环，三角嵌套总次数按求和计算
    detail: 内层循环里的 `break` 只跳出内层，外层仍会继续下一轮迭代。分析嵌套循环时间次数时不要见嵌套就喊 `n²`：课程 `L4E7.py` 九九表外层 `i=1..9`、内层 `j=1..i`，总迭代次数为 `1 + 2 + ... + 9 = 45` 次，而非 `81` 次。
  - tier: warn
    title: 读代码以实际更新为准，勿从 PDF 标题误判实现细节
    detail: 例如第 4 章文字讲义曾描述“从给定数递增直到能被 13 整除”，但配套脚本 `L4E5.py` 实际实现为每轮重新调用 `input()` 让用户重输直到输入 13 的倍数。分析源码务必逐行追踪变量更新与退出依据。
practice:
  - id: q1
    prompt: 打印 `1` 到 `30`（含两边端点）之间所有能被 `3` 整除但不能被 `6` 整除的整数，并说明为何 `range` 终点不能写成 `30`。
    hint: range(start, stop) 是半开区间不包含 stop；同时先检验每个步长为 3 的候选数是否能被 6 整除。
    answer: |
      ```python
      result = []
      for n in range(1, 31):
          if n % 3 == 0 and n % 6 != 0:
              result.append(n)
      print(result)
      ```

      输出 `[3, 9, 15, 21, 27]`。因为 `range(1, 30)` 只走到 `29` 会漏掉 `30` 本身（尽管 `30` 因能被 `6` 整除最终不输出，若题目换成“能被 3 整除”就会错漏边界），所以要覆盖到 `30` 必须写 `range(1, 31)`。也可以改用步长写法 `range(3, 31, 3)` 提高遍历效率。
  - id: q2
    prompt: 编写迭代版函数 `factorial(n)` 计算非负整数阶乘 `n!`，写出其循环不变量并说明 `n = 0` 与负数输入的处理机制。
    hint: 乘法单位元是 1；完成第 i 轮乘法后累加器恰好等于 i!，当 n = 0 时 range(1, 1) 为空直接返回初值 1。
    answer: |
      ```python
      def factorial(n):
          if not isinstance(n, int) or isinstance(n, bool) or n < 0:
              raise ValueError("expected a non-negative integer")
          result = 1
          for i in range(1, n + 1):
              result *= i
          return result

      print(factorial(0), factorial(1), factorial(5))
      ```

      输出 `1 1 120`。**循环不变量**：每轮开始检查下一个 `i` 之前，`result == (i - 1)!`（初始进入 `i = 1` 前 `result == 0! == 1`）；乘以 `i` 后维持 `result == i!`。当 `n = 0` 时 `range(1, 1)` 迭代零次，直接返回初值 `1`；`bool`（`isinstance(True, int)` 为真）及负数均在入口拒绝。
  - id: q3
    prompt: 编写 `count_vowels(text)` 统计字符串中大小写 ASCII 元音字母（`a, e, i, o, u`）的总数，并给出其循环不变量和空串测试结果。
    hint: 先用 `.lower()` 统一大小写后逐字符检查 `ch in "aeiou"`，计数器初值设为 0。
    answer: |
      ```python
      def count_vowels(text):
          count = 0
          for ch in text.lower():
              if ch in "aeiou":
                  count += 1
          return count

      print(count_vowels("AbC E"), count_vowels(""))
      ```

      输出 `2 0`。**循环不变量**：处理完前缀 `text[:k]` 后，`count` 精确等于该前缀内指定五个 ASCII 元音的总出现次数。若传入空字符串 `""`，循环体零次执行，安全返回初值 `0`（而 `y`、`ä` 等不计入，除非题目另有约定）。
  - id: q4
    prompt: 不使用冗余嵌套循环，用单个 `for` 循环打印 `height = 5` 行的居中星号金字塔（每行星号数为 `1, 3, 5, 7, 9`），写出第 `row` 行的前导空格数与星号数通项公式。
    hint: 设行号 row 从 1 遍历到 height，观察每行前导空格逐行少 1、星号每次多 2 的线性规律。
    answer: |
      ```python
      def pyramid(height):
          if not isinstance(height, int) or isinstance(height, bool) or height < 0:
              raise ValueError("expected a non-negative integer height")
          lines = []
          for row in range(1, height + 1):
              spaces = " " * (height - row)
              stars = "*" * (2 * row - 1)
              lines.append(spaces + stars)
          return lines

      for line in pyramid(5):
          print(line)
      ```

      第 `row` 行有 `height - row` 个前导空格（`4, 3, 2, 1, 0`）与 `2 * row - 1` 个星号（`1, 3, 5, 7, 9`）。利用字符串重复 `*` 即可用单重 `for` 清晰完成；`height == 0` 时返回空列表不打印任何行，负高度直接拒绝。
  - id: q5
    prompt: 编写 `bounds_before_zero(values)` 逐项扫描整数序列直到遇到哨兵 `0` 为止，返回 `0` 之前所有有效值的 `(最小值, 最大值)`。说明遇到 `[0]` 或全负数 `[-8, -2, -5, 0]` 时为何不能初始化极值为 `0`。
    hint: 遇到哨兵先 break，不把 0 混入统计；最小/最大值在遇到第一个非零有效样本时才赋初值，无样本返回 `(None, None)`。
    answer: |
      ```python
      def bounds_before_zero(values):
          smallest = largest = None
          for value in values:
              if value == 0:
                  break
              if smallest is None:
                  smallest = largest = value
              else:
                  if value < smallest:
                      smallest = value
                  if value > largest:
                      largest = value
          return smallest, largest

      print(bounds_before_zero([-8, -2, -5, 0, 100]))
      print(bounds_before_zero([0]))
      ```

      输出 `(-8, -2)` 与 `(None, None)`。如果把 `largest` 错初始化为 `0`，遇到全负数 `[-8, -2, -5]` 就会错算出最大值 `0`；若首项就是哨兵 `0` 或序列为空，`smallest` 保持 `None`，如实报告“无有效数据”而非伪造极值 `0`。
  - id: q6
    prompt: "找出下面用 `while` 打印 `1` 到 `5` 奇数的代码为什么会卡死，并写出两种正确的修复方式：`n = 0; while n < 5: if n % 2 == 0: continue; print(n); n += 1`。"
    hint: 追踪当 `n = 0` 时程序走到 `if n % 2 == 0:` 后跳过了哪一行关键语句。
    answer: |
      当 `n = 0` 时，`0 % 2 == 0` 为真，程序立刻执行 `continue` 跳回 `while n < 5:`——结果末行的 `n += 1` 被永远绕过！`n` 停死在 `0`，造成无限循环。

      **修复方案 A（把状态更新提到 `continue` 之前，如 `L4E6.py` 思路）**：

      ```python
      n = 0
      while n < 5:
          n += 1
          if n % 2 == 0:
              continue
          print(n)   # 依次输出 1, 3, 5
      ```

      **修复方案 B（用正向条件消除 `continue`）**：改为 `if n % 2 != 0: print(n)` 后在分支外统一执行 `n += 1`。
glossary:
  - en: Iteration
    zh: 迭代 / 单轮循环执行
    note: 循环体从头到尾完整执行一次的过程；若入口条件为假则迭代零次
  - en: Iterable
    zh: 可迭代对象
    note: 能用 for x in obj 逐项产出元素的对象（如 str、list、range、文件行迭代器）
  - en: range(start, stop, step)
    zh: 半开整数序列生成器
    note: 从 start 起按 step 步进生成不含 stop 的惰性整数序列；正步长需 start < stop，负步长需 start > stop
  - en: Accumulator
    zh: 累加 / 累积状态变量
    note: 跨轮次汇总结果的变量，加法初值用 0，乘法初值用 1，字符串拼接初值用 ""
  - en: Loop Invariant
    zh: 循环不变量
    note: 在每次循环条件检查点都成立的逻辑关系，配合初始化与保持性证明算法为什么算得对
  - en: Loop Variant
    zh: 循环变式量（终止进展量）
    note: 每次迭代严格单调减小且有下界的整数度量，用来严格证明循环不会无限执行
  - en: Sentinel Value
    zh: 哨兵值
    note: 用于通知循环停止读取的特殊控制输入（如 "-1"、"quit" 或 0），必须先判断再统计
  - en: break / continue
    zh: 跳出当前层循环 / 跳过本轮余下语句
    note: break 仅终止最近一层循环；continue 直接跳至下一轮循环条件检查
  - en: Nested Loop
    zh: 嵌套循环
    note: 循环体内包含另一层循环（如矩阵行/列遍历或下三角九九表），break 只作用于最内层
sources:
  - file: Chapter 4 - Part 1 - Loop Theory.pdf
    pages: "1–5"
    note: 重复计算的抽象、while 与 for 的概念模型及终止条件必要性
  - file: Chapter 4 - Part 2 - For Loop.pdf
    pages: "1–6"
    note: 遍历序列与 range(start, stop, step) 正负步长半开区间规则
  - file: Chapter 4 - Part 3 - While Loop.pdf
    pages: "1–5"
    note: 条件驱动循环、状态更新位置与哨兵退出设计
  - file: Chapter 4 - Part 4 - Controlling Loops.pdf
    pages: "1–6"
    note: break、continue 与 while True 无限循环退出策略
  - file: Chapter 4 - Part 5 - Nested For.pdf
    pages: "1–4"
    note: 双重循环结构、换行位置与九九乘法表三角形次数分析
  - file: 10_Chapter 4_1_Chapter 4 Code Examples_L4E1.py – L4E7.py
    pages: "1"
    note: 大写提取（L4E1）、列表遍历（L4E2）、range 累算（L4E3）、"-1" 哨兵（L4E4）、13 倍数重输（L4E5）、continue（L4E6）、乘法表（L4E7）
---

学会了分支之后，程序已经能“做选择”，但面对成百上千条成绩、未知长度的用户输入或二维乘法表，手写重复代码毫无可能。第 4 章系统建立**`for` 枚举循环**与 **`while` 状态循环**的选型准则，借助**循环不变量（Invariant）**与**终止变式量（Variant）**证明循环“既算得对又能停”，并彻底消除哨兵转换顺序与 `continue` 死循环两类高频故障。

---

## 1. for 枚举序列与 range 半开区间展开

选 `for` 还是 `while`，绝不看代码谁短谁长，而看循环结束的依据：**已知有限可迭代对象或确定次数时用 `for`；依赖运行时动态状态或外部哨兵决定何时停止时用 `while`**。

`for item in iterable:` 直接把元素本身交给你（对应课程 `L4E1.py` 筛出句子中所有大写字母、`L4E2.py` 遍历列表）。当需要连续整数或等差步长时，使用 **`range(start, stop, step)`**：

- **半开不包含 `stop`**：`range(1, 6)` 产出 `1, 2, 3, 4, 5`；想要把 `100` 也包含进求和（如 `L4E3.py`），终点必须写 `101`（或表达意图更清晰的 `100 + 1`）。
- **步长方向必须与端点一致**：正步长需要 `start < stop`，负步长需要 `start > stop`；方向拧反时（如 `range(5, 0)` 默认步长 `+1`）不会报错，而是产出**零次迭代的空序列**！

```python
# 课程 L4E3.py：累加 1..100（初值 0）与奇数逆序累乘 11*9*...*1（初值 1）
seq_sum = 0
for i in range(1, 100 + 1):
    seq_sum += i

seq_mul = 1
for i in range(11, 0, -2):
    seq_mul *= i

print(seq_sum, seq_mul)           # 5050 10395
print(list(range(5, 0)))          # []（起点高于终点且默认步长 +1 -> 零次迭代）
```

需要同时小心“零次迭代后遗症”：若某个变量只在循环内部才第一次赋值，一旦传入空字符串 `""` 或空序列，循环体一次也不走，循环结束后再读取该变量就会抛出 `NameError`。所有结果变量与累加器必须在循环**之前**初始化好（累加初值 `0`，累乘初值 `1`，最大/最小值初值 `None`）。

---

## 2. 循环控制流：哨兵、break 与 continue 陷阱

在 **`while`** 循环中，程序每轮先检查条件，为真才进入循环体，因此它同样可能执行零次。工程上最棘手的三个控制流陷阱都集中在 `while` 里：

<figure class="diagram">
<svg viewBox="0 0 860 320" width="100%" role="img" aria-label="while 循环控制流图：展示初始化状态、条件判断、主体计算、状态推进回边以及 break 立即跳出与 continue 跳过本轮回检的差异">
  <defs>
    <marker id="arr-ch5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-ch5-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--warn)"/>
    </marker>
    <marker id="arr-ch5-bad" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--bad)"/>
    </marker>
  </defs>
  <rect x="16" y="16" width="828" height="288" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="430" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">while 控制流闭环：哨兵、状态推进与 break / continue 路径对比</text>
  <!-- Left column nodes -->
  <rect x="40" y="64" width="184" height="44" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="132" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">1. 初始化（含累加器）</text>
  <rect x="40" y="142" width="184" height="50" rx="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="132" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">2. 检查条件 / 哨兵</text>
  <text x="132" y="182" text-anchor="middle" font-size="10.5" fill="var(--ink)">不变量在此处恒成立</text>
  <rect x="40" y="232" width="184" height="48" rx="8" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="132" y="260" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ok)">条件为假：退出循环</text>
  <line x1="132" y1="108" x2="132" y2="138" stroke="var(--accent)" stroke-width="1.6" marker-end="url(#arr-ch5)"/>
  <line x1="132" y1="192" x2="132" y2="228" stroke="var(--accent)" stroke-width="1.6" marker-end="url(#arr-ch5)"/>
  <text x="148" y="214" font-size="11" font-weight="700" fill="var(--ok)">False</text>
  <!-- Right column: loop body -->
  <rect x="310" y="76" width="230" height="52" rx="8" fill="var(--surface-alt)" stroke="var(--accent)"/>
  <text x="425" y="99" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">3A. 推进状态（先于 continue!）</text>
  <text x="425" y="117" text-anchor="middle" font-size="10.5" fill="var(--ink)">如 n += 1 或读取下一条文本</text>
  <rect x="310" y="156" width="230" height="52" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="425" y="179" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">3B. 过滤 / 哨兵检查</text>
  <text x="425" y="197" text-anchor="middle" font-size="10.5" fill="var(--muted)">if 哨兵: break | if 跳过: continue</text>
  <rect x="310" y="234" width="230" height="46" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="425" y="261" text-anchor="middle" font-size="12" font-weight="600" fill="var(--ink)">3C. 执行本轮核心统计计算</text>
  <!-- Connectors -->
  <path d="M 224 167 L 266 167 L 266 102 L 306 102" fill="none" stroke="var(--accent)" stroke-width="1.6" marker-end="url(#arr-ch5)"/>
  <text x="275" y="96" font-size="11" font-weight="700" fill="var(--accent)">True</text>
  <line x1="425" y1="128" x2="425" y2="152" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arr-ch5)"/>
  <line x1="425" y1="208" x2="425" y2="230" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arr-ch5)"/>
  <!-- Loop back arrow -->
  <path d="M 310 257 L 284 257 L 284 64 L 180 64 L 180 138" fill="none" stroke="var(--muted)" stroke-width="1.3" stroke-dasharray="4 3" marker-end="url(#arr-ch5)"/>
  <!-- Side callouts for continue & break -->
  <rect x="580" y="76" width="242" height="88" rx="8" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="701" y="100" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">continue 路径（跳过 3C）</text>
  <text x="701" y="122" text-anchor="middle" font-size="11" fill="var(--ink)">直接折返第 2 步检查条件</text>
  <text x="701" y="142" text-anchor="middle" font-size="11" fill="var(--bad)">若把 3A 放在 3B 之后 → 死循环！</text>
  <line x1="540" y1="172" x2="576" y2="128" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arr-ch5-warn)"/>
  <rect x="580" y="192" width="242" height="88" rx="8" fill="var(--bad-soft)" stroke="var(--bad)"/>
  <text x="701" y="216" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bad)">break 路径（立即终止）</text>
  <text x="701" y="238" text-anchor="middle" font-size="11" fill="var(--ink)">跳出当前最近一层循环，不执行 3C</text>
  <text x="701" y="258" text-anchor="middle" font-size="11" fill="var(--ink)">嵌套循环中外层仍继续运行</text>
  <line x1="540" y1="188" x2="576" y2="228" stroke="var(--bad)" stroke-width="1.5" marker-end="url(#arr-ch5-bad)"/>
</svg>
<figcaption>控制流决定顺序：状态更新（3A）必须立于 continue 之前；哨兵判断（3B）必须立于数值转换与统计之前。</figcaption>
</figure>

1. **哨兵先判，绝不混入统计**：课程 `L4E4.py` 用 `score != "-1"` 读取输入并在内部先检验 `if score == "-1":` 再执行 `elif float(score) >= 50:`。一旦先 `float(score)` 后检查 `"quit"`，程序直接崩溃；而若把 `0` 或 `-1` 误当成正常成绩一起求最小/最大值，统计结果也会瞬间污染。
2. **`continue` 前先更新进度**：在 `for` 循环（如 `L4E6.py` 过滤奇数）中，迭代步进由 `for` 自动接管，`continue` 不会死循环；但手写 `while` 时，`n += 1` 必须位于 `continue` 之前（否则永远原地踏步）。
3. **`break` 只退最近一层**：嵌套循环内层的 `break` 不会把外层一起带出去。需要一次跳出多层时，应将其封装成函数并直接 `return`。

<details class="deep-dive" markdown="1">
<summary>深水推导：哨兵“首项退出”与全负集极值初始化的双重隐蔽故障</summary>

1. **为什么寻找最大/最小值不能写 `largest = 0`？** 当测试数据全部是负数（例如芬兰冬季零下气温 `[-15, -4, -9]`）时，`0` 比所有实际样本都大，循环结束后 `largest` 纹丝不动返回 `0`——一个根本不在数据里的幽灵值。
2. **为什么首位就是哨兵不能返回 `0`？** 若用户一上来就输入结束信号 `0` 或空列表 `[]`，任何有效数据都未曾进入统计。正确解法是初始化 `smallest = largest = None`，在收到第一个有效非哨兵数据时再同时赋值为 `value`，最终调用方通过判断 `is None` 区分“没有样本”与“真值为零”。

</details>

---

## 3. 循环正确性与终止性的两步形式化证明

用一两个小例子跑通循环并不代表代码对所有输入都成立。计算机科学评估任何循环依赖两张互补的证明：

- **循环不变量（Loop Invariant）证明“算得对”**：找出一个在**每次进入循环条件检查点都成立**的断言。三步验证：
  1. **初始化（Initialization）**：进入第 1 轮前成立（例如求和 `n = 4` 前 `total = 0` 恰好等于空前缀之和）；
  2. **保持性（Maintenance）**：假设本轮前关系成立，执行一轮更新后对下一轮仍然成立（已知 `total` 是 `1..(i-1)` 之和，加上 `i` 后恰是 `1..i` 之和）；
  3. **终止导出结论（Termination）**：当退出循环时（`i` 耗尽到 `n`），不变量直接保证 `total` 等于 `1..n` 之和。

| 轮次检查点 | 已处理项 | 累加器 `total` | 不变量含义验证 |
| :--- | :--- | :--- | :--- |
| **第 1 轮前** | 空前缀 | `0` | 空序列之和为 `0`（成立） |
| **完成 `i = 1`** | `1` | `1` | `1` 之和（成立） |
| **完成 `i = 2`** | `1, 2` | `3` | `1 + 2 = 3`（成立） |
| **完成 `i = 3`** | `1, 2, 3` | `6` | `1 + 2 + 3 = 6`（成立） |
| **完成 `i = 4`** | `1, 2, 3, 4` | `10` | `i` 耗尽，得出 `1..4` 精确总和（成立） |

- **终止变式量（Loop Variant）证明“一定停”**：对于有限 `range`，序列长度固定必然耗尽；而对于 `while` 循环，必须指明一个**非负整数进展量**，每轮迭代后严格减少至少 `1` 且受下界 `0` 约束。注意像 `while True:` 等待用户最终输入 `13` 倍数（`L4E5.py`）属于**依赖外部输入的条件退出**，程序本身没有逻辑终止证明——只能断言“只要用户终究输入 13 的倍数才会停止”。

<details class="deep-dive" markdown="1">
<summary>深水推导：对照 L4E5.py 实码与讲义文字差异，构造不小于 start 的 13 倍数终止证明</summary>

1. **源码核验提醒**：第 4 章 PDF 文字将示例描述为“不断递增直到被 13 整除”，但实际附件 `L4E5.py` 则是每轮反复调用 `int(input(...))` 等待用户猜中 13 的倍数。阅读工程资料时，永远以代码内实际的赋值语句为准。
2. **递增版本的数学终止保证**：若按照 PDF 文字实现函数 `next_multiple_of_13(start)`：初始 `n = start`，只要 `n % 13 != 0` 就执行 `n += 1`。为什么它绝不会死循环？考虑非负整数变式 **`V = (-n) % 13`**（即距离下一个 13 倍数的正余步数）：最初 `1 <= V <= 12`，每轮 `n` 加 `1` 使 `V` 严格减 `1`，至多 `12` 步必跌至 `0`（此时 `n % 13 == 0` 触发退出）。

</details>

---

## 4. 嵌套循环迭代数分析与综合实战

在分析双重或多重嵌套循环时，千万不要看到两个 `for` 就脱口而出 `n²`——必须逐行看清内层边界是否依赖外层变量：

- **方形全嵌套**（内层始终跑 `n` 次）：总次数为 `n × n = n²`（见第 13 章平方增长率）。
- **下三角嵌套**（课程 `L4E7.py` 九九乘法表）：外层 `i` 走 `1..9`，内层 `j` 仅走 `1..i`，实际乘法项数是 **`1 + 2 + ... + 9 = 9 × 10 / 2 = 45`** 次，接近方阵的一半而非 `81` 次！打印表格时，内层用 `end="\t"` 同行输出，外层结尾放 `print()` 完成一行一换。

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 实现 next_multiple_of_13(start) 并验证正、零、负三类边界</div>

**问题**：给定任意整数 `start`（可正、可负、可恰好整除 `13`），编写函数返回不小于 `start` 的最小 `13` 的倍数。写出其循环不变量、变式量并测试 `start = 14, 26, -14`。

```python
def next_multiple_of_13(start):
    n = start
    while n % 13 != 0:
        n += 1
    return n

for s in [14, 26, -14, -13]:
    print(f"start={s:>3} -> {next_multiple_of_13(s)}")
```

**追踪与解析**：

1. **输出**：`14 -> 26`、`26 -> 26`、`-14 -> -13`、`-13 -> -13`。
2. **不变量与边界**：循环期间始终保持 `n >= start`，且区间 `[start, n - 1]` 内的全部整数都不是 `13` 的倍数。当 `start = 26` 或 `-13` 时，入口条件 `n % 13 != 0` 一上来就为假（零次执行），正确直接返回原值；当 `start = -14` 时，递增 `1` 次到达 `-13`（因为 `-13 >= -14` 且 `-13 % 13 == 0`），不会错算成 `-26`。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 实现课程 L4E7.py 下三角乘法表并统计总执行步数</div>

**问题**：复现 `L4E7.py` 的 9 行下三角乘法表打印逻辑，同时用计数器实测总内层执行次数以验证等差数列公式 `n(n + 1) / 2`。

```python
total_steps = 0
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{i}*{j}={i * j}", end="\t")
        total_steps += 1
    print()

print("total inner steps:", total_steps)
```

**追踪与解析**：屏幕上逐行打印 `1*1=1` 到 `9*1=9 ... 9*9=81` 的整齐下三角矩阵；末尾输出 `total inner steps: 45`（`1 + 2 + ... + 9 = 45`）。注意如果把 `print()` 误缩进进内层，会导致每个算式占一行破坏矩阵布局；如果忘写外层结尾的 `print()`，所有 45 个式子会全部粘在一条横线上。

</div>

---

## 5. 自检与调试方法清单

写完任何包含 `for` 或 `while` 循环的程序后，立刻按以下五点做边缘压力测试：

1. **确认选型与半开边界**：计数遍历选 `for + range`；需包含终点 `n` 时写法写作 `n + 1`，倒序检查负步长。
2. **检查初始化与零次执行**：所有计数器/极值变量在循环外初始化；尝试喂入空串 `""`、空列表 `[]` 或直接满足退出条件的起点值，确认不会报 `NameError`。
3. **哨兵先判、全负验极值**：哨兵值绝不先强转 `float`/`int` 也不计入均值或极值；测试全负数序列确保没有写死初值 `0`。
4. **审查 `while` 中的 `continue` 与 `break`**：确认每个 `continue` 前面都已经更新了进度变量，且确认 `break` 是否需要退出外层。
5. **纸上推演 0 轮、1 轮与 2 轮**：写出前两轮每条语句后的变量状态与变式递减值，再用真实输入对比验证。
