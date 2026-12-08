---
id: 30352/ch07-classes
course_id: '30352'
slug: ch07-classes
chapter: 第 6 章 类、列表与矩阵
order: 7
archetype: stem
quality: handcrafted
title: ⑦ 类与对象入门
subtitle: Classes and Objects
tldr: 掌握类与实例边界、__init__ 与 self 绑定、实例与类属性隔离、点号访问及对象传参。
prerequisites:
  - 掌握 def 函数定义、局部变量作用域与可变参数传递（第 6 讲）
  - 理解变量绑定模型以及字典/列表承载多字段记录的基本需求（第 1、6 讲）
outcomes:
  - 解释类（模板）与对象/实例的关系，并区分名词型属性（attribute）与动词型方法（method）
  - 规范编写 PascalCase 类定义与 __init__ 构造函数，通过 self 为每个实例初始化独立状态
  - 运用点号访问读取/更新属性并调用方法，正确把对象作为实参传给普通函数（如 L6E2）
  - 避开方法漏写 self、__init__ 拼写错误以及在类体直接定义共享可变类属性三类常见故障
exam_points:
  - tier: must
    title: 类（模板）与实例（独立状态）及 __init__ 自动触发
    detail: 类定义了一类对象的共同结构与行为，`Car("Tesla", "Black", 2019)` 实例化时会自动创建空对象并立即调用 `__init__`。不同实例（如 `car1` 与 `car2`）在堆内存各自拥有独立的 `__dict__` 属性表，修改 `car1.year` 绝不会波及 `car2.year`。
  - tier: must
    title: "self 代表当前实例，实例方法首参必写 self（调用时隐式传入）"
    detail: "在类内部读写自身数据或调用其他方法必须冠以 `self.`；调用 `car1.start_engine()` 时 Python 自动将 `car1` 作为首个实参塞入 `self`。若定义方法时漏写 `self`（如 `def start_engine():`），调用立即抛出 `TypeError: start_engine() takes 0 positional arguments but 1 was given`。"
  - tier: must
    title: "__init__ 双下划线拼错或漏写 self. 会导致 AttributeError"
    detail: "`__init__` 前后各有两条下划线；误写为 `_init_` 或 `__int__` 时不会自动触发构造，属性全未挂载。在 `__init__` 里漏写 `self.`（如写成 `brand = brand`）仅创造了函数返回即销毁的局部变量，随后访问 `obj.brand` 必报 `AttributeError`。调试首选 `print(obj.__dict__)`。"
  - tier: must
    title: 严禁把可变列表写在类体作为默认类属性（各实例串门）
    detail: 直接写在 `class` 体内而不带 `self.` 的变量（如 `items = []`）属于**类属性**，所有实例共用这同一个对象！执行 `a.items.append(1)` 会同步污染 `b.items`。每个对象一份的状态（尤其是列表等可变容器）必须全部写在 `__init__` 内的 `self.items = []` 中。
  - tier: warn
    title: 直接打印对象输出内存地址，需区分绑定对象与独立副本
    detail: "直接写 `print(car)` 默认显示 `<__main__.Car object at 0x...>`（未定义 `__str__` 时的默认表现），查看数据应打印具体属性或调用 getter；此外 `b = a` 对类实例同样只是创建别名而非复制，`b.update_age(18)` 会同步改动 `a` 所指对象的内部状态。"
  - tier: warn
    title: 对象传参依赖方法接口而非裸字段，类 vs 字典 vs 函数选型
    detail: "如课程 `L6E2.py` 将 `person2` 传入 `can_buy_alcohol(human)`，函数内部只调用 `human.is_adult()` 而无需硬编码 `18` 岁阈值。纯计算用普通函数，轻量无行为记录可用字典（第 12 讲），“一组状态 + 一组强相关操作/不变式校验”则用类。"
