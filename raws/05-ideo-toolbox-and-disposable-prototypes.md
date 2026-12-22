---
id: RAW-05
title: "IDEO 顶层并列孵化、IdeoBacklog 摘要外置、Define 双轨 POV+HMW 与统一轻快收口纪律"
captured_at: "2026-12-12T13:17:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
  - "Sprint 45 Scrum Master & Developer (Claude Code)"
updated_at: "2026-12-22"
status: active-raw
sources:
  - "Sprint 36 PO 结对逐条审定原话 (2026-12-12T11:04–11:19 & 13:00–13:10+08:00)"
  - "plugins/ideo-scrum/template/ideo-backlog-template.md"
  - "plugins/ideo-scrum/skills/ideo-kernel/{SKILL.md,modes/define.md,methods/point-of-view.md}"
  - "plugins/ideo-scrum/skills/memory/SKILL.md & details/{ideo-ending,flow-maps}.md @ 0.8.2"
  - "Sprint 45 (PBI-138, PBI-140) PO 2026-12-22 定调（IdeoBacklog.md 仅留精简摘要与收敛方向、发散过程材料外置同夹子目录；Sprint 与 IDEO 统一轻快收官）"
supersedes_or_tensions:
  - "确立 scrum/ideo-<suffix>/ 与 scrum/sprint-NN-<suffix>/ 在 scrum/ 顶层地位完全并列：原型未落地前在 scrum/ideo-<suffix>/ 长期留存，绝不把原型塞入任何归档夹"
  - "明确独立 IdeoBacklog.md 精简摘要与外置发散材料规约（2026-12-22 PBI-138）：主日志 IdeoBacklog.md 只留精简摘要、核心共识、选定原型方向、测试结论要点与 5 道模式 Gate；参考扫描卡、头脑风暴原始池、候选方案全文、原型脚本统一外置到同夹子目录（如 sketches/、prototype/），收官时整夹删净，且 L0 模板与内核保持 0 B 零耦合"
  - "统一 IDEO 与 Sprint 的 Review / Retro 收官闭环（2026-12-22 PBI-140）：落地或废弃收口时按同一套轻快流程执行 Review（结论回写产品／冲刺日志、持久规格入 docs/、整夹删净 scrum/ideo-<suffix>/ 不留归档文档）+ Retro（跨期教训与负结果单条写入项目记忆），默认不打 Git Tag，单次收官提交合入 main 并刷新 ScrumBoard.html"
  - "diverge-first 去掉『绝不投票』极端字眼，改为『碰撞具体提案品味，不主动诱导投票』"
  - "将 IDEO 五模式与收口流转图解耦归入本篇"
  - "显式优先级保留：本篇 §1.2 与 §2 早期文字中『4 道模式 Gate（Prototype ↔ Test 连体不设门）』仍由 RAW-08 §1.1（补齐 Gate (Prototype → <Next mode or Close>) 升级为 5 道模式 Gate）显式优先覆盖"
---

# 05 · IDEO 顶层并列孵化、IdeoBacklog 摘要外置、Define 双轨 POV+HMW 与统一轻快收口纪律

## 1. PO 核心判断与原话理由

