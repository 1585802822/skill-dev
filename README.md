# skill-dev

个人 Claude Code skill 权威源工作区：在这里开发、维护 skill 与 CLAUDE.md 管理规范模板，并部署到各项目使用。

## skill 索引

| skill | 用途 | 触发方式 | 部署位置 |
|---|---|---|---|
| build-knowledge-system | 引导搭建并运转个人知识体系：定领域、搭框架、选工具，用问题看板、检索巩固、闭卷输出与季度修剪持续迭代；内置证据分级与讹误提示 | `/build-knowledge-system`（手动） | 项目级 `cc-work/.claude/skills/`（试用中） |
| cc-agent-setup | 空目录初始化新项目；已有 CLAUDE.md 整合；按工作流生成个性化 CLAUDE.md；项目台账与模板升级检查 | `/cc-agent-setup`（手动） | 个人级 `~/.claude/skills/`，所有项目可用 |
| move-project-folder | 移动/重命名项目文件夹全流程：会话与记忆迁移（幂等执行器）、分级残留排查、事后补救；附 claude_doctor.py 日常体检 | `/move-project-folder`（手动） | 个人级 `~/.claude/skills/`，所有项目可用 |
| skill-creator | Anthropic 官方技能制作指南与校验脚本 | 自然语言（制作/校验 skill 时） | 本项目 `.claude/skills/` |
| learn-fast | 快速学习教练：盘点对象已有的成熟理论并标注共识度，按推断用途选 1 个主理论深讲，配浅理论地图写入 Obsidian vault；按知识类型定讲法、按用途定深度目标与可观察验收；没有成熟理论就明说、只给学习方向；操作型默认给最小任务（第一动作+验收标准），做完可帮看；主理论讲完就停，其余列进阶方向；三道硬门（理论/生成/主次）；不排复习、不设时长、不强制练习；重写讲义默认保留旧版 | `/learn-fast`（手动） | 个人级 `~/.claude/skills/`，所有项目可用 |
| learn-fast-v2 | 快速学习教练 v2（理论优先新版）：在 learn-fast 0.19 基础上新增——讲义抬头标注框架位置（大白话+括注术语）与预计学习时长（10–45 分钟带、按实际用时校准）；篇幅自适应、大题目先概览后深入；操作类最小任务由 agent 预置一次性环境；讲义「掌握证据块」按知识类型条件化（程序性才给动手任务，概念性给判断/预测自检句）；讲法随内容性质选（思想史/发展史用讲故事）；通俗讲解（≠大白话）、讲解具象化（实例优先，演示/图示/真实产物等多手段，类比补位）面向聪明外行 | `/learn-fast-v2`（手动） | 个人级 `~/.claude/skills/`，所有项目可用 |
| skill-feedback | 把 skill 使用中的质疑就地归因（用户/上下文/模型/skill/环境/任务不匹配），只提炼有证据的缺陷，给带改动安全审查的优化方案，并把截止讨论结束的可 resume 会话导出到 skill-dev | `/skill-feedback`（手动） | 个人级 `~/.claude/skills/`，所有项目可用 |
| writing-preferences | 管理个人中文文档写作偏好（给人看的文档）：把喜欢/讨厌的表达归纳成带权重的“特征+锚点”表，相似项合并、冲突先问、按频率应用；支持记录/归纳/调权/手动应用/查看 | `/writing-preferences`（手动） | 个人级 `~/.claude/skills/`，所有项目可用 |

## 部署方法

每个 skill 都是自包含文件夹。部署前**必须询问用户**：本次要部署到「个人级全局」还是「某个项目的项目级」？

