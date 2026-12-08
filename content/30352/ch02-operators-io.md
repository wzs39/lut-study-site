---
id: 30352/ch02-operators-io
course_id: '30352'
slug: ch02-operators-io
chapter: 第 1 章 入门：类型、运算与输入输出
order: 2
archetype: stem
quality: handcrafted
title: ② 运算符、输入输出与 f-string
subtitle: Arithmetic, Booleans, Input/Output and f-strings
tldr: 掌握七类算术与商余规则、优先级与右结合乘方、短路保护及 input/f-string 边界分离。
prerequisites:
  - 理解 Python 变量绑定模型与 int、float、str、bool 四类基础数据类型（第 1 讲）
  - 熟悉 print()、type() 与显式类型转换的基本用法
outcomes:
  - 独立区分 /（实数除）与 //（向下取整除），并用商余恒等式验算负数整除与取余结果
  - 依据优先级与乘方右结合规律（如 -2 ** 2 与 2 ** 3 ** 2）手算任意复合算术表达式
  - 搭建“input() 读取 → 校验 → 类型转换 → 运算 → f-string 格式化显示”的防崩溃数据管道
  - 正确运用链式比较、布尔逻辑优先级与短路求值规则防止零除及未定义异常
exam_points:
  - tier: must
    title: / 永远返回 float，// 向负无穷取整而非向零截断
    detail: 在 Python 3 中，`9 / 3` 的结果也是 `3.0`（`float`），绝不是“能否除尽决定类型”。`//` 执行向下取整（Floor Division）：`-3 // 2` 得 `-2`（向负无穷），而非 C/Java 的向零截断 `-1`；此外 `2 ** -1` 产生 `0.5`（`float`），不可断言两个 `int` 运算必得 `int`。
  - tier: must
    title: 负数商余恒等式 a == (a // b) * b + (a % b)
    detail: 取余 `%` 必须与向下取整 `//` 配套验算。以 `-17` 与 `5` 为例：`-17 // 5 == -4`，故 `-17 % 5 == -17 - (-4) * 5 == 3`。当余数非零时，Python 中余数符号永远与除数 `b` 一致，而 `a % -5` 会得到负数余数。
  - tier: must
    title: 优先级体系与 ** 右结合性（-2 ** 2 vs (-2) ** 2）
    detail: 运算符优先顺序：括号 `()` > 乘方 `**` > 正负号 `+x`/`-x`（在右侧时例外）> `*` `/` `//` `%` > `+` `-` > 比较符 > `not` > `and` > `or`。同级多数左结合，唯独 `**` **右结合**：`2 ** 3 ** 2 == 2 ** 9 == 512`；`-2 ** 2` 等价于 `-(2 ** 2) == -4`。
  - tier: must
    title: 短路求值保护必须前置（x != 0 and 10 / x > 0.3）
    detail: "`and` 遇假即停，`or` 遇真即停。防零除保护条件必须放在左侧：`x != 0 and 10 / x > 0.3` 在 `x == 0` 时直接短路返回 `False`；若写成 `10 / x > 0.3 and x != 0` 则先触发 `ZeroDivisionError`。"
  - tier: warn
    title: input() 与 f-string 均产出 str，:% 自动乘 100
    detail: "`input()` 剥离末尾换行后恒返回 `str`，必须先校验并转换才能参与数值运算；`f\"{x:.2f}\"` 生成的同样是显示用 `str`，不会改变原变量 `x` 的数值。百分比格式 `f\"{0.876:.1%}\"` 会自动乘以 `100` 得 `\"87.6%\"`，切勿预先手动 `* 100`。"
  - tier: warn
    title: f-string 格式化不保证十进制中点任意财务舍入
    detail: "`f\"{val:.2f}\"` 对大多数小数执行四舍六入五成双的显示舍入，但受 IEEE 754 二进制浮点表示近似影响，某些十进制中点（如 `2.675`）格式化为 `:.2f` 可能显示为 `2.67`。展示文本不能反过来替代内部精确值继续计算。"
practice:
  - id: q1
    prompt: 不运行代码，手工计算 `17 // 5`、`17 % 5`、`-17 // 5`、`-17 % 5` 与 `17 % -5` 的结果，并用商余恒等式逐一验算。
    hint: 先确定每组商向负无穷方向取整的结果，再套用 r = a - (a // b) * b 算出余数并检查余数与除数符号是否一致。
    answer: |
      ```python
      for a, b in [(17, 5), (-17, 5), (17, -5)]:
          q, r = a // b, a % b
          print(f"{a} // {b} = {q}, {a} % {b} = {r}, check = {q * b + r}")
      ```

      结果与验算：① `17 // 5 = 3`，`17 % 5 = 2`（`3 * 5 + 2 = 17`）；② `-17 / 5 = -3.4`，向下取整得 `-17 // 5 = -4`，余数 `-17 - (-4) * 5 = 3`（与正除数 `5` 同号）；③ `17 / (-5) = -3.4`，向下取整得 `17 // -5 = -4`，余数 `17 - (-4) * (-5) = -3`（与负除数 `-5` 同号）。
  - id: q2
    prompt: 手工写出表达式 `4 / 2 * 2 ** 3 - 2`、`-2 ** 2`、`(-2) ** 2` 与 `2 ** 3 ** 2` 的求值顺序和最终类型。
    hint: 记住乘方 `**` 是右结合，且在没有括号时优先级高于一元负号 `-`。
    answer: |
      ```python
      print(4 / 2 * 2 ** 3 - 2)
      print(-2 ** 2, (-2) ** 2, 2 ** 3 ** 2)
      ```

      ① `4 / 2 * 2 ** 3 - 2`：先算 `2 ** 3 = 8`，再同级从左到右算 `4 / 2 = 2.0`（`float`）、`2.0 * 8 = 16.0`、最后减 `2` 得 `14.0`（`float`）；② `-2 ** 2` 先算乘方再取负得 `-4`（`int`）；③ `(-2) ** 2` 先算括号得 `4`（`int`）；④ `2 ** 3 ** 2` 右结合先算 `3 ** 2 = 9`，再算 `2 ** 9 = 512`（`int`）。
  - id: q3
    prompt: 将浮点比率 `ratio = 0.876` 与金额 `price = 1234.567` 分别格式化输出为 `87.6%` 与 `$1,234.57`，并判断执行格式化后 `ratio == 87.6` 或 `price == 1234.57` 是否为真。
    hint: 在格式说明符中，`:.1%` 会自动将小数乘以 100 并加 `%` 号；千分位逗号 `,` 写在 `.2f` 之前。
    answer: |
      ```python
      ratio = 0.876
      price = 1234.567
      s_ratio = f"{ratio:.1%}"
      s_price = f"${price:,.2f}"
      print(s_ratio, s_price)
      print(ratio == 87.6, price == 1234.57)
      ```

      第一行输出 `87.6% $1,234.57`，第二行输出 `False False`。f-string 仅产出展示用字符串，既没有把 `ratio` 变成 `87.6`，也没有修改 `price` 内部保留的 `1234.567` 精度。切忌先写 `ratio * 100` 再套 `:.1%`，否则会错误放大成 `8760.0%`。
  - id: q4
    prompt: 写一段先读取两个整数 `a` 和 `b`、在拒绝零除的前提下输出整除商与余数的程序，并分析分别输入 `17, 5`、`-17, 5` 与 `17, 0` 时的输出。
    hint: "`input()` 返回字符串必须先转 `int`，在执行 `//` 和 `%` 前先用 `if b == 0:` 拦截零除风险。"
    answer: |
      ```python
      def safe_divmod(a, b):
          if b == 0:
              return "Error: divisor cannot be 0"
          return f"quotient={a // b}, remainder={a % b}"

      print(safe_divmod(17, 5))
      print(safe_divmod(-17, 5))
      print(safe_divmod(17, 0))
      ```

      实际交互时先读 `a = int(input("a: "))`、`b = int(input("b: "))` 后传入校验。输出依次为 `quotient=3, remainder=2`、`quotient=-4, remainder=3` 与 `Error: divisor cannot be 0`。若用户输入 `"abc"` 或 `"3.5"`，将在 `int()` 转换阶段直接触发 `ValueError`（第 11 讲用 `try/except` 捕获）。
  - id: q5
    prompt: 已知变量 `a = True`、`b = False`，而变量 `c` 从未定义。判断以下四句分别输出什么还是抛出 `NameError`：`print(a or c)`、`print(b and c)`、`print(b or c)`、`print(a and c)`。
    hint: 分别检验每条语句在算完左侧后，整条逻辑表达式的真假是否已经彻底锁定。
    answer: |
      ① `a or c`：左侧 `a` 为 `True`，`or` 只要有一个真就必定为真，因此**短路跳过 `c`**，安全输出 `True`；② `b and c`：左侧 `b` 为 `False`，`and` 只要有一个假就必定为假，**短路跳过 `c`**，输出 `False`；③ `b or c`：左侧为 `False` 无法定论，必须继续求右侧 `c`，抛出 `NameError`；④ `a and c`：左侧为 `True` 无法定论，继续求右侧 `c`，同样抛出 `NameError`。
  - id: q6
    prompt: 写一个单行布尔表达式，同时判定整数 `n` 满足“是偶数且严格大于 10”或“恰好等于 0”；并说明为什么不能漏写第二个操作数 `n`（如写成 `n % 2 == 0 and > 10`）。
    hint: "`and` 优先级高于 `or`，建议给组合分支显式加上括号；每个比较运算符左右两侧都必须有完整表达式。"
    answer: |
      ```python
      for n in [0, 8, 10, 11, 12]:
          ok = (n % 2 == 0 and n > 10) or n == 0
          print(n, ok)
      ```

      输出 `0 True`、`8 False`、`10 False`、`11 False`、`12 True`。虽然 `and` 优先级天然高于 `or`，显式加括号 `( ... ) or n == 0` 能大幅提升可读性。若误写为 `n % 2 == 0 and > 10`，由于 `>` 左侧缺少操作数，直接触发 `SyntaxError`；而误写为 `n == 0 or 12` 更是经典逻辑 bug——因为非零数字 `12` 恒为真，会导致整个表达式永远返回真值！
glossary:
  - en: True Division (/)
    zh: 实数除法
    note: Python 3 中始终返回 float 结果（即使 9 / 3 也得 3.0），除数为 0 时抛出 ZeroDivisionError
  - en: Floor Division (//)
    zh: 向下取整除
    note: 将商向负无穷方向舍入到最近整数；含浮点操作数时返回 float（如 -3 // 2 == -2，5.0 // 2 == 2.0）
  - en: Modulo (%)
    zh: 取余运算符
    note: 与 // 联立满足 a == (a // b) * b + (a % b)，余数非零时永远与除数 b 同号
  - en: Right Associativity
    zh: 右结合性
    note: 乘方运算符 ** 同级连续出现时从右向左分组求值，如 2 ** 3 ** 2 等价于 2 ** (3 ** 2)
  - en: Short-circuit Evaluation
    zh: 短路求值
    note: and 遇假值、or 遇真值时立即停止计算右侧表达式，常用于把保护条件写在左侧避免错误
  - en: Chained Comparison
    zh: 链式比较
    note: 支持 0 <= x <= 100 等价于 (0 <= x) and (x <= 100)，但 x 仅求值一次
  - en: Truthiness
    zh: 真值测试规则
    note: 空字符串 ""、数字 0、空容器 [] 与 None 为假值；其余非空对象（包括 "False"）均为真值
  - en: f-string
    zh: 格式化字符串字面量
    note: 以 f"..." 开头，在花括号 {expr:spec} 内求值并按格式说明符生成展示用 str
  - en: Format Specifier
    zh: 格式说明符
    note: 冒号后控制小数位（.2f）、千分位（,.2f）、百分比（.1%）、补零（06d）与进制（b/x）的规则串
sources:
  - file: Arithmetic_operations.pdf
    pages: "1–14"
    note: 七大算术运算符、混合 int/float 传染规则、/ 与 // 对比、优先级与括号规范
  - file: Bool.pdf
    pages: "1–5"
    note: 比较运算符、链式比较、bool 类型与真值判断规则
  - file: Boolean_operators.pdf
    pages: "1–6"
    note: and / or / not 真值表、逻辑运算优先级及短路求值行为
  - file: Input_output.pdf
    pages: "1–9"
    note: input() 返回 str 规则与转换时机、多参数 print() 输出控制
  - file: F-strings.pdf
    pages: "1–7"
    note: f-string 表达式求值、小数保留、千分位与百分比格式说明
  - file: 09_Chapter 3_1_Chapter 3 Code Examples_Example1.py / Example3.py / Example4.py
    pages: "1"
    note: 链式比较、组合布尔条件与短路防未定义变量示例源码
---

程序真正的起点，是把外部世界的原始按键文本变成计算机内部可计算的数据，再把精确算出的数值按人类习惯格式化输出。这一讲围绕**算术演算规则**、**逻辑与短路防线**以及**`input()` 到 f-string 的双边界隔离**三条主线展开，彻底扫清 `/` 与 `//` 混淆、负数取余算错、乘方负号优先级误判和格式化污染原值的常见失误。

---

## 1. 算术运算符、负数商余与优先级轨迹

Python 提供七种基础算术运算符，各自对操作数类型与取整方向有着严格契约：

| 运算符 | 名称与数学含义 | 返回类型规则 | 必查边界与经典反直觉例 |
| :--- | :--- | :--- | :--- |
| `+` `-` `*` | 加法、减法、乘法 | 全 `int` 得 `int`；含 `float` 得 `float` | `str` 的 `+` 拼接、`*` 重复与数值语义完全不同 |
| `/` | 实数除法（True Division） | **永远返回 `float`** | `9 / 3 == 3.0`，整除时也不会退回 `int` |
| `//` | 向下取整除（Floor Division） | 全 `int` 得 `int`；含 `float` 得 `float` | 向负无穷取整：`-3 // 2 == -2`，`5.0 // 2 == 2.0` |
| `%` | 与 `//` 配套的余数（Modulo） | 同操作数类型规则，受除数符号约束 | 恒等式 `a == (a // b) * b + (a % b)`，`-17 % 5 == 3` |
| `**` | 乘方（Exponentiation） | 指数为负时常得 `float` | `2 ** -1 == 0.5`；**右结合**且优先于左侧一元负号 |

注意原讲义导言曾笼统概括“两个 `int` 运算总是返回 `int`”，这一简化不能覆盖实数除法 `/` 与负指数 `** -1` 的真实行为——只要涉及 `/` 或负指数，两个整数照样产出 `float`。

```python
print(9 / 3, 9 // 3, 5.0 // 2)   # 3.0 3 2.0
print(-3 // 2, -3 % 2, 2 ** -1)  # -2 1 0.5
print(2 ** 3 ** 2)               # 512 (等价于 2 ** (3 ** 2))
print(-2 ** 2, (-2) ** 2)        # -4 4 (-2**2 等价于 -(2**2))
```

当多类运算符混合出现时，务必按**括号 `()` → 乘方 `**`（右结合）→ 一元正负号 `+x` `-x` → 乘除整除取余 `*` `/` `//` `%`（左结合）→ 加减 `+` `-`（左结合）**的层级逐步化简。唯一需要注意的角落是：**负号紧贴在 `**` 左侧时优先级低于 `**`**（`-2 ** 2 == -4`），但出现在 `**` 右侧时可以直接修饰指数（`2 ** -3 == 0.125`）。拿不准时直接显式加括号，既防错又利于阅读。

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么 Python 的 -17 // 5 等于 -4、-17 % 5 等于 3（对比 C/Java 向零截断）？</summary>

1. **两种整除流派的分歧**：在 C、C++ 或 Java 中，整数除法向零截断（Truncated Division），于是 `-17 / 5` 商 `-3`、余 `-2`（余数与被除数 `-17` 同号）。而 Python 设计师选择了**向负无穷取整（Floor Division）**：因为 `-17 / 5 = -3.4`，数轴上不超过 `-3.4` 的最大整数是 **`-4`**，于是 `-17 // 5 == -4`。
2. **余数必须维持商余恒等式**：为了保证在任何整数域上 `a == (a // b) * b + (a % b)` 恒成立，代入 `a = -17, b = 5, q = -4` 立即解得 `r = -17 - (-4) * 5 = +3`。这带来一个极其有用的工程性质：无论被除数是正还是负，只要除数 `m` 为正，余数 `x % m` 永远落在 `[0, m - 1]` 区间内——例如计算星期几偏移或秒数归位（`-1 % 60 == 59`）时绝不会突然冒出负数下标。

</details>

---

## 2. 输入转换与 f-string 输出双边界

构建任何交互式数值程序，都必须严格分离**外部文本世界**与**内部计算世界**。`input()` 函数向用户展示提示词、等待回车并去掉末尾换行符，但它**只返回 `str` 类型，绝不会自动猜测你是想输入整数还是小数**。

<figure class="diagram">
<svg viewBox="0 0 860 300" width="100%" role="img" aria-label="展示输入与输出五阶段安全管道：input 返回 str、显式类型转换与合法性校验、算术核心计算、f-string 生成格式化文本而不污染原变量，以及下方短路防零除逻辑分支">
  <defs>
    <marker id="arr-ch2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-ch2-bad" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--bad)"/>
    </marker>
  </defs>
  <rect x="16" y="16" width="828" height="268" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="430" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">数值程序双边界管道：从 input() 字符串到 f-string 显示文本</text>
  <!-- 5 pipeline boxes -->
  <rect x="34" y="68" width="132" height="68" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="100" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">1. input() 边界</text>
  <text x="100" y="116" text-anchor="middle" font-size="11" fill="var(--muted)">产出 str: "17", "5"</text>
  <rect x="196" y="68" width="136" height="68" rx="8" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="264" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">2. 转换与校验</text>
  <text x="264" y="116" text-anchor="middle" font-size="11" fill="var(--ink)">int() + b != 0 守卫</text>
  <rect x="362" y="68" width="136" height="68" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="430" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">3. 核心运算</text>
  <text x="430" y="116" text-anchor="middle" font-size="11" fill="var(--muted)">17 // 5 = 3, % = 2</text>
  <rect x="528" y="68" width="136" height="68" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="596" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">4. 保持内部精度</text>
  <text x="596" y="116" text-anchor="middle" font-size="11" fill="var(--muted)">原变量值未被舍入</text>
  <rect x="694" y="68" width="132" height="68" rx="8" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="760" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ok)">5. f-string 输出</text>
  <text x="760" y="116" text-anchor="middle" font-size="11" fill="var(--ink)">生成显示 str 打印</text>
  <!-- Arrows -->
  <line x1="166" y1="102" x2="193" y2="102" stroke="var(--accent)" stroke-width="1.6" marker-end="url(#arr-ch2)"/>
  <line x1="332" y1="102" x2="359" y2="102" stroke="var(--accent)" stroke-width="1.6" marker-end="url(#arr-ch2)"/>
  <line x1="498" y1="102" x2="525" y2="102" stroke="var(--accent)" stroke-width="1.6" marker-end="url(#arr-ch2)"/>
  <line x1="664" y1="102" x2="691" y2="102" stroke="var(--accent)" stroke-width="1.6" marker-end="url(#arr-ch2)"/>
  <!-- Bottom bar: Error vs Short-circuit -->
  <rect x="34" y="176" width="376" height="86" rx="8" fill="var(--bad-soft)" stroke="var(--bad)"/>
  <text x="222" y="200" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bad)">边界拦截：非法文本或零除绝不流入计算</text>
  <text x="222" y="223" text-anchor="middle" font-size="11" fill="var(--ink)">int("17.0") / int("1,5") → ValueError</text>
  <text x="222" y="244" text-anchor="middle" font-size="11" fill="var(--ink)">除数 b == 0 或 x &lt; 0 违约 → 立即拒绝不伪装成 0</text>
  <line x1="264" y1="136" x2="264" y2="173" stroke="var(--bad)" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#arr-ch2-bad)"/>
  <rect x="444" y="176" width="382" height="86" rx="8" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="635" y="200" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">短路保护门：x != 0 and 10 / x &gt; 0.3</text>
  <text x="635" y="223" text-anchor="middle" font-size="11" fill="var(--ink)">当 x == 0 时，左侧已定性为 False → 直接跳过右侧 10 / x</text>
  <text x="635" y="244" text-anchor="middle" font-size="11" fill="var(--ink)">顺序写反（10 / x 在前）会先触发 ZeroDivisionError</text>
