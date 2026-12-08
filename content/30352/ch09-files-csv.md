---
id: 30352/ch09-files-csv
course_id: "30352"
slug: ch09-files-csv
chapter: 第 7 章 文本文件与 CSV
order: 9
archetype: stem
quality: handcrafted
title: ⑨ 文件读写与 CSV
subtitle: Files, Text I/O and CSV
tldr: 掌握文本文件 open 三模式、readline/readlines 缓冲读写、close 语义与 CSV 矩阵解析。
prerequisites:
  - 字符串切片、strip() 去空白与 split() 分隔方法（Chapter 2）
  - for / while 循环控制与二维列表（矩阵）遍历索引（Chapter 4 / Chapter 6）
outcomes:
  - 区分文本文件与二进制文件的存储本质，理解换行符 \n 在文本行处理中的边界作用
  - 正确选用 open() 的 "r"、"w"、"a" 三种模式，规避 "w" 截断与路径大小写陷阱
  - 使用 readline() 循环、readlines() 列表与 read() 读取文件并正确消除行尾 \n
  - 使用 write() / writelines() 写入数据并手动补全 \n，确保 close() 或 with 释放资源
  - 通过 strip().split(",") 将 CSV 解析为二维列表矩阵，完成筛选、追加与安全重写
exam_points:
  - tier: must
    title: open() 三种模式的行为矩阵（"r" / "w" / "a"）
    detail: '"r" 只读且文件不存在时抛 FileNotFoundError；"w" 只写，不存在则新建、已存在则瞬间清空原内容；"a" 追加，不存在则新建、已存在则在末尾续写。'
  - tier: must
    title: readline()、readlines() 与 read() 的返回值差异
    detail: readline() 每次返回含 \n 的单行字符串，到达文件尾（EOF）返回空串 ""（注意空行返回的是 "\n"）；readlines() 返回含 \n 的字符串列表；read() 一次返回整文件字符串。
  - tier: must
    title: write() 与 writelines() 不会自动添加换行符
    detail: 无论写入单个字符串还是字符串列表，Python 都按原样拼接写入；若未显式在行末加上 "\n"，多条记录会首尾粘连在同一行。
  - tier: must
    title: CSV 矩阵解析的顺序铁律：先 strip() 后 split(",")
    detail: 必须先执行 line.strip() 去除行尾 \n，再按 "," 切分为列列表；若顺序颠倒，最后一列会携带 "\n" 导致比较或数值转换失败。数字列在比较或运算前必须显式 int() 或 float()。
  - tier: warn
    title: 同文件“先读、修改、再写回”的句柄隔离陷阱
    detail: 不能在仍以 "r" 读取文件的同时用 "w" 打开同一文件，否则原内容会立即被清空。正确流程是：读入内存 → close() → 处理列表 → 再用 "w" 重写全文件。
  - tier: warn
    title: 忘记 close()、迭代中 remove() 与引号内含逗号
    detail: 漏写 close() 会导致缓冲区未落盘或被 CodeGrade 判 "File not closed"；在 for row in data 遍历中直接 data.remove(row) 会跳过相邻下一条；含引号逗号（如 "Wang, Z",90）应使用 csv.reader / DictReader。
