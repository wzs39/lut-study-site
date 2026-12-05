---
id: 30352/ch04-conditionals
course_id: '30352'
slug: ch04-conditionals
chapter: 第 3 章 条件与布尔逻辑
order: 4
archetype: stem
quality: migrated
title: ④ 条件分支与 match-case
subtitle: Conditionals, if-elif-else and match-case
tldr: 前置：比较、布尔与短路，输入转换
prerequisites:
- 已掌握「编程基础」前面章节核心内容
outcomes:
- 前置：比较、布尔与短路，输入转换。本讲学完要能手工追踪if/elif/else的唯一执行路径，区分独立if，设计无遗漏的阈值区间，用match表达固定类别选择，并给每个分支和边界选择测试输入。
- 掌握「④ 条件分支与 match-case」的核心概念与典型解题路径
exam_points:
- tier: warn
  title: if和elif链不同，不能为省字随意替换
  detail: if和elif链不同，不能为省字随意替换。
- tier: warn
  title: 先拒绝非法范围，再讨论合法分档
  detail: 先拒绝非法范围，再讨论合法分档。
- tier: warn
  title: 严格条件先检查，边界是否含等号必须一致
  detail: 严格条件先检查，边界是否含等号必须一致。
- tier: warn
  title: 缩进决定控制范围，case常量要带引号
  detail: 缩进决定控制范围，case常量要带引号。
- tier: warn
  title: 显示舍入不应先改变分类结果
  detail: 显示舍入不应先改变分类结果。
- tier: warn
  title: 以上是本站学习重点，不代替最新官方考试范围
  detail: 以上是本站学习重点，不代替最新官方考试范围。
practice:
- id: q1
  prompt: 输入三个整数，按从大到小输出（先比较再交换，不要用 sorted ）。
  hint: 三次交换，每次建立一个确定关系。
  answer: "```python\ndef descending_three(a, b, c):\n    if a < b:\n        temp = a\n        a = b\n        b = temp\n    if a < c:\n        temp = a\n        a = c\n        c = temp\n    if b < c:\n        temp = b\n        b = c\n        c = temp\n    return a, b, c\n\nprint(descending_three(2, 9, 5))\n```\n\n交互运行时，在定义函数后读取三个整数并调用：\n\n```python\na = int(input(\"first integer: \"))\nb = int(input(\"second integer: \"))\nc = int(input(\"third integer: \"))\nprint(*descending_three(a, b, c))\n```\n\n输出(9,5,2)。第一次保证a≥b；第二次让a成为三数最大者，可能改变b与c关系，所以最后再保证b≥c。不能把这三次独立if改成elif，否则只做一次交换。重复值、负数也满足相同证明。"
- id: q2
  prompt: 输入百分制成绩，按 90/80/70/60/50 输出 5/4/3/2/1/0 等级，并处理「输入不在 0–100」的情况。
  hint: 先做合法范围判断，再按高到低的阈值分类。
  answer: "```python\ndef grade(score):\n    if not 0 <= score <= 100:\n        raise ValueError(\"score outside 0..100\")\n    if score >= 90:\n        return 5\n    elif score >= 80:\n        return 4\n    elif score >= 70:\n        return 3\n    elif score >= 60:\n        return 2\n    elif score >= 50:\n        return 1\n    else:\n        return 0\n\nprint(grade(49), grade(50), grade(89), grade(90))\n```\n\n输出0 1 4 5。score在0—100，非法范围抛ValueError；此函数要求调用方提供数值，输入字符串仍须先int/float转换。not 0<=score<=100也会拒绝NaN，因为链式比较为False。"
- id: q3
  prompt: 输入一个字符，判断它是大写字母、小写字母、数字还是其他（提示：可以用比较，也可以查第 2 讲的字符串方法）。
  hint: 题目限定一个字符；明确ASCII还是全部Unicode。
  answer: "```python\ndef character_kind(ch):\n    if len(ch) != 1:\n        raise ValueError(\"expected one character\")\n    if \"A\" <= ch <= \"Z\":\n        return \"uppercase ASCII\"\n    elif \"a\" <= ch <= \"z\":\n        return \"lowercase ASCII\"\n    elif \"0\" <= ch <= \"9\":\n        return \"digit ASCII\"\n    return \"other\"\n\nprint(character_kind(\"A\"), character_kind(\"ä\"))\n```\n\n输出uppercase ASCII other。本解明确使用ASCII范围；isupper/islower/isdigit可能识别其他语言字母或Unicode数字，不是同一契约。空串与ab先拒绝，不能交给范围比较碰运气。"
