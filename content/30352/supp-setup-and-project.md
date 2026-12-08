---
id: 30352/supp-setup-and-project
course_id: "30352"
slug: supp-setup-and-project
chapter: 附录 B 环境、项目与代码示例
order: 18
archetype: stem
quality: handcrafted
title: 补充 · 安装、AI 使用准则与汽车租赁项目
subtitle: Installing on macOS and Linux, How to Use AI, and the Car Rental Project
tldr: 涵盖 macOS/Linux 安装与排错、AI 红线、二进制背景及汽车租赁项目全规范。
prerequisites:
  - 文本文件读写、追加模式与 CSV 行解析（Chapter 7）
  - datetime 格式解析、时间差与 math.ceil 向上取整（Chapter 8）
outcomes:
  - 在 macOS 与 Linux 完成 Python 3.13.x 与 IDLE-Mod 安装，用终端命令排查 _tkinter 与签名拦截故障
  - 区分 HowToUseAI 的学习建议与 CodeGrade 自动查验“仅限课内结构”的硬性红线
  - 了解 Extra reading 中 ASCII/UTF-8、整数/浮点二进制近似与 id() 的底层常识（明确非考范围）
  - 准确掌握汽车租赁项目四文件（vehicles/customers/rentedVehicles/transactions）的字段契约与读写流向
  - 实现“每开始 24 小时计 1 天”的租金算法、五项菜单校验，并用 2819.00 起始基准完成回归验证
