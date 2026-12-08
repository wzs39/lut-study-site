---
id: 30352/ch04-conditionals
course_id: '30352'
slug: ch04-conditionals
chapter: 第 3 章 条件与布尔逻辑
order: 4
archetype: stem
quality: handcrafted
title: ④ 条件分支与 match-case
subtitle: Conditionals, if-elif-else and match-case
tldr: 掌握独立 if 与互斥 elif 链差异、输入域守卫与降序阈值划分、短路条件及 match-case 模式陷阱。
prerequisites:
  - 熟练使用比较运算符、链式比较（0 <= x <= 100）与 bool 类型（第 2 讲）
  - 掌握 and / or / not 逻辑优先级与短路求值基本规则（第 2 讲）
outcomes:
  - 区分独立多条 if 语句与互斥 if/elif/else 分支链的执行轨迹与适用场景
  - 先用入口守卫（Guard Clause）拦截非法范围与 NaN/Inf，再构造互斥且完备的降序阈值链
  - 规范书写 4 空格缩进块，定位 IndentationError、宽条件吞分支及先舍入再分类三类逻辑缺陷
  - 运用 Python 3.10+ match-case 处理离散常量分支，规避裸名字捕获模式陷阱
exam_points:
  - tier: must
    title: 独立 if 与互斥 if/elif/else 绝不可随意互换
    detail: 连续写两条独立 `if` 时，如果两个条件同时为真，两个分支都会执行（例如三数排序 `descending_three` 必须用三条独立 `if` 依次交换）；而 `if/elif/else` 链在第一个真分支命中后直接跳过其余所有分支，只适合互斥分档。
  - tier: must
    title: 入口守卫先行与降序阈值不可倒置（宽条件吞分支）
    detail: "划分连续分数段时必须先校验合法域（如 `if not 0 <= score <= 100:` 顺带拒绝 `NaN`），再按 `>= 90`、`>= 80`、… 从严到宽降序检查。若把 `if score >= 50:` 写在 `elif score >= 90:` 前面，高分输入会被宽条件吃掉导致 `90` 分枝变成死代码。"
  - tier: must
    title: 4 空格缩进决定分支边界，切勿混用 Tab
    detail: Python 用统一 4 空格缩进界定控制体范围（源 `Example6.py` 刻意演示缩进不一致引发 `IndentationError`）。在 `if` 下取消缩进的语句（如 `Example7.py` 末尾 `print`）已退出分支控制，无论条件真假都会执行。
  - tier: must
    title: match-case 常量匹配必须加引号，裸名字是捕获模式
    detail: "`match day:` 中写 `case \"Mon\":` 才匹配字符串 `\"Mon\"`；若误写为 `case mon:`（不带引号的裸标识符），Python 会将其解析为通配捕获变量，不仅永远命中且把原值赋给 `mon`，导致后面的 `case _:` 成为不可达分支。"
  - tier: warn
    title: 分类决策必须基于原始数值，严禁先舍入显示再分档
    detail: "以 BMI 连续区间 `[18.5, 25)` 为例，原值 `24.95 < 25` 应归入正常体重档；若先执行 `round(bmi, 1)` 或按 `:.1f` 舍入成 `25.0` 再比较 `< 25`，就会错误跳入超重档。文字简写 `18.5–24.9` 必须在代码实现中补齐为连续半开区间防止 `24.95` 掉出所有分支。"
  - tier: warn
    title: 字符类别判断需先检查 len(ch) == 1，并明确 ASCII 与 Unicode 契约
    detail: 内置 `\"AB\".isupper()` 与 `\"²\".isdigit()` 均返回 `True`！若题目要求校验“单个 ASCII 字母或数字”，必须先检验 `len(ch) == 1`，再使用 `'A' <= ch <= 'Z'`、`'a' <= ch <= 'z'` 与 `'0' <= ch <= '9'` 明确区间范围。
