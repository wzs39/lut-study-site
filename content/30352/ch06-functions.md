---
id: 30352/ch06-functions
course_id: '30352'
slug: ch06-functions
chapter: 第 5 章 函数
order: 6
archetype: stem
quality: handcrafted
title: ⑥ 函数与参数传递
subtitle: Functions, Parameters and Scope
tldr: 掌握 def 五要素、return 与 None 契约、按位置与默认参数、局部作用域及可变列表传参效应。
prerequisites:
  - 掌握变量绑定、不可变对象与基础数据类型概念（第 1、3 讲）
  - 熟练运用 if/elif 守卫分支与 for/while 循环结构（第 4、5 讲）
outcomes:
  - 使用 def 编写职责单一、带清晰参数与 docstring 的自定义函数，并理解五部分语法骨架
  - 严格区分 return（返回对象并结束调用）与 print()（仅屏幕输出、函数返回 None），并用 is None 检验缺失值
  - 正确传递位置参数与默认参数，彻底避开可变默认参数（如 items=[]）跨调用共享状态的经典陷阱
  - 运用“按对象共享”模型追踪局部重绑定（add_one）与可变列表原地修改（list_parameter）的不同外部效应
exam_points:
  - tier: must
    title: return 与 print() 截然不同，无 return 时默认返回 None
    detail: "`print()` 只向终端输出字符而不产出返回值；CodeGrade 常见报错 `The function should return a value` 正是因为该写 `return` 的地方错写了 `print()`。当函数体没有 `return` 或只写裸 `return` 时，自动返回单例 `None`，判断缺失值必须用 `result is None`。"
  - tier: must
    title: 参数按位置一一对应且不能偷偷依赖外部全局变量
    detail: 调用时实参按**位置顺序**绑定形参，个数不符触发 `TypeError`，顺序写反产生静默逻辑错。函数需要的外部数据必须经由参数显式传入，做到独立、可复用与可单元测试，严禁在函数内依赖全局变量（除非极特殊场景）。
  - tier: must
    title: 不可变实参重绑定不改外部，可变列表原地修改会联动外部
    detail: 传参时把实参对象引用复制给局部形参（按对象共享）。如 `add_one(y)` 中执行 `nr = nr + 1` 只是把局部名 `nr` 重绑定到新整数，外部 `y` 不变；但如 `list_parameter.py` 中对传入列表执行 `my_list[2] = 33` 或 `.append()`，则会直接改写调用方持有的同一列表对象。
  - tier: must
    title: 可变默认参数陷阱：def f(box=[]) 跨调用共享同一个列表
    detail: "默认参数值只在 **`def` 语句定义该函数时求值一次**，绝非每次调用重新新建！若写成 `def add_item(x, box=[]):`，第二次无参调用会继续往上次留下的列表里追加元素。标准修复写法是 `def add_item(x, box=None):`，并在函数体内用 `if box is None: box = []` 动态新建。"
  - tier: warn
    title: 默认参数必须在无默认参数之后，round(x, 0) 返回 float
    detail: "`def f(a=1, b):` 直接报 `SyntaxError`，有默认值的形参必须全部排在参数列表右侧。此外注意内置 `round(6.7)` 返回 `int(7)`，而传入第二参数 `round(6.7, 0)` 返回 `float(7.0)`（等价于第 2 参默认 `None` 与传 `0` 的区别）。"
  - tier: warn
    title: UnboundLocalError 成因：函数内既读取又赋值的局部绑定冲突
    detail: 如果在函数体内任意位置对名字 `x` 写了赋值（例如 `x = x + 1`），Python 编译期就把 `x` 整体标记为局部变量；执行到右侧读取 `x` 时发现局部变量尚未初始化，立刻抛出 `UnboundLocalError`，而不会去读外部同名变量。
