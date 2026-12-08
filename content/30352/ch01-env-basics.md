---
id: 30352/ch01-env-basics
course_id: '30352'
slug: ch01-env-basics
chapter: 第 1 章 入门：类型、运算与输入输出
order: 1
archetype: stem
quality: handcrafted
title: ① 环境、变量与数据类型
subtitle: Setup, Variables and Data Types
tldr: 建立 Python 3.13 执行模型：环境差异、名字到对象的绑定顺序、五大基础类型、显式转换与浮点容差。
prerequisites:
  - 具备基本计算机文件管理与命令行打开终端的操作经验
  - 了解十进制数、小数四舍五入与基础代数表达式概念
outcomes:
  - 区分 .py 源脚本、交互式提示符（>>>）、IDLE-Mod 打包提交与系统终端的职责边界
  - 跟踪赋值语句先右后左的求值绑定轨迹，解释不可变对象重绑定为何不会联动别名
  - 辨析 int、float、str、bool、NoneType 五大基础类型与合法标识符命名规范
  - 准确区分 int() 朝零截断、// 向负无穷取整与 round() 银行家舍入，并处理浮点近似比较
exam_points:
  - tier: must
    title: 赋值先求右侧再绑定左侧，整数不可变
    detail: 赋值语句 `x = x + 1` 先读取当前 `x` 算出新对象，再将名字 `x` 重新绑定到新整数对象。若 `x` 此前未绑定任何对象，右侧读取会直接抛出 `NameError`；执行 `b = a; a = a + 1` 后，`b` 仍指向原整数对象而不会随 `a` 同步改变。
  - tier: must
    title: 类型决定运算符语义，字符串 * 与 + 的陷阱
    detail: 引号中的数字（如 `"120"`）是 `str` 而非数值。`"120" * 2` 执行序列重复得到 `"120120"`，`"12" + "3"` 拼接为 `"123"`，而 `"12" + 3` 直接触发 `TypeError`。必须先按语义显式调用 `int()` 或 `float()` 转换后再算术运算。
  - tier: must
    title: int() 朝零截断 vs // 向下取整 vs round() 银行家舍入
    detail: "`int(-3.7)` 朝零截断得 `-3`（返回 `int`）；`-3.7 // 1` 向负无穷取整得 `-4.0`（返回 `float`）；`round(2.5)` 采用四舍六入五成双得 `2`（`int`），而 `round(2.5, 0)` 返回 `2.0`（`float`）。"
  - tier: must
    title: int() 不解析小数文本，非法转换触发 ValueError
    detail: "`int(\"12.5\")` 会抛出 `ValueError: invalid literal for int() with base 10: '12.5'`，因为整数转换只接受整数语法字符串（允许两侧空白如 `\" 12 \"`）。若需求允许小数文本再截断取整，须显式写为 `int(float(text))`。"
  - tier: warn
    title: 浮点近似精度与 == 精确比较陷阱
    detail: 十进制 `0.1` 与 `0.2` 在 IEEE 754 二进制浮点中均为无限循环小数，导致 `0.1 + 0.2 == 0.3` 求值为 `False`（实际和为 `0.30000000000000004`）。近似实数比对必须使用 `math.isclose()` 设定合理容差，不可直接用 `==`。
  - tier: warn
    title: 覆盖内置名称与混淆 print 外观的隐藏错误
    detail: 切勿使用 `str`、`list`、`int` 作为变量名（例如 `str = "2.5"` 会屏蔽内置 `str()` 函数）；同时 `print(3)` 与 `print("3")`、`print(None)` 与 `print("None")` 在终端视觉外观完全一致，排查类型错误必须用 `type()` 或 `repr()`。
