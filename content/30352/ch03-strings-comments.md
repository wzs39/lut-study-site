---
id: 30352/ch03-strings-comments
course_id: '30352'
slug: ch03-strings-comments
chapter: 第 2 章 字符串与打印
order: 3
archetype: stem
quality: migrated
title: ③ 注释、字符串与输出控制
subtitle: Comments, Strings and Print Control
tldr: 前置：str与赋值，上一讲的格式化
prerequisites:
- 已掌握「编程基础」前面章节核心内容
outcomes:
- 前置：str与赋值，上一讲的格式化。本讲把“看上去像文字”转成可追踪的序列操作：数清真实字符、解释正负索引、手算半开切片、用新串修正旧串、控制print边界。学完应能说明空串、越界与反向切片的不同结果
- 本讲主要对应官方Chapter2的五份课件及该章example1—7，本站讲次号与官方章号不同。
exam_points:
- tier: warn
  title: 字符串里的#不是注释；三引号仍产生字符串
  detail: 字符串里的#不是注释；三引号仍产生字符串。
- tier: warn
  title: 源码字符数量、实际码点数量、屏幕列宽不能混同
  detail: 源码字符数量、实际码点数量、屏幕列宽不能混同。
- tier: warn
  title: 索引越界抛错，切片越界通常截断，step=0仍报错
  detail: 索引越界抛错，切片越界通常截断，step=0仍报错。
- tier: warn
  title: 反向切片必须同时核对起点、终点和负步长
  detail: 反向切片必须同时核对起点、终点和负步长。
- tier: warn
  title: 方法返回值不接收不会改变名字绑定
  detail: 方法返回值不接收不会改变名字绑定。
- tier: warn
  title: sep只作用于参数间，end控制输出末尾
  detail: sep只作用于参数间，end控制输出末尾。
practice:
- id: q1
  prompt: 判断 "level" 与 "Level" 是否回文，分别输出结果。
  hint: 逆序切片与原串比较，先确定是否区分大小写。
  answer: "```python\nfor s in [\"level\", \"Level\"]:\n    print(s == s[::-1])\n```\n\n输出True、False。\"Level\"逆序是\"leveL\"。若题目要求忽略大小写，先t=s.casefold()再比较；若还忽略空格或标点，需要额外明确归一化规则，不能自行改变题目。"
- id: q2
  prompt: 从邮箱 "student.name@lut.fi" 里取出用户名与域名两部分。
  hint: 本题假定恰有一个@且两端非空。
  answer: "```python\nemail = \"student.name@lut.fi\"\nparts = email.split(\"@\")\nif len(parts) != 2 or not parts[0] or not parts[1]:\n    raise ValueError(\"expected one @ and two non-empty parts\")\nprint(parts[0], parts[1])\n```\n\n输出student.name lut.fi。本题只是结构拆分，不是完整邮箱标准验证；a@@b与@lut.fi都会被此契约拒绝。"
