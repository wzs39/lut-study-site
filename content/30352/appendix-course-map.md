---
id: 30352/appendix-course-map
course_id: '30352'
slug: appendix-course-map
chapter: 附录 A 课程全景
order: 17
archetype: stem
quality: handcrafted
title: 附录 A · 课程全景、评分与视频索引
subtitle: Course Map, Grading and Video Index
tldr: 汇总 30352 课程组织、0.25E+0.25P+0.5X 总分规则、39 个栏目、59 个视频与章节映射。
prerequisites:
  - 已明确自己所在校区（Lahti 或 Lappeenranta）并能访问 LUT Moodle 课程主页
  - 了解课程包含每周练习、汽车租赁项目与三次电子考试三项考核组件
outcomes:
  - 运用总分公式 CourseGrade = 0.25E + 0.25P + 0.5X 与三项独立及格门槛规划学习时间分配
  - 精确区分 Moodle 学习材料区（Slides + Echo360 视频）与练习区（C-Q 小测 + C-T CodeGrade 任务）
  - 依据 11 个基础章节对应表与 59 条 Echo360 流媒体视频索引快速定位任意薄弱主题
  - 遵守 CodeGrade 每题 17 次提交上限与 IDLE-Mod 语法检查规则，高效统筹项目与电子考试备考
exam_points:
  - tier: must
    title: "总分权重 0.25E + 0.25P + 0.5X 与“三门独立及格”前置门槛"
    detail: 课程总评按 `CourseGrade = 0.25·ExerciseGrade + 0.25·ProjectGrade + 0.5·ExamGrade` 四舍五入（`.5` 一律进位），但前提是**练习、项目、考试三项各自必须先达到 1–5 级通过（0 为挂科）**。其中期末考试占 50% 权重，掉 1 级直接损失 0.50 总评。
  - tier: must
    title: "ExerciseGrade 1–5 级总分区间与每周 20 分 / 17 次提交上限"
    detail: "每周练习满分 20 分（另加辅导课出勤每周 5 分、首周 20 分及上台讲题每次 +2 分），累计总分换级线为：`1 级 140–184`、`2 级 185–229`、`3 级 230–274`、`4 级 275–319`、`5 级 ≥ 320`。每道 CodeGrade 编程题严格限制最多提交 **17 次**，不可拿在线评测当调试器。"
  - tier: must
    title: 电子考试（EXAM）共三次机会，全程断网且无 CodeGrade
    detail: 期末考试在学校 EXAM 电子考场独立机考（10 月后开放预约与练习考试），**无外网、无 AI 助教、无 CodeGrade 实时自动判分反馈**。复习重点必须从“试错凑用例”转向“纸面手推边界与自己写 `assert` 自测”。
  - tier: must
    title: 汽车租赁项目（25%）与 IDLE-Mod 打包语法白名单限制
    detail: 项目在第二学段展开（持续约三周，围绕汽车租赁管理系统与 4 个数据文件），提交前须在 **IDLE-Mod** 中使用 `Generate Submission` 打包为 `.zip`。CodeGrade 会强制检测仅使用了课程已授语法与规范结构，平时就用 IDLE-Mod 编写可避免最后大面积重写。
  - tier: warn
    title: 切勿混淆学习材料区 Chapter N 与练习区同名栏目及 Quiz 消耗
    detail: Moodle 编号 `0–38` 共 39 个栏目：section `6–18` 是材料区（含 PDF 课件、示例代码与 Echo360 视频链接），section `22–34` 是练习区（`C-Q` 小测与 `C-T` 编程任务）。**Moodle Quiz 只有点开作答才显题且会消耗作答次数**，切忌无准备盲目点开。
  - tier: warn
    title: 第 12、13 章已于后期开放并完整收录，Echo360 视频为流媒体链接
    detail: 早期课程快照中 section 17–18（Ch 12）与 33–34（Ch 13）曾为空栏目；随着 2026 年底课程包更新，第 12 章与第 13 章全部课件、示例与分析已分别收录至 `ch12-*` 与 `ch13-*` 讲次。同时 59 个 Echo360 视频均为流媒体链接，不会下载进离线文件。
