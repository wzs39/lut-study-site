---
id: 86/w9-information-retrieval
course_id: '86'
slug: w9-information-retrieval
chapter: 第 4 章 信息存储、文件与检索
order: 9
archetype: stem
quality: migrated
title: Week 9 · 信息检索：布尔检索、倒排索引、TF-IDF 与评价
subtitle: Information Retrieval
tldr: 上一讲说数据存在一个个文件里
prerequisites:
- 已掌握「信息处理基础」前面章节核心内容
outcomes:
- 用「文档集合 → 索引 → 查询 → 匹配排序 → 结果」说明 IR 系统的流程
- 区分信息需求与查询，并说明为什么二者常不一致
- 判断一篇文档对某个查询是否相关，并解释「含关键词 ≠ 相关」
- 区分信息检索与数据检索在目标、数据、匹配方式与结果形式上的差别
- 用 AND / OR / NOT / 短语检索处理给定的文档集合
exam_points:
- tier: must
  title: 必考：倒排索引的构建（含规范化规则）、布尔查询用集合运算求解、TF 与 IDF 的定义与计
  detail: 必考：倒排索引的构建（含规范化规则）、布尔查询用集合运算求解、TF 与 IDF 的定义与计算、precision/recall 的计算与解读。
- tier: warn
  title: 易错 1
  detail: 把 precision 与 recall 的分母弄反。precision 除「取回数」，recall 除「全部相关数」。
- tier: warn
  title: 易错 2
  detail: NOT 直接取「不含该词的文档」。布尔检索中的 NOT 必须与另一个条件搭配，表达为「含 A 且不含 B」，单独 NOT 没有意义。
- tier: warn
  title: 易错 3
  detail: 建倒排表时保留了大写或标点，导致查询匹配不上。规范化（转小写、去标点、去停用词）必须在建表与查询两端一致。
- tier: warn
  title: 易错 4
  detail: 把 TF 当成 TF-IDF。TF 只看本文档次数，不看去重程度；只有乘上 IDF 才是 TF-IDF。
- tier: warn
  title: 进阶
  detail: ① 对数换底不改变词项排序，只比较时注意同底；② IDF 用 log(1 + N/DF) 等变体也很常见，思路一致；③ 倒排列表若按文档 ID 有序，交集可用线性归并，效率更高；④ 现代系统用 BM25、语义向量等替代纯 TF-IDF，但「词频 + 稀有度」的思想未变。
practice:
- id: q1
  prompt: 用一句话说明「信息需求」与「查询」的区别，并各举一个例子。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 信息需求是「你真正想知道的东西」，查询是「你输入给系统的词」。例：需求是「想找用深度学习诊断轴承故障的论文」，查询可能只写 `deep learning bearing fault`，漏掉了 vibration；反之同一个需求换个用户可能写成 `vibration signal fault diagnosis CNN`。
- id: q2
  prompt: 给定 D1–D4（见第五节示例），查询 `machine learning in healthcare`，判断四篇的相关性高低并说明理由。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: D1（machine learning in medical diagnosis）高——两半都覆盖；D4（deep learning for medical image analysis）高——深度学习 + 医疗属于同一意图；D2（Introduction to machine learning）中——只有「机器学习」这一半；D3（History of computer hardware）低——无交集。注意 D1 并没有出现「healthcare」这个词，却仍然高度相关，说明相关性不等于词面重合。
- id: q3
  prompt: 文档 D1 含 `AI improves healthcare`、D2 含 `Machine learning uses data`、D3 含 `AI and machine learning`。写出倒排表，并回答 `AI AND machine`、`AI OR machine`、`learning NOT AI`。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 倒排表：`AI → [D1, D3]`、`improves → [D1]`、`healthcare → [D1]`、`machine → [D2, D3]`、`learning → [D2, D3]`、`uses → [D2]`、`data → [D2]`。`AI AND machine` = `[D1,D3] ∩ [D2,D3]` = D3；`AI OR machine` = D1, D2, D3；`learning NOT AI` = `[D2,D3] − [D1,D3]` = D2。
- id: q4
  prompt: 为什么倒排索引比「逐篇扫描」快？请从「查询给的是什么、索引存的是什么」两端说明。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 查询给的是词，倒排索引存的正是「词 → 文档列表」，两边一对就能直接取列表；正向索引存的是「文档 → 词」，要回答「谁含这个词」必须逐篇比对。前者代价与「查询词数」成正比，后者与「文档总数」成正比——百万级集合下差几个数量级。
