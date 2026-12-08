---
id: 30352/ch12-slide-decks
course_id: '30352'
slug: ch12-slide-decks
chapter: 第 12 章 命令行、Web 与网络数据
order: 14
archetype: stem
quality: migrated
title: 第 12 讲 · 网络数据、命令行、Web UI 与游戏课件
subtitle: 'Chapter 12 Slides: Internet Data, CLI, Web UI and Games'
tldr: Chapter 12 除了代码示例，还有四份正式课件
prerequisites:
- 已掌握「编程基础」前面章节核心内容
outcomes:
- 能写出带超时与状态检查的 requests 调用，并验证 JSON 结构；
- 能用 sys.argv 写一个接受参数的命令行脚本，并处理参数个数不对的情况；
- 能起一个最小 Flask 服务，说清 route 与函数返回值的对应关系；
- 能描述 game loop 的每一步，并说出 Python 做游戏的三个劣势与一个优势。
exam_points:
- tier: warn
  title: 高频失分点
  detail: argv 下标差一位，把脚本名当成第一个参数； 把 argv 里的字符串直接相加，得到 "3245" 而不是 77； requests 不检查状态码，把错误响应当数据解析； 以为 Python 不能写 Web 服务器（能，Flask 就是）； 把 game loop 写成「一次性执行」，忘了它是 while 循环。
practice:
- id: q1
  prompt: 1. sys.argv 里 argv[0] 是什么？为什么取参数要从 argv[1] 开始？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: argv[0] 是脚本文件名（例如 calc.py），不是用户输入。所以用户给的第一个参数在 argv[1]，判断个数时也要把脚本名算进 len。
- id: q2
  prompt: 2. 为什么必须给 requests 加 timeout？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 没有 timeout 时，服务器不响应或网络中断会让请求一直挂着，程序既不报错也不前进。加了 timeout 才会变成可捕获的异常，交给上层处理。
- id: q3
  prompt: 3. Flask 里 @app.route("/") 这一行的作用是什么？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 把 URL 路径 "/" 绑定到紧跟其后的函数；浏览器请求根路径时，Flask 调用这个函数，把它的返回值作为 HTTP 响应体发回去。
- id: q4
  prompt: 4. 说出 game loop 的四步，并解释为什么要限速。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 读输入 → 更新状态 → 绘制 → 按固定频率等待。不限速时循环会跑到 CPU 上限，游戏速度随机器性能变化；限速（例如每秒 8 帧或 60 帧）才让手感稳定、可复现。
- id: q5
  prompt: 5. Python 做游戏的三个劣势是什么？它的优势又是什么？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 劣势：复杂计算不够快；需要用户装解释器，不能直接给 .exe；生态与工具链不如 C++ 成熟，部分移动设备不支持。优势：语法短、迭代快，非常适合学游戏编程与做原型（PyGame）。
glossary:
- en: web API
  zh: 网络接口
  note: A URL that returns structured data instead of a web page.
- en: timeout
  zh: 超时
  note: Stop waiting after N seconds; without it a stuck request hangs forever.
- en: raise_for_status
  zh: 状态码检查
  note: Turn a 4xx/5xx response into an exception instead of data.
- en: command line
  zh: 命令行
  note: cmd or PowerShell on Windows, terminal on Linux and macOS.
- en: sys.argv
  zh: 命令行参数
  note: argv[0] is the script name; user arguments start at argv[1].
- en: route
  zh: 路由
  note: The decorator that binds a URL path to a Python function.
- en: game loop
  zh: 游戏主循环
  note: A while loop that reads input, updates state and draws, every frame.
- en: frame rate
  zh: 帧率
  note: How many times the loop completes per second.
- en: free-to-play
  zh: 免费游玩
  note: About 85% of game revenue comes from this model.
sources:
- file: 63_Chapter 12 - Part 1 - Data from the Internet.pdf
  pages: Chapter 12（section 17）
  note: 12.1：requests、JSON API、jsonplaceholder
- file: 64_Chapter 12 - Part 2 - Command Line Interface.pdf
  pages: 同上
  note: 12.2：PATH、sys.argv、palindrome 与 calc
- file: 65_Chapter 12 - Part 3 - Web UI.pdf
  pages: 同上
  note: 12.3：server 与 website、Flask hello world
- file: 66_Chapter 12 - Part 4 - Video Games.pdf
  pages: 同上
  note: 12.4–12.7：产业数据、demoscene、game loop、Snake
