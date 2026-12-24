---
id: RAW-05
title: "IDEO 顶层并列孵化、IdeoBacklog 内联 Proposal、头脑风暴原生发散链与保留未应用原型收口纪律"
captured_at: "2026-12-12T13:17:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
  - "Sprint 45 Scrum Master & Developer (Claude Code)"
  - "Sprint 48 Scrum Master & Developer (Claude Code)"
  - "Sprint 49 Scrum Master & Developer (Claude Code)"
updated_at: "2026-12-24"
status: active-raw
sources:
  - "Sprint 36 PO 结对逐条审定原话 (2026-12-12T11:04–11:19 & 13:00–13:10+08:00)"
  - "plugins/ideo-scrum/template/ideo-backlog-template.md"
  - "plugins/ideo-scrum/skills/ideo-kernel/{SKILL.md,modes/define.md,methods/point-of-view.md,methods/brainstorming.md,methods/brainstorm-selection.md,methods/independent-solution-sketches.md,methods/cross-domain-reference-scan.md}"
  - "plugins/ideo-scrum/skills/memory/SKILL.md & details/{ideo-ending,flow-maps}.md @ 0.8.2"
  - "Sprint 45 (PBI-140) PO 2026-12-22 定调（Sprint 与 IDEO 统一轻快收官）"
  - "Sprint 48 (PBI-144 fb-039, PBI-145 fb-040/042, PBI-143 fb-038) PO 2026-12-24 定调（固化外层头脑风暴与隔离子代理内嵌 Brainstorming→Selection→Sketch 三维选种防撞脸链；ideo-backlog-template.md ## 3. Ideate 末增设不编号 ### Proposal，撤回 PBI-138 强制外置 sketches/ 口径，突出 Prototype 与日志并重且收口时未应用的原型可保留在 ideo-*/ 下不删）"
  - "Sprint 49 (PBI-147 fb-050) PO 2026-12-24 定调（保持 ideo-backlog-template.md 纯骨架零注释不变，明确 IdeoBacklog.md §2.1 Point of View 上方 User | Need | Insight 三列表极简短语提炼骨架、下方 We met ... 四段式承载背景与洞察细节展开的详略分工）"
supersedes_or_tensions:
  - "确立 scrum/ideo-<suffix>/ 与 scrum/sprint-NN-<suffix>/ 在 scrum/ 顶层地位完全并列：原型未落地前在 scrum/ideo-<suffix>/ 长期留存，绝不把原型塞入任何归档夹"
  - "撤回并覆盖 2026-12-22 PBI-138『IdeoBacklog.md 仅留精简摘要、发散池与方案强制外置同夹 sketches/ 子目录』过渡口径（2026-12-24 PBI-145）：ideo-backlog-template.md 在 ## 3. Ideate 下、Gate (Ideate → <Next mode or Close>) 前预置纯骨架不编号三级子标题 ### Proposal（中文日志对应 ### 方案 或 ### 原型方案，零 HTML 注释）；主日志 IdeoBacklog.md 照常内联记录关键脑暴/发散要点、独立定版方案小节与 ## 5. Test 证据（可链向同夹原型，不再要求建 sketches/ 或外置文档索引）"
  - "强化 Ideate 原生发散链路与隔离子代理内嵌头脑风暴方法链（2026-12-24 PBI-144）：外层按需用 brainstorming.md（配故事化先例对齐）碰撞 PO 品味底线；派发隔离子代理时禁喂 Master 预过滤脑暴池或合并先例摘要，仅传纯问题框（POV + HMW + Design Guidelines + 已确认品味底线 + 客观宿主边界），各子代理自主跑完 brainstorming.md（12–15 条零评判点子）→ brainstorm-selection.md（同模型借 Rational choice / Most likely to delight / Long shot 三维选种错开极点，可配 1 路无限制对照）→ independent-solution-sketches.md（附内部风暴清单与选种理由），严禁读/抄现行实现源码（AGENTS.md/CLAUDE.md 仅作外壳背景，d.school Cleaned Transcription 保持 0 B diff）"
  - "校准 IDEO 与 Sprint 统一轻快 Review / Retro 收官闭环（2026-12-22 PBI-140 & 2026-12-24 PBI-143/145）：突出 ideo-<suffix>/ 下原型（如 prototype/，对标 Sprint Increment，严禁混入正式产品增量）与日志同等重要；收口时删除已收口 IdeoBacklog.md、已合入本地 ideo-<suffix> 分支及已应用/废弃临时物，但未应用的原型可保留在 ideo-<suffix>/ 下不删（钩子与 board_check 零误报、零幽灵胶囊），看板仅在在场 Supporter 或按需查看时刷新"
  - "diverge-first 去掉『绝不投票』极端字眼，改为『碰撞具体提案品味，不主动诱导投票』"
  - "将 IDEO 五模式与收口流转图解耦归入本篇"
  - "显式优先级保留：本篇 §1.2 与 §2 早期文字中『4 道模式 Gate（Prototype ↔ Test 连体不设门）』仍由 RAW-08 §1.1（补齐 Gate (Prototype → <Next mode or Close>) 升级为 5 道模式 Gate）显式优先覆盖"
