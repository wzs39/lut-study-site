---
id: 30352/ch10-modules
course_id: "30352"
slug: ch10-modules
chapter: 第 8 章 Python 模块
order: 10
archetype: stem
quality: handcrafted
title: ⑩ 模块、标准库与包
subtitle: Modules, Standard Library and Packages
tldr: 掌握三种模块导入语法，以及 math、random、datetime、time 与 NumPy 数组核心接口。
prerequisites:
  - 函数定义、参数传递与局部/全局作用域（Chapter 5）
  - 列表、二维矩阵索引与循环累加模式（Chapter 4 / Chapter 6）
outcomes:
  - 区分模块、标准库、包与 PyPI 的角色，熟练运用 import、from...import 与 as 三种导入写法
  - 使用 math 模块完成上下取整、阶乘、对数与开方运算，区分 math.floor() 与 int() 的截断差异
  - 使用 random.randint()、randrange()、choice() 与 seed() 生成可控且可复现的随机数
  - 使用 date、datetime、timedelta 与 strftime()/strptime() 安全执行日期跨月加减与双向格式化
  - 掌握 time.perf_counter() 计时与 NumPy ndarray 创建、shape/dtype 检查、切片、@ 矩阵乘法与求逆
exam_points:
  - tier: must
    title: 三种 import 写法的作用域与命名空间隔离
    detail: import math 保留前缀 math.sqrt；from math import pi 将名字直接引入当前作用域但易与本地变量重名覆盖；import numpy as np 是兼顾简洁与可读性的行业标准别名。
  - tier: must
    title: math 模块取整、阶乘与对数函数的行为细节
    detail: 负数的取整最常考：math.floor(-5.9) 向下取整为 -6，而 int(-5.9) 向零截断为 -5；math.log(x) 不写底数时默认自然对数 ln(x)，常用对数须写 math.log(x, 10)。
  - tier: must
    title: random.randint 与 randrange 区间边界及 seed() 复现
    detail: random.randint(a, b) 为闭区间 [a, b]（含右端点 b），而 random.randrange(start, stop, step) 不含 stop；调用 random.seed(n) 可固定伪随机序列以便调试与回归测试。
  - tier: must
    title: datetime 双向格式化（strftime / strptime）与 timedelta
    detail: strftime() 将时间对象格式化为字符串（f = format），strptime() 按严格格式串把字符串解析为时间对象（p = parse）；日期加减必须使用 timedelta，严禁手工执行 day + 1 防止月末 ValueError。
  - tier: warn
    title: 日期格式码 %m 与 %M、%H 与 %I 混淆陷阱
    detail: "%m 表示两位月份，%M 表示两位分钟；%H 表示 24 小时制，%I 表示 12 小时制。格式码大小写写反时往往不会立即报错，而是悄悄输出错误月份或分钟。"
  - tier: warn
    title: NumPy 逐元素乘法 * 与矩阵乘法 @ / np.dot 混淆及环境错位
    detail: NumPy 数组之间用 a * b 执行的是逐元素对应相乘；矩阵乘法必须用 a @ b 或 np.dot(a, b)（要求左列数等于右行数）。另外 pip 装错解释器路径会导致 ModuleNotFoundError。