practice:
  - id: q1
    prompt: "已知课程总分公式 `CourseGrade = 0.25E + 0.25P + 0.5X`（`.5` 一律进位）且三项必须均非 0 级。分别计算 `(E=5, P=4, X=2)` 与 `(E=3, P=4, X=5)` 的最终等级，并据此说明为什么“练习满分救不了考试崩盘”。"
    hint: 先校验三个分量是否全 >= 1，再代入加权公式按 .5 向上进位规则取整；注意比较 E 从 5 掉到 3 的损失与 X 提升带来的收益。
    answer: |
      ```python
      def final_grade(e, p, x):
          if e == 0 or p == 0 or x == 0:
              return 0
          raw = 0.25 * e + 0.25 * p + 0.5 * x
          # .5 一律进位（四舍五入进位规则）
          return int(raw + 0.5)

      print("(5,4,2)->", final_grade(5, 4, 2))
      print("(3,4,5)->", final_grade(3, 4, 5))
      print("(5,5,0)->", final_grade(5, 5, 0))
      ```

      `(5, 4, 2)` 算得 `1.25 + 1.0 + 1.0 = 3.25 -> 3 级`；而 `(3, 4, 5)` 算得 `0.75 + 1.0 + 2.5 = 4.25 -> 4 级`；若考试为 `0` 则即使练习项目双满分总评仍直接判 `0`（不通过）。考试权重 `0.5` 意味着考试每滑坡 `1` 级，相当于练习或项目同时各降 `1` 级才抵得上，因此后期复习边际收益最高的一定是考试题型。
  - id: q2
    prompt: 某同学在 `11` 周里每周都拿满 `20` 分练习分（共 `220` 分），没有参加额外辅导课也没有上台讲题。对照总分区间表，他目前的 `ExerciseGrade` 是几级？若想升到下一个等级，最少还差多少分？可以通过哪些具体途径补齐？
    hint: 查找 220 落在 [185, 229] 还是 [230, 274]；每次辅导课出勤加 5 分（第一周 20 分），每次主动上台讲题加 2 分。
    answer: |
      `220` 分恰好落在 **`185–229` 区间，目前为 2 级**。距离 **`230–274` 的 3 级线只差 `10` 分**。

      可行补齐方式包括：① 参加 `2` 次每周辅导课出勤（`2 × 5 = 10` 分，注意每周限一次）；② 在辅导课上主动上台演示讲解 `5` 次练习题（每次 `+2` 分）；③ 若尚有后续周次的编程任务未满，补做对相当于半周 `C-T` 任务分值。这提醒我们尽早统计绝对分值，别在距下一等级只差几分时白白浪费。
  - id: q3
    prompt: 解释 Moodle 上“学习材料区的 Chapter 3”与“练习区的 Chapter 3”内容有何本质区别，并说明第 11 章的课件为何在本站拆到了多个不同讲次中。
    hint: 核对 section 6–16 与 section 22–32 的目录分工；Chapter 11 涵盖了元组、集合、包和 NumPy 等横跨多个主题的独立课件。
    answer: |
      学习材料区的 Chapter 3（`section 8` 附近）存放的是 `if.pdf`、`if_else.pdf`、`match_case.pdf` 等讲义、配套 Echo360 视频链接以及 `Example1..10.py` 示例代码文件夹；而练习区的 Chapter 3（`section 24`）存放的是 `C3-Q1..Q4` 概念小测（Quiz）以及 `C3-T1..T4` CodeGrade 自动评测编程任务。

      本站采用“按知识主题内聚”编排：官方 Chapter 11 中的 `tuples.pdf` 与第 6 章列表容器紧密配合，因此合入第 8 讲；`sets.pdf` 与字典合并进第 12 讲；`packages.pdf` 与 `NumPy` 归入模块/科学计算专题，避免知识割裂。
  - id: q4
    prompt: 为什么在 CodeGrade 每题允许提交 `17` 次的情况下，依然强烈建议平时在本地用 **IDLE-Mod** 跑通多组边界样例并用 `Generate Submission` 打包，而不是写两行就上传 CodeGrade 试错？
    hint: 思考 17 次额度在复杂项目或边界报错时的消耗速度，以及期末 EXAM 考场环境是否有 CodeGrade。
    answer: |
      两个核心原因：① **17 次额度禁不起高频盲试**：如果遇到语法限制报错、边界输入异常或输出格式多了一个空格，反复盲改重交会在几分钟内烧光 17 次机会，一旦用尽便无法再修正提分；② **备战电子考试与项目语法锁**：期末 EXAM 考场没有任何 CodeGrade 提示，项目提交也只允许使用课内已授语法（由 `IDLE-Mod` 检查并由 `Generate Submission` 打包 `.zip`）。养成在本地自行构造正例、零值、负数和空输入做断言自测的习惯，才能同时保住练习分与考试实战力。
  - id: q5
    prompt: 距离学期末只剩两周，一位同学目前练习累计已稳拿 `3` 级、汽车租赁项目尚未动工、考试题尚未系统刷过。结合本讲权重与门槛规则，设计最合理的两周精力分配方案。
    hint: 列出“不过门槛即总评 0”的硬约束与三项权重系数（0.25 vs 0.25 vs 0.50），评估哪两项的投入产出比最高。
    answer: |
      第一优先级（第 1–5 天）：**立刻拿下 `ProjectGrade >= 1`（保底门槛，占 25%）**。由于三部分缺一不可，项目交白卷等于直接挂科，应先实现项目核心主链路（读取 `vehicles.txt` / `customers.txt` 等文件、租车与还车、基本写入）确保通过 IDLE-Mod 与 CodeGrade 语法检查拿到保底及格线。

      第二优先级（第 6–14 天）：**全力主攻 `ExamGrade`（占 50% 最大权重）**。练习 `3` 级已稳定，继续冲 `4` 级的边际总分回报仅为 `+0.25`，远不如把考试从 `2` 级拉到 `4` 级直接净赚 `+1.0` 总分划算；最后余力再微调项目细节冲高分。
