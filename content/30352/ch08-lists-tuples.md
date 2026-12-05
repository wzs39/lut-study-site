---
id: 30352/ch08-lists-tuples
course_id: '30352'
slug: ch08-lists-tuples
chapter: 第 6 章 类、列表与矩阵
order: 8
archetype: stem
quality: migrated
title: ⑧ 列表、矩阵与元组
subtitle: Lists, Matrices and Tuples
tldr: 前面的变量一次只能装一个值
prerequisites:
- 已掌握「编程基础」前面章节核心内容
outcomes:
- 创建列表、用正负下标与切片取元素，并解释切片为什么不改原列表
- 用三种方式遍历列表，按需要选择取元素还是取下标
- 正确使用 append / pop / remove / sort，并说出它们的返回值
- 区分 L.sort() 与 sorted(L)、B = A 与 A[:]
- 用双重下标读写矩阵，写出遍历与转置
exam_points:
- tier: must
  title: 列表的索引与切片（含头不含尾）；append / pop / remove 的行为；sor
  detail: 列表的索引与切片（含头不含尾）；append / pop / remove 的行为；sort() 与 sorted() 的差别；矩阵的双下标；元组的不可变与解包。
- tier: warn
  title: 易错 1 方法返回 None
  detail: L = L.append(x)、L = L.sort() 会把列表变成 None。要新列表就用 sorted(L) 或 L + [x]。
- tier: warn
  title: 易错 2 别名当成拷贝
  detail: B = A 是同一对象；矩阵的 M[:] 只是浅拷贝，改内层会同时改两边；[[0] * 3] * 3 三行共享。
- tier: warn
  title: 易错 3 遍历时删除 / 越界
  detail: 遍历中 remove 会跳过元素；L[len(L)] 必然越界。改元素用下标遍历，删元素遍历副本。
- tier: warn
  title: 进阶
  detail: 列表推导 [x * 2 for x in L] 与 enumerate 在项目作业里很常见；元组比列表更省内存、遍历更快，所以「固定的一组值」优先用元组。
practice:
- id: q1
  prompt: 读入 5 个整数存入列表，输出最大值、最小值与平均值（不用 `max` / `min`，自己写循环）。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: '`nums = []` 收集输入；`biggest = nums[0]`、`smallest = nums[0]`；循环里逐个比较更新；平均用 `sum(nums) / len(nums)`。初值取第一个元素而不是 0，才能处理全负数。'
- id: q2
  prompt: 把 `[3, 1, 4, 1, 5, 9, 2, 6]` 去重后按升序输出（提示：循环 + `in` 判断）。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: '`result = []`，`for x in L: if x not in result: result.append(x)`，再 `result.sort()`。这是「先判断再追加」的模式；用 `in` 在列表上查找是线性时间，元素多时更该用第 12 讲的集合。'
- id: q3
  prompt: 给定 2×3 矩阵，输出它的转置（3×2）。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 外层 `for c in range(len(M[0]))`，内层 `for r in range(len(M))`，把 `M[r][c]` 追加到新行，再把新行 `append` 到结果。
- id: q4
  prompt: 写函数 `min_max(L)`，用元组返回列表中的最小值与最大值。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 循环比较得两个极值，`return (smallest, biggest)`，调用处 `lo, hi = min_max(L)`。空列表要单独处理（返回 `None, None` 或抛 `ValueError`）。
- id: q5
  prompt: 解释并修正这段代码：`L = [1, 2, 3]; L = L.append(4); print(len(L))`。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: '`append` 返回 `None`，所以第三行把 `L` 变成了 `None`，`len(None)` 抛 `TypeError`。改成 `L.append(4)` 单独一行，再 `print(len(L))` 得 4。'
- id: q6
  prompt: 补充训练 1 · a=[[1]]; b=a.copy(); b[0].append(2)后a是什么？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: '[[1,2]]。外层不同，内层仍共享。可用[row.copy() for row in a]复制两层列表。'
- id: q7
  prompt: 补充训练 2 · 为什么(3)不是单元素元组？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 括号仅分组表达式；逗号构造元组，应写(3,)。
