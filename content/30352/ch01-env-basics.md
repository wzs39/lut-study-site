---
id: 30352/ch01-env-basics
course_id: '30352'
slug: ch01-env-basics
chapter: 第 1 章 入门：类型、运算与输入输出
order: 1
archetype: stem
quality: migrated
title: ① 环境、变量与数据类型
subtitle: Setup, Variables and Data Types
tldr: 这一讲建立后续所有程序的执行模型：源代码交给解释器逐句执行，名字绑定到对象，类型决定操作含义，print把值格式化为文本
prerequisites:
- 已掌握「编程基础」前面章节核心内容
outcomes:
- 区分.py脚本、交互式提示符与系统终端。
- 对赋值代码写出每一步的名字和值，而不是只猜最终输出。
- 区分int、float、str、bool、NoneType及合法变量名。
- 能修正字符串重复、错误转换与浮点比较三类常见问题。
exam_points:
- tier: warn
  title: 赋值不是数学恒等式：右侧先求值，未初始化名字不能自增
  detail: 赋值不是数学恒等式：右侧先求值，未初始化名字不能自增。
- tier: warn
  title: 引号中的数字仍是字符串，*可能表示重复
  detail: 引号中的数字仍是字符串，*可能表示重复。
- tier: warn
  title: int截断与//向下取整在负数上不同，结果类型也可能不同
  detail: int截断与//向下取整在负数上不同，结果类型也可能不同。
- tier: warn
  title: 浮点等值比较不适合所有近似量，容差应联系问题尺度
  detail: 浮点等值比较不适合所有近似量，容差应联系问题尺度。
- tier: warn
  title: print外观不能代替type检查；None不是字符串"None"
  detail: print外观不能代替type检查；None不是字符串"None"。
- tier: warn
  title: 这些是本讲的学习重点，不意味着已由最新考试大纲逐条确认
  detail: 这些是本讲的学习重点，不意味着已由最新考试大纲逐条确认。
practice:
- id: q1
  prompt: 练1：写一行代码，输出3.7的整数部分（不四舍五入）。
  hint: 区分朝零截断和向下取整。
  answer: '`print(int(3.7))` 输出3，类型是int。3.7//1输出3.0，类型是float；负数时int(-3.7)=-3，-3.7//1=-4.0，因此不能当通用替代。'
- id: q2
  prompt: 练2：哪些变量名合法？2nd、my-var、_tmp、class、total2。
  hint: 检查开头、符号和关键字。
  answer: _tmp与total2合法；2nd以数字开头；my-var解析为减法；class是关键字。my_var合法但不在原候选项内。
- id: q3
  prompt: 练3：把"120"转成整数再乘2，输出结果。
  hint: 先转换再计算，注意字符串重复。
  answer: '`print(int("120") * 2)` 输出240；"120"*2则是字符串120120，运算由操作数类型决定。'
- id: q4
  prompt: 练4：为什么0.1+0.2==0.3为False？
  hint: 想想十进制小数在二进制中是否有限。
  answer: '0.1和0.2不能被通常的二进制浮点精确表示，加法的近似结果与0.3的近似值不同。这不是所有浮点数相加都错误，也不是Python随机计算。


    ```python

    import math

    print(0.1 + 0.2)

    print(math.isclose(0.1 + 0.2, 0.3, rel_tol=1e-9, abs_tol=1e-12))

    ```


    输出0.30000000000000004和True。容差要根据业务尺度选取；接近0时尤其要考虑绝对容差。'
- id: q5
  prompt: 补充训练1：追踪a=10; b=a; a=12后的值。
  hint: 逐条记录名字绑定。
  answer: a=12、b=10。b=a不是建立随a变化的公式；两个名字曾引用相同整数，随后a重新绑定。
- id: q6
  prompt: 补充训练2：为什么int(-2.9)与-2.9//1不等？
  hint: 两种取整方向不同。
  answer: 前者-2，朝零；后者-3.0，朝负无穷且保持float结果类型。先判断数值，再判断类型。
- id: q7
  prompt: 补充训练3：直接int("12.5")可行吗？
  hint: 整数语法与小数语法不是一回事。
  answer: 会抛ValueError。若允许小数并要求截断，可用int(float("12.5"))得12；若要求严格整数输入，应拒绝该字符串，而非静默截断。
glossary:
- en: interpreter / script
  zh: 解释器 / 脚本
  note: python执行.py文件
- en: binding / assignment
  zh: 绑定 / 赋值
  note: a=a+1先计算再绑定
- en: immutable
  zh: 不可变
  note: 整数值本身不被原地增加
- en: conversion / truncation
  zh: 转换 / 截断
  note: int(-3.7)为-3
- en: floating-point / tolerance
  zh: 浮点 / 容差
  note: 近似量比较
sources:
- file: Installing Python 3.13.7 on Windows 11.pdf
  pages: 全讲
  note: ① 环境、变量与数据类型