### 1.1 IDEO 与 Sprint 顶层并列：内联轻用 vs 独立 `scrum/ideo-<suffix>/` 长驻孵化
- **按需共享探索工具箱**：遇到「用户（人类或 AI 参与者）究竟要什么、怎样才算好」无现成答案的问题，先拉 `ideo-kernel` 五模式（进模式读 `modes/<mode>.md`，用方法前通读完整 `methods/<file>.md`）；路径清晰低风险时直接跳过仪式。
- **两种承载粒度**：
  - **单次会话 1–2 个方法（或附属于某期 Sprint 内部顺手探路）**：直接内联记入所服务的 `ProductBacklog.md` 或 `SprintBacklog.md`；凡非独立立项、附属于当期 Sprint 的临时原型，在该 Sprint 收官时一律全部删净。
  - **独立多步／跨会话探索（`scrum/ideo-<suffix>/IdeoBacklog.md`）**（PO `2026-12-12 13:06–13:10+08:00` 定案，`2026-12-22` `PBI-138` 增补摘要外置规约）：使用 `ideo-backlog-template.md` 在 `scrum/` 顶层建立 `scrum/ideo-<suffix>/`（可绑定独立探索分支，也可共用当前分支或 `main`），**与 `scrum/sprint-NN-<suffix>/` 地位完全平等并列**；顶部 `For:` 指明服务对象（`../ProductBacklog.md` 或活跃冲刺日志）。
    - **`IdeoBacklog.md` 只留精简摘要，发散原料统一外置同夹子目录（`PBI-138`，严守 L0 模板零耦合）**：主日志 `IdeoBacklog.md` **只保留各模式精简摘要、核心共识、选定进原型的收敛方向、测试证据关键结论与 5 道模式 `Gate`**，绝不把长篇过程材料塞满主日志；跨域参考扫描卡（`Borrow / Leave behind`）、头脑风暴原始点子池、竞争候选方案全文卡片、故事板长稿与原型脚本／夹具一律外置到同夹文件或子目录（如 `scrum/ideo-<suffix>/sketches/`、`scrum/ideo-<suffix>/prototype/`），从 `IdeoBacklog.md` 按相对文件名简短引述，且主插件 L0 `ideo-backlog-template.md` 与 `ideo-kernel` 保持 `0 B` 不动。
    - **未落地前合法长驻**：**只要该课题的原型尚未正式落地进产品、还在孵化验证或等待排期吸收，整个 `scrum/ideo-<suffix>/`（含主日志摘要与 `sketches/`、`prototype/` 子目录）就可以在 `scrum/` 顶层一直合法放着（哪怕放很久、同时放多个）！**

### 1.2 `## 2. Define` 双轨产出定型与 4 道非线性模式 `Gate`
- **`## 2. Define` 固化 `2.1 Point of View` + `2.2 How Might We`**：
  1. `### 2.1 Point of View` 同时提供 d.school 三要素表（`| User | Need | Insight |`）与 *Bootleg* 四段加粗填空段（`**We met** <user>. **We were surprised to notice** <observation>. **We wonder if this means** <insight>. **It would be game-changing to** <direction>.`）；
  2. `### 2.2 How Might We`（`| # | How Might We |` 表）：承接 POV 拆解发散切入角（`HMW` 脱离冲刺常驻模板后在此正宗归位）。
- **4 道非线性模式 `Gate`（唯独 `Prototype ↔ Test` 连体不设门）**：
  - `1. Empathize`、`2. Define`、`3. Ideate`、`5. Test` 四章末尾均设 `Gate (<Mode> → <Next mode or Close>)`（更新了旧 `gates.md`「IDEO 不设阶段门」的过时规定；同样支持 PO、获权 Master 或 5 分钟限时等待推进）；
  - **`4. Prototype` 与 `5. Test` 之间不设门**：做粗糙一次性原型的唯一目的就是立刻投入 `Test` 验证单一不确定变量（*Design in tandem*），测出真实反应后再在 `Gate (Test → <Next mode or Close>)` 停下拍板。

