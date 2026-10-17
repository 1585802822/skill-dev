# TODO

## 待办

- 真实使用中验证 cc-agent-setup 子功能全流程（选一个新项目类型走五步生成）
- 制定并记录多 skill 工作区测试规范（复制部署 → 新开会话 → 触发/不误触发 → 重新覆盖）
- 新增下一个 skill 时同步更新 README 索引表并按验收流程走一遍
- 需要时引入 node 环境（Prettier 格式化 + SKILL.md 自动校验脚本）
- 在真实 merge 冲突中验证新增的注释与冲突规范效果，按结果调整模板

## 进行中

（空）

## 已完成

- 2026-09-20：明确 skill-dev 为多 skill 权威源工作区，补全 CLAUDE.md / README.md 多 skill 说明
- 2026-09-20：cc-agent-setup skill 可移植性改进（重命名、去硬编码路径、按需技术栈、自校验脚本、角色泛化）
- 2026-09-18：CLAUDE.md 瘦身为纯规范（删「日常工作流程」与未来时条目，新增「流程归属」定分工边界）；模板与生成器同构去冗余（骨架删流程节、篇幅 ≤150 行不设下限、附录A 防重复、工具链条件式）
- 2026-09-18：skill-dev 应用 skill 工作区规范（CLAUDE-skill.md 适配初始化版），生成 README / TODO / CHANGELOG / .env.example
- 2026-09-18：new-project skill 升级双功能（初始化/整合 + CLAUDE.md 生成），模板与指引资产入库，移至仓库根目录，部署个人级
- 2026-09-18：收录 Anthropic 官方 skill-creator 指南