- id: q8
  prompt: 补充训练 3 · 遍历列表时remove当前元素可能漏掉什么？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 后续元素左移，迭代索引继续增加，导致跳过相邻元素。可遍历副本或创建筛选后新列表。
glossary:
- en: list
  zh: 列表
  note: 'An ordered, mutable collection: [1, 2, 3].'
- en: element / item
  zh: 元素
  note: One value stored in the list.
- en: index
  zh: 下标
  note: L[0] is the first element, L[-1] the last.
- en: slice
  zh: 切片
  note: L[1:3] returns a new list with two elements.
- en: mutable
  zh: 可变的
  note: Lists can be changed after creation.
- en: append
  zh: 追加
  note: L.append(x) adds x at the end and returns None.
- en: sort / sorted
  zh: 排序
  note: L.sort() sorts in place; sorted(L) returns a new list.
- en: nested list
  zh: 嵌套列表
  note: A list whose elements are lists; used as a matrix.
- en: matrix
  zh: 矩阵
  note: M[r][c] selects row r, column c.
- en: alias
  zh: 别名
  note: B = A makes both names refer to the same object.
- en: shallow copy
  zh: 浅拷贝
  note: L[:] copies the outer list only.
- en: tuple
  zh: 元组
  note: 'An immutable sequence: (1, 2, 3).'
- en: unpacking
  zh: 解包
  note: x, y = point assigns both values at once.
- en: immutable
  zh: 不可变的
  note: A tuple cannot be changed after creation.
sources:
- file: Chapter 6 - Part 4 - List.pdf
  pages: p2–p4
  note: 列表定义与空列表、索引与切片、遍历列表（L6E3 三种写法）
- file: Chapter 6 - Part 5 - List Builtins and Methods.pdf
  pages: p2–p6
  note: len/sorted/min/max/sum、列表也是类、常用方法、可变性、输入转列表
- file: Chapter 6 - Part 6 - Matrix.pdf
  pages: p2–p3
  note: 列表的列表即矩阵、行与列的下标、2×3 类型、矩阵遍历示例
- file: tuples.pdf
  pages: p2–p7
  note: 元组定义与不可变、索引、用途（坐标/RGB/多返回值）、列表与元组对比、count 与 index
- file: Mutable_vs _immutable .pdf
  pages: p2–p8
  note: 可变/不可变类型、B = A 别名、字符串不可变、列表参数被函数改到
- file: L6E3.py
  pages: 全文
  note: 三种遍历写法对照
- file: L6E4.py
  pages: 全文
  note: split + append 构造整数列表
- file: L6E5.py
  pages: 全文
  note: 矩阵下标与双重循环
- file: tuple.py
  pages: 全文
  note: 用元组返回面积与周长
---

## 一、列表：一个变量装一串值

列表（list）是最常用的容器（Chapter 6 Part 4 p2）：方括号里放若干项，逗号分隔，`fruits = ["apple", "banana", "pineapple", "orange"]`。一个变量名，装一整串数据。

```python
fruits = ["apple", "banana", "pineapple", "orange"]
print(fruits)
print(len(fruits))
empty = []
print(empty)
```

```
['apple', 'banana', 'pineapple', 'orange']
4
[]
```

列表与字符串有很多共同点（p2）：都能索引、都能切片、都能用 `len()`、都能被 `for` 遍历。不同点只有一条，但很关键——**列表可变，字符串不可变**。

```python
fruits = ["apple", "banana", "pineapple", "orange"]
print(fruits[0])
print(fruits[-1])
print(fruits[1:3])
print(fruits[::-1])
```

```
apple
orange
['banana', 'pineapple']
['orange', 'pineapple', 'banana', 'apple']
```

切片规则与第 3 讲完全相同：含头不含尾，越界不报错，结果是**新列表**。所以 `fruits[1:3]` 得到的是两个元素的新列表，改它不会动到 `fruits`。

## 二、遍历列表的三种写法

L6E3 把三种写法摆在一起（Part 4 p4），各自适合不同场景：

```python
my_list = [1, 2, 3, 4, 5]

for item in my_list:            # 1. 直接取元素
    print(item, end=" ")
print()

for i in range(len(my_list)):   # 2. 取下标再取元素
    print(my_list[i], end=" ")
print()

i = 0                           # 3. while 手动控制下标
while i < len(my_list):
    print(my_list[i], end=" ")
    i = i + 1
print()
```