practice:
  - id: q1
    prompt: 定义 `Rectangle` 类（接收宽 `w`、高 `h`，校验两者均为正数），实现 `area()` 与 `perimeter()` 方法，并用 `Rectangle(3, 4)` 测试输出。
    hint: 在 __init__ 中先做正数守卫再绑定 self.w 与 self.h；两个实例方法都把 self 写在第一个参数位置。
    answer: |
      ```python
      class Rectangle:
          def __init__(self, w, h):
              if w <= 0 or h <= 0:
                  raise ValueError("width and height must be positive")
              self.w = w
              self.h = h

          def area(self):
              return self.w * self.h

          def perimeter(self):
              return 2 * (self.w + self.h)

      r = Rectangle(3, 4)
      print("area:", r.area(), "perimeter:", r.perimeter())
      ```

      输出 `area: 12 perimeter: 14`。构造函数守住了几何边长必须为正的契约；两个方法只依赖自身属性 `self.w` 与 `self.h`，调用时不需要额外再传宽高。
  - id: q2
    prompt: 为 `Person` 类（含属性 `name`）添加方法 `greet()` 打印 `"Hi, I am NAME"`，以及方法 `greeting_text()` 返回该问候字符串，对比两者在调用方式上的差异。
    hint: 回顾第 6 讲 return 与 print 的区别：一个产生副作用直接输出并返回 None，另一个交回字符串供调用方二次拼接。
    answer: |
      ```python
      class Person:
          def __init__(self, name):
              self.name = name

          def greet(self):
              print(f"Hi, I am {self.name}")

          def greeting_text(self):
              return f"Hi, I am {self.name}"

      p = Person("Alice")
      p.greet()
      print("returned:", repr(p.greeting_text()))
      ```

      `p.greet()` 直接向屏幕打印 `Hi, I am Alice` 但返回 `None`；`p.greeting_text()` 返回纯字符串供调用方自由处理（如存入日志或判断长度）。CodeGrade 题目要求“输出”时用 `print`，要求“返回”时必须写 `return`。
  - id: q3
    prompt: 定义 `Student` 类（包含 `name`、`student_id` 与成绩列表 `grades`），实现 `average()` 方法安全处理空列表；同时解释为什么在 `__init__` 里写 `self.grades = list(grades)` 比直接 `self.grades = grades` 更安全。
    hint: 列表是可变对象，防止外部修改传入列表影响对象内部状态；空列表求平均会遇到除以 0 的 ZeroDivisionError。
    answer: |
      ```python
      class Student:
          def __init__(self, name, student_id, grades):
              self.name = name
              self.student_id = student_id
              self.grades = list(grades)  # 防御性浅拷贝，隔离外部列表修改

          def average(self):
              if not self.grades:
                  return 0.0
              return sum(self.grades) / len(self.grades)

      raw = [4, 5, 3]
      s = Student("Pekka", "0123", raw)
      raw.append(0)  # 外部修改原列表不影响 s 内部成绩
      print(s.average(), Student("Empty", "0000", []).average())
      ```

      输出 `4.0 0.0`。若直接保存外部引用 `self.grades = grades`，外部执行 `raw.clear()` 会悄悄清空学生对象成绩；先 `list(grades)` 复制一份再挂载到 `self.grades` 能彻底切断这种意外别名耦合。
  - id: q4
    prompt: 编写 `Counter` 类（可指定起始值 `start=0`），提供 `increment()`（使计数加 1 并返回新值）与 `value()`（返回当前值）。然后追踪执行 `a = Counter(); b = a; b.increment()` 后 `a.value()` 的结果并解释原因。
    hint: 区分“通过同一类创建两个独立实例”与“把同一实例赋给两个变量名 b = a”。
    answer: |
      ```python
      class Counter:
          def __init__(self, start=0):
              self.count = start

          def increment(self):
              self.count += 1
              return self.count

          def value(self):
              return self.count

      a = Counter()
      b = a
      b.increment()
      c = Counter(10)
      print("a:", a.value(), "b:", b.value(), "c:", c.value(), "a is b:", a is b)
      ```

      输出 `a: 1 b: 1 c: 10 a is b: True`。`b = a` 并没有调用 `Counter()` 新建第二个计数器，只是让 `b` 和 `a` 指向堆上的同一个实例，因此 `b.increment()` 改的就是 `a` 的 `self.count`；而 `c = Counter(10)` 才是全新独立实例。
  - id: q5
    prompt: "下面的购物车类 `Cart` 存在一处极其隐蔽的跨实例状态污染缺陷。请指出错误根源，构造测试证明 `cart1` 会污染 `cart2`，并写出修复版本：`class Cart: items = []; def add(self, item): self.items.append(item)`。"
    hint: 检查 `items = []` 声明在 class 体内还是 `__init__` 内的 `self.items` 上。
    answer: |
      `items = []` 直接写在类体中成为**共享类属性**，且 `add` 里写 `self.items.append(item)` 时并未创建实例属性，而是顺着属性查找链往这唯一的共享类列表里追加元素——导致 `cart1.add("milk")` 后，新建的 `cart2.items` 也莫名多出了 `"milk"`！

      修复方式是在 `__init__` 内为每个实例单独初始化 `self.items = []`：

      ```python
      class Cart:
          def __init__(self):
              self.items = []

          def add(self, item):
              self.items.append(item)

      c1, c2 = Cart(), Cart()
      c1.add("milk")
      print("c1:", c1.items, "c2:", c2.items)  # ['milk'] []
      ```
  - id: q6
    prompt: 为 `BankAccount` 类设计 `withdraw(amount)` 方法，要求在取款金额非正或超过当前余额时拒绝操作且保证余额原封不动，并说明为什么直接允许外部写 `acc.balance -= 500` 会破坏封装性。
    hint: 先校验 amount <= 0，再校验 amount > self.balance，只有两者都通过时才更新 self.balance。
    answer: |
      ```python
      class BankAccount:
          def __init__(self, owner, balance=0):
              if balance < 0:
                  raise ValueError("initial balance cannot be negative")
              self.owner = owner
              self.balance = balance

          def withdraw(self, amount):
              if amount <= 0:
                  return False
              if amount > self.balance:
                  return False
              self.balance -= amount
              return True

      acc = BankAccount("Alice", 100)
      print(acc.withdraw(-20), acc.withdraw(500), acc.withdraw(30), acc.balance)
      ```

      输出 `False False True 70`。如果调用方绕过 `withdraw()` 直接写 `acc.balance -= 500`，余额会变成非法负数 `-400`，彻底破坏账户不变式；把全部业务守卫锁在方法内部，正是类封装状态的核心价值。