exam_points:
  - tier: must
    title: 汽车租赁四文件字段顺序与读写职责分工
    detail: vehicles.txt 只读（末列属性个数可变，至少 1 个）；customers.txt 以唯一出生日期标识且只追加不删；rentedVehicles.txt 在租时追加、还车时删除重写；transactions.txt 还车时追加含 6 个字段的成交记录。
  - tier: must
    title: 向上取整租期计费算法与两位小数输出纪律
    detail: 按“每开始 24 小时计 1 天”向上取整收费，不能使用 timedelta.days 截断丢掉余时；恰好整 24 小时须计 1 天不能误算 2 天。租金必须格式化为两位小数（如 180.00）。
  - tier: must
    title: 五项菜单不崩溃铁律与五类输入校验规则
    detail: 菜单覆盖 1) 列可用车、2) 租车、3) 还车、4) 统计营收、0) 退出，任何异常输入均不得崩溃。须核验车牌存在且未租、DD/MM/YYYY 合法日期、年龄 18–100、姓名首字母大写非数字开头、邮箱含 @ 且 @ 后带点。
  - tier: must
    title: CodeGrade 课内语法限制、IDLE-Mod 指纹与双盲查重
    detail: 提交单文件 project.py 须由 IDLE-Mod 打包 .zip，严禁使用课程未教的高级语法（由 CodeGrade 自动检查）。系统同时通过结构相似度比对与 IDLE-Mod 指纹查重，改变量名无效且分享代码双方同责。
  - tier: warn
    title: 固定 vehicles 6 列、日期格式串倒置及删行留空行陷阱
    detail: 常见失分点包括把 vehicles.txt 写死 6 列、误用 "%Y-%m-%d" 解析 "%d/%m/%Y"、删还车行时留空行、用 "w" 覆盖追加文件，以及只对初始样例跑通却未验证助教自定义数据集。
  - tier: warn
    title: 整 24 小时误判 2 天与只追加交易未删在租记录的状态分裂
    detail: 若用 int(hours // 24) + 1 会让整 24 小时多收 1 天；用 math.ceil(total_seconds / 86400) 则能精确处理整除（同时须拒绝结束早于开始）。还车时若只写 transactions 却忘删 rentedVehicles，会导致该车永久无法再次出租。
practice:
  - id: q1
    prompt: 在 Linux 上运行 `python3.13 -c "import sys, tkinter; print(sys.version)"` 报 `No module named '_tkinter'`。下一步应当采取什么措施，为什么重装 IDLE-Mod 无效？
    hint: 区分外部编辑器 IDLE-Mod 与底层 Python 解释器编译所依赖的系统 Tk 开发库。
    answer: 这表明系统上的 Python 3.13 在编译时未链接 Tk 图形库。正确处置是先安装系统级 Tk 开发包（`tk-dev` 或 `tk-devel`），再重新编译或重装带 Tk 支持的 Python。IDLE-Mod 只是调用本机已有 Python 解释器运行的外壳，它自身并不内置 `_tkinter`，因此重装 IDLE-Mod 无法解决该报错。
  - id: q2
    prompt: 写出汽车租赁项目要求的“邮箱格式最小校验规则”，并用 `lea.moreau@gmail.com`、`lea.moreau.gmail.com`、`lea@localhost` 与 `lea@@gmail.com` 四个测试用例给出判定结果。
    hint: 对照项目说明中的两条最小字符条件：@ 的存在性，以及 @ 之后子串中是否至少包含一个句点。
    answer: |
      规则要求同时满足：**① 字符串包含 `@`；② 在 `@` 之后的部分中至少包含一个 `.`**。判定结果如下：

      - `lea.moreau@gmail.com` → **通过**（含 `@` 且后面的 `gmail.com` 含 `.`）；
      - `lea.moreau.gmail.com` → **不通过**（缺少 `@`）；
      - `lea@localhost` → **不通过**（`@` 后方无 `.`）；
      - `lea@@gmail.com` → **依项目最小规则算通过**（有 `@` 且 `@` 后有 `.`，编码时按此最小规则实现即可，不必额外加严导致误拒测试）。
  - id: q3
    prompt: 某辆车日租金为 `47` 欧元，起租时刻 `08/10/2026 16:40`，归还时刻 `12/10/2026 09:10`。请计算精确租期天数与应付租金，并指出误用“向下取整”会造成多大金额偏差。
    hint: 先算完整 24 小时周期数，再判断剩余小时分钟是否开启了下一个 24 小时周期。
    answer: 从 `08/10 16:40` 到 `12/10 16:40` 才满 4 个整天，实际在 `09:10` 提前归还，总时长为 **3 天 16 小时 30 分**。按照“每开始 24 小时计 1 天”向上取整，3 个整天加上已开启的第 4 个 24 小时等于 **4 天**，应收租金 `4 × 47 = 188.00` 欧元。若误用向下取整算成 3 天（`141.00`），将直接少收 **47.00** 欧元（整整一天租金）。
  - id: q4
    prompt: 在时间边界测试中，`23 小时 59 分`、`恰好 24 小时 0 分` 与 `24 小时 1 分` 按照 `math.ceil(total_seconds / 86400)` 分别算作几天？为什么绝不能直接用 `(end - start).days` 来算租期？
    hint: 思考 timedelta.days 的整数截断属性与 86400 秒整除边界。
    answer: 分别算作 **`1` 天、`1` 天、`2` 天**。`86340 / 86400 ≈ 0.9993` 向上取整为 `1`；`86400 / 86400 = 1.0` 向上取整依然是 `1`（不会多算一天）；`86460 / 86400 ≈ 1.0007` 向上取整跃升为 `2`。若直接取 `(end - start).days`，它会直接丢弃所有不足一天的余下秒数，导致 23 小时 59 分变成 `0` 天而漏收租金。
  - id: q5
    prompt: 还车操作时，若程序只往 `transactions.txt` 追加了交易行却忘记从 `rentedVehicles.txt` 删除对应在租行，或者新客户信息校验未通过前就先写入了 `customers.txt`，分别会引发什么系统性故障？
    hint: 从四个文本文件之间的跨文件状态一致性角度分析“半写入”和“幽灵租约”后果。
    answer: 若只追加交易而不删除 `rentedVehicles.txt` 中的活动租约，该车在系统里依然处于“已租出”状态，不仅永远无法再次被租出，下次还可能重复结算；若校验（如邮箱或姓名规则）失败前就先写入 `customers.txt`，则会残留半残或非法记录污染后续老客户查询与文件解析。因此必须遵循**“先完整解析并全部校验通过 → 再执行跨文件原子化状态更新”**。
  - id: q6
    prompt: 为什么在提交项目时把所有变量名和函数名重命名为 `a1`、`b2` 依然躲不过抄袭判定？原文提供了哪两条相互独立的技术检测机制？
    hint: 回忆 CodeGrade 静态结构比对特性与课程定制编辑器 IDLE-Mod 附带的元数据。
    answer: 两条独立机制共同生效：**① CodeGrade 查重工具比较的是代码语法树与控制流结构**，而非变量名或函数名表层标识符，改名丝毫不降低结构相似度；**② 每次通过 IDLE-Mod 编写并打包的文件都会携带独特的识别指纹**，直接复制他人文件会被即刻识别。此外系统不分谁抄谁，高相似度提交双方一律作废上报。
glossary:
  - en: universal2 installer
    zh: 通用二进制安装包
    note: macOS 官方 pkg 安装包（python-3.13.7-macos11.pkg），同时兼容 Intel 与 Apple Silicon 芯片
  - en: PATH
    zh: 可执行文件搜索路径
    note: 决定终端敲 python3 或 python3.13 时实际调起哪份解释器的系统环境变量
  - en: Gatekeeper / xattr -cr
    zh: macOS 签名拦截 / 属性清理命令
    note: 未签名应用 IDLE-Mod.app 被报 damaged 时，在终端运行 xattr -cr 清除隔离属性
  - en: IDLE-Mod
    zh: 课程定制编辑器
    note: 必须使用它编写、F5 运行并用 Generate Submission 生成含识别指纹的 .zip 提交包
  - en: CodeGrade
    zh: 提交与查重平台
    note: 自动检查文件命名、仅限课内语法结构并执行跨提交结构抄袭比对
  - en: menu-driven loop
    zh: 菜单驱动主循环
    note: 持续展示 0–4 五项菜单并捕获坏输入直至用户选择 0 退出的程序主骨架
  - en: primary identifier (birthdate)
    zh: 客户主键（出生日期）
    note: 项目设定中无重复生日，故 DD/MM/YYYY 出生日期在 customers.txt 中唯一标识客户
  - en: ceil billing (24-hour rule)
    zh: 24 小时向上取整计费
    note: 每开始一个 24 小时周期计为 1 整天，由总秒数除以 86400 向上取整计算
  - en: regression baseline (2819.00)
    zh: 起始回归基准总额
    note: 初始 transactions.txt 8 条记录合计 2819.00 欧元，用于快速校验 Count the money 逻辑
  - en: UTF-8 / ASCII
    zh: 通用字符编码 / 美国标准码
    note: 7 位 ASCII 含 128 字符（'A'=65, 'a'=97），UTF-8 前 128 码位与 ASCII 完全兼容
  - en: IEEE 754 float truncation
    zh: 二进制浮点截断误差
    note: 十进制 0.1 转二进制无限循环（1100...），有限位截断导致 0.1 + 0.2 != 0.3
  - en: plagiarism
    zh: 学术抄袭
    note: 未注明出处使用他人代码或共享提交包；改变量名无法绕过 AST 查重与指纹识别
sources:
  - file: Installing Python 3.13.7 on macOS.pdf & Installing IDLE-Mod on macOS.pdf
    pages: "全文"
    note: macOS 官方 universal2 pkg 安装步骤、tkinter 验证、xattr -cr 放行与四类报错诊断
  - file: Installing IDLE-Mod on Linux.pdf
    pages: "全文"
    note: Linux Python 3.13.x 兼容策略、tk-dev/tk-devel 依赖与 tar.gz 启动指南
  - file: HowToUseAI.pdf
    pages: "p1（单页）"
    note: 五条 AI 使用准则及第五条“只能使用课内教过语法结构”的 CodeGrade 刚性约束
  - file: Extra reading.pdf
    pages: "p1–p17"
    note: 非考背景材料：ASCII/Unicode、整数二进制、0.1+0.2 截断原因、内存字节与 id()（原文声明不考）
  - file: Project instructions Car rental management system.html
    pages: "第 1–8 节"
    note: 汽车租赁四文件字段契约、格式纪律、计费公式、五项菜单、校验表、评分与抄袭机制
  - file: Project work concepts recap.pptx & project_work_concepts.py
    pages: "全文"
    note: 七项前置基础概念清单及“菜单循环 + 文件读写 + strptime 日期解析”待办范例
  - file: vehicles.txt / customers.txt / rentedVehicles.txt / transactions.txt
    pages: "19 / 12 / 6 / 8 行"
    note: 起始测试数据集与 2819.00 欧元交易汇总回归基准
  - file: Tutorial instructors.html
    pages: "整页"
    note: Lappeenranta 与 Lahti 校区每周答疑时段与助教排班参考
---

这一讲补齐课程正文之外的三块关键拼图：**跨平台环境搭建与 AI 红线**、**底层二进制常识背景（不考）**，以及占总评重头戏的**汽车租赁管理系统项目完整工程规范**。

---

## 1. 跨平台环境安装与 AI 使用红线

### 1.1 macOS 与 Linux 安装及三平台对照

正文第 1 讲聚焦 Windows 11，而 macOS 与 Linux 同学需按对应指南安装 Python 3.13 与课程定制编辑器 **IDLE-Mod**（它会严格调用本机安装的课程版 Python，且生成带识别指纹的提交压缩包）：

| 配置项目 | Windows | macOS (`python-3.13.7-macos11.pkg`, 67.8 MB) | Linux |
| :--- | :--- | :--- | :--- |
| 版本要求 | `3.13.7` | 必须 **`3.13.7`**（`universal2` 兼容 Intel/Apple Silicon） | **`3.13.x`** 任意补丁版均可 |
| 启动命令 | `python` | **`python3`** 或 **`python3.13`**（无裸 `python`） | **`python3.13`** |
| 保存 / 运行 | `Ctrl+S` / `F5` | `Cmd+S` / `F5` | `Ctrl+S` / `F5` |
| 核心安装坑 | 漏勾 `Add to PATH` | 未签名应用报 `damaged` 需运行 `xattr -cr` | 缺 `_tkinter` 需先装 `tk-dev`/`tk-devel` 再重编 |

安装 IDLE-Mod 前务必在终端执行校验命令 `python3.13 -c "import sys, tkinter; print(sys.version)"`：若提示 `No module named '_tkinter'`，说明底层解释器缺 Tk 支持，重装 IDLE-Mod 无济于事；若 macOS 提示 `IDLE-Mod is damaged`，在终端运行 `xattr -cr ~/Downloads/IDLE-Mod.app` 清除隔离属性后拖入“应用程序”即可；若找不到解释器（`command not found`），可重开终端刷新 `PATH` 或运行目录中的 `Update Shell Profile.command`。

### 1.2 `HowToUseAI` 五条准则与答疑指南

`HowToUseAI.pdf` 规定 AI 可以充当“概念导师”和“报错解读助手”，但绝不能直接代写作业——否则后半学期将彻底断层；**第五条是 CodeGrade 自动检验的硬性红线：提交代码只能使用本课程已教过的 Python 语法与模块**，即便 AI 生成的列表推导或高级语法能跑通，也会在预检阶段被直接判定违规。

遇到代码卡壳可携带**最小报错片段与行号问题**前往答疑（`Tutorial instructors.html`）：**Lappeenranta** 校区周一至周五全天覆盖 Namondo、Rose、Vladislav、Máté、Kanishka、Nabiha、Artúr 等助教；**Lahti** 校区周二至周五覆盖 Fabiha、Hamidur、Rareș、Cristian、Lilla 等助教时段。

---

## 2. 底层数据表示背景（`Extra reading` · 考试明确不考）

> **非考范围声明**：`Extra reading.pdf` 第 2 页原文写明 *"This material is not asked in EXAM"*（并且**不含负数补码**内容），以下内容仅作理解内存与浮点误差的工程背景。

1. **字符编码**：早期 7 位 ASCII 仅容纳 `2⁷ = 128` 个字符（如 `'A'` = `65` 即 `01000001`，`'a'` = `97` 即 `01100001`，大小写仅差 1 比特）；现代 **UTF-8** 的前 128 个码位与 ASCII 完全兼容，Unicode 共定义 149,186 个字符，Python 中用 `ord()` 与 `chr()` 双向转换。
2. **整数二进制与内存标识**：每个整数可唯一拆解为 2 的幂之和，如 `50 = 32 + 16 + 2 = 2⁵ + 2⁴ + 2¹`，`bin(50)` 返回 `'0b110010'`；变量名只是指向内存中按字节编号对象槽位的引用，`n = 300; m = n` 时 `id(m) == id(n)`，再赋新值 `n = 3223` 时是 `n` 改指新地址。
3. **为什么 `0.1 + 0.2 != 0.3`**：十进制 `0.1` 的二进制是无限循环小数 `0.00011001100...`，有限位（如 23 位尾数截断为 `0.09999990463`）存储后相加即产生 `0.30000000000000004` 微小误差。因此展示金额用 `f"{val:.2f}"` 或 `round()`，判断浮点近似相等用 `abs(a - b) < 1e-9`。

---

## 3. 汽车租赁系统：数据文件契约与状态流转

项目说明书围绕《汽车租赁管理系统》展开，要求仅使用课内七大基础构件（`print`、`input`、`def`、`while`、`for`、文件读写、`datetime`）编写单个文件 **`project.py`**（由 IDLE-Mod 导出提交包）。每次执行功能须**现场重读文件**、改动后**立即写回磁盘**，确保四个纯文本逗号分隔文件之间保持跨文件状态一致：

| 文件名（区分大小写） | 初始行数 | 存储字段（逗号分隔，无多余空格） | 读写权限与更新时机 |
| :--- | :--- | :--- | :--- |
| `vehicles.txt` | **19** | `车牌,车型,日租金(整数),属性1[,属性2,...]` | **严格只读**（注意每辆车属性数至少 1 个但不固定！） |
| `customers.txt` | **12** | `出生日期(DD/MM/YYYY),名,姓,邮箱` | **只增不删**（以唯一出生日期为主键，新客户追加末尾） |
| `rentedVehicles.txt` | **6** | `车牌,客户生日,起租时刻(DD/MM/YYYY HH:MM)` | **动态增删**（租出追加行，还车删除该行后重写全文件） |
| `transactions.txt` | **8** | `车牌,客户生日,起租时刻,归还时刻,租期天数,租金` | **只增不删**（还车时追加，租金恒保留两位小数） |

格式纪律铁律：所有逗号两边不留空格，每行（含最后一行）以 `"\n"` 结束，日期统一用 `"%d/%m/%Y"`、时刻用 `"%d/%m/%Y %H:%M"`。初始 `transactions.txt` 的 8 笔金额（`395, 102, 180, 592, 704, 576, 176, 94`）总额正好等于 **`2819.00`** 欧元，是检验程序正确性的绝佳回归基准。

下面流程图展示菜单四大操作如何读写并同步四个持久化文本文件：

<figure class="diagram">
<svg viewBox="0 0 860 315" width="100%" role="img" aria-label="汽车租赁系统四文件跨状态流转图：展示 List available cars 只读 vehicles 与 rentedVehicles 差集；Rent a car 校验车牌与客户后追加 customers 与 rentedVehicles；Return a car 结算向上取整天数后删除 rentedVehicles 对应行并追加 transactions；Count the money 累加成交总额">
  <defs>
    <marker id="arr-car" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-car-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--warn)"/>
    </marker>
  </defs>
  <rect x="8" y="8" width="844" height="299" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <text x="430" y="34" text-anchor="middle" font-size="13.5" font-weight="700" fill="var(--ink)">汽车租赁系统：四大菜单操作与持久化文件跨状态一致性</text>
  <!-- Left: Menu Actions -->
  <rect x="24" y="54" width="320" height="50" rx="6" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="40" y="75" font-size="11.5" font-weight="700" fill="var(--ink)">1) List available cars（列可用车）</text>
  <text x="40" y="94" font-size="10.5" fill="var(--muted)">取 vehicles 中不在 rentedVehicles 的车牌（变长属性）</text>
  <rect x="24" y="116" width="320" height="52" rx="6" fill="var(--accent-soft)" stroke="var(--accent)"/>
  <text x="40" y="137" font-size="11.5" font-weight="700" fill="var(--accent)">2) Rent a car（租出登记）</text>
  <text x="40" y="156" font-size="10.5" fill="var(--ink)">核车牌/生日(18-100) → 新客追客户表 → 追加在租表</text>
  <rect x="24" y="180" width="320" height="54" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="40" y="201" font-size="11.5" font-weight="700" fill="var(--warn)">3) Return a car（归还与结算）</text>
  <text x="40" y="220" font-size="10.5" fill="var(--ink)">算 ceil 24h 天数 → 删改重写在租表 → 追加成交表</text>
  <rect x="24" y="246" width="320" height="44" rx="6" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="40" y="266" font-size="11.5" font-weight="700" fill="var(--ok)">4) Count the money（营收汇总）</text>
  <text x="40" y="282" font-size="10.5" fill="var(--ink)">累加 transactions 金额列，起始基线 2819.00 euros</text>
  <!-- Right: Four text files -->
  <rect x="496" y="54" width="340" height="50" rx="6" fill="var(--surface)" stroke="var(--line-strong)"/>
  <text x="666" y="75" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">vehicles.txt（19 行 · 严格只读）</text>
  <text x="666" y="94" text-anchor="middle" font-size="10.5" fill="var(--muted)">字段：车牌, 车型, 日租金, 属性1, [属性2...]</text>
  <rect x="496" y="116" width="340" height="50" rx="6" fill="var(--surface)" stroke="var(--accent)"/>
  <text x="666" y="137" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">customers.txt（12 行 · 只追加 "a"）</text>
  <text x="666" y="156" text-anchor="middle" font-size="10.5" fill="var(--muted)">主键：生日 DD/MM/YYYY, 名, 姓, 邮箱</text>
  <rect x="496" y="178" width="340" height="54" rx="6" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="666" y="199" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">rentedVehicles.txt（6 行 · 追加 "a" / 删改 "w"）</text>
  <text x="666" y="218" text-anchor="middle" font-size="10.5" fill="var(--ink)">删行必重写全文件且禁留空行，保证状态唯一</text>
  <rect x="496" y="244" width="340" height="46" rx="6" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="666" y="264" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ok)">transactions.txt（8 行 · 只追加 "a"）</text>
  <text x="666" y="280" text-anchor="middle" font-size="10.5" fill="var(--ink)">6 列：车牌, 生日, 起租, 归还, 天数, 两位小数租金</text>
  <!-- Connecting Arrows -->
  <line x1="344" y1="79" x2="492" y2="79" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arr-car)"/>
  <line x1="344" y1="136" x2="492" y2="140" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arr-car)"/>
  <line x1="344" y1="152" x2="492" y2="195" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arr-car)"/>
  <line x1="344" y1="205" x2="492" y2="210" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arr-car-warn)"/>
  <line x1="344" y1="216" x2="492" y2="262" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arr-car-warn)"/>
  <line x1="344" y1="268" x2="492" y2="272" stroke="var(--accent)" stroke-width="1.4" marker-end="url(#arr-car)"/>
