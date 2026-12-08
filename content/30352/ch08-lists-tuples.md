---
id: 30352/ch08-lists-tuples
course_id: '30352'
slug: ch08-lists-tuples
chapter: 第 6 章 类、列表与矩阵
order: 8
archetype: stem
quality: handcrafted
title: ⑧ 列表、矩阵与元组
subtitle: Lists, Matrices and Tuples
tldr: 掌握列表可变方法与 None 返回值、矩阵双下标遍历转置、浅拷贝别名陷阱及元组不可变解包。
prerequisites:
  - 理解字符串正负索引、半开切片及不可变序列概念（第 3 讲）
  - 掌握 for / while 循环、函数值传递与列表引用副作用（第 5、6 讲）
outcomes:
  - 熟练运用列表正负下标、半开切片及三种遍历方式，按需选择只取元素或获取索引修改元素
  - 准确区分原地修改方法（append/sort 返回 None）与不改原表的内置函数（sorted/len/sum）
  - 利用双重列表下标 M[r][c] 构建、求和与转置二维矩阵，并识破 [[0] * 3] * 3 三重别名陷阱
  - 理解元组不可变性、单元素逗号规则 (5,)、序列解包交换及用元组从函数返回多个值
exam_points:
  - tier: must
    title: 原地方法返回 None（L = L.append(x) 与 L = L.sort() 陷阱）
    detail: "`append()`、`extend()`、`insert()`、`remove()`、`sort()`、`reverse()` 全部直接修改原列表且**返回 `None`**！如果错写 `L = L.append(4)` 或 `L = L.sort()`，变量 `L` 会瞬间变成 `None`，随后 `len(L)` 报 `TypeError`。需要新列表请用 `sorted(L)` 或 `L + [x]`。"
  - tier: must
    title: "B = A 是别名而非复制；M[:] 仅浅拷贝外层，[[0] * 3] * 3 共享内行"
    detail: "`B = A` 让两个名字指向同一个列表（`A is B` 为 `True`）。`A[:]`、`list(A)`、`A.copy()` 虽创建了新外层列表，但仍属于**浅拷贝**——对二维矩阵 `M[:]` 修改内层 `N[0][0]` 照样改掉 `M[0][0]`！同样 `[[0] * 3] * 3` 仅把同一内层行引用复制了 3 次，必须写 `[[0] * 3 for _ in range(3)]`。"
  - tier: must
    title: 矩阵双下标 M[row][col] 先行后列，转置需外列内行循环
    detail: 二维列表 `M = [[1, 4, 5], [-5, 8, 9]]` 中第一个下标选行、第二个选列（`M[1][0] == -5`）；`M[1, 0]` 对原生 Python 列表非法（那是第 11 讲 NumPy 语法）。计算转置时外层遍历列号 `c`，内层遍历行号 `r` 收集 `M[r][c]` 组成新行。
  - tier: must
    title: 遍历列表中途 remove() 会漏删元素，off-by-one 越界报错
    detail: "执行 `for x in L:` 时直接 `L.remove(x)` 会使后续元素整体左移一格而内部指针照常右移，从而跳过相邻元素！删元素应遍历副本 `for x in L[:]:` 或构造新列表。同时记住长度为 `n` 的列表合法下标为 `0 .. n-1`，`L[len(L)]` 必然触发 `IndexError`。"
  - tier: must
    title: 单元素元组必须带逗号 (5,)，元组多返回值与解包交换
    detail: "`(5)` 只是带括号的整数 `5`（`type((5))` 为 `int`），逗号才是构造元组的真正语法，因此单元素元组必须写 `(5,)`。元组只有 `count()` 与 `index()` 方法，用于坐标、RGB 颜色及函数多返回值解包（如 `a, b = b, a` 交换变量）。"
  - tier: warn
    title: 元组内部嵌套的列表仍可修改；split() vs split(",") 输入解析差异
    detail: "元组“不可变”是指各槽位不能重新绑定其他对象；若某槽位恰好装着一个列表（如 `t = ([1], 2)`），执行 `t[0].append(9)` 依然合法！另外解析 `\"3,1,4\"` 需用 `.split(\",\")` 再 `int()`，注意空行传入 `split(\",\")` 会产出 `['']` 导致 `int('')` 抛 `ValueError`。"