```
1 2 3 4 5
1 2 3 4 5
1 2 3 4 5
```

| 写法 | 优点 | 什么时候用 |
| --- | --- | --- |
| `for item in L` | 最短、最不容易出错 | 只需要元素值 |
| `for i in range(len(L))` | 能拿到下标 | 需要下标做位置运算、或要改元素 |
| `while i < len(L)` | 可以自由控制 i 的推进 | 需要跳过、回退或条件式推进 |

需要同时拿到下标与元素时，Python 还有 `enumerate()`，写作 `for i, item in enumerate(L)`。它超出本讲考点，但项目作业里很常见。

## 三、可变性：列表能原地改

字符串不能改单个字符，列表可以（Part 5 p5）：

```python
L = [1, 2, 3]
L[1] = 5
print(L)
```

```
[1, 5, 3]
```

除了按下标改，还能整体替换一段（切片赋值），例如 `L[1:3] = [8, 9, 10]` 会把中间两个元素换成长度不同的三个。这个写法容易把列表长度搞乱，初学阶段建议只用「按下标改」与下面要讲的列表方法。

## 四、列表方法与内置函数

### 4.1 常用方法

列表本身也是类（Part 5 p3），每个列表对象都带着一批方法。下表是最常用的十个：

| 方法 | 作用 | 返回值 | 例子 |
| --- | --- | --- | --- |
| `L.append(x)` | 在末尾加一个元素 | `None` | `[1,2].append(3)` → `[1,2,3]` |
| `L.extend(M)` | 把另一个列表的元素逐个加进来 | `None` | `[1].extend([2,3])` → `[1,2,3]` |
| `L.insert(i, x)` | 在下标 i 处插入 x | `None` | `[1,3].insert(1,2)` → `[1,2,3]` |
| `L.remove(x)` | 删掉第一个等于 x 的元素 | `None` | 找不到则 `ValueError` |
| `L.pop()` | 删掉并返回最后一个元素 | 被删的元素 | `[1,2,3].pop()` → `3` |
| `L.pop(i)` | 删掉并返回下标 i 的元素 | 被删的元素 | `[1,2,3].pop(0)` → `1` |
| `L.index(x)` | x 第一次出现的下标 | 整数 | 找不到则 `ValueError` |
| `L.count(x)` | x 出现的次数 | 整数 | `[1,1,2].count(1)` → `2` |
| `L.sort()` | 原地排序 | `None` | 改的是 L 本身 |
| `L.reverse()` | 原地倒序 | `None` | 原地修改原列表对象，会同步影响别名（与新建列表的 `L[::-1]` 不同） |

> **这些方法返回 None，不是新列表**：L = L.append(4)会把L变成None，随后len(L)报TypeError。正确写法是单独一行L.append(4)。同样，L = L.sort()会把整个列表弄丢。

### 4.2 内置函数：不修改原列表

课件把内置函数与列表方法分开讲（Part 5 p2），区别就在「改不改原列表」：

```python
L = [3, 1, 2]
print(len(L))
print(sorted(L))
print(L)
print(min(L), max(L), sum(L))
```

```
3
[1, 2, 3]
[3, 1, 2]
1 3 6
```

`sorted(L)` 返回排好序的**新列表**，`L` 保持原样；`L.sort()` 直接把 `L` 排序、返回 `None`。考试常问「哪个改变了原列表」，答案看返回值是不是 `None`。

两个前提：`min` / `max` 要求元素之间能比较（全是数字或全是字符串，混着来会 `TypeError`）；`sum` 要求元素是数字。空列表上 `min` / `max` 会抛 `ValueError`。

## 五、从输入构建列表

L6E4 是「输入 → 字符串 → 列表」的标准流水线（Part 5 p6）：`input()` 拿到一整行，`split(",")` 切成字符串列表，再逐个 `int()` 转成数字列表。

```python
input_string = input("Give integers separated by comma:\n")
list_of_chars = input_string.split(",")
print(list_of_chars)

list_of_ints = []
for piece in list_of_chars:
    list_of_ints.append(int(piece))

print(list_of_ints)
```

