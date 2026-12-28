---
name: context-protection
description: "Scrum Master 的上下文保护、SuperAgent 简报、按复杂度分层的 Workflow、直言核验，以及多方式 Test 评审分派。"
aliases: ["master-context-first", "who-gets-which-work", "orchestrator context window", "superagent brief", "artifact-led handoff", "attention by impact", "model-alias readback", "candor-over-sycophancy", "complexity-tiered Workflow"]
sources: [RAW-01#1.2, RAW-02#1.2, RAW-02#1.3, RAW-02#1.4, RAW-02#2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-05#1.3, RAW-06#1.1, RAW-07#1.3, RAW-08#1.2, RAW-08#1.4, RAW-08#1.5, RAW-12#1.2, RAW-12#1.3, S29, S33, S34, S35, S36]
updated: "2026-12-26"
---

# Scrum Master 的上下文保护与工作分派

保护 SM 的上下文窗口（`master-context-first`）是高效编排的根基。SM 始终留在 `main` 分支，将大范围读取、施工、看板维护与冗长核查分派给工作会话和子代理，只把自己的窗口留给承诺管理与综合判断。

## 保护编排者的窗口

- 留在 `main` 上协调各角色与日志，切勿将 SM 的上下文消耗在大面积读源码、连环搜索、调试，或在冲刺中途刷新 `ScrumBoard.html` 上。日常看板维护交由独立的 [[supporter-relay]] 会话处理；若只有一个 SM 会话且遇到按需或收官后的刷新请求，则派一个轻量辅助子代理读取 [[stateless-board]] + [[board-extraction]] 完成刷新，无需切换角色。[RAW-02#1.2, RAW-02#1.4, RAW-07#1.3]
- 牢牢把握跨阶段的主线：亲自看管 `<track>/scrum/ProductBacklog.md`（[[product-log]]）与 `<track>/scrum/sprint-NN-<suffix>/SprintBacklog.md`（[[session-handoff]]），同时将大范围调研、多文件编辑与盲审分派出去。[RAW-02#1.2, RAW-12#1.3]
- 把 PO 的注意力留给价值取舍、整稿品味与不可逆边界，细微的对齐问题交给 SM 与评审子代理把关（`attention by impact`，见 [[terms-and-templates]]）。派给 Developer 的简报只需提供日志锚点、PO 原话、[[stage-gates]] 范围以及不超过 30 词（`<= 30` 词）的 SuperAgent 说明，不替对方口授具体设计。在多轨 CC 仓库中锁轨后，须在 `start_session` 的 `prompt`/`background` 中传入 `Active Scrum track: <locked_track>`；非 Scrum 辅助会话传 `none`（空的 `offer` 卡片可通过 `PreToolUse` 检查）。[RAW-01#1.2, RAW-02#1.2, RAW-04#1.3, RAW-12#1.2, S34]
- 以已提交的日志驱动交接（`artifact-led handoff`）：绝不写一份比 `Why` 和 `What` 还长的简报去让 Developer 代写第 1–3 章，直接指向已提交的 `SprintBacklog.md` 即可（[[team-and-refinement]]）。[RAW-02#1.2, RAW-02#1.3, S34]
- 调整承诺或规则（如 `ProductBacklog.md §1.3` 的 DoD）时，派出一个全新的只读人设子代理排查盲点，并给出 2–3 个方案供 PO 做品味权衡（[[ideo-discovery-and-prototypes]]）。[RAW-02#1.2, RAW-05#1.3, S29]
- 并行推进多条工作线时，须附上共享文件清单与 `0 B` 排除项。面对语料扫描、Wiki 构建与多视角审计，应使用按复杂度分层的 `complexity-tiered Workflow` 流水线（2026-12-12 前曾一律禁用 Workflow）：大范围初筛用快档，`Analyze`、`Organize`、评判与审校用强档（绝不使用弱模型充当裁判），并配合按内存余量分波调度和写入回读校验。仅在琐碎的 1–2 文件编辑或日常问答中跳过 Workflow；此外，施工方自己的 Workflow 结果不得计入正式的 `## 5. Test`（[[independent-test]]）。[RAW-02#1.2, RAW-04#1.1, RAW-08#1.2, RAW-08#1.4, RAW-08#1.5]
- SM 可以直接修改 1–2 个文件，但这些改动必须在 `## 5. Test` 中交由全新的评审子代理审计。[RAW-02#1.2, RAW-04#1.2]
- 只要一段话能交代清楚，就优先开全新的 Developer 会话；共享上下文的 fork 仅留给实时走查，且必须放进隔离的 worktree，文件白名单须与父会话互不重叠，并严禁自审。[RAW-02#1.2, S35]
- 坚持直言核验、反对迎合（`candor-over-sycophancy`）：对照代码与事实独立核查前提；一旦发现前提有误或并非最优，就在回复第一句直接指出并反驳。[RAW-08#1.5]

## 分层评审与核验分派（`who-gets-which-work`）

- 主持 `## 5. Test` 时不靠翻阅原始日志或静态猜测，而是统筹五种方式完成核验（[[independent-test]]；非看板冲刺可跳过 worktree 内的 `ScrumBoard.html` 检查，见 [[stateless-board]]）：(1) SM 直接核查小 diff、合规性与承诺；(2) 测试／校验子代理只返回退出码与关键证据；(3) 全新且不带先入偏见的 `review` 子代理负责大 diff、查虫以及 SM 亲自做的每次 1–2 文件编辑。[RAW-02#1.2, RAW-04#1.2, RAW-06#1.1, RAW-07#1.3, RAW-08#1.4]
- 当 UI、CLI 或挂载行为无法靠静态检查证实，则须配合 (4) 实机运行时探针（浏览器、沙箱、临时 profile）；最后补充 (5) 全新 Stakeholder 评审——纯文档、规则或架构改动交由一档只读 `stakeholder`（[[stakeholder-review]]），交互式 UX 改动交由二档 `%TEMP%`/`/tmp` 隔离沙盒动手体验者（[[stakeholder-sandbox]]）。注：`SubagentStart` 会将父轨道的承诺注入执行类子代理、`ideo-scrum:stakeholder` 与从业者角色卡，同时跳过外部顾问、盲测的陌生人／读者人设、`Explore`、`claude-code-guide` 与 `statusline-setup`，且绝不改动父会话的 `.track`/`.fp`。[RAW-02#1.2, RAW-02#2, RAW-04#1.2, RAW-06#1.1, RAW-08#1.4, RAW-12#1.2]
- 传递多选项简报时须保持中立、不带倾向，只附硬约束与一手材料（[[escalation-tiers]]）。若子代理模式将 `model` 参数限制为短别名，须提前说明这一限制，切勿悄悄替换；运行时实际使用的模型须经回读核实（`model-alias readback`），界面上的模型切换仍留给 PO。[RAW-02#1.2, S33, S36]
- 在内存紧张的宿主上，Developer 保持单线程工作；重型 `## 5. Test` 任务（如 `--no-daemon` 的 CLI 评审或无头渲染）须先检查空闲内存，再串行排队执行。[RAW-02#1.2, RAW-08#1.2, S33]

## 相关节点

- [[five-roles]]（`roles/five-roles.md`）—— 角色
- [[escalation-tiers]]（`roles/escalation-tiers.md`）—— L1/L2/L3 与第二意见
- [[independent-test]]（`workflows/independent-test.md`）—— 第 5 章
- [[stakeholder-review]]（`roles/stakeholder-review.md`）—— 一档角色卡
- [[stakeholder-sandbox]]（`roles/stakeholder-sandbox.md`）—— 二档沙盒
- [[team-and-refinement]]（`workflows/team-and-refinement.md`）—— `What` 之前
- [[session-handoff]]（`workflows/session-handoff.md`）—— 交接
