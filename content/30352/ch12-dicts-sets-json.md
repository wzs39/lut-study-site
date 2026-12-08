---
id: 30352/ch12-dicts-sets-json
course_id: "30352"
slug: ch12-dicts-sets-json
chapter: 第 10 章 数据、字典、JSON 与自有模块
order: 12
archetype: stem
quality: handcrafted
title: ⑫ 字典、集合与 JSON
subtitle: Dictionaries, Sets and JSON
tldr: 掌握字典键值对与深浅拷贝、集合代数运算、DictReader、JSON 读写及自有模块守卫。
prerequisites:
  - 列表遍历、嵌套结构与函数定义（Chapter 5 / Chapter 6）
  - 文本文件读写与标准 CSV 分列处理（Chapter 7）
outcomes:
  - 创建字典并完成按键取值、频次统计、in 成员检查与 pop 删除，阐明 KeyError 与键可哈希约束
  - 构建“列表套字典”记录表，并精确区分浅拷贝 copy() 与深拷贝 copy.deepcopy() 的内存边界
  - 使用集合完成去重与并、交、差、对称差等六种运算，并使用 sorted() 消除展示顺序随机性
  - 使用 csv.DictReader 按列名读表，掌握 JSON 与字典的四大差异及 dumps/loads/dump/load 读写
  - 将自写工具函数封装为可导入模块，并用 if __name__ == "__main__": 隔离直接执行测试代码
exam_points:
  - tier: must
    title: 字典键值对查找、KeyError 防护与频次计数模式
    detail: 字典按键映射且查找接近 O(1)，比平行列表同步查找更安全可靠。直接访问缺省键会抛 KeyError；频次统计前须先判断 if k in d 或使用 d.get(k, 0) + 1 建初值。
  - tier: must
    title: 浅拷贝 copy() 与深拷贝 copy.deepcopy() 的引用隔离界线
    detail: d.copy() 仅复制最外层键值对，内嵌的列表或字典仍与原对象共享引用；当字典值包含列表或子字典等可变对象时，必须使用 copy.deepcopy() 才能彻底隔离修改。
  - tier: must
    title: 集合（set）去重、六种运算与 sorted() 确定性输出
    detail: 集合元素必须可哈希（不可变），支持 |、&、-、^ 与 <=、>= 运算；因集合内部无序，不支持 s[0] 下标访问，打印或比较展示顺序前应调用 sorted(s)。
  - tier: must
    title: JSON 格式规范及 dumps / loads / dump / load 四接口区分
    detail: JSON 对象的键必须是双引号字符串（非整数/单引号），布尔与空值写作 true/false/null 且不允许注释。带 s 的函数处理字符串（dumps/loads），不带 s 的函数直接读写文件对象（dump/load）。
  - tier: warn
    title: "{} 是空字典而非空集合，以及 d.get(k, 0) 遇 None 陷阱"
    detail: type({}) 为 dict，空集合必须写 set()。另外 d.get("x", 0) 的默认值仅在键完全不存在时生效；若键存在但其值为 None，返回仍是 None，后续执行 + 1 会抛 TypeError。
  - tier: warn
    title: JSON 整数键变字符串与自建模块缺少 __main__ 守卫
    detail: 'JSON 往返序列化会把 {1: "a"} 的整数键悄悄转成字符串 "1"；解析 JSON 必须用 json.loads() 严禁用 eval()。自建模块顶层测试代码不加 if __name__ == "__main__": 会在被 import 时自动执行。'
