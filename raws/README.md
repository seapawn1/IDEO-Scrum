# IDEO-Scrum 方法论原料库（`raws/`）

本目录是 **IDEO-Scrum 个人方法论与实战规约的持久原料层（Raw Sources Layer）**，对标 Karpathy **LLM-Wiki** 三层架构（`Raw sources → The wiki → The schema`）中的第一层与 Anthropic **Knowledge Wiki** 的溯源（Provenance）规范，供 Sprint 38（`PBI-109`）及后续迭代通过 LLM 编译与增量维护独立伴生插件 **`plugins/ideo-scrum-wiki/`（技能 `ideo-scrum-wiki:wiki`）**。

## 1. 架构定位与物理隔离红线

| 层级 / 目录 | 性质 | 放什么 | 是否进入双端发布包 / 外部手册 |
| --- | --- | --- | --- |
| 主插件 `plugins/ideo-scrum/` | 公共标准框架 + 纯格式骨架 | 三大原典内核（`ideo-kernel`、`scrum-kernel`、`sprint-kernel`）、零备注纯格式模板（`template/*.md`）、薄核原典角色入口（`commands/{master,developer,supporter}.md` + 只读 `agents/stakeholder.md`）、事实承诺提取钩子 | **是**（主发布物；对 `wiki` 与个人私货 **0 引用**） |
| 仓根 `raws/`（本目录） | 个人意志与实战规约原料层 | PO 拍板判断与原话理由、从主插件模板与角色命令剥离的自写规约、现行 `0.8.2` `Memory` 全量基线、SuperAgent 编排吸收项、实战反馈与冲刺复盘沉淀 | **否**（仅入本仓 Git 版本控制；严格排除在 `docs/` 外部用户文档、CC 双插件目录与 DSH `package.json` `files` 之外） |
| 伴生插件 `plugins/ideo-scrum-wiki/` | 编译产物层（可真关） | 由 LLM 从 `raws/` 编译并维护的互链方法论 Wiki（Sprint 36 先承载过渡规约，Sprint 38 正式全量编译切流） | **是**（独立可选伴生插件；在 CC 禁用或 DSH `Config.rules="off"` 时物理卸载零残留） |
| 项目工作区 `scrum/` | 本项目自身开发账本 | 用本插件开发本插件的活日志、无状态看板、归档与一次性反馈收件箱 | **否** |

## 2. 篇目索引（`01–07`）

| 编号与文件 | 覆盖范围（对标原 `Memory` 6 大章 83 条 + 14 份 `details/*.md` + 剥离备料 + 历史反馈） |
| --- | --- |
| [01-philosophy-and-commitments.md](01-philosophy-and-commitments.md) | 双插件「纯骨架 vs 个人思想」总哲学、`only-po-human` 注意力经济学、四大固定承诺与单行表注入、起草前原典必读、全权书面移交的 6 条绝对禁区、规约弹性与偏离留痕 |
| [02-roles-and-superagent-orchestration.md](02-roles-and-superagent-orchestration.md) | 5 参与方体系（PO + `master` / `developer` / `supporter` + 只读 `stakeholder` Agent）、命令改名 `master` 与子代理免背大内核、SuperAgent 上下文保护与 `≤ 30` 词派单、独立 Dev 召齐与 worktree 解耦、超范围显式 `handback`、Supporter 三级分流与 `PO (via Supporter)` 转达链、外部视角角色卡与防自审 |
| [03-product-log-and-scrum-architecture.md](03-product-log-and-scrum-architecture.md) | `scrum/` 四层完整目录架构、`ProductBacklog.md` 去顶行与无阶段门设计、空白页共情起步、事实自查合并提问、产品陈述／Product Goal／`§1.3` 双层 DoD 护栏、`§2.1` 角色卡表、`§2.2` 顶层流程图、7 列 PBI 全生命周期与变更归 Git（`SP-2`） |
| [04-sprint-flow-gates-and-lightweight-how.md](04-sprint-flow-gates-and-lightweight-how.md) | `solo + AI` 冲刺切分准则（按结构／试跑验证边界而非人类双周疲劳）、并行冲刺 WIP 与共用文件护栏、4 道显式 `Gate`（砍掉 `Increment → Test` 门，支持书面移交 SM 代签）、`§2.1` 纯体验按需 Map（彻底剥离冲刺 HMW）、`§2.2` 自由 Scrum Refinement、纯轻量涌现式 `## 3. How`（废除固定 4 列工作项表）、`## 4. Increment` 续接交接与自检留第 4 章 |
| [05-ideo-toolbox-and-disposable-prototypes.md](05-ideo-toolbox-and-disposable-prototypes.md) | IDEO 五模式按需共享工具箱定位、内联 1–2 方法 vs 独立 `IdeoBacklog.md`、`## 2. Define` 双轨 `2.1 POV`（三要素表 + Bootleg 四段填空）与 `2.2 HMW` 归位、4 道模式 `Gate`（砍掉 `Prototype → Test` 门以守护连体实验）、盲点直问 PO、子代理隔离发散与品味碰撞（禁投票）、一次性原型禁入增量与测试证据永久归档 |
| [06-closing-review-retro-and-release.md](06-closing-review-retro-and-release.md) | 正式 `## 5. Test` 独立审阅（施工者禁自审、标准先行冻结、脚本误判逐案复盘、Output/Outcome/Risk 三账分记）、`Gate (Test → Close)`、Review 压缩归档与 `ProductBacklog` 保鲜、Retro 独立可检索记忆条目（禁写总结档与污染指令文件）、单提交收官与 worktree 退出合并顺序、对外发布 PO 专有授权 |
| [07-board-departures-and-dual-host-boundary.md](07-board-departures-and-dual-host-boundary.md) | 无状态 `ScrumBoard.html` 读取契约与 `## 2.` 新提取锚点（衔接远期 `PBI-124`）、CC 双插件 `PostToolUse(Skill)` 零噪声精准唤起与 DSH `export const Config` 挂载期真卸载、跨插件去相对路径死链、7 处官方指南有意偏离（Scrum Guide / SGEP 6 处 + d.school 1 处）校准表 |

## 3. 文件元信息与生命周期约定

1. **状态演进**：初版整理落盘时 `status: draft-v1-awaiting-po-review`，清晰区分 **`[PO 已拍板]`**（附时间与会话／提交锚点）与 **`[现行基线待复核]`**（源自 `0.8.2` `Memory` 或刚从旧模板／旧命令剥离的自写规约，绝不伪造 PO 原话）；经 PO 逐篇深聊修订确认后，切换为 `status: immutable-raw` 封板。
2. **封板后只增不改**：已标 `immutable-raw` 的历史原料文件不再静默覆写；日后新冲刺或新反馈产生认知推翻时，新增后续编号原料档并在 `supersedes_or_tensions` 字段显式声明覆盖关系，交由 LLM-Wiki 编译器执行增量归并与矛盾消解。
