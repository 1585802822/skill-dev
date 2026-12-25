# skill-feedback 设计与取舍记录

日期：2026-11-03

## 背景

用户经常在任意项目使用 skill；结果不如预期时，会直接提出质疑。此前流程有两个问题：

1. 分析容易顺着用户说“skill 有问题”，缺少归因和证据。
2. 导出会话时整份复制，把“请把记录发到 skill-dev”这条指令本身也带过去，污染迭代上下文。

`skill-feedback` 把流程固定为：就地分析 → 归因 → 缺陷提炼 → 改动安全审查 → 截断导出可 resume 会话。

## 关键取舍

### 1. 只手动触发

`disable-model-invocation: true`。普通质疑不自动进入整套流程，避免误触发；用户明确输入 `/skill-feedback` 才开始。

### 2. 导出可 resume 的 jsonl，而不是 markdown 简报

用户选择在 skill-dev 直接恢复会话继续迭代，jsonl 保留完整工具调用与上下文，比简报更完整。

代价：`cwd` 字段仍是原项目；导出时不改，只在 SKILL.md 和导出报告中显著提示“恢复后先确认工作目录”。

### 3. 截断用 human turn 锚点，不用行号

行号会随会话继续写入而变化；uuid 稳定。默认 `--cut-pattern` 只是兜底，实际优先 `--cut-before <uuid>`。

硬规则：最后一条 human 不能是命令或导出指令，否则拒绝导出。

### 4. 用 `--marker` 定位当前会话

同一项目可能有多个并行会话；`/skill-feedback` 命令消息也可能尚未以 human turn 形式写入 jsonl。`--marker` 用本次讨论中的一句原文匹配整份文件，比命令标签和关键词可靠。

歧义时停止并列出候选，要求 `--session`，不猜。

### 5. 不修改源 jsonl

只做前缀截断并复制；源文件只读。源文件就是目标文件时用 `--rekey` 生成新 sessionId，源文件保持不变。

### 6. 改动安全审查独立成 reference

用户明确担心“照单次案例改导致适用范围变小、核心功能被删”。`references/change-safety.md` 强制：

- 先抄基线（核心职责、触发边界、不可删步骤、刻意取舍）；
- 区分个案偏差与系统性缺陷；
- L0–L4 分级，L4 必须用户批准；
- 触发/适用/核心/输出/依赖/维护六面影响；
- 不利后果与权衡点显式写出；
- 2–3 个非本案例输入做反事实测试。

## 文件结构

```text
skill-feedback/
├── SKILL.md
├── skill-dev-config.md
├── references/
│   ├── attribution.md
│   ├── change-safety.md
│   └── export.md
└── scripts/
    └── session_export.py
```

## 脚本验证记录

2026-11-03 用 fixture 验证：

- `locate --marker` 正确选中目标会话；两个候选时退出 1 并列出。
- `inspect` 正确列出 human/command turn。
- `export --cut-before C1` 保留前 5 行，命令与工具调用未导出。
- `verify --forbid-pattern /skill-feedback` 通过；未截断的原文件被正确判失败。
- 同名目标再次导出时生成 `.bak-<时间戳>`。
- 源=目标目录加 `--rekey` 时生成新 sessionId，源文件 hash 不变。
- `quick_validate.py` 通过。

已部署到个人级 `~/.claude/skills/skill-feedback/`，部署副本的 `skill-dev-config.md` 已填 `A:\skill-dev`，仓库源保持空模板。尚未完成：真实项目新开会话的触发验收。

## 已知限制

- `locate` 依赖 `--marker`；不传时只能靠命令标签/关键词，可能选错并行会话。
- 目标目录若之前不存在，脚本会创建；但 `claude --resume` 是否立即识别取决于 Claude Code 版本，必要时先在 skill-dev 启动一次。
- `cwd` 不改是刻意取舍；恢复后必须手动确认工作目录。
- 历史中被中断的 `tool_use` 只警告不阻止导出；只有“最后一条 human 之后”的悬空调用才拒绝。真实会话常因用户打断留下历史悬空，过严会导致无法导出。
- 脚本不做敏感信息脱敏；导出前由用户确认路径与内容用途。
