---
id: 80/ch1-arc-polar
course_id: '80'
slug: ch1-arc-polar
chapter: 第 1 章 参数曲线与极坐标
order: 2
archetype: stem
quality: migrated
title: 第 1 章 · 弧长、旋转曲面与极坐标
subtitle: Arc Length, Surface Area of Revolution and Polar Coordinates
tldr: 本讲依据Week1 Lecture2的p4–26，承接上一讲参数曲线与导数
prerequisites:
- 已掌握「工程数学 II」前面章节核心内容
outcomes:
- 从折线逼近理解弧长，正确处理绝对值和停顿点。
- 用旋转半径与ds构造曲面面积，排除重复覆盖。
- 区分有向r与非负半径约定，完成极坐标互化。
- 推导极面积和极弧长，解释心形线的一次描迹。
exam_points:
- tier: warn
  title: 误判
  detail: 应检查
- tier: warn
  title: ds写成dx
  detail: 斜段长度为√(x′²+y′²)dt
- tier: warn
  title: 绕x轴半径用x
  detail: 距离为|y|，绕y轴才用|x|
- tier: warn
  title: 整圆绕直径必须用整圈
  detail: 上半圆已生成全部球面，整圈重计
- tier: warn
  title: 心形线0到2π描两遍
  detail: 常规心形线周期2π，仍一遍；与r=cosθ的重复不同
- tier: warn
  title: 两拱等于同轨迹走两遍
  detail: 检查坐标平移，摆线第二拱是不同曲段
- tier: warn
  title: 平方后总保留或总删一支
  detail: 先查题设r是否允许负值，再反代
- tier: warn
  title: 角度范围受限就只一个扇区
  detail: 允许负r还出现反向扇区
practice:
- id: q1
  prompt: 练习1 · 求 `x = t², y = t³` 在 0 ≤ t ≤ 1 上的弧长。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: ①x′=2t，y′=3t²，速度√(4t²+9t⁴)=t√(4+9t²)，因t≥0。②令u=4+9t²，du=18t dt，积分为(1/18)∫₄¹³u^(1/2)du。③L=(13√13−8)/27≈1.43971。④被积函数非负，端点停顿不破坏C¹弧长公式。
- id: q2
  prompt: 练习2 · 求曲线 `x = cos t + t sin t, y = sin t − t cos t`（0 ≤ t ≤ π/2）的弧长。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: ①乘积法则给x′=t cos t、y′=t sin t。②速度√(t²)=t（本区间非负）。③L=∫₀^(π/2)t dt=π²/8。④原点参数速度0允许存在；不应因此放弃整段积分。
- id: q3
  prompt: 练习3 · 把 `y = x²`（0 ≤ x ≤ 1）绕 x 轴旋转，写出曲面面积的积分式。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: ①图像导数2x，ds=√(1+4x²)dx。②绕x轴距离|y|=x²，侧面积S=2π∫₀¹x²√(1+4x²)dx。③这是题目要求的积分式，不包括端面；若算闭式，可得S=9π√5/16−π asinh(2)/32。④半径须x²而非x，ds也不能误写dx。
- id: q4
  prompt: 练习4 · 把极坐标方程 `r = 2sin θ` 化为直角坐标方程，并说明它是什么曲线。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: ①乘r得r²=2r sinθ，故x²+y²=2y，即x²+(y−1)²=1。②圆心(0,1)，半径1，与极轴在原点相切。③原方程在θ=0时r=0，极点确属于原曲线；[0,π]描一遍，未引入额外极点。
- id: q5
  prompt: 练习5 · 求心形线 `r = 1 + sin θ` 围成的面积。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: ①r=1+sinθ≥0，取0≤θ≤2π一次扫过心形线。②A=(1/2)∫(1+2sinθ+sin²θ)dθ=(1/2)(2π+0+π)=3π/2。③角跨度2π是一次，而不是因为心形线就用两个周期。
- id: q6
  prompt: 练习6 · 求r=2cosθ围成区域面积，选择不重复区间。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 取[−π/2,π/2]，r≥0。A=2∫cos²θ dθ=π；直角坐标为(x−1)²+y²=1，半径1，面积π核查。原点在端点出现一次闭合。
- id: q7
  prompt: 练习7 · x=t、y=−1，0≤t≤2绕x轴求侧面积。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 速度1，半径|−1|=1，故S=2π∫₀²1dt=4π。几何上是半径1、高2圆柱的侧面积2πrh=4π，不含两个端面。