practice:
  - id: q1
    prompt: 在 Python 3 中分别计算 `int(-3.7)`、`-3.7 // 1`、`round(-3.5)` 与 `round(-3.5, 0)` 的值与返回类型，并说明各自遵循的取整规则。
    hint: 分别核对“朝零截断”、“向负无穷取整”与“四舍六入五成双（银行家舍入）”，同时留意是否传入第二个参数对返回类型的影响。
    answer: |
      ```python
      print(int(-3.7), type(int(-3.7)).__name__)
      print(-3.7 // 1, type(-3.7 // 1).__name__)
      print(round(-3.5), type(round(-3.5)).__name__)
      print(round(-3.5, 0), type(round(-3.5, 0)).__name__)
      ```

      输出依次为 `-3 int`、`-4.0 float`、`-4 int`、`-4.0 float`。`int()` 直接丢弃小数部分朝零截断；`//` 向负无穷方向取不超过商的最大整数，且含浮点操作数时返回 `float`；`round(-3.5)` 遇到 `.5` 中点向偶数 `-4` 靠拢并返回 `int`，而带第二参数 `0` 的 `round(-3.5, 0)` 保持 `float` 类型。
  - id: q2
    prompt: 判断下列 6 个名字哪些是 Python 合法变量名，并指出非法项的具体错误原因以及不推荐使用的隐患项：`2nd_score`、`my-var`、`_tmp`、`class`、`total_2`、`str`。
    hint: 对照标识符首字符、允许字符集、Python 保留关键字以及内置函数名覆盖风险四条规则逐一审查。
    answer: |
      合法且推荐的是 `_tmp` 与 `total_2`；`str` 语法合法但严重不推荐，因为它会覆盖内置 `str()` 构造函数，导致后续 `str(42)` 抛出 `TypeError: 'str' object is not callable`。

      其余三项均非法：`2nd_score` 以数字开头触发 `SyntaxError`；`my-var` 中的 `-` 被解析为减号运算符；`class` 是 Python 保留关键字，不能用作标识符。
  - id: q3
    prompt: 已知字符串 `raw = "120"` 与带小数字符串 `price_text = "12.5"`，分别写出将 `raw` 翻倍为数值 `240`、将 `price_text` 截断为整数 `12` 的代码，并解释直接写 `raw * 2` 和 `int(price_text)` 会出什么错。
    hint: 区分字符串重复运算符 `*` 与算术乘法，以及 `int()` 对小数点字符的语法拒绝机制。
    answer: |
      ```python
      raw = "120"
      price_text = "12.5"
      print(int(raw) * 2)
      print(int(float(price_text)))
      ```

      输出为 `240` 与 `12`。若不转换而写 `raw * 2`，Python 不会报错，而是按字符串重复返回 `"120120"`（静默逻辑错误）；若直接写 `int("12.5")`，由于字符串中含有小数点字符 `.` 而非纯整数语法，立即抛出 `ValueError`。先用 `float("12.5")` 解析为浮点 `12.5` 再 `int()` 截断即可得到 `12`。
  - id: q4
    prompt: 解释为什么 `0.1 + 0.2 == 0.3` 在 Python 中结果为 `False`，并写出在测量或工程计算中替代直接相等判断的安全代码。
    hint: 思考十进制小数 0.1 化为二进制后的周期循环特性，以及 `math.isclose` 的相对/绝对容差参数。
    answer: |
      `0.1` 和 `0.2` 在 IEEE 754 二进制浮点表示下都是无限循环小数，内存只能存下 53 位有效精度的近似值；两近似值相加后的舍入结果（约 `0.30000000000000004`）与 `0.3` 本身的二进制近似值在最末位存在 1 ULP 差异，因此 `==` 返回 `False`。

      ```python
      import math

      total = 0.1 + 0.2
      print(total == 0.3)
      print(math.isclose(total, 0.3, rel_tol=1e-9, abs_tol=1e-12))
      ```

      工程上对测量或近似浮点比较应使用 `math.isclose()` 并依据量纲设置 `rel_tol` 与 `abs_tol`（尤其当目标值接近 `0` 时必须设置非零 `abs_tol`）。
  - id: q5
    prompt: 逐行追踪下面代码的变量绑定状态，写出每步后 `a`、`b`、`c` 的值与身份变化，并说明如果此前没有定义 `d`，执行 `d = d + 1` 会在哪一步报错。
    hint: 牢记赋值语句总是“先完整计算等号右侧，再把结果对象贴上左侧名字标签”。
    answer: |
      ```python
      a = 10
      b = a
      c = a + 5
      a = 12
      print(a, b, c)
      ```

      绑定轨迹：① `a = 10` 后，`a -> 10`；② `b = a` 后，`a -> 10`、`b -> 10`（共享不可变整数 `10`）；③ `c = a + 5` 后，先算出新整数 `15` 再绑定 `c -> 15`；④ `a = 12` 把名字 `a` 改绑到新对象 `12`，而 `b` 仍指向 `10`。最终输出 `12 10 15`。若执行 `d = d + 1`，Python 先求右侧 `d + 1`，在读取尚未绑定的名字 `d` 时立即抛出 `NameError: name 'd' is not defined`。
  - id: q6
    prompt: 一段代码连续打印了三行结果，终端上分别显示 `42`、`42` 和 `None`，但后续程序在对第二行和第三行对应的变量做 `+ 1` 或拼接操作时却分别报 `TypeError`。如何用不靠猜的方式定位这两个隐藏类型错误？
    hint: "`print()` 会剥离字符串引号且把 `None` 渲染为文字 `None`；想看真实对象类型和边界请用 `repr()` 与 `type()`。"
    answer: |
      `print()` 面向人类阅读，会把整数 `42` 和字符串 `"42"` 都打印成 `42`，把单例空值 `None` 和字符串 `"None"` 都打印成 `None`。排查时应打印 `repr(var)` 与 `type(var).__name__`：

      ```python
      x, y, z = 42, "42", None
      for name, val in [("x", x), ("y", y), ("z", z)]:
          print(name, repr(val), type(val).__name__)
      ```

      输出显示 `x 42 int`、`y '42' str`、`z None NoneType`。看到单引号 `'42'` 就能立刻明白 `y + 1` 触发 `TypeError` 的原因，看到 `NoneType` 就能区分真正的空值与文本 `"None"`。