practice:
  - id: q1
    prompt: 使用 `math` 模块计算半径为 `7` 的圆面积与球体积（球体积公式为 `(4/3) · π · r³`），结果均保留 2 位小数。说明为什么写法 `4 / (3 * math.pi * 7 ** 3)` 是错误的。
    hint: 调用 math.pi 与幂运算 **，并用 round(..., 2) 控制保留小数位数；检查括号是否改变了除数范围。
    answer: |
      ```python
      import math

      r = 7
      area = round(math.pi * (r ** 2), 2)          # 153.94
      volume = round((4 / 3) * math.pi * (r ** 3), 2)  # 1436.76
      print(area, volume)
      ```

      `4 / (3 * math.pi * 7 ** 3)` 把原本在分子上的 `math.pi * r³` 错误地放进了分母，算出了 `4 / (3πr³)` 而不是 `(4/3)πr³`。正确写法须保证 `(4 / 3)` 先结合或全部在分子侧连乘。
  - id: q2
    prompt: 使用 `random` 模块在固定随机种子 `42` 后生成 10 个 `1` 到 `100`（含两端）的随机整数，找出其中的最大值。为什么不能使用 `random.randrange(1, 100)`？
    hint: 先调用 random.seed(42)，对比 randint(1, 100) 与 randrange(1, 100) 对右端点 100 的包含关系。
    answer: |
      ```python
      import random

      random.seed(42)
      nums = [random.randint(1, 100) for _ in range(10)]
      best = nums[0]
      for x in nums[1:]:
          if x > best:
              best = x
      print(nums, "max:", best)
      ```

      `random.randrange(1, 100)` 的区间是半开 `[1, 100)`，永远无法生成 `100`；只有 `random.randint(1, 100)`（或 `randrange(1, 101)`）才能完整覆盖 `1` 到 `100`。
  - id: q3
    prompt: 读入一个 `"dd.mm.yyyy"` 格式的日期字符串（如 `"31.10.2023"`），解析后输出它对应的英文星期全称（如 `"Tuesday"`）。若输入非法日期字符串会发生什么？
    hint: 先用 datetime.strptime(s, "%d.%m.%Y") 转成日期时间对象，再用 strftime("%A") 提取星期全名。
    answer: |
      ```python
      from datetime import datetime

      s = "31.10.2023"
      dt = datetime.strptime(s, "%d.%m.%Y")
      print(dt.strftime("%A"))    # Tuesday（若要缩写可用 %a）
      ```

      注意 `%m` 必须小写，且分隔点 `.` 必须与输入完全一致。若用户输入 `"2023-10-31"` 或 `"31.02.2023"`（2 月没有 31 日），`strptime()` 会直接抛出 `ValueError`，工程代码中应外包 `try/except ValueError` 处理。
  - id: q4
    prompt: 编写表达式计算从今天起 100 天后的日期，并以 `"YYYY-MM-DD"` 格式输出。为什么不能用“当前月份加 3、日期加 10”的手动算术替代？
    hint: 使用 date.today() 配合 timedelta(days=100) 完成跨月和跨年日期推算。
    answer: |
      ```python
      from datetime import date, timedelta

      future = date.today() + timedelta(days=100)
      print(future.strftime("%Y-%m-%d"))
      ```

      各月天数在 28、29（闰年）、30、31 之间变化，且跨年底时年份也要进位，手工加减极易越界触发 `ValueError` 或漏算闰年。`timedelta` 由标准库内部精确维护日历边界。
  - id: q5
    prompt: 使用 NumPy 创建 3×3 单位矩阵与 3×3 全 `5` 矩阵，计算并输出它们的逐元素之和；若接着把原单位矩阵与全 `5` 矩阵相乘，`*` 与 `@` 的结果有何不同？
    hint: np.eye(3) 创建单位矩阵，np.full((3, 3), 5) 或 np.ones((3, 3)) * 5 创建全 5 矩阵，对比逐元素乘与矩阵乘定义。
    answer: |
      ```python
      import numpy as np

      eye = np.eye(3)
      fives = np.full((3, 3), 5)
      print(eye + fives)    # 对角线为 6.，其余为 5.
      print(eye * fives)    # 逐元素相乘：仅对角线为 5.，其余为 0.
      print(eye @ fives)    # 矩阵乘法 I @ F = F：所有元素均为 5.
      ```

      由于单位矩阵 `I` 与任意同阶方阵 `F` 做矩阵乘法都满足 `I @ F = F`，`@` 保留全 `5` 矩阵；而 `*` 是对应位置相乘，非对角线上的 `0` 会把 `5` 全部清零。
  - id: q6
    prompt: 同学在终端运行 `pip install numpy` 显示安装成功，但在 IDLE 中运行 `import numpy` 却报 `ModuleNotFoundError`。请指出根本原因及两步排查方法，同时说明为什么不能把业务模块顶层直接写裸 `input()`。
    hint: 思考系统可能存在多个 Python 解释器版本，以及 import 模块时顶层语句的即时执行机制。
    answer: |
      根本原因是终端里的 `pip` 绑定到了另一个 Python 解释器或虚拟环境，并非 IDLE 当前使用的解释器。排查方法：① 在 IDLE 中打印 `import sys; print(sys.executable)` 确认实际解释器路径；② 在终端改用该路径执行 `python -m pip install numpy` 强制安装到同一环境。此外，导入模块时 Python 会立即执行模块顶层代码，若将 `input()` 裸写在模块顶层，单元测试或其他程序一 `import` 就会卡在等待键盘输入，因此应把交互入口放进 `if __name__ == "__main__":` 守卫内。
