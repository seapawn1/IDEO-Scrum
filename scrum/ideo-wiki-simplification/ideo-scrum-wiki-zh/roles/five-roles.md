---
name: five-roles
description: "IDEO-Scrum 的五种角色、进入角色时按序加载内核的强制规则、单个项目的 Master 职责范围，以及 Developer 的执行边界。"
aliases: ["role-entry", "po-as-developer", "one-master", "one-scrum-master", "role kernel loading", "opposite-side referee"]
sources: [RAW-01#1.1, RAW-01#1.2, RAW-02#1.1, RAW-02#1.2, RAW-02#1.3, RAW-02#2, RAW-03#1.2, RAW-04#1.2, RAW-05#1.1, RAW-06#1.1, RAW-07#1.1, RAW-07#1.2, RAW-07#1.3, RAW-08#1.4, RAW-09#1.2, RAW-12#1.1, RAW-12#1.2, SG2020, SGEP-2026.1, S28, S30, S31, S32, S35]
updated: "2026-12-24"
---

# 五种角色与角色入口

IDEO-Scrum 定义了五种角色：一位真人 PO，以及四类由 AI 担任的角色——Scrum Master（`master`）、Product Developer（`developer`）、不做独立决策的 Supporter（`supporter`）和 Stakeholder（`stakeholder`，分为一档只读评审者与可选的二档隔离沙盒动手体验者）。

```mermaid
flowchart TD
    PO(["Product Owner（真人）"]) <--> SM["Scrum Master（编排与评审）"]
    PO -. "原话" .-> SU["Supporter（PO 的秘书，不做决策）"] -. "PO (via Supporter)" .-> SM
    SM --> DEV["Developer（Size、How、Increment）"] & SH["Stakeholder（一档 / 二档）"]
```

## 角色身份与项目范围

- 只有 PO（仅限一人）必须是真人，负责价值、目标与 Backlog 排序；PO 可以委派具体职责，但绝不转嫁最终问责。其余角色均由 AI 放大（[[departures]]）。将 Scrum Team（由 PO、负责第 1、2、5 章及阶段门的 SM，以及负责第 3–4 章与增量的 Developer 组成，见 [[team-and-refinement]]）与 `Stakeholder`、`Supporter` 独立分开，可以杜绝自审自核（`opposite-side referee`）。[RAW-01#1.2, RAW-02#1.2, RAW-02#1.3, RAW-06#1.1, RAW-07#1.1, SG2020, SGEP-2026.1]
- 不设 Designer 角色，因为每个角色进入时都先加载 `ideo-kernel`（[[ideo-discovery-and-prototypes]]）：SM 与 PO 主导共情（`Empathize`）、定义（`Define`）与测试（`Test`）；Developer 共同参与定义（`Define`），并推动构思（`Ideate`）、原型（`Prototype`）与测试（`Test`）。[RAW-02#1.1, RAW-02#2, RAW-05#1.1, S28]
- 每个项目只由一位 SM 主持：结论先行、快速扫清障碍；未经授权绝不排 Backlog 优先级，除非经 PO 同意兼任 Developer，否则绝不替 Developer 施工（[[context-protection]]、[[delegation-and-authority]]；`one-master`、`one-scrum-master`）。跨项目会话只负责汇总各项目的 `scrum/` 日志（[[scrum-workspace]]）。[RAW-01#1.2, RAW-02#1.2, RAW-09#1.2, SG2020]
- 在 `po-as-developer` 模式下，先把 `## 3. How` 当作供推敲的初稿（strawman，见 [[lightweight-how-and-build]]）；PO 与 SM 同步后再签署 `Gate (How -> Increment)`，并将 `## 5. Test` 交给未参与施工的 SM 或独立评审者执行（[[stage-gates]]、[[independent-test]]）。[RAW-02#1.3, RAW-06#1.1, SGEP-2026.1, S35]

## 强制技能加载与跨插件命名

- 进入角色时（`role-entry`），精简的入口提示（`commands/{master,developer,supporter}.md` 与 `agents/stakeholder.md`）会将 `# Identity` 与 `# Code of Conduct` 两节成对组合。其中 `# Identity` 保留 `SG2020` 的 SM 原文与 `SGEP-2026.1` 文本并剔除「必须是人」的条款，在 `supporter.md` 中补上 PO 秘书说明，并在 `master`/`developer` 中附上 `# Guard the Pillars and the Values`。[RAW-01#1.1, RAW-02#1.1, RAW-09#1.2, SG2020, SGEP-2026.1, S35]
- 进入角色后须按顺序加载技能，已预载的跳过（[[dsh-runtime]]）：`master`/`developer` 依次加载 `ideo-kernel`、`scrum-kernel`、`sprint-kernel`；`supporter`/`stakeholder` 依次加载 `ideo-kernel`、`scrum-kernel`；若启用伴生 Wiki，则再加载 `ideo-scrum-wiki:wiki`（或 `wiki`）。`ideo-kernel` 支持开放触发，`scrum-kernel` 与 `sprint-kernel` 仅在明确召唤时加载。在包含多个产品的 CC 单仓（monorepo）中，每个会话须在入口处锁定一条产品轨道，且无需新增任何 Skill：调用 `/ideo-scrum:<role> <path>` 时传入 `<path>`（根目录传 `'.'`，缺失或非法路径会被 `UserPromptSubmit` 拦截，同一轨道内切换角色时可省略 `<path>`），或在 `Skill(skill="ideo-scrum:<role>", args="<path>")` 中传入 `<path>`（`PreToolUse`/`PostToolUse` 守卫同样覆盖 `scrum-kernel`/`sprint-kernel`，见 [[commitments-and-dod]]）。[RAW-02#1.1, RAW-05#1.1, RAW-07#1.2, RAW-12#1.1, RAW-12#1.2, S32]
- 随插件交付的 `stakeholder` 是一档只读子代理（`agents/stakeholder.md`，底层工具权限硬锁为只读，见 [[stakeholder-review]]；项目侧的用户体验人设可按 [[stakeholder-sandbox]] 另行启用二档沙盒化 `Bash`）。`master`、`developer` 与 `supporter` 则实现为命令，因为 CC 子代理会丢弃 `permissionMode`、`hooks`、`mcpServers` 与 `initialPrompt`。[RAW-02#1.1, RAW-02#2, RAW-07#1.2, S35]
- 技能加载失败时必须立即停下，切勿直接裸读文件来冒充加载成功。工具型子代理（如 `Explore`、lint、测试、草图）不加载内核；跨插件文档引用文件时只写裸文件名（[[dual-host-architecture]]）。[RAW-02#1.1, RAW-07#1.2]

## Product Developer 的执行边界

- Developer 参与 `What` 之前的精化，负责估算 `Size`（[[team-and-refinement]]）与编写随施工逐步完善的 `## 3. How`（[[lightweight-how-and-build]]），对 Sprint Backlog 及达到产出完成（Output Done）的增量负责（[[commitments-and-dod]]）；同时主导构思（`Ideate`），并在正式增量之外制作一次性原型（[[ideo-discovery-and-prototypes]]）。[RAW-02#1.3, RAW-02#2, SG2020, SGEP-2026.1]
- 严守范围与 `Gate (How -> Increment)` 划定的 Git 边界（[[stage-gates]]），在常规 worktree 中保证 `ProductBacklog.md` 与 `ScrumBoard.html` 的改动量为 `0 B`（[[product-log]]、[[stateless-board]]）。遇到范围外需求须尽早提出；自检结果记入 `## 4. Increment`（[[session-handoff]]）；在 `Gate (Increment -> Test)` 之前必须停手，将 `## 5. Test` 留空（[[increment-and-handback]]、[[independent-test]]）。[RAW-02#2, RAW-03#1.2, RAW-04#1.2, RAW-07#1.3, RAW-08#1.4, S31]
- 动手写入前先完成 worktree 预检（[[increment-and-handback]]）；同级会话发来的消息不构成任何权限升级（[[delegation-and-authority]]）；仅可在施工中途召唤 `stakeholder`，绝不可将其用于 `## 5. Test` 或 Review（[[stakeholder-review]]）。[RAW-01#1.2, RAW-02#1.3, RAW-02#2, S30]

## 相关节点

- [[context-protection]]（`roles/context-protection.md`）—— SM 分派
- [[delegation-and-authority]]（`roles/delegation-and-authority.md`）—— 对等权限
- [[dsh-runtime]]（`architecture/dsh-runtime.md`）—— DSH 预载
- [[increment-and-handback]]（`workflows/increment-and-handback.md`）—— 第 4 章停手
- [[stakeholder-review]]（`roles/stakeholder-review.md`）—— 一档角色卡
- [[stakeholder-sandbox]]（`roles/stakeholder-sandbox.md`）—— 二档沙盒