glossary:
  - en: Interpreter
    zh: 解释器
    note: 逐条读取并执行 Python 源代码或字节码的运行时程序（课程指定 Windows 下 Python 3.13.7）
  - en: REPL / Prompt (>>>)
    zh: 交互式提示符
    note: 终端交互模式中等待输入单条表达式的界面符号 >>>，切勿当作代码写进 .py 脚本文件
  - en: IDLE-Mod
    zh: 课程定制开发环境
    note: LUT 编程基础后半段与作业打包使用的定制 IDE，通过 F5 运行并通过 Generate Submission 生成提交 .zip
  - en: Name Binding
    zh: 名字绑定
    note: Python 赋值把变量名作为标签指向内存中的值对象，而非预先开辟固定类型的存储格子
  - en: Dynamic Typing
    zh: 动态类型
    note: 类型附着在内存对象而非变量名上，同一名字可先后绑定不同类型的对象
  - en: Immutable Object
    zh: 不可变对象
    note: 创建后内部值不可原地修改的对象（如 int、float、str、bool），算术或切片均生成新对象
  - en: Truncation
    zh: 朝零截断
    note: int(x) 对浮点数直接舍弃小数位取整，导致 int(-3.7) == -3，不同于向下取整 //
  - en: Banker's Rounding
    zh: 银行家舍入（四舍六入五成双）
    note: Python 内置 round() 对中点 .5 向最接近的偶数靠拢（round(2.5) == 2，round(3.5) == 4）
  - en: NoneType (None)
    zh: 空值类型
    note: 表示“缺少值或无结果”的唯一单例对象 None，既不等于 0 也不等于空字符串 ""
  - en: Type Conversion
    zh: 显式类型转换
    note: 通过 int()、float()、str()、bool() 按目标语法构造对应类型的新对象
sources:
  - file: Installing Python 3.13.7 on Windows 11.pdf
    pages: "1–4"
    note: Windows 11 安装 64 位 Python 3.13.7、勾选 Add python.exe to PATH、解除路径长度限制与终端验证
  - file: Installing IDLE-Mod on Windows.pdf
    pages: "1–3"
    note: IDLE-Mod 依赖 Python 3.13.7 与 tkinter、F5 运行及 Generate Submission 生成 .zip 规范
  - file: Variables.pdf
    pages: "1–8"
    note: 名字绑定、x = x + 1 执行顺序、动态类型、snake_case 命名建议与关键字限制
  - file: Data_types.pdf
    pages: "1–9"
    note: int/float/str/None 基础类型、科学计数法 52.3E-4、round() 返回类型差异与银行家舍入、SyntaxError
  - file: Input_output.pdf
    pages: "1–9"
    note: print() 输出、input() 返回 str、int/float/str 显式转换与 ValueError 示例
  - file: CG Guide 2026.pdf
    pages: "1–6"
    note: CodeGrade 自动判分平台工作流、本地测试与交卷规范
