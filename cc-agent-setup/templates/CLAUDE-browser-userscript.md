# CLAUDE.md

> **可复用项目规范模板（浏览器用户脚本类）**，由 `cc-agent-setup` skill 提供：在空目录触发 `/cc-agent-setup`，自动复制本文件为目标项目的 CLAUDE.md 并执行【一次性】初始化；亦可手动复制本文件到新项目根目录，对 Claude 说「按 CLAUDE.md 初始化项目」。初始化完成后，Claude 会自动删除【一次性】章节，并在文件组织树中给实际存在的目录/关键文件加 ✓、项目特有目录加 +。
> 模板权威源位于 `cc-agent-setup` skill 的 templates/ 目录。

## 项目简介

- 脚本名称：<!-- TODO: 初始化时填写 -->
- 一句话目标：<!-- TODO: 初始化时填写 -->
- 目标站点/匹配规则：<!-- TODO: 初始化时填写 -->
- 脚本管理器：<!-- TODO: 初始化时填写（默认 Tampermonkey） -->

## 语言约定

- 与 Claude 沟通、代码注释、TODO、计划文档：中文
- 代码标识符（变量/函数/类/包名）、文件名、目录名：英文，禁止中文路径
- README 等对外文档：中英双语，先中文后英文

## Metadata 头规范

Userscript metadata block 统一格式：

```javascript
// ==UserScript==
// @name         <!-- TODO: 初始化时填写 -->
// @namespace    <!-- TODO: 初始化时填写 -->
// @version      0.1.0
// @description  <!-- TODO: 初始化时填写 -->
// @author       <!-- TODO: 初始化时填写 -->
// @match        <!-- TODO: 初始化时填写 -->
// @grant        <!-- TODO: 初始化时填写 -->
// ==/UserScript==
```

- 必填字段：`@name`、`@namespace`、`@version`、`@match`/`@include`/`@exclude`、`@grant`
- `@version` 遵循 SemVer，从 `0.1.0` 起
- `@match` 精确到路径或最小通配，避免 over-match；优先用 `@match` 而非 `@include`
- `@grant` 按需最小化，禁止 `grant *`；常见：`none`、`GM_addStyle`、`GM_setValue`、`GM_getValue`、`GM_xmlhttpRequest`
- 推荐字段：`@description`、`@author`、`@license`、`@run-at`、`@noframes`
- 发布字段（确定渠道后填写）：`@updateURL`、`@downloadURL`、`@supportURL`、`@homepageURL`

## 文件组织

**标记说明**：✓ 已建；+ 项目特有；无标记 = 通用落位建议（未建）。

```
├── <project-name>.user.js   # 单文件脚本主线
├── src/                     # 带构建工作区：源码
├── dist/                    # 构建产物
├── scripts/                 # 构建/发布脚本；业务逻辑放 src/
└── 根目录/                  # README / TODO / CHANGELOG / .gitignore 等全局文档
```

- 单文件脚本：主脚本 `<project-name>.user.js` 直接放仓库根目录
- 带构建工作区：`src/` 放源码，`dist/` 放构建产物，`scripts/` 放构建/发布脚本
- 根目录只放 README / TODO / CHANGELOG / .gitignore 等全局文档
- 目录按需生长，不预建空目录；初始化后在树中给实际存在的目录/关键文件加 ✓，项目特有目录加 +

## 版本控制

- Agent 只自动执行只读 git 命令；写操作仅在用户明确指示时执行
- 任务收尾给出提交建议（涉及文件 + 提交信息，约定式英文 + 中文注解，类型限 feat / fix / docs / style / refactor / test / chore）；`.gitignore` 禁止提交 `.env`、`node_modules/`、`dist/`、`.parcel-cache/`

## 合并冲突

- 先看三方信息：建议 `git config merge.conflictStyle zdiff3`（改本地配置，先征得用户同意），用 `git log --merge` / `git show` 了解双方意图；逐块说明双方改了什么、为什么
- 保留双方意图，禁止无说明丢弃一侧；无法兼顾时停下问用户；解决后重新加载脚本验证，不自动执行 merge/rebase

## 权限与安全

- `@match` 范围最小，`@grant` 仅申请必要 API
- 禁止 `eval`、`new Function`、将不可信输入拼入 `innerHTML`
- 跨域请求必须走 `GM_xmlhttpRequest` 并在 metadata 中声明；禁止绕过 CSP 的 hack
- 避免在页面上下文中注入可执行字符串；必须注入时用隔离包装并说明理由
- 不读取/写入 `document.cookie` 等站点敏感数据
- 用户输入、DOM 文本、URL 参数使用前做校验/转义

## 代码与 API 约定

