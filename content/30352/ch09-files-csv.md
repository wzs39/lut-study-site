---
id: 30352/ch09-files-csv
course_id: '30352'
slug: ch09-files-csv
chapter: 第 7 章 文本文件与 CSV
order: 9
archetype: stem
quality: migrated
title: ⑨ 文件读写与 CSV
subtitle: Files, Text I/O and CSV
tldr: 前面所有程序的数据都只活到程序结束
prerequisites:
- 已掌握「编程基础」前面章节核心内容
outcomes:
- 说出文本文件与二进制文件的区别，并判断本课处理哪一类
- 用 open 的三种模式打开文件，解释 w 为什么会清空内容
- 用 readline 循环与 readlines 两种方式读文件，并处理行尾换行
- 用 write / writelines 写文件，自行补 \n
- 把 CSV 读成「列表的列表」，做筛选、追加与整体重写
exam_points:
- tier: must
  title: r / w / a 三种模式的区别；readline 与 readlines 的返回形式
  detail: r / w / a 三种模式的区别；readline 与 readlines 的返回形式；行尾 \n 与 strip()；CSV 的 strip().split(",")；必须 close()。
- tier: warn
  title: 易错 1 w 模式清空文件
  detail: 想「读进来改一改再写回」，必须先把内容全读进内存、关掉文件，再用 w 重写。不能边读边写同一个文件。
- tier: warn
  title: 易错 2 换行符处理
  detail: print(line) 会多出空行（行自带 \n 加 print 的换行）；write() 不会自动换行。读写两侧的 \n 都要自己负责。
- tier: warn
  title: 易错 3 相对路径 / 大小写
  detail: FileNotFoundError 先查三件事：文件名拼写与大小写、当前工作目录、扩展名是否隐藏（Windows 默认隐藏扩展名，a.txt.txt 很常见）。
- tier: warn
  title: 进阶
  detail: 'with open(...) as f: 自动关闭；csv 模块能正确处理字段内含逗号与引号的情况（第 12 讲 DictReader）；大文件应逐行 readline 处理而不是 readlines 全读进内存。'
practice:
- id: q1
  prompt: 写程序统计 Example.txt 中一共有多少个单词（以空格分隔）。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 逐行 `strip().split()`（不带参数的 `split()` 按任意空白切），每行的 `len()` 累加。注意空行切出来是空列表，长度 0，不影响结果。
- id: q2
  prompt: 把 1 到 5 的平方写成两列表头的 CSV 文件 `squares.csv`（数字,平方）。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: '`"w"` 打开，先写 `"number,square\n"`，再循环 `range(1, 6)` 写 `str(i) + "," + str(i * i) + "\n"`，最后 `close()`。检查方法：用记事本打开看是否有 6 行。'
- id: q3
  prompt: 读入一个文本文件，输出去掉空行后的行数。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: '读所有行，`if line.strip() != "": count += 1`。关键是用 `strip()` 判断——只含 `\n` 的行 `strip()` 后是空串，而 `line == ""` 只匹配文件末尾。'
- id: q4
  prompt: 把 people.csv 中所有人的年龄加一，写回一个新文件 `people_new.csv`（保留表头）。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 读 `people.csv` 得矩阵，表头原样写入新文件；数据行把 `row[1]` 转 `int` 加一，再拼回字符串写 `people_new.csv`。绝不能直接写回原文件——用 `"w"` 打开原文件会先把数据清空。
- id: q5
  prompt: 解释并修正：`f = open("a.txt", "w"); print(f.readline())`。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 两个错误：`"w"` 模式不能读（应 `"r"`）；`readline()` 是文件对象的方法，用 `print(f.readline())` 可以，但打开后马上清空了文件。正确写法是 `"r"` 打开、读完、`close()`。
- id: q6
  prompt: 补充训练 1 · CSV一行"Wang, Z",90用split(",")会得到几段？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 三段，破坏姓名字段；csv.reader正确得到两个字段。
- id: q7
  prompt: 补充训练 2 · 读取末尾换行时为什么不宜对所有字段一律strip？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: strip会删除字段两端本来有意义的空格。先让CSV解析器处理记录，再按字段契约清理。
- id: q8
  prompt: 补充训练 3 · 导入100行中第50行数字非法，怎样避免静默丢失？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: '报告行号和原因；按明确策略整批拒绝或保留有效行并返回错误列表。不要用except: pass隐藏损坏。'
glossary:
- en: file
  zh: 文件
  note: A collection of data stored on disk.