practice:
  - id: q1
    prompt: 编写程序统计字符串中每个英文字母出现的次数（忽略大小写并跳过空格与标点），并说明如何防止首次遇到新字母时抛出 `KeyError`。
    hint: 先对原串调用 .lower()，遍历字符用 .isalpha() 过滤非字母，再用 if ch in counts 或 counts.get(ch, 0) 更新。
    answer: |
      ```python
      text = "Hello, Python!"
      counts = {}
      for ch in text.lower():
          if ch.isalpha():
              counts[ch] = counts.get(ch, 0) + 1
      print(counts)
      ```

      直接写 `counts[ch] += 1` 在首次遇到新字母时会因键尚不存在而抛 `KeyError`。使用 `counts.get(ch, 0) + 1`（或先 `if ch in counts:` 分支赋初值 `1`）保证新键从 `0 + 1` 安全起步。
  - id: q2
    prompt: 已知两个平行列表 `names = ["Janne", "Elon"]` 与 `phones = ["555-4928", "555-2943"]`，将其合并为一个“姓名 → 电话”字典并查询 `"Elon"`；说明为什么字典结构比平行列表更稳健。
    hint: 通过 range(len(names)) 同步读取两列表相同下标的元素并写入字典 d[names[i]] = phones[i]。
    answer: |
      ```python
      names = ["Janne", "Elon"]
      phones = ["555-4928", "555-2943"]
      phone_book = {}
      for i in range(len(names)):
          phone_book[names[i]] = phones[i]
      print(phone_book["Elon"])
      ```

      平行列表全靠隐含下标对齐维持关系，一旦往一个列表插入或排序而漏同步另一个列表，全部映射就会静默错位；字典把键值绑定在同一条目内且支持近似 `O(1)` 键查找，结构上杜绝错位。
  - id: q3
    prompt: 给定两个列表 `a = [1, 2, 2, 3]` 与 `b = [2, 4]`，如何用集合求出两者的公共不重复元素？若题目额外要求“保留原列表中元素首次顺序和重复次数”，还能直接用集合运算吗？
    hint: 用 set(a) & set(b) 求交集；对比集合“自动去重且无序”的语义与保序计数契约。
    answer: |
      求公共不重复元素直接写 `set(a) & set(b)`，结果为 `{2}`。但如果需求改成“保留原序与重复次数”，集合运算不再满足该契约——因为 `set()` 会立刻丢弃重复次数和原始位置顺序，此时应统计 `b` 的成员集合后再遍历 `a` 保留或使用字典计数。
  - id: q4
    prompt: |
      将字典 `{1: "a", "status": True, "note": None}` 经 `json.dumps()` 转成 JSON 字符串再 `json.loads()` 读回，为什么恢复后的字典不再等于原字典？另外 `d = {"x": None}` 时 `d.get("x", 0)` 返回什么？
    hint: 检查 JSON 对象键的强制字符串类型要求，以及 dict.get(key, default) 判断“缺键”而非“值为空”的机制。
    answer: |
      JSON 规定所有对象键必须是字符串，因此 `json.dumps()` 会把整数键 `1` 强制序列化为 `"1"`（同时把 `True/None` 写成 `true/null`），`json.loads()` 还原出来的键变成了字符串 `"1"`，不再等于原整型键 `1`。此外，`d.get("x", 0)` 只在键 `"x"` **不存在**时才返回默认值 `0`；由于 `"x"` 存在于 `{"x": None}` 中，该方法直接返回 `None`。
  - id: q5
    prompt: 使用 `csv.DictReader` 读取 `csv_e04.csv`（表头 `name,age,gender`），统计 `"Male"` 与 `"Female"` 各有多少人；如果性别取值事先未知，计数循环该怎么改写？
    hint: DictReader 把每行映射为以表头为键的字典 row["gender"]；考虑未知键初始化以防 KeyError。
    answer: |
      ```python
      import csv

      counts = {}
      with open("csv_e04.csv", "r", encoding="utf-8", newline="") as f:
          for row in csv.DictReader(f):
              g = row["gender"]
              counts[g] = counts.get(g, 0) + 1
      print(counts)   # {'Female': 1, 'Male': 2}
      ```

      若事先固定只有两类可预建 `{"Male": 0, "Female": 0}`；但在取值不确定时，改用 `counts.get(g, 0) + 1` 或 `if g in counts:` 能避免碰到第三类标签（如 `"Other"`）时抛 `KeyError`。
  - id: q6
    prompt: |
      已知 `person = {"name": "John", "city": ["Helsinki", "Tallinn"]}`，执行 `s = person.copy(); s["city"][0] = "Stockholm"` 后原字典 `person` 是否改变？如何彻底隔离？
    hint: 分析 person["city"] 存放的列表引用在浅拷贝中的去向，以及 copy 模块中的深拷贝函数。
    answer: |
      `person` 会跟着变成 `{'name': 'John', 'city': ['Stockholm', 'Tallinn']}`。因为 `.copy()` 只做了浅拷贝，外层新字典的 `"city"` 键依然指向内存中同一个列表对象。若要修改副本而不影响原字典，必须导入 `import copy` 并使用 `deep = copy.deepcopy(person)` 递归复制所有内层可变对象。
