---
id: 80/ch5-complex-polar-roots
course_id: '80'
slug: ch5-complex-polar-roots
chapter: 第 5 章 空间解析几何与复数
order: 11
archetype: stem
quality: migrated
title: 第 5 章 · 复数、极形式与棣莫弗定理
subtitle: Complex numbers, polar form and roots
tldr: 覆盖Week 5 Lecture 2：把二维向量的模和角度扩展为复数乘法的几何语言
prerequisites:
- 已掌握「工程数学 II」前面章节核心内容
outcomes:
- 覆盖Week 5 Lecture 2：把二维向量的模和角度扩展为复数乘法的几何语言。先掌握共轭与除法，再用极形式计算幂和全部方根；重点理解象限、主值范围和多根的来源。
- 掌握「第 5 章 · 复数、极形式与棣莫弗定理」的核心概念与典型解题路径
exam_points:
- tier: warn
  title: 应掌握：共轭化分母、按象限求角、整数幂、全部n次根。易错：虚部写成bi，i²算作1，Arg相加不归一
  detail: 应掌握：共轭化分母、按象限求角、整数幂、全部n次根。易错：虚部写成bi，i²算作1，Arg相加不归一化，漏根，给0定义辐角。进阶：证明模乘法性和根互异性，并用几何正多边形解释全部根。
practice:
- id: q1
  prompt: 基础：求z=−2+3i的Re z、Im z、共轭与模。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: Re z=−2，Im z=3，z̄=−2−3i，|z|=√13。z z̄=13检验模平方。
- id: q2
  prompt: 基础：求i/(2−i)（原课件p22）。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 乘共轭得i(2+i)/5=(−1+2i)/5。与(2−i)相乘为i，分母模平方5而非3。
- id: q3
  prompt: 象限：求−1−i的主辐角，并指出arctan(b/a)的问题。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 该点第三象限，按(−π,π]取−3π/4。arctan(1)=π/4落第一象限，漏掉π。一般辐角−3π/4+2kπ。
- id: q4
  prompt: 证明：对任意z，Re(iz)=−Im z、Im(iz)=Re z（原课件p11）。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 设z=a+bi，iz=ai+b i²=−b+ai。因此实部−b、虚部a，几何上对应逆时针转90度。
- id: q5
  prompt: 计算：(√3+i)⁶。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 模2，辐角π/6，所以六次方2⁶cisπ=−64。先求平方2+2√3 i，或利用(√3+i)³=8i再平方也得到−64。
- id: q6
  prompt: 根（原课件p28）：求1与−1的全部四次根。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 1的根cis(kπ/2)，即1、i、−1、−i。−1的根cis(π/4+kπ/2)，即(1+i)/√2、(−1+i)/√2、(−1−i)/√2、(1−i)/√2；各根模均1。
- id: q7
  prompt: 综合：求w³=8i的全部解。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 8i=8cis(π/2)，根模2，角π/6+2kπ/3，k=0,1,2，得√3+i、−√3+i、−2i。将各角乘3都与π/2模2π相等，模立方为8。
- id: q8
  prompt: 反例：Arg(zw)=Arg z+Arg w是否总成立？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 令z=w=−1，则左边0，右边2π。正确说法是辐角模2π相加，或对和做主值归一化。另当z或w为0时Arg本身不定义。
glossary:
- en: complex conjugate
  zh: 复共轭
  note: 复共轭
- en: modulus
  zh: 模
  note: 模
- en: argument
  zh: 辐角
  note: 辐角
- en: principal argument
  zh: 主辐角
  note: 主辐角
- en: polar form
  zh: 极形式
  note: 极形式
- en: de Moivre theorem
  zh: 棣莫弗定理
  note: 棣莫弗定理
- en: nth roots
  zh: n次方根
  note: n次方根
sources:
- file: Topic 5/EMII_Week5_Lecture2.pdf
  pages: 全讲
  note: 第 5 章 · 复数、极形式与棣莫弗定理
---

### 1. 从有序数对建立复数

复数z=a+bi，其中a、b∈ℝ，i²=−1。Re z=a，Im z=b；虚部是实数b，而非bi。复数相等等价于实部相等且虚部相等。复平面把z对应到点(a,b)，模|z|=√(a²+b²)，距离|z−w|对应两点的欧氏距离。

定义共轭z̄=a−bi。z z̄=a²+b²=|z|²，因此z≠0时1/z=z̄/|z|²。这里“≠0”指a与b不同时为0；不要求实部单独非零。

### 2. 四则运算：先分清代数与几何

(a+bi)+(c+di)=(a+c)+(b+d)i；(a+bi)(c+di)=(ac−bd)+(ad+bc)i。相除时乘分母共轭：(a+bi)/(c+di)=((ac+bd)+(bc−ad)i)/(c²+d²)，要求c²+d²>0。

### 证明：模的乘法性

|zw|²=(ac−bd)²+(ad+bc)²=(a²+b²)(c²+d²)。两边取非负平方根得|zw|=|z||w|。当w≠0，|z/w|=|z|/|w|。因此复数乘法的几何效果包括模相乘；单凭模相同不能推出复数相同，还需角度。