- id: q5
  prompt: 某系统取回 40 篇，其中 20 篇相关；集合中共有 50 篇相关文档。求 precision 与 recall，并说明结果含义。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: precision = `20/40 = 50%`；recall = `20/50 = 40%`。含义：取回的结果里一半相关，且只覆盖了四成相关文档。系统偏保守（结果不多），但漏检明显；若要写综述，需要提高 recall。
- id: q6
  prompt: 停用词去除有什么风险？用课件给的例子说明。
  hint: 紧扣题干关键条件，对照本讲定义或表格作答。
  answer: 风险是把有语义作用的词删掉，导致查询失真。课件举的例子是 `To be or not to be`：若去掉 to、be、or、not，几乎什么都不剩，这句名言将无法被检索到。所以停用词表要谨慎，涉及否定（not）、介词结构时必须保留。
glossary:
- en: information retrieval
  zh: 信息检索
  note: Finding relevant information from a large collection based on a user information need.
- en: document
  zh: 文档
  note: An individual unit of information that can be searched and retrieved.
- en: query
  zh: 查询
  note: The expression a user submits to describe the information they want.
- en: information need
  zh: 信息需求
  note: The actual information the user wants; a query only approximates it.
- en: relevance
  zh: 相关性
  note: How well a document satisfies the user information need.
- en: ranking
  zh: 排序
  note: Ordering retrieved documents by estimated relevance.
- en: keyword search
  zh: 关键词检索
  note: Finding documents containing one or more specified terms.
- en: stop words
  zh: 停用词
  note: Common words some systems ignore, e.g. the, a, of, and.
- en: Boolean search
  zh: 布尔检索
  note: Combining terms with AND, OR and NOT.
- en: phrase search
  zh: 短语检索
  note: Looking for an exact word sequence, usually in quotes.
- en: indexing
  zh: 索引
  note: Pre-organizing data so queries can be answered efficiently.
- en: inverted index
  zh: 倒排索引
  note: Maps each term to the list of documents containing it.
- en: posting list
  zh: 倒排列表
  note: The list of document IDs that contain a term.
- en: TF-IDF
  zh: 词频–逆文档频率
  note: TF × IDF; weights terms that are frequent in a document but rare in the collection.
- en: precision
  zh: 精确率
  note: Fraction of retrieved documents that are relevant.
- en: recall
  zh: 召回率
  note: Fraction of all relevant documents that were retrieved.
sources:
- file: Week9- Information Retrieval/Lecture9.pdf
  pages: p2–p5
  note: 四个关键问题、IR 定义与四条特征、四个例子、信息过载的四个表现、十万篇论文的例子、六个应用场景
- file: Week9- Information Retrieval/Lecture9.pdf
  pages: p6–p9
  note: IR 系统五个环节、六个基本术语、文档的定义与六类例子、D1–D4 示例集合、查询的定义与四个例子、好查询的四条要求
- file: Week9- Information Retrieval/Lecture9.pdf
  pages: p10–p11
  note: 信息需求与查询的差别、轴承故障的例子、相关性的定义与四篇文档的判断表、三个要点
- file: Week9- Information Retrieval/Lecture9.pdf
  pages: p12–p13
  note: IR 与数据检索的两组对照（含教学层面的限定说明）
- file: Week9- Information Retrieval/Lecture9.pdf
  pages: p14–p17
  note: 四种检索方法、精确匹配的应用与局限、关键词检索的例子与附加处理、检索词与停用词、To be or not to be 的例子
- file: Week9- Information Retrieval/Lecture9.pdf
  pages: p18–p21
  note: 布尔检索三运算符、AND 的取回表、OR 与 NOT、短语检索与引号、两种查询的对照
- file: Week9- Information Retrieval/Lecture9.pdf
  pages: p22–p25
  note: 百万篇论文的扫描问题、索引的定义与四个步骤、书的索引类比与表格、正向与倒排两种表示
- file: Week9- Information Retrieval/Lecture9.pdf
  pages: p26–p31
  note: 倒排索引的三要素与 machine → [D2,D3,D5,D8]、建索引三步（集合/分词/建表）、分词与规范化、machine AND learning 的交集、三种运算符的集合运算表
- file: Week9- Information Retrieval/Lecture9.pdf
  pages: p32–p33
  note: 为什么需要排序、五个影响排序的因素、deep learning 的三篇文档示例
- file: Week9- Information Retrieval/Lecture9.pdf
  pages: p34–p37
  note: TF 的定义与 machine 出现两次的例子、TF 的局限、IDF 的公式与 computer/transformer 的例子、TF-IDF 的定义与 neural 的例子、TF-IDF 算例表与结论
- file: Week9- Information Retrieval/Lecture9.pdf
  pages: p38–p42
  note: 检索质量的三条要求、precision 的定义与 15/20 例、recall 的定义与 15/100 例、两者分工、权衡表与三种应用的偏向
