# Sprint Backlog — Sprint 37 (sprint-kernel-methods)

> Started: 2026-12-12 | Branch: claude/sprint-37-sprint-kernel-methods-5b7529 | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 37 Developer
> Now: ## 5. Test 已由 SM 独立全绿通过（基准 ddb413d，plugin-validator haiku 0/0，独立只读复核 PASS 0 阻塞），停在阶段门（Test → Close / Review）待 PO 审定 Review、Retro 与合入 main
> Waiting for PO: 确认 Sprint 37 Review、挑定 Retro 记忆候选，并放行归档与 --no-ff 合入 main（优先供 Sprint 36 同步）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | **冲刺专属方法归位与冲刺 HMW 剥离**：在 `sprint-kernel` 下建置专属 `methods/` 目录，将目标、风险问题与纯体验 Map 三篇原创 MIT 方法从 `ideo-kernel` 迁回，并彻底剥离 `sprint-map` 及冲刺流程与 HMW / PBI 表的耦合（`HMW` 留守 `ideo-kernel` 纯按需调用）；全仓旧路径清零、只读原典 `0 B` 且三核单向零反向引用——照着就能在冲刺 `Why` 与 `§2.1 Map` 就近取用专属方法，与 IDEO 探索工具箱边界清晰。 |
| --- | --- |

本期为独立并行单条小冲刺，仅承接 `PBI-127`（不动并行 Sprint 36 的 `PBI-116 / 125 / 126`）；与 Sprint 36 共用 `plugins/ideo-scrum/skills/memory/details/{sprint,refinement,product-log,goal-fixed}.md`、`ATTRIBUTION.md`（及潜在 `scripts/check_dsh.mjs`），计划优先完成并合入 `main` 供 Sprint 36 同步。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 剥离冲刺 HMW 耦合时误改 Bootleg 原文或残留旧表说法 | `sprint-map.md` 瘦身为 `§2.1` 纯体验图后是否彻底清除 `\| HMW \| PBI \|` 与看板旧绑定；`ideo-kernel/methods/{how-might-we-questions,point-of-view,journey-map}.md` 仅更新 `Use Before`/`Use Notes`、其 `Cleaned Transcription` 是否严格 `0 B`，且 `sprint-kernel/` 保持零 `CC BY-NC-SA 4.0` 渗入？ |
| 迁移 3 篇方法后残留旧路径死链或破坏三核单向解耦 | 全仓活跃文件（`sprint-kernel`、`scrum-kernel`、`ideo-kernel`、`ideo-kernel/methods/` 跨引、`memory/details/`、`ATTRIBUTION.md`、`README*.md`、`docs/glossary.md`）对旧 `ideo-kernel/methods/{end-state-goal,risk-questions,sprint-map}.md` 路径与旧位置说明的引用是否清零，且三核心内核对 `memory / wiki / rules-layer` 仍保持 `0` 反向引用？ |
| 与并行 Sprint 36 共用文件冲突或破坏双端校验 | Sprint 37 优先合入 `main` 后，`claude plugin validate --strict`、`plugin-validator`（`haiku`）、`check_dsh.mjs`（含 `< 8,192` cp 分片、SGEP 2,501 字内联摘录 `0 B` 与子文件相对链接断言）与 `check_docs.py` 是否全绿，且共用文件（4 份 `memory/details/`、`ATTRIBUTION.md`）能干净合入供 Sprint 36 同步？ |

阶段门（Why → What）：`2026-12-12T10:41:02+08:00[Asia/Shanghai]` — PO SeaPawn 拍板收敛 `PBI-127` 终态（取消复制 HMW 与新增专家会议，仅迁入 3 篇原创 MIT 冲刺方法并彻底剥离冲刺与 HMW / PBI 耦合，已在 `main` 提交 `666bc9a` 更新 `ProductBacklog.md`），定案上述新 `§1.1 Sprint Goal` 与 `§1.2` 3 条风险并授权重写本冲刺日志。定标当时 `§1.1` Sprint Goal 快照：「**冲刺专属方法归位与冲刺 HMW 剥离**：在 `sprint-kernel` 下建置专属 `methods/` 目录，将目标、风险问题与纯体验 Map 三篇原创 MIT 方法从 `ideo-kernel` 迁回，并彻底剥离 `sprint-map` 及冲刺流程与 HMW / PBI 表的耦合（`HMW` 留守 `ideo-kernel` 纯按需调用）；全仓旧路径清零、只读原典 `0 B` 且三核单向零反向引用——照着就能在冲刺 `Why` 与 `§2.1 Map` 就近取用专属方法，与 IDEO 探索工具箱边界清晰。」

## 2. What

### 2.1 Map

<!-- 按 PO 2026-12-12T10:40 终态定案：§2.1 仅保留纯目标态体验 Map（按需使用、节点可标 PBI 位置），彻底删除冲刺 HMW 与 | HMW | PBI | 耦合。 -->