practice:
  - id: q1
    prompt: 不使用 `sorted()` 或 `sort()`，写出通过三次独立 `if` 比较交换将三个整数 `(a, b, c)` 按从大到小排列的函数 `descending_three(a, b, c)`，并证明为什么绝不能把后两个 `if` 改成 `elif`。
    hint: 第一次交换建立 a >= b，第二次交换确立 a 为三者最大，第三次交换修正剩余的 b 与 c 顺序；若用 elif，后面比较就会被跳过。
    answer: |
      ```python
      def descending_three(a, b, c):
          if a < b:
              a, b = b, a
          if a < c:
              a, c = c, a
          if b < c:
              b, c = c, b
          return a, b, c

      print(descending_three(2, 9, 5))
      print(descending_three(-3, -3, 0))
      ```

      输出 `(9, 5, 2)` 与 `(0, -3, -3)`。第一条 `if` 确保 `a >= b`；第二条 `if` 将 `a` 与 `c` 中的较大者放入 `a`，于是 `a` 已确定为三者最大值（注意这一步可能换进较小的原 `a` 到 `c`，破坏 `b` 和 `c` 的相对关系）；因此第三条 `if` 必须独立执行以保证 `b >= c`。若改成 `elif`，只要 `a < b` 成立就会跳过后续交换，输入 `(2, 5, 9)` 会错排为 `(5, 2, 9)`。
  - id: q2
    prompt: 输入百分制成绩，按 `90 / 80 / 70 / 60 / 50` 阈值划分 `5 / 4 / 3 / 2 / 1 / 0` 六档等级，同时拦截不在 `[0, 100]` 范围以及 `NaN` 等非有限输入，并解释为什么 `not 0 <= score <= 100` 能一并拦住 `NaN`。
    hint: 在 IEEE 754 规范中，NaN 与任何数做大小比较均返回 False；把它放在取反后的范围守卫里就会自然触发拒绝分支。
    answer: |
      ```python
      def grade(score):
          if not 0 <= score <= 100:
              raise ValueError("score outside 0..100")
          if score >= 90:
              return 5
          elif score >= 80:
              return 4
          elif score >= 70:
              return 3
          elif score >= 60:
              return 2
          elif score >= 50:
              return 1
          else:
              return 0

      for s in [0, 49.9, 50, 89, 90, 100]:
          print(s, "->", grade(s))
      ```

      输出依次为 `0 1 4 5`。先用 `not 0 <= score <= 100` 拦截负数、超 100 分以及 `float("nan")`（因为 `0 <= nan <= 100` 恒为 `False`，取反后为 `True` 立即抛 `ValueError`）；随后从高到低依次判断，确保每个区间互斥且完备覆盖 `[0, 100]`。
  - id: q3
    prompt: 编写 `character_kind(ch)` 判断单个字符属于大写字母、小写字母、数字还是其他字符，明确采用 ASCII 契约，并解释为何必须先校验 `len(ch) == 1`。
    hint: 如果直接依赖 `.isupper()` 或 `.isdigit()`，不仅无法拒绝多字符 `"AB"`，还会把 `ä` 或上标数字当作普通字母或数字通过。
    answer: |
      ```python
      def character_kind(ch):
          if len(ch) != 1:
              raise ValueError("expected exactly one character")
          if "A" <= ch <= "Z":
              return "uppercase ASCII"
          elif "a" <= ch <= "z":
              return "lowercase ASCII"
          elif "0" <= ch <= "9":
              return "digit ASCII"
          return "other"

      print(character_kind("A"), character_kind("ä"), character_kind("7"))
      ```

      输出 `uppercase ASCII other digit ASCII`。先检查 `len(ch) != 1` 排除了空串 `""` 与多字符 `"AB"`；再通过字符编码区间对比精确锁定 ASCII 范围，避免 `ä`（`isupper()`/`islower()` 依赖 Unicode 属性表）或非 ASCII 数字产生歧义。
  - id: q4
    prompt: 改写课程示例 `Kiasma_open.py`，使用 `match-case` 支持用户输入前后带空格或大小写混写的星期简写（如 `" mon "`、`"FRI"`），并解释如果不写引号把 `case "Mon":` 写成 `case Mon:` 会发生什么语法或语义错误。
    hint: 先用 `.strip().capitalize()` 把输入归一化为首字母大写的标准 3 字母格式，再进入 `match`；注意带圆括号与无引号名字的模式匹配规则。
    answer: |
      ```python
      def museum_hours(raw_day):
          day = raw_day.strip().capitalize()
          match day:
              case "Mon":
                  return "Closed"
              case "Tue" | "Fri":
                  return "10-20"
              case "Wed" | "Thu":
                  return "10-18"
              case "Sat" | "Sun":
                  return "10-17"
              case _:
                  return "Unknown day"

      for d in [" mon ", "FRI", "Wed", "XYZ"]:
          print(repr(d), "->", museum_hours(d))
      ```

      输出 `Closed`、`10-20`、`10-18`、`Unknown day`。若误把 `case "Mon":` 写成裸名字 `case Mon:`，Python 会报 `SyntaxError: name capture 'Mon' makes remaining patterns unreachable`——因为它把无引号的 `Mon` 当作“匹配任何值并绑定到变量 `Mon`”的捕获模式，而非字面量对比！
  - id: q5
    prompt: 实现 `bmi_category(weight, height)` 按 `< 18.5`、`[18.5, 25)`、`[25, 30)`、`>= 30` 输出四档分类，并针对 `weight=80, height=2` 与 `bmi=24.95` 说明为何不可用分立断层区间 `18.5–24.9` 或先舍入后判断。
    hint: 检查分母 `height <= 0` 与非有限数 `math.isfinite`；用连续半开区间 `elif bmi < 25:` 衔接，且绝对不要先 `round(bmi, 1)`。
    answer: |
      ```python
      import math

      def bmi_category(weight, height):
          if not math.isfinite(weight) or not math.isfinite(height):
              raise ValueError("expected finite numbers")
          if weight <= 0 or height <= 0:
              raise ValueError("weight and height must be positive")
          bmi = weight / height ** 2
          if bmi < 18.5:
              return "below 18.5"
          elif bmi < 25:
              return "18.5 to below 25"
          elif bmi < 30:
              return "25 to below 30"
          return "30 or above"

      print(bmi_category(80, 2))
      print(bmi_category(24.95 * 4, 2))
      ```

      两例均返回 `18.5 to below 25`。如果代码照搬文字简写写为 `18.5 <= bmi <= 24.9` 和 `25 <= bmi <= 29.9`，或者先对 `24.95` 保留一位小数变成 `25.0`，就会分别掉入裂缝漏判或越过 `25` 阈值误判。
  - id: q6
    prompt: "检查下面这段分段打折代码存在什么隐蔽逻辑错误，并构造一个反例输入揭示错误结果，再给出修复版本：`if total >= 20: discount = 5; elif total >= 100: discount = 20; else: discount = 0`。"
    hint: 对比两个阈值条件的涵盖范围，看看高金额订单在第一关遭遇了什么。
    answer: |
      当输入订单金额 `total = 150` 时，本应享受最高折扣 `20`，但程序第一行 `150 >= 20` 率先为真，直接赋 `discount = 5` 并跳过后面所有 `elif` 分支，`elif total >= 100:` 成为**永远无法到达的死分支**。

      修复方法是将阈值严格按降序排列（同时在最前面拦截非法负数）：

      ```python
      def get_discount(total):
          if total < 0:
              raise ValueError("total must be non-negative")
          if total >= 100:
              return 20
          elif total >= 20:
              return 5
          return 0
      ```