---

学习编程的第一道门槛不是背诵语法关键字，而是建立准确的**程序执行心智模型**：你的 `.py` 源代码交给哪个解释器运行、等号 `=` 左右两侧按什么顺序发生动作、内存中对象的类型如何决定 `+` 和 `*` 的行为，以及看似简单的取整与小数比较为何会暗藏陷阱。第 1 讲把运行环境、变量绑定模型与五大基础类型一次性打通，为后续所有章节奠定零歧义的底层地基。

---

## 1. 运行环境区分：脚本、交互式提示符与 IDLE-Mod

刚入门时最常见的非语法卡点，是把**系统终端（PowerShell / Terminal）**、**Python 交互式提示符（REPL）**与**`.py` 源脚本文件**混为一谈。三者在课程工作流中各司其职：

1. **系统终端（OS Shell）**：在 Windows 11 上通过右键开始菜单打开 Terminal，用于核查环境（例如执行 `python --version` 确认课程要求的 `Python 3.13.7`，前提是安装 `python-3.13.7-amd64.exe` 时勾选了 `Add python.exe to PATH` 并启用了路径长度解除）以及启动脚本 `python example.py`。终端命令本身不能直接写进 `.py` 文件。
2. **交互式环境（REPL，`>>>` 提示符）**：在终端输入 `python` 或打开 IDLE Shell 后看到的 `>>>` 表示等待单条表达式并**立即回显求值结果**（例如输入 `"note" + "book"` 直接显示 `'notebook'`）。注意 `>>>` 只是界面提示符，**千万不能把 `>>>` 复制进 `.py` 文件**，否则会直接引发 `SyntaxError`。
3. **源脚本文件（`.py`）与 IDLE-Mod**：程序需要长期保存并提交至 CodeGrade 时，必须写进 `.py` 文本文件并显式调用 `print()` 才能在屏幕上输出文字（在脚本里单独写一行 `2 + 3` 会求值但不会自动显示）。课程指定的 **IDLE-Mod** 依托本地已安装的 Python 3.13.7（含 `tkinter`）运行，日常流程是 `File > New File` → `Ctrl+S` 保存 → 按 `F5` 在 Shell 中运行并响应 `input()`；完成后点击 **`Generate Submission`** 会在脚本同目录生成提交用 `.zip` 包，确保代码满足课程语法检查规范。

```python
# 脚本文件必须显式调用 print() 才会把表达式结果输出到终端
print("Hello, Python 3.13")
print(2 + 3)
print("note" + "book")
```

如果修改代码后运行结果“没变化”，先检查三件事：文件是否已经保存（窗口标题是否仍带 `*`）、终端里执行的路径是否指向刚编辑的那个 `.py` 文件，以及当前唤醒的是否是正确的 Python 3.13 解释器。

---

## 2. 名字、对象与动态绑定模型

在 C 或 Java 等静态类型语言里，变量常被比作“预先声明好大小与类型的储物盒”；但在 Python 中，**类型附着在内存中的对象（Object）上，而不是附着在变量名（Name）上**。这就是所谓的**动态类型（Dynamic Typing）与名字绑定（Name Binding）**模型。

赋值语句 `变量名 = 表达式` 严格按**先右后左**两步执行：

1. **先求值右侧**：计算等号右边的表达式，读出已有变量所指向的值，并在内存中得出一个结果对象；如果右侧出现了从未绑定过的名字，立即抛出 `NameError`。
2. **再绑定左侧**：把左边的名字标签贴到这个结果对象上；如果这个名字之前指向别的对象，旧标签直接撕下改贴，不会去修改旧对象本身。

```python
a = 3
b = a         # b 与 a 此时指向同一个整数对象 3
a = a + 1     # 先算出新对象 4，再把名字 a 改绑到 4；b 保持指向 3
print(a, b)   # 输出: 4 3
```

