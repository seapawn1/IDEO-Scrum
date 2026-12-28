---
name: departures
description: "对官方 Scrum 指南与 SGEP 的唯一一处有意偏离（only-po-human），与 README.md 保持逐字一致。"
aliases: ["only-po-human", "departures from official guides", "textbook Scrum differences"]
sources: [RAW-01#1.2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-05#1.3, RAW-06#1.1, RAW-07#1.1, SG2020, SGEP-2026.1, Bootleg-2018]
updated: "2026-12-22"
---

# 对官方指南的偏离

> Source: Scrum Guide Expansion Pack v2026.1 (Ralph Jocham, John Coleman, Jeff Sutherland) and The Scrum Guide 2020 (Ken Schwaber, Jeff Sutherland)
> License: CC BY-SA 4.0 (© 2025 Ralph Jocham, John Coleman, and Jeff Sutherland; © 2020 Ken Schwaber and Jeff Sutherland); plugin working conventions are MIT

IDEO-Scrum 仅在根本前提上对官方 Scrum Guide 与 Scrum Guide Expansion Pack 做了一处有意偏离（`only-po-human`）：只有 Product Owner 必须由人担任，其余角色均可由 AI 会话承担，而价值问责仍归于真人。

| 这里的规定 | 官方指南 | 为什么 | 参见 |
| --- | --- | --- | --- |
| 只有 Product Owner 必须是人 | SGEP v2026.1：Product Owner 与 Scrum Master *"must be human"*（必须是人），且 *"At least one Product Developer should be human"*（至少一名 Product Developer 应由人担任） | 一个人与 AI 协作，把价值决策留在人手里 | `only-po-human`（[[five-roles]]） |

## 唯一有意偏离的范围（`only-po-human`）

- 只有 Product Owner 必须是真人（`only-po-human`），确保产品价值方向、结果、伦理与最终问责始终由真人把关；Scrum Master、Product Developer、Supporter 与只读 Stakeholder 均可由 AI 会话担任（[[five-roles]]）。[RAW-01#1.2, RAW-07#1.1, SGEP-2026.1]

## 重新归类为标准 Scrum 实践或 AI 会话注记的做法

- 2026-12-12 前曾列为「偏离指南」的五项已移出偏离表：它们要么直接符合官方 Scrum，要么只是面向对话式 AI 会话的常规操作注记。[RAW-07#1.1]
- Product Owner 向 Scrum Master 放权（[[delegation-and-authority]]）直接符合 Scrum Guide 2020，该指南明确允许 Product Owner 将工作委派他人，同时保留最终问责。[RAW-07#1.1, SG2020]
- 显式 [[stage-gates]] 为真人 Product Owner 提供自然的节奏检查点，同时不剥夺 Developer 对技术设计的自主权，与 Scrum 精神一致而非冲突。[RAW-04#1.2, RAW-07#1.1]
- 要求 `## 5. Test` 由非施工方评审（[[independent-test]]），意在强化「完成的定义」中的质量验证，与 Scrum 团队的共同问责并不矛盾。[RAW-06#1.1, RAW-07#1.1]
- 事件驱动的检查点搭配按需拉起的同步 Daily Scrum 碰头（[[session-handoff]]），以及不设日历截止日、由目标驱动的 Sprint（[[sprint-setup-and-splitting]]），都是面向回合制 AI 会话的务实适配，而非背离 Scrum 原则。[RAW-04#1.1, RAW-04#1.3, RAW-07#1.1]
- 用 Product Owner 对具体方案的直接品味碰撞取代多人工作坊的圆点投票（[[ideo-discovery-and-prototypes]]），是 `only-po-human` 衍生出的「单人＋AI」引导适配。因此上方偏离表严格只保留 Scrum/SGEP 那一行。[RAW-05#1.3, RAW-07#1.1, Bootleg-2018]

## 相关节点

- [[five-roles]]（`roles/five-roles.md`）—— 唯一必须由人担任的 Product Owner 与 AI 角色协作
- [[delegation-and-authority]]（`roles/delegation-and-authority.md`）—— 最高可 100% 授予的 Master 权限
- [[stage-gates]]（`workflows/stage-gates.md`）—— 为真人参与设置的节奏检查点
- [[independent-test]]（`workflows/independent-test.md`）—— 支撑 DoD 的第 5 章验证
- [[sprint-setup-and-splitting]]（`workflows/sprint-setup-and-splitting.md`）—— 面向回合制的冲刺节奏
- [[ideo-discovery-and-prototypes]]（`workflows/ideo-discovery-and-prototypes.md`）—— 单人＋AI 的品味碰撞