practice:
  - id: q1
    prompt: 不使用内置 `max()` 与 `min()`，编写程序接收一个非空整数列表 `nums`，通过单次循环算出最大值、最小值与平均值；说明若传入空列表或全负数列表 `[-12, -3, -8]` 应如何处理边界。
    hint: 极值变量必须用 nums[0] 初始化，不能用 0；开始循环前用守卫拦截空列表以防 nums[0] 越界和除以 0。
    answer: |
      ```python
      def stats(nums):
          if not nums:
              raise ValueError("nums cannot be empty")
          biggest = smallest = nums[0]
          total = 0
          for x in nums:
              if x > biggest:
                  biggest = x
              if x < smallest:
                  smallest = x
              total += x
          return smallest, biggest, total / len(nums)

      print(stats([-12, -3, -8]))
      ```

      输出 `(-12, -3, -7.666666666666667)`。因为初值取真实首元素 `nums[0]`，所以即使全部元素都是负数也能正确找出 `-3` 为最大值；先校验 `not nums` 避免了空列表访问 `nums[0]` 引发 `IndexError` 以及 `total / len(nums)` 引发 `ZeroDivisionError`。
  - id: q2
    prompt: 将列表 `L = [3, 1, 4, 1, 5, 9, 2, 6]` 去重后按升序输出（提示：使用新列表与 `in` 成员判断），并分析这种列表去重方式的时间开销特征。
    hint: 建一个空列表 result，遍历原列表只有当 x not in result 时才 append(x)，最后原地 sort() 或用 sorted()。
    answer: |
      ```python
      L = [3, 1, 4, 1, 5, 9, 2, 6]
      result = []
      for x in L:
          if x not in result:
              result.append(x)
      result.sort()
      print("unique sorted:", result, "original L:", L)
      ```

      输出 `unique sorted: [1, 2, 3, 4, 5, 6, 9]`，且原列表 `L` 保持未改。注意每次执行 `x not in result` 都需要在线性扫描 `result` 中查找，大规模数据下总时间接近平方级 `O(n²)`；如果不需要保持去重顺序，第 12 讲用哈希集合 `set` 可将该步骤降为近似线性。
  - id: q3
    prompt: 编写函数 `transpose(matrix)` 将任意 `2 × 3` 矩形矩阵（例如 `[[1, 2, 3], [4, 5, 6]]`）转置为 `3 × 2` 矩阵，并检查空矩阵的边界。
    hint: 外层循环列号 range(len(M[0]))，内层循环行号 range(len(M))，收集 M[r][c] 构成新矩阵的每一行。
    answer: |
      ```python
      def transpose(matrix):
          if not matrix or not matrix[0]:
              return []
          rows, cols = len(matrix), len(matrix[0])
          out = []
          for c in range(cols):
              new_row = []
              for r in range(rows):
                  new_row.append(matrix[r][c])
              out.append(new_row)
          return out

      print(transpose([[1, 2, 3], [4, 5, 6]]))
      ```

      输出 `[[1, 4], [2, 5], [3, 6]]`。关键技巧是把外层设为旧列号 `c`、内层设为旧行号 `r`，每遍历完一列即把收集到的 `new_row` 追加进 `out`，正好把原本竖着排列的一列元素横过来变成新矩阵的一行。
  - id: q4
    prompt: "解释并修正下列报错代码：`L = [1, 2, 3]; L = L.append(4); print(len(L))`；接着对比 `B = sorted(L)` 与 `L.sort()` 对原列表和返回值的影响。"
    hint: 列表的原地修改方法返回 None，而非修改后的列表本身；只有内置函数 sorted() 会返回全新的排序列表。
    answer: |
      原代码第 2 行将 `L.append(4)` 的返回值 **`None`** 赋给了变量 `L`，不仅把原本的列表对象弄丢了，还导致第 3 行执行 `len(None)` 触发 `TypeError: object of type 'NoneType' has no len()`。

      正确写法与对比如下：

      ```python
      L = [3, 1, 2]
      L.append(4)            # 独立成行，不接收返回值
      B = sorted(L)          # 返回全新升序列表 [1, 2, 3, 4]，L 保持 [3, 1, 2, 4]
      L.sort()               # 原地将 L 排好序，返回 None
      print("len:", len(L), "L:", L, "B:", B)
      ```
  - id: q5
    prompt: 预测下面两段代码的精确输出结果，并解释“浅拷贝矩阵污染”和“单元素元组逗号规则”的原理：`a = [[1]]; b = a.copy(); b[0].append(2); print(a)` 以及 `print(type((5)), type((5,)))`。
    hint: ".copy() 仅复制外层列表槽位而共享内层子列表引用；圆括号在表达式中默认代表运算分组，必须靠逗号才能构造元组。"
    answer: |
      第一段代码输出 **`[[1, 2]]`**！因为 `b = a.copy()` 只在堆上造了一个新的外层列表，里面第 `0` 号格存放的依然是指向**同一个内层列表 `[1]`** 的引用；调用 `b[0].append(2)` 直接修改了共享子列表，`a` 自然同步看到 `[1, 2]`（彻底独立需用 `[row.copy() for row in a]` 或 `copy.deepcopy(a)`）。

      第二段代码输出 **`<class 'int'> <class 'tuple'>`**。`(5)` 只是给整数 `5` 加了数学运算括号，逗号才是构造元组的核心符号，因此只有一个元素时必须写作 `(5,)`。
  - id: q6
    prompt: "写一段从列表 `nums = [1, 2, 2, 3, 4, 2]` 中移除所有 `2` 的代码，并演示为什么错误写法 `for x in nums: if x == 2: nums.remove(x)` 会漏掉紧挨着的第二个 `2`。"
    hint: 遍历中直接删除当前项会导致后面元素左移填补空位，而迭代器内部的下标计数仍继续向前推进 1，恰好跨过紧挨的下一项。
    answer: |
      当直接写 `for x in nums:` 并在内部 `nums.remove(2)` 时：第 1 步（下标 `1`）删掉第一个 `2`，后面元素全部左移，原本在下标 `2` 的第二个 `2` 瞬间移动到了**下标 `1`**；但循环进入下一步时直接去读**下标 `2`**（此时已是 `3`），导致第二个 `2` 完美逃逸！最终误输出 `[1, 3, 4, 2]`（原题末尾或相邻处漏删）。

      安全做法是遍历浅拷贝副本 `nums[:]` 或直接用列表筛选构造新表：

      ```python
      nums = [1, 2, 2, 3, 4, 2]
      for x in nums[:]:
          if x == 2:
              nums.remove(x)
      print(nums)  # [1, 3, 4]
      ```
