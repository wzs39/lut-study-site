---
id: 30352/ch11-tuples-sets-packages-numpy
course_id: '30352'
slug: ch11-tuples-sets-packages-numpy
chapter: 第 11 章 元组、集合、包与 NumPy
order: 13
archetype: stem
quality: migrated
title: 第 11 讲（续）· 元组、集合、包管理与 NumPy
subtitle: Tuples, Sets, Type Conversions, Packages and NumPy
tldr: Chapter 11 是课程最后一周：把前面用过的容器补齐为「元组 / 集合 / 列表」三件套，再跨出标准库，用 pip 安装 NumPy 处理矩阵
prerequisites:
- 已掌握「编程基础」前面章节核心内容
outcomes:
- 创建元组、索引与解包，说明为什么元组不可变
- 用元组从函数返回多个值，并解释与返回列表的差别
- 创建集合、去重、做交并差，说明元素为什么必须可哈希
- 在 list / tuple / set 之间转换，并预判转换后的顺序与去重
- 区分模块、包、PyPI 与 pip 的角色
exam_points:
- tier: must
  title: 元组与列表的三点区别（可变性、括号、可否作键） 元组解包返回多值 集合去重与交并差运算 三
  detail: 元组与列表的三点区别（可变性、括号、可否作键） 元组解包返回多值 集合去重与交并差运算 三种容器互转后的顺序与去重行为 模块/包/PyPI/pip 的概念区分 NumPy 数组创建、shape、axis 统计
- tier: warn
  title: 空集合写成 {}（那是字典） 用 list(set(l)) 后依赖顺序 把元组当可变对象去
  detail: 空集合写成 {}（那是字典） 用 list(set(l)) 后依赖顺序 把元组当可变对象去赋值 矩阵乘用 * 而不是 @ reshape 以为原地修改
- tier: warn
  title: 进阶
  detail: 能解释「集合查找为什么是 O(1)」「NumPy 为什么比嵌套列表快」，把哈希表与连续内存两件事讲清楚，是本章的加分点。
practice:
- id: q1
  prompt: 练 1 · 元组判型 — 下面四行各自发生什么？`t=(3)`、`t=(3,)`、`t=(3,5); t[0]=9`、`a,b=(1,2,3)`（最后一行会不会报错？怎么改成合法？）
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: ① `(3)` 是整数 3（括号被当运算符）；② `(3,)` 才是单元素元组；③ TypeError——不可变，不能赋值；④ 报 ValueError，因为左边 2 个名字右边 3 个值；改成 `a,b,_=(1,2,3)` 或 `a,*rest=(1,2,3)`。
- id: q2
  prompt: 练 2 · 多返回值 — 写一个函数 `stats(xs)` 同时返回列表的最小值、最大值与平均值，并在调用处用解包接住。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: "```python\ndef stats(xs):\n    return min(xs), max(xs), sum(xs)/len(xs)\n\nlo, hi, avg = stats([2, 8, 3])\nprint(lo, hi, avg)  # 2 8 4.333...\n```\n\n原理：return 后面的逗号创建元组；左边三个名字做解包——课件 p7 的标准用法。"
- id: q3
  prompt: 1. 写出把 `[1, 2, 2, 3]` 变成 `(1, 2, 2, 3)` 与 `{1, 2, 3}` 的代码。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: '`tuple(l)` 保序保重复；`set(l)` 去重且无序。'
- id: q4
  prompt: 2. 为什么 `{[1,2]}` 会报错？怎么改？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 列表不可哈希，不能放进集合；改成元组 `{(1,2)}`。
- id: q5
  prompt: 3. 解释 `pip`、`PyPI`、`package` 三者的关系。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: PyPI 是索引站，pip 是从 PyPI 下载安装的工具，package 是被安装的包（如 numpy）。
- id: q6
  prompt: 4. 用 NumPy 创建 3×3 全零矩阵并把中心设为 1。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: '`m = np.zeros((3,3)); m[1,1] = 1`，下标从 0 开始。'
- id: q7
  prompt: 补充训练 1 · 列表[1,2]+[3,4]与两个NumPy数组相加各得到什么？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 列表得到[1,2,3,4]；同形数组得到[4,6]。操作符含义依类型而变。
