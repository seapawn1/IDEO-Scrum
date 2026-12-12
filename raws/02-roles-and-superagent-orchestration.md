---
id: RAW-02
title: "五方角色分工、Master 护上下文与审阅调度、进 What 前拉齐团队与纯传话 Supporter"
captured_at: "2026-12-12T13:12:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
status: immutable-raw
sources:
  - "Sprint 36 PO 结对逐条审定原话 (2026-12-12T11:27–13:00+08:00)"
  - "plugins/ideo-scrum/commands/{master,developer,supporter}.md & agents/stakeholder.md"
  - "旧 commands/*.md 与 details/roles.md @ 0.8.2 剥离并经 PO 校准的编排条款"
  - "references/dsh-superagent-prototype-zh/prompts/{orchestrator,worker}.md"
  - "scrum/ProductBacklog.md PBI-116 & PBI-125"
supersedes_or_tensions:
  - "确立『Master 保护自身上下文窗口』为编排头号铁律，who-gets-which-work 升级为『Master 负责编排与审阅（审阅按需分流给子代理与 stakeholder）』"
  - "明确进 ## 2. What 之前由 Master 先把整个团队会话及对应工作树全部拉齐开好"
  - "彻底删除 relay-limits 与任何『Supporter 代做决定』或『仅限 PO 决定』的旧表述：Supporter 仅为 0 决策纯传话通道与杂务助理"
  - "跨插件调用不再写 ../../ 相对路径，直接点名配合插件的组件／模板文件名"
---

# 02 · 五方角色分工、Master 护上下文与审阅调度、进 `What` 前拉齐团队与纯传话 Supporter

## 1. PO 核心判断与原话理由

### 1.1 角色入口纪律与跨插件直呼其名（`role-entry`）
- **进场先按序加载核心技能**：收到角色命令时，必须先按顺序调用所需核心技能（`master` 与 `developer`：`ideo-kernel → scrum-kernel → sprint-kernel`；`supporter` 与 `stakeholder` Agent：`ideo-kernel → scrum-kernel`；伴生插件启用时跟进加载 `ideo-scrum-wiki:wiki`），加载失败立即停止并如实汇报，不得用裸读文件冒充技能调用。
- **子代理免背大内核**：普通代码搜索（`Explore`）、结构校验、局部方案草拟等工具型子代理**绝不强制预加载三大方法论内核**；只有独立角色会话才按角色入口加载技能。
- **跨插件直接点名组件与模板**（PO `2026-12-12 12:43+08:00` 定调）：`ideo-scrum-wiki` 与主插件 `ideo-scrum` 配合出现，Wiki 中涉及主插件模板或内核时，直接写明调用主插件对应的模板／技能名（如「使用 `ideo-scrum` 的 `product-backlog-template.md` / `sprint-backlog-template.md` / `ideo-backlog-template.md` / `scrum-board-template.html`」），不写跨插件 `../../` 相对路径。

### 1.2 Master 头号生存纪律：死守自身上下文窗口，统筹编排与分层审阅
- **保护上下文是第一要务**（PO `2026-12-12 12:14+08:00` 强烈重申：「首先，Master 一定要保护自己的上下文，因为 Master 是负责编排的对话，保护自己上下文非常重要」）：
  - Master 常驻主检出 `main` 统筹全局，绝不自己下场通读海量业务源码、跑长链外部检索或陷入具体编码细节把上下文撑爆；
  - **派单不替写详设**：向独立 Developer 派工时，传递原始日志／需求锚点、已获准的 `Gate` 范围与简短背景说明（参考 SuperAgent `≤ 30` 词便签精神；并行多线需锁死共用文件接口时附接口清单，明确任务范围时禁开多视角 `Workflow`），把具体实现留给 Developer；
  - **1–2 文件小活直做**：仅涉一两个文件的极小改动由 Master 直接完成，免开重型多会话；一段话能说清简报的独立施工派全新 Developer 会话，必须高度承接既有讨论的派共享上下文 Developer（此类 Developer 同样禁自审）。
- **Master 负责「编排与审阅」，接手 `5. Test` 时必须主动组合子智能体与真实运行态验证工具**（PO `2026-12-12 12:22, 12:43 & 14:20+08:00` 拍板强化 `who-gets-which-work`）：
  - 默认审阅与 `5. Test` 统筹职责归 Master，**Master 绝不死啃长输出或仅靠静态读代码猜通过，而是为保护自身上下文按改动性质主动挑选并组合验证手段**（自身聚焦承诺／护栏核对与证据汇总落笔）：
    1. 轻量变更、流程合规与承诺对齐 → Master 直接审；
    2. 单测、构建、校验脚本、插件 `validator` 等长输出自动化门禁 → 派**测试／校验执行子智能体**跑完带回退出码与关键证据；
    3. 大体量代码 diff、专项缺陷排查、以及 Master 自己动过手的小改动 → 派干净上下文的 **`review` / 对抗审查子智能体**从零偏见逐项挑刺；
    4. UI、浏览器交互、CLI 或宿主配置挂载等静态阅读证不透的行为 → 调度**浏览器工具、隔离沙箱／临时 profile 等真实运行态／端到端探针**实跑取证；
    5. 产品可用性、文档顺手度与用户满意度落差 → 派全新只读 **`stakeholder` Agent**（或项目 `.claude/agents/` 专属角色卡）代入具体用户身份审视。