glossary:
  - en: List
    zh: 列表
    note: 有序且可变的通用序列容器（方括号 [1, 2, 3]），支持下标修改、切片和原地增删排序
  - en: In-place Mutation
    zh: 原地修改
    note: 直接改变已有容器内部元素状态而不新建对象，如 L.append(x) 与 L.sort()，均返回 None
  - en: sorted() vs list.sort()
    zh: 新建排序 vs 原地排序
    note: sorted(L) 保持原列表不动并返回新列表；L.sort() 直接原地重排 L 且返回 None
  - en: Nested List / Matrix
    zh: 嵌套列表 / 二维矩阵
    note: 以列表为元素的列表，按 M[row][col] 先行号后列号两重下标读取单元
  - en: Aliasing
    zh: 别名共享
    note: 执行 B = A 后两个变量名指向同一个内存列表对象（A is B 为 True），改一处另一处同步变化
  - en: Shallow Copy
    zh: 浅拷贝
    note: L[:]、list(L) 与 L.copy() 仅复制最外层容器槽位，内部嵌套的可变子列表仍共享引用
  - en: Deep Copy
    zh: 深拷贝
    note: 递归复制嵌套结构每一层的独立拷贝（逐层复制或 copy.deepcopy），彻底消除内层修改联动
  - en: Tuple
    zh: 元组
    note: 圆括号（核心靠逗号）构造的有序不可变序列，仅支持 count() 与 index()，适合固定组合与多返回值
  - en: Tuple Unpacking
    zh: 元组解包
    note: 将序列中固定数量的元素一次分拆赋给左侧多个变量，如 a, b = b, a 实现无临时变量交换
