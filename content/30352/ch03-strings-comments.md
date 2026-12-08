---
id: 30352/ch03-strings-comments
course_id: '30352'
slug: ch03-strings-comments
chapter: 第 2 章 字符串与打印
order: 3
archetype: stem
quality: handcrafted
title: ③ 注释、字符串与输出控制
subtitle: Comments, Strings and Print Control
tldr: 掌握注释引号边界、转义与码点长度、半开索引切片规律、不可变重建及 print 的 sep/end。
prerequisites:
  - 掌握第 1、2 讲的 str/int/float 类型区别、赋值绑定及 f-string 基础格式化
  - 熟悉 print() 与 input() 的基本输入输出流程
outcomes:
  - 区分行注释 #、字符串内部 # 字符以及多行三引号字符串（含 docstring）的语法角色
  - 准确运用正负下标定位单个字符，并手算带负步长与越界边界的半开切片 s[start:stop:step]
  - 基于字符串不可变性，利用切片拼接或方法返回值重绑定完成字符替换、拆分与归一化回文判定
  - 精准控制 print() 的 sep 与 end 参数，分清 round() 偶数舍入、int() 截断与 :.2f 显示
exam_points:
  - tier: must
    title: 索引越界抛 IndexError，切片越界自动截断（step=0 除外）
    detail: "对空串 `\"\"` 或超出 `[-len(s), len(s)-1]` 的位置做单下标读取（如 `s[9]` 或 `\"\"[-1]`）会直接触发 `IndexError`；但切片 `s[9:]`、`s[:99]` 会安全截断并返回空串或有效部分。只有当步长写为 `0`（`s[::0]`）时才抛出 `ValueError: slice step cannot be zero`。"
  - tier: must
    title: 负步长切片必须同时核对起点、终点与移动方向
    detail: 默认省略 `step` 时方向正向向右，因此 `s = "Python"` 时 `s[-1:-5]` 从下标 `5` 向右找下标 `1` 根本碰不到，返回空串 `""`；只有写明 `s[-1:-5:-1]` 才会向左依次取下标 `5, 4, 3, 2`，得到 `"noht"`（终点 `1` 仍不包含）。`s[::-1]` 的省略起止点则按负方向自动适配整串反转。
  - tier: must
    title: 字符串不可原地修改，方法返回新串必须重新接收
    detail: "执行 `s[0] = \"P\"` 会触发 `TypeError: 'str' object does not support item assignment`。调用 `s.lower()` 或 `s.replace(\"a\", \"b\")` 不会修改原字符串 `s`，如果不写 `s = s.lower()` 接收返回值，原变量绑定的文本丝毫不变。"
  - tier: must
    title: print() 的 sep 作用于多个参数之间，end 控制整次输出末尾
    detail: "`print(\"janne\", \"parkkila\", sep=\".\", end=\"@\")` 后接 `print(\"lut\", \"fi\", sep=\".\")` 输出完整邮箱 `janne.parkkila@lut.fi`。若只传入单个已拼接字符串 `print(\"a-b\", sep=\".\")`，参数间没有缝隙，`sep` 不会替换文本内部连字符。"
  - tier: warn
    title: 字符串里的 # 不是注释，三引号仍是字符串对象
    detail: "`text = \"# not a comment\"` 中的 `#` 是普通文本字符；`'''...'''` 创建的是多行字符串字面量，并非真正的块注释语法，只有放在模块、类或函数体首行时才承担 docstring 文档角色。同时严禁把 PDF 里的弯引号直接粘贴进 Python 源码。"
  - tier: warn
    title: split() 无参与 split(" ") 行为不同，find() 失败返回 -1
    detail: "`\"a  b\".split()` 会合并连续任意空白并产出 `['a', 'b']`，而 `\"a  b\".split(\" \")` 会按单个空格切分并保留空段 `['a', '', 'b']`。查找子串位置时 `s.find(\"x\")` 找不到返回 `-1`，绝不能直接拿 `-1` 当下标（否则变成读取末尾字符！），只需判断存在性时优先用 `\"x\" in s`。"
