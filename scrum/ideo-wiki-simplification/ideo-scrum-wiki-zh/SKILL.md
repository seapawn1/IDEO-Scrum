---
name: wiki
description: "适用于以下场景：担任 ideo-scrum 角色（master、developer、supporter）且已加载 scrum-kernel 或 sprint-kernel；创建或编辑 ProductBacklog.md、SprintBacklog.md、IdeoBacklog.md 或 ScrumBoard.html；或用户询问 IDEO-Scrum Wiki（工作约定）。行动前先调用本技能；不涉及 ideo-scrum 的一般 Scrum 或设计问题不召唤本技能。"
---

# IDEO-Scrum 知识 Wiki

IDEO-Scrum 各角色（`master`、`developer`、`supporter` 与只读 `stakeholder`，另有可选的隔离沙盒体验者 Stakeholder 角色卡）共用的工作约定。核心方法论与纯骨架模板位于 `ideo-scrum`；`ideo-scrum-wiki` 在此基础上叠加编排、放权、五道阶段门工作流、`scrum/` 布局、验证、看板规则，以及按需调用、无预设偏见的 `second-opinion`（`advisor`，`effort: max`），且不对核心产生任何反向耦合。

## 如何使用本知识 Wiki

- **先打开 `_index.md`，行动前 `Read` 对应节点**：`_index.md`（`<= 6,144` B）是唯一完整的主题节点总目录，涵盖 `roles/`、`artifacts/`、`workflows/` 与 `architecture/` 四个域的全部主题节点（每个节点 `<= 6,144` B，以 `## Related nodes` 收尾）。相对路径均相对于本技能的 `Base directory` 解析。
- **出处与冲突**：权威优先级为 `L0` `ideo-scrum` > `L1` `RAW-01`..`RAW-12#X.Y` > `L2` `S28+`。每条要点末尾以紧凑的 `[<ID>, ...]` 标注出处（例如 `[RAW-04#1.2, SG2020]`；时效见 frontmatter 的 `updated` 字段）；`(was X until YYYY-MM-DD)` 标记已退役的高风险旧规；`CONFLICT:` 表示待 PO 裁定。
- **有意偏离**：若某条规则不适用，可有意偏离，但须在 `SprintBacklog.md ## 4. Increment` 或当前 `IdeoBacklog.md` 对应模式中记录偏离内容与原因。
- **宿主开关**：在 Claude 中通过 `/plugin`（`ideo-scrum-wiki`）启停，在 DSH 中通过 `config: { "rules": "off" }` 关闭；`IDEO_SCRUM_RULES=off` 仅用于无头对照组。

```mermaid
flowchart TD
    PO(["Product Owner（唯一必须由人担任的角色）"])
    SM["Master（总编排、上下文守护、最高可获 100% 对等授权、分派 Test 核验）"]
    DEV["Developer（worktree 估算、三列 Done | Slice 的 How、原型与 Increment）"]
    SH["Stakeholder（一档只读评审者 / 二档临时沙盒体验者，持一张 2.1 角色卡）"]
    SU["Supporter（PO 秘书：不做决策，原话转达与日常看板/日志事务）"]
    IDEO["共享工具箱：IDEO 五模式与五道模式门（1–2 个方法内联，多步入 <track>/scrum/ideo-*/）"]

    PO <--> SM
    PO -. "原话" .-> SU -. "PO（经 Supporter）" .-> SM
    SM --> PB["<track>/scrum/ProductBacklog.md（单根或 `.` 时为 scrum/；含 Product、Goal、1.3 DoD、2.1 角色卡、2.2 架构图、## 3 PBI）"]
    PB -- "与分支及 sprint-NN-*/ 一一绑定" --> S1["1. Why：Sprint Goal 与 2–5 条 Risk | Question"]
    S1 -- "Gate (Why -> What) + 团队/worktree" --> S2["2. What：可选 2.1 地图 + 自由形式 2.2 精化"]
    S2 -- "Gate (What -> How)" --> S3["3. How：极简三列 | Done | Slice | Actionable Plan |"]
    S3 -- "Gate (How -> Increment)，git 授权边界" --> S4["4. Increment：施工、第 4 章记录、Developer 停步待签"]
    DEV --> S2 & S3 & S4
    S4 -- "Gate (Increment -> Test)" --> S5["5. Test：Master 分派独立核验与三类证据记录"]
    SH -. "批判性评审 / 沙盒实跑" .-> S5
    S5 -- "Gate (Test -> Close)" --> CL["收官：Review（删冲刺目录，或删已收口 IdeoBacklog 与分支并保留未应用的 ideo-*/ 原型；刷新产品日志与 docs/）+ Retro 记入记忆 + 单次提交合入 main"]
    SU -. "可选静态 HTML；常驻服务自动刷新" .-> BD["scrum-board-server.py（常驻 1/N 条轨道）与 scrum/ScrumBoard.html"]
    IDEO -. "按需取用" .-> PB & S1 & S3
```

## 目录入口（`_index.md`）

阅读 `_index.md` 可获取完整的主题节点索引，以及横跨四个语义域的 `## Where to start` 起步指引：

- **角色与职权（`roles/`）**：五角色加载与 Monorepo 双轨入口、SM 上下文守护与分层 Workflows、最高与 PO 对等的 100% 放权上限、L1/L2/L3 升报分档与伴生 `second-opinion`（`advisor`）路由、PO 秘书 Supporter 的原话转达（可选静态看板与日志事务），以及两档 Stakeholder 评审（一档只读评审者与二档隔离沙盒体验者）。
- **工件与工作区（`artifacts/`）**：整洁的 `<track>/scrum/` 布局（不留冲刺归档文件、`.ideo-scrum-tracks`）、承诺/DoD/风险 hook 表与仓外 `.track`/`.fp` 锁、扁平化 `## 3` 的 `ProductBacklog.md`、常驻单/多轨 `scrum-board-server.py` 与离线 `ScrumBoard.html` 及提取规则，以及纯骨架模板。
- **工作流与阶段门（`workflows/`）**：5 道 Sprint 阶段门与 5 道 IDEO 模式门、限时等待、冲刺建立与拆分、`What` 前精化、极简三列 `How`、第 4 章施工/退单与硬停、日志交接、独立 `Test`、Review/Retro 收官，以及 IDEO 探索。
- **架构与偏离（`architecture/`）**：双插件零耦合开关、DSH 运行时与分块，以及对 SGEP 的唯一一处偏离。