| 执行步骤 | 表达式求值顺序 | 名字 `a` 指向 | 名字 `b` 指向 | 关键机制说明 |
| :--- | :--- | :--- | :--- | :--- |
| **初始 `a = 3`** | 生成整数 `3` | `int(3)` | 未绑定 | 首次建立名字 `a` 的绑定关系 |
| **执行 `b = a`** | 读取 `a` 所指对象 | `int(3)` | `int(3)` | 两者共享同一不可变整数对象 |
| **执行 `a = a + 1`** | 读旧 `a(3)` 算得 `4` | `int(4)` | `int(3)` | 整数不可变，改绑 `a` 不影响 `b` |

正因为如此，Python 的 `=` 绝对不是数学里的恒等式：在数学里 `x = x + 1` 无解，但在程序里它意味着“读取旧 `x`，加 `1` 造出新整数，再让 `x` 指向新整数”。如果 `x` 在赋值前没有初始化过，直接写 `x = x + 1` 就会在读取右侧旧 `x` 时报 `NameError`。

<figure class="diagram">
<svg viewBox="0 0 860 320" width="100%" role="img" aria-label="左图展示 Python 名字绑定轨迹 a = 3, b = a, a = a + 1 指向对象变化；右图在数轴上对比 int 朝零截断、// 向负无穷取整与 round 银行家舍入的位置差异">
  <defs>
    <marker id="arr-ch1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-ch1-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--warn)"/>
    </marker>
  </defs>
  <rect x="16" y="16" width="828" height="288" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <!-- Left Panel: Name Binding -->
  <text x="220" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">名字绑定追踪：b = a 与 a = a + 1</text>
  <rect x="34" y="64" width="110" height="34" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="89" y="85" text-anchor="middle" font-size="12" font-weight="600" fill="var(--ink)">1. a = 3</text>
  <rect x="34" y="114" width="110" height="58" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="89" y="137" text-anchor="middle" font-size="12" font-weight="600" fill="var(--ink)">2. b = a</text>
  <text x="89" y="157" text-anchor="middle" font-size="11" fill="var(--muted)">共享同一整数</text>
  <rect x="34" y="188" width="110" height="86" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="89" y="212" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">3. a = a + 1</text>
  <text x="89" y="232" text-anchor="middle" font-size="11" fill="var(--ink)">a 改绑新对象</text>
  <text x="89" y="250" text-anchor="middle" font-size="11" fill="var(--ink)">b 仍指旧对象</text>
  <!-- Objects column -->
  <rect x="278" y="68" width="114" height="44" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)" stroke-width="1.5"/>
  <text x="335" y="95" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--ink)">int(3)</text>
  <rect x="278" y="206" width="114" height="44" rx="8" fill="var(--ok-soft)" stroke="var(--ok)" stroke-width="1.5"/>
  <text x="335" y="233" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--ok)">int(4)</text>
  <!-- Labels & arrows -->
  <text x="195" y="92" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">标签 a, b</text>
  <line x1="230" y1="90" x2="274" y2="90" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arr-ch1)"/>
  <line x1="146" y1="143" x2="274" y2="102" stroke="var(--muted)" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#arr-ch1)"/>
  <text x="206" y="230" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">新标签 a</text>
  <line x1="238" y1="228" x2="274" y2="228" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arr-ch1)"/>
  <!-- Divider -->
  <line x1="422" y1="32" x2="422" y2="288" stroke="var(--line)" stroke-dasharray="4 4"/>
  <!-- Right Panel: Truncation vs Floor vs Round -->
  <text x="632" y="44" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">取整三法则对比：int()、// 与 round()</text>
  <!-- Number line -->
  <line x1="454" y1="138" x2="818" y2="138" stroke="var(--ink)" stroke-width="1.8"/>
  <!-- Ticks: -4, -3, 0, 2, 3, 4 -->
  <line x1="478" y1="131" x2="478" y2="145" stroke="var(--ink)" stroke-width="1.5"/>
  <text x="478" y="162" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">-4</text>
  <line x1="546" y1="131" x2="546" y2="145" stroke="var(--ink)" stroke-width="1.5"/>
  <text x="546" y="162" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">-3</text>
  <line x1="634" y1="128" x2="634" y2="148" stroke="var(--accent)" stroke-width="2"/>
  <text x="634" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">0</text>
  <line x1="712" y1="131" x2="712" y2="145" stroke="var(--ink)" stroke-width="1.5"/>
  <text x="712" y="162" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">2</text>
  <line x1="756" y1="131" x2="756" y2="145" stroke="var(--ink)" stroke-width="1.5"/>
  <text x="756" y="162" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">3</text>
  <line x1="800" y1="131" x2="800" y2="145" stroke="var(--ink)" stroke-width="1.5"/>
  <text x="800" y="162" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">4</text>
  <!-- -3.7 marker -->
  <circle cx="498" cy="138" r="4.5" fill="var(--warn)"/>
  <text x="498" y="116" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--warn)">-3.7</text>
  <path d="M 498 130 Q 522 92 544 128" fill="none" stroke="var(--accent)" stroke-width="1.6" marker-end="url(#arr-ch1)"/>
  <text x="556" y="88" text-anchor="middle" font-size="11" font-weight="600" fill="var(--accent)">int(-3.7) → -3 (朝零)</text>
  <path d="M 498 145 Q 488 186 479 149" fill="none" stroke="var(--warn)" stroke-width="1.6" marker-end="url(#arr-ch1-warn)"/>
  <text x="518" y="205" text-anchor="middle" font-size="11" font-weight="600" fill="var(--warn)">-3.7 // 1 → -4.0 (向负无穷)</text>
  <!-- 2.5 and 3.5 banker rounding -->
  <circle cx="734" cy="138" r="4" fill="var(--accent)"/>
  <circle cx="778" cy="138" r="4" fill="var(--accent)"/>
  <text x="734" y="118" text-anchor="middle" font-size="10.5" font-weight="600" fill="var(--ink)">2.5</text>
  <text x="778" y="118" text-anchor="middle" font-size="10.5" font-weight="600" fill="var(--ink)">3.5</text>
  <rect x="446" y="224" width="380" height="58" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="636" y="247" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">银行家舍入（中点 .5 靠向偶数）：</text>
  <text x="636" y="268" text-anchor="middle" font-size="11.5" fill="var(--accent)">round(2.5) == 2 (偶)    |    round(3.5) == 4 (偶)</text>
