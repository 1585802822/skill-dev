---
name: move-project-folder
description: 移动或重命名项目文件夹的完整流程：迁移 Claude Code 会话历史与记忆（会话按编码路径存于 ~/.claude/projects/，直接改名会"丢失"）、幂等执行器脚本、分级排查写死的绝对路径/环境重建/外部引用，含事后补救（已搬完才发现会话丢失）。Move or rename a project folder safely: migrate Claude Code sessions & memory, idempotent executor script with post-hoc repair, tiered checks for hardcoded paths, environments and external references. 附 claude_doctor.py 日常体检（孤儿会话目录与死键清理）。手动进入（/move-project-folder）。
disable-model-invocation: true
---

# 移动/重命名项目文件夹（保留 Claude Code 数据）

核心原理：Claude Code 的会话历史与记忆**不在项目文件夹里**，而在用户目录 `~/.claude/projects/<编码路径>/` 下。所谓"丢会话"只是两边的名字对不上；把会话目录同步改名即可完全恢复。

## 路径编码规则（已实测验证）

Windows 下 `D:\BaiduSyncdisk\软件` → `d--BaiduSyncdisk---`；`d:\project\learning-cc` → `d--project-learning-cc`。

规则：盘符转小写；其余字符中，字母、数字、`.`、`_`、`-` 原样保留，**其余每个字符（包括 `\`、`:`、空格、每个中文等非 ASCII 字符）各替换为一个 `-`**。

⚠️ 不要盲信规则：编码实现可能随版本变化。定位会话目录必须实测比对（执行器脚本自动做；手工兜底见阶段 1）。

## 执行模式

先判断属于哪种模式，再进入对应流程：

| 模式 | 场景 | 入口 |
|---|---|---|
| 1 · 外部会话（推荐） | 还没搬，在目标项目以外的目录开了会话 | 阶段 0 → 4 顺序执行 |
| 3 · 事后补救 | 用户已徒手搬完，发现会话/记忆"丢失" | 先跑体检医生反查（见下），再从阶段 1 介入 |

⚠️ 不要在目标项目自己的会话里搬它自己：Windows 下当前工作目录被占用会导致移动失败，且会话退出时会按旧路径写回状态。若只能如此，做完只读筹备后请用户关闭会话，在普通终端执行阶段 2 的执行器命令。

模式 3 反查：先跑体检医生，在孤儿目录列表中找到该项目（"真实路径"列为旧路径）：

```bash
uv run <本skill目录>/scripts/claude_doctor.py
```

## 阶段 0 · 确认与前置

- 向用户确认：旧路径、新路径。
- 提醒关闭所有占用该文件夹的程序：编辑器窗口、终端、资源管理器、**其它 Claude Code 会话**。

## 阶段 1 · 预演（dry-run）

```bash
uv run <本skill目录>/scripts/move_project.py <旧路径> <新路径> --dry-run
```

脚本自动：按编码规则算会话目录候选并与 `~/.claude/projects/` 实际比对（规则不符时按名称片段匹配并提示，多候选时报出由用户确认）；分别检测项目文件夹、会话目录、`.claude.json` 项目键的状态（待做/已完成/无）。

向用户展示预演输出，确认计划动作符合预期后再执行。

手工兜底（脚本不可用时）：`ls ~/.claude/projects/ | grep -i '<旧路径中较长的连续 ASCII 片段>'`，定位后全程以等价 `mv` 命令手工执行阶段 2，顺序为先文件夹后会话目录；新编码目录已存在时把旧内容合并移入，不覆盖同名。

## 阶段 2 · 执行（幂等，重跑安全）

```bash
uv run <本skill目录>/scripts/move_project.py <旧路径> <新路径>
```

脚本动作（自动跳过已完成的步骤；因占用失败时提示"关闭占用后重跑"）：

1. 备份会话目录为 `.bak`、`.claude.json` 整文件备份；
2. 移动项目文件夹；
3. 会话目录改名；新目录已存在则把旧内容**合并移入，不覆盖同名**（同名冲突留在 `.bak`）；
4. `.claude.json` 的项目键从旧路径改为新路径（保留信任记录等），新键沿用旧键的斜杠风格；
5. 路径在同步盘（BaiduSyncdisk/OneDrive/Dropbox/坚果云）下时打印重同步警告；
6. 打印验证清单。

## 阶段 3 · 分级检查

### A 级 · 必做

- `git status` 确认仓库正常；项目有测试/校验脚本则跑一遍。
- `ls ~/.claude/projects/<新编码名>/` 确认 `.jsonl` 与 `memory/`（如有）都在。

### B 级 · 检测到才做

1. **仓库内旧路径残留**：Grep 工具一条正则覆盖四种写法。例：旧路径 `D:\project\demo` → 模式 `D:[/\\]+project[/\\]+demo|d--project-demo`（正/反斜杠与双反斜杠转义由 `[/\\]+` 吸收），排除 `.git/`、`node_modules/`、`tmp/`。命中分类：**写死自身位置的配置/脚本**（改）vs **机器级引用**（如用户目录下的部署路径，不改）vs **历史日志/CHANGELOG**（不改）。路径为纯 ASCII，GBK 编码文件也能字节级命中，无需特殊处理。
2. **环境重建**（存在才做）：`.venv` → 删除后 `uv venv && uv sync`（或该项目原工具的等价命令）；`node_modules` → 删除后 `npm install`。原因：激活脚本与 `pyvenv.cfg` 写死了创建时的绝对路径。
3. **git 位置依赖**：`git worktree list`、`git submodule status`，翻 `.git/config` 是否含旧绝对路径 → 修复或重建 worktree。
4. **IDE 配置**：`.vscode/`、`.idea/` 内 grep 旧路径 → 改。
5. **链接指向**：父目录 `ls -la` 查指向旧路径的符号链接/junction → 重建指向。
6. **外部登记处**：`~/.claude/skills/cc-agent-setup/references/project-registry.md` 存在 → 把该项目行的根路径改为新路径（正斜杠格式）；用户其它自认的登记处（如环境设置手册）→ 提示更新。
7. **`.claude.json` 残留旧键**：执行器已处理则跳过；否则 `grep -n '<旧路径片段>' ~/.claude.json` 确认后提示用户可删（新路径首次打开会重新过信任对话框，属正常）。

### C 级 · 仅提醒（口头告知，不代查）

- **同步盘**：移动/改名会被云端视为"删旧增新"，可能触发整目录重新同步；其它设备的选择性同步勾选失效，云端共享链接会断。
- 计划任务、桌面/任务栏快捷方式、环境变量（PATH 等）、备份与杀软的目录排除规则里可能有旧路径。
- IDE「最近打开」列表里的旧条目会失效，删掉即可；VSCode 的 `%APPDATA%\Code\User\workspaceStorage` 下旧路径的工作区状态残留无害，介意可 grep 清理。
- 项目历史日志里的旧路径属正常记录，不要改。

## 阶段 4 · 验证

- 提示用户：编辑器打开新路径，Claude Code 中 `/resume` 应列出全部历史会话；memory（如配置了）应正常生效。
- 项目有测试/校验脚本则跑一遍。
- 全部无误后，`.bak` 备份可保留观察几天再删。

## 附 1 · 日常体检（独立用途）

```bash
uv run <本skill目录>/scripts/claude_doctor.py          # 只报告
uv run <本skill目录>/scripts/claude_doctor.py --prune  # 清理（均有备份）
```

孤儿 = 会话目录存在但对应项目路径已不存在（多为搬家/删项目残留）。`--prune` 把孤儿目录移入 `_trash_<日期>/` 回收目录（不真删，确认无误后手动清空），并删除 `.claude.json` 死键（先整文件备份）。

## 附 2 · 各数据位置速查

| 数据 | 位置 | 是否随文件夹移动自动保留 |
|---|---|---|
| 会话历史（.jsonl） | `~/.claude/projects/<编码路径>/` | ❌ 需同步改名（执行器处理） |
| memory 记忆 | `~/.claude/projects/<编码路径>/memory/` | ❌ 随会话目录一起改名 |
| CLAUDE.md、.claude/、项目文件 | 项目文件夹内 | ✅ 自动跟随 |
| 全局配置 | `~/.claude/settings.json`、`~/.claude/CLAUDE.md` | ✅ 与项目路径无关 |
| 项目级配置 | `~/.claude.json` 的 projects 键 | ⚠️ 按路径键控，执行器改键 |
| 文件编辑历史、todo | `~/.claude/file-history/`、`todos/`（按会话 UUID） | ✅ 与路径无关 |