glossary:
  - en: Class
    zh: 类
    note: 定义同一批对象拥有哪些属性数据结构与操作方法的模板，习惯使用首字母大写驼峰命名（如 Car）
  - en: Object / Instance
    zh: 对象 / 实例
    note: 按照类模板实际造出来的具体内存个体（如 car1 = Car(...)），各自拥有独立的属性字典
  - en: Attribute
    zh: 属性（实例变量）
    note: 挂载在具体实例内部的名词型数据变量（如 self.brand、self.age），通过点号读写
  - en: Method
    zh: 方法
    note: 定义在类体内部的动词型函数（如 start_engine(self)），首个形参必须接收当前实例 self
  - en: Constructor (__init__)
    zh: 构造函数 / 初始化方法
    note: 实例化类时由 Python 自动调用的特殊双下划线方法，负责将初始参数绑定到 self 属性上
  - en: self
    zh: 当前实例引用
    note: 在实例方法内部指向“正在被操作的那个对象本身”，调用 obj.method() 时由解释器自动传入
  - en: Dot Notation
    zh: 点号访问语法
    note: obj.attr 读写实例属性，obj.method() 触发实例行为，是进入对象内部的标准界面
  - en: Class Attribute vs Instance Attribute
    zh: 类属性与实例属性
    note: 直接写在 class 下的属性由全类所有实例共享；写在 __init__ 中 self.xxx 的属性为每个实例独享
  - en: State & Behaviour
    zh: 状态与行为
    note: 实例当前所有属性取值构成其状态，方法定义其对外可执行的合法动作与状态变迁规则
  - en: __dict__
    zh: 实例属性字典
    note: 每个常规实例内置的属性映射字典，用 print(obj.__dict__) 可一眼核查所有已装配属性