- en: text file
  zh: 文本文件
  note: Stores characters; readable in a text editor.
- en: binary file
  zh: 二进制文件
  note: Stores raw bytes; needs special software.
- en: file handle
  zh: 文件句柄
  note: The object returned by open(); a channel to the file.
- en: mode
  zh: 打开模式
  note: '"r" read, "w" write (truncates), "a" append.'
- en: readline
  zh: 读一行
  note: Returns one line including its \n, or "" at EOF.
- en: readlines
  zh: 读成列表
  note: Returns a list of lines, each keeping its \n.
- en: strip
  zh: 去两端空白
  note: Removes spaces, tabs and newlines from both ends.
- en: write
  zh: 写入
  note: file.write("text") does not add a newline.
- en: writelines
  zh: 写多行
  note: Writes a list of strings; newlines must be included.
- en: append
  zh: 追加
  note: '"a" mode adds content at the end without erasing.'
- en: CSV
  zh: 逗号分隔值
  note: Rows of comma-separated fields; opens as a table.
- en: header
  zh: 表头
  note: The first row of a CSV file with column names.
- en: FileNotFoundError
  zh: 文件不存在
  note: Raised when the path cannot be found.
sources:
- file: Files.pdf
  pages: p2–p6
  note: 文件的定义与存储介质、文本/二进制文件的区别、常见扩展名、五步文件操作
- file: Reading_from_file.pdf
  pages: p2–p10
  note: open(name, "r") 与文件句柄、FileNotFoundError、readline 循环、strip、readlines、整文件读取
- file: Writing_to_file.pdf
  pages: p2–p5
  note: '"w" 清空/新建、write、writelines、需自行补 \n'
- file: Appending_.pdf
  pages: p2
  note: '"a" 模式追加、不存在则新建、追加后 close'
- file: CSV.pdf
  pages: p2–p6
  note: CSV 定义、表头、Excel 互操作、split 分列、读/追加/删除三个示例
- file: read_csv.py / append_csv.py / delete_from_csv.py
  pages: 全文
  note: CSV 读入矩阵、追加一行、删除一行后整体重写
- file: people.csv / Example.txt
  pages: 全文
  note: 本讲所有示例使用的数据文件内容
---

## 一、为什么需要文件

到现在为止，程序里的数据都活在内存里：程序一结束，变量、列表全部消失（Files p2）。要让数据「关机之后还在」，就得写进文件。文件（file）是存放在硬盘（HDD）或固态盘（SSD）上的一串数据。

课件把文件分成两大类（Files p3–p5）：

| 类别 | 内容形式 | 常见扩展名 | 能否直接用文本编辑器改 |
| --- | --- | --- | --- |
| 文本文件 text file | 字符（ASCII / Unicode） | .txt .csv .html .xml .py | 能 |
| 二进制文件 binary file | 原始字节 | .bin .exe .jpg .png .dat | 不能，需要专门软件 |

这门课**只处理文本文件**。判断依据很简单：能用记事本打开、能看懂，就是文本文件。文本文件按**行**组织，每行末尾有一个换行符 `\n`——这一点决定了后面所有读写细节。

课件的文件操作清单有五步（Files p6）：打开（读/写/追加）、读、写、追加、关闭。下面按这个顺序展开。

## 二、open()：打开文件并拿到句柄

打开文件的函数是 `open(文件名, 模式)`，返回值叫文件对象（file object）或文件句柄（file handle）（Reading p2）。它本身不装内容，只是「通向那个文件的一条通道」。

```python
file = open("Example.txt", "r")
print(type(file))
```

```
<class '_io.TextIOWrapper'>
```

文件不存在时，读模式会直接报错：

```
file = open("example.txt", "r")
```

```
FileNotFoundError: [Errno 2] No such file or directory: 'example.txt' 
```

注意文件名**大小写敏感**：`Example.txt` 与 `example.txt` 是两个不同的文件。Linux 与 macOS 上尤其明显，Windows 上虽然不区分，但代码里也不该靠这个巧合。

| 模式 | 含义 | 文件不存在时 | 文件已存在时 |
| --- | --- | --- | --- |
| `"r"` | 只读 | 报 `FileNotFoundError` | 从头读 |
| `"w"` | 只写 | 新建空文件 | **清空原有内容** |
| `"a"` | 追加 | 新建空文件 | 保留内容，写在末尾 |

