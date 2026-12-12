---
id: RAW-03
title: "产品日志规约与 scrum/ 四层目录架构全貌"
captured_at: "2026-12-12T11:55:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
status: draft-v1-awaiting-po-review
sources:
  - "Sprint 36 PO 结对定案 (2026-12-12T11:04–11:20+08:00：删除 ProductBacklog 顶部 > Product Owner 行与全部模板 HTML 备注)"
  - "旧 plugins/ideo-scrum/template/product-backlog-template.md @ 0.8.2 剥离出的全部填写规则"
  - "plugins/ideo-scrum/skills/memory/SKILL.md (The product log 20 条 & About these rules 目录命名条款) @ 0.8.2"
  - "plugins/ideo-scrum/skills/memory/details/{product-log,folders,names,closing}.md @ 0.8.2"
  - "scrum/ProductBacklog.md PBI-109 (SP-2) & PBI-126"
supersedes_or_tensions:
  - "删除 product-backlog-template.md 顶部 `> Product Owner: <name> | Started: <date>` 元数据行（Git 已记录历史，解析器零依赖）"
  - "确立 scrum/ 四层目录架构（新增明确 scrum/documents/feedback/ 一次性反馈收件箱定位），并与仓根 raws/ 及公开 docs/ 正交分离"
---

# 03 · 产品日志规约与 `scrum/` 四层目录架构全貌

## 1. PO 核心判断与原话理由

### 1.1 `scrum/` 四层完整目录架构与仓内物理分界 `[PBI-126 / PO 已拍板]`
- **全部 Scrum 过程资产收拢在 `scrum/` 下**（若宿主项目原本已有特定历史归档子目录则兼容项目习惯），按生命周期与职责严格分为**四层**：

| 层级 | 路径 | 职责与读写性质 | 生命周期 |
| --- | --- | --- | --- |
| **第 1 层：唯一活产品账本** | `scrum/ProductBacklog.md` | 全项目唯一的长期活总账：承载 `Product`、`Product Goal`、`§1.3` 双层 DoD 护栏、`§2.1` Stakeholder 角色卡、`§2.2` 顶层体验/架构流程图，以及**全项目唯一的 PBI 状态真源（`§3.1` 未完 / `§3.2` 已完）** | 随项目常驻，每次 Sprint Review 刷新保鲜 |
| **第 2 层：无状态派生视图** | `scrum/ScrumBoard.html` | 从活日志（工作区 + 本地分支）单向渲染出的单页只读 HTML 总览；**自身不持有任何状态，也绝不反向改日志**（是否提交入 Git 由项目自定） | 随时可删、随时重算生成 |
| **第 3 层：活跃工作夹** | `scrum/sprint-NN-<suffix>/`<br/>`scrum/ideo-<suffix>/` | 正在进行中的单期冲刺文件夹（内放 `SprintBacklog.md` 与当期临时过程物）及不编号的多步探索文件夹（内放 `IdeoBacklog.md`、一次性原型与测试记录）。**原型只为学习存在，绝不进入第 3 层之外的产品 Increment，收官前必须清理** | 冲刺／探索进行期存活；Review 收官时压缩归档后清空目录 |
| **第 4 层：持久归档与收件箱** | `scrum/documents/`（含 `sprint/`、`ideo/`、`feedback/` 及跨期共享大文档） | • `sprint/`（或 `documents/` 根）：已收官压缩的 `sprint-NN-<suffix>.md` 关键决策档案<br/>• `ideo/`：已结束的 `ideo-<suffix>.md` 及永久保留的测试证据（无论结论最终是否开发均留存）<br/>• `feedback/`：跨项目／日常随手捕捉的**一次性反馈收件箱**（转正登记 PBI 或消化进 `raws/` 后即清理，未处理项不随无关冲刺乱提交）<br/>• 精化拆分出的超长设计／专题支撑文档（由日志链接引用，避免塞爆日志正文） | 归档日志与测试证据永久只读（事实错误除外）；`feedback/` 消化即删 |

- **与仓库其他目录的正交边界**：
  - **产品增量（Increment，如代码库本体与面向外部读者的 `docs/`、`README.md`）**：留在项目标准代码与文档目录中；`README` 只写项目是什么、文件地图（到文件夹一级）与授权，**当前冲刺进度绝不写进 `README`**。
  - **方法论原料库（仓根 `raws/`）**：仅在本插件类仓库存在，存放编译个人 Wiki 的不可变原料，不进 `docs/` 也不打入发布包。
  - **Retro 经验记忆**：只进宿主项目记忆库（如 Claude memory，一条教训一个独立文件），不塞进 `scrum/` 总结档，也不污染 `CLAUDE.md` / `AGENTS.md`。

