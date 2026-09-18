---
name: new-project
description: 在空目录按规范模板初始化新项目——复制 d:\project\cc-use\CLAUDE.md 为当前项目的 CLAUDE.md，并执行其【一次性】初始化指令（git init、生成 README/TODO/CHANGELOG/.gitignore/.env.example、建 src/tests/docs 目录、按技术栈初始化、首提交）。仅在用户明确要求初始化新项目时使用。
disable-model-invocation: true
allowed-tools: Bash(git init *), Bash(git add *), Bash(git commit *)
---

按规范模板初始化当前目录为新项目。

## 步骤

1. **前置检查**：确认当前目录为空（或仅含无关紧要的杂项）。若目录已有代码，先向用户确认是否继续。
2. **复制模板**：读取 `d:\project\cc-use\CLAUDE.md`，完整复制为当前目录的 `CLAUDE.md`。若该路径不存在，**停止并告知用户模板权威源缺失**，不得凭记忆重构模板内容。
3. **执行初始化**：按 CLAUDE.md 中【一次性】新项目初始化指令逐步执行（询问项目名称/一句话目标/技术栈 → `git init -b main` → 生成 .gitignore/README/TODO/CHANGELOG/.env.example → 建目录 → 按技术栈初始化 → 首提交）。模板要求的确认流程（如安装 uv 前的声明确认）照常执行。
4. **收尾**：删除 CLAUDE.md 中的【一次性】章节，填写「项目产物说明」；向用户总结生成了哪些文件与目录。

## 注意

- 模板唯一权威版本在 `d:\project\cc-use\CLAUDE.md`：改规范改那份，不要改各项目里生成的副本
