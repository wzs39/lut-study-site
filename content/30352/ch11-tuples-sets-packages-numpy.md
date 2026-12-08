---
id: 30352/ch11-tuples-sets-packages-numpy
course_id: "30352"
slug: ch11-tuples-sets-packages-numpy
chapter: 第 11 章 元组、集合、包与 NumPy
order: 13
archetype: stem
quality: handcrafted
title: 第 11 讲（续）· 元组、集合、包管理与 NumPy
subtitle: Tuples, Sets, Type Conversions, Packages and NumPy
tldr: 掌握不可变元组、哈希集合运算、三容器互转语义及 pip 与 NumPy 向量化基础。
prerequisites:
  - 列表索引、切片与可变性内存语义（Chapter 6）
  - 标准库模块导入、pip 工具与矩阵基本概念（Chapter 8）
outcomes:
  - 创建元组、执行索引与解包，运用元组从函数返回多个值并阐明不可变性与可哈希性
  - 创建集合、理解哈希表 O(1) 查找机理，并正确计算并集、交集、差集与对称差
  - 掌握 list() / tuple() / set() 三容器互转时的元素顺序与去重变化规律
  - 清晰区分模块、包、PyPI 与 pip 的职责，独立完成第三方包的安装与环境排查
  - 使用 NumPy 创建数组、检查 shape/dtype、区分视图切片与副本复制，并完成轴向统计与广播
exam_points:
  - tier: must
    title: 元组（tuple）与列表（list）的核心差异及多返回值解包
    detail: 元组使用圆括号 () 创建且创建后顶层不可增删改（不可变），因而支持哈希并可作为字典键或集合元素；函数 return a, b 实质上返回一个元组并在调用处解包。
  - tier: must
    title: 集合（set）的三大特性与四种集合运算
    detail: 集合元素唯一（自动去重）、无序（不支持 s[0] 下标访问）且元素本身必须可哈希；支持并集 a | b、交集 a & b、差集 a - b 与对称差 a ^ b。
  - tier: must
    title: list / tuple / set 三容器互转的顺序与去重语义
    detail: tuple(L) 与 list(t) 均严格保留原有顺序与重复项；set(L) 会自动去重但打乱顺序，因此 list(set(L)) 的输出顺序不可依赖，保序去重必须使用“已见集合 + 结果列表”。
  - tier: must
    title: NumPy ndarray 向量化运算、shape、axis 与矩阵乘法
    detail: ndarray 要求元素同质且存储于连续内存，支持 + / * 逐元素向量化；arr.shape 返回 (行, 列)，sum/mean 中 axis=0 按列纵向压缩、axis=1 按行横向压缩，矩阵乘法须用 @ 或 np.dot。
  - tier: warn
    title: 单元素元组漏逗号 (3)、空集合误写 {} 与深层可变引用
    detail: (3) 是整数 3，单元素元组必须写成 (3,)；{} 是空字典而非空集合 set()；元组“不可变”仅指顶层引用不变，若元组内嵌列表 t = ([1, 2], 3)，该列表内容仍可被修改。
  - tier: warn
    title: NumPy 切片视图原地共享数据与广播维度对齐陷阱
    detail: 数组基础切片（如 a[:, 0]）通常返回共享底层内存的视图，修改视图会同步改变原数组，独立修改需显式 .copy()；形状 (2, 3) 与 (2,) 直接相加不兼容，须 reshape 为 (2, 1) 才能按行广播。