- file: Week9- Information Retrieval/Lecture9.pdf
  pages: p43–p46
  note: 八条小结、两道课堂练习（布尔检索四篇文档、40 篇取回 20 篇相关的 P/R）
---

## 一、什么是信息检索

### 1.1 定义与四个特征

课件的定义：信息检索是**基于用户的信息需求，从大量数据集合中找出相关信息的过程**（"finding relevant information from a large collection of data based on a user's information needs"）。

定义之后列了四条关键特征：

- 有一个大规模的文档或其他信息资源的集合
- 用户提交一个查询（query）
- 系统搜索可能相关的信息
- 系统返回结果，通常按相关性排序

第四条最容易被低估：**检索不只是「找得到」，还要「排得对」**。一百万个结果等于没有结果，用户只看前几个。

### 1.2 四个例子

课件给了四个日常例子：用 Google 搜网页、在电脑里找文档、按关键词搜邮件、在数字图书馆里找论文。四者的共同结构完全相同：集合 + 查询 + 排序。

## 二、为什么需要信息检索

### 2.1 信息过载

课件把动机归结为「信息过载」：

- 每天产生大量信息
- 信息存在许多不同的格式与位置
- 人工逐份检查效率极低
- 用户需要快速找到相关信息

### 2.2 一个具体的规模问题

课件举例：某大学存了 100 000 篇研究论文，一个学生想找「machine learning for medical image analysis」相关的论文。问题是他不可能读完全部十万篇。

这道题的答案就是本节的全部内容：预先建索引，让查询只碰少数几篇。第 8 节会算这件事的代价差多少。

## 三、用在哪里

搜索引擎

数字图书馆与学术数据库

邮件检索

文件检索

电商商品检索

多媒体检索

课件的关键句：**只要用户需要从某个集合里找相关信息，就有信息检索**。所以它不是搜索引擎的专利，手机通讯录的搜索、代码编辑器的「全局查找」都是同一类问题。

## 四、一个基本的 IR 系统

### 4.1 五个环节

| 环节 | 做什么 |
| --- | --- |
| 文档集合（Document Collection） | 保存起来的文档集合 |
| 索引（Indexing） | 为高效检索而组织信息 |
| 用户查询（User Query） | 描述用户想找什么 |
| 匹配与排序（Match and Ranking） | 找出相关文档并排序 |
| 检索结果（Search Results） | 把相关文档呈现给用户 |

注意「索引」发生在查询**之前**：系统先花时间把文档整理好，之后每次查询都能快。这是典型的「用预处理换查询速度」，也是本节最重要的工程思想。

### 4.2 六个基本术语

| 术语 | 含义 |
| --- | --- |
| 文档 Document | 一个独立的信息资源单位 |
| 集合 Collection | 一组文档 |
| 查询 Query | 用户提交的请求 |
| 词项 Term | 用于检索的词或意义单位 |
| 相关性 Relevance | 文档与用户信息需求的匹配程度 |
| 排序 Ranking | 按估计的相关性给结果排序 |

### 4.3 文档不必是 Word 或 PDF

课件特意澄清：文档是「可以被检索与取回的信息单位」，**不一定是一份 Word 或 PDF 文件**。例子包括网页、PDF 论文、邮件、新闻文章、商品描述、数据库里的一条文本记录。

课件给了四篇示例文档：

| 文档 ID | 内容 |
| --- | --- |
| D1 | Introduction to Artificial Intelligence |
| D2 | Machine Learning and Data Mining |
| D3 | Deep Learning for Image Recognition |
| D4 | Information Retrieval Systems |

这四篇在后面的练习里反复使用，建议记住它们的主题：D1 是 AI 导论，D2 是机器学习与数据挖掘，D3 是深度学习与图像识别，D4 是信息检索系统。

### 4.4 查询

查询是用户提交给检索系统、用来描述所需信息的表达。课件给了四个例子：`artificial intelligence`、`machine learning`、`deep learning applications`、`"information retrieval"`。

一个好查询应当：

- 清楚描述信息需求
- 使用相关关键词
- 避免不必要的词
- 必要时加入更具体的词

### 4.5 信息需求与查询不是一回事

课件把两者分开：**信息需求**是用户真正想获得的信息；**查询**是把该需求传达给系统时用的词。

例子：信息需求是「我想找用深度学习从振动信号诊断轴承故障的论文」，可能的查询是 `deep learning bearing fault diagnosis vibration`。

课件强调：查询**并不总是**信息需求的精确描述；不同用户会用不同查询去找同类信息。这解释了两件事：为什么搜索需要「查询理解/改写」，以及为什么评价检索质量时不能只看「有没有返回结果」。

