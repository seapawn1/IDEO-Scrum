---
id: RAW-02
title: "五方角色分工、SuperAgent 多会话编排与转达隔离纪律"
captured_at: "2026-12-12T11:55:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
status: draft-v1-awaiting-po-review
sources:
  - "Sprint 36 PO 结对定案 (2026-12-12T11:27–11:52+08:00：commands/master.md 改名、SGEP Product Developer、去子代理强背内核、只读 stakeholder Agent)"
  - "旧 plugins/ideo-scrum/commands/{scrum-master,developer,supporter,stakeholder}.md @ 0.8.2 剥离出的自写编排条款"
  - "plugins/ideo-scrum/skills/memory/SKILL.md & details/roles.md @ 0.8.2"
  - "scrum/ProductBacklog.md PBI-116 & PBI-125 (FB-001, FB-002, FB-006, SP-3, SP-4)"
  - "references/dsh-superagent-prototype-zh/prompts/{orchestrator,worker,dispatch}.md"
  - "MEMORY.md (refinement-summon-all-roles, developer-owns-worktree, master-helper-division, no-workflow-on-explicit-task-brief)"
supersedes_or_tensions:
  - "主插件角色命令从 4 个收敛为 3 个（master / developer / supporter），stakeholder 下沉为双端单源只读 Agent"
  - "命令名 scrum-master 改名为 master（消除 /ideo-scrum:scrum-master 双重前缀），正文保留 Scrum Master 学名"
  - "废除旧命令第 2 段『强制所有子代理预加载三大方法论内核』的硬规定"
---

# 02 · 五方角色分工、SuperAgent 多会话编排与转达隔离纪律

## 1. PO 核心判断与原话理由

### 1.1 三常驻角色命令 + 一只读外部视角 Agent 的终态布局 `[PO 已拍板 · 2026-12-12]`
- **入口形态收敛**：
  - **人类 PO**：价值方向、Product/Sprint Goal、PBI 取舍排序、品味碰撞与最终验收问责人；当 PO 亲自写代码或改协议时，按 `po-as-developer` 以联合 Developer 身份参与并共同敲定 `How`。
  - **`master` 命令（`/ideo-scrum:master`，DSH `/master`）**：项目流程守护者与 SuperAgent 总编排（Orchestrator）。命令名去掉冗余 `scrum-` 前缀，正文角色学名仍为 `Scrum Master`，加载 `ideo-kernel → scrum-kernel → sprint-kernel`（伴生插件开启时自动追加 `ideo-scrum-wiki:wiki`）。
  - **`developer` 命令（`/ideo-scrum:developer`，DSH `/developer`）**：技术方案主人与构建者（SuperAgent Worker），采用 SGEP 2026.1 `Product Developer` 权责定义，加载三核心内核。
  - **`supporter` 命令（`/ideo-scrum:supporter`，DSH `/supporter`）**：常驻无决策运营助手与 PO 原话信使，加载 `ideo-kernel → scrum-kernel`。
  - **`stakeholder` 只读 Agent（`plugins/ideo-scrum/agents/stakeholder.md`）**：从旧命令下沉为**宿主硬件级只读子代理**（`tools: Read, Grep, Glob, Skill`；禁 `Write / Edit / NotebookEdit / Bash / Agent`；DSH 对等只读 + `maxDepth: 1`），每次调用只代入**一个**具体 Stakeholder 身份／角色卡，加载 `ideo-kernel → scrum-kernel` 后独立寻找满意度落差（satisfaction gap）。
- **砍掉「强制一切子代理预加载三大内核」**（PO `2026-12-12 11:27+08:00` 定案）：搜代码（`Explore`）、结构校验（`plugin-validator`）、隔离草拟方案的子代理根本不需要背诵三大方法论内核；只有真正担任独立角色会话（如独立 `Developer` 或 `stakeholder`）时才按各自入口加载所需内核，彻底杜绝便宜模型在子代理中连调多技能白耗上下文与超时。

### 1.2 Master 作为 SuperAgent Orchestrator：护上下文、轻派单、不越俎代庖 `[PBI-116 / FB-001 / FB-006]`
- **严护自身上下文窗口（Context Protection）**：Master 的核心职责是做流程判断、守住承诺与阶段门、把控多线节奏——**不是秘书，也不是主力码农**。
  - 凡涉及成块代码施工、跨多文件源码深挖、多轮外部文档检索或低保真原型探路，Master 一律派给独立 `Developer` 会话（或专项只读搜索子代理），绝不自己通读海量源码把主上下文撑爆。
  - **小活豁免**：仅涉及一两个文件、几分钟能说清改完的极小改动，可由 Master 直接动手，无需强行新开独立 Developer 走全套重仪式；但 **Master 自己动过手的工作绝不能自审**，正式 `Test` 必须派全新只读子代理做对抗复核。