```mermaid
flowchart TD
    PO(["PO（人）"])
    AI(["AI 角色会话（SM / Dev / 子代理）"])

    S1["1. 加载三核心内核（单向零规约反向引用）与可选规约层"]
    S2["2. Why：就近读取 sprint-kernel/methods/{end-state-goal,risk-questions}.md 定目标与风险问题 (PBI-127)"]
    S3["3. What §2.1 Map：按需读取 sprint-kernel/methods/sprint-map.md 画纯目标态体验流（无 HMW / PBI 表耦合）(PBI-127)"]
    S4["4. What §2.2 Refinement & How：纯 Scrum 精化与 Developer 轻量方案；遇开放探索按需跨核调 ideo-kernel（42 篇含 HMW）(PBI-127)"]
    S5["5. 双端分发与门禁校验（CC --strict / DSH <8192 cp 分片与子文件相对链接断言 / ATTRIBUTION 与双语位置一致）(PBI-127)"]
    E(["冲刺专属 3 篇原创 MIT 方法就近归位，sprint-kernel 零 CC BY-NC-SA 渗入且全仓零死链"])

    PO --> S2 --> S3 --> S4 --> S5 --> E
    AI --> S1 --> S2
    S3 -. "需田野 / 发散 / HMW / 原型时跨核调用 ideo-kernel" .-> S4
```

### 2.2 Refinement

按 **Scrum 原典 Refinement（SGEP v2026.1）** 定清唯一选中条目 `PBI-127` 的范围、Outcome Criteria、Acceptance Criteria、3 篇迁移方法与留守 HMW 清理矩阵、并行护栏、只读红线及正式 Test 通过线。条目 **`Size`（依 SGEP 专属 Developer 评估）** 由 Sprint 37 Developer 在重写 `## 3. How` 时复核确认；**不在本节预写 `How` 实现方案**。

#### 本期选中条目、Outcome Criteria 与 Acceptance Criteria（Forecast，来源 `../ProductBacklog.md` `§3.1` @ `666bc9a`）

| PBI | 主题 | Size（待 Dev 复核） | Outcome Criteria（价值意图） | Acceptance Criteria（条目级产出标准，不重复产品级 DoD） |
| --- | --- | --- | --- | --- |
| `PBI-127` | `sprint-kernel` 方法库建置（迁入 3 篇原创 MIT 冲刺方法并剥离冲刺 HMW 耦合） | S | 在冲刺 `Why` 与 `§2.1 Map` 可直接从 `sprint-kernel/methods/` 取用 3 篇专属原创方法，冲刺与 HMW / PBI 表彻底解耦，与 `ideo-kernel` 42 篇通用探索工具箱边界清晰且全仓零死链、零许可渗入 | ① 在 `plugins/ideo-scrum/skills/sprint-kernel/methods/` 迁入 3 篇原创 MIT 方法（`end-state-goal.md`、`risk-questions.md`、`sprint-map.md`，并从 `ideo-kernel/methods/` 移除；**不复制 `how-might-we-questions.md`，不新增专家会议方法**；`sprint-kernel/` 保持纯 `CC BY-SA 4.0 + MIT`，零 `CC BY-NC-SA 4.0` 渗入）；② `sprint-map.md` 瘦身为 `§2.1 Map` 纯目标态体验图方法（`≤ 50` LF 行，彻底删除 HMW 步骤、`\| HMW \| PBI \|` 表与看板抽取绑定，跨引 `journey-map.md` 改 `../ideo-kernel/methods/journey-map.md`）；`ideo-kernel/methods/how-might-we-questions.md` 留守 `ideo-kernel`，仅清理其 `Use Before`/`Use Notes` 中关于冲刺 `§2.1` 与 `\| HMW \| PBI \|` 的旧注记（`Cleaned Transcription` 保持 `0 B`）；③ 同步更新 `sprint-kernel/SKILL.md`（新增 3 篇 `## Sprint Methods` 表置于 2,501 字只读 `## Sprint Backlog` 摘录之后，五阶段表 `Why` 挂 `end-state-goal` + `risk-questions`、`What` 仅挂 `methods/sprint-map.md` + `../ideo-kernel/modes/define.md` 且移除 HMW）、`ideo-kernel/SKILL.md`（收为 42 篇：38 Bootleg + 4 MIT，更新行 19 路径、移出 3 行、清 `HMW` 行旧 `§2.1` 尾巴且 `Sprint Stage` 设为 `—` 或纯按需）、`scrum-kernel/SKILL.md`、`ideo-kernel/methods/{point-of-view,journey-map}.md` 跨引、共用 `memory/details/{goal-fixed,product-log,refinement,sprint}.md`、`ATTRIBUTION.md`、`README*.md:171` / `docs/glossary.md:3,5`（总数仍为 7 篇原创 MIT，位置校准为 `ideo-kernel` 4 篇 + `sprint-kernel` 3 篇），全仓活跃文件旧路径清零并补齐 `scripts/check_dsh.mjs` 子文件相对链接校验 |

#### 方法归位与留守清理矩阵（已定口径）

| 方法 | 操作 | 目标位置与阶段归属 | 许可与长度约束 | 关键校准点 |
| --- | --- | --- | --- | --- |
| `end-state-goal.md` | `git mv` 迁入 | `sprint-kernel/methods/` · `Why`（兼 `Product Goal`） | 原创 MIT，`≤ 50` LF 行 | `scrum-kernel/SKILL.md` 改指 `../sprint-kernel/methods/end-state-goal.md` |
| `risk-questions.md` | `git mv` 迁入 | `sprint-kernel/methods/` · `Why` | 原创 MIT，`≤ 50` LF 行 | 保留 `§2.2 Refinement` 提法（已定保留 `2.1 / 2.2`）；`ideo-kernel/SKILL.md:19` 改路径 |
| `sprint-map.md` | `git mv` 迁入并瘦身 | `sprint-kernel/methods/` · `What`（`§2.1 Map`） | 原创 MIT，`≤ 50` LF 行 | **彻底删除 HMW 与 `\| HMW \| PBI \|` 及看板旧绑定**，专注纯目标态体验流（按需、节点可标 `(PBI-xxx)`）；`:49` 改 `../ideo-kernel/methods/journey-map.md` |
| `how-might-we-questions.md` | **留守不动位置**，仅清旧注记 | `ideo-kernel/methods/` · 通用按需（不进 `sprint-kernel`） | d.school Bootleg `CC BY-NC-SA 4.0`（`Cleaned Transcription` `0 B`） | 仅清理 `Use Before` / `Use Notes` 中关于冲刺 `§2.1` 与 `\| HMW \| PBI \|` 的旧注记；`ideo-kernel/SKILL.md` 对应行去旧 `§2.1` 尾巴 |

