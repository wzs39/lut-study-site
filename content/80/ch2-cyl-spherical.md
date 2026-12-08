---
id: 80/ch2-cyl-spherical
course_id: '80'
slug: ch2-cyl-spherical
chapter: 第 2 章 空间坐标与矩阵
order: 3
archetype: stem
quality: migrated
title: 第 2 章 · 柱坐标与球坐标
subtitle: Cylindrical and Spherical Coordinates
tldr: 先修：平面极坐标、三角函数和三维直角坐标
prerequisites:
- 先修：平面极坐标、三角函数和三维直角坐标。目标是能从几何分解推出坐标转换，明确角度范围与坐标奇点，再识别柱面、锥面和球面。重点不是把公式互抄，而是防止象限、原点及平方所带来的多余分
outcomes:
- 往返转换点坐标，并用距离平方自检。
- 识别柱坐标面、旋转面及球坐标曲面。
- 从原式保留非负半径、符号与原点分支。
- 根据真实对称性选坐标，而非只凭中心对称。
exam_points:
- tier: warn
  title: θ=arctan(y/x)
  detail: 用atan2并看象限；轴上角不唯一
- tier: warn
  title: tanφ=r/z
  detail: z=0时失效；用φ=atan2(r,z)或acos(z/ρ)
- tier: warn
  title: 平方z=2r
  detail: 保留z≥0，只取上锥
- tier: warn
  title: 除以ρ
  detail: 先讨论ρ=0；原点的角表示不唯一
- tier: warn
  title: 写成“中心对称就用球坐标”
  detail: 中心对称不足以推出旋转对称
- tier: warn
  title: 将二维圆直接称空间圆柱
  detail: 缺z的限制意味着沿z方向无限延伸
practice:
- id: q1
  prompt: 把点 (2, −2, 3) 化为柱坐标与球坐标。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: r=√8=2√2，θ=−π/4（或7π/4），z=3。ρ=√17，φ=acos(3/√17)，θ同前。代回得x=r cosθ=2、y=r sinθ=−2、z=3；且r²+z²=8+9=17。
- id: q2
  prompt: 把柱坐标 [3, π/6, 4] 化为直角坐标与球坐标。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: x=3√3/2，y=3/2，z=4。ρ=√(9+16)=5；φ=acos(4/5)，θ=π/6。检查ρsinφ=3、ρcosφ=4，且角在约定范围。
- id: q3
  prompt: 识别柱坐标方程 z = 2r 所代表的曲面。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 保持原式可见z≥0。非原点时除以z或按r/z定义，半顶角满足tanα=r/z=1/2。直角方程z²=4(x²+y²)还需要z≥0，所以是上半圆锥并含原点，不是双锥。球坐标为φ=atan(1/2)，ρ≥0；原点包含。
- id: q4
  prompt: 识别球坐标方程 ρ sin φ = 2 所代表的曲面。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 由柱球转换ρsinφ=r，得r=2，再平方x²+y²=4。是z轴为中心轴、半径2的无限圆柱面；z不受约束。x=2、y=0、任意z可作样本核验。
- id: q5
  prompt: 把 x² + y² = 4z 写成球坐标方程。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 代换得ρ²sin²φ=4ρcosφ。保留未约形式可明确包含ρ=0的原点；非原点才除ρ，得ρsin²φ=4cosφ，且非负ρ要求有效点cosφ≥0。对0<φ<π/2可写ρ=4cosφ/sin²φ；φ=0只有ρ=0顶点，φ=π/2无非原点解。该曲面是向上旋转抛物面，不可把除ρ后的式误说成排除顶点。
- id: q6
  prompt: 求点(−1,1,√2)的一组柱坐标和球坐标。
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: 柱坐标r=√2，θ=3π/4，z=√2。ρ=2，cosφ=√2/2，φ=π/4；按[ρ,φ,θ]顺序是[2,π/4,3π/4]。代回得(−1,1,√2)，验证角的排列。
- id: q7
  prompt: φ=π/3表示什么？
  hint: 结合本讲核心定义与例题步骤逐步作答。
  answer: z=ρcosφ=ρ/2，r=ρsinφ=√3ρ/2，因此z=r/√3且z≥0。是以+z轴为轴的上半圆锥（含原点），不是平方后出现的双锥。方向角可用半顶角α满足tanα=r/z=√3，故α=π/3。