</svg>
<figcaption>输入与输出构成程序的两道类型转换边界；短路保护门保证危险除法永远处于安全条件的右侧。</figcaption>
</figure>

在输出端，**f-string（`f"{expr:spec}"`）**是 Python 3.6+ 最简洁的格式化工具：它在花括号内直接求值表达式，再按冒号后的**格式说明符（Format Specifier）**把结果渲染为字符串：

```python
value = 1234.567
print(f"{value:,.2f}")                 # 1,234.57 (千分位逗号 + 2 位小数)
print(f"{0.876:.1%}")                  # 87.6%    (自动 ×100 并附加 %)
print(f"{42:06d}", f"{42:b}", f"{42:x}") # 000042 101010 2a (补零/二进制/十六进制)
print(f"{'LUT':>8}")                   #      LUT (宽 8 位右对齐)
```

要牢记两点工程铁律：第一，**格式化只产生新 `str`，绝不改动原变量**（执行 `shown = f"{1/3:.2f}"` 后，`shown == "0.33"` 为真，但原变量仍保持 `0.3333333...`）；第二，`input()` 解析与本地化数字逗号无关——`float("1,5")` 会报 `ValueError`，而 `int(" 17 ")` 会自动忽略两端空白。

正因为如此，在用 `f"{x:.2f}"` 展示汇总报表之前，必须检查所有上游累加变量是否依然保持原始 `int`/`float` 型态。下表汇总了课程中最常用的五类 f-string 格式说明符及其适用场景：