practice:
  - id: q1
    prompt: 不使用内置 `max()`，编写函数 `max_of_three(a, b, c)` 返回三个数中的最大值，说明为何不能初始化极值变量为 `0`。
    hint: 用第一个实参 a 初始化候选极值 best，再用两条独立 if 分别与 b 和 c 比较更新，最后 return best。
    answer: |
      ```python
      def max_of_three(a, b, c):
          best = a
          if b > best:
              best = b
          if c > best:
              best = c
          return best

      print(max_of_three(-9, -3, -7), max_of_three(4, 9, 4))
      ```

      输出 `-3 9`。初值必须选自传入的真实元素（`a`），如果错写成 `best = 0`，当输入全为负数 `(-9, -3, -7)` 时会错误返回 `0`；此外注意两个比较必须用独立 `if` 而非 `elif`，否则 `b > best` 成立后会漏掉与 `c` 的比较。
  - id: q2
    prompt: 编写 `count_char(s, ch)` 统计单个字符 `ch` 在字符串 `s` 中出现的次数（禁用 `.count()`），并指出若调用方误传入长度大于 1 的字符串 `ch` 应如何通过契约处理。
    hint: 逐字符枚举时只适合校验 `len(ch) == 1` 的单字符契约；多字符子串匹配与单字符枚举属于两种不同问题。
    answer: |
      ```python
      def count_char(s, ch):
          if len(ch) != 1:
              raise ValueError("ch must be a single character")
          count = 0
          for c in s:
              if c == ch:
                  count += 1
          return count

      print(count_char("programming", "m"), count_char("", "a"))
      ```

      输出 `2 0`。若不加 `len(ch) != 1` 守卫而传入 `"am"`，循环每次取出单字符 `c` 与 `"am"` 比较永远不相等，会静默返回 `0` 误导调用方；如果需要按多字符子串计数，应直接用 `s.count(ch)` 或滑动切片窗口。
  - id: q3
    prompt: "编写返回布尔值的判断函数 `is_even(n)`，并调用它打印 `1` 到 `10` 中的所有偶数；说明为什么函数体内不需要写 `if n % 2 == 0: return True else: return False`。"
    hint: 比较表达式 `n % 2 == 0` 本身的计算结果就已经是一个标准 bool 值，可以直接 return。
    answer: |
      ```python
      def is_even(n):
          return n % 2 == 0

      for i in range(1, 11):
          if is_even(i):
              print(i, end=" ")
      print()
      ```

      输出 `2 4 6 8 10`。由于 `n % 2 == 0` 求值天然得到 `True` 或 `False`，直接 `return n % 2 == 0` 既简洁又不会引入冗余分支；同时用返回 `bool` 的函数替代直接在内部 `print("even")`，能让调用方自由决定是打印、计数还是写入列表。
  - id: q4
    prompt: 编写温度转换函数 `to_celsius(f)`（公式 `C = (F - 32) * 5 / 9`）返回保留 `1` 位小数的数值，并解释下面这段只 `print` 不 `return` 的函数与 `round` 运算顺序的常见错误。
    hint: 先对 `(f - 32)` 加括号保证先减后乘除，并且务必用 `return` 返回计算结果而非仅在内部 `print`。
    answer: |
      ```python
      def to_celsius(f):
          return round((f - 32) * 5 / 9, 1)

      print(to_celsius(32), to_celsius(98.6), to_celsius(-40))
      ```

      输出 `0.0 37.0 -40.0`。常见两处错误：① 漏掉括号写成 `f - 32 * 5 / 9`，会因乘除优先级高于减法导致结果大错；② 函数体里写了 `print(round(...))` 却漏写 `return`，导致调用处拿到 `None` 而无法参与后续比较或写入报告。
  - id: q5
    prompt: 对比下面两个向列表追加元素的函数，追踪并写出执行完两段代码后的所有打印输出，解释为什么 `bad_add` 会“跨调用积累历史数据”。
    hint: 关注默认列表 `[]` 的创建时机，以及函数内 `=` 重绑定与 `.append()` 原地修改的本质差别。
    answer: |
      ```python
      def bad_add(x, box=[]):
          box.append(x)
          return box

      def good_add(x, box=None):
          if box is None:
              box = []
          box.append(x)
          return box

      print(bad_add(1), bad_add(2))
      print(good_add(1), good_add(2))
      ```

      `bad_add` 输出 `[1, 2] [1, 2]`（注意两次打印同一个被追加的列表对象！），而 `good_add` 输出 `[1] [2]`。原因在于 Python 在解析 `def bad_add` 那一刻就创建了唯一一个默认列表对象挂在函数对象上，后续每次无参调用都共享并修改这同一个对象；`good_add` 用不可变哨兵 `None` 占位，每次缺省进入函数体再临时新建独立 `[]`。
  - id: q6
    prompt: "追踪函数 `def tweak(x, xs): x = x + 10; xs.append(99)` 在调用 `n = 5; arr = [1, 2]; tweak(n, arr)` 之后外部 `n` 与 `arr` 的值，并说明如果希望在不影响外部 `arr` 的前提下生成新列表，函数内该怎么改写。"
    hint: "`x = x + 10` 重绑定局部名，而 `.append()` 原地修改共享列表；想保护外部列表需用 `list(xs)` 浅拷贝或 `xs + [99]` 创建新列表。"
    answer: |
      调用后 `n` 依然是 **`5`**，而 `arr` 变成了 **`[1, 2, 99]`**。`x` 指向不可变整数且函数内做的是局部重绑定，完全不影响外面的 `n`；`xs` 与外部 `arr` 指向同一个可变列表对象，`xs.append(99)` 直接改写了堆上的列表内容。

      若要求函数纯计算且不污染调用方列表，应改为先复制或拼接返回新列表：

      ```python
      def pure_append(xs, val):
          new_xs = list(xs)
          new_xs.append(val)
          return new_xs
      ```