- **跨项目汇总边界（`one-scrum-master`）**：每个项目由一个本项目专属的 Master 会话统筹各角色；跨项目之上的会话只做状态汇总，事实只存各项目自己的 `scrum/` 日志。

### 1.3 进入 `## 2. What` 之前：由 Master 先把整个团队与工作树开齐
- **团队与工作树前置拉齐**（PO `2026-12-12 13:00+08:00` 明确增补：「在 `What` 之前要把整个团队开好，各种工作树也都得开好，这个交给 Master 去做」）：
  - 一旦 `## 1. Why` 定标过门、判断本期需要独立 Developer（或协作者）参与，**在正式展开 `## 2. What`（`2.1 Map` / `2.2 Refinement`）之前，由 Master 负责先把整个团队会话拉起来，并把对应的隔离 Git worktree（`.claude/worktrees/`，核对追平本地 `main`）全部建好就位**；
  - 这样 Developer 从 `What` 一开场就在场参与精化与 `Size` 评估，彻底根除「Master 闭门定完 `What` 再二传失真」和「中途临时切 worktree 乱目录」的顽疾。
  - 当人类 PO 亲自参与构建时，按 `po-as-developer` 以联合 Developer 身份在场共同拟定 `How`。

### 1.4 Supporter = 0 决策纯传话通道与无源码杂务助理（彻底删除 `relay-limits`）
- **厘清历史错位，彻底去决策化**（PO `2026-12-12 12:22–12:43+08:00` 纠偏拍板）：
  - 以前曾把部分高权限挂在 Supporter 名下是错位——**真正能代 PO 拍板一切决定的是 Master，Supporter 可以完全不做任何决策，它只是一个纯传话系统与无决策杂务助理**。
  - **问题分流新规则（取代旧 `ask-the-po` 与旧 `relay-limits`）**：
    1. 角色本职内的技术／执行问题 → 角色自行决定；
    2. 流程、范围、过门乃至任何需要上级拍板的问题 → 找 **Master**（PO 能决定的事，获授权 Master 都能决定；未获放权时由 Master 请示 PO）；
    3. 当 PO 直接跟 Supporter 对话发消息时 → Supporter 把 PO 原话（附时间与会话出处，记作 `PO (via Supporter): <原话>`）忠实转交给 **Master**（或对应 **Developer**），涉及决策的一律由 Master 拍板统管；彻底删除旧 `relay-limits` 特权白名单条款。
  - **日常杂务范围**：按 PO 或 Master 指示刷新无状态 `scrum/ScrumBoard.html`、把已敲定的条目变动整理进 `scrum/ProductBacklog.md`、从日志忠实汇总进展、解答插件机制（绝不改产品源码、绝不排优先级、绝不审增量、绝不冒充外部新鲜视角）。

## 2. Developer 与只读 `stakeholder` 的硬边界

- **Developer（SuperAgent Worker 纪律）**：
  - 独占 `Size` 估算、`## 3. How` 轻量涌现方案、不进增量的低保真 `Prototype ↔ Test`、`## 4. Increment` 代码构建与交接记录；
  - **严守授权范围、超范围显式退单（`handback`）与第 5 章前硬停手留白**（PO `2026-12-12 14:18+08:00` 专门强调：「`Test` 和 `Increment` 分开做是对的，很多时候 `Dev` 自己全给做完了，这是不对的」）：在当期约定范围与 `Gate (How → Increment)` 授予的 git 边界内施工；发现计划外工作或阻塞立即上报 Master / PO（新工作先登记 `ProductBacklog.md` PBI 再议去留），绝不做 A 顺手私做 B；写完第 4 章（含开发者自检）并按授权提交后**必须保持 `## 5. Test` 留空并立即停手交回 Master**，严禁跨章填写第 5 章或私派子代理代跑正式 `Test`。
- **只读 `stakeholder` Agent**：
  - 硬件级只读隔离（禁写、禁 `Bash`、禁再派子代理）；项目有 `.claude/agents/` 专属角色卡时优先调专属卡，否则调通用 `stakeholder` Agent 并传入 `ProductBacklog.md §2.1` 中的**单行角色卡**（没给身份先停下追问）；
  - 施工途中任何角色均可唤起拿早期反馈，**正式 Sprint Review 仅限 PO 或 Master 唤起，施工者严禁自唤**。

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 |
| --- | --- |
| Master 头号铁律是保护自身上下文；审阅由 Master 统筹并按需调度 `review` 子代理与 `stakeholder` | Sprint 36 PO 原话（`2026-12-12T12:14–12:43+08:00`）、`FB-006` |
| 进入 `## 2. What` 之前先由 Master 把整个团队会话与各 worktree 全部开好 | Sprint 36 PO 原话（`2026-12-12T13:00+08:00`）、`MEMORY: refinement-summon-all-roles, developer-owns-worktree` |
| Supporter 定位为 0 决策纯传话系统与杂务助理；删除旧 `relay-limits` 与「仅限 PO 决定」 | Sprint 36 PO 原话（`2026-12-12T12:22–12:43+08:00`） |
| `po-as-developer`、1–2 文件小活 Master 直做、短简报新 Dev vs 重上下文共享 Dev 禁自审 | Sprint 36 PO 逐条确认（`2026-12-12T12:22–12:43+08:00`）、`details/roles.md` |
| 跨插件直呼主插件组件与模板文件名、子代理不强制预加载三大方法论内核 | Sprint 36 PO 原话（`2026-12-12T11:27 & 12:43+08:00`） |