- file: Installing IDLE-Mod on Windows.pdf
  pages: 全讲
  note: ① 环境、变量与数据类型
- file: The_structure_of_program.pdf
  pages: 全讲
  note: ① 环境、变量与数据类型
- file: Variables.pdf
  pages: 全讲
  note: ① 环境、变量与数据类型
- file: Data_types.pdf
  pages: 全讲
  note: ① 环境、变量与数据类型
- file: type_conversions.pdf
  pages: 全讲
  note: ① 环境、变量与数据类型
- file: New_type_None.pdf
  pages: 全讲
  note: ① 环境、变量与数据类型
---

## 知识精讲

### 1. 从文件到执行

.py保存的是源代码，终端里的python example.py启动解释器运行它。交互窗口中的>>>是提示符，不是代码；复制到文件中会造成语法错误。print与input也不等于终端命令，只有在Python执行环境里才有其语言含义。

```python
print("Hello, Python")
print(2 + 3)
```

第一行输出文字，第二行先计算2+3再输出5。引号界定字符串，不属于输出内容。保存文件不等于运行，运行错误解释器或旧路径也会让结果与编辑内容不一致；先检查文件名、路径与解释器。

### 2. 名字、对象与赋值顺序

赋值先求右侧表达式，再把结果对象绑定到左侧名字。因此x=x+1会先读取旧x；x还未绑定就使用会抛NameError。变量名不是固定类型的存储盒，同名可以重新绑定不同类型，但频繁换类型会让逻辑难以追踪。

```python
a = 3
b = a
a = a + 1
print(a, b)
```

| 执行后 | a | b |
| --- | --- | --- |
| a=3 | 3 | 未绑定 |
| b=a | 3 | 3 |
| a=a+1 | 4 | 3 |

输出4 3。整数不可变；a+1创建计算结果，重新绑定a不使b同步加1。后续学习列表时将看到原地修改与重新绑定的区别。

### 3. 基础类型决定操作

| 类型 | 示例 | 操作含义 |
| --- | --- | --- |
| int | 12、-3 | 整数计算 |
| float | 12.0、1e-3 | 近似实数计算 |
| str | "12" | 文本连接、重复、索引 |
| bool | True、False | 逻辑判断；注意大小写 |
| NoneType | None | 明确表示缺少结果，不等于0或空串 |

```python
print(12 + 3)
print("12" + "3")
print("12" * 3)
print(type(12).__name__, type("12").__name__)
```

依次输出15、123、121212以及int str。"12"+3会抛TypeError；需要先决定是算术加法还是文本拼接，再显式转换。

### 4. 转换不是舍入，也不是任意解析

int(3.7)返回3，int(-3.7)返回-3，都是朝零截断。int("3.7")并不先解析浮点，而是拒绝不符合整数语法的文本。float("3.7")可得到3.7。str(12)生成文本"12"。要保留两位小数的显示属于格式化，不能用int代替。

```python
print(int(-3.7), -3.7 // 1)
print(type(3.7 // 1).__name__)
```

输出-3 -4.0与float。//向负无穷取整，有浮点操作数时结果仍可为浮点；它与int不是同一规则。

### 5. 浮点近似与比较

十进制0.1在二进制中类似十进制1/3，不能用有限位精确表示。相近计算路径可能得到最后几位不同的结果。对于近似测量应使用合适容差；对于必须精确到分的钱款应在明确舍入规则后使用整数最小单位或适当的十进制方案，不能靠“所有float乘100再int”保证正确。

### 6. 命名与错误定位

名字可以含字母、数字、下划线但不能以数字开头，也不能使用class等关键字。total与Total是不同名字；避免用str、list等内置名称覆盖原有功能。NameError表示尚未绑定的名字，TypeError表示操作与类型不符，ValueError常见于格式不符的转换。先读异常类型与指向的源代码行，再检查值和类型。

## 例题：类型与显示分开推导

题目：amount="120"，求它的两倍，再输出数值与类型。先判断原值是str，因此不能直接乘2来完成算术。转换得到int(120)，再乘2得到int(240)，最终由print转成显示文本。

```python
amount = "120"
value = int(amount)
result = value * 2
print(result, type(result).__name__)
```

输出240 int。反例amount*2会得到120120，不报错却违背需求；amount+2则直接抛TypeError。由此可见“能运行”与“算对”是两项检查。

### 例题：负数转换

求int(-3.7)、-3.7//1、str(3)的值和类型。逐项按定义得-3/int、-4.0/float、"3"/str；第三个显示时不带引号，但它仍是文本。不能只看print的外观判断类型。

## 方法清单

1. 确认运行文件、解释器和报错行。
2. 逐行记录每个名字的绑定值与类型。
3. 先判断操作含义，再选择显式转换。
4. 对正数、负数、零和非法文本各试一个例子。
5. 最后检查输出格式，不用格式化掩盖计算错误。
