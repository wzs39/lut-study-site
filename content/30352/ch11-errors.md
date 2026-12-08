---
id: 30352/ch11-errors
course_id: "30352"
slug: ch11-errors
chapter: 第 9 章 错误与异常
order: 11
archetype: stem
quality: handcrafted
title: ⑪ 错误、异常与调试
subtitle: Errors, Exceptions and Debugging
tldr: 区分语法、运行时与逻辑三类错误，掌握 traceback 回溯与 try/except 容错循环设计。
prerequisites:
  - 条件分支、while/for 循环与函数返回值（Chapter 3 / Chapter 4 / Chapter 5）
  - 文本文件 open() 读取与 int()/float() 类型转换（Chapter 2 / Chapter 7）
outcomes:
  - 准确区分语法错误、运行时异常与逻辑错误的发生时机，判断各自能否被 try/except 捕获
  - 掌握 TypeError、NameError、IndexError、ValueError、ZeroDivisionError 与 FileNotFoundError 的触发条件
  - 按照“先看最后一行、再由下往上定位自写代码帧”的顺序高效解读 Traceback 调用栈
  - 写出作用域精确的 try/except 块、as e 异常读取、按具体到宽泛排序的多 except 与重试循环
  - 结合 print 追踪、调试器断点、单元测试与 CodeGrade 返回值反馈系统性定位并验证修复逻辑缺陷
exam_points:
  - tier: must
    title: 三类错误（语法 / 运行时 / 逻辑）的本质区分与可捕获性
    detail: 语法错误在运行前被解析器拦截，无法用 try 捕获；运行时异常发生在某行执行瞬间，是 try/except 的唯一捕获对象；逻辑错误不报错但输出偏离预期，只能靠测试与对照排查。
  - tier: must
    title: 高频异常触发条件（重点辨析 ValueError vs TypeError）
    detail: ValueError 是“参数类型正确但内容值非法”（如 int("abc") 或 int("2.5")）；TypeError 是“操作对象类型根本不兼容”（如 "a" + 1 或 len(5)）。此外下标越界抛 IndexError，映射缺键抛 KeyError。
  - tier: must
    title: Traceback 调用栈回溯的正确阅读顺序
    detail: 读 traceback 永远先看最后一行确定异常类型与原因消息，再顺着 "most recent call last" 从下往上找回自己源代码的文件名与行号，避免在第三方库帧里迷路。
  - tier: must
    title: 多 except 排序原则与输入校验重试循环结构
    detail: 多个 except 必须把具体异常（ValueError、ZeroDivisionError）写在前面，宽泛基类 Exception 写在最后；在 while True 重试循环中，break 必须放在 try 块内全部成功之后的末尾。
  - tier: warn
    title: 裸 except:/pass 吞异常与 except Exception 返回空列表的静默误导
    detail: "裸 except: 会连用户 Ctrl+C（KeyboardInterrupt）一起拦截；except: pass 或 except Exception: return [] 会把网络故障、代码缺陷与“真的没数据”混为一谈，掩盖真正故障。"
  - tier: warn
    title: break 放错进 except 分支与滥用异常替代可预知分支判断
    detail: "把 break 写进 except 会变成“一出错就退出”；把整段程序塞进 try 会掩盖定位线索。对除零或下标长度等可预知边界，能用 if y != 0: 就不要先除再捕获异常。"