- file: Chapter 12/Code Examples
  pages: Chapter 12
  note: 与本节配套的 13 个 py/txt 示例，逐行解析见上一节
---

### 12.1 Part 1 · 从互联网取数据

课件开场的一句话是：互联网满是数据，而且这些数据可以用程序访问。课程选用的工具是 requests 库（安装命令 pip install requests），因为在前面的章节里已经学过 JSON，所以可以直接向 Web API 要结构化数据。

示例接口是 https://jsonplaceholder.typicode.com/posts，返回一个帖子列表，每个帖子有 userId、id、title、body 四个字段。

```python
import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/posts", timeout=5)
response.raise_for_status()
posts = response.json()
print(len(posts), posts[0]["title"])
```

> **课件没写但必须补的三件事**：第一，一定要给 timeout，否则网络卡住时程序会一直挂着；第二，要用 raise_for_status()，因为 404 或 500 的响应体照样能解析，不检查就会把错误页当成数据；第三，要验证结构——response.json() 成功只说明它是合法 JSON，不代表里面有 posts 这个键。

### 12.2 Part 2 · 命令行界面（CLI）

课件提醒：前面一直是在 IDLE 或 VSCode 里点运行，其实程序也可以直接从命令行启动。Windows 打开 cmd 或 PowerShell，Linux 与 macOS 叫 terminal。前提是 Python 在 PATH 里——Windows 安装时通常自动配置，能敲出 python 命令就说明没问题。

```
python my_code.py
python my_code.py value1 value2 value3
```

参数通过 sys.argv 拿到：argv[0] 是脚本名 my_code.py，argv[1] 是 value1，依此类推。所以真正属于「用户输入」的部分是 argv[1:]——这一点很容易在取参数时差一位。

```python
import sys

def make_palindrome(s):
    return s + s[::-1]

if len(sys.argv) != 2:
    print("usage: python palindrome.py WORD")
    sys.exit(2)

print(make_palindrome(sys.argv[1]))
```

运行 python palindrome.py hello，输出 helloolleh。第二个例子是计算器：python calc.py 32 + 45 会得到 argv = ["calc.py", "32", "+", "45"]，输出 77。注意 argv 里全是字符串，"32" + "45" 会拼成 "3245"，必须显式转成数字。

### 12.3 Part 3 · Web UI

课件给了一个反直觉的事实：大量应用跑在浏览器里，有些桌面应用其实只是包了个壳的 Web 应用（Slack、较新的 Outlook 都是这样）。一个 Web 应用有两个互不相同的组件：服务器与网站。Python 可以写服务器，但界面要靠 HTML/CSS/JavaScript——那是另一门课的内容。

课堂演示用的是 Flask，最小可运行例子只有五段：

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"
```

要点：@app.route("/") 把 URL 路径绑定到函数；函数返回的字符串就是响应体；返回的是一段 HTML，所以浏览器会把它当段落渲染。把它和 Part 1 接起来，就是「服务器去取数据 → 浏览器显示」的完整链条。

### 12.4 Part 4 · 游戏：数据、结构与取舍

这份课件的数据部分值得单独记，因为它是课程里少见的产业数字：

| 数字 | 含义 |
| --- | --- |
| 约 30 亿 | 全球玩电子游戏的人数 |
| 83% | 游戏销售走数字渠道的比例 |
| 604 亿美元 | 2021 年美国游戏消费 |
| 约 85% | 收入来自免费游戏（free-to-play）的比例 |
| 约 141 亿次 | 2021 年第一季度手游下载量 |
| 467 亿美元 | 2025 年 PC 游戏的累计规模预估 |
| 38% | 18–34 岁人群占全球玩家的比例 |

芬兰部分：游戏业的起点是 demoscene（演示场景文化），参考 demoscene-the-art-of-coding.net；代表作包括 Future Crew 的 Second Reality（1993）、The Vanishing of Ashlar、Ümlaüt Design 的 Escalation；行业集会 Assembly 每年夏冬各办一次；产业数据出处是 neogames.fi 的 TGIOF2020highres.pdf。

### 12.5 game loop：游戏的骨架

课件把游戏结构归结为一个本质上是 while 循环的东西——game loop。它每一帧都要做这些事：

- 读取用户输入（键盘、鼠标、手柄、触屏）；
- 计算游戏状态（位置、速度、血量、分数）；
- 物理模拟（碰撞、重力、惯性）；
- 网络同步（多人游戏）；
- AI 行为（敌人决策）；
- 绘制图形；
- 播放音效与音乐；
- 存档与读档、菜单状态切换。

这个循环不停地跑，每秒几十次；帧率就是它每秒转多少圈。所有「游戏卡」的体验问题，本质上都是这个循环某一圈超时了。

### 12.6 Python 能不能做游戏

课件的答案是可以，但不是最佳选择，并给了四条理由：复杂计算不够快；C++ 之类容易直接生成 .exe，而 Python 需要用户先装解释器；生态上其他语言的游戏工具更多；部分移动设备不支持 Python。

反面的证据也在课件里：Eve Online 据称用 Stackless Python，单服务器承载 900 万玩家——说明语言不是绝对障碍，架构才是。

所以课程的结论是分场景的：学游戏编程，Python 很好（PyGame，pygame.org/wiki/GettingStarted）；做商业发行，通常不会选它。

### 12.7 用 Snake 收尾

课件用贪吃蛇说明最小可玩的游戏需要哪些部分：建一个主循环做逻辑；让循环按固定频率跑（例如每秒一次）；蛇每回合朝当前方向移动一格；按键改变方向；吃到食物长度加一并加分；撞墙或撞到自己就结束。

这六条正好对应 12.5 的循环清单去掉网络与 AI 的版本——也就是说，一个完整的游戏循环，最小形态只有「输入 → 状态 → 判定 → 绘制」四步。

## 例 1 · 把命令行计算器写完整

要求：python calc.py 32 + 45 输出 77；参数个数不对时打印用法并以非零码退出；除数为 0 要报错。

<details class="deep-dive" markdown="1">
<summary>参考答案</summary>

```python
import sys