glossary:
  - en: Conditional Statement
    zh: 条件语句
    note: 根据布尔条件真假动态选择执行路径的控制结构（if / elif / else）
  - en: Indentation
    zh: 缩进
    note: Python 以统一 4 空格缩进定义代码块归属，缩进不一致或混用 Tab 会触发 IndentationError
  - en: Guard Clause
    zh: 入口守卫 / 卫语句
    note: 在函数或分支开头率先拦截非法范围、零分母或 NaN 并提前返回或报错，减少深层嵌套
  - en: Mutually Exclusive
    zh: 互斥性
    note: if/elif/else 保证同一轮至多命中一个分支，各个阈值区间不能产生未预期的逻辑重叠
  - en: Exhaustive Partition
    zh: 完备覆盖（无漏缝区间）
    note: 使用连续半开区间（如 <18.5、<25、<30、>=30）确保所有合法浮点值均有唯一归属
  - en: Dead / Unreachable Branch
    zh: 不可达死分支
    note: 因前置条件过宽（如先判 >=50 再判 >=90）导致永远无法执行到的 elif 分支
  - en: match-case
    zh: 结构化模式匹配
    note: Python 3.10 引入的多路离散分支结构，通过常量、"|" 组合与末尾通配 "_" 匹配固定枚举值
  - en: Capture Pattern
    zh: 捕获模式
    note: case 后跟未加引号的裸名字时，会绑定任意输入值而非比较外部同名变量，是 match 常见误用
  - en: Decision Table
    zh: 决策表
    note: 将多个独立布尔条件组合及其对应输出列成二维真值矩阵，用来检验分支无遗漏、无冲突
