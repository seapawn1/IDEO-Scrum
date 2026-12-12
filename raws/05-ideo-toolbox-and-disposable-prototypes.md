---
id: RAW-05
title: "IDEO 五模式按需工具箱、Define 双轨 POV+HMW、4 道模式门与一次性原型"
captured_at: "2026-12-12T11:56:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
status: draft-v1-awaiting-po-review
sources:
  - "Sprint 36 PO 结对定案 (2026-12-12T11:04–11:19+08:00：剥离 IdeoBacklog 模板备注、Define 设 2.1 POV 表+四段填空与 2.2 HMW 表、砍掉 Prototype → Test 门保留 4 道模式 Gate)"
  - "旧 plugins/ideo-scrum/template/ideo-backlog-template.md @ 0.8.2 剥离出的全部填写规则"
  - "plugins/ideo-scrum/skills/memory/SKILL.md (The five modes and the IDEO log 5 条) & details/ideo-ending.md @ 0.8.2"
  - "plugins/ideo-scrum/skills/ideo-kernel/{SKILL.md,modes/define.md,methods/point-of-view.md}"
  - "MEMORY.md (design-line-po-in-the-room)"
supersedes_or_tensions:
  - "废除旧 memory/details/{gates,ideo-ending}.md 中『IdeoBacklog.md 各模式之间不设阶段门』的旧规，改为 4 道非线性模式 Gate（唯独 Prototype ↔ Test 连体实验不设门）"
  - "将从冲刺剥离的 HMW 正式归位为 IdeoBacklog.md ## 2. Define 下的 ### 2.2 How Might We 标准产出节"
---

# 05 · IDEO 五模式按需工具箱、`Define` 双轨 `POV + HMW`、4 道模式门与一次性原型

## 1. PO 核心判断与原话理由

### 1.1 IDEO 五模式的定位：唯一交付主轨背后的非线性共享探索工具箱 `[现行定案 + PO 已拍板]`
- **单轨交付 + 按需探索**：Scrum Sprint 是唯一的正式交付主轨；IDEO 五模式（`Empathize`、`Define`、`Ideate`、`Prototype`、`Test`）不是另一条平行的交付流水线，而是贯穿产品空白期与冲刺各阶段的**非线性共享探索工具箱**——只要遇到「用户（人类或 AI 参与者）究竟想要什么、怎样才算好」没有现成把握的问题，绝不直接跳去拍脑袋写技术方案，先按需拉入对应模式与方法（读取完整 `modes/<mode>.md` 与 `methods/<file>.md`，绝不仅凭方法名望文生义）；反之，当影响与路径已经清晰低风险时，直接轻装推进，零方法论仪式。
- **内联记录 vs 独立 `IdeoBacklog.md`（`open-ideo-log`）**：
  - 单次会话内只用 **1–2 个方法**就能说清时：结论直接内联记入所服务的日志（`ProductBacklog.md` 的 `Refinement` 列，或 `SprintBacklog.md` 的 `§2.2` / `## 4. Increment`）；
  - 跨越 **3 个及以上方法**或需要**多会话持续探索**时：开启独立 `scrum/ideo-<suffix>/IdeoBacklog.md`（不编号；默认共用所服务 Sprint 的分支，服务产品日志时留当前分支或 `main`；顶部 `For:` 链向 `../ProductBacklog.md` 或 `../sprint-NN-<suffix>/SprintBacklog.md`，自身不另立承诺）。

### 1.2 `IdeoBacklog.md` 的 `## 2. Define` 双轨定型与 4 道模式门 `[PO 已拍板 · 2026-12-12]`
- **`## 2. Define` 标准双子节（`2.1 Point of View` + `2.2 How Might We`）**（PO `2026-12-12 11:15–11:19+08:00` 亲自拍板）：
  1. **`### 2.1 Point of View` 同时保留三要素表与 Bootleg 四段加粗填空段**：
     - `| User | Need | Insight |` 三要素综合表（源自 d.school `modes/define.md`：具体鲜活的用户而非宽泛人群统计 + 关键需求 + 扭转视角的洞察）；
     - `**We met** <user>. **We were surprised to notice** <observation>. **We wonder if this means** <insight>. **It would be game-changing to** <direction>.`（源自 d.school *Bootleg* 2018 `point-of-view.md` 四段填空，确保外人一眼读懂逻辑链且不暗藏单一实现方案）。
  2. **`### 2.2 How Might We`（`# | How Might We` 表）**：从 POV 自然生长出宽窄适度的发散跳板问题——把 `HMW` 从冲刺模板剥离后，这里就是它在设计思考里最正统的归宿。
- **4 道非线性模式 `Gate`，唯独 `Prototype` 与 `Test` 之间不设门**（PO `2026-12-12 11:11+08:00` 提议定案）：
  - `Empathize`、`Define`、`Ideate`、`Test` 四章末尾均设 `Gate (<Mode> → <Next mode or Close>): <Pending, or timestamp — decision>`（因为 IDEO 五模式是非线性的，下一站可以是任意模式或 `Close` 收束回流；默认 PO 拍板，书面移交范围内 Master 可代签）；
  - **为什么 `Prototype` 与 `Test` 之间不设 `Gate`**：遵循 d.school *Design in tandem* 原意——做粗糙原型的唯一目的就是立刻拿去测变量，且常在几分钟内边测边改多轮；在 `Ideate` 过门选定要试的候选后，`Prototype ↔ Test` 作为一个完整连体实验一气呵成，拿到真实反馈证据后再在 `Test` 末停下拍板结论去向。