sources:
  - file: Chapter 6 - Part 4 - List.pdf
    pages: "1–4"
    note: 列表创建、正负下标切片、三种标准遍历方式（L6E3.py）
  - file: Chapter 6 - Part 5 - List Builtins and Methods.pdf
    pages: "1–6"
    note: len/sorted/min/max/sum 内置函数与列表十大原地方法对比、输入构建列表（L6E4.py）
  - file: Chapter 6 - Part 6 - Matrix.pdf
    pages: "1–3"
    note: 矩阵双重下标 M[r][c]、行列遍历求和与转置逻辑（L6E5.py）
  - file: tuples.pdf
    pages: "1–7"
    note: 元组不可变语义、单元素逗号、解包、多返回值及列表 vs 元组性能选型对比
  - file: Mutable_vs _immutable .pdf
    pages: "1–8"
    note: B = A 别名共享、浅拷贝嵌套问题及可变容器传参机制
  - file: 12_Chapter 6/1_Chapter 6 Code Examples/L6E3.py – L6E5.py & tuple.py
    pages: "1"
    note: 三种遍历（L6E3）、split 转整数列表（L6E4）、矩阵遍历（L6E5）及 tuple.py 多返回值源码
---

前面的变量一次只能装一个值，哪怕第 3 讲的字符串也只能按字符只读不能原地修改。第 6 章下半部分与第 11 章前置内容把目光聚焦到 Python 最核心的两种序列容器——**可变列表（`list`）与二维矩阵**，以及**不可变元组（`tuple`）**。彻底理解“方法返 `None` vs 内置返新表”、“别名 `B = A` vs 浅拷贝 `A[:]`”以及“矩阵双层引用”，能直接扫除后面文件处理与项目开发中的大部分内存共享暗坑。

---

## 1. 列表索引、切片与三种遍历模式

列表用方括号 `[...]` 定义，和字符串一样支持正负下标与半开切片（且切片永远返回一个**全新列表**，改切片不会动到原列表）。但在实际遍历时，必须依据“要不要原地修改或利用下标位置”从课程 `L6E3.py` 的三种模式中选型：

```python
my_list = [1, 2, 3, 4, 5]

for item in my_list:            # 1. 直接取元素：只读时最简洁
    print(item, end=" ")
print()

for i in range(len(my_list)):   # 2. 取下标：需改写 my_list[i] 或算邻居差值时必用
    my_list[i] *= 2

i = 0                           # 3. while 手动步进：需跳步、回退或提前停止时使用
while i < len(my_list):
    print(my_list[i], end=" ")
    i += 1
```

需要同时拿到下标和元素值时，还可以用项目作业常用的 `for i, item in enumerate(my_list):`。同时注意遍历中的两类越界与修改雷区：第一，长度为 `n` 的列表合法下标是 `0 .. n-1`，写成 `range(len(L) + 1)` 必然在第 `n` 步触发 `IndexError`；第二，在 `for x in L:` 遍历过程中直接调用 `L.remove(x)` 会使右侧元素左移导致跳过相邻项，删元素必须遍历副本 `L[:]`。

---

## 2. 列表方法（返 None）vs 内置函数（不改原表）与输入构建

分辨列表操作到底是**原地改原列表**还是**生成新列表**，直接看它的返回值是不是 `None`：

| 操作 / 接口 | 核心功能 | 是否修改原列表 `L` | 返回值 | 常见误用 |
| :--- | :--- | :--- | :--- | :--- |
| `L.append(x)` / `L.extend(M)` | 末尾追加单个元素 / 展开拼接另一序列 | **是（原地改）** | **`None`** | 错写成 `L = L.append(x)` 把列表丢成 `None` |
| `L.insert(i, x)` / `L.remove(x)` | 指定下标插入 / 删首个等于 `x` 的元素 | **是（原地改）** | **`None`** | `remove` 找不到直接报 `ValueError` |
| `L.pop()` / `L.pop(i)` | 弹出末尾或下标 `i` 处元素 | **是（原地改）** | **被删元素** | 对空列表调用 `pop()` 报 `IndexError` |
| `L.sort()` / `L.reverse()` | 原地排序 / 原地倒序 | **是（原地改）** | **`None`** | 以为跟 `sorted` 一样返回新列表而弄丢原引用 |
| `sorted(L)` / `len` / `min` / `max` / `sum` | 排序副本、长度、极值与求和 | **否（保持原样）** | **新列表或统计值** | `min`/`max` 遇到空表报 `ValueError` 或混合类型报 `TypeError` |

