---
name: scrum-workspace
description: "极简的 `scrum/` 布局：只放活跃日志与无状态看板（不留冲刺归档文件），其余分别归入 `docs/`、项目记忆与 Git 历史。"
aliases: ["scrum-layout", "sprint-folder", "zero sprint archive", "repository docs boundary", "active-path hook isolation"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-03#1.1, RAW-04#1.1, RAW-05#1.1, RAW-05#1.2, RAW-05#1.3, RAW-06#1.2, RAW-06#2.1, RAW-07#1.2, RAW-07#1.3, RAW-10#1.1, RAW-10#1.2, RAW-10#1.3, RAW-11#1.1, RAW-11#1.2, RAW-11#1.3, RAW-12#1.1, RAW-12#1.3, S29, S36]
updated: "2026-12-24"
---

# Scrum 工作区与目录结构

每条产品轨道的 `<track>/scrum/`（单根仓库或锁定 `.` 根轨道时为 `scrum/`）只放活跃日志，单轨下另配 `ScrumBoard.html`，不留任何归档日志。持久规格放仓库根 `docs/`，Retro 教训与死路结论记入项目记忆，冲刺历史则留在 Git 提交与保留的 `sprint-*` tag 中。

```mermaid
flowchart TD
    ROOT["{repo-root}/"] --> DOCS["docs/（持久规格与 ADR）"]
    ROOT --> SCRUM["scrum/（仅放活跃内容）"]
    SCRUM --> PB["ProductBacklog.md（PBI 唯一事实源）"]
    SCRUM --> SB["ScrumBoard.html（无状态视图）"]
    SCRUM --> ACT_S["sprint-NN-{suffix}/SprintBacklog.md（1:1 绑定分支；收官即删）"]
    SCRUM --> ACT_I["ideo-{suffix}/IdeoBacklog.md + prototype/（收官删日志；未应用原型可保留）"]
    ROOT -. "历史与记忆" .-> HIST["Git 提交（+ 保留／可选 tag）| 项目记忆"]
```

## 常驻文件与不留归档（`zero sprint archive`）

- 每条轨道各保留一份受 Git 跟踪的常驻 `<track>/scrum/ProductBacklog.md`（[[product-log]]）。单根或 `.` 根轨道可另配可选快照 `scrum/ScrumBoard.html`（[[stateless-board]]）：是否纳入 `.gitignore` 由仓库策略决定，不列入 `.worktreeinclude`，在 Developer 的 worktree 中为 `0 B`，也绝不被子轨道覆盖；常驻服务 `scrum-board-server.py` 则实时监测全部轨道。多产品 monorepo 会排除 27 类 fixture/test/build/隐藏目录段及嵌套 `.git`（或按 `.ideo-scrum-tracks` 清单指定），每个产品各自拥有 `<track>/scrum/`。[RAW-03#1.1, RAW-07#1.3, RAW-11#1.3, RAW-12#1.1, RAW-12#1.3, S29]
- `<track>/scrum/` 中不留任何冲刺或 IDEO 归档文件与索引。统一 Review 关闭活跃文件夹并合入 `main`，默认不自动打 tag；既有历史 `sprint-*` tag 与 PO 指定新建的 tag 则永久保留（2026-12-12 前曾放在 `scrum/documents/`；2026-12-14 前曾用 `scrum/sprint/` + `README.md`；2026-12-22 前曾默认自动打 `sprint-*` tag）。新 PBI 与冲刺编号限定在 `<track>/scrum` 范围内，综合活跃卡片与分支、`git log` 历史以及保留的 `sprint-*` tag，取最大值 `max + 1`（[[product-log]]、[[sprint-setup-and-splitting]]）。[RAW-03#1.1, RAW-05#1.3, RAW-06#1.2, RAW-07#1.3, RAW-10#1.2, RAW-11#1.1, RAW-12#1.3]
- 活跃路径发现只匹配带连字符的 `<track>/scrum/sprint-*/SprintBacklog.md` 与 `<track>/scrum/ideo-*/IdeoBacklog.md`（`active-path hook isolation`）。各 hook 与 `ScrumBoard.html` 会忽略只剩原型的 `ideo-*/` 文件夹、旧归档目录以及 `design-*/` 目录，防止过时承诺混入当前视图（2026-12-14 前曾读取 `scrum/sprint/README.md`；[[commitments-and-dod]]、[[stateless-board]]、[[board-extraction]]）。[RAW-01#1.3, RAW-03#1.1, RAW-05#1.1, RAW-05#1.3, RAW-07#1.3, RAW-10#1.3, RAW-11#1.3, RAW-12#1.3, S36]

## 活跃冲刺与平级 IDEO 文件夹

- 每个活跃的 `<track>/scrum/sprint-NN-<suffix>/SprintBacklog.md`（单根或 `.` 根轨道时为 `scrum/...`；`sprint-folder`）都与分支 `sprint-NN-<suffix>` 一一绑定。每条分支至多挂一个活跃冲刺；Review 时先整夹删除该冲刺文件夹，再合入 `main`（[[sprint-setup-and-splitting]]、[[sprint-close-and-retro]]）。[RAW-03#1.1, RAW-04#1.1, RAW-06#1.2, RAW-11#1.1, RAW-12#1.3]
- 多步探索放在与冲刺文件夹平级的 `<track>/scrum/ideo-<suffix>/` 下，并配同级 `prototype/` 目录存放原型资产。`IdeoBacklog.md` 内联记录 `## 3. Ideate` 下的精炼头脑风暴要点与选项对比、无编号 `### Proposal` 中的定案方向、`## 5. Test` 证据以及五道模式阶段门（2026-12-24 前曾强制将内容外置到 `sketches/`）。收官走统一的 Review + Retro：删除已收口的 `IdeoBacklog.md` 与已合入的 `ideo-<suffix>` 分支；尚未采纳或暂缓应用的 `prototype/*` 资产可留在原处，直至落地或退役（[[ideo-discovery-and-prototypes]]、[[sprint-close-and-retro]]）。[RAW-03#1.1, RAW-05#1.1, RAW-05#1.2, RAW-05#1.3, RAW-11#1.1, RAW-12#1.3]

## 持久内容的归宿与工作区边界

- 持久的架构、接口、研究与规格文档，以及需要同时对 CC/DSH 双宿主可见的架构／技术路线否决 ADR，一律归入仓库根 `docs/`，并在 PBI 的 `Refinement` 中以链接引用，不在 `scrum/` 里堆放参考性长文。[RAW-03#1.1, RAW-10#1.1, RAW-11#1.2]
- 仓库根 `raws/` 存放本 Wiki 的原始出处语料，与 `scrum/` 及公开的 `docs/` 分开，不打入分发的插件包（[[dual-host-architecture]]）。[RAW-01#1.1, RAW-07#1.2]
- 跨冲刺的 Retro 教训，以及被否决或放弃的 PBI 在流程、实验上的负结果（即「此路不通」的结论），只作为独立条目写入项目记忆，绝不放进 `scrum/`、`CLAUDE.md` 或 `AGENTS.md`（技术路线的 ADR 按上文归入 `docs/`）。冲刺历史留在 Git 提交与保留的 `sprint-*` tag 中（[[sprint-close-and-retro]]）。[RAW-03#1.1, RAW-06#2.1, RAW-11#1.2]

## 相关节点

- [[product-log]]（`artifacts/product-log.md`）—— 扁平 `## 3` 卡片
- [[stateless-board]]（`artifacts/stateless-board.md`）—— 看板发现
- [[board-extraction]]（`artifacts/board-extraction.md`）—— `board-data` 与报错
- [[sprint-setup-and-splitting]]（`workflows/sprint-setup-and-splitting.md`）—— 分支绑定
- [[ideo-discovery-and-prototypes]]（`workflows/ideo-discovery-and-prototypes.md`）—— `ideo-*/` 生命周期
- [[sprint-close-and-retro]]（`workflows/sprint-close-and-retro.md`）—— 收官、tag 与记忆
- [[dual-host-architecture]]（`architecture/dual-host-architecture.md`）—— `raws/` 排除
