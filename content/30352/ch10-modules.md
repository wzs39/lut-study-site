---
id: 30352/ch10-modules
course_id: '30352'
slug: ch10-modules
chapter: 第 8 章 Python 模块
order: 10
archetype: stem
quality: migrated
title: ⑩ 模块、标准库与包
subtitle: Modules, Standard Library and Packages
tldr: 到第 9 讲为止，所有功能都是自己写的
prerequisites:
- 已掌握「编程基础」前面章节核心内容
outcomes:
- 说出模块与包的区别，并解释为什么不该重复实现已有功能
- 用 import / from ... import / as 三种写法导入并正确访问
- 用 math 做取整、阶乘、对数、开方，并说出与 int() 截断的区别
- 用 random 生成指定范围的随机数，并用 seed 复现
- 用 date + timedelta 做日期加减，用 strftime / strptime 双向转换
exam_points:
- tier: must
  title: 三种 import 写法与点号访问；math 的 ceil/floor/sqrt/fact
  detail: 三种 import 写法与点号访问；math 的 ceil/floor/sqrt/factorial；random.randint 与 randrange 的边界差别；strftime 与 strptime 的方向；timedelta 做日期加减；NumPy 的 shape 与矩阵乘法。
- tier: warn
  title: 易错 1 %m 与 %M 混淆
  detail: '%m 月份、%M 分钟；%H 24 小时、%I 12 小时。写反了程序不报错，只是结果离谱。'
- tier: warn
  title: 易错 2 randint 含两端、randrange 不含
  detail: 掷骰子写 randrange(1, 6) 永远没有 6；写 randint(1, 6) 才对。日期加减用手算而不是 timedelta 同样会踩月末。
- tier: warn
  title: 易错 3 a * b 不是矩阵乘法
  detail: NumPy 里 * 是逐元素乘，矩阵乘法用 @ 或 np.dot；形状不匹配（左列数 ≠ 右行数）会抛 ValueError。
- tier: warn
  title: 进阶
  detail: 浮点结果比较用 np.allclose 或 round；time.perf_counter 测短耗时；第三方包装错环境时 ModuleNotFoundError 其实是解释器不匹配。
practice:
- id: q1
  prompt: 用 `math` 计算半径为 7 的圆面积与球体积（体积公式 4/3·π·r³），保留 2 位小数。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: '`math.pi * 7 ** 2` 与 `4 / 3 * math.pi * 7 ** 3`，各 `round(..., 2)`。注意 `4 / 3` 要先算，写 `4 / 3 * ...` 没问题，但 `4 / (3 * math.pi * ...)` 就完全错了。'
- id: q2
  prompt: 用 `random` 生成 10 个 1–100 的随机整数，输出其中最大的一个。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: '`random.randint(1, 100)` 循环 10 次，用「找极值」模式（初值取第一个数）或直接 `max()`。若要可复现，先 `random.seed(...)`。'
- id: q3
  prompt: 读入一个 `dd.mm.yyyy` 格式的日期字符串，输出它是星期几（提示：`strptime` + `strftime("%A")`）。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: '`datetime.strptime(s, "%d.%m.%Y")` 解析，再 `.strftime("%A")` 得到英文星期名（`%a` 得缩写）。解析失败会抛 `ValueError`，真实程序应先用 try 包住（第 11 讲）。'
- id: q4
  prompt: 计算从今天起 100 天后的日期，输出 `YYYY-MM-DD`。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: '`(date.today() + timedelta(days=100)).strftime("%Y-%m-%d")`。不要自己算月份。'
- id: q5
  prompt: 用 NumPy 创建 3×3 的单位矩阵与全 5 矩阵，输出它们的和。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: '`np.eye(3) + np.full((3, 3), 5)` 得对角线为 6、其余为 5 的矩阵。注意 `np.ones((3,3)) * 5` 也行；`* 5` 是逐元素乘，正是想要的效果。'
- id: q6
  prompt: 补充训练 1 · 为什么pip显示安装成功仍出现ModuleNotFoundError？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 可能安装到了另一个解释器。用当前解释器执行python -m pip，并对照sys.executable与虚拟环境。
- id: q7
  prompt: 补充训练 2 · import module与from module import name怎样调用函数？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 前者module.name()；后者直接name()。前者保留命名空间，通常更容易区分来源。
- id: q8
  prompt: 补充训练 3 · 把input写在模块顶层会怎样影响单测？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 导入就执行输入，测试被阻塞。移入main并使用__name__守卫，核心函数通过参数接收数据。
