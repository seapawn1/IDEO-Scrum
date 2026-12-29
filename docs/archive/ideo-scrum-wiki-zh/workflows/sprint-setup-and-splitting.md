---
name: sprint-setup-and-splitting
description: "Sprint 与分支的 1:1 绑定、轻量小冲刺、不设截止日的目标节奏，以及按实证拆分 Sprint。"
aliases: ["sprint-splitting", "no-end-date", "small Sprint", "branch-sprint binding", "staggered parallel Sprints", "pre-Sprint origin check", "single-Sprint hook constraint", "compaction-safe Sprint split", "mid-Sprint goal pivot"]
sources: [RAW-01#1.2, RAW-01#1.3, RAW-02#1.2, RAW-03#1.1, RAW-03#1.2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-05#1.1, RAW-07#1.1, RAW-07#1.2, RAW-11#1.1, RAW-11#1.2, RAW-12#1.3, SG2020, S28, S29, S30, S31, S35, S36, S37]
updated: "2026-12-24"
---

# 冲刺开工、分支绑定与拆分规则

每个 Sprint 都与一条 Git 分支及 `<track>/scrum/sprint-NN-<suffix>/SprintBacklog.md`（单根或 `.` 轨道下为 `scrum/...`）一一绑定，且不设日历截止日；仅在存在实机试跑依赖，或为了保持核验边界清晰时，才拆分为多个 Sprint。

## 1:1 分支绑定与轻量小冲刺

- 每个 Sprint 作为唯一的交付轨道（按需取用 [[ideo-discovery-and-prototypes]]），都须配对分支 `sprint-NN-<suffix>` 与 `<track>/scrum/sprint-NN-<suffix>/SprintBacklog.md`（单根或 `.` 轨道下为 `scrum/...`；模板为 `sprint-backlog-template.md`）。编号 `NN = max + 1` 按轨道独立递增，最大值需综合三处查找：该轨道的 Git 提交历史（执行 `git log --all --name-only --format= -- "<track>/scrum"` 检索 `<track>/scrum/sprint-<NN>-*/`）、触及 `"<track>/scrum"` 的活跃分支，以及归属该轨道且仍保留的 `sprint-*` tag；在非根子轨道上，须把子产品短名写入 `<suffix>`（如 `sprint-01-sensor-ble`），以免全仓分支或 tag 撞名。每个 Sprint 仅保留一个文件夹与一条分支（[[scrum-workspace]]），且 `## 1. Why` 只写 `§1.1–§1.2`（不写 MVP 清单或 `Map`）。[RAW-03#1.1, RAW-04#1.1, RAW-04#1.2, RAW-05#1.1, RAW-11#1.2, RAW-12#1.3, S28]
- 受限于单冲刺 hook 约束（`single-Sprint hook constraint`，见 [[commitments-and-dod]]），仅当当前产品轨道中只有一个活跃的 `<track>/scrum/sprint-*/` 文件夹时，hook 才会注入 `Sprint Goal` 与 `§1.2` 风险。因此，同一产品的并行 Sprint 必须通过 worktree 彼此隔离。[RAW-01#1.3, RAW-04#1.1, RAW-07#1.2, RAW-12#1.3]
- 耗时半小时到单个会话的工作，也按轻量小冲刺推进（`small Sprint`，每章 1–2 行即可）：照常经过 [[stage-gates]]，在 Review 时删除活跃文件夹并合入 `main`，默认不自动打 tag（2026-12-14 前曾归档至 `scrum/sprint/`；2026-12-22 前曾自动打 `sprint-*` tag；见 [[sprint-close-and-retro]]）。[RAW-04#1.1, RAW-11#1.1]
- 启动 Sprint 前要先做源头排查（`pre-Sprint origin check`）：回溯较早的 PBI，核实既有功能是否已满足 PO 意图（[[product-log]]）。对已满足或被否决的条目，直接从 `main` 分支的 `## 3` 中移除，在提交说明里写清理由，并在记忆里留一条「此路不通」的结论；切出 worktree 之前，先把上游依赖梳理清楚。[RAW-03#1.2, RAW-04#1.1, RAW-11#1.2, S30]

## 不设日历截止日的对话节奏

- 不设日历截止日（`no-end-date`）：AI 按对话回合推进，`Sprint Goal` 达成即收官。若目标已过时，由 PO 或获授权的 SM 取消本次 Sprint；这只是一条操作注记，不算约定偏离（[[departures]]）。[RAW-04#1.1, RAW-07#1.1, SG2020]
- 切勿在 Sprint 中途为了后续阶段而改写 `§1.1 Sprint Goal`（`mid-Sprint goal pivot`、`compaction-safe Sprint split`，见 [[commitments-and-dod]]）。过于庞大的 Sprint 容易在上下文压缩时丢掉细节，因此应二选一：要么先合入当前成果，别再打磨很快要被替换的文字（暂缓发版，把理由与被否决方案写入 `raws/` 或日志，并在下一个 PBI 上注明关键对话记录，见 [[session-handoff]]）；要么直接取消本轮 Sprint，保留可复用的提交，并入新的统一 Sprint。[RAW-01#1.2, RAW-01#1.3, RAW-04#1.1, RAW-04#1.3, SG2020, S36]

## 按实证拆分 Sprint vs 并行支流

- 绝不因为「两周做累了」而拆分（`sprint-splitting`）。仅在满足以下任一条件时，才按先后顺序拆分为多个 Sprint：(1) 前一段工作必须先合入或升级，才能供下一段做实机试跑；(2) 合并后的 `## 5. Test` 影响面过于纠葛；(3) 放在同一轮执行会导致支流彼此冲突。[RAW-04#1.1]
- 若不存在实机升级依赖，就保留在同一个 Sprint 内：可以让多名 Developer 在各自的 worktree 中并行推进，或采用串行接力模式（`Wave 1 -> checkpoint -> fresh Wave 2`，即第一批完成后经检查点再启动全新上下文的第二批工作会话；见 [[team-and-refinement]]、[[context-protection]]）。[RAW-04#1.1, S36]
- 将彼此耦合的 S/M 级 PBI 打包进同一个 Sprint 以防冲突，将无关领域分开放置。若在 `What` 或 `How` 阶段估算后发现体量过重，应在 `Gate (How -> Increment)` 之前把多余的 PBI 退回 `ProductBacklog.md`（[[stage-gates]]）。[RAW-04#1.1, RAW-04#1.2, S29]
- 多个 Sprint 并发推进时，按「修改内核或约定」与「新增能力」分线，并提前锁定共享文件及合并顺序；与之正交的内核清理工作，应单独划成一个单 PBI、`Size: S` 的 worktree 最先合入 `main`。如果 PO 在本轮运行中途就开始构思下一个有文件重叠的 Sprint，先在对话里对齐 `## 1. Why`（保持 `0 B` 差异），等 `main` 合入后再为它切出 worktree（[[team-and-refinement]]）。[RAW-02#1.2, RAW-04#1.1, S35, S36, S37]
- 采用交错并行 Sprint（`staggered parallel Sprints`）时，零重叠的支路先行推进；涉及共享文件的支路，必须严格等上游合入 `main`、且下游合并 `refs/heads/main` 后再动工，并按 ID 或标题重新定位目标、核对对齐上游计数。[RAW-04#1.1, S30, S31, S36, S37]
- Sprint 中途如需修改 `<track>/scrum/ProductBacklog.md`，应直接提交在 `main` 上，随后将空闲的兄弟 worktree fast-forward 到最新状态。[RAW-02#1.2, RAW-03#1.2, RAW-04#1.1, RAW-12#1.3, S30, S36]

## 相关节点

- [[scrum-workspace]]（`artifacts/scrum-workspace.md`）—— `scrum/` 布局
- [[team-and-refinement]]（`workflows/team-and-refinement.md`）—— worktree
- [[stage-gates]]（`workflows/stage-gates.md`）—— Sprint 阶段门
- [[sprint-close-and-retro]]（`workflows/sprint-close-and-retro.md`）—— 收官与 tag
