# 稳定习题身份与旧记录兼容

2026-11-29实施记录。初始身份迁移阶段只修改源脚本、build.py、身份数据清单与必要测试；后续整合已重建全站生成文件，验收结果见下文。

## 已实现

- data/practice-identities.json是持久身份源，当前138讲823个可识别练习单元，每讲question-N是冻结的不透明身份，不是当前显示序号。新题即使插在前面，也只能分配该讲从未使用的更大token；绝不重号或重建覆盖清单。
- build.py以标准库HTMLParser读取题干，选择规则与practice.js一致：直接.qa、列表直接li，再回退details或整个板块。构建前按完整归一化题干和清单逐项匹配；未知题、重复匹配、重复ID、失踪但未退役的条目直接失败，不根据新顺序猜身份。
- 构建产出的learning catalogue包含当前题序与持久ID。practice.js依据清单匹配、使用question-N锚点；错题本显示当前题序，持久链接不随插题变化。缺少清单或存在歧义时停止该题标记，不退回index编号。
- 删除题时清单条目设active=false，保留ID和旧别名；未来同题重新出现可按明确审阅重新启用。题干重写需在同题语义核对后更新prompt或添加prompt_aliases；重题需在HTML上显式指定data-practice-key，不能靠位置区分。

## HEAD核验与迁移

基准为git HEAD cf2613e859eb8b1e77a3eb1f67846debfa204c7c，读取原content后按旧前端规则提取688个旧可标记单元；不是从中途804单元快照推测。

- 651条同讲次同旧位置、唯一且精确归一化题干一致，建立旧practice-N到新question-N别名。
- 另35条依据独立审阅确认：Python13条见docs/python-practice-legacy-review.md，工程数学22条见docs/engineering-practice-legacy-review.md；清单逐条legacy_review记录依据路径，legacy_prompts记录从HEAD取得的旧实际保存题干。
- 合计686条已确认别名。data/practice-legacy-review.json保留35条后审阅确认的双侧证据，仅2条未确认：30352/ch12-not-open/practice-1及30352/appendix-course-map/practice-3，均涉及资料状态/任务变化，不能因旧位置相同继承完成状态。
- 运行时还要求旧记录保存的题干（只归一化空白）与对应HEAD证据一致。即使旧ID存在别名，若实际浏览器题干不一致，也不复制；这防止用户记录来自其他旧版本时被强行绑定。没有保存题干的旧记录也保持未确认，允许继续导出。
- 迁移仅复制确认记录到稳定ID，**不删除原practice-N记录**。新旧均保留状态、收藏、题干、时间戳；稳定记录更新后不会被更旧的legacy覆盖，导入较新legacy时按时间戳更新确认对应题。
- v1 schema与lut-learning-v1存储键保持兼容，校验允许practice-N和question-N。首次写入前将原始存储字符串一次性保存为lut-learning-before-practice-ids-v1，此后不覆盖；备份写入失败则不覆盖源存储，只在内存保留本次变更并沿用保存失败提示。store导入字符串上限为8,000,000个JS UTF-16代码单元；study.js对File.size仅作8,000,000×4字节的最坏UTF-8预检，再由store按字符串长度严格校验，避免中文备份按字节数被提前误拒。
- 导出包含旧记录与新记录，导入两类ID均可。导入上限从2,000,000提高到8,000,000字符，以容纳完整保留新旧记录的备份；有大于旧上限的往返测试。
- 错题本隐藏已确认且已复制的legacy重复展示；未确认记录保留题干与状态，显示“旧记录对应关系待确认”，不提供可能错绑的新题链接。已退役稳定记录同样保留显示，不捏造当前位置。

## 修改范围

build.py；assets/practice-identity.js、practice.js、study-store.js、study.js；data/practice-identities.json、practice-legacy-review.json；tests/test_practice_identity.py、practice-identity.test.cjs、browser_practice_identity.py及browser_smoke.py稳定锚点断言。

按主线程请求，同步令fix_assets补全相对href=examples/的课程页前缀；合订本保持原路径，并测试外链不受影响。

## 实际验证与验收边界

- 定向Python测试5项：题目选择/回退、插题重排与退役、重复题干拒绝及显式键、全量清单覆盖与别名唯一、下载链接前缀。
- JS迁移与已有store测试覆盖：插入新题不改旧ID、真实HEAD课程ID/题干格式的代表性旧记录复制、原记录保留、原始快照不可变、导入导出、较新legacy冲突、未确认映射、旧ID同名但历史题干不同不迁移、备份写入失败、超过旧2MB上限的完整往返。未读取用户真实浏览器数据；测试为符合真实旧schema的构造记录。
- 使用独立无用户profile的Chromium，比较全138讲823题浏览器DOM提取结果与Python解析器：零差异。
- 隔离Chromium使用真实生成的数字导览讲义与首页（阻断旧bundle后注入当前源JS），以HEAD中的真实旧题干构造旧schema记录：通过真实讲义页面验证前置插题后的稳定ID、状态迁移、旧记录保留和一次性快照；通过真实首页错题本验证确认旧记录只显示稳定题目链接，未确认状态任务保留但不误跳。随后通过首页真实文件input导入UTF-8编码超过2,000,000字节的中文备份并确认成功、落盘800题状态。测试文件由测试代码构造，未读取真实用户profile或浏览器个人数据。
- 全站构建与`python build.py --check`已通过；29项Python测试、16项JS测试及完整`browser_smoke.py`均通过。隔离Chromium真实文件选择器导入超过2 MB的UTF-8中文备份成功，且仍保留旧`practice-N`记录供回查。GitHub Actions云端验收将在本次推送后运行。

## 仍需人工处理

上述两条状态题保持未确认；任何实际用户记录若题干不匹配HEAD证据，同样不自动映射。需用户或内容维护者确认其具体语义，不能通过位置或相似词自动合并。将来编辑内容必须同步维护身份清单并测试，不能重新生成按序号覆盖。