practice:
  - id: q1
    prompt: 分析下面四段代码各自的结果或报错原因，并写出使第四段合法的两种修改方式：① `t = (3)`；② `t = (3,)`；③ `t = (3, 5); t[0] = 9`；④ `a, b = (1, 2, 3)`。
    hint: 检查括号在缺少逗号时的运算分组作用、元组不可变约束，以及解包时左右两侧数量匹配或星号通配符。
    answer: |
      ① `(3)` 缺少逗号，括号仅起数学分组作用，结果是整数 `3`；② `(3,)` 才是真正的单元素元组；③ 对元组下标赋值抛出 `TypeError: 'tuple' object does not support item assignment`；④ 左右元素个数不匹配（2 对 3）抛出 `ValueError`，可改为 `a, b, _ = (1, 2, 3)` 或使用星号解包 `a, *rest = (1, 2, 3)`。
  - id: q2
    prompt: 编写函数 `stats(xs)` 同时返回非空数字列表的最小值、最大值与算术平均值，并在调用处用解包接收结果，说明函数内部实际上返回了什么类型。
    hint: 在 return 语句中用逗号分隔三个表达式，调用端用三个变量按对应顺序接住。
    answer: |
      ```python
      def stats(xs):
          return min(xs), max(xs), sum(xs) / len(xs)

      lo, hi, avg = stats([2, 8, 3])
      print(lo, hi, round(avg, 2))   # 2 8 4.33
      ```

      Python 函数本质上只能返回一个对象；`return a, b, c` 借助逗号自动将其打包为一个三元素**元组**，调用处的 `lo, hi, avg = ...` 再把该元组逐位解包绑定到三个局部变量。
  - id: q3
    prompt: 写出把列表 `[1, 2, 2, 3]` 分别转换成 `(1, 2, 2, 3)` 与 `{1, 2, 3}` 的代码；再解释为什么集合 `{[1, 2]}` 会报错以及如何修改。
    hint: 调用内建类型构造器 tuple() 与 set()，结合哈希表机制判断列表与元组的可哈希性差异。
    answer: |
      `tuple([1, 2, 2, 3])` 保留原顺序和重复项得到 `(1, 2, 2, 3)`；`set([1, 2, 2, 3])` 去除重复元素得到 `{1, 2, 3}`（顺序不保证）。`{[1, 2]}` 会立即抛出 `TypeError: unhashable type: 'list'`，因为列表可变无法计算固定哈希值；把内层列表改为不可变元组 `{(1, 2)}` 即可合法存入集合。
  - id: q4
    prompt: 分别用一句话界定 `package`、`PyPI` 与 `pip` 三者的关系，并说明在国内下载较慢或需要指定 `numpy==1.26.4` 时如何操作。
    hint: 区分“被下载的软件目录”“云端索引仓库”与“本地命令行工具”，回忆 pip 的镜像源参数 -i。
    answer: |
      **PyPI**（pypi.org）是托管开源第三方包的云端公共仓库，**package（包）**是包含模块的目录成品（如 `numpy`），而 **pip** 是从 PyPI 下载并把包安装到本地 Python 环境的命令行工具。下载缓慢时可通过 `-i https://pypi.tuna.tsinghua.edu.cn/simple` 指定镜像源，锁定版本可写 `python -m pip install numpy==1.26.4`。
  - id: q5
    prompt: 对比 `[1, 2] + [3, 4]`（Python 列表）与两个同形 NumPy 一维数组 `np.array([1, 2]) + np.array([3, 4])` 的运行结果；再写出创建 3×3 全零矩阵并把正中心元素设为 `1` 的代码。
    hint: 列表的 + 是序列拼接，而 ndarray 的 + 是向量化逐元素相加；注意 3×3 矩阵中心下标为 (1, 1)。
    answer: 列表相加执行拼接，结果为 `[1, 2, 3, 4]`；两个 NumPy 数组相加执行逐元素求和，结果为 `array([4, 6])`。创建 3×3 全零矩阵并置中为 1：`m = np.zeros((3, 3)); m[1, 1] = 1`（数组下标从 `0` 开始，正中位于第 1 行第 1 列）。
  - id: q6
    prompt: 为什么修改二维数组切片 `col = a[:, 0]; col[0] = 9` 会把原数组 `a` 也改掉？另外形状 `(2, 3)` 与 `(2,)` 能否直接相加，若想给每行分别加上两个标量偏移应如何变形？
    hint: 区分基础切片返回的内存视图（View）与 .copy() 副本，按照 NumPy 广播从最右（尾）维对齐的规则检查维度。
    answer: NumPy 基础切片默认返回与原数组共享底层连续内存的**视图（View）**以节省拷贝开销，因此修改 `col[0]` 会直接写入原数组；需要隔离数据时必须写 `col = a[:, 0].copy()`。形状 `(2, 3)` 与 `(2,)` 从尾维向右对齐比较 `3` 与 `2` 不相等且都不为 `1`，直接相加会抛 `ValueError`；若要按行各加一个偏置值，应把一维数组 `reshape((2, 1))`，使尾维 `1` 自动广播到 `3`。
