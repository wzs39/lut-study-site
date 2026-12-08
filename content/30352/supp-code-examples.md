---
id: 30352/supp-code-examples
course_id: "30352"
slug: supp-code-examples
chapter: 附录 B 环境、项目与代码示例
order: 19
archetype: stem
quality: handcrafted
title: 补充 · 章节代码示例、项目说明与练习卷
subtitle: Chapter Code Examples, Project Brief and Practice Exam
tldr: 串讲各章 Code Examples 核心源码：转义切片、缩进分支、模块计时与追加写实战。
prerequisites:
  - Python 基础数据类型、字符串操作、条件分支与循环（Chapter 1–4）
  - 文本文件读写与常用标准库基础用法（Chapter 7–8）
outcomes:
  - 准确运用转义序列（\" / \' / \\ / \n / \t）与三引号多行文本并控制边框空格对齐
  - 精通切片 s[start:stop:step] 的开闭区间、负步长倒序与字符串“不可变改字”拼接写法
  - 杜绝缩进空格错位与 Tab 混用，掌握三路分支判断顺序及 print(..., sep=...) 格式控制
  - 运用 math、random（含 seed）、datetime.replace() 与 timedelta 完成典型计算与日期推算
  - 掌握 open(..., "a") 追加日志、菜单循环与纯函数+契约式调试，规避危险 eval() 用法
exam_points:
  - tier: must
    title: 字符串转义序列（\n / \t / \\ / \"）与三引号缩进保留规则
    detail: 反斜杠 \ 是转义开关，打印反斜杠自身必须写 \\；换行是 \n 而非 /n，制表符是 \t。三引号 '''...''' 内部的换行与前导缩进空格都会作为字符串内容原样保留。
  - tier: must
    title: 切片三要素 s[start:stop:step] 与正负步长方向一致律
    detail: 切片严格遵循“含 start、不含 stop”；默认 step=+1 从左往右取，若写成 ss[-1:-5] 会因起点在终点右侧而得到空串 ""；要从右往左倒取必须显式写负步长 ss[-1:-5:-1]。
  - tier: must
    title: 字符串不可变改字、拼接类型错（TypeError）与 print(sep)
    detail: 'Python 字符串不可直接按 s[4] = "r" 修改，必须切片拆开再拼接（word[:4] + "r" + word[5:]）；"Total: " + 5 会抛 TypeError，需改用 str(5)、print 逗号分隔或 f-string。'
  - tier: must
    title: math / random / datetime 示例高频调用与不可变返回
    detail: math.floor() 向下取整、ceil() 向上取整、round() 四舍五入；random.randint(1, 6) 含右端点而 randrange(1, 6) 不含；datetime.replace() 返回新对象而不原地修改原对象。
  - tier: warn
    title: 混用 Tab 与空格触发 TabError 及切片不越界掩盖下标错误
    detail: '同一代码块内多缩进触发 IndentationError: unexpected indent，混用 Tab 与空格在看似对齐时也会触发 TabError。另外 s[0:100] 不会报错，但下标访问 s[100] 会抛 IndexError。'
  - tier: warn
    title: 菜单循环误用 "w" 清空日志，以及用“safe eval”注释放行任意执行
    detail: 日志记录要用 "a" 追加模式不能用 "w"；对用户输入的表达式或命令绝不能因加了注释或删掉 builtins 就调用 eval()，应改用白名单运算解析或纯函数分发。