glossary:
  - en: dictionary
    zh: 字典
    note: 存储键值对（key-value pair）的可变映射容器，按键进行 O(1) 平均时间检索
  - en: KeyError
    zh: 键不存在错误
    note: 通过 d[key] 读取或 d.pop(key) 删除字典中不存在的键时抛出的异常
  - en: hashable
    zh: 可哈希
    note: 不可变且具有固定哈希值的类型（str、int、纯不可变 tuple），方能担任字典键或集合元素
  - en: list of dicts
    zh: 列表套字典
    note: 每条记录表示为一个字典、多条记录放进列表，是处理表格与 JSON 数组的标准结构
  - en: shallow copy / deep copy
    zh: 浅拷贝 / 深拷贝
    note: copy() 只复制外层引用；copy.deepcopy() 递归克隆所有嵌套列表与子字典
  - en: set
    zh: 集合
    note: 元素唯一且无序的哈希容器；空集合必须写作 set()，{} 表示空字典
  - en: union / intersection / difference / symmetric difference
    zh: 并集 / 交集 / 差集 / 对称差
    note: 分别对应运算符 a | b、a & b、a - b、a ^ b，及方法 union/intersection/difference/symmetric_difference
  - en: DictReader
    zh: 字典 CSV 读取器
    note: csv.DictReader 将每行自动解析为以表头列名为键的字典，按名取列不依赖列下标
  - en: JSON
    zh: JavaScript 对象表示法
    note: 跨语言纯文本数据交换格式，支持任意层嵌套，键须为双引号字符串且无注释
  - en: json.dumps / json.loads
    zh: JSON 字符串序列化 / 解析
    note: dumps 将 Python 对象转成 JSON 字符串，loads 将 JSON 字符串解析回 Python 对象
  - en: json.dump / json.load
    zh: JSON 文件写入 / 读取
    note: 直接面向文件句柄将 Python 数据写入 JSON 文件或从文件加载解析（后缀无 s）
  - en: __name__ == "__main__"
    zh: 主入口守卫
    note: 区分模块是被直接运行还是被其他脚本 import，防止导入时误执行测试代码
sources:
  - file: Chapter 10 - Part 1 - About data.pdf
    pages: "p3–p5"
    note: 数据分析四层架构与收集、处理、清洗、探索四阶段工作流
  - file: Chapter 10 - Part 2 - Dictionaries.pdf
    pages: "p2–p11"
    note: 字典键值对、键不可变约束、遍历、vs 列表效率、常用方法、记录列表与深浅拷贝
  - file: Chapter 10 - Part 3 - CSV.pdf
    pages: "p2–p5"
    note: csv.DictReader 按列名访问记录及配合字典统计
  - file: Chapter 10 - Part 4 - JSON.pdf
    pages: "p2–p6"
    note: JSON 语法规范、与 Python 字典的硬性差异、dumps/loads 与 dump/load 读写
  - file: Chapter 10 - Part 5 - Own modules.pdf
    pages: "p2–p6"
    note: 自建模块四步骤、__pycache__ 字节码缓存及 __main__ 守卫
  - file: sets.pdf
    pages: "p2–p9"
    note: 集合定义、哈希表原理、增删方法、六种集合运算及 IEEE/TIOBE 榜单练习
  - file: W10E01.py–W10E06.py / calculator.py / csv_e04.csv
    pages: "全文"
    note: 字典查找、记录表、浅拷贝陷阱、DictReader、JSON 往返及自建模块配套代码
---

第 10 章把前面学过的容器、文件与模块能力全部汇合到真实数据处理任务上。工程上的数据分析流程通常分为**收集（Collection）→ 处理（Processing）→ 清洗（Cleanup）→ 探索（EDA）**四个阶段：分别对应文本读取、“列表套字典”记录建模、键值校验与字典频次统计，以及集合去重对比和 **JSON** 跨程序序列化。

---

## 1. 字典（`dict`）：键值对映射与核心操作

**字典（Dictionary）**通过“键 → 值（Key-Value Pair）”组织数据：不必关心元素排在第几位，只要给出唯一的键就能在近似常数时间 `O(1)` 内直接命中目标值。

```python
person = {"name": "John", "age": 30, "city": "New York"}
print(person["name"])          # John
person["age"] = 31             # 键已存在：修改值
person["role"] = "Engineer"    # 键不存在：自动新增键值对
```