#### 范围边界、并行护栏与只读红线

- **明确不在本期**：不复制 `how-might-we-questions.md` 进 `sprint-kernel/methods/`；不新增「专家／PO 会议」；不动 Sprint 36 范围（`PBI-116` 3 命令、`PBI-125` 伴生插件与只读 `stakeholder` Agent、`PBI-126` 3 份日志模板正文与 `board_check/check.py` 及 `raws/`）；不动 `docs/glossary.md:19,42`、`docs/quick-start*.md:53`、`memory/SKILL.md:57`、`memory/details/{board,flow-maps}.md` 与 `README*.md` `How it differs` 表；不动 `scrum/documents/feedback/` 与历史归档日志。
- **与 Sprint 36 的并行分工**：Sprint 37 独占上述全部方法文件与三核心内核 `SKILL.md`；共用 `memory/details/{goal-fixed,product-log,refinement,sprint}.md`、`ATTRIBUTION.md`（及 `scripts/check_dsh.mjs`）仅做与 `PBI-127` 相关的最小必要改动，完成后**优先合入 `main`**，供 Sprint 36 同步。
- **不可破红线**：
  1. `ideo-kernel/methods/` 全部 38 篇 Bootleg 的 `Cleaned Transcription`（含 `how-might-we-questions.md`、`point-of-view.md`、`journey-map.md`）、5 篇 `modes/*.md`、SG2020 与 SGEP 2026.1 摘录（含 `sprint-kernel/SKILL.md` 内联 2,501 字 `## Sprint Backlog` 与 3 行 CC BY-SA 4.0 头）保持 **`0 B` 改动**。
  2. `sprint-kernel/` 保持纯 `CC BY-SA 4.0 + MIT`，**零 `CC BY-NC-SA 4.0` 文件渗入**。
  3. 三核心内核（`ideo-kernel`、`scrum-kernel`、`sprint-kernel` 及 `dsh/chunks.js` 短描述）保持 `memory / wiki / rules-layer` **零反向引用**。
  4. 未经 PO 直接授权，不改版本号（保持 `0.8.2`）、不改 `AGENTS.md` / `CLAUDE.md`、不执行 `merge / tag / release / push`。

#### DoD 链接、核验重点与正式 `Sprint Test` 通过线

- **DoD 基线**：完整适用 [ProductBacklog.md](../ProductBacklog.md)（`§1.3` Definition of Done，不弱化任何标准）。**正式 `## 5. Test` 须由非施工者（SM 主审 + `plugin-dev:plugin-validator` 显式派发 `model: haiku` + 独立只读复核）独立执行**。
- **必须新鲜证据的门禁通过线**：
  1. `claude plugin validate --strict plugins/ideo-scrum` PASS；`plugin-dev:plugin-validator`（显式 `model: haiku`，0 阻塞 / 0 警告）。
  2. `node --test scripts/check_dsh.mjs` 全绿（覆盖全部 `SKILL.md` 与 `skills/*/**/*.md` 子文件相对路径实存断言、`sprint-kernel` 内联 SGEP 摘录逐字节一致、`< 8,192` cp 分片与描述预算）。
  3. `npm pack --dry-run --json --ignore-scripts` 核实 `sprint-kernel/methods/` 3 篇方法完整入包且已迁出的 3 篇旧路径不再出现。
  4. `python -X utf8 -I scripts/check_docs.py`（0 错）与 `--selftest` 全绿；`python -X utf8 -I scripts/board_check/check.py selftest` 全绿。
  5. 全仓活跃文件 grep 旧路径 `ideo-kernel/methods/(end-state-goal|risk-questions|sprint-map)\.md` 为 **`0` 命中**；三核心内核 grep `memory|wiki|rules-layer` 为 **`0` 命中**；`sprint-kernel/methods/` 恰好 3 篇纯原创 MIT 且均 `≤ 50` LF 行、零 `CC BY-NC-SA` 文件；`ideo-kernel/methods/` 保留 42 篇（38 Bootleg `Cleaned Transcription` `0 B` + 4 MIT），`ATTRIBUTION.md`、`README*.md:171`、`docs/glossary.md:3,5` 保持 `4 + 3 = 7` 篇原创 MIT 位置一致。
  6. 卫生与脱敏：全部未改动只读原文 `0 B` diff、新增 diff 脱敏扫描 `0` 命中、UTF-8 无 BOM 全 LF。
- **Outcome Done 与风险回标口径**：`ProductBacklog.md §1.3` 的 4 条 `Outcome Done` 属长期使用信号，本 Test 诚实记为「尚未观察」（不阻断本次 Test）；`§1.2` 的 3 条风险须逐条回标 `是 / 否 / 尚未观察` 且均不得为「否」。