practice:
  - id: q1
    prompt: 编写程序统计文本文件 `Example.txt` 中一共包含多少个单词（以任意空白字符分隔），并说明空行是否会干扰统计结果。
    hint: 逐行 strip() 后调用不带参数的 split()，再把每行返回列表的长度累加；思考 "".split() 的返回值。
    answer: |
      使用 `readline()` 循环或 `for line in f:` 逐行读取，执行 `words = line.strip().split()`，再累加 `total += len(words)`。不带参数的 `split()` 会按连续空白（空格、制表符）切分并丢弃首尾空白，因此空行（只含 `"\n"`）经 `split()` 后得到空列表 `[]`，`len([]) == 0`，不会多算任何单词。
  - id: q2
    prompt: 将整数 1 到 5 及其平方写入两列表头的 CSV 文件 `squares.csv`（表头为 `number,square`），如何核对输出没有挤成一行？
    hint: 先以 "w" 模式打开文件，先写表头行再循环写 5 行数据，每行末尾必须手动拼接 "\n" 并调用 close()。
    answer: |
      ```python
      f = open("squares.csv", "w", encoding="utf-8")
      f.write("number,square\n")
      for i in range(1, 6):
          f.write(f"{i},{i * i}\n")
      f.close()
      ```

      核对方式：用文本编辑器打开或用 `readlines()` 读回检查 `len(lines) == 6`，并用 `repr(lines[0])` 确认每行末尾都带有 `'\n'` 而非粘连成单行。
  - id: q3
    prompt: 读取一个文本文件，只统计“非空行”（既不包含可见字符、仅含空白或换行的行不计入）的行数。为什么不能用 `if line != "":` 来过滤空行？
    hint: 区分 readline() 读到文件真正末尾（EOF）的返回值与读到文件中空行时的返回值。
    answer: |
      在文本文件中，一个空白行在末尾至少包含换行符 `"\n"`（或若干空格加 `"\n"`），所以 `line != ""` 永远为真；`line == ""` 只在到达文件末尾（EOF）时出现。正确写法是判断 `if line.strip() != "": count += 1`，先把空格、制表符和 `\n` 剥除后再判空。
  - id: q4
    prompt: 读取 `people.csv`（含表头 `name,age,city`），将所有人的年龄加 1 后写入新文件 `people_new.csv`。为什么不能在读取循环里直接用 `"w"` 打开 `people.csv` 写回？
    hint: 思考 open(path, "w") 在执行瞬间对已有磁盘文件做的操作，以及 CSV 表头与数据行的不同处理方式。
    answer: |
      一旦用 `"w"` 打开已有文件，操作系统会立即把文件长度截断为 0，原数据瞬间丢失。正确做法是先以 `"r"` 读完 `lines = f.readlines()` 并 `close()`，接着打开新文件 `people_new.csv`（`"w"`）：表头 `lines[0]` 原样写入，对 `lines[1:]` 逐行 `strip().split(",")` 后把 `row[1]` 转为 `int(row[1]) + 1`，再拼回逗号分隔字符串加 `"\n"` 写入。
  - id: q5
    prompt: 指出代码 `f = open("a.txt", "w"); print(f.readline())` 中的两处严重问题，并给出正确读取首行的写法。
    hint: 既要检查打开模式是否支持读取操作，也要考虑 "w" 模式对原有文件内容的副作用以及资源关闭。
    answer: |
      第一，`open("a.txt", "w")` 在打开瞬间就清空了 `a.txt` 的全部原有内容；第二，`"w"` 是只写模式，紧接着调用 `f.readline()` 会立刻抛出 `io.UnsupportedOperation: not readable` 异常。正确写法为先用 `"r"` 模式打开，读取并打印后再关闭：`f = open("a.txt", "r", encoding="utf-8"); print(f.readline().strip()); f.close()`。
  - id: q6
    prompt: 如果某行 CSV 数据为 `"Wang, Z",90`，手工调用 `line.strip().split(",")` 会得到几个字段？应当改用标准库中的什么工具正确解析？
    hint: 观察双引号内部也存在逗号字符时，按单字符逗号暴力切分会产生什么错位。
    answer: |
      手工 `split(",")` 不识别双引号转义，会把 `"Wang, Z",90` 拆成 `['"Wang', ' Z"', '90']` 共 3 段，彻底破坏姓名列并使分数错位到第 3 列。标准做法是导入 `csv` 模块，使用 `csv.reader` 或 `csv.DictReader` 配合 `open(..., encoding="utf-8", newline="")`，它能把 `"Wang, Z"` 完整识别为单个字段 `Wang, Z`。
