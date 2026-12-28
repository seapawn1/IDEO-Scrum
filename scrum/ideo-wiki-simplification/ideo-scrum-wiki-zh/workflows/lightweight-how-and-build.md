---
name: lightweight-how-and-build
description: "极简三列 `Done | Slice | Actionable Plan` 形式的 `## 3. How` 规划、表下细节、按需 `Ideate`、有界可写文件锁，以及协作者 Developer 校准。"
aliases: ["lightweight-how", "emergent How plan"]
sources: [RAW-01#1.2, RAW-02#1.3, RAW-04#1.2, RAW-04#1.3, RAW-05#1.3, RAW-08#1.5, RAW-09#1.1, RAW-10#1.3, SGEP-2026.1, Bootleg-2018, S31, S33, S34, S35]
updated: "2026-12-24"
---

# 轻量、随施工浮现的 `## 3. How` 规划

在 `Gate (How -> Increment)` 之前，Developer 在 `## 3. How` 起草一份极简的三列 `| Done | Slice | Actionable Plan |` 计划：`Actionable Plan` 控制在 1–2 句干练表述，多 PBI Sprint 在 `Slice` 中内联标注 `(PBI-xxx)`，微观决策与文件／管道细节下沉到表下要点中，仅在存在真实权衡时才引入 `Ideate`。随后在 `## 4. Increment` 施工期间，完成一项便严格在第 1 列 `Done` 标上 `✓`（待办留空，绝不用 `[x]`）；关于 Git 边界、停步待签与返修规矩，见 [[increment-and-handback]]。

## 极简的三列 `How` 表（`lightweight-how`）

- `## 3. How` 采用三列 `| Done | Slice | Actionable Plan |`（`| :---: | --- | --- |`）表格（`lightweight-how`，已取代 `no-steps`；`Actionable Plan` 每格只写 1–2 句干练表述）。在 `## 4. Increment` 期间，完成项在第 1 列（`Done`）严格只填 `✓`，待办留空（绝不用 `[x]`/`[ ]`/`Yes`/`Done`/`✔`/`✅`，也不得把 `✓` 放入第 2 列）。第 2 列（`Slice`）仅写干净的标题，多 PBI Sprint 再内联加上 `(PBI-xxx)` 标签（禁写 `PBI-10..PBI-12`/`PBI-10..11`/`(PBI-10, 11)` 这类简写）。文件边界、微观决策与 shell 的 `||` 管道一律下沉到表下的要点里，施工期间的进展记录仍留在 `## 4. Increment`（2026-12-13 前曾不设表格且不设勾选；2026-12-24 前曾为两列 `| Slice | Actionable Plan |` 并在第 1 列前加 `✓` 前缀；见 [[board-extraction]]）。[RAW-04#1.3, RAW-09#1.1, RAW-10#1.3, SGEP-2026.1]
- 在 `Gate (How -> Increment)` 之前（[[stage-gates]]），就把具体的微观决策与推荐默认值直接摊开写在 `## 3. How` 里，确保动手改源码前施工边界已清楚落定。[RAW-04#1.3, S34]
- 在有界修复或契约类 Sprint 中，须在 `Gate (How -> Increment)` 之前明确锁定可写与只读文件边界。若 `## 5. Test` 之后确实需要调整测试夹具，应在 `## 4. Increment` 里记录 SM 批准的白名单扩展，绝不悄悄修改文件（[[increment-and-handback]]）。[RAW-04#1.2, RAW-04#1.3, S33]

## 按需 `Ideate` 与协作者校准

- 工程路线清晰时无需刻意构思；但只要某项技术选型会改变「什么算证明」的语义或用户可见的价值边界，就必须先经过 PO（或获授权的 SM）检查点（[[delegation-and-authority]]）。[RAW-01#1.2, RAW-04#1.3, RAW-08#1.5]
- 若存在真正的 UX 或架构权衡，须先读 `ideate.md`，并在 `Gate (How -> Increment)` 之前引入 `Ideate`（[[ideate-brainstorm-chain]]、[[ideo-discovery-and-prototypes]]）。先在外层跑 `brainstorming.md`（搭配基于真实故事的 `cross-domain-reference-scan.md`）对齐 PO 的品味基线；再派发隔离的全新上下文子代理，仅传入纯问题框架——即 `POV + HMW + Design Guidelines + confirmed taste baselines + objective host physical bounds`（不传预筛过的点子池或合并后的先例摘要，禁止读取或照搬当前仓库的实现源码，且仅将 `AGENTS.md`／`CLAUDE.md` 视为外层外壳）。每个子代理按顺序执行：`brainstorming.md`（12–15 条不作评判的点子）→ `brainstorm-selection.md`（在同模型各通道间错开分配 `Rational choice`、`Most likely to delight` 与 `Long shot`，并可选加一路不设限的对照通道）→ `independent-solution-sketches.md`。最后衔接 PO 品味碰撞或 `prototype-to-decide.md`，并完成 `interaction-storyboard.md`。[RAW-04#1.3, RAW-05#1.3, Bootleg-2018, S31, S35]
- 在 `po-as-developer` 模式下（[[five-roles]]），先摸清事实并起草一份 `## 3. How` 靶子草案（strawman），再挑 2–4 个代表性样本校准品味（各站点的记录写入 `## 4. Increment`，见 [[session-handoff]]），随后独自完成收尾的管道活。[RAW-02#1.3, RAW-04#1.3, RAW-05#1.3, S35]

## 相关节点

- [[increment-and-handback]]（`workflows/increment-and-handback.md`）—— 第 4 章施工、停步待签与返修
- [[stage-gates]]（`workflows/stage-gates.md`）—— `Gate (How -> Increment)`
- [[board-extraction]]（`artifacts/board-extraction.md`）—— 三列 `How` 的 `Done` 勾选与归属
- [[team-and-refinement]]（`workflows/team-and-refinement.md`）—— `How` 之前的范围
- [[delegation-and-authority]]（`roles/delegation-and-authority.md`）—— 证明语义检查点
- [[ideate-brainstorm-chain]]（`workflows/ideate-brainstorm-chain.md`）—— 头脑风暴先行的 `Ideate` 与三视角错峰
- [[ideo-discovery-and-prototypes]]（`workflows/ideo-discovery-and-prototypes.md`）—— `Ideate` 方法与原型
- [[five-roles]]（`roles/five-roles.md`）—— `po-as-developer`