</svg>
<figcaption>汽车租赁系统五项操作中的四个核心业务流与底层四文本文件的只读/追加/重写关系。</figcaption>
</figure>

---

## 4. 计费规则、校验清单、评分与防抄袭机制

### 4.1 计费规则与五项输入校验

**计费公式**：**每开始一个新的 24 小时周期按 1 个整天计费**，租金 = `租期天数 × 日租金`，输出恒保留两位小数（如 `f"{cost:.2f}"`）。例如 `4 天 8 小时 19 分` 记为 `5` 天，`RUX-42` 日租金 `36` 欧得 `180.00` 欧。

| 校验字段 | 强制业务规则 | 不合法时的程序行为 |
| :--- | :--- | :--- |
| 车牌号 | 必须存在 `vehicles.txt` 且当前不在 `rentedVehicles.txt`（租车）/ 在租（还车） | 输出明确提示并返回主菜单 |
| 出生日期 | 合法的 `DD/MM/YYYY` 日历日期 | 告知格式非法并返回主菜单 |
| 客户年龄 | `18 ≤ 年龄 ≤ 100`（须按实际生日跨月日判定满岁） | 告知年龄不符合条件并返回主菜单 |
| 名 / 姓 | 必须**首字母大写且不能以数字开头**（`Xenon12` 合法，`janne`、`11john` 非法） | 告知命名规范并拒绝登记 |
| 电子邮箱 | 最小规则：含 `@` 且 `@` 之后至少包含一个 `.` | 告知邮箱非法并拒绝登记 |