- id: q4
  prompt: 用 match-case 把 Kiasma 例子改成「输入小写也认」的版本。
  hint: 规范化后再匹配常量字符串。
  answer: "```python\ndef museum_hours(raw_day):\n    day = raw_day.strip().capitalize()\n    match day:\n        case \"Mon\":\n            return \"Closed\"\n        case \"Tue\" | \"Fri\":\n            return \"10-20\"\n        case \"Wed\" | \"Thu\":\n            return \"10-18\"\n        case \"Sat\" | \"Sun\":\n            return \"10-17\"\n        case _:\n            return \"Unknown day\"\n\nprint(museum_hours(\" mon \"), museum_hours(\"XYZ\"))\n```\n\n输出Closed Unknown day。沿用源Kiasma示例的课堂时刻表，只为练习match，不声称当前实际营业时间。case _必须最后，字符串常量要带引号，裸名字可能变成捕获模式。"
- id: q5
  prompt: 输入 BMI 的两个分量（体重 kg、身高 m），按 <18.5 / 18.5–24.9 / 25–29.9 / >=30 输出四档结论。
  hint: 分档使用连续半开区间，先检查分母。
  answer: "```python\nimport math\n\ndef bmi_category(weight, height):\n    if not math.isfinite(weight) or not math.isfinite(height):\n        raise ValueError(\"expected finite numbers\")\n    if weight <= 0 or height <= 0:\n        raise ValueError(\"weight and height must be positive\")\n    bmi = weight / height ** 2\n    if bmi < 18.5:\n        return \"below 18.5\"\n    elif bmi < 25:\n        return \"18.5 to below 25\"\n    elif bmi < 30:\n        return \"25 to below 30\"\n    return \"30 or above\"\n\nprint(bmi_category(80, 2))\n```\n\n80kg/2m得到BMI20，归入18.5到小于25。按原数值分类，不先舍入；原题18.5—24.9等文字简写应解释为连续区间[18.5,25)，否则24.95会无归属。此为编程分类练习，不作健康判断。"
- id: q6
  prompt: 补充训练 1 · if x>=50 后再 elif x>=90 有什么问题？
  hint: 宽条件会先吃掉高分输入。
  answer: x≥90必然满足x≥50，所以先if x≥50时后面的elif x≥90不可达。应从90开始降序，或明确写互斥区间。若改成独立if，两者又可能同时执行，行为不同。
- id: q7
  prompt: 补充训练 2 · 为什么判断字符类别前要验证 len(ch)==1？
  hint: 检查输入长度与字符集是两项独立规则。
  answer: isupper/isdigit对某些多字符字符串也能为真，不能保证输入只有一个字符；先len(ch)==1，再按ASCII或Unicode契约分类。例"AB"不应当作单个大写字母通过。
- id: q8
  prompt: 补充训练 3 · BMI=24.95按<25分类与先保留一位小数再分类有何区别？
  hint: 计算值与显示值分开。
  answer: 24.95原值小于25，应进入[18.5,25)；显示为一位小数可能出现25.0。若先舍入再分类将改变边界含义。分类用原值；显示可保留足够小数并说明阈值。
glossary:
- en: branch / condition
  zh: 分支 / 决定路径的真值表达式
  note: 分支 / 决定路径的真值表达式
- en: indentation / block
  zh: 缩进 / 同级语句组成的块
  note: 缩进 / 同级语句组成的块
- en: mutually exclusive / exhaustive
  zh: 互斥 / 覆盖全部合法输入
  note: 互斥 / 覆盖全部合法输入
- en: guard / boundary
  zh: 先排除失败输入 / 阈值及两侧
  note: 先排除失败输入 / 阈值及两侧
- en: literal pattern / wildcard
  zh: 常量模式 / 默认匹配_
  note: 常量模式 / 默认匹配_
sources:
- file: if.pdf
  pages: 全讲
  note: ④ 条件分支与 match-case
- file: if_else.pdf
  pages: 全讲
  note: ④ 条件分支与 match-case
- file: match_case.pdf
  pages: 全讲
  note: ④ 条件分支与 match-case
- file: 09_Chapter 3_1_Chapter 3 Code Examples_Example1.py
  pages: 全讲
  note: ④ 条件分支与 match-case
- file: 09_Chapter 3_1_Chapter 3 Code Examples_Example8.py
  pages: 全讲
  note: ④ 条件分支与 match-case
- file: 09_Chapter 3_1_Chapter 3 Code Examples_Example10.py
  pages: 全讲
  note: ④ 条件分支与 match-case
- file: 09_Chapter 3_1_Chapter 3 Code Examples_Kiasma_open.py
  pages: 全讲
  note: ④ 条件分支与 match-case
---

## 知识精讲

### 1. 顺序程序怎样变成选择

if先计算条件的真值，再决定是否执行缩进块；条件为假且无else时直接到块后。冒号和缩进是语法，不是装饰。统一使用4空格，不混用Tab。源Example6.py故意缩进不一致，用来展示IndentationError，不能当可运行范例照抄。