practice:
  - id: q1
    prompt: 在示例 `example_with_menu.py` 的 `while True:` 菜单循环中，如果用户输入一个未定义的选项 `4`，控制流如何走向？如果输入 `Q` 命中 `break`，程序从何处继续执行？
    hint: 定位菜单循环体内的 if/elif/else 分支与 break 关键字所处的最内层循环边界。
    answer: 当输入 `"4"` 时，前面所有有效选项分支均为假，程序落入 `else:` 分支打印“无效输入”提示后回到 `while True:` 顶部重新展示菜单；当输入 `"Q"` 执行 `break` 时，仅跳出当前这层 `while` 菜单循环，紧接着从 `while` 循环块之后的第一条主程序收尾语句继续运行。
  - id: q2
    prompt: 请只用一行表达式把日期字符串 `s = "2026-11-20"` 通过切片与拼接重新格式化为 `"20.11.2026"`，并写出各段切片对应切下的子串。
    hint: 先给 "2026-11-20" 标出下标 0 到 9，确认年（0..3）、月（5..6）、日（8..9）的半开区间边界。
    answer: '`s = "2026-11-20"; print(s[8:] + "." + s[5:7] + "." + s[:4])`。其中 `s[8:]` 切出 `"20"`（下标 8–9），`s[5:7]` 切出 `"11"`（含 5 不含 7），`s[:4]` 切出 `"2026"`（下标 0–3），用 `"."` 拼接即得 `"20.11.2026"`。'
  - id: q3
    prompt: 不允许使用 `statistics` 模块，用 `random` 生成 10 个 `1` 到 `100`（含两端）的随机整数并计算它们的算术平均值，同时说明如何保证每次运行得到同一组数。
    hint: 使用 random.randint(1, 100) 配合累加循环除以 10，并在循环前调用 random.seed(...)。
    answer: |
      ```python
      import random

      random.seed(42)
      total = 0
      for _ in range(10):
          total += random.randint(1, 100)
      print("avg:", total / 10)
      ```

      不能用 `randrange(1, 100)`，因为它不含右端点 `100`；在循环前固定 `random.seed(42)` 可让随机序列在调试阶段完全复现。
  - id: q4
    prompt: 编写循环读取以分号 `;` 分隔字段的文本文件 `vehicles.txt`，提取并打印每行的第二个字段。说明为什么绝不能漏掉 `strip()`。
    hint: 使用 with open("vehicles.txt", "r", encoding="utf-8") 逐行读取，按 strip().split(";")[1] 拆解。
    answer: |
      ```python
      with open("vehicles.txt", "r", encoding="utf-8") as f:
          for line in f:
              clean = line.strip()
              if clean != "":
                  print(clean.split(";")[1])
      ```

      `strip()` 一方面去掉行尾 `\n`（否则若某行只有两个字段，第二个字段末尾会多出一个 `\n`），另一方面配合空行判断能避开文件尾空行导致的 `IndexError: list index out of range`。
  - id: q5
    prompt: 如果想把一个纯计算函数（如税额或租金计算）同时复用到命令行（CLI）、Tkinter 桌面窗口与 Flask 网页后端中，应当遵循什么设计边界？另外为什么不能因为源码注释写了 `safe eval` 就信任对用户输入调用 `eval()`？
    hint: 思考纯函数与 I/O 入口（argv / GUI 控件 / Web 表单）的分离方式，以及 Python 中利用对象属性链绕过受限内置字典的风险。
    answer: 应当把计算逻辑抽成**纯函数**（只接收数值参数并 `return` 计算结果，内部绝不绑定 `input()`、控件对象或 HTTP 请求），由 CLI 解析 `sys.argv`、GUI 读取输入框控件、Flask 读取表单后各自调用该纯函数并负责展示输出。此外，在 Python 中仅靠清空 `__builtins__` 或标榜 `safe eval` 并不足以构建安全沙箱，攻击者仍可通过对象属性反射（如 `().__class__.__bases__`）逃逸执行恶意代码，生产代码应改为有限运算符白名单或显式解析器。
  - id: q6
    prompt: 在自测代码时发现某函数只在传入特定输入时才出错，如何用最系统的三步将其稳定复现并形成回归检查？对比仅靠“跑通一个样例”提交的风险。
    hint: 回顾契约调试流程：记录预期与实际差异、缩小到最小反例、以及正常/边界/失败三路径覆盖。
    answer: 三步法为：**① 固定触发故障的最小输入并写下预期输出与实际报错/结果**；**② 逐步剔除无关分支与数据，剥离成可独立运行的最小复现片段**；**③ 修复后把该最小输入直接固化为自动化 `assert` 回归用例**。仅跑通一个正常样例往往会漏掉空串、零值、越界和负数等边界或失败路径，产生虚假信心。