| 格式写法 | 效果说明 | 典型示例（输入 → 输出字符串） | 易踩陷阱 |
| :--- | :--- | :--- | :--- |
| `:.2f` | 固定保留两位小数并按显示舍入 | `3.14159` → `"3.14"` | 返回 `str`；原值未被截断 |
| `,.2f` | 千分位逗号 + 两位小数 | `1234.567` → `"1,234.57"` | 若写反为 `.2,f` 则报错 `ValueError` |
| `:.1%` | 自动乘 `100` 并附加 `%` 号 | `0.876` → `"87.6%"` | 切勿先乘 `100` 再套 `:%` |
| `:06d` | 整数左侧补零至至少 6 位 | `42` → `"000042"` | 只适用于整数，传 `float` 报错 |
| `:b` / `:x` | 二进制 / 小写十六进制展示 | `42` → `"101010"` / `"2a"` | 仅改变显示进制，不改变数值本身 |

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么不能直接把 f-string 格式化后的显示值拿来做后续计算？</summary>

1. **类型断裂与精度坍缩**：课程讲义曾将 f-string 舍入简称为“rounds correctly”，但从工程角度看，一方面 `f"{x:.2f}"` 返回的是 `str`，不能再直接加减；另一方面哪怕再次转回 `float`，`1 / 3` 一旦被截短成 `0.33` 再参与后续累乘或汇总，会产生严重的舍入放大误差（例如 `3 * 0.33 = 0.99` 而丢掉 `0.01`）。
2. **正确做法**：**全流程保留内部高精数值变量**，直到最终 `print()` 呈现在屏幕上的一瞬间才用 `f"{result:.2f}"` 格式化，做到“计算层与展示层彻底隔离”。