```python
x = -1
if x > 0:
    print("positive")
print("after the branch")
```

只输出after the branch。取消缩进使print离开if块，它就不再受条件控制；这是源Example7.py的核心。

### 2. 独立if与互斥elif不是一回事

```python
score = 95
if score >= 90:
    print("first independent if")
if score >= 80:
    print("second independent if")

if score >= 90:
    print("first branch only")
elif score >= 80:
    print("not reached")
```

前两次独立if都输出；后一个if/elif链只执行首个分支。elif只有当前面全部为假时才求值。else与同层最近的if结构配对，缩进决定嵌套关系。

### 3. 先画输入域，再排阈值

成绩分类先约定数值范围[0,100]，再分成[90,100]、[80,90)、[70,80)、[60,70)、[50,60)、[0,50)。这些区间互斥且覆盖合法输入。降序链中第二个条件只需score≥80，因为前面为假已隐含score<90。

<figure class="diagram">
<svg aria-label="成绩分类：先拒绝小于0或大于100，随后按90、80、70、60、50递减检查，第一个真分支决定等级" height="230" role="img" style="max-width:100%;height:auto" viewbox="0 0 720 230" width="720" xmlns="http://www.w3.org/2000/svg"><title>先验证范围，再按降序阈值分类</title><g fill="none" stroke="currentColor" stroke-width="2"><rect height="60" rx="8" width="220" x="20" y="20"></rect><rect height="60" rx="8" width="220" x="20" y="145"></rect><rect height="60" rx="8" width="360" x="330" y="20"></rect><rect height="60" rx="8" width="360" x="330" y="145"></rect><path d="M130 80v65m110-95h90m180 30v65"></path></g><g fill="currentColor" font-size="17" text-anchor="middle"><text x="130" y="46">score在0到100内？</text><text x="130" y="70">先检查输入契约</text><text x="130" y="180">否：拒绝，不分级</text><text x="510" y="46">是：检查 ≥90、≥80…</text><text x="510" y="70">严格阈值先检查</text><text x="510" y="173">首个真条件 → 对应等级</text><text x="510" y="196">全部不满足 → 0级</text></g></svg>
<figcaption>图中右侧是一条if/elif链，不是多个互相独立的if。90分被第一个分支接收后，不会再次执行80分分支。非法值在阈值链之前被拒绝。</figcaption>
</figure>

零、每个阈值及其两侧都应测试。若允许任意float，还要排除无穷和NaN；若要求整数，则调用方必须验证输入格式。数据类型契约与区间契约是两件事。

### 4. 复合条件、短路与副作用

0<=x<=100表达范围；and与or连接条件时要明确括号。先检查可能防止危险运算的条件，如height>0 and weight/height**2>25。短路保护不等于验证全部业务含义，负体重或非有限值仍需单独拒绝。避免在条件中隐藏改变状态的调用，推理会更难。

### 5. match按模式选择，范围判断仍用if

match/case自Python3.10引入。本课使用数字、字符串和|合并常量，_为默认分支。case "Mon"是字符串匹配，case day是捕获名字，不能以为它在比较外部day变量。本讲不展开复杂结构匹配。

### 6. 测试不只找正常例子

对每条路径至少给一个输入，检查阈值两侧、相等值、非法输入。比较两个数的源Example8.py在a==b时走else，仍输出正确最大值，但没有宣称二者不同。邮费源Example10.py没有拒绝负订单金额，重用前应补契约；round后str也不保证显示两位小数，可用.2f。

### 7. 拓展：从分支到决策表

当多个独立条件组合决定输出时，先把组合写成表，再实现。条件多不意味着一定要嵌套很多层。可以把“非法输入”作为入口守卫，减少后续缩进；此处的函数示例用于展示可测试逻辑，函数机制会在下一讲详细学习。

## 完整例题：邮费分档

沿用源Example10.py的课堂规则：订单≥100免运费，≥50收5，≥20收10，其余收15。补充“非负有限金额”的输入契约；不把规则解释为任何真实商家的当前政策。

```python
import math

def shipping_cost(amount):
    if not math.isfinite(amount) or amount < 0:
        raise ValueError("expected finite non-negative amount")
    if amount >= 100:
        return 0
    elif amount >= 50:
        return 5
    elif amount >= 20:
        return 10
    return 15

for amount in [0, 19.99, 20, 49.99, 50, 99.99, 100]:
    print(amount, shipping_cost(amount))
```

费用依次15、15、10、10、5、5、0。以50为例，100分支为假，50分支为真，直接返回5；不继续检查20。-1和NaN均在分档前拒绝。

## 方法清单

1. 写输入类型和合法域。
2. 画互斥区间或决策表。
3. 明确独立判断还是只选一个分支。
4. 先处理非法情况。
5. 逐路径、逐边界验证输出。
6. 最后检查缩进与显示格式。