输入 `3,1,4,1,5`，输出：

```
['3', '1', '4', '1', '5']
[3, 1, 4, 1, 5]
```

注意两个列表的区别：第一个装的是字符串（打印时带引号），第二个才是整数。若输入里有空格（`"3, 1, 4"`），`int(" 1")` 仍能成功（两端空白被忽略），但若用 `split()` 不带参数，则会按任意空白切分，逗号会留在元素里。

## 六、矩阵：列表的列表

把列表套进列表，就是矩阵（matrix，Part 6 p2）：外层每个元素是一行，内层每个元素是一格。`M = [[1,4,5],[-5,8,9]]` 是 2 行 3 列。

```python
M = [[1, 4, 5], [-5, 8, 9]]
print(M[0])
print(M[1])
print(M[1][0])
print(len(M), len(M[0]))
```

```
[1, 4, 5]
[-5, 8, 9]
-5
2 3
```

读法：**第一个下标选行，第二个下标选列**。`M[1][0]` 是第 2 行第 1 列，得 −5。注意 `M[1, 0]`（逗号写在一个方括号里）对普通列表是错的，那是 NumPy 的写法（第 10 讲）。

遍历矩阵要两层循环：外层拿行，内层拿格（L6E5）：

```python
list_of_lists = [[1, 2], [3, 4], [5, 6]]
for row in list_of_lists:
    for value in row:
        print(value, end=" ")
    print()
```

```
1 2
3 4
5 6
```

求「每行之和」时，内层用累加器、外层负责清零与输出：

```python
M = [[1, 4, 5], [-5, 8, 9]]
for row in M:
    total = 0
    for value in row:
        total = total + value
    print("row sum:", total)
```

```
row sum: 10
row sum: 12
```

转置（行列互换）需要按下标遍历，且内层用列号取各行的同一列：

```python
M = [[1, 2, 3], [4, 5, 6]]
T = []
for c in range(len(M[0])):
    new_row = []
    for r in range(len(M)):
        new_row.append(M[r][c])
    T.append(new_row)
print(T)
```

```
[[1, 4], [2, 5], [3, 6]]
```

这个双重循环的「外列内行」顺序是转置的关键：外层走列号，内层走行号，于是新矩阵的第 c 行收集的是原矩阵的第 c 列。

## 七、别名、拷贝与浅拷贝

### 7.1 B = A 不是复制

课件专门警告（Mutable vs immutable p4）：`B = A` 只是让两个名字指向**同一个对象**，通过 B 改内容，A 看到的也变了。

```python
A = [1, 2, 3]
B = A
B[0] = 100
print(A)
print(B)
print(A is B)
```

```
[100, 2, 3]
[100, 2, 3]
True
```

`is` 比较「是不是同一个对象」，`==` 比较「内容是否相等」。上面两者 `is` 为 `True`，说明根本没有复制。

### 7.2 怎样真的复制

```python
A = [1, 2, 3]
B = A[:]        # 切片复制
C = list(A)     # 用 list() 构造
D = A.copy()    # 列表方法
B[0] = 100
print(A, C, D)
```

```
[1, 2, 3] [1, 2, 3] [1, 2, 3]
```

三种写法都产生新列表，但都是**浅拷贝**（shallow copy）：只复制最外层，内层元素仍是共享的引用。

```python
M = [[0, 0], [0, 0]]
N = M[:]
N[0][0] = 9
print(M)
```

```
[[9, 0], [0, 0]]
```

改 `N[0][0]` 会改到 `M`，因为 `M[0]` 与 `N[0]` 是同一个内层列表。彻底独立要深拷贝（deep copy），第 12 讲用 `copy.deepcopy` 处理。

> **[[0] * 3] * 3 是三重别名**：[[0] * 3] * 3里的三行是同一个内层列表的三份引用：改grid[0][0]，三行一起变。要造独立矩阵，写[[0] * 3 for _ in range(3)]（列表推导属拓展）或老老实实嵌套 append。

## 八、元组：不能改的列表

### 8.1 创建与访问

元组（tuple）用圆括号，逗号分隔；有序、可索引、**不可变**（tuples.pdf p2–p3）。