</details>

---

## 3. 比较运算、布尔逻辑与短路求值

Python 的比较运算符（`==`、`!=`、`<`、`<=`、`>`、`>=`）不仅能逐对比较数值或按字典序比较字符串（注意 ASCII 大写字母排在小写前面，`"Hello" < "hello"` 为 `True`，但 `"banana" > 5` 触发 `TypeError`），还天然支持数学风格的**链式比较**：

```python
x = 10
print(0 <= x <= 100)              # True，等价于 (0 <= x) and (x <= 100)
print(bool("False"), bool(""))    # True False（只要是非空字符串即为真）
print(x != 0 and 10 / x > 0.3)    # True
```

连接多个判断条件时，必须分清两点：

1. **优先级层级**：`not` 高于 `and`，`and` 高于 `or`；因此 `a or b and c` 等价于 `a or (b and c)`。混合使用时**主动加括号**是防止逻辑误读的最佳习惯。
2. **真值判断（Truthiness）与隐蔽陷阱**：Python 中除了 `False` 本身之外，数值 `0` / `0.0`、空字符串 `""`、空列表 `[]` 以及 `None` 在条件上下文里都视作假（Falsy）；而**任何非空字符串（哪怕是 `"False"` 或 `"0"`）都为真（Truthy）**！因此写成 `if flag == True` 往往不如 `if flag` 简洁，同时严禁误写为 `x == 1 or 2`（因为 `2` 恒为真，整条语句永远成立，必须写成 `x == 1 or x == 2` 或 `x in (1, 2)`）。
3. **短路求值（Short-circuit Evaluation）**：当左侧条件已经足以决定整条逻辑表达式的胜负时，Python **不会求值右侧表达式**。把零除检查 `b != 0` 或非空检查 `len(s) > 0` 写在 `and` 左侧，就可以把危险运算 `a / b` 或 `s[0]` 安全锁在门内。顺便一提，Python 的 `and`/`or` 实际上会返回决定结果的那一侧操作数原值（例如 `"name" or "guest"` 返回 `"name"`、`"" or "guest"` 返回 `"guest"`），但在基础阶段建议始终让两侧写出明确比较式，保证结果为纯净 `bool`。