glossary:
  - en: Function (def)
    zh: 函数
    note: 将特定计算任务封装命名、留出参数入口与 return 出口的可复用代码块
  - en: Parameter vs Argument
    zh: 形参与实参
    note: def 括号内声明的局部占位名是形参（parameter），调用时实际传入的对象值叫实参（argument）
  - en: Return Value
    zh: 返回值
    note: return 表达式将结果对象交回调用方并立刻结束该函数执行；无 return 则默认返回 None
  - en: Guard Clause
    zh: 提前返回守卫
    note: 函数开头针对非法输入或基准条件提前 return，避免深层 if-else 嵌套
  - en: Docstring
    zh: 文档字符串
    note: 紧接 def 下一行的三引号说明文字，供 help() 读取且作为项目代码规范检查要点
  - en: Local Scope
    zh: 局部作用域
    note: 函数内部参数与赋值的变量仅在该次调用期间存活，函数返回即销毁且不影响外部同名变量
  - en: Default Parameter
    zh: 默认参数
    note: 位于形参列表末尾的可选参数，仅在 def 执行时求值一次；可变容器默认值需用 None 替代
  - en: Call by Object Sharing
    zh: 按对象共享传递
    note: Python 实参传递引用副本：重绑定局部形参不改外部变量，原地修改可变容器则会反映到外部
  - en: UnboundLocalError
    zh: 局部未绑定异常
    note: 函数内某处写了赋值却在其之前先读取该名字，因编译器已将其判为局部变量而触发报错
  - en: Single Responsibility
    zh: 单一职责原则
    note: 每个函数专注完成一件明确小事（计算与 I/O 分离），便于独立测试与组装大型菜单程序