practice:
  - id: q1
    prompt: 已知 `ss = "Drink your milk!"`（共 16 个字符），手工写出 `ss[2:13]`、`ss[2:13:2]`、`ss[-1:-5]`、`ss[-1:-5:-1]` 与 `ss[99:]` 的精确结果，并解释 `ss[-1:-5]` 为何为空。
    hint: 先标出每个字符的下标（'D'=0, ..., '!'=15/-1），再根据正/负步长确定从 start 出发能否朝 stop 移动。
    answer: |
      ```python
      ss = "Drink your milk!"
      for expr in ["ss[2:13]", "ss[2:13:2]", "ss[-1:-5]", "ss[-1:-5:-1]", "ss[99:]"]:
          print(expr, "->", repr(eval(expr)))
      ```

      输出依次为 `'ink your mi'`、`'ikyo i'`、`''`、`'!kli'` 与 `''`。`ss[-1:-5]` 的起点 `-1` 对应位置 `15`，终点 `-5` 对应位置 `11`；由于省略步长默认 `+1`（向右），从 `15` 向右走永远无法抵达左侧的 `11`，于是切出空串 `''`。加上 `-1` 步长后向左依次取下标 `15, 14, 13, 12`（不含 `11`），得到 `'!kli'`。
  - id: q2
    prompt: 课程示例 `word = "progsamming"` 中第 4 位字符误写为 `"s"`。不使用 `.replace()`，只用切片与拼接构造出正确单词 `"programming"`，并解释为什么不能写 `word[4] = "r"`。
    hint: 字符串是不可变序列；把修正点左侧切片与右侧切片连同新字符 `"r"` 重新拼装，注意右侧起点跳过旧的 `"s"`。
    answer: |
      ```python
      word = "progsamming"
      fixed = word[:4] + "r" + word[5:]
      print(word, "->", fixed)
      ```

      输出 `progsamming -> programming`。下标 `4` 是错误字符 `'s'`，因此左片 `word[:4]` 取 `0..3`（`"prog"`），右片从下标 `5` 开始取 `word[5:]`（`"amming"`），中间补入 `"r"`。若直接写 `word[4] = "r"`，Python 因字符串不可变立即抛出 `TypeError`。
  - id: q3
    prompt: 编写函数判断单词是否回文（正读倒读相同），分别测试 `"level"`、`"Level"` 与带空格短语 `"A a"`，说明大小写敏感与归一化规则差异。
    hint: 逆序切片 `s[::-1]` 可直接反转字符串；忽略大小写时优先用 `casefold()`，若题目要求忽略空格则需明确先归一化再比对。
    answer: |
      ```python
      def is_palindrome(text, normalize=False):
          target = text.replace(" ", "").casefold() if normalize else text
          return target == target[::-1]

      for sample in ["level", "Level", "A a"]:
          print(sample, "strict:", is_palindrome(sample), "norm:", is_palindrome(sample, True))
      ```

      严格模式下 `"level"` 为 `True`，`"Level"`（逆序 `"leveL"`）与 `"A a"`（逆序 `"a A"`）均为 `False`；按“去掉普通空格并折叠大小写”归一化后三者全部为 `True`。解题时必须以题目明文约定为准，不可擅自删除标点或空格。
  - id: q4
    prompt: 使用 `print()` 的 `sep` 与 `end` 参数完成以下两项任务：① 一条语句打印 `1-2-3-4-5` 后接 `12345`；② 模仿课程示例 `example7.py`，用两条 `print()` 拼出 `student.name@lut.fi`。
    hint: "`sep` 只插入同一条 `print()` 的多个逗号分隔参数之间；`end` 替换默认的末尾换行符 `\\n`。"
    answer: |
      ```python
      print(1, 2, 3, 4, 5, sep="-", end=" ")
      print(1, 2, 3, 4, 5, sep="")
      print("student", "name", sep=".", end="@")
      print("lut", "fi", sep=".")
      ```

      第一组两条语句在同一行输出 `1-2-3-4-5 12345`；第二组输出 `student.name@lut.fi`。核心关键在于 `sep` 仅对多个独立参数生效，若事先把它们拼成单字符串 `"1 2 3"` 再传给 `print`，`sep` 没有任何可插缝隙。
  - id: q5
    prompt: 给定日期字符串 `d = "2024-11-20"` 和邮箱 `"student.name@lut.fi"`，分别用纯切片重排日期为 `"20.11.2024"`，以及用 `.split("@")` 安全拆出用户名与域名并拒绝格式非法输入。
    hint: "`YYYY-MM-DD` 固定宽度下年、月、日位置分别对应 `[:4]`、`[5:7]`、`[8:10]`；拆分邮箱时需检验正好拆成两段且两端非空。"
    answer: |
      ```python
      d = "2024-11-20"
      eu_date = d[8:10] + "." + d[5:7] + "." + d[:4]

      email = "student.name@lut.fi"
      parts = email.split("@")
      if len(parts) != 2 or not parts[0] or not parts[1]:
          raise ValueError("expected exactly one @ with non-empty local and domain")
      print(eu_date, parts[0], parts[1])
      ```

      输出 `20.11.2024 student.name lut.fi`。切片重排高度依赖 `YYYY-MM-DD` 固定长度格式，遇到单数月 `"2024-9-5"` 会失效；而邮箱校验通过 `len(parts) != 2` 和非空检查拦截了 `"a@@b"` 与 `"@lut.fi"`。
  - id: q6
    prompt: 解释为什么 `len("A\nB")` 等于 `3` 而不是 `4`，并说明 `print("C:\\temp")` 与 `print(r"C:\temp\")` 在 Python 语法上的区别。
    hint: 转义序列 `\n` 在内存中只占 1 个换行符；原始字符串 `r"..."` 禁用内部转义但仍不能以单个反斜杠紧贴结束引号。
    answer: |
      `"A\nB"` 中的 `\n` 是一个转义序列，只代表单个换行控制字符（Unicode 码点 `U+000A`），加上 `'A'` 与 `'B'` 总计恰好 `3` 个码点（用 `repr()` 查看可验证真实内容，用 `len()` 看实际码点数）。

      `print("C:\\temp")` 中 `\\` 转义为一个反斜杠，正确输出 `C:\temp`；而 `r"C:\temp\"` 会直接引发 `SyntaxError`，因为原始字符串虽不解析 `\t`，但末尾的单反斜杠 `\"` 依然会转义结束引号，导致字符串未闭合！如需结尾反斜杠，需写 `r"C:\temp" + "\\"`。