### 1.2 产品日志极简纯头部与无阶段门设计 `[PO 已拍板 · 2026-12-12]`
- **彻底删除顶部 `> Product Owner: <name> | Started: <date>` 行**（PO `2026-12-12 11:04+08:00` 拍板：「产品日志这一行删掉，没有必要」）；同时 `ProductBacklog.md` **不设 `> Now:` / `> Waiting for PO:` 行**（这两行仅用于进行中的冲刺日志与 IDEO 日志交接），**也不设任何章节 `Gate` 阶段门**（产品日志是持续演进的活账本，而非线性闯关单）。

## 2. 机制边界与豁免（原 `ProductBacklog` 20 条与剥离模板备注全集）

### 2.1 新旧项目起步与空白页共情（`one-product-log`、`write-product-log`、`blank-page`、`facts-then-questions`）
- **统一入口**：无论全新项目还是接手老仓库，一律先建唯一一份 `scrum/ProductBacklog.md`；老仓库直接从现有 `README`、代码结构、issues 与计划中提炼现状入账，历史沿革留给 Git，不在产品日志里抄历史流水账。
- **空白页先共情再定标（`blank-page`）**：若一时写不出清晰的产品陈述（`§1.1`）或首个 `Product Goal`（`§1.2`），说明对用户与痛点的共情还不够——严禁硬编空话或填 `TBD`（`no-tbd`），应先拉起 `ideo-kernel` 的 `Empathize` 与 `Define`（1–2 个方法直接记在日志内，多方法／跨会话则开 `scrum/ideo-<suffix>/IdeoBacklog.md`），摸清人或 AI 参与者卡在哪里后再落笔目标，并可用 `risk-questions` 做早期目标压力检验。
- **事实先自查、提问一次性带推荐答案（`facts-then-questions`）**：AI 能从仓库或环境查到的事实绝不张口问 PO；必须请 PO 拍板的问题合并成一条编号消息，每题附上推荐选项与必要上下文。

### 2.2 第一章：产品陈述、Product Goal 与全产品 DoD（`§§1.1–1.3`）
- **`§1.1 Product`**：单行承诺表写 1–2 句「这究竟是什么产品、服务谁」；边界补充说明放表下正文，不混入表格单元格。
- **`§1.2 Product Goal`**：单行承诺表写**当前唯一一个中期可观察的产品未来价值状态**（参照 SG2020 *"describes a future state of the product"* 与 `end-state-goal`，先完成或显式放弃当前目标再开下一个，绝不写成遥远口号或功能任务表）。更改 `Product Goal` 须有推翻旧目标的实证（如 `Outcome Done` 观察信号变化），在表下记明变更日期与理由（日常条目调整历史归 Git 与归档日志，不在产品日志单开修订流水章，`SP-2`）。
- **`§1.3 Definition of Done`（`dod-in-product-log`、`dod-standards`）**：
  - 全项目唯一完整的 DoD 真源：**Outcome Done**（`Guardrail | Signal`，交付后用户／业务侧价值实现的观测信号）与 **Output Done**（`Guardrail | Standard`，每次增量出厂必须满足的硬质量标准）。
  - **只放全产品通用硬标准**：表述精确可核验；仅针对单条 PBI 或暂定的要求放进该 PBI 的验收标准（AC），不塞进全局 DoD。各期冲刺在 `SprintBacklog.md §2.2` 链接本节并圈定当期核验重点，但**绝不豁免或弱化任何一条适用标准**。

### 2.3 第二章：Stakeholder 角色卡与顶层架构图（`§§2.1–2.2`）
- **`§2.1 Stakeholders`（`stakeholder-table`）**：用 `Who | What they want | When to summon` 三列表维护利益相关者角色卡（每行一张角色卡）；若为空须主动询问 PO。唤起只读 `stakeholder` Agent 时即取其中一行作为外部审视身份。
- **`§2.2 Architecture`（`architecture-map`、`no-technical-design`）**：开篇放一张 **5–15 步自顶向下的 Mermaid `flowchart TD`**，顶部列出参与方（人类用户与 AI 会话／角色均列出），底部指向最终价值结果，仅在确有必要时补充简短子节。**严禁在产品日志中堆砌模块划分、函数签名等内部技术详设**（具体技术设计属于各期冲刺 `How` 与代码增量本体），也**不留 `TBD`**（未决点一律转成 `§3.1` 的 PBI 去冲刺或 IDEO 探索解决）。