sources:
  - file: if.pdf
    pages: "1–6"
    note: 条件判断基础、冒号与 4 空格缩进规则、单分支控制流
  - file: if_else.pdf
    pages: "1–7"
    note: if-else 二选一、if-elif-else 多路链式分档与嵌套缩进对比
  - file: match_case.pdf
    pages: "1–5"
    note: Python 3.10+ match-case 语法、字面量匹配、| 或模式与 _ 通配分支
  - file: 09_Chapter 3_1_Chapter 3 Code Examples_Example1.py – Example10.py
    pages: "1"
    note: 缩进错误（Example6）、块外语句（Example7）、极值比较（Example8）、正负零（Example9）、运费分档（Example10）
  - file: 09_Chapter 3_1_Chapter 3 Code Examples_Kiasma_open.py
    pages: "1"
    note: 基于星期简写匹配博物馆开放时间的 match-case 课程基准程序
---

前两讲的程序像一条直线，从第一行一口气跑到最后一行。现实需求却总是充满分岔：成绩够不够及格、订单满没满免运费、输入是不是非法负数。第 3 章通过 **`if / elif / else` 分支链**、**入口守卫（Guard Clause）**与 Python 3.10+ **`match-case` 模式匹配**，赋予程序在运行时“看条件选路”的能力，并重点攻克分支重叠、边界漏缝和模式捕获陷阱。

---

## 1. 缩进语法与“独立 if” vs “互斥 elif 链”

Python 不使用大括号 `{}` 划分代码块，而是用**行末冒号 `:` + 统一 4 空格缩进**界定受控范围。课程反例 `Example6.py` 故意在同一块里混用 1 格与 8 格缩进，会直接触发 `IndentationError`；而 `Example7.py` 则提醒：**只要退回外层缩进，该语句就彻底脱离了 `if` 控制**，无论条件真假都会运行。

在构建多条件逻辑时，最核心的架构抉择是区分**独立的多条 `if`** 与**互斥的 `if / elif / else` 链**：

```python
score = 95

# 写法 A：两条独立 if（都会被求值，各自决定是否执行）
if score >= 90:
    print("independent >= 90")   # 会输出
if score >= 80:
    print("independent >= 80")   # 也会输出！

# 写法 B：互斥 if / elif 链（至多命中首个真分支）
if score >= 90:
    print("exclusive >= 90")     # 会输出
elif score >= 80:
    print("not reached")         # 前面已为真，本行直接跳过
```