## 五、相关性

### 5.1 定义

若一篇文档提供了有助于满足用户信息需求的内容，它就是相关的。

### 5.2 课件示例（查询：machine learning in healthcare）

| 文档 | 内容 | 相关性 |
| --- | --- | --- |
| D1 | Applications of machine learning in medical diagnosis | 高 |
| D2 | Introduction to machine learning | 中 |
| D3 | History of computer hardware | 低 |
| D4 | Deep learning for medical image analysis | 高 |

这张表有三个可学的判断：D1 与 D4 都落在「机器学习/深度学习 + 医疗」上，所以高；D2 只覆盖「机器学习」这一半，属中；D3 与查询毫无交集，属低。

### 5.3 三个要点

- 相关性取决于**用户的信息需求**，不是取决于词面
- 文档含查询关键词，**不一定**相关
- 相关性不总是「是/否」的二值判断

第二条最实用：搜索「苹果」时，一篇讲水果苹果的文章与一篇讲苹果公司的文章都含这个词，但只有一个对你有用。这也是第十二节 IDF 存在的理由——常见词区分力弱。

## 六、信息检索与数据检索

### 6.1 两种检索

|  | 信息检索 IR | 数据检索 Data Retrieval |
| --- | --- | --- |
| 主要处理 | 非结构化或半结构化信息 | 结构化数据 + 明确条件 |
| 目标 | 找到相关信息 | 取回满足条件的记录 |
| 例子 | 搜索关于 AI 的论文 | 找出 GPA 高于 3.5 的学生 |
| 结果 | 可能按相关性排序 | 满足条件的记录，通常可精确判定 |

### 6.2 四项对比

| 方面 | 信息检索 | 数据检索 |
| --- | --- | --- |
| 主要目标 | 找到相关信息 | 找到匹配的数据 |
| 典型数据 | 文档、网页 | 结构化记录 |
| 匹配方式 | 常常是近似的 | 常常是精确的 |
| 结果 | 常常排序 | 常常筛选 |

课件补了一句重要的限定：这是教学层面的区分，实践中两个领域会重叠（例如电商搜索既有结构化过滤——价格区间，又有相关性排序）。

## 七、几种基本检索方法

课程列出了四种：精确匹配检索、关键词检索、布尔检索、短语检索。它们提供的控制程度不同。

### 7.1 精确匹配（exact match）

精确匹配检索寻找某个特定的值或字符串。例：搜 `student123@lut.fi`，系统尝试找到完全相同的邮箱地址。

典型应用：找特定文件名、查学号、找某个邮箱、查唯一产品编号。优点是在目标值已知时非常精确、易实现；**缺点是输入与存储值有任何差异就会失败**（大小写、空格、拼写）。

### 7.2 关键词检索（keyword search）

关键词检索找包含一个或多个指定词项的文档。例：查询 `machine learning`，可能返回《Introduction to Machine Learning》《Machine Learning Applications》《Deep Learning and Neural Networks》《Data Mining Techniques》。

特点：简单、广泛使用；不需要用户知道确切的文档名；系统可能附加处理，如词干化（stemming，把 learning/learns/learned 归一）或同义词扩展。

### 7.3 检索词与停用词

检索词（search terms）是用来识别相关文档的词或表达。**停用词**（stop words）是某些系统在索引或检索时忽略的常见词，例如：

```
the, a, an, be, of, and, to, not
```

课件给了处理示例：原查询 `the applications of artificial intelligence in healthcare`，处理后可能变成 `applications artificial intelligence healthcare`。

但课件加了一条限定：停用词去除是可选的；现代系统在常见词影响语义时会保留它们。课件举了一个绝妙的例子：`To be or not to be`——如果把 to、be、or、not 全删掉，这句话就什么都不剩了。

### 7.4 布尔检索

布尔检索用逻辑运算符组合检索词，三个基本运算符是 AND、OR、NOT。

**AND**：取回包含**全部**指定词的文档。例 `machine AND learning`，文档必须同时含 machine 与 learning。课件给了真值表式的例子：

| 文档 | 含 machine? | 含 learning? | 是否取回 |
| --- | --- | --- | --- |
| D1 | 是 | 是 | 是 |
| D2 | 是 | 否 | 否 |
| D3 | 否 | 是 | 否 |
| D4 | 否 | 否 | 否 |

**OR**：取回含**至少一个**指定词的文档。**NOT**：排除含指定词的文档，例 `machine NOT learning` 取回含 machine 但不含 learning 的文档。

课件的记法很好用：**AND 要两者都有；OR 要任一（或两者）；NOT 排除**。

### 7.5 短语检索