---

# 05 · IDEO 顶层并列孵化、`IdeoBacklog` 内联 `Proposal`、头脑风暴原生发散链与保留未应用原型收口纪律

## 1. PO 核心判断与原话理由

### 1.1 IDEO 与 Sprint 顶层并列：内联轻用 vs 独立 `scrum/ideo-<suffix>/` 长驻孵化
- **按需共享探索工具箱**：遇到「用户（人类或 AI 参与者）究竟要什么、怎样才算好」无现成答案的问题，先拉 `ideo-kernel` 五模式（进模式读 `modes/<mode>.md`，用方法前通读完整 `methods/<file>.md`）；路径清晰低风险时直接跳过仪式。
- **两种承载粒度**：
  - **单次会话 1–2 个方法（或附属于某期 Sprint 内部顺手探路）**：直接内联记入所服务的 `ProductBacklog.md` 或 `SprintBacklog.md`；凡非独立立项、附属于当期 Sprint 的临时原型，在该 Sprint 收官时一律全部删净。
  - **独立多步／跨会话探索（`<track>/scrum/ideo-<suffix>/IdeoBacklog.md`）**（PO `2026-12-12 13:06–13:10+08:00` 定案，`2026-12-24` `PBI-145` 撤回强制外置 `sketches/` 并增设 `### Proposal`）：使用 `ideo-backlog-template.md` 在 `<track>/scrum/`（单根或锁根 `.` 即 `scrum/`）顶层建立 `ideo-<suffix>/`（可绑定独立探索分支，也可共用当前分支或 `main`），**与 `sprint-NN-<suffix>/` 地位完全平等并列**；顶部 `For:` 指明服务对象（`../ProductBacklog.md` 或活跃冲刺日志）。
    - **`## 3. Ideate` 独立不编号 `### Proposal` 小节与主日志自然内联（`PBI-145`，撤回 `PBI-138` 强制外置 `sketches/`）**：`ideo-backlog-template.md` 在 `## 3. Ideate` 下、`Gate (Ideate → <Next mode or Close>)` 前预置纯骨架不编号三级标题 `### Proposal`（对标 Sprint `How`，中文日志对应 `### 方案` 或 `### 原型方案`，零 HTML 注释；`board_check` 对旧日志／早期阶段日志向后兼容不报错）。在 `## 3. Ideate` 正文（`### Proposal` 之上）内联记录精炼的外层脑暴要点、隔离子代理竞争方案对比摘要与 PO 品味碰撞记录（不把各子代理 ~45 条原始脑暴点子整坨贴入主日志），在 `### Proposal` 内收口写入拍板进入 `Prototype`／`Close` 的选定方案（或走 `prototype-to-decide.md` 时的 2–3 个入围待测方案），并照常内联记录 `## 5. Test` 实测证据与 5 道模式 `Gate`（可按相对路径链向同夹 `prototype/`，**不再要求拆出 `sketches/` 外置文件或维护外置草稿索引**）。
    - **`Prototype` 与日志同等重要，未应用原型合法长驻乃至收口保留**：`<track>/scrum/ideo-<suffix>/` 下的原型（如 `prototype/`，对标 Sprint `Increment`，但严禁混入正式产品增量）与 `IdeoBacklog.md` 同等重要；探索进行中整个 `ideo-<suffix>/` 合法长驻，探索收口删除 `IdeoBacklog.md` 与已合入 `ideo-<suffix>` 分支时，**尚未采纳落地或暂缓跟进的未应用原型（`prototype/*`）同样可保留在 `ideo-<suffix>/` 下不删，直至后续冲刺采纳转化或决定淘汰**！

### 1.2 `## 2. Define` 双轨产出定型与 4 道非线性模式 `Gate`
- **`## 2. Define` 固化 `2.1 Point of View` + `2.2 How Might We`**：
  1. `### 2.1 Point of View` 同时提供 d.school 三要素表（`| User | Need | Insight |`）与 *Bootleg* 四段加粗填空段（`**We met** <user>. **We were surprised to notice** <observation>. **We wonder if this means** <insight>. **It would be game-changing to** <direction>.`）——**详略分工（`2026-12-24` `PBI-147` / `fb-050`，保持 `ideo-backlog-template.md` 纯骨架 `0 B` 零注释不变）：上方 `| User | Need | Insight |` 三列表仅用极简浓缩短语提炼问题骨架（绝不把长难句塞满三窄列），具体场景背景、反差现象与意外洞察细节统一放入下方 `**We met** ...` 四段式中稍微详细展开，避免表与段内容臃肿重复**；
  2. `### 2.2 How Might We`（`| # | How Might We |` 表）：承接 POV 拆解发散切入角（`HMW` 脱离冲刺常驻模板后在此正宗归位）。