glossary:
- en: cylindrical coordinates
  zh: 柱坐标[r,θ,z]
  note: r到z轴的距离；θ为方位角
- en: spherical coordinates
  zh: 球坐标[ρ,φ,θ]
  note: 本讲顺序；ρ到原点，φ从+z量
- en: inclination φ
  zh: 倾角φ
  note: 范围[0,π]
- en: azimuth θ
  zh: 方位角θ
  note: 绕z轴旋转；轴上不唯一
- en: coordinate singularity
  zh: 坐标奇点
  note: 原点、轴上或球坐标极角端点处角度退化
- en: cylindrical surface
  zh: 圆柱面
  note: 如x²+(y−2)²=4，与z无关
- en: cone
  zh: 圆锥面
  note: 平方等式可能含两个锥，附符号条件可选一支
sources:
- file: Topic 2/EMII_Week2_Lecture1.pdf
  pages: 2–3
  note: 柱坐标、投影、距离恒等式
- file: 同上
  pages: 4–5
  note: 三种柱坐标曲面
- file: 同上
  pages: 6–7
  note: 点互化与球面/圆柱
- file: 同上
  pages: 8–10
  note: 球坐标定义、角度范围和转换
- file: 同上
  pages: 11–13
  note: 偏心球和坐标计算
- file: 同上
  pages: 14–15
  note: 球面与双锥
---

### 1. 坐标约定与唯一性

直角坐标记(x,y,z)。柱坐标写[r,θ,z]，取r≥0、θ按2π周期计；r是点到z轴的水平距离，z可正、零或负。球坐标本讲固定写[ρ,φ,θ]：ρ≥0为到原点距离，φ∈[0,π]从+z轴量下，θ为xy平面内自+x轴逆时针的方位角。不同教材也有交换两角的记法，本讲不混用。

当r>0时θ确定到模2π；z轴上r=0，θ任意。球坐标ρ=0时代表原点，φ和θ都不确定；在非原点z轴上φ为0或π、θ任意。非唯一的是坐标表示，不是空间点本身。坐标图和球/柱方程应按ρ、r的允许范围理解。

<figure class="diagram">
<svg aria-label="空间点P的柱坐标投影到xy平面为Q；水平距离r、竖直高度z和空间距离ρ组成直角三角形，角θ在平面内，角φ从正z轴量起" role="img" style="max-width:100%;height:auto" viewbox="0 0 640 320" xmlns="http://www.w3.org/2000/svg"><rect fill="var(--surface-alt)" height="320" width="640"></rect><g fill="none" stroke="#334155" stroke-width="2"><path d="M65 250H410 M95 270V40 M95 250L340 250 M95 250L250 160 M250 160V65"></path><path d="M95 250L250 65" stroke="#2563eb" stroke-width="4"></path><path d="M250 160L250 65" stroke="#0f766e" stroke-width="3"></path><path d="M95 250L250 160" stroke="#9333ea" stroke-width="3"></path><path d="M205 250 A38 38 0 0 0 184 225" stroke="#9333ea"></path><path d="M230 113 A55 55 0 0 1 250 120" stroke="#be123c"></path></g><g fill="var(--ink)" font-size="16"><circle cx="250" cy="65" fill="var(--ink)" r="5"></circle><circle cx="250" cy="160" fill="var(--ink)" r="5"></circle><text x="259" y="61">P=(x,y,z)</text><text x="256" y="178">Q=(x,y,0)</text><text x="167" y="257">r=ρ sinφ</text><text x="258" y="115">z=ρ cosφ</text><text x="145" y="212">ρ</text><text x="198" y="239">θ</text><text x="218" y="124">φ</text><text x="396" y="270">x</text><text x="82" y="51">z</text><text x="327" y="165">y</text></g></svg>
<figcaption>柱坐标先投影到xy平面；球坐标先分解竖直与水平分量。公式x=ρsinφcosθ、y=ρsinφsinθ、z=ρcosφ由图中两个直角三角形逐步得到。</figcaption>
</figure>

### 2. 柱坐标由平面极坐标推出

把点P向xy平面正投影为Q。平面极坐标给x=r cosθ、y=r sinθ；高度保持z。由勾股，r=√(x²+y²)，点到原点的三维距离ρ满足ρ²=r²+z²=x²+y²+z²。逆算θ用atan2(y,x)并依约定归一化；x=y=0时方位角不确定。

