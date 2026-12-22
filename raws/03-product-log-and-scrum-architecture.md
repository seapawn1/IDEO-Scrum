---
id: RAW-03
title: "全新极简 scrum/ 目录架构与去废话后的产品日志规约"
captured_at: "2026-12-12T13:12:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
updated_at: "2026-12-22"
status: active-raw
sources:
  - "Sprint 36 PO 结对逐条审定原话 (2026-12-12T11:04 & 12:43–13:10+08:00)"
  - "plugins/ideo-scrum/template/product-backlog-template.md"
  - "plugins/ideo-scrum/skills/memory/SKILL.md & details/{product-log,folders,closing,flow-maps}.md @ 0.8.2"
supersedes_or_tensions:
  - "彻底重构并废除 scrum/documents/（含 feedback/ 子夹）：归档冲刺日志直放 scrum/sprint/，大参考文档一律移归仓根 docs/，IDEO 与 Sprint 在 scrum/ 顶层完全并列"
  - "遵循 PO 奥卡姆剃刀原则，砍掉旧 Memory 中所有仅在复述模板表头／显而易见格式的冗余废话条款，只保留模板本身看不出的高价值规约"
  - "将产品日志流转图解耦归入本篇"
---

# 03 · 全新极简 `scrum/` 目录架构与去废话后的产品日志规约

## 1. PO 核心判断与原话理由

### 1.1 全新极简 `scrum/` 目录架构（彻底废除 `scrum/documents/`）
- **核心定案**（PO `2026-12-12 13:06–13:10+08:00` 最终拍板）：废除旧版嵌套繁琐的 `scrum/documents/`（及各项目内的 `feedback/` 文件夹），把大型长期参考文档彻底请出 `scrum/`、归回仓库根目录的 **`docs/`**，让 `scrum/` 干净利落到极致：

```text
<repo-root>/
├── docs/                             # 项目自身的公开文档与大型长期参考／设计文档（不放进 scrum/）
└── scrum/
    ├── ProductBacklog.md             # 【常驻文件 1】全项目唯一活产品总账与 PBI 状态唯一真源
    ├── ScrumBoard.html               # 【常驻／派生文件 2】无状态只读单页看板（由日志随时重算生成）
    ├── sprint/                       # 【唯一常驻归档子夹】只放已收官 Review 压缩后的冲刺日志（sprint-NN-<suffix>.md）
    ├── sprint-NN-<suffix>/           # 【按需活跃冲刺夹】与同名 Git 分支 1:1 联动（单分支同一时刻仅 1 个），内放 SprintBacklog.md
    └── ideo-<suffix>/                # 【按需并列探索夹】与 Sprint 地位完全并列；原型未落地前可在此长期留存，落地或废弃收口即整夹删净
```

- **四条运行铁律**：
  1. **Sprint 与分支强联动**：一个正在推进的 `scrum/sprint-NN-<suffix>/` 绑定对应同名 Git 分支（单一分支上只有一个当前活跃 Sprint）；收官 Review 后压缩成单篇 `.md` 存入 **`scrum/sprint/sprint-NN-<suffix>.md`**，随即删掉活跃文件夹。
  2. **IDEO 与 Sprint 顶层并列，可长驻、零归档垃圾**：`scrum/ideo-<suffix>/` 可以同时存在多个、也可以在原型尚未落地进产品前长期放在 `scrum/` 下；它收口时只执行 Review 动作（结论写回日志）与 Retro 沉淀（内核认知进项目 memory），**不留归档 `.md` 文件、不塞进任何归档夹，直接整夹删除**。
  3. **大文档归仓根 `docs/`**：精化或研究产出的超长持久参考文档统一放仓库根目录 `docs/` 下（在日志 `Refinement` 列挂链接即可），绝不把 `scrum/` 当杂物间。
  4. **Retro 教训只进记忆**：复盘提炼的跨期可复用教训只存宿主项目记忆（memory），不塞进 `scrum/` 也不污染 `CLAUDE.md` / `AGENTS.md`。

### 1.2 奥卡姆剃刀去废话后的 `ProductBacklog.md` 实战规约
> *按 PO `2026-12-12 12:43+08:00` 原则：凡看一眼主插件 `product-backlog-template.md` 纯格式骨架就已经一目了然的东西（如无顶部元数据行、无阶段门、章节名、7 列与 4 列的表头列名、`2.2` 放 `flowchart TD` 等），不再占篇幅复读；只保留模板表面看不出来的关键业务规矩：*