glossary:
  - en: module
    zh: 模块
    note: 包含函数、类与常量的单个 .py 源代码文件，可供其他程序 import 复用
  - en: standard library
    zh: 标准库
    note: 随 Python 解释器默认预装的 200 余个内置模块（如 math、random、datetime、csv）
  - en: package
    zh: 包
    note: 包含一个或多个模块的子目录结构（如 numpy、pandas），常通过 pip 安装
  - en: import alias
    zh: 导入别名
    note: 使用 import ... as ... 为长模块名设定简称，行业惯例包括 numpy as np
  - en: PyPI
    zh: Python 包索引
    note: Python Package Index（pypi.org），集中托管全球开源第三方包的公共仓库
  - en: pip
    zh: 包安装管理器
    note: Python 自带的包管理工具，支持通过 python -m pip install/uninstall/upgrade 管理第三方包
  - en: floor / ceil
    zh: 向下取整 / 向上取整
    note: math.floor(-5.9) 为 -6，math.ceil(5.1) 为 6；注意 int(-5.9) 向零截断得 -5
  - en: seed
    zh: 随机种子
    note: random.seed(n) 设定伪随机数生成器初始状态，确保每次运行产生相同序列
  - en: timedelta
    zh: 时间间隔对象
    note: 表示两个日期或时间之间的精确跨度，支持跨月跨年安全加减运算
  - en: strftime / strptime
    zh: 时间格式化 / 解析
    note: strftime 把时间对象转为字符串（format），strptime 按格式串把字符串解析为对象（parse）
  - en: perf_counter
    zh: 高精度性能计数器
    note: time.perf_counter() 提供纳秒/微秒级单调计时，适合测量短代码片段执行耗时
  - en: ndarray
    zh: NumPy 多维数组
    note: 存储在连续内存中的同类型定长数值容器，支持向量化运算与矩阵乘法 @
sources:
  - file: Chapter 8 - Part 1 - Introduction to modules.pdf
    pages: "p3–p9"
    note: 模块复用价值、标准库与第三方库风险、三种 import 写法、别名惯例与 help()
  - file: Chapter 8 - Part 2 - Math.pdf
    pages: "p2"
    note: math.ceil、floor、factorial、exp、log 与 sqrt 六个核心数学函数
  - file: Chapter 8 - Part 3 - Random.pdf
    pages: "p2"
    note: randrange、randint、choice 与 seed 随机函数及区间边界
  - file: Chapter 8 - Part 4 - Dates.pdf
    pages: "p2–p4"
    note: 时间处理的复杂性、date.today()、timedelta 加减与跨月末边界
  - file: Chapter 8 - Part 5 - Formating datetime.pdf
    pages: "p2–p6"
    note: strptime 解析、strftime 格式化与常用日期时间格式码对照表
  - file: Chapter 8 - Part 6 - Time.pdf
    pages: "p2"
    note: time.time() 时间戳、sleep() 暂停与 perf_counter() 高精度计时
  - file: packages.pdf
    pages: "p2–p5"
    note: 模块与包层次关系、PyPI 仓库与 pip 安装升级命令
  - file: installing_numpy.pdf & using_numpy.pdf
    pages: "p2–p14"
    note: NumPy 安装验证、数组属性 shape/size/dtype、切片、逐元素乘、dot/@ 矩阵乘与 linalg.inv
  - file: L8E1.py–L8E7.py
    pages: "全文"
    note: 三种 import 形式及 math/random/datetime/time 配套可执行代码范例
---

在编写前八讲的程序时，连乘阶乘、取整或日期运算都需要手动实现；从第 8 章起，工程开发的重心转向**代码复用与生态协作**。Python 凭借“内置标准库（Batteries Included）+ 第三方包生态 PyPI”让开发者无需重复造轮子：开方与对数交给 `math`，伪随机仿真交给 `random`，日历跨年交给 `datetime`，而高维矩阵运算则交给基于连续内存构建的第三方包 `NumPy`。

---

## 1. 模块导入机制、作用域与执行入口

### 1.1 模块概念与三种导入语法

