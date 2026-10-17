# skill-dev

个人 Claude Code skill 权威源工作区：在这里开发、维护 skill 与 CLAUDE.md 管理规范模板，并部署到各项目使用。

## skill 索引

| skill | 用途 | 触发方式 | 部署位置 |
|---|---|---|---|
| cc-agent-setup | 空目录初始化新项目；已有 CLAUDE.md 整合；按工作流生成个性化 CLAUDE.md | `/cc-agent-setup`（手动） | 个人级 `~/.claude/skills/`，所有项目可用 |
| skill-creator | Anthropic 官方技能制作指南与校验脚本 | 自然语言（制作/校验 skill 时） | 本项目 `.claude/skills/` |

## 部署方法

每个 skill 都是自包含文件夹。部署前**必须询问用户**：本次要部署到「个人级全局」还是「某个项目的项目级」？

- 个人级全局：`~/.claude/skills/<skill-name>/`（Windows：`C:\Users\<用户名>\.claude\skills\<skill-name>\`），所有项目可用。
- 项目级：目标项目的 `.claude/skills/<skill-name>/`，仅该项目生效。

确认目标路径后再复制整个 skill 文件夹，新开会话后按对应方式触发即可使用。skill 更新后重新部署时同样要先询问，**对任何项目都执行此询问**，不得默认直接复制到全局目录。

当前在开发的主 skill 为 `cc-agent-setup`，示例目标路径为 `~/.claude/skills/cc-agent-setup/` 或 `./.claude/skills/cc-agent-setup/`，部署前请确认。

## English

skill-dev is the authoring workspace for personal Claude Code skills. Multiple skills and CLAUDE.md governance templates are developed and versioned here, then deployed to other projects. **Always ask before deploying**: copy the whole `<skill-name>/` folder into either `~/.claude/skills/<skill-name>/` (personal, all projects) or the target project's `.claude/skills/<skill-name>/` (project-only), then start a new session. The main skill currently in development is `cc-agent-setup`, triggered with `/cc-agent-setup`.

| skill | purpose | trigger | deployed at |
|---|---|---|---|
| cc-agent-setup | initialize new projects; integrate or generate CLAUDE.md | `/cc-agent-setup` (manual) | personal `~/.claude/skills/` |
| skill-creator | official skill-authoring guide & validators | natural language | project `.claude/skills/` |
