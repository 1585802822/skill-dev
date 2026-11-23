# 「搭建知识体系」方法论的溯源、不足与优化

> **定位**：本文件是 `evidence.md` 的完整考证底稿，含研究方法、核验记录与完整文献。日常回答看 `evidence.md` 即可；用户追问出处、证据细节或要求验证时再读本文件。
> 研究对象：小红书「一檬的思维笔记」（号 4141216740）两篇笔记共 14 张图。
> 研究方式：25 个来源抓取 + 一手文献引文核对 + 对争议论断的对抗式核验（17 次投票）。
> 日期：2026-10-31
> 证据分级：**高** = 同行评审或多源一手文献一致；**中** = 有实证但存在异质性/边界；**低** = 轶事、转述或分析性推断，无一手实证。

---

## 一、结论速览

1. 这套方法论的**流程骨架是合理的经验总结**（定领域→搭框架→集信息→输出），但**关键"科学依据"有一处硬伤**：被当作核心依据的"学习金字塔 5%/10%/20%/30%/50%/75%/90%"是已被学术界定性的**伪科学数字**，与 Edgar Dale 无关，无任何研究支持。
2. "费曼 12 个问题"**不是费曼原话**，而是数学家 Gian-Carlo Rota 在 1996 年演讲中转述的轶事；"12"也不是魔法数字。
3. "教别人留存 90%"把真实效应**夸大了约一个数量级**：以教促学的合并效应量约 0.17~0.35，属小到中等。
4. "确定性×复杂度四象限"借自复杂性科学的 Stacey 矩阵 / Cynefin 框架，但**轴被改错**（原轴是"共识度×确定性"），且丢掉了"混沌/无序"域与"动态漂移"的边界条件。
5. 最大的**结构性缺漏**：整套方法只覆盖"获取→整理→输出"，**没有"巩固"与"检索"环节**。而学习科学中证据最强的两项技术恰恰是检索练习与间隔重复（Dunlosky 2013 十项技术评级中唯二"高效用"）。
6. "别人 5 年你 1 年"没有任何实证支持；项目制学习的真实效应是中等（SMD≈0.44），大学阶段仅 0.12。

---

## 二、理论溯源表

