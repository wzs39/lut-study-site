# 工程数学旧习题ID独立对应审阅

2026-11-29。仅审阅62/80共22条，不修改任何ID清单或别名。

## 方法与结论

先从git基线 `cf2613e859eb8b1e77a3eb1f67846debfa204c7c` 独立读取content/62.json与80.json，按practice有序列表取旧题；再从当前content按讲次、候选序号读取`.qa .q`题干。22条均与review文件所记旧题/当前题相符。去掉当前题头“练习N ·”并忽略HTML排版空白后，数学题干逐字符一致，非仅凭序号或主题猜测。

**可证明对应22条；不能确定0条。** 可供ID迁移执行者逐条采纳；本文件不是自动映射实现。解答纠错与详解增加不等于题目身份变化。

## 逐条结论

|旧ID|当前候选ID|判定与独立证据|
|---|---|---|
|`62/t1-preliminaries-functions/practice-1`|`62/t1-preliminaries-functions/question-1`|确认同题。循环数0.4545…与最简分数目标完全一致；5/11。|
|`62/t1-preliminaries-functions/practice-2`|`62/t1-preliminaries-functions/question-2`|确认同题。不等式|x−1|≥2、区间输出均一致；端点−1与3未变。|
|`62/t1-preliminaries-functions/practice-3`|`62/t1-preliminaries-functions/question-3`|确认同题。根式与分母两项及求定义域目标一致；排除1的条件未变。|
|`62/t1-preliminaries-functions/practice-4`|`62/t1-preliminaries-functions/question-4`|确认同题。两个函数及奇偶判断、g定义域提示均一致。|
|`62/t1-preliminaries-functions/practice-5`|`62/t1-preliminaries-functions/question-5`|确认同题。同一圆方程与圆心/半径目标均一致。|
|`62/t1-preliminaries-functions/practice-6`|`62/t1-preliminaries-functions/question-6`|确认同题。同一除式/被除式及实域立方和分解两项任务均一致。|
|`62/t2-limits-continuity/practice-1`|`62/t2-limits-continuity/question-1`|确认同题。同一x→3方向、多项式与求极限任务；正确4，源算术纠错未改题。|
|`62/t2-limits-continuity/practice-2`|`62/t2-limits-continuity/question-2`|确认同题。同一x→−2、分式与极限；约分求0不改变题。|
|`62/t2-limits-continuity/practice-3`|`62/t2-limits-continuity/question-3`|确认同题。同一x→2、两分式之和及理由要求；左右±∞分析仅补答案。|
|`62/t2-limits-continuity/practice-4`|`62/t2-limits-continuity/question-4`|确认同题。同一有理函数、全部渐近线与−3右极限要求；条件未改。|
|`62/t2-limits-continuity/practice-5`|`62/t2-limits-continuity/question-5`|确认同题。同一分段定义、f(2)=3和修补要求，非后续新增参数a题。|
|`62/t2-limits-continuity/practice-6`|`62/t2-limits-continuity/question-6`|确认同题。同一x³+x−3、[1,2]和至少一根目标；唯一性扩展不变更原问题。|
|`80/ch1-parametric-curves/practice-1`|`80/ch1-parametric-curves/question-1`|确认同题。同一cos2t/sin2t、0≤t≤π及简单闭曲线判断；答案澄清参数化与轨迹无换题。|
|`80/ch1-parametric-curves/practice-2`|`80/ch1-parametric-curves/question-2`|确认同题。同一t²/t⁴−2与全实数参数域；范围补全属解答。|
|`80/ch1-parametric-curves/practice-3`|`80/ch1-parametric-curves/question-3`|确认同题。同一eᵗcos t/eᵗsin t、π/4和切线斜率问题；竖直线解释属答案。|
|`80/ch1-parametric-curves/practice-4`|`80/ch1-parametric-curves/question-4`|确认同题。同一t²−2t/t³−3t及水平/竖直参数判断；t=1斜率3为答案完善，不是更换数学任务。|
|`80/ch1-parametric-curves/practice-5`|`80/ch1-parametric-curves/question-5`|确认同题。同一a(t−sin t)/a(1−cos t)及t=π切线。答案采用物理半径a>0，与旧“摆线”上下文一致，题干未添加新假设。若将a理解任意实参数则a=0需额外分支；当前同题映射仍可证明。|
|`80/ch1-arc-polar/practice-1`|`80/ch1-arc-polar/question-1`|确认同题。同一(t²,t³)、[0,1]与弧长目标。|
|`80/ch1-arc-polar/practice-2`|`80/ch1-arc-polar/question-2`|确认同题。同一渐开线表达式、[0,π/2]与弧长目标。|
|`80/ch1-arc-polar/practice-3`|`80/ch1-arc-polar/question-3`|确认同题。同一y=x²、[0,1]、绕x轴及只要求积分式；答案新增可选闭式不变更题。|
|`80/ch1-arc-polar/practice-4`|`80/ch1-arc-polar/question-4`|确认同题。同一r=2sinθ与化直角坐标/识别曲线目标。|
|`80/ch1-arc-polar/practice-5`|`80/ch1-arc-polar/question-5`|确认同题。同一r=1+sinθ与围成面积目标。|

## 仅答案纠正的另一题

按主智能体指令，已只修80/ch2-cyl-spherical中第一批自编题“求点(−1,1,√2)的一组柱坐标和球坐标。”的解答末句，由错误(2,3π/4,π/4)改成按本课[ρ,φ,θ]顺序的[2,π/4,3π/4]；题干、位置、属性和ID保持。代回得到(−1,1,√2)。此题不属于上述22条legacy未确认项。已通知practice_site_audit。

## 边界

本轮只审核身份对应，不代表两门课程全部旧答案均数学正确。确认映射不能把原答题完成状态当成已掌握修正后的解析。暂未全文重写导数/柱球坐标讲；下一批实施前要重新读取已迁移最新内容，保留明确ID。