- 个人级全局：`~/.claude/skills/<skill-name>/`（Windows：`C:\Users\<用户名>\.claude\skills\<skill-name>\`），所有项目可用。
- 项目级：目标项目的 `.claude/skills/<skill-name>/`，仅该项目生效。

确认目标路径后再复制整个 skill 文件夹，新开会话后按对应方式触发即可使用。skill 更新后重新部署时同样要先询问，**对任何项目都执行此询问**，不得默认直接复制到全局目录。

当前在开发的主 skill 为 `cc-agent-setup`，示例目标路径为 `~/.claude/skills/cc-agent-setup/` 或 `./.claude/skills/cc-agent-setup/`，部署前请确认。

`cc-agent-setup` 内置项目台账 `references/project-registry.md`：记录哪些项目使用了本 skill。修改某个模板后，只检查台账中对应模板的项目。台账数据与流程同文件，含个人绝对路径；**分享 skill 前请清空台账数据区**，重新部署时先合并目标端台账数据、再复制。

模板目录树使用 `✓`（已建）/ `+`（项目特有）标记；业务逻辑放 `src/`，`scripts/` 只放构建/部署/运维/数据迁移等辅助脚本。

## English

skill-dev is the authoring workspace for personal Claude Code skills. Multiple skills and CLAUDE.md governance templates are developed and versioned here, then deployed to other projects. **Always ask before deploying**: copy the whole `<skill-name>/` folder into either `~/.claude/skills/<skill-name>/` (personal, all projects) or the target project's `.claude/skills/<skill-name>/` (project-only), then start a new session. The main skill currently in development is `cc-agent-setup`, triggered with `/cc-agent-setup`. Its project registry (`references/project-registry.md`) records which projects use the skill; when a template changes, only projects using that template are checked. The registry contains personal absolute paths: **clear its data section before sharing the skill**, and merge the destination registry data before redeploying. Template directory trees use `✓` (exists) / `+` (project-specific); business logic belongs in `src/`, while `scripts/` is for build/deploy/ops/data-migration helpers.

| skill | purpose | trigger | deployed at |
|---|---|---|---|
| build-knowledge-system | guide building and operating a personal knowledge system: domain, framework, tools, question board, retrieval practice, closed-book output, quarterly pruning; includes evidence grading and myth warnings | `/build-knowledge-system` (manual) | project-level `cc-work/.claude/skills/` (trial) |
| cc-agent-setup | initialize new projects; integrate or generate CLAUDE.md; project registry & template upgrade checks | `/cc-agent-setup` (manual) | personal `~/.claude/skills/` |
| move-project-folder | move/rename project folders: session & memory migration (idempotent executor), tiered leftover checks, post-hoc repair; plus claude_doctor.py checkups | `/move-project-folder` (manual) | personal `~/.claude/skills/` |
| skill-creator | official skill-authoring guide & validators | natural language | project `.claude/skills/` |
| learn-fast | theory-first rapid-learning coach: survey the object's mature theories and tag consensus levels, teach one main theory chosen by inferred purpose with a shallow theory map into Obsidian vault; teaching format follows the knowledge type, depth target and observable acceptance follow the purpose; if no theory exists, say so and give direction only; operational objects get a minimal hands-on task (first action + acceptance criteria); stop after the main theory and list the rest as advanced topics; three hard gates; no review, no time boxing, no forced practice; preserve the old handout when rewriting | `/learn-fast` (manual) | personal `~/.claude/skills/`, all projects |
| learn-fast-v2 | rapid-learning coach v2 (theory-first): adds a lecture header with framework position (plain words + bracketed terms) and estimated study time (10–45 min band, calibrated against actual time); length adapts to content size, big topics go overview-first; hands-on tasks come with a one-time practice environment pre-set by the agent; the mastery-evidence block is conditional on knowledge type (hands-on tasks for procedural only, judgment/prediction self-checks for conceptual); teaching style matches content (storytelling for history of ideas); accessible-but-precise explanation, concretized (examples first; demos/diagrams/artifacts; analogies only when instances can't reach) for smart laypersons | `/learn-fast-v2` (manual) | personal `~/.claude/skills/`, all projects |
| skill-feedback | attribute in-context criticism of a skill's output (user/context/model/skill/environment/task mismatch), report only evidence-backed defects, propose changes with a change-safety review, and export a resumable session truncated at the end of the discussion to skill-dev | `/skill-feedback` (manual) | personal `~/.claude/skills/`, all projects |
| writing-preferences | manage personal Chinese document writing preferences (human-facing documents): turn liked/disliked samples into a weighted feature+anchor table, merge near-duplicates, surface conflicts, and apply by frequency; record/induct/tune/apply/show | `/writing-preferences` (manual) | personal `~/.claude/skills/`, all projects |