glossary:
  - en: file
    zh: 文件
    note: 保存在硬盘或固态硬盘上的持久化数据集合，程序结束后内容依然保留
  - en: text file
    zh: 文本文件
    note: 以 ASCII/Unicode 字符形式按行组织的文件（如 .txt/.csv/.py），可用文本编辑器直接阅读
  - en: binary file
    zh: 二进制文件
    note: 按原始字节序列存储的文件（如 .bin/.exe/.jpg/.png），需专用软件解码
  - en: file handle
    zh: 文件句柄 / 文件对象
    note: open() 返回的 _io.TextIOWrapper 对象，充当程序与磁盘文件之间的读写通道
  - en: open mode
    zh: 打开模式
    note: '"r" 只读、"w" 清空重写、"a" 末尾追加；选错模式会引发报错或数据丢失'
  - en: readline
    zh: 逐行读取
    note: 每次读入一行字符串并保留行尾 \n，到达文件末尾（EOF）时返回空串 ""
  - en: readlines
    zh: 全量读为行列表
    note: 一次读入所有行并返回字符串列表，除可能无换行的末行外每项均带 \n
  - en: strip
    zh: 剥除两端空白
    note: 去除字符串首尾的空格、制表符 \t 与换行符 \n；仅去行尾换行可用 rstrip("\n")
  - en: write / writelines
    zh: 写入 / 写入多行
    note: 将字符串或字符串列表写入文件，两者均不会自动补充换行符 \n
  - en: CSV
    zh: 逗号分隔值
    note: Comma-Separated Values，按行记录二维表格数据，首行通常为列名表头
  - en: header
    zh: 表头
    note: CSV 文件的第一行，用于说明各列字段含义，数值统计前通常需用 lines[1:] 跳过
  - en: FileNotFoundError
    zh: 文件未找到异常
    note: 在 "r" 模式下路径不存在、拼写错误或工作目录不匹配时抛出的运行时错误
sources:
  - file: Files.pdf
    pages: "p2–p6"
    note: 文件持久化意义、文本与二进制文件对比、常见扩展名与五步文件操作生命周期
  - file: Reading_from_file.pdf
    pages: "p2–p10"
    note: open(name, "r") 句柄、FileNotFoundError、readline 循环、strip、readlines 与整文件读取
  - file: Writing_to_file.pdf
    pages: "p2–p5"
    note: '"w" 清空/新建语义、write 与 writelines 需显式补充 \n'
  - file: Appending_.pdf
    pages: "p2"
    note: '"a" 模式在末尾追加、文件不存在时自动新建及关闭句柄'
  - file: CSV.pdf
    pages: "p2–p6"
    note: CSV 结构、表头、Excel 互操作、strip().split(",") 分列及增删改模式
  - file: read_csv.py / append_csv.py / delete_from_csv.py
    pages: "全文"
    note: CSV 读入二维矩阵、追加行及删除指定行后全量重写示例脚本
  - file: people.csv / Example.txt
    pages: "全文"
    note: 课程示例与练习所用的标准文本及逗号分隔测试数据集
---

前面所有程序里的变量、列表和对象都存储在**内存（RAM）**中：一旦程序运行结束或断电，内存状态便随之销毁。若想让实验记录、学生成绩或程序日志在下次启动时依然可用，必须把数据持久化到磁盘（HDD/SSD）上的**文件（File）**中。第 7 章系统建立 Python 文本 I/O 的五步模型，并演示如何用纯字符串操作读写结构化的 **CSV 表格**。

---

## 1. 文本文件存储模型与 open() 模式矩阵

计算机磁盘上的文件本质上都是字节序列，但按内容编码与解读方式可分为两大类：

| 文件类别 | 底层内容形式 | 常见扩展名 | 能否用文本编辑器直接阅读 |
| :--- | :--- | :--- | :--- |
| **文本文件（Text File）** | 按字符编码（ASCII / UTF-8）组织的文本行 | `.txt`、`.csv`、`.html`、`.xml`、`.py` | **可以**，人类可读 |
| **二进制文件（Binary File）** | 原始二进制字节流（无通用行结构） | `.bin`、`.exe`、`.jpg`、`.png`、`.dat` | **不能**，须由专用软件解码 |