glossary:
  - en: CourseGrade
    zh: 课程总评等级
    note: 按 0.25·E + 0.25·P + 0.5·X 计算（.5 一律进位），且 E、P、X 三者必须全部通过（>= 1）
  - en: ExerciseGrade (E)
    zh: 练习等级
    note: 占总分 25%，由每周 20 分 CodeGrade 练习、辅导课出勤分与讲题加分累计换算 1–5 级
  - en: ProjectGrade (P)
    zh: 项目等级
    note: 占总分 25%，第二学段为期三周的汽车租赁管理系统实战项目，受 CodeGrade 语法范围检查
  - en: ExamGrade (X)
    zh: 考试等级
    note: 占总分 50%，共有三次电子考试（EXAM）机会，考场无外网、无 AI 助教且无 CodeGrade
  - en: CodeGrade
    zh: 自动判分平台
    note: 以 LTI 集成在 Moodle 练习区，每道编程任务最多提交 17 次，对函数返回值与语法范围严格检查
  - en: IDLE-Mod
    zh: 课程定制 IDE
    note: 基于 Python 3.13.7 的定制开发环境，提供 Generate Submission 一键打包 .zip 并校验禁用语法
  - en: Moodle Section
    zh: Moodle 课程栏目
    note: 编号 0–38 共 39 个栏目，前 19 栏偏信息与学习材料，后 19 栏为练习、IDE、项目与考试入口
  - en: Echo360
    zh: 流媒体教学视频平台
    note: 全课程共配 59 个按主题切分的教学视频链接，需联网在浏览器中流式播放
  - en: C-Q Quiz / C-T Task
    zh: 章节小测与编程任务
    note: C-Q 为 Moodle 内概念测验（点开即消耗尝试次数），C-T 为 CodeGrade 编程实践题
  - en: Electronic Exam (EXAM)
    zh: 电子考试系统
    note: 需提前在 EXAM 预约座位并完成练习考试熟悉环境，全程断网考察独立手写与调试代码能力
sources:
  - file: General / Personnel / Communication / Grading
    pages: "sections 0–3"
    note: 双校区开课模式、教师与助教名单、公告/Discord 沟通渠道与 0.25E+0.25P+0.5X 总分公式
  - file: Tutorials / Learning materials
    pages: "sections 4–5"
    note: 辅导课出勤加分规则（5 分/次，首周 20 分）及“视频+课件”成对学习架构
  - file: Chapter 1–13 (Learning & Exercise Sections)
    pages: "sections 6–18, 22–34"
    note: 59 个 Echo360 视频索引、PDF 讲义分布、C-Q/C-T 题量矩阵及 Ch12–13 开放更新说明
  - file: Exercises / Exercise grade / CodeGrade
    pages: "sections 19–21"
    note: 每周 20 分、每题 17 次提交上限、140/185/230/275/320 等级分数线
  - file: IDLE-Mod / AI tutor / Project work / Exam
    pages: "sections 35–38"
    note: IDLE-Mod 提交打包规范、Chrome 专用 AI 助教限制、汽车租赁项目及三次电子考试规则
---

前十多讲覆盖了 Python 语法、容器与算法基础，拿到高分同样需要熟悉课程的**运行规则与考核结构**。本附录汇总 Moodle `0–38` 共 `39` 个栏目、双校区师资、总分公式 `0.25E + 0.25P + 0.5X`、练习等级线、**59 个 Echo360 视频索引**及项目与考试备考策略。

---

## 1. 双校区课程组织与 Moodle 39 个栏目全景

LUT `CT60A0250` 编程基础课程（英语授课）同时面向 **Lahti** 与 **Lappeenranta** 两个校区开设，由课堂/视频讲解、PDF 讲义、每周练习、课程项目和电子考试五部分组成，所有考核组件均须在本学年内完成。

| 角色分工 | Lahti 校区 | Lappeenranta 校区 |
| :--- | :--- | :--- |
| **负责教师** | Jouni Järvinen | Janne Parkkila（10 月前由 Eero Suomalainen 代课） |
| **CodeGrade 管理** | Lilla Bagossi | — |
| **课程助教团队** | Lilla Bagossi、Fabiha Bushra、Hamidur Khan、Cristian Taietu、Rareș-Cristian Radu | Rose Brennan、Artúr Kiss、Kanishka Ashok Kumar、Vladislav Levinschi、Máté Molnár |

- **通知与提问纪律**：Announcements 公告论坛帖会自动同步发至校园邮箱，必须定期关注；技术排错优先查 **Discord**，切勿在 Moodle 内发私信联系助教。
- **警惕材料区 vs 练习区重名栏目**：Moodle 页面按 `section 0–38` 排列。前段 `section 6–18` 是**学习材料区**（Slides + Echo360 视频 + 代码示例）；后段 `section 22–34` 是**练习区**（`C-Q` 小测 + `C-T` CodeGrade 编程任务）。两区同样叫 `Chapter N`，千万别走错入口；且 **Moodle Quiz 点开作答即计入尝试次数**，务必充分复习后再开启作答。

| Moodle Section | 栏目名称 | 核心内容与状态说明 |
| :--- | :--- | :--- |
| `0 – 4` | General / Personnel / Communication / Grading / Tutorials | 课程说明、双校区师资、Discord、总分公式与辅导课选组 |
| `5` | Learning materials | 架构说明：每个主题由“PDF 讲义 + 配套 Echo360 视频”成对构成 |
| `6 – 16` | Chapter 1 – 11（材料区） | 各章核心讲义、59 个主题视频链接与配套示例源码文件夹 |
| `17 – 18` | Chapter 12 – 13（材料区） | 早期曾为空栏目，现已全部开放并收录于 `ch12-*` 与 `ch13-*` 讲次 |
| `19 – 21` | Exercises / Exercise grade / CodeGrade | 每周 20 分、17 次提交上限、1–5 级分数线与第一周 Tutorial 1 任务 |
| `22 – 34` | Chapter 1 – 13（练习区） | 每章 `C-Q` 概念小测（Ch1: 5题；Ch2–5: 4题；Ch6–8: 3题；Ch9–11: 2题）与 `C-T` 编程任务（3–5题），Ch12–13 已开放 |
| `35 – 38` | IDLE-Mod / AI tutor / Project work / Exam | 定制 IDE 与 `Generate Submission`、Chrome 专用 AI 助教、汽车租赁项目与三次电子考试 |

