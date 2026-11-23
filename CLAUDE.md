# CLAUDE.md

> skill-dev 的项目规范，源自 `cc-agent-setup/templates/CLAUDE-skill.md`（权威源在本仓库，通用改进经其「可复用」路径回馈模板库）。本文件只定规范，流程归专门 skill（见「流程归属」）。

## 项目简介

- 项目名称：skill-dev
- 一句话目标：个人 Claude Code skill 的权威源工作区——开发、维护并向各项目部署管理规范模板与初始化能力
- 项目类型：agent skill 工作区
- 组织方式：本仓库为多个 skill 的集中权威源，各 skill 按根目录独立文件夹管理，README / TODO / CHANGELOG 等全局文档共享

## 语言约定

- skill 名、文件夹名、文件名、标识符：英文小写+中划线（如 `cc-agent-setup`），禁止中文路径
- SKILL.md：正文中文；description（头部触发描述）中英双语，写在 1024 字符内
- README 等对外文档：中英双语，先中文后英文

## skill 目录结构

**标记说明**：✓ 已建；+ 项目特有；无标记 = 通用落位建议（未建）。

```
├── build-knowledge-system/
│   ├── SKILL.md          # 知识体系搭建与运转引导流程 ✓
│   └── references/       # 搭建期/运转期方法 + 证据说明 ✓
├── cc-agent-setup/
│   ├── SKILL.md          # 双功能入口 ✓
│   ├── references/       # 生成/整合/台账流程 ✓
│   ├── scripts/          # 模板校验脚本 ✓
│   └── templates/        # 4 份规范模板 ✓
├── move-project-folder/
│   ├── SKILL.md          # 移动/重命名项目文件夹流程 ✓
│   └── scripts/          # 幂等执行器 + 体检医生（Python 标准库，uv run）✓
├── skill-feedback/
│   ├── SKILL.md          # skill 反馈归因与导出流程 ✓
│   ├── references/       # 归因 / 改动安全 / 会话导出 ✓
│   ├── scripts/          # 会话定位、截断、导出、校验（Python 标准库，uv run）✓
│   └── skill-dev-config.md  # 空模板 ✓
<<<<<<< HEAD
=======
├── writing-preferences/
│   ├── SKILL.md          # 写作偏好管理流程 ✓
│   ├── styles/           # 风格文件：通俗/口语化/科普，def+tuning 双区 ✓
│   ├── profile.template.md  # 空档案模板 ✓
│   ├── inbox.template.md    # 空收件箱模板 ✓
│   └── references/       # 字段约束 / 合并 / umani 导入 / 风格机制 / 验收 ✓
>>>>>>> writing-preferences
├── .claude/skills/skill-creator/  # 官方制作指南 ✓
└── 根目录/
    ├── CLAUDE.md         # 项目规范 ✓
    ├── README.md         # 项目门面 ✓
    ├── TODO.md           # 任务清单 ✓
    ├── CHANGELOG.md      # 版本记录 ✓
    ├── docs/             # 计划与研究文档 +（research/ 已建）
    ├── .env.example      # 环境变量模板 ✓
    └── .gitignore        # 忽略规则 ✓
```

- 新 skill 落位：放仓库根目录独立文件夹（如 `cc-agent-setup/`）；需要在 skill-dev 内直接触发 `/命令` 的才放 `.claude/skills/`
- 目录按需生长，不预建空目录；创建后在树中加 ✓，项目特有目录加 +
- 渐进披露：SKILL.md 正文 ≤500 行；长资料移 `references/`，正文只写「何时读哪个文件」

（初始化后：给实际存在的目录/关键文件加 ✓；项目特有目录加 +；不为了填标记而预建目录）
- 个人级部署副本：`~/.claude/skills/cc-agent-setup/`（不在本仓库内）

## 依赖与脚本

- 本仓库为纯 markdown 文档仓库，零依赖零脚本；需要脚本时按需选 Python（`uv add <包>`）或 Node（`npm install <包>`），一律装项目级，禁止 `pip install`、禁止 `npm install -g`
- 用户级安装三步流程：装前醒目声明并确认 → 凭证存 `D:\BaiduSyncdisk\software`（无独立安装包则导出来源 URL/命令/版本；**只在真正保存安装包时询问是否使用默认路径**）→ 装后醒目总结

## 版本控制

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