glossary:
- en: module
  zh: 模块
  note: A .py file that defines functions, classes and constants.
- en: standard library
  zh: 标准库
  note: Modules that come with the Python installation.
- en: import
  zh: 导入
  note: import math makes math.sqrt available.
- en: alias
  zh: 别名
  note: import numpy as np gives the module a short name.
- en: package
  zh: 包
  note: A directory containing one or more modules.
- en: pip
  zh: 包管理器
  note: pip install numpy fetches a package from PyPI.
- en: PyPI
  zh: Python 包索引
  note: The public repository of third-party packages.
- en: ceil / floor
  zh: 向上 / 向下取整
  note: math.ceil(5.1) is 6, math.floor(5.9) is 5.
- en: factorial
  zh: 阶乘
  note: math.factorial(5) is 120.
- en: seed
  zh: 随机种子
  note: random.seed(42) makes the sequence reproducible.
- en: timedelta
  zh: 时间间隔
  note: date.today() + timedelta(days=7).
- en: strftime
  zh: 格式化时间
  note: Turn a datetime into a string with %Y-%m-%d.
- en: strptime
  zh: 解析时间
  note: Turn a string into a datetime using a format.
- en: array
  zh: 数组
  note: A NumPy structure for fast numerical computing.
- en: matrix multiplication
  zh: 矩阵乘法
  note: np.dot(a, b) or a @ b, not a * b.
sources:
- file: Chapter 8 - Part 1 - Introduction to modules.pdf
  pages: p3–p9
  note: 模块定义、标准库与第三方、三种 import 写法、别名惯例、help()
- file: Chapter 8 - Part 2 - Math.pdf
  pages: p2
  note: ceil/floor/factorial/exp/log/sqrt
- file: Chapter 8 - Part 3 - Random.pdf
  pages: p2
  note: randrange/randint/choice/seed
- file: Chapter 8 - Part 4 - Dates.pdf
  pages: p2–p4
  note: 日期处理的难点、date 类、date.today()、timedelta 运算
- file: Chapter 8 - Part 5 - Formating datetime.pdf
  pages: p2–p6
  note: strptime 解析、格式码表、strftime 格式化、%B 示例
- file: Chapter 8 - Part 6 - Time.pdf
  pages: p2
  note: time.time、sleep、perf_counter
- file: packages.pdf
  pages: p2–p5
  note: 模块与包的区别、PyPI、pip 安装/卸载/升级
- file: installing_numpy.pdf
  pages: p2–p5
  note: NumPy 定位、用 pip 安装、import 验证
- file: using_numpy.pdf
  pages: p2–p14
  note: 数组特性、创建方式、dtype/shape/size、索引切片、加法、dot/@、linalg.inv
- file: L8E1.py–L8E7.py
  pages: 全文
  note: 三种 import、math/random/datetime/strftime/strptime/time 的可运行示例
---

## 一、模块是什么

模块（module）就是一个 `.py` 文件，里面装着函数、类和常量，供别的程序导入使用（Chapter 8 Part 1 p3）。你写的每个 Python 文件其实都是模块——第 12 讲会讲到「自己的模块」。

好处只有一个但很大：**不用重复造轮子**。`math` 里的开方、`datetime` 里的日期运算，都是别人写好、测试过的代码（Part 1 p4）。这也是开源生态的基础。

Python 标准库（standard library）自带两百多个模块，装好 Python 就能用，例如 `math`、`random`、`datetime`、`time`、`csv`、`json`。此外还有海量的第三方模块，质量参差——课件提醒：有些非常好用，有些根本跑不起来，还有些会偷数据，用之前要看清来源。

```python
import math

radius = 5
circumference = 2 * math.pi * radius
print(round(circumference, 2))
```

```
31.42
```

## 二、三种导入写法

课件的 L8E1 把三种写法放在一起（Part 1 p6–p8）：

```python
import math
from math import pi
import math as m

print(math.pi)
print(pi)
print(m.pi)
```

```
3.141592653589793
3.141592653589793
3.141592653589793
```

| 写法 | 用法 | 优点 | 风险 |
| --- | --- | --- | --- |
| `import math` | `math.sqrt(2)` | 来源清楚，不污染命名空间 | 名字长一点 |
| `from math import pi` | 直接用 `pi` | 短 | 名字可能与自己的变量冲突 |
| `import math as m` | `m.sqrt(2)` | 短且来源仍在 | 别名太随便会看不懂 |