<details class="deep-dive" markdown="1">
<summary>深水推导：ceil 24 小时边界数学验证与跨文件状态一致性设计</summary>

1. **为什么不能用 `timedelta.days`**：`(end - start).days` 只保留完整整天数并丢弃余下秒数（23 小时 59 分会变 `0` 天）。正确做法是按总秒数向上取整：

```python
from datetime import datetime
from math import ceil

start = datetime(2026, 11, 1, 12, 0)
end = datetime(2026, 11, 2, 12, 1)
seconds = (end - start).total_seconds()
days = ceil(seconds / 86400)     # 86460 / 86400 -> ceil 得 2 天；若刚好 86400 秒则精确得 1 天
```

2. **边界与原子化校验顺序**：若出现 `end < start` 应立即拒绝；若遇到 `seconds == 0` 应按需求核实是否按最低 1 天收费（不能盲信 `ceil(0) = 0`）。此外，计算租金、校验邮箱与姓名应当封装为纯逻辑函数，**只有全部业务条件验证通过后，才按序修改文件**——绝不在校验通过前就把半残数据写进 `customers.txt`。

</details>

### 4.2 提交时间、评分等级与抄袭检测

- **提交与重交窗口**：首次提交截止 **2026 年 11 月 16 日（周一）23:59**；助教按功能清单按满分 100 分核对（90+ 获 5 级、80+ 获 4 级、70+ 获 3 级、60+ 获 2 级、50+ 获 1 级、<50 拒收）。拒收及 1–2 级者须在 **2026 年 12 月 4 日（周五）23:59** 前重交（重交上限 3 级）。
- **抄袭硬红线**：CodeGrade 同时使用**代码语法结构比对**（重命名变量/函数毫无用处）与 **IDLE-Mod 嵌入式提交指纹**两重机制查重；系统不分主从，高相似度提交双方一律作废并上报院系处理。