- id: q3
  prompt: 把金额 1234567.891 打印成 1,234,567.89 。
  hint: 千分位逗号放在.2f前。
  answer: '```python

    amount = 1234567.891

    print(f"{amount:,.2f}")

    ```


    输出1,234,567.89。得到的是显示字符串；amount仍是原浮点数。财务场景若要求严格十进制，应单独约定数据类型与舍入规则。'
- id: q4
  prompt: 把 "2024-11-20" 改写成 20.11.2024 （只用切片与拼接）。
  hint: 先用固定索引取年、月、日，右端不包含。
  answer: '```python

    d = "2024-11-20"

    print(d[8:10] + "." + d[5:7] + "." + d[:4])

    ```


    输出20.11.2024。索引依赖YYYY-MM-DD固定宽度；本例仅改排，不校验11月是否有指定日期。日期格式改变时应重新解析，不能沿用硬编码切片。'
- id: q5
  prompt: 用一条 print 输出 1-2-3-4-5 ，再用循环外的方式输出 12345 （提示： sep ）。
  hint: sep连接本次print的多个参数，end控制末尾。
  answer: '```python

    print(1, 2, 3, 4, 5, sep="-")

    print(1, 2, 3, 4, 5, sep="")

    ```


    分别输出1-2-3-4-5与12345，各占一行。若把它们拼成一个字符串参数，sep就没有任何间隙可替换。'
- id: q6
  prompt: 补充训练 1 · s="abcd"时 s[1:3]、s[-1]、s[9:]分别是什么？
  hint: 索引取单字符；切片取半开区间。
  answer: '```python

    s = "abcd"

    print(repr(s[1:3]), repr(s[-1]), repr(s[9:]))

    ```


    输出''bc''、''d''、''''。s[9:]是合法空切片，s[9]则抛IndexError；不能把两种边界规则混用。'
- id: q7
  prompt: 补充训练 2 · 为何 s.lower(); print(s) 未改变原字符串？
  hint: 方法返回值是否接住？
  answer: '```python

    s = "Level"

    s.lower()

    print(s)

    s = s.lower()

    print(s)

    ```


    先输出Level，再输出level。字符串不可变；第二次赋值改变名字绑定，不是在原字符串内部改字母。'
- id: q8
  prompt: 补充训练 3 · “A a”是否回文？给出两种明确规则。
  hint: 先定义是否删除空格以及是否折叠大小写。
  answer: '```python

    s = "A a"

    print(s == s[::-1])

    t = s.replace(" ", "").casefold()

    print(t == t[::-1])

    ```


    严格比较为False；按“忽略普通空格及大小写”规则归一化为aa后为True。replace(" ", "")只处理普通空格，不代表去除所有Unicode空白。'
glossary:
- en: escape sequence / representation
  zh: 转义序列 / repr展示真实内容
  note: 转义序列 / repr展示真实内容
- en: index / slice / step
  zh: 单位置 / 半开区间 / 取值方向与步长
  note: 单位置 / 半开区间 / 取值方向与步长
- en: immutable / concatenation
  zh: 不可原地修改 / 拼接构造结果
  note: 不可原地修改 / 拼接构造结果
- en: separator / end
  zh: 多个参数之间 / 整次输出最后
  note: 多个参数之间 / 整次输出最后
- en: normalization
  zh: 按任务定义统一文本格式
  note: 按任务定义统一文本格式
sources:
- file: Ch 2 - Part 1 - Comments.pdf
  pages: 全讲
  note: ③ 注释、字符串与输出控制
- file: Ch 2 - Part 2 - Strings.pdf
  pages: 全讲
  note: ③ 注释、字符串与输出控制
- file: Ch 2 - Part 3 - More on strings.pdf
  pages: 全讲
  note: ③ 注释、字符串与输出控制
- file: Ch 2 - Part 4 - Modify Printing.pdf
  pages: 全讲
  note: ③ 注释、字符串与输出控制
- file: Ch 2 - Part 5 - Converting ints and floats.pdf
  pages: 全讲
  note: ③ 注释、字符串与输出控制
---

## 知识精讲

### 1. 注释、引号与真实字符

#在字符串外启动单行注释，字符串内的#只是字符。注释说明“为什么如此”，不要把错误代码简单注释掉后假定功能已满足。三引号创建多行字符串，并不自动成为通用块注释；出现在模块或函数开头时还可能承担docstring角色。

```python
text = "# not a comment"  # 这一部分才是注释
print(text)
print('Sam says, "Hello!"')
```

引用符用于界定文本，不属于字符串内容；需要把同类引号放进字符串时可转义，或改用另一种外层引号。PDF中的弯引号是排版符号，复制到Python时要改成直引号。

### 2. 转义与长度

普通字符串的\n代表一个换行字符，\t代表一个制表符，\\代表一个反斜杠。len计算实际字符串的Unicode码点数，不是源码里看到的反斜杠数量，也不是终端显示列数；某些组合字符或emoji会由多个码点构成。

```python
text = "A\nB"
print(len(text), repr(text))
print(text)
print("C:\\temp")
```

第一行长度3，repr显示转义形式；接下来A和B分行。路径中的反斜杠要转义，也可在适当场景使用raw字符串；raw字符串也有语法边界，不能以单个反斜杠紧挨结束引号。

### 3. 索引：一个合法位置

正索引从0开始，末项是len(s)-1；负索引从末尾-1向前。空串无任何可索引位置。读取不存在的位置抛IndexError；因此s[-1]之前应知道字符串非空，不能用负索引绕过空串问题。

<figure class="diagram">
<svg aria-label="字符串Python的正索引0到5，负索引负6到负1，切片1到4选择yth" height="184" role="img" style="max-width:100%;height:auto" viewbox="0 0 660 184" width="660" xmlns="http://www.w3.org/2000/svg"><title>Python字符串索引与半开切片</title><g fill="none" stroke="currentColor" stroke-width="2"><rect height="60" width="85" x="80" y="55"></rect><rect height="60" width="85" x="165" y="55"></rect><rect height="60" width="85" x="250" y="55"></rect><rect height="60" width="85" x="335" y="55"></rect><rect height="60" width="85" x="420" y="55"></rect><rect height="60" width="85" x="505" y="55"></rect><path d="M165 152v-15h255v15"></path></g><g fill="currentColor" font-size="20" text-anchor="middle"><text x="122" y="92">P</text><text x="122" y="38">0</text><text x="122" y="130">-6</text><text x="207" y="92">y</text><text x="207" y="38">1</text><text x="207" y="130">-5</text><text x="292" y="92">t</text><text x="292" y="38">2</text><text x="292" y="130">-4</text><text x="377" y="92">h</text><text x="377" y="38">3</text><text x="377" y="130">-3</text><text x="462" y="92">o</text><text x="462" y="38">4</text><text x="462" y="130">-2</text><text x="547" y="92">n</text><text x="547" y="38">5</text><text x="547" y="130">-1</text><text x="292" y="174">s[1:4] = "yth"</text></g></svg>
<figcaption>上排是正索引，下排是负索引。s[1:4]包含1、2、3，停止边界4不包含；s[-1]取n。图中框线只是位置示意，字符串仍是不可变序列。</figcaption>
</figure>

### 4. 切片：区间与方向

s[start:stop:step]从start起按step取值，遇到stop前结束。正步长通常向右，负步长向左；省略的默认起止会随步长方向改变。越界切片会截断而不是抛索引越界；step=0则会抛ValueError。

```python
s = "Python"
print(s[1:4], s[-1], s[::-1])
print(repr(s[-1:-5]), s[-1:-5:-1])
print(repr(s[99:]), repr(s[:0]))
```

依次得到yth n nohtyP；空串和noht；两个空串。s[-1:-5]默认正向，从最后位置无法向右到达更左的停止位置，故为空；加-1步长才逆向取四个字符。s[::-1]的省略停止位置与显式-1不是同一个切片规则。

### 5. 不可变与重建

s[0]="P"不能修改字符串，会抛TypeError。要改一个字符，可用左片段+新字符+右片段构造新串，再赋给名字。lower、replace等方法也返回结果，不会自动修改原对象。

```python
word = "progsamming"
fixed = word[:4] + "r" + word[5:]
print(word, fixed)
```

输出progsamming programming，对应源example5.py。第4位置是s，用r替换；右片段从5开始，避免保留旧字符。不要把“切片返回结果”理解为每次一定创建不同身份的对象，学习重点是不可原地修改和新值的语义。

### 6. 拼接、拆分与查找

+连接字符串不自动加空格，*重复字符串；数字应先转换或交给f-string。split分隔文本，分隔符是否省略影响空段处理："a  b".split()合并空白，而.split(" ")会保留中间空段。find找不到返回-1，不能直接把结果当有效索引；"x" in s更适合只问是否存在。对文本归一化需要先明确大小写和空白规则。

### 7. print的sep与end

sep放在同一次print的相邻参数之间，默认一个空格；end在整次输出最后，默认换行。print("a-b",sep=".")只有一个参数，不会替换里面的连字符。两次print可以用end连接，但要注意最后是否需要换行。

```python
print("janne", "parkkila", sep=".", end="@")
print("lut", "fi", sep=".")
```

完整输出janne.parkkila@lut.fi并换行，对应源example7.py。制表符\t的对齐依赖终端制表位，不能保证所有字符宽度下形成整齐表格；固定列宽可使用格式化。

### 8. round、int与显示小数位

原转换课件区分round与int；更精确地说，round(x)采用最接近舍入，中间值按偶数方向处理（如round(2.5)=2、round(3.5)=4），int则朝零截断。二进制近似还可能影响小数中点，如round(2.675,2)通常为2.67。要求显示两位小数时使用格式.2f，而不是期待round的打印永远补足零。

## 完整例题：修正姓名首字母

题目约定姓名非空，只把首个字符改为大写，其余字符保持不变；这不等于title或capitalize，因为后者还可能改变其余部分。先检查空串，再取s[0].upper()与s[1:]拼接。

```python
def uppercase_first(text):
    if text == "":
        return ""
    return text[0].upper() + text[1:]

print(uppercase_first("aLi"))
assert uppercase_first("") == ""
assert uppercase_first("a") == "A"
```

输出ALi，保留Li的原大小写。Unicode大写映射可能改变字符个数，例如部分字符会变成两个字母；“只处理首个码点”不等于所有语言姓名的完整规范。处理范围必须与题目一致。

### 例题：逆向切片手算

s="Python"，s[-1:-5:-1]先把-1与-5对应到位置5与1，然后取5、4、3、2四项，得到noht；位置1不包含。这比死记“负数表示倒过来”更可靠。

## 方法清单

1. 用repr与len先检查真实内容。
2. 标正索引和负索引，明确是否允许空串。
3. 把切片转换成按步长取位置的序列。
4. 先定义归一化规则，再写回文或匹配逻辑。
5. 以新串构造替代原地修改。
6. 分清单个字符串内部内容与print参数边界。
7. 至少测试空串、单字符、越界、大小写差异。