---

## 4. 综合实战演练：边界校验与表达式跟踪

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 将非负整秒数换算为 MM:SS 并用商余恒等式验算</div>

**需求**：给定代表时长的非负整秒数 `total_seconds`，计算对应的分钟与秒（0–59），按两位补零格式 `MM:SS` 输出；若输入为负数或非整数则主动拒绝，不允许把 `-1` 算成 `-1 分 59 秒`。

```python
def format_duration(total_seconds):
    if not isinstance(total_seconds, int) or isinstance(total_seconds, bool) or total_seconds < 0:
        raise ValueError("expected a non-negative integer for seconds")
    minutes = total_seconds // 60
    seconds = total_seconds % 60
    assert total_seconds == minutes * 60 + seconds
    return f"{minutes:02d}:{seconds:02d}"

for sample in [0, 59, 60, 125]:
    print(sample, "->", format_duration(sample))
```

**边界追踪**：

1. **入口契约守卫**：先拦截布尔值（在 Python 中 `isinstance(True, int)` 为 `True`）与负数。虽然数学上 `-1 // 60 = -1`、`-1 % 60 = 59` 满足恒等式，但它违背时长必须非负的业务契约，**能算不代表合法**。
2. **核心计算与补零输出**：`125 // 60 = 2`，`125 % 60 = 5`；`:02d` 保证不足两位时左侧自动补 `0`，输出 `02:05`。边界值 `0`、`59`、`60` 分别产出 `00:00`、`00:59`、`01:00`。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 手工拆解复合算术、负数取余与短路逻辑联合求值</div>

