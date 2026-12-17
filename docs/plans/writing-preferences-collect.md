# writing-preferences collect：vault 标注自动采集与归因

> 日期：2026-11-25 ｜ 状态：设计经多轮确认，实现完成，动态验收待执行

## 需求

在 vault（`D:\BaiduSyncdisk\OB Vault`）阅读教程/学习材料时，用 `~~原文~~ #like|#dislike %%备注%%` 标记喜欢/讨厌的表达；希望自动采集这些标记，由 AI 归因「为什么喜欢/讨厌」，按 writing-preferences 的既有规则（匹配三问、先确认后写盘、预算）入库。

## 方案（定稿 v4）

两层分工：

1. **采集层（全自动）**：`scripts/collect-samples.py`，计划任务每天 09:00（错过补跑、仅登录时运行——百度同步盘 D: 需登录后才挂载）。只做机械工作：扫 `.md`、按「原文+极性」SHA1 去重、跳过 done-hashes、追加 `samples/pending.jsonl`、写一行 scan.log。
   三道闸防重复：
   - 轮内内容哈希去重（多个文件标同一段 → 合并成一个条目、来源叠加）；
   - pending 已有只更新（备注以新为准、来源按文件去重、行号漂移不重复计数）；
   - done-hashes 跳过（唯一复活方式：手动删对应行）。
2. **入库层（`/writing-preferences collect`，先确认后写盘）**：
   - 聚类：本期新样本 + 全部单例一起重聚（结构随证据生长，不预定义类别）；相似 ≥3 条成组候选，1~2 条为单例候选；单例可直接立案进档案（证据 1、置信度低），无匹配则单列保留进 `singletons.jsonl`，不强行归类；
   - 归因按组做：产出 类别/特征/锚点/建议权重/理由；用户的 `%%备注%%` 是最强线索、优先采用，省略写法补全后请用户确认；同一篇有原文/改写成对文件时先 diff 两版再归因；来源路径推断场景标签；
   - 对账：匹配三问对照活跃表 + 休眠区（ADD / MERGE / UPDATE / CONFLICT / 命中休眠→建议恢复）；新批次组间 like/dislike 互斥也标 CONFLICT；顺带检查行与行是否长出新大类——只提不造，大类进类别树不占预算；
   - 确认后：写 `profile.md`、哈希进 `done-hashes.txt`、单例进 `singletons.jsonl` 保留原文、其余原文清除、`inbox.md` 记一行摘要；
   - 结构信号计数：档案每 +10 条提示做一次档案结构分析（行合并/拆分/大类调整，确认后执行）。

## 数据与部署

- `samples/`（pending.jsonl / singletons.jsonl / done-hashes.txt / scan.log）为个人运行数据，仅存在于部署副本，不入库（.gitignore 与 profile.md / inbox.md 同策略）。
- 仓库源带 `skill-` 前缀；部署到个人级 `~/.claude/skills/writing-preferences/` 时 name 字段去前缀。

## 待定配置

集中记在 `references/open-config.md`（9 项暂定值 + 校准方向 + prompt 工程依据），每次结构分析时顺手校准。

## 验收

- 静态：脚本 py_compile 通过；冒烟跑通——库内现有 4 条标记（6 处出现）全部入库，跨文件同段合并来源、同一行双标记均可识别；
- 动态（新会话，已登记 TODO）：`/writing-preferences collect` 全流程；计划任务到点自跑。