practice:
  - id: q1
    prompt: 判断下列五段代码的错误类别（语法错误 / 运行时错误），并写出运行时错误对应的具体异常名称：① `if x > 1` 后漏掉冒号；② `10 / 0`；③ `int("abc")`；④ `print("a"`；⑤ `len(5)`。
    hint: 先问“解释器在执行第一行指令前能否通过语法检查”；再区分类型不匹配（TypeError）与值不合法（ValueError）。
    answer: ① 和 ④ 属于**语法错误（SyntaxError）**，因漏写冒号或括号未闭合，程序在解析阶段即被拒绝运行，无法被 `try` 捕获；②③⑤ 属于**运行时错误**，依次抛出 `ZeroDivisionError`、`ValueError`（类型是字符串但内容非整数）与 `TypeError`（`len()` 不支持整数类型）。
  - id: q2
    prompt: 编写函数 `safe_int(s)`：若 `s` 可以转为整数则返回该整数，若转换内容非法则返回 `None`。为什么不应写成 `except Exception:`？
    hint: 思考只捕获 ValueError 与宽泛捕获 Exception 在传入非法类型（如列表 [1, 2]）时的行为差别。
    answer: |
      ```python
      def safe_int(s):
          try:
              return int(s)
          except ValueError:
              return None
      ```

      这里应当收窄为 `except ValueError:`。若宽泛写 `except Exception:`，一旦调用方误传入列表或对象引发 `TypeError`，错误也会被静默吞掉变成 `None`，掩盖上游调用类型错误。
  - id: q3
    prompt: 编写循环读入两个整数 `a`、`b` 并打印 `a / b`，要求输入非整数时提示重输，除数为 `0` 时也提示重输，直到成功算出结果才退出。说明为什么不能把 `b == 0` 留在成功后执行。
    hint: 把两步 input 与转换放进同一个 try，再用两个 except 或显式检查处理零除；确认 break 只在除法成功后执行。
    answer: |
      ```python
      while True:
          try:
              a = int(input("Dividend: "))
              b = int(input("Divisor: "))
              result = a / b
              print("Result:", result)
              break
          except ValueError:
              print("Please enter valid integers.")
          except ZeroDivisionError:
              print("Divisor cannot be zero.")
      ```

      `result = a / b` 与 `break` 必须在同一成功路径末尾：任何一行抛异常都会立即跳过 `break` 进入对应 `except`，保证用户不输入合法非零整数就不会提前退出循环。
  - id: q4
    prompt: 某同学编写 `L = [1, 2, 3]; print(L[3])` 导致崩溃，另一处字典查询 `d = {}; print(d["x"])` 也发生崩溃。分别指出两者抛出的异常名并最小复现空容器版本，再写出安全读取列表第 10 个元素（下标 `9`）的推荐方式。
    hint: 区分序列按位置索引失败与映射按键查找失败的异常类型，思考“可预知长度判断”与 try/except 的取舍。
    answer: |
      `L[3]` 因下标越界抛出 **`IndexError`**（最小复现 `[][0]`）；`d["x"]` 因键不存在抛出 **`KeyError`**（最小复现 `{}["x"]`）。若要安全取第 10 个元素，推荐先用长度判断：`L[9] if len(L) > 9 else None`；只有在无法预先判断或接口约定捕获时才写 `try: return L[9] except IndexError: return None`。
  - id: q5
    prompt: |
      为什么在数据加载函数里写 `except Exception: return []` 会严重误导调用方？遇到 `except:` 不写异常名又会带来什么终端交互问题？
    hint: 从“空业务数据”与“故障/bug 掩盖”的可区分性，以及 Ctrl+C 对应的异常基类思考。
    answer: |
      `except Exception: return []` 把“文件确实为空”“权限/解析失败”“函数内部拼写变量名引发 `NameError`”三种性质完全不同的事件全部伪装成合法的空列表 `[]`，调用方无法区分并可能基于空数据继续错误决策（如误删账户）。而裸 `except:` 会捕获继承自 `BaseException` 的 `KeyboardInterrupt` 与 `SystemExit`，导致用户连按 `Ctrl+C` 都无法中止死循环。
  - id: q6
    prompt: 在 `try ... finally` 结构中，为什么通常不在 `finally:` 块内部写 `return` 语句？另外说明如何利用 `raise ... from exc` 保留原始错误线索。
    hint: 思考 finally 总会最后执行的特性对 try 返回值及正在向外传播的异常会造成什么覆盖效果。
    answer: |
      `finally:` 无论 `try` 成功返回还是抛出异常都必定执行，若在 `finally` 里写入 `return` 语句，它会**强制覆盖 `try` 块的原始返回值，甚至把正在向上传播的未捕获异常直接吞没**，因此 `finally` 应专用于关闭文件等清理工作而不放 `return`。若需把底层 `ValueError` 包装成更清晰的业务错误同时不丢失原始堆栈，应写 `raise ValueError("expected an integer") from exc`。