| 柱坐标固定量 | 曲面 | 需注意 |
| --- | --- | --- |
| r=c≥0 | 半径c的同轴圆柱面 | c=0退化为z轴 |
| θ=θ₀ | 包含z轴、方位固定的半平面 | 边界z轴与角度重复表示 |
| z=c | 水平平面 | c可正负 |

旋转对称的曲面常简化为r、z关系：z=r²是向上旋转抛物面；z=x等价z=r cosθ，是平面；z²=r²描述上下两个锥面。但若原式z=2r，则z≥0且只为上锥。方程改写/平方后不能忘掉原符号范围。

### 3. 球坐标变换从两个直角三角形得到

在包含点和z轴的竖直截面中，ρ为斜边，竖直分量z=ρcosφ，水平投影长度r=ρsinφ（在φ∈[0,π]，sinφ≥0）。再按方位θ分解水平分量，得x=ρsinφcosθ、y=ρsinφsinθ。逆式ρ=√(x²+y²+z²)；若ρ>0，φ=arccos(z/ρ)=atan2(r,z)取[0,π]；θ=atan2(y,x)。在轴和原点按前述约定处理非唯一角。

**代数验算与球面**

x²+y²+z²=ρ²(sin²φ(cos²θ+sin²θ)+cos²φ)=ρ²。故ρ=c表示以原点为心、半径c的球面（c≥0）；r²+z²=c²与之相同。若球心沿z轴平移，(x²+y²+(z−a)²=R²)化为ρ²−2aρcosφ+a²=R²；它不是除非R²=a²才可约为ρ=2a cosφ。

### 4. 三维标准曲面的点集判读

z=r²等价z=x²+y²，顶点(0,0,0)、向上开口；z=rcosθ等价z=x，为通过y轴的斜平面。z²=4r²有上、下两锥；加条件z≥0则只留上锥。半顶角α从+z轴量，tanα=r/z=1/2。

柱式r=4sinθ乘r后成r²=4r sinθ，代换x²+y²=4y并配方为x²+(y−2)²=4。在三维不含z的限制，所以不是单个圆，而是沿z轴无限延伸、轴心(0,2,z)、半径2的圆柱面。若方程依赖方位角θ，需同时记住r≥0并按角区间核对是否表示全部或部分曲面。

### 5. 球面方程中的乘ρ、约ρ与原点

原式ρ=2sinφ sinθ乘ρ后成为ρ²=2y，配方为x²+(y−1)²+z²=1，是球心(0,1,0)、半径1的球。乘ρ不会改变非负ρ下的点集；原点属于原球，并存在满足原方程的球坐标表示（如φ=0），但不是任意角三元组都满足，因为原点处角不唯一。

球x²+(z−1)²+y²=1同样展开ρ²=2ρcosφ。可写ρ=2cosφ并同时标明0≤φ≤π/2；该范围使ρ非负，边缘φ=π/2给ρ=0。对一般偏心球，保留ρ²−2aρcosφ+a²=R²通常比非法除ρ安全。

<figure class="diagram">
<svg aria-label="子午截面对比：方程z=2r只描述上半圆锥；平方方程z平方等于4r平方还包含虚线所示下半锥" role="img" style="max-width:100%;height:auto" viewbox="0 0 650 255" xmlns="http://www.w3.org/2000/svg"><rect fill="var(--surface-alt)" height="255" width="650"></rect><g fill="none" stroke="var(--muted)"><path d="M40 125H300 M170 230V20 M350 125H620 M485 230V20"></path></g><g stroke="#2563eb" stroke-width="4"><path d="M170 125L230 25 M170 125L230 225" stroke-dasharray="7 5"></path><path d="M485 125L545 25 M485 125L545 225"></path></g><g stroke="#0f766e" stroke-width="5"><path d="M170 125L230 25"></path><path d="M485 125L545 25"></path></g><g fill="var(--ink)" font-size="15"><text x="74" y="28">原式 z=2r</text><text x="382" y="28">平方后 z²=4r²</text><text x="49" y="247">实线：原式的上锥</text><text x="365" y="247">虚线：平方额外加入下锥</text><text x="176" y="118">O</text></g></svg>
<figcaption>将非负水平距离r消去并平方时，必须保留原式z≥0；否则会多出一支。相应球坐标只有φ=arctan(1/2)，不是两个半锥角。</figcaption>
</figure>