</svg>
<figcaption>左：不可变整数赋值时的“先右后左”名字改绑过程；右：负数与中点小数在 int()、// 与 round() 三套取整规则下的精确落点。</figcaption>
</figure>

---

## 3. 五大基础数据类型与转换边界

在底层内存中，一切数据都是 `0` 和 `1` 构成的比特序列，而**数据类型（Data Type）**决定了如何解释这串比特，以及哪些操作合法。第 1 讲建立的五大基础类型如下：

| 类型名称 | 典型字面量 | 语义与合法操作 | 高频易错边界 |
| :--- | :--- | :--- | :--- |
| `int` | `5`, `-12`, `0` | 无限精度整数，支持精确整数算术 | `int("12.5")` 抛 `ValueError` |
| `float` | `3.14`, `-3.0`, `52.3E-4` | 双精度二进制浮点近似实数 | 不可用逗号 `,` 当小数点（如 `3,14` 是元组） |
| `str` | `"hello"`, `'5'` | 引号界定的字符序列，支持 `+` 拼接与 `*` 重复 | `"5"` 不是整数；不可混用单双引号 `"text'` |
| `bool` | `True`, `False` | 逻辑真假，必须严格首字母大写 | `true` 会报 `NameError`；实质是 `int` 子类 |
| `NoneType` | `None` | 唯一单例值，表达“缺失或无结果” | 不等于 `0`、不等于 `""`，也不等于 `"None"` |

```python
print(12 + 3)                 # 15 (int 算术加法)
print("12" + "3")             # 123 (str 拼接)
print("12" * 3)               # 121212 (str 重复 3 次)
print(type(52.3E-4).__name__) # float (科学计数法字面量均为 float)
print(type(None).__name__)    # NoneType
```

类型转换函数 `int()`、`float()` 与 `str()` 负责在类型之间显式架桥，但它们**绝不是宽容的万能解析器**：