def main(argv):
    if len(argv) != 4:
        print("usage: python calc.py A OP B")
        return 2
    a, op, b = argv[1], argv[2], argv[3]
    try:
        x, y = float(a), float(b)
    except ValueError:
        print("operands must be numbers")
        return 2
    if op == "+": print(x + y)
    elif op == "-": print(x - y)
    elif op == "*": print(x * y)
    elif op == "/":
        if y == 0:
            print("division by zero")
            return 1
        print(x / y)
    else:
        print("unknown operator", op)
        return 2
    return 0

sys.exit(main(sys.argv))
```

三个要点：len(sys.argv) 是 4 而不是 3（脚本名占一位）；float 转换必须包在 try 里；退出码区分「用法错误」与「运行时错误」。

</details>

## 例 2 · 给 requests 补上三处防御

下面这段能跑，但网络异常或接口改版时会以很难懂的方式崩掉，指出三处问题。

```
posts = requests.get(URL).json()
```

<details class="deep-dive" markdown="1">
<summary>参考答案</summary>

- 没有 timeout：连接挂死时程序无限等待；
- 没有 raise_for_status()：404 页面会被当成 JSON 尝试解析，抛出的是 JSONDecodeError 而不是「接口不存在」；
- 没有校验结构：接口若返回 {"error": "..."}，response.json() 仍然成功，但后面 posts[0] 就 KeyError 或 IndexError。

修法：requests.get(URL, timeout=5) → raise_for_status() → 检查 isinstance(posts, list) and posts。

</details>

## 例 3 · 写出 Snake 的主循环

用伪代码写出贪吃蛇的主循环，标出每一帧做哪四件事。

<details class="deep-dive" markdown="1">
<summary>参考答案</summary>

```
while running:
    handle_input()      # 读方向键，改变 dx, dy
    update_state()      # 蛇头按 dx, dy 前进；判定吃食物 / 撞墙 / 撞自己
    draw()              # 清屏、画蛇、画食物、画分数
    clock.tick(8)       # 固定频率，每秒 8 帧
    if hit_wall or hit_self:
        running = False
```

四步就是「输入 → 状态 → 绘制 → 限速」。限速那一步决定了游戏手感：tick 太大像卡顿，太小则蛇快得没法玩。

</details>

## 方法清单

- requests：timeout → raise_for_status → 校验 JSON 结构，三步缺一不可；
- CLI：先检查 len(sys.argv)，再转换类型，最后处理业务；
- argv 从 1 开始取，字符串要显式转数字；
- Flask：route 绑定路径，函数返回响应体；
- game loop：输入 → 状态 → 绘制 → 限速，四步循环；
- 选语言先看场景：学与原型用 Python，发行看性能与分发。