当需要从用户输入读取一串逗号分隔的整数时（对应 `L6E4.py` 标准流水线），切记 `split(",")` 产出的是**字符串列表**（打印带单引号 `['3', '1']`），必须循环逐个 `int()` 转换并 `.append()` 进新整数列表（注意遇到空行 `""` 时 `"".split(",")` 会得到 `['']`，需先做判空守卫，否则 `int('')` 会触发 `ValueError`）。

```python
# 课程 L6E4.py 流水线：逗号分隔文本 -> 字符串列表 -> 整数列表
def parse_integers(raw_line):
    if not raw_line.strip():
        return []
    pieces = raw_line.split(",")
    numbers = []
    for piece in pieces:
        numbers.append(int(piece))   # int(" 1 ") 可自动跳过数字两侧空白
    return numbers

print(parse_integers("3, 1, 4, 1, 5"), parse_integers(""))  # [3, 1, 4, 1, 5] []

# 原地修改 vs 创建新对象：L.reverse() 改原表，L[::-1] 造新表
nums = [1, 2, 3]
nums[1] = 5               # [1, 5, 3]，列表支持按单个下标直接改写
rev_copy = nums[::-1]     # 新列表 [3, 5, 1]，nums 不受影响
nums.reverse()            # 原地翻转 nums 为 [3, 5, 1]，返回 None
print(nums, rev_copy, nums is rev_copy)   # [3, 5, 1] [3, 5, 1] False
```

另外注意：Python 列表也支持切片赋值（如 `L[1:3] = [8, 9, 10]` 会用 3 个元素替换掉原本 2 个元素的位置），但由于它会悄悄改变列表长度并打乱后续下标对齐，初学阶段建议一律只用“单下标赋值 `L[i] = val`”或标准列表方法完成增删改。

| 常见内置函数行为 | 适用前提与易错边界 | 对比示例 |
| :--- | :--- | :--- |
| `sorted(L)` | 要求元素彼此可比较（全数字或全字符串） | `[3, "a"]` 排序触发 `TypeError` |
| `min(L)` / `max(L)` | 非空序列且元素可比较 | 空列表 `min([])` 报 `ValueError` |
| `sum(L)` | 全部元素必须为数字（或可相加数值） | `sum(["a", "b"])` 直接报 `TypeError` |

---

## 3. 二维矩阵与“别名 vs 浅拷贝”内存图解

把列表作为元素放进外层列表，就构成了**二维矩阵（Matrix）**（`L6E5.py`）。读法铁律是**先行后列：`M[row][col]`**（`[[1, 4, 5], [-5, 8, 9]]` 中 `M[1][0] == -5`，切勿写成 NumPy 风格的单括号逗号 `M[1, 0]`）。

然而列表存储的并非元素本体，而是指向对象的**内存引用**。不理解下面三张内存结构图，就必然在拷贝和初始化矩阵时踩雷：

