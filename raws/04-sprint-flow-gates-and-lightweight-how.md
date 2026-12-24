---
id: RAW-04
title: "冲刺分支联动、4 道显式 Gate、去冲刺 HMW、轻量涌现 How 与文件直审迭代"
captured_at: "2026-12-12T13:13:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
status: active-raw
sources:
  - "Sprint 36 PO 结对逐条审定原话 (2026-12-12T10:40–13:10+08:00)"
  - "plugins/ideo-scrum/template/sprint-backlog-template.md"
  - "scrum/documents/feedback/20261212-0903-solo-ai-sprint-sizing-not-human-fatigue.md (PO 原话)"
  - "plugins/ideo-scrum/skills/memory/SKILL.md & details/{sprint,refinement,gates,handoff,flow-maps}.md @ 0.8.2"
supersedes_or_tensions:
  - "废除冲刺 §2.1 中的常驻 HMW 与 | HMW | PBI | 表，以及 §2.2 固定表格要求"
  - "废除 ## 3. How 中的 4 列工作项表、mark-done（✓ <date>）、孤立 go-ahead 行以及旧 review-handover（『go-ahead 不可转交』）禁令"
  - "砍掉 Gate (Increment → Test)，全冲刺定为 4 道 Gate；将检查点（含随时拉会开每日站会）与不设日历截止日从偏离表回归常规实战注意事项"
  - "放宽 full-text-review：允许先直接写／改入磁盘文件再审阅文件迭代"
  - "将单期 Sprint 流转图解耦归入本篇"
  - "显式优先级保留：本篇 §1.2 与 §2 早期 4-Gate 无门表述由 RAW-08 §1.1（5 道显式冲刺 Gate）显式优先覆盖，§1.3 轻量 How 表述由 RAW-09 §1.1（极简两列切片表）显式优先覆盖，§2 收官归档与自动打 tag 表述由 RAW-11 显式优先覆盖；多路线取舍拉入 IDEO Ideate 的原生头脑风暴发散链同步对齐 RAW-05 §1.3"
---

# 04 · 冲刺分支联动、4 道显式 `Gate`、去冲刺 HMW、轻量涌现 `How` 与文件直审迭代

## 1. PO 核心判断与原话理由

### 1.1 冲刺与分支 1:1 联动，切分看验证与防乱边界（不设日历截止日）
- **Sprint 与分支唯一绑定**（PO `2026-12-12 13:10+08:00` 定调）：每个进行中的 Sprint 对应唯一一个同名 Git 分支与 `scrum/sprint-NN-<suffix>/SprintBacklog.md`（使用 `sprint-backlog-template.md` 创建；单条分支上同一时刻只有一个活跃 Sprint 文件夹）。半小时的微改动同样走轻量冲刺（每章一两行即可），收官照旧走门禁与归档。
- **按对话与目标推进，不卡日历截止日（`no-end-date`）**：AI 按对话轮次工作，跟自然日历时间无关，因此 Sprint 不设截止日期，目标达成即收官（或由 PO / 获权 Master 叫停跑偏拖沓的冲刺）。
- **切分冲刺不套人类双周疲劳惯性**（PO `2026-12-12 08:54+08:00` 原话）：AI 不会累，拆不拆两个冲刺只看 **① 前期成果是否要先合入升级供下期真机试跑验证、② 单次验证盘子是否太杂、③ 是否会引发多线混乱**；只要规划清楚且无串行验证依赖，完全可在同一冲刺内派不同 Developer 分头推进。确需双冲刺并行时，按「改已有约定」与「加独立新东西」分线，开工前先锁死共用文件清单与先合入的一方。