glossary:
  - en: escape sequence
    zh: 转义序列
    note: 以反斜杠开头的特殊字符记号，如 \n（换行）、\t（制表）、\\（反斜杠）与 \"（双引号）
  - en: triple-quoted string
    zh: 三引号字符串
    note: 使用 '''...''' 或 """...""" 包裹的多行文本，会原样保留其中的换行与缩进空格
  - en: slicing
    zh: 切片
    note: 语法 s[start:stop:step] 按半开区间取子串，越界时不报错而截断至末尾
  - en: negative step
    zh: 负步长切片
    note: step 为负数时从右向左取值（如 s[::-1] 反转字符串），起点须位于终点右侧
  - en: indentation
    zh: 代码块缩进
    note: Python 依靠一致的前导空格（统一 4 空格）划分代码块，错位或混 Tab 会抛异常
  - en: sep parameter
    zh: print 分隔符参数
    note: print(a, b, sep="-") 可把默认分隔空格改为指定字符串
  - en: datetime.replace
    zh: 日期替换生成副本
    note: 因为 datetime 对象不可变，replace() 返回修改了指定字段的新对象而不改原对象
  - en: pure function
    zh: 纯函数
    note: 仅依赖参数输入、无外部副作用（不调 input/写文件）且确定返回结果的逻辑函数
  - en: regression check
    zh: 回归验证
    note: 修复 bug 后使用最初触发故障的输入与边界测试集重新验证，确保故障不再复发
  - en: whitelist parsing
    zh: 白名单解析
    note: 仅允许明确列出的安全运算符与操作分发，替代危险的动态 eval() 求值
sources:
  - file: example1.py / example2.py
    pages: "08_Chapter 2 / Code Examples"
    note: 转义序列（\"、\'、\\、\n、\t）与三引号多行标题框格式控制
  - file: example3.py / example4.py / example5.py / example6.py
    pages: "08_Chapter 2 / Code Examples"
    note: 字符串拼接与 str() 转换、切片步长正负取值、改字修复与 print(sep=) 用法
  - file: Example6.py / Example9.py
    pages: "09_Chapter 3 / Code Examples"
    note: unexpected indent 缩进错误复现与正数/零/负数三路分支判断
  - file: L8E2.py / L8E3.py / L8E4.py / L8E5.py
    pages: "14_Chapter 8 / Code Examples"
    note: math 常量与取整、random 范围与 seed(42) 复现、datetime.replace 与 timedelta
  - file: append.py & example_with_menu.py
    pages: "13_Chapter 7 & 课程菜单示例"
    note: '"a" 追加写日志、with 上下文安全读写及 while True 菜单循环分发结构'
  - file: 2_Project instructions Car rental management system.html & practice_exam.png
    pages: "38_Project work"
    note: 汽车租赁菜单系统整体流程规范与期末样卷四大题型索引
---

正文前十二章按语法专题逐一拆解了 Python 的语言构件，而 Moodle 各章 **Code Examples** 文件夹中还沉淀了大量短小精悍的实战脚本。这些源码把字符串转义、正负步长切片、缩进代码块、三路分支、标准库调用和文件追加串联成可直接执行的最小单元，是打磨读代码能力与规避低级语法失分的高频训练库。

---

## 1. 字符串转义、三引号与切片拼接（Chapter 2 示例）

### 1.1 转义序列与三引号多行排版：`example1.py` / `example2.py`