---

## 2. 评分权重、等级分数线与学习流管道

课程最终成绩由**每周练习（25%）**、**汽车租赁项目（25%）**和**期末电子考试（50%）**三部分组成。必须注意一项极易被忽视的硬门槛：**三部分各自单独评为 `0`（不及格）或 `1–5` 级，只有三项全部拿到 `>= 1` 级才能进入加权总评**，任意一项挂科则课程直接不通过！

<figure class="diagram">
<svg viewBox="0 0 860 320" width="100%" role="img" aria-label="课程评分架构与日常学习流图：上方展示三项独立及格门槛检查与 0.25E + 0.25P + 0.50X 加权计算公式，下方展示从读讲义、看视频、IDLE-Mod 本地自测到 CodeGrade 17 次提交上限与断网 EXAM 考试的完整闭环">
  <defs>
    <marker id="arr-app" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"/>
    </marker>
    <marker id="arr-app-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--warn)"/>
    </marker>
  </defs>
  <rect x="16" y="16" width="828" height="288" rx="12" fill="var(--surface)" stroke="var(--line)" stroke-width="1.5"/>
  <!-- Top half: Grading weights & gates -->
  <text x="430" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">考核门禁与总分公式：三项均须 ≥ 1 级方可汇总</text>
  <rect x="38" y="60" width="170" height="72" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="123" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">ExerciseGrade (25%)</text>
  <text x="123" y="104" text-anchor="middle" font-size="11" fill="var(--muted)">每周20分 + 出勤/讲题</text>
  <text x="123" y="122" text-anchor="middle" font-size="11" font-weight="600" fill="var(--accent)">及格线: ≥ 140 分</text>
  <rect x="234" y="60" width="170" height="72" rx="8" fill="var(--surface-alt)" stroke="var(--line-strong)"/>
  <text x="319" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="var(--ink)">ProjectGrade (25%)</text>
  <text x="319" y="104" text-anchor="middle" font-size="11" fill="var(--muted)">三周汽车租赁系统</text>
  <text x="319" y="122" text-anchor="middle" font-size="11" font-weight="600" fill="var(--accent)">CodeGrade 语法范围检查</text>
  <rect x="430" y="60" width="170" height="72" rx="8" fill="var(--warn-soft)" stroke="var(--warn)" stroke-width="1.5"/>
  <text x="515" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="var(--warn)">ExamGrade (50%)</text>
  <text x="515" y="104" text-anchor="middle" font-size="11" fill="var(--ink)">三次 EXAM 机考机会</text>
  <text x="515" y="122" text-anchor="middle" font-size="11" font-weight="700" fill="var(--warn)">最大敏感度：占一半总评</text>
  <rect x="638" y="60" width="184" height="72" rx="8" fill="var(--accent-soft)" stroke="var(--accent)" stroke-width="1.5"/>
  <text x="730" y="84" text-anchor="middle" font-size="12" font-weight="700" fill="var(--accent)">CourseGrade (1–5)</text>
  <text x="730" y="104" text-anchor="middle" font-size="11" fill="var(--ink)">0.25E + 0.25P + 0.50X</text>
  <text x="730" y="122" text-anchor="middle" font-size="10.5" fill="var(--muted)">四舍五入 (.5 一律进位)</text>
  <line x1="600" y1="96" x2="634" y2="96" stroke="var(--accent)" stroke-width="1.8" marker-end="url(#arr-app)"/>
  <!-- Divider -->
  <line x1="38" y1="152" x2="822" y2="152" stroke="var(--line)" stroke-dasharray="4 4"/>
  <!-- Bottom half: Learning & submission workflow -->
  <text x="430" y="176" text-anchor="middle" font-size="13" font-weight="700" fill="var(--ink)">高分工程学习流：本地自测把关，再交 CodeGrade 与 EXAM</text>
  <rect x="38" y="198" width="142" height="68" rx="8" fill="var(--surface-alt)" stroke="var(--line)"/>
  <text x="109" y="224" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ink)">1. 读 PDF + 看视频</text>
  <text x="109" y="246" text-anchor="middle" font-size="10.5" fill="var(--muted)">1.5× 速定位例子跟敲</text>
  <rect x="208" y="198" width="166" height="68" rx="8" fill="var(--ok-soft)" stroke="var(--ok)"/>
  <text x="291" y="224" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--ok)">2. IDLE-Mod 本地测试</text>
  <text x="291" y="246" text-anchor="middle" font-size="10.5" fill="var(--ink)">测边界 + Generate .zip</text>
  <rect x="402" y="198" width="194" height="68" rx="8" fill="var(--warn-soft)" stroke="var(--warn)"/>
  <text x="499" y="224" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--warn)">3. CodeGrade (限 17 次)</text>
  <text x="499" y="246" text-anchor="middle" font-size="10.5" fill="var(--ink)">不拿评测次数当草稿调试</text>
  <rect x="624" y="198" width="198" height="68" rx="8" fill="var(--bad-soft)" stroke="var(--bad)"/>
  <text x="723" y="224" text-anchor="middle" font-size="11.5" font-weight="700" fill="var(--bad)">4. EXAM 电子考场</text>
  <text x="723" y="246" text-anchor="middle" font-size="10.5" fill="var(--ink)">无外网 / 无 AI / 无自动提示</text>
  <line x1="180" y1="232" x2="204" y2="232" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arr-app)"/>
  <line x1="374" y1="232" x2="398" y2="232" stroke="var(--accent)" stroke-width="1.5" marker-end="url(#arr-app)"/>
  <line x1="596" y1="232" x2="620" y2="232" stroke="var(--warn)" stroke-width="1.5" marker-end="url(#arr-app-warn)"/>