别名有行业惯例：`numpy as np`、`datetime as dt`。课件提醒不要自己乱起名——别人读你的代码时，`np` 一眼就懂，`x` 就得猜。

还有 `from math import *` 把所有名字倒进来，简单但危险：你不知道哪些名字被覆盖了。这门课只要求能读懂，不建议使用。

忘记模块里有什么时，用 `help()` 查（Part 1 p9）：

```python
import math
help("math")
```

它会打印模块说明与全部函数清单。IDLE 里也可以直接输 `dir(math)` 看名字列表（拓展）。

## 三、math：数学函数

课件列的六个函数（Part 2 p2）覆盖了这门课会用到的全部数学需求：

| 函数 | 作用 | 例子 | 结果 |
| --- | --- | --- | --- |
| `math.ceil(x)` | 向上取整 | `math.ceil(5.1)` | `6` |
| `math.floor(x)` | 向下取整 | `math.floor(5.9)` | `5` |
| `math.factorial(x)` | 阶乘 | `math.factorial(5)` | `120` |
| `math.exp(x)` | e 的 x 次方 | `math.exp(1)` | `2.718...` |
| `math.log(x, base)` | 对数 | `math.log(8, 2)` | `3.0` |
| `math.sqrt(x)` | 平方根 | `math.sqrt(144)` | `12.0` |

```python
import math

print(math.ceil(5.1), math.floor(5.9))
print(math.factorial(5))
print(math.log(8, 2), math.sqrt(144))
print(round(math.pi, 4))
```

```
6 5
120
3.0 12.0
3.1416
```

注意 `ceil` / `floor` 与第 3 讲的 `int()` 不同：`int(-5.9)` 向零截断得 −5，`math.floor(-5.9)` 向下取整得 −6。负数时差别很明显。

`math.log(x)` 不带第二个参数时是自然对数（以 e 为底），`math.log(100, 10)` 才是常用对数。开方也可以用 `x ** 0.5`（第 6 讲的海伦公式就是这么写的），两者结果相同。

## 四、random：随机

四个常用函数（Part 3 p2）：

| 函数 | 作用 | 取值范围 |
| --- | --- | --- |
| `random.randrange(stop)` | 0 到 stop−1 的随机整数 | 不含 stop |
| `random.randrange(start, stop, step)` | 等差序列中随机取一个 | 不含 stop |
| `random.randint(a, b)` | a 到 b 的随机整数 | **含两端** |
| `random.choice(seq)` | 从序列里随机取一个元素 | 字符串、列表都行 |
| `random.seed(n)` | 设定随机种子 | 让结果可复现 |

```python
import random

print(random.randrange(0, 11, 2))
print(random.randint(1, 6))
fruits = ["apple", "banana", "cherry", "date"]
print(random.choice(fruits))
```

每次运行结果不同。想复现同一串随机数（调试、出题、测试）就固定种子：

```python
import random

random.seed(42)
print([random.randint(1, 6) for _ in range(5)])
```

```
[6, 1, 1, 6, 3]
```

`randint(1, 6)` 与 `randrange(1, 7)` 等价，都给出 1–6；写 `randrange(1, 6)` 就永远掷不出 6——这是最常犯的随机数 off-by-one。

## 五、datetime：日期与时间

### 5.1 date 与 timedelta

课件说「时间在编程里很难」，因为要处理时区、闰年、月末（Part 4 p1）。`datetime` 模块把这些复杂度收进类里，我们只用最简单的几个。

```python
from datetime import date, timedelta

today = date.today()
print(today)
yesterday = date(2023, 10, 29)
print(yesterday)
print(yesterday + timedelta(days=7))
print((date(2024, 1, 5) - date(2023, 12, 20)).days)
```

```
2026-11-20
2023-10-29
2023-11-05
16
```

`date` 表示年月日，`timedelta` 表示一段时长；两者相加得到新日期，两个日期相减得到天数。**不要自己写「加 30 天」的月份运算**——月末、闰年全都会错。

### 5.2 datetime.now() 与两种格式化

带时分秒的时间用 `datetime` 类。`now()` 取当前时刻，`strftime()` 把时间对象变字符串，`strptime()` 把字符串变时间对象（Part 5 p2–p5）。名字只差一个字母，方向相反：**f = format（格式化输出），p = parse（解析输入）**。