在双引号字符串内部输出双引号、单引号内输出单引号，或输出换行、制表符与反斜杠自身时，必须通过反斜杠 `\` 开启**转义序列（Escape Sequence）**；而绘制多行横幅标题框时，三引号 `'''...'''` 可以原样保留内部换行与空格：

```python
print("Sam says, \"Hello!\"")
print('Timmy\'s balloon is red.')
print("Here is a backslash: \\")
print("1.\tShark\n2.\tShrimp\n10.\tSquid")

banner = '''
=======================================
|    Introduction to Programming      |
=======================================
'''
print(banner)
```

> **高发错写警示**：换行符是反斜杠 **`\n`**，初学者常误写成正斜杠 `/n`；三引号内部每一行的前导缩进空格都会算进最终文本，因此对齐外框竖线时必须逐列核对字符数。

### 1.2 切片三要素、负步长陷阱与不可变改字：`example4.py` / `example5.py`

切片语法 **`s[start:stop:step]`** 严格遵守**“包含 `start`、不含 `stop`”**，并且当 `step` 缺省时默认方向为 **`+1`（从左往右）**。以 `ss = "Drink your milk!"`（共 16 个字符，下标 `0..15`）为例：

| 切片表达式 | 输出结果 | 底层索引路径与常见误区说明 |
| :--- | :--- | :--- |
| `ss[2:13]` | `"ink your mi"` | 取下标 `2` 到 `12`（不含 `13`） |
| `ss[2:13:2]` | `"ikyu i"` | 步长 `2`，依次取下标 `2, 4, 6, 8, 10, 12` |
| `ss[::-1]` | `"!klim ruoy knirD"` | 步长 `-1`，默认从尾到头完整反转 |
| `ss[-1:-5]` | `""`（空串！） | **易错**：省略 `step` 默认 `+1`，但 `-1` 在 `-5` 右侧，正向跨步直接为空 |
| `ss[-1:-5:-1]` | `"!kli"` | 负步长 `-1` 匹配右→左方向，依次取 `-1, -2, -3, -4` |

因为字符串在 Python 中**不可变**，`example5.py` 演示了修正拼写错误 `"progsamming"` 的标准方法——用切片在错误字符两侧切开再拼接新字符：

```python
word = "progsamming"
fixed = word[:4] + "r" + word[5:]    # "prog" + "r" + "amming" -> "programming"
```

### 1.3 字符串拼接类型错误与 `print(sep=...)`：`example3.py` / `example6.py`

`"Hello" + "World"` 不会自动插入空格；把数字与字符串用 `+` 直接拼接（如 `"Stars: " + 5`）会立刻抛出 `TypeError`，必须显式调用 `str(5)` 或改用 f-string；需要自定义多参数输出间隔时，可利用 `print("2026", "11", "20", sep="-")` 把默认空格分隔替换为连字符。

下面的坐标图直观标出了字符串正负双套下标以及切片方向与边界的关系：

<figure class="diagram">
<svg viewBox="0 0 860 305" width="100%" role="img" aria-label="字符串 ss 切片正负双坐标与步长方向图解：展示正向索引 0..15 与负向索引 -16..-1 一一对应关系，对比 ss[2:13:2] 正向步进、ss[-1:-5] 默认正步长返回空串陷阱，以及 ss[-1:-5:-1] 负步长倒取区间">
  <defs>
    <marker id="arr-slc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-slc-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--warn)"/>
    </marker>
  </defs>
  <rect x="8" y="8" width="844" height="289" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="430" y="34" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--ink)">切片三要素 s[start:stop:step] 双坐标系与方向一致律（示例：ss = "Drink your milk!"）</text>
  <!-- Character boxes (16 chars: x from 34 to 826, width=48 each, step=49.5? Use 48 width * 16 = 768, start x=46, end=814) -->
  <text x="46" y="64" font-size="10.5" font-weight="700" fill="var(--accent)">正向下标:</text>
  <text x="46" y="128" font-size="10.5" font-weight="700" fill="var(--muted)">负向下标:</text>
  <!-- Draw 16 cells from x=110 to x=814 (each 44px wide) -->
  <g font-family="monospace" text-anchor="middle">
    <text x="132" y="64" font-size="10" fill="var(--accent)">0</text><rect x="112" y="72" width="40" height="36" rx="4" fill="var(--surface-alt)" stroke="var(--line)"/><text x="132" y="95" font-size="13" font-weight="700" fill="var(--ink)">D</text><text x="132" y="128" font-size="10" fill="var(--muted)">-16</text>
    <text x="176" y="64" font-size="10" fill="var(--accent)">1</text><rect x="156" y="72" width="40" height="36" rx="4" fill="var(--surface-alt)" stroke="var(--line)"/><text x="176" y="95" font-size="13" font-weight="700" fill="var(--ink)">r</text><text x="176" y="128" font-size="10" fill="var(--muted)">-15</text>
    <text x="220" y="64" font-size="10" font-weight="700" fill="var(--accent)">2</text><rect x="200" y="72" width="40" height="36" rx="4" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="220" y="95" font-size="13" font-weight="700" fill="var(--accent)">i</text><text x="220" y="128" font-size="10" fill="var(--muted)">-14</text>
    <text x="264" y="64" font-size="10" fill="var(--accent)">3</text><rect x="244" y="72" width="40" height="36" rx="4" fill="var(--surface-alt)" stroke="var(--line)"/><text x="264" y="95" font-size="13" font-weight="700" fill="var(--ink)">n</text><text x="264" y="128" font-size="10" fill="var(--muted)">-13</text>
    <text x="308" y="64" font-size="10" font-weight="700" fill="var(--accent)">4</text><rect x="288" y="72" width="40" height="36" rx="4" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="308" y="95" font-size="13" font-weight="700" fill="var(--accent)">k</text><text x="308" y="128" font-size="10" fill="var(--muted)">-12</text>
    <text x="352" y="64" font-size="10" fill="var(--accent)">5</text><rect x="332" y="72" width="40" height="36" rx="4" fill="var(--surface-alt)" stroke="var(--line)"/><text x="352" y="95" font-size="13" fill="var(--muted)">␣</text><text x="352" y="128" font-size="10" fill="var(--muted)">-11</text>
    <text x="396" y="64" font-size="10" font-weight="700" fill="var(--accent)">6</text><rect x="376" y="72" width="40" height="36" rx="4" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="396" y="95" font-size="13" font-weight="700" fill="var(--accent)">y</text><text x="396" y="128" font-size="10" fill="var(--muted)">-10</text>
    <text x="440" y="64" font-size="10" fill="var(--accent)">7</text><rect x="420" y="72" width="40" height="36" rx="4" fill="var(--surface-alt)" stroke="var(--line)"/><text x="440" y="95" font-size="13" font-weight="700" fill="var(--ink)">o</text><text x="440" y="128" font-size="10" fill="var(--muted)">-9</text>
    <text x="484" y="64" font-size="10" font-weight="700" fill="var(--accent)">8</text><rect x="464" y="72" width="40" height="36" rx="4" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="484" y="95" font-size="13" font-weight="700" fill="var(--accent)">u</text><text x="484" y="128" font-size="10" fill="var(--muted)">-8</text>
    <text x="528" y="64" font-size="10" fill="var(--accent)">9</text><rect x="508" y="72" width="40" height="36" rx="4" fill="var(--surface-alt)" stroke="var(--line)"/><text x="528" y="95" font-size="13" font-weight="700" fill="var(--ink)">r</text><text x="528" y="128" font-size="10" fill="var(--muted)">-7</text>
    <text x="572" y="64" font-size="10" font-weight="700" fill="var(--accent)">10</text><rect x="552" y="72" width="40" height="36" rx="4" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="572" y="95" font-size="13" fill="var(--accent)">␣</text><text x="572" y="128" font-size="10" fill="var(--muted)">-6</text>
    <text x="616" y="64" font-size="10" fill="var(--accent)">11</text><rect x="596" y="72" width="40" height="36" rx="4" fill="var(--surface-alt)" stroke="var(--line)"/><text x="616" y="95" font-size="13" font-weight="700" fill="var(--ink)">m</text><text x="616" y="128" font-size="10" font-weight="700" fill="var(--warn)">-5</text>
    <text x="660" y="64" font-size="10" font-weight="700" fill="var(--accent)">12</text><rect x="640" y="72" width="40" height="36" rx="4" fill="var(--accent-soft)" stroke="var(--accent)"/><text x="660" y="95" font-size="13" font-weight="700" fill="var(--accent)">i</text><text x="660" y="128" font-size="10" font-weight="700" fill="var(--warn)">-4</text>
    <text x="704" y="64" font-size="10" fill="var(--accent)">13</text><rect x="684" y="72" width="40" height="36" rx="4" fill="var(--warn-soft)" stroke="var(--warn)"/><text x="704" y="95" font-size="13" font-weight="700" fill="var(--ink)">l</text><text x="704" y="128" font-size="10" font-weight="700" fill="var(--warn)">-3</text>
    <text x="748" y="64" font-size="10" fill="var(--accent)">14</text><rect x="728" y="72" width="40" height="36" rx="4" fill="var(--warn-soft)" stroke="var(--warn)"/><text x="748" y="95" font-size="13" font-weight="700" fill="var(--ink)">k</text><text x="748" y="128" font-size="10" font-weight="700" fill="var(--warn)">-2</text>
    <text x="792" y="64" font-size="10" fill="var(--accent)">15</text><rect x="772" y="72" width="40" height="36" rx="4" fill="var(--warn-soft)" stroke="var(--warn)"/><text x="792" y="95" font-size="13" font-weight="700" fill="var(--warn)">!</text><text x="792" y="128" font-size="10" font-weight="700" fill="var(--warn)">-1</text>
  </g>
  <!-- Bottom two comparison panels -->
  <rect x="28" y="152" width="388" height="126" rx="8" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="222" y="176" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">正步长向右：ss[2:13:2] → "ikyu i"</text>
  <text x="44" y="202" font-size="11" fill="var(--ink)">• 起点 2 &lt; 终点 13（不含 13 处字母 'l'），方向向右</text>
  <text x="44" y="224" font-size="11" fill="var(--ink)">• 步长 2 命中格子：2('i') 4('k') 6('y') 8('u') 10(' ') 12('i')</text>
  <text x="44" y="246" font-size="11" fill="var(--muted)">• 越界防线：ss[0:100] 自动截断不报错；ss[100] 才 IndexError</text>
  <rect x="444" y="152" width="388" height="126" rx="8" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="638" y="176" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">负步长向左：ss[-1:-5:-1] vs ss[-1:-5]</text>
  <text x="460" y="202" font-size="11" fill="var(--ink)">• ss[-1:-5] 缺省 step=+1，从 -1 往右走永远撞不上 -5 → ""</text>
  <text x="460" y="224" font-size="11" fill="var(--ink)">• ss[-1:-5:-1] 显式向左跨步，取 -1('!') -2('k') -3('l') -4('i')</text>
  <text x="460" y="246" font-size="11" font-weight="700" fill="var(--warn)">• 停在 -5('m') 之前（不含终点），结果为 "!kli"</text>
</svg>
<figcaption>字符串正负双向索引布局，以及步长正负号必须与起点、终点相对方向匹配的原则。</figcaption>
</figure>

---

## 2. 缩进块结构与多路条件分支（Chapter 3 示例）

Python 不使用花括号 `{}`，而是通过**前导空格缩进**划定所属代码块。在 `Example6.py` 中，同一 `if` 块内的两条语句若第二行意外多缩进了空格，程序尚未启动就会触发 **`IndentationError: unexpected indent`**；更隐蔽的是把 `Tab` 键和空格混在一起，视觉上对齐的代码同样会触发 `TabError`，因此始终配置编辑器将 `Tab` 转为 **4 个空格**最稳妥。

`Example9.py` 示范了读入浮点数并进行“正数 / 零 / 负数”互斥三路判断的标准模板：

```python
num = float(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num == 0:
    print("Zero")
else:
    print("Negative number")
```

<details class="deep-dive" markdown="1">
<summary>深水推导：切片容错与下标报错的差异，以及多路分支区间顺序</summary>

1. **切片截断 vs 单点索引越界**：执行 `s[0:100]` 即使 `len(s)` 只有 `16` 也绝不会崩，切片会静默截取到字符串尽头；但一旦写单点索引 `s[16]` 便会立即触发 `IndexError`。写代码时切勿把空切片 `""` 当成索引成功。
2. **互斥分支的区间覆盖顺序**：在类似分数等级（`>= 90` / `>= 80` / `>= 60`）或大小判定中，条件必须按照“范围更窄、门槛更高在前”排列；若把宽条件 `if score >= 60:` 写在最前，后面所有 `elif` 都会变成永远无法执行的死分支。

</details>

---

## 3. 标准库调用与文件追加模式（Chapter 7–8 示例）

### 3.1 `math`、`random` 与 `datetime` 高频示例

- **`L8E2.py`（`math` 取整与指数）**：区分 `math.floor(5.9)`（`5`）、`math.ceil(5.1)`（`6`）与四舍五入 `round()`；连续复利计算 `1000 * math.exp(0.05 * 3)`。
- **`L8E3.py` / `L8E4.py`（`random` 与复现种子）**：`random.randrange(0, 11, 2)` 产出偶数 `0..10`；`random.randint(1, 6)` 含两端；`random.choice([...])` 随机挑一项；调用 `random.seed(42)` 固定伪随机序列以便调试与教学复现。
- **`L8E5.py`（`datetime` 不可变复制与跨天）**：`today.replace(hour=9, minute=0)` **不会改动原对象 `today`**，而是返回一个替换过时分的新 `datetime` 对象；日期加减统一使用 `today + timedelta(days=30)`，文本解析与格式化统一使用 `strptime` / `strftime`。

### 3.2 追加写入与上下文安全：`append.py`

日志类文件需要把新记录接在旧数据末尾，因此必须用 **`"a"` 追加模式**并自行在结尾拼接 `\n`；若误用 `"w"`，原有历史记录会瞬间清零。

```python
with open("test.txt", "a", encoding="utf-8") as f:
    f.write("This is the text to append.\n")
```

---

## 4. 项目脚手架与契约式调试方法（Chapter 12 & 38 示例）

### 4.1 汽车租赁骨架与菜单分发模式

项目说明 `2_Project instructions` 与范例 `project_work_concepts.py`、`example_with_menu.py` 展示了课程最终项目的典型代码组织：**`while True:` 菜单主循环只负责分发，每个菜单项独立封装为函数**，借助四个文本文件维持持久化状态，并使用 `math.ceil()`（向上取整）与 `strptime/strftime` 计算按开始 24 小时计费的租金。配套的 `practice_exam.png` 样卷截图提示了复习重点题型：读代码写结果、补全函数逻辑、诊断语法/逻辑错以及小型文件综合读写。

### 4.2 契约调试与安全求值防线

阅读代码或自测阶段切忌“一个正常用例跑通就宣称完工”，而应先写出函数的**输入/输出契约**，至少覆盖**正常输入、边界输入（`0`、空串、满值）与失败路径**。同时，当把相同计算逻辑（如第 12 讲对比的 CLI、Tkinter 与 Flask 三种界面）部署到不同入口时，纯计算函数绝不可耦合界面或 `input()`：

```python
def divide(a, b):
    if b == 0:
        raise ValueError("division by zero")
    return a / b

assert divide(6, 3) == 2
try:
    divide(6, 0)
except ValueError:
    print("boundary rejected")
```

<details class="deep-dive" markdown="1">
<summary>深水推导：三步最小复现定位法与禁止用 eval() 解析用户输入</summary>

1. **只对特定输入复现的故障排查**：当 bug 只在特定输入下触发时，遵循三步：**① 固化那个最小失败输入，并写下“预期结果 vs 实际结果”；② 逐段删减无关代码直到只剩最小复现核心；③ 修复缺陷后把这组输入写入 `assert` 防止日后回退**。
2. **为什么标注 `"safe eval"` 仍不安全**：无论在注释里写多么谨慎的说明，或手动传入 `{"__builtins__": {}}`，只要把不可信字符串交给 `eval()` 执行，Python 强大的内省属性链仍能被用来越界执行任意操作。安全做法是用字典映射白名单运算（如 `{"+": ..., "-": ...}`）或显式分支解析。

</details>

---

## 5. 代码示例精讲与常见陷阱清单

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 读代码逐步追踪复杂步长与逆序切片输出</div>

已知 `ss = "Drink your milk!"`，不使用心算，按坐标索引表推演 `print(ss[2:13:2])` 与 `print(ss[::-1])` 的精确结果。

1. 对照前文坐标表标出字符下标：`0:D, 1:r, 2:i, 3:n, 4:k, 5:' ', 6:y, 7:o, 8:u, 9:r, 10:' ', 11:m, 12:i, 13:l`。
2. `ss[2:13]` 截取从 `2` 到 `12`（不含 `13` 处的 `'l'`）得到 `"ink your mi"`；步长 `2` 抽取偶下标 `2, 4, 6, 8, 10, 12`，依次拼出 **`"ikyu i"`**（第 5 个输出字符是空格）。
3. `ss[::-1]` 省略起止边界且步长 `-1`，从下标 `15` 倒着扫到 `0`，输出完整倒序串 **`"!klim ruoy knirD"`**。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 修复字符串与整数直接相加引起的 TypeError</div>

解释代码 `print("Total: " + 5)` 为什么无法运行，并写出三种符合课程语法的修复方式。

`+` 运算符左右两侧分别是 `str` 与 `int`，Python 坚持强类型原则不做隐式转换，运行时立即抛出 `TypeError: can only concatenate str (not "int") to str`。三种标准改法如下：

```python
print("Total: " + str(5))       # 改法 1：显式转为字符串后拼接
print("Total:", 5)              # 改法 2：利用 print 多参数默认空格分隔
print(f"Total: {5}")            # 改法 3：使用 f-string 格式化插值
```

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 3 · 诊断无新块头语句时的缩进跳变错误</div>

判断下面代码运行时会发生什么异常，并说明正确修法：

```python
x = 3
if x > 0:
    print("step 1")
        print("step 2")
```

第一条 `print` 使用 4 个空格缩进，确立了当前 `if` 块的标准缩进层级；第二条 `print` 突然跳到 8 个空格缩进，但上一行并不是 `if`、`for`、`while` 或 `def` 等带冒号的新代码块头，解释器在解析阶段直接报 **`IndentationError: unexpected indent`**。修法是把同一层级语句对齐到一致的 **4 个空格**（若确需嵌套则补齐内层控制流语句）。

</div>

### 代码示例自查清单

1. **字符串防错**：转义用反斜杠 `\`；三引号换行与缩进会直接打印；切片前先列下标，负步长尤其检查起止相对位置。
2. **类型与缩进**：遇 `TypeError` 先排查两侧数据类型；遇 `IndentationError` / `TabError` 统一替换为 4 空格。
3. **模块与文件**：区分 `floor`/`ceil`/`round`，`randint` 含右端而 `randrange` 不含；追加日志用 `"a"`，推荐用 `with open(..., encoding="utf-8")`。
4. **工程解耦与验证**：计算核心与 CLI/GUI/Web 入口分离，至少使用“正常 + 边界 + 失败”三组用例做回归验证。