| 对比维度 | 连续独立 `if` 语句组 | 互斥 `if / elif / else` 链 |
| :--- | :--- | :--- |
| **求值机制** | 每条 `if` 各自独立检查，彼此无拦截关系 | 自上而下检查，**首个真分支生效后立即跳出整条链** |
| **适用需求** | 多个属性可同时成立（如三数连续两两交换、独立校验多项权限） | 从一组互斥档位中**唯一择一**（如成绩等级、运费区间） |
| **典型误用** | 把互斥分档写成一串 `if`，导致满足多个阈值重复动作 | 把多步独立校验写成 `elif`，导致第一步通过就跳过后续检查 |

此外，在条件表达式中作比较时还须恪守**同类型可比原则**（参考课程 `Example1.py` 与 `Example2.py`）：字符串按 Unicode/ASCII 字典序逐位比较，大写字母排在小写前面，因此 `"Hello" < "hello"` 求值为 `True`；而把字符串直接和数字比较（`"banana" > 5`）则会触发 `TypeError: '>' not supported between instances of 'str' and 'int'`。当 `a == b` 时，`if a > b:` 分支走入 `else`（如 `Example8.py`），虽然仍能打印出正确的最大值，但代码中绝不应写出“严格大于”的误导性提示词。

同样，把复合条件写进 `if` 时务必结合第 2 讲的**短路求值**规则与“无副作用”纪律：例如在计算 BMI 之前先写 `if height > 0 and weight / height ** 2 > 25:`，可保证零身高绝不会流入除法；但请注意短路保护仅解决零除崩溃，像“负体重”或 `NaN` 仍需用单独守卫拦截。切忌把带有修改状态或调用 `input()` 的动作藏进复杂布尔表达式右侧——一旦左侧短路跳过，副作用是否发生就会随输入路线漂移，令调试难上加难。

```python
# 课程 Example9.py：三路互斥判定正数、零、负数（任意实数域完备覆盖）
num = 0.0
if num > 0:
    print("Positive number")
elif num == 0:
    print("Zero")
else:
    print("Negative number")
```

---

## 2. 先画输入域，再排互斥阈值与入口守卫

设计任何数值分档程序，绝对不要上来就凭直觉敲 `elif`——正确的顺序是：**先划定合法输入域，再用入口守卫拒绝异常值，最后把合法域切分成连续半开区间按降序（或升序）单调排列**。

以课程成绩等级（0–100 对应 0–5 级）为例，先排除 `< 0`、`> 100` 与 `NaN`，再切为 `[90, 100]`、`[80, 90)`、`[70, 80)`、`[60, 70)`、`[50, 60)`、`[0, 50)`：