</svg>
<figcaption>考试权重占比高达一半且拥有独立及格门槛；CodeGrade 每题 17 次上限迫使平时养成在 IDLE-Mod 本地充分测试的习惯。</figcaption>
</figure>

| 考核组件 | 权重与及格门槛 | 关键细则与分数换算区间 |
| :--- | :--- | :--- |
| **`ExerciseGrade` (E)** | 占 **25%**（必须 ≥ 1 级） | 每周作业 20 分 + 辅导课出勤 5 分/周（首周 20 分）+ 主动讲题 +2 分/次。换级线：`1 级 140–184` \| `2 级 185–229` \| `3 级 230–274` \| `4 级 275–319` \| `5 级 ≥ 320` |
| **`ProjectGrade` (P)** | 占 **25%**（必须 ≥ 1 级） | 第二学段三周时间完成汽车租赁系统，通过 `IDLE-Mod` 打包交由 CodeGrade 核查语法范围（项目本身不自动打分） |
| **`ExamGrade` (X)** | 占 **50%**（必须 ≥ 1 级） | 共 3 次电子考试（EXAM 预约、含练习考），完全断网、禁用外部 AI 助教、无 CodeGrade 反馈 |

<details class="deep-dive" markdown="1">
<summary>深水推导：三门独立门槛与 0.50 考试权重下的总分敏感度分析</summary>

1. **为什么说“练习满分救不了考试滑坡”？** 把公式 `CourseGrade = 0.25·E + 0.25·P + 0.5·X` 对各分量求敏感度可知：哪怕你每周肝满拿到 `E = 5`（相比 `E = 3` 仅多贡献 `0.25 × 2 = +0.50`），只要期末考试考到 `X = 2` 相比 `X = 4` 就直接抹掉 `0.5 × 2 = -1.00`！同理一旦任一组件为 `0`，加权结果也作废，必须三门全过。
2. **模拟权重函数**：记住 `int(0.25*e + 0.25*p + 0.5*x + 0.5)`（在三项均 ≥ 1 时）能直接测出自己还差多少分跃升下一个总评台阶；注意不要把不同计分尺度（如 220 练习绝对分与 1–5 等级分）混在一起代入加权。

</details>

---

## 3. Moodle 章节对照表与 59 个 Echo360 视频索引

下表先把 Moodle Chapter 1–11 全部 PDF 课件精确映射到本站讲次（注意第 6 章拆成类/列表两讲，第 11 章按主题分流至第 8、10、12 讲），随后列出全套 **59 个 Echo360 流媒体视频**直达入口（由于视频为在线流媒体，点击将在浏览器打开播放）。

| Moodle 章 | 本地收录核心 PDF 课件清单 | 本站对应讲次 |
| :--- | :--- | :--- |
| **Chapter 1** | `Arithmetic_operations.pdf`、`Data_types.pdf`、`Input_output.pdf`、`Variables.pdf` | `ch01-env-basics`、`ch02-operators-io` |
| **Chapter 2** | `Ch 2 - Part 1..5`（Comments / Strings / More / Modify Printing / Converting）、`F-strings.pdf`、`Extra reading.pdf`、`HowToUseAI.pdf` | `ch02-operators-io`、`ch03-strings-comments` |
| **Chapter 3** | `Bool.pdf`、`Boolean_operators.pdf`、`if.pdf`、`if_else.pdf`、`match_case.pdf` | `ch04-conditionals` |
| **Chapter 4** | `Chapter 4 - Part 1..5`（Loop Theory / For / While / Controlling Loops / Nested For） | `ch05-loops` |
| **Chapter 5** | `What_is_ a_funtion.pdf`、`Build_in_functions.pdf`、`Self_defined_functions.pdf`、`Parameters.pdf`、`Mutable_vs _immutable .pdf`、`New_type_None.pdf`、`The_structure_of_program.pdf`、`Example_writing_a_function.pdf` | `ch06-functions` |
| **Chapter 6** | `Chapter 6 Part 1..3`（Classes）、`Part 4..6`（List / Builtins / Matrix）、`String_methods.pdf` | `ch07-classes`、`ch08-lists-tuples` |
| **Chapter 7** | `Files.pdf`、`Reading_from_file.pdf`、`Writing_to_file.pdf`、`Appending_.pdf`、`CSV.pdf` | `ch09-files-csv` |
| **Chapter 8** | `Chapter 8 - Part 1..6`（Modules / Math / Random / Dates / Formating datetime / Time） | `ch10-modules` |
| **Chapter 9** | `Errors.pdf`、`Run-time_errors.pdf`、`Handling_exceptions.pdf` | `ch11-errors` |
| **Chapter 10** | `Chapter 10 - Part 1..5`（About data / Dictionaries / CSV / JSON / Own modules） | `ch12-dicts-sets-json`、`ch10-modules` |
| **Chapter 11** | `tuples.pdf`、`sets.pdf`、`type_conversions.pdf`、`packages.pdf`、`installing_numpy.pdf`、`using_numpy.pdf` | `ch08`（元组）、`ch12`（集合）、`ch11-tuples-sets-packages-numpy` |