**问题**：不运行 Python，预测下面三行代码各自的精确输出与原因：

```python
p = -3 ** 2 + 17 // -5
q = -17 % 5
flag = (q == 3) and (p != 0 and 12 / p < 0)
print(p, q, flag)
```

**逐步推导**：

1. **`p` 的求值**：先算 `-3 ** 2`（乘方高于左侧负号）得 `-9`；再算 `17 // -5`（`17 / -5 = -3.4`，向下取整得 `-4`）；两项相加 `p = -9 + (-4) = -13`。
2. **`q` 的求值**：`-17 // 5 = -4`，代入恒等式得 `q = -17 - (-4) * 5 = 3`。
3. **`flag` 的短路检查**：`q == 3` 为 `True`；进入右侧括号，`p != 0` 为 `True`，于是求 `12 / (-13) < 0`（约 `-0.923 < 0` 为 `True`）。最终输出 **`-13 3 True`**。

</div>

---

## 5. 自检与调试方法清单

编写第 2 讲涉及表达式、输入和格式化的程序时，按以下清单逐项核对：

1. **明确输入契约**：`input()` 拿到的一定是 `str`，明确是否允许负数、小数、空格或零，先校验再计算。
2. **给复杂算式补括号**：拿不准 `*`、`//`、`**` 与负号的结合顺序时，直接加括号消除歧义。
3. **负数商余反查**：算完 `a // b` 和 `a % b` 后，立刻用 `(a // b) * b + (a % b) == a` 口算复核一遍。
4. **安全条件放左边**：用 `and`/`or` 连接带除法或索引的表达式时，检查零除或越界守卫是否位于最左侧。
5. **计算和显示彻底分离**：内部始终保持 `int`/`float` 运算，仅在最后打印阶段使用 `f"{val:.2f}"` 或 `:.1%`，且不要在 `:.1%` 前再乘 `100`。