<figure class="diagram">
<svg viewBox="0 0 860 310" width="100%" role="img" aria-label="两阶段条件分类控制流图：左侧入口守卫拦截 score 小于 0、大于 100 或 NaN；右侧通过互斥降序 elif 链依次检查 >=90、>=80 到 >=50 并由 else 兜底">
  <defs>
    <marker id="arr-ch4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-ch4-bad" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--bad)"/>
    </marker>
  </defs>
  <rect x="16" y="16" width="828" height="278" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="430" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">入口守卫 + 互斥降序 elif 链（先保合法域，再做无漏缝分档）</text>
  <!-- Left: Guard Clause -->
  <rect x="38" y="72" width="236" height="68" rx="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="156" y="99" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">Stage 1 · 入口守卫检查</text>
  <text x="156" y="122" text-anchor="middle" font-size="11.5" fill="var(--ink)">not (0 &lt;= score &lt;= 100) ?</text>
  <rect x="38" y="196" width="236" height="72" rx="8" fill="var(--bad-soft)" stroke="var(--bad)" stroke-width="1.5"/>
  <text x="156" y="222" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bad)">True：立即拒绝（抛 ValueError）</text>
  <text x="156" y="246" text-anchor="middle" font-size="11" fill="var(--ink)">同时拦住负数、&gt;100 与 NaN</text>
  <line x1="156" y1="140" x2="156" y2="192" stroke="var(--bad)" stroke-width="1.6" marker-end="url(#arr-ch4-bad)"/>
  <text x="172" y="170" font-size="11" font-weight="700" fill="var(--bad)">非法</text>
  <!-- Arrow from Stage 1 to Stage 2 -->
  <line x1="274" y1="106" x2="348" y2="106" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arr-ch4)"/>
  <text x="311" y="96" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ok)">合法 [0,100]</text>
  <!-- Right: Descending elif chain -->
  <rect x="352" y="68" width="468" height="202" rx="10" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="586" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">Stage 2 · 严格阈值先行（仅当上层为假时进入下一层）</text>
  <rect x="372" y="106" width="204" height="32" rx="6" fill="var(--surface)" stroke="var(--accent)"/>
  <text x="474" y="126" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--ink)">if score &gt;= 90 → 等级 5</text>
  <rect x="372" y="148" width="204" height="32" rx="6" fill="var(--surface)" stroke="var(--line)"/>
  <text x="474" y="168" text-anchor="middle" font-size="11.5" fill="var(--ink)">elif score &gt;= 80 → 等级 4</text>
  <rect x="372" y="190" width="204" height="32" rx="6" fill="var(--surface)" stroke="var(--line)"/>
  <text x="474" y="210" text-anchor="middle" font-size="11.5" fill="var(--ink)">elif score &gt;= 70 / 60 / 50</text>
  <rect x="372" y="232" width="204" height="28" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="474" y="250" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--warn)">else → 兜底等级 0 ([0, 50))</text>
  <!-- Right explanation box -->
  <rect x="598" y="106" width="204" height="154" rx="8" fill="var(--surface)" stroke="var(--line)"/>
  <text x="700" y="132" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent)">隐含前件约束</text>
  <text x="700" y="156" text-anchor="middle" font-size="11" fill="var(--ink)">走到 elif score &gt;= 80 时</text>
  <text x="700" y="176" text-anchor="middle" font-size="11" fill="var(--ink)">已必然满足 score &lt; 90</text>
  <text x="700" y="206" text-anchor="middle" font-size="11" font-weight="700" fill="var(--bad)">切忌把 &gt;= 50 放最前：</text>
  <text x="700" y="226" text-anchor="middle" font-size="11" fill="var(--bad)">宽条件会直接吞掉 90 分！</text>
</svg>
<figcaption>先用守卫拒绝非法域，再按阈值严格递减的 elif 链实现无漏缝、无重复的互斥分类。</figcaption>
</figure>

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么倒序 elif 链能简化区间条件，而先舍入后分类会酿成边界故障？</summary>

1. **隐含上界简化逻辑**：当 `if score >= 90:` 为假时，进入下一行 `elif score >= 80:` 的数据**在数学上天然满足 `score < 90`**，因此无需冗长地写 `elif 80 <= score < 90:`，既减少重复又彻底杜绝边界写错（例如一侧忘写等号让 `80` 掉出所有分支）。但反过来，一旦颠倒顺序先写 `if score >= 50:`，`95` 也会率先满足该宽条件而退出链条，导致后面 `>= 90` 沦为死代码。
2. **显示舍入不得干预分档判定**：以课程 BMI 分类或成绩判定为例，原始分数 `89.95 < 90` 属于等级 4；若在比较之前调用 `round(score, 0)` 或按整数打印值判定，则会把 `89.95` 抬升到 `90` 导致分级失真。永远守住铁律：**分类用原始计算值，格式化仅服务于最终打印展示**。

</details>

---

## 3. match-case 枚举匹配与决策表工程法

