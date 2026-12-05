---
id: 86/w12-data-collection-quality
course_id: '86'
slug: w12-data-collection-quality
chapter: 第 12 周 · 数据采集与质量
order: 13
archetype: stem
quality: migrated
title: Week 12 · 数据采集、质量维度与验证
subtitle: Data Collection and Data Quality
tldr: 本讲对应真正的第十二周课程
prerequisites:
- 已掌握「信息处理基础」前面章节核心内容
outcomes:
- 本讲对应真正的第十二周课程。原有全课复习讲保留为复习用途。学完能够按用途选择采集方法、区分五种质量维度、编写验证规则并解释规则的局限。前置知识是数据表示、文件和基本Python。
- 掌握「Week 12 · 数据采集、质量维度与验证」的核心概念与典型解题路径
exam_points:
- tier: must
  title: 本站复习建议，不是官方必考承诺：能区分五维度、解释验证局限、设计业务键和有依据的清洗流程。易错：缺失
  detail: 本站复习建议，不是官方必考承诺：能区分五维度、解释验证局限、设计业务键和有依据的清洗流程。易错：缺失当零、同名即去重、合法即真实、异常即删除。进阶：讨论不同采样频率和缺失机制如何影响结论。
practice:
- id: q1
  prompt: 1. 范围内的28℃为什么仍可能不准确？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 真实温度可能是22℃；规则只检查允许区间，没有与真实值比较。
- id: q2
  prompt: 2. 100条记录中20条温度缺失，完整率是多少？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 在100条均要求温度且每条为一个观测的约定下是80%；缺失值不能计作0℃。
- id: q3
  prompt: 3. 同一城市同一时间两条记录能否直接删除一条？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 不能。先核对是否不同测站、数据版本或单位，业务键应包含相关字段。
- id: q4
  prompt: 4. 将FI改成Finland解决了什么，没解决什么？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 解决已确认映射下的表示一致性；不证明国家字段真实，也不修复缺失与重复。
- id: q5
  prompt: 5. 为什么不以0填充所有缺失天气记录？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 0是有意义的温度，会扭曲均值；先判断缺失原因，标记缺失并说明处理依据。
- id: q6
  prompt: 6. 提出一个通过格式检查但仍错误的日期例子。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 真实采集日是2026-11-27，却写2026-11-26；两者均是合法日期，需要来源证据判准确性。
glossary:
- en: Data collection
  zh: 数据采集
  note: Gather data for a defined purpose.
- en: Accuracy
  zh: 准确性
  note: Does it represent reality?
- en: Completeness
  zh: 完整性
  note: Are required values present?
- en: Consistency
  zh: 一致性
  note: Use compatible units and meanings.
- en: Validity
  zh: 有效性
  note: Check predefined constraints.
- en: Uniqueness
  zh: 唯一性
  note: Define the key before deduplication.
- en: Provenance
  zh: 来源与处理沿革
  note: Record sources and transformations.
sources:
- file: Lecture12.pdf
  pages: 全讲
  note: Week 12 · 数据采集、质量维度与验证
- file: weather_collection.ipynb
  pages: 全讲
  note: Week 12 · 数据采集、质量维度与验证
---

## 一、先定义问题，再选择数据

数据采集把观察、事件和交互转成可存储处理的数据。先写出分析问题、目标人群、观测单位、字段、单位、时间范围和采集频率，再选择来源。课堂温度每小时一次可以观察日变化，却可能漏掉短暂峰值；更高频率也增加存储和噪声处理成本。

### 来源与方法

- 人工问卷和访谈适合意见与经验，但受提问方式、未回应和抽样偏差影响。
- 传感器可连续自动测量，但需要校准，测量误差不能靠增加小数位消除。
- 相机、音频、视频产生非结构化数据，须考虑数字表示及存储。
- 应用日志记录交互，但日志中没有记录不一定等于行为没有发生。
- 已有文件、数据库和API便于复用，应核对来源、更新频率、单位及使用条件。

结构化表格有预先规定的字段；JSON/XML是半结构化表示；自由文本、图像和声音通常不是预定义表格。JSON语法合法不代表业务字段完整。

### 六步流程

1. 确定目的与需要的信息。
2. 选择来源。
3. 确定方法、字段和频率。
4. 采集并保留原始响应与采集时间。
5. 检查质量，隔离异常并记录依据。
6. 按明确格式保存，保留处理日志。

## 二、五个质量维度不能互相替代