本课程的核心读写任务全部围绕**文本文件**展开。文本文件按**行（Line）**组织，相邻两行之间由不可见的换行符 `\n` 分隔——理解这个看不见的 `\n`，就看透了文本读写中九成以上的 bug。

### 1.1 五步生命周期与文件句柄

任何文件操作都遵循标准五步曲：**打开（`open`） → 读或写（`read` / `write`） →（按需追加）→ 关闭（`close`）**。调用内建函数 `open(filename, mode)` 不会立刻把文件内容装进变量，而是向操作系统申请一条通往磁盘文件的通道，返回**文件句柄（File Handle，类型为 `<class '_io.TextIOWrapper'>`）**：

```python
file = open("Example.txt", "r")
print(type(file))   # <class '_io.TextIOWrapper'>
file.close()
```

当文件名拼写错误或所在目录不对时，以只读方式打开会立刻抛出 `FileNotFoundError`：

```python
file = open("missing.txt", "r")
# FileNotFoundError: [Errno 2] No such file or directory: 'missing.txt'
```

### 1.2 三种基本打开模式与路径编码规范

| 模式字符串 | 语义 | 文件不存在时 | 文件已存在时 |
| :--- | :--- | :--- | :--- |
| `"r"` | 只读（Read） | 抛出 `FileNotFoundError` | 指针停在文件开头，从头读取 |
| `"w"` | 覆写（Write） | 自动新建空文件 | **立即清空（截断）全部原有内容** |
| `"a"` | 追加（Append） | 自动新建空文件 | 保留原有内容，指针置于文件末尾 |

> **致命误区：用 `"w"` 读取或“先读后直接改”**——只要执行 `open(path, "w")`，哪怕后面一行 `write()` 都不调用，磁盘上原有数据也会在打开瞬间归零。若需修改文件，必须先用 `"r"` 全部读入内存并 `close()`，改完列表后再用 `"w"` 重写。

跨平台编写路径时还需注意三个工程细节：

1. **大小写与工作目录**：Linux 和 macOS 严格区分 `Example.txt` 与 `example.txt`，Windows 虽不区分大小写但仍应在代码中保持完全一致；相对路径始终相对于**当前工作目录（CWD）**解析，Windows 资源管理器默认隐藏已知扩展名，常造成文件实际叫 `data.txt.txt` 的错觉。
2. **反斜杠转义陷阱**：`"C:\temp\a.txt"` 中的 `\t` 会被 Python 当作制表符！应统一写成正斜杠 `"C:/temp/a.txt"`、双反斜杠 `"C:\\temp\\a.txt"` 或原始字符串 `r"C:\temp\a.txt"`。
3. **显式声明 UTF-8 编码**：Windows 中文系统的默认本地编码往往是 CP936（GBK），读写含中文的文本文件时应显式传入 `encoding="utf-8"`（如 `open("note.txt", "r", encoding="utf-8")`），避免跨平台乱码或 `UnicodeDecodeError`。

---

## 2. 文本读取、写入与资源安全释放

### 2.1 三种读取接口：`readline()`、`readlines()` 与 `read()`

假设 `Example.txt` 包含以下四行英文文本（注意最后一行末尾没有换行符）：

```text
Hello, this is a sample text file.
It contains multiple lines of text.
Python can read this file.
This is the fourth line.
```

Python 提供三种粒度的读取方式，核心差异在于**换行符 `\n` 的保留行为**与**内存占用**：

| 读取方法 | 返回类型 | 行尾 `\n` 是否保留 | 适用场景 |
| :--- | :--- | :--- | :--- |
| `f.readline()` | `str`（单行） | 保留（到 EOF 时返回空串 `""`） | 配合 `while True` 处理超大文件，内存占用极低 |
| `f.readlines()` | `list[str]`（全部行） | 每项保留（末行若原无则不带） | 中小文件或 CSV 批量解析（最常用） |
| `f.read()` | `str`（整文件） | 原样保留在整串内部 | 一次性读取短文本或整体统计字符 |

用 `readline()` 配合 `while` 循环逐行扫描时，必须用 `repr()` 观察隐藏换行符，并牢记 **`""`（EOF）与 `"\n"`（空行）的区别**：