glossary:
  - en: tuple
    zh: 元组
    note: 使用圆括号和逗号创建的不可变有序序列，适合存放坐标、RGB 或函数多返回值
  - en: immutability
    zh: 不可变性
    note: 对象创建后其顶层元素绑定不可增删或重新赋值（但若内嵌列表，内部列表仍可改）
  - en: unpacking
    zh: 解包
    note: 将元组或序列的元素按位置一次性赋给多个变量（支持 *rest 收集剩余项）
  - en: set
    zh: 集合
    note: 基于哈希表实现的无序、自动去重容器，成员检测平均复杂度 O(1)
  - en: hashable
    zh: 可哈希
    note: 生命周期内哈希值固定不变的对象（如 int、str、仅含不可变成员的 tuple），可作字典键或集合元素
  - en: union / intersection
    zh: 并集 / 交集
    note: a | b 包含任一集合的元素；a & b 仅保留两集合共有元素
  - en: difference / symmetric difference
    zh: 差集 / 对称差
    note: a - b 保留仅在 a 不在 b 的元素；a ^ b 保留只出现于恰好一个集合中的元素
  - en: package / PyPI / pip
    zh: 包 / 包索引 / 安装工具
    note: 包是含多个模块的目录，PyPI 是公共仓库，pip 是安装与升级包的 CLI 工具
  - en: ndarray
    zh: NumPy 多维数组
    note: 同类型、定长且连续内存排布的科学计算数组对象
  - en: view vs copy
    zh: 视图与副本
    note: 数组切片默认返回共享内存的视图（修改联动），调用 .copy() 才产生独立副本
  - en: broadcasting
    zh: 广播机制
    note: 从尾维向前对齐维度，将长度为 1 或缺失的维度自动扩展匹配以完成逐元素运算
  - en: axis
    zh: 统计轴向
    note: 二维矩阵中 axis=0 沿行方向纵向压缩（按列统计），axis=1 沿列方向横向压缩（按行统计）
sources:
  - file: tuples.pdf
    pages: "p1–p7"
    note: 元组定义、不可变特征、单元素逗号语法、与列表对比、count/index 及多返回值打包
  - file: sets.pdf
    pages: "p1–p4"
    note: 集合创建、自动去重、无序、哈希表 O(1) 原理与交并差运算
  - file: type_conversions.pdf
    pages: "p1–p4"
    note: list()、tuple() 与 set() 三类容器互转行为及顺序变化规律
  - file: packages.pdf
    pages: "p1–p4"
    note: 模块与包层次区别、PyPI 公共仓库及 pip 常用管理命令
  - file: installing_numpy.pdf & using_numpy.pdf
    pages: "p1–p6"
    note: NumPy 安装验证、ndarray 连续内存优势、shape/dtype/reshape 与轴向统计
  - file: tuple.py
    pages: "全文"
    note: 函数通过元组打包返回多值并在调用端解包的完整示范代码
---

前面已经掌握了可变的列表（`list`）以及标准库模块的导入方式。第 11 章收束容器体系与科学计算生态：一方面补齐“列表 / 元组 / 集合”容器三件套，理清可变性与哈希表差异；另一方面跨出标准库，借助 `pip` 从 PyPI 引入工业级数值计算包 **NumPy**，理解连续内存 `ndarray` 在视图、广播与矩阵统计上的高效语义。

---

## 1. 元组（`tuple`）：不可变序列与多值解包

**元组（Tuple）**是把一组数据按固定顺序排列的容器，用圆括号和逗号构建。与列表最本质的区别在于**不可变性（Immutability）**：元组一旦创建，就不能向其中追加、删除或替换顶层元素。

```python
point = (3, 5)
rgb = (255, 128, 0)
single = (42,)              # 单元素元组必须保留逗号！若写 (42) 只是整数 42
empty = ()
print(point[0], point[-1])  # 3 5
```

| 对比维度 | `tuple`（元组） | `list`（列表） |
| :--- | :--- | :--- |
| 字面量语法 | `(a, b)`、单元素 `(a,)` | `[a, b]`、单元素 `[a]` |
| 可变性 | 不可变（禁止赋值、增删） | 可变（支持 `append`、`remove`、元素赋值） |
| 能否作字典键或集合元素 | **可以**（当成员皆可哈希时） | **不可以**（抛 `TypeError: unhashable type`） |
| 内存与遍历开销 | 结构紧凑、分配与读取更快 | 需预留扩容空间，略占额外开销 |
| 内置方法 | 仅 `count(x)` 与 `index(x)` | 丰富修改方法（`sort`、`extend` 等） |