```python
t = (1, "two", 3.0)
print(t[0])
print(t[-1])
print(t[1:])
print(len(t))
```

```
1
3.0
('two', 3.0)
3
```

单个元素的元组必须带逗号：`(5)` 只是数字 5，`(5,)` 才是元组。空元组写 `()`。

```python
print(type((5)))
print(type((5,)))
```

```
<class 'int'>
<class 'tuple'>
```

元组不可变，所以 `t[0] = 9` 抛 `TypeError`；但元组内部若装了列表，那个列表仍可改——「不可变」指的是元组自己的格子不能换。

### 8.2 两个方法与解包

元组只有两个常用方法（tuples.pdf p6）：`count(x)` 数出现次数，`index(x)` 找第一次出现的下标。

```python
t = (1, 2, 2, 3)
print(t.count(2))
print(t.index(3))
```

```
2
3
```

解包（unpacking）是元组最有用的地方：把元组里的值一次分给多个变量。

```python
point = (3, 7)
x, y = point
print(x, y)

a, b = 1, 2
a, b = b, a
print(a, b)
```

```
3 7
2 1
```

第二段是交换两个变量的标准写法，`a, b = b, a` 右边其实是一个元组 `(b, a)`，左边解包赋值。它比用临时变量更短，考试常考。

### 8.3 用元组返回多个值

函数一次只能 `return` 一个对象，于是把多个值装进元组返回（tuples.pdf p7、tuple.py）：

```python
def area_and_perimeter(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return (area, perimeter)

result = area_and_perimeter(3, 4)
print(result)
a, p = result
print(a, p)
```

```
(12, 14)
12 14
```

也可以直接 `area, perimeter = area_and_perimeter(3, 4)`，一步拿到两个值。课件里那句 `result[0]`、`result[1]` 的写法更啰嗦，但等价。

### 8.4 列表与元组怎么选

| 维度 | 列表 list | 元组 tuple |
| --- | --- | --- |
| 可变性 | 可变，能增删改 | 不可变，创建后固定 |
| 写法 | `[1, 2, 3]` | `(1, 2, 3)` |
| 方法 | append / sort / pop 等十个以上 | 只有 `count` 与 `index` |
| 典型用途 | 会变化的数据集合 | 固定的一组值：坐标、RGB、函数返回的多个值 |
| 性能 | 略慢（要支持修改） | 略快、占用更小（tuples.pdf p5） |

> **默认选列表，除非确定要「不许改」**：元组的价值是表达意图：坐标(3, 7)、颜色(255, 0, 0)本来就不该被改。写进元组，读代码的人立刻知道它不会被修改。

### 九、常见错误与调试

> **把返回 None 的方法当函数用**：L = L.append(4)、L = L.sort()、L = L.reverse()都会把列表变成None。方法是「对 L 做动作」，不是「返回一个新 L」。

> **IndexError 与 off-by-one**：长度为 n 的列表，合法下标是 0 到 n−1（或 −n 到 −1）。L[len(L)]一定越界；遍历用range(len(L))而不是range(len(L) + 1)。

> **遍历时删除元素**：for x in L: L.remove(x)会漏掉元素。改成for x in L[:]（遍历副本）或先收集要删的、再统一删。

> **先打印类型再猜**：分不清元素是字符串还是数字时，print(type(L[0]))或print(L)看有没有引号。字符串列表打印形如['3', '1']，整数列表是[3, 1]。

### 过程精讲：别名、浅拷贝与二维数据

列表存储元素引用，切片或copy只复制外层容器。[[0]*3]*2会把同一行重复引用两次，修改一个单元会同时改变两行。元组不可重新绑定元素，但它内部的列表仍可变；“不可变容器”不等于递归冻结。

```python
bad = [[0] * 3] * 2
good = [[0] * 3 for _ in range(2)]
bad[0][0] = 9
good[0][0] = 9
print(bad)
print(good)
```

输出[[9,0,0],[9,0,0]]与[[9,0,0],[0,0,0]]。列表推导每轮新建一行。需要独立复制嵌套对象时逐层复制，不能只copy外层。

> **自测方式**：先遮住输出，按语句写下状态变化，再运行验证；出现差异时先检查类型、边界与副作用。