阶段门（What → How）：`2026-12-12T10:41:02+08:00[Asia/Shanghai]` — PO SeaPawn 拍板收敛 `PBI-127` 终态（仅迁 3 篇原创 MIT、彻底剥离冲刺 HMW 耦合、取消复制 HMW 与专家会议），授权重组织本冲刺日志并放行 Sprint 37 Developer 按纯 Scrum 轻量要求重写 `## 3. How`（仅授权修改并提交本冲刺日志 `SprintBacklog.md`；**未授权** `Increment` 源码施工、合并、打标或推送）。放行当时 `§1.1` Sprint Goal 快照：「**冲刺专属方法归位与冲刺 HMW 剥离**：在 `sprint-kernel` 下建置专属 `methods/` 目录，将目标、风险问题与纯体验 Map 三篇原创 MIT 方法从 `ideo-kernel` 迁回，并彻底剥离 `sprint-map` 及冲刺流程与 HMW / PBI 表的耦合（`HMW` 留守 `ideo-kernel` 纯按需调用）；全仓旧路径清零、只读原典 `0 B` 且三核单向零反向引用——照着就能在冲刺 `Why` 与 `§2.1 Map` 就近取用专属方法，与 IDEO 探索工具箱边界清晰。」

## 3. How

### 规模复核与核心技术方案（纯 Scrum 轻量方案，够开工即止）

- **范围复核与 `Size` 确认**：已通读 `204381b` 重写后的 `## 1. Why`、`§2.1 Map` 与 `§2.2 Refinement`（对齐 `ProductBacklog.md` @ `666bc9a`）。砍去复制 HMW 与新增专家会议后，`sprint-kernel/` 零 `CC BY-NC-SA 4.0` 渗入、全仓零新写方法，改动完全确定，维持 **`Size: S`**（1 个施工会话一次闭环 + 1 次独立 `Sprint Test` 审阅收官；本节不再重复放 `Map` 或 `HMW`，亦不设旧 4 列 `Work item` 表）。
- **1. `sprint-kernel/methods/` 3 篇原创 MIT 迁入与 `sprint-map.md` 瘦身（纯 `CC BY-SA 4.0 + MIT`）**：
  - `end-state-goal.md`（`git mv` 迁入，`Why` + `Product Goal`，49 行 MIT）与 `risk-questions.md`（`git mv` 迁入，`Why`，45 行 MIT）：无旧 HMW 耦合，`:43` 同核 `methods/risk-questions.md` 原生直通，保留 `risk-questions.md:39` `### 2.2 Refinement` 提法。
  - `sprint-map.md`（`git mv` 迁入并瘦身，`What` `§2.1 Map`，目标 `40–44 ≤ 50` LF 行 MIT）：**彻底删除** `Purpose`、`Steps` 第 2 步、`Neutral Example` 与 `Use Notes` 中的 `how-might-we-questions.md`、`| HMW | PBI |` 两列表、`NEW` 占位及看板从 `§2.1` `PBI` 列抽取选目的旧绑定；收束为在 `### 2.1 Map` 按需绘制 5–15 步纯目标态端到端体验流 `flowchart TD`（人与 AI／系统参与者置顶、主干体验流居中、实现结果置底，受影响节点标签内按需标 `(PBI-xxx)`），示例仅留紧凑 `Bookmark Checker` `flowchart TD`，`:49` 跨核引用按 `Base directory` 改为 `../ideo-kernel/methods/journey-map.md`。
- **2. `ideo-kernel/methods/` 留守 HMW 清理与 Bootleg 跨核引用（38 篇 `Cleaned Transcription` 严守 `0 B`）**：
  - `how-might-we-questions.md`（留守原位，不复制）：顶部 2 行 `CC BY-NC-SA 4.0` 头与 `:14-23` `## Cleaned Transcription` **`0 B`**；`:12` `Use Before` 删去括号内 `(or pairing selected Sprint PBIs with problem angles in §2.1)`；`:28` `Use Notes` 整条删除 `In Sprint §2.1 Map, pair concise HMWs with selected PBI-xxx IDs in the | HMW | PBI | table (methods/sprint-map.md).`。
  - `point-of-view.md:32`：`methods/end-state-goal.md` → `../sprint-kernel/methods/end-state-goal.md`；`journey-map.md:32`：`methods/sprint-map.md` → `../sprint-kernel/methods/sprint-map.md`（两篇 `Cleaned Transcription` 均 `0 B`）。
- **3. 三核心内核 `SKILL.md` 布局与 DSH `< 8,192` cp 分片预算**：
  - `sprint-kernel/SKILL.md`：`:8,11` 顶部与导言点明本核含 `events/`、`Sprint Backlog` 原典与 `methods/` 3 篇作者原创 MIT 方法（不引入任何 d.school 许可声明）；在 `:59`（即 `:39-58` 3 行 SGEP 头与 2,501 字 `## Sprint Backlog` 只读内联摘录分隔线**之后**，摘录区 **`0 B`**）增设 `## Sprint Methods` 3 行目录表（`End-State Goal [Why]`、`Risk & Fear Questions [Why]`、`Sprint Map [What]`，声明用前通读全文）；`:67-68` 五阶段表更新为 `Why` 挂 `methods/end-state-goal.md` + `methods/risk-questions.md` + 按需 `../ideo-kernel/modes/empathize.md`，`What` 仅挂 `methods/sprint-map.md` + 按需 `../ideo-kernel/modes/define.md`（移除 `how-might-we-questions.md` 与配对 HMW 描述）。新增 3 行表约 `750–900` cp 落第 2 片（现 260 字符深路径 `6788 / 5759` cp），稳守 DSH **2 片** `< 8,192` cp。
  - `ideo-kernel/SKILL.md`：`:8,13,46` 方法总数 `45 → 42`（`38 of 42`，原创 MIT `7 → 4`）；`:19` `methods/risk-questions.md` → `../sprint-kernel/methods/risk-questions.md`（其余盲区自然直问措辞不动）；`:69` `How Might We Questions` 的 `Sprint Stage` 列由 `What, How` 改为 `—`（通用按需探索工具），`Trigger` 删去 `(or pair lightweight HMWs with Sprint PBIs in §2.1)`；删除 `:73-75` 已迁出 3 行（稳守 DSH **3 片** `< 8,192` cp）。
  - `scrum-kernel/SKILL.md:86,92`：3 处旧路径改指 `../sprint-kernel/methods/{end-state-goal,risk-questions}.md`（稳守 DSH **2 片** `< 8,192` cp）。三核顶层 `description` 与 `dsh/chunks.js` 短描述 `0 B` 免改，三核全文维持 `memory | wiki | rules-layer` **`0` 反向引用**。