sources:
  - file: Chapter 6 Part 1 - Introduction to Classes.pdf
    pages: "1–4"
    note: OOP 起源定位、类与实例汽车/人类比喻、“Python 中一切皆对象”概念
  - file: Chapter 6 Part 2 - More on classes.pdf
    pages: "1–7"
    note: class / object / attribute / method 四大术语、PascalCase 命名、点号访问、__init__ 与 self 机制
  - file: Chapter 6 - Part 3 - More Code Examples on Classes.pdf
    pages: "1–2"
    note: Person 类六方法接口设计（get_* / is_adult / update_*）与职责分离
  - file: 12_Chapter 6/1_Chapter 6 Code Examples/L6E1.py
    pages: "1"
    note: Car 类定义、双实例状态独立与 start_engine() 演示源码
  - file: 12_Chapter 6/1_Chapter 6 Code Examples/L6E2.py / example.py
    pages: "1"
    note: Person 类完整实现及对象作为实参传入普通函数 can_by_alcohol(human) 源码
---

前六讲我们掌握了数字、字符串和函数，但一旦遇到“每辆车都有品牌、颜色、年份，还要能启动引擎；每个人都有姓名、年龄、国籍，还要能长大、搬家、判断是否成年”，零散变量与普通函数很快就会乱作一团。第 6 章上半部分引入**面向对象编程（OOP）**的入门核心：**类（Class）**把一组相关数据（**属性**）与操作这组数据的代码（**方法**）打包成一张蓝图，造出彼此状态独立、接口统一的**对象（实例）**，为第 10 讲模块与课程汽车租赁大项目奠定数据结构基础。

---

## 1. 一切皆对象与 OOP 核心四术语

Python 从底层就是一门彻底的面向对象语言（“回到 1980 年代的经典设计思想”）：你前几讲一直在写的 `"abc".upper()`、`"a,b".split(",")`，其实就已经在调用字符串对象的**方法**。学这一讲不是去学多么陌生的外星语法，而是学会**亲手定义自己的新类型**。

课程把面向对象的入门词汇浓缩成四个互为支撑的核心术语：

| 术语（中 / 英） | 角色定位与比喻 | 命名与记忆诀窍 | 课程典型实例 |
| :--- | :--- | :--- | :--- |
| **类 (`class`)** | 定义结构与行为的抽象**蓝图 / 模板** | **首字母大写驼峰**（`PascalCase`） | `Car`、`Person`、`BankAccount` |
| **对象 / 实例 (`object` / `instance`)** | 按模板造出来的**具体内存个体** | 全小写下划线变量名接收 | `car1 = Car(...)`、`person2` |
| **属性 (`attribute`)** | 储存在对象内部的**名词型数据** | `self.xxx`（读作“我的 xxx”） | `brand`、`year`、`age`、`balance` |
| **方法 (`method`)** | 定义在类内部的**动词型函数** | 全小写下划线，首参必为 `self` | `start_engine()`、`is_adult()` |

一个非常实用的工程建模技巧：**读需求找“名词”和“动词”**。把需求里的名词列出来作为属性（如 `brand`、`year`、`owner`、`balance`），把动作或状态查询挑出来写成方法（如 `start_engine`、`deposit`、`is_adult`）。如果某个类只有数据毫无动作、或者只有动作全无状态，通常说明直接用字典或普通函数更简单。

