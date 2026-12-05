---
id: 30352/ch02-operators-io
course_id: '30352'
slug: ch02-operators-io
chapter: 第 1 章 入门：类型、运算与输入输出
order: 2
archetype: stem
quality: migrated
title: ② 运算符、输入输出与 f-string
subtitle: Arithmetic, Booleans, Input/Output and f-strings
tldr: 前置：第一讲的str/int/float、赋值与类型转换
prerequisites:
- 已掌握「编程基础」前面章节核心内容
outcomes:
- 前置：第一讲的str/int/float、赋值与类型转换。本讲要能追踪输入→转换→校验→计算→显示，解释负数商余，独立选择/与//，使用比较和短路保护危险操作，并把格式化与内部数值分开。
- 本站按主题组织；原文件分别标有Chapter1、2、3，不能将本站第二讲等同官方Chapter2全部内容。
exam_points:
- tier: warn
  title: /永远不是“看能否除尽再决定类型”
  detail: /永远不是“看能否除尽再决定类型”。
- tier: warn
  title: 负数整除与int截断不同，余数必须联动验算
  detail: 负数整除与int截断不同，余数必须联动验算。
- tier: warn
  title: 乘方右结合，负号与括号改变意义
  detail: 乘方右结合，负号与括号改变意义。
- tier: warn
  title: input返回str，格式化输出也返回str
  detail: input返回str，格式化输出也返回str。
- tier: warn
  title: 短路顺序写反会先发生零除；先写保护条件
  detail: 短路顺序写反会先发生零除；先写保护条件。
- tier: warn
  title: 百分比格式已经乘100，勿重复放大
  detail: 百分比格式已经乘100，勿重复放大。
practice:
- id: q1
  prompt: 练 1 写两行代码：读入两个整数并输出它们的商与余数。
  hint: 先确定要的是整除商，不是实数商。
  answer: "满足题面“两行”的最小版：契约是用户依次输入两个合法整数，第二个整数非0。\n\n```python\na = int(input()); b = int(input())\nprint(a // b, a % b)\n```\n\n下面另列增加零除检查的版本，不受两行限制；输入转换仍假定合法整数文本。\n\n```python\na = int(input(\"a: \"))\nb = int(input(\"b: \"))\nif b == 0:\n    print(\"Invalid divisor\")\nelse:\n    print(a // b, a % b)\n```\n\n最小版用分号将两次读取放在第一行，第二行输出；检查版在计算前拒绝零除。输入17和5输出3 2；输入-17和5输出-4 3；输入0和5输出0 0。输入abc时int转换会抛ValueError，异常处理见第11讲。"
