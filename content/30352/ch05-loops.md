---
id: 30352/ch05-loops
course_id: '30352'
slug: ch05-loops
chapter: 第 4 章 循环
order: 5
archetype: stem
quality: migrated
title: ⑤ 循环与迭代
subtitle: Loops and Iteration
tldr: 前置：条件、变量与字符串
prerequisites:
- 已掌握「编程基础」前面章节核心内容
outcomes:
- 前置：条件、变量与字符串。学完能为重复任务选择for/while，手工展开range，明确累加/累乘初值，写出循环不变量与终止条件，区分break和continue，并正确处理空序列、哨兵和全负统计。
- 本讲对应官方Chapter4；函数化例子用于隔离可测试逻辑，函数语法在下一讲继续展开。
exam_points:
- tier: warn
  title: 循环可能零次执行，不在循环后依赖尚未绑定的循环内变量
  detail: 循环可能零次执行，不在循环后依赖尚未绑定的循环内变量。
- tier: warn
  title: 累加0、累乘1，边界应包括n时使用n+1
  detail: 累加0、累乘1，边界应包括n时使用n+1。
- tier: warn
  title: 哨兵先判断，空数据不能伪装成0
  detail: 哨兵先判断，空数据不能伪装成0。
- tier: warn
  title: continue前必须保证必要的状态推进
  detail: continue前必须保证必要的状态推进。
- tier: warn
  title: break只退最近循环，嵌套次数按范围求和
  detail: break只退最近循环，嵌套次数按范围求和。
- tier: warn
  title: 循环不变量说明正确性，终止论证说明会停，二者缺一不可
  detail: 循环不变量说明正确性，终止论证说明会停，二者缺一不可。
practice:
- id: q1
  prompt: 打印 1 到 30 之间所有能被 3 整除但不能被 6 整除的数。
  hint: 先列出候选倍数，再排除6的倍数。
  answer: "```python\nfor n in range(1, 31):\n    if n % 3 == 0 and n % 6 != 0:\n        print(n)\n```\n\n依次输出3、9、15、21、27。右边界31才包括30；30虽然在输入域内，但因能被6整除而排除。也可遍历range(3,31,3)再筛。"
- id: q2
  prompt: 求 n! （n 由用户输入），并说明循环变量从哪里开始、到哪里结束。
  hint: 乘法单位元是1；循环应包含n。
  answer: "```python\ndef factorial(n):\n    if not isinstance(n, int) or isinstance(n, bool) or n < 0:\n        raise ValueError(\"expected a non-negative integer\")\n    result = 1\n    for i in range(1, n + 1):\n        result *= i\n    return result\n\nprint(factorial(0), factorial(1), factorial(5))\n```\n\n交互运行时，在定义函数后读取用户输入；捕获非法整数文本或负数：\n\n```python\ntry:\n    n = int(input(\"non-negative integer: \"))\n    print(factorial(n))\nexcept ValueError:\n    print(\"Invalid input: expected a non-negative integer\")\n```\n\n输出1 1 120。完成第i次更新后result=i!，初始0!为1；每次乘下一个整数保持不变量。range(1,n+1)对n=0为空，返回1，负数则先拒绝。bool是int子类但本契约不将True当1处理。"
- id: q3
  prompt: 统计一个字符串里元音字母（a e i o u）的个数，大小写都要算。
  hint: 先把输入大小写归一化，再逐字符计数。
  answer: "```python\ndef count_vowels(text):\n    count = 0\n    for ch in text.lower():\n        if ch in \"aeiou\":\n            count += 1\n    return count\n\nprint(count_vowels(\"AbC E\"), count_vowels(\"\"))\n```\n\n输出2 0。不变量：每处理一个前缀，count等于该前缀内指定五个ASCII元音的数量。y、ä等不计入，除非题目另定义；空串执行零轮得到0。"
- id: q4
  prompt: 打印 5 行「金字塔」： * *** ***** ******* *********
  hint: 第row行前导空格height-row，星号2*row-1。
  answer: "```python\ndef pyramid(height):\n    if not isinstance(height, int) or isinstance(height, bool) or height < 0:\n        raise ValueError(\"expected a non-negative integer height\")\n    lines = []\n    for row in range(1, height + 1):\n        spaces = \" \" * (height - row)\n        stars = \"*\" * (2 * row - 1)\n        lines.append(spaces + stars)\n    return lines\n\nfor line in pyramid(5):\n    print(line)\n```\n\n五行星号数为1、3、5、7、9，前导空格为4、3、2、1、0。height=0返回空列表、不输出行；负高度非法。这里只需一层循环与字符串重复，不必无目的嵌套。"