- **4. 并行共用文件、`4 + 3 = 7` 位置校准与 `scripts/check_dsh.mjs` 子文件链接断言**：
  - **4 份共用 `memory/details/`（最小必要改动，优先合入 `main`）**：`goal-fixed.md:32`（1 处路径）与 `product-log.md:10`（2 处路径）改指 `../sprint-kernel/methods/...`；`refinement.md:3,11` 与 `sprint.md:19,20,30,31` 将 3 篇方法路径迁至 `../sprint-kernel/methods/...`，并同步去掉 `What` 必读与步骤中的 `../ideo-kernel/methods/how-might-we-questions.md` 及 `HMW | PBI` 表旧绑定（不动 `memory/SKILL.md:57`、`details/{board,flow-maps}.md`）。
  - **署名与双语位置校准（总数维持 7 篇原创 MIT = `4 + 3`）**：`ATTRIBUTION.md:5,44,64` 拆列 `ideo-kernel/methods/` 4 篇 + `sprint-kernel/methods/` 3 篇原创 MIT，并将 `ideo-kernel/methods/` 总数更新为 42 篇（`§3.2` Bootleg 位置保持仅在 `ideo-kernel/`）；`README.md:171`、`README.zh-CN.md:171` 与 `docs/glossary.md:3,5` 保持「7 份（seven / 七份）原创 MIT 方法」总数不变，仅将原单一路径 `ideo-kernel/methods/` 校准为分布在 `ideo-kernel/methods/` 与 `sprint-kernel/methods/`（严格不动 `docs/glossary.md:19,42`、`docs/quick-start*.md:53` 与 `How it differs` 表）。
  - **`scripts/check_dsh.mjs` 守卫补强**：在现有 `SKILL.md` 分片相对链接校验旁，增补递归扫描 `plugins/ideo-scrum/skills/*/**/*.md` 子文件内部具体相对 `.md/.html` 链接（按所属 `skills/<skill>/` `Base directory` 解析，断言 `parentHops <= 2` 且目标实存）。

### 够开工的首批执行步骤（待 `How → Increment` 放行后启动）

1. **迁入 3 篇方法并瘦身 `sprint-map.md`**：执行 `git mv` 将 `{end-state-goal,risk-questions,sprint-map}.md` 迁入 `plugins/ideo-scrum/skills/sprint-kernel/methods/`；完成 `sprint-map.md` 去 HMW 纯体验图瘦身（`≤ 50` LF 行，修 `:49` 跨核链）。
2. **清理留守 HMW 并更新三核心内核与跨核引用**：清理 `ideo-kernel/methods/how-might-we-questions.md:12,28` 旧 `§2.1` 注记，更新 `point-of-view.md:32`、`journey-map.md:32` 与 `{sprint,ideo,scrum}-kernel/SKILL.md`，核验 38 篇 Bootleg 原文区与 2,501 字 SGEP 内联摘录 `0 B` diff。
3. **同步共用文件、`4+3=7` 位置与 `check_dsh.mjs` 子文件断言**：更新 `memory/details/{goal-fixed,product-log,refinement,sprint}.md`、`ATTRIBUTION.md:5,44,64`、`README*.md:171`、`docs/glossary.md:3,5` 及 `scripts/check_dsh.mjs`。
4. **全套自检并提请独立 `Sprint Test`**：跑齐 `claude plugin validate --strict plugins/ideo-scrum`、`node --test scripts/check_dsh.mjs`、`npm pack --dry-run --json --ignore-scripts`、`python -X utf8 -I scripts/check_docs.py`（含 `--selftest`）、`board_check selftest`、旧路径／三核零反向引用／`sprint-kernel` 零 `CC BY-NC-SA` grep 与 3 篇 MIT `≤ 50` LF 行检查，结果记入 `## 4. Increment` 后停在 `阶段门（Increment → Test）` 回报 SM。

阶段门（How → Increment）：`2026-12-12T10:53:38+08:00[Asia/Shanghai]` — PO SeaPawn 显式放行进入 **`## 4. Increment`**，授权按上述 5 类 17 文件范围执行 `PBI-127` 施工、开发者自检（记入 `## 4. Increment`，不写正式 `## 5. Test`）及本分支本地 `commit`（**未授权**正式 `Test`、改版本 `0.8.2`、改 `AGENTS.md` / `CLAUDE.md`、`merge`、`tag`、`release` 或 `push`）。放行当时 `§1.1` Sprint Goal 快照：「**冲刺专属方法归位与冲刺 HMW 剥离**：在 `sprint-kernel` 下建置专属 `methods/` 目录，将目标、风险问题与纯体验 Map 三篇原创 MIT 方法从 `ideo-kernel` 迁回，并彻底剥离 `sprint-map` 及冲刺流程与 HMW / PBI 表的耦合（`HMW` 留守 `ideo-kernel` 纯按需调用）；全仓旧路径清零、只读原典 `0 B` 且三核单向零反向引用——照着就能在冲刺 `Why` 与 `§2.1 Map` 就近取用专属方法，与 IDEO 探索工具箱边界清晰。」