<figure class="diagram">
<svg viewBox="0 0 860 320" width="100%" role="img" aria-label="列表与矩阵内存引用三模式对比：左为 B=A 别名共享同一外层列表；中为 N=M[:] 浅拷贝仍共享内层子行导致 N[0][0]=9 污染 M；右为列表推导独立构建每行确保完全隔离">
  <defs>
    <marker id="arr-ch8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-ch8-bad" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--bad)"/>
    </marker>
    <marker id="arr-ch8-ok" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--ok)"/>
    </marker>
  </defs>
  <rect x="16" y="16" width="828" height="288" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <!-- Panel 1: B = A Aliasing -->
  <text x="150" y="42" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--bad)">1. 别名赋值 B = A</text>
  <rect x="34" y="64" width="76" height="32" rx="6" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="72" y="85" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">A</text>
  <rect x="34" y="128" width="76" height="32" rx="6" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="72" y="149" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">B</text>
  <rect x="154" y="88" width="112" height="52" rx="8" fill="var(--bad-soft)" stroke="var(--bad)" stroke-width="1.5"/>
  <text x="210" y="111" text-anchor="middle" font-size="12" font-weight="700" fill="var(--bad)">同一 list</text>
  <text x="210" y="130" text-anchor="middle" font-size="11" fill="var(--ink)">[100, 2, 3]</text>
  <line x1="110" y1="80" x2="150" y2="104" stroke="var(--bad)" stroke-width="1.5" marker-end="url(#arr-ch8-bad)"/>
  <line x1="110" y1="144" x2="150" y2="122" stroke="var(--bad)" stroke-width="1.5" marker-end="url(#arr-ch8-bad)"/>
  <rect x="34" y="190" width="232" height="90" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="150" y="214" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">A is B → True</text>
  <text x="150" y="236" text-anchor="middle" font-size="11" fill="var(--muted)">B.sort() 或 B[0] = 100</text>
  <text x="150" y="256" text-anchor="middle" font-size="11" fill="var(--bad)">直接同步改变 A！</text>
  <!-- Divider 1 -->
  <line x1="286" y1="32" x2="286" y2="288" stroke="var(--line)" stroke-dasharray="4 4"/>
  <!-- Panel 2: Shallow Copy N = M[:] -->
  <text x="436" y="42" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--warn)">2. 浅拷贝 N = M[:]（或 [[0]*3]*2）</text>
  <rect x="304" y="64" width="108" height="54" rx="6" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="358" y="84" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">M 外层</text>
  <text x="358" y="106" text-anchor="middle" font-size="11" fill="var(--muted)">[ref0, ref1]</text>
  <rect x="304" y="138" width="108" height="54" rx="6" fill="var(--surface-alt)" stroke="var(--accent)"/>
  <text x="358" y="158" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent)">N 外层(新)</text>
  <text x="358" y="180" text-anchor="middle" font-size="11" fill="var(--muted)">[ref0, ref1]</text>
  <rect x="466" y="76" width="104" height="40" rx="6" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.5"/>
  <text x="518" y="100" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--warn)">共享行0 [9, 0]</text>
  <rect x="466" y="146" width="104" height="40" rx="6" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="518" y="170" text-anchor="middle" font-size="11.5" fill="var(--ink)">共享行1 [0, 0]</text>
  <line x1="412" y1="84" x2="462" y2="94" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arr-ch8-bad)"/>
  <line x1="412" y1="158" x2="462" y2="104" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arr-ch8-bad)"/>
  <line x1="412" y1="106" x2="462" y2="160" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="3 3" marker-end="url(#arr-ch8)"/>
  <line x1="412" y1="176" x2="462" y2="166" stroke="var(--muted)" stroke-width="1.2" stroke-dasharray="3 3" marker-end="url(#arr-ch8)"/>
  <rect x="304" y="210" width="266" height="70" rx="8" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="437" y="234" text-anchor="middle" font-size="11" font-weight="700" fill="var(--warn)">M is N 为 False，但 M[0] is N[0] 为 True</text>
  <text x="437" y="256" text-anchor="middle" font-size="11" fill="var(--ink)">改 N[0][0] = 9 仍污染 M[0][0]！</text>
  <!-- Divider 2 -->
  <line x1="588" y1="32" x2="588" y2="288" stroke="var(--line)" stroke-dasharray="4 4"/>
  <!-- Panel 3: True Independent Matrix -->
  <text x="716" y="42" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--ok)">3. 独立行构建与深拷贝</text>
  <rect x="606" y="64" width="102" height="58" rx="6" fill="var(--ok-soft)" stroke="var(--ok)" stroke-width="1.5"/>
  <text x="657" y="88" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ok)">good 外层</text>
  <text x="657" y="108" text-anchor="middle" font-size="11" fill="var(--ink)">[rowA, rowB]</text>
  <rect x="734" y="64" width="90" height="34" rx="6" fill="var(--surface-alt)" stroke="var(--ok)"/>
  <text x="779" y="85" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--ink)">行A [9, 0, 0]</text>
  <rect x="734" y="114" width="90" height="34" rx="6" fill="var(--surface-alt)" stroke="var(--ok)"/>
  <text x="779" y="135" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--ink)">行B [0, 0, 0]</text>
  <line x1="708" y1="82" x2="730" y2="82" stroke="var(--ok)" stroke-width="1.5" marker-end="url(#arr-ch8-ok)"/>
  <line x1="708" y1="106" x2="730" y2="128" stroke="var(--ok)" stroke-width="1.5" marker-end="url(#arr-ch8-ok)"/>
  <rect x="606" y="168" width="218" height="112" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="715" y="194" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ok)">行A is 行B → False</text>
  <text x="715" y="218" text-anchor="middle" font-size="11" fill="var(--ink)">初始化：[[0]*3 for _ in range(2)]</text>
  <text x="715" y="240" text-anchor="middle" font-size="11" fill="var(--ink)">复制：[row[:] for row in M]</text>
  <text x="715" y="262" text-anchor="middle" font-size="11" fill="var(--muted)">或标准库 copy.deepcopy(M)</text>