自 Python 3.10 起，当你的分支不是判断连续大小范围（`>` / `<`），而是针对**离散的有限常量（状态码、命令名、星期字符串）**做多路分发时，使用 **`match-case`**（对应课程示例 `Kiasma_open.py`）比一长串 `elif day == ...` 更直观：

```python
day = input("Give a day (Mon/Tue/Wed/Thu/Fri/Sat/Sun): ").strip().capitalize()

match day:
    case "Mon":
        print("Closed")
    case "Tue" | "Fri":
        print("Open 10-20")
    case "Wed" | "Thu":
        print("Open 10-18")
    case "Sat" | "Sun":
        print("Open 10-17")
    case _:
        print("Unknown day")
```

使用 `match-case` 必须警惕两点：第一，`|` 连接多个字面量常量表示“或”；第二，`case _:` 必须放在最后作为通配兜底；第三，需要匹配文本范围或比较大小（如 `score >= 90`）时仍应回归 `if/elif/else`。

<details class="deep-dive" markdown="1">
<summary>深水推导：match-case 中“裸名字捕获模式”陷阱与多条件决策表化简</summary>

1. **为什么 `target = "Mon"; match day: case target:` 不会拿 `day` 和 `target` 比较？** 在 Python 模式匹配语法中，`case` 后面出现一个**不带引号、不带点号的普通变量名**时，它代表**捕获模式（Capture Pattern）**——意思是“无论 `day` 是什么都匹配成功，并把它的值塞进名为 `target` 的变量里”。因此哪怕外部定义了常量 `MON = "Mon"`，写 `case MON:` 也会匹配一切输入并覆盖 `MON`（且因吞掉所有可能而触发后面的 `case _:` 报错 `SyntaxError`）。记住口诀：**匹配字符串一定加引号 `"Mon"`，只有属性常量如 `Color.RED` 才被视作值匹配**。
2. **多条件用决策表梳理**：以课程 `Example3.py` 的音乐会门票优惠 `(age >= 18 and is_student) or has_member_card` 为例，当同时存在 3 个独立布尔条件时，直接嵌套三层 `if` 极易写出漏洞。先在纸面列出包含核心组合的决策表，再用括号明确分组，就能确保逻辑无死角：

| 场景 | `age >= 18` | `is_student` | `has_member_card` | 表达式结果 | 决策原因 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **成年学生** | `True` | `True` | `False` | `True` (优惠) | 左侧括号 `True and True` 成立 |
| **未成年学生** | `False` | `True` | `False` | `False` (原价) | 左侧为 `False`，且无会员卡 |
| **未成年会员** | `False` | `False` | `True` | `True` (优惠) | 右侧 `has_member_card` 独立成立 |
| **普通成年人** | `True` | `False` | `False` | `False` (原价) | 两侧均不满足 |

</details>

---

## 4. 综合实战演练：边界测试与状态不变量

做完条件逻辑，测试绝不能只喂一个“正常正数”。课程 `Example8.py`（两数求最大值，当 `a == b` 时走 `else` 输出同一数值依然正确）与 `Example10.py`（运费计算器）启发我们：必须为**每条分支路径、每个阈值及其两侧（如 `19.99`、`20`、`49.99`、`50`）、相等值以及非法输入**设计成套测试用例。

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 加固课程运费计算器 Example10.py 的输入契约与全边界验证</div>

**需求**：沿用课程示例 `Example10.py` 的阶梯运费规则——订单满 `100` 免运费（`0`），满 `50` 收 `5`，满 `20` 收 `10`，不足 `20` 收 `15`。但原脚本允许输入 `-10` 却默默收取 `15` 元运费，现要求补充**非负有限金额**守卫，并用边界驱动表验证全路径。

```python
import math

def shipping_cost(amount):
    if not math.isfinite(amount) or amount < 0:
        raise ValueError("expected finite non-negative amount")
    if amount >= 100:
        return 0
    elif amount >= 50:
        return 5
    elif amount >= 20:
        return 10
    return 15

for val in [0, 19.99, 20, 49.99, 50, 99.99, 100]:
    print(f"amount={val:>6} -> shipping={shipping_cost(val)}")
```