- **4 道非线性模式 `Gate`（唯独 `Prototype ↔ Test` 连体不设门）**：
  - `1. Empathize`、`2. Define`、`3. Ideate`、`5. Test` 四章末尾均设 `Gate (<Mode> → <Next mode or Close>)`（更新了旧 `gates.md`「IDEO 不设阶段门」的过时规定；同样支持 PO、获权 Master 或 5 分钟限时等待推进）；
  - **`4. Prototype` 与 `5. Test` 之间不设门**：做粗糙一次性原型的唯一目的就是立刻投入 `Test` 验证单一不确定变量（*Design in tandem*），测出真实反应后再在 `Gate (Test → <Next mode or Close>)` 停下拍板。

### 1.3 探索实操三原则、头脑风暴原生发散链与保留未应用原型的收口闭环
1. **共情先捕现象，盲点直问 PO**：先记具体场景、绕路土办法、言行落差与原话（人类与 AI 交互者并重观察），遇盲点直接以搭档口吻问 PO，不猜不演戏。
2. **外层头脑风暴碰撞品味 + 空白子代理内嵌 `Brainstorming → Selection → Sketch` 三维选种发散链（`diverge-first`，PO `2026-12-12` 校准，`2026-12-24` `PBI-144` 固化）**：
   - **① 外层先用 `brainstorming.md` 炸开视野**：收敛前至少用两种方法发散（含一项 `ideo-kernel` Ideate 方法）；外层先按需跑 `brainstorming.md`（配故事化 `cross-domain-reference-scan.md` 先例扫描）碰撞并确认 PO 品味底线与非目标；
   - **② 隔离子代理只收纯问题框并内嵌三方法链**：派发干净上下文只读方案子代理时，**严禁投喂 Master 预过滤脑暴池、合并先例摘要或任何单张先例卡**（如需针对某项单一外部机制做专项实验，须待独立方案全部返回后再另行开展），100% 仅传入纯问题框（`POV` + `HMW` + `Design Guidelines` + 已确认品味底线 + 客观宿主物理边界），由各子代理自主跑完 `brainstorming.md`（12–15 条零评判点子）→ `brainstorm-selection.md` → `independent-solution-sketches.md`（完整可冷读方案卡，附内部 12–15 条风暴清单与选种理由）；
   - **③ 同模型三维选种错开极点防撞脸**：多路同模型并行借 `brainstorm-selection.md` 原典选种视角（`Rational choice`、`Most likely to delight`、`Long shot`）错开极点（可配 1 路无限制高推理对照），再端回主会话碰撞 PO 品味（自然碰撞品味、不主动诱导搞投票），选定或收敛方向写入 `### Proposal`；
   - **④ 禁读／抄现行实现源码**：明令各子代理禁读或照搬仓内既有实现代码（宿主自动注入的 `AGENTS.md`/`CLAUDE.md` 仅作外壳背景，d.school `Cleaned Transcription` 严守 `0 B` diff）。
3. **原型禁入正式代码增量，与 Sprint 统一走轻快 Review + Retro 收官闭环（允许保留未应用 `ideo-*/` 原型）**（PO `2026-12-12` 拍板，`2026-12-22` `PBI-140` & `2026-12-24` `PBI-143/145` 校准）：
   - 原型只为探索学习与方案验证而生，**绝不直接塞进正式产品代码 Increment，也绝不塞进任何历史归档目录**；
   - 当 `<track>/scrum/ideo-<suffix>/` 探索收口（成果落地转化进产品／冲刺，或探索告一段落／判定废弃）时，与 Sprint 采用**同一套轻快 Review + Retro 收官流程**（详见 `RAW-11`）：
     - **Review（做动作，零归档文档，保留未应用原型）**：把确认采纳的结论、验收要点或新 PBI 写回 `<track>/scrum/ProductBacklog.md`（或目标 `SprintBacklog.md`），持久架构／规格或技术路线否决 ADR 归入仓根 `docs/`，**删除已收口 `IdeoBacklog.md`、已合入本地 `ideo-<suffix>` 分支（防 `board_check` 分支扫描复活旧胶囊）及已应用／已废弃临时物；但尚未应用的原型（如 `ideo-<suffix>/prototype/*`）可保留在 `<track>/scrum/ideo-<suffix>/` 下不删**（若全部原型均已应用或废弃则整夹删净；双端承诺钩子与 `board_check` 对仅存未应用原型的 `ideo-<suffix>/` 均零报错、零告警、零残留胶囊）；
     - **Retro（单条入记忆）**：把跨期可复用认知／教训及探索证伪／做废项的负结果单独写入宿主项目记忆（无则写 0 条）；
     - **单次收官提交合入 `main`**（清理已合入分支与 worktree，**默认不打 Git Tag**，仅在 PO 显式指定里程碑／发版时才打 tag；单根或锁根 `.` 的 `ScrumBoard.html` 仅在在场 `Supporter` 或按需查看时刷新，`PBI-143`）。