短语检索寻找**精确的词序**，通常用引号括起来。例 `"artificial intelligence"` 搜的是这个完整短语，而不是分别含这两个词的所有文档。

| 查询 | 含义 |
| --- | --- |
| `artificial intelligence` | 两个词都要有，位置不限 |
| `"artificial intelligence"` | 必须是这个连续短语 |

短语检索的适用场合：找术语、找确切标题、找人名或引文、减少无关结果。

## 八、为什么高效检索很难

课件把问题量化：某大学有 1 000 000 篇论文，每篇几千词，用户搜 `machine learning`。

朴素做法是：打开第一篇，检查是否含检索词，再下一份，直到全部检查完。

问题在于：**每次查询都要扫描大量数据**。如果一篇论文 5 000 词，100 万篇就是 50 亿词的比对；而用户可能每秒发一次查询。

课件抛出关键一问：**能不能预先组织数据，让检索更快？**——这就是索引。

### 九、索引

### 9.1 定义

索引是建立一个有组织的数据结构，帮助检索系统高效找到信息。主要思路：

- 在用户提交查询之前分析文档
- 找出每篇文档包含的词项
- 记录每个词出现的位置（在哪篇文档）
- 用这些信息高效回答查询

课件用书的索引作类比：书的索引让读者不必读每一页就能定位主题。

### 9.2 书的索引长什么样

| 词项 | 页码 |
| --- | --- |
| Algorithm | 12, 35, 68 |
| Database | 24, 52 |
| Information | 5, 18, 43 |
| Machine Learning | 75, 82, 91 |

读者想找 algorithm，直接翻 12、35、68 页即可。课件的关键句：**索引把主题或词项映射到它的位置**；检索系统用同样的思路定位文档。

### 9.3 两种组织方式

**正向表示**：文档 → 词项。

| 文档 | 词项 |
| --- | --- |
| D1 | AI, healthcare, diagnosis |
| D2 | machine, learning, data |
| D3 | AI, machine, learning |

**倒排表示**：词项 → 文档。

| 词项 | 文档 |
| --- | --- |
| AI | D1, D3 |
| healthcare | D1 |
| diagnosis | D1 |
| machine | D2, D3 |
| learning | D2, D3 |
| data | D2 |

课程内容说明：**倒排表示对「按词项检索」特别有用**。原因很直接：查询给的是词，不是文档 ID。若用正向索引，你必须遍历每一篇文档才能知道谁含这个词；用倒排索引，查一次词表就得到完整列表。

### 9.4 倒排索引的三要素

倒排索引把每个词项映射到包含它的文档列表。主要成分：

| 成分 | 含义 |
| --- | --- |
| 词项 Term | 可检索的词或记号（token） |
| 倒排列表 Posting list | 包含该词项的文档列表 |
| 文档 ID Document ID | 文档的标识符 |

例：`machine → [D2, D3, D5, D8]` 表示 machine 出现在 D2、D3、D5、D8 中。

课件强调：倒排索引是搜索引擎使用的**基础数据结构之一**。第 1 讲列数据结构时提到哈希表与树，倒排索引正是「哈希表 + 有序列表」的组合产物。

**十、建一个倒排索引**

**10.1 第 1 步：考察文档集合**

课件用三篇文档示范：

| 文档 ID | 内容 |
| --- | --- |
| D1 | AI improves healthcare |
| D2 | Machine learning uses data |
| D3 | AI and machine learning |

准备工作：每篇文档有唯一 ID；原始文本是索引过程的输入；每篇文档单独处理。

**10.2 第 2 步：分词（tokenization）**

分词把文本切成更小的单位，叫记号（token）。例：

```
输入：Machine learning uses data
输出：Machine | learning | uses | data
```

附加处理可能包括：

- 转小写（Machine、MACHINE、machine 归一为同一形式）
- 去标点
- 去选定的停用词
- 词干化或词形还原（stemming / lemmatization）

为什么必须归一？因为用户不会记得大小写与标点。若索引里存着 `Machine` 而查询是 `machine`，不归一就会漏掉。这也解释了第 4 讲讲编码时的「大小写差 32」为什么在检索里必须先抹平。

**10.3 第 3 步：建立倒排表**

```
AI        → D1, D3
improves  → D1
healthcare→ D1
machine   → D2, D3
learning  → D2, D3
uses      → D2
data      → D2
```

注意 `and` 没有出现在表里——它被当停用词去掉了。这一步决定了后面查询哪些词能命中。

**10.4 用倒排索引回答查询**

查询 `machine AND learning`：

```
machine  → [D2, D3]
learning → [D2, D3]
AND 取交集：[D2, D3] ∩ [D2, D3] = [D2, D3]
```