### 1.1 函数返回多值与解包（Packing / Unpacking）

Python 函数语法上每次只能返回一个对象；当 `return` 后方用逗号列出多个表达式时，解释器会自动将其**打包（Pack）**成一个元组，调用侧再按位置一次性**解包（Unpack）**到多个变量：

```python
def min_max(nums):
    return min(nums), max(nums)

low, high = min_max([3, 1, 7])
print(low, high)   # 1 7
```

<details class="deep-dive" markdown="1">
<summary>深水推导：元组“浅层不可变”边界与星号解包 *rest</summary>

1. **不可变是指顶层槽位引用不变**：若一个元组内嵌了可变列表，例如 `t = ([1, 2], 3)`，试图写 `t[0] = [9]` 会触发 `TypeError`，但执行 `t[0].append(99)` **完全合法**，因为第 0 号槽位指向的依然是同一个列表对象。也正因如此，只有内部所有成员都不可变的元组（如 `(1, "a")`）才真正可哈希，能放入集合或充当字典键；含列表的元组 `([1, 2], 3)` 依然不可哈希。
2. **数量不匹配的星号解包**：普通解包要求左右变量数目严格一致，否则抛 `ValueError`；利用星号前缀（如 `head, *middle, tail = (10, 20, 30, 40)`）可把多余项自动收集为列表 `[20, 30]`。

</details>

---

## 2. 集合（`set`）与三容器互转规则

**集合（Set）**对应数学上的集合概念，用花括号 `{...}` 或构造器 `set(...)` 创建。集合具有三大刚性特征：**① 元素绝不重复（自动去重）；② 内部无序且无下标（`s[0]` 报错）；③ 集合本身可变，但存入其中的元素必须不可变（可哈希）**。

> **高频易错：`{}` 是空字典而非空集合**——Python 把 `{}` 保留给空字典（`dict`）；创建空集合必须显式调用 **`set()`**。

### 2.1 哈希表 `O(1)` 成员检测与四大集合运算

集合底层采用**哈希表（Hash Table）**存储：插入元素时直接根据元素哈希值算出槽位，判断 `x in my_set` 几乎只需一次哈希定位（平均常数时间 `O(1)`），远远快于列表的逐个扫描（`O(n)`）。集合之间支持直观的数学运算：

| 集合运算 | 运算符写法 | 方法写法 | 示例 `{1, 2, 3}` 与 `{3, 4}` |
| :--- | :--- | :--- | :--- |
| 并集（Union） | `a \| b` | `a.union(b)` | `{1, 2, 3, 4}` |
| 交集（Intersection） | `a & b` | `a.intersection(b)` | `{3}` |
| 差集（Difference） | `a - b` | `a.difference(b)` | `{1, 2}` |
| 对称差（Sym. Diff） | `a ^ b` | `a.symmetric_difference(b)` | `{1, 2, 4}` |

### 2.2 `list`、`tuple`、`set` 三容器互转语义

| 目标转换调用 | 元素顺序变化 | 重复元素处理 | 典型用途 |
| :--- | :--- | :--- | :--- |
| `tuple(iterable)` | 保持原迭代顺序 | 全部保留 | 锁定列表防止后续误改，或转成可哈希键 |
| `list(iterable)` | 保持原顺序（若源为 `set` 则顺序不定） | 全部保留 | 把元组/集合转回可排序、可追加的列表 |
| `set(iterable)` | 丧失顺序（按哈希桶分布） | **自动去重** | 快速统计唯一元素个数或做交并差对比 |

利用 `list(set(L))` 一行去重虽然简洁，但会丢失原列表顺序；工程中若既要去重又要严格保留首次出现次序，必须结合“已见集合 + 结果列表”实现（见例题 1）。

下面的双栏图直观对比了三类容器的结构契约，以及下文即将剖析的 NumPy 切片内存共享机理：