glossary:
  - en: syntax error
    zh: 语法错误
    note: 违背 Python 词法或文法规则（如漏冒号、缩进错、关键字作变量名），运行前即被拦截
  - en: runtime error
    zh: 运行时错误
    note: 语法合法但在执行某条语句时因非法操作或环境问题崩溃，可由 try/except 捕获
  - en: logical error
    zh: 逻辑错误
    note: 程序能顺利运行且无任何报错，但计算结果违背业务意图，需靠测试定位
  - en: exception
    zh: 异常对象
    note: Python 在运行时错误发生时创建的描述实例，携带错误类型与详细说明消息
  - en: traceback
    zh: 调用栈回溯
    note: 自最外层调用向下展开至崩溃点的完整函数调用链报告，最末行标明异常类型
  - en: try / except
    zh: 异常捕获块
    note: try 包裹高风险核心语句，except 按异常类型匹配并执行降级或重试恢复逻辑
  - en: ValueError / TypeError
    zh: 值错误 / 类型错误
    note: ValueError 指类型合适但值非法（int("abc")）；TypeError 指操作数类型不兼容（"a"+1）
  - en: IndexError / KeyError
    zh: 越界错误 / 缺键错误
    note: 访问序列不存在下标时抛 IndexError；访问字典不存在的键时抛 KeyError
  - en: raise
    zh: 主动抛出异常
    note: 在前置校验发现非法输入或违背业务不变量时显式触发异常（可用 from exc 保留原因链）
  - en: finally
    zh: 必定收尾块
    note: 无论 try 中是否发生异常或提前返回都会执行的资源清理块，忌在其中使用 return
  - en: debugging
    zh: 调试
    note: 借助 print 状态追踪、断点调试器、同伴复核与单元测试定位并消除缺陷的过程
  - en: unit test
    zh: 单元测试
    note: 针对单个函数构造正常、边界与异常三类“输入 → 期望输出”断言的自动化校验
sources:
  - file: Errors.pdf
    pages: "p2–p7"
    note: 程序错误的三维分类、常见语法/运行时实例及四层递进调试手段
  - file: Run-time_errors.pdf
    pages: "p2–p11"
    note: 八类常见运行时异常触发示例与 Traceback 调用栈逐行拆解方法
  - file: Handling_exceptions.pdf
    pages: "p2–p6"
    note: try/except 语义、as e 异常对象提取、多 except 顺序及 KeyboardInterrupt 中断处理
  - file: 15_Chapter 9 Code Examples (Example1.py / Example2.py / Example3.py)
    pages: "全文"
    note: 整数输入重试循环、Exception as e 诊断及多异常分支联合容错范例
  - file: CG Guide 2026.pdf
    pages: "第 3–4 节"
    note: CodeGrade AutoTest 预期输出比对机制与 "should return a value" 常见判错解读
---

编写程序时，超过一半的工程时间往往花在诊断与修复错误（Bug）上。面对屏幕上的红色报错信息，盲目改动代码只会引入新问题；真正高效的开发者懂得把缺陷精确归类，用 **Traceback** 快速锁定第一现场，再用作用域精准的 **`try / except`** 把不可控的外部失败与自身的代码逻辑缺陷隔离开。

---

## 1. 错误的三分类与语法陷阱

Python 中的程序错误按**发现时机**与**可捕获性**严格分为三类，三者的排查手段截然不同：

| 错误类型 | 发现时机 | 典型诱因 | 能否被 `try / except` 捕获 |
| :--- | :--- | :--- | :--- |
| **语法错误（Syntax Error）** | 代码运行前（解析阶段） | 漏冒号、缩进不一致、括号未闭合、`10 = x`、拿关键字 `def` 当变量名 | **不能**——整份脚本根本无法启动 |
| **运行时错误（Runtime Error）** | 执行到某行语句瞬间 | 除零 `10 / 0`、类型不匹配 `"a" + 1`、越界、缺文件 | **能**——`try / except` 的唯一捕获对象 |
| **逻辑错误（Logical Error）** | 全程跑完、无任何报错 | `elif` 条件顺序写反、循环差一次、初值设错、误用 `print` 代替 `return` | **不能**——只能靠用例断言与状态追踪发现 |