一个**模块（Module）**本质上就是一份扩展名为 `.py` 的源文件，里面封装了可直接复用的函数、常量和类。Python 安装时自带两百余个**标准库（Standard Library）**模块；此外还能从互联网下载第三方模块，但引入未知第三方库前必须确认来源可靠，防范恶意代码或无人维护的缺陷库。

课程范例 `L8E1.py` 展示了三种核心导入写法：

```python
import math              # 写法 1：整体导入，通过前缀访问
from math import pi      # 写法 2：仅导入指定符号，直接裸名使用
import math as m         # 写法 3：整体导入并赋予简短别名

print(math.pi)           # 3.141592653589793
print(pi)                # 3.141592653589793
print(m.pi)              # 3.141592653589793
```

| 导入语法 | 调用方式 | 核心优势 | 潜在风险 |
| :--- | :--- | :--- | :--- |
| `import math` | `math.sqrt(2)` | 命名空间清晰，绝不与本地变量冲突 | 调用时需书写完整模块名前缀 |
| `from math import pi` | `pi` | 代码简短，高频使用时书写省力 | 极易被本地同名赋值（如 `pi = 3`）覆盖 |
| `import numpy as np` | `np.array(...)` | 兼具前缀清晰度与简短写法 | 须遵守社区公认别名（如 `np`、`dt`），忌随手乱起名 |

虽然 Python 语法允许 `from math import *` 把模块内所有公开名字一次性导入当前文件，但这种做法无法看清每个名字的来源，且会静默覆盖同名函数，工程与考试作业均应避免使用。遗忘接口签名时，可在交互环境调用 `help("math")` 阅读内置文档，或用 `dir(math)` 列出模块暴露的全部属性名。

<details class="deep-dive" markdown="1">
<summary>深水推导：import 时的顶层代码执行、sys.modules 缓存与 __main__ 守卫</summary>

1. **首次导入会执行顶层语句**：当执行 `import helpers` 时，Python 解释器会找到 `helpers.py` 并从第一行到最后一行执行其所有顶层语句，随后将生成的模块对象缓存进 `sys.modules` 字典；同一进程后续再次 `import helpers` 时直接复用缓存，不再重复执行顶层代码。
2. **顶层裸 `input()` 的测试灾难**：若模块顶层直接写了交互输入或演示打印，任何单元测试脚本只要执行 `import helpers` 就会被迫卡在终端等待键盘输入。规范做法是把测试或交互逻辑封装进 `main()` 函数并置于入口守卫内：

```python
def square(x):
    return x * x

def main():
    print(square(4))

if __name__ == "__main__":
    main()
```

3. **禁止用标准库同名命名本地文件**：绝对不要把自己的测试脚本命名为 `random.py`、`math.py` 或 `json.py`。Python 搜索模块时优先查看当前目录，本地文件会“遮蔽（Shadowing）”真正的标准库，导致诸如 `AttributeError: module 'random' has no attribute 'randint'` 的诡异报错。

</details>

---

## 2. 数学与随机标准库：`math` 与 `random`

### 2.1 `math`：精确数学函数与负数取整陷阱

课程覆盖的六个高频函数能够满足绝大部分科学计算与工程取整需求：

| 函数调用 | 数学含义 | 正数示例 | 负数对比（易错） |
| :--- | :--- | :--- | :--- |
| `math.ceil(x)` | 向上取整（不小于 `x` 的最小整数） | `math.ceil(5.1) → 6` | `math.ceil(-5.9) → -5` |
| `math.floor(x)` | 向下取整（不大于 `x` 的最大整数） | `math.floor(5.9) → 5` | **`math.floor(-5.9) → -6`** |
| `math.factorial(n)` | 非负整数阶乘 `n!` | `math.factorial(5) → 120` | 传入负数或小数抛 `ValueError` |
| `math.exp(x)` | 自然指数函数 `e` 的 `x` 次幂 | `math.exp(1) → 2.71828...` | `math.exp(0) → 1.0` |
| `math.log(x, base)` | 对数（省略 `base` 时默认底为 `e`） | `math.log(8, 2) → 3.0` | `x <= 0` 抛 `ValueError` |
| `math.sqrt(x)` | 算术平方根（返回浮点型） | `math.sqrt(144) → 12.0` | 负数抛 `ValueError` |