| 维度 | 判断问题 | 局限 |
| --- | --- | --- |
| Accuracy 准确性 | 是否符合真实情况？ | 通常需要可信参照；范围校验无法证明真实。 |
| Completeness 完整性 | 必需的信息是否齐全？ | 空值不等于零；完整取决于任务要求。 |
| Consistency 一致性 | 单位、格式和含义是否兼容？ | 统一格式不会自动修正错误测量。 |
| Validity 有效性 | 是否符合事先定义的类型、范围和格式？ | 符合规则的年龄仍可能是填错的年龄。 |
| Uniqueness 唯一性 | 按业务键是否出现不应重复的记录？ | 同名不是同一人；重复时间点也可能来自不同传感器。 |

### 有效性不蕴含准确性

设规则允许温度在−50至50℃之间，真实温度22℃，记录28℃。记录通过范围规则却不准确。这是一个反例，因此不能从“通过验证”推出“数据真实”。反过来，真实异常值可能越出过窄规则，应调查规则或观测，而非无条件删除。

### 量化指标必须给分母

若任务要求每条记录都有温度，100条中80条非空，则该字段完整率为80/100=80%。如果20条重复记录也在分母中，该数字不能代表独立观测的覆盖。完整率、有效率应分别计算并说明记录单位；它们不是统一的质量分数。

### 原Notebook逐格阅读：能画图不等于研究正确

本机weather_collection.ipynb的Cell 0导入requests、pandas、matplotlib并设坐标与日期；Cell 1请求历史天气API；Cell 2将各小时字段组为DataFrame并设时间索引；Cell 3画温度折线、降水柱状和湿度柱状图。这里按Notebook的零起始单元格编号。

1. **地理对象：**注释写Lahti，但longitude设为−25.6503（西经）。不能依据图标题判断采集地点正确；应先用可靠地理来源核对城市坐标，并将确认后的参数与返回位置一并记录。本讲未擅自改动原Notebook。
2. **日期范围：**end_date取昨天，start_date再减10天。若两端日期均包含，就是11个日历日，不是注释中的10天。实际小时数还应结合时区与接口返回时间核对，不能固定断言总是11×24。
3. **请求异常：**原代码没有timeout、raise_for_status或响应结构验证。改进时先设置超时、检查状态，再检查hourly字段、等长数组、单位与空值；HTTP成功不等于数据满足研究要求。
4. **数据语义：**官方说明该历史接口提供再分析数据；不能将它直接称为本站实测温度。报告注明数据集、请求参数和采集时间。来源见[Open-Meteo官方历史天气文档](https://open-meteo.com/en/docs/historical-weather-api)。
5. **图形种类：**原例共三张图，但只有折线和柱状两类；若用于项目，不能仅凭图数宣布满足三种不同可视化。可根据问题补分布直方图或分组箱线图，并说明每张图回答什么。

上面是源码阅读与文档对照，不是联网成功验收。离线时先用保存的原始响应验证后续流程；真实采集需要另行实际执行并记录结果。

## 三、验证、清洗、转换各做什么

验证检查规则；清洗在调查后处理错误和缺失；转换改变表示以便分析。保留raw数据，另存clean数据；异常记录附原因，不直接覆盖原件。将所有缺失填成0会改变均值；直接去除异常值可能造成选择偏差。转换前先统一单位和时区。

采集个人数据时遵循原课件提出的必要性、告知、适当同意或其他有效依据以及保护要求。本讲不将通用课堂说明解释成具体法律判断。

## 例1：逐项诊断

记录：(S001,19,Finland,3.5)、(S002,20,FI,3.2)、(S003,空,Finland,3.8)、(S004,21,Finland,6.5)，最后一条重复一次；约定GPA为0至5。

1. S003缺年龄：若年龄必填，则完整性不满足；不擅自填0。
2. FI与Finland：先核对映射，再统一国家表示。
3. 6.5违反本题GPA规则：调查量表与原记录，不直接截成5。
4. S004重复：确认业务键和观测粒度后处理。
5. 其余值即使合法，也缺少外部证据证明准确。

## 例2：天气验证器的边界

下面是本站自编离线例，不是Notebook原代码。温度范围仅是教学规则，实际阈值须依应用确定。

```python
import math

def temperature_valid(value):
    if isinstance(value, bool):
        return False
    return isinstance(value, (int, float)) and math.isfinite(value) and -50 <= value <= 50

assert temperature_valid(22.1)
assert not temperature_valid(None)
assert not temperature_valid(float('nan'))
assert not temperature_valid(True)
```

排除bool因为Python中bool是int的子类；排除NaN和无穷值。通过该函数仅表示满足这条规则，不能断言传感器准确。

## 采集检查表

- 目的、观测单位、字段、单位和频率写清。
- 来源及采集时间可追溯，保存原始数据。
- 明确必填、类型、范围和业务键。
- 按维度报告问题，不混淆合法与真实。
- 隔离可疑项，记录修复依据和前后数量。
- 结论说明缺失、偏差和外部核验的限制。
