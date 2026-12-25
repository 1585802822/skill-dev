# CLAUDE.md

> skill-dev 的项目规范，源自 `cc-agent-setup/templates/CLAUDE-skill.md`（权威源在本仓库，通用改进经其「可复用」路径回馈模板库）。本文件只定规范，流程归专门 skill（见「流程归属」）。

## 项目简介

- 项目名称：skill-dev
- 一句话目标：个人 Claude Code skill 的权威源工作区——开发、维护并向各项目部署管理规范模板与初始化能力
- 项目类型：agent skill 工作区
- 组织方式：本仓库为多个 skill 的集中权威源——公共环境集中在 `main`，各 skill 在自己的长期分支上按根目录独立文件夹开发（分支即权威源），README / TODO / CHANGELOG 等全局文档随环境在 `main` 共享

## 语言约定

- skill 名、文件夹名、文件名、标识符：英文小写+中划线（如 `cc-agent-setup`），禁止中文路径
- SKILL.md：正文中文；description（头部触发描述）中英双语，写在 1024 字符内
- README 等对外文档：中英双语，先中文后英文

## 分支结构

本仓库为**平台主干变体**：`main` 只放公共环境、零 skill 目录；每个 skill 连同专属开发文档（`docs/plans/<skill>-*.md`、`docs/research/<skill>-*.md`）只在自己的长期分支上维护。

| 分支 | 内容 |
| --- | --- |
| `main` | 公共环境：本文件、README / TODO / CHANGELOG、`.claude/skills/skill-creator/`、`.gitignore`、`.env.example` |
| `cc-agent-setup` | `cc-agent-setup/`：SKILL.md 双功能入口；references/ 生成·整合·台账流程；scripts/ 模板校验；templates/ 4 份规范模板 |
| `move-project-folder` | `move-project-folder/`：移动/重命名流程；scripts/ 幂等执行器 + 体检医生 |
| `build-knowledge-system` | `build-knowledge-system/`：搭建期/运转期方法 + 证据说明；`docs/research/knowledge-system-evidence-review.md` |
| `skill-feedback` | `skill-feedback/`：归因 / 改动安全 / 会话导出；`skill-dev-config.md` 空模板 |
| `learn-fast` | `learn-fast/`（旧版）+ `learn-fast-v2/`（现役，以后只更新 v2）+ `feedback-records/` + 4 份专属计划/研究文档 |
| `writing-preferences` | `writing-preferences/`：SKILL.md + styles/（通俗/口语化/科普）+ 模板 + references/ |

- 新 skill：从当时的 `main` 切出 `<skill-name>` 分支，skill 文件夹放仓库根目录独立文件夹；需要在 skill-dev 内直接触发 `/命令` 的才放 `.claude/skills/`（属公共环境，留在 `main`）
- 目录按需生长，不预建空目录；渐进披露：SKILL.md 正文 ≤500 行，长资料移 `references/`，正文只写「何时读哪个文件」
- 个人级部署副本：`~/.claude/skills/cc-agent-setup/`（不在本仓库内）

## 依赖与脚本

- 本仓库为纯 markdown 文档仓库，零依赖零脚本；需要脚本时按需选 Python（`uv add <包>`）或 Node（`npm install <包>`），一律装项目级，禁止 `pip install`、禁止 `npm install -g`
- 用户级安装三步流程：装前醒目声明并确认 → 凭证存 `D:\BaiduSyncdisk\software`（无独立安装包则导出来源 URL/命令/版本；**只在真正保存安装包时询问是否使用默认路径**）→ 装后醒目总结

## 版本控制

- **公共环境只在 `main` 维护**；skill 分支对公共环境只读，用 `git merge main` 接收环境更新——只合入、不回合
- 改动 skill 分支前，先检查 `git merge-base --is-ancestor main <branch>`；不满足则先合并 `main` 再开发；提交前自查路径白名单（只含自己的 `<skill-name>/` 与专属文档）
- 新 skill 从当时的 `main` 切出 `<skill-name>` 分支；大规模重整前先把旧提交归档到 `archive/` 引用
- Agent 只自动执行只读 git 命令；写操作仅在用户明确指示时执行
- 任务收尾给出一组提交建议（涉及文件 + 提交信息，约定式英文 + 中文注解，类型限 feat / fix / docs / style / refactor / test / chore）；`.gitignore` 由 Agent 维护，禁止提交 `.env`、`node_modules/`、`.venv/`、`tmp/`、`dist/`

## 质量验收

- 创建/修改的流程与自动校验归 `/skill-creator`（见「流程归属」）；本仓库另要求触发测试：新开会话用 2~3 句中文自然语言实测能触发，且无关请求不误触发（设 disable-model-invocation 的 skill 用 `/命令` 手动触发验证）

## 文档与任务

- `README.md`（双语）：项目简介 + **skill 索引表**（名称 / 用途 / 触发方式 / 部署位置），skill 变动后必须同步
- `TODO.md`：三栏清单（待办 / 进行中 / 已完成）——开工前先读，完工后更新；未来才生效的规范（如待引入的工具）登记在此，不写入本文件
- 复杂改动动手前：计划写到 `docs/plans/<主题>.md`（按需创建）
- `CHANGELOG.md`：功能完成记一笔；版本号从 0.1.0 起——修 bug 最后一位 +1，新功能中间位 +1

## 敏感信息

- 密钥等只放 `.env`；禁止写进 skill、文档或分享内容
- skill 会被复制、分享——部署或分享前检查内嵌内容不含密钥或隐私数据

## 交付与部署

- 部署前**必须询问用户**：本次部署到个人级全局，还是某个项目的项目级？确认目标后再复制。
- 个人级全局：`~/.claude/skills/<skill-name>/`（Windows：`C:\Users\<用户名>\.claude\skills\`），所有项目可用
- 项目级：目标项目的 `.claude/skills/<skill-name>/`，仅该项目生效
- skill 更新后重新部署时同样要先询问，**对任何项目都执行此询问**，不得默认直接复制到全局目录
- 重新部署 `cc-agent-setup` 前，先合并目标副本 `references/project-registry.md` 的台账数据区，再复制；分享该 skill 前清空数据区（含个人绝对路径）

## 章节维护

- 常驻规范默认保留；开发中若发现规范与现实矛盾，停下提示用户裁决，不得静默违背或擅自修改

## 流程归属

- skill 的创建与修改：用 `/skill-creator`（本项目 `.claude/skills/skill-creator/`，含结构与校验指引）
- 项目初始化与 CLAUDE.md 生成/整合：用 `/cc-agent-setup`
- 本文件只定规范；skill 流程与本规范冲突时，以本规范为准
