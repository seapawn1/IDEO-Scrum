---
name: product-log
description: "`scrum/ProductBacklog.md` 操作规则：空白页先跑共情（Empathize）、禁写 TBD、角色协作图、分块 `## 3` PBI 卡片，以及状态与编号不变量。"
aliases: ["one-product-log", "ProductBacklog.md", "blank-page", "no-tbd", "numbers-not-ranks", "status-lives-here", "architecture-map", "markdown-and-git-only state", "DoD authoring anti-patterns", "listen-first product log"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-02#1.2, RAW-02#1.4, RAW-02#2, RAW-03#1.1, RAW-03#1.2, RAW-04#1.1, RAW-06#1.2, RAW-07#1.3, RAW-08#1.5, RAW-10#1.1, RAW-10#1.2, RAW-11#1.1, RAW-11#1.2, RAW-12#1.3, SG2020, SGEP-2026.1, S28, S29, S31, S33, S34]
updated: "2026-12-24"
---

# 产品日志（`scrum/ProductBacklog.md`）规则

每条产品轨道各维护一份活的产品日志 `<track>/scrum/ProductBacklog.md`（单根或锁定 `.` 根轨道时为 `scrum/ProductBacklog.md`；基于 `product-backlog-template.md`，无页头、无阶段门），作为承诺与 PBI 的唯一事实源。

```mermaid
flowchart TD
    INIT["初始化"] --> CLEAR{"目标清楚吗？"}
    CLEAR -- "否（不写 TBD）" --> EMP["Empathize + Define"] --> SET["1.1–1.3 承诺"]
    CLEAR -- "是" --> SET --> CTX["2.1–2.2 上下文"]
    CTX --> PBI["第 3 章 PBI 卡片"] --> SP["Sprint"]
    SP -- "Review" --> REV["删除冲刺夹，刷新第 3 章"] --> PBI
```

## 从零起步与承诺（`§§1.1–1.3`）

- 只维护一份 `ProductBacklog.md`（`one-product-log`）：从 `product-backlog-template.md` 初始化，或从 `README`、代码与 issue 中提炼。状态只保存在 Markdown 与 Git 中（`markdown-and-git-only state`，不同步外部追踪器）。修复类工作登记为小冲刺 PBI（[[sprint-setup-and-splitting]]），不塞进 `Product Goal`。[RAW-01#1.1, RAW-03#1.2, RAW-04#1.1, S28]
- `§1.1` 或 `§1.2` 尚未想清时，绝不写 `TBD`（`no-tbd`、`blank-page`）：先围绕人类与 AI 的需求做共情与定义（`Empathize` + `Define`），把未知项立为 PBI，或另开 `scrum/ideo-<suffix>/` 探索（[[ideo-discovery-and-prototypes]]）。[RAW-03#1.2]
- 先听 PO 讲清楚（`listen-first product log`）：`§1.1` 简明交代是什么、给谁用、怎么用（清单附在下方）；`§1.2 Product Goal` 只保留一个可观察的中期目标（不搞大杂烩；达成或放弃均须记明日期与证据，愿景放在下方，不设修订表）；`§1.3 DoD` 保持克制精选（`DoD authoring anti-patterns` 与目标写法见 [[commitments-and-dod]]）。[RAW-01#1.3, RAW-03#1.2, RAW-08#1.5, SG2020, SGEP-2026.1, S29]
- 问 PO 或开 Sprint 前，先查清仓库事实与 PBI 来历，再把选项连同推荐默认值打包成一批问题（`facts-then-questions`）。已满足或被否决的 PBI 直接在 `main` 上删除，提交说明写明理由，并在项目记忆里留一条「此路不通」的记录（[[sprint-setup-and-splitting]]）。[RAW-03#1.2, RAW-04#1.1, RAW-08#1.5, RAW-10#1.2, RAW-11#1.2]

## 上下文两节（`§§2.1–2.2`）

- 填好 `§2.1 Stakeholders`（`Who | What they want | When to summon`，可选 `Perspective and boundary`），供 [[stakeholder-review]] 召唤使用；若为空就问 PO。[RAW-02#2, RAW-03#1.2, S33, S34]
- `§2.2 Architecture`（`architecture-map`）只用 `flowchart TD` 画出人类与 AI 参与者的协作关系，不画内部技术设计（`no-technical-design`）。[RAW-03#1.2]

## PBI 账本不变量（`## 3`）

- PBI 编号（`PBI-001`……）是不复用的递增计数器（`numbers-not-ranks`），定位按编号，优先级按自上而下排列。新编号取以下来源最大值 `max + 1`：`## 3` 现存卡片、按轨道限定的 Git 历史（`git log -p -- "<track>/scrum/ProductBacklog.md"`，锁定子产品时绝不查裸的根 `scrum/`），以及归属该轨道的任何保留 `sprint-*` tag 注释（2026-12-14 前曾查 `scrum/sprint/README.md`）。[RAW-03#1.2, RAW-10#1.1, RAW-10#1.2, RAW-11#1.2, RAW-12#1.3, SG2020]
- `## 3` 统一写成项目符号卡片：`### <ID>: <Title>` 下挂加粗字段 `Status`/`Size`/`Place`/`User story`/`Refinement`（冒号 `:`/`：` 均可），不设内联归档（2026-12-13 前曾用七列表格与 `§3.2`；2026-12-22 前曾用 `### 3.1`/`####`）。`Status` 只维护在这里（`status-lives-here`），冲刺日志只引用编号。[RAW-03#1.2, RAW-10#1.1]
- `Size` 留给 Developer 估算（可空）。决策、来历、待定要点、`docs/` 链接与 AC 写进 `Refinement`（`精化`）；施工计划写进 `## 3. How`；本期范围与测试项写进 `SprintBacklog.md §2.2`（[[team-and-refinement]]）。[RAW-03#1.1, RAW-03#1.2, RAW-10#1.1, SGEP-2026.1]
- Review 时刷新本文件（[[sprint-close-and-retro]]）：删除已完成卡片，未完成条目留在 `## 3`；持久规格归入 `docs/`，死路结论记入记忆；已退役的说法改写转述（[[terms-and-templates]]），并修剪过期文字。[RAW-03#1.2, RAW-06#1.2, RAW-10#1.2, RAW-11#1.1, RAW-11#1.2, S28, S31]
- 在 Developer 的 worktree 中，`<track>/scrum/ProductBacklog.md`（以及所有兄弟轨道的 `scrum/`）必须保持 `0 B` 改动；SM 的记录暂存在 `SprintBacklog.md` 中，切换类冲刺除外（[[increment-and-handback]]、[[commitments-and-dod]]）。[RAW-01#1.3, RAW-03#1.2, RAW-06#1.2, RAW-12#1.3, S33, S34]
- 冲刺中途收到新请求（或经 [[supporter-relay]] 转达）时，直接在 `main` 上的 `<track>/scrum/ProductBacklog.md` 的 `## 3` 追加卡片（标记 `next`、`Size` 留空、写 `Refinement`），除非 PO 要求否则不动当前冲刺范围。单根或 `.` 根轨道的 `ScrumBoard.html` 刷新交由 `supporter` 或按需的看板请求处理，不因此打断冲刺中的 SM（[[stateless-board]]）。[RAW-02#1.2, RAW-02#1.4, RAW-03#1.2, RAW-07#1.3, RAW-10#1.1, RAW-12#1.3, S33, S34]

## 相关节点

- [[scrum-workspace]]（`artifacts/scrum-workspace.md`）—— 布局
- [[commitments-and-dod]]（`artifacts/commitments-and-dod.md`）—— DoD
- [[board-extraction]]（`artifacts/board-extraction.md`）—— 解析
- [[terms-and-templates]]（`artifacts/terms-and-templates.md`）—— 模板
- [[increment-and-handback]]（`workflows/increment-and-handback.md`）—— worktree
- [[sprint-close-and-retro]]（`workflows/sprint-close-and-retro.md`）—— Review