## 2. IDEO 五模式与收口流转图（解耦自原 `flow-maps.md` 并校准）

```mermaid
flowchart TD
    Q["出现无现成答案的用户／设计问题"] --> SIZE{"规模与深度？"}
    SIZE -- "1-2 个方法 / Sprint 内顺手探路" --> INLINE["直接内联记入所服务的日志<br/>（附属临时原型随该 Sprint 收官删净）"]
    SIZE -- "独立多方法 / 跨会话孵化" --> OPEN["建顶层并列夹 scrum/ideo-<suffix>/IdeoBacklog.md<br/>（主日志内联要点与 ### Proposal，原型与日志同等重要）"]

    OPEN --> M1["1. Empathize（捕现象，盲点直问 PO）"]
    M1 --> G1{"Gate (Empathize → Next/Close)"}
    G1 --> M2["2. Define（2.1 POV 极简三列表+四段展开 & 2.2 HMW 表）"]
    M2 --> G2{"Gate (Define → Next/Close)"}
    G2 --> M3["3. Ideate（外层脑暴碰品味 + 隔离子代理 Brainstorming→Selection→Sketch<br/>三维选种防撞脸 → 收口 ### Proposal，不诱导投票）"]
    M3 --> G3{"Gate (Ideate → Next/Close)"}
    G3 --> PT["4. Prototype ↔ 5. Test（由 RAW-08 §1.1 补齐第 5 道 Prototype Gate）<br/>围绕单变量做粗糙原型（如 prototype/）并实测人/AI 反应记入主日志"]
    PT --> G4{"Gate (Test → Next/Close)"}
    G4 -. "需重框问题或再发散" .-> M2
    G4 -- "探索进行中" --> HOLD["继续保留在 scrum/ideo-<suffix>/ 持续孵化"]
    G4 -- "探索收口 → Close" --> END["IDEO 收口：Review 回写日志/docs/ + 删 IdeoBacklog.md 与已合入分支<br/>（已应用/废弃物清理，未应用原型可留存 ideo-<suffix>/）+ Retro 入记忆 + 默认不打 Tag"]
```

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 |
| --- | --- |
| `scrum/ideo-<suffix>/` 与 Sprint 顶层并列、未落地带原型长期驻外、收口做 Review 动作与 Retro 记忆（无归档文档、默认无 Tag） | Sprint 36 PO 原话（`2026-12-12T13:00–13:10+08:00`）与 Sprint 45 `PBI-140` |
| `## 2. Define` 双轨 `2.1 POV`（表 + 四段填空）与 `2.2 HMW` 表（模式 `Gate` 已由 `RAW-08 §1.1` 升级为 5 道） | Sprint 36 PO 原话（`2026-12-12T11:11–11:19+08:00`）、`RAW-08 §1.1` |
| `diverge-first` 外层头脑风暴碰撞品味 + 隔离子代理纯问题框内嵌 `Brainstorming → Brainstorm selection → Independent Solution Sketches` 三维选种防撞脸链（不诱导投票） | Sprint 36 PO 原话（`2026-12-12T13:00+08:00`）与 Sprint 48 PO 定调（`2026-12-24`、`fb-039`/`PBI-144`） |
| `ideo-backlog-template.md` `## 3. Ideate` 增设不编号 `### Proposal`、撤回 `PBI-138` 强制外置 `sketches/`、收口删 `IdeoBacklog.md` 但允许保留未应用 `ideo-*/` 原型 | Sprint 48 PO 定调（`2026-12-24`、`fb-040` & `fb-042` / `PBI-145`） |
| `IdeoBacklog.md` `§2.1 Point of View`「上方 `User \| Need \| Insight` 三列表极简短语提炼、下方 `We met ...` 四段式展开细节」详略分工（模板保纯骨架 `0 B` 不动） | `ideo-how-table` 审阅期 PO 定调与 Sprint 49 落盘（`2026-12-24`、`fb-050` / `PBI-147`） |