### 典型例题与解析

<div class="worked-example" markdown="1">
<div class="example-label">例 1 读入一行逗号分隔的整数，输出列表、总和与平均值。</div>

流水线：`input` → `split` → 逐个 `int()` 装进新列表 → 用内置函数统计。

```python
line = input("Give integers separated by comma: ")
pieces = line.split(",")

numbers = []
for piece in pieces:
    numbers.append(int(piece))

print("list:", numbers)
print("len:", len(numbers))
print("sum:", sum(numbers))
print("avg:", sum(numbers) / len(numbers))
```

输入 `3,1,4,1,5`，输出：

```
list: [3, 1, 4, 1, 5]
len: 5
sum: 14
avg: 2.8
```

解释：`split(",")` 得到字符串列表；`append` 在循环里逐个补进 `numbers`；`sum` 与 `len` 是内置函数，不改列表。若输入为空行，`split` 得到 `['']`，`int('')` 会抛 `ValueError`——真实程序要先判空。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 2 给定 3×3 矩阵，输出每行的和与每列的和。</div>

行和用「外层取行、内层累加」；列和用「外层走列号、内层走行号」。

```python
M = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

for row in M:
    total = 0
    for v in row:
        total = total + v
    print("row sum:", total)

for c in range(len(M[0])):
    total = 0
    for r in range(len(M)):
        total = total + M[r][c]
    print("col", c, "sum:", total)
```

输出：

```
row sum: 6
row sum: 15
row sum: 24
col 0 sum: 12
col 1 sum: 15
col 2 sum: 18
```

解释：行和的累加器 `total` 在**外层循环体内**清零，所以每行独立；列和的外层是列号 `c`，内层用 `M[r][c]` 竖着取值。两段代码的差别只有下标顺序，这正是矩阵题的核心。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 3 用元组让函数同时返回面积与周长，并解包使用。</div>

先把两个结果装进元组返回，再在调用处解包；顺带说明「元组不可变」不影响内部计算。

```python
def area_and_perimeter(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return (area, perimeter)

area, perimeter = area_and_perimeter(3, 4)
print("area:", area)
print("perimeter:", perimeter)

result = area_and_perimeter(3, 4)
print(result, type(result))
```

输出：

```
area: 12
perimeter: 14
(12, 14) <class 'tuple'>
```

解释：`return (area, perimeter)` 返回一个二元组；`area, perimeter = ...` 按位置解包。`type(result)` 确认它是 `tuple` 而不是列表——元组更适合「一次性的多值返回」。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 4 演示 sort() 与 sorted() 的差别，以及 B = A 的别名效果。</div>

用 `is` 判断是不是同一个对象，是最直接的验证手段。

```python
A = [3, 1, 2]
B = sorted(A)
print("A after sorted:", A)
print("B:", B)

C = A
C.sort()
print("A after C.sort():", A)
print("C is A:", C is A)

D = A[:]
D[0] = 99
print("A:", A)
print("D:", D)
print("D is A:", D is A)
```

输出：

```
A after sorted: [3, 1, 2]
B: [1, 2, 3]
A after C.sort(): [1, 2, 3]
C is A: True
A: [1, 2, 3]
D: [99, 2, 3]
D is A: False
```

解释：`sorted(A)` 不动 A；`C = A` 后 `C.sort()` 改的是同一个对象，所以 A 也变了；`D = A[:]` 才是副本，改 D 不影响 A。这三行就是「别名 vs 拷贝」的全部区别。

</div>

### 操作清单

### 处理列表之前先想清楚

1. 这份数据会不会变？会变用列表，不变用元组
2. 我要的是元素还是下标？要下标就 `range(len(L))`
3. 这个操作是「改原列表」还是「产生新列表」？看方法有没有返回值
4. 要不要保留原数据？要就先 `L[:]` 或 `sorted(L)`

### 写完后的检查

- 下标范围在 0 到 `len(L) - 1` 之内
- 没有把返回 None 的方法赋回给列表变量
- 矩阵用两个下标，先选行再选列
- 元组解包时变量个数与元素个数一致
- 需要独立副本时用了 `L[:]` / `list(L)` / `copy.deepcopy`