<figure class="diagram">
<svg viewBox="0 0 860 315" width="100%" role="img" aria-label="Python 容器三件套与 NumPy 内存模型双栏图：左栏对比 list、tuple、set 在可变性、顺序、去重与可哈希性上的差异；右栏展示 NumPy 连续内存与基础切片视图共享、.copy() 隔离的物理布局">
  <defs>
    <marker id="arr-con" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-con-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--warn)"/>
    </marker>
  </defs>
  <rect x="8" y="8" width="844" height="299" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <!-- Left Panel: Containers -->
  <text x="216" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">list / tuple / set 三容器契约对比</text>
  <rect x="24" y="52" width="384" height="70" rx="7" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="40" y="75" font-size="12" font-weight="700" fill="var(--ink)">list [1, 2, 2]：有序 · 可变 · 可重复</text>
  <text x="40" y="96" font-size="11" fill="var(--muted)">支持下标、append；不可哈希（不能作键/入集合）</text>
  <text x="40" y="112" font-size="10.5" fill="var(--accent)">in 成员检测需线性扫描 O(n)</text>
  <rect x="24" y="134" width="384" height="70" rx="7" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="40" y="157" font-size="12" font-weight="700" fill="var(--accent)">tuple (1, 2, 2)：有序 · 不可变 · 可重复</text>
  <text x="40" y="178" font-size="11" fill="var(--ink)">单元素须写 (1,)；成员全不可变时可作键/入集合</text>
  <text x="40" y="194" font-size="10.5" fill="var(--muted)">适用于坐标、RGB、函数 return 多值打包</text>
  <rect x="24" y="216" width="384" height="72" rx="7" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="40" y="239" font-size="12" font-weight="700" fill="var(--ok)">set {1, 2}：无序 · 自动去重 · 成员可哈希</text>
  <text x="40" y="260" font-size="11" fill="var(--ink)">空集合须写 set()（{} 是空字典）；禁止 s[0] 索引</text>
  <text x="40" y="276" font-size="10.5" fill="var(--ok)">哈希桶定位实现 O(1) 极速去重与交并差 | &amp; - ^</text>
  <!-- Divider -->
  <line x1="428" y1="24" x2="428" y2="292" stroke="var(--line)" stroke-dasharray="4 4"/>
  <!-- Right Panel: NumPy View vs Copy -->
  <text x="642" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">NumPy 连续内存：基础切片视图 vs 副本</text>
  <rect x="448" y="54" width="388" height="66" rx="7" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="642" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">原数组 a = [[1, 2], [3, 4]] 连续缓冲区</text>
  <rect x="492" y="86" width="70" height="24" rx="4" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="527" y="102" text-anchor="middle" font-size="11" font-weight="700" fill="var(--warn)">[0,0]: 1→9</text>
  <rect x="568" y="86" width="70" height="24" rx="4" fill="var(--surface)" stroke="var(--line)"/>
  <text x="603" y="102" text-anchor="middle" font-size="11" fill="var(--ink)">[0,1]: 2</text>
  <rect x="644" y="86" width="70" height="24" rx="4" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="679" y="102" text-anchor="middle" font-size="11" font-weight="700" fill="var(--warn)">[1,0]: 3</text>
  <rect x="720" y="86" width="70" height="24" rx="4" fill="var(--surface)" stroke="var(--line)"/>
  <text x="755" y="102" text-anchor="middle" font-size="11" fill="var(--ink)">[1,1]: 4</text>
  <!-- View branch -->
  <rect x="448" y="148" width="184" height="136" rx="7" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="540" y="172" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--warn)">col = a[:, 0]（视图）</text>
  <text x="540" y="196" text-anchor="middle" font-size="10.5" fill="var(--ink)">零拷贝，共享上方同一块内存</text>
  <text x="540" y="218" text-anchor="middle" font-size="10.5" fill="var(--ink)">执行 col[0] = 9</text>
  <text x="540" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="var(--warn)">原数组 a[0, 0] 同步变 9！</text>
  <text x="540" y="266" text-anchor="middle" font-size="10" fill="var(--muted)">适合只读切片或刻意原地更新</text>
  <line x1="540" y1="146" x2="540" y2="122" stroke="var(--warn)" stroke-width="1.6" marker-end="url(#arr-con-warn)"/>
  <!-- Copy branch -->
  <rect x="652" y="148" width="184" height="136" rx="7" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="744" y="172" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent)">c = a[:, 0].copy()</text>
  <text x="744" y="196" text-anchor="middle" font-size="10.5" fill="var(--ink)">开辟全新独立内存块 [1, 3]</text>
  <text x="744" y="218" text-anchor="middle" font-size="10.5" fill="var(--ink)">修改 c[0] = 9</text>
  <text x="744" y="240" text-anchor="middle" font-size="11" font-weight="700" fill="var(--accent)">原数组 a 保持完整无损</text>
  <text x="744" y="266" text-anchor="middle" font-size="10" fill="var(--muted)">需要隔离修改时务必显式 .copy()</text>
  <line x1="744" y1="122" x2="744" y2="146" stroke="var(--accent)" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#arr-con)"/>