> **w 模式会清空文件**：这是最贵的一课：用"w"打开一个已有文件，内容立刻被抹掉，哪怕你一行都没写。只想加内容就用"a"；只想读就别写。

## 三、读文件

### 3.1 readline()：一次一行

假设 `Example.txt` 有四行（课件原文）：

```
Hello, this is a sample text file.
It contains multiple lines of text.
Python can read this file.
This is the fourth line.
```

`readline()` 每次读一行，返回字符串，**行尾的 `\n` 保留在字符串里**；读到文件末尾后再调用，返回空字符串 `""`（Reading p4）。

```python
file = open("Example.txt", "r")
line1 = file.readline()
print(repr(line1))
line2 = file.readline()
print(repr(line2))
file.close()
```

```
'Hello, this is a sample text file.\n'
'It contains multiple lines of text.\n'
```

用 `repr()` 才能看见那个隐藏的 `\n`。直接 `print(line1)` 会看到「多一个空行」，因为字符串自带一个换行、`print` 又补一个。

### 3.2 用循环读到结尾

```python
file = open("Example.txt", "r")
while True:
    line = file.readline()
    if line == "":
        break
    print(line.strip())
file.close()
```

```
Hello, this is a sample text file.
It contains multiple lines of text.
Python can read this file.
This is the fourth line.
```

`line == ""` 是「读完了」的信号，不是空行——空行读出来是 `"\n"`。这个区别在统计行数时非常关键。

### 3.3 strip()：去掉行尾换行与空白

`strip()` 去掉字符串两端的空白字符，包括空格、制表符、换行符（Reading p6）。读文件时几乎总要配它：

```python
print(repr("  hello  \n".strip()))
print(repr("hello\n".strip()))
```

```
'hello'
'hello'
```

要小心 `strip()` 会去掉**两端所有**空白：如果数据本身前后有意义的空格（比如对齐的表格），就改用 `rstrip("\n")` 只去换行。

### 3.4 readlines()：一次读成列表

`readlines()` 把整个文件读成一个列表，每个元素是一行，**仍然带着 `\n`**；最后一行如果文件本身没有换行符，就不带（Reading p8）。

```python
file = open("Example.txt", "r")
lines = file.readlines()
file.close()
print(len(lines))
print(repr(lines[0]))
print(repr(lines[-1]))
```

```
4
'Hello, this is a sample text file.\n'
'This is the fourth line.'
```

拿到列表后就能用第 8 讲的所有手段：`len()` 求行数、切片取前几行、循环处理。这也是 CSV 处理的标准起点。

### 3.5 read()：一次读完整个文件

课件最后提到「读取整个文件」（Reading p10）：`read()` 不带参数时返回一个包含全部内容的字符串。适合小配置文件；文件大时会把内存占满。

```python
file = open("Example.txt", "r")
content = file.read()
file.close()
print(len(content))
print(content.count("\n"))
```

```
122
3
```

三个换行符对应四行——最后一行没有换行符。同一个文件也可以先 `readlines()` 再 `read()`，但第二次会得到空字符串，因为读写位置（文件指针）已经到末尾了。

## 四、写文件

用 `"w"` 打开就是写模式（Writing p2）：文件不存在会新建，已存在会被清空。写用 `write()`（写一个字符串）或 `writelines()`（写一个字符串列表）。

```
file = open("output.txt", "w")
file.write("First line\n")
file.write("Second line\n")
file.close()
```

`write()` **不会自动加换行**，想让每行独立就必须自己写 `\n`。忘记加的后果是所有内容挤成一行。

```
lines = ["Alice,30\n", "Bob,25\n"]
file = open("output2.txt", "w")
file.writelines(lines)
file.close()
```

`writelines()` 同样不会补换行（Writing p5 专门强调）：列表里每个字符串该带 `\n` 就得带，否则会被首尾相连。它名字里的「lines」容易让人误以为会自动分行。

## 五、追加：a 模式

追加（append）是在文件**末尾**加内容，不动原有数据（Appending p2）。模式写 `"a"`，文件不存在时自动新建。

```
file = open("log.txt", "a")
file.write("This is the text to append.\n")
file.close()
```

连续运行三次，`log.txt` 里就有三行相同内容——这正是日志（log）的写法：程序每次运行追加一条，历史记录全部保留。

## 六、CSV：用逗号分列的文本

### 6.1 结构

CSV（comma-separated values）是用逗号分隔字段的文本文件（CSV p2）。每一行是一条记录，每个逗号前是一个字段；第一行通常是表头（header），也可能没有。