### 1.1 语法错误的“晚一行报错”现象

以下五类写法会在运行前直接被解释器拦下：

```python
if x > 5              # 1. 漏掉结尾冒号
    print("big")

if 5 > 2:
print("no indent")    # 2. 块内未缩进（IndentationError）

print("a"             # 3. 括号未闭合
10 = x                # 4. 赋值左侧不能是字面量
def = "house"         # 5. 保留关键字不能充当变量名
```

诊断 `SyntaxError` 时要注意一个高频规律：**报错箭头 `^` 指向的行号往往比真正漏字符的位置晚一行**。例如上例第 3 处 `print("a"` 未闭合圆括号，解释器常常要继续读到下一行发现结构矛盾才停下报错，因此检查行号的同时务必回看**上一行**。

---

## 2. 运行时异常全景与 Traceback 回溯定位

当语法检查通过、程序在执行途中遇到无法完成的指令时，Python 会创建并抛出一个**异常对象（Exception）**。下表汇总了初学与项目实战中最常遇到的八种内建异常：

| 异常名称 | 触发条件 | 最小复现示例 |
| :--- | :--- | :--- |
| `TypeError` | 对**不兼容的数据类型**执行运算或函数调用 | `"hello" + 5`、`len(5)` |
| `ValueError` | 传入**类型正确但具体值非法**的参数 | `int("abc")`、`int("2.5")` |
| `NameError` | 使用了从未赋值或拼写错误的标识符 | `print(total)`（未定义 `total`） |
| `IndexError` | 序列（列表/字符串/元组）下标越界 | `[1, 2][5]`、`[][0]` |
| `KeyError` | 访问字典中不存在的键或集合删除缺失元素 | `{}["missing"]` |
| `AttributeError` | 对象所属类不存在该方法或属性 | `"abc".push("d")` |
| `ZeroDivisionError` | 除法 `/`、`//` 或取模 `%` 的右操作数为零 | `10 / 0`、`5 % 0` |
| `FileNotFoundError` | 只读模式打开不存在的文件路径 | `open("nope.txt", "r")` |
| `ImportError` / `ModuleNotFoundError` | 模块拼写错误、未安装或模块内无该导出名 | `import datetimes` |

> **核心辨析：`ValueError` vs `TypeError`**——`int("abc")` 报错是 `ValueError`，因为 `int()` 本来就接受字符串，只是 `"abc"` 的内容无法解析成十进制数字；而 `int([1, 2])` 或 `"a" + 1` 报错则是 `TypeError`，因为传入的数据类型本身就不在操作支持范围内。

### 2.1 从下往上读懂 Traceback 调用栈

当多层函数嵌套调用发生崩溃时，Python 会打印**调用栈回溯（Traceback）**：

```python
def divide(x, y):
    return x / y

print(divide(7, 0))
```

```text
Traceback (most recent call last):
  File "demo.py", line 4, in <module>
    print(divide(7, 0))
  File "demo.py", line 2, in divide
    return x / y
ZeroDivisionError: division by zero
```

解读准则高度固定：**“先读最后一行，再从下往上找自己写的代码帧”**。`"most recent call last"` 表明最下方那一行代码最接近崩溃瞬间：最后一行揭示了异常类型 `ZeroDivisionError` 与原因；往上一层指向 `demo.py` 第 2 行的 `return x / y`；再往上一层指向主程序第 4 行的发起点 `divide(7, 0)`。在引入第三方库时，先跳过底层库帧，直接找回属于自己项目文件名的最靠下那一帧，定位效率最高。

下图对比了 Traceback 的自底向上诊断顺序，以及 `try / except` 的执行分岔与重试控制流：

