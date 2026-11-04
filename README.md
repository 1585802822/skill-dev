# skill-dev

个人 Claude Code skill 权威源工作区：在这里开发、维护 skill 与 CLAUDE.md 管理规范模板，并部署到各项目使用。

## skill 索引

| skill | 用途 | 触发方式 | 部署位置 |
|---|---|---|---|
| build-knowledge-system | 引导搭建并运转个人知识体系：定领域、搭框架、选工具，用问题看板、检索巩固、闭卷输出与季度修剪持续迭代；内置证据分级与讹误提示 | `/build-knowledge-system`（手动） | 项目级 `cc-work/.claude/skills/`（试用中） |
| cc-agent-setup | 空目录初始化新项目；已有 CLAUDE.md 整合；按工作流生成个性化 CLAUDE.md；项目台账与模板升级检查 | `/cc-agent-setup`（手动） | 个人级 `~/.claude/skills/`，所有项目可用 |
| move-project-folder | 移动/重命名项目文件夹全流程：会话与记忆迁移（幂等执行器）、分级残留排查、事后补救；附 claude_doctor.py 日常体检 | `/move-project-folder`（手动） | 个人级 `~/.claude/skills/`，所有项目可用 |
| skill-creator | Anthropic 官方技能制作指南与校验脚本 | 自然语言（制作/校验 skill 时） | 本项目 `.claude/skills/` |
| learn-fast | 快速学习教练：从跨派别来源确定对象核心（多用途对象用「上位核心+场景分支」分层），经生成性测试、自编分类验证与边界检查后写入 Obsidian vault；核心讲完即停，其余列进阶方向；不排复习、不设时长、不强制练习；重写讲义默认保留旧版 | `/learn-fast`（手动） | 个人级 `~/.claude/skills/`，所有项目可用 |
| skill-feedback | 把 skill 使用中的质疑就地归因（用户/上下文/模型/skill/环境/任务不匹配），只提炼有证据的缺陷，给带改动安全审查的优化方案，并把截止讨论结束的可 resume 会话导出到 skill-dev | `/skill-feedback`（手动） | 个人级 `~/.claude/skills/`，所有项目可用 |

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
| learn-fast | rapid-learning coach: determine the object's core from sources of different schools (layered as overarching principle + scenario branches for multi-purpose objects), apply a generative test and self-invented classification validation, then write to Obsidian vault; stop after the core and list advanced topics; no review, no time boxing, no forced practice; preserve the old handout when rewriting | `/learn-fast` (manual) | personal `~/.claude/skills/`, all projects |
| skill-feedback | attribute in-context criticism of a skill's output (user/context/model/skill/environment/task mismatch), report only evidence-backed defects, propose changes with a change-safety review, and export a resumable session truncated at the end of the discussion to skill-dev | `/skill-feedback` (manual) | personal `~/.claude/skills/`, all projects |