- id: q8
  prompt: 补充训练 2 · 为什么修改a[:2]可能改变a？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 数组基础切片通常是视图；用a[:2].copy()后再修改才能保持独立。
- id: q9
  prompt: 补充训练 3 · 形状(2,3)与(2,)可以直接相加吗？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 通常不行：从尾维比较3与2不兼容。若要按行加两个值，应把后者reshape为(2,1)。
glossary:
- en: tuple
  zh: 元组
  note: point = (3, 5)
- en: immutable
  zh: 不可变
  note: t[0] = 1 会报错
- en: unpacking
  zh: 解包
  note: low, high = min_max(x)
- en: set
  zh: 集合
  note: a = {1, 2, 3}
- en: hashable
  zh: 可哈希
  note: 元组可哈希，列表不可
- en: duplicate
  zh: 重复元素
  note: 集合自动去重
- en: union / intersection
  zh: 并集 / 交集
  note: a | b, a & b
- en: type conversion
  zh: 类型转换
  note: list()、tuple()、set()
- en: package
  zh: 包
  note: numpy 是包，math 是模块
- en: PyPI
  zh: Python 包索引
  note: pypi.org
- en: pip
  zh: 包安装工具
  note: pip install numpy
- en: ndarray
  zh: NumPy 数组
  note: np.array([1,2,3])
- en: shape
  zh: 形状
  note: (2, 3) 表示 2 行 3 列
- en: broadcasting
  zh: 广播
  note: 不同形状按规则扩展
sources:
- file: tuples.pdf
  pages: p1–p7
  note: 11.1 元组定义、不可变、创建、场景、对比、方法、返回多值
- file: sets.pdf
  pages: p1–p4
  note: 11.2 集合创建、去重、无序、哈希表、交并差
- file: type_conversions.pdf
  pages: p1–p4
  note: 11.3 三种容器互转
- file: packages.pdf
  pages: p1–p4
  note: 11.4 模块、包、PyPI、pip
- file: installing_numpy.pdf
  pages: p1–p4
  note: 11.5 安装步骤与验证
- file: using_numpy.pdf
  pages: p1–p6
  note: 11.6 ndarray、创建、shape、运算与统计
- file: tuple.py
  pages: 代码示例
  note: 11.1 返回多值的完整例子
---

### 11.1 元组：不可变的有序集合（tuples.pdf）

元组（tuple）把一组元素按固定顺序放在一起，用圆括号和逗号创建。与列表唯一的本质差别是**不可变**：创建后不能增删改元素。

```python
point = (3, 5)
rgb = (255, 128, 0)
single = (42,)      # 一个元素也要留逗号
empty = ()
print(point[0], point[-1])   # 3 5
print(len(rgb))              # 3
```

正因为不可变，元组可以放进集合、可以当字典的键；列表不行。元组适合存「不该被改动」的数据：坐标、RGB 颜色、函数返回的多值。

| 对比项 | tuple | list |
| --- | --- | --- |
| 可变性 | 不可变 | 可变（append/remove/赋值） |
| 括号 | () | [] |
| 能否作集合元素/字典键 | 可以（可哈希） | 不可以 |
| 遍历与访问速度 | 通常更快、更省内存 | 因可变性略有开销 |
| 内置方法 | 只有 count()、index() | 大量方法 |

元组只有两个方法：`count(x)` 数出现次数，`index(x)` 返回第一次出现的下标。

```python
t = (1, 2, 2, 3)
print(t.count(2))   # 2
print(t.index(3))   # 3
```

返回多个值：Python 函数表面只能返回一个对象，用元组就能「打包」多个值，调用处再解包。

```python
def min_max(nums):
    return min(nums), max(nums)

low, high = min_max([3, 1, 7])
print(low, high)   # 1 7
```

### 11.2 集合：无序、去重、可哈希（sets.pdf）

集合（set）对应数学集合：用花括号写元素，或用 `set()` 从列表/元组构造。三个特征：**元素不重复**、**没有顺序与下标**、**本身可变但元素必须不可变**。

```python
a = {1, 2, 2, 3}
print(a)              # {1, 2, 3}
b = set([3, 3, 4])
print(b)              # {3, 4}
print(2 in a)         # True
```

集合用哈希表实现：加入元素时先算哈希值，因此元素必须可哈希（整数、字符串、元组可以；列表、字典不行）。这也是集合查找为 O(1) 的原因。

