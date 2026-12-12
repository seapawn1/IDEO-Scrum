---
id: RAW-04
title: "冲刺流转、4 道显式阶段门、去冲刺 HMW 与纯轻量涌现式 How"
captured_at: "2026-12-12T11:56:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
status: draft-v1-awaiting-po-review
sources:
  - "Sprint 36 PO 结对定案 (2026-12-12T10:40–11:20+08:00：§2.1 纯体验 Map 去 HMW、§2.2 留白、砍掉 Increment → Test 门保留 4 道 Gate、轻量 How 去 4 列工作项表)"
  - "scrum/documents/feedback/20261212-0903-solo-ai-sprint-sizing-not-human-fatigue.md (PO 原话)"
  - "旧 plugins/ideo-scrum/template/sprint-backlog-template.md @ 0.8.2 剥离出的全部填写规则"
  - "plugins/ideo-scrum/skills/memory/SKILL.md (Running a Sprint 前中段) & details/{sprint,refinement,gates,handoff}.md @ 0.8.2"
  - "scrum/ProductBacklog.md PBI-116 (SP-3) & PBI-126"
  - "MEMORY.md (parallel-sprints-list-shared-files-first, dev-selftest-stays-in-chapter-4, po-reviews-once-at-the-end, frozen-approved-text)"
supersedes_or_tensions:
  - "彻底废除冲刺 §2.1 中的常驻 HMW 与 | HMW | PBI | 耦合表（HMW 归位 IDEO Define 按需使用）"
  - "彻底废除 §2.2 Refinement 固定表格约束，恢复纯 Scrum 自由精化"
  - "彻底废除 ## 3. How 中的固定 4 列 Work item 表（含 mark-done ✓ 标格）与孤立 Go-ahead: 行；放行与 git 授权合入 Gate (How → Increment)"
  - "砍掉原拟的 Gate (Increment → Test) 门禁：施工完毕到独立 Test 属于角色职责交接而非向 PO 讨许可的关卡，全冲刺定为 4 道 Gate"
---

# 04 · 冲刺流转、4 道显式阶段门、去冲刺 HMW 与纯轻量涌现式 `How`

## 1. PO 核心判断与原话理由

### 1.1 `solo + AI` 冲刺切分原则：看结构依赖与验证闭环，不套人类双周疲劳惯性 `[PO 原话定案 · 2026-12-12]`
- **核心洞察**：AI 没有人类的生理疲劳，不会因为单期代码量或条目数多就「累垮」；在 `solo + AI` 团队中，决定拆不拆两个冲刺的真实标尺只有三条——**① 串行契约依赖（前一期产物要先合并升级，供后一期真机试跑验证）、② 验证复杂度与审阅隔离（防单次验证盘子太杂失控）、③ 架构防混乱边界**；只要规划清晰且无串行试跑依赖，完全可以在同一期冲刺内派不同 Developer 分头完成，不必套用人类双周时间盒「怕写不完」的惯性。
- **PO 原话依据（2026-12-12 08:54+08:00）**：
  > 「就是我们其实有可能会有点把它想成人类的冲刺了，你知道吗？就是为什么要拆两个冲刺，本质上是因为怕验证的问题嘛，怕验证太重了嘛，对吧。因为本质上来说 AI 是不会感觉到累的，它一个冲刺不会说太重或者说怎么样的，我觉得唯一就是怕它太乱。那如果说我们这个 planning 会议开好，其实我觉得也可以不拆成两个冲刺，我们派不同的 Developer 去干不同的活就是了呀。」
- **不设截止日与半小时微冲刺（`no-end-date`、`small-sprint`）**：冲刺不设日历截止日，目标达成即收官（或由 PO 叫停拖沓跑偏的冲刺）；哪怕半小时的小改动也走轻量冲刺文件夹（每章一两行即可），4 道门禁与收官归档照常生效，绝不在冲刺或授权 IDEO 探索之外搞无账本的野路子散活。
- **并行小冲刺 WIP 与共用文件护栏（`SP-3`、`parallel-sprints-list-shared-files-first`）**：确实需要双冲刺并行时，按「改已有核心／约定」与「加独立新能力」分线，**开工前先列清共用文件清单并锁死哪一条线先合入 `main`**，后合入的一方在触碰共用文件前先同步 `refs/heads/main`，严控并行 WIP 上限。