```python
file = open("Example.txt", "r", encoding="utf-8")
while True:
    line = file.readline()
    if line == "":          # 仅文件真正结束时返回空串 ""
        break
    print(line.strip())     # 若直接 print(line)，字符串自带 \n 加 print 换行会多出空行
file.close()
```

调用 `strip()` 会同时剥除字符串**左右两端**的空格、制表符 `\t` 和换行符 `\n`。若行首或行尾原本存在有意义的对齐空格，只应剥除右端换行：`line.rstrip("\n")`。对于较小的文件，直接用 `readlines()` 一步拿到行列表更为简洁：

```python
file = open("Example.txt", "r", encoding="utf-8")
lines = file.readlines()
file.close()

print(len(lines))          # 4
print(repr(lines[0]))      # 'Hello, this is a sample text file.\n'
print(repr(lines[-1]))     # 'This is the fourth line.'（原末行无换行符）
```

> **文件指针单向推进提醒**：同一个文件句柄就像磁带磁头，调用过 `readlines()` 或 `read()` 后指针已经停在文件末尾，再次调用 `read()` 只会得到空字符串 `""`。

### 2.2 写入与追加：`write()`、`writelines()` 与手工换行

无论是 `"w"`（新建/清空）还是 `"a"`（末尾追加），`write(s)` 和 `writelines(list_of_str)` 都**不会自动补写 `\n`**。尽管 `writelines()` 名字里有 `lines`，它实际上只是按顺序把列表里的每个字符串原样拼入文件：

```python
lines = ["Alice,30\n", "Bob,25\n"]
file = open("output.txt", "w", encoding="utf-8")
file.writelines(lines)
file.close()

# 日志场景：多次运行追加记录而不覆盖历史
log = open("log.txt", "a", encoding="utf-8")
log.write("Event recorded.\n")
log.close()
```

每次 `open()` 结束后必须调用 `close()`：否则写入数据可能仍滞留在操作系统写缓冲区中未真正落盘，且文件句柄被长期占用。在 CodeGrade 自动评测中，漏写 `close()` 会直接报错 `File not closed`；把读写成 `"w"` 则报 `Incorrect file mode`。

<details class="deep-dive" markdown="1">
<summary>深水推导：为什么工程上推荐 with open(...) 上下文管理器，以及写缓冲区 flush 机制</summary>

1. **异常下的句柄泄露风险**：若写成 `f = open(...); process(f); f.close()`，一旦 `process(f)` 中途抛出 `ValueError` 或 `ZeroDivisionError`，`f.close()` 永远不会被执行。
2. **上下文管理器协议**：使用 `with open("Example.txt", "r", encoding="utf-8") as f:` 时，Python 保证无论代码块正常结束还是因异常中断，离开缩进块时都会自动调用内部 `__exit__()` 关闭文件并把缓冲区数据强制刷入磁盘（flush）。
3. **教学兼容策略**：基础编程课程的示例与部分静态检查要求显式成对写出 `open()` 与 `close()`，应试或遵循项目模板时按规范书写；工程实战与个人脚本中应优先采用 `with` 语句。

</details>

下面的流水线图展示了文本文件从磁盘字节流到内存矩阵，再经安全重写落盘的完整数据路径：

