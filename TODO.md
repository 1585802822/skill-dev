# TODO

## 待办

- skill-feedback 验收：在任意项目新开会话手动触发 `/skill-feedback`，验证 `locate --marker` 定位、截断点排除导出指令、`export`/`verify` 与 skill-dev resume 流程
- learn-fast 0.17.0 验收（含 0.15.0 未完成项）：新开会话手动触发 `/learn-fast`；用「如何组织想法」验证生成句核心/分支同链/自编分类验证/主次三行/依据与验证块/旧版保留；用 Git rebase 验证不硬加分支或分类块，用 HTTP/2 验证不强行套动作，用「如何挑选笔记本电脑」验证自编分类标注，用翻译任务验证不进入学习流程；部署前询问个人级/项目级
- 真实使用中验证 cc-agent-setup 子功能全流程（选一个新项目类型走五步生成）
- 制定并记录多 skill 工作区测试规范（复制部署 → 新开会话 → 触发/不误触发 → 重新覆盖）
- move-project-folder 验收收尾：新开会话手动触发 `/move-project-folder` 确认进入流程（README 索引已同步，触发验证后本条目完结）
- 需要时引入 node 环境（Prettier 格式化 + SKILL.md 自动校验脚本）
- 在真实 merge 冲突中验证新增的注释与冲突规范效果，按结果调整模板
- 剩余未登记项目：`_Transfer-Station/test`（skill-dev 旧副本）、`_References/shop-hush`（嵌套项目）暂不登记；`mandarin-drills` 非本体系，不纳入
- speaking-analysis 的预处理/声纹代码待迁 `src/`（项目侧修正，模板已明确 `scripts/` 只放辅助脚本）
- build-knowledge-system 验收：新开会话手动触发 `/build-knowledge-system`，用 2~3 句中文确认进入流程；确认后再询问部署目标

## 进行中

（空）

## 已完成

- 2026-11-04：learn-fast 0.17.0 生成性核心/自编分类验证/主次门槛/旧版保留修订（静态校验通过；新会话动态验收待执行）
- 2026-11-03：新增 skill-feedback skill（就地归因 + 改动安全审查 + 截断导出可 resume 会话到 skill-dev；手动触发 `/skill-feedback`；已部署个人级，待新会话触发验收）
- 2026-11-01：learn-fast 逻辑重构（删除复习/时间盒/强制练习；核心识别按对象；文件按需；术语治理；user-profile 简化）
- 2026-11-01：新增 learn-fast skill（判型→多方案快学闭环→写入 Obsidian vault；反馈驱动个性化，user-profile.md 档案；手动触发 `/learn-fast`，已部署个人级；待新会话手动触发验收）
- 2026-10-31：新增 build-knowledge-system skill（搭建期/运转期双阶段引导，含证据分级与讹误修正）；图片素材目录加入 .gitignore
- 2026-10-31：build-knowledge-system 部署到 `D:\project\cc-work\.claude\skills\` 项目级试用
- 2026-10-18：cc-agent-setup 新增项目台账与按模板范围检查流程（`references/project-registry.md`）
- 2026-10-18：登记并更新 skill-dev、speaking-analysis、thesis 到项目台账
- 2026-10-18：模板与三个已登记项目统一使用目录树 ✓/+ 标记；软件模板明确 `src/` 与 `scripts/` 分工
- 2026-09-20：明确 skill-dev 为多 skill 权威源工作区，补全 CLAUDE.md / README.md 多 skill 说明
- 2026-09-20：cc-agent-setup skill 可移植性改进（重命名、去硬编码路径、按需技术栈、自校验脚本、角色泛化）
- 2026-09-18：CLAUDE.md 瘦身为纯规范（删「日常工作流程」与未来时条目，新增「流程归属」定分工边界）；模板与生成器同构去冗余（骨架删流程节、篇幅 ≤150 行不设下限、附录A 防重复、工具链条件式）
- 2026-09-18：skill-dev 应用 skill 工作区规范（CLAUDE-skill.md 适配初始化版），生成 README / TODO / CHANGELOG / .env.example
- 2026-09-18：new-project skill 升级双功能（初始化/整合 + CLAUDE.md 生成），模板与指引资产入库，移至仓库根目录，部署个人级
- 2026-09-18：收录 Anthropic 官方 skill-creator 指南