```python
from datetime import datetime

now = datetime.now()
print(now.strftime("%Y-%m-%d %H:%M:%S"))
print(now.strftime("%d.%m.%Y"))
print(now.strftime("%B"))

d = datetime.strptime("15:30 31.10.2023", "%H:%M %d.%m.%Y")
print(d)
print(d.strftime("%Y/%m/%d"))
```

```
2026-11-20 02:53:16
20.11.2026
November
2023-10-31 15:30:00
2023/10/31
```

第二个参数是格式字符串，必须与输入字符串**逐字符对应**：`"%H:%M %d.%m.%Y"` 里既有冒号、点号，也有空格，输入少一个空格就抛 `ValueError`。

课件给了一张完整的格式码表（Part 5 p6），常用的这些要记住：

| 格式码 | 含义 | 例子 |
| --- | --- | --- |
| `%Y` | 四位年份 | `2026` |
| `%m` | 两位月份 | `01`–`12` |
| `%d` | 两位日期 | `01`–`31` |
| `%H` / `%M` / `%S` | 24 小时制时 / 分 / 秒 | `15` / `30` / `00` |
| `%I` | 12 小时制小时 | `01`–`12` |
| `%p` | AM / PM | `PM` |
| `%B` / `%b` | 月份全名 / 缩写 | `November` / `Nov` |
| `%A` / `%a` | 星期全名 / 缩写 | `Wednesday` / `Wed` |
| `%j` | 一年中的第几天 | `001`–`366` |
| `%U` / `%W` | 周数（周日起 / 周一起） | `00`–`53` |

> **%m 与 %M 不是一回事**：%m是月份，%M是分钟。大小写写反是日期题最常见的错误，输出会莫名其妙地错位。同理%H（24 小时）与%I（12 小时）、%d（日）与%D（无此码）。

### 5.3 日期运算的边界

课件 L8E5 里有这么一行：`datetime(today.year, today.month, today.day + 1, 9, 0, 0)`。它在大多数日子正确，但若今天是月末（如 11 月 30 日），`day + 1 = 31` 会抛 `ValueError: day is out of range for month`。正确做法是用 `timedelta`：

```python
from datetime import datetime, timedelta

tomorrow = datetime.now() + timedelta(days=1)
print(tomorrow.strftime("%Y-%m-%d"))
```

这类「用手算代替库函数」的写法，是日期题丢分的第二大原因。

## 六、time：秒、暂停与计时

课件列的三个函数（Part 6 p2）各有明确用途：

| 函数 | 返回 | 用途 |
| --- | --- | --- |
| `time.time()` | 自 1970-01-01 UTC 起的秒数（浮点） | 记录时间戳、算耗时 |
| `time.sleep(n)` | 无 | 暂停 n 秒（可以是小数） |
| `time.perf_counter()` | 高精度秒数 | 测量短耗时，比 `time()` 准 |

```python
import time

start = time.perf_counter()
total = 0
for i in range(1000000):
    total = total + i
end = time.perf_counter()
print("sum:", total)
print("elapsed:", round(end - start, 4), "s")
```

```
sum: 499999500000
elapsed: 0.0412 s
```

耗时数字随机器不同，重要的是方法：**开始前后各取一次，相减**。测短间隔要用 `perf_counter()`，`time()` 的分辨率可能只有几十毫秒，测不出来。

## 七、包与 pip

### 7.1 模块与包

模块是一个 `.py` 文件；**包**（package）是一个目录，里面装着一个或多个模块（packages p3）。标准库模块随 Python 装好，第三方包要自己装。

第三方包发布在 PyPI（Python Package Index）上，用 `pip` 安装（packages p4–p5）：

```
pip install numpy
pip uninstall numpy
pip install --upgrade numpy
pip --version
```

`pip` 是 Python 自带的包管理器（名字是「Pip Installs Packages」的递归缩写）。安装完就能 `import numpy`；如果 import 报 `ModuleNotFoundError`，通常是「装到了另一个 Python 环境」——终端里的 `pip` 与 IDLE 用的解释器不是同一个（拓展）。

### 7.2 安装并验证 NumPy

本课用 NumPy 处理矩阵（installing_numpy p2）。安装后验证方式很朴素：在 IDLE 里 `import numpy`，没有报错就成功。

```python
import numpy as np
print(np.__version__)
```

```
2.5.4
```

## 八、NumPy 数组

### 8.1 为什么不用列表

NumPy 数组（array）为数值计算优化：数据存在连续内存块里，访问快、数学运算快，而且支持**整体运算**——不用写循环（using_numpy p2）。代价是数组创建后大小固定，且元素类型必须一致。