| 章 | 主题名称（Moodle 原始索引） | Echo360 视频链接 |
| :--- | :--- | :--- |
| Ch 1 | CHAPTER 1: Getting started with programming Data types | <a href="https://echo360.org.uk/media/6340dd94-983a-41c3-9585-b3f940b927a4/public">video 1</a> |
| Ch 1 | Basic math on ints and floats | <a href="https://echo360.org.uk/media/6554e7be-9576-4216-a8a5-a2284e30b981/public">video 2</a> |
| Ch 1 | Variables | <a href="https://echo360.org.uk/media/a146eee7-beb5-4e57-a418-88b9b283c5ae/public">video 3</a> |
| Ch 1 | Inputting and outputting. Type conversions | <a href="https://echo360.org.uk/media/43a93c25-0e21-4a91-b75c-b4c42757aedc/public">video 4</a> |
| Ch 2 | CHAPTER 2: Strings and Printing Commenting code | <a href="https://echo360.org.uk/media/87308e24-b9d9-4c66-80f5-f2f3912e31d0/public">video 1</a> |
| Ch 2 | Strings | <a href="https://echo360.org.uk/media/9cfd8f9c-d89f-408c-802b-29ed0490428f/public">video 2</a> |
| Ch 2 | More on strings | <a href="https://echo360.org.uk/media/34ecef0b-c15a-46d1-a762-6cf7cf93b194/public">video 3</a> |
| Ch 2 | Modify printing | <a href="https://echo360.org.uk/media/2090a733-0626-4d77-a201-ced15702c4ee/public">video 4</a> |
| Ch 2 | Converting numbers | <a href="https://echo360.org.uk/media/7fe8b8e2-e1c0-4447-b41c-5eeaa148c543/public">video 5</a> |
| Ch 2 | Chapter 2 Supplemental Video | <a href="https://echo360.org.uk/media/4a0243b2-6bca-4310-8cae-76ed5f3bc471/public">video 6</a> |
| Ch 3 | Conditional statements and Boolean logic New data type: bool | <a href="https://echo360.org.uk/media/a3c066ac-dcad-4d2e-a9e9-22b85fc5851d/public">video 1</a> |
| Ch 3 | Boolean operators | <a href="https://echo360.org.uk/media/f378eb90-c264-462c-b970-494a7b4df8a3/public">video 2</a> |
| Ch 3 | Conditional if / if-else (Part 3) | <a href="https://echo360.org.uk/media/3e26864e-dab7-4de4-bad3-ef7ec0d793ab/public">video 3</a> |
| Ch 3 | Multi-branch elif (Part 4) | <a href="https://echo360.org.uk/media/c0e691de-db76-46ca-b0f0-448b4e1071a1/public">video 4</a> |
| Ch 3 | match-case Patterns (Part 5) | <a href="https://echo360.org.uk/media/af54a095-b8d3-4405-baee-72a5a3be9038/public">video 5</a> |
| Ch 4 | Mastering loops in programming Theory on loops | <a href="https://echo360.org.uk/media/a30c9467-40d8-493f-a6b9-2c568b849fa2/public">video 1</a> |
| Ch 4 | For loop | <a href="https://echo360.org.uk/media/84641e9a-2007-4f3f-bb03-e579b1755164/public">video 2</a> |
| Ch 4 | While loop | <a href="https://echo360.org.uk/media/6cae9483-8a9f-4143-a85d-a4f9974f9367/public">video 3</a> |
| Ch 4 | Controlling loops | <a href="https://echo360.org.uk/media/d4271b15-9996-4ee5-b600-9aef6983970d/public">video 4</a> |
| Ch 4 | Nested loops | <a href="https://echo360.org.uk/media/1b5e74f0-68b3-48db-ade2-ae70077569dc/public">video 5</a> |
| Ch 5 | Everything about functions What is a function? | <a href="https://echo360.org.uk/media/14b45d92-4d43-4e50-b9b2-47dd226a4401/public">video 1</a> |
| Ch 5 | Build-in functions | <a href="https://echo360.org.uk/media/3bde7e6e-f9f0-4d25-b867-78e3e3c07da8/public">video 2</a> |
| Ch 5 | Self-defined functions | <a href="https://echo360.org.uk/media/ac273f7c-ffb6-4b3f-acc3-7f8800a062c3/public">video 3</a> |
| Ch 5 | Example: Writing a function | <a href="https://echo360.org.uk/media/fe033323-0809-415b-82d7-68b9bc4fcc93/public">video 4</a> |
| Ch 5 | Parameters | <a href="https://echo360.org.uk/media/5eb005e8-2d3f-418d-bd6d-7cff90456ff5/public">video 5</a> |
| Ch 5 | Mutable vs immutable types | <a href="https://echo360.org.uk/media/85e991b3-3317-42f5-a8f5-a97596929c0a/public">video 6</a> |
| Ch 5 | The structure of a program | <a href="https://echo360.org.uk/media/3b4f26d8-a714-4c8f-9c30-83eb15391e86/public">video 7</a> |
| Ch 5 | New type: None | <a href="https://echo360.org.uk/media/0e9e3e42-c6f5-4b2c-b105-7b16571e2b58/public">video 8</a> |
| Ch 6 | Class, List & Matrix Introduction to Object-Oriented Programming | <a href="https://echo360.org.uk/media/12d35593-1b9f-4ab4-92a0-5d1be6527172/public">video 1</a> |
| Ch 6 | More on Classes | <a href="https://echo360.org.uk/media/d23ce27c-aec1-4f40-bfff-22831233edcd/public">video 2</a> |
| Ch 6 | Code example on Classes | <a href="https://echo360.org.uk/media/8d00a978-5b25-4281-a94f-2c72fff491ec/public">video 3</a> |
| Ch 6 | Lists | <a href="https://echo360.org.uk/media/6098f4e4-2582-4f19-a2b0-00a2dae96f7f/public">video 4</a> |
| Ch 6 | List Build-in Methods & Functions | <a href="https://echo360.org.uk/media/081bdbda-a93d-44bb-8cba-3905ccb4fb3e/public">video 5</a> |
| Ch 6 | Matrix | <a href="https://echo360.org.uk/media/44e1cb79-637c-4997-8458-f0d23b3cd621/public">video 6</a> |
| Ch 7 | Dealing with text files Files in general | <a href="https://echo360.org.uk/media/14b590a7-3f84-4679-b605-fc31c41f23ba/public">video 1</a> |
| Ch 7 | Reading from a file | <a href="https://echo360.org.uk/media/36e5097f-d0f6-4f2f-8463-7a83b727019d/public">video 2</a> |
| Ch 7 | Writing to a file | <a href="https://echo360.org.uk/media/533ac48b-527b-4377-bb9d-a8e4ffd5bdd4/public">video 3</a> |
| Ch 7 | Appending to a file | <a href="https://echo360.org.uk/media/0b008ea3-a375-458b-b7d4-0a33c0cfe018/public">video 4</a> |
| Ch 7 | CSV files | <a href="https://echo360.org.uk/media/aefaa52f-d71e-49ef-a3a1-87cf42f59cc2/public">video 5</a> |
| Ch 8 | Python modules Modules introduction | <a href="https://echo360.org.uk/media/33e4f9dc-3b38-43a2-aebf-df1c0cf74c6d/public">video 1</a> |
| Ch 8 | Module: math | <a href="https://echo360.org.uk/media/20ea20f1-eac4-4bf8-aff6-4dad93d3167c/public">video 2</a> |
| Ch 8 | Module: random | <a href="https://echo360.org.uk/media/86ad8646-9191-46e4-9fe1-716828a073c9/public">video 3</a> |
| Ch 8 | Module: datetime | <a href="https://echo360.org.uk/media/2e5c9f61-c490-442e-b435-84257ddaffe1/public">video 4</a> |
| Ch 8 | Formating dates | <a href="https://echo360.org.uk/media/03fa9d21-b0cf-4c2b-a97a-84800c30defa/public">video 5</a> |
| Ch 8 | Module: time | <a href="https://echo360.org.uk/media/a6bb3060-ff08-4b8a-8741-be94fa2e502e/public">video 6</a> |
| Ch 9 | Handling errors and exceptions Errors | <a href="https://echo360.org.uk/media/3d1794d8-becf-43a0-8cec-e574a43eb66f/public">video 1</a> |
| Ch 9 | Runtime-errors | <a href="https://echo360.org.uk/media/07ae05b8-57aa-431d-a7d2-2fb24e167f16/public">video 2</a> |
| Ch 9 | Exception handling | <a href="https://echo360.org.uk/media/09c5efd8-3ec7-43cf-b761-f9277b1209d1/public">video 3</a> |
| Ch 10 | Data, Dictionaries, CSV, JSON & Own Modules About Data | <a href="https://echo360.org.uk/media/5726e4e2-ecc5-4f55-8656-579892b329be/public">video 1</a> |
| Ch 10 | Dictionaries | <a href="https://echo360.org.uk/media/321fa1d4-0ff5-4a92-8446-305c8b1fafb2/public">video 2</a> |
| Ch 10 | CSV | <a href="https://echo360.org.uk/media/c85b2a7d-99db-42bd-9063-f9f96efb91ea/public">video 3</a> |
| Ch 10 | JSON | <a href="https://echo360.org.uk/media/e9e8ed83-c920-461b-9ec2-d56f4a49539d/public">video 4</a> |
| Ch 10 | Own Modules | <a href="https://echo360.org.uk/media/5833163e-30d9-4f7a-bcdb-ebb8acf471c2/public">video 5</a> |
| Ch 11 | Tuples | <a href="https://echo360.org.uk/media/8b354f76-32d3-4f76-b33d-3722ac3ce362/public">video 1</a> |
| Ch 11 | Sets | <a href="https://echo360.org.uk/media/4a70c410-5e64-401d-9ac0-ab9586de2579/public">video 2</a> |
| Ch 11 | Type conversions | <a href="https://echo360.org.uk/media/3693a831-efb8-45ca-af98-e9921683cc5a/public">video 3</a> |
| Ch 11 | Packages | <a href="https://echo360.org.uk/media/7f43a38e-87f7-4f28-89bc-ca9cb2ffca5b/public">video 4</a> |
| Ch 11 | Installing NumPy | <a href="https://echo360.org.uk/media/a39ab6a6-6b45-42b9-8b38-2195b8a3b4b5/public">video 5</a> |
| Ch 11 | Using NumPy | <a href="https://echo360.org.uk/media/2109397a-8098-49bf-bb95-cda5b8bce82e/public">video 6</a> |

