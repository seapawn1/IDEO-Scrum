# Sprint Backlog — Sprint 30 (ideo-sprint-board)

> Started: 2026-12-09 | Closes when the Sprint Goal is met or the Product Owner stops the Sprint | Branch: `worktree-sprint-30-ideo-sprint-board` (tag at close: `sprint-30-ideo-sprint-board`) | Product Owner: SeaPawn | Scrum Master: 当前会话 | Developer: `sprint-30-dev`（`local_2ee4b9df-4969-4c62-9cc3-d941891a2dbc`，共享本 worktree）
> Now: 已收官归档（`2026-12-09 19:01+08:00`，PO 确认收官，关闭 `PBI-107` / `PBI-117`；版本暂保 `0.8.0`，改号与 push 另待 PO 指示；Retro 候选 `R1–R4` 待 PO 指定编号再落记忆）
> Waiting for PO: None（已归档）
> How to write this log: the Memory's *Running a Sprint* section (the memory skill's `SKILL.md`).
> Keep every heading, even the ones filled later; add none. Work remarks go in chapter 4, Increment notes; an optional explanation of the commitment may follow its table (Memory `templates-record-outputs`, `goal-fixed`, `commitment-table`).

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 顺手单线、探索可见：多项目日常用 IDEO-Scrum 跑冲刺时，前段一眼定清方向与隐患、不再有冗余仪式或双轨归属感；IDEO 随时作为共享工具箱顺手介入而不打断主线，瞥一眼看板就能看清探索落在哪里、走到了哪一步。 |
| --- | --- |

> **说明（表外，不进承诺）**：服务 Product Goal「实战可用与机制自洽——且 IDEO 探索与 Scrum 交付同样成熟顺手」。按乐观终点愿景起草（不写具体做法）；写作思路参考了 `sprint-27-wrap-up` 旧 `template/design-backlog-template.md`（§1.2/§1.3）、`conventions/design-log.md`（第 6 条）、`steps/1-2-start-at-the-end.md`（未抄录 Knapp 原文），以及现行 `sprint-kernel/SKILL.md:28`、`ideo-kernel/SKILL.md:31`、`details/product-log.md:10`。

**风险假设／恐惧问题（试跑新 `Why` 结构 · 悲观未来视角，PO 2026-12-09 授权 SM 暂定，终局按「是／否／尚未观察」核对）**

> *假设几个月后将本冲刺改动用到多项目日常里却失败或被弃用，最可能是以下「必须为真的前提」没成立（版权红线属 DoD Output Done，不混入此处）：*

| # | 必须为真的前提 | 来源（一手 / 二手） | 要回答的恐惧问题 |
| --- | --- | --- | --- |
| Q1 | 新的冲刺前段（风险假设问题 + 轻量地图）足够轻、贴近冲刺视角 | **一手**（PO 2026-12-09 嫌冗余、删挑战、不想整行重抄 PBI） | 往后开普通冲刺时，前段的风险假设问题与地图会不会真的帮你和 AI 抓住重点，而不是被填成走过场的套话？ |
| Q2 | Scrum 单线与 IDEO 工具箱划清界线后，实战不再为归属犹豫 | **一手**（PO 2026-12-09 原话：做 IDEO 时常想写冲刺框架，曾纠结并列 vs 耦合） | 日常遇到模糊问题时，你和 AI 能不能直接判断该留在冲刺日志里、顺手借一个 IDEO 方法，还是另开 `IdeoBacklog.md`，不再把冲刺框架塞进 IDEO？ |
| Q3 | 去掉日志里的重复 DoD 节后，底线与阶段记录依然稳定 | **二手**（`ProductBacklog.md §1.3`、`PBI-118` 未修漏表边界、`IDEO_SCRUM_COMMITMENTS=off`） | 日志不再写 DoD 节后，在跨会话续接、关闭 hook 或产品日志格式不规范时，AI 还能不能稳定守住底线、核验重点与阶段决定？ |
| Q4 | 把 `IdeoBacklog.md` 放回看板后，看得清位置又不误导成双轨 | **二手**（`board-log.md` 第 4、16 条与 Sprint 27 旧看板对比；*尚缺 PO 看看板的一手痛点*） | 瞥一眼改版后的看板，读者（你或熟手）能不能分清主线交付与附着的 IDEO 探索、看懂它在哪与进展如何，而不觉得又回到了双轨冲刺？ |
| Q5 | 加入 IDEO 展示后，看板仍轻到便宜模型可无损维护 | **二手**（`board-log.md` 第 1、3、12 条） | 补上 IDEO 展示后，看板是否仍一眼可读，且便宜模型／Supporter 仅照规约就能稳定填对、不增加维护负担？ |

### 1.2 Definition of Done