### 8.2 创建数组

```python
import numpy as np

a = np.array([1, 2, 3, 4, 5])
print(a)
m = np.array([[1, 2, 3], [4, 5, 6]])
print(m)
print(np.zeros((2, 2)))
print(np.ones((2, 2)))
print(np.eye(3))
```

```
[1 2 3 4 5]
[[1 2 3]
 [4 5 6]]
[[0. 0.]
 [0. 0.]]
[[1. 1.]
 [1. 1.]]
[[1. 0. 0.]
 [0. 1. 0.]
 [0. 0. 1.]]
```

注意打印格式：没有逗号，元素之间用空格。`zeros` / `ones` 默认是浮点，所以带小数点；`dtype=int` 可以指定整型（拓展）。`np.empty` 不初始化，里面是内存里的残留值，不要指望它是 0。

### 8.3 三个属性

```python
import numpy as np

m = np.zeros((2, 4))
print(m.shape)
print(m.size)
print(m.dtype)
```

```
(2, 4)
8
float64
```

`shape` 是「行数, 列数」的元组；`size` 是元素总数（行×列）；`dtype` 是元素类型。三者常被拿来检查数组是不是建对了。

### 8.4 索引与切片

NumPy 用**一个方括号里的逗号**同时给行列下标，这与普通列表的 `M[1][2]` 不同：

```python
import numpy as np

m = np.array([[1, 2, 3], [4, 5, 6]])
print(m[1, 2])
print(m[0, :])
print(m[:, 1])
```

```
6
[1 2 3]
[2 5]
```

`m[0, :]` 是第 0 行全部列，`m[:, 1]` 是所有行的第 1 列。`:` 表示「这一维全要」。若写成 `m[1][2]` 也能得到 6，但每多一层索引就会多产生一个中间数组，效率更低。

### 8.5 矩阵运算

同样形状的数组可以直接相加，逐元素相加：

```python
import numpy as np

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(a + b)
print(a * b)
```

```
[[ 6  8]
 [10 12]]
[[ 5 12]
 [21 32]]
```

`+` 与 `*` 都是**逐元素**运算，`a * b` 不是矩阵乘法！矩阵乘法要用 `np.dot(a, b)` 或 `@` 运算符（using_numpy p9–p11），前提是「左矩阵的列数 = 右矩阵的行数」：

```python
import numpy as np

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
print(np.dot(a, b))
print(a @ b)
```

```
[[19 22]
 [43 50]]
[[19 22]
 [43 50]]
```

手算验证第一个元素：1×5 + 2×7 = 19；第二行第一列：3×5 + 4×7 = 43。这个「行乘列再求和」的定义要能默写。

### 8.6 逆矩阵

只有方阵才可能有逆矩阵，且行列式不为零。用 `np.linalg.inv()` 求逆（using_numpy p12–p14）：

```python
import numpy as np

m = np.array([[2, 3], [1, 4]])
inv = np.linalg.inv(m)
print(inv)
print(m @ inv)
```

```
[[ 0.8 -0.6]
 [-0.2  0.4]]
[[ 1.00000000e+00 -1.11022302e-16]
 [ 0.00000000e+00  1.00000000e+00]]
```

乘积本该是单位矩阵，但出现了 `-1.11e-16` 这样的「近乎 0」。这是浮点误差，不是错误：计算机算 `0.8 * 3 + (-0.6) * 4` 时无法精确表示 0。判断「是否为单位矩阵」要允许误差，写 `np.allclose(m @ inv, np.eye(2))`（拓展）。

### 九、常见错误与调试

> **忘记 import 或名字打错**：NameError: name 'math' is not defined是没 import；ModuleNotFoundError: No module named 'datetimes'是模块名拼错（正确是datetime）。

> **from ... import 覆盖了自己的变量**：from math import pi之后又写pi = 3，模块里的值就被盖掉了。要么用import math加前缀，要么给自己的变量换名字。

> **strptime 格式不匹配**：ValueError: time data '2024/10/27' does not match format '%Y-%m-%d'：格式串必须与输入逐字符对应，分隔符也要一致。

> **randint 与 randrange 的边界**：randint(1, 6)含 6，randrange(1, 6)不含。掷骰子写错就永远没有 6。

> **先查 help 再猜**：help("math")、help("random")会列出全部函数与说明。比在网上搜过时的教程快得多，也不会看错版本。

### 过程精讲：导入、执行入口与环境一致性