结果：D2（Machine learning uses data）、D3（AI and machine learning）。系统不需要扫描每篇文档。

**10.5 布尔运算就是集合运算**

课件把三种运算符翻译成集合操作，这张表是本节最该记住的一页：

| 查询 | 集合运算 | 结果 |
| --- | --- | --- |
| AI AND healthcare | 交集（intersection） | D1 |
| AI OR machine | 并集（union） | D1, D2, D3 |
| machine NOT AI | 差集（difference） | D2 |

推导：`AI = [D1,D3]`、`healthcare = [D1]`，交集 D1；`AI ∪ machine = [D1,D3] ∪ [D2,D3] = [D1,D2,D3]`；`machine − AI = [D2,D3] − [D1,D3] = [D2]`。

课件强调：**布尔检索可以用倒排列表的集合运算高效实现**。这就把「逻辑」与「数据结构」接上了——第 6 章讲布尔代数时会回到同一套运算。

**十一、为什么需要排序**

课程内容说明：只找到文档还不够。查询 `machine learning` 可能取回 1 000 篇文档，总不能按任意顺序全列出来。用户想看的是最有用的排在最前面。

排序（ranking）是按估计的相关性给取回的文档排序的过程。

**11.1 哪些因素影响排序**

- 查询词是否出现在文档中
- 词出现的**频率**
- 词有多重要/多有区分力
- 词出现在**哪里**（标题、小标题更重要）
- 整篇文档与整个查询的匹配程度

课件给了例子：查询 `deep learning`。D1《Deep Learning: An Introduction》高、D2《Applications of Deep Learning》高、D3《Introduction to Computer Networks》低。

最后一行说明一个事实：排序不是二值判断，而是连续打分。

**十二、TF、IDF 与 TF-IDF**

**12.1 词频 TF**

词频（Term Frequency）衡量一个词在某篇文档里出现的频繁程度。最简单的定义：

**`TF(t, d) = 词 t 在文档 d 中出现的次数`**

例子：文档 D1 是 `machine learning is useful. Machine learning is widely used.`，其中 machine 出现 2 次，所以 `TF(machine, D1) = 2`。

直觉：一个词在文档里频繁出现，可能说明它对这篇文档的主题很重要。

课件同时给了局限：**非常常见的词会在很多文档里频繁出现，因而区分力不强**。例如 the 在每篇英文文档里都很多。

**12.2 逆文档频率 IDF**

IDF 衡量一个词在整个集合中**有多少区分力**：几乎出现在每篇文档里的词提供的信息很少；只出现在少数文档里的词可能更有信息量。

常用公式：

**`IDF(t) = log₁₀( N / DF(t) )`**

其中 N 是文档总数，DF(t) 是含词 t 的文档数。

例子：100 篇文档里，`computer` 出现在 80 篇、`transformer` 出现在 5 篇。transformer 的 IDF 更高，因为它更少见。

从公式看得很清楚：DF 越小，比值越大，对数越大。若 DF = N（每篇都有），比值 1，对数 0——完全没有区分力。

**12.3 TF-IDF**

**`TF-IDF(t, d) = TF(t, d) × IDF(t)`**

主要思想：TF 衡量词在文档内的重要性，IDF 衡量词在集合中的独特性；TF-IDF 给「在本文档里出现频繁、但在全部文档里不常见」的词打高分。

课件的例子：一篇讲深度学习的文档可能频繁出现 neural；若 neural 在整个集合里只出现在少数文档中，它的 TF-IDF 分数就会较高。

**12.4 一个算例表**

设集合有 100 篇文档：

| 词项 | 在 D1 中的 TF | DF | IDF | 结论 |
| --- | --- | --- | --- | --- |
| computer | 5 | 80 | `log(100/80) ≈ 0.097` | TF 高但 IDF 低 |
| transformer | 3 | 5 | `log(100/5) ≈ 1.301` | TF 低但 IDF 高 |

用同一对数底比较：computer 的 TF 更高，transformer 的 IDF 高得多；两者相乘后 **transformer 的 TF-IDF 更高**（`3 × 1.301 ≈ 3.90` 对 `5 × 0.097 ≈ 0.48`）。

课件的结论：**一个词的重要性不仅取决于它在一篇文档里出现多频繁，还取决于它在整个集合里有多常见**。

课件还补了一句现实提醒：TF-IDF 是经典且基础的词加权方法；现代搜索引擎可能用更多排序信号与机器学习模型。所以它是「理解排序原理的入口」，不是「今天工业界的全部」。

**十三、怎样评价一个检索系统**

**13.1 三条基本要求**

一个好的检索系统应当：取回相关文档、避免取回太多无关文档、把有用的结果排在前面。