| 运算 | 写法 | 结果示例 |
| --- | --- | --- |
| 并集 | a ｜ b 或 a.union(b) | {1,2,3} ｜ {3,4} = {1,2,3,4} |
| 交集 | a & b 或 a.intersection(b) | {1,2,3} & {3,4} = {3} |
| 差集 | a - b 或 a.difference(b) | {1,2,3} - {3,4} = {1,2} |
| 对称差 | a ^ b | {1,2,3} ^ {3,4} = {1,2,4} |

> **易错**：{}是空字典不是空集合；空集合必须写set()。另外集合没有下标，s[0]会报 TypeError。

### 11.3 三种容器互转（type_conversions.pdf）

| 目标 | 函数 | 顺序 | 重复元素 |
| --- | --- | --- | --- |
| list | list(t) | 保持原顺序（set 转 list 顺序不定） | 保留 |
| tuple | tuple(l) | 保持原顺序 | 保留 |
| set | set(l) | 无顺序 | 自动去重 |

```python
l = [3, 1, 3, 2]
print(list(set(l)))    # 顺序不定，长度 3
print(tuple(l))        # (3, 1, 3, 2)
print(set(tuple(l)))   # {1, 2, 3}
```

用集合去重的经典写法是 `list(set(l))`，但要注意结果顺序不可依赖；需要「去重且保序」时，用循环 + 已见集合自己实现。

### 11.4 模块、包与 PyPI（packages.pdf）

| 概念 | 定义 | 例子 |
| --- | --- | --- |
| module 模块 | 一个 .py 文件，含函数/类/变量 | math、random、自己写的 tools.py |
| package 包 | 一个目录，含一个或多个模块 | numpy、pandas |
| standard library 标准库 | 随 Python 预装 | math、random、datetime |
| PyPI | 第三方包的索引站 | pypi.org |
| pip | 安装包的工具 | pip install numpy |

导入方式：`import math`、`from math import sqrt`、`import numpy as np`。包要先安装才能 import，标准库不需要。

### 11.5 安装 NumPy（installing_numpy.pdf）

1. 打开终端（Terminal / PowerShell / cmd）
2. 确认 pip：`pip --version`
3. 升级 pip：`pip install --upgrade pip`
4. 安装：`pip install numpy`
5. 验证：`python -c "import numpy; print(numpy.__version__)"`

> **国内网络**：下载慢时可换镜像源：pip install numpy -i https://pypi.tuna.tsinghua.edu.cn/simple；装错版本用pip install numpy==1.26.4固定版本。

### 11.6 使用 NumPy（using_numpy.pdf）

NumPy 的核心是 `ndarray`：同类型元素、连续内存、固定形状。它支持逐元素运算、广播、矩阵乘法与统计函数，比嵌套列表快一个数量级。

```python
import numpy as np

a = np.array([1, 2, 3, 4, 5])          # 一维
m = np.array([[1, 2, 3], [4, 5, 6]])   # 二维
print(m.shape)        # (2, 3)
print(m[1, 2])        # 6
print(a * 2)          # [2 4 6 8 10]
print(m.sum(axis=0))  # 每列之和 [5 7 9]
print(np.zeros((3, 3)))
print(np.ones((2, 4)))
```

| 操作 | 写法 | 说明 |
| --- | --- | --- |
| 创建 | np.array(list) | 从列表/嵌套列表构造 |
| 全零/全一 | np.zeros(shape) / np.ones(shape) | 参数是元组 |
| 形状 | arr.shape | 返回 (行, 列) |
| 变形 | arr.reshape(3, 2) | 元素总数必须一致 |
| 矩阵乘 | a @ b 或 np.dot(a, b) | 不是逐元素乘 |
| 统计 | arr.sum(axis=0/1) | 按列/按行求和 |

> **易错**：a * b是逐元素乘，矩阵乘要用a @ b；reshape不改变原数组，返回新数组。

### 11.9 补全：元组与 NumPy 的原版课件知识点（Chapter 11 slides 落地）

**元组（tuple）四要点**（tuples.pdf）：① 不可变（immutable）——创建后不能增删改元素；② 有序——按下标访问；③ 可混装——整数、字符串、甚至其他元组/列表/字典都能放；④ 语法：`point = (3, 5)`、`color = (255, 128, 0)`，访问 `point[0]`。