## 2. 机制边界与豁免（单人 + AI 探索三条铁律）

### 2.1 共情先捕现象，盲点作为搭档直问 PO，PO 亲自在场定共情与定义
- **现象先于方案**：在 `Empathize` 中先捕捉具体场景、上一次真实经历（"last time" stories）、土办法绕路（workarounds）、言行落差与逐字原话，再去盘点工具或架构。在人机协同产品中，直接与产物交互的对象可能是人类，也可能是 AI 会话——两者的真实行为摩擦都要观察，但最终价值与品味判断永远归人类 PO。
- **盲点直问 PO、共情定义 PO 在场（`design-line-po-in-the-room`）**：遇到领域背景、真实痛点或隐性偏好盲区时，直接以平等搭档身份自然询问 PO，绝不闭门瞎猜，也不要搞僵硬做作的「专家访谈剧场」；共情与定义（POV）的核心判断须有 PO 在场对齐，不把品味判断外包给纯 AI 空转。

### 2.2 先隔离发散，再拿具体形态碰撞 PO 品味——绝不搞圆点投票（`diverge-first`）
- **至少两种方法发散**：收敛选方案前至少运用两种方法（含至少一项 `ideo-kernel` 的 `Ideate` 方法），先求数量与跨度、暂缓评判；原始发散草稿留作过程材料，日志只记有实质区分度的候选方案与取舍结果。
- **空白子代理防锚定 + 品味碰撞（刻意偏离 d.school 团队圆点投票）**：当面临多路线架构或交互形态竞争时，在同一上下文里连写三个方案极易互相锚定同质化——应派发相互隔离的**全新子代理（`fresh-subagent`，仅凭 brief 起步，fork 会话不算）**各自独立起草具体方案（如 `independent-solution-sketches`、静态故事板 `interaction-storyboard`），再把具体可见的候选端回主会话与 PO 的隐性品味正面碰撞，由 PO 直接拍板或挑 2–3 个候选进 `Prototype ↔ Test`（单人 PO + 多 AI 团队里搞 AI 投票毫无意义，故废除投票制）。

### 2.3 原型用完即弃绝不进增量，测试证据无论做不做都永久归档（`prototype-not-increment`、`keep-test-evidence`、`ideo-log-ends`）
- **原型与增量的绝对防火墙**：原型必须粗糙、低成本、只围绕单一待验变量构建（`identify-a-variable`、`prototype-to-decide`），**绝不允许把原型代码或半成品直接塞进正式产品 Increment**。一旦假设验证完毕无需再作参考即可直接删除；若当期关联 Sprint 暂留原型作对照参考，也**必须在该 Sprint 收官时彻底清理干净**。
- **测试证据永久留存与归档**：无论最终测试结论是「采纳开发」「推翻重来」还是「彻底放弃该方向」，谁测的（真人、PO、AI 用户或持角色卡的全新只读 `stakeholder`）、测时发生了什么真实行为／误用、对核心问题的回答，都必须如实记入 `IdeoBacklog.md ## 5. Test`（或所服务日志），结论回流给发起日志由 PO 拍板，并在下一次 Sprint Review 时将 `IdeoBacklog.md` 连同关键测试证据归档至 `scrum/documents/ideo/ideo-<suffix>.md`。

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 | 状态 |
| --- | --- | --- |
| 剥离 `ideo-backlog-template.md` 全部 HTML 注释，收归 Wiki | Sprint 36 PO 定案（`2026-12-12T11:04+08:00`） | **PO 已拍板** |
| `## 2. Define` 固化 `2.1 POV`（三要素表 + Bootleg 四段填空）与 `2.2 HMW` 表 | Sprint 36 PO 定案（`2026-12-12T11:15–11:19+08:00`）、d.school `define.md` & `point-of-view.md` | **PO 已拍板** |
| `IdeoBacklog.md` 设 4 道非线性模式 `Gate`，砍掉 `Prototype → Test` 门 | `PBI-126`、Sprint 36 PO 定案（`2026-12-12T11:11+08:00`） | **PO 已拍板** |
| 1–2 方法内联记所服务日志，多方法／多会话开 `scrum/ideo-<suffix>/IdeoBacklog.md` | `Memory: open-ideo-log`、`details/ideo-ending.md` | 现行定案 |
| 空白子代理隔离起草候选 + 与 PO 碰撞具体品味（废除圆点投票） | `Memory: diverge-first`、`fresh-subagent`、`ideo-kernel/SKILL.md` Use Protocol #4 | 现行定案 |
| 原型严禁入 Increment 且收官必清；测试证据无论是否付诸开发均归档 `documents/ideo/` | `Memory: prototype-not-increment`、`keep-test-evidence`、`ideo-log-ends` | 现行定案 |

## 4. 待 PO 深聊拍板焦点

1. **「至少两种方法发散」（`diverge-first`）的硬度**：现行规约写的是「凡选方案前先用至少两种方法发散（含一项 `ideo-kernel` Ideate 方法）」；在实战中你是希望只在**真正进入 IDEO 探索／多路线难分高下**时才要求「至少两种方法」，还是连普通冲刺选方案也卡「至少两种方法」？（避免简单双选一也被迫硬凑两个方法名。）
2. **内联 vs 单开 `IdeoBacklog.md` 的分界线**：「1–2 个方法内联写进产品／冲刺日志，3 个以上或跨会话单开 `IdeoBacklog.md`」这个分界线你用着顺手吗？
