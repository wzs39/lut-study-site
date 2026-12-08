---
id: 30352/supp-code-examples
course_id: '30352'
slug: supp-code-examples
chapter: 附录 B 环境、项目与代码示例
order: 19
archetype: stem
quality: migrated
title: 补充 · 章节代码示例、项目说明与练习卷
subtitle: Chapter Code Examples, Project Brief and Practice Exam
tldr: 第 1–12 讲按章讲语法，这一讲把 Moodle 各章「Code Examples」文件夹里散落的示例、项目说明页与练习卷集中起来：这些文件考试不直…
prerequisites:
- 已掌握「编程基础」前面章节核心内容
outcomes:
- 正确写出含引号、换行、制表符与反斜杠的字符串，并读懂三引号多行文本
- 用切片完成取子串、步长、倒序与「中间改一个字符」
- 解释缩进错误为什么是 IndentationError，并统一用 4 个空格
- 用 math / random / datetime 三个模块解决圆周、随机与日期计算
- 用 open(..., "a") 追加写文件，并说明与 "w" 的区别
exam_points:
- tier: must
  title: 转义字符与三引号字符串的输出结果 切片三要素（含/不含端点、负步长） 字符串与数字相加的类
  detail: 转义字符与三引号字符串的输出结果 切片三要素（含/不含端点、负步长） 字符串与数字相加的类型错误及三种改法 缩进规则与 IndentationError 的成因 math / random / datetime 的基本调用
- tier: warn
  title: 把 \n 写成 /n ss[-1:-5] 以为能倒取（默认步长为正，结果空串） floor
  detail: 把 \n 写成 /n ss[-1:-5] 以为能倒取（默认步长为正，结果空串） floor/ceil 与 round 混用 randint 与 randrange 端点差异 "w" 当追加用，把数据清空
- tier: warn
  title: 进阶
  detail: 能说清 datetime.replace() 返回新对象而不是修改原对象，以及 timedelta 可跨月/跨年正确进位，说明你理解了「不可变对象 + 运算返回新值」这一 Python 设计。
practice:
- id: q1
  prompt: 练 1 · 读代码说输出 — 课件 example_with_menu.py 的菜单循环里，如果用户输入 4（没有的选项），循环发生什么？输入 Q 退出后程序从哪里继续？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 找到 while True 与 break 的位置 菜单不匹配 → 走 else 分支打印提示，回到循环顶 break 只跳出最近一层循环，循环后是主程序收尾
- id: q2
  prompt: 1. 用一行代码把 `"2026-11-20"` 变成 `"20.11.2026"`（提示：切片 + 拼接）。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: '`s = "2026-11-20"; print(s[8:] + "." + s[5:7] + "." + s[:4])`'
- id: q3
  prompt: 2. 用 random 生成 10 个 1–100 的整数并求平均值（不允许用 statistics 模块）。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 循环 10 次 `random.randint(1,100)` 累加，再除以 10；注意不要用 randrange(1,100) 因为不含 100。
- id: q4
  prompt: 3. 读文件 `vehicles.txt`，把每行按 `;` 分割后打印第二个字段。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: '`with open("vehicles.txt") as f: for line in f: print(line.strip().split(";")[1])`；strip() 去掉行尾换行，否则最后一段会带 \n。'
- id: q5
  prompt: 4. 解释 `open("log.txt","a")` 与 `open("log.txt","w")` 的区别，并说明为什么日志要用前者。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: '"w" 打开即清空，之前内容全丢；"a" 指针在末尾，保留历史。日志需要累积，所以用 "a"。'
- id: q6
  prompt: 补充训练 1 · 同一计算函数如何在CLI与GUI中复用？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: CLI解析argv、GUI读取控件，再把数值传给纯函数；结果由各自界面显示。函数内部不绑定input或控件。
- id: q7
  prompt: 补充训练 2 · 源码注释写“safe eval”是否足够证明安全？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 不足。应审查输入到执行的路径；禁用builtins不应当作完整沙箱，固定运算白名单更合适。