- `int(3.7)` 返回 `3`，`int(-3.7)` 返回 `-3`——朝零截断小数部分；若写 `-3.7 // 1` 则向负无穷取整，得到 `-4.0`（类型还是 `float`）。
- `int(" 12 ")` 允许字符串两侧有空格并返回 `12`，但 `int("12.5")` 立刻报错 `ValueError`，因为 `.` 不是十进制整数字符；必须先 `float("12.5")` 再 `int()` 才会得到 `12`。
- `round(x)` 在**不传第二个参数**（等价于 `round(x, None)`）时返回 `int`，而只要传入了第二个参数（哪怕写 `round(4.2, 0)`）就一定返回 `float`（`4.0`）。

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 拆分“字符串翻倍”与“浮点文本截断”的类型链路</div>

**问题**：收到用户输入的字符串 `amount = "120"` 和单价字符串 `unit_price = "19.9"`。我们需要：① 算出 `amount` 的两倍数值并打印结果与类型名；② 把 `unit_price` 截断为整数后输出。为什么不能直接写 `amount * 2` 或 `int(unit_price)`？

```python
amount = "120"
unit_price = "19.9"

doubled = int(amount) * 2
whole_euro = int(float(unit_price))

print(doubled, type(doubled).__name__)
print(whole_euro, type(whole_euro).__name__)
```

**追踪与解析**：

1. 原变量 `amount` 绑定的是 `str` 对象 `"120"`。如果直接写 `amount * 2`，Python 按字符串重复语义静默算出 `"120120"`——程序不报错，结果却完全失真；如果写 `amount + 2`，则会抛出 `TypeError`。必须先通过 `int(amount)` 转换成 `int(120)` 再乘以 `2`，输出 `240 int`。
2. `unit_price` 带有小数点 `.`，直接调用 `int("19.9")` 会触发 `ValueError`。先 `float("19.9")` 解析出浮点 `19.9`，再用 `int()` 朝零截断，最终安全得到 `19 int`。

</div>

<details class="deep-dive" markdown="1">
<summary>深水推导：round() 银行家舍入（Round-Half-to-Even）的统计动机与类型差异</summary>

1. **为什么 `round(2.5)` 等于 `2` 而 `round(3.5)` 等于 `4`？** 课程讲义专门指出：如果所有 `.5` 中点都一律向上进位（四舍五入），在对海量财务或科学测量数据求和时，正误差会持续单向累积造成系统性偏高。Python 采用 IEEE 754 推荐的**银行家舍入（Round-Half-to-Even / 奇进偶不进）**：当且仅当小数部分恰好等于 `0.5` 时，向最接近的**偶数**方向取整，从而使向上与向下舍入的概率长期均等。
2. **中点近似值的反直觉现象**：需要特别留意，有些十进制看起来像 `.5` 的数在二进制里略微偏小（例如 `2.675` 实际存储为 `2.67499999999999982236...`），因此 `round(2.675, 2)` 的结果通常是 `2.67` 而非 `2.68`。这并非 `round()` 的 Bug，而是二进制浮点表示精度先于舍入发生的结果。
3. **两类签名的返回类型契约**：`round(6.7)` 返回 `int(7)`，而 `round(6.7, 0)` 返回 `float(7.0)`。如果你把 `round(x, 0)` 拿去做列表下标（要求严格 `int`），就会意外触发 `TypeError: list indices must be integers or slices, not float`。

</details>

---

## 4. 浮点近似、命名规范与三类入门异常定位

处理小数和变量命名时，有两类暗坑极易在 CodeGrade 测试中扣分：

1. **浮点不精确性**：就像十进制下 `1 / 3` 只能写成无限循环的 `0.3333...`，许多常见的十进制有限小数（如 `0.1`、`0.2`、`0.3`）化成二进制后也是无限循环的。计算机只能截断存储有限比特，于是 `0.1 + 0.2` 的结果是 `0.30000000000000004`。
2. **标识符规范与内置覆盖**：变量名只能由字母、数字和下划线 `_` 组成，**不能以数字开头**，区分大小写（`age` 与 `Age` 是两个名字），且严禁使用 Python 关键字（如 `class`、`if`、`while`、`return`）。课程强烈推荐语义化的 `snake_case`（如 `first_name`、`total_score`），同时**切勿使用 `str`、`int`、`list`、`print` 等内置名作变量名**——一旦写下 `str = "2.5"`，内置类型构造器 `str` 就被你的字符串变量遮蔽了，后续调用 `str(10)` 会报错！

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 诊断并修复“覆盖内置函数名 + 负整数截断混淆 + 浮点和比较”三合一缺陷代码</div>