- **原始引用 + `≤ 30` 词短便签派单（Dispatch without Inventing Plans）**：借鉴 `dsh-superagent-prototype` 的 `orchestrator.md`，Master 向独立 Developer 派工时，只传递**原始日志／需求文件锚点、阶段门授权边界（含 git 范围）与不超过 30 词的简短背景便签**——**严禁替 Developer 预写具体实现步骤或技术详设**（怎么实现归 Developer 自主决定；范围已锁死的派工简报同时显式禁止 Developer 自启多视角 `Workflow` 刷屏，防消息爆炸）。
- **跨项目边界（`one-scrum-master`）**：每个项目由唯一一个本项目的 Master 会话统筹；若存在跨多个仓库之上的顶层总控会话，顶层会话只做汇总展示，一切事实与承诺始终只写回各项目自己的 `scrum/` 日志。

### 1.3 有独立 Developer 时：Refinement 前召齐角色，并与宿主 worktree 解耦 `[FB-002 / SP-4 / MEMORY]`
- **防「二传手」失真（`refinement-summon-all-roles`）**：如果本期 Sprint 需要独立 Developer 会话施工，应在 `Why` 定标后、**`## 2. What`（`Refinement`）收口前就召齐 PO + Master + Developer**，让 Developer 直接参与范围澄清、边界确认与专属 `Size` 评估，避免 Master 闭门写完大段 What 再转述给 Developer 造成理解偏差或返工。若本期无独立 Developer（由 Master 顺手直做小冲刺），则免去多余召齐仪式。
- **worktree 归属与角色解耦（`developer-owns-worktree`）**：Master 常驻主检出 `main` 统筹全局与归档收官；独立代码施工由 Developer 会话在自己的隔离 worktree（`.claude/worktrees/`，开场先核对并追平本地 `refs/heads/main`）中推进，避免双会话抢同一工作树或收官删目录锁死。

### 1.4 Developer 作为 SuperAgent Worker：技术自主、不可变授权与超范围显式退单（`handback`）`[PBI-116]`
- **主场主权**：Developer 独占 `Size` 估算、`## 3. How` 轻量方案设计、不进正式增量的一次性低保真 `Prototype ↔ Test` 探路、`## 4. Increment` 施工与续接笔记（写到新会话只读日志就能无缝接手的清晰度）。
- **不可变授权与超范围 `handback`（`new-work-registered`）**：Developer 严格在当期选中 PBI 范围与 `Gate (How → Increment)` 授予的 git 权限（如仅限本分支本地 `commit`，禁 `merge / tag / release / push`）内行事。施工中若发现计划外需求、前置架构缺口或范围外顺手改动冲动，**严禁做 A 顺手私做 B**——必须显式 `handback` 汇报给 Master / PO，先登记为 `ProductBacklog.md` 新 PBI，再由 PO 决定是否入本期（Sprint Goal 不变，范围可重谈）。
- **施工者永不自审（`reviewer-required`）**：Developer 的自检输出一律留在 `## 4. Increment`；正式 `## 5. Test` 必须由非施工者（Master 或全新独立只读子代理）执行。哪怕 Developer 是从 Master 会话共享上下文分叉出的，只要 Master 本身没亲手写该增量，仍由 Master 审阅。

## 2. 机制边界与豁免

### 2.1 Supporter 三级问题分流与 `PO (via Supporter)` 原话转达链 `[剥离自旧 supporter.md & roles.md · 待 PO 复核]`
- **只接零决策杂务**：按 PO 或 Master 请求刷新无状态 `scrum/ScrumBoard.html`、把已拍板的条目与状态整理进 `ProductBacklog.md`（冲刺日志与 IDEO 日志归各自执行会话写，Supporter 不代写）、从日志忠实汇总进展、向用户解释本插件机制。
- **三级提问分流（`ask-the-po`）**：
  1. 角色职责内的技术或执行细节 → 自己拍板，别往上推；
  2. Scrum 流程与跨会话协调问题 → 找 Master（无 Master 会话时直接找 PO）；
  3. 仅限 PO 拍板的事项（Goal、PBI 选目与排序、书面移交外的 `Gate`、个人品味、工具权限与对外动作）→ 直接找 PO，或交由常驻 Supporter 从各日志 `> Waiting for PO:` 收集后**一次性带完整上下文合并呈交 PO**（合并提问时事实先自查，每题附推荐答案 `facts-then-questions`）。不属于 PO 的问题由 Supporter 退回提问方并指明归属。