### 2.4 第三章：7 列当前条目表与 4 列完成归档表（`§§3.1–3.2`）
- **`§3.1 Current items` 七列契约（`item-columns`）**：
  - `#`：唯一递增枚举号 `PBI-001`、`PBI-002`……（**编号仅作唯一身份计数，绝不代表优先级 `numbers-not-ranks`**；需要排先后时由 PO 调整行序或置顶标注）；
  - `Title`：简短标题；
  - `User story`：`作为 <§2.1 中的角色>，我想要……，以便……`；
  - `Place`：对应 `§2.2 Architecture` 流程图中的节点步骤或子节；
  - `Status`：**全项目唯一记录 PBI 状态之处（`status-lives-here`）**——如 `待选`（`waiting`）、`在 Sprint NN`（`in Sprint NN`）、`以后`（`later`）；冲刺日志只写 `PBI-xxx` 编号，绝不复写状态列；
  - `Size`：**专属 Developer 评估**（SGEP 原典原则；现行尺度：`S` 约 1–2 会话、`M` 约 3–5 会话、`L` 超过 5 会话且进冲刺精化时宜拆分或配清晰子边界）；
  - `Refinement`：来源、前置依赖、待决点与初步验收条件（产品日志不单设 Refinement 章节，最终精化在入选冲刺的 `SprintBacklog.md §2.2` 收口，`refine-in-sprint`；已在产品日志写清的 AC 冲刺日志不重复抄写，`acceptance-written-once`；拆分出的子项直接变成新行，大文件放 `scrum/documents/` 并在本列挂链接，`where-refined-content`）。
- **条目共决与保鲜（`items-with-sm`、`fresh-at-review`、`product-log-changes`）**：PO 与 Master 共同梳理条目（Master 与 Developer 负责提醒过载或过少）；每次 Sprint Review 时，已完成条目移入 `§3.2 Done and closed`（4 列：`# | Title | Result | Source`，`Source` 链向 `scrum/documents/` 归档冲刺日志），未完条目退回 `§3.1`，并顺手删掉已过时的描述文字，让产品日志永远只反映「此刻活着的真相」。

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 | 状态 |
| --- | --- | --- |
| 删除 `ProductBacklog.md` 顶部 `> Product Owner \| Started` 行及全部模板注释 | Sprint 36 PO 结对原话（`2026-12-12T11:04+08:00`） | **PO 已拍板** |
| `scrum/` 四层目录划分（含 `documents/feedback/` 一次性收件箱）与 `raws/`、`docs/` 正交隔离 | `PBI-126`、`SprintBacklog.md §3.3`、`details/folders.md` | **PO 已拍板** |
| 产品日志不设阶段门、不设 `Now / Waiting for PO` 行，是唯一 PBI 状态源 | `Memory: product-log-header`、`status-lives-here`、Sprint 36 `§2.2` AC | **PO 已拍板** |
| 空白页用 IDEO `Empathize/Define` 起步、不留 `TBD`、不写内部技术详设 | `Memory: blank-page`、`no-tbd`、`no-technical-design`、`details/product-log.md` | 现行定案 |
| 7 列 PBI 表（编号仅计数不代优先级、Size 归 Dev 估、大文档外置 `scrum/documents/`） | 旧 `product-backlog-template.md` 注释、`details/product-log.md`、SGEP Refinement | 现行基线 |
| 产品日志每次 Review 保鲜（完工入 `§3.2`、删过时文字、变更历史留给 Git 而非修订流水表） | `Memory: fresh-at-review`、`details/closing.md`、`PBI-109 (SP-2)` | 现行定案 |

## 4. 待 PO 深聊拍板焦点

1. **`Size`（`S / M / L`）的定义尺度**：现行 `details/product-log.md` 把 `S/M/L` 定义为「1–2 个会话 / 3–5 个会话 / >5 个会话须拆分」；结合你今天早上关于「AI 不会累，切分看结构复杂度与验证边界而不是工时」的反馈，`S / M / L` 在 Wiki 里要不要改成按**改动耦合面与验证复杂度**定义，而不是死数几个会话？
2. **`§2.2 Architecture` 的 `5–15 步` 限制**：产品日志的 `2.2 Architecture` 顶层流程图你希望继续保留「参与方在顶、结果在底、5–15 步 `flowchart TD`」这条指引吗？