- id: q8
  prompt: 练习8 · r=1−2r cosθ平方后为何要区分是否允许负r？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 平方得3(x−2/3)²−y²=1/3。若r任意实数，两支都能取r=1−2x重建；若规定r≥0，则x≤1/2，与双曲线交得左支x≤1/3。反例右顶点(1,0)需r=−1、θ=π，满足原式，说明有向r时不能错误删掉右支。
glossary:
- en: English
  zh: 中文与边界
  note: 中文与边界
- en: arc length
  zh: 弧长，沿运动计重
  note: 弧长，沿运动计重
- en: piecewise C¹
  zh: 分段连续可导，各段积分相加
  note: 分段连续可导，各段积分相加
- en: surface of revolution
  zh: 旋转曲面，默认侧面不含端盖
  note: 旋转曲面，默认侧面不含端盖
- en: generating curve
  zh: 母线，须检查是否重复生成曲面
  note: 母线，须检查是否重复生成曲面
- en: polar coordinates
  zh: 极坐标，同一点表示不唯一
  note: 极坐标，同一点表示不唯一
- en: directed radius
  zh: 有向r，可负但须配套角度
  note: 有向r，可负但须配套角度
- en: cardioid / astroid
  zh: 心形线／星形线，描迹区间要单独检查
  note: 心形线／星形线，描迹区间要单独检查
- en: coverage multiplicity
  zh: 覆盖次数，积分可能重计
  note: 覆盖次数，积分可能重计
sources:
- file: 源文件
  pages: PDF文件页序
  note: 对应内容
- file: Topic 1/EMII_Week1_Lecture2.pdf
  pages: 4–8
  note: 参数弧长、摆线例、星形线例
- file: 同上
  pages: 9–14
  note: 旋转曲面、球面、角环面、48π/5算例
- file: 同上
  pages: 15–18
  note: 极坐标、负r、受限点集
- file: 同上
  pages: 19–23
  note: 方程互化与曲线识别
- file: 同上
  pages: 24–26
  note: 极面积、极弧长、心形线周长
---

### 1. 弧长从折线逼近定义

给参数曲线r:[a,b]→ℝ²，取分割a=t₀<…<tₙ=b，折线长Σ|r(tᵢ)−r(tᵢ₋₁)|。沿这次运动的弧长定义为所有这类折线长的上确界。若r连续可导（允许孤立停顿），则L=∫ₐᵇ|r′(t)|dt=∫√(x′²+y′²)dt；分段C¹曲线分段相加。

### 证明思路：近似为何收敛为速度积分

在每个小区间选ξᵢ，写r(tᵢ)−r(tᵢ₋₁)=r′(ξᵢ)Δtᵢ+eᵢ。由向量积分形式和r′在紧区间上一致连续，可使|eᵢ|≤ω(网格)Δtᵢ，其中ω(网格)→0。反三角不等式给折线长与Σ|r′(ξᵢ)|Δtᵢ之差不超过ω(网格)(b−a)，趋0；后者是速度模的黎曼和。再用细分不减折线长及积分三角不等式，得到上确界确等于积分。

对图像y=f(x)，使用参数x，速度为(1,f′)，故L=∫√(1+f′²)dx。开平方始终取非负值：√(t²)=|t|，需看积分区间才能去绝对值。弧长随运动计重，不自动去除重复描迹；一圈圆走两次给两倍周长。

### 2. 旋转曲面的条带面积

绕x轴时，曲线上一点到轴的距离为|y|。小段弧长ds绕轴形成窄条带，其面积近似“圆周长×斜边宽度”2π|y|ds，极限给Sₓ=2π∫|y(t)|√(x′²+y′²)dt。绕y轴对应Sᵧ=2π∫|x(t)|√(x′²+y′²)dt。这是侧曲面面积，不自动包括端面圆盘。

### 用参数曲面验证条带公式

绕x轴参数化X(t,φ)=(x(t),y(t)cosφ,y(t)sinφ)，0≤φ≤2π。Xₜ与Xφ的叉积模为|y(t)|√(x′(t)²+y′(t)²)。先对φ积分得到2π，再对t积分，就是上述公式。若这个参数曲面重复覆盖某部分，积分会按覆盖次数累加，必须先选不重复的母线区间。