---

## 2. class 语法骨架、__init__ 构造函数与 self

定义一个类只需要声明类名、构造函数 `__init__` 以及若干实例方法。下面直接对照课程核心示例 `L6E1.py` 观察运行机制：

```python
class Car:
    def __init__(self, brand, color, year):
        self.brand = brand
        self.color = color
        self.year = year

    def start_engine(self):
        print(self.brand + " says WROOM!")

car1 = Car("Tesla", "Black", 2019)
car2 = Car("Skoda", "Grey", 2012)
car1.start_engine()   # Tesla says WROOM!
car2.start_engine()   # Skoda says WROOM!
```

每次执行 `Car("Tesla", "Black", 2019)` 实例化一个对象时，Python 引擎在幕后严格完成四步：

1. 在堆内存中分配一个全新的空白 `Car` 实例空间；
2. 自动把**这个新实例本身**绑定给 `__init__` 的第一个形参 **`self`**，再把 `"Tesla"`、`"Black"`、`2019` 按位置依次塞给 `brand`、`color`、`year`；
3. 执行 `__init__` 函数体里的 `self.brand = brand` 等赋值语句，把数据挂载到这个实例自己的属性字典 `__dict__` 里（注意如果漏写 `self.` 而只写 `brand = brand`，就只是建了一个随构造函数结束即销毁的局部变量！）；
4. 构造完毕，自动交出这个装好数据的实例引用绑定给 `car1`。

<figure class="diagram">
<svg viewBox="0 0 860 320" width="100%" role="img" aria-label="类蓝图与独立实例内存结构图：上方 Car 类模板保存 __init__ 与 start_engine 方法；下方 car1 与 car2 各自指向独立的堆内存实例字典，self 根据调用者动态绑定到 car1 或 car2">
  <defs>
    <marker id="arr-ch7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-ch7-ok" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--ok)"/>
    </marker>
  </defs>
  <rect x="16" y="16" width="828" height="288" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="430" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">类蓝图与双实例状态隔离模型（L6E1.py 内存透视）</text>
  <!-- Class Blueprint Box -->
  <rect x="240" y="58" width="380" height="72" rx="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="430" y="82" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--accent)">class Car（共享模板与方法代码）</text>
  <text x="430" y="103" text-anchor="middle" font-size="11.5" fill="var(--ink)">def __init__(self, brand, color, year)  |  def start_engine(self)</text>
  <text x="430" y="121" text-anchor="middle" font-size="10.5" fill="var(--muted)">注意：方法定义只存一份，调用时动态决定 self 指谁</text>
  <!-- Left Instance: car1 -->
  <rect x="44" y="168" width="356" height="118" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)" stroke-width="1.5"/>
  <text x="222" y="192" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--ink)">实例 1：变量 car1 指向</text>
  <rect x="64" y="204" width="316" height="44" rx="6" fill="var(--surface)" stroke="var(--line)"/>
  <text x="222" y="230" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--ink)">__dict__: {'brand': 'Tesla', 'color': 'Black', 'year': 2019}</text>
  <text x="222" y="271" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent)">car1.start_engine() → 隐式传 self = car1</text>
  <!-- Right Instance: car2 -->
  <rect x="460" y="168" width="356" height="118" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)" stroke-width="1.5"/>
  <text x="638" y="192" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--ink)">实例 2：变量 car2 指向</text>
  <rect x="480" y="204" width="316" height="44" rx="6" fill="var(--surface)" stroke="var(--line)"/>
  <text x="638" y="230" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--ink)">__dict__: {'brand': 'Skoda', 'color': 'Grey', 'year': 2012}</text>
  <text x="638" y="271" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ok)">car2.start_engine() → 隐式传 self = car2</text>
  <!-- Arrows connecting class to instances -->
  <line x1="340" y1="130" x2="248" y2="164" stroke="var(--accent)" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#arr-ch7)"/>
  <line x1="520" y1="130" x2="612" y2="164" stroke="var(--ok)" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#arr-ch7-ok)"/>
