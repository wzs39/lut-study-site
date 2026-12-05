---
id: 80/ch5-planes-lines-distance
course_id: '80'
slug: ch5-planes-lines-distance
chapter: 第 5 章 空间解析几何与复数
order: 10
archetype: stem
quality: migrated
title: 第 5 章 · 空间平面、直线与点面距离
subtitle: Planes, lines and distance in three dimensions
tldr: 以点积和叉积为先修，覆盖Week 5 Lecture 1
prerequisites:
- 以点积和叉积为先修，覆盖Week 5 Lecture 1。目标是能从几何条件构造方程、分辨退化情形，求交线交点和垂足，并能解释为什么距离公式成立。
outcomes:
- 以点积和叉积为先修，覆盖Week 5 Lecture 1。目标是能从几何条件构造方程、分辨退化情形，求交线交点和垂足，并能解释为什么距离公式成立。
- 掌握「第 5 章 · 空间平面、直线与点面距离」的核心概念与典型解题路径
exam_points:
- tier: warn
  title: 应掌握：平面法向量与直线方向向量的角色；三点共线检查；线面相交三分类。易错：对称式零分母、截距式d=
  detail: 应掌握：平面法向量与直线方向向量的角色；三点共线检查；线面相交三分类。易错：对称式零分母、截距式d=0、法向量平行就断言重合、把有向距离作为普通距离。进阶：用垂足公式和勾股证明最短性。
practice:
- id: q1
  prompt: 基础（原课件p15）：2x+3y−z=6与−4x−6y+2z+1=0是否重合？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 第二个改写为2x+3y−z=1/2，两者法向量相同、右边不同，严格平行而非重合。距离|6−1/2|/√14=11/(2√14)。
- id: q2
  prompt: 基础（原课件p26）：过(2,1,3)且垂直平面x−y+z=2的直线。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 方向取平面法向量(1,−1,1)。参数式x=2+t，y=1−t，z=3+t。垂直平面的直线应平行法向量，不能要求方向点乘法向量为0。
- id: q3
  prompt: 应用（原课件p27）：x=1+t、y=5−2t、z=3t与x−y+z=2相交在哪里？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 代入1+t−(5−2t)+3t=2，得到6t−4=2，t=1，交点(2,3,3)。回代2−3+3=2。
- id: q4
  prompt: 反例：P=(0,0,0)、Q=(1,1,1)、R=(2,2,2)确定唯一平面吗？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 不确定。PQ×PR=0，三点共线。平面x−y=0与y−z=0都包含三点但不重合。不能把零叉积选作法向量。
- id: q5
  prompt: 分类：直线r=(0,0,a)+t(1,−1,0)与平面x+y+z=2何时相交？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: n=(1,1,1)，n·v=0，直线上x+y+z恒a。a=2时整条线包含于平面；a≠2时无交点，不存在唯一交点。
- id: q6
  prompt: 综合：求点(1,2,3)到平面x+y+z=0的垂足。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: n=(1,1,1)，n·P=6，|n|²=3，α=2。H=(−1,0,1)，坐标和0；P−H=(2,2,2)平行n；距离2√3。
glossary:
- en: normal vector
  zh: 法向量
  note: 法向量
- en: point-normal form
  zh: 点法式
  note: 点法式
- en: parametric line
  zh: 直线参数式
  note: 直线参数式
- en: intersection
  zh: 交点或交集
  note: 交点或交集
- en: foot of perpendicular
  zh: 垂足
  note: 垂足
- en: signed distance
  zh: 有向距离
  note: 有向距离
sources:
- file: Topic 5/EMII_Week5_Lecture1.pdf
  pages: 全讲
  note: 第 5 章 · 空间平面、直线与点面距离
---

### 1. 用法向量定义平面

给定点P₀与非零向量n=(a,b,c)，通过P₀且垂直n的平面由 n·(r−r₀)=0 定义，即a(x−x₀)+b(y−y₀)+c(z−z₀)=0。展开为ax+by+cz=d，其中d=n·r₀。非零条件不可省略：a=b=c=0时方程0=d表示全空间或空集，都不是一个平面。

### 为什么三个不共线点确定平面

设u=Q−P、v=R−P。三点不共线保证u×v≠0；叉积同时垂直u、v，所以n=u×v。点X属于所求平面当且仅当n·(X−P)=0。这等价于三重积为0，即u、v、X−P共面。若u×v=0，三点共线或重复，满足条件的平面不唯一；必须报告退化，不能写0=0充当平面方程。

### 2. 截距式的完整条件

ax+by+cz=d在a、b、c、d均非零时可改写 x/(d/a)+y/(d/b)+z/(d/c)=1。源课件p12只强调a、b、c非零，但还须d≠0；例如x+y+z=0经过原点，不能除以零截距。某系数为0时用点法式或一般式即可，不必硬写三截距式。