特别注意 **`math.floor()` 与内建 `int()` 的差异**：对于正数 `5.9`，两者都得到 `5`；但对于负数 `-5.9`，`int(-5.9)` 是**向零截断**得到 `-5`，而 `math.floor(-5.9)` 是**向下（朝负无穷方向）取整**得到 `-6`。此外，求以 `10` 为底的常用对数必须显式写出第二参数 `math.log(100, 10)`（或用 `math.log10(100)`），单独调用 `math.log(100)` 计算的是自然对数 `ln(100)`。

### 2.2 `random`：半开与闭区间边界及可复现种子

| 函数 | 含义 | 区间开闭与边界特征 |
| :--- | :--- | :--- |
| `random.randrange(stop)` | 从 `0` 到 `stop - 1` 抽整数 | **左闭右开** `[0, stop)`，不含 `stop` |
| `random.randrange(start, stop, step)` | 从等差步长序列随机抽一个 | **不含 `stop`**，类似 `range()` |
| `random.randint(a, b)` | 从 `a` 到 `b` 抽一个整数 | **两端全闭** `[a, b]`，包含 `b` |
| `random.choice(seq)` | 从非空序列随机挑一个元素 | 支持字符串、列表、元组 |
| `random.seed(n)` | 设定伪随机算法种子 | 相同种子在同版本下生成完全一致序列 |

```python
import random

random.seed(42)
dice_rolls = [random.randint(1, 6) for _ in range(5)]
print(dice_rolls)   # [6, 1, 1, 6, 3]
```

模拟掷六面骰子时必须写 `random.randint(1, 6)` 或 `random.randrange(1, 7)`；如果误写成 `random.randrange(1, 6)`，结果将永远缺少 `6`，属于经典的“差一边界错（off-by-one）”。在调试和自动化测试中，先固定 `random.seed(...)` 可以让每次崩溃现场稳定复现。

---

## 3. 日期运算与高精度计时：`datetime` 与 `time`

### 3.1 `date`、`timedelta` 与跨月末陷阱

手工推算日历之所以极易出错，是因为月份长度在 `28 / 29 / 30 / 31` 天间波动且涉及闰年与跨年进位。标准库用 `date` 表示日期、用 `timedelta` 表示时间跨度，把全部历法规则封装在减法与加法运算中：

```python
from datetime import date, timedelta

d1 = date(2023, 12, 20)
d2 = date(2024, 1, 5)
print((d2 - d1).days)               # 16（两日期相减得 timedelta，取 .days 得天数）
print(d1 + timedelta(days=30))      # 2024-01-19（安全跨年跨月）
```

在教学脚本 `L8E5.py` 中曾出现过反面警示写法 `datetime(today.year, today.month, today.day + 1, 9, 0, 0)`——如果当天恰好是 11 月 30 日，`day + 1 = 31` 会直接抛出 `ValueError: day is out of range for month`。**任何涉及“几天后/几天前”的计算一律使用 `+ timedelta(days=...)`**。

### 3.2 `strftime()` 与 `strptime()` 双向格式转换

`datetime` 对象与文本字符串之间的转换由一对名字只差一个字母的方法完成，记忆口诀：**`f = format`（对象 → 字符串），`p = parse`（字符串 → 对象）**：

```python
from datetime import datetime

dt = datetime.strptime("15:30 31.10.2023", "%H:%M %d.%m.%Y")
print(dt)                               # 2023-10-31 15:30:00
print(dt.strftime("%Y/%m/%d (%A)"))     # 2023/10/31 (Tuesday)
```

常用格式码对照（**格式串中的空格、冒号、点号和斜杠必须与输入逐字严格对应**）：

| 格式码 | 含义 | 输出示例 | 易错提示 |
| :--- | :--- | :--- | :--- |
| `%Y` | 4 位完整年份 | `2026` | 小写 `%y` 只有两位年份 |
| `%m` / `%d` | 两位月份 / 两位日期 | `01`–`12` / `01`–`31` | **`%m` 是月份，不是分钟** |
| `%H` / `%M` / `%S` | 24 小时制时 / 分钟 / 秒 | `15` / `30` / `00` | **`%M` 是分钟；`%I` 是 12 小时制** |
| `%p` | 上下午标识 | `AM` / `PM` | 常配合 12 小时制 `%I` 使用 |
| `%B` / `%b` | 英文月份全称 / 缩写 | `November` / `Nov` | 受系统 locale 语言环境影响 |
| `%A` / `%a` | 英文星期全称 / 缩写 | `Wednesday` / `Wed` | `%j` 为年中第几天、`%U/%W` 为周数 |