判断“方程代表曲面”时按空间点集理解：每个满足点至少有一组允许角表示即可；在原点等奇点处不要求所有等价角表示都逐一满足同一坐标三元组方程。若问题要求描述坐标三元组集合，则必须保留被约去的ρ=0分支及角条件。

### 6. 由对称性选择，但不要过度概括

绕z轴旋转对称（方程只通过x²+y²出现）适合柱坐标；到原点距离恒定或过原点的径向锥常适合球坐标；坐标面平行边界适合直角坐标。仅“关于原点中心对称”不代表球对称，例如椭球x²+2y²+3z²=1中心对称但在球坐标仍依赖两角。

固定θ的半平面、固定φ的圆锥面等坐标面在一般位置互相正交；但轴上、原点和球极φ=0、π处角度坐标退化，不能把正则坐标面正交说成处处光滑、处处可唯一取法向。

### 7. 源材料的角度与平方边界

源页将双锥写φ=±π/4，与本讲φ∈[0,π]约定不相容；应为φ=π/4和3π/4。源页Task 2b为x²+y²+(z−a)²=1，得到ρ²−2aρcosφ=1−a²；仅a=1时右端为0，才能进一步约成ρ=2cosφ（并取有效角范围）。

源Task 2a的两个单位球分别为ρ²=2ρsinφcosθ及ρ²=2ρcosφ。原点由ρ=0一支包含；将ρ约去只在ρ>0局部合法，完整几何方程应写出原点分支或说明通过对应极角延续。

## 四组例题：转换、识别和复核

<div class="worked-example" markdown="1">
<div class="example-label">例1（原Lecture1文件p6）：将P=(1,1,2)化为柱坐标，并将[2,π/3,1]化为直角坐标。</div>

<details class="deep-dive" markdown="1">
<summary>提示、逐步解析与检查</summary>

第一点r=√2、θ=π/4、z=2，故[√2,π/4,2]。第二点x=2cosπ/3=1，y=2sinπ/3=√3，z=1，故(1,√3,1)。回代平面半径x²+y²=4及高度，分别确认正确。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例2（原Lecture1文件p11–p13）：识别ρ=2sinφsinθ；再转换[8,π/3,π/6]。</div>

<details class="deep-dive" markdown="1">
<summary>提示、逐步解析与检查</summary>

当ρ>0时乘ρ得ρ²=2ρsinφsinθ=2y，因此(x²)+(y−1)²+z²=1，球心(0,1,0)、半径1。原点也属于球；确有φ=0等一组坐标满足原式，但在坐标奇点不主张任意角组合都满足。第二点x=8·(√3/2)(√3/2)=6，y=8·(√3/2)(1/2)=2√3，z=4；柱坐标[4√3,π/6,4]。范数36+12+16=64=8²。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例3（原Lecture1文件p14–p15）：球面与双锥的球坐标表达及角范围。</div>

<details class="deep-dive" markdown="1">
<summary>提示、逐步解析与检查</summary>

球x²+y²+(z−1)²=1展开ρ²=2ρcosφ，点集可写ρ=2cosφ、0≤φ≤π/2；ρ=0包含原点。双锥z²=x²+y²化为ρ²cos²φ=ρ²sin²φ。非原点除ρ²得cos²φ=sin²φ，φ=π/4或3π/4；ρ=0的顶点也满足原式。源页“±π/4”不能按本课规范直接抄写。

</details>

</div>

<div class="worked-example" markdown="1">
<div class="example-label">例4 · 柱/球坐标两路识别同一个偏心球。</div>

<details class="deep-dive" markdown="1">
<summary>提示、逐步解析与检查</summary>

柱式r²+z²=2z，配方得r²+(z−1)²=1。换直角坐标即x²+y²+(z−1)²=1；换球坐标为ρ²=2ρcosφ，非原点支ρ=2cosφ且0≤φ≤π/2。中心(0,0,1)、半径1；原点和北半轴切点均代入验证。

</details>

</div>

## 坐标转换步骤

1. 先声明所用角顺序与取值范围。
2. 柱坐标先算r，再按象限求θ；球坐标先算ρ，再求φ和θ。
3. 反算θ用atan2(y,x)；反算φ用atan2(r,z)，并检查轴/原点。
4. 曲面识别先转换，配方后核对中心、半径、轴和方向。
5. 若平方或除ρ，逐一检查被改变的符号和ρ=0。
6. 代回原坐标和距离不变量验证答案。