<details class="deep-dive" markdown="1">
<summary>深水推导：项目程序解耦架构与自动化回归自测脚本思路</summary>

助教评分时会替换自己准备的未知数据文件进行压力测试。为了确保结构清晰且易验证，建议把`read_file` / `write_file` / `calculate_days` / `validate_email` 抽成独立小函数，让主循环只保留菜单分发；并单独准备一份临时测试目录跑一次**完整流水线（租出一辆 → 用固定起还时间测 23:59 / 24:00 / 24:01 → 归还 → 验证总额由 `2819.00` 精准增量）**，切勿直接用脏数据污染提交包内的初始测试文件。

</details>

---

## 5. 环境排错与项目算例精讲

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 定位 macOS python3 版本冲突与 IDLE-Mod 签名拦截</div>

1. **版本冲突**：已安装官方 `3.13.7` pkg，终端敲 `python3 --version` 却显示旧版 `3.11.x`。先执行 `python3.13 --version` 验证新装解释器正常，再用 `which python3` 查看是不是 `/opt/homebrew/bin` 抢占了 `PATH` 顺位；日常直接运行 `python3.13` 即可，切勿盲目重装覆盖。若连 `python3.13` 也报 `command not found`，重开终端窗口或双击运行安装目录里的 `Update Shell Profile.command`。
2. **Gatekeeper 误报损坏**：双击 `IDLE-Mod.app` 弹窗提示 `is damaged`。这不是压缩包损坏，在终端运行 `xattr -cr ~/Downloads/IDLE-Mod.app` 清除全部隔离扩展属性后拖入“应用程序”即可放行。牢记三种报错对应三因：`damaged` 归签名、`Interpreter Not Found` 归 Python 版本、`subprocess didn't make connection` 归 `_tkinter` 缺失。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 手工演算 YLE-814 归还全流程与总额基准回归</div>