## 4. Increment

### 施工交付记录（`2026-12-12`，`PBI-127` · 5 类 17 文件，零计划外偏离）

1. **`sprint-kernel/methods/` 3 篇原创 MIT 方法归位与纯体验图瘦身（3 文件）**：
   - `git mv` 迁入 `plugins/ideo-scrum/skills/sprint-kernel/methods/{end-state-goal,risk-questions,sprint-map}.md`（旧目录对应文件已移除；`end-state-goal.md` `48` LF 行 / `3,531 B` 与 `risk-questions.md` `44` LF 行 / `3,539 B` 均为 `R100` `0 B` 正文无损平移）。
   - `sprint-map.md` 瘦身为 `44` LF 行（`2,873 B`，`≤ 50` LF 行），彻底移除 HMW 步骤、`| HMW | PBI |` 两列表、`NEW` 占位与看板抽取旧绑定，收敛为 `### 2.1 Map` 按需使用的 5–15 步纯目标态端到端体验流 `flowchart TD`（示例仅留紧凑 `Bookmark Checker` `flowchart TD`），跨核引用改为 `../ideo-kernel/methods/journey-map.md`。`sprint-kernel/` 全目录维持纯 `CC BY-SA 4.0 + MIT`，零 `CC BY-NC-SA 4.0` 文件或字样渗入。
2. **`ideo-kernel/methods/` 留守 HMW 清理与 Bootleg 跨核引用同步（3 文件，原文区 `0 B`）**：
   - `how-might-we-questions.md` 留守 `ideo-kernel/methods/`，仅清 `:12` `Use Before` 括号内冲刺 `§2.1` 尾巴并删 `:28` `Use Notes` 冲刺 `§2.1 Map` / `| HMW | PBI |` 整条注记；`point-of-view.md:32` 与 `journey-map.md:32` 跨核引用分别改为 `../sprint-kernel/methods/end-state-goal.md` 与 `../sprint-kernel/methods/sprint-map.md`。全部 38/38 篇 Bootleg 顶部 2 行许可头与 `## Cleaned Transcription` 逐字节 `0 B`（其中 35/38 篇整文件 `0 B`）。
3. **三核心内核 `SKILL.md` 同步（3 文件）**：
   - `sprint-kernel/SKILL.md`：`:8-9,:11` 涵盖 `methods/` 3 篇作者原创 MIT 方法；在 `:59`（即 `:39-58` 3 行 SGEP 头与 2,501 字 `## Sprint Backlog` 只读内联摘录分隔线之后，摘录区 `0 B`）新增 `## Sprint Methods` 3 行目录表；五阶段表 `Why` 挂 `methods/end-state-goal.md` + `methods/risk-questions.md` + `../ideo-kernel/modes/empathize.md`，`What` 仅挂 `methods/sprint-map.md` + `../ideo-kernel/modes/define.md`（移除 HMW）。
   - `ideo-kernel/SKILL.md`：`:8,13,46` 方法计数 `45 → 42`（`38 of 42`，本核原创 MIT `7 → 4`）；`:19` 改指 `../sprint-kernel/methods/risk-questions.md`；`:69` `How Might We Questions` 的 `Sprint Stage` 列由 `What, How` 改为 `—` 并删 `Trigger` 末尾 `§2.1` 括号；删除原 `:73-75` 已迁出 3 行。
   - `scrum-kernel/SKILL.md:86,92`：3 处旧路径改指 `../sprint-kernel/methods/{end-state-goal,risk-questions}.md`。
4. **4 份并行共用 `memory/details/`、`4+3=7` 署名／README 位置校准与 `check_dsh.mjs` 子文件断言（8 文件）**：
   - 最小化更新 `skills/memory/details/{goal-fixed,product-log,refinement,sprint}.md`（将 3 篇方法路径迁至 `../sprint-kernel/methods/...`，并在 `refinement.md:3,11` 与 `sprint.md:20,31` 移除 `What` 对 `how-might-we-questions.md` 与 `HMW | PBI` 表的旧绑定）。
   - 更新 `ATTRIBUTION.md:5,44,64`（拆列 `ideo-kernel/methods/` 4 篇 + `sprint-kernel/methods/` 3 篇共 7 篇原创 MIT，`ideo-kernel/methods/` 总数 42 篇，`§3.2` Bootleg 位置保持仅在 `ideo-kernel/`）及 `README.md:171`、`README.zh-CN.md:171`（七份原创方法位置校准为分布在 `ideo-kernel/methods/` 与 `sprint-kernel/methods/`；`docs/glossary.md` 按实核保持 `0 B`）。
   - 在 `scripts/check_dsh.mjs` 新增递归扫描 `plugins/ideo-scrum/skills/*/**/*.md` 子文件内部具体相对 `.md/.html` 链接（按所属 `skills/<skill>/` `Base directory` 解析，断言 `parentHops <= 2` 且目标实存）。

### 开发者自检证据（非正式 `Sprint Test`，正式 `## 5. Test` 待 SM 独立执行）