课件给了两个基本评价指标：precision 与 recall，它们评价检索质量的不同侧面。

**13.2 精确率 precision**

precision 衡量取回的文档中**相关者的比例**：

**`precision = 取回且相关的文档数 / 所有取回的文档数`**

例子：系统取回 20 篇，其中 15 篇相关、5 篇无关。

```
precision = 15 / 20 = 0.75 = 75%
```

解释：取回的文档里有 75% 是相关的。高 precision 意味着用户较少看到无关结果。

**13.3 召回率 recall**

recall 衡量**所有相关文档中被成功取回的比例**：

**`recall = 取回且相关的文档数 / 所有相关文档数`**

例子：集合里共有 100 篇相关文档，系统取回 20 篇，其中 15 篇相关。

```
recall = 15 / 100 = 0.15 = 15%
```

解释：系统只找到全部相关文档的 15%。高 recall 意味着系统找到了大部分相关信息。

**13.4 两者的分工**

| 指标 | 回答的问题 |
| --- | --- |
| precision | 取回的文档里有多少是相关的？ |
| recall | 相关文档里有多少被取回了？ |

课件提醒：一个系统可以高 precision 低 recall，也可以高 recall 低 precision——两者不是同向的。

**13.5 权衡与应用**

假设集合里有 100 篇相关文档，课件比较两个系统：

| 系统 | 取回数 | 取回且相关 | precision | recall |
| --- | --- | --- | --- | --- |
| A | 10 | 9 | 90% | 9% |
| B | 80 | 60 | 75% | 60% |

哪个更好？取决于应用：

- 学术文献检索可能优先 recall（宁可多读几篇，也不漏掉关键论文）
- 查找某个特定文件可能优先 precision（不要被一堆相似文件淹没）
- 医疗信息检索可能同时要求高 precision 与高 recall

这就是 precision–recall 权衡：放宽取回条件（多给结果）通常提高 recall、降低 precision；收紧条件（少给结果）反之。

**十四、本讲小结**

课件把重点收成八条，可以直接当复习提纲：

- 信息检索：从集合中找相关信息
- 查询表达用户的信息需求
- 相关性描述文档对查询的有用程度
- 布尔检索组合检索词（AND / OR / NOT）
- 倒排索引把词项映射到文档
- 排序按估计的相关性给结果定序
- TF-IDF 估计词的重要性
- precision 与 recall 评价检索质量

**典型例题与解析**

<div class="worked-example" markdown="1">
<div class="example-label">例 1 文档集合如下，回答三个布尔查询： D1 Artificial intelligence improves healthcare；D2 Machine learning is a branch of artificial intelligence；D3 Deep learning is used in medical image analysis；D4 Machine learning improves medical diagnosis；D5 Healthcare data supports artificial intelligence research （大小写不敏感，查询词按单词处理） (a) artificial AND intelligence (b) machine OR healthcare (c) medical NOT machine (d) 短语 "machine learning"</div>

**第一步，把每篇文档切成小写词集：**

| 文档 | 关键词集 |
| --- | --- |
| D1 | artificial, intelligence, improves, healthcare |
| D2 | machine, learning, is, a, branch, of, artificial, intelligence |
| D3 | deep, learning, is, used, in, medical, image, analysis |
| D4 | machine, learning, improves, medical, diagnosis |
| D5 | healthcare, data, supports, artificial, intelligence, research |

**(a) artificial AND intelligence（交集）：**含 artificial 的是 D1、D2、D5；含 intelligence 的也是 D1、D2、D5 → 结果 **D1, D2, D5**。

**(b) machine OR healthcare（并集）：**含 machine 的是 D2、D4；含 healthcare 的是 D1、D5 → 结果 **D1, D2, D4, D5**。

**(c) medical NOT machine（差集）：**含 medical 的是 D3、D4；其中 D4 也含 machine，要排除 → 结果 **D3**。

**(d) 短语 "machine learning"：**必须连续出现。D2「Machine learning is a branch…」符合；D4「Machine learning improves…」符合；D3 只有 learning 无 machine → 不符合。结果 **D2, D4**。

对比 (b) 与 (d)：同样含 machine 与 learning，OR 会得到更宽的集合，短语会得到更窄的集合。这说明运算符的选择直接决定了「查全」还是「查准」。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 2 为下面四篇文档建倒排索引，并用它回答 data AND learning： D1 data mining uses machine learning；D2 machine learning processes data；D3 data storage and data retrieval；D4 information retrieval uses indexing 规则：全部转小写、去掉停用词 and、忽略标点、每个剩余单词各算一个词项。</div>

**第一步，规范化后的词表：**