键必须是**不可变（可哈希）**类型（字符串、数字或仅含不可变元素的元组），列表不能作键；值则可以是任意对象。需要注意两点易错行为：

1. **读不存在的键抛 `KeyError`**：如 `person["salary"]` 立即报错；赋值则不会报错，若把键名拼错（如 `"nmae"`）只会悄悄多出一条废数据。
2. **遍历与排序语义**：`for key in d:` 默认按插入顺序逐个取出**键**（Python 3.7+ 保证），但这不代表排序；要按字母或大小输出键必须显式调用 `sorted(d)`。

| 操作写法 | 作用 | 返回与边界注意 |
| :--- | :--- | :--- |
| `d[key]` | 按键读取 | 键不存在时直接抛 `KeyError` |
| `d.get(key, default)` | 安全读取 | 键不存在才返回 `default`（若键对应值为 `None`，仍返回 `None`） |
| `key in d` | 检查键存在性 | **只查键，不查值**，平均复杂度 `O(1)` |
| `d.pop(key)` | 删除键并返回其值 | 键不存在抛 `KeyError`；`d.popitem()` 弹出最后一对 `(k, v)` |
| `len(d)` / `sorted(d)` | 统计条目 / 排序键表 | `sorted(d)` 返回有序键列表，不改变原字典 |

统计单词或字符频次时，切忌直接写 `counts[w] += 1`（首次遇到新词必报 `KeyError`），应当采用 **`if w in counts:` 分支**或 **`counts[w] = counts.get(w, 0) + 1`** 先赋初值再累加。

---

## 2. 列表套字典、浅拷贝与深拷贝机制

真实表格与接口数据往往是多条同构记录的集合——**外层列表装记录、每条记录是一个字典**（List of Dicts）：

```python
cars = [
    {"brand": "Ford", "year": 2015, "price": 15000},
    {"brand": "Skoda", "year": 2012, "price": 5000},
]
for car in cars:
    if car["brand"] == "Ford":
        print("Year:", car["year"])    # Year: 2015
```

当需要备份一份字典再做试验性修改时，必须分清 **`copy()`（浅拷贝）** 与 **`copy.deepcopy()`（深拷贝）** 的内存引用界线：

```python
import copy

person = {"name": "John", "city": ["Helsinki", "Tallinn"]}
shallow = person.copy()
shallow["city"][0] = "Stockholm"      # 改了副本里的列表，原 person 也跟着变！

deep = copy.deepcopy(person)
deep["city"][0] = "Oslo"              # 递归克隆所有嵌套层级，原 person 保持独立
```

判断规则极其明确：**只要字典的值（或外层列表的元素）里还嵌套了列表、子字典等可变容器，就必须使用 `copy.deepcopy()`**。

下面的双栏图展示了深浅拷贝的内存拓扑差异，以及第 4 节 JSON 序列化与反序列化的双向类型映射：