glossary:
  - en: Comment (#)
    zh: 单行注释
    note: 解释“为什么这样写”，引号内的 # 只是普通文本；切勿仅把错误代码注释掉就当成修复
  - en: Docstring
    zh: 文档字符串
    note: 出现在模块、类或函数第一行的三引号字符串，供 help() 读取，与普通注释不同
  - en: Escape Sequence
    zh: 转义序列
    note: 以反斜杠开头的特殊字符记号（如 \n 换行、\t 制表、\\ 反斜杠、\' 单引号），在内存中计为 1 个字符
  - en: Raw String (r"...")
    zh: 原始字符串
    note: 抑制 \n 等转义解析，常用于路径与正则；但仍不可用单个反斜杠紧贴结尾引号
  - en: Indexing
    zh: 索引（下标访问）
    note: 正索引 0..len(s)-1、负索引 -1..-len(s) 读取单个字符，空串或越界触发 IndexError
  - en: Half-open Slicing
    zh: 半开区间切片
    note: s[start:stop:step] 包含 start 而不包含 stop；越界自动截断不报错，step=0 报 ValueError
  - en: Immutability
    zh: 不可变性
    note: 字符串创建后不能原地修改单个字符，所有字符串方法都返回新构造的字符串对象
  - en: repr()
    zh: 权威字符串表示
    note: 显示引号与转义字符真实全貌（如 'A\nB'），用于排查不可见空格与换行符
  - en: sep / end
    zh: 分隔符 / 结尾符
    note: print() 关键字参数：sep 默认为空格插在多参数之间，end 默认为 \n 追加在整次输出末尾
sources:
  - file: Ch 2 - Part 1 - Comments.pdf
    pages: "1–6"
    note: 单行注释 #、字符串内 # 区别、三引号多行文本与 docstring 说明
  - file: Ch 2 - Part 2 - Strings.pdf
    pages: "1–8"
    note: 转义字符、正负下标、半开切片语法与不可变特性
  - file: Ch 2 - Part 3 - More on strings.pdf
    pages: "1–7"
    note: 步长切片、负步长方向、拼接与常用字符串方法（lower/upper/split/replace）
  - file: Ch 2 - Part 4 - Modify Printing.pdf
    pages: "1–5"
    note: print() 默认行为以及 sep、end 参数控制格式
  - file: Ch 2 - Part 5 - Converting ints and floats.pdf
    pages: "1–5"
    note: int() 截断与 round() 舍入行为对比、显示位数格式化
  - file: 08_Chapter 2/1_Chapter 2 Code Examples/example1.py – example7.py
    pages: "1"
    note: 转义（example1）、三引号（example2）、拼接（example3）、切片（example4）、重建（example5）、sep/end（example6-7）完整源码
---

第 2 章把目光从单一数字转移到**文本序列（`str`）**和**屏幕排版控制**。初学者在这里最容易栽在两处直觉偏差上：一是把屏幕上打印出来的“样子”（比如隐形换行、弯引号或未接收的 `.lower()`）当成内存里的真实字符；二是死背“负数切片就是倒着取”而不追踪步长方向。这一讲彻底打通注释边界、转义表示、正负索引、半开切片重建与 `print()` 边界参数。

---

## 1. 注释、引号边界与转义序列

源码里的 `#` 从出现位置到行尾启动单行注释，但**一旦 `#` 被包在引号里面，它就只是普通字符**：

```python
text = "# not a comment"  # 这半行才是注释，解释“为什么”而非重复代码字面
print(text)
print('Timmy\'s balloon is red.')
print("John says, \"The balloon's color is red.\"")
```

编写和粘贴文本代码时务必守住四条底层规矩：

1. **三引号不是块注释**：`'''...'''` 或 `"""..."""` 本质是**多行字符串对象**（参见 `example2.py` 的横幅边框）。只有当它孤立放在模块、类或函数体第一行时才充当 docstring 文档字符串；日常大段注释代码在 IDLE-Mod 中应每行用 `# ` 标出。
2. **直引号与弯引号**：PDF 讲义排版里的弯引号 `“”` `‘’` 不是合法 Python 分隔符，复制示例代码时必须改成直引号 `""` `''`。
3. **`len()` 数的是真实码点**：`"A\nB"` 源码里写了 4 个按键，但 `\n` 是单个换行符（`\t` 制表、`\\` 反斜杠同理），所以 `len("A\nB") == 3`！排查隐形空白或换行请用 **`repr()`** 把转义原型照出来（注意某些带音调的组合字符或 emoji 在终端占 1 列宽却可能由多个 Unicode 码点组成，不能混同源码字符数、码点数与终端列宽）。
4. **Raw 字符串的边界**：写 Windows 路径或正则时可用 `r"C:\temp"` 禁用 `\t` 转义，但语法规定 raw 字符串**不能以奇数个反斜杠紧贴结尾引号**（`r"C:\temp\"` 直接报 `SyntaxError`）。

---

## 2. 正负索引、半开切片与步长方向

字符串是有序字符序列：长度为 `n` 的字符串同时拥有从左往右的**正索引 `0 .. n - 1`** 与从右往左的**负索引 `-n .. -1`**。需要精确区分两条截然不同的安全规则：

- **单位置索引 `s[i]`**：必须落在合法区间内；读取空串 `""[0]`、`""[-1]` 或 `s[len(s)]` 会直接抛出 `IndexError`。**负索引不能绕过空串检查！**
- **半开区间切片 `s[start:stop:step]`**：包含 `start`，**不包含 `stop`**。切片下标越界时 Python 会**静默截断到有效边界而不报错**（如 `"Python"[99:] == ""`）；唯一报错的情况是步长写成 `0`（`s[::0]` 触发 `ValueError`）。

<figure class="diagram">
<svg viewBox="0 0 860 300" width="100%" role="img" aria-label="字符串 Python 的正索引 0 到 5、负索引 -6 到 -1 标尺，上方标出正向切片 s[1:4] 得到 yth，下方对比负步长反向切片 s[-1:-5:-1] 得到 noht 与默认正向 s[-1:-5] 为空串的原因">
  <defs>
    <marker id="arr-ch3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-ch3-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--warn)"/>
    </marker>
  </defs>
  <rect x="16" y="16" width="828" height="268" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="430" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">字符串正负双坐标尺与切片方向规则（以 "Python" 为例）</text>
  <!-- Forward slice highlight label -->
  <path d="M 250 82 L 250 64 L 520 64 L 520 82" fill="none" stroke="var(--accent)" stroke-width="1.8"/>
  <text x="385" y="59" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">正向切片 s[1:4] = "yth"（含 1, 2, 3；停在 4 前）</text>
  <!-- 6 character cells: x from 160 to 700, each width 90 -->
  <rect x="160" y="102" width="90" height="58" fill="var(--surface-alt)" stroke="var(--line-strong)" stroke-width="1.5"/>
  <rect x="250" y="102" width="90" height="58" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"/>
  <rect x="340" y="102" width="90" height="58" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"/>
  <rect x="430" y="102" width="90" height="58" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"/>
  <rect x="520" y="102" width="90" height="58" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.5"/>
  <rect x="610" y="102" width="90" height="58" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.5"/>
  <!-- Positive indices -->
  <text x="205" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">0</text>
  <text x="295" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">1</text>
  <text x="385" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">2</text>
  <text x="475" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">3</text>
  <text x="565" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">4</text>
  <text x="655" y="94" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">5</text>
  <!-- Letters -->
  <text x="205" y="138" text-anchor="middle" font-size="20" font-weight="700" fill="var(--ink)">P</text>
  <text x="295" y="138" text-anchor="middle" font-size="20" font-weight="700" fill="var(--ink)">y</text>
  <text x="385" y="138" text-anchor="middle" font-size="20" font-weight="700" fill="var(--ink)">t</text>
  <text x="475" y="138" text-anchor="middle" font-size="20" font-weight="700" fill="var(--ink)">h</text>
  <text x="565" y="138" text-anchor="middle" font-size="20" font-weight="700" fill="var(--ink)">o</text>
  <text x="655" y="138" text-anchor="middle" font-size="20" font-weight="700" fill="var(--ink)">n</text>
  <!-- Negative indices -->
  <text x="205" y="180" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">-6</text>
  <text x="295" y="180" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">-5 (stop)</text>
  <text x="385" y="180" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">-4</text>
  <text x="475" y="180" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">-3</text>
  <text x="565" y="180" text-anchor="middle" font-size="12" font-weight="700" fill="var(--muted)">-2</text>
  <text x="655" y="180" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">-1 (start)</text>
  <!-- Backward slice arrow & note -->
  <line x1="655" y1="196" x2="345" y2="196" stroke="var(--warn)" stroke-width="2" marker-end="url(#arr-ch3-warn)"/>
  <text x="480" y="218" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">反向切片 s[-1:-5:-1]：沿 step=-1 向左取 5, 4, 3, 2 → "noht"</text>
  <rect x="130" y="232" width="600" height="38" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="430" y="256" text-anchor="middle" font-size="11.5" fill="var(--ink)">陷阱对照：s[-1:-5] 省略 step 默认 +1（向右），从 5 向右碰不到 1 → 结果恒为空串 ""</text>
</svg>
<figcaption>上排为正下标、下排为负下标。记住先将负下标折算为非负位置，再沿 step 方向推进即可避免一切反向切片误算。</figcaption>
</figure>

```python
s = "Python"
print(s[1:4], s[-1], s[::-1])       # yth n nohtyP
print(repr(s[-1:-5]), s[-1:-5:-1])  # '' noht
print(repr(s[99:]), repr(s[:0]))    # '' ''
```

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么 s[::-1] 能反转整串，而 s[-1:-5] 却吐出空串？</summary>

1. **省略起止点的动态默认值**：切片 `s[start:stop:step]` 当 `step > 0` 时，`start` 默认 `0`、`stop` 默认 `len(s)`（从左走到右）；而当 **`step < 0`** 时，`start` 自动默认 `-1`（末尾）、`stop` 自动默认 `-len(s) - 1`（跨越首字符之后）。所以 `s[::-1]` 并非“把 `-1` 填进 `stop`”（写成 `s[:-1:-1]` 反而会在下标 `len(s)-1` 处立即撞停得到 `""`！）。
2. **手工换算三步法**：遇到任何切片，先将非空起止负下标加上 `len(s)` 化成正位置，再检验从 `start` 按 `step` 方向移动是否朝向 `stop` 靠近。比如 `s[-1:-5]` 折算为 `s[5:1:1]`：起点 `5` 已经在终点 `1` 的右侧，向右走只会越来越远，因此立刻终止返回空串 `""`。

</details>

---

## 3. 不可变序列重建与字符串常用方法

Python 字符串是**不可变（Immutable）对象**。一旦在内存中创建，任何语法都无法修改它内部的某个字符：试图写 `word[4] = "r"` 会直接抛出 `TypeError`。当你需要修改文本时，只有唯一正道——**切片拼接造新串，再绑定给变量**（对应课程 `example5.py`）：

```python
word = "progsamming"
fixed = word[:4] + "r" + word[5:]
print(word, fixed)  # 原串 word 仍为 progsamming；fixed 为新串 programming
```

同样，字符串自带的所有变换方法（`.lower()`、`.upper()`、`.casefold()`、`.strip()`、`.replace()`）**全部返回新字符串，绝不原地改动原字符串**。如果只写一行 `s.lower()` 而不接收返回值（如 `s = s.lower()`），原名字 `s` 仍然指向旧文本。

| 方法 / 操作 | 核心功能 | 常见误区与工程对策 |
| :--- | :--- | :--- |
| `s.split()` vs `s.split(" ")` | 切分文本为字符串列表 | 无参按**任意连续空白**切并吞掉空段；给 `" "` 则严格按单空格切且保留空段 `''` |
| `s.find(sub)` vs `sub in s` | 子串检索 | `.find()` 找不到返回 `-1`，若拿去当索引 `s[-1]` 会酿成大错；判存用 `in` |
| `s.lower()` vs `s.casefold()` | 大小写归一化 | 处理纯 ASCII 两者等价；涉及德语 `ß` 等多语言文本 `casefold()` 更彻底 |
| `+` 与 `*` | 拼接与重复 | `"a" + "b"` 不自动补空格；数值须先 `str()` 或交给 f-string |

<details class="deep-dive" markdown="1">
<summary>深水推导：split() 与 split(" ") 的内部状态机差异及 round() 舍入对照</summary>

1. **空白折叠差异**：解析用户输入的多个整数 `"10   20  30"` 时，调用 `"10   20  30".split()` 得到清爽的 `['10', '20', '30']`；但若误写成 `.split(" ")`，中间多出的两个空格会被切出两个空字符串 `['10', '', '', '20', '', '30']`，紧接着传给 `int()` 立即抛出 `ValueError: invalid literal for int() with base 10: ''`！反之在解析严格逗号分隔的表格字段 `"A,,B".split(",")` 时，显式传入分隔符又能正确保留中间空字段 `''`。
2. **与 Ch2 Part 5 数值显示呼应**：讲义第五部分对比 `round()` 与 `int()` 时提示：显示固定小数位应交给 f-string（`f"{x:.2f}"`），切莫寄希望于 `round(x, 2)` 一定打印两位小数——`round(1.200, 2)` 打印出来只有 `1.2`，因为浮点数值本身不储存尾随零的位数信息。

</details>

---

## 4. print() 边界参数（sep 与 end）与综合实战

每次调用 `print(v1, v2, ..., sep=" ", end="\n")` 时，有两个关键词参数专门控制文本间的缝隙与收尾动作：

- **`sep`（默认 `" "`）**：只插入到**同一次 `print()` 传入的多个实参之间**。如果你只传了一个字符串 `"a-b"`，`sep` 没有任何可插缝隙，不会替你替换字符串内部内容。
- **`end`（默认 `"\n"`）**：追加在整次 `print()` 输出完毕的最后。想让两次 `print()` 接在同一行（例如分步构造邮箱 `janne.parkkila@lut.fi`，对应 `example7.py`），只需在第一次写 `end="@"`。注意最后一次输出若也把 `end` 改成 `""`，终端提示符可能会粘在结果后面，需按需补回换行 `print()`。

```python
print("11", "09", "2024", sep="-")          # 11-09-2024 (example6.py)
print("janne", "parkkila", sep=".", end="@")
print("lut", "fi", sep=".")                # janne.parkkila@lut.fi (example7.py)
```

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 实现只将首字符大写的 uppercase_first(text) 并拦截空串边界</div>

**问题**：设计函数 `uppercase_first(text)`，要求当姓名非空时**仅把第一个字符变为大写，其余字符保留原大小写**；遇到空字符串 `""` 时安全返回 `""` 而不崩溃。解释为什么不能直接用 `.capitalize()` 或 `.title()`。

```python
def uppercase_first(text):
    if text == "":
        return ""
    return text[0].upper() + text[1:]

print(uppercase_first("aLi"))
assert uppercase_first("") == ""
assert uppercase_first("a") == "A"
assert uppercase_first("mAc") == "MAc"
```

**追踪与解析**：

1. **为什么不用内置方法？** `"aLi".capitalize()` 会把后面所有字符压成小写变成 `"Ali"`，`"mAc book".title()` 更会把每个词其余字母都压小写，破坏了原始大小写。
2. **切片安全边界**：单字符 `"a"` 执行 `"a"[1:]` 时，由于切片越界自动截断，`"a"[1:]` 安全返回 `""`，拼接后恰为 `"A"`；但空串 `""` 若直接读 `text[0]` 会立刻触发 `IndexError`，因此必须在首行做守卫拦截。注意：对极少数 Unicode 字符（如德语 `ß`），`.upper()` 可能映射出双字母 `"SS"`，工程中按语言环境约定处理范围即可。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 结合切片、不可变重建与 sep/end 输出格式化日志标签</div>

**问题**：给定错误拼写的日志字段 `raw = "  2024-11-20 | progsamming  "`，先清理两端空白、修好 `"progsamming"` 为 `"programming"`、把日期改为 `20.11.2024` 格式，并用两次 `print()` 在同一行输出 `[20.11.2024] -> programming`。

```python
raw = "  2024-11-20 | progsamming  "
cleaned = raw.strip()
date_part, word_part = cleaned.split(" | ")

eu_date = date_part[8:10] + "." + date_part[5:7] + "." + date_part[:4]
fixed_word = word_part[:4] + "r" + word_part[5:]

print(f"[{eu_date}]", end=" -> ")
print(fixed_word)
```

**追踪与解析**：输出为 `[20.11.2024] -> programming`。注意整个过程没有尝试原地修改任何字符串，每步变换（`.strip()`、`.split(" | ")`、切片重拼）都显式赋给了新变量；两次 `print()` 通过 `end=" -> "` 精准拼接在同一行且末尾自然换行。

</div>

---

## 5. 自检与调试方法清单

调试字符串与打印问题时，对照以下清单逐条核验：

1. **排查不可见字符**：先打印 `len(s)` 和 `repr(s)`，立刻识别混入的 `\n`、`\t` 或末尾多余空格。
2. **画双下标标尺**：手算复杂切片时标出正负下标与 `stop` 边界，核对 `step` 正负方向是否真能从 `start` 走向 `stop`。
3. **空串先行守卫**：凡代码里出现 `s[0]` 或 `s[-1]`，先确认已经拦截了 `s == ""`。
4. **方法必接返回值**：调用 `.lower()`、`.strip()`、`.replace()` 后检查左侧是否写了赋值重绑定。
5. **分清字符串内部与 `print()` 边界**：多参数连接靠 `sep`，连续行拼接靠 `end`，切莫拿单字符串去赌 `sep` 替换。