| 笔记中的说法 | 真实来源 / 学术对应 | 证据强度 | 关键差异 |
|---|---|---|---|
| 学习金字塔：听讲 5%、阅读 10%、声音/图片 20%、演示 30%、小组讨论 50%、实际演练 75%、教别人 90% | **民俗数字，非研究结论**。1913–1922 年已出现类似民间格言；1967 年 Mobil Oil 员工 D. G. Treichler 在《Film and Audio-Visual Communication》发表"标准版"，未引用任何研究；常被归因的 NTL 研究所承认"找不到原始研究"；与 Edgar Dale 1946 年"经验之锥"（Cone of Experience，**无任何数字、明确说不是层级**）被人为嫁接 | **高**（Subramony et al. 2014；Masters 2013/2020；Lalley & Miller 2007；Thalheimer 2006 全部一致） | 金字塔**排序方向**（主动>被动）有部分实证支持（ICAP 模型、Freeman 2014 元分析），但**具体百分比是虚构的**，且整齐的十进制阶梯本身就不符合真实实验数据的形态 |
| "费曼心法：时刻保持 12 个最想解决的问题" | 数学家 **Gian-Carlo Rota** 1996-04-20 在 MIT Rotafest 演讲《Ten Lessons I Wish I Had Been Taught》第 7 课 "Use the Feynman method" 中的**转述**："Richard Feynman was fond of giving the following advice…"；文中未给出费曼的任何一手文献 | **低-中**（归属链清楚，但属轶事；Hamming《You and Your Research》有"常备 10–20 个重要问题"的独立旁证） | ① 不是费曼原话；② 原始语境是**数学研究**，不是通用学习法；③ "12"非魔法数字（zettelkasten.de、Ness Labs 均主张数量灵活，5 个即可） |
| 4 种方法找 12 个问题：复盘回顾 / 经典书籍目录 / 问答网站 / what-how-why | **现代再加工，不可归因费曼**。what-how-why 对应 5W1H 与 Kipling"六诚实的仆人"；"追问为什么"接近 **elaborative interrogation**（Dunlosky 评级：中等效用） | **低**（组合方式为作者自创） | 方法本身可用，但没有任何研究验证"恰好 12 个"或"恰好这 4 种找法" |
| 5 类信息源：学术资源 / 请教高手 / 主动搜索 / 论坛社群 / 实践经验 | 经验分类，无对应理论；"以项目带学习"对应**项目制学习（PBL）** | **中**（PBL 有元分析） | PBL 合并效应 SMD=0.441（66 篇、190 个效应量）；但**大学阶段仅 0.116**，北美样本不显著（0.061），9–18 周效果最好（0.673），超过 18 周反而降到 0.300 |
| "教别人"效果最高（90%） | **以教促学（learning by teaching / protégé effect）** 真实存在，但效应小到中等：Ribosa & Duran 2022 元分析（23 篇、62 个比较）合并效应 **0.17**；且与"其他已知有效的学习干预"相比**不显著** | **中-高**（元分析）；但"90%"为**无来源虚构** | 关键边界：效果来自"**准备教**"而非"表演教"；闭卷、不看原材料的产出效果更好（生成效应）；教师/同伴反馈是必要条件 |
| 每周复盘 | **AAR（After Action Review，行动后回顾）**，源自美军训练体系；组织学习上可接到 SECI 模型的"外化"环节 | **中-低**（UCF 2005 学位论文：延迟的、开放式提问的 AAR 对高阶概念知识与程序性技能的保持/迁移有显著作用；但 AAR 本身长期未经系统检验，证据只有单一实验） | 复盘收益取决于**提问方式**（开放式引导 > 直接给答案）和**时机**（为保持/迁移服务）；对纯知识型学习的迁移证据较弱 |
| 定领域：身心/关系/工作/兴趣 + "现状圈 vs 目标圈"找落差 | 未找到学术出处。最接近的是教练业"生活平衡轮（Wheel of Life）"、Higgins 自我差异理论、Vygotsky 最近发展区——**均未被原文引用，属类比** | **低**（分析性推断） | 作为自我诊断工具可用，但"四领域"不是穷尽或互斥的分类 |
| 搭框架：确定性×复杂度 → 四类知识 → 四种图 | 最接近 **Stacey 矩阵**（原始两轴是"**共识度 agreement × 确定性 certainty**"，不是"复杂度"）与 **Cynefin 框架**（五域：clear/complicated/complex/chaotic/disorder） | **高**（有原始文献与权威综述） | ① 轴被改动；② 丢掉"混沌/无序"域；③ Stacey 本人后来与矩阵保持距离（"过度简化、不确定性会漂移"）；④ Cynefin 术语在 2003/2007/2014 多次演变，明确是**意义建构的启发式工具**，不是经过心理测量学验证的分类量表 |
| 四类知识分别用流程图/矩阵图/思维导图/概念图整理 | **图示推理（diagrammatic reasoning）**：Larkin & Simon 1987《Why a Diagram is (Sometimes) Worth Ten Thousand Words》——图与文字"信息等价但计算不等价"，图的优势在于位置索引、减少搜索、支持知觉推断 | **中**（理论依据存在） | ① 标题里的 "(Sometimes)" 就是边界：优势取决于**表征形式与任务算子是否匹配**；② Larkin & Simon **没有提出知识分类法**，也没有比较这四种图的学习效果；③ "按知识类型配图"是作者发明，无实证 |
| "双维度给知识分类" | **Anderson & Krathwohl 2001 修订版 Bloom 分类法**：知识维度（事实/概念/程序/**元认知**）× 认知过程（记忆/理解/应用/分析/评价/创造） | **高** | ① 修订版**明确放松了严格层级**，允许类别重叠；② 新增的"**元认知知识**"维度在笔记的四象限中完全缺失；③ 分类法原本是**教学目标与测评**工具，不是学习法 |
| "核心竞争力 = 系统 × 执行（方向+速度+强度）"，整合力/输出力/目标力 | **未检索到学术出处，属作者自创的比喻框架**。最接近的对应是目标设定理论（Locke & Latham）与执行四原则（4DX），但原文未引用，二者也不能推导出"乘法"关系 | **低**（无一手证据） | "乘法"隐喻无法操作化：没有定义如何测量"系统"，也没有说明为什么是乘法而非加法 |
| 12 款工具清单（飞书/Notion/obsidian…） | 产品推荐，非理论 | — | 名单会过时；"选最顺手而非最强大"的原则本身合理 |
| "行动圈 > 学习圈" | 未查到该术语的学术出处；思想接近 Kolb 经验学习圈与"做中学" | **低**（分析性推断） | 与 PBL 的实证边界相同：有效但中等，且依赖实施质量 |

---

## 三、不足与讹误清单（按严重度）

### P0 — 硬伤（会直接误导使用）

1. **学习金字塔百分比是伪科学**。这是整套方法论里唯一的"量化科学依据"，但它没有出处。沿用它会让整个体系的可信度受损，也会误导信息源选择（例如误以为"听讲=几乎无效"，从而放弃高质量的讲座与课程）。
2. **"教别人 90%"夸大约一个数量级**。真实效应 0.17~0.35（小到中等），且与"其他有效学习法"相比无优势。真正起作用的成分是"准备讲授时的检索与组织"，不是"讲"这个动作本身。
3. **"别人 5 年你 1 年"无实证支持**。PBL 效应量中等，大学阶段微弱；没有任何研究支持如此量级的时间压缩。
4. **费曼引文归属错误**。把 Rota 的转述当作费曼原话，是中文自媒体普遍存在的讹传（研究表明 Tiago Forte 等人还错误添加了"in an interview"）。
5. **四象限借用 Stacey/Cynefin 但改了轴、丢了域**。原框架的"确定性"指的是"因果是否可预测"，并包含混沌域与动态漂移；改造成"确定性×复杂度"后，既失去理论一致性，也失去"清晰域僵化会导致崩塌"这一关键警示。

### P1 — 结构性缺漏（比讹误更影响实际效果）

6. **缺"巩固"环节**：全流程从"收集"直接跳到"输出"，没有间隔重复、没有复习计划、没有遗忘曲线。而 Dunlosky 2013 对 10 种学习技术的系统评级中，唯二"高效用"的正是**练习测试**与**分散练习**。
7. **缺"检索调用"设计**：笔记中的"输出"（写博客、做课程）往往是**开着资料整理**。而研究表明，**无材料访问**的生成式输出效果更好（Ribosa & Duran 2022；2024 年闭卷概念图实验），"检索"本身就会改变记忆。
8. **缺"防囤积"机制**：工具→框架→收集的流程极易退化为"收藏家谬误"（collector's fallacy）。Dunlosky 把**重读、划重点**列为低效用——它们恰恰是"收藏式知识管理"的典型动作。修订版 Bloom 的研究也反复发现，学习活动过度集中在"再认/回忆"这种低阶目标上。
9. **缺元认知维度**：没有"我知道自己知道什么/不知道什么"的设计。学习者判断自己学得好不好，靠的是**当下流畅感**，而 Bjork 的研究明确指出"学习 ≠ 表现"——流畅感常常是误导。
10. **12 个问题是静态清单**：原文说的是"休眠状态（dormant）"，但 Rota 的语境是科学家脑中常备；笔记没有给出**外置、定期检视、随成长演化**的机制（zettelkasten.de 明确警告"记在脑子里会忘，应外置到工作流"）。Ness Labs 甚至建议 5 个就够。
11. **缺"修剪/淘汰"机制**：知识只进不出，没有归档、合并、删除的周期。Cynefin/Stacey 的教训是情境会漂移，静态分类会过期。
12. **缺"迁移"设计**：所有练习都在同一情境下重复（按 SOP 做、按框架填），而交错练习（interleaving）的证据显示**变化条件**才促进迁移。按"执行类→流程图"反复执行，可能优化了当下表现却牺牲了迁移。
13. **证据边界被抹平**：PBL、AAR、以教促学都有明确的调节变量（学段、时长、学科、班级规模、反馈方式），笔记一律表述为无条件有效。
14. **"系统×执行"的乘法隐喻无实证**，且"系统"无法测量，导致无法验证、无法改进。

### P2 — 表述与结构问题

15. 整齐的十进制阶梯（10/20/30…）本身缺乏表面效度——真实研究不会产出这么整齐的数字。
16. "12"被当成魔法数字；原意只是"一打（a dozen）"的随口数量。
17. 12 款工具清单会随产品迭代过时，不宜写进方法论正文。
18. "5 类信息源"与"4 步法的集信息"内容重复，结构冗余（整合时已合并）。

---

## 四、优化建议（每条注明依据）

### 4.1 修正表述层

| # | 建议 | 依据 |
|---|---|---|
| 1 | 删除学习金字塔的百分比，只保留定性结论："**主动加工（讨论、实践、讲授）优于被动接收（听、读）**" | Subramony et al. 2014；Masters 2020；Lalley & Miller 2007；Freeman et al. 2014（主动学习元分析） |
| 2 | 把"教别人 90%"改为"**准备讲授**是一种有效的检索与组织练习，效应小到中等" | Ribosa & Duran 2022（g=0.17）；Bjork & Bjork 2011（生成效应） |
| 3 | 把"别人 5 年你 1 年"改为可检验的表述，如"**提高单位时间的信息转化率**"，并给出指标（见 4.4） | 无实证支持原表述；PBL 效应中等 |
| 4 | 把"费曼心法"标注为"**Rota 转述的费曼轶事**"，并去掉"必须 12 个" | Rota 1996/1997；zettelkasten.de；Ness Labs |
| 5 | 把"确定性×复杂度"改为"**因果可预测性 × 共识度**"，并补上"混沌/无序"域；或直接改称"经验分类，非学术框架" | Stacey 2002；Kurtz & Snowden 2003；Snowden & Boone 2007；Cynefin 术语演变 |
| 6 | 把"四类知识→四种图"改为"**按任务选图**"：执行类用流程图、权衡类用矩阵、发散类用思维导图、跨域联想用概念图——并注明这是**经验建议**，图的优势取决于任务匹配 | Larkin & Simon 1987（"(Sometimes)"与算子匹配） |

### 4.2 补齐缺失环节（最重要的改动）

| # | 新增环节 | 具体做法 | 依据 |
|---|---|---|---|
| 7 | **巩固层：间隔重复** | 对核心知识（12 个问题相关的关键概念、SOP、决策准则）建立复习队列：学后 1 天 / 3 天 / 7 天 / 21 天各检索一次，答错则重置 | Dunlosky 2013（distributed practice = 高效用）；Ebbinghaus 1885；Cepeda et al. 2006 |
| 8 | **检索层：闭卷自测** | 每次复习先合上资料：口述、默写、画空白概念图；再核对答案并**立即反馈** | Dunlosky 2013（practice testing = 高效用，且必须配反馈）；Roediger & Karpicke 2006（一周后 61% vs 40%）；Bjork 2015 |
| 9 | **输出改造为"检索式输出"** | 写文章/做课程前，先**不看资料**列提纲、讲给外行听、再补查；"讲不清"的地方就是知识缺口 | Ribosa & Duran 2022（无材料访问更好）；2024 闭卷概念图实验（延迟测验更优） |
| 10 | **元认知层** | 每季度做"知识审计"：哪些能闭卷讲清？哪些只是"眼熟"？用**延迟测验**而非当下流畅感自评 | Soderstrom & Bjork 2015（学习≠表现）；Bloom 修订版（元认知知识维度） |
| 11 | **问题看板（替代静态 12 问）** | 把问题**外置**到笔记/任务系统；每周清空收件箱时扫一遍；每季度重写（合并、删除、新增）；数量 5–15 个即可 | zettelkasten.de（外置 + 例行检视）；Ness Labs（至少 5 个）；Hamming（10–20 个） |
| 12 | **修剪层** | 每季度删除/归档过时知识；合并重复条目；检查框架是否仍匹配当前情境（情境会漂移） | Cynefin 的"边界漂移"；Stacey 本人对静态矩阵的批评 |
| 13 | **迁移层** | 刻意在不同情境中使用同一知识（换项目、换领域、教不同背景的人）；练习时交错不同主题，而不是一次只练一个 | Bjork & Bjork 2011（interleaving）；Rohrer & Taylor 2007（63% vs 20%）；Shea & Morgan 1979 |
| 14 | **边界标注** | 对每个方法标注适用条件：PBL（9–18 周、小班、4–5 人、实践类课程最佳；大学阶段效应弱）；AAR（开放式提问、延迟反馈）；以教促学（需准备时间与反馈） | PBL 元分析 2023；UCF 2005；Ribosa & Duran 2022 |

### 4.3 结构调整建议

把原来的线性 3 步/4 步，改成**两阶段 + 三个闭环**：

```
搭建期（一次性）
  定领域 → 搭框架 → 选工具
      ↓
运转期（持续）
  ① 问题闭环：问题看板 → 定向收集 → 更新问题
  ② 巩固闭环：收集 → 检索练习 → 间隔复习 → 反馈
  ③ 输出闭环：闭卷输出 → 成果物 → 外部反馈 → 回流问题/框架
```

关键变化：
- **收集不再是终点**，收集后必须进入"检索"才算学会。
- **输出不再是终点**，输出后必须拿到反馈并回流。
- **框架会过期**，需要季度修剪。

### 4.4 用可检验指标替代口号

| 原口号 | 替代指标 |
|---|---|
| 别人 5 年你 1 年 | 每月"能闭卷讲清"的新概念数；每季度延迟测验（2 周后）的正确率变化 |
| 教别人 90% | 讲授后 1 周，听众能复述的要点比例；自己讲不清的条目数（知识缺口清单） |
| 12 个问题 | 问题看板的"命中次数"（有多少新信息真正推进了某个问题）；季度问题更新率 |
| 体系搭好了 | 框架中"空着的格子"数量（说明还没覆盖）；过时条目占比（说明该修剪了） |

---

## 五、对 skill 的直接影响

1. `references/operating.md` 中**不得**出现"学习金字塔 5%–90%"作为依据；改为定性表述并注明这是讹传。
2. 流程中**新增"巩固与检索"阶段**——这是原笔记完全没有的，也是学习科学证据最强的部分。
3. "1 套成果物"改写为"**闭卷输出 + 反馈回流**"。
4. "12 个问题"改写为"**问题看板**"（外置、周检、季更、5–15 个）。
5. 四象限标注为**经验分类**，并补上"混沌/未知"作为第五格（或单独的"待判定区"）。
6. 每章末尾加**证据强度标注**（高/中/低），避免把轶事当研究。
7. 增加"**边界条件**"小节（PBL、AAR、以教促学各自的适用条件）。

---

## 六、证据与局限说明

- 对争议最大的"学习金字塔"系列 8 条论断做了 **17 次对抗式核验**，结果为：7 条获多源确认（refuted=false，置信度高）；1 条（Treichler 1967 与 1970 年威斯康星工作坊的"最早确认"表述）被部分驳回——核验者指出原始文献自己承认 1970 年的线索只是"个人通信中的目击报告"，真正最早有出版物记载的"锥体+数字"组合是 1977 年 Bauman 的培训手册。本报告已按修正后的表述撰写。
- 其余论断（费曼、Dunlosky、PBL、以教促学、AAR、Stacey/Cynefin、Bloom、Larkin & Simon、概念图）依据**一手文献引文**定级，未全部走完三票核验；其中标注"低"的部分（"系统×执行"、生活平衡轮、Kolb 对应）属于**分析性推断**，不是文献结论。
- 元分析结果存在异质性：PBL 不同元分析效应量在 0.15–1.06 之间波动，且可能有发表偏差；引用时以"中等效应"为准，不宣称精确数值。

---

## 七、参考文献

**学习金字塔 / 神话**
- Subramony, D., Molenda, M., Betrus, A., & Thalheimer, W. (2014). The Mythical Retention Chart and the Corruption of Dale's Cone of Experience. *Educational Technology*, 54(6), 6–16.
- Masters, K. (2013). Edgar Dale's Pyramid of Learning in medical education: A literature review. *Medical Teacher*, 35(11), e1584–e1593.
- Masters, K. (2020). Edgar Dale's Pyramid of Learning in medical education: Further expansion of the myth. *Medical Education*, 54(1), 22–32.
- Lalley, J. P., & Miller, R. H. (2007). The Learning Pyramid: Does It Point Teachers in the Right Direction? *Education*, 128(1), 64–79.
- Thalheimer, W. (2006). People Remember 10%, 20%… Oh Really? Work-Learning Research.
- Dale, E. (1946). *Audio-Visual Methods in Teaching*. Dryden Press.

**学习科学 / 优化依据**
- Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J., & Willingham, D. T. (2013). Improving Students' Learning With Effective Learning Techniques. *Psychological Science in the Public Interest*, 14(1), 4–58.
- Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning. *Psychological Science*, 17(3), 249–255.
- Bjork, R. A., & Bjork, E. L. (2011). Making Things Hard on Yourself, but in a Good Way. In *Psychology and the Real World*.
- Soderstrom, N. C., & Bjork, R. A. (2015). Learning versus performance: An integrative review. *Perspectives on Psychological Science*, 10(2), 176–199.
- Rohrer, D., & Taylor, K. (2007). The shuffling of mathematics problems improves learning. *Instructional Science*, 35, 481–498.
- Freeman, S., et al. (2014). Active learning increases student performance in science, engineering, and mathematics. *PNAS*, 111(23), 8410–8415.

**以教促学 / 项目制学习 / 复盘**
- Ribosa, J., & Duran, D. (2022). Do students learn what they teach when generating teaching materials for others? A meta-analysis. *Educational Research Review*.
- Chen, C.-H., & Yang, Y.-C. (2019). Revisiting the effects of project-based learning. *Educational Research Review*.
- Frontiers in Psychology (2023). A study of the impact of project-based learning on student learning effects: a meta-analysis. 14:1202728.
- U.S. Army / UCF (2005). The Effect of Immediate Feedback and After Action Reviews on Learning, Retention and Transfer (thesis).

**知识分类 / 图示推理**
- Anderson, L. W., & Krathwohl, D. R. (2001). *A Taxonomy for Learning, Teaching, and Assessing*.
- Krathwohl, D. R. (2002). A Revision of Bloom's Taxonomy: An Overview. *Theory Into Practice*, 41(4), 212–218.
- Larkin, J. H., & Simon, H. A. (1987). Why a Diagram is (Sometimes) Worth Ten Thousand Words. *Cognitive Science*, 11(1), 65–99.
- Stacey, R. D. (2002). *Strategic Management and Organisational Dynamics* (3rd ed.). Prentice Hall.
- Kurtz, C. F., & Snowden, D. J. (2003). The new dynamics of strategy: Sense-making in a complex and complicated world. *IBM Systems Journal*, 42(3), 462–483.
- Snowden, D. J., & Boone, M. E. (2007). A Leader's Framework for Decision Making. *Harvard Business Review*, 85(11), 68–76.
- Novak, J. D., & Gowin, D. B. (1984). *Learning How to Learn*.
- Karpicke, J. D., & Blunt, J. R. (2011). Retrieval practice produces more learning than elaborative studying with concept mapping. *Science*, 331(6018), 772–775.

**出处核验（费曼轶事）**
- Rota, G.-C. (1997). Ten Lessons I Wish I Had Been Taught. *Notices of the AMS*, 44(1), 22–25.（1996-04-20 MIT Rotafest 演讲）
- Hamming, R. W. (1986). You and Your Research. Bell Communications Research Colloquium.
- zettelkasten.de (2023). Feynman's Darlings – Or: How Anyone Can Become Brilliant.
- Ness Labs (2022). How to turn problems into a curiosity engine.

**一手来源链接**
- Subramony et al. 2014 PDF: https://static1.squarespace.com/static/5fa38185bcc6140b9fc09ebd/t/5fefd668fc8ee327ddfc3366/1750448880128/EdTechDalesConeSpecialIssuePP1-49-2014-optimized.pdf
- Masters 2020: https://asmepublications.onlinelibrary.wiley.com/doi/full/10.1111/medu.13813
- Thalheimer 2006: https://www.worklearning.com/2006/05/01/people_remember/
- Dunlosky 2013: https://journals.sagepub.com/doi/10.1177/1529100612453266
- Soderstrom & Bjork 2015: https://bjorklab.psych.ucla.edu/wp-content/uploads/sites/13/2016/11/soderstorm_ra_learningvsperformance.pdf
- Bjork & Bjork 2011: https://bjorklab.psych.ucla.edu/wp-content/uploads/sites/13/2016/04/EBjork_RBjork_2011.pdf
- Ribosa & Duran 2022: https://www.sciencedirect.com/science/article/pii/S1747938X22000446
- PBL 元分析 2023: https://pmc.ncbi.nlm.nih.gov/articles/PMC10411581/
- AAR 论文: https://stars.library.ucf.edu/etd/385/
- Cynefin: https://en.wikipedia.org/wiki/Cynefin_framework
- Stacey Matrix: https://www.sfu.ca/complex-systems-frameworks/frameworks/complex-vs-complicated/stacey-matrix.html
- Krathwohl 2002: https://www.psychology.mcmaster.ca/bennett/psy720/readings/m1/m1r1.pdf
- Larkin & Simon 1987: https://onlinelibrary.wiley.com/doi/10.1111/j.1551-6708.1987.tb00863.x
- 检索式概念图 2024: https://doi.org/10.3389/feduc.2024.1287744
- Rota 演讲存档: https://gwern.net/doc/math/1996-04-20-rota-tenlessonsiwishihadbeentaught.html
- zettelkasten.de: https://zettelkasten.de/posts/feynmans-darlings-become-brilliant/
- Ness Labs: https://nesslabs.com/favorite-problems