### 3.3 `time` 模块：时间戳、休眠与短耗时基准测量

`time.time()` 返回自 Unix 纪元（`1970-01-01 00:00:00 UTC`）以来的浮点秒数；`time.sleep(n)` 让程序暂停 `n` 秒（支持小数如 `0.5`）；而测量一段算法代码跑了多久应优先使用高精度单调时钟 **`time.perf_counter()`**，因为普通 `time()` 的系统时钟分辨率可能粗糙到几十毫秒，容易测出 `0.0` 秒：

```python
import time

start = time.perf_counter()
total = sum(range(1_000_000))
elapsed = time.perf_counter() - start
print("sum:", total, "elapsed:", round(elapsed, 4), "s")
```

下图把模块导入时的命名空间差异、`datetime` 双向转换与下文即将展开的 NumPy 矩阵乘法维度规则整合在一张速览图中：

<figure class="diagram">
<svg viewBox="0 0 860 315" width="100%" role="img" aria-label="模块核心机制双栏图：左栏展示三种 import 写法的命名空间绑定与 datetime 双向转换链路；右栏展示 NumPy 逐元素乘法与 @ 矩阵乘法的维度对齐契约">
  <defs>
    <marker id="arr-mod" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-mod-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--warn)"/>
    </marker>
  </defs>
  <rect x="8" y="8" width="844" height="299" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <!-- Left Panel -->
  <text x="218" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">导入命名空间隔离 &amp; 日期双向转化</text>
  <rect x="24" y="50" width="388" height="106" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="40" y="72" font-size="11.5" font-weight="700" fill="var(--accent)">import math → 名字 math.pi（安全隔离，前缀清晰）</text>
  <text x="40" y="96" font-size="11.5" font-weight="700" fill="var(--warn)">from math import pi → 本地名字 pi（易被 pi=3 覆盖）</text>
  <text x="40" y="120" font-size="11.5" font-weight="700" fill="var(--ok)">import numpy as np → 行业别名 np（简短不污染）</text>
  <text x="40" y="142" font-size="10.5" fill="var(--muted)">忌用 from mod import *，且禁止脚本命名为 random.py 遮蔽标准库</text>
  <!-- Bottom Left: strptime / strftime -->
  <rect x="24" y="172" width="388" height="118" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="218" y="194" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">字符串 ↔ datetime 对象互转闭环</text>
  <rect x="36" y="210" width="118" height="44" rx="6" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="95" y="229" text-anchor="middle" font-size="11" font-weight="600" fill="var(--ink)">"31.10.2023"</text>
  <text x="95" y="245" text-anchor="middle" font-size="10" fill="var(--muted)">外部文本 str</text>
  <rect x="278" y="210" width="122" height="44" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="339" y="229" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent)">datetime 对象</text>
  <text x="339" y="245" text-anchor="middle" font-size="10" fill="var(--ink)">支持 + timedelta</text>
  <line x1="156" y1="222" x2="274" y2="222" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arr-mod)"/>
  <text x="215" y="216" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent)">strptime (p=parse)</text>
  <line x1="274" y1="244" x2="156" y2="244" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arr-mod-warn)"/>
  <text x="215" y="274" text-anchor="middle" font-size="10" font-weight="700" fill="var(--warn)">strftime (f=format, %m月 vs %M分)</text>
  <!-- Divider -->
  <line x1="430" y1="24" x2="430" y2="292" stroke="var(--line)" stroke-dasharray="4 4"/>
  <!-- Right Panel: NumPy * vs @ -->
  <text x="642" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">NumPy 逐元素乘法 (*) vs 矩阵乘法 (@)</text>
  <rect x="448" y="50" width="388" height="106" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="642" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">a * b ：逐元素对应位置相乘（要求形状可对齐）</text>
  <text x="642" y="98" text-anchor="middle" font-size="11.5" fill="var(--ink)">[[1, 2], [3, 4]] * [[5, 6], [7, 8]]</text>
  <text x="642" y="120" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--warn)">= [[1×5, 2×6], [3×7, 4×8]] = [[5, 12], [21, 32]]</text>
  <text x="642" y="142" text-anchor="middle" font-size="10.5" fill="var(--muted)">不是线性代数意义上的矩阵乘积！</text>
  <rect x="448" y="172" width="388" height="118" rx="8" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="642" y="194" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">a @ b 或 np.dot(a, b) ：矩阵乘法（行乘列求和）</text>
  <text x="642" y="218" text-anchor="middle" font-size="11.5" fill="var(--ink)">维度契约：左矩阵 (m, k) @ 右矩阵 (k, n) → (m, n)</text>
  <text x="642" y="242" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">首元 = 1×5 + 2×7 = 19 ，右上 = 1×6 + 2×8 = 22</text>
  <text x="642" y="264" text-anchor="middle" font-size="10.5" fill="var(--muted)">内维 k 不等时抛出 ValueError；逆矩阵乘积用 np.allclose 判单位阵</text>