- id: q2
  prompt: 练 2 把 0.876 输出为百分号形式，保留 1 位小数。
  hint: 百分比格式自动乘100。
  answer: '```python

    x = 0.876

    print(f"{x:.1%}")

    ```


    输出87.6%。.1规定显示小数位；%负责比例转百分数和百分号。不要先x*100再用%格式，否则会放大100倍。原变量仍为0.876。'
- id: q3
  prompt: 练 3 不运行代码，说出 17 // 5 、 17 % 5 、 -17 % 5 的值。
  hint: 先求向下取整的商，再用恒等式求余数。
  answer: '```python

    print(17 // 5, 17 % 5, -17 % 5)

    assert -17 == (-17 // 5) * 5 + (-17 % 5)

    ```


    输出3 2 3。负数情况商为-4，所以余数是-17-(-4)*5=3；不是C等语言可能采用的朝零商规则。'
- id: q4
  prompt: 练 4 写一个表达式：判断一个整数 n 既是偶数又大于 10。
  hint: 分别写两项条件，用and连接。
  answer: '```python

    n = 12

    print(n % 2 == 0 and n > 10)

    ```


    12为True，10为False，11为False。and连接的是判断；n%2==0表示偶数。不要写n%2==0 and >10，因为比较符右侧缺操作数。'
- id: q5
  prompt: 补充训练 1 · 求 -17//5、-17%5，并验算。
  hint: 用a=q*b+r反查，不只记答案。
  answer: -17//5=-4，-17%5=3；(-4)*5+3=-17。余数非零时与除数同号。若换成除数-5，商和余数要重新计算。
- id: q6
  prompt: 补充训练 2 · x=1/3，显示为0.33后，x是否等于0.33？
  hint: 格式化生成字符串，未重新赋值给x。
  answer: '```python

    x = 1 / 3

    shown = f"{x:.2f}"

    print(shown, x == 0.33, type(shown).__name__)

    ```


    输出0.33 False str。原浮点数近似1/3，显示值只有两位小数。不能把已格式化的文本当作内部精确数值继续计算。'
- id: q7
  prompt: 补充训练 3 · 读取两整数做除法，需要检查哪些错误？
  hint: 按读取、转换、计算、显示逐层列错。
  answer: 输入文本不符合整数语法会抛ValueError；除数为0会抛ZeroDivisionError；选择/得到float商，选择//得到向下取整商。若要求商与余数还需%，输出阶段再决定分隔和小数位。失败输入不能伪装成结果0。
glossary:
- en: floor division / remainder
  zh: 向下取整商 / 配套余数
  note: 向下取整商 / 配套余数
- en: precedence / associativity
  zh: 优先级 / 同级结合方向
  note: 优先级 / 同级结合方向
- en: short circuit
  zh: 结果已确定时不再求右侧
  note: 结果已确定时不再求右侧
- en: format specifier
  zh: 冒号后的显示格式说明
  note: 冒号后的显示格式说明
- en: conversion / validation
  zh: 语法转换 / 业务有效性检查
  note: 语法转换 / 业务有效性检查
sources:
- file: Arithmetic_operations.pdf
  pages: 全讲
  note: ② 运算符、输入输出与 f-string
- file: Bool.pdf
  pages: 全讲
  note: ② 运算符、输入输出与 f-string
- file: Boolean_operators.pdf
  pages: 全讲
  note: ② 运算符、输入输出与 f-string
- file: Input_output.pdf
  pages: 全讲
  note: ② 运算符、输入输出与 f-string
- file: F-strings.pdf
  pages: 全讲
  note: ② 运算符、输入输出与 f-string
- file: Build_in_functions.pdf
  pages: 全讲
  note: ② 运算符、输入输出与 f-string
- file: String_methods.pdf
  pages: 全讲
  note: ② 运算符、输入输出与 f-string
---

## 知识精讲

### 1. 运算符先决定数学含义

| 写法 | 含义 | 关键边界 |
| --- | --- | --- |
| +、-、* | 加减乘 | 含float一般得到float；字符串的+、*意义不同 |
| / | 实数除法 | 9/3是3.0，整数操作数也不例外 |
| // | 向负无穷取整的商 | -3//2=-2，而不是-1 |
| % | 与整除配套的余数 | a=(a//b)*b+a%b，b不能为0 |
| ** | 乘方 | 2**-1=0.5，不能断言两个int总返回int |

原Arithmetic_operations.pdf第2页对整数运算返回int的概括不能覆盖后面介绍的/与负指数；本讲将这些例外放在表内，避免规则互相冲突。

```python
print(9 / 3, 9 // 3, 5.0 // 2)
print(-3 // 2, -3 % 2, 2 ** -1)
```

两行分别输出3.0 3 2.0和-2 1 0.5。对整数整除可用商余恒等式验算；浮点余数也能计算，但受二进制近似影响，不宜用精确相等去验证任意小数计算。

### 2. 优先级与求值轨迹

括号优先，乘方比乘除强，乘除与整除取余同级，加减更低。同级多数从左到右，但乘方右结合：2**3**2等于2**(3**2)=512。-2**2等于-(2**2)=-4，(-2)**2才是4。乘方右侧可以直接使用负号，如2**-3=0.125。遇到不直观表达式就写括号，不能把“同级从左到右”套用到所有运算符。

```python
print(4 / 2 * 2 ** 3 - 2)
print(2 ** 3 ** 2, -2 ** 2, (-2) ** 2)
```

首式先乘方得8，再算4/2=2.0、2.0*8=16.0、减2得14.0。第二行512 -4 4。

### 3. input与输出是两条边界

input去掉本次提交末尾的换行，返回str；不自动推断整数。int(" 17 ")可解析两侧空白，但int("17.0")不可。float("1,5")不会按本地小数逗号解释。先定义允许的输入语法，再决定转换；转换失败不应继续计算。

<figure class="diagram">
<svg aria-label="输入处理流程：字符串、数值转换、检查零除、计算、格式化输出" height="132" role="img" style="max-width:100%;height:auto" viewbox="0 0 760 132" width="760" xmlns="http://www.w3.org/2000/svg"><title>输入到输出的五个阶段</title><g fill="none" stroke="currentColor" stroke-width="2"><rect height="64" rx="8" width="126" x="8" y="30"></rect><rect height="64" rx="8" width="126" x="160" y="30"></rect><rect height="64" rx="8" width="126" x="312" y="30"></rect><rect height="64" rx="8" width="126" x="464" y="30"></rect><rect height="64" rx="8" width="136" x="616" y="30"></rect><path d="M134 62h26m126 0h26m126 0h26m126 0h26"></path></g><g fill="currentColor" font-size="16" text-anchor="middle"><text x="71" y="59">input：str</text><text x="71" y="82">“17”、 “5”</text><text x="223" y="59">int 转换</text><text x="223" y="82">17、5</text><text x="375" y="59">检查除数</text><text x="375" y="82">非零才继续</text><text x="527" y="59">计算 //、%</text><text x="527" y="82">3、2</text><text x="684" y="59">格式化 / print</text><text x="684" y="82">显示文本</text></g></svg>
<figcaption>图示阅读方向从左到右。转换失败或除数为零时应停止主计算路径并反馈错误；图形不表示input自动完成数值解析。</figcaption>
</figure>

### 4. 比较、布尔值与短路

==比较是否相等，=执行赋值。范围可写0<=x<=100；检查偶数写n%2==0。not优先于and，and优先于or。and遇到假值不求右侧，or遇到真值不求右侧，所以x!=0 and 10/x>0.3能避免零除。

```python
x = 0
print(x != 0 and 10 / x > 0.3)
print(bool("False"), bool(""))
```

输出False与True False。非空字符串"False"本身为真。拓展：and/or实际返回某个操作数，不保证总返回bool，如"name" or "guest"返回"name"；本讲主要让两侧写比较式，得到明确布尔结果。

### 5. f-string分离内部值与显示

f前缀让花括号内的表达式求值。冒号后的格式说明决定显示：.2f保留两位小数，.1%显示百分比，逗号添加千分位，>表示右对齐。格式化通常进行舍入，但二进制浮点并非所有十进制中点都能精确表示，不能把课件“rounds correctly”解读为任意财务舍入保证。

```python
value = 1234.567
print(f"{value:,.2f}")
print(f"{0.876:.1%}")
print(f"{42:06d}", f"{42:b}", f"{42:x}")
```

输出1,234.57、87.6%、000042 101010 2a。格式结果是文本，value仍为1234.567；b/x改变整数显示进制，不改变数值。

## 完整例题：把秒换成分秒

输入要求：非负整秒。转换后的total除以60，整除商为分钟，余数为0到59的秒。以125为例：125//60=2，125%60=5，故显示02:05。

```python
total = 125
if total < 0:
    raise ValueError("expected non-negative seconds")
minutes = total // 60
seconds = total % 60
print(f"{minutes:02d}:{seconds:02d}")
assert total == minutes * 60 + seconds
```

边界0显示00:00，59显示00:59，60显示01:00。若输入-1，数学上会得到-1分59秒，但不符合本题时长契约，必须先拒绝；不能认为能算就合法。

## 方法清单

1. 写出输入契约和每个变量类型。
2. 给复杂表达式补括号后逐步求值。
3. 用a=q*b+r核对整数商余。
4. 在危险运算前排除无效输入。
5. 保留原值，最后才生成显示文本。
6. 测试零、负数、临界值和非法文本。