```
name,age,city
Alice,30,New York
Bob,25,Los Angeles
Charlie,35,Chicago
```

它在 Excel 里打开就是一张表，但本质仍是纯文本——所以用同样的 `open` + `readlines` 就能处理。

### 6.2 读 CSV：strip + split

课件的 read_csv.py 给出标准四步（CSV p6）：打开 → `readlines` → 关文件 → 逐行 `strip().split(",")` 装进列表。

```python
file = open("people.csv", "r")
lines = file.readlines()
file.close()

data = []
for line in lines:
    row = line.strip().split(",")
    data.append(row)

print(data[0])
print(data[1])
print(len(data))
```

```
['name', 'age', 'city']
['Alice', '30', 'New York']
8
```

顺序不能反：先 `strip()` 去掉行尾 `\n`，再 `split(",")`；若先 split，最后一列会变成 `'New York\n'`（带换行）。得到的 `data` 是「列表的列表」，即第 8 讲的矩阵：`data[i][0]` 是第 i 行的姓名，`data[i][1]` 是年龄（仍是字符串）。

```python
for row in data[1:]:
    if int(row[1]) > 28:
        print(row[0], "is", row[1])
```

```
Alice is 30
Charlie is 35
```

注意 `row[1]` 是字符串，比较大小或做算术前必须 `int()`，否则 `"9" > "28"` 会为真。

### 6.3 追加一行

```
file = open("people.csv", "a")
row = "Peter,52,Helsinki\n"
file.write(row)
file.close()
```

追加 CSV 就是把一整行拼成字符串写进去，末尾别忘 `\n`。字段里若本身含逗号（如地址），这种「手工拼」的写法就会错位——那种情况要用第 12 讲的 `csv` 模块。

### 6.4 删除一行（并说明示例中的隐患）

课件的 delete_from_csv.py 先全部读进内存，改完再整体写回：

```python
file = open("people.csv", "r")
lines = file.readlines()
file.close()

data = [line.strip().split(",") for line in lines]

for line in data:
    if line[0] == "Eva":
        data.remove(line)

file = open("people.csv", "w")
for line in data:
    file.write(line[0] + "," + line[1] + "," + line[2] + "\n")
file.close()
```

思路是对的：读模式不能删，只能用写模式把「改好的全部内容」重写一遍。但**边遍历边 `remove` 有隐患**：删除后后面的元素整体前移，循环变量还按旧位置前进，于是紧跟在被删元素后的那一条会被跳过。这里只有一条 Eva 所以结果正确；要删多条就得遍历副本或重建列表。

```python
safe = []
for row in data:
    if row[0] != "Eva":
        safe.append(row)
```

「筛选出要保留的，重建一个新列表」永远比「在列表里删」安全，值得养成习惯。

## 七、关闭文件与资源管理

每个 `open` 都必须配一个 `close()`（Files p6）。不关的后果：写入的内容可能还在缓冲区没落盘；文件被占用，别的程序改不了；程序开很多文件会耗尽句柄。

CodeGrade 会直接检查这一点（CG Guide 第 4.1.2 节）：反馈里出现 `File not closed` 就是忘了 `close()`；出现 `Incorrect file mode` 则是模式写错（该 `"r"` 写了 `"w"`）。

> **拓展：with 语句**：Python 还有with open(...) as f:的写法，离开缩进块时自动关闭文件，即使中途抛异常也会关。课程示例统一用open/close，考试按课程写法即可；但在自己的项目里with更安全。

## 八、路径与编码

文件名可以写相对路径（`"people.csv"`，相对**当前工作目录**）或绝对路径（`"C:/data/people.csv"`）。IDLE 里运行时，当前目录通常是脚本所在目录；从别处运行时可能变，找不到文件的第一个排查点就是它。

Windows 路径里的反斜杠是转义字符（第 3 讲）：`"C:\temp\a.txt"` 中的 `\t` 会被当成制表符。三种写法都可行：`"C:/temp/a.txt"`（推荐）、`"C:\\temp\\a.txt"`、或原始字符串 `r"C:\temp\a.txt"`。

中文内容要保证编码一致：`open(..., encoding="utf-8")` 是明确写法。Windows 默认编码不一定是 UTF-8，读写含中文的文件时若出现乱码，先检查这一点（属拓展内容，课程示例未涉及）。

### 九、常见错误与调试

> **用 w 打开想读的文件**：内容瞬间被清空。规律：读用 r、写用 w、加内容用 a；不确定时先r读一遍看内容。

