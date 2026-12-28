---
name: session-handoff
description: "以 Markdown 日志作为唯一的跨会话交接账本：含实时更新的 Now 与 Waiting for PO 头部、第 4 章施工记录、检查点及按需拉起的 Daily Scrum。"
aliases: ["log-is-the-handoff", "increment-notes", "Now / Waiting for PO", "checkpoints", "ad-hoc Daily Scrum", "post-compaction reread", "ticket-session decoupling", "staggered log writes", "compact-over-handoff"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-02#1.2, RAW-02#1.3, RAW-04#1.2, RAW-04#1.3, RAW-06#1.1, RAW-07#1.1, RAW-08#1.1, RAW-08#1.4, RAW-08#1.5, SG2020, SGEP-2026.1, S30, S31, S32, S33, S34, S35]
updated: "2026-12-22"
---

# 跨会话日志交接、检查点与 Daily Scrum 碰头会

AI 会话随时可能结束、触发压缩或切换工具，因此磁盘上的 Markdown 日志是唯一的跨会话交接账本（`log-is-the-handoff`）。实时更新的顶部状态栏与第 4 章施工记录，让全新会话无需聊天记录也能在 Sprint 中途直接接手，并在推进中配合检查点与按需拉起的 Daily Scrum 碰头会。

## 以日志作为唯一交接账本（`log-is-the-handoff`）

- 把 `SprintBacklog.md` 与 `IdeoBacklog.md`（[[ideo-discovery-and-prototypes]]）作为跨压缩、跨全新会话与跨工具运行的唯一事实账本（`ticket-session decoupling`）。将 Markdown／Git 状态与聊天窗口解耦，无需外部数据库也不会丢失任何状态。[RAW-04#1.3, S35]
- 保持顶部状态栏实时更新（`Now / Waiting for PO`）：每当状态变化，立即更新 `> Started | Branch | PO | SM | Dev`（或 `> Opened | Question | For | Owner`）、`> Now:`（当前阶段与最新决定）以及 `> Waiting for PO:`（待 PO 回答的问题，无则填 `None`）。[RAW-04#1.3]
- 当 `main` 上的 SM 与 `.claude/worktrees/` 中的 Developer 共用同一份 `SprintBacklog.md` 时，须串行化跨 worktree 写入（`staggered log writes`）。SM 跨目录写入前应先确认工作会话处于 `idle` 状态（或将逐字 Markdown 交给对方先提交）；工作会话被唤醒后，应先查看 `git status`/`git diff`，保住 SM 尚未提交的修改。[RAW-02#1.3, RAW-04#1.3, S30, S31, S34, S35]
- 发生压缩、会话恢复或执行 `git merge --ff-only main` 后（`post-compaction reread`），在起草 `## 1. Why` 承诺、`§1.2` 风险或继续推进 `## 4. Increment` 之前，务必重读磁盘上的活跃日志、目标源文件、纯骨架模板与权威的内核／方法文件，并查看 `git status`/`git diff`。因为压缩摘要往往滞后于最近几轮对话，fast-forward 合并也会改变基线计数（[[commitments-and-dod]]）。[RAW-01#1.3, RAW-04#1.3, RAW-08#1.5, S30, S32, S33]
- 对于已经深入推进的会话，优先执行指明保留要点的定向 `/compact`，而非直接更换新会话（`compact-over-handoff`，并搭配 `post-compaction reread`）；绝不主动打断正在 `working` 或正与 PO 结对工作的兄弟会话，改为等待其被动 `idle` 唤醒或按计划同步（[[context-protection]]）；需要真人确认的事项应合并成一轮提出，并附上推荐默认值。[RAW-02#1.2, RAW-04#1.3, RAW-08#1.5]

## 第 4 章施工记录（`increment-notes`）

- 在 `SprintBacklog.md ## 4. Increment` 中持续记录施工改动、基于实证的计划修订、有意的约定偏离（[[terms-and-templates]]）、可续接的断点以及 Developer 自检输出。[RAW-01#1.1, RAW-04#1.3]
- 在多站式评审或 `po-as-developer` 走查期间（[[five-roles]]），将 PO 的品味决定原话及经 PO 批准的施工中 `§2.2` 可写／只读边界变更，及时写入 `## 4. Increment`，并每推进几个站点就做一次本地提交。这样可以防止压缩丢失信息，确保 [[independent-test]] 审计的是更新后的范围。[RAW-04#1.3, RAW-06#1.1, S35]
- Developer 自检仅记在 `## 4. Increment` 内，并在 `Gate (Increment -> Test)` 之前硬性停住（[[stage-gates]]、[[increment-and-handback]]）；保持该阶段门待签、`## 5. Test` 留白，直到正式的 [[independent-test]] 开启。[RAW-04#1.2, RAW-04#1.3, RAW-08#1.1, RAW-08#1.4]

## 检查点与按需同步的 Daily Scrum 碰头会

- AI 工作按对话轮次推进，而非按 24 小时周期运转，因此 `checkpoints`（检查点）应在 [[stage-gates]]、PO 询问，以及任何*卡住*的状态下触发。所谓卡住，包括等待某个决定、遭遇阻碍、同一种做法连败两次，或发现 `## 3. How` 偏离了 `Sprint Goal`。这属于 AI 协作的操作注记，不算对 Scrum 的偏离（[[departures]]）。[RAW-04#1.3, RAW-07#1.1, SG2020]
- 检查点应搭配按需拉起的 `ad-hoc Daily Scrum` 碰头会：一旦出现棘手阻碍或跨角色的方向纠葛，PO 或 SM 立即召集各活跃角色开一场短会，共同摆明并清除障碍。[RAW-04#1.3, RAW-07#1.1, SGEP-2026.1]

## 相关节点

- [[context-protection]]（`roles/context-protection.md`）—— 被动 idle 唤醒
- [[increment-and-handback]]（`workflows/increment-and-handback.md`）—— 第 4 章 `Test` 前硬停
- [[independent-test]]（`workflows/independent-test.md`）—— 第 5 章独立审计
- [[stage-gates]]（`workflows/stage-gates.md`）—— 五道 Sprint 阶段门
- [[timed-waiting]]（`workflows/timed-waiting.md`）—— 5 分钟软门定时器
- [[stateless-board]]（`artifacts/stateless-board.md`）—— 顶部状态栏扫描
- [[commitments-and-dod]]（`artifacts/commitments-and-dod.md`）—— Sprint Goal 重读
- [[five-roles]]（`roles/five-roles.md`）—— 第 4 章角色配对
- [[departures]]（`architecture/departures.md`）—— AI 注记与偏离区分