已知 `rentedVehicles.txt` 存在在租行 `YLE-814,08/12/1965,14/10/2026 12:33`，日租金 `85` 欧元，客户于 `19/10/2026 22:20` 还车。

1. **计算租期**：`14/10 12:33` 至 `19/10 12:33` 为 `5` 个整天，后续 `12:33` 到 `22:20` 为 `9 小时 47 分`；已开启第 6 个 24 小时周期，向上取整得 **`6` 天**。
2. **计算租金与拼装成交行**：`6 × 85 = 510`，格式化两位小数为 `510.00`，向 `transactions.txt` 追加且逗号无空格：

```text
YLE-814,08/12/1965,14/10/2026 12:33,19/10/2026 22:20,6,510.00
```

3. **回归核验总额**：从 `rentedVehicles.txt` 移除该行（绝不留空行），再执行菜单 4 应精确打印 `The total amount of money is 3329.00 euros`（`2819.00 + 510.00`）。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 3 · 浮点误差显现原理与货币显示及容差比较规范</div>

在解释器执行 `print(0.1 + 0.2)` 会输出 `0.30000000000000004`。因为二进制无法有限表示 `1/10` 与 `1/5` 的无限循环尾数，两个截断近似值叠加放大了末位误差。项目处理策略分两层：

- **对外显示租金**：一律用 `f"{cost:.2f}"` 格式化为固定两位小数字符串（如 `180.00`）；
- **内部比较相等**：绝不用 `==` 直接比两个浮点数，而改用 `abs(a - b) < 1e-9` 容差判断。