<figure class="diagram">
<svg viewBox="0 0 860 315" width="100%" role="img" aria-label="Traceback 定位路径与 try/except 控制流双栏图：左栏展示从最末行异常类型反向追踪自写代码帧；右栏展示 while True 重试循环中 try 成功路径执行 break 与 except 失败路径继续重试的对比">
  <defs>
    <marker id="arr-err" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-err-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--warn)"/>
    </marker>
  </defs>
  <rect x="8" y="8" width="844" height="299" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <!-- Left Panel: Traceback reading order -->
  <text x="218" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">Traceback 调用栈逆向诊断路径</text>
  <rect x="28" y="54" width="320" height="52" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="44" y="75" font-size="11.5" font-weight="600" fill="var(--ink)">Frame 1: File "demo.py", line 4 in &lt;module&gt;</text>
  <text x="44" y="94" font-size="10.5" fill="var(--muted)">发起调用点：print(divide(7, 0))</text>
  <rect x="28" y="122" width="320" height="52" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="44" y="143" font-size="11.5" font-weight="700" fill="var(--accent)">Frame 2: File "demo.py", line 2 in divide</text>
  <text x="44" y="162" font-size="10.5" fill="var(--ink)">直接崩溃行：return x / y（第 2 步定位此处）</text>
  <rect x="28" y="190" width="320" height="58" rx="6" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="44" y="213" font-size="12" font-weight="700" fill="var(--warn)">ZeroDivisionError: division by zero</text>
  <text x="44" y="233" font-size="10.5" fill="var(--ink)">第 1 步先看末行：认清异常名与参数矛盾</text>
  <!-- Bottom-up arrow on left -->
  <line x1="376" y1="224" x2="376" y2="82" stroke="var(--warn)" stroke-width="2" marker-end="url(#arr-err-warn)"/>
  <text x="392" y="155" font-size="11" font-weight="700" fill="var(--warn)" text-anchor="middle" transform="rotate(-90 392 155)">自底向上追查</text>
  <text x="188" y="276" text-anchor="middle" font-size="10.5" fill="var(--muted)">先看最后一行类型，再跳过系统库帧锁定自己文件中的最近帧</text>
  <!-- Divider -->
  <line x1="428" y1="24" x2="428" y2="292" stroke="var(--line)" stroke-dasharray="4 4"/>
  <!-- Right Panel: try/except retry loop -->
  <text x="642" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">while True 输入重试与异常分岔控制流</text>
  <rect x="522" y="52" width="240" height="36" rx="6" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="642" y="75" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">进入 try: x = int(input(...))</text>
  <line x1="582" y1="88" x2="542" y2="124" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arr-err)"/>
  <line x1="702" y1="88" x2="742" y2="124" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arr-err-warn)"/>
  <rect x="446" y="128" width="176" height="62" rx="6" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="534" y="150" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ok)">转换成功路径</text>
  <text x="534" y="170" text-anchor="middle" font-size="10.5" fill="var(--ink)">执行后续业务与 break 跳出</text>
  <rect x="652" y="128" width="184" height="62" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="744" y="150" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--warn)">抛出 ValueError</text>
  <text x="744" y="170" text-anchor="middle" font-size="10.5" fill="var(--ink)">跳过 break，直入 except 提示</text>
  <path d="M 744 190 L 744 214 L 820 214 L 820 70 L 766 70" fill="none" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arr-err-warn)"/>
  <text x="780" y="232" text-anchor="end" font-size="10.5" fill="var(--warn)">回到循环顶部重试</text>
  <rect x="454" y="246" width="374" height="36" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="641" y="268" text-anchor="middle" font-size="11" fill="var(--ink)">铁律：具体异常放前面，Exception 放最后；绝不写 except: pass</text>
</svg>
<figcaption>Traceback 调用栈逆向排查顺序与 try/except 重试循环的成功/异常路径分离。</figcaption>
</figure>

---

## 3. `try / except` 捕获、多分支顺序与重试循环

异常处理让程序在遭遇外部输入或文件缺失等意外时平稳降级，而非直接崩溃。设计 `try / except` 必须严格遵守**“小范围包裹、具体异常在前、捕获后给出路”**三项原则。

### 3.1 捕获具体异常与获取异常对象 `as e`

```python
try:
    number = int(input("Give an integer: "))
    print("You gave", number)
except ValueError as e:
    print("Invalid input:", e)
```

只把真正可能失灵的转换行放进 `try` 块，才能确保如果后面打印语句出现 `NameError`，不会被意外吞掉。课程示例 `Example2.py` 展示了 `except Exception as e:`配合 `type(e)` 与 `print(e)` 打印错误类和消息，但工程上应优先捕获明确预期的异常类（如 `ValueError`），因为 `Exception` 会把程序员自己的代码笔误也一并接住。