---

## 4. 项目、IDLE-Mod、CodeGrade 与备考策略实战

<details class="deep-dive" markdown="1">
<summary>深水推导：如何在 CodeGrade 17 次提交上限与语法白名单约束下建立高效自测闭环？</summary>

1. **为什么不要把 CodeGrade 当在线草稿本？** CodeGrade 限制每道 `C-T` 任务最多提交 17 次。如果在本地没有自测就上传，遇到函数只写 `print` 忘了 `return`、输出末尾多了空格、或者漏掉空文件/负数分支，五六次修改很快消耗掉大半额度。
2. **本地五步压测工作流**：① 先在 **IDLE-Mod** 中敲好实现（避开课外禁用语法）；② 编写至少 4 个本地 `assert` 断言覆盖常规值、空输入、零值和边界值；③ 对涉及文件读写的功能用临时测试数据核验；④ 确认通过后点击 `Generate Submission` 生成 `.zip`；⑤ 最后提交到 CodeGrade 并一次性查看完整反馈。此外注意 Moodle 上 **AI tutor 仅在 Chrome 浏览器可用**且不可用来代写提交作业。

</details>

<div class="worked-example" markdown="1">
<div class="example-label">例题 1 · 计算课程总评敏感度与练习分数段冲级缺口</div>