</svg>
<figcaption>三种容器核心特性比较，以及 NumPy 基础切片视图与显式副本的内存关系。</figcaption>
</figure>

---

## 3. 模块、包、PyPI 与 `pip` 安装管理

随着代码规模膨胀，单个 `.py` 文件已不足以组织完整科学库，于是衍生出更完整的生态分层：

| 术语 | 定义 | 典型实例 |
| :--- | :--- | :--- |
| **模块（Module）** | 单个 `.py` 文件，封装函数、类与常量 | `math`、`random`、自建 `tools.py` |
| **包（Package）** | 包含一个或多个模块的目录结构 | `numpy`、`pandas`、`requests` |
| **标准库（Stdlib）** | 随 Python 安装包预置的模块集合 | `math`、`datetime`、`csv`、`json` |
| **PyPI** | Python 官方第三方包公共索引站点 | `pypi.org` |
| **pip** | 从 PyPI 下载、升级与卸载包的命令行工具 | `python -m pip install numpy` |

安装并校验 NumPy 的标准步骤（终端中执行）：

```text
python -m pip --version
python -m pip install --upgrade pip
python -m pip install numpy
python -c "import numpy; print(numpy.__version__)"
```

若遇到校园网或跨境下载速度慢，可临时切换国内清华镜像源 `python -m pip install numpy -i https://pypi.tuna.tsinghua.edu.cn/simple`；若旧项目依赖特定兼容版本，可用双等号锁定版本号 `python -m pip install numpy==1.26.4`。

---

## 4. NumPy 数组（`ndarray`）、视图与广播机制

NumPy 的核心数据结构 `ndarray` 将全部同类型元素存放在连续的底层内存缓冲区中，在向量运算、线性代数与统计聚合上比 Python 嵌套列表快一个数量级。

```python
import numpy as np

a = np.array([1, 2, 3, 4, 5])          # 一维数组 shape: (5,)
m = np.array([[1, 2, 3], [4, 5, 6]])   # 二维矩阵 shape: (2, 3)
print(m.shape, m[1, 2])                # (2, 3) 6
print(a * 2)                           # [2 4 6 8 10]（向量化，无需 for 循环）
print(m.sum(axis=0))                   # 沿第 0 轴跨行压缩 → 每列之和 [5 7 9]
print(m.sum(axis=1))                   # 沿第 1 轴跨列压缩 → 每行之和 [6 15]
```

| 常用操作 | 代码写法 | 关键语义与易错点 |
| :--- | :--- | :--- |
| 构造零/一矩阵 | `np.zeros((3, 3))` / `np.ones((2, 4))` | 形状必须写成**元组参数**，默认浮点类型 |
| 变形重组 | `arr.reshape(3, 2)` | **返回新视图/数组，不原地修改原对象**；总元素数须一致 |
| 矩阵乘法 | `a @ b` 或 `np.dot(a, b)` | 满足线性代数“行乘列求和”；**`a * b` 只是逐元素乘** |
| 轴向统计 | `m.mean(axis=0)` / `m.max(axis=1)` | `axis=0` 按列统计、`axis=1` 按行统计 |

注意在 NumPy 1.24 及更新版本中，若直接向 `np.array(...)` 传入行长度不一致的锯齿状嵌套列表（如 `[[1, 2], [3]]`），会直接抛出 `ValueError` 拒绝构造。

<details class="deep-dive" markdown="1">
<summary>深水推导：切片视图共享、数组与列表运算语义分化及广播对齐规则</summary>

1. **列表 `+` 是拼接，数组 `+` 是逐元素相加**：`[1, 2] + [3, 4]` 得到长度 4 的列表 `[1, 2, 3, 4]`；而 `np.array([1, 2]) + np.array([3, 4])` 得到 `array([4, 6])`。运算符的具体行为完全取决于左右两侧对象所属的类。
2. **切片视图联动与广播机制实战**：