**追踪与解析**：

1. 入口处同时用 `math.isfinite(amount)` 与 `amount < 0` 拦截了负数（如 `-1`）、正负无穷 `inf` 以及 `NaN`（`math.isfinite(float("nan"))` 返回 `False`）。
2. 沿测试表走过全部 7 个边界点：`0 -> 15`、`19.99 -> 15`、`20 -> 10`、`49.99 -> 10`、`50 -> 5`、`99.99 -> 5`、`100 -> 0`。注意到传入 `50` 时，第一关 `50 >= 100` 为假，第二关 `50 >= 50` 为真立刻返回 `5`，绝不会滑入 `>= 20` 分支。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 三数降序交换（独立 if 链不变量验证）与归一化 match-case 折扣分发</div>

**问题**：① 已知 `a, b, c = 2, 5, 9`，追踪三条独立 `if` 语句为何能保证按降序输出 `(9, 5, 2)`，而把后两条改成 `elif` 会怎样失败？② 结合前置守卫与归一化 `match-case` 实现会员折扣计算器 `calc_pay(raw_tier, price)`，使 `" GOLD "`（8 折）、`"silver"`（9 折）、`"none"`（原价）清晰分发且拒绝非正有限价格。

```python
import math

def descending_three(a, b, c):
    if a < b:
        a, b = b, a
    if a < c:
        a, c = c, a
    if b < c:
        b, c = c, b
    return a, b, c

def calc_pay(raw_tier, price):
    if not math.isfinite(price) or price <= 0:
        raise ValueError("price must be a finite positive number")
    tier = raw_tier.strip().lower()
    match tier:
        case "gold":
            rate = 0.8
        case "silver":
            rate = 0.9
        case "none":
            rate = 1.0
        case _:
            raise ValueError(f"unknown tier: {raw_tier!r}")
    return round(price * rate, 2)

print("desc:", descending_three(2, 5, 9))
print("pay:", calc_pay(" GOLD ", 100), calc_pay("silver", 50))
```

**追踪与解析**：

1. **三步交换不变量**：初值 `(2, 5, 9)` 经第 1 条 `if` 交换变为 `(5, 2, 9)`（确立 `a >= b`）；第 2 条 `if` 发现 `5 < 9`，交换得 `(9, 2, 5)`（确立 `a` 为三数最大）；第 3 条 `if` 发现 `2 < 5`，再交换得 `(9, 5, 2)`。若误改成 `elif`，第 1 条命中后后两条全被跳过，直接错输出 `(5, 2, 9)`。
2. **扁平守卫 + 分发**：`calc_pay` 输出 `80.0 45.0`。前置守卫先把非法价格挡在门外，随后把字符串归一化再交给清晰的 `match-case` 分发，每层最多只有一层缩进，零冗余分支。

</div>

---

## 5. 自检与调试方法清单

编写与审查分支控制代码时，按以下六步核查可消除 95% 以上的逻辑漏洞：

1. **先定合法域**：写出每个参数的类型与上下界，在函数或分支顶部用守卫拦截负数、空串、`0` 分母与 `NaN`。
2. **确认互斥还是独立**：同时需要满足多个动作写独立 `if`；多档择一写 `if/elif/else`。
3. **检查阈值单调性与等号**：分档阈值必须严格递增或递减，连续区间全部用半开表达防止中间小数漏掉。
4. **验证 `match-case` 字面量引号**：确保所有字符串分支带引号、`case _:` 在最后。
5. **保持原值判定**：分档比较始终使用未舍入的原数值，显示时再格式化。
6. **边界两侧打点测试**：每个阈值 `T` 至少测 `T - 0.01`、`T`、`T + 0.01` 三个点，加上 `0` 和非法输入。