</svg>
<figcaption>两个实例各自持有互不干扰的属性字典 __dict__；同一段 start_engine(self) 代码根据隐式传入的 self 读取不同实例的数据。</figcaption>
</figure>

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么 obj.method(x) 本质上是 Class.method(obj, x)？解读隐式 self 报错</summary>

1. **点号绑定机制**：当你写 `car1.start_engine()` 时，Python 其实自动把它翻译成在类里找函数再把实例塞进第一参数：`Car.start_engine(car1)`。所以如果某方法需要额外接受一个参数（如 `acc.deposit(50)`），类内部签名就必须写成 `def deposit(self, amount):`——定义时有 `2` 个形参，调用时在括号里只传 `1` 个实参 `50`，剩下的 `self` 由 `acc.` 自动补位。
2. **定位报错秒解**：每当看到 `TypeError: f() takes 0 positional arguments but 1 was given` 或 `takes 1 positional argument but 2 were given`，99% 是你在写方法定义时漏掉了打头的 `self`！

</details>

---

## 3. 类属性 vs 实例属性与调试检查手段

点号不仅能读取和调用（`car.brand`、`car.start_engine()`），也能直接覆盖属性（`car.year = 2015`）。但把数据直接暴露给外界随意改写并不安全——更稳健的设计是像课程 `Person`（`L6E2.py`）和 `BankAccount` 那样提供受控的 `update_*` / `withdraw` 方法，将边界校验集中在类内部。

此外，新手最容易踩中一个“跑得通却全串味”的暗坑——混淆**类属性（Class Attribute）**与**实例属性（Instance Attribute）**：

```python
class Car:
    wheels = 4                      # 类属性：挂在 Car 类上，全体共享

    def __init__(self, brand):
        self.brand = brand          # 实例属性：挂在 self 上，每车独立

a = Car("Tesla")
b = Car("Skoda")
a.wheels = 3                        # 仅给 a 的 __dict__ 新建了 wheels=3，不改类属性
print(a.wheels, b.wheels, Car.wheels)  # 输出 3 4 4
```

<details class="deep-dive" markdown="1">
<summary>深水推导：属性查找链（Instance -> Class）与共享可变类属性的灾难后果</summary>

1. **读取 vs 赋值的非对称性**：当执行 `obj.attr` **读取**时，Python 先翻 `obj.__dict__`；找不到再去翻所属类 `Class.__dict__`。当执行 `obj.attr = val` **重新赋值**时，会在 `obj.__dict__` 里新建/覆盖实例属性。然而最危险的是对可变类属性调用**原地方法**（如 `class Bag: items = []`，然后执行 `bag1.items.append("apple")`）：它没有做 `=` 赋值，而是顺着查找链找到那个全类唯一共享的列表并原地追加，导致所有后续创建的实例全被污染！
2. **三招秒查对象内部**：排查 `AttributeError` 或属性漏装时，直接用 `print(obj.__dict__)` 一眼查看当前实例到底装了哪些属性；配合 `type(obj).__name__` 与 `isinstance(obj, Car)` 核验实例归属类型。初学阶段铁律：**一切属于对象的数据全部在 `__init__` 中通过 `self.xxx = ...` 创建**。

</details>

---

## 4. 对象作为函数参数、架构选型与综合实战

对象创建之后，完全可以像整数或列表一样作为实参传给普通函数。课程 `L6E2.py` 在构造完 `Person` 之后，直接写了一个外部函数 `can_buy_alcohol(human)`，函数内部只调用 `human.is_adult()` 与 `human.get_name()`，完全不关心年龄阈值 `18` 到底怎么算——规则统一归类管，外部代码瞬间变得极简且易于维护。