<figure class="diagram">
<svg aria-label="左图极坐标小扇形面积，右图旋转曲面小条带的半径和斜边长度" role="img" style="max-width:100%;height:auto" viewbox="0 0 660 230" xmlns="http://www.w3.org/2000/svg"><rect fill="var(--surface-alt)" height="230" width="660"></rect><g fill="none" stroke="#334155" stroke-width="2"><path d="M35 200H290 M55 215V20 M365 190H630"></path><path d="M55 200L245 125A205 205 0 0 0 216 73Z" fill="#dbeafe" stroke="#2563eb"></path><path d="M435 190V76 M457 190V62" stroke="#0f766e" stroke-dasharray="4 4"></path><path d="M414 88L480 48" stroke="#2563eb" stroke-width="5"></path><ellipse cx="435" cy="190" opacity=".5" rx="20" ry="113" stroke="#9333ea"></ellipse></g><g fill="var(--ink)" font-size="14"><text x="118" y="154">r</text><text x="82" y="190">Δθ</text><text x="80" y="35">ΔA ≈ r² Δθ / 2</text><text x="470" y="90">ds</text><text x="442" y="145">|y|</text><text x="395" y="28">dS = 2π |y| ds</text><text x="609" y="211">x-axis</text></g></svg>
<figcaption>扇形面积来自角度所占整圆的比例；旋转条带的周长是2π|y|，宽度为曲线弧长ds而非dx。实际积分还必须排除重复扫过同一区域或曲面。</figcaption>
</figure>

单位圆上半圆x=cos t、y=sin t，0≤t≤π绕x轴已生成完整球面，S=2π∫₀^πsin t dt=4π。若拿整圈0≤t≤2π去积分，会从上下两半各生成一次同一球面而得到8π，属于重计。

圆心(0,1)、半径1的圆x=cos t、y=1+sin t绕x轴生成角环面，整圈除极少退化点外对应不同母线位置，S=2π∫₀^(2π)(1+sin t)dt=4π²。这里不能因“圆”字就随便取半圈；必须看曲面覆盖。可把该面积视为正环面的R→1⁺极限，避免直接引用要求旋转轴不穿曲线的版本而忽略相切边界。

源Task3b：x=t³−3t，y=3t²，0≤t≤1绕x轴。速度平方9(t²−1)²+36t²=9(t²+1)²，故速度3(t²+1)，S=18π∫₀¹(t⁴+t²)dt=48π/5。曲线在此区间的x单调，母线不重复，适合直接积分。

### 3. 极坐标是允许多种表示的坐标语言

把[r,θ]映射到(x,y)=(r cosθ,r sinθ)。r允许有向值时，[r,θ]=[r,θ+2kπ]=[−r,θ+(2k+1)π]。若反求坐标选择r≥0，则r=√(x²+y²)，θ按象限确定；原点角度不唯一。负r表示沿角θ对应射线的反方向，不能一边允许负r一边仍把r当非负距离。

单用arctan(y/x)会丢象限且x=0时无定义；应结合坐标符号或atan2。点(−1,1)可选[√2,3π/4]，也可选[−√2,−π/4]。两者各自配套，不能独立任取正负半径却不改角。

| 限制 | 直角坐标中的点集 |
| --- | --- |
| 1≤r≤2，0≤θ≤π/2 | 第一象限闭四分之一圆环 |
| −1≤r≤2，θ=π/4 | 端点(−1/√2,−1/√2)、(√2,√2)的线段 |
| r≤0，θ=π/3 | 方向4π/3的闭射线，含原点 |
| −π/4≤θ≤π/4，r任意实数 | 两对顶角区域｜y｜≤｜x｜ |
| 0≤r≤1，θ任意 | 闭单位圆盘 |

### 4. 方程互化：变形后检查原方程

基本替换x=r cosθ、y=r sinθ、r²=x²+y²。例r cosθ=1给x=1；r²cosθsinθ=3给xy=3；r²(cos²θ−sin²θ)=1给x²−y²=1。若乘了r，要检查原来r=0是否有解；若约掉r，可能丢失极点；若平方，要检查原符号与允许的有向半径。

r=4cosθ乘r得到(x−2)²+y²=4，圆心(2,0)、半径2。反向覆盖可取θ∈[−π/2,π/2]使r≥0；极点在端点取到，所以没有额外点。r=4sinθ对应圆心(0,2)、半径2。

r=1/(1−sinθ)中分母非负且不能为0，所以r>0；改成r=1+y，平方得x²=2y+1。此抛物线上y≥−1/2，因此1+y>0，反代不会引入负r分支。r=2/(sinθ−cosθ)则r可负，乘分母得到y−x=2，整条直线都能以合适的有向r表示。

### 平方的分支示例：r=1−2r cosθ

移项得r=1−2x，平方得x²+y²=(1−2x)²，即3(x−2/3)²−y²=1/3。如果本题允许有向r，则对这条双曲线每一点取r=1−2x（非零）、cosθ=x/r、sinθ=y/r，恒等式成立，因此两支都保留。如果额外规定r≥0，则须1−2x≥0，只有x≤1/3的左支。可见是否加符号限制取决于题设，不是所有平方后都一概删右支。

### 5. 极坐标面积：从小扇形到积分