- id: q5
  prompt: 反复读入整数，直到读入 0；输出其中最大值与最小值（不考虑 0）。
  hint: 哨兵要先判断，最大最小从首个有效值初始化。
  answer: "```python\ndef bounds_before_zero(values):\n    smallest = largest = None\n    for value in values:\n        if value == 0:\n            break\n        if smallest is None:\n            smallest = largest = value\n        else:\n            if value < smallest:\n                smallest = value\n            if value > largest:\n                largest = value\n    return smallest, largest\n\nprint(bounds_before_zero([4, -2, 9, 0, 100]))\nprint(bounds_before_zero([0]))\n```\n\n输出(-2,9)与(None,None)。先遇0就停止，不统计0和后面的100；首项就是0或输入序列为空，都无有效样本。交互式输入可在循环中读int(input())并复用同样的更新规则，但必须约定EOF与格式错误如何处理。"
- id: q6
  prompt: 补充训练 1 · 累乘从result=0开始为什么永远得0？
  hint: 0乘任何数都还是0。
  answer: 累乘初值必须用乘法单位元1；例如n=3应逐步1→1→2→6。若初值0，则不变量从开始就错误，后面每次乘法都无法恢复。
- id: q7
  prompt: '补充训练 2 · 找出 while n>0: print(n) 不能结束的原因。'
  hint: 寻找让条件最终为假的状态更新。
  answer: "```python\nn = 3\nwhile n > 0:\n    print(n)\n    n -= 1\n```\n\n输出3、2、1。变式量n为正整数，每轮严格减1且有下界，因此有限步终止。没有n-=1时条件永远为真；初值n≤0则执行零轮。"
- id: q8
  prompt: 补充训练 3 · 输入首项就是哨兵0，应返回最大值0吗？
  hint: 0是控制信号，不能冒充有效最大值。
  answer: 不返回最大值0，应报告无数据或用None。若有效数据可能全负，初始化最大值0也会错误；首个有效值初始化同时覆盖全负、全正和单元素情况。
glossary:
- en: iteration / iterable
  zh: 一次循环体执行 / 可逐项取得元素的对象
  note: 一次循环体执行 / 可逐项取得元素的对象
- en: accumulator / identity
  zh: 累积状态 / 加法0、乘法1
  note: 累积状态 / 加法0、乘法1
- en: invariant / variant
  zh: 每轮保持关系 / 严格趋向出口的进展量
  note: 每轮保持关系 / 严格趋向出口的进展量
- en: sentinel / termination
  zh: 控制性停止信号 / 最终结束
  note: 控制性停止信号 / 最终结束
- en: nested / inner loop
  zh: 嵌套 / break实际退出的最近循环
  note: 嵌套 / break实际退出的最近循环
sources:
- file: Chapter 4 - Part 1 - Loop Theory.pdf
  pages: 全讲
  note: ⑤ 循环与迭代
- file: Chapter 4 - Part 2 - For Loop.pdf
  pages: 全讲
  note: ⑤ 循环与迭代
- file: Chapter 4 - Part 3 - While Loop.pdf
  pages: 全讲
  note: ⑤ 循环与迭代
- file: Chapter 4 - Part 4 - Controlling Loops.pdf
  pages: 全讲
  note: ⑤ 循环与迭代
- file: Chapter 4 - Part 5 - Nested For.pdf
  pages: 全讲
  note: ⑤ 循环与迭代
- file: 10_Chapter 4_1_Chapter 4 Code Examples_L4E1.py
  pages: 全讲
  note: ⑤ 循环与迭代
- file: 10_Chapter 4_1_Chapter 4 Code Examples_L4E7.py
  pages: 全讲
  note: ⑤ 循环与迭代
---

## 知识精讲

### 1. for枚举对象，while重复检验状态

for适合对已知有限序列的每项处理一次，while适合根据状态决定是否继续。选择不取决于代码看起来长短。for逐项拿到元素，不自动给你索引；需要位置时可用range(len(...))或后续学习enumerate。

```python
text = "CPU"
for character in text:
    print(character)

count = 3
while count > 0:
    count -= 1
print(count)
```

先分行输出C、P、U，最后输出0。空字符串的for执行零次；while进入前条件就为假也执行零次。

### 2. range是半开整数序列

range(start,stop,step)不包含stop；step省略为1，不能为0。正步长需要start<stop才非空，负步长需要start>stop。range(1,101)覆盖1到100，range(11,0,-2)覆盖11、9、7、5、3、1；stop不包含不等于“永远少一个数”，应按方向列出位置。

```python
print(list(range(1, 6)))
print(list(range(5, 0, -2)))
print(list(range(5, 0)))
```

输出[1,2,3,4,5]、[5,3,1]与[]。range不是事先创建全部元素的列表；这里list仅为展示其内容。极大范围即使可表示，迭代仍需要相应时间。

### 3. 用循环不变量解释为什么算对

不变量是“在每次进入循环检查点都成立”的关系。求1到n的和：进入处理i之前，total已经等于1到i-1的和；执行total+=i后变成1到i的和，正好为下一轮建立条件。初始化、保持、结束后三步组成证明，不只展示一个样例输出。

```python
n = 4
total = 0
for i in range(1, n + 1):
    total += i
print(total)
```