| 核验项 | 自检结果 |
| --- | --- |
| `claude plugin validate --strict plugins/ideo-scrum` | **PASS**（`✔ These checks found nothing to report` / `✔ Validation passed`） |
| `node --test scripts/check_dsh.mjs` | **13/13 PASS**（含 SGEP 2,501 字内联摘录逐字节一致；分片 `chunkLinks=116` + 新增子文件 `subdocLinks=152` 共 **268 处**具体相对链接 100% 实存且 `parentHops <= 2`；260 字符深路径 `rendered cp`：`ideo-kernel` `7656 / 7931 / 4940`、`scrum-kernel` `7121 / 7058`、`sprint-kernel` `6905 / 6518`、`memory` `5929 / 7339 / 2114`，全部 `< 8,192` cp） |
| `npm pack --dry-run --json --ignore-scripts` | **PASS**（`99` 文件，`211,043 B` / 解包 `594,424 B`，版本 `0.8.2`；`sprint-kernel/methods/` 3 篇完整入包，`ideo-kernel/methods/` 已迁出 3 篇 `0` 残留） |
| `check_docs.py` / `--selftest` / `board_check selftest` | `check_docs.py` **184 链 `errors: []`**；`check_docs.py --selftest` **19/19 ok**；`board_check/check.py selftest` **111/111 ok** |
| 旧路径、三核单向解耦与许可纯净度 | 全仓活跃文件扫描旧路径 `ideo-kernel/methods/{end-state-goal,risk-questions,sprint-map}.md` **`0` 命中**；三核心内核 `SKILL.md`、`sprint-kernel/methods/*.md` 与 `dsh/chunks.js` 短描述扫描 `memory \| wiki \| rules-layer` **`0` 命中**（三核全部子文件扫描 `../memory` / `../wiki` / `Memory` **`0` 命中**）；`sprint-kernel/**` 扫描 `BY-NC-SA` / `NonCommercial` **`0` 命中** |
| 只读 `0 B`、篇幅与 LF／脱敏卫生 | 对照基线 `b5e27f8`：38/38 篇 Bootleg 许可头与 `Cleaned Transcription` **`0 B`**（35/38 整篇 `0 B`）；`end-state-goal.md`（48 行）与 `risk-questions.md`（44 行）`R100` **`0 B`**，`sprint-map.md` **44 行**（全 `≤ 50` LF 行）；5 篇 `modes/`、SG2020、SGEP、4 `references/`、5 `events/`、4 `commands/`、3 `template/`、`hooks/`、`board/`、`docs/glossary.md`、`docs/quick-start*.md`、`docs/maintaining*.md`、`dsh/*`、`plugin.json`/`package.json`（`0.8.2`）、`AGENTS.md`/`CLAUDE.md` 全量 `git diff` **`0 B`**；全部 18 个改动文件 UTF-8 无 BOM、`0 CR`、零零宽字符、脱敏扫描 `0` 命中；双端承诺与风险 hook 注入完全同构 |

阶段门（Increment → Test）：`2026-12-12T10:55:18+08:00[Asia/Shanghai]` — PO SeaPawn 预先授权 Sprint 37 完成 `Increment` 后直接由 SM 推进独立 `## 5. Test`，并在 `Review / Retro` 及合入 `main` 前向 PO 完整汇报。放行当时 `§1.1` Sprint Goal 快照：「**冲刺专属方法归位与冲刺 HMW 剥离**：在 `sprint-kernel` 下建置专属 `methods/` 目录，将目标、风险问题与纯体验 Map 三篇原创 MIT 方法从 `ideo-kernel` 迁回，并彻底剥离 `sprint-map` 及冲刺流程与 HMW / PBI 表的耦合（`HMW` 留守 `ideo-kernel` 纯按需调用）；全仓旧路径清零、只读原典 `0 B` 且三核单向零反向引用——照着就能在冲刺 `Why` 与 `§2.1 Map` 就近取用专属方法，与 IDEO 探索工具箱边界清晰。」

## 5. Test

### 独立核验总结论：**PASS**（证据基准提交：`ddb413d` · `b5e27f8..ddb413d`，SM 非施工者主审 + 双独立只读子代理）

#### 1. 门禁通过线新鲜证据（SM 在 worktree `ddb413d` 独立重跑）