</div>

### 提交前十步自查清单

1. 环境校验：`python3.13 -c "import sys, tkinter; print(sys.version)"` 返回 `3.13.x`。
2. 载体与语法：单一文件 `project.py` 由 **IDLE-Mod** 编写，且仅使用课内教过的语法结构。
3. 文件命名：`vehicles.txt`、`customers.txt`、`rentedVehicles.txt`、`transactions.txt` 大小写一字不差。
4. 变长解析：`vehicles.txt` 按逗号切分后动态读取第 4 列起的全部属性，绝不写死 6 列。
5. 日期解析：统一 `datetime.strptime(..., "%d/%m/%Y")` 与 `"%d/%m/%Y %H:%M"`。
6. 租期边界：用 `math.ceil((end - start).total_seconds() / 86400)` 实测 `23:59`、`24:00`、`24:01` 三边界。
7. 校验与防崩：菜单输入乱码、空格、回车均不崩溃；新客户五类校验全部先检后写。
8. 写回纪律：新增用 `"a"` 末尾补 `\n`；删除在租记录用 `"w"` 重写且不留空行。
9. 金额与回归：金额输出恒用 `:.2f`；在独立副本目录跑通租还流程核对 `2819.00` 增量基准。
10. 防抄袭底线：独立完成编码并保护好个人项目文件，切勿向他人发送源码或 IDLE-Mod 提交压缩包。