观察以下存在三处典型缺陷的入门代码，先预测其运行行为，再给出彻底修复版：

```python
str = "12.5"
print(0.1 + 0.2 == 0.3)
print(int(-3.7) == -3.7 // 1)
print(str(100))
```

**诊断与修正**：

1. **第 1 行与第 4 行冲突**：第 1 行将内置类名 `str` 覆盖为字符串 `"12.5"`，导致第 4 行调用 `str(100)` 时抛出 `TypeError: 'str' object is not callable`。应改名为 `price_text`。
2. **第 2 行输出 `False`**：`0.1 + 0.2` 存在二进制微末位误差，应导入 `math` 并改用 `math.isclose(0.1 + 0.2, 0.3)`。
3. **第 3 行输出 `False`**：`int(-3.7)` 朝零截断为 `-3`，而 `-3.7 // 1` 向负无穷取整为 `-4.0`，两者在负数域上并不相等！应根据业务需求明确选择朝零截断还是向下取整。

```python
import math

price_text = "12.5"
print(math.isclose(0.1 + 0.2, 0.3))
print(int(-3.7), -3.7 // 1)
print(str(100), int(float(price_text)))
```

输出为 `True`、`-3 -4.0`、`100 12`。

</div>

<details class="deep-dive" markdown="1">
<summary>深水推导：三类高频基础异常（SyntaxError / NameError / TypeError / ValueError）的快速分诊树</summary>

当 Python 报错停止时，不要盲目修改代码，先读 Traceback 的**最后一行异常类名**与**倒数第二行指向的源代码行号**：

1. **`SyntaxError`（语法错误）**：代码在**运行前编译阶段**就违反了 Python 文法，一行都不会执行。常见诱因：复制了交互式符号 `>>>`、字符串混用引号 `"abc'`、变量以数字开头 `2nd`、或使用了 Windows 弯引号 `“hello”`（PDF 讲义排版符号不能直接贴进编辑器）。
2. **`NameError`（未绑定名字）**：试图读取一个尚未被赋值定义的名字，例如先写 `x = x + 1`、`true`（拼写小写）或函数调用写在了定义之前。
3. **`TypeError`（类型不匹配）**：操作数语法都合法，但类型不支持该运算，例如 `"12" + 3`、对覆盖后的字符串调用 `str(10)`，或把 `None` 当作整数参与加法。
4. **`ValueError`（值格式非法）**：传入的类型本身是对的（例如确实传了 `str`），但字符串里的具体内容不符合函数要求的格式，例如 `int("12.5")` 或 `int("abc")`。

</details>

---

## 5. 自检与调试方法清单

写完或调试第 1 讲的基础程序时，按以下顺序逐项排查：

1. **核对环境与保存**：确认脚本已 `Ctrl+S` 保存，在终端用 `python --version` 或 IDLE-Mod 的 `F5` 运行目标文件，脚本内绝不残留 `>>>` 提示符或弯引号。
2. **纸面追踪绑定表**：遇到多步赋值或换名时，列一张表格记录每步后“名字 → 对象类型与值”，警惕只改绑新名字却误以为旧名字同步改变。
3. **先定语义再显式转换**：遇到 `input()` 或带引号数字时，先问自己需要算术运算还是文本拼接；小数文本转整数用 `int(float(s))`。
4. **用 `repr()` 与 `type()` 查真身**：不靠 `print()` 的视觉输出猜变量是 `42` 还是 `"42"`、是 `None` 还是 `"None"`。
5. **避开敏感命名与直接浮点相等**：禁用 `str`/`int`/`list` 作变量名；浮点比对用 `math.isclose()`，涉及财务金额则在明确舍入规则后使用整数最小单位（如欧分）或 `decimal`。