### 3. 空间直线：方向向量与参数方程

给定点P₀和非零方向向量v=(l,m,n)，直线为r=r₀+tv，t∈ℝ，即x=x₀+lt、y=y₀+mt、z=z₀+nt。若l、m、n均非零，可消参成(x−x₀)/l=(y−y₀)/m=(z−z₀)/n。

> **零方向分量绝不能放在分母**：源课件p18写出(x−1)/0作为形式记号，不是合法等式。方向v=(0,−3,−3)的直线应写x=1、(y−1)/(−3)=z/(−3)，或直接用x=1、y=1−3t、z=−3t。

### 4. 两平面交线

若两法向量n₁、n₂不平行，则交线方向v=n₁×n₂非零。再从两平面联立方程找一点P₀，写r=r₀+tv并代回两式检查。若叉积为0，可能为平行不同平面，也可能重合，不能直接说有唯一交线。

### 5. 线面交点与三种情形

平面n·r=d，直线r=r₀+tv。代入得到 t(n·v)=d−n·r₀。若n·v≠0，唯一交点t=(d−n·r₀)/(n·v)；若n·v=0且d=n·r₀，整条线在平面内；若n·v=0且d≠n·r₀，线面严格平行而无交点。向量v平行于平面仅表示v垂直法向量，必须再看线上点的位置。

### 6. 两平面的角、平行与重合

不为零的法向量平行意味着平面平行或重合；要区分还须比较常数项。取两平面之间的锐角/直角时，cosθ=|n₁·n₂|/(|n₁||n₂|)，θ∈[0,π/2]。两平面垂直等价于n₁·n₂=0。若问题要求带方向的法向量夹角，则不能擅自取绝对值。

### 7. 距离公式与垂足公式一同推导

点P位置向量p到平面n·r=d，垂足H沿法向量方向，设h=p−αn。代入平面得n·p−α|n|²=d，因此α=(n·p−d)/|n|²。于是 H=P−((n·P−d)/|n|²)n；距离D=|P−H|=|n·P−d|/|n|。分子不取绝对值给的是相对于指定法向量的有向距离，普通几何距离必须非负。

检查垂足用两条独立条件：H必须在平面上，P−H必须平行n。只有“点在平面上”不足以证明它最近。

### 8. 拓展：为何这也是最小距离

对平面上任意Q，H−Q在平面内，P−H垂直平面，因此(P−H)·(H−Q)=0。勾股得|P−Q|²=|P−H|²+|H−Q|²≥|P−H|²，且仅Q=H取等，证明垂足唯一且最近。

## 例题与完整解法

<div class="worked-example" markdown="1">
<div class="example-label">例1（原课件p13）：平面过(2,−1,3)，法向量(4,5,6)。</div>

<details class="deep-dive" markdown="1">
<summary>完整解法与验算</summary>

点法式4(x−2)+5(y+1)+6(z−3)=0，展开4x+5y+6z=21。代入给定点：8−5+18=21，正确。法向量倍乘非零常数只改变方程写法。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例2（原课件p14）：求过P=(1,−1,0)、Q=(1,0,1)、R=(3,2,1)的平面。</div>

<details class="deep-dive" markdown="1">
<summary>完整解法与验算</summary>

PQ=(0,1,1)，PR=(2,3,1)，叉积(−2,2,−2)非零。取约简法向量(1,−1,1)，点法式(x−1)−(y+1)+z=0，即x−y+z=2。Q给1−0+1=2，R给3−2+1=2。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例3（原课件p17–18）：两平面x+y−z=2、2x−y+z=1的交线。</div>

<details class="deep-dive" markdown="1">
<summary>完整解法与验算</summary>

法向量叉积(0,−3,−3)，可取方向(0,1,1)。两式相加3x=3得x=1；代回得y−z=1。令z=t，直线为(x,y,z)=(1,1+t,t)。检查两式恒为2和1；方向第一分量为0，所以保留x=1而非除以0。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例4（原课件p30–31）：P=(2,4,2)到x−2y+z=2的距离和垂足。</div>

<details class="deep-dive" markdown="1">
<summary>完整解法与验算</summary>

n=(1,−2,1)，|n|²=6，n·P−d=2−8+2−2=−6。α=−1，H=P−αn=(3,2,3)。D=6/√6=√6。检查H在面上：3−4+3=2；P−H=(−1,2,−1)=−n，长度√6。

</details>

</div>

## 方法清单

- 平面先找非零法向量，直线先找非零方向。
- 三个点先作两差向量，再叉积检查不共线。
- 求交点前检查n·v是否为0。
- 检查垂足既在平面上，又与原点之差平行法向量。