1. **所有项目从唯一一份产品日志起步（`one-product-log`、`blank-page`）**：
   - 新项目直接按 `product-backlog-template.md` 建 `scrum/ProductBacklog.md`；老项目从现有 `README`、代码、issues 提炼现状，历史留给 Git。
   - **空白页先共情**：若尚写不出清晰的产品陈述（`§1.1`）或首个 `Product Goal`（`§1.2`），严禁填 `TBD`（`no-tbd`）或编空话——先拉 `ideo-kernel` 的 `Empathize` + `Define` 摸清人或 AI 用户的真实痛点再落笔（未知点一律转成 PBI 或开 `scrum/ideo-<suffix>/`）。
2. **事实先自查，合并带推荐项提问（`facts-then-questions`）**：仓库里能查到的事实自己查；需请示的问题合并为一条编号消息，每题附推荐答案。
3. **Product Goal 与全局 DoD 的硬标准（`§§1.2–1.3`）**：
   - `§1.2 Product Goal` 只写**当前唯一一个中期可观察的产品未来价值状态**（完成或凭反面实证显式放弃前不开第二个；变更须在表下注明日期与推翻旧目标的证据，日常条目变更历史全归 Git，不设修订记录表）；
   - `§1.3 Definition of Done` 只写**全产品通用、精确可核验**的 `Outcome Done` 信号与 `Output Done` 标准；单条 PBI 专属或试行标准写进该条目的验收条件（AC）。
4. **`§2.1` 角色卡与 `§2.2` 顶层图边界**：
   - `§2.1 Stakeholders` 每行是一张外部视角角色卡（供只读 `stakeholder` Agent 代入），空表时主动问清补齐；
   - `§2.2 Architecture` 流程图须把**人类与 AI 参与方**都画进去，且**只画业务／交互顶层流向，严禁在产品日志里写模块接口等内部技术详设**（`no-technical-design`）。
5. **PBI 卡片的非显而易见铁律（`## 3`，扁平单层卡片）**：
   - **编号仅计数，绝非优先级（`numbers-not-ranks`）**：`PBI-001`、`PBI-002` 永不重排复用；先后顺序由 PO 排位决定；
   - **状态只存产品日志（`status-lives-here`）**：PBI 的 `Status`（如 `待选`、`在 Sprint NN`、`以后`）只写在 `ProductBacklog.md` 第 3 章，冲刺日志只引编号不抄状态；
   - **`Size` 归 Developer 估算**，产品日志 `Refinement` 列只记来源、待决点与初步 AC，最终精化留到入选冲刺的 `SprintBacklog.md §2.2` 收口（`refine-in-sprint`，已有 AC 冲刺日志不重抄 `acceptance-written-once`）；
   - **每次 Review 保鲜（`fresh-at-review`）**：完工条目随 Review 移出产品日志（历史留 Git 提交与 `sprint-*` tag），未完留在 `## 3`，顺手删净过时文字。

## 2. 产品日志流转图（解耦自原 `flow-maps.md` 并校准）

```mermaid
flowchart TD
    START["新老项目起步：建唯一 scrum/ProductBacklog.md"] --> CHECK{"能写清 Product 与<br/>可观察 Product Goal 吗？"}
    CHECK -- "尚不清晰（禁填 TBD）" --> EMP["拉起 IDEO Empathize + Define<br/>（1-2 方法内联，多步开 scrum/ideo-*/）"]
    EMP --> FILL["填妥 §1.1 Product、§1.2 Product Goal 与 §1.3 双层全局 DoD"]
    CHECK -- "已清晰" --> FILL
    FILL --> CTX["§2.1 维护 Stakeholder 角色卡 + §2.2 顶层流程图（含人/AI，禁写内部技术详设）"]
    CTX --> PBI["## 3 直挂 ### <ID> 分块卡片（编号仅计数 / 状态唯一真源 / Dev 估 Size）"]
    PBI -- "开启冲刺：入选条目进 SprintBacklog §2.2 终精化" --> SP["执行 Sprint（scrum/sprint-NN-*/）"]
    SP -- "Sprint Review 保鲜" --> FRESH["已完移出并留 sprint-* tag、未完留 ## 3、删净过时描述"]
    FRESH --> PBI
```

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 |
| --- | --- |
| 彻底废除 `scrum/documents/`（含 `feedback/`）：`scrum/` 仅留 `ProductBacklog.md` + `ScrumBoard.html` + `sprint/` + 活跃 `sprint-NN-*/` 与 `ideo-*/`；大参考文档移归仓根 `docs/` | Sprint 36 PO 原话（`2026-12-12T13:06–13:10+08:00`） |
| 删掉产品日志顶部 `> Product Owner \| Started` 行，并大胆砍除复读模板表头的低价值条款 | Sprint 36 PO 原话（`2026-12-12T11:04 & 12:43+08:00`） |
| 空白页共情、不留 TBD、禁写技术详设、编号非优先级、状态唯一存产品日志、每次 Review 保鲜 | `Memory` 产品日志核心条款、`details/{product-log,closing}.md`、`PBI-109 (SP-2)` |