```python
import numpy as np

a = np.array([[1, 2], [3, 4]])
col = a[:, 0]                 # 基础切片返回视图，与 a 共享底层数据
col[0] = 9
print(a.tolist())             # [[9, 2], [3, 4]] —— 原数组被联动改写！
print((a + np.array([10, 20])).tolist())   # [[19, 22], [13, 24]]
```

3. **广播（Broadcasting）维度自右对齐规则**：执行 `a + b` 时，NumPy 从最右侧（尾维）开始向左逐维比对长度——两维相等，或其中一维长度为 `1`（或缺失），才允许广播扩展。上例中 `(2, 2)` 与 `(2,)` 尾维均为 `2`，因此 `[10, 20]` 沿第 0 轴复制到每一行；但若把 `(2, 3)` 与 `(2,)` 直接相加，尾维 `3 ≠ 2` 会报 `ValueError`，必须先把后者 `reshape((2, 1))` 使尾维变为 `1` 后再按行广播。

</details>

---

## 5. 综合例题与容器/数组选型清单

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 对列表执行去重并严格保留首次出现顺序</div>

已知列表 `nums = [3, 1, 3, 2, 1]`，直接执行 `list(set(nums))` 虽然去重却无法保证保留 `[3, 1, 2]` 的出现顺序。下面利用集合的 `O(1)` 成员检测与列表的有序追加完成保序去重：

```python
nums = [3, 1, 3, 2, 1]
seen = set()
out = []

for x in nums:
    if x not in seen:
        seen.add(x)
        out.append(x)

print(out)   # [3, 1, 2]
```

每次判断 `x not in seen` 都是哈希表常数时间查询；即使是 10 万条数据，这套组合写法也能保持线性时间 `O(n)`，远快于 `if x not in out:`（对列表判重会导致 `O(n²)` 性能崩溃）。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 使用坐标元组作为字典键统计网格访问频次</div>

在二维网格路径统计中，需要记录每个 `(row, col)` 坐标被访问了多少次。若直接拿列表 `[row, col]` 当键，字典会立刻抛出 `TypeError: unhashable type: 'list'`；改用不可变且可哈希的**坐标元组** `(row, col)` 即可优雅解决：

```python
visits = [(0, 1), (2, 3), (0, 1), (1, 0), (2, 3), (0, 1)]
counts = {}

for r, c in visits:                  # 解包每个坐标元组
    counts[(r, c)] = counts.get((r, c), 0) + 1

print(counts[(0, 1)], counts)        # 3 {(0, 1): 3, (2, 3): 2, (1, 0): 1}
```

这里同时用到了两项核心语法：遍历中直接解包 `r, c`，以及重新打包复合键 `(r, c)` 写入字典计数。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 3 · 二维 NumPy 矩阵的轴向统计与形状广播变换</div>

给定 3×2 的实验测量矩阵（3 次实验、每次测 2 项指标），分别计算每项指标的均值、每次实验的均值，并给两项指标各自加上不同的校准偏置 `[+10, -5]`：

```python
import numpy as np

m = np.array([[10, 20],
              [30, 40],
              [50, 60]])

print("col means:", m.mean(axis=0))          # [30. 40.]（每列/指标平均）
print("row means:", m.mean(axis=1))          # [15. 35. 55.]（每行/实验平均）
calibrated = m + np.array([10, -5])          # (3, 2) + (2,) 合法广播
print(calibrated.tolist())                   # [[20, 15], [40, 35], [60, 55]]
```

牢记口诀：**`axis=0` 跨行压成“每列结果”，`axis=1` 跨列压成“每行结果”**。若偏置是针对 3 次实验各自不同的修正值 `[1, 2, 3]`，则必须先写 `np.array([1, 2, 3]).reshape((3, 1))` 再相加。

</div>

### 容器与数组决策检查清单

1. **先判可变性**：数据后续需追加、删除或原地修改用 `list`；只读配置、固定坐标与函数多返回值用 `tuple`。
2. **明确空集与键要求**：空集合写 `set()`，空字典才写 `{}`；放入集合或作为字典键的对象必须可哈希（不可变）。
3. **不依赖集合输出顺序**：去重且保序用“已见 `set` + 输出 `list`”；直接打印集合前先用 `sorted(s)` 排序。
4. **环境与数组安全**：用 `python -m pip` 保证包与解释器同源；NumPy 切片独立修改先 `.copy()`，矩阵乘法用 `@`，统计核对 `axis=0` 与 `axis=1`。