| 文档 | 词项序列 |
| --- | --- |
| D1 | data, mining, uses, machine, learning |
| D2 | machine, learning, processes, data |
| D3 | data, storage, data, retrieval |
| D4 | information, retrieval, uses, indexing |

**第二步，按词项汇总成倒排表：**

| 词项 | 倒排列表 |
| --- | --- |
| data | D1, D2, D3 |
| mining | D1 |
| uses | D1, D4 |
| machine | D1, D2 |
| learning | D1, D2 |
| processes | D2 |
| storage | D3 |
| retrieval | D3, D4 |
| information | D4 |
| indexing | D4 |

注意 D3 里 data 出现两次，但倒排列表里只记一次——倒排索引记录「哪篇文档含该词」，不记录次数（记录次数是 TF 的工作）。

**第三步，回答查询：**`data → [D1,D2,D3]`，`learning → [D1,D2]`，交集 = **D1, D2**。

对照：若用 OR，结果是 `[D1,D2,D3]`；若用 `data NOT learning`，结果是 `[D3]`。

**为什么倒排更高效：**顺序扫描要对 4 篇文档逐个查词（每篇 4–5 个词，约 18 次比较）；倒排只需查 2 个词表并做一次交集。文档数越多、查询词越少，差距越大——这正是 100 万篇论文场景下的关键。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 3 集合有 100 篇文档。词项在 D1 中的 TF 与 DF 如下：computer（TF 5，DF 80）、transformer（TF 3，DF 5）、learning（TF 10，DF 50）。求各自的 IDF 与 TF-IDF，并解释为什么 transformer 得分高于 learning。</div>

**第一步，算 IDF（`log₁₀(N/DF)`，N = 100）：**

| 词项 | N/DF | IDF | TF | TF-IDF |
| --- | --- | --- | --- | --- |
| computer | 100/80 = 1.25 | ≈ 0.097 | 5 | ≈ 0.48 |
| transformer | 100/5 = 20 | ≈ 1.301 | 3 | ≈ 3.90 |
| learning | 100/50 = 2 | ≈ 0.301 | 10 | ≈ 3.01 |

**第二步，比较：**transformer 的 TF（3）比 learning（10）小得多，但它的 IDF（1.301）是 learning（0.301）的 4 倍多，乘积反而更高。

**第三步，解释：**IDF 表达的是「区分力」。learning 在半数文档里都出现，说明它在这个集合里太普通，靠它区分文档价值低；transformer 只在 5% 的文档里出现，一旦出现就是强信号。

这正是 TF-IDF 的设计意图：**把「在本文档里重要」与「在整个集合里独特」两个条件相乘**。

注意对数底的选择：换底只改变绝对数值（差一个常数倍），不改变三个词的大小顺序，因此比较结论稳定。

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例 4 某系统从 200 篇相关文档的集合中取回 50 篇，其中 40 篇相关。求 precision 与 recall，并说明这两个数字说明什么。</div>

**precision：**`40 / 50 = 0.8 =` **80%**——取回的文档里有八成是相关的，用户看到的噪声较少。

**recall：**`40 / 200 = 0.2 =` **20%**——系统只找到了全部相关文档的两成，漏掉了 160 篇。

**解读：**这是一个「查得准但查不全」的系统。若用于「确认某个事实是否存在」，够用；若用于「写文献综述」，就严重不足，因为它漏掉了八成相关论文。

**典型改进方向：**放宽查询（加同义词、去停用词限制）可以提高 recall，但可能拉低 precision；增加结果数、引入更好的排序信号（TF-IDF、语义模型）可望两头改善。

答题模板：先写两个公式，再代值，最后写一句「这说明系统偏向 precision / recall」。只算数字不给解读，通常拿不到满分。

</div>

**方法清单**

**手工建倒排索引（四步）**

1. 给每篇文档编号（D1、D2 …）
2. 规范化：转小写、去标点、去停用词、必要时词干化
3. 逐篇读出词项，把文档 ID 追加到该词项的列表里
4. 检查：每个词项的列表是否按文档扫描顺序、有无重复 ID

**用倒排表回答布尔查询（三步）**

1. 把查询拆成词，逐个查倒排列表
2. 按运算符做集合运算：AND 交集 / OR 并集 / NOT 差集
3. 写回文档 ID，并按题目要求列出文档内容

**算 TF-IDF（三步）**

1. 数词 t 在文档 d 中的出现次数 → TF
2. 数含 t 的文档数 → DF，代入 `log₁₀(N/DF)` → IDF
3. 相乘得 TF-IDF；多个词比较时用同一对数底

**算检索质量（三步）**

- precision = 取回且相关 / 取回总数
- recall = 取回且相关 / 全部相关数
- 写一句解读：系统偏向「查准」还是「查全」