</svg>
<figcaption>模块命名空间绑定、datetime 双向格式化方向及 NumPy 逐元素乘法与矩阵乘法辨析。</figcaption>
</figure>

---

## 4. 包管理 `pip` 与 NumPy 矩阵运算基础

### 4.1 包管理、PyPI 与多解释器环境一致律

单个 `.py` 文件叫**模块**，而包含一个或多个模块的文件夹则称作**包（Package）**。不属于标准库的科学计算、网络或界面包（如 `numpy`、`requests`、`flask`）统一托管在官方仓库 **PyPI（Python Package Index）**，通过命令行工具 `pip` 下载管理：

```text
python -m pip install numpy
python -m pip install --upgrade numpy
python -m pip uninstall numpy
```

为什么课程建议写成 `python -m pip` 而非裸敲 `pip`？因为当电脑同时装有多个 Python 版本或虚拟环境时，终端里的裸 `pip` 常常安装到了另一个旧版本解释器下，导致代码编辑器报 `ModuleNotFoundError`。始终通过目标解释器的 `-m pip` 安装，可彻底保证“装包位置”与“运行位置”指向同一个 `sys.executable`。

### 4.2 NumPy 数组属性、切片与线性代数操作

Python 嵌套列表在内存中分散存放指针，而 NumPy 的 **`ndarray`** 把同类型数字紧密排列在**连续内存块**中，因此支持高速整体（向量化）算术运算，无需编写 `for` 循环：

```python
import numpy as np

a = np.array([1, 2, 3, 4, 5])
m = np.array([[1, 2, 3], [4, 5, 6]])
print(m.shape, m.size, m.dtype)     # (2, 3) 6 int64（Windows 64位可能为 int32/int64）
print(m[1, 2], m[0, :], m[:, 1])    # 6  [1 2 3]  [2 5]
```

常用数组构造与运算规则速查：

1. **特殊矩阵生成**：`np.zeros((2, 2))` 与 `np.ones((2, 2))` 默认生成浮点型 `float64`（带小数点 `0.` / `1.`），`np.eye(3)` 生成 3 阶单位矩阵；注意 `np.empty((2, 2))` 不会清零，内部是内存残留随机值，不能假定其元素为 `0`。
2. **逗号联合索引**：`m[1, 2]` 在单个方括号内以逗号分隔行与列，效率高于 `m[1][2]`；`:` 表示全选该维（如 `m[:, 1]` 取出第 1 列）。
3. **矩阵乘法与求逆精度**：`a * b` 为逐元素相乘，线性代数矩阵乘须写 `a @ b` 或 `np.dot(a, b)`。对非奇异方阵用 `inv = np.linalg.inv(m)` 求逆后，`m @ inv` 理论上等于单位矩阵 `np.eye(n)`，但由于 IEEE 754 二进制浮点舍入，非对角元常出现 `-1.11022302e-16` 等极小残留误差，因此验证相等性时必须使用 **`np.allclose(m @ inv, np.eye(2))`** 容差比较，不能用 `==`。

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么 NumPy 数组比嵌套列表快一个数量级，以及 dtype 统一约束</summary>

