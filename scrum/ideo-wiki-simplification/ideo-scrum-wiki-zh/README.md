# IDEO-Scrum 知识 Wiki 中文译本（信达雅阅读本）

> 翻译日期：2026-12-23（Asia/Shanghai）；同步日期：2026-12-27（Asia/Shanghai）；润色日期：2026-12-29（Asia/Shanghai）
> 原文基线：`S:\IDEO-Scrum\plugins\ideo-scrum-wiki\skills\wiki\`，仓库 `main` @ `50f6b8b`（`v0.10.2`，2026-12-27）；29 篇 Markdown 全量，零删节。

这是 IDEO-Scrum 伴生插件 `ideo-scrum-wiki` 的知识 Wiki 技能（`skills/wiki/`）全部 29 篇文件的完整中文译本，放在 SeaPawn 笔记库里，供 PO 有时间时慢慢读、边读边提意见。它是**阅读副本**，不是插件内容，不进 `@seapawn/ideo-scrum` 分发包；唯一真值仍是英文原文。伴生插件自 `v0.10.2` 起还另带按需调用的 `skills/second-opinion/SKILL.md` 与只读的 `agents/advisor.md`，二者不属于 `skills/wiki/`，不在本译本范围内。

## 读法与提意见

- 先看 [`_index.md`](_index.md) 找节点，再按域打开对应文件。想顺着规则主线读，可以从 [`SKILL.md`](SKILL.md) → [`workflows/stage-gates.md`](workflows/stage-gates.md) → [`workflows/team-and-refinement.md`](workflows/team-and-refinement.md) → [`workflows/lightweight-how-and-build.md`](workflows/lightweight-how-and-build.md) 读起。
- 提意见时直接说文件名、段落或贴中文原句（例如「`roles/delegation-and-authority.md` 第二段」），我会对照英文原句逐条核对。
- 如果只是译法不顺，我们改这份译文；如果是规则本身要改，源头改 `S:\IDEO-Scrum\plugins\ideo-scrum-wiki\skills\wiki\` 的英文，再同步这里。
- 读 `v0.10.1` 新增的多产品轨道规则时，记住 `<track>/scrum/` 指 monorepo 中某条产品轨道的 `scrum/` 目录；单根仓库或锁定 `.` 根轨道时就是 `scrum/`。原文里的 `一档`／`二档` Stakeholder 分别指只读评审者（Tier-1）与隔离沙盒动手体验者（Tier-2）。
- 读 `v0.10.2` 的变化时留意：原 `roles/second-opinion.md` 已拆为 `roles/escalation-tiers.md`（L1/L2/L3 升报分档）与伴生插件里独立的 `second-opinion` 技能 + 只读 `advisor` 子代理；译文里的 `second-opinion` 指这套伴生载体，升报边界见 `escalation-tiers`。

## 翻译体例

- **保留不译**：frontmatter 的 `name`、`aliases`、`sources`、`updated`；所有代码级字面量（文件路径、命令、字段名、日志表头、`Gate (...)` 文本、环境变量、`[[slug]]` 双链、`[RAW-..]` 出处标记）；以及 `> Source:` / `> License:` 两行法律出处原文。`description` 字段译为中文。
- **一一对应**：正文、标题、列表项、表格行与原文逐条对齐；Mermaid 结构、节点 id、关键字与 `flowchart TD` 原样保留，只把图内展示给人看的标签译成中文。原文 `[[slug]]` 双链保持原样，每个节点文件在 `_index.md` 中同时给出了相对路径。
- **术语对齐** `S:\IDEO-Scrum\docs\glossary.md` 的既有中英对照：Product Owner / PO、Product Goal、Sprint Goal、Sprint、Backlog、Stakeholder、Developer、Master、Supporter、PBI、DoD、AC 等专名保留英文；product log 产品日志、sprint log 冲刺日志、IDEO log IDEO 日志、board 看板、Gate 阶段门、checkpoint 检查点、refinement 精化、small Sprint 小冲刺、Increment 增量、Commitment 承诺、Guardrail 护栏、role card 角色卡、fresh subagent 全新子代理、written handover 书面授权／放权、Outcome Done 结果完成、Output Done 产出完成、the five modes 五模式（Empathize 共情、Define 定义、Ideate 构思、Prototype 原型、Test 测试）；`v0.10.1` 起新增：track 轨道、Tier-1 一档（只读评审者）、Tier-2 二档（隔离沙盒动手体验者）、`### Proposal` 提案（中文日志写作 `### 方案`／`### 原型方案`）、`WatcherSnapshotState` 原样保留。`v0.10.2` 起新增：companion 伴生（插件／技能）、`second-opinion` 与 `advisor` 原样保留（作载体名时不再意译为「第二意见」）、escalation tiers 升报分档、counter-view 反对视角、formative 形成性。
- **退役旧规**：原文 `(was X until YYYY-MM-DD)` 译作「YYYY-MM-DD 之前是 X」，原日期与旧规标识照留，方便对照规则演进。

## 文件地图（29 篇 + 本说明）

**入口与总纲**

- [`SKILL.md`](SKILL.md) —— Wiki 技能入口：使用协议、出处与冲突、宿主开关、总览流程图。
- [`_index.md`](_index.md) —— 全文唯一完整目录，四域 27 个主题节点的索引与一句话提要。

**角色与职权（`roles/`，7 篇）**