| 完成的i | 更新后total | 含义 |
| --- | --- | --- |
| 尚未开始 | 0 | 空前缀之和 |
| 1 | 1 | 1 |
| 2 | 3 | 1+2 |
| 3 | 6 | 1+2+3 |
| 4 | 10 | 1+2+3+4 |

### 4. 终止性是另一项证明

算对每一步不等于程序会停。有限range自然耗尽；while需说明某个有下界的整数进展量每次减小，或外部输入最终提供出口。while True等待用户输入哨兵并无无条件终止保证，只能说“若最终读到哨兵则结束”。应区分逻辑上的终止证明与依赖环境的退出条件。

<figure class="diagram">
<svg aria-label="while控制流：初始化，检查条件，真则执行更新再回到检查，假则结束；continue跳过本轮余下代码，因此更新必须不会被跳过" height="300" role="img" style="max-width:100%;height:auto" viewbox="0 0 720 300" width="720" xmlns="http://www.w3.org/2000/svg"><title>循环的条件、进展与出口</title><g fill="none" stroke="currentColor" stroke-width="2"><rect height="55" rx="8" width="200" x="30" y="22"></rect><rect height="55" rx="8" width="200" x="30" y="120"></rect><rect height="55" rx="8" width="320" x="350" y="120"></rect><rect height="55" rx="8" width="320" x="350" y="230"></rect><rect height="55" rx="8" width="200" x="30" y="230"></rect><path d="M130 77v43m100 27h120m160 28v55m-160 27H280V95H130v25m0 55v55"></path></g><g fill="currentColor" font-size="17" text-anchor="middle"><text x="130" y="56">初始化状态</text><text x="130" y="154">检查条件</text><text x="510" y="154">真：执行本轮计算</text><text x="510" y="264">更新状态，保证向出口前进</text><text x="130" y="264">假：结束循环</text></g></svg>
<figcaption>循环每次先检查，再决定是否执行。while可能执行零次；图中回线对应下一轮条件检查。break直接退出最近的循环；continue也回到检查，但不会替你执行被跳过的更新。</figcaption>
</figure>

### 5. 哨兵读取必须先识别控制输入

源L4E4.py使用字符串"-1"结束输入，再把其他文本转float判断及格；PDF用quit作说明，这只是示例约定差异。若先float再检查quit，就会先抛ValueError。本站练习用0作整数哨兵；哨兵不计入统计。输入结束EOF也应有明确策略，而不是无限等待。

### 6. break与continue：出口和跳过

break结束最近一层循环，随后执行循环之后的语句；continue只跳过当前轮剩余部分。while里把进展更新放在continue之后可能导致永远不更新。嵌套循环内break只退内层，不会自动退出整个搜索。

```python
n = 0
while n < 5:
    n += 1
    if n % 2 == 0:
        continue
    print(n)
```

输出1、3、5。n+=1先于continue，因此每轮都向5推进。若跳过的是读入下一项的语句，同样可能反复处理旧数据。

### 7. 嵌套循环按实际迭代数分析

源L4E7.py外层i=1到9，每行内层j=1到i，共1+2+…+9=45项，不是81项。若每层都独立跑n次才是n²次；嵌套不等于一定错误，遍历矩阵本就需要两层。原课件说while通常不嵌套是教学建议，不是Python语法限制。

### 8. 对照代码，不从文件名推断行为

控制循环PDF有“从给定数递增直到可被13整除”的描述，但实际L4E5.py每轮重新input，直到用户提供13的倍数。两者输入次数和终止依据不同。读代码时应以实际赋值与更新位置为证据，先写轨迹再概括功能。

## 完整例题：寻找不小于起点的13倍数

这里实现PDF文字描述的递增版本，不是源L4E5.py的反复输入版本。输入整数start，目标是最小的n≥start且n%13==0。

```python
def next_multiple_of_13(start):
    n = start
    while n % 13 != 0:
        n += 1
    return n

print(next_multiple_of_13(14), next_multiple_of_13(26), next_multiple_of_13(-14))
```

输出26、26、-13。不变量：n≥start，且之前跳过的每个整数均不是13倍数。进展量可选(-n)%13，初始在0到12之间，每次非零迭代恰好减1；因此最多12次增量后结束。起点本身可整除则零次执行，仍应返回起点。

### 例题：嵌套循环计数

```python
items = 0
for i in range(1, 10):
    for j in range(1, i + 1):
        items += 1
print(items)
```

输出45。打印表格时把换行放在内层循环之后、外层循环之内，才能每个i一行。

## 方法清单

1. 定义有效输入、空数据和停止信号。
2. 选择枚举型for或条件型while。
3. 写初值、不变量与每轮更新。
4. 说明耗尽或终止所依据的进展。
5. 手工追踪0次、1次和多次循环。
6. 检查break/continue是否跳过必要更新。
7. 对空序列、全负、单值和哨兵首项做测试。