- id: q8
  prompt: 补充训练 3 · 如何复现一个只在某输入出现的故障？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 固定最小输入，记录预期与实际，再逐步删除无关代码；修复后用该输入做回归检查。
glossary:
- en: escape sequence
  zh: 转义序列
  note: \n, \t, \\, \"
- en: triple-quoted string
  zh: 三引号字符串
  note: '''''''...'''''' 可跨行'
- en: slicing
  zh: 切片
  note: s[start:stop:step]
- en: negative step
  zh: 负步长
  note: s[::-1] 倒序
- en: concatenation
  zh: 拼接
  note: '"a" + "b"'
- en: type conversion
  zh: 类型转换
  note: str(5), int("5")
- en: indentation
  zh: 缩进
  note: 同一代码块空格数一致
- en: IndentationError
  zh: 缩进错误
  note: 多缩进导致 unexpected indent
- en: module
  zh: 模块
  note: import math
- en: floor / ceil
  zh: 向下/向上取整
  note: floor(5.9)=5, ceil(5.1)=6
- en: seed
  zh: 随机种子
  note: random.seed(42)
- en: timedelta
  zh: 时间间隔
  note: today + timedelta(days=30)
- en: append mode
  zh: 追加模式
  note: open(path, "a")
sources:
- file: example1.py
  pages: 08_Chapter 2/1_Chapter 2 Code Examples
  note: 第 1 节 转义、换行、制表符
- file: example2.py
  pages: 同上
  note: 第 2 节 三引号多行文本
- file: example3.py
  pages: 同上
  note: 第 4 节 拼接与 str() 转换
- file: example4.py / example5.py
  pages: 同上
  note: 第 3 节 切片、步长、倒序与改字
- file: example6.py
  pages: 同上
  note: 第 4 节 print 的 sep 参数
- file: Example6.py
  pages: 09_Chapter 3/1_Chapter 3 Code Examples
  note: 第 5 节 缩进错误
- file: Example9.py
  pages: 同上
  note: 第 5 节 三路分支
- file: L8E2.py
  pages: 14_Chapter 8/1_Chapter 8 Code Examples
  note: 第 6 节 math 常量与取整
- file: L8E3.py / L8E4.py
  pages: 同上
  note: 第 6 节 random 三函数与 seed
- file: L8E5.py
  pages: 同上
  note: 第 7 节 datetime 与 timedelta
- file: append.py
  pages: 13_Chapter 7/1_Chapter 7 Code Examples
  note: 第 8 节 追加写文件
- file: 2_Project instructions Car rental management system.html
  pages: 38_Project work
  note: 第 9 节 项目要求与实现步骤
---

### 1. 字符串里的转义：example1.py

双引号字符串里要出现双引号，必须写成 `\"`；单引号字符串里出现单引号写 `\'`。反斜杠本身要写两次 `\\`，换行是 `\n`，制表符是 `\t`。

```python
print("Sam says, \"Hello!\"")
print('Timmy\'s balloon is red.')
print("This string\nspans multiple\nlines.")
print("Here is a backslash: \\")
print("1.\tShark\n2.\tShrimp\n10.\tSquid")
```

最后一行用 `\t` 对齐、`\n` 换行，输出就是一个两列清单。考试里常见的坑是把 `\n` 写成 `/n`（斜杠方向错），或忘记转义导致引号提前结束字符串。

> **读法**：\t= tab（制表），\n= newline（换行），\\= 一个反斜杠。记忆：反斜杠是「转义开关」，要输出开关本身就得按两次。

### 2. 三引号与多行文本：example2.py

三个引号（`'''` 或 `"""`）包住的字符串可以跨行，换行符会原样保留，常用于打印标题框、长段说明、SQL 语句。

```python
text = '''
=======================================
|                                     |
|    Introduction to Programming      |
|    for international programs       |
|                                     |
=======================================
'''
print(text)
```

要点：三引号内的缩进也会成为字符串内容；想让边框对齐，等号与竖线的数量必须逐字符数清楚。

### 3. 切片：example4.py 与 example5.py

切片语法 `s[start:stop:step]`：含 start、不含 stop，step 为负表示倒着取。

| 表达式 | 结果 | 含义 |
| --- | --- | --- |
| ss[2:13] | ink your mi | 从下标 2 到 12（含 2 不含 13） |
| ss[2:13:2] | ikyu i | 同区间，每隔一个取（下标 2, 4, 6, 8, 10, 12） |
| ss[::] | Drink your milk! | 整串副本 |
| ss[::-1] | !klim ruoy knirD | 倒序 |
| ss[-1:-5] | (空串) | 默认步长为正，起点在终点右侧 → 取不到 |
| ss[-1:-5:-1] | !kli | 步长为负才能从右往左取 |

example5.py 用切片修一个拼错的单词：把 `progsamming` 拆成 `prog` + `amming`，中间补 `r`，得到 `programming`。

```python
word = "progsamming"
begin = word[:4]      # prog
end = word[5:]        # amming
print(begin + "r" + end)   # programming
```

> **易错**：切片不会报越界：s[0:100]只取到末尾。真正会报错的是用下标访问，如s[100]→ IndexError。

### 4. 拼接与类型：example3.py

字符串相加是「拼接」，不会自动加空格；字符串与数字相加会抛 TypeError，必须先 `str()`。

```
word3 = "Hello" + "World"          # HelloWorld
word3 = "Hello" + " " + "World"    # Hello World
number = 5
combination = str(number) + "Stars"  # 5Stars
```

反过来把字符串变数字用 `int()` / `float()`，这也是 `input()` 之后必须做的转换。

### 5. 缩进与代码块：Example6.py、Example9.py

Python 用缩进表示「哪些行属于同一个块」，同一块必须空格数一致。示例里第二行多缩进，运行会得到 `IndentationError: unexpected indent`。

```python
if 5 > 2:
    print("Five is greater than two!")
    print("Five is greater than two!")
```

Example9.py 是「正数 / 零 / 负数」三路分支的标准写法，注意 `elif` 的条件顺序与 `float(input(...))` 的转换：

```python
num = float(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num == 0:
    print("Zero")
else:
    print("Negative number")
```

> **易错**：不要混用 Tab 与空格；编辑器里看起来对齐，Python 仍可能报 TabError。统一 4 个空格最稳。

### 6. math 与 random：L8E2.py–L8E4.py

`math` 提供常量与标量函数：`math.pi`、`math.floor`、`math.ceil`、`math.exp`、`math.sqrt`。注意 `floor` 向下取整、`ceil` 向上取整，两者都不是四舍五入（四舍五入是 `round()`）。

```python
import math

radius = 5
print(2 * math.pi * radius)        # 31.4159...
print(math.floor(5.9))             # 5
print(math.ceil(5.1))              # 6
print(1000 * math.exp(0.05 * 3))   # 连续复利终值
```

`random` 三个常用函数：`randrange(start, stop, step)` 取范围内按步长的整数，`randint(a, b)` 含两端，`choice(seq)` 从序列随机取一个。

```python
import random

random.randrange(0, 11, 2)   # 0,2,4,6,8,10
random.randint(1, 6)         # 1..6 含端点
random.choice(["apple", "banana", "cherry"])
```

L8E4.py 用 `random.seed(42)` 固定随机序列，便于复现实验结果；这在不允许使用外部库的作业里很实用。

### 7. datetime 与 timedelta：L8E5.py

`datetime.now()` 取当前时间；`replace(hour=9, minute=0)` 复制出一个改过时分的新对象（原对象不变）；`timedelta(days=30)` 表示时间间隔，可直接与 datetime 相加。

```python
from datetime import datetime, timedelta

today = datetime.now()
print(today.replace(hour=9, minute=0))
print(today + timedelta(days=30))
```

项目里从文本读日期用 `datetime.strptime(s, "%d.%m.%Y")`，写回文本用 `strftime("%d.%m.%Y")`；这是「文本 ↔ 日期」的唯一可靠通道。

### 8. 追加写文件：append.py

`open(path, "a")` 在文件末尾追加，不覆盖原内容；`"w"` 会清空重写。追加常用于日志，每次写一行并自己补 `\n`。

```
file = open("test.txt", "a")
file.write("This is the text to append.\n")
file.close()
```

更安全的写法是 `with open(...) as f:`，异常时也会自动关闭文件。

### 9. 项目说明与练习卷

《2_Project instructions: Car rental management system》要求写一个菜单式租车管理系统，只用课程学过的语法：`print`、`input`、`def`、`while` 菜单、`for` 遍历列表、文件读写、`datetime`。系统依赖四个文本文件（车辆、客户、租赁记录等），每次操作后写回，直到用户选择退出。

1. 先跑通 project_work_concepts.py（待办清单示例），确认菜单循环与文件读写能配合
2. 确定四个文件的字段与分隔符，并写一个读入函数、一个写回函数
3. 把每个菜单项写成一个函数，主循环只负责分发
4. 金额用向上取整（math.ceil）避免少收，日期用 strptime/strftime 统一格式
5. 提交前用一组手工数据走完整流程：新增 → 修改 → 删除 → 退出后重新读入

`practice_exam.png` 是练习卷截图（无文字层），只能作为题型参考：读代码写输出、补全函数、找错、文件读写小综合。不要把它当作正式考试范围。

### 过程精讲：从阅读代码到证据式调试

读示例先写输入/输出契约，再逐行记录状态，最后构造最小反例。代码包是学习对象，不保证每个示例具备生产级异常处理。11月27日Chapter12把同一计算任务搬到CLI、Tkinter与Flask，适合比较入口差异与共同的纯计算核心。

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

输出boundary rejected。能正常运行一个样例不等于满足全部需求；至少覆盖正常输入、边界输入和失败路径，再对照源任务的语法范围。

> **自测方式**：先遮住输出，按语句写下状态变化，再运行验证；出现差异时先检查类型、边界与副作用。

## 例题 1：读代码写输出

<div class="worked-example" markdown="1">
<div class="example-label">ss = "Drink your milk!"，写出 print(ss[2:13:2]) 与 print(ss[::-1]) 的结果。</div>

先标下标：s[0]=D, 1=r, 2=i … 10=空格, 11=m, 12=i, 13=l… 逐字符写出来再切片，别心算。

`ss[2:13]` = `ink your mi`（含 2 不含 13）；再每隔一个取（下标 2, 4, 6, 8, 10, 12）→ `ikyu i`。

`ss[::-1]` 从末尾倒着取全部 → `!klim ruoy knirD`。

## 例题 2：修 bug

<div class="worked-example" markdown="1">
<div class="example-label">下面代码为什么报错？print("Total: " + 5)</div>

字符串只能与字符串相加，5 是 int，Python 不做隐式转换，抛 TypeError。

</div>

改法一：`print("Total: " + str(5))`；改法二：`print("Total:", 5)`（print 的逗号会自动加空格）；改法三：f-string `print(f"Total: {5}")`。

## 例题 3：缩进错误

<div class="worked-example" markdown="1">
<div class="example-label">if x > 0: 下一行缩进 4 空格，再下一行缩进 8 空格，会发生什么？</div>

第二行属于 if 块，第三行缩进更多却没有新的块语句（如 if/for/def），Python 报 `IndentationError: unexpected indent`。

</div>

修法：同一块统一 4 空格；需要嵌套就明确写出内层语句。

</div>

## 方法清单

1. 写字符串前先决定用单引号还是双引号，再决定哪些字符要转义
2. 切片前把下标逐字符标出来，负步长单独验证一次
3. 遇到 TypeError 先看两边类型，不要先怀疑语法
4. 缩进统一 4 空格，粘贴代码后检查是否混入 Tab
5. 用模块前先 import，函数名前带模块名（math.floor）
6. 文件操作优先 with open，追加用 "a"，重写才用 "w"