| # | 门禁项（`§2.2` 通过线） | 实测结果（基准 `ddb413d`） | 判定 |
| --- | --- | --- | --- |
| 1 | `claude plugin validate --strict plugins/ideo-scrum` + `plugin-dev:plugin-validator`（显式 `model: haiku`） | `--strict` **`Validation passed`**（2 hooks / 4 skills / 4 commands）；`plugin-dev:plugin-validator`（`haiku`）**PASS（0 阻塞 / 0 警告）**，4 份 `SKILL.md` description 分别为 `894 / 935 / 909 / 353` ≤ 1024 字符 | PASS |
| 2 | `node --test scripts/check_dsh.mjs` | **13/13 PASS**（覆盖 `SKILL.md` `116` + 新增子文件 `152` 共 **268 处**相对链接实存且 `parentHops <= 2`、SGEP 2,501 字内联摘录逐字节一致、260 字符深路径 `sprint-kernel` 2 片 / `ideo-kernel` 3 片 / `scrum-kernel` 2 片 / `memory` 3 片全 `< 8,192` cp） | PASS |
| 3 | `npm pack --dry-run --json --ignore-scripts` | **99 文件**、`211,230 B`、版本 `0.8.2`；`sprint-kernel/methods/` 3 篇完整入包，旧路径 `ideo-kernel/methods/{end-state-goal,risk-questions,sprint-map}.md` `0` 残留 | PASS |
| 4 | `check_docs.py`（含 `--selftest`）与 `board_check selftest` | `check_docs.py` **184 链 `errors: []`**；`--selftest` **19/19 ok**；`board_check/check.py selftest` **111/111 ok** | PASS |
| 5 | 旧路径清零、三核单向解耦、方法数与许可纯净度 | 全仓活跃文件旧路径 **`0` 命中**；三核心内核 `memory \| rules-layer \| skills/wiki \| ideo-scrum:wiki \| ../memory \| ../wiki` **`0` 命中**；`sprint-kernel/methods/` 恰好 3 篇 MIT（`end-state-goal.md` `48` 行、`risk-questions.md` `44` 行、`sprint-map.md` `44` 行，全 `≤ 50` LF 行），`sprint-kernel/**` 零 `BY-NC-SA` / `Cleaned Transcription`；`ideo-kernel/methods/` 42 篇（**38/38** Bootleg `Cleaned Transcription` 相对 `b5e27f8` 逐字节 **`0 B`**）；`ATTRIBUTION.md` 与双语 `README*.md:171` 校准 `4 + 3 = 7` 篇原创 MIT | PASS |
| 6 | 卫生、禁碰文件与双端 hook | `sh -n commitments.sh` **OK**；双端 hook 同构 **`true`（`843` 字）**；全部 18 个改动文件 UTF-8 无 BOM、`0 CR`、脱敏扫描 **`0` 命中**；版本 `0.8.2`、`AGENTS.md` / `CLAUDE.md`、3 模板、4 命令、`hooks/`、`dsh/*`、`docs/glossary.md`、5 篇 `modes/`、SG2020/SGEP 全量 `0 B` | PASS |

#### 2. 独立只读 diff 复核子代理结论（`Explore`，基准 `b5e27f8..ddb413d`）

- **总体结论**：**PASS（0 阻塞项）**。核实变更严格限于 `PBI-127`、`sprint-map.md`（44 LF 行）瘦身清晰且零旧 HMW／看板绑定残留、38/38 篇 Bootleg 原文区 `0 B`、SGEP 2,501 字摘录 `0 B`、`docs/glossary.md:3,5` 未写死目录名保持 `0 B` 正确。
- **非阻塞小项（不阻断本期合入，记备后续顺手收口）**：
  - **`N1`**：`scripts/check_dsh.mjs:258,265,266` 子文件扫描可改 `readdirSync` 遍历（替代硬编码 `.filter(existsSync)`）、`parentHops` 统计全路径 `..`、清 `:265` 不可达 `rel.includes('<')`（建议在 Sprint 36 第 3 棒改 `check_dsh.mjs` 时一并收口）。
  - **`N2`**：`ideo-kernel/SKILL.md:56` `Journey Map` 括号 `(unlike Sprint Map, which sketches target Sprint scope)` 可润色对齐 `target Sprint experience flow`（非错误，记留痕）。
- **跨冲刺留痕（按分工由 Sprint 36 合入 `main` 后收口的 5 处旧 HMW/表位，非本期缺陷）**：`skills/memory/SKILL.md:57`、`details/board.md:19`、`details/flow-maps.md:33`、`template/sprint-backlog-template.md:27,34-35`、`docs/glossary.md:19`。

#### 3. DoD（`../ProductBacklog.md §1.3`）、AC 与 `§1.2` 风险回标

- **Output Done（4/4 满足）**：① 源文忠实与授权合规（PASS：38/38 Bootleg `0 B`、SGEP 摘录 `0 B`、`sprint-kernel/` 零 `BY-NC-SA`、`ATTRIBUTION.md` 同步）；② 自足、无死链与旧值（PASS：268 相对链接 + 184 文档链 + 活跃旧路径 0 命中）；③ 双端共正文且校验通过（PASS：`--strict` + `plugin-validator` 0/0 + `check_dsh.mjs` 13/13）；④ 日志看板同步、零泄密（PASS：版本 `0.8.2` 一致、脱敏 0 命中、无原型混入；产品日志与看板归档刷新留待 PO 确认 Review 后收官提交）。
- **Outcome Done（4/4 诚实标「尚未观察」）**：跨项目日常长期使用信号，本期不伪证、不阻断本次 Test。
- **`PBI-127` AC**：3 项全满足（3 篇原创 MIT 归位且不复制 HMW／不增专家会议、`sprint-map.md` 瘦身纯体验流 + 留守 HMW 清旧注记、全仓旧路径清零与 `check_dsh.mjs` 子文件断言）。
- **`§1.2` 风险逐条回标（3/3 为「是」，0 项「否」）**：
  1. `剥离冲刺 HMW 耦合时误改 Bootleg 原文或残留旧表说法` → **是**（`sprint-map.md` 44 行零旧绑定、38/38 Bootleg `Cleaned Transcription` `0 B`、`sprint-kernel/` 零 `BY-NC-SA`）。
  2. `迁移 3 篇方法后残留旧路径死链或破坏三核单向解耦` → **是**（全仓活跃旧路径 `0` 命中、268 相对链接 100% 实存、三核 `0` 规约反向引用）。
  3. `与并行 Sprint 36 共用文件冲突或破坏双端校验` → **是**（`--strict` / `plugin-validator (haiku)` 0/0 / `check_dsh.mjs` 13/13 / `check_docs.py` 全绿；仅最小化触碰 4 份 `memory/details/` 与 `ATTRIBUTION.md`，可干净优先合入 `main` 供 Sprint 36 同步）。

阶段门（Test → Close / Review）：Pending — SM 独立 Test 全绿通过，停在 Review / Retro 与合入 `main` 前待 PO SeaPawn 审定拍板。