完整 Definition of Done 见 [产品日志 §1.3](../../ProductBacklog.md#13-definition-of-done)（全产品通用底线，本期不削弱）。

**本期重点核验项**（默认轻测口径；无头回归／触发／体验测试除非 PO 点名不跑）：

- **版权与源文红线**：严守 Sprint 28 红线，不回引 Knapp《Sprint》原文摘录或书中专属商业案例；新增 3 份原创方法标明作者原创与 `MIT` 许可，原 38 篇 d.school Bootleg 2018 文件保持零改动；`ATTRIBUTION.md`（原创部分 + §3 / §3.2）与 `ideo-kernel/SKILL.md` 准确区分 `CC BY-NC-SA 4.0` 与 `MIT`。
- **跨文件口径与无死链**：同步更新模板、`sprint-kernel/SKILL.md`、`ideo-kernel/SKILL.md`、`skills/memory/`、`board/board-log.md`、`README*.md`、`docs/quick-start*.md`、`docs/glossary.md`、`docs/maintaining*.md`（旧说法全仓 grep 到零，历史归档豁免）；`python -X utf8 -I scripts/check_docs.py` 及 `--selftest` 通过。
- **看板校验与离线渲染**：`python -X utf8 -I scripts/board_check/check.py --selftest` 与 `check --project . --render` 通过，另补离线双挂点（Sprint + Product）IDEO 与零 IDEO 渲染及 `<details>` 展开核验（看板继续保持只读、不存状态）。
- **双宿主轻测**：`claude plugin validate --strict plugins/ideo-scrum`（含 4 个顶层 skill YAML `description` ≤ 1024）与 `node --test scripts/check_dsh.mjs`、`npm pack --dry-run --json --ignore-scripts` 通过（确认 3 篇新方法入包且跨技能相对链接有效）；预期不改 `hooks/` 与 `dsh/`（若触及则加派 `plugin-dev:plugin-validator`，`model: haiku`）。
- **账面同步与脱敏**：日志与看板口径一致，IDEO 一次性原型不混入正式增量；日期统一 UTC+8；仓内零凭据、令牌或私有地址残留。

**阶段决定记录**：

- `2026-12-09 16:02+08:00` — **开启 Sprint 30 并授权进入 Why**（决策者：PO SeaPawn；依据：15:59+08:00 原话「我们先来定它的这个。冲刺日志开工作树。」与 16:02+08:00 原话「也行，那把 107 和 117 并一块做也行。这两个并一块做也是可以的。」；授权范围：创建 worktree 并初始化冲刺日志 Why 阶段草案，未含 What 及提交授权）。
- `2026-12-09 16:49+08:00` — **锁定 Sprint Goal、定下方案 B 并授权进入 What**（决策者：PO SeaPawn；锁定目标原文快照：`顺手单线、探索可见：多项目日常用 IDEO-Scrum 跑冲刺时，前段一眼定清方向与隐患、不再有冗余仪式或双轨归属感；IDEO 随时作为共享工具箱顺手介入而不打断主线，瞥一眼看板就能看清探索落在哪里、走到了哪一步。`；依据原话：「差不多差不多，你这个说的差不多，所以说后面你的 refinement 要好好写。」「还是应该用 B 方案，然后并且你要把这三份……三份原创的你要重写一下，就是按照他的那个格式去写一写。」「恐惧问题我没看，反正你觉得差不多就行。然后冲刺目标，我看起来也是感觉问题不大。然后你直接来做 what 吧？」「所以现在你先来做 what？」；授权范围：仅进入 **What** 编写 `§2.1` 与 `§2.2`，不含 How 施工与 git 提交授权。PO 另预告 What 完成后在本 worktree 起独立／fork Developer 会话推进 How）。

## 2. What

### 2.1 Product Backlog Items

*(自狗食试跑新 `2.1` 轻量 Map + 索引表，偏离旧 `select-items` 逐字抄写 5 列约定，说明记入第 4 章；完整用户故事与原始备注见 [产品日志 §3.1](../../ProductBacklog.md#31-当前的-pbi) 第 134、138 行。)*

```mermaid
flowchart TD
    PO(["PO（唯一人类决策者）"])
    AI(["AI 角色会话（SM / Dev / 独立 Stakeholder）"])
    SU(["Supporter / 看板写入方"])

    S1["1. 开冲刺写 Why：目标与风险假设问题，去重复 DoD（PBI-107 · Q1/Q2/Q3）"]
    S2["2. 写 What：画冲刺地图并列选目，轻量 HMW 辅助精化（PBI-107 · Q1/Q2）"]
    S3["3. 按需借用 IDEO 工具箱（方法库 + 平级 scrum/ideo-*/ 与 For）（PBI-107 · Q2）"]
    S4["4. 推进 How 方案、PO go-ahead、Increment 施工与 Test 核验"]
    S5["5. 刷新并瞥一眼只读看板：同页看清主线 Sprint 与 IDEO 挂点进展（PBI-117 · Q4/Q5）"]
    E(["6. 收官：回验目标与风险假设问题，归档 Sprint 与 IDEO 日志，保鲜产品日志"])

    PO --> S1
    AI --> S1
    S1 --> S2
    S2 --> S4
    S3 -. "贯穿各阶段按需取用（无门禁）" .-> S1
    S3 -. "贯穿各阶段按需取用（无门禁）" .-> S2
    S3 -. "贯穿各阶段按需取用（无门禁）" .-> S4
    S1 -. "只读" .-> S5
    S3 -. "只读 For 挂点" .-> S5
    SU -. "生成静态页" .-> S5
    S4 --> E
    S5 -. "态势透明" .-> PO
```

| 编号 | 地图落点 | 原产品日志标题（原文） | 规模 |
| --- | --- | --- | --- |
| PBI-107 | 步骤 1、2、3 | 单线融合：IDEO 并入 Sprint 子集，前段改「挑战·目标·恐惧」 | M |
| PBI-117 | 步骤 5 | 看板改版：设计 IDEO 的位置与展示形态 | M |

### 2.2 Refinement

*(必读核验：已通读 `scrum-artifact-product-backlog.md`、`details/product-log.md`、`details/refinement.md`、`IDEO-modes/define.md`、`methods/how-might-we-questions.md` 及模板 `§2.2` 注释；顺应 PO 2026-12-09 决定，本节不设冗长 POV，仅用轻量 HMW 辅助拆清问题。)*

---

**一、PBI-107：冲刺前段精简 + 3 份原创方法入库 + 保留轻量 HMW**

- **与原产品日志条目的范围演进（PO 2026-12-09 确认，收官刷新产品日志时记明）**：原题写「IDEO 并入 Sprint 子集，前段改『挑战·目标·恐惧』」；PO 审视旧前段与双轨教训后正式收敛为：① **IDEO 不并成 Sprint 独占子项**，保持贯穿始终的无门禁共享工具箱并沿用 `3b` 统一目录；② 旧前段 7 步裁为 4 项（**去「挑战」「问专家」「挑目标点」**，留「目标」「恐惧／风险假设问题」「地图」「HMW」）；③ 移除冲刺日志旧 `§1.2 DoD` 节；④ `refinement` 去 POV 与归类／分票，只留轻量 HMW 辅助。
- **辅助 HMW（轻量，不做归类／分票）**：
  - `HMW-107a`：如何在把 3 份作者原创冲刺前段方法放进 `ideo-kernel/methods/` 的同时，让读者与 AI 一眼分清它们（MIT 原创）与现有 38 篇 d.school 方法（`CC BY-NC-SA 4.0` 原文），且不回引 Knapp 原文？
  - `HMW-107b`：如何在移除冲刺日志 `§1.2 DoD` 节、缩轻 `§2.1` 为地图后，既消除重复抄写，又不丢掉阶段决定、重点核验项、选目边界与 DoD 回查锚点？
- **已定事项（PO 2026-12-09 拍板，Developer 直接执行）**：
  1. **主线与 IDEO 定位**（PO 16:15 / 16:24）：Scrum（`ProductBacklog.md` + `SprintBacklog.md`）为唯一交付主轨；IDEO 维持贯穿始终、按需取用、无 PO 阶段门禁的共享工具箱。
  2. **IDEO 物理目录沿用 `3b`**（PO 16:24）：继续统一平级存放在 `scrum/ideo-<suffix>/IdeoBacklog.md`，头部 `For:` 指回 `../SprintBacklog.md` 或 `../ProductBacklog.md`；`IdeoBacklog.md` 保持纯五模式，不塞目标或风险假设问题。
  3. **旧前段 7 裁 4**（PO 16:27 / 16:44）：删「挑战」（现状／痛点需要时可放 `1.1` 表外 1–2 句可选背景）、「问专家」（归入对话中自然 Empathize 发问）、「挑一个目标点」（由 PBI 选目承担）；留「目标」「恐惧／风险假设问题」（拆成 2 份独立文件）、「冲刺地图（Map）」、「HMW」（无 POV、无归类／分票，辅助 `Refinement`）。
  4. **方法落位与格式——方案 B**（PO 16:49）：
     - 新建 **3 份作者原创（MIT）** 方法文件放入 `plugins/ideo-scrum/skills/ideo-kernel/methods/`（原 38 篇 d.school 文件零改动，目录共 41 篇）；
     - 沿用 `methods/*.md` 统一骨架（`> Source:`、`> License:`、`# <Title>`、`> Modes:`、`> Read rule:`、`> Text status:`、`## Use Before`、正文节、`## Use Notes`、`## Do Not Use When`），但须守住两条真实性约束：① 文件头注明 `Plugin author's original method (2026-12-09)` 与 `License: MIT`，不伪标 d.school，不含 Knapp《Sprint》原文摘录或专属商业案例；② 正文标题用 `## Method`（不用 `## Cleaned Transcription`，该节名专指第三方原文清洗转写）；
     - 同步更新 `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md`（第 8–9 行署名、第 50–58 行按模式分组计数、方法目录表、第 107–108 行 `Use Protocol` 说明 `## Method` 与 `## Cleaned Transcription` 之别）与 `ATTRIBUTION.md`（第 5、44、64 行：明确 `methods/` 中 38 篇来自 2018 Bootleg `CC BY-NC-SA 4.0`，另列 3 篇作者原创 `MIT`）；
     - 第 4 个 **HMW** 单源复用现有 `plugins/ideo-scrum/skills/ideo-kernel/methods/how-might-we-questions.md`，不复制、不改原文。
  5. **Memory 与内核顺手同步**（PO 16:21）：已核查 `plugins/ideo-scrum/skills/memory/`（13 细则 + `SKILL.md`）与项目记忆目录均无这 3 份同名文档（仅 `memory/SKILL.md:37` 产品地图一行与 `details/product-log.md:10` 一句 `Optional goal-stress check`）。同步更新：`sprint-kernel/SKILL.md`（起草必读表：Why 指向新「目标」与「风险假设问题」，What 指向新「冲刺地图」与现有 `how-might-we-questions.md`，去掉 `define.md` 与 POV 强制要求）、`memory/details/refinement.md`（去 POV 与归类／分票，留轻量 HMW 辅助精化）、`memory/SKILL.md`（`select-items` 改轻、`share-goal-and-checks` / `dod-in-product-log` 对齐去 DoD 节）、`memory/details/sprint.md`、`gates.md`、`flow-maps.md`；并让 `ideo-kernel/SKILL.md:31` 与 `memory/details/product-log.md:10` 轻指新建的风险假设问题方法文件（单源收敛）。
  6. **承诺 Hook 不动**：已核 `plugins/ideo-scrum/hooks/commitments.sh:220` 与 `dsh/commitments.js:184` 仅扫单层 `scrum/sprint-*/SprintBacklog.md`，不会勾住 `IdeoBacklog.md`。
- **待 PO 拍板项（`PBI-107`）**：
  - **D1 — 旧 `§1.2 DoD` 移除后，原承载的两项内容落去哪？**
    - **推荐**：① **阶段决定记录**（Why 开启、Sprint Goal 锁定快照、What 放行）留在 **`## 1. Why` 末尾**（紧接 `1.2 Risk & Fear Questions`）；② **本期重点核验项** + 指向 `../ProductBacklog.md#13-definition-of-done` 的单行回查链接（兜底 `IDEO_SCRUM_COMMITMENTS=off` 与 `PBI-118` 未修边界，回应 Q3）并入 **`### 2.2 Refinement` 的测试口径段**（与 `tests-criteria-first` 合一），模板顶部元信息行补一句产品 DoD 路径提示。
  - **D2 — `### 2.1 Map` 选目索引表格式？**
    - **推荐**：必填 Mermaid `flowchart TD` 轻量冲刺主流程地图 + 紧挨着一张极简 **2 列选目索引表**（英文模板 `| # | Map step |`，中文惯例 `| 编号 | 地图落点 |`），不再整行重抄 `User story / Place / Size`。可直接兼容 `scripts/board_check/check.py:273` 首列解析，避免误把图中顺带提及的前置／关联项算入本冲刺。
  - **D3 — `### 2.1 Map` 默认画「目标态」还是「现状态」？**
    - **推荐**：画 **「本冲刺达成后的端到端主流程（目标态）」**（5–15 步，参与者在上、终点在下，只画主路径、不塞分支和具体实现解法），节点括号标出 `PBI-xx` 与关联风险问题 `Qx`；现状痛点按需放 `1.1` 表外 1–2 句可选背景（与旧 `design-log.md` 第 8 条习惯一致）。
- **交 Developer 在 `How` 提案的项**：
  - 3 份原创方法的精确文件名（示意：`end-state-goal.md`、`risk-questions.md`、`sprint-map.md`）、`Modes` 标注与 `Trigger` 句（尽量精炼，控 `ideo-kernel/SKILL.md` 篇幅增长，不动 YAML `description`）；
  - 3 份原创方法正文内容（在 `outline-first` / 写作时覆盖：核心原则、简明步骤、示例须为与商业书籍无关的自编中立小例）；
  - 跨文件触点完整清单（含 `README*.md`、`docs/quick-start*.md`、`docs/glossary.md`、`docs/maintaining*.md`、`scripts/board_check/fixtures/acme/scrum/sprint-*/SprintBacklog.md`）；
  - `PBI-107` 规模评估。
- **验收条件（`PBI-107`）**：
  - `AC-107-1`：`plugins/ideo-scrum/skills/ideo-kernel/methods/` 新增 3 份独立作者原创方法文件（目标、风险假设／恐惧问题、冲刺地图），总数 38 → 41；沿用 `methods/*.md` 统一骨架，正文用 `## Method`（非 `## Cleaned Transcription`），文件头标明作者原创与 `MIT`，无 Knapp《Sprint》原文摘录或专属商业案例；原 38 篇 d.school 文件零改动；`how-might-we-questions.md` 单源复用无复制。
  - `AC-107-2`：`ideo-kernel/SKILL.md`（署名、按模式分组计数、目录表、`Use Protocol`）与 `ATTRIBUTION.md`（原创部分 + §3 / §3.2）准确区分 38 篇 `CC BY-NC-SA 4.0` 与 3 篇 `MIT`；`ideo-kernel/SKILL.md:31` 与 `memory/details/product-log.md:10` 轻指新建的风险假设问题方法文件。
  - `AC-107-3`：`plugins/ideo-scrum/template/sprint-backlog-template.md` 改为 `1.1 Sprint Goal` + `1.2 Risk & Fear Questions`（无 `Challenge`、无旧 `1.2 DoD`）、`2.1 Map`（含 Mermaid 指引 + 按 D2 定案的选目索引表）+ `2.2 Refinement`（按 D1 收纳核验重点与产品 DoD 回查链，Why 末尾留阶段决定记录）；`## 5. Test` 注释提示逐条回标 `1.2` 风险假设问题（yes / no / not yet observed）。
  - `AC-107-4`：`sprint-kernel/SKILL.md` 起草必读表与 `skills/memory/`（`SKILL.md`、`details/refinement.md`、`sprint.md`、`gates.md`、`flow-maps.md`）同步对齐：Why 指向新「目标」与「风险假设问题」，What 指向新「冲刺地图」与现有 `how-might-we-questions.md`（去 POV 与归类／分票，去 `define.md` 强制要求）；不引入「挑战 / 问专家 / 挑目标点」；`IdeoBacklog.md` 保持纯五模式与 `3b` 统一目录。
  - `AC-107-5`：双语文档（`README*.md`、`docs/quick-start*.md`、`docs/glossary.md` 等）同步更新且无过期说法；`hooks/commitments.sh` 与 `dsh/` 零改动；4 个顶层 skill 的 YAML `description` 维持 ≤ 1024（预计零改动）。
- **明确不做**：不修 `PBI-118` 挂账的 Sprint 29 遗留项；不重写原 38 篇 d.school 方法 `Trigger`（归 `PBI-115` ④）；不迁移 `scrum/ideo-*/` 目录；不改 `AGENTS.md` / `CLAUDE.md`（如发现过期条款仅在增量笔记提醒 PO）。

---

**二、PBI-117：看板改版：设计 IDEO 的位置与展示形态**

- **已知背景与底线**（`board-log.md`、`scrum-board-template.html`、`scripts/board_check/check.py`）：
  - 延续只读离线单文件 HTML、**不另存状态**（`board-owns-nothing`）、**便宜模型／Supporter 可无损写入**（★ 字段机械逐字复制）、浅／深色与中／英双语；
  - 适配 **`3b` 物理目录**：扫描 `scrum/ideo-*/IdeoBacklog.md`（工作区优先，其次本地分支最新提交，忽略 `scrum/documents/`；继续**静默忽略**历史 `scrum/design-*/`）；
  - 按头部精确字段 **`For:`** 相对路径识别挂点（正文顺口提到 `For:` 不算，文件夹名不决定宿主），覆盖 3 种情形：① 指向活动 Sprint（`../sprint-NN-<suffix>/SprintBacklog.md`）→ 挂该 Sprint；② 指向产品日志（`../ProductBacklog.md`）→ 挂 Product；③ 缺失、非法或指向已归档／不存在的 Sprint → 显式标为「未挂靠」（`check.py` 给 warning、页面仍展示不静默吞掉）。
- **辅助 HMW（轻量，不做归类／分票）**：
  - `HMW-117a`：如何在看板总览一眼露出正在进行的 IDEO 探索及其宿主归属，同时让读者绝不会把它误认为与 Sprint 平级的第二条交付轨？
  - `HMW-117b`：如何把 IDEO 上板字段压到最小，使便宜模型照规约一次填对，又不丢失「在研什么问题、走到哪一步、原文在哪」？
- **待 PO 拍板项（`PBI-117` · 关键品味）**：
  - **D4 — IDEO 在看板上的位置与视觉层级？**
    - **V1（推荐：总览小号虚线附着胶囊 + 宿主卡内轻列表 + 独立 IDEO 详情卡）**：
      - 左侧 PBI 保持 **3 组**（`sprint` / `next` / `later`），**不恢复** Sprint 27 的第 4 组 `in a design`；
      - **挂 Sprint 的 IDEO**：紧贴右侧对应蓝色 Sprint 节点下方／旁侧，用细虚线与小号虚线胶囊呈现（淡中性／次级色，视觉体量明显弱于主轨 Sprint 节点），并在该 **Sprint 卡片内**（折叠页脚上方）列出附着它的 IDEO 行；
      - **挂 Product 的 IDEO**：紧贴顶部产品圆圈区（`ov-head` 下方）显示同款小号虚线胶囊（标注「探索 · 挂产品」），并在 **产品卡片内**列出；
      - **零活动 IDEO 时**：完全不占位、不展示空提示（避免日常纯开发冲刺产生噪音）。
    - **V2（极简收纳，不进总览图）**：总览图保持纯 Sprint，只在产品卡与对应 Sprint 卡内列出附着 IDEO（不点进卡片看不到）。
    - **V3（How 阶段先做原型撞品味）**：若文字难判断视觉位置，进 `How` 后先派 2–3 个隔离子代理各画 1 份极简一次性静态 HTML 原型（放临时目录、不进 Increment，`isolated-sketches` + `prototype-not-increment`）供你点选后再施工。
  - **D5 — 展示哪些字段？**
    - **推荐（最小 4 展示项）**：总览胶囊仅显示 **短名**（去 `ideo-` 前缀自动推导）+ 截短 **`Now`**；点击打开轻量 **IDEO 详情卡**，显示 ① **探索问题 `Question` ★**（顶部注明「无独立承诺／无门禁」）；② **当前进展 `Now` ★**（完整原文）；③ **宿主链接**（点跳回对应 Sprint 卡或产品卡；未挂靠时显式标注原 `For` 值）；④ **读取来源 `source`** 与 `working copy` 相对链接（`ideo-<suffix>/IdeoBacklog.md`）。刻意**不展示** `Waiting for PO`、五模式正文长段与临时原型清单。
    - *(可选附加)*：是否额外加一组 **`E · D · I · P · T` 五点非空指示**（标记 5 章里哪几章已有正文，由脚本／写入方按空章规则判定，无需主观总结）？默认 **先不加**（最简），如想要请点名。
- **交 Developer 在 `How` 提案的项**：
  - `<script type="application/json" id="board-data">` 中 `ideos` 精确 schema（建议顶层可选／数组 `ideos` 字段，便于去重校验「每份活动 IDEO 恰好出现一次」，渲染层按宿主挂载）、虚线胶囊 CSS 令牌（兼顾浅／深色与窄屏／手机，不与琥珀色 `here` 和蓝色 `sprint` 冲突）、长文本截断与 `wires` SVG 重排计算；
  - `scripts/board_check/check.py` 解析 `Question:` / `For:` / `Now:` 与 `selftest` 扩充设计（覆盖更新原第 536–548 行旧断言）；
  - `PBI-117` 规模评估。
- **验收条件（`PBI-117`）**：
  - `AC-117-1`：`plugins/ideo-scrum/board/board-log.md` 移除「刻意排除 `scrum/ideo-*/`」说明，补全 `3b` 发现规则（工作区优先、其次本地分支最新提交、忽略 `scrum/documents/` 与历史 `scrum/design-*/`）、头部 `For:` 精确匹配与未挂靠处理、JSON schema（标明 ★ 逐字复制字段）及按 D4/D5 定案的展示约定。
  - `AC-117-2`：`plugins/ideo-scrum/board/scrum-board-template.html` 单文件离线实现 D4/D5 方案：IDEO 视觉明显次于 Sprint 主轨，左侧维持 3 组 PBI；中／英双语、浅／深色、宽／窄屏可读；零活动 IDEO 无多余空占位；支持与宿主卡双向跳转、`working copy` 相对链接、`<` → `\u003c` 安全转义，且所有日志文本经 DOM `textContent` 写入（禁 `innerHTML` 拼接）。
  - `AC-117-3`：`scripts/board_check/check.py` 支持发现并校验活动 `IdeoBacklog.md`（每份恰好出现一次、★ 字段逐字一致、`For:` 宿主匹配准确、孤儿 `For:` 报 warning 不崩溃、历史 `scrum/design-*/` 仍静默忽略）；更新第 536–548 行旧 selftest 并补全回归用例（挂 Sprint、挂 Product、孤儿 `For:`、多分支去重、零 IDEO、错漏 ★ 字段拦截、`<` 转义），`--selftest` 全绿。
  - `AC-117-4`：`scripts/board_check/fixtures/acme/` 同步新 `SprintBacklog.md` 模板形态并补充可验 IDEO 夹具场景；全仓 grep 清理 `README.md` / `README.zh-CN.md`（第 149 行看板段）及 `docs/` 中「独立 IDEO 不在看板展示」等过时表述（历史归档与 `ProductBacklog.md` `PBI-117` 历史备注除外）。
  - `AC-117-5`：刷新本仓库 `scrum/ScrumBoard.html` 并通过 `check.py check --project . --render`；另在离线拦截外网条件下，对「双挂点（Sprint + Product）IDEO」与「零 IDEO」两种样本验真 DOM 渲染、`navigator.onLine` 离线状态及 `<details>` 折叠展开可见文本（原始临时产物放仓外或清理，不入库）。

---

**三、已冻结 `Test` 验证方法与过线标准（按 `tests-criteria-first` 于施工前冻结）**

| # | 核验项 | 执行方式 | 过线标准 |
| --- | --- | --- | --- |
| T1 | 插件清单与结构 | `claude plugin validate --strict plugins/ideo-scrum` | exit 0，0 errors；4 个顶层 skill YAML `description` ≤ 1024 |
| T2 | DSH、打包与跨技能路径解析 | `node --test scripts/check_dsh.mjs`；`npm pack --dry-run --json --ignore-scripts`；脚本实测解析 `plugins/ideo-scrum/{skills,template}/` 内全部 `../<kernel>/...` 与 `methods/...` 相对引用 | 全绿；3 篇新 `methods/*.md` 入包且全部跨技能／方法库相对路径磁盘存在、0 悬空 |
| T3 | 看板校验与离线渲染 | `python -X utf8 -I scripts/board_check/check.py selftest`；`check --project . --render`；离线双挂点（Sprint + Product）与零 IDEO 渲染及 `<details>` 展开核验 | `selftest` 全绿；`ok: true, errors: [], fail: false`；双视图正常、0 控制台错误 |
| T4 | 双语文档对称与死链 | `python -X utf8 -I scripts/check_docs.py` 与 `--selftest` | 0 errors，`selftest` 全绿 |
| T5 | 旧说法与版权红线 grep | 拆分词 grep 排查过时表述（独立 IDEO 不上板、`methods/` 仅含 Bootleg、Knapp、`Simon & Schuster` 等，历史归档豁免）+ 核查 3 篇新方法文件头与原 38 篇 `git diff` | 0 意外命中；原 38 篇 d.school 文件 0 改动；3 篇原创标明作者原创 + MIT 且无 Knapp 原文／专属案例 |
| T6 | 脱敏与边界核对 | 扫全部改动行凭据／令牌／私有地址；核对 `hooks/` 与 `dsh/` 未改动（若改动须补 `plugin-dev:plugin-validator` `model: haiku`）；核对日期均 UTC+8 | 0 泄密，0 非授权改动 |
| T7 | 独立审阅 | Master 独立审阅 + 收官 Review 前全新独立「熟手」Stakeholder 子代理盲审 | 0 阻塞项；逐条回标 `Q1–Q5`（是／否／尚未观察） |

- **默认不跑**：无头 LLM 回归、触发测试与陌生人体验测试（除非 PO 点名加跑）。
- **Outcome Done 分列**：Test 阶段与 Output Done 分开记录；依赖跨项目日常观察的信号及 `Q1–Q3` 实测反馈若本期无新证据，据实标为「尚未观察」，不虚报全量 DoD 通过。
- **阶段决定记录（`What`）**：
  - `2026-12-09 16:59+08:00` — **PO 采纳 D1–D5 全部推荐方案、结束 What 并授权进入 How（SM 先审 How）**（决策者：PO SeaPawn；当时 `§1.1` Sprint Goal 原文快照：`顺手单线、探索可见：多项目日常用 IDEO-Scrum 跑冲刺时，前段一眼定清方向与隐患、不再有冗余仪式或双轨归属感；IDEO 随时作为共享工具箱顺手介入而不打断主线，瞥一眼看板就能看清探索落在哪里、走到了哪一步。`；已定项汇总：**D1** 阶段决定留 `## 1. Why` 末尾、本期重点核验项与 `../ProductBacklog.md#13-definition-of-done` 单行回查链并入 `### 2.2` 测试口径段且模板顶部元信息行补路径提示；**D2** `### 2.1 Map` 下紧接极简 2 列选目索引表 `| # | Map step |`／`| 编号 | 地图落点 |`；**D3** `### 2.1 Map` 默认画目标态 5–15 步端到端主流程；**D4** 选 **V1**（左侧维持 3 组 PBI、总览小号虚线附着胶囊 + 宿主卡轻列表 + 独立 IDEO 详情卡、零 IDEO 不占位）；**D5** 最小 4 展示项（胶囊短名 + 截短 `Now`；详情卡 `Question` ★〔明标无独立承诺／无门禁〕+ `Now` ★ + 宿主跳转 + 来源与相对链接，**不加** `E·D·I·P·T` 五点）；依据原话：「可以，那就都按照你的建议来做就行，那就结束 what 你去拉 developer 吧。嗯，how?你先审吧，你审完之后再说。」；授权范围：仅进入 **How**，由 `sprint-30-dev` 起草 `## 3. How` 并由 Scrum Master 先审，**不含**施工 `go-ahead` 与 `git commit / merge / tag / push` 授权）。

## 3. How

**零、规模评估与总体推进策略**

- **规模估算（依 `details/product-log.md:22` 口径：`S` = 1–2 会话，`M` = 3–5 会话，`L` = >5 会话）**：
  - **`PBI-107` → `M`**：新建 3 份作者原创 MIT 方法文档（需走 `outline-first` 与 `full-text-review`）、改版 `sprint-backlog-template.md`，并跨 `ideo-kernel`、`sprint-kernel`、`skills/memory/`（`SKILL.md` + 5 份 `details/*.md`）、`ATTRIBUTION.md` 及中英公开文档共 16+ 处文件统一口径，涉及版权隔离与双语结构对称校验，高于 1–2 会话的 `S`，又无需再拆条目，定为 `M`。
  - **`PBI-117` → `M`**：跨 `board-log.md` 规约、`scrum-board-template.html` 单文件布局与 `layout()` / SVG `wires` 防碰撞排布、`scripts/board_check/check.py` 解析校验器 + 7 组 `selftest` + Node DOM 桩、`fixtures/acme/` 夹具迁移及仓外离线双样本浏览器渲染验真，定为 `M`。
- **单主路线说明**：`PBI-107` 方案 B（3 份原创 MIT 方法入 `ideo-kernel/methods/` + `D1–D3`）与 `PBI-117` `V1 + D5` 均已由 PO 于 `2026-12-09 16:49/16:59+08:00` 拍板锁定，无跨架构路线分歧；本章按单主路线固化精确接口、逐级大纲（一并满足 `outline-first`）与工程局部取舍，拆为 8 个 `≤ 1 会话` 的顺序／可交接工作项。

---

**一、`PBI-107` 实施方案：冲刺前段精简 + 3 份原创 MIT 方法 + 模板与规约同步**

1. **新建 3 份作者原创 MIT 方法文件（落位 `plugins/ideo-scrum/skills/ideo-kernel/methods/`，原 38 篇 d.school 文件零改动，总数 `38 → 41`）**
   - **精确文件名、`Modes` 与精炼 `Trigger` 句**（单句控长，与 `ideo-kernel/SKILL.md` 方法表及各文件 `Use Before` 严格一致）：

     | 精确文件路径 | 标题 | `Modes` | `Trigger` / `Use Before`（英文原文） | 区分度边界 |
     | --- | --- | --- | --- | --- |
     | `methods/end-state-goal.md` | `End-State Goal` | `Define` | `Use when setting a Product Goal or Sprint Goal as an observable future outcome rather than a task list.` | 聚焦产品／冲刺级单一结果承诺；区别于基于共情素材框定用户洞察的 `Point of View` |
     | `methods/risk-questions.md` | `Risk & Fear Questions` | `Empathize, Define` | `Use after drafting a goal to turn unspoken failure assumptions into testable yes/no questions.` | 聚焦目标成立前提与悲观失败假设的可检验问题化；承接 `ideo-kernel/SKILL.md:31` 与 `details/product-log.md:10` |
     | `methods/sprint-map.md` | `Sprint Map` | `Define` | `Use in Sprint What to sketch the target actor-to-outcome flow (5–15 steps) and anchor selected items.` | 聚焦冲刺目标态端到端主流程（`flowchart TD` + 2 列选目索引）；区别于刻画真实情绪与触点历程的 `Journey Map` |

   - **统一文件头与真实性／版权红线**：
     - 顶部两行固定为：
       - `> Source: Plugin author's original method (2026-12-09)`
       - `> License: MIT`
     - 元信息块固定为：
       - `> Modes: <Modes>`
       - `> Read rule: Read this full method document before using the method. Do not invoke it by name alone.`
       - `> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (Use Before, Method, Use Notes, and Do Not Use When) is the plugin's own convention.`
     - 正文节名统一用 `## Method`（**禁用**专指第三方原文清洗转写的 `## Cleaned Transcription`）；**版权红线**：绝不引用、改写或暗借商业设计冲刺书籍原文句式、专有步骤原名与星期日程叫法，亦不使用任何商业书籍中的专属企业案例名，统一采用自编中立软件／日常小工具示例。
   - **3 份新方法的完整逐级大纲（`outline-first`，每级标题附一句内容说明，供 SM 审 `How` 时一并审定）**：
     - **`methods/end-state-goal.md`**：
       - 一级标题 `End-State Goal`（配 `Source/License/Modes/Read rule/Text status` 头部）— 声明作者原创 MIT 方法身份与适用模式 `Define`。
       - 二级标题 `Use Before` — 触发句：在拟定 Product Goal 或 Sprint Goal 时，把目标写成可观察的未来价值状态而非任务清单。
       - 二级标题 `Method` — 方法正文容器（替代 `Cleaned Transcription`）：
         - 三级标题 `Purpose` — 说明单人 + AI 协作中为何用「达成后的可观察使用状态」统领单个冲刺或产品阶段，把条目罗列与技术做法留在承诺表外。
         - 三级标题 `Steps` — 4 步法：① 站到本次工作交付后的使用时刻看谁获益、日常发生了什么可观察变化；② 收敛为一句话结果承诺填入单行 `Commitment` 表；③ 需要补充现状痛点时，仅在表外写 1–2 句背景说明；④ 自检剔除实现细节与功能拼盘。
         - 三级标题 `Neutral Example` — 自编中立小例：「本地书签巡检 CLI（Bookmark Checker）」——对比差写法（罗列加并发参数、改正则、写报告三个任务）与好写法（一句可观察价值结果 + 表外 1 句痛点背景）。
       - 二级标题 `Use Notes` — 提示沿用 PO 既有行文风格（如短名冒号 + 分号短句），并守住 `goal-fixed` 与 `commitment-table`。
       - 二级标题 `Do Not Use When` — 已有锁定目标仅微调实施步骤时勿重开目标起草；半小时微冲刺按 `small-sprint` 一句带过即可。
     - **`methods/risk-questions.md`**：
       - 一级标题 `Risk & Fear Questions`（配同款 MIT 头部，`Modes: Empathize, Define`）— 声明作者原创 MIT 方法身份与双模式归属。
       - 二级标题 `Use Before` — 触发句：目标初稿有了之后，把潜藏的失败假设翻成可核验的是／否问题。
       - 二级标题 `Method` — 方法正文容器：
         - 三级标题 `Purpose` — 说明目标写乐观终点后，需借悲观失败视角提前暴露「假设几个月后白做了，最可能是哪条前提没成立」，防 AI 顺着乐观假设盲目施工。
         - 三级标题 `Steps` — 4 步法：① 假设目标交付后在实际使用中落空，列出 2–5 条必须成立的业务／体验／机制前提（通用代码质量归产品日志 `§1.3` Output Done，不混入）；② 标明每条前提依据是一手观察还是二手推断；③ 改写为中立可检验的 `yes / no / not yet observed` 问题；④ 在冲刺 `## 5. Test`（或所服务日志收尾）逐条回标实测结论。
         - 三级标题 `Neutral Example` — 自编中立小例：承接「本地书签巡检 CLI」，展示 2 行 4 列示例表（`# | Premise that must hold | Source (first-hand / second-hand) | Risk question to answer`，如误报率是否会把用户逼回手查）。
       - 二级标题 `Use Notes` — 冲刺日志放入 `### 1.2 Risk & Fear Questions`（产品日志空白起步或 IDEO 共情／定义也可按需轻用）；跨周期尚无证据的问题在 `Test` 据实标 `not yet observed`，除非 `§2.2` 事前设为必过线否则不硬阻塞当期 Output Done。
       - 二级标题 `Do Not Use When` — 纯机械小修且前提完全确定时可缩为 1 行并注明无需展开；不把常规 lint/测试底线塞进风险问题表。
     - **`methods/sprint-map.md`**：
       - 一级标题 `Sprint Map`（配同款 MIT 头部，`Modes: Define`）— 声明作者原创 MIT 方法身份与适用模式 `Define`。
       - 二级标题 `Use Before` — 触发句：在冲刺 `What`（`§2.1`）画出目标态 5–15 步端到端主流程并锚定选入条目。
       - 二级标题 `Method` — 方法正文容器：
         - 三级标题 `Purpose` — 说明在精化前用一张目标态主流程图替代整行重抄产品日志 PBI，一眼看清本冲刺改动落在用户与系统主干的哪几步、关联哪几条风险问题。
         - 三级标题 `Steps` — 4 步法：① 画本冲刺达成后的目标态端到端主流程（Mermaid `flowchart TD`，参与者置顶、终局置底、5–15 个主步骤，不塞异常分支与内部类函数细节）；② 在受影响节点括号内标出 `(PBI-xx · Qx)`；③ 图下紧跟极简 2 列索引表 `| # | Map step |`（只列本冲刺正式选入的 PBI，不重抄 User story / Place / Size）；④ 核对每行均服务于 `§1.1` Sprint Goal 且已在产品日志登记。
         - 三级标题 `Neutral Example` — 自编中立小例：「本地书签巡检 CLI」的 6 节点 `flowchart TD` 地图 + 2 行 `| # | Map step |` 索引表。
       - 二级标题 `Use Notes` — 首列必须保持产品日志中的精确 PBI 编号（如 `PBI-012`），以便看板与 `check.py` 自动提取选目集合；图中顺带提及的非本期前置项绝不列入 2 列索引表。
       - 二级标题 `Do Not Use When` — 不画代码模块调用图或穷举 if/else 分支图；多方法深度用户旅程研究请改用 `methods/journey-map.md`。

2. **`plugins/ideo-scrum/skills/ideo-kernel/SKILL.md` 改动明细与篇幅预算**
   - **YAML `description`（第 3 行）**：**零改动**（维持 `894` 字符，`≤ 1024`；其余 3 个顶层 skill `scrum-kernel` `943`、`sprint-kernel` `940`、`memory` `353` 亦全部零改动）。
   - **第 8–9 行 `Source` / `License`**：明确区分「五模式摘要与 `methods/` 中 38 篇方法来自 Stanford d.school Bootleg / IDEO Design Guides（`CC BY-NC-SA 4.0`）」与「`methods/` 中 3 篇方法（`end-state-goal.md`、`risk-questions.md`、`sprint-map.md`）及外围连接文本为插件作者原创（`MIT`，详见 `ATTRIBUTION.md`）」。
   - **第 15 行修订日期**：`revised 2026-11-24` → `revised 2026-12-09`。
   - **第 31 行单源轻指**：句末补 `(methods/risk-questions.md)`，消除无归属游离提示。
   - **第 51–57 行按模式分组计数与导语**：`Empathize` `13 → 14`（追加 `; Risk & Fear Questions`），`Define` `13 → 16`（追加 `; End-State Goal; Risk & Fear Questions; Sprint Map`），`Ideate (13)` / `Prototype (10)` / `Test (13)` 不变；第 57 行注明总表共 41 篇（38 篇 Bootleg `CC BY-NC-SA 4.0` + 3 篇作者原创 `MIT`）。
   - **第 60–98 行 `Method Catalog` 表**：原 38 行**一字不改**（守住 `SprintBacklog.md:126` 不抢做 `PBI-115` ④）；在第 82 行（`Define` 组末尾 `Surprise-to-Insights Leap` 后）插入上述 3 行新方法。
   - **第 107–108 行 `Use Protocol` 第 4–5 条**：改写为区分 d.school 方法中的 `Cleaned Transcription`（第三方源文，`CC BY-NC-SA 4.0`）与作者原创方法中的 `Method`（插件自有规程，`MIT`），并说明 `Use Before` / `Use Notes` / `Do Not Use When` 均为项目工作约定。
   - **预计字节增幅**：当前 CRLF 磁盘计数 `14,227 B`（`14,192` 字符；LF 下为 `14,118 B` / `14,083` 字符），预计净增 **`+860 ~ +920 B`**（改后约 `15.0–15.1 KB`，增幅 `< 6.5%`）。

3. **`plugins/ideo-scrum/template/sprint-backlog-template.md` 精确章节大纲（`outline-first`，融合 `D1–D3` 与 `AC-107-3`）**
   - 一级标题 `Sprint Backlog — Sprint <NN> (<short name>)` + 顶部 `>` 元信息块（5 行）— 保留 `Started/Branch/PO/SM/Developer`、`Now`、`Waiting for PO` 与 `templates-record-outputs` 提示；**按 D1 在第 6 行补入产品 DoD 路径提示**：`Full Definition of Done: ../ProductBacklog.md#13-definition-of-done (applies in full; record this Sprint's verification focus in §2.2; Memory dod-in-product-log).`
   - 二级标题 `1. Why`：
     - 三级标题 `1.1 Sprint Goal` — 单行 `Commitment` 表 + HTML 注释（指明 `ideo-kernel` 技能下的 `methods/end-state-goal.md` 与 `sprint-goal`，允许表外 1–2 句可选现状痛点背景，不设 `Challenge` 节）。
     - 三级标题 `1.2 Risk & Fear Questions`（替代旧 `1.2 Definition of Done`）— 4 列空表骨架（`| # | Premise that must hold | Source (first-hand / second-hand) | Risk question to answer |`）+ HTML 注释（指明 `ideo-kernel` 技能下的 `methods/risk-questions.md`；**按 D1 在本章末尾记录开启 Why 授权、Sprint Goal 锁定快照及是否放行 What**）。
   - 二级标题 `2. What`：
     - 三级标题 `2.1 Map`（替代旧 `2.1 Product Backlog Items` 5 列重抄表）— **按 D2/D3** 提供 Mermaid `flowchart TD` 代码块骨架（目标态 5–15 步端到端主流程，节点标 `PBI-xx` / `Qx`）+ 紧跟极简 **2 列选目索引表** `| # | Map step |`（中文日志对应 `| 编号 | 地图落点 |`），HTML 注释指明 `ideo-kernel` 技能下的 `methods/sprint-map.md` 与 `select-items`。
     - 三级标题 `2.2 Refinement` — HTML 注释写明：用轻量 HMW（`ideo-kernel` 技能下的 `methods/how-might-we-questions.md`，无强制 POV 抄录、无归类／分票）拆清问题并分流 PO 拍板／Dev 提案／IDEO 探索，写出不重复的验收条件；**按 D1 在本节测试口径段固定附上 `../ProductBacklog.md#13-definition-of-done` 单行回查链接、本期重点核验项及 Test 前冻结的方法与过线标准**（`dod-in-product-log`、`share-goal-and-checks`、`tests-criteria-first`）；末尾记录精化结束与是否放行 `How`。
   - 二级标题 `3. How` — 保持既有方案计划注释、4 列 `# | Work item | Output | Done when` 表、`Key choices`、`Risks and open points` 与末行 `Go-ahead:`。
   - 二级标题 `4. Increment notes` — 保持既有增量交接注释与 `Increment` 结束放行 `Test` 记录提示。
   - 二级标题 `5. Test` — 在既有 Output Done / Outcome Done / 独立审阅 / 收官决定注释基础上，**补入逐条回标 `§1.2` 风险假设问题为 `yes / no / not yet observed` 并附证据的提示**（`AC-107-3`）。
   - *(顺带微调 `template/ideo-backlog-template.md:3`)*：将 `For:` 占位说明写明精确相对路径格式 `<../ProductBacklog.md or ../sprint-NN-<suffix>/SprintBacklog.md>`，保持五模式五章零改动，帮助便宜模型一次写准看板挂点。

4. **`HMW` 单源复用与跨文件触点逐项改动表（`PBI-107` + 双语文档联动）**
   - `HMW` 直接单源引用 `../ideo-kernel/methods/how-might-we-questions.md`（文件本身零改动、零复制）。
   - 全仓跨文件改动清单（经盘点确认其余 8 份 `memory/details/{closing,departures,folders,goal-fixed,handoff,ideo-ending,names,roles}.md`、`commands/*.md`、`scrum-kernel/SKILL.md`、`docs/maintaining*.md`、`docs/project-agents*.md`、`hooks/`、`dsh/` 均无过期冲突，保持零改动）：

     | 文件 | 改动位置与精确内容 | 校验约束 |
     | --- | --- | --- |
     | `plugins/ideo-scrum/skills/sprint-kernel/SKILL.md` | 第 13/45 行更新修订日期；第 28 行 `Sprint Goal (Why)` 必读补完整跨技能路径 `../ideo-kernel/methods/end-state-goal.md` 与 `../ideo-kernel/methods/risk-questions.md`、产出补 `§1.2` 风险假设问题；第 29 行 `Item refinement (What)` 必读将 `../ideo-kernel/IDEO-modes/define.md` 换为 `../ideo-kernel/methods/sprint-map.md`（保留 `../ideo-kernel/methods/how-might-we-questions.md` 与 `§§2.1–2.2` 注释），产出改为画目标态 `2.1` 地图+2 列选目索引、用轻量 HMW（去强制 POV）精化并在 `2.2` 附产品 DoD 回查链与核验重点；第 39–40 行阶段表同步写全 `../ideo-kernel/methods/...` 并去强制 POV | **严禁触碰**第 69–88 行内联 `Sprint Backlog` SGEP 摘录（`check_dsh.mjs:81-101` 逐字节强校验） |
     | `plugins/ideo-scrum/skills/memory/SKILL.md` | 保持一行一条最简形：`dod-in-product-log`（34 行）写明冲刺日志在 `2.2` 链回产品 `1.3` DoD 并挑核验重点；`sprint-goal`（55 行）补 `1.2` 风险问题；`share-goal-and-checks`（56 行）对齐目标、风险问题与 `2.2` 核验重点；`select-items`（57 行）由「逐字抄入 2.1」改为「2.1 画 5–15 步目标态冲刺地图并列 2 列 `# \| Map step` 选目表」；`refinement`（58 行）去 `seven steps`，写轻量 HMW（无强制 POV／分票）；`record-the-tests`（71 行）补回标 `1.2` 风险问题 | YAML `description`（353 字符）零改动 |
     | `plugins/ideo-scrum/skills/memory/details/refinement.md` | `The seven steps` 精简为 5 步 `The steps`：① 对照 `2.1` 地图逐条取选目（去旧第 1–2 步强制抄 POV）；② 用轻量 HMW（`../ideo-kernel/methods/how-might-we-questions.md`）打开取舍，不搞归类／分票；③ 分流 PO 决定／Dev 提案／IDEO 五模式研究；④ 切分超长项、写不重复的验收条件，并在 `2.2` 附 `../ProductBacklog.md#13-definition-of-done` 回查链、核验重点与 Test 过线标准；⑤ Dev 复述确认无遗留疑问、PO 宣布精化结束并决定是否放行 `How` | 跨技能路径统一写 `../ideo-kernel/...` |
     | `plugins/ideo-scrum/skills/memory/details/sprint.md` | 第 19 行 `What` 去 `POV`，写全 `../ideo-kernel/methods/sprint-map.md` + `../ideo-kernel/methods/how-might-we-questions.md`；第 41 行说明 `2.2` 同时承载产品 `1.3` DoD 回查链与本期核验重点；第 64–67 行补 `5. Test` 回标 `1.2` 风险假设问题（`yes / no / not yet observed`） | 保留文件头 SG2020 署名与其余章节 |
     | `plugins/ideo-scrum/skills/memory/details/gates.md` | 第 13、20–23 行明确 `1. Why` 阶段决定（开启 Why、锁定 Sprint Goal 快照及放行 What）落在 `1. Why` 末尾（`1.2 Risk & Fear Questions` 之后），`2. What` 阶段决定落在 `2.2 Refinement` 末尾 | 不削弱任何门禁要求 |
     | `plugins/ideo-scrum/skills/memory/details/flow-maps.md` | 第 19–20、32–33、57–58 行节点文字同步 `Sprint Goal & risk questions`、`Sprint Map & items refined`、去 `POV /`；**联动 PBI-117** 将第 84 行看板图源节点 `product log and open Sprint logs only` 改为 `product log, open Sprint logs, and open IDEO logs` | 保持 `flowchart TD` 语法有效 |
     | `plugins/ideo-scrum/skills/memory/details/product-log.md` | 第 10 行 `Optional goal-stress check` 句末补轻指 `(../ideo-kernel/methods/risk-questions.md)` | 其余 7 列定义等保持不变 |
     | `ATTRIBUTION.md` | 第 5 行「原创部分」补入 `ideo-kernel/methods/` 下 3 份作者原创方法（MIT）；第 44 行改「只来自 2018 年的 Bootleg」为「共 41 篇：38 篇来自 2018 Bootleg（`CC BY-NC-SA 4.0`），另 3 篇（`end-state-goal.md`、`risk-questions.md`、`sprint-map.md`）为插件作者原创（`MIT`）」；第 64 行 `3.2` 表「本仓库位置」注明「其中 38 篇 Bootleg 方法（同目录另 3 篇作者原创 MIT 方法除外）」 | 与文件头 `Source` / `License` 严格一致 |
     | `docs/quick-start.md` & `docs/quick-start.zh-CN.md` | `§3` 阶段表第 52–53 行：`Why` 改为设定 Sprint Goal 与关键风险假设问题（产品日志完整 DoD 仍生效）；`What` 改为画目标态冲刺地图、选出条目并精化（附产品 DoD 回查与本期核验重点） | 严守 `check_docs.py`：中英标题、表格行数、列表数、代码块与链接数 1:1 对称 |
     | `docs/glossary.md` | 第 3、5 行导语补充 `ideo-kernel/methods/` 下 3 份冲刺前段方法属作者原创 MIT（保持链接数不变）；第 19 行 `the Map`（第 2 列改为 `架构图 / 冲刺地图`、第 5 列补 `select-items`）扩充涵盖产品日志 `2.2` 架构图与冲刺日志 `2.1` 目标态冲刺地图；第 20 行 `board`（**联动 PBI-117**）改为同时按活动路径与 `For` 挂点展示尚未归档的 IDEO 日志；第 42 行 `refinement` 去掉「七步／seven steps」，改为轻量 HMW 拆清取舍、定验收条件与核验重点（保留第 60 行 `Point of View` 词条不动） | 35 个 `GLOSSARY_TERMS` 首列词名零改动，每行 5 列非空 |
     | `README.md` & `README.zh-CN.md` | 第 140 行文件表 `scrum/ScrumBoard.html` 行与第 149 行看板段（**联动 PBI-117**）去掉「独立 IDEO 日志不在看板展示」，改为按活动路径与 `For` 挂点展示尚未归档的 IDEO 探索；第 172 行授权段补充 `ideo-kernel/methods/` 中 3 份作者原创方法属 MIT 发布（第三方方法仍来自所列 3 处来源） | 保持版本号 `**v0.8.0**`、`How it differs` 表与每节链接集合严格对称 |

---

**二、`PBI-117` 实施方案：看板 V1 + D5（`3b` 平级 IDEO 发现、双挂点胶囊与独立详情卡）**

1. **`board-data` JSON 的 `ideos` 精确 Schema 与日志头部解析／去重规则（写入 `board-log.md` 与 `check.py`）**
   - **顶层字段 `ideos`（列表，无活动 IDEO 时写 `[]`）**：每份活动 `scrum/ideo-<suffix>/IdeoBacklog.md` 对应且仅对应一个元素（按 `id` 唯一）：
     ```json
     {
       "id": "ideo-checkout-flow",
       "question": "结账页放弃率高是因为运费不透明还是步骤太多？",
       "for": "../sprint-01-alpha/SprintBacklog.md",
       "target": "sprint-01-alpha",
       "now": "Test：3 位极值用户走读低保真原型，整理反馈矩阵",
       "source": "working copy"
     }
     ```

     | 字段 | 性质 | 取值与生成规则 |
     | --- | --- | --- |
     | `id` | 普通值 | `scrum/` 下文件夹名（匹配 `^ideo-[^/]+$`）；短展示名由页面自动剥去 `^ideo-` 前缀推导，不入 JSON |
     | `question` | **★ 逐字** | 头部 `>` 元信息块中 `Question:` 字段原文（去首尾空白，一字不改；缺失时为 `""` 且 `check.py` 报 warning） |
     | `for` | **★ 逐字** | 头部 `>` 元信息块中 `For:` 字段原文（去首尾空白，保留原值以便未挂靠时在详情卡原样展示；缺失时为 `""`） |
     | `target` | 派生枚举 | 由 `for`（剥除可选外层单反引号后精确匹配）与当前 `sprints` 集合唯一决定：① `../ProductBacklog.md` → `"product"`；② `../<sprint-id>/SprintBacklog.md` 且 `<sprint-id>` 在当前活动 `sprints` 中 → `"<sprint-id>"`；③ 缺失、格式不符或指向已归档／不存在 Sprint → `"unattached"` |
     | `now` | **★ 逐字** | 头部 `>` 元信息块中 `> Now:` 字段原文（与 `SprintBacklog.md` `now` 同一复制规则） |
     | `source` | 普通值 | `"working copy"` 或 `"branch <name> @ <commit7>"`（与 `sprints[*].source` 同一发现规则） |

   - **严格头部解析规则（防正文误命中、防反引号内竖线截断、兼容任意元信息键）**：
     - 仅扫描文件顶部、**首个 `## ` 章节标题之前**（跳过代码围栏）的 `>` 引用行；正文章节（如 `## 1. Empathize`）内顺口出现的 `For:` / `Question:` / `Now:` 一律忽略。
     - 对每条头部 `>` 行去掉前缀 `^>\s*` 后，仅在**行内反引号片段（`` `...` ``）之外**的顶层 `|` 处，且右侧紧接通用元信息键标签（`^[A-Za-z一-鿿][A-Za-z0-9一-鿿 _/-]{0,24}\s*[:：]` 或 `^Opened\s+\S`）时切分字段段（同时兼容独立成行的 `> Question: ...`、`> For: ...`、`> Now: ...` 与新增 `| Branch: ...` 等任意后续键），确保反引号代码内的 `|` 绝不误切、其他元信息键绝不污染 `For:`；同一键出现多次时取首处非空值。
   - **发现与多分支去重规则（适配 `3b` 平级活动路径）**：
     - 按活动路径扫描单层 `scrum/ideo-*/IdeoBacklog.md`（凡尚未归档进 `scrum/documents/` 的均计入，与 `SprintBacklog.md` 口径一致，即使 `Now` 已写待 Review 亦须列出）：**工作区文件优先**（`source = "working copy"`）；工作区不存在时扫描本地 `refs/heads/*` 分支树，多分支并存同一 `ideo-<suffix>` 时取**最新提交时间戳（`%ct`）**所在分支（时间戳完全相同时与 `find_product_log()` 保持同一 `stamp > best[0]` 升序分支首胜规则，`source = "branch <branch> @ <sha7>"`）。
     - **静默忽略**：`scrum/documents/**`（已归档日志与证据）与历史遗留 `scrum/design-*/**`（不报错、不报 warning、不上板）。

2. **`plugins/ideo-scrum/board/scrum-board-template.html` V1 + D5 布局、视觉与安全规格**
   - **视觉令牌（浅／深色自适应，显著弱于主轨 Sprint，不撞色）**：
     - 浅色 `:root` 新增：`--ideo:#5C6675; --ideo-bg:rgba(92,102,117,.06); --ideo-edge:#9AA4B2;`
     - 深色 `@media (prefers-color-scheme:dark)` 新增：`--ideo:#9BA5B4; --ideo-bg:rgba(155,165,180,.08); --ideo-edge:#596372;`
     - 视觉层级对比：Sprint 主轨节点保持 `1.5px solid var(--sprint)` 蓝色实线大卡（`1rem` 粗体标题 + `2px` 蓝色实线 `wires`），`here` 保持 `--now` 琥珀色发光点；IDEO 附着胶囊 `.ideo-pill` 采用 `1px dashed var(--ideo-edge)` 冷灰次级虚线圆角小胶囊（`.22rem .55rem` 内边距、`.7rem` 字号、单行 `text-overflow:ellipsis` 截短 `Now`），三步外一眼区分主轨交付与辅助探索。
   - **总览图双挂点排布与 `layout()` / SVG `wires` 零遮挡协同**：
     - **左侧 PBI 列**：严格维持 `GROUPS = ['sprint', 'next', 'later']` 三组，不增第 4 组。
     - **挂 Product（及未挂靠）的胶囊区 `.prod-ideos`**：仅当存在 `target === 'product'` 或 `target === 'unattached'` 的活动 IDEO 时，在 `.ov-head` 正下方、`.flow` 上方插入 `<div class="prod-ideos">`（沿产品圆圈中轴 `margin-left:1.45rem; padding-left:1.1rem; border-left:1.5px dashed var(--ideo-edge)` 虚线短引线挂载，横排自动换行 `flex-wrap:wrap; gap:.35rem`）。胶囊显示 `IDEO · <短名>` + `挂产品`（若 `unattached` 则标 `未挂靠`，绝不静默吞掉孤儿日志）+ 单行截短 `Now`。
     - **挂 Sprint 的胶囊区 `.sprint-ideos` 与 `layout()` 几何计算**：
       - 保持 `<a class="node sprint">` 为纯粹的 Sprint 节点（`nodeEl[s.id] = a` 不塞入胶囊子元素），使 SVG 贝塞尔连线 `wires` 终点 `y2 = b.top + b.height / 2` 继续精准落在该蓝色 Sprint 卡片左侧几何中心，且 `render_counts` 对 `.node.sprint` 的计数维持 `len(sprints)` 不变。
       - 当某 Sprint 存在 `target === s.id` 的附着 IDEO 时，在 `nodesCol` 内紧随其后创建一个绝对定位兄弟容器 `<div class="sprint-ideos">`（`position:absolute; left:.65rem; right:0; padding-left:.55rem; border-left:1.5px dashed var(--ideo-edge); display:flex; flex-direction:column; gap:.28rem`）：向右缩进 `.65rem` 避开左侧 `wires` 入线口，杜绝连线穿字。
       - 在 `layout()` 中定位完 `n = nodeEl[id]`（`prevBottom = top + n.offsetHeight`）后，若 `sprintIdeosEl[id]` 存在，则令其 `style.top = (prevBottom + attachGap) + 'px'`（`attachGap = 0.3 * fontSize`，小于 Sprint 间距 `gap = 0.7 * fontSize`，视觉上紧贴所属 Sprint），并推进 `prevBottom += attachGap + sprintIdeosEl[id].offsetHeight`；随后更新 `nodesCol.style.minHeight`。如此在宽屏（`≥1101px`）、窄屏单列（`641–1100px`）与手机切换视图（`≤640px`）下，下方 Sprint 节点均自动顺延，**零重叠、零串位**。
       - 点击左侧 PBI 触发 `light(it.id)` 高亮时，未关联 Sprint 对应的 `.sprint-ideos` 同步切换 `.off` 半透明态；当前打开 `#<ideo.id>` 时对应 `.ideo-pill` 切换 `.cur` 描边环。
     - **零活动 IDEO 零占位**：当对应挂点无活动 IDEO 时，**不创建** `.prod-ideos`、`.sprint-ideos` 及卡片内 `.ideo-att` DOM 节点（0 空占位、0 空提示，纯开发冲刺看板像素级同现行模板）。
   - **宿主卡内轻列表与独立轻量 IDEO 详情卡（严格执行 `D5` 最小 4 展示项）**：
     - **宿主卡轻列表 `.ideo-att`**：在 `sprintCard(s)`（收集 `target === s.id`）与 `productCard()`（收集 `target === 'product'` 及 `unattached`）的 `foot(...)` 正上方，按需渲染次级虚线分隔块 `.ideo-att`，每行 `<a class="ideo-row" href="#<ideo.id>">` 展示虚线短名徽标 + `question`（单行省略），支持从宿主卡一键跳入 IDEO 详情卡。
     - **独立轻量 IDEO 详情卡 `ideoCard(ideo)`**（注册入 `cardEls[ideo.id]`，`defaultId` 仍保持首个 Sprint 或 `product`）：
       - 顶栏 `bar(S.ideo + ' · ' + ideoShortName(ideo), 'var(--ideo)')`（手机端含 `← 总览` 返回钮）。
       - **① `Question` ★**：分节头标明无独立承诺／无门禁副注（`S.ideoNoGate`），正文用次级虚线左边框容器 `.ideo-q`（不用实线粗体 `.commit` 样式，视觉强化非承诺属性）完整渲染 `ideo.question`。
       - **② `Now` ★**：独立轻量层直接完整展示 `ideo.now`（详情卡本身仅 4 项，无需二次折叠隐藏）。
       - **③ 宿主双向跳转 `For`**（前端加载时仿 `it._g` 归一化 `ideo._t = (ideo.target === 'product' || sprintById[ideo.target]) ? ideo.target : 'unattached'`，确保外部便宜模型填错关闭 Sprint ID 时也不吞掉孤儿日志）：`ideo._t === 'product'` 渲染 `<a class="host-link" href="#product">` 跳回产品卡；`ideo._t` 命中活动 Sprint 渲染 `<a class="host-link" href="#<encodeURIComponent(s.id)>">` 跳回对应 Sprint 卡（并附 `mono` 原路径）；`ideo._t === 'unattached'` 显式渲染 `S.ideoRawFor(ideo.for)` 暴露原 `For` 值并提供 `#product` 回跳。
       - **④ 来源与工作区相对链接（支持中文／Unicode 目录名）**：校验 `ideo.id` 以 `ideo-` 开头且不含 `/`、`\`、`..` 及 ASCII 控制字符（`[\x00-\x1f\x7f]`）后，以 `encodeURIComponent(ideo.id) + '/IdeoBacklog.md'` 传入 `sourceLine(...)`（同时在 `sourceLine` 的 `else if` 补 `!/^working copy/i.test(src)` 守卫，防 `working copy` 误落入 `S.notHere`）；`route()` 经 `decodeURIComponent(location.hash.replace(/^#/, ''))` 解析中文锚点。
     - **刻意不展示**：`Waiting for PO`、五模式各章正文、临时原型列表、`E·D·I·P·T` 五点指示器。
   - **中／英双语 `STR` 新增键对照**：

     | 键 | `STR.zh` | `STR.en` |
     | --- | --- | --- |
     | `ideo` | `'IDEO 探索'` | `'IDEO'` |
     | `ideoForProd` | `'挂产品'` | `'Product'` |
     | `ideoUnattached` | `'未挂靠'` | `'Unattached'` |
     | `ideoList` | `'附着 IDEO 探索（无门禁）'` | `'Attached IDEO discovery (no gates)'` |
     | `ideoQ` | `'① 探索问题 · Question'` | `'① Question'` |
     | `ideoNoGate` | `'共享工具箱 · 无独立承诺／无阶段门禁'` | `'Shared toolbox · no separate commitment or stage gates'` |
     | `ideoNow` | `'② 当前进展 · Now'` | `'② Current progress · Now'` |
     | `ideoHost` | `'③ 服务的日志 · For'` | `'③ Log served · For'` |
     | `ideoRawFor` | `function (v) { return '未挂靠（原 For: ' + (v || '未填') + '）'; }` | `function (v) { return 'Unattached (raw For: ' + (v || 'missing') + ')'; }` |

   - **DOM 与转义安全底线**：全量继续经 `h(tag, cls, text)`（`e.textContent`）与 `document.createTextNode` 写入，全文件 **0 处 `innerHTML` / `outerHTML` / `insertAdjacentHTML`**；内部锚点统一 `'#' + encodeURIComponent(id)`；JSON 数据块 `<` 全量转义为 `\u003c`。

3. **`scripts/board_check/check.py` 与 `fixtures/acme/` 升级设计**
   - **`check.py` 核心改动点**：
     1. `LOG_FILES = {"sprint": "SprintBacklog.md", "ideo": "IdeoBacklog.md"}`：自动启用 `^scrum/(ideo-[^/]+)/IdeoBacklog\.md$` 发现，继续排除 `scrum/documents/**` 并**静默忽略**历史 `scrum/design-*/**`；`discover()` 分支比对补充 `(stamp, branch)` 确定性决胜。
     2. `table_after()` 增加 Markdown 代码围栏跳过保护，确保新模板 `### 2.1 Map` 下的 `flowchart TD` 代码块绝不干扰紧随其后的 2 列选目索引表读取。
     3. 新增 `ideo_header(text)` 与 `resolve_ideo_target(ident, for_raw, open_sprint_ids)`：严格只读首个 `## ` 之前的头部 `>` 引用块提取 `question`、`for`、`now`；按 3 态规则计算期望 `target` 并在 `unattached` 或 `question` 缺失时生成清晰 warning（不阻断 `ok: true`）。
     4. `read_project()` 与 `check_data()`：校验 `ideos` 类型（缺省仅在项目无活动 IDEO 时视为 `[]`）、拦截重复 `id`（保障每份活动 IDEO 恰好出现一次）、校验 `set(idata) == set(P["ideos"])`、逐字比对 `question` ★ / `for` ★ / `now` ★ 及 `target` / `source`，并将孤儿 `For:` warning 汇总入 `warnings`。
     5. `reference_data()` 输出按 `id` 排序的顶层 `"ideos"` 数组；`render_counts()` 新增 `"ideo_pills"` 计数，并将 `main()` 中 `--render` 期望卡片数由 `1 + len(D["sprints"])` 更新为 `1 + len(D["sprints"]) + len(D.get("ideos") or [])`，同步断言 `counts["ideo_pills"] == len(D.get("ideos") or [])`。
   - **`scripts/board_check/fixtures/acme/` 更新**：
     - 将 `sprint-01-alpha/SprintBacklog.md` 与 `sprint-02-beta/SprintBacklog.md` 升级为新冲刺模板形态（`1.1 Sprint Goal` + `1.2 Risk & Fear Questions`；`2.1 Map` 含 `flowchart TD` + 2 列 `| 编号 | 地图落点 |` / `| # | Map step |`；`2.2 Refinement` 含产品 DoD 回查链）；
     - 新增 `fixtures/acme/scrum/ideo-checkout-flow/IdeoBacklog.md`（头部 `Question:`、`For: ../sprint-01-alpha/SprintBacklog.md`、`Now:` + 五模式章节），使默认 `acme` 覆盖活动 IDEO 链路，`fixtures/blank/` 继续覆盖零 IDEO 基线。
   - **`selftest()` 断言更新与新增回归矩阵**：
     - 更新原第 536–548 行旧用例：断言历史 `scrum/design-old/DesignBacklog.md` 仍被静默忽略（0 error、0 warning），`scrum/ideo-notes/IdeoBacklog.md`（补齐 `Question:` 头）被正常发现并校验通过，且 `scrum/documents/ideo/ideo-archived.md` 与 `scrum/documents/ideo-99-old/IdeoBacklog.md` 均不被发现。
     - 新增 8 组自测用例：① 挂活动 Sprint（`target == "sprint-01-alpha"`，0 warning）；② 挂 Product（`For: ../ProductBacklog.md | Branch: ideo-x` 含后续键 → `target == "product"`，0 warning）；③ 孤儿／缺失／仅正文提及／反引号包裹干扰 `For:`（指向已归档 `sprint-99-closed`、缺 `For:`、仅在 `## 1. Empathize` 正文写 `For:`，以及 ``Question: 比较 `a | For: fake` 写法 | For: ../ProductBacklog.md``）；④ 多分支 IDEO 最新提交去重与工作区优先覆盖；⑤ 零 IDEO 项目（`blank` 与无 IDEO 夹具 DOM 零 `.ideo-pill` / `.prod-ideos` / `.sprint-ideos`）；⑥ ★ 字段篡改与重复／遗漏拦截（漏列活动 IDEO、重复 `ideo.id`、改 `question`/`for`/`now` 一字、错填 `target`/`source` 均 `want_ok=False`）；⑦ 中文目录名（`ideo-看板调研`，校验 `encodeURIComponent` 相对链接与锚点路由）；⑧ `<` → `\u003c` 转义与 Node DOM 沙箱断言（双挂点胶囊、宿主卡 `.ideo-row`、详情卡 4 展示项与非承诺提示、含 `<script>` 文本经 `textContent` 安全渲染）。

4. **离线双挂点与零 IDEO 浏览器渲染验真步骤（依记忆 `html-board-verify-offline-and-details`）**
   - 刷新本仓库 `scrum/ScrumBoard.html`（`.gitignore` 已忽略，不入提交），跑 `python -X utf8 -I scripts/board_check/check.py check --project . --render` 验证实仓零 IDEO 态全绿。
   - 在**仓库外临时目录**（如 `$TEMP/ideo-scrum-s30-board-verify/`，验毕清理，绝不入库）生成两份通过 `check.py` 的单文件看板样本：**样本 A（双挂点：1 个挂 Sprint + 1 个挂 Product + 1 个未挂靠 `For:`）**与**样本 B（零 IDEO）**。
   - 启动无头浏览器开启离线模拟并拦截／中止一切外部请求（`http://` / `https://`），逐项实测取证：① `navigator.onLine === false`，外部请求数 = `0`，控制台／页面错误 = `0`；② 样本 A 总览左侧 3 组 PBI、顶部 `.prod-ideos` 与右侧 `.sprint-ideos` 胶囊几何框与上下 Sprint 节点零重叠（`pillRect.bottom < nextSprintRect.top`），点击胶囊打开对应 IDEO 详情卡可见 `Question` ★（带无承诺／无门禁标识）、`Now` ★、宿主互跳与相对链接；③ Sprint 卡页脚 `<details>` 默认 `open === false` 且折叠段不可见，点击 `<summary>` 后 `open === true` 且展开段落渲染高度 `> 0`、可见文本与日志 `Now` 原文一致；④ 样本 B 中 `.prod-ideos`、`.sprint-ideos`、`.ideo-pill`、`.ideo-att` 节点数全为 `0`。

---

**三、工作项拆分表（每项 ≤ 1 会话，待 PO `go-ahead` 后按序施工）**

| # | Work item | Output | Done when |
| --- | --- | --- | --- |
| W1 | 107-1 编写 3 份作者原创 MIT 方法并更新 `ideo-kernel/SKILL.md` 与 `ATTRIBUTION.md` | `plugins/ideo-scrum/skills/ideo-kernel/methods/{end-state-goal,risk-questions,sprint-map}.md`、`ideo-kernel/SKILL.md`、`ATTRIBUTION.md` | ✓ 2026-12-09 3 份新文件含标准 MIT 头、`## Method` 正文与自编中立示例，0 Knapp 原文／商业案例；原 38 篇 d.school 文件 `git diff` 为空；`ideo-kernel/SKILL.md`（计数 14/16/13/10/13、总表 41 篇、第 31 行轻指、`Use Protocol`）与 `ATTRIBUTION.md`（第 5、44、64 行）准确区分 38 篇 `CC BY-NC-SA 4.0` 与 3 篇 `MIT`；YAML `description` 维持 894 字符零改动 |
| W2 | 107-2 改版冲刺日志模板 `sprint-backlog-template.md`（并微调 `ideo-backlog-template.md` `For:` 路径示例） | `plugins/ideo-scrum/template/sprint-backlog-template.md`、`ideo-backlog-template.md` | ✓ 2026-12-09 冲刺模板含顶部产品 DoD 路径提示、`1.1 Sprint Goal`、`1.2 Risk & Fear Questions`（末尾留 Why 阶段决定，无 `Challenge` 与旧 `1.2 DoD`）、`2.1 Map`（目标态 5–15 步 `flowchart TD` + 2 列 `\| # \| Map step \|`）、`2.2 Refinement`（轻量 HMW + `../ProductBacklog.md#13-definition-of-done` 回查链 + 核验重点 + 测试过线标准）、`5. Test` 风险问题回标提示 |
| W3 | 107-3 同步 `sprint-kernel/SKILL.md` 与 `skills/memory/` 规约及流程图 | `sprint-kernel/SKILL.md`、`memory/SKILL.md`、`memory/details/{refinement,sprint,gates,flow-maps,product-log}.md` | ✓ 2026-12-09 `sprint-kernel` 起草必读表与阶段表指向 3 份新方法及 `how-might-we-questions.md`（去 `define.md` 与强制 POV，末尾 SGEP 摘录零改动）；`memory` 精化改为 5 步轻量 HMW、`select-items` 改为地图+2 列索引、DoD 回查与风险问题回标及 `flow-maps.md`（含看板图覆盖 open IDEO logs）全部对齐；`hooks/` 与 `dsh/` 零改动 |
| W4 | 117-1 改版看板规约 `board/board-log.md` | `plugins/ideo-scrum/board/board-log.md` | ✓ 2026-12-09 移除「刻意排除 `scrum/ideo-*/`」旧文，写清 `3b` 单层发现与工作区优先／多分支最新提交去重、历史 `design-*/` 与 `documents/` 忽略、头部 `>` 块 `Question:`/`For:`/`Now:` 解析与 3 态 `target`、顶层 `ideos` JSON schema（标明 ★ 字段）及 V1+D5 展示约定 |
| W5 | 117-2 改版单文件看板模板 `board/scrum-board-template.html`（V1 + D5） | `plugins/ideo-scrum/board/scrum-board-template.html` | ✓ 2026-12-09 左侧保持 3 组 PBI；实现浅／深色 `--ideo*` 令牌、`.prod-ideos` 与 `.sprint-ideos` 虚线胶囊及 `layout()` 防遮挡坐标顺延、宿主卡 `.ideo-att` 轻列表与独立轻量 IDEO 详情卡（4 展示项、无承诺／无门禁标识、双向跳转、`working copy` 相对链接、中英 `STR`）；零活动 IDEO 零 DOM 空占位；0 `innerHTML` |
| W6 | 117-3 升级 `scripts/board_check/check.py`、迁移 `fixtures/acme/` 并扩充 `selftest` | `scripts/board_check/check.py`、`scripts/board_check/fixtures/acme/**` | ✓ 2026-12-09 `check.py` 支持 `IdeoBacklog.md` 发现、反引号安全头部解析、唯一性与 ★ 逐字核对、孤儿 `For:` warning、`table_after` 代码围栏防护、`reference_data` 与 `render_counts`（含 `ideo_pills` 与 `cards`）；`acme` 同步新冲刺模板并含活动 IDEO 夹具；更新原第 536–548 行断言并补齐 8 组回归（含中文目录 `ideo-看板调研`）与 Node DOM 断言，`check.py selftest` 全绿 |
| W7 | 107/117-4 同步中英双语公开文档（`README*.md`、`docs/quick-start*.md`、`docs/glossary.md`） | `README.md`、`README.zh-CN.md`、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`、`docs/glossary.md` | ✓ 2026-12-09 清理「独立 IDEO 不上板」「七步精化」「Why 设核验重点」与 `glossary.md` 导语仅三处方法来源等旧表述并补齐 3 份原创 MIT 方法授权说明；保留 35 个 `GLOSSARY_TERMS` 与中英各节形状严格对称，`python -X utf8 -I scripts/check_docs.py` 与 `--selftest` 全绿 |
| W8 | 107/117-5 刷新实仓看板、执行离线双样本渲染验真与全量轻测脱敏核对 | `scrum/ScrumBoard.html`（gitignored）、日志第 4/5 章证据汇总 | ✓ 2026-12-09 `claude plugin validate --strict plugins/ideo-scrum`、`node --test scripts/check_dsh.mjs`、`npm pack --dry-run --json --ignore-scripts`、跨技能相对路径解析核验、`check.py check --project . --render` 全绿；仓外离线核实双挂点与零 IDEO 样本（`navigator.onLine === false`、`<details>` 展开可见性、0 错误）；拆分词 grep 旧说法与版权红线 0 意外命中；脱敏与未授权文件 0 触碰 |

**Key choices**

- **顶层扁平 `ideos` 数组 + 保留 `for` ★ 原文与确定性 3 态 `target`（配前端 `ideo._t` 兜底）**：相比把 IDEO 嵌套进 `product` 与各 `sprints[*]` 内部，顶层 `"ideos": [...]` 让 `check.py` 能直接一行断言「每份活动路径 `scrum/ideo-*/IdeoBacklog.md` 恰好出现一次、零重零漏」，同时天然容纳 `target: "unattached"` 的孤儿日志而不必丢弃；保留 `for` ★ 逐字原文让便宜模型无需改写路径即可在未挂靠卡上原样展示问题值，前端 `ideo._t` 归一化确保即便便宜模型误填关闭 Sprint ID 也不会静默吞掉胶囊与详情卡。
- **`.node.sprint` 与 `.sprint-ideos` 兄弟分离 + `layout()` 累加 `prevBottom`**：不把 IDEO 胶囊塞进 `.node.sprint` 内部，既避免拉高蓝色主卡导致左侧 PBI 贝塞尔连线偏离卡片中心，又保持 `.node.sprint` 选择器语义纯净；向右缩进 `.65rem` 的虚线短引线避开左侧入线口，`prevBottom` 计入胶囊高度则从几何上根除多冲刺上下碰撞。
- **头部解析限定首个 `## ` 之前并在反引号外按通用元信息键边界切分**：兼容 `ideo-backlog-template.md` 单行管道分隔（含 `| Branch: ...` 等任意后续键）与多行独立写法（`> For: ...`），同时防止正文章节提到的 `For:` 被误判为挂点，也避免 `Question` 行内代码含 `|` 时被误切。
- **`table_after()` 补齐代码围栏跳过**：新模板 `### 2.1 Map` 在 2 列选目表上方放置 Mermaid 代码块；为 `table_after()` 补上与 `work_item_table()` 一致的围栏跳过后，即使 Mermaid 节点文字内出现特殊字符也绝不会打断选目表提取。
- **`outline-first` 内嵌送审 + `full-text-review` 随 Increment 交 SM 审阅**：3 份原创 MIT 方法与 `sprint-backlog-template.md` 的完整逐级大纲已随 `How` 通过审阅与 PO `go-ahead`；3 份新建持久方法文档的逐字全文随 Increment 一并交付由 **Scrum Master** 审阅，施工中途无需停下打断 PO。

**Risks and open points**

- **`hooks/commitments.sh` 与 `dsh/` 零改动核查结论（无阻塞）**：已逐行核实 `hooks/commitments.sh:205-270`、`dsh/index.js`、`dsh/commitments.js`、`package.json` 与 `scripts/check_dsh.mjs`——承诺注入只读 `ProductBacklog.md`（1.1/1.2/1.3）与 `SprintBacklog.md`（`1.1 Sprint Goal` 单行表），不依赖冲刺日志旧 `1.2 DoD` 节，也不扫描 `scrum/ideo-*/`；`package.json` 按 `plugins/ideo-scrum/skills/` 目录打包自动覆盖 3 份新方法；`check_dsh.mjs:81-101` 仅锁定 `sprint-kernel/SKILL.md` 末尾 SGEP 摘录（W3 严禁触碰该段）。确证 **`hooks/` 与 `dsh/` 无需改动**。
- **`ideo-kernel/SKILL.md` 篇幅与 `PBI-112` 边界**：`ideo-kernel/SKILL.md` 现为 CRLF 磁盘计数 `14,227 B`（`14,192` 字符；LF 下 `14,118 B` / `14,083` 字符），v0.8.0 四份 `SKILL.md` 均在 `13.1–14.2 KB`（DSH 8192 字符剪枝问题已由 `PBI-112` 专项跟踪）；W1 通过单行精炼 `Trigger` 与最小 `Modes` 分配将净增控制在 `< 0.95 KB`，且 YAML `description` 维持 `894` 字符不变。
- **`AGENTS.md:48` 与 `README*.md:151-153` 配图提示（不改指令文件，供 SM/PO 知悉）**：① `AGENTS.md` 第 48 行简述授权来源时仅列 Scrum Guide/SGEP 与 d.school，未提 `methods/` 新增 3 篇作者原创 MIT 方法（与第 46 行「新来源先在 ATTRIBUTION.md 登记」不冲突，本轮严守红线不改 `AGENTS.md` / `CLAUDE.md`，收官时 PO 可定是否顺手补注）；② `README*.md` 第 151–153 行看板截图展示的是无活动 IDEO 态，因 V1 在零活动 IDEO 时视觉与现图一致，默认不重截二进制 PNG（若 PO 希望换成带 IDEO 虚线胶囊的示例截图，可在 Review 前点名补截）。
- **本冲刺日志自身的章节形态**：本文件 `SprintBacklog.md` 在 `Why`/`What` 开篇自狗食试跑时保留了旧 `### 1.2 Definition of Done` 标题与 `### 2.1` 4 列试跑表（见第 409 行偏离记录）；为严守既有阶段快照不动，本轮及施工期不回改本文件第 1–2 章标题结构，新模板由 `sprint-backlog-template.md`、`fixtures/acme/` 及后续 Sprint 31+ 正式启用。

Go-ahead: 2026-12-09 17:41+08:00 — SM 独立审阅 `## 3. How`（含内嵌 `outline-first` 逐级大纲）通过（0 阻塞，附 4 条非阻塞小修：第 211 行禁词改泛称、`safeIdeoHref` 兼容中文目录名并配 `decodeURIComponent`、3 份新方法 `full-text-review` 交 SM 审阅、修正第 401 行与 CRLF 字节注记）；PO SeaPawn 下发 go-ahead（原话：「Go ahead!」，对应默认推荐范围）。授权范围：执行 `W1–W8` 施工与开发者自检，并允许在 `worktree-sprint-30-ideo-sprint-board` 分支本地 commit（不含 merge、tag、release、push）；`AGENTS.md` / `CLAUDE.md`、`README*.md:151-153` PNG、Sprint 30 自身第 1–2 章标题、版本号（`0.8.0`）、`hooks/`、`dsh/`、原 38 篇 d.school 方法、4 个顶层 skill YAML `description`、`PBI-118` 与 `scrum/ProductBacklog.md` 均保持不动；完成后停在正式 Sprint Test 门禁前回报（3 份新方法正文随 Increment 由 SM 逐字审阅）。当时 `§1.1` Sprint Goal 原文快照：`顺手单线、探索可见：多项目日常用 IDEO-Scrum 跑冲刺时，前段一眼定清方向与隐患、不再有冗余仪式或双轨归属感；IDEO 随时作为共享工具箱顺手介入而不打断主线，瞥一眼看板就能看清探索落在哪里、走到了哪一步。`

## 4. Increment notes

- `2026-12-09 16:02+08:00` — 原生创建 worktree `S:\IDEO-Scrum\.claude\worktrees\sprint-30-ideo-sprint-board`（分支 `worktree-sprint-30-ideo-sprint-board`），初始 `HEAD` 落在 `0fd1c43`（落后本地 `main` 11 个提交），已先执行 `git merge --ff-only main` 追平至 `632c534`（依记忆 `enter-worktree-check-local-main`）。
- `2026-12-09 16:15+08:00` — 顺 PO 要求在本 worktree 的 `scrum/ProductBacklog.md:137` 追加 `PBI-115` 备注 ④（重写各方法论触发描述，`Trigger` 列与 `Use Before`；未提交，收官随分支合回 `main`）。
- `2026-12-09 16:50+08:00` — **约定偏离记录（自狗食）**：本日志 `§2.1` 按 PO 16:21/16:24 意向提前试跑「轻量 Mermaid 冲刺主流程地图 + 4 列精简选目索引表」，未逐字重抄产品日志 5 列中的 `用户故事` 与 `架构定位`（首列仍为 `PBI-107` / `PBI-117`，兼容 `check.py:273`）；`§1.1` 下方暂插 `风险假设／恐惧问题` 表格（未擅增 `#` 标题，守住 `templates-record-outputs`）。
- `2026-12-09 16:50+08:00` — 已核 `plugins/ideo-scrum/skills/memory/`（13 细则 + `SKILL.md`）与 `S:\SeaPawn-Memory\memory\IDEO-Scrum\`，均无「目标 / 恐惧问题 / 地图」同名独立文档（仅 `memory/SKILL.md:37` 产品地图一行与 `details/product-log.md:10` 一句 `Optional goal-stress check`）。
- `2026-12-09 16:56+08:00` — 顺 PO 确认在本 worktree 的 `scrum/ProductBacklog.md:137` 追加 `PBI-115` 备注 ⑤（删去旧「问专家」后，考虑在 IDEO 流程中引导 AI 遇盲区时自然主动向 PO 发问）。
- `2026-12-09 16:59+08:00` — 当前工作区未提交文件：`scrum/ProductBacklog.md`（仅 `PBI-115` 备注 ④⑤）、`scrum/sprint-30-ideo-sprint-board/SprintBacklog.md`（Why 已锁定、What 已定案、D1–D5 全部采纳推荐，已授权进入 How）。
- `2026-12-09 17:23+08:00` — `sprint-30-dev`（`local_2ee4b9df-4969-4c62-9cc3-d941891a2dbc`）在会话 `cwd` 切入 worktree（`worktree-sprint-30-ideo-sprint-board` @ `632c534`）后完成 `SprintBacklog.md` 落盘：在 `§2.1` 补估 `PBI-107 = M`、`PBI-117 = M`；在 `## 3. How` 写入 3 份原创 MIT 方法与新冲刺模板完整逐级大纲（`outline-first`）、跨文件改动清单、`ideos` JSON schema、V1+D5 布局防碰撞与安全规格、`check.py` / `acme` / 离线验真设计及 `W1–W8` 工作项表；确认 `hooks/`、`dsh/`、原 38 篇 d.school 方法与 `0.8.0` 版本号均无需改动。现交回 Scrum Master 审阅 `How`（未施工、未提交）。
- `2026-12-09 17:34–17:39+08:00` — Scrum Master 已切回主检出 `main` 单独提交 `429741e`（`docs(backlog): 补充 PBI-115 备注 ④⑤ 并登记 PBI-119`），清除本 worktree 此前未提交的脏 `scrum/ProductBacklog.md`，并将 `worktree-sprint-30-ideo-sprint-board` `git merge --ff-only main` 追平至 `429741e`。
- `2026-12-09 17:41+08:00` — SM 独立审阅 `## 3. How` 通过（0 阻塞 + 4 条非阻塞小修）；PO 下发「Go ahead!」（授权 `W1–W8` 施工及本分支本地 commit，不 merge/tag/release/push，停在正式 Sprint Test 门禁前回报）。已向 `sprint-30-dev` 下发开工指令。
- `2026-12-09 17:45+08:00` — `sprint-30-dev` 复核基线 `HEAD == 429741e` 通过，落实 SM 审出的 4 条小修（第 211 行禁词泛称化、`safeIdeoHref` 中文目录 `encodeURIComponent` + `decodeURIComponent`、`full-text-review` 随 Increment 交 SM 审阅、修正第 409 行行号与 CRLF/LF 字节注记）并一并吸收 `wdiqb12zx` 双视角核出的细节加固（`glossary.md` 第 3/5/19 行、模板注释指明 `ideo-kernel` 与完整 `../ideo-kernel/...` 路径、跨技能路径解析实测、头部反引号外通用键边界切分、活动路径发现与分支决胜对齐、前端 `ideo._t` 兜底、`check.py selftest` 子命令与 `documents/ideo-99-old` 非空泛排除测试），按 `tests-criteria-first` 冻结 `§2.2` Test 判据后先作第 1 个本地冻结提交 `a30e01c`。
- `2026-12-09 18:18+08:00` — `sprint-30-dev` 按序完成 `W1–W7` 并提交功能增量 `48fa63c`（25 个文件，`+940 / -224`，未触碰任何红线文件）：
  - **`W1`（3 份原创 MIT 方法 + 索引署名）**：新建 `plugins/ideo-scrum/skills/ideo-kernel/methods/end-state-goal.md`（48 行，LF `3,520 B`）、`risk-questions.md`（44 行，LF `3,804 B`）、`sprint-map.md`（56 行，LF `3,720 B`），均采用自编「本地书签巡检 CLI（Bookmark Checker CLI）」中立示例；原 38 篇 d.school 方法 `git diff 429741e` 为 `0 B`；更新 `ideo-kernel/SKILL.md`（模式计数 `14 / 16 / 13 / 10 / 13`、总表 41 篇、LF `15,133 B ≤ 15,200 B`、YAML `description` 维持 `894` 字符零改动）与 `ATTRIBUTION.md`（第 5、44、64 行）。
  - **`W2–W3`（模板、冲刺内核与 Memory 规约）**：改版 `sprint-backlog-template.md`（顶部 DoD 路径提示、`1.1 Sprint Goal`、`1.2 Risk & Fear Questions` + 末尾 Why 阶段决定、`2.1 Map` 5–15 步 `flowchart TD` + 2 列 `| # | Map step |`、`2.2 Refinement` 轻量 HMW + `../ProductBacklog.md#13-definition-of-done` 回查链 + 核验重点 + Test 判据冻结、`5. Test` 风险问题回标）与 `ideo-backlog-template.md` `For:` 路径示例；同步 `sprint-kernel/SKILL.md`（SGEP 摘录零改动）及 `skills/memory/`（`SKILL.md` 与 `details/{refinement,sprint,gates,flow-maps,product-log}.md`），`hooks/` 与 `dsh/` 零改动。
  - **`W4–W6`（看板 V1+D5 规约、模板与校验器）**：升级 `board-log.md`、`scrum-board-template.html`（浅／深色 `--ideo*` 令牌、`.prod-ideos` 与 `.sprint-ideos` 虚线胶囊、`layout()` `prevBottom` 防重叠顺延、宿主卡 `.ideo-att` 轻列表、4 展示项轻量 IDEO 详情卡、`encodeURIComponent`/`decodeURIComponent` 中文目录兼容、`ideo._t` 前端兜底、零 IDEO 零空容器、0 `innerHTML`）与 `scripts/board_check/check.py`（支持 `IdeoBacklog.md` 发现、头部反引号安全解析、`table_after` 代码围栏防护、`ideo_pills` 渲染计数、更新 `acme` 双冲刺与 `ideo-checkout-flow` 夹具、扩充至 75 项 `selftest` 全绿，兼容 `selftest` 与 `--selftest`）。
  - **`W7`（中英双语公开文档）**：同步 `README.md`、`README.zh-CN.md`、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`、`docs/glossary.md`（清理旧精化与旧看板排除表述，补齐 3 份原创 MIT 方法授权说明，保留全部 35 个 `GLOSSARY_TERMS` 与中英严格对称）。
- `2026-12-09 18:24+08:00` — `sprint-30-dev` 完成 `W8` 全套开发者自检、仓外临时目录（`$TEMP/ideo-scrum-s30-board-verify/`，验毕已清理）离线 Chromium CDP 双样本渲染验真及实仓 gitignored `scrum/ScrumBoard.html` 刷新校验，无偏差、无遗留阻塞；按阶段门禁停在正式 Sprint Test 前，移交 SM 独立审阅（含 3 份原创 MIT 方法全文审阅）。

## 5. Test

> **阶段状态声明**：以下为 Developer 针对功能提交 `48fa63c` 执行的**开发者施工自检证据（Developer self-test）**，**不代表正式 Sprint Test 已启动或已通过**。正式 Sprint Test 须在 Scrum Master 完成独立审阅（含 3 份原创 MIT 方法逐字全文审阅）且 Product Owner 明确放行进入 `Test` 阶段后执行（Memory `stage-gates`, `reviewer-required`, `record-the-tests`）。

### 5.1 开发者自检汇总（基于功能提交 `48fa63c`）

| 核验项 | 命令 / 方法 | 实测结果（证据 SHA：`48fa63c`） |
| --- | --- | --- |
| Claude Code 插件严格校验与描述预算 | `claude plugin validate --strict plugins/ideo-scrum` + Python 校验 4 个顶层 `SKILL.md` | `✔ Validation passed`（0 error / 0 warning）；4 个顶层 YAML `description` 长度分别为 `894 / 943 / 940 / 353`（均 `≤ 1024`，且与基线 `429741e` 逐字一致）；`ideo-kernel/SKILL.md` LF 字节数 `15,133 B ≤ 15,200 B`（磁盘 CRLF `15,245 B`），模式计数 `14 / 16 / 13 / 10 / 13`（总表 41 篇） |
| DSH 契约、打包清单与跨技能相对路径 | `node --test scripts/check_dsh.mjs`；`npm pack --dry-run --json --ignore-scripts`；Python 扫描技能／模板／看板／命令相对路径 | `check_dsh.mjs` `11 / 11 pass`（含 `sprint-kernel` 内联 SGEP 摘录逐字节一致、承诺提取等价性）；`npm pack` 版本 `0.8.0`、`entryCount: 94`（3 份新增 `methods/*.md` 全部入包）；150 处技能基准相对路径解析 `missing: []` |
| 看板校验器自测与实仓看板核验 | `python -X utf8 -I scripts/board_check/check.py selftest`；刷新 `scrum/ScrumBoard.html` 后跑 `check.py check --project . --render` | `selftest: "ok", cases: 75, failures: []`（覆盖双挂点、反引号干扰头部、孤儿 `For:` warning、多分支时间戳与字典序决胜、工作区覆盖、中文目录 `ideo-看板调研` 编码路由、`ideo._t` 兜底、`\u003c` 转义与 `textContent` 安全渲染）；实仓零活动 IDEO 态 `ok: true, errors: [], warnings: []`，渲染计数 `pbi: 12, nodes: 1, ideo_pills: 0, cards: 2, fail: false` |
| 仓外临时目录离线双样本 Chromium CDP 渲染验真 | 在 `$TEMP/ideo-scrum-s30-board-verify/` 构建样本 A（1 挂 Sprint + 1 中文目录挂 Product + 1 孤儿 `For:`）与样本 B（零 IDEO），开启 CDP `offline: true` + `Fetch` 拦截中止全部 `http(s)://*` 请求 | 样本 A `check.py --render` `ok: true`（`pbi: 5, nodes: 2, ideo_pills: 3, cards: 6`，孤儿 `For:` 按规约产 1 条 warning）、样本 B `ok: true`（`pbi: 5, nodes: 2, ideo_pills: 0, cards: 3`）；CDP 实测 `navigator.onLine === false`、`externalRequests: 0`、`consoleErrors: 0`、`pageExceptions: 0`；样本 A 左侧保持 3 组 PBI，`.sprint-ideos` 几何框 `sp1Bottom (314.80) < siTop (319.67)` 且 `siBottom (344.52) < sp2Top (355.88)` 零遮挡；点击胶囊进入 IDEO 详情卡 4 展示项与无门禁提示完整、中文目录相对链接 `ideo-%E7%9C%8B%E6%9D%BF%E8%B0%83%E7%A0%94/IdeoBacklog.md` 正确；Sprint 01 页脚 `<details>` 默认 `open: false, pVisible: false, height: 17.84px`，点击 `<summary>` 后 `open: true, pVisible: true, height: 41.86px` 且可见文本与 `Now` 原文一致；样本 B `.prod-ideos / .sprint-ideos / .ideo-pill / .ideo-att / .ideo-row` 全为 `0`；验毕清理 `TEMP_CLEANED: true` |
| 中英双语公开文档对称与死链检查 | `python -X utf8 -I scripts/check_docs.py` 与 `--selftest` | `links_checked: 188, errors: []`；`selftest: "ok", cases: 19, failures: []`（35 个 `GLOSSARY_TERMS` 完整保留，中英各节形状与链接集合 1:1 对称） |
| 版权红线、旧说法清理、未授权文件与脱敏 | 原 38 篇 d.school 方法 `git diff 429741e`；拆分词扫描旧表述与商业书专名／案例；红线文件 diff 与凭据／私有路径扫描 | 原 38 篇 d.school 方法 `diff = 0 B`；旧表述拆分词扫描 `0` 命中；商业书作者／专有步骤名／专属案例拆分词全仓（含本日志与 3 份新方法）`0` 命中；红线文件（`AGENTS.md`、`CLAUDE.md`、`package.json`、`plugin.json`、`hooks/`、`dsh/`、`docs/images/`、`scrum/ProductBacklog.md`）`diff = 0 B`；凭据／令牌／私有用户路径 `0` 命中 |

### 5.2 正式 Sprint Test 与独立盲审记录（`2026-12-09 18:43+08:00`，证据功能 SHA：`48fa63c`，日志基线：`a02c2c1`）

- **门禁授权与视觉确认**：
  - `2026-12-09 18:31+08:00` — PO 放行进入正式 `Sprint Test` 并指定采用 `model: opus` 派新注册项目 Agent `veteran-user`（熟手）做独立盲审（原话：「认同，审阅这次采用opus进行把」）。
  - `2026-12-09 18:42+08:00` — 在仓外临时目录（`ideo-scrum-board-demo`，未入库）以 `48fa63c` 模板 + `check.py` 渲染成熟示例「记账喵」（12 PBI / 4 并行冲刺 / 8 IDEO / 已完成 13 组，`check_page` 0 error，1 条预期孤儿 `For:` warning），交付浅色总览+产品卡、中文目录冲刺级 IDEO 详情卡、冲刺卡附着区、深色孤儿 IDEO 详情卡共 4 张 HiDPI 截图；PO 确认接受现行视觉设计（原话：「OKOKOK，也可以，我尊重你们的设计。」）。
- **SM 独立审阅与复跑核验（功能 SHA：`48fa63c`）**：**PASS（0 阻塞）**
  - **3 份原创 MIT 方法逐字全文审阅（`full-text-review`）**：`end-state-goal.md`（48 行 / `3,520 B`）、`risk-questions.md`（44 行 / `3,804 B`）、`sprint-map.md`（56 行 / `3,720 B`）均为纯 LF、统一 MIT 头 + `## Method` + 自编「Bookmark Checker CLI」中立示例，零商业书原文／专属案例。
  - **SM 亲核项**：分支工作区干净（26 文件 `+1383/-224`）；红线路径（`hooks/`、`dsh/`、`commands/`、`IDEO-modes/`、`.claude-plugin/`、`ProductBacklog.md`、`AGENTS.md`、`CLAUDE.md`、原 38 篇 `methods/*.md`）0 改动；4 个顶层 skill YAML `description` 与 `429741e` 逐字一致（`894 / 943 / 940 / 353`）；`ideo-kernel/SKILL.md` LF `15,133 B ≤ 15,200 B`；`scrum-board-template.html` 0 `innerHTML` 等危险 API，`safeFolderLog`（`:283-287`）拦截 `..`/`/`/`\`/控制字符并 `encodeURIComponent`，`route()`（`:636-642`）用 `try/catch decodeURIComponent` + `cardEls[id]` 白名单；`check.py` 含 `<` 转义；凭据／用户绝对路径 0 命中。
  - **SM 独立复跑命令**：`claude plugin validate --strict plugins/ideo-scrum` **通过**（0 error）；`node --test scripts/check_dsh.mjs` **11/11**；`npm pack --dry-run --json --ignore-scripts` → `@seapawn/ideo-scrum 0.8.0`、`entryCount: 94`（`methods/` 共 41 篇）；`check.py selftest` **75/75**；`check.py check --project . --render` → `ok: true, errors: [], warnings: [], pbi: 12, nodes: 1, ideo_pills: 0, cards: 2`；`check_docs.py` **188 链 0 错**；`check_docs.py --selftest` **19/19**。*(未重跑、沿用 Developer `48fa63c` 自报的 2 项：150 处相对路径脚本核验、`$TEMP` 下离线双样本 Chromium CDP 渲染与 `<details>` 展开断言。)*
  - **对 `§5.1` 与 `§3` 的实况勘误（不回改历史快照）**：① `§5.1` 末行称商业书禁词「含本日志 0 命中」略有说满——SM 复扫确认 **`48fa63c` 全部交付物 0 违规命中**（`ideo-kernel/SKILL.md` 仅在 `Use Protocol` 第 4 条以 `Cleaned Transcription` 区分 d.school 源文与 `Method`），仅本冲刺日志自身的版权禁令／AC／T5 行含原书作者与出版商字面词（无摘录）；② `§3` 第 359 行称缺省 `ideos` 视为 `[]`，实际 `check.py:447-449` 严格要求 `ideos` 为 `list`（与 `board-log.md:57` 一致）；③ `§3` 第 356 行称 `discover()` 用 `(stamp, branch)` 比对，实际 `check.py:82,90` 为 `stamp > best[key][0]`，隐式依赖 `git for-each-ref` 默认 `refname` 升序；④ 另记 `README.md:172` 与 `README.zh-CN.md:172` 写有 `three original Sprint-framing methods`／`三份原创冲刺前段方法`，待本分支合入 `main` 后由 Sprint 31 阶段 B 同步改准。
- **独立「熟手」Stakeholder 盲审（首次启用 `.claude/agents/veteran-user.md`，派发参数 `model: opus`〔注：运行时未返回底层实际模型读回字段，按派发参数记〕，只读无 `Bash`）**：**判定 `有条件满意`（0 阻塞、1 中、2 低、2 建议）**——以下行位均已由 SM 在 `48fa63c`/`a02c2c1` 上复核确认：

  | 编号 | 严重度 | 位置 | 实核问题摘要 | 建议处置 |
  | --- | --- | --- | --- | --- |
  | M1 | 中 | `scripts/board_check/check.py:39,192` | `META_KEY_RE` 允许任意中文词+全角 `[:：]`，而 `:192` 仅匹配 ASCII `(Question\|For\|Now)\s*:`：① 中文 `Question:`/`Now:` 中未加反引号的 `\| 备选 B：...` 会被误切截断；② 全角键名切分通过却失配置空退化为 `unattached` | 收紧 `META_KEY_RE` 为 ASCII 键+半角 `:` 并补 `selftest` 防误切负例（可选对全角键给 warning） |
  | L1 | 低 | `plugins/ideo-scrum/skills/memory/details/product-log.md:10` | 仅轻指 `risk-questions.md`，未并列轻指同样声明适用于 `Product Goal` 的 `end-state-goal.md` | 补半句并列轻指，或留入 `PBI-115` |
  | L2 | 低 | `SprintBacklog.md:356,359,442` | 日志 3 处小出入：`:442` 漏列 `Q5`（本节已补全）；`:359` 与 `:356` 与 `check.py` 实况微偏（见上文勘误） | 文档侧本节已勘误；代码侧可选在 `check.py:82` 等处显式加 `--sort=refname` 或元组比对 |
  | S1 | 建议 | `scripts/board_check/fixtures/acme/scrum/sprint-02-beta/SprintBacklog.md:17` | 英文夹具 `1.2` 表头列名（`What must be true \| Basis ... \| Fear question`）与定稿英文模板（`Premise that must hold \| Source ... \| Risk question`）略有差异 | 顺手同步为模板表头 |
  | S2 | 建议 | `plugins/ideo-scrum/board/scrum-board-template.html:350-356` | 总览 `.ideo-pill` 仅取 `x.now`，刚开日志未填 `Now:` 时不回退 `x.question` | 可保 `D5` 极简，或留后续小改 |

- **Output Done 逐项核验（`ProductBacklog.md §1.3`，独立于 Outcome Done）**：
  1. **源文忠实、署名与非商授权合规**：**通过**（3 份新方法 `Source` / `License: MIT` + `## Method`，零商业书摘录；原 38 篇 `CC BY-NC-SA 4.0` 0 改动；`ATTRIBUTION.md`、`ideo-kernel/SKILL.md`、`README*.md` 口径一致）。
  2. **内容自足、≤2 跳可达、无死链旧值**：**通过**（`check_docs.py` 188 链 0 错、`--selftest` 19/19；Developer 150 处相对路径 `missing: []`；旧表述 0 命中；`hooks/` 未改）。
  3. **CC/DSH 共正文且轻测校验通过**：**通过**（共正文无分叉；`--strict` 通过、`description` 0 改；`check_dsh.mjs` 11/11；`npm pack` 94 文件含 41 篇方法；`plugin.json`/`hooks/` 未改故免 `plugin-validator`）。
  4. **日志看板版本同步、原型隔离、零泄密**：**通过**（实仓 `check.py --render` `ok: true`；版本暂保 `0.8.0`；仓外样本未入库；UTC+8；0 泄密）。
- **Outcome Done 四项信号（与 Output Done 分列）**：角色自走守规约、压缩重开换端续接、IDEO 先发散撞品味、新用户走通首冲刺 —— 本期均无跨项目多冲刺实测证据，全部据实标为 **尚未观察**（不宣称全套 DoD 已就这些信号通过）。
- **验收条件覆盖汇总**：`AC-107-1..5` **通过**；`AC-117-1 / 2 / 4` **通过**；`AC-117-3` **75/75 通过，附盲审中度项 `M1` 待 PO 定先修或后记**；`AC-117-5` **通过**（SM 亲跑实仓 `--render` + PO 确认 4 张仓外成熟示例截图 + Developer `48fa63c` 离线 CDP / `<details>` 自报）。
- **`§1.1` 风险假设／恐惧问题（`Q1–Q5` 完整回标：`是 / 否 / 尚未观察`）**：
  - `Q1`（新前段是否真正抓住重点、不流于套话）：**尚未观察**（Sprint 31/32 已提前自狗食，尚需多项目日常验证）
  - `Q2`（Scrum 单线与 IDEO 工具箱界线是否清晰、不再犹豫归属）：**尚未观察**（待跨项目日常实战观察）
  - `Q3`（去掉重复 DoD 节后底线与阶段记录是否依然稳定）：**尚未观察**（待跨会话续接、关 hook 及 `PBI-118` 未修边界下日常观察）
  - `Q4`（看板放回 IDEO 后能否分清主线交付与探索、不误导成双轨）：**尚未观察（仓外示例初步为是）**（4 冲刺 + 8 IDEO 示例 4 张截图已获 PO `18:42+08:00` 接受，实仓尚无进行中 `ideo-*`）
  - `Q5`（加入 IDEO 后便宜模型／Supporter 能否无损维护看板）：**尚未观察**（待后续在含活动 IDEO 的真实项目上实测）
- **当前状态**：**0 阻塞，待 PO 裁决**——① 先由 `sprint-30-dev` 在本分支修 `M1`（+ 可选 `L1`/`L2` 代码/`S1`）并复跑 `selftest` 后再收官合入 `main`；或 ② 直接接受 `有条件满意` 收官 Sprint 30 合入 `main`（解冻 Sprint 31 阶段 B），将 `M1` 等记入后续产品日志条目。

### 5.3 盲审复修验证（`2026-12-09 18:55+08:00`，修复提交 SHA：`5aa71bb`）

- **PO 授权**：`2026-12-09 18:49+08:00` PO 回复「按照你的建议来就行，最后到。Retro.和 review 之前向我报告。」，授权按选项 A 定向修妥 `M1 / L1 / L2（代码侧）/ S1`（`S2` 保持现行极简设计不动），并在 Review & Retro 前回报。
- **修复提交 `5aa71bb` 改动文件与行位**（3 个文件，`+72 / -12`，遵循 `review-commit-vs-evidence-commit` 先提交代码修复、再单独落盘本证据节）：
  1. **`M1`**（`scripts/board_check/check.py:39-40, 168-206, 378-385, 895-938`）：`META_KEY_RE` 收紧为 ASCII 英文键 + 半角冒号（`^(?:[A-Za-z][A-Za-z0-9 _/-]{0,24}\s*:|Opened\s+\S)`），防止中文 `Question:`/`Now:` 内未加反引号的 `| 方案二：...` / `| 备选 B：...` 被误切截断；新增 `FULLWIDTH_HEADER_KEY_RE`（`^(Question|For|Now)\s*：`）在行首与行内反引号外顶层 `|` 处检出全角冒号键名并发出显式 warning（`header uses full-width colon 'Question：'; use ASCII 'Question:'`）；在 `selftest()` 新增 2 组夹具共 **+6 项断言**（`cases: 75 → 81`）。
  2. **`L1`**（`plugins/ideo-scrum/skills/memory/details/product-log.md:10`）：在 `risk-questions.md` 旁并列补入 `../ideo-kernel/methods/end-state-goal.md` 轻指，与 `end-state-goal.md` 适用 `Product Goal` 的声明对齐。
  3. **`L2`（代码侧）**（`scripts/board_check/check.py:83, 91, 118, 123`）：`discover()` 与 `find_product_log()` 调用 `git for-each-ref` 均显式传入 `--sort=refname`，并在 Python 侧显式以 `stamp > best_stamp or (stamp == best_stamp and branch < best_branch)` 做确定性决胜。
  4. **`S1`**（`scripts/board_check/fixtures/acme/scrum/sprint-02-beta/SprintBacklog.md:17`）：将英文夹具 `1.2` 表头列名同步为定稿英文模板 `| # | Premise that must hold | Source (first-hand / second-hand) | Risk question to answer |`。
- **复跑验证真实输出（基于修复提交 `5aa71bb`）**：
  - `python -X utf8 -I scripts/board_check/check.py selftest` → `{"selftest": "ok", "cases": 81, "failures": []}`
  - `python -X utf8 -I scripts/board_check/check.py check --project . --render`（同步刷新 gitignored `scrum/ScrumBoard.html` 后）→ `{"ok": true, "errors": [], "warnings": [], "render": {"pbi": 12, "nodes": 1, "ideo_pills": 0, "fail": false, "cards": 2}}`
  - `python -X utf8 -I scripts/check_docs.py` → `links_checked: 188, errors: []`；`--selftest` → `{"selftest": "ok", "cases": 19, "failures": []}`
  - `node --test scripts/check_dsh.mjs` → `tests 11, pass 11, fail 0`
  - `claude plugin validate --strict plugins/ideo-scrum` → `✔ Validation passed`（0 error / 0 warning）
  - 改动行脱敏与范围核查：`git diff a02c2c1..5aa71bb` 仅触及上述 3 个文件，凭据／令牌／私有用户路径 `0` 命中。
- **既有证据延续说明**：`5aa71bb` 未触碰 `plugins/ideo-scrum/board/scrum-board-template.html`、`board-log.md`、3 份原创 MIT 方法（`ideo-kernel/methods/*.md`）、原 38 篇 d.school 方法、`ideo-kernel/SKILL.md`、`sprint-kernel/SKILL.md`、`template/**`、`ATTRIBUTION.md`、`README*.md` 及 `docs/**`（`git diff 48fa63c..5aa71bb` 在上述路径均为 `0 B`），因此 `§5.1` / `§5.2` 基于 `48fa63c` 的离线双样本 Chromium CDP 渲染验真、4 张成熟示例看板截图确认及 3 份原创 MIT 方法逐字全文审阅结论继续完整有效。