### 1.2 全冲刺 4 道显式 `Gate`（清理旧 `gates.md` 与旧 `review-handover` 老黄历）
- **为什么设阶段门**（PO `2026-12-12 13:00+08:00` 阐明本质）：设 `Gate` 的本意不是剥夺 Developer 的技术自主权，而是**给人类 PO 留出清晰自然的关键参与点**（未放权时停门请示；PO 授权给 Master 后，Master 拥有完整权限代签过门，**旧版 `review-handover` 所谓「审阅可转交但 go-ahead 不可转交」彻底废止**；开启限时等待模式时亦可走 5 分钟 `CronCreate` 单发软门禁）。
- **4 道 `Gate` 的精确落点与职责**：
  1. **`Gate (Why → What)`**（第 1 章末）：确认 `§1.1 Sprint Goal`（可观察终态价值目标）与 `§1.2 Risk & Fear Questions`（2–5 对脆弱前提与可核验问题）立得住。**过此门后、正式展开 `What` 前，若需独立团队施工，由 Master 先把整个团队会话及对应隔离 worktree 全部开好就位。**
  2. **`Gate (What → How)`**（第 2 章末）：确认 `What` 范围无任何未明疑问，且测试方法与通过线已在 `§2.2` 提交冻结（`tests-criteria-first`）。
  3. **`Gate (How → Increment)`**（第 3 章末，**彻底取代旧孤立 `Go-ahead:`**）：放行开工，并**在同一行明确写入本次授予的 git 与动作边界**（例如：仅授权本分支本地 `commit`，未授权 `merge / tag / release / push`）。
  4. **`Gate (Test → Close)`**（第 5 章末）：凭第 5 章独立核验硬证据拍板收官（进入 Review / Retro），或显式拍板退回早期阶段返工（先前阶段的旧许可不自动延续到返工轮）。
- **为什么 `Increment` 与 `Test` 之间不设 `Gate`，且严禁 Developer 顺手把 `5. Test` 一锅端**（PO `2026-12-12 14:18–14:20+08:00` 补充铁律）：
  - 不设 `Gate` 的唯一含义是「施工完成转入独立核验属职责分离交接（`Developer → Master`），Master 接手测试无需先打断 PO 讨许可」，**绝不等于「Developer 看到中间没 `Gate` 就可以顺手继续往下写第 5 章」**。
  - **Developer 硬停止线**：Developer 完成代码构建与第 4 章自检记录、在授权范围内提交后，**必须保持 `## 5. Test` 完全留空并立即结束回合交回 Master**——严禁自己填写 `## 5. Test`，也严禁自己私派子智能体代跑正式 `Test`（很多时候 Dev 顺手全做完了，这是明确违规）。
  - **Master 接手 `5. Test` 的多手段调度**：Master 接棒后，为保护自身上下文并拿到独立硬证据，按改动性质自主挑选并组合**自动化测试／校验执行子智能体**、**干净上下文 `review` / 对抗核验子智能体**（Master 亲改 1–2 文件小活亦必派）、**浏览器／隔离沙箱／临时 profile 等运行态探针**与**只读 `stakeholder` Agent**，汇总带精确 commit SHA 的证据、Outcome 信号与 `§1.2` 风险回标写入 `## 5. Test`。
- **过门核标纪律（`read-the-goal`）**：每次签 `Gate` 前必须回读 `§1.1` 承诺表中的 `Sprint Goal` 原文（批准上一章产出本身不自动等于放行下一章，除非同一条指令明确表达放行）。

### 1.3 去冲刺 HMW、`§2.2` 自由精化、纯轻量 `How` 与落盘文件直审
- **`§2.1 Map`（纯目标态体验图，零 HMW）**：仅在涉及用户体验或跨角色流转变化时按需绘制 `flowchart TD`（节点可标 `(PBI-xxx)`），**彻底删除冲刺中的常驻 HMW 与 `| HMW | PBI |` 表**。
- **`§2.2 Refinement`（模板留白，按 Scrum 原典自由组织）**：不绑死固定表格，按实际精化需要写清入选 PBI、Developer 评估的 `Size`、补充验收条件（不重复抄写 `ProductBacklog.md` 已有 AC）、明确不在本期的范围红线、指向 `../ProductBacklog.md`（`§1.3` DoD）的核验重点及冻结的 `Test` 通过线。
- **`## 3. How`（纯 Scrum 轻量涌现方案，彻底删除 `mark-done`）**：
  - 废除旧固定 4 列 `Work item` 表与在 `Done when` 前标 `✓ <date>` 的 `mark-done` 旧规；
  - Developer 只写**够开工即止的轻量方案与关键技术取舍**（甚至可整体交由 Developer 自主定夺；仅当存在多路线权衡时才拉入 IDEO `Ideate` 发散碰撞——按 `RAW-05 §1.3` 走外层 `Brainstorming` 碰撞品味底线与隔离子代理纯问题框内嵌 `Brainstorming → Brainstorm selection → Independent Solution Sketches` 三维选种方法链），施工途中随新认知动态调整。