<figure class="diagram">
<svg viewBox="0 0 860 315" width="100%" role="img" aria-label="文本文件读写与 CSV 矩阵流水线：左侧展示三种 open 模式的指针位置与副作用，中间展示按编码解码与 strip 后 split 的顺序约束，右侧展示内存修改后关闭读句柄并用 w 重写的闭环">
  <defs>
    <marker id="arr-io" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-io-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--warn)"/>
    </marker>
  </defs>
  <rect x="8" y="8" width="844" height="299" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="430" y="34" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--ink)">文本文件 I/O 指针模型与 CSV 安全重写流水线</text>
  <!-- Left Column: open modes -->
  <rect x="24" y="52" width="236" height="236" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="142" y="74" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--ink)">1. open(path, mode) 句柄状态</text>
  <rect x="38" y="90" width="208" height="52" rx="6" fill="var(--surface)" stroke="var(--accent)"/>
  <text x="142" y="111" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent)">"r" 只读：指针在开头</text>
  <text x="142" y="130" text-anchor="middle" font-size="10.5" fill="var(--muted)">文件缺失 → FileNotFoundError</text>
  <rect x="38" y="154" width="208" height="56" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="142" y="175" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--warn)">"w" 重写：打开即清空</text>
  <text x="142" y="196" text-anchor="middle" font-size="10.5" fill="var(--warn)">旧内容瞬间归零，缺失则新建</text>
  <rect x="38" y="222" width="208" height="52" rx="6" fill="var(--surface)" stroke="var(--ok)"/>
  <text x="142" y="243" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ok)">"a" 追加：指针在末尾</text>
  <text x="142" y="262" text-anchor="middle" font-size="10.5" fill="var(--muted)">保留历史，write() 需自带 \n</text>
  <!-- Middle Column: Read & Parse -->
  <rect x="292" y="52" width="276" height="236" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="430" y="74" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--ink)">2. 行读取与 CSV 矩阵解析链</text>
  <rect x="310" y="90" width="240" height="44" rx="6" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="430" y="109" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--ink)">磁盘字节 → UTF-8 解码为行</text>
  <text x="430" y="126" text-anchor="middle" font-size="10.5" fill="var(--muted)">readlines() 得 ['Alice,30,NY\n', ...]</text>
  <line x1="430" y1="134" x2="430" y2="152" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arr-io)"/>
  <rect x="310" y="154" width="240" height="52" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="430" y="175" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--accent)">先 line.strip() 再 .split(",")</text>
  <text x="430" y="195" text-anchor="middle" font-size="10.5" fill="var(--ink)">必须先去 \n，再切分为 ['Alice','30','NY']</text>
  <line x1="430" y1="206" x2="430" y2="224" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arr-io)"/>
  <rect x="310" y="226" width="240" height="48" rx="6" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="430" y="246" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--ink)">列类型显式转换 int() / float()</text>
  <text x="430" y="264" text-anchor="middle" font-size="10.5" fill="var(--muted)">防止字符串比较 "9" &gt; "28" 为真</text>
  <!-- Right Column: Safe Rewrite -->
  <rect x="600" y="52" width="236" height="236" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="718" y="74" text-anchor="middle" font-size="12.5" font-weight="700" fill="var(--ink)">3. 修改/删除记录的安全闭环</text>
  <rect x="616" y="92" width="204" height="42" rx="6" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="718" y="110" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--ink)">读完立即 f.close()</text>
  <text x="718" y="126" text-anchor="middle" font-size="10.5" fill="var(--muted)">释放文件锁后再操作内存矩阵</text>
  <line x1="718" y1="134" x2="718" y2="152" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arr-io)"/>
  <rect x="616" y="154" width="204" height="48" rx="6" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="718" y="174" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--ink)">筛选重建新列表 safe = [...]</text>
  <text x="718" y="192" text-anchor="middle" font-size="10.5" fill="var(--warn)">禁止在遍历中直接 data.remove()</text>
  <line x1="718" y1="202" x2="718" y2="220" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arr-io)"/>
  <rect x="616" y="222" width="204" height="52" rx="6" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="718" y="243" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ok)">"w" 打开拼 "," + "\n" 重写</text>
  <text x="718" y="262" text-anchor="middle" font-size="10.5" fill="var(--ink)">最后 close() 确保缓冲区落盘</text>
  <!-- Cross arrows -->
  <line x1="260" y1="116" x2="290" y2="116" stroke="var(--accent)" stroke-width="1.6" marker-end="url(#arr-io)"/>
  <line x1="568" y1="180" x2="598" y2="180" stroke="var(--accent)" stroke-width="1.6" marker-end="url(#arr-io)"/>
  <line x1="550" y1="250" x2="598" y2="250" stroke="var(--warn)" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#arr-io-warn)"/>