| English | 中文 | 说明 / 例句 |
| --- | --- | --- |
| immutability | 不可变性 | 不能 add/remove/modify；这是元组与列表的根本区别 |
| return multiple values | 返回多个值 | 函数默认只能返回一个值；用元组实现多返回值：def min_max(xs): return min(xs), max(xs) |
| packing / unpacking | 打包 / 解包 | a, b = 1, 2 与 x, y = point；星号解包 *rest 收集剩余元素 |
| tuple vs list | 元组 vs 列表 | () vs []；元组更快更省内存（不可变开销小）；列表可变适合增删改 |
| count() / index() | 仅有的两个方法 | t.count(x) 计出现次数；t.index(x) 求第一个下标 |
| fixed collection | 固定集合场景 | 坐标 (x, y)、RGB 颜色三元组、星期几等「不该被改」的数据 |

**NumPy 三页课件的要点链**（installing_numpy.pdf → using_numpy.pdf）：

1. 安装：NumPy 不在标准库里，用 pip 安装（课程提供 installing_numpy.pdf 指引），导入约定为 import numpy as np
2. 创建：np.array([1,2,3,4,5]) 一维；np.array([[1,2,3],[4,5,6]]) 二维；np.zeros((3,3)) / np.ones((2,4)) 按形状造
3. 特性：连续内存块存储 → 元素访问与数学运算更快；尺寸创建时固定，形状可用 reshape 改
4. 能力：线性代数、统计运算、傅里叶变换等科学计算函数库
5. 对比：列表逐元素运算要写循环，NumPy 直接 `a * 2`、`a + b` 整组算（向量化）

> **易错**：① 元组只有一个元素时要写(3,)（带逗号），(3)只是整数 3；② np.array 里混入不同长度的嵌套列表在 NumPy 1.24+ 会直接抛出 ValueError（除非显式指定 dtype=object 才创建一维对象数组）；③ 元组「不可变」指顶层元素不可重新赋值，嵌在里面的列表内容仍可改。

### 过程精讲：数组形状、向量运算与复制

NumPy数组与Python列表的运算规则不同：列表+是拼接，数组+通常逐元素运算。先检查shape、dtype，再判断广播是否符合预期。切片常返回共享底层数据的视图，修改视图可能改变原数组；需要独立数据时显式copy。

```python
import numpy as np
a = np.array([[1, 2], [3, 4]])
column = a[:, 0]
column[0] = 9
print(a.tolist())
print((a + np.array([10, 20])).tolist())
```

输出[[9,2],[3,4]]与[[19,22],[13,24]]。一维[10,20]按每行广播；a[:,0]选出首列并共享数据。不要把这种写法误认为逐行两次循环的副本。

> **自测方式**：先遮住输出，按语句写下状态变化，再运行验证；出现差异时先检查类型、边界与副作用。

## 例题 1：去重并保序

<div class="worked-example" markdown="1">
<div class="example-label">把 [3, 1, 3, 2, 1] 去重且保持首次出现顺序。</div>

直接用 `list(set(l))` 会丢顺序。正确做法是用一个已见集合：

```python
seen = set()
out = []
for x in l:
    if x not in seen:
        seen.add(x)
        out.append(x)
```

</div>

## 例题 2：元组做字典键

<div class="worked-example" markdown="1">
<div class="example-label">统计网格中每个坐标出现的次数，坐标用 (row, col) 表示。</div>

元组可哈希，能直接做键：`counts[(r, c)] = counts.get((r, c), 0) + 1`。若用列表 `[r, c]` 会抛 TypeError: unhashable type。

</div>

## 例题 3：NumPy 求列平均

<div class="worked-example" markdown="1">
<div class="example-label">给定 3×2 矩阵，求每列平均值。</div>

`m.mean(axis=0)` 返回长度 2 的数组；`axis=0` 表示沿行方向压缩，即按列统计。若写成 `axis=1` 得到每行平均。

</div>

## 方法清单

1. 先问数据会不会变：会变用 list，不会变用 tuple
2. 需要去重或集合运算时再转 set，别过早转换
3. 要保序去重就用「已见集合 + 输出列表」
4. 用元组做复合键前确认元素都可哈希
5. 第三方包先 pip install，再 import，最后验证版本
6. NumPy 统计先确认 axis：0 按列，1 按行