### 1.3 探索实操三原则与「Review 动作 + Retro 记忆 + 整夹删净」收口闭环
1. **共情先捕现象，盲点直问 PO**：先记具体场景、绕路土办法、言行落差与原话（人类与 AI 交互者并重观察），遇盲点直接以搭档口吻问 PO，不猜不演戏。
2. **空白子代理隔离发散，碰撞品味，不诱导投票（`diverge-first`）**（PO `2026-12-12 13:00+08:00` 校准）：收敛前至少用两种方法发散（含一项 `ideo-kernel` Ideate 方法）；多方案竞争时用全新空白子代理（`fresh-subagent`）隔离起草防止相互锚定，再把具体可见方案端给 PO 碰撞个人品味（**去掉「绝不投票」死禁令，改为自然碰撞品味、不主动诱导搞投票**）。
3. **原型禁入正式代码增量，与 Sprint 统一走「Review 落账删夹 + Retro 单条记忆 + 合入 `main`（默认不打 Tag）」收官闭环**（PO `2026-12-12` 拍板，`2026-12-22` `PBI-138/140` 统一拉齐）：
   - 原型只为学习而生，**绝不直接塞进正式产品代码 Increment，也绝不塞进任何历史归档目录**；
   - 当 `scrum/ideo-<suffix>/` 的探索成果真正落地转化进了产品／冲刺（或经实证判定废弃）时，与 Sprint 采用**完全同一套轻快 Review + Retro 收官流程**（详见 `RAW-11`）：
     - **Review（做动作，零归档文档）**：把确认采纳的结论、验收要点或新 PBI 写回 `ProductBacklog.md`（或目标 `SprintBacklog.md`），持久架构／规格或技术路线否决 ADR 归入仓根 `docs/`，随后把整个 **`scrum/ideo-<suffix>/` 文件夹连同 `sketches/`、`prototype/` 等全部子目录与过程材料彻底删除**；
     - **Retro（单条入记忆）**：把跨期可复用认知／教训及探索证伪／做废项的负结果单独写入宿主项目记忆（无则写 0 条）；
     - **单次收官提交合入 `main`**（若开了独立探索分支／worktree 则同步清理分支与 worktree）并刷新 `ScrumBoard.html`，**默认不打 Git Tag**（与 Sprint 一致，仅在 PO 显式指定里程碑／发版时才打 tag）。

## 2. IDEO 五模式与收口流转图（解耦自原 `flow-maps.md` 并校准）

```mermaid
flowchart TD
    Q["出现无现成答案的用户／设计问题"] --> SIZE{"规模与深度？"}
    SIZE -- "1-2 个方法 / Sprint 内顺手探路" --> INLINE["直接内联记入所服务的日志<br/>（附属临时原型随该 Sprint 收官删净）"]
    SIZE -- "独立多方法 / 跨会话孵化" --> OPEN["建顶层并列夹 scrum/ideo-<suffix>/IdeoBacklog.md<br/>（原型未落地前可在此长期留存）"]

    OPEN --> M1["1. Empathize（捕现象，盲点直问 PO）"]
    M1 --> G1{"Gate (Empathize → Next/Close)"}
    G1 --> M2["2. Define（2.1 POV 表+四段句 & 2.2 HMW 表）"]
    M2 --> G2{"Gate (Define → Next/Close)"}
    G2 --> M3["3. Ideate（空白子代理隔离发散 + 碰撞品味，不诱导投票）"]
    M3 --> G3{"Gate (Ideate → Next/Close)"}
    G3 --> PT["4. Prototype ↔ 5. Test 连体实验（无中间门）<br/>围绕单变量做粗糙原型并实测人/AI 反应"]
    PT --> G4{"Gate (Test → Next/Close)"}
    G4 -. "需重框问题或再发散" .-> M2
    G4 -- "尚未落地、仍待后续吸收" --> HOLD["继续保留在 scrum/ideo-<suffix>/ 外面待命"]
    G4 -- "原型已落地进产品 或 判定废弃 → Close" --> END["IDEO 收口：Review 动作回写产品/冲刺日志（不留归档文档）<br/>+ Retro 将有价值认知落盘进 memory + 不打 Tag + 整夹删净"]
```

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 |
| --- | --- |
| `scrum/ideo-<suffix>/` 与 Sprint 顶层并列、未落地带原型长期驻外、收口做 Review 动作与 Retro 记忆后整夹删净（无归档文档、无 Tag） | Sprint 36 PO 原话（`2026-12-12T13:00–13:10+08:00`） |
| `## 2. Define` 双轨 `2.1 POV`（表 + 四段填空）与 `2.2 HMW` 表，以及砍掉 `Prototype → Test` 门的 4 道模式 `Gate` | Sprint 36 PO 原话（`2026-12-12T11:11–11:19+08:00`） |
| `diverge-first` 空白子代理隔离发散 + 品味碰撞，由「绝不投票」改为「不诱导投票」 | Sprint 36 PO 原话（`2026-12-12T13:00+08:00`） |
| `IdeoBacklog.md` 仅留精简摘要与收敛原型方向、发散原料外置同夹子目录（L0 零改动）及与 Sprint 统一 Review/Retro 收官 | Sprint 45 PO 定调（`2026-12-22`、`PBI-138` & `PBI-140`） |