> **忘记 close 或忘记 \n**：不 close 可能丢数据、被 CodeGrade 判File not closed；writelines不补换行，忘记\n会全挤成一行。

> **strip 与 split 顺序颠倒**：先 split 会让最后一列带\n，后续比较、转数字全部失败。固定写line.strip().split(",")。

> **出问题先打印三件事**：打印len(lines)、repr(lines[0])、repr(data[0])。绝大多数文件问题在这三个输出里就能看出来：行数不对、换行没去掉、切分错位。

### 过程精讲：从字节到记录的处理流水线

文件读取先用编码把字节解成字符串，再把行拆成字段，再转换字段类型。每一层都有不同错误：文件不存在、编码不匹配、字段数错误、数值非法。CSV不能简单按逗号split，因为引号内可以合法包含逗号。

```python
import csv
import io
source = io.StringIO('name,score\n"Wang, Z",90\nLi,80\n')
rows = list(csv.DictReader(source))
print(rows[0]["name"], int(rows[0]["score"]))
```

输出Wang, Z 90。真实文件使用with open(path,encoding="utf-8",newline="") as f。读取不会自动把数字字符串变成int；写模式w会截断既有文件，应在确认后使用。

> **自测方式**：先遮住输出，按语句写下状态变化，再运行验证；出现差异时先检查类型、边界与副作用。

### 典型例题与解析

<div class="worked-example" markdown="1">
<div class="example-label">例 1 读取 Example.txt，输出行数、最长的一行及其长度。</div>

用 `readlines()` 一次读入，再用第 8 讲的循环找最长行。比较长度前先 `strip()`，否则行尾的 `\n` 会算进长度。

```python
file = open("Example.txt", "r")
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

输出：

```
lines: 4
longest: It contains multiple lines of text.
length: 35
```

解释：`readlines()` 得到 4 个元素；`strip()` 让每行去掉换行再比较；`longest` 初值用空串，因为任何行都比它长（若求最短行就不能这么初始化）。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 2 把一组学生成绩写成 CSV 文件，再读回来计算平均分。</div>

写的时候用 `w` 模式 + 手工拼行；读的时候用 `strip().split(",")`，数字列要 `float()`。

```python
rows = [("Alice", 90), ("Bob", 75), ("Charlie", 60)]

file = open("scores.csv", "w")
file.write("name,score\n")
for name, score in rows:
    file.write(name + "," + str(score) + "\n")
file.close()

file = open("scores.csv", "r")
lines = file.readlines()
file.close()

total = 0
count = 0
for line in lines[1:]:
    parts = line.strip().split(",")
    total = total + float(parts[1])
    count = count + 1

print("average:", round(total / count, 1))
```

输出：

```
average: 75.0
```

解释：写文件时先写表头，再逐行写「姓名,分数」；`str(score)` 把数字变字符串才能拼接。`lines[1:]` 跳过表头；`float(parts[1])` 把 `'90'` 变成数字。平均 (90+75+60)/3 = 75.0。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 3 从 people.csv 中筛选出年龄大于 30 的人，输出姓名与城市。</div>

先读到矩阵，再用两层下标取值；比较前把年龄转成整数。

```python
file = open("people.csv", "r")
lines = file.readlines()
file.close()

data = []
for line in lines[1:]:
    data.append(line.strip().split(","))

for row in data:
    if int(row[1]) > 30:
        print(row[0], "-", row[2])
```

输出：

```
Charlie - Chicago
Frank - Miami
```

解释：`lines[1:]` 去掉表头；`row[1]` 是年龄字符串，`int()` 之后才能比大小；`row[2]` 是城市，本身含空格（`New York`）也不受影响，因为分割只看逗号。

</div>

### 操作清单

### 读写文件之前

1. 我要读、写还是追加？`r` / `w` / `a` 先定下来
2. 文件路径对不对？相对路径先确认当前工作目录
3. 读完要做什么：整行处理用 `readline` 循环，批量处理用 `readlines`
4. 写的时候每一行末尾有没有 `\n`
5. 结束前一定调用 `close()`

### 调试文件问题

- 先 `print(len(lines))` 确认行数
- 用 `repr(lines[0])` 看隐藏的 `\n`
- CSV 一定是 `strip()` 在前、`split(",")` 在后
- 数字列比较或运算前先 `int()` / `float()`
- 写回同一文件前，确认没有还在读取它的句柄