### 3. 辐角与主辐角：象限不是小细节

对z≠0，取r=|z|>0，找θ满足cosθ=a/r、sinθ=b/r，得到z=r(cosθ+i sinθ)。所有辐角为θ+2kπ，k∈ℤ；本课程主辐角Arg z取(−π,π]。z=0的辐角不定义。

> **提示**：原课件p13的arctan(b/a)只给主反正切，不能直接当任意象限的辐角。例z=−1+i，arctan(−1)=−π/4落在第四象限，正确Arg z=3π/4。a=0时更不能除a，应根据b正负取±π/2。用象限或atan2(b,a)后再按(−π,π]规范化。

### 4. 极形式的乘法与除法

写cisθ=cosθ+i sinθ。由三角和角公式，(r cisα)(s cisβ)=rs cis(α+β)；s>0时(r cisα)/(s cisβ)=(r/s)cis(α−β)。模相乘、角相加，正是“缩放加旋转”。特别乘i让点逆时针旋转π/2。

**主值的反例：**z=w=−1时Arg z+Arg w=2π，而Arg(zw)=Arg1=0。因此角的乘法关系应写模2π相等；主辐角相加后要重新归入(−π,π]，不能写无条件的普通实数等号。

### 5. 棣莫弗定理及适用范围

对整数n≥1，(cosθ+i sinθ)ⁿ=cos(nθ)+i sin(nθ)。n=1显然成立；假设n成立，乘cisθ后用和角公式得到n+1，因此数学归纳法证明。n=0由非零数零次幂为1成立；负整数由倒数公式成立。若指数不是整数，复数幂涉及多值和分支，不直接套用此整数版本。

### 6. n次方根为何恰有n个

设z=r cisθ≠0，n为正整数。令w=ρ cisφ，由wⁿ=z得到ρⁿ=r及nφ=θ+2kπ。于是 wₖ=r^(1/n)cis((θ+2kπ)/n)，k=0,1,…,n−1。

这些根的模都为r^(1/n)，相邻辐角差2π/n，构成正n边形的顶点。若k、j之间的根相同，辐角差2π(k−j)/n必须是2π整数倍；在0≤k,j<n内只能k=j。任何其他整数k都按模n重复，故不多不少n个不同根。z=0是例外，只有w=0这个不同根，代数重数为n。

### 7. 对照：解方程与取主根

“求w²=z的全部解”需要两个相反的根（z≠0）；符号√z若采用主平方根约定只指其中一个。不能因为计算器显示一个根就漏掉另一根。对于w⁴=−4，四根是±1±i，而非只有√2 cis(π/4)。

### 8. 拓展：电路相量的数学基础

电阻和电抗可统一写成复阻抗Z=R+iX，模衡量幅值比，辐角体现相位差。在简化串联电路中，电阻R、电感L与电容C的阻抗相加为Z=R+iωL+1/(iωC)=R+i(ωL−1/(ωC))，ω>0且C≠0。这里使用1/i=−i，不是1/i=i。该应用用于解释极形式，不改变本讲以复数代数为主的练习目标。

## 例题与完整解法

<div class="worked-example" markdown="1">
<div class="example-label">例1：将−√3−i写成极形式（原课件p16）。</div>

<details class="deep-dive" markdown="1">
<summary>完整解法与验算</summary>

模r=√(3+1)=2。实部负、虚部负，在第三象限。参考角π/6，按(−π,π]取θ=−5π/6。故z=2(cos(−5π/6)+i sin(−5π/6))。回代得2·(−√3/2)=−√3，2·(−1/2)=−1。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例2：计算(2+i)/(2−i)（原课件p22）。</div>

<details class="deep-dive" markdown="1">
<summary>完整解法与验算</summary>

乘分母共轭：(2+i)²/((2−i)(2+i))=(4+4i−1)/5=(3+4i)/5。模√(9+16)/5=1，与|2+i|/|2−i|=1一致。反乘分母：(3+4i)(2−i)/5=(10+5i)/5=2+i。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例3：(1+i)⁴（原课件p25）。</div>

<details class="deep-dive" markdown="1">
<summary>完整解法与验算</summary>

1+i=√2 cis(π/4)。四次方=(√2)⁴cisπ=4·(−1)=−4。代数复算：(1+i)²=2i，再平方(2i)²=−4。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例4：求−4的全部四次根（原课件p27）。</div>

<details class="deep-dive" markdown="1">
<summary>完整解法与验算</summary>

−4=4cisπ，根的模4^(1/4)=√2，辐角(π+2kπ)/4，k=0,1,2,3，分别π/4、3π/4、5π/4、7π/4。直角坐标为1+i、−1+i、−1−i、1−i。每个平方为±2i，再平方均−4，四根无重复。

</details>

</div>

## 方法清单

- 先看z是否为0，再谈辐角和除法。
- 求角同时检查cos、sin的符号。
- 加减用直角坐标；幂、乘除、开方可选极形式。
- 开n次方列k=0到n−1，再检查根数、模和代回。