- [`five-roles.md`](roles/five-roles.md) —— 五种角色、内核加载顺序、Monorepo 双轨入口、单 Master 范围、Developer 执行边界。
- [`context-protection.md`](roles/context-protection.md) —— SM 上下文守护、SuperAgent 简报、分层 Workflow、直言敢谏、评审分派与两档 Stakeholder 路由。
- [`delegation-and-authority.md`](roles/delegation-and-authority.md) —— 与 PO 对等的 100% 可授权上限、书面授权、对外与不可逆动作护栏。
- [`escalation-tiers.md`](roles/escalation-tiers.md) —— 按 PO 意图划分的 L1/L2/L3 升报分档、沉默绝不授权 L3 的硬停、伴生 `second-opinion`（`advisor`）路由与形成性边界。
- [`supporter-relay.md`](roles/supporter-relay.md) —— 不做独立决策的 Supporter：可选离线静态看板快照、非源码事务、硬性禁令、原话转达。
- [`stakeholder-review.md`](roles/stakeholder-review.md) —— 一档只读 Stakeholder 隔离、`§2.1` 角色卡、可见性边界与形成性／正式召唤边界。
- [`stakeholder-sandbox.md`](roles/stakeholder-sandbox.md) —— 二档动手体验者 Stakeholder：零配置沙盒子会话、可选 `.claude/agents` 角色卡、盲测 `cwd` 隔离、模式切换与 4 条硬性沙盒红线。

**工件与工作区（`artifacts/`，6 篇）**

- [`scrum-workspace.md`](artifacts/scrum-workspace.md) —— `<track>/scrum/` 极简布局、`.ideo-scrum-tracks`、零冲刺归档、`docs/` 与记忆路由。
- [`commitments-and-dod.md`](artifacts/commitments-and-dod.md) —— 固定承诺、双重 DoD 护栏、零推断表契约、承诺 hook 与 Monorepo `.track`/`.fp` 锁。
- [`product-log.md`](artifacts/product-log.md) —— `ProductBacklog.md` 操作规则、空白页先共情、扁平 `## 3` PBI 卡片。
- [`stateless-board.md`](artifacts/stateless-board.md) —— 常驻单/多轨 `scrum-board-server.py`（`WatcherSnapshotState`）与离线 `ScrumBoard.html` 快照的生成、发现与 DOM 安全。
- [`board-extraction.md`](artifacts/board-extraction.md) —— `board-data` JSON 提取契约、三列 `How` 的 `Done` 勾选与已知编号归属、5 道 Gate 与旧格式硬停。
- [`terms-and-templates.md`](artifacts/terms-and-templates.md) —— 纯骨架模板、朴素日志名、偏离记录、先落盘再评审、冻结引文。

**工作流与阶段门（`workflows/`，11 篇）**

- [`stage-gates.md`](workflows/stage-gates.md) —— 五道 Sprint 阶段门、五道 IDEO 模式门、目标重读与 Git 边界。
- [`timed-waiting.md`](workflows/timed-waiting.md) —— 可选开启的 5 分钟软门、定时器布置与取消、不可逆动作熔断。
- [`sprint-setup-and-splitting.md`](workflows/sprint-setup-and-splitting.md) —— 分支 1:1 绑定、小冲刺、无截止日节奏、依实证拆分。
- [`team-and-refinement.md`](workflows/team-and-refinement.md) —— `What` 之前的团队/worktree 拉齐、`§2.1 Map` 与自由精化 `§2.2`。
- [`lightweight-how-and-build.md`](workflows/lightweight-how-and-build.md) —— 极简三列 `| Done | Slice | Actionable Plan |` 的 `How`、表下细节、按需 `Ideate`、协作者校准。
- [`increment-and-handback.md`](workflows/increment-and-handback.md) —— 有界施工、越界退单、`Test` 之前硬停与不动第 5 章的返修。
- [`session-handoff.md`](workflows/session-handoff.md) —— 磁盘日志即交接账本、活头部、第 4 章实录、检查点与临时 Daily Scrum。
- [`independent-test.md`](workflows/independent-test.md) —— 非施工方 `## 5. Test`、冻结判据、检查校准、两档 Stakeholder 评审与三类证据记录。
- [`sprint-close-and-retro.md`](workflows/sprint-close-and-retro.md) —— 统一 Review 收官（保留未应用的 `ideo-*/` 原型）、产品日志刷新、Retro 记忆、单一收官提交与 push 边界。
- [`ideo-discovery-and-prototypes.md`](workflows/ideo-discovery-and-prototypes.md) —— IDEO 五模式探索、内联 `### Proposal`、`ideo-*/` 精简日志、五道模式门与保留原型的收官。
- [`ideate-brainstorm-chain.md`](workflows/ideate-brainstorm-chain.md) —— 头脑风暴先行的 `Ideate` 链：外层品味碰撞、纯问题框架三方法子代理、三视角错峰与 `### Proposal` 收敛。

**架构与偏离（`architecture/`，3 篇）**

- [`dual-host-architecture.md`](architecture/dual-host-architecture.md) —— 双插件单向零耦合边界、`raws/` 排除、Claude Code 开关与 hooks。
- [`dsh-runtime.md`](architecture/dsh-runtime.md) —— DSH 的 `Config.rules` 开关、目录映射、安全分块、预载与压缩重载。
- [`departures.md`](architecture/departures.md) —— 对官方 Scrum/SGEP 的唯一有意偏离（`only-po-human`）。

## 原文对照

```powershell
git -C S:\IDEO-Scrum diff --no-index --stat -- plugins/ideo-scrum-wiki/skills/wiki S:\SeaPawn\notes\ideo-scrum-wiki-zh
```

英文原文任一文件都在 `S:\IDEO-Scrum\plugins\ideo-scrum-wiki\skills\wiki\<同路径>`；本目录的文件名与相对路径与原文逐一对应。