### 3.2 多 `except` 分支顺序与输入重试循环

当一段代码可能同时引发输入格式错误、除零错误与用户键盘中断时（课程示例 `Example3.py`），多个 `except` 必须按**子类/具体在前、宽泛基类在后**排列，且在 `while True` 校验循环中，**`break` 只能写在 `try` 块成功完成业务之后**：

```python
while True:
    try:
        x = int(input("Enter an integer: "))
        y = 10 / x
        print(y)
        break                       # 必须置于 try 成功路径最末
    except ValueError:
        print("Invalid input. Please enter an integer.")
    except ZeroDivisionError:
        print("Division by zero error. Give other number than zero.")
    except KeyboardInterrupt:
        print("User interrupted the program.")
        break
```

> **两大反模式禁区**：① **裸 `except:` 或 `except: pass`**：会捕获包括 `Ctrl+C`（`KeyboardInterrupt`）在内的所有中断，并让程序在“静默错误”状态下继续向后乱算；② **`except Exception: return []`**：把网络断线、代码 bug 与“真正没有记录”混淆成空列表返回值。

<details class="deep-dive" markdown="1">
<summary>深水推导：异常边界设计、主动 raise ... from exc 与 finally 的 return 陷阱</summary>

1. **区分输入格式错误与业务规则违反**：底层转换失败抛 `ValueError` 时，可用 `raise ... from exc` 包装成语义更明确的错误同时保留底层因果链；而逻辑边界（如要求正数）则直接主动 `raise`：

```python
def parse_positive(text):
    try:
        value = int(text)
    except ValueError as exc:
        raise ValueError("expected an integer") from exc
    if value <= 0:
        raise ValueError("expected a positive value")
    return value
```

2. **不用异常代替可预知的正常判断**：若只需防止除零或越界，`if y != 0:` 或 `if len(L) > idx:` 比“故意除零再用 `try/except` 接住”可读性更高、意图更明确；异常处理应当留给难以预判的外部输入或磁盘 I/O。
3. **`finally` 中绝不放 `return`**：`finally:` 语句块无论 `try` 正常返回还是抛出未捕获异常都会强制执行。若在 `finally` 中编写 `return`，它会覆盖 `try` 的返回值并**静默压制正在传播的异常**。此外，`assert` 用于检查开发阶段内部不变量（运行加 `-O` 时会被关闭），不可用于替代面对用户的输入校验。

</details>

---

## 4. 逻辑错误排查、调试四步法与 CodeGrade 反馈

**逻辑错误（Logical Error）** 不会打印任何红色 Traceback，程序往往畅通无阻地跑完却交出错误答案。课程按排查成本从低到高总结了四级调试策略：

1. **关键点 `print` 追踪**：打印变量当前值与 `type(x)`，把不可见的执行分支与数据类型摊开在屏幕上；
2. **交互式调试器（Debugger）**：在 IDLE 的 `Debug` 菜单开启步进调试、设断点并观察每行之后的状态变化；
3. **代码复核（Peer Review）**：换一双眼睛阅读，快速揪出“你以为自己写了、其实条件写反了”的视觉盲区；
4. **单元测试（Unit Testing）**：针对函数编写覆盖正常值、边界值与非法值的最小“输入 → 期望输出”测试。

在 **CodeGrade** 自动评分体系中，常见的两种反馈直接对应逻辑调试线索：看见 `Expected: 7 / Received: 3` 说明函数存在逻辑或边界计算错误；看见 `The function should return a value` 则说明函数体内误用了 `print(...)` 而忘了 `return` 返回值。

### 4.1 一次完整的 Bug 诊断闭环

假设我们要判断用户输入年龄是否成年：

```python
age = input("Age: ")
if age >= 18:
    print("adult")
```

输入 `20` 后崩溃，报错 `TypeError: '>=' not supported between instances of 'str' and 'int'`。按标准四步闭环排查：