### 1.2 冲刺 4 道显式阶段门（`Gate`）与书面移交代理 `[PO 已拍板 · 2026-12-12]`
- **全冲刺仅设 4 道真正有决策含金量的 `Gate`**：
  1. `Gate (Why → What)`：目标终态对不对、脆弱前提风险抓没抓准；
  2. `Gate (What → How)`：范围边界、入选 PBI、DoD 核验重点与正式 `Test` 通过线锁没锁死；
  3. `Gate (How → Increment)`（**吸收原 `Go-ahead:`**）：轻量技术方案是否可行，**并一并写清本次授权的 git 与操作边界**（如：仅限本分支本地 `commit`，未授权 `merge / tag / release / push`）；
  4. `Gate (Test → Close)`：看独立核验证据拍板收官（进入 Review / Retro），或显式授权退回早期阶段返工。
- **为什么果断砍掉 `Increment → Test` 之间的 `Gate`**（PO `2026-12-12 11:11+08:00` 提议定案）：验收标准早已在 `What → How` 锁死，动手授权早已在 `How → Increment` 放行；Developer 写完增量并做完第 4 章自检后，理应**直接交接给独立核验方（Master 或新鲜只读子代理）执行 `## 5. Test`**，拿到硬证据后再在 `Gate (Test → Close)` 一次性请 PO 裁决——中间设门纯属无谓打断。
- **门禁决策权绝不硬编码锁死「仅限 PO」**（PO `2026-12-12 11:11+08:00` 强调）：
  - **批准阶段产出 ≠ 放行下一阶段**（除非同一条消息同时明示两者；退回旧阶段重做同样需过门，先前许可不自动延续）；
  - 默认由人类 PO 拍板，但**只要在 PO 书面移交（written handover）覆盖范围内，Master 同样可直接签署过门并注明授权出处**（校验脚本与规约均不得做「只认 PO 字面签名」的僵死限制）；
  - **签门前必读目标原文（`read-the-goal`）**：每次记录 `Gate` 决定前，必须先回读 `§1.1` 承诺表中的 `Sprint Goal` 准确原文（涉产品方向时并读 `Product Goal`），并在带时间戳的门禁行附记彼时目标快照备查（读不到目标原文立即停手）。

### 1.3 去冲刺 HMW、`§2.2` 彻底留白与纯轻量涌现式 `## 3. How` `[PO 已拍板 · 2026-12-12]`
- **`§2.1 Map` 彻底剥离冲刺 `HMW`**：冲刺 `§1.2` 已有 `Risk & Fear Questions`，再在 `§2.1` 强绑 `| HMW | PBI |` 表会导致 80% 重复凑数八股。终态：`§2.1 Map` **仅按需绘制纯目标态体验 `flowchart TD`**（5–15 步，受影响节点可标 `(PBI-xxx)`；纯内部底座小冲刺无需画图时可精简或从略），**冲刺模板与冲刺流程中彻底清零 `HMW`**。
- **`§2.2 Refinement` 模板留白，按 Scrum 原典自由精化**（PO `2026-12-12 11:15+08:00` 拍板：「这一节就单纯是 `2.2 Refinement`，下面啥都不写，不要写死表格，让它自己根据 Scrum 的理论理解」）：防止固定 4 列表诱导 AI「只填表不写范围红线与核验说明」。在 `§2.2` 中按 Scrum 精化实质写清：入选 PBI（Forecast）、Developer 估算的 `Size`、不重复产品日志既有 AC 的补充验收条件、跨条目依赖与明确不在本期的红线、指向 `../ProductBacklog.md`（`§1.3` DoD）的链接与本期核验重点，以及在跑正式 `Test` 前提前提交冻结的测试方法与通过线（`tests-criteria-first`）。
- **`## 3. How` 回归纯 Scrum 轻量涌现方案**：
  - 废除旧版强制拆「每格 `<= 1` 会话」的 4 列 `Work item` 表、`mark-done` 的 `✓ <date>` 标格仪式与文末孤立 `Go-ahead:` 行；
  - Developer 只写**够开工即止的轻量方案 + 关键技术取舍与已知风险**，施工过程中随新发现随时动态调整（`Sprint Backlog is a plan by and for the Product Developers`）；
  - 只有在真遇到多路线架构／交互权衡时，才拉起 `ideo-kernel` 的 `Ideate`（如 `cross-domain-reference-scan`、`independent-solution-sketches`）先隔离发散再与 PO 碰撞品味；单一路线直球改动直接写方案，零多余仪式。

## 2. 机制边界与豁免（命名、交接与第 4 章施工纪律）