</svg>
<figcaption>别名赋值完全共用同一对象；浅拷贝与乘号重复仅复制外层引用；只有逐行新建或 deepcopy 才能彻底隔离二维矩阵。</figcaption>
</figure>

<details class="deep-dive" markdown="1">
<summary>深水推导：[[0] * 3] * 2 为什么会全行同时变化？逐层独立复制公式</summary>

1. **`*` 对嵌套列表的浅复制机制**：在 `[ [0] * 3 ] * 2` 里，内层的 `[0] * 3` 先创建一个包含 3 个整数的列表对象（整数不可变，所以共享 `0` 没问题）；接着外层的 `* 2` **把指向这同一个子列表的引用重复了 2 次**，并没有创建第二个子列表！于是修改 `bad[0][0] = 9` 后，打印出来竟变成了 `[[9, 0, 0], [9, 0, 0]]`。
2. **正确建表与复制**：新建独立网格请用循环逐行 `.append([0] * 3)` 或列表推导 `[[0] * 3 for _ in range(2)]`（每轮循环都执行一次新的 `[0] * 3` 内存分配）；复制已有二维矩阵请用 `[row[:] for row in M]` 或第 12 讲的 `copy.deepcopy(M)`。

</details>

---

## 4. 元组不可变语义、解包与列表选型

**元组（`tuple`）**同样是有序可索引可切片序列，但创建后各个槽位不可重新赋值（`t[0] = 9` 报 `TypeError`）。因此元组只提供两个只读方法：**`count(x)`** 与 **`index(x)`**。使用元组记住三点：

1. **逗号才是定义元组的灵魂**：`(5)` 只是数字 `5`，**`(5,)` 才是单元素元组**；`return a, b` 实质上也是靠逗号构造了一个二元组返回。
2. **解包（Unpacking）与变量交换**：`x, y = (3, 7)` 要求两侧元素个数一致（不匹配报 `ValueError`）；标准无临时变量交换 `a, b = b, a` 就是先打包右值 `(b, a)` 再解包赋给 `a, b`。
3. **如何选择列表 vs 元组**：会增删重排的动态集合（成绩单、购物车）用 **`list`**；天然固定不变的组合（二维坐标 `(x, y)`、RGB 颜色 `(255, 0, 0)`、函数一次性返回多值 `(area, perimeter)`）用 **`tuple`**——元组占用更少内存且向读者明确传达“禁止修改”的语义意图（注意：若元组某槽位内部恰好装着一个列表，该列表本身仍可 `.append()`，即“容器不可变 ≠ 内部对象冻结”）。

```python
# 单元素元组必须带逗号；多返回值解包与变量交换
print(type((5)), type((5,)))       # <class 'int'> <class 'tuple'>
t = (1, 2, 2, 3)
print(t.count(2), t.index(3))      # 2 3

point = (3, 7)
x, y = point                       # 序列解包
x, y = y, x                        # 右侧打包 (y, x) 再解包，无临时变量交换
print(x, y)                        # 7 3
```

| 选型维度 | 列表 `list` | 元组 `tuple` |
| :--- | :--- | :--- |
| **可变性** | 可变，支持增删改重排 | **不可变**，创建后槽位绑定永久固定 |
| **字面量语法** | `[1, 2, 3]`，单元素 `[5]`，空表 `[]` | `(1, 2, 3)`，单元素必加逗号 `(5,)`，空元组 `()` |
| **可用方法** | `append`/`extend`/`insert`/`remove`/`pop`/`sort` 等十余个 | 仅 `count(x)` 与 `index(x)` 两个只读方法 |
| **典型工程用途** | 随程序执行动态变化的集合（数据流水线、矩阵行） | 坐标、RGB 色值、数据库行记录、函数多返回值 |
| **内存与速度** | 预留扩容空间，开销略高 | 内存更紧凑、遍历略快，向团队显式表达“不可变契约” |