1. **连续内存与无装箱开销**：Python `list` 的每个元素其实是一个指向堆上完整 `PyObject` 的指针，循环求和时每次都要解引用指针并检查元素类型；而 `ndarray` 在连续内存中直接紧挨着存放固定字节宽度的原始数值（如 8 字节 `float64`），CPU 缓存命中率极高，底层加法循环由 C 语言直接完成。
2. **定长与同质代价**：为了换取连续内存布局，NumPy 数组创建后总大小固定，且所有元素共享同一种 `dtype`。若尝试向 `np.array([1, 2])` 强行混入不同长度的子列表，在 NumPy 1.24+ 中会直接抛出 `ValueError`（形状不规则）。

</details>

---

## 5. 综合实战例题与模块排错清单

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 使用 math 计算连续复利本息和</div>

设本金 `P = 1000` 元、年利率 `r = 0.05`、存期 `t = 3` 年，按连续复利公式 `A = P × e^(r·t)` 编程计算终值与利息并保留 2 位小数。

```python
import math

principal = 1000
rate = 0.05
years = 3

amount = principal * math.exp(rate * years)
print("amount:", round(amount, 2))
print("interest:", round(amount - principal, 2))
```

运行输出：

```text
amount: 1161.83
interest: 161.83
```

`rate * years = 0.15`，`e^0.15 ≈ 1.161834`；按单利只有 `1150.00`，多出的 `11.83` 元正是连续复利增长的体现（等价写法为 `principal * (math.e ** (rate * years))`）。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 用 fixed seed 模拟 1000 次掷骰子频率统计</div>

使用 `random.seed(7)` 确保每次复现，调用闭区间函数 `random.randint(1, 6)` 模拟 1000 次投掷并统计 1–6 点出现次数。

```python
import random

random.seed(7)
counts = [0, 0, 0, 0, 0, 0, 0]   # 下标 1..6 直接对应点数，下标 0 留空

for _ in range(1000):
    roll = random.randint(1, 6)
    counts[roll] += 1

for face in range(1, 7):
    print("face", face, ":", counts[face], "times")
```

运行输出：

```text
face 1 : 178 times
face 2 : 170 times
face 3 : 163 times
face 4 : 173 times
face 5 : 160 times
face 6 : 156 times
```

将计数器列表长度设为 `7` 从而让 `counts[roll]` 直接对齐点数 `1..6`，能省去容易写错的 `roll - 1` 偏移。每个点数均围绕理论均值 `1000 / 6 ≈ 166.7` 次小幅波动。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 3 · NumPy 矩阵乘法、求逆与浮点容差验证</div>

对 `a = [[1, 2], [3, 4]]` 与 `b = [[5, 6], [7, 8]]` 执行矩阵乘法 `@`，再对方阵 `m = [[2, 3], [1, 4]]` 求逆并用 `np.allclose` 校验 `m @ m⁻¹ ≈ I`。

```python
import numpy as np

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(a @ b)

m = np.array([[2, 3], [1, 4]])
inv = np.linalg.inv(m)
print(np.round(inv, 2))
print(np.allclose(m @ inv, np.eye(2)))
```

运行输出：

```text
[[19 22]
 [43 50]]
[[ 0.8 -0.6]
 [-0.2  0.4]]
True
```

手算核对左上元素：`1×5 + 2×7 = 19`，左下元素：`3×5 + 4×7 = 43`；求逆验证使用 `np.allclose` 容忍 `1e-16` 级浮点截断误差，若直接写 `(m @ inv == np.eye(2)).all()` 会因微小误差误报 `False`。

</div>

### 模块与包排错速查清单

1. **导入出错排查**：`NameError: name 'math' is not defined` 是忘了 `import`；`ModuleNotFoundError` 先核对拼写（如 `datetime` 非 `datetimes`），再检查安装时的 `pip` 与运行解释器 `sys.executable` 是否一致。
2. **命名空间冲突**：通过 `from ... import ...` 引入常量（如 `pi`）后不要再给同名变量赋值；永远不要把练习脚本起名为 `math.py` / `random.py`。
3. **日期与边界防错**：解析格式串必须逐字符匹配分隔符与 `%m`/`%M`；加减天数统一用 `timedelta`，绝不直接给 `.day` 加减整数。
4. **矩阵检查铁律**：先用 `arr.shape` 与 `arr.dtype` 确认形状和类型；矩阵相乘认准 `@` 或 `np.dot()`，判断浮点矩阵相等认准 `np.allclose()`。