<figure class="diagram">
<svg viewBox="0 0 860 320" width="100%" role="img" aria-label="深浅拷贝引用拓扑与 JSON 双向转换双栏图：左栏对比 person.copy() 共享内层列表引用与 copy.deepcopy() 彻底克隆独立列表；右栏展示 Python 字典与 JSON 字符串/文件在 dumps、loads、dump、load 下的双向映射与键类型约束">
  <defs>
    <marker id="arr-dj" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-dj-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--warn)"/>
    </marker>
  </defs>
  <rect x="8" y="8" width="844" height="304" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <!-- Left Panel: Shallow vs Deep copy -->
  <text x="218" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">浅拷贝 copy() vs 深拷贝 deepcopy()</text>
  <rect x="24" y="52" width="176" height="60" rx="6" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="112" y="74" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">person（原字典）</text>
  <text x="112" y="96" text-anchor="middle" font-size="10.5" fill="var(--muted)">"city" 指向列表对象 L1</text>
  <rect x="232" y="52" width="176" height="60" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="320" y="74" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--warn)">shallow = person.copy()</text>
  <text x="320" y="96" text-anchor="middle" font-size="10.5" fill="var(--warn)">"city" 仍指向同一个 L1！</text>
  <rect x="86" y="138" width="260" height="38" rx="6" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.4"/>
  <text x="216" y="161" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--warn)">共享列表 L1: ["Stockholm", "Tallinn"]</text>
  <line x1="112" y1="112" x2="165" y2="136" stroke="var(--ink)" stroke-width="1.4" marker-end="url(#arr-dj)"/>
  <line x1="320" y1="112" x2="265" y2="136" stroke="var(--warn)" stroke-width="1.4" marker-end="url(#arr-dj-warn)"/>
  <!-- Deep copy below -->
  <rect x="24" y="200" width="176" height="86" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="112" y="222" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent)">deep = deepcopy(person)</text>
  <text x="112" y="244" text-anchor="middle" font-size="10.5" fill="var(--ink)">递归新建独立副本 L2</text>
  <text x="112" y="266" text-anchor="middle" font-size="10" fill="var(--muted)">改 deep["city"][0] 互不干扰</text>
  <rect x="232" y="218" width="176" height="46" rx="6" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="320" y="238" text-anchor="middle" font-size="11" font-weight="700" fill="var(--ok)">独立列表 L2</text>
  <text x="320" y="255" text-anchor="middle" font-size="10.5" fill="var(--ink)">["Oslo", "Tallinn"]</text>
  <line x1="200" y1="241" x2="230" y2="241" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arr-dj)"/>
  <!-- Divider -->
  <line x1="428" y1="24" x2="428" y2="294" stroke="var(--line)" stroke-dasharray="4 4"/>
  <!-- Right Panel: JSON -->
  <text x="642" y="34" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">Python 对象 ↔ JSON 序列化与文件往返</text>
  <rect x="448" y="54" width="164" height="86" rx="7" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="530" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">Python 内存对象</text>
  <text x="530" y="98" text-anchor="middle" font-size="10.5" fill="var(--ink)">dict / list / True / None</text>
  <text x="530" y="118" text-anchor="middle" font-size="10" fill="var(--muted)">可用单引号或整数键</text>
  <rect x="676" y="54" width="160" height="86" rx="7" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="756" y="76" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">JSON 字符串 str</text>
  <text x="756" y="98" text-anchor="middle" font-size="10.5" fill="var(--ink)">键必为 "str" 双引号</text>
  <text x="756" y="118" text-anchor="middle" font-size="10" fill="var(--warn)">true / false / null · 无注释</text>
  <line x1="614" y1="80" x2="672" y2="80" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arr-dj)"/>
  <text x="643" y="72" text-anchor="middle" font-size="10" font-weight="700" fill="var(--accent)">dumps</text>
  <line x1="672" y1="114" x2="614" y2="114" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arr-dj-warn)"/>
  <text x="643" y="132" text-anchor="middle" font-size="10" font-weight="700" fill="var(--warn)">loads</text>
  <!-- File roundtrip -->
  <rect x="448" y="176" width="388" height="110" rx="7" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="642" y="198" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">文件持久化（无 s 后缀）：json.dump(obj, f) / json.load(f)</text>
  <text x="466" y="224" font-size="11" fill="var(--ink)">• 典型多记录外形：外层方括号的对象数组 [{"title": ...}, ...]</text>
  <text x="466" y="246" font-size="11" fill="var(--warn)">• 不可逆细节：{1: "a"} 经往返后键变成字符串 "1"</text>
  <text x="466" y="268" font-size="11" fill="var(--ink)">• 安全铁律：始终用 json.loads() 解析外部文本，严禁用 eval()</text>
</svg>
<figcaption>浅拷贝与深拷贝的引用共享对比，以及 Python 字典与 JSON 字符串/文件互转规则。</figcaption>
</figure>

---

## 3. 集合（`set`）去重、成员检测与集合代数

集合专注解决两件事：**极速去重**与**多组元素间的关系运算**。它同样依赖哈希表存储，因此元素必须可哈希，且**空集合必须写作 `set()`**（`{}` 的类型是 `dict`）。

| 集合方法 / 运算符 | 含义与行为 | 易错区别 |
| :--- | :--- | :--- |
| `s.add(x)` / `s.update(it)` | 添加单个元素 / 批量添加可迭代对象元素 | 已存在元素自动忽略 |
| `s.remove(x)` / `s.discard(x)` | 删除指定元素 | `remove` 找不到抛 `KeyError`，`discard` 静默忽略 |
| `a \| b` / `a.union(b)` | **并集**：在 `a` 或在 `b` 中的全部元素 | — |
| `a & b` / `a.intersection(b)` | **交集**：同时属于 `a` 和 `b` 的元素 | — |
| `a - b` / `a.difference(b)` | **差集**：只在 `a` 不在 `b` 的元素 | `a - b` 与 `b - a` 不对称 |
| `a ^ b` / `a.symmetric_difference(b)` | **对称差**：仅出现于其中一方（`(a \| b) - (a & b)`） | 不含两者共有元素 |
| `a <= b` / `a >= b` | 子集 `issubset` / 超集 `issuperset` | 返回布尔值 `True` / `False` |

