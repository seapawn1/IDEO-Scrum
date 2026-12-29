---
name: wiki
description: "Use when working as an ideo-scrum role (master, developer, supporter) after loading scrum-kernel or sprint-kernel, when creating or editing ProductBacklog.md, SprintBacklog.md, IdeoBacklog.md, or ScrumBoard.html, or when the user asks for IDEO-Scrum working conventions. Invoke before acting; general Scrum or design questions without ideo-scrum do not summon it."
---

# IDEO-Scrum 最小工作约定

本技能只锁主插件未写明的多会话硬边界；未写明之处交由 AI 按改动大小与风险自主判断，不机械套流程。

相对官方 Scrum Guide / SGEP 唯一偏离：**只有 Product Owner 必须为人**，其余角色均可由 AI 承担。

```mermaid
flowchart TD
    PO(["PO（人类：价值/方向/放行）"]) <--> SM["Master（主干协调/门禁/验收）"]
    PO -. "原话" .-> SU["Supporter（零决策运营秘书）"] -.-> SM
    SM --> PB["scrum/ProductBacklog.md"]
    PB -- "1:1 分支与工作树" --> SP["SprintBacklog: Why -> What -> How -> Increment -> Test"]
    DEV["Developer（工作树施工，Ch 5 留空）"] --> SP
    SH["Stakeholder（可选 Review 外部视角）"] -.-> SP
    SP -- "Review + Retro" --> CL["删活日志 -> 刷 PB/docs -> 单提交合入 main"]
```

## 参考

- `roles/roles.md` — PO/Master 权限关系、PO 未放权与放权状态、Supporter 秘书和可选 Stakeholder 视角
- `artifacts/logs.md` — `scrum/` 零归档布局、日志与看板最小契约
- `workflows/sprint.md` — 工作树、建验分离、比例测试、简洁收官与灵活 IDEO