<details class="deep-dive" markdown="1">
<summary>深水推导：遍历中删除元素的左移漏删机理与元组“浅冻结”边界</summary>

1. **为什么 `for x in L: if cond(x): L.remove(x)` 必然遗漏连续命中项？** Python 列表底层由连续内存指针数组实现，且 `for` 迭代器内部维护一个从 `0` 递增的游标 `idx`。当在 `idx = 1` 删除元素后，原先 `idx = 2` 的元素立刻向前平移占住 `idx = 1`；但下一轮迭代游标照常自增到 `2`，导致刚移过来的元素被彻底跳过。稳妥方案只有两种：**遍历切片副本 `for x in L[:]:`**，或者**构造满足保留条件的新列表 `[x for x in L if not cond(x)]`**。
2. **元组含可变元素测试**：对于 `t = ([1, 2], "LUT")`，`t[0] = [9]` 会报 `TypeError`（因为试图改写元组槽位指向），但 `t[0].append(3)` 却能顺利把 `t` 变成 `([1, 2, 3], "LUT")`——因为 `t[0]` 的引用身份始终没换。

</details>

---

## 5. 综合实战演练与自检清单

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 计算 3×3 矩阵的每行之和、每列之和与转置矩阵</div>

**问题**：给定 `M = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]`，先输出每行总和与每列总和（提醒清零位置），再生成它的转置矩阵。

```python
M = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# 1. 每行之和：累加器必须在进入内层循环前清零
for r, row in enumerate(M):
    total = 0
    for val in row:
        total += val
    print(f"row {r} sum:", total)

# 2. 每列之和与转置：外层走列号 c，内层走行号 r
T = []
for c in range(len(M[0])):
    col_total = 0
    new_row = []
    for r in range(len(M)):
        col_total += M[r][c]
        new_row.append(M[r][c])
    print(f"col {c} sum:", col_total)
    T.append(new_row)

print("transpose:", T)
```

**追踪与解析**：行和依次 `6, 15, 24`，列和依次 `12, 15, 18`，转置结果为 `[[1, 4, 7], [2, 5, 8], [3, 6, 9]]`。注意 `total = 0` 放在外层循环内部、内层循环外部——若放错到外层之外，每行会把上一行总和累加进去。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 复现 tuple.py 多返回值解包与列表 sorted / sort / 浅拷贝对照</div>

**问题**：编写同时返回矩形面积与周长的函数 `area_and_perimeter(length, width)` 并用解包接收（对比 `tuple.py` 下标取法）；然后追踪 `A = [3, 1, 2]` 经 `sorted()`、别名 `C = A` 及 `A[:]` 切片复制后的独立性。

```python
def area_and_perimeter(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return (area, perimeter)

area, perimeter = area_and_perimeter(3, 4)
print(f"area={area}, perimeter={perimeter}")

A = [3, 1, 2]
B = sorted(A)
C = A
C.sort()
D = A[:]
D[0] = 99
print("A:", A, "B:", B, "D:", D)
print("C is A:", C is A, "D is A:", D is A)
```

**追踪与解析**：输出 `area=12, perimeter=14`；`B = sorted(A)` 生成全新 `[1, 2, 3]`，随后 `C = A; C.sort()` 原地把共享对象 `A` 也排成了 `[1, 2, 3]`（`C is A` 为 `True`），而 `D = A[:]` 是独立浅拷贝（`D is A` 为 `False`），改 `D[0] = 99` 对 `A` 毫无影响。

</div>

### 操作与自检清单

1. **选容器先看可变性**：数据集合后续要增删改选 `list`；固定几元组或函数多值返回选 `tuple`（单元素莫忘逗号 `(x,)`）。
2. **警惕返回 `None` 的方法**：绝不写 `L = L.append(...)` 或 `L = L.sort()`；需要新列表用 `sorted(L)`。
3. **保护原表与二维结构**：传参或局部修改先确认要不要 `L[:]` 副本；新建二维矩阵用列表推导而不是 `[[0] * n] * m`。
4. **验证边界与解包长度**：下标锁定 `0 .. len(L)-1`，删元素遍历副本 `L[:]`，解包变量数与元组长度严格一致。
