---
name: ideo-discovery-and-prototypes
description: "与 Sprint 平级的 `scrum/ideo-*/` 文件夹、内联 `### Proposal`、简表配四段展开的 `§2.1` POV、五道模式门、原型规范，以及可留存未应用原型的收官流程。"
aliases: ["open-ideo-log", "IdeoBacklog.md", "IdeoBacklog Proposal section", "diverge-first", "fresh subagent ideation", "disposable prototypes", "IDEO zero-archive closeout", "keep-test-evidence", "prototype-not-increment"]
sources: [RAW-01#1.2, RAW-01#1.3, RAW-02#1.4, RAW-03#1.1, RAW-04#1.3, RAW-05#1.1, RAW-05#1.2, RAW-05#1.3, RAW-06#1.1, RAW-07#1.2, RAW-07#1.3, RAW-08#1.1, RAW-08#1.3, RAW-11#1.1, RAW-11#1.3, RAW-12#1.3, SGEP-2026.1, MiniGuide-2010, Bootleg-2018, S28, S30, S31, S35, S36]
updated: "2026-12-24"
---

# IDEO 五模式探索、`### Proposal`、原型与收官

`ideo-kernel` 覆盖共情至测试五个模式（`Empathize`..`Test`），用于处理开放式问题：路径明确时直接跳过，仅需 1–2 个方法时内联使用，探索较重时则另开 `<track>/scrum/ideo-<suffix>/`（先发散再收敛的 `Ideate` 流程见 [[ideate-brainstorm-chain]]）。

## 三级分诊与内联 `### Proposal` 结构

- `ideo-kernel` 可独立拉取：即使 `ideo-scrum-wiki` 处于 `off` 状态，42 篇 `ideo-kernel` 方法（38 篇 *Bootleg* `CC BY-NC-SA 4.0` 与 4 篇 MIT）加 3 篇 `sprint-kernel` MIT 方法（标注 `Sprint Stage`：`Why..Test/—`，非瀑布流）也会自动触发（[[dual-host-architecture]]）。选用时先匹配 `Trigger`，再读对应模式文件与完整方法正文，并说明所选方法、选用理由与所属模式；角色配对上，SM+PO 负责 `Empathize`/`Define`/`Test`，Developer 负责 `Define`/`Ideate`/`Prototype`/`Test`（[[five-roles]]）。[RAW-05#1.1, RAW-07#1.2, RAW-08#1.3, MiniGuide-2010, Bootleg-2018, S28, S30, S31, S35]
- 三级分诊规则如下：路径明确则跳过；少量探索可在 `ProductBacklog.md`/`SprintBacklog.md` 内联 1–2 个方法（临时原型随 Sprint 收官删除）；需要独立推进时，在 `main`、当前分支或 `ideo-<suffix>` 分支上依据 `ideo-backlog-template.md` 创建 `<track>/scrum/ideo-<suffix>/IdeoBacklog.md`（单根/`.` 轨道下为 `scrum/...`）。该文件夹与 Sprint 平级（[[scrum-workspace]]），头部以纯文本裸写 `For: ../ProductBacklog.md` 或 `For: ../sprint-NN-<suffix>/SprintBacklog.md`（不加链接）；未落地的探索可继续保留。[RAW-03#1.1, RAW-05#1.1, RAW-07#1.3, RAW-12#1.3, S28, S30]
- 开篇须先写明 `Question:`（后续可随证据修订，[[commitments-and-dod]]）。hook 会跳过 `IdeoBacklog.md`（不设第 1 章表格，可选写 1–3 条 `Risk | Question`）；首个 `## ` 标题前的头部字段须保持 ASCII 键名：`Opened:`、`Question:`、`For:`、`Owner:`、`Now:`、`Waiting for PO:`（[[stateless-board]]）。[RAW-01#1.3, RAW-05#1.1, RAW-07#1.2, RAW-07#1.3, S28, S30]
- 在 `IdeoBacklog.md` 中，`## 3. Ideate` 下只保留精炼的头脑风暴要点、选项对比与品味碰撞记录（不堆积约 45 条原始点子）；定案方案（或跑 `prototype-to-decide.md` 时的 2–3 个候选）写入 `Gate (Ideate -> <Next mode or Close>)` 之前无编号的 `### Proposal` 小节（兼容 `### 方案`/`### 原型方案`，在 `board_check` 中为可选，[[terms-and-templates]]、[[board-extraction]]）。`## 5. Test` 证据与五道模式门同样内联保留，与 L0 维持 `0 B` 耦合（2026-12-24 前曾强制 `IdeoBacklog.md` 仅留极简摘要并外置到 `sketches/`）；平级的 `prototype/` 严禁进入增量（`prototype-not-increment`）。[RAW-05#1.1, RAW-05#1.2, RAW-05#1.3, RAW-07#1.2]

## `Define` 的双节结构与五道模式门

- `## 2. Define` 拆为两小节：`§2.1 Point of View` 先用 `User | Need | Insight` 简表列精炼短语，再于下方 `We met ...` 四段式陈述中展开上下文与洞察细节（模板注记 `0 B`，[[terms-and-templates]]）；`§2.2 How Might We` 用 `# | How Might We` 表承接，须从 POV 而非执行步骤出发提炼问题（`how-might-we-questions.md` 的 `Sprint Stage: —`，不放进 `SprintBacklog.md`，见 [[team-and-refinement]]）。[RAW-05#1.2, RAW-08#1.3, MiniGuide-2010, Bootleg-2018, S36]
- 全部五个模式（`1. Empathize`..`5. Test`，含 `Prototype`）均须设门 `Gate (<Mode> -> <Next mode or Close>)`（[[stage-gates]]；2026-12-12 前曾只有四道模式门）；`Prototype` 与 `Test` 阶段每次围绕单一变量迭代。[RAW-05#1.2, RAW-08#1.1, Bootleg-2018]

## 探索实践、原型与收官

- 在 `Empathize` 阶段，先收集 `"last time..."` 真实经历、变通做法、言行落差与原话，再讨论架构（同时覆盖人与 AI 参与者，价值判断归真人 PO，[[departures]]）；遇有盲点直接向 PO 提问，并配合 `scope-the-challenge.md` 先厘清接触面。[RAW-01#1.2, RAW-05#1.1, RAW-05#1.3, SGEP-2026.1, Bootleg-2018, S31, S35]
- `Ideate` 阶段按 [[ideate-brainstorm-chain]] 执行发散（`diverge-first`、`fresh subagent ideation`）：先在主线程外层与 PO 对齐品味，再派仅携带纯问题框架的全新子代理（`0` 当前源码抄写），分别沿三种不同筛选视角走完头脑风暴到草图方案，最后在不诱导投票的前提下收敛。[RAW-04#1.3, RAW-05#1.2, RAW-05#1.3, Bootleg-2018, S31, S35]
- 制作原型前先画 10–15 帧故事板（`interaction-storyboard.md`：第 1 帧须在弹窗／命令之外，使用真实文案与转场，并标出死胡同）。一次性原型（`disposable prototypes`）严禁混入增量；测试过程须留存证据（`keep-test-evidence`：记明参与者、真实反应及所回答的问题，区别于 [[independent-test]]）。[RAW-05#1.3, RAW-06#1.1, MiniGuide-2010, Bootleg-2018, S28, S31, S35, S36]
- `<track>/scrum/ideo-<suffix>/` 按统一的 Review + Retro 流程收官（[[sprint-close-and-retro]]）：将结论写入 `<track>/scrum/` 日志与 `docs/`；删除已收口的 `IdeoBacklog.md`、已合入的 `ideo-<suffix>` 分支及已应用或已废弃的条目，但**未采纳或暂缓应用的 `prototype/*` 可继续留在 `ideo-<suffix>/` 中**，直至后续落地或退役（做到 `0` 归档 `.md`、`0` 幽灵胶囊、`0` 跨轨道改动）。随后把 Retro 教训与负结果记入记忆、合入 `main`（不自动打 tag），根目录 `ScrumBoard.html` 交由 [[supporter-relay]] 或按需协助者刷新。[RAW-02#1.4, RAW-03#1.1, RAW-05#1.1, RAW-05#1.3, RAW-11#1.1, RAW-11#1.3, RAW-12#1.3]

## 相关节点

- [[ideate-brainstorm-chain]]（`workflows/ideate-brainstorm-chain.md`）—— `Ideate` 流程链
- [[five-roles]]（`roles/five-roles.md`）—— 模式分工
- [[scrum-workspace]]（`artifacts/scrum-workspace.md`）—— `ideo-*/`
- [[product-log]]（`artifacts/product-log.md`）—— 空白起稿
- [[stage-gates]]（`workflows/stage-gates.md`）—— 阶段门
- [[lightweight-how-and-build]]（`workflows/lightweight-how-and-build.md`）—— `How`
- [[stateless-board]]（`artifacts/stateless-board.md`）—— `ideos`
- [[sprint-close-and-retro]]（`workflows/sprint-close-and-retro.md`）—— Retro