```python
IEEE = {"Python", "Java", "JavaScript", "C++", "TypeScript"}
TIOBE = {"Python", "C++", "Java", "C", "C#"}

print(sorted(IEEE | TIOBE))   # ['C', 'C#', 'C++', 'Java', 'JavaScript', 'Python', 'TypeScript']
print(sorted(IEEE & TIOBE))   # ['C++', 'Java', 'Python']
print(sorted(IEEE - TIOBE))   # ['JavaScript', 'TypeScript']
print(sorted(IEEE ^ TIOBE))   # ['C', 'C#', 'JavaScript', 'TypeScript']
```

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么打印集合前先 sorted()，以及 d.get(k, 0) 遇 None 陷阱</summary>

1. **消除非确定性展示顺序**：Python 每次启动进程都会启用随机哈希种子（Hash Randomization），直接 `print(my_set)` 在不同机器或不同次运行中输出的排列顺序可能完全不同。为保证结果可测试、可比对，输出集合元素时务必先用 `sorted(my_set)` 转成确定有序的列表。
2. **`dict.get(key, default)` 并非“空值替补”**：设 `d = {"x": None}`，执行 `d.get("x", 0)` 返回的依然是 **`None`** 而不是 `0`，因为 `"x"` 这个键本身存在于字典里！若随后直接写 `d.get("x", 0) + 1`，立刻会引发 `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`。

</details>

---

## 4. `DictReader`、JSON 规范与自建模块

### 4.1 按列名读 CSV：`csv.DictReader`

相比第 7 章手动 `strip().split(",")`（遇到字段内逗号会错位，且靠数字下标 `row[1]` 易混淆），标准库 `csv.DictReader` 自动把首行表头当字典键，逐行产出可读性极高的字典：

```python
import csv

with open("csv_e04.csv", "r", encoding="utf-8", newline="") as csvfile:
    for row in csv.DictReader(csvfile):
        print(row["name"], int(row["age"]), row["gender"])
```

### 4.2 JSON 数据交换格式与四接口辨析

**JSON（JavaScript Object Notation）** 通过花括号对象与方括号数组支持任意层级嵌套，是 Web API 与配置文件的通用标准。必须牢记它与 Python 字典字面量的四条硬区别：

| 对比维度 | Python 字典字面量 | JSON 文本标准 |
| :--- | :--- | :--- |
| 键的类型 | 任意可哈希类型（`1`、`"a"`、`(1, 2)`） | **只能是字符串** |
| 字符串引号 | 单引号 `'a'` 或双引号 `"a"` | **必须双引号 `"a"`** |
| 布尔与空值 | `True` / `False` / `None` | `true` / `false` / `null` |
| 注释 | 支持 `#` 注释 | **严禁注释**（也不允许尾随逗号） |

记忆接口只需看末尾有没有 **`s`（String）**：

- `json.dumps(obj)` / `json.loads(text)`：在 Python 对象与 **JSON 字符串** 之间互转；
- `json.dump(obj, file)` / `json.load(file)`：直接向已打开的 **文件句柄** 写入或读取解析。

<details class="deep-dive" markdown="1">
<summary>深水推导：JSON 往返类型失真、UTF-8 中文保真与 eval 安全红线</summary>

1. **JSON 往返不保证原样还原所有 Python 类型**：因为 JSON 没有元组、集合和整型键概念，序列化时元组会变列表、整型键 `{1: "a"}` 会变字符串键 `{"1": "a"}`，集合更是会直接报错 `TypeError: Object of type set is not JSON serializable`。
2. **保留中文可读性与安全解析**：生成供人类阅读的中文 JSON 时传入 `json.dumps(data, ensure_ascii=False, indent=2)`；反序列化时**永远用 `json.loads()`**，绝不能拿 `eval()` 去执行外部输入的字符串，否则恶意字符串可直接在宿主机执行任意 Python 代码。

