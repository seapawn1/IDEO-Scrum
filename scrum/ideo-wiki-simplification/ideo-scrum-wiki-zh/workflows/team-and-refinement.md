---
name: team-and-refinement
description: "SM 在 `What` 前拉起团队与 worktree、绘制可选的 `§2.1` 目标地图，以及开展自由形式的 `§2.2` Scrum 精化。"
aliases: ["sprint-what", "pre-What worktree setup", "free-form refinement", "acceptance-written-once", "sprint map", "AC What-How boundary", "Outcome Criteria in Refinement", "complexity-based PBI sizing"]
sources: [RAW-01#1.3, RAW-02#1.2, RAW-02#1.3, RAW-03#1.2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-05#1.2, RAW-06#1.1, RAW-07#1.3, RAW-08#1.3, RAW-08#1.5, RAW-12#1.2, SG2020, SGEP-2026.1, Bootleg-2018, S29, S30, S31, S32, S33, S34, S35, S36, S37]
updated: "2026-12-24"
---

# `What` 之前的团队拉起、冲刺地图与自由精化

在进入 `## 2. What` 之前，SM 先拉起 Developer 会话与 worktree 以便估算和对齐，再将可选的 `§2.1 Map` 与自由组织的 `§2.2 Refinement` 结合使用。

## `What` 之前的团队与 worktree 布置

- `Gate (Why -> What)` 签署后（[[stage-gates]]），SM 必须留在 `main` 上（切勿调用 `EnterWorktree`，否则会让 `use_worktree: false` 的子会话困在原地），并在 `.claude/worktrees/` 中拉起 Developer 会话（`use_worktree: true`，分支 `sprint-NN-<suffix>`，见 [[sprint-setup-and-splitting]]）。在多轨 Claude Code 仓库中，须在 `start_session` 里注明 `Active Scrum track: <locked_track>`，让 Developer 直接在 worktree 根目录经 `Skill(args="<locked_track>")` 锁定 `<locked_track>`，无需执行 `cd`（[[context-protection]]）。[RAW-02#1.2, RAW-02#1.3, RAW-04#1.2, RAW-12#1.2, S31, S32, S35, S36]
- CLI／DSH 端的 Developer 应保留 `main` 上无关的未提交改动，改用 `--worktree` 或 `EnterWorktree` 建树（绝不直接执行 `git worktree add`），随后运行 `git merge --ff-only main`（原生 worktree 可能默认从 `origin/main` 切出），并核实 `cwd`、分支与 `HEAD`；若 `change_directory` 要到下一轮才生效，第 1 轮须保持只读。[RAW-02#1.3, RAW-04#1.2, S32, S33, S34, S35, S36]
- `## 2. What` 阶段的职责分工如下：PO 负责定范围、排优先级与把控品味；Developer 负责指出盲点、给出 `Size` 并口头核对验收标准（AC）（`What` 之前发给 Developer 的简报仅用于估 `Size` 和划边界，绝不夹带 `"Refinement draft"` 或 `How`）；SM 执笔第 1、2、5 章及各阶段门，Developer 执笔第 3–4 章。[RAW-02#1.2, RAW-02#1.3, RAW-04#1.3, SG2020, S35, S36]
- `Why` 与 `What`（约 40–60 行）须由 PO 与 SM 亲自撰写，绝不让 Developer 代笔——经过两手转述的简报会让文字变得僵硬，还会悄悄削掉风险项。SM 先把 `Why + What` 提交到空闲的 worktree 上，保持 `main` 干净（[[session-handoff]]），既方便 Developer 对照代码核查 `What`，也让 `git diff` 能发现偏离。[RAW-02#1.2, RAW-02#1.3, RAW-04#1.1, RAW-04#1.3, S32, S33, S34]
- 在 `po-as-developer` 模式（[[five-roles]]）或 SM 独自处理 1–2 个文件的单人 Sprint 中（[[context-protection]]），可以跳过拉起 Developer，但 `§2.2` 的核心要素（入选预报、AC、DoD 与 `Test` 通过线）一项不能省，品味留到 `How`／`Increment` 阶段敲定（[[lightweight-how-and-build]]）。[RAW-02#1.2, RAW-02#1.3, S35, S36]

## 纯目标体验的 `§2.1 Map`

- 在 `Gate (What -> How)` 之前，可在 `§2.1 Map` 中画一张 5–15 步的 `flowchart TD`（也可省略）：参与者在上，结果在下，先勾画目标流程，再按 `sprint-map.md` 给受影响的步骤标上 `(PBI-xxx)`。若仍有未被任何 PBI 覆盖的步骤，须在结束 `What` 之前补立为 `ProductBacklog.md` 的新 PBI（[[product-log]]）。此处不画调用关系图，也不使用 `journey-map.md`。[RAW-03#1.2, RAW-04#1.3, SGEP-2026.1, Bootleg-2018, S30, S35, S36, S37]
- `§2.1` 只保留纯粹的冲刺地图，不放任何 HMW——常设 HMW 此前曾与 `§1.2` 风险重复，HMW 本应是从 `POV` 引出 `Ideate` 的工具。`sprint-kernel/methods/` 仅收录 `end-state-goal.md`、`risk-questions.md` 与 `sprint-map.md`（`<= 50` 个 LF 行，不含 `CC BY-NC-SA`，见 [[terms-and-templates]]）；`how-might-we-questions.md` 与 `journey-map.md` 留在 `ideo-kernel` 和 `IdeoBacklog.md §2.2` 中（[[ideo-discovery-and-prototypes]]）。[RAW-04#1.3, RAW-05#1.2, RAW-08#1.3, S36]

## 自由形式的 `§2.2 Refinement`

- `§2.2` 可自由组织，不写 `POV` 或 `HMW`（在 `sprint-backlog-template.md` 中留白，不设强制表格）。内容上需涵盖：用带 `PBI` 列的表格或 `Selected PBIs: PBI-xxx`／`选中条目：` 列出入选 PBI（[[stateless-board]]）、Developer 给出的 `Size`、全新起草的验收标准（`acceptance-written-once`，绝不照抄 `ProductBacklog.md` 中的 AC，见 [[product-log]]）、范围外边界、本期重点关注的 `§1.3` DoD（[[commitments-and-dod]]），以及冻结的 `Test` 通过线（[[independent-test]]）。[RAW-01#1.3, RAW-03#1.2, RAW-04#1.2, RAW-04#1.3, RAW-05#1.2, RAW-06#1.1, RAW-07#1.3, SGEP-2026.1, S29, S30, S36]
- 起草 `## 2. What` 前，须完整通读 `scrum-event-sprint-planning.md`、`scrum-artifact-product-backlog.md`，并按需通读 `define.md`（[[stage-gates]]）。把结果标准、依赖项与验收标准配套写清，在 `Gate (What -> How)` 之前与 PO 敲定范围，切勿在 `What` 阶段锁死 `How` 的架构。[RAW-01#1.3, RAW-04#1.3, SGEP-2026.1, S35, S36]
- Developer 仅依据架构耦合度、影响面与核验复杂度来判定 `Size`（`S`/`M`/`L`），绝不按会话数估算，也不设配额（`complexity-based PBI sizing`；2026-12-12 前曾规定 `S=1-2, M=3-5, L=>5`）。内聚的条目应保持完整，确需拆分时须依实证决定（[[sprint-setup-and-splitting]]）。[RAW-03#1.2, RAW-04#1.1, RAW-04#1.3, RAW-08#1.5, SG2020]
- `What` 写到可核查的验收标准即止（留指针即可，不必替 LLM 预先嚼碎消化）。先核对事实（[[product-log]]），再把需要 PO 拍板的权衡整理成表（列出问题、利弊与推荐默认值），方便 PO 一次回复敲定。[RAW-03#1.2, RAW-04#1.3, SGEP-2026.1, S32, S33, S34, S35]

## 相关节点

- [[stage-gates]]（`workflows/stage-gates.md`）—— `Why -> What` 阶段门
- [[sprint-setup-and-splitting]]（`workflows/sprint-setup-and-splitting.md`）—— 分支与拆分
- [[product-log]]（`artifacts/product-log.md`）—— PBI 与验收标准
- [[independent-test]]（`workflows/independent-test.md`）—— 冻结的 `Test` 通过线
