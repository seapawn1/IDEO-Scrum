# Sprint Backlog — Sprint 35 (core-skills-rewrite)

> Started: 2026-12-10 | Branch: sprint-35-core-skills-rewrite | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 35 Developer
> Now: What（§1 Why 与 §2.1 Map 已由 SM 亲手落盘；等待 Developer 完成只读备料后三方共做 §2.2 Refinement）
> Waiting for PO: 待 Developer 返回只读诊断后共同开展 §2.2 Refinement

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 科班且边界清晰的核心技能与命令：以各方法论原作者的原典要求为准绳，重点重写 3 个核心内核 Skill（深做 ideo-kernel 及方法触发描述），并过渡理顺 4 个角色命令边界与 3 份模板配合，让核心引导忠实科班、优雅且能被准确唤起。 |
| --- | --- |

核心主战场为 3 个内核 Skill（`skills/{ideo-kernel,scrum-kernel,sprint-kernel}/`）；4 个角色命令与 3 份日志模板仅按需联动涉入、不锁终稿；`skills/memory/` 主体、奥卡姆剃刀式大刀重构及结合 SuperAgent 的命令／模板终态定稿均归 `PBI-109`；第三方原文摘录（38 篇 Stanford d.school Bootleg `Cleaned Transcription`、5 篇 `IDEO-modes/`、Scrum Guide 2020 与 SGEP 2026.1 原文摘录）只读 `0 B`。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 偏离方法论原作者本意 | 3 个核心内核的自有正文对照 `scrum-guide-2020.md`、`scrum-guide-expansion-pack-2026.1.md` 与 d.school 2010/2018 原典时，是否把个人约定与科班教学划清、无与原典冲突的表述（有意偏离均明确指回 `departures.md`）？ |
| 方法触发仍泛、实战叫不准 | 45 篇 `ideo-kernel` 方法的 `Trigger` 列与 `Use Before`（及 4 命令 + 3 内核顶层 `description`）是否具体到真实场景与症状、同类有区分度，且守住 CC `1024` 字符上限与 DSH `500 / 8192` cp 预算？ |
| 角色命令边界模糊或过度提前定稿 | 4 个角色命令（`scrum-master` / `developer` / `stakeholder` / `supporter`）是否明确各自权责边界与禁止越界项、互不串权，同时不把需等 SuperAgent 研究的编排终态提前写死？ |
| 越界改动 `memory/`、模板或原文 | 本期是否严守不动 `skills/memory/` 主体、3 份模板仅做必要最小配合（不推翻 Sprint 34 瘦身结构），且全部第三方原文摘录 `0 B` 改动？ |

开期授权（`2026-12-10 18:59+08:00`）：PO SeaPawn 确认 Sprint 35 分层与草案 v2 并按「Refinement 前召齐全部角色 + 模式 X」启动（授权 `Why`、`§2.1 Map` 与 Developer 只读备料以备三方 `§2.2 Refinement`；**未授权** `How`、施工、合并、打标或推送）。定标当时 `§1.1` Sprint Goal 快照：「科班且边界清晰的核心技能与命令：以各方法论原作者的原典要求为准绳，重点重写 3 个核心内核 Skill（深做 ideo-kernel 及方法触发描述），并过渡理顺 4 个角色命令边界与 3 份模板配合，让核心引导忠实科班、优雅且能被准确唤起。」

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    U(["PO 发起任务或抛出模糊问题"])
    S1["1. 唤起对应角色命令：边界严明、加载顺序明确、过渡理顺 (PBI-115)"]
    S2["2. 进入 scrum-kernel：按 SG2020 / SGEP 守住产品、未来状态 Product Goal 与工件承诺 (PBI-115)"]
    S3["3. 进入 ideo-kernel：Empathize 不抢跑且遇盲区直问、Define 锚定问题、Ideate 分离发散与收敛、凭 Trigger 选准方法 (PBI-115)"]
    S4["4. 进入 sprint-kernel：按 SGEP 冲刺事件衔接 Why / What / How / Increment / Test，并按需配合 3 份模板 (PBI-115)"]
    E(["3 核心内核科班扎实、4 命令边界清晰，各司其职助 PO 拍板与交付"])

    U --> S1 --> S2 --> S3 --> S4 --> E
```

| HMW | PBI |
| --- | --- |
| 我们如何对照 SG2020、SGEP 2026.1 与 d.school 原典校准 3 个核心内核自有正文，把「科班教学」与「个人约定」说清楚？ | PBI-115 |
| 我们如何重点重做 `ideo-kernel` 及其 45 篇方法的 `Trigger` / `Use Before`，兼顾科班严谨度与实战一眼叫得准？ | PBI-115 |
| 我们如何在不提前锁死 SuperAgent 终态的前提下，划清并写优雅 4 个角色命令的职责边界与禁止越界项（及 3 份模板的必要最小配合）？ | PBI-115 |
| 我们如何在不破坏科班味道的前提下，自然融入既有实战观察（`FB-008` 产品未来状态、`FB-010` Empathize 先记现象、`FB-013` Ideate 隔离代理发散、遇盲区自然直问 PO）？ | PBI-115 |

### 2.2 Refinement

<!-- 待 PO + SM + Developer 三方共同精化后落盘；不设表，自由按 Scrum 书写，并链接 `../ProductBacklog.md#13-definition-of-done`。 -->

## 3. How

<!-- 完成 §2.2 Refinement 并经 PO 放行后，由 Developer 撰写方案与工作项表。 -->

| # | Work item | Output | Done when |
| --- | --- | --- | --- |

Go-ahead: 等待三方完成 §2.2 Refinement 与 §3 How 后由 PO 放行施工。

## 4. Increment

<!-- 施工期变更、决定、交接上下文与自检记录。 -->

## 5. Test

<!-- 正式独立核验、Output Done 与 AC 证据、Outcome 信号、§1.2 风险回标与收官决定。 -->