- **逐字带回与可追溯标记（`answers-back`、`po-word-relayed`、`relay-limits`）**：
  - Supporter 严禁删改、润色或替 PO 作答；带回的 PO 意见须附原话、日期与发言出处（会话名与时间），接收方按 `PO (via Supporter): <原话>` 记录并视同 PO 本人意见；
  - 凡涉及**范围、条目变动或 `Gate` 放行**的 PO 答复，统一先交 **Master** 记录并分派接收会话；
  - 涉及权限、设置、`CLAUDE.md`/`AGENTS.md`、push、release 的高敏转达，仅在 PO 明确授权该 Supporter 时有效（转达中须写明何时何处获授权；宿主自身的弹窗确认仍由 PO 在执行会话内亲点）。

### 2.2 外部视角 `stakeholder` Agent 调用规矩 `[PO 已拍板 + PBI-125]`
- **角色卡优先序**：项目在 `.claude/agents/` 下建有专属 Stakeholder Agent（如本仓的 `first-time-user`、`veteran-user`、`public-reader`）时，优先直接唤起专属卡；无专属卡时，唤起插件通用只读 `stakeholder` Agent，并在调用 prompt 中原样传入 `ProductBacklog.md §2.1` 利益相关者表中的**某一行**作为本次唯一身份（若表为空，先请 PO 定一行）。
- **唤起权限边界**：冲刺施工途中（Formative feedback），任何角色（含 Developer）均可随时唤起全新 `stakeholder` 子代理试水挑刺；但在正式 **Sprint Review** 验收时，**仅限 PO 或 Master 唤起外部视角，施工者（Builder）严禁自唤**。
- **常驻会话禁冒充外部眼光**：任何已参与项目讨论或跑腿的常驻会话（包括 Supporter、Master、Developer）都带有历史上下文，绝不得自称拥有「新鲜外部视角」。

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 | 状态 |
| --- | --- | --- |
| 角色收敛为 `master` / `developer` / `supporter` 3 命令 + 单源只读 `stakeholder` Agent | `PBI-116`、`PBI-125`、Sprint 36 PO 定案（`2026-12-12T11:46–11:52+08:00`） | **PO 已拍板** |
| 删除「所有子代理强制预加载三大内核」，按角色入口按需加载 | Sprint 36 PO 定案（`2026-12-12T11:27+08:00`）、`MEMORY: cheap-model-read-loop-timeout` | **PO 已拍板** |
| Master 护上下文、原始锚点 + `≤ 30` 词短便签派单、禁替 Dev 写详设、明确清单禁开 `Workflow` | `FB-001`、`FB-006`、`dsh-superagent-prototype/prompts/orchestrator.md`、`MEMORY: no-workflow-on-explicit-task-brief` | 待 PO 复核细度 |
| 有独立 Dev 时 Refinement 前召齐 PO+SM+Dev；SM 留 `main`，Dev 建并拥有 worktree | `FB-002`、`SP-4`、`MEMORY: refinement-summon-all-roles`、`developer-owns-worktree` | 现行实战沉淀 |
| Developer 不可变授权与计划外工作显式 `handback` 退回登记 PBI | `dsh-superagent-prototype/prompts/worker.md`、`Memory: new-work-registered`、`Sprint 02 做 A 顺手做 B` | 现行定案 |
| Supporter 三级分流、`PO (via Supporter)` 原话转达与 `relay-limits` | 旧 `commands/supporter.md`、`details/roles.md`（`PBI-86` Sprint 27） | 待 PO 复核详略 |
| `stakeholder` 优先项目专用卡、次选通用只读 Agent 喂 `§2.1` 单行卡、Review 禁施工者自唤 | `PBI-125`、旧 `commands/stakeholder.md`、Sprint 36 `§2.2` AC | **PO 已拍板** |

## 4. 待 PO 深聊拍板焦点

1. **SuperAgent 派单便签尺度**：Master 派单「只给原始日志锚点 + `≤ 30` 词短便签、不替 Dev 写实现方案」这条，在 Wiki 里写成硬红线还是弹性原则（例如复杂并行冲刺需要先把共用文件接口划死时允许列接口边界）？
2. **Supporter 那套跨会话转达细则（`PO (via Supporter)` + `relay-limits`）**：你在日常真实项目里常开独立 Supporter 当传话筒吗？这套在 Wiki 里是保留完整协议，还是压缩成 3 句话的轻量版？
3. **Refinement 召齐时机**：开独立 Dev 时，你是喜欢「`Why` 一过门就拉 Dev 进场一起聊 `What`」，还是「Master 先和你把大框摸清，最后封 `What → How` 门前拉 Dev 进来估 `Size` 和挑刺」？