对非负连续半径ρ(θ)，若角区间[a,b]对应的射线与径向区域不重复覆盖，扇形黎曼和给A=(1/2)∫ₐᵇρ²dθ。因扇形面积是πρ²·Δθ/(2π)=ρ²Δθ/2，系数1/2有明确来源。夹在外半径R和内半径r之间的区域面积是(1/2)∫(R²−r²)dθ，须先查R≥r≥0及交角。

允许有向r的方程也可在选对一次描迹区间后使用r²面积积分，但不能忽略实际扫过的射线。r=cosθ在[0,2π]把同一个圆描两遍，积分重计；r=1+cosθ则周期2π，任意长度2π的常规区间描心形线一遍。一个函数的周期不等于其平面轨迹最小重复区间，必须看(r cosθ,r sinθ)。

### 6. 极坐标弧长公式的严格代数来源

设r=r(θ)连续可导，x=r cosθ、y=r sinθ。求导x′=r′cosθ−r sinθ，y′=r′sinθ+r cosθ，平方相加时交叉项抵消，x′²+y′²=r′²+r²。故L=∫√(r²+r′²)dθ。它来自同一个参数弧长公式，对负r也成立，仍按重复次数计长。

对r=a(1+cosθ)、a>0，速度为2a|cos(θ/2)|。区间[−π,π]上可去绝对值；[0,2π]上必须在π处分段，但两者都只描一遍，周长都为8a。只有参数跨度4π（或其他重复两圈的区间）才把它累加成16a。

### 7. 看清相邻两拱与重复描迹

源例x=2t−sin2t、y=2sin²t满足x(t+π)=x(t)+2π、y(t+π)=y(t)。因此[0,2π]产生左右相邻两拱，长16，而不是在同一拱上走两遍。数值结果翻倍的原因可以是不同曲段相加，也可以是重复覆盖，几何解释不能混淆。

### 源图页辅助定位

## 保留原顺序的四组例题

<div class="worked-example" markdown="1">
<div class="example-label">例1 · x=2t−sin2t，y=2sin²t，0≤t≤π的弧长。</div>

<details class="deep-dive" markdown="1">
<summary>逐步解答与独立检查</summary>

①x′=2−2cos2t，y′=2sin2t。②平方和4[(1−cos2t)²+sin²2t]=8(1−cos2t)=16sin²t。③本区间sin t≥0，所以速度4sin t。④L=4[−cos t]₀^π=8。独立几何检查：置u=2t，变为单位摆线一拱，已知可同样从速度2sin(u/2)积分得8。扩展到2π是相邻第二拱，总长16，不是重复同一轨迹。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例2 · 星形线x=2cos³t，y=2sin³t，0≤t≤π/2的弧长。</div>

<details class="deep-dive" markdown="1">
<summary>逐步解答与独立检查</summary>

①x′=−6cos²t sin t，y′=6sin²t cos t。②平方和36sin²t cos²t。③第一象限速度6sin t cos t=3sin2t。④L=∫₀^(π/2)3sin2t dt=3。四个对称象限合计12；这个四倍来自四段不同曲线，不是把第一象限重复积分。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例3 · r=4cosθ的直角坐标形式与围成面积。</div>

<details class="deep-dive" markdown="1">
<summary>逐步解答与独立检查</summary>

①乘r得r²=4r cosθ，即(x−2)²+y²=4。②取−π/2≤θ≤π/2，r≥0，按射线扫过圆内部一次。③A=(1/2)∫16cos²θ dθ=8·π/2=4π。④圆心(2,0)、半径2的面积π·2²=4π独立验证。若直接取0到2π，则同圆描两遍，结果会重计。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例4 · r=a(1+cosθ)，a>0，−π≤θ≤π的周长。</div>

<details class="deep-dive" markdown="1">
<summary>逐步解答与独立检查</summary>

①r′=−a sinθ，r²+r′²=a²(2+2cosθ)=4a²cos²(θ/2)。②因θ/2∈[−π/2,π/2]，速度2a cos(θ/2)。③L=4a[sin(θ/2)]₋π^π=8a。④若改成0到2π，在π处分段去绝对值，得到4a+4a=8a，同样是一圈；旧稿说该区间两遍16a已纠正。

</details>

</div>

## 计算流程

1. 明确求弧长、平面面积还是侧曲面面积。
2. 先检查参数范围与轨迹/曲面是否重复覆盖。
3. 求速度平方并化简，开根号后依据区间去绝对值。
4. 旋转题确定到指定轴的非负距离，极面积题确定内外半径。
5. 互化后检查零点、分母、平方符号及有向r约定。
6. 用独立几何公式、换参数或代回验证最终值。
