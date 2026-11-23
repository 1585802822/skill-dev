---
name: skill-feedback
description: 当用户认为某个 skill 的使用结果未达预期、要求分析质疑并把反馈导出到 skill-dev 迭代时使用。本 skill 在当前项目就地分析用户质疑，逐条判断是否合理并归因（用户操作、上下文、模型能力、skill 缺陷、环境限制、任务不匹配），只提炼有证据的 skill 缺陷（没有就说没有），给出带改动安全审查的优化方案，再把截止到讨论结束的可 resume 会话导出到 skill-dev。手动进入（/skill-feedback）。English: Use when a user finds a skill's output unsatisfactory and wants the criticism analyzed and exported to skill-dev for iteration. Analyzes each concern in the current project, attributes it with evidence, reports real skill defects only when supported (otherwise says none), proposes changes with a change-safety review, and exports a resumable session truncated before the export instruction. Manual entry (/skill-feedback).
disable-model-invocation: true
---

# skill-feedback

> 把“这次 skill 没达到预期”变成可核查的归因、可安全执行的改动方案，并把讨论记录干净地送到 skill-dev。

本 skill 文件夹内的路径均相对本文件夹解析（`skill-dev-config.md`、`references/`、`scripts/`）。

## 适用与边界

适用：

- 用户在某项目使用某个 skill 后提出质疑，要求分析原因。
- 用户要判断质疑是否合理、是 skill 缺陷还是执行/上下文问题。
- 用户要把讨论记录导出到 skill-dev 继续迭代。

不适用：

- 用户直接要求改某个 skill——用 `/skill-creator`。
- 一次性的解释、翻译、润色。
- 没有具体使用结果的泛泛评价——先让用户给出最小案例。

自身边界：

- 只在当前项目分析；不跨项目猜上下文。
- 只导出会话，不在导出时修改 skill。
- 不强制把问题归因于 skill。

## 进入后第一步

1. 读 `skill-dev-config.md`：
   - `skill-dev 路径` 为空 → 问一次绝对路径，确认目录存在后写入。
   - `Claude 会话目录` 为空 → 默认 `~/.claude/projects`。
2. 判断模式：
   - 参数 `analyze` → 只分析，不导出。
   - 参数 `export` → 只导出，不重新分析。
   - 无参数 → 当前会话已有“质疑 + 分析”则进入导出确认；否则先分析。
3. 锁定被质疑的 skill：从当前会话最近调用的 skill、用户原话、相关文件路径中确认；不确定就问一次，不猜。

## 流程总览

| 阶段 | 做什么 | 产出 | 详见 |
|---|---|---|---|
| 1 锁定 | 确认 skill、文件版本、具体质疑 | 对象清单 | 本文件 |
| 2 归因 | 逐条判断合理性、主因/次因 | 归因表 | `references/attribution.md` |
| 3 缺陷 | 提炼 skill 缺陷；无则说无 | 缺陷清单 | `references/attribution.md` |
| 4 方案 | 改哪个文件、怎么改、优先级 | 优化方案 | `references/change-safety.md` |
| 5 安全审查 | 基线、分级、影响面、不利后果、权衡点 | 审查表 | `references/change-safety.md` |
| 6 导出 | 定位会话、截断、dry-run、写入 | 可 resume jsonl | `references/export.md` |
| 7 校验 | 内容断言、resume 指引 | 校验结果 | `references/export.md` |

## 1. 锁定对象

- 读被质疑 skill 的 `SKILL.md` 与相关 `references/`，确认它原本承诺什么。
- 把用户的质疑拆成独立条目并编号；一条质疑只对应一个可判断的问题。
- 记录使用场景：项目、任务、输入、实际输出、期望输出。
- 如果用户没给具体结果，先要一个最小复现案例；没有案例不做归因。

## 2. 分析质疑

按 `references/attribution.md` 执行：

- 每条质疑：是否合理（是 / 部分 / 否）+ 理由。
- 主因、次因（六类归因）。
- 证据：skill 原文、会话记录、工具输出、可复现性。
- 区分“skill 没写”和“写了但没执行”。

硬规则：

- 不因为用户质疑就认定 skill 有缺陷。
- 没有证据时写“可能性”，不写结论。
- 不把模型执行偏差算成 skill 缺陷，也不反过来替 skill 开脱。

## 3. 提炼缺陷

- 只有系统性缺陷才进入改 skill；个案偏差写“不改 skill，改执行方式”。
- 缺陷要具体到文件与位置：哪一节缺了什么、哪条指令矛盾、哪个示例误导。
- 没有缺陷就明说“本次没有发现 skill 缺陷”，并说明理由。
- 不确定的标“可能性 + 需要什么证据才能确认”。

## 4. 优化方案与改动安全审查

按 `references/change-safety.md`，每条方案必须包含：

- 改动级别 L0–L4。
- 基线四项：核心职责、触发与边界、不可删步骤、刻意取舍。
- 影响面：触发 / 适用 / 核心 / 输出 / 依赖。
- 不利后果 + 缓解。
- 权衡点（无法两全时）。
- 反事实测试：用 2–3 个非本案例输入走一遍。

禁止：

- 未经用户批准做 L4（删功能、改核心定义）。
- 用“加一条规则”解决本该用示例或边界说明解决的问题。
- 只验证质疑案例就宣布改动安全。

## 5. 导出

按 `references/export.md` 执行：

1. `locate --cwd "<当前项目>" --marker "<本次对话中的一句特征文本>"` 定位当前会话；歧义则停下，要求 `--session` 指定。marker 取用户质疑或讨论中的一句原文，不要取“导出”指令。
2. `inspect` 列出 human turns，确认截断点。
3. `export --dry-run` 展示：保留/丢弃行数、最后一条 human 预览、目标路径。
4. 用户确认后 `export --apply`。
5. `verify` 校验：不含导出指令、父链完整、无悬空 tool_use。

硬规则：

- 不导出“请把记录发到 skill-dev”这条指令本身及其后的元对话。
- 不修改源 jsonl；不改 `cwd` 字段。
- 同名目标先备份。
- 源文件就是目标时用 `--rekey`。

## 6. resume 指引

导出后告诉用户：

- 目标文件路径、sessionId。
- 在配置的 skill-dev 路径下运行 `claude --resume`，选择该会话；或 `claude --resume <sessionId>`。
- **cwd 提示**：会话记录的 cwd 仍是原项目。恢复后第一件事确认工作目录；不是 skill-dev 就立即切换，否则文件操作会落到旧项目。
- 在 skill-dev 里用 `/skill-creator` 执行改动。

## 必须遵守

- 手动触发，不自动介入普通质疑。
- 归因证据优先；无缺陷就说无。
- 改动安全审查不可省略；L4 必须用户批准。
- 导出前必须 dry-run + 用户确认。
- 导出记录不能包含导出指令本身。
- 路径从配置读，禁止硬编码。
- 仓库源 `skill-dev-config.md` 保持空模板；分享前清空。

## 参考文件索引

| 文件 | 何时读 |
|---|---|
| `references/attribution.md` | 第 2–3 阶段：判断归因与缺陷 |
| `references/change-safety.md` | 第 4–5 阶段：写优化方案与影响评估 |
| `references/export.md` | 第 6–7 阶段：定位、截断、导出、校验 |
| `scripts/session_export.py` | 执行定位、检查、导出、校验 |