sources:
  - file: What_is_ a_funtion.pdf
    pages: "1–5"
    note: 函数三大收益（结构化/复用/库）、递归预览、内置函数与 round() 双参数差异
  - file: Self_defined_functions.pdf
    pages: "1–7"
    note: def 五要素骨架、snake_case 命名规范、return 结束机制与 return ≠ print
  - file: Parameters.pdf
    pages: "1–5"
    note: 位置传参顺序、禁止依赖全局状态的原则、局部变量独立性与默认参数规则
  - file: Example_writing_a_function.pdf
    pages: "1–2"
    note: 元音统计函数的“设计五问”方法论
  - file: Mutable_vs _immutable .pdf
    pages: "1–8"
    note: 可变与不可变传参机制、B = A 引用共享及 list_parameter.py 分析
  - file: New_type_None.pdf / The_structure_of_program.pdf
    pages: "1–3"
    note: NoneType、is None 判断及顶部放函数、主程序与循环分离的结构规范
  - file: 11_Chapter 5/1_Chapter 5 Code Examples/*.py
    pages: "1"
    note: add_one.py、greeting.py、list_parameter.py、none.py、returning_none.py、example_with_menu.py 源码
---

前五讲的程序都像一条自上而下的清单，重复逻辑一多就变得又长又难改。第 5 章引入程序工程的核心抽象单元——**函数（Function）**。它不仅把代码切成职责清晰、可重复调用与共享成库（模块铺垫）的独立积木，也彻底厘清了最令初学者困惑的三座大山：**`return` 与 `print` 的职责界限**、**可变默认参数的共享暗坑**，以及**不可变传参（`add_one`）与可变列表传参（`list_parameter`）的底层内存轨迹**。

---

## 1. def 五要素骨架、命名与 docstring 规范

一个自定义函数由关键字 `def`、函数名、圆括号参数列表、冒号 `:` 与缩进函数体五部分组成；习惯以**全小写加下划线（`snake_case`）**的动宾短语命名（如 `count_vowels`），严禁使用驼峰大写（留给第 7 讲的类）或漏掉末尾冒号与空括号 `()`。同时**函数体第一行应撰写三引号 `docstring`**，既能被 `help(func)` 读取，也是课程项目可读性评分的核心指标：

```python
def circle_area(r):
    """Return the area of a circle with radius r."""
    return 3.14159 * r ** 2

print(round(circle_area(2), 2))   # 12.57
print(round(6.7, 0), round(6.7))  # 7.0 7（有第 2 个参数返 float，默认 None 返 int）
```

还必须记住 Python 自上而下的执行顺序：**`def` 本身也是一条可执行语句**，它负责在内存中注册函数对象；因此必须**先定义、后调用**，把调用写在 `def` 之前会立刻报 `NameError`。按照课程 `The_structure_of_program.pdf` 规范，脚本顶部统一集中放置所有函数定义（函数之间相互调用的先后定义顺序不受影响），主调度逻辑集中放在文件下半段。

---

## 2. return 唯一出口与 None 契约（return ≠ print）

初学编程最频繁在 CodeGrade 失分的一句话提示是 `The function should return a value`。根本原因在于混淆了两种完全不同的动作：

- **`print(val)`**：把字符发往屏幕让人看，**不向调用者交回任何值**，函数结束时自动隐式返回 **`None`**。
- **`return val`**：**立刻终止当前函数执行**，并把对象 `val` 交还给调用表达式；`return` 之后同一路径里的任何语句都不会再执行。

```python
def add_print(a, b):
    print(a + b)        # 仅在屏幕打印 5，实际返回 None

def add_return(a, b):
    return a + b        # 交回整数 5 给调用方

x = add_print(2, 3)     # 打印 5，但 x 收到 None
y = add_return(2, 3)    # 不打印，y 收到 5
print("x is", x, "| y is", y)
```

当函数遇到边界出错（例如 `divide(10, 0)` 中分母为零）只写不带表达式的 `return` 或直接落出函数末尾时，返回值也是 `None`。判断变量是否为空值必须写成 **`if result is None:`**（使用身份运算符 `is` 匹配唯一单例），而不建议写成 `== None`。多分支函数推荐把错误或基准边界作为**守卫（Guard Clause）在函数开头提前 `return`**，让主逻辑保持浅层缩进。

---

## 3. 参数传递、默认参数与作用域模型

函数需要的全部外部数据都应当经由参数传入，而不是偷偷读取外部全局变量——这是确保函数可复用、可隔离测试的底线。调用函数时，实参按**位置顺序**一一对应绑给形参：个数不对触发 `TypeError`，顺序写反虽不报错却会语义颠倒。

当某些参数拥有常见默认配置时，可设置**默认参数（Default Parameter）**，规则有两条铁律：

1. **有默认值的参数必须全部靠右**：`def greet(name, greeting="Hello"):` 合法，写成 `def f(a=1, b):` 直接报 `SyntaxError`。
2. **默认参数绝不能使用可变对象（如 `[]` 或 `{}`）**：下面通过内存帧模型看清作用域与传参的全部秘密：

<figure class="diagram">
<svg viewBox="0 0 860 320" width="100%" role="img" aria-label="函数调用栈帧与对象共享对比图：左侧 add_one(y) 局部重绑定 nr 不改变外部 y；右侧 modify_parameter(my_list) 原地改写索引 0 与 2 直接同步改变外部 original_list">
  <defs>
    <marker id="arr-ch6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-ch6-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--warn)"/>
    </marker>
  </defs>
  <rect x="16" y="16" width="828" height="288" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <!-- Left Panel: Immutable Rebinding (add_one) -->
  <text x="220" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">不可变传参：add_one(y) 重绑定不改外值</text>
  <rect x="36" y="64" width="150" height="84" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="111" y="88" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--muted)">全局栈帧 (Caller)</text>
  <text x="111" y="114" text-anchor="middle" font-size="12" fill="var(--ink)">x = 10</text>
  <text x="111" y="134" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">y = 7</text>
  <rect x="36" y="176" width="150" height="104" rx="8" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="111" y="200" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent)">add_one 局部帧</text>
  <text x="111" y="224" text-anchor="middle" font-size="11.5" fill="var(--ink)">nr = nr + 1 (→ 8)</text>
  <text x="111" y="244" text-anchor="middle" font-size="11.5" fill="var(--ink)">x = 2 * nr (→ 16)</text>
  <text x="111" y="266" text-anchor="middle" font-size="11" fill="var(--muted)">局部 x 与外部 x 隔离</text>
  <rect x="266" y="84" width="120" height="44" rx="8" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="326" y="111" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--ok)">int(7) [不变]</text>
  <rect x="266" y="198" width="120" height="44" rx="8" fill="var(--surface-alt)" stroke="var(--accent)"/>
  <text x="326" y="225" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--accent)">int(8) [新对象]</text>
  <line x1="186" y1="128" x2="262" y2="108" stroke="var(--ok)" stroke-width="1.6" marker-end="url(#arr-ch6)"/>
  <line x1="186" y1="220" x2="262" y2="220" stroke="var(--accent)" stroke-width="1.6" marker-end="url(#arr-ch6)"/>
  <!-- Divider -->
  <line x1="422" y1="32" x2="422" y2="288" stroke="var(--line)" stroke-dasharray="4 4"/>
  <!-- Right Panel: Mutable Alias Mutation (list_parameter) -->
  <text x="634" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">可变传参：list_parameter 原地改共享列表</text>
  <rect x="448" y="64" width="166" height="66" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="531" y="88" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--muted)">全局栈帧 (Caller)</text>
  <text x="531" y="114" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">original_list</text>
  <rect x="448" y="176" width="166" height="104" rx="8" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="531" y="200" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--warn)">modify_parameter 局部帧</text>
  <text x="531" y="224" text-anchor="middle" font-size="11.5" fill="var(--ink)">my_list[2] = 33</text>
  <text x="531" y="244" text-anchor="middle" font-size="11.5" fill="var(--ink)">A = my_list; A[0] = 1000</text>
  <text x="531" y="266" text-anchor="middle" font-size="11" fill="var(--bad)">不重绑定，直接修改原列表！</text>
  <rect x="680" y="118" width="144" height="92" rx="8" fill="var(--bad-soft)" stroke="var(--bad)" stroke-width="1.5"/>
  <text x="752" y="146" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bad)">堆上唯一 list 对象</text>
  <text x="752" y="170" text-anchor="middle" font-size="11.5" fill="var(--ink)">原值: [1, 2, 3]</text>
  <text x="752" y="192" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bad)">改后: [1000, 2, 33]</text>
  <line x1="614" y1="108" x2="676" y2="144" stroke="var(--warn)" stroke-width="1.6" marker-end="url(#arr-ch6-warn)"/>
  <line x1="614" y1="224" x2="676" y2="178" stroke="var(--warn)" stroke-width="1.6" marker-end="url(#arr-ch6-warn)"/>
</svg>
<figcaption>Python 传参本质是传递对象引用的副本：重绑定局部变量只影响本地帧，原地下标或方法修改则会穿透影响外部容器。</figcaption>
</figure>

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么默认参数 box=[] 会在多次调用间串门？def 求值时机解析</summary>

1. **默认参数是函数对象的长期属性**：当你写下 `def add_item(value, items=[]):` 并运行这段定义时，Python 解释器**立刻且仅在此时**分配一次空列表 `[]`（存在该函数的 `__defaults__` 元组里）。之后每次不带第二个参数调用 `add_item(1)`、`add_item(2)`，参数 `items` 拿到的都是**同一个历史列表对象**。
2. **标准工业级修复模式**：永远用不可变单例 `None` 当默认值，把新建动作推迟到每一次调用的执行体内部：

```python
def add_item(value, items=None):
    if items is None:
        items = []
    items.append(value)
    return items
```

这样既保证 `add_item(3)` 与 `add_item(4)` 各自获得独立的 `[3]` 和 `[4]`，又能在调用方显式传入列表 `add_item(2, a)` 时按预期追加。

</details>

<details class="deep-dive" markdown="1">
<summary>深水推导：UnboundLocalError 词法编译规则与“按对象共享”传参实质</summary>

1. **为什么读在写前会报 `UnboundLocalError`？** 假设函数外有 `x = 10`，函数内写 `def bad(): print(x); x = 20`。很多人以为第一句会打印全局 `10`，第二句再改局部 `x`。实际上 Python 在编译 `def bad` 时扫描到函数体内有 `x = 20` 赋值，就把 `x` **整块判定为局部变量**；运行时执行到 `print(x)` 时该局部变量还没有被赋值过，于是直接抛出 `UnboundLocalError`！规范解法是把值作为参数传进函数，或先在局部初始化。
2. **重绑定 vs 原地变异**：对比 `add_one.py`（传入整数 `y = 7`，内部写 `nr = nr + 1`）与 `list_parameter.py`（传入 `[1, 2, 3]`，内部写 `my_list[2] = 33`）。在两个场景里，传入的都是对象引用副本；区别在于 `nr = ...` 把局部标签改贴到新对象 `8`，而 `my_list[2] = ...` 顺着引用直接篡改了共享列表的内部格子。若函数不想破坏调用方列表，务必在函数内先写 `items = list(items)` 或 `items = items[:]`（详见第 8 讲浅拷贝）。

</details>

---

## 4. 设计五问与模块化程序实战

面对一个文字需求（如“统计字符串里的元音数”或“建造多形状面积计算器”），课程给出的**设计五问**能让代码一气呵成：

1. **起什么名字？**（动词 + 名词，全小写下划线，如 `count_vowels`、`is_prime`）
2. **需要什么输入参数？**（明确数量、顺序与类型契约）
3. **返回什么结果？**（数值、`bool`、元组或 `None`——不要误写成 `print`）
4. **核心判定/计算规则是什么？**（写清边界守卫）
5. **需要累加或循环吗？**（确定初值与迭代结构）

| 设计五问（以元音统计 `count_vowels` 为例） | 具体工程决策 | 对应代码实现要点 |
| :--- | :--- | :--- |
| **1. 函数名** | `count_vowels` | 全小写下划线动宾结构，一眼看懂功能 |
| **2. 参数** | 单参数字符串 `text` | 禁止依赖外部全局变量，全部靠传参进入 |
| **3. 返回值** | 整数 `int`（元音总个数） | 用 `return count`，绝不在循环体内提前返回 |
| **4. 判定条件** | 大小写均统计 | 先 `text.lower()` 再用 `ch in "aeiou"` 简洁判定 |
| **5. 循环与累加** | 需要遍历每个字符 | 初值 `count = 0`，命中加 `1`，空串安全返回 `0` |

```python
def count_vowels(text):
    """Count ASCII vowels (a, e, i, o, u) in text, case-insensitively."""
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count

print(count_vowels("Programming is fun"), count_vowels(""))  # 5 0
```

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 追踪 add_one 与 list_parameter 执行轨迹（不可变重绑定 vs 原地修改）</div>

**问题**：不运行 Python，预测下面两段课程标准代码的全部打印输出，并逐句解释为什么 `y` 保持 `7` 而 `original_list` 却变成了 `[1000, 2, 33]`。

```python
def add_one(nr):
    nr = nr + 1
    x = 2 * nr
    return x

def modify_parameter(my_list):
    my_list[2] = 33
    A = my_list
    A[0] = 1000

x = 10
y = 7
print("returned:", add_one(y))
print("x and y now:", x, y)

original_list = [1, 2, 3]
modify_parameter(original_list)
print("list now:", original_list)
```

**追踪与解析**：

1. **`add_one(y)` 轨迹**：调用把 `y(7)` 绑给局部 `nr`；`nr = nr + 1` 使 `nr` 改绑到新整数 `8`；局部 `x` 算得 `16` 并返回。全局的 `x(10)` 与 `y(7)` 全程未被改绑，输出 `returned: 16` 与 `x and y now: 10 7`。
2. **`modify_parameter(original_list)` 轨迹**：形参 `my_list` 与外部 `original_list` 指向同一个列表；`A = my_list` 又多贴了一个别名 `A`。修改 `my_list[2]` 与 `A[0]` 都直接作用于同一份堆内存列表，最终输出 `list now: [1000, 2, 33]`。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 复现模块化菜单面积计算器 example_with_menu.py（含海伦公式与三边校验）</div>

**问题**：将课程 `example_with_menu.py` 拆解为“纯数学计算函数（圆、矩形、海伦公式三角形）+ 菜单调度逻辑”，并为三角形补充三边关系守卫，防止输入非法三边 `(1, 2, 10)` 开方得出复数！

```python
def circle_area(r):
    """Return circle area for positive radius r."""
    if r <= 0:
        raise ValueError("radius must be positive")
    return 3.14159 * r ** 2

def triangle_area(a, b, c):
    """Return triangle area via Heron's formula with triangle-inequality guard."""
    if a <= 0 or b <= 0 or c <= 0 or (a + b <= c) or (a + c <= b) or (b + c <= a):
        raise ValueError("invalid triangle sides")
    s = (a + b + c) / 2
    return (s * (s - a) * (s - b) * (s - c)) ** 0.5

def is_prime(n):
    """Return True iff integer n >= 2 is prime."""
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True

print("circle:", round(circle_area(2), 2))
print("triangle:", round(triangle_area(3, 4, 5), 2))
print("primes < 15:", [k for k in range(2, 15) if is_prime(k)])
```

**追踪与解析**：输出 `circle: 12.57`、`triangle: 6.0` 与 `primes < 15: [2, 3, 5, 7, 11, 13]`。每个函数职责纯粹、不混入 `input()`/`print()` 从而可以脱离菜单独立测试；`triangle_area(1, 2, 10)` 若不加三角不等式守卫，计算 `(s - c)` 为负数会导致 `** 0.5` 意外算出 Python 复数 `complex`，加上守卫后在边界处安全拦截。

</div>

---

## 5. 自检与调试方法清单

写完任何包含自定义函数的脚本后，按以下五条底线检查：

1. **核查返回值**：题目要求“返回”的路径必须写 `return` 而非 `print`；无 `return` 返回 `None`，用 `is None` 判断。
2. **清点参数契约**：调用时位置参数个数与顺序完全匹配；默认参数全部靠右，且**绝不把 `[]`/`{}` 直接写成默认值**。
3. **检查 docstring 与单一职责**：函数体首行写清简洁 docstring；计算函数内部不夹杂 `input()`，超过 20 行考虑拆解。
4. **隔离外部状态**：确认没有在函数内偷偷依赖全局变量，也没有在既读又写局部变量时引发 `UnboundLocalError`。
5. **警惕可变容器副作用**：确认列表参数被函数修改是否符合需求意图；不需要副作用时先 `list(items)` 复制。
