# 会话定位、截断与导出

> 目标：把截止到讨论结束的会话导出成可 `claude --resume` 的 jsonl，且不包含“请导出”这条指令本身。

## 0. 数据位置与路径编码

| 数据 | 位置 |
|---|---|
| 会话文件 | `~/.claude/projects/<slug(cwd)>/<sessionId>.jsonl` |
| 会话附属目录 | `~/.claude/projects/<slug(cwd)>/<sessionId>/`（可能含 `custom-title.json`） |
| 记忆 | `~/.claude/projects/<slug(cwd)>/memory/` |

`slug` 规则（与 `move-project-folder/scripts/move_project.py` 的 `slugify()` 一致）：

- 盘符转小写；
- ASCII 字母、数字、`.`、`_`、`-` 原样保留；
- 其余每个字符（包括 `\`、`:`、空格、每个中文）各替换为一个 `-`。

例：

```text
D:\project\demo    ->  d--project-demo
C:\work\skill-dev  ->  c--work-skill-dev
```

不要只靠 slug 反推真实路径；真实路径从 jsonl 的 `cwd` 字段读取。

## 1. locate：找到当前会话

```text
uv run <skill目录>/scripts/session_export.py locate \
  --cwd "<当前项目路径>" \
  --marker "<本次对话中的一句特征文本>"
```

`--marker` 取用户质疑或讨论中的一句原文（不要取“导出”指令）。它是当前最可靠的定位方式：同一项目可能有多个并行会话，只靠命令或关键词容易选错。

行为：

1. 计算当前 cwd 的 slug，列出该目录最近 10 个 `*.jsonl`。
2. 优先找整份文件中包含 `--marker` 文本的会话。
3. 没有 marker 时，找含 `<command-name>/skill-feedback` 或 `<command-message>skill-feedback` 的文件。
4. 再没有时，找 recent human 消息含 `skill-feedback` 的文件。
5. 按 mtime 选最新；若多个候选的 mtime 相差小于 120 秒且都匹配，停止并列出候选，要求 `--session <id>`。
5. 默认等待 3 秒重试，防止命令行尚未写入 jsonl；可用 `--wait <秒>` 调整。

歧义时不要猜。让用户从候选里选。

## 2. inspect：确认截断点

```text
uv run <skill目录>/scripts/session_export.py inspect --jsonl "<文件>"
```

输出每条 human turn：

```text
line 5  | uuid 4a12f0cb | command | /skill-feedback
line 12 | uuid 8b31...  | human   | 你这个讲义只有具体没有共性
line 118| uuid 0b93...  | human   | 把会话记录发到 skill-dev
```

human turn 的定义：

- `type == "user"`；
- `message.role == "user"`；
- content 不是纯 `tool_result`（工具结果不算人说的话）；
- 斜杠命令消息算 human turn，并标记为 `command`。

## 3. 截断规则

**原则**：保留讨论，丢掉“导出”这条指令及其后的所有元对话。

优先级：

1. `--cut-before <uuid>`：最精确。把用户确认的锚点 turn 的 uuid 传入，保留它之前的全部行。
2. `--cut-pattern <regex>`：从后往前找匹配的 human turn，保留它之前的行。

默认 pattern 只匹配明确的导出入口：

```text
<command-name>/skill-feedback|/skill-feedback|把.*(会话|记录).*(发|导|送)|导出.*(会话|记录).*skill-dev
```

不要用宽泛的 `skill-dev` 作 pattern——讨论中可能反复提到它。

**两种触发时序**：

- 讨论结束后才 `/skill-feedback`：命令在最后，截断到命令之前即可。
- 讨论开始时用 `/skill-feedback` 进入：命令在讨论之前，不能用命令作锚点；必须用讨论结束时的“导出”指令作锚点，或用 `inspect` 选最后一条讨论 turn 的下一条。

**截断后校验**：

- 最后一条 human 不得含 `<command-name>`。
- 最后一条 human 不得匹配导出指令 pattern。
- 任意一条 human 之后不能再出现导出指令。
- 不满足就拒绝导出，不“差不多就行”。

## 4. export：导出

先 dry-run：

```text
uv run <skill目录>/scripts/session_export.py export \
  --jsonl "<源文件>" \
  --out-dir "%USERPROFILE%\.claude\projects\<slug(skill-dev)>" \
  --cut-before "<uuid>"
```

dry-run 输出：

```text
source: ...
target: ...
session: ...
cut-before: <uuid> (line N)
keep: X lines
drop: Y lines
last human: ...
last assistant: ...
```

确认后加 `--apply` 写入。

规则：

- 目标文件名保持 `<sessionId>.jsonl`。
- 同名目标已存在：先备份为 `<name>.bak-<YYYYmmdd-HHMMSS>`，再覆盖。
- sidecar 目录 `<sessionId>/` 一并复制；同名先备份。
- 不修改源文件；不修改 `cwd` 字段。
- 源文件就是目标文件（在 skill-dev 内触发）：加 `--rekey` 生成新 sessionId，源文件保持不变。
- 目标目录不存在时创建，并提示：若 `claude --resume` 看不到，先在 skill-dev 启动一次 Claude 生成项目目录。

## 5. verify：导出后校验

```text
uv run <skill目录>/scripts/session_export.py verify --file "<导出文件>" \
  --forbid-pattern "<导出指令 regex>"
```

检查项：

| 检查 | 期望 |
|---|---|
| 文件可逐行解析 | 全部通过 |
| `sessionId` 与文件名一致 | 一致 |
| 至少一条 human + 一条 assistant | 有 |
| 最后一条 human 不是命令 / 导出指令 | 是 |
| `parentUuid` 为 null 或指向更早记录 | 无悬空 |
| 最后一条 human 之后的 `tool_use` 都有 `tool_result` | 无悬空；更早的被中断调用只警告，不阻止 |
| `--forbid-pattern` 命中数 | 0 |

校验失败不交付，先修或换锚点重导。

## 6. resume 指引

```text
cd <配置的 skill-dev 路径>
claude --resume
```

在列表中选择导出的会话；或：

```text
claude --resume <sessionId>
```

**cwd 提示（必须告诉用户）**：

- 会话记录里的 `cwd` 仍是原项目路径，导出时故意不改。
- 恢复后第一件事确认当前工作目录；不是 skill-dev 就立即切换。
- 如果不切换，后续文件读写可能落到旧项目，改动会改错地方。

## 7. 故障排查

| 现象 | 检查 |
|---|---|
| resume 列表看不到 | 启动目录是否为 skill-dev；目标是否在 `~/.claude/projects/<slug(skill-dev)>`；文件名是否等于 sessionId；sidecar 是否复制 |
| resume 报解析错误 | 跑 `verify`；检查坏行、父链、悬空 tool_use；必要时换更早锚点重导 |
| 标题不显示 | 检查 sidecar `<sessionId>/custom-title.json` |
| locate 选错会话 | 用 `--session` 指定；检查多条并行会话的 mtime |
| 命令还没写入 jsonl | 加 `--wait`；仍失败就让用户确认当前会话 |
| 导出后仍有导出指令 | 检查锚点是否选在指令之后；换 `--cut-before` 精确锚点 |

## 8. 隐私

- 导出的 jsonl 可能含项目路径、代码、业务信息。
- 只写入 `~/.claude/projects/`，不要放进 git 仓库。
- `skill-dev-config.md` 在仓库源保持空模板；部署副本独立填写；分享前清空。
- 不要把导出文件提交到 git，也不要放进 skill 目录。