- **冲刺目录、分支与 Tag 同名（`sprint-folder`）**：每期一个文件夹 `scrum/sprint-NN-<suffix>/SprintBacklog.md`（两位递增编号 + 主题短后缀），对应同名 Git 分支（或隔离 worktree 分支），收官时打同名 Git Tag 并删分支。
- **日志即唯一交接单（`log-is-the-handoff`、`developer-elsewhere`）**：
  - 顶部三行 `>` 元数据（`Started | Branch | PO | SM | Dev`、`Now`、`Waiting for PO`）随阶段与待决问题实时更新，不另造独立交接文档；
  - 跨会话或跨工具（如 Codex / DSH / 另一 CC 会话）协作时，`SprintBacklog.md` 始终是唯一事实真源：能直连发消息则直连（长审阅意见写文件传路径），不能直连则轮流在同一日志上接力并在未获 commit 授权时保留工作区改动注明下一棒归属。
- **`## 4. Increment` 施工记录、自检与检查点（`increment-notes`、`dev-selftest-stays-in-chapter-4`、`checkpoints`）**：
  - 第 4 章记清改了什么、核心认知修订与原因、提交哈希及下一步断点，确保任何一个新开会话**仅读这份日志就能直接续接，无需重新推导全局**；
  - **施工期开发者自检一律留在第 4 章**，绝不抢填 `## 5. Test`；
  - **检查点（`checkpoints`）**：在每道阶段门前、PO 主动询问时，或遇到「卡住」（等 PO 专有决定、外部阻塞、同一办法连败两次、当前 `How` 已无法通向 `Sprint Goal`）时，立即停手对照 `Sprint Goal` 汇报，绝不闷头硬扛。
- **持久新文档审阅节奏（`outline-first`、`full-text-review`、`po-reviews-once-at-the-end`、`frozen-approved-text`）**：
  - 全新持久大文档或协议：可先对章节骨架／初稿，团队内部（Developer 起草 → Master / 子代理核对）先把整份高质量草稿打磨到位再推给 PO 整份审阅，减少碎片打断；
  - **定稿原话与原典摘录不动**：重组 PO 已逐字敲定的文本或第三方原典摘录时逐字保留，不擅自润色改写。

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 | 状态 |
| --- | --- | --- |
| `solo + AI` 冲刺切分看串行试跑与防乱验证边界，而非人类双周疲劳 | `20261212-0903-solo-ai-sprint-sizing-not-human-fatigue.md`（PO 原话） | **PO 已拍板** |
| 冲刺 `§2.1 Map` 纯体验按需画、彻底删除冲刺 `HMW` 与 `\| HMW \| PBI \|` | Sprint 36 PO 定案（`2026-12-12T10:40+08:00` / `4c3d64b`） | **PO 已拍板** |
| `§2.2 Refinement` 模板不放固定表格与槽位，按 Scrum 理论自由精化 | Sprint 36 PO 定案（`2026-12-12T11:15+08:00`） | **PO 已拍板** |
| `## 3. How` 回归纯 Scrum 轻量涌现方案，废除 4 列工作项表、`✓` 标格与孤立 `Go-ahead:` | `PBI-126`、Sprint 36 PO 定案（`2026-12-12T10:40–11:19+08:00`） | **PO 已拍板** |
| 全冲刺定为 4 道 `Gate`（砍掉 `Increment → Test` 门），支持书面移交下 Master 代签 | Sprint 36 PO 定案（`2026-12-12T11:11–11:19+08:00`） | **PO 已拍板** |
| 每次过门前强制回读 `§1.1` 目标准确原文并留彼时目标快照 | `Memory: read-the-goal`、`details/gates.md` | 待 PO 复核繁简 |
| 开发者自检留第 4 章、正式 `Test` 前先提交冻结通过线 | `Memory: tests-criteria-first`、`MEMORY: dev-selftest-stays-in-chapter-4` | 现行定案 |

## 4. 待 PO 深聊拍板焦点

1. **门禁行「附带抄一遍当时 Sprint Goal 全文快照」的繁简度**：现行 `details/gates.md` 要求每一道阶段决定行里都把当时的 `Sprint Goal` 原文再抄一遍作历史快照（就像本冲刺日志里每道门后面那一大串「放行当时 `§1.1` Sprint Goal 快照：……」）。你觉得每道门都重抄一遍长长的 Goal 有必要吗，还是**只在 `Why → What` 定标（或中途真改了 Goal）时记一次，后面几道门只读不重抄**就够了？
2. **「半小时的活也要开 Sprint」（`small-sprint`）**：在日常真实项目里，改两行 typo 或极小修补你是真坚持「半小时也建个 `sprint-NN` 文件夹」，还是有个更实际的免开冲刺下限？
