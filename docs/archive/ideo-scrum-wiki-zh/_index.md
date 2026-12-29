# IDEO-Scrum 知识 Wiki 索引

`ideo-scrum-wiki` 全部约定的完整目录。行动前请先按本技能的基准目录（base directory）阅读对应的 `<domain>/<slug>.md`。

## 从哪里开始

- **角色** — [[five-roles]]、[[context-protection]]、[[delegation-and-authority]]、[[escalation-tiers]]、[[stakeholder-review]]、[[stakeholder-sandbox]]。
- **工件** — [[scrum-workspace]]、[[commitments-and-dod]]、[[product-log]]、[[stateless-board]]、[[board-extraction]]。
- **工作流** — [[stage-gates]]、[[timed-waiting]]、[[team-and-refinement]]、[[lightweight-how-and-build]]、[[increment-and-handback]]、[[independent-test]]、[[sprint-close-and-retro]]、[[ideo-discovery-and-prototypes]]、[[ideate-brainstorm-chain]]。
- **架构** — [[dual-host-architecture]]、[[dsh-runtime]]、[[departures]]。

## 角色与职权

- [[five-roles]]（`roles/five-roles.md`）—— 五种角色、按序加载内核、Monorepo 双轨入口、单 Master 职责范围与 Developer 执行边界。
- [[context-protection]]（`roles/context-protection.md`）—— SM 上下文守护、`<= 30` 词简报、分层 `Workflow`、直言敢谏与评审分派。
- [[delegation-and-authority]]（`roles/delegation-and-authority.md`）—— SM 可获授权上限（与 PO 100% 对等）、书面授权与对外操作护栏。
- [[escalation-tiers]]（`roles/escalation-tiers.md`）—— 按 PO 意图划分的 L1/L2/L3 升报分档边界、沉默绝不触发 L3 授权的硬停、伴生 `second-opinion`（`advisor`）路由，以及形成性（仅作过程参考、不替代正式验收）边界。
- [[supporter-relay]]（`roles/supporter-relay.md`）—— 不做决策的 PO 秘书，负责可选静态看板快照、非源码事务、问题路由与原话转达。
- [[stakeholder-review]]（`roles/stakeholder-review.md`）—— 一档只读评审者 Stakeholder 的隔离机制、`§2.1` 角色卡、可见性边界与召唤规则。
- [[stakeholder-sandbox]]（`roles/stakeholder-sandbox.md`）—— 二档动手体验者 Stakeholder、模式切换、交互式 `Test` 门槛与 4 条临时沙盒红线。

## 工件与工作区

- [[scrum-workspace]]（`artifacts/scrum-workspace.md`）—— 整洁的 `<track>/scrum/`（不留归档文件）、`.ideo-scrum-tracks`、`docs/` 与记忆的分流规则，以及 Git 历史与保留的 tag。
- [[commitments-and-dod]]（`artifacts/commitments-and-dod.md`）—— 固定 `Commitment`、双重 `Guardrail` DoD、`Risk` hook 表、Monorepo `.track`/`.fp` 锁与标准读法。
- [[product-log]]（`artifacts/product-log.md`）—— `ProductBacklog.md`：先倾听、`no-tbd`、`§2.2` 架构图、扁平化 `## 3` 卡片，以及状态与编号的唯一真值。
- [[stateless-board]]（`artifacts/stateless-board.md`）—— 常驻单/多轨 `scrum-board-server.py`（`127.0.0.1`、`WatcherSnapshotState`）与离线 `ScrumBoard.html` 快照。
- [[board-extraction]]（`artifacts/board-extraction.md`）—— `board-data` 结构（schema）：短名、扁平化 `## 3`、三列 `How` 的 `Done` 勾选与归属、5 道 Gate 与旧格式阻断报错。
- [[terms-and-templates]]（`artifacts/terms-and-templates.md`）—— 纯 5-Gate 骨架、朴素日志命名、7 个 MIT 方法、偏离记录与冻结引文。

## 工作流与阶段门

- [[stage-gates]]（`workflows/stage-gates.md`）—— 五道 Sprint 阶段门（含 `Gate (Increment -> Test)`）、五道 IDEO 模式门、目标重读与 Git 范围。
- [[timed-waiting]]（`workflows/timed-waiting.md`）—— 可选开启的 5 分钟 `CronCreate` 软门模式、`+1m` 抖动偏移、`CronDelete` 与硬性熔断。
- [[sprint-setup-and-splitting]]（`workflows/sprint-setup-and-splitting.md`）—— 与分支 1:1 绑定、紧凑小冲刺、不设截止日与按实证拆分。
- [[team-and-refinement]]（`workflows/team-and-refinement.md`）—— `What` 前拉齐团队与 worktree、可选 `§2.1 Map`、自由形式 `§2.2` 与按复杂度定 `Size`。
- [[lightweight-how-and-build]]（`workflows/lightweight-how-and-build.md`）—— 极简三列 `| Done | Slice | Actionable Plan |` 的 `## 3. How`（第 1 列 `✓`、表下备注）与按需 `Ideate`。
- [[increment-and-handback]]（`workflows/increment-and-handback.md`）—— 限域的 `## 4. Increment`、逐文件暂存、退单、硬停（第 5 章保持 `blank` 留白）与返修（第 5 章保持 `untouched` 原样）。
- [[session-handoff]]（`workflows/session-handoff.md`）—— 以磁盘日志为交接账本、`Now`/`Waiting` 状态、错峰写入、`/compact` 与临时 Daily Scrum。
- [[independent-test]]（`workflows/independent-test.md`）—— 非施工方主持 `## 5. Test`、宁可缩小样本也不跳过的探针、门禁拦截自测、不拘泥字面的 AC 与三类证据记录。
- [[sprint-close-and-retro]]（`workflows/sprint-close-and-retro.md`）—— 统一的 Sprint/IDEO Review 收官（保留未应用的 `ideo-*/` 原型）、刷新产品日志、归入 `docs/` 与 Retro 记忆，并以单次提交合入 `main`。
- [[ideo-discovery-and-prototypes]]（`workflows/ideo-discovery-and-prototypes.md`）—— 内联与 `scrum/ideo-*/` 两种 `IdeoBacklog.md`（含 `### Proposal`）、五道模式门及保留原型的收官。
- [[ideate-brainstorm-chain]]（`workflows/ideate-brainstorm-chain.md`）—— 外层品味碰撞头脑风暴、仅带问题框架的三方法子代理，以及三视角错峰。

## 架构与偏离

- [[dual-host-architecture]]（`architecture/dual-host-architecture.md`）—— `ideo-scrum` 与 `ideo-scrum-wiki` 零耦合拆分、排除 `raws/` 及 Claude Code 开关。
- [[dsh-runtime]]（`architecture/dsh-runtime.md`）—— DSH `Config.rules` 开关、`<= 480` 目录映射、`> 8,192 cp` 分块、首轮预载与压缩重载。
- [[departures]]（`architecture/departures.md`）—— 对 Scrum/SGEP 的唯一一处有意偏离（`only-po-human`），与 `README.md` 逐字一致。