1. **读末行**：`str` 与 `int` 不能用 `>=` 比较；
2. **回溯帧**：指向 `if age >= 18:`；
3. **查来源**：上一行 `input()` 永远返回 `str`；
4. **修复并做异常扩展测试**：先改为 `age = int(input("Age: "))`，验证 `20` 与 `17`；再故意输入 `"abc"` 观察 `ValueError`，此时才确定要在 `int(input(...))` 外围精确加上 `try/except ValueError` 重试循环。

<details class="deep-dive" markdown="1">
<summary>深水推导：调试黄金原则——先让程序崩溃暴露真相，再精准加装防御</summary>

在开发早期千万不要急着用外层大 `try/except Exception` 把整个主程序包起来。调试阶段应当**放任程序在缺陷处彻底崩溃**，让完整的 Traceback 把真正出错的行号与变量类型毫无保留地打印出来；只有当逻辑 bug 全部修清、需要面向最终用户兜底外部输入（如输错数字、找不到文件）时，才在最小作用域内加装精准的 `try/except`。

</details>

---

## 5. 异常处理典型例题与自查清单

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 健壮整数输入循环（输入小数点字符串也会被拦截）</div>

编写循环不断提示用户输入整数，直到输入合法整数才退出并打印平方值。

```python
while True:
    try:
        n = int(input("Enter an integer: "))
        break
    except ValueError:
        print("Not an integer, try again.")

print("You entered", n)
print("Its square is", n * n)
```

测试交互轨迹：输入 `"abc"` 或 `"2.5"` 时，`int()` 都会抛出 `ValueError`（因为字符串 `"2.5"` 含小数点，不是合法整数字面量），立即跳转 `except` 提示重输；仅当输入 `"12"` 成功转为 `12` 后才触及 `break`，最终输出 `12` 与 `144`。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 多异常分支处理两数相除与文件缺失防护</div>

对两个输入整数做除法并分别捕获格式错误与除零错误，再演示读取用户指定文件时的容错模式：

```python
try:
    a = int(input("Dividend: "))
    b = int(input("Divisor: "))
    print("Result:", a / b)
except ValueError:
    print("Both inputs must be integers.")
except ZeroDivisionError:
    print("Cannot divide by zero.")

filename = input("File name: ")
try:
    file = open(filename, "r", encoding="utf-8")
    lines = file.readlines()
    file.close()
    print("lines:", len(lines))
except FileNotFoundError:
    print("No such file:", filename)
```

输入 `10` 与 `ten` 时，`int("ten")` 抛 `ValueError` 并跳过除法；输入 `10` 与 `0` 时，`a / b` 抛 `ZeroDivisionError`。文件部分把 `file.close()` 写在 `open()` 成功后的 `try` 内，保证只有打开成功才关闭，若路径缺失则平滑转入 `except FileNotFoundError` 提示。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 3 · 诊断“永远走不到的分支”逻辑错误</div>

观察下面代码，为什么输入 `25` 时打印 `"positive"` 而永远不会打印 `"large"`？

```python
n = int(input("n: "))
if n > 0:
    print("positive")
elif n > 10:
    print("large")
```

这是典型的**分支覆盖逻辑错误**（零报错但行为错误）：任何满足 `n > 10` 的整数必然先满足 `n > 0`，因此程序在第一个 `if` 命中后直接结束多路分支，`elif n > 10:` 成为不可达死分支。修正方法是**把更窄的条件写在前面**（先判断 `if n > 10:`，再写 `elif n > 0:`），并用边界测试集 `0, 1, 10, 11` 逐一验证输出契约。

</div>

### 报错诊断与容错编码清单

1. **Traceback 先读末行**：认准 `ValueError`（值非法）与 `TypeError`（类型不兼容）等异常名，再逆向找回自己的代码行。
2. **窄作用域与排序**：`try` 只包住高风险那几行；多 `except` 坚持具体异常在前、`Exception` 在后。
3. **拒绝静默吞错**：不用裸 `except:` 或 `except: pass`；捕获后必须提示、记录、重试或包装 `raise ... from exc`。
4. **循环与清理**：重试循环里 `break` 放在 `try` 成功之后；`finally` 只做资源释放，不放 `return`。
5. **逻辑先测后包**：开发期先放开崩溃找 bug，用边界值验证函数返回值而非盲目包 `try`。