- **`## 4. Increment`、检查点与站会拉会、落盘直审迭代**：
  - **日志即唯一交接单（`log-is-the-handoff`）**：实时维护顶部 `> Started | Branch | PO | SM | Dev`、`> Now`、`> Waiting for PO`；第 4 章完整记录施工改动、认知修订与断点（开发者自检一律留第 4 章），让新会话仅凭日志即可续接；跨工具／跨会话协作同样以本日志为唯一事实账本。
  - **检查点与拉会排查并行不悖（`checkpoints` + Daily Scrum 精神）**（PO `2026-12-12 13:00+08:00` 校准）：AI 按会话推进，默认以阶段门、PO 问询及「卡住」（等决策、外部阻塞、同一招连败两次、原 `How` 已偏离目标）作为检查点；**同时传统每日站会（Daily Scrum）依然有用——遇到棘手阻塞或方向纠结时，PO 随时过来拉各角色开一场同步短会当面排雷**。
  - **持久文档允许先落盘进文件再审阅修改（放宽旧 `full-text-review`）**（PO `2026-12-12 13:00+08:00` 定调）：不必死板要求「必须先在对话框贴完几百行全文获批才许碰源文件」——完全可以先将初稿直接写入／改入工作树磁盘文件，让审阅者在编辑器里直接看真实文件提意见再迭代修改（定稿后的 PO 原话与第三方只读原典摘录则严格保持逐字不动）。

## 2. 单期 Sprint 流转图（解耦自原 `flow-maps.md` 并校准）

```mermaid
flowchart TD
    OPEN["开新分支与 scrum/sprint-NN-<suffix>/SprintBacklog.md<br/>（分支与 Sprint 1:1 唯一联动）"] --> WHY["1. Why：§1.1 Sprint Goal + §1.2 Risk | Question"]
    WHY --> G1{"Gate (Why → What)<br/>PO 或获权 Master / 限时等待"}
    G1 -- "需独立团队时：Master 先开齐全部角色会话与各 worktree" --> WHAT["2. What：§2.1 按需纯体验 Map（无 HMW）<br/>+ §2.2 Scrum 自由精化（锁范围、DoD 重点与 Test 通过线）"]
    WHAT -. "遇未知用户痛点：拉 IDEO 方法或开 scrum/ideo-*/" .-> WHAT
    WHAT --> G2{"Gate (What → How)"}
    G2 --> HOW["3. How：Dev 拟轻量涌现方案（无固定 4 列工作项表；多路线时先 Ideate）"]
    HOW --> G3{"Gate (How → Increment)<br/>一并锁死 git 动作边界"}
    G3 --> INC["4. Increment：施工、低保真原型探路（禁入增量）、第 4 章自检与续接记录<br/>（卡住时即刻报检查点或拉同步站会；新需求 handback 先入产品日志）"]
    INC -- "施工完毕：直接职责交接给独立审阅方（无门禁）" --> TEST["5. Test：Master 统筹（亲审或派 review / stakeholder 子代理）<br/>逐条核 Output Done、Outcome 信号与 §1.2 风险回标"]
    TEST -. "局部小错当场修并重测；方向返工须重过 Gate" .-> INC
    TEST --> G4{"Gate (Test → Close)"}
    G4 --> CLOSE["收官：Review 压缩入 scrum/sprint/sprint-NN-<suffix>.md + 删活跃夹<br/>+ 刷新产品日志 + Retro 单条入记忆 + 单提交打同名 Tag 合入 main"]
```

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 |
| --- | --- |
| Sprint 与分支 1:1 唯一绑定；切分冲刺看串行验证与防乱边界而非人类疲劳 | Sprint 36 PO 原话（`2026-12-12T08:54 & 13:10+08:00`） |
| 进 `What` 前由 Master 先开好团队会话与各 worktree；删旧 `review-handover` 禁区与旧 `mark-done` | Sprint 36 PO 原话（`2026-12-12T13:00+08:00`） |
| 4 道 `Gate`（砍 `Increment → Test` 门，合并孤立 `go-ahead`）、去冲刺 HMW、`§2.2` 留白、轻量 `How` | Sprint 36 PO 原话（`2026-12-12T10:40–12:43+08:00`） |
| 放宽 `full-text-review` 允许先写磁盘文件再审阅迭代；检查点结合随时拉会排查归入常规注意事项 | Sprint 36 PO 原话（`2026-12-12T13:00+08:00`） |