</svg>
<figcaption>文本文件打开模式指针行为、strip/split 先后顺序，以及 CSV 安全读改写闭环。</figcaption>
</figure>

---

## 3. CSV 结构化解析、筛选与安全重写

**CSV（Comma-Separated Values，逗号分隔值）** 是以纯文本形式存储二维表格的通用格式：每行是一条记录，逗号分隔各个字段，首行通常为**表头（Header）**。在课程脚本 `read_csv.py`、`append_csv.py` 与 `delete_from_csv.py` 中，操作对象是 `people.csv`（初始包含表头 `name,age,city` 与 7 条人员数据共 8 行；执行 `append_csv.py` 追加 `Peter,52,Helsinki` 后变为 9 行）。

### 3.1 四步解析为二维矩阵

```python
file = open("people.csv", "r", encoding="utf-8")
lines = file.readlines()
file.close()

data = []
for line in lines:
    row = line.strip().split(",")
    data.append(row)

print(data[0])    # ['name', 'age', 'city']
print(data[1])    # ['Alice', '30', 'New York']
```

解析后得到的 `data` 是一个“列表的列表”（二维矩阵）：`data[i][0]` 是第 `i` 行的姓名，`data[i][1]` 是年龄字符串。**严禁把 `strip()` 与 `split(",")` 顺序写反**：先 `split` 会把末尾列污染成 `'New York\n'` 或 `'30\n'`。另外，所有从文本读入的字段都是 `str`，做年龄筛选时必须跳过表头 `data[1:]` 并转成 `int`：

```python
for row in data[1:]:
    if int(row[1]) > 28:     # 若不转 int，字符串比较 "9" > "28" 会错判为 True
        print(row[0], "is", row[1])
```

### 3.2 追加与删除行的经典隐患

向 `people.csv` 末尾新增一条记录只需用 `"a"` 模式写入逗号拼接串加 `"\n"`；而**删除某条记录**只能采用“全量读入 → 内存过滤 → `"w"` 重写全文件”的方案。课程示例 `delete_from_csv.py` 演示了以下删除循环：

```python
# 隐患写法：边遍历列表边调用 remove()
for line in data:
    if line[0] == "Eva":
        data.remove(line)
```

如果数据里只有一条 `"Eva"`，该写法碰巧结果正确；但只要存在**两条紧挨着的待删记录**，`remove()` 会让后面的元素立刻前移一格，而 `for` 循环的内部游标仍继续往前走，导致第二条待删记录被直接跳过！工程上永远应采用**新建保留列表**的方式替代原地 `remove()`：

```python
safe_rows = []
for row in data:
    if row[0] != "Eva":
        safe_rows.append(row)

out = open("people.csv", "w", encoding="utf-8")
for row in safe_rows:
    out.write(",".join(row) + "\n")
out.close()
```

<details class="deep-dive" markdown="1">
<summary>深水推导：引号内含逗号的记录破坏 split(",") 时，csv.DictReader 如何破局</summary>

1. **手工分割的脆弱性**：一旦字段值本身合法地包含逗号或两端空格（例如 `"Wang, Z",90`），`line.strip().split(",")` 会把它错拆成 3 列，而且无差别 `strip()` 还会抹去某些字段两端有意保留的空格。
2. **标准库 `csv` 解析器**：Python 标准库提供符合 RFC 4180 规范的 `csv.reader` 与 `csv.DictReader`，能够正确识别引号转义边界并把列名映射为字典键：

```python
import csv
import io

source = io.StringIO('name,score\n"Wang, Z",90\nLi,80\n')
rows = list(csv.DictReader(source))
print(rows[0]["name"], int(rows[0]["score"]))   # Wang, Z 90
```

3. **真实文件换行参数**：用 `csv` 模块读写本地磁盘文件时，应固定写成 `with open(path, encoding="utf-8", newline="") as f:`，交由 `csv` 解析器自行处理跨平台换行符，避免 Windows 下写入时出现多余空行。

</details>

---

## 4. 文件调试策略与典型例题实战