</details>

### 4.3 把自己的函数变成模块与 `__main__` 守卫

任何合法命名的 `.py` 文件（如 `calculator.py`）放在调用程序同级目录下即可被 `import calculator` 复用；Python 首次导入时会在同目录生成 `__pycache__` 字节码缓存目录以加速下次加载（可随时删除，提交压缩包前清理更整洁）。

若自建模块内还附带自测代码，必须用 **`if __name__ == "__main__":`** 包裹：因为直接运行文件时 `__name__` 等于 `"__main__"`，而被其他文件 `import` 时 `__name__` 会变为模块名 `"calculator"`，从而避免导入时意外触发测试输出或阻塞输入。

---

## 5. 综合实战例题与选型检查表

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 使用字典实现电话簿增查删与词频前三统计</div>

综合演示字典的键查询、`pop()` 弹出删除以及用 `counts.items()` 按出现次数降序排列：

```python
phone_book = {"Alice": "555-0101", "Bob": "555-0202", "Charlie": "555-0303"}
print("Bob in book:", "Bob" in phone_book, phone_book["Bob"])
removed = phone_book.pop("Charlie")
print("removed:", removed)

text = "the quick brown fox jumps over the lazy dog the fox"
counts = {}
for w in text.split():
    counts[w] = counts.get(w, 0) + 1

top3 = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:3]
for word, n in top3:
    print(word, n)
```

运行输出：

```text
Bob in book: True 555-0202
removed: 555-0303
the 3
fox 2
quick 1
```

`counts.items()` 返回 `(word, count)` 元组视图，`key=lambda kv: kv[1]` 指定按元组第 2 项（频次）降序排列。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 集合四大关系运算筛选语言榜单差异</div>

给定 `A = {"Python", "Java", "C++", "Go"}` 与 `B = {"Python", "C#", "Java", "Rust"}`，计算全集、共同语言、仅在 `A` 以及恰好只在一个榜单中的语言：

```python
A = {"Python", "Java", "C++", "Go"}
B = {"Python", "C#", "Java", "Rust"}

print("union:", sorted(A | B))
print("intersection:", sorted(A & B))
print("only A:", sorted(A - B))
print("exactly one:", sorted(A ^ B))
```

运行输出：

```text
union: ['C#', 'C++', 'Go', 'Java', 'Python', 'Rust']
intersection: ['Java', 'Python']
only A: ['C++', 'Go']
exactly one: ['C#', 'C++', 'Go', 'Rust']
```

对称差 `A ^ B` 严格等价于 `(A | B) - (A & B)`；若用嵌套列表手写四组关系对比，不仅代码冗长且时间复杂度会退化为平方级 `O(n²)`。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 3 · JSON 配置文件写入、读回、修改与持久化往返</div>

演示用 `json.dump()` 写入初始配置，再用 `json.load()` 读回成 Python 字典修改字段并输出标准双引号 JSON 文本：

```python
import json

config = {"user": "alice", "theme": "dark", "font_size": 14}
with open("config.json", "w", encoding="utf-8") as f:
    json.dump(config, f)

with open("config.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

loaded["font_size"] = 16
print(loaded)               # Python dict：单引号打印
print(json.dumps(loaded))   # JSON 字符串：严格双引号
```

运行输出：

```text
{'user': 'alice', 'theme': 'dark', 'font_size': 16}
{"user": "alice", "theme": "dark", "font_size": 16}
```

文件读回后的 `loaded` 是普通的 Python 可变字典，修改后再次调用 `json.dumps()` 即呈现严格双引号的 JSON 文本。

</div>

### 数据结构选型与自查清单

1. **按特征选结构**：有序可重复序列用 `list`；按键极速检索用 `dict`；去重与集合交并差用 `set`；多条结构化记录用 `list[dict]`；跨语言嵌套存储用 **JSON**。
2. **安全访问字典**：不确定键存在时先 `if k in d:` 或 `d.get(k, default)`，计数统计绝不直接 `d[k] += 1`。
3. **拷贝与排序检查**：嵌套列表/字典用 `copy.deepcopy()`；输出集合前用 `sorted()`；空集合写 `set()`。
4. **JSON 与模块规范**：手写 JSON 必须全双引号、无注释、用 `json.loads()` 解析；自建模块测试代码放入 `if __name__ == "__main__":`。