**问题**：已知 `CourseGrade = 0.25·E + 0.25·P + 0.5·X`（`.5` 一律进位且三者均须 ≥ 1），以及 `ExerciseGrade` 等级线（`140 / 185 / 230 / 275 / 320`）。① 若某学生 11 周每周拿满 20 分（累计 220 分），目前几级、距下一级差几分？② 比较 `(E=4, P=3, X=5)` 与 `(E=4, P=3, X=3)` 的最终等级差异。

```python
def exercise_grade_band(points):
    if points >= 320:
        return 5
    elif points >= 275:
        return 4
    elif points >= 230:
        return 3
    elif points >= 185:
        return 2
    elif points >= 140:
        return 1
    return 0

def course_grade(e, p, x):
    if e == 0 or p == 0 or x == 0:
        return 0
    return int(0.25 * e + 0.25 * p + 0.5 * x + 0.5)

print("220 pts -> grade:", exercise_grade_band(220), "| need for 3:", 230 - 220)
print("(4,3,5) ->", course_grade(4, 3, 5), "| (4,3,3) ->", course_grade(4, 3, 3))
```

**追踪与解析**：`220` 分处于 `185–229` 属于 **2 级**，距 **3 级**（`230`）只差 **`10` 分**（等价于参加 2 次辅导课出勤或主动上台讲 5 次题）。而在总评方面，`(4, 3, 5)` 算得 `4.25 -> 4 级`，考试掉到 `3` 则变为 `3.25 -> 3 级`，直观印证考试 `0.50` 权重的绝对主导地位。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例题 2 · 倒计时两周考前冲刺与时间分配方案</div>

**问题**：距离期末只剩最后两周，目前练习累计已锁定 `3` 级，但汽车租赁项目尚未动工、考试练习卷也还没做。根据三项门槛与权重，应如何合理拆分最后 `14` 天？

1. **优先守住项目合格门禁（占 25%，第 1–5 天）**：切忌直接放弃项目——一旦 `ProjectGrade = 0`，考试 `5` 级总评也为 `0`。先跑通汽车租赁系统（车辆、客户、租还记录与交易流水四文件）的最小主链并在 IDLE-Mod 打包过检，确保稳过及格线。
2. **重仓攻坚 EXAM 电子考试（占 50%，第 6–14 天）**：练习停在 `3` 级已够安全，冲分边际收益远不如复习考试（函数追踪、列表别名、CSV/JSON、异常处理与递归复杂度）。预约 EXAM 练习考熟悉无外网环境并每天独立手写自测。

</div>

### 学期推进与考前自检清单

1. **分清栏目类型**：材料区（`section 6–18`）读 PDF 与看视频；练习区（`section 22–34`）做题，点开 Quiz 前务必先备好笔记。
2. **坚持三步学习法**：先看讲义明确契约 → 1.5 倍速看 Echo360 视频补演示 → 打开 IDLE-Mod 自己改输入重敲跑通。
3. **追踪绝对练习分**：定期记录每周得分与出勤加分，盯紧 `140 / 185 / 230 / 275 / 320` 五道台阶线。
4. **守住 17 次提交额度**：本地充分 `assert` 测试并由 `Generate Submission` 生成 `.zip` 后再交 CodeGrade。
5. **盯牢三门门槛与 50% 权重**：项目保及格、考试拿高分，绝不偏科留零分短板。