文件程序一旦输出异常，不要盲目猜逻辑，直接打印三项证据就能定位九成问题：

1. `print(len(lines))`——确认读取的总行数是否含空行或漏了末行；
2. `print(repr(lines[0]))`——让隐藏的 `\n`、`\r`、`\t` 与多余空格现形；
3. `print(repr(data[0]))`——核对 `split` 后的列数与首尾引号、换行符状态。

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 统计 Example.txt 的总行数并找出最长的一行</div>

先用 `readlines()` 全部读入，比较长度前必须调用 `strip()` 剥除末尾 `\n`，否则第 1–3 行会比实际内容多算 1 个字符，而无换行的第 4 行不加 1，导致长度比较失真。

```python
file = open("Example.txt", "r", encoding="utf-8")
lines = file.readlines()
file.close()

print("lines:", len(lines))

longest = ""
for line in lines:
    clean = line.strip()
    if len(clean) > len(longest):
        longest = clean

print("longest:", longest)
print("length:", len(longest))
```

运行输出：

```text
lines: 4
longest: It contains multiple lines of text.
length: 35
```

初始化 `longest = ""` 适合找**最长行**（任何非空行长度都大于 `0`）；若改为找**最短非空行**，则绝不能初始化为空串，而应先过滤空行再取第一条有效行作初值。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 写入学生成绩 CSV 后重新读回计算平均分</div>

将内存元组列表写入 `scores.csv`（注意先写表头且每行末尾手动加 `\n`），关闭句柄后再用 `"r"` 重新读取，跳过表头 `lines[1:]` 并把分数列转为 `float`。

```python
rows = [("Alice", 90), ("Bob", 75), ("Charlie", 60)]

out = open("scores.csv", "w", encoding="utf-8")
out.write("name,score\n")
for name, score in rows:
    out.write(name + "," + str(score) + "\n")
out.close()

inp = open("scores.csv", "r", encoding="utf-8")
lines = inp.readlines()
inp.close()

total = 0.0
count = 0
for line in lines[1:]:
    parts = line.strip().split(",")
    total += float(parts[1])
    count += 1

print("average:", round(total / count, 1))
```

运行输出：

```text
average: 75.0
```

写成 `str(score)` 是因为 `+` 不能直接拼接字符串与整数；跳过 `lines[1:]` 则避免了把表头字符串 `"score"` 传给 `float()` 时抛出 `ValueError`。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 3 · 从 people.csv 中筛选年龄大于 30 岁的姓名与城市</div>

先剥离表头 `lines[1:]`，按 `strip().split(",")` 构建矩阵后逐行比较年龄整数：

```python
file = open("people.csv", "r", encoding="utf-8")
lines = file.readlines()
file.close()

data = []
for line in lines[1:]:
    clean = line.strip()
    if clean != "":
        data.append(clean.split(","))

for row in data:
    if int(row[1]) > 30:
        print(row[0], "-", row[2])
```

在包含 `Peter,52,Helsinki` 的完整 `people.csv` 上运行输出：

```text
Charlie - Chicago
Frank - Miami
Peter - Helsinki
```

先判断 `clean != ""` 能防御文件末尾多留空行引发的 `IndexError`；城市名 `New York` 内部含空格并不影响结果，因为 `split(",")` 只按逗号切分。

</div>

### 操作与防错检查清单

1. **打开前先定模式**：读用 `"r"`、新建或全量覆盖用 `"w"`、追加日志用 `"a"`，含中文必加 `encoding="utf-8"`。
2. **换行契约**：读入后先 `strip()`（或保留左侧空格时用 `rstrip("\n")`）再 `split(",")`；写入时每行末必补 `"\n"`。
3. **关闭与隔离**：每次 `open()` 必配 `close()`（或用 `with open(...) as f:`）；绝对不在读句柄未关闭时用 `"w"` 打开同一个文件。
4. **类型与异常边界**：数字列先 `int()`/`float()` 再比较；导入外部数据时遇到非法数字行应记录行号与原因，严禁用裸 `except: pass` 静默丢弃数据。