- 脚本持久化数据使用 `GM_setValue` / `GM_getValue`，避免 `localStorage` / `sessionStorage`
- DOM 选择器优先用稳定属性（`id`、`data-*`），避免易变的 class
- 站点结构变化时给出可识别错误提示，禁止静默失败
- `// @run-at document-start` / `document-end` 必须有明确理由
- 第三方依赖通过 `@require` 引入，README 记录来源与版本；使用 Node 构建链时依赖项目级安装
- 错误处理：try/catch 包裹站点相关操作，错误输出到控制台并带脚本名前缀
- 注释写「为什么」不写「做什么」：记录非显然取舍、约束/不变量、站点行为怪癖与踩坑原因；公开函数写明用途、参数与副作用
- 注释与代码/测试矛盾时以代码与测试为准，并指出过时注释

## 浏览器兼容与测试

- 目标管理器：Tampermonkey 为主，Violentmonkey 为辅；Greasemonkey 4 单独评估
- 使用 `GM_*` API 前查表确认 TM/VM/GM4 支持情况
- 每次修改后：在目标站点刷新、开控制台、验证核心功能路径
- 测试清单：metadata 头无报错、`@match` 命中、功能正常、无控制台异常、禁用脚本后页面复原
- 发布前至少完成 Chrome + Firefox 验证

## 交付与部署

- 任何发布/更新操作前**必须向用户确认**：目标平台、版本号、更新说明、回滚/验证方案
- 发布渠道：Greasy Fork / OpenUserJS / GitHub raw / 私有托管
- 发布前检查：无测试代码、无 `console.log`、无硬编码密钥、metadata 完整
- 更新机制：`@updateURL` 指向 raw 文件；只有版本号 bump 才触发自动更新
- 破坏性变更：首位版本号 +1，并在 README/CHANGELOG 标注迁移说明

## 任务与版本

- `TODO.md`：三栏清单（待办 / 进行中 / 已完成）
- 大功能动手前：计划写到 `docs/plans/<功能名>.md`；重要取舍写清「选了什么、为什么、放弃了哪些备选」；文档说明写进正文，HTML 注释只用于待办占位
- `CHANGELOG.md`：每版记录变更
- 版本号规则：bugfix 末位 +1，新功能中间位 +1，破坏性变更首位 +1

## 章节维护

- 标注【一次性】的章节：执行完成后立即删除，并在文件组织树中给实际产物加 ✓、项目特有目录加 +
- 其余章节为常驻规范，默认保留；开发中若发现规范与现实矛盾，停下提示用户裁决
- 复制进项目后即为该项目自有规范，改动不同步回模板；确有通用价值的新规范经 `cc-agent-setup` 子功能的「可复用」路径写回模板库

---

## 【一次性】新项目初始化指令

> 本章节通常由 `cc-agent-setup` skill（`/cc-agent-setup` 触发）逐步执行；手动使用时由 Agent 按用户指令执行。全部完成后删除本章节，并在文件组织树中标记实际产物。

1. 询问用户：脚本名称、一句话目标、目标站点/匹配规则、脚本管理器 → 填入「项目简介」
2. 生成 `.gitignore`：以**最小必需集**开始，按实际生态追加

```gitignore
# 依赖与产物
node_modules/
dist/
.parcel-cache/
# 敏感信息
.env
# 日志与系统文件
*.log
.DS_Store
Thumbs.db
desktop.ini
```

3. 生成 `README.md`（中英双语：脚本名与简介、目标站点、安装步骤、功能说明、更新链接；先中文后英文）
4. 生成 `TODO.md`（三栏：待办 / 进行中 / 已完成）
5. 生成 `CHANGELOG.md`（标题 `# Changelog`，首条 `## [0.1.0] - 未发布`）
6. 若脚本确实需要密钥/环境变量，生成 `.env.example`（空模板，逐键注释用途，不留真实值）；否则跳过
7. 目录按需创建、不预建空目录；创建后在文件组织树中加 ✓，项目特有目录加 +：
   - 单文件脚本：根目录直接放 `<project-name>.user.js`
   - 带构建工作区：需要时再建 `src/`、`scripts/`、`dist/`
8. 按选定技术栈初始化（条件式）：
   - 纯 JS 单文件：跳过构建工具
   - TypeScript / 构建项目：Node → `npm init -y` 且安装项目级 dev 依赖；按需创建 `src/` 和构建脚本
   - 需要校验时：引入 ESLint / Prettier 作为项目级 dev 依赖
9. 创建首个用户脚本文件（单文件场景：`<project-name>.user.js`；构建场景：`src/main.user.js`），写入最小 metadata 模板
10. 删除本章节，在文件组织树中给实际存在的目录/关键文件加 ✓、项目特有目录加 +
11. 执行初始化检查清单：确认项目信息已填、所有 `<!-- TODO: -->` 占位符已处理、本章节已删除、文件组织树已标记实际产物
