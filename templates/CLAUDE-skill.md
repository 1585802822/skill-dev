# CLAUDE.md

> **可复用项目规范模板（agent skill 工作区类）**。使用方法：把本文件复制到新项目根目录并改名为 `CLAUDE.md`，对 Claude 说「按 CLAUDE.md 初始化项目」。初始化完成后，Claude 会自动删除【一次性】章节并填写「项目产物说明」。

## 项目简介

- 项目名称：（初始化时填写）
- 一句话目标：（初始化时填写，如：维护一组提升 Claude Code 效率的个人 skill）
- 项目类型：agent skill 工作区（多 skill 集中开发与管理）

## 语言约定

- 与 Claude 沟通、TODO、计划文档：中文
- skill 名、文件夹名、文件名、标识符：英文小写+中划线（如 `make-slides`），禁止中文路径
- SKILL.md：正文中文；description（头部触发描述）中英双语，写在 1024 字符内
- README 等对外文档：中英双语，先中文后英文
- Git 提交信息：约定式英文描述 + 中文注解，如 `feat: add make-slides skill (新增幻灯片生成技能)`；类型限 feat / fix / docs / style / refactor / test / chore

## skill 目录结构

```
├── skills/                  # 所有 skill 集中在此，一格抽屉一个 skill
│   └── <skill-name>/        # 与 SKILL.md 头部 name 同名
│       ├── SKILL.md         # 必备：头部 name+description + 中文正文指令
│       ├── references/      # 可选：详细参考资料，正文按需引用
│       ├── scripts/         # 可选：该 skill 专属可执行脚本
│       └── assets/          # 可选：模板、图片等素材
├── scripts/                 # 工作区级脚本（如 SKILL.md 合规校验）
├── docs/plans/              # 复杂 skill 的设计计划
└── 根目录                    # 只放 README / TODO / CHANGELOG / .env.example 等全局文档
```

**渐进披露原则**：SKILL.md 正文 ≤500 行；更长的资料移入 `references/`，正文只写「何时读哪个文件」。Claude 平时只看 description，触发后才读正文——description 是招牌，正文是操作手册。

## 依赖与脚本

- 默认零依赖：优先写纯指令 skill；确实需要脚本时按需选 Python（`uv add <包>`）或 Node（`npm install <包>`），一律装项目级，禁止 `pip install`、禁止 `npm install -g`
- skill 内脚本尽量零依赖——skill 会被复制到别处使用，依赖重了换台机器就跑不动
- 用户级安装遵循「三步流程」：装前醒目声明并确认 → 安装凭证存 `d:\tools\installers\`（无独立安装包则导出来源 URL/命令/版本）→ 装后醒目总结

## 版本控制

- git，直接在 main 小步提交，每个提交只做一件事；提交前先格式化
- 禁止提交：`.env`、`node_modules/`、`.venv/`、`tmp/`、`dist/`（.gitignore 已拦截，不得绕过）

## 质量保障

每个 skill 完成前过三关，全过才算完成：

1. **自查清单**：文件夹名与 name 字段一致且合规（小写中划线、≤64 字符）；description 双语、写清「做什么+何时用」；正文 ≤500 行；正文引用的 references 文件真实存在
2. **触发测试**：新开会话用 2~3 句自然语言实测能否触发，且无关请求不误触发
3. **自动校验**：`npm run validate` 校验所有 `skills/*/SKILL.md` 头字段合规

## 格式化

- Prettier 作为项目开发依赖（`npm i -D prettier`），不装全局；每次提交前对改动文件执行格式化

## 文档与任务

- `README.md`（双语）：项目简介 + **skill 索引表**（名称 / 一句话用途 / 触发词 / 状态），新增或更新 skill 后必须同步
- `TODO.md`：三栏清单（待办 / 进行中 / 已完成）——开工前先读，完工后更新；新 skill 先登记再动手
- 复杂 skill 动手前：计划写到 `docs/plans/<skill-name>.md`
- `CHANGELOG.md`：每完成一个 skill 记一笔；版本号从 0.1.0 起——修 bug 最后一位 +1，新 skill 中间位 +1

## 敏感信息

- API 密钥、密码等只放 `.env`（已 gitignore），脚本通过环境变量读取；禁止写进 skill、文档或提交记录
- skill 会被复制、分享——部署或分享前检查内嵌内容不含任何密钥或隐私数据

## 交付与部署

skill 通过质量三关即算交付，**按需手动部署**到任一位置（复制整个 skill 文件夹，部署后新开会话生效）：

- 个人级全局：`~/.claude/skills/<skill-name>/`（Windows：`C:\Users\<用户名>\.claude\skills\`），所有项目可用
- 项目级：目标项目的 `.claude/skills/<skill-name>/`，仅该项目生效
- skill 更新后重新复制覆盖同一路径

## 章节维护

- 标注【一次性】的章节：执行完成后立即删除，并把结果写入「项目产物说明」，供后续开发识别使用
- 其余章节为常驻规范，默认保留；开发中若发现规范与现实矛盾，停下提示用户裁决，不得静默违背或擅自修改

## 日常工作流程

1. 开工前：读「项目产物说明」和 `TODO.md`，明确当前任务
2. 新 skill 流程：TODO 登记 →（复杂的先写计划到 `docs/plans/`）→ 建 `skills/<名称>/SKILL.md` → 质量三关 → 更新 README 索引与 CHANGELOG → 提交
3. 动手前先简要说明计划；删除/覆盖/安装/联网的操作先向用户确认
4. 完成后：运行验证（触发测试 / `npm run validate`），如实报告——失败就说失败
5. 收尾：更新 `TODO.md`，小步提交

---

## 【一次性】新项目初始化指令

> 本章节由 Agent 执行一次；全部完成后删除本章节，并填写「项目产物说明」。

1. 询问用户：项目名称、一句话目标 → 填入「项目简介」
2. `git init -b main`
3. 生成 `.gitignore`，内容如下：

```
# 依赖与环境
node_modules/
.venv/
__pycache__/
# 产物与临时文件
dist/
build/
tmp/
.cache/
# 敏感信息
.env
# 日志与系统文件
*.log
.DS_Store
Thumbs.db
desktop.ini
```

4. 生成 `README.md`（双语：项目名与简介、skill 索引表、部署方法；先中文后英文）
5. 生成 `TODO.md`（三栏：待办 / 进行中 / 已完成）
6. 生成 `CHANGELOG.md`（标题 `# Changelog`，首条 `## [0.1.0] - 未发布`）
7. 生成 `.env.example`（空模板，逐键注释用途；暂无密钥则注明「按需添加」）
8. 创建目录 `skills/`、`scripts/`、`docs/plans/`，各放一个 `.gitkeep` 占位（`tmp/`、`dist/` 已被 gitignore，需要时再建）
9. `npm init -y` 且 `npm i -D prettier`；在 `package.json` 的 `scripts` 中加入 `"validate": "node scripts/validate-skills.mjs"` 与 `"format": "prettier --write ."`
10. 编写 `scripts/validate-skills.mjs`：遍历 `skills/*/SKILL.md`，校验——YAML 头含 `name` 与 `description`；name 为小写字母数字中划线、≤64 字符、与所在文件夹同名；description ≤1024 字符；发现问题逐条列出并以非零码退出
11. 首次提交：`chore: init project (初始化项目)`
12. 删除本章节，填写「项目产物说明」：列出已生成的全部文件与目录及各自用途

## 项目产物说明

（尚未初始化——初始化完成后由 Agent 填写：生成了哪些文件/目录、各自用途）