导入模块时会执行模块顶层代码，随后通常从sys.modules缓存复用。把交互input放在顶层会让测试或其他程序导入时也等待输入。将入口放在main函数和__name__守卫内；包安装必须对应运行程序的同一解释器。

```python
def square(x):
    return x * x

def main():
    print(square(4))

if __name__ == "__main__":
    main()
```

保存为helpers.py并运行时输出16，import helpers时不输出。不要把文件命名为json.py、random.py等标准库名称，否则本地文件可能遮蔽真正的库。

> **自测方式**：先遮住输出，按语句写下状态变化，再运行验证；出现差异时先检查类型、边界与副作用。

### 典型例题与解析

<div class="worked-example" markdown="1">
<div class="example-label">例 1 用 math 计算：1000 元本金、年利率 5%、连续复利 3 年后的本息和（保留 2 位小数）。</div>

连续复利公式是 `A = P × e^(rt)`，用 `math.exp` 算 e 的幂。

```python
import math

principal = 1000
rate = 0.05
years = 3

amount = principal * math.exp(rate * years)
print("amount:", round(amount, 2))
print("interest:", round(amount - principal, 2))
```

输出：

```
amount: 1161.83
interest: 161.83
```

解释：`rate * years = 0.15`，`e⁰.15 ≈ 1.161834`，乘 1000 得 1161.83。若按单利算只有 1150——复利的差别就在这个 `exp` 上。也可以用 `math.e ** 0.15`，结果相同。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 2 模拟掷骰子 1000 次，统计每个点数出现的次数，并与理论值比较。</div>

用 `random.randint(1, 6)`（含两端）；计数用第 8 讲的「列表 + 下标」或字典，这里先用列表。

```python
import random

random.seed(7)
counts = [0, 0, 0, 0, 0, 0, 0]

for _ in range(1000):
    roll = random.randint(1, 6)
    counts[roll] = counts[roll] + 1

for face in range(1, 7):
    print("face", face, ":", counts[face], "times")
```

输出（种子固定，结果可复现）：

```
face 1 : 178 times
face 2 : 170 times
face 3 : 163 times
face 4 : 173 times
face 5 : 160 times
face 6 : 156 times
```

解释：`counts` 开了 7 个格子（下标 0 空着不用），这样 `counts[roll]` 可以直接用点数当下标，比 `counts[roll - 1]` 少一处容易出错的减法。1000 次里每面约 167 次，实际值围绕它波动——这就是随机。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 3 计算两个日期相差多少天，并输出 30 天后的日期。</div>

日期相减得 `timedelta`，取 `.days` 得整数；加 `timedelta` 得新日期。

```python
from datetime import date, timedelta

start = date(2023, 12, 20)
end = date(2024, 1, 5)

diff = end - start
print("days between:", diff.days)

later = start + timedelta(days=30)
print("30 days later:", later)
```

输出：

```
days between: 16
30 days later: 2024-01-19
```

解释：跨年不影响计算，`date` 内部处理了月份长度；`2023-12-20` 加 30 天跨过 12 月 31 天，落在 1 月 19 日。若手工写「月份加一、日子加 30」，就会算错。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 4 用 NumPy 做矩阵乘法与求逆，并验证逆矩阵乘原矩阵等于单位矩阵。</div>

乘法用 `@`；验证用 `np.allclose`，避免浮点误差误判。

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

输出：

```
[[19 22]
 [43 50]]
[[ 0.8 -0.6]
 [-0.2  0.4]]
True
```

解释：`a @ b` 得 `[[19,22],[43,50]]`，与手算一致；`inv` 是 `[[0.8,-0.6],[-0.2,0.4]]`；`m @ inv` 名义上是单位矩阵，但含 `1e-16` 级误差，所以用 `allclose`（允许小误差）而不是 `==`。

</div>

### 操作清单

### 用模块之前

1. 确定要用的模块名（math / random / datetime / time / numpy）
2. 选一种 import 写法：`import x` 优先，名字太长再起别名
3. 查一下函数签名：`help("模块名")`
4. 确认返回类型：int 还是 float、字符串还是对象
5. 涉及日期就一律用 `timedelta`，不手算月份

### 调试时的检查

- `NameError` 先看是否漏了 import
- `ModuleNotFoundError` 先看模块名拼写与是否安装
- `ValueError`（日期）先对齐格式串与输入串
- 随机结果每次不同是正常的，要复现就 `seed`
- NumPy 数组用 `shape` 与 `dtype` 确认建对了