| 设计场景 | 推荐数据结构 | 核心依据 |
| :--- | :--- | :--- |
| 仅做纯数值或字符串转换，不保存长期状态 | 普通函数 (`def`) | 最轻量，无状态管理负担（第 6 讲） |
| 临时捆绑几个只读/轻量字段或对接 JSON | 字典 (`dict`) | 结构松散直白，适合数据序列化（第 12 讲） |
| 一组长期演进的状态 + 多个强相关操作与规则校验 | **自定义类 (`class`)** | 数据与方法封装一体，多实例互不干扰（如课程汽车租赁项目中的车辆/客户记录） |

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 追踪课程 Person 类（L6E2.py）状态变更与对象跨函数传参</div>

**问题**：复现课程示例 `L6E2.py` 的 `Person` 类（含 `get_*` 只读接口、`is_adult()` 判定接口与 `update_*` 状态变更接口）以及外部函数 `can_buy_alcohol(human)`，追踪 `person2` 满 18 岁前后调用同一函数的输出变化。

```python
class Person:
    def __init__(self, name, age, country):
        self.name = name
        self.age = age
        self.country = country

    def get_name(self):
        return self.name

    def is_adult(self):
        return self.age >= 18

    def update_age(self, new_age):
        if new_age < 0:
            raise ValueError("age cannot be negative")
        self.age = new_age

def can_buy_alcohol(human):
    if human.is_adult():
        print(human.get_name() + " can buy alcohol in Finland")
    else:
        print(human.get_name() + " cannot buy alcohol in Finland")

person2 = Person("Pekka", 17, "Finland")
can_buy_alcohol(person2)
person2.update_age(18)
can_buy_alcohol(person2)
```

**追踪与解析**：输出先是 `Pekka cannot buy alcohol in Finland`，接着变为 `Pekka can buy alcohol in Finland`。传入函数的是 `person2` 对象的引用，`person2.update_age(18)` 原地刷新了对象内部 `self.age`，随后再次查询自然看到新状态。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 构建带完整守卫契约的 BankAccount 账户类并追踪状态轨迹</div>

**问题**：编写支持默认余额 `balance=0` 的 `BankAccount` 类，实现存款 `deposit(amount)`、取款 `withdraw(amount)`（拒绝负数或超额取款并保持余额不变）及状态展示 `show()`，追踪一连串操作后的最终余额。

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("balance must be non-negative")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount")
            return
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            print("Rejected withdrawal")
            return
        self.balance -= amount

    def show(self):
        print(f"{self.owner} balance: {self.balance}")

acc = BankAccount("Alice", 100)
acc.deposit(50)
acc.withdraw(500)
acc.withdraw(30)
acc.show()
```

**追踪与解析**：先打印 `Rejected withdrawal`（尝试超额取款 `500` 时余额纹丝不动保持 `150`），最后输出 `Alice balance: 120`。注意默认参数 `balance=0` 是不可变整数，因此完全安全，允许以 `BankAccount("Bob")` 仅传姓名实例化。

</div>

---

## 5. 自检与调试方法清单

编写与审查面向对象类代码时，按以下五条清单逐项验收：

1. **核对类名与构造签名**：类名首字母大写（`PascalCase`）；构造函数拼写精确为 `__init__`（前后各双下划线）。
2. **确保方法首参 `self` 与属性前缀 `self.`**：每个实例方法括号第一个参数是 `self`；所有实例变量全部挂在 `self.` 上且绝不在类体声明可变列表。
3. **验证实例化实参个数**：调用 `ClassName(...)` 时传入的实参数量等于 `__init__` 形参数量**减去 1**（跳过 `self`）。
4. **封装非法状态守卫**：把负数、超界取款或空集合处理逻辑锁进方法内部，避免调用方直接篡改属性破坏不变式。
5. **用 `__dict__` 排查属性**：遇到 `AttributeError` 或值不对时，第一时间 `print(obj.__dict__)` 检查对象实际存储内容。
