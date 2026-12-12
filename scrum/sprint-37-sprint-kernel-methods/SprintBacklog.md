# Sprint Backlog — Sprint 37 (sprint-kernel-methods)

> Started: 2026-12-12 | Branch: claude/sprint-37-sprint-kernel-methods-5b7529 | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 37 Developer
> Now: Why 与 What（Refinement）已由 PO 确认收口，已放行进入 ## 3. How（交由 Sprint 37 Developer 估 Size 并自主落盘 How）
> Waiting for PO: 待 Sprint 37 Developer 完成 ## 3. How 后审定并决定 How → Increment 放行

## 1. Why

### 1.1 Sprint Goal

| 承诺 | **冲刺专属方法归位与专家／PO 会议补齐**：在 `sprint-kernel` 下建置专属 `methods/` 目录，把冲刺用的目标、风险问题、Map 三篇原创方法从 `ideo-kernel` 迁回并就近复制 HMW，新增面向 `Refinement（What）` 阶段的原创「专家／PO 会议」方法；全仓旧路径清零且许可与三核单向依赖零破坏——照着就能在冲刺各阶段直接取用对应方法，与 IDEO 探索工具箱边界清晰。 |
| --- | --- |

本期为独立并行单条小冲刺，仅承接 `PBI-127`（不动并行 Sprint 36 的 `PBI-116 / 125 / 126`）；与 Sprint 36 共用 `plugins/ideo-scrum/skills/memory/details/{sprint,refinement,product-log,goal-fixed}.md`、`ATTRIBUTION.md`（及潜在 `scripts/check_dsh.mjs`），计划优先完成并合入 `main` 供 Sprint 36 同步。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 复制 HMW 或重写专家会议触碰第三方许可与只读红线 | `sprint-kernel/methods/how-might-we-questions.md` 是否完整保留 d.school `CC BY-NC-SA 4.0` 两行文件头并在 `ATTRIBUTION.md` 与 `sprint-kernel/SKILL.md` 同步登记；`ideo-kernel` 原 Bootleg 副本的 `Cleaned Transcription`（含 `point-of-view`、`journey-map`、`how-might-we-questions`）是否严格保持 `0 B`；新增「专家／PO 会议」是否纯原创 MIT（`≤ 50` 行、零商业书摘录）？ |
| 迁移 3 篇方法后残留旧路径死链或破坏三核单向解耦 | 全仓活跃文件（`sprint-kernel`、`scrum-kernel`、`ideo-kernel`、`ideo-kernel/methods/` 跨引、`memory/details/`、`ATTRIBUTION.md`）对旧 `ideo-kernel/methods/{end-state-goal,risk-questions,sprint-map}.md` 路径的引用是否清零，且三核心内核对 `memory / wiki / rules-layer` 仍保持 `0` 反向引用？ |
| 与并行 Sprint 36 共用文件冲突或破坏双端校验 | Sprint 37 优先合入 `main` 后，`claude plugin validate --strict`、`plugin-validator`（`haiku`）、`check_dsh.mjs`（含 `< 8,192` cp 分片与描述预算）与 `check_docs.py` 是否全绿，且共用文件能干净合入供 Sprint 36 同步？ |

开期授权（`2026-12-12T09:55:39+08:00[Asia/Shanghai]`，并含 `09:58:10+08:00` 阶段映射对齐叮嘱）：PO SeaPawn 确认 `PBI-127` 独立开并行单条冲刺 **Sprint 37**（`b5e27f8` 已入 `ProductBacklog.md`），定案上述 `§1.1 Sprint Goal`（明确写为 `Refinement（What）`）与 `§1.2` 3 条风险，授权在独立工作树启动 Sprint 37 Developer，并明确要求同步按 Sprint 36 新口径修正方法阶段归属（`Map` 与 `HMW` 归 `How`、`Refinement（What）` 不再挂 `Map` 与 `HMW` 而改挂「专家／PO 会议」）。定标当时 `§1.1` Sprint Goal 快照：「**冲刺专属方法归位与专家／PO 会议补齐**：在 `sprint-kernel` 下建置专属 `methods/` 目录，把冲刺用的目标、风险问题、Map 三篇原创方法从 `ideo-kernel` 迁回并就近复制 HMW，新增面向 `Refinement（What）` 阶段的原创「专家／PO 会议」方法；全仓旧路径清零且许可与三核单向依赖零破坏——照着就能在冲刺各阶段直接取用对应方法，与 IDEO 探索工具箱边界清晰。」

## 2. What

<!-- 本期沿用 PO 2026-12-12 新结构：What 收敛为单节 Refinement（不含 Map 与 HMW；Map 与挂在 Map 上的 HMW 移入 ## 3. How 由 Developer 按需自主落盘）。 -->

### Refinement

按 **Scrum 原典 Refinement（SGEP v2026.1）** 在本节定清唯一选中条目 `PBI-127` 的范围、Outcome Criteria、Acceptance Criteria、5 篇方法归属与许可矩阵、红线及正式 Test 通过线。条目 **`Size`（依 SGEP 专属 Developer 评估）** 由 Sprint 37 Developer 接手 `## 3. How` 时补填并复核范围无歧义；**不在本节预写 `How` 实现方案**。

#### 本期选中条目、Outcome Criteria 与 Acceptance Criteria（Forecast，来源 `../ProductBacklog.md` `§3.1`）

| PBI | 主题 | Size（待 Dev 估） | Outcome Criteria（价值意图） | Acceptance Criteria（条目级产出标准，不重复产品级 DoD） |
| --- | --- | --- | --- | --- |
| `PBI-127` | `sprint-kernel` 方法库建置（迁移冲刺专属方法、复制 HMW 与新增专家／PO 会议） | 待估 | 在冲刺各阶段可直接从 `sprint-kernel/methods/` 取用对应方法（`Why` 目标与风险问题、`Refinement（What）` 专家／PO 会议、`How` Map 与 HMW），与 `ideo-kernel` 通用探索工具箱边界清晰且全仓零死链、零许可违规 | ① 在 `plugins/ideo-scrum/skills/sprint-kernel/methods/` 建齐 5 篇方法：迁入 3 篇原创 MIT（`end-state-goal.md`、`risk-questions.md`、`sprint-map.md`，并同步从 `ideo-kernel/methods/` 移除）、就近复制 1 篇 HMW（`how-might-we-questions.md`，完整保留 d.school Bootleg `CC BY-NC-SA 4.0` 两行文件头与 `Cleaned Transcription` 原文）、新增 1 篇纯原创 MIT（`≤ 50` LF 行、零商业书摘录）的「专家／PO 会议」方法对应 `Refinement（What）` 阶段；② 严格对齐 Sprint 36 新阶段归属：`Why` 挂 `end-state-goal` / `risk-questions`、`Refinement（What）` **不再挂 `Map` 与 `HMW`** 改为挂「专家／PO 会议」、`How` 归入 `sprint-map` 与复制版 `how-might-we-questions`（且 `HMW` 挂在 `Map` 节点／脉络上，不再挂 PBI），同步修正 `sprint-map.md`、`risk-questions.md`（去掉旧 `§2.2` 子编号引用）、两处 `how-might-we-questions.md` 的 `Use Before`/`Use Notes`、`sprint-kernel/SKILL.md` 五阶段表、`ideo-kernel/SKILL.md` 目录与 `Use Protocol` 及相关 `memory/details/` 的旧归类；③ 全仓活跃文件对旧 `ideo-kernel/methods/{end-state-goal,risk-questions,sprint-map}.md` 路径引用清零（`scrum-kernel/SKILL.md`、`ideo-kernel/methods/{point-of-view,journey-map}.md` 跨引、`memory/details/{sprint,refinement,product-log,goal-fixed}.md` 等均用合法相对路径），且同步登记 `ATTRIBUTION.md` 与 `sprint-kernel/SKILL.md` 顶部许可头 |

#### `sprint-kernel/methods/` 5 篇方法归属与许可矩阵（已定口径）

| 方法 | 操作 | 对应冲刺阶段 | 许可与长度约束 | 特殊对齐要求 |
| --- | --- | --- | --- | --- |
| `end-state-goal.md` | 从 `ideo-kernel/methods/` 迁入 | `Why`（兼服务 `Product Goal`） | 原创 MIT，`≤ 50` LF 行 | `scrum-kernel/SKILL.md` 同步改指 `../sprint-kernel/methods/end-state-goal.md` |
| `risk-questions.md` | 从 `ideo-kernel/methods/` 迁入 | `Why` | 原创 MIT，`≤ 50` LF 行 | 校准行 39 旧 `### 2.2 Refinement` 提法以对齐单节 `## 2. What`；`ideo-kernel/SKILL.md` 行 19 同步改路径 |
| 新增「专家／PO 会议」（文件名由 Dev 在 `How` 拟定） | 新建 | `Refinement（What）` | **纯原创 MIT，`≤ 50` LF 行**，严禁任何 Knapp 商业书摘录 | 类比设计冲刺专家会议与冲刺 PO 会议：聚焦 `Refinement（What）` 向 PO／领域专家集中补盲区、澄清约束与品味、收敛 Outcome/AC；同步核对 `ideo-kernel/SKILL.md` 行 19 措辞不互相打架 |
| `sprint-map.md` | 从 `ideo-kernel/methods/` 迁入并改写阶段定位 | `How` | 原创 MIT，`≤ 50` LF 行 | 改写旧 `§2.1 Map` / `| HMW | PBI |` / 看板抽取说明，改为 `## 3. How` 下 `Map` 与挂在 `Map` 上的 `HMW`；跨引 `journey-map.md` 改为 `../ideo-kernel/methods/journey-map.md` |
| `how-might-we-questions.md` | 复制自 `ideo-kernel/methods/` | `How`（在 `sprint-kernel` 就近配 `Map`） | **d.school Bootleg `CC BY-NC-SA 4.0`** | 完整保留顶部 2 行 `> Source:` / `> License:` 与 `Cleaned Transcription` 原文（与 `ideo-kernel` 副本 `0 B` 差）；同步登记 `ATTRIBUTION.md` `§3.2` 与 `sprint-kernel/SKILL.md` 头；两副本仅在 `Use Before`/`Use Notes` 清理旧 `§2.1 Map` / `| HMW | PBI |` 说法 |

#### 范围边界、并行护栏与只读红线

- **明确不在本期**：不动 Sprint 36 的 3 条 PBI（`PBI-116` 3 命令重写、`PBI-125` 伴生插件拆包与只读 `stakeholder` Agent、`PBI-126` 3 份日志模板正文与 `board_check/check.py` 及 `wiki-raw/`）；不动 `scrum/documents/feedback/`；不动历史归档日志（`scrum/documents/sprint/`、`CHANGELOG.md`）。
- **与 Sprint 36 的并行共用文件**：`plugins/ideo-scrum/skills/memory/details/{sprint,refinement,product-log,goal-fixed}.md`、`ATTRIBUTION.md`（及潜在 `scripts/check_dsh.mjs`）。Sprint 37 仅做与 `PBI-127` 相关的路径与阶段归类最小必要更新，完成后**优先合入 `main`**，供 Sprint 36 合并同步。
- **不可破红线**：
  1. `ideo-kernel/methods/` 中全部 38 篇 Bootleg 的 `Cleaned Transcription`（特别是更新跨引的 `point-of-view.md`、`journey-map.md`、`how-might-we-questions.md`）、5 篇 `modes/*.md`、SG2020 与 SGEP 2026.1 摘录（含 `sprint-kernel/SKILL.md` 内联 2,501 字 `## Sprint Backlog` 与 3 行 CC BY-SA 4.0 头）保持 **`0 B` 改动**。
  2. 三核心内核（`ideo-kernel`、`scrum-kernel`、`sprint-kernel` 及 `dsh/chunks.js` 短描述）保持 `memory / wiki / rules-layer` **零反向引用**。
  3. 严禁抄录商业书籍（含 Sprint 28 已清退的 Knapp《Sprint》摘录）。
  4. 未经 PO 直接授权，不改版本号（保持 `0.8.2`）、不改 `AGENTS.md` / `CLAUDE.md`、不执行 `merge` / `tag` / `release` / `push`。
- **交由 Developer 在 `## 3. How` 自主决定的技术输入**：
  1. 新增「专家／PO 会议」的 kebab-case 文件名、结构设计与 neutral example（须守原创 MIT、`≤ 50` LF 行、通用 `UTC` 时区）；
  2. `sprint-kernel/SKILL.md` 新增 `methods/` 索引与五阶段表排布，确认 DSH `chunks.js` `< 8,192` cp 分片与 ≤500/1024 描述预算不破线；
  3. `ideo-kernel/SKILL.md` 42 篇目录、`how-might-we-questions.md` 两副本 `Use Before`/`Use Notes` 分工，以及是否需补加 `scripts/check_dsh.mjs` 断言；
  4. `PBI-127` 的 `Size` 评估。

#### DoD 链接、核验重点与正式 `Sprint Test` 通过线

- **DoD 基线**：完整适用 [ProductBacklog.md](../ProductBacklog.md)（`§1.3` Definition of Done，不弱化任何标准）。**正式 `## 5. Test` 须由非施工者（SM 主审 + `plugin-dev:plugin-validator` 显式派发 `model: haiku` + 独立只读复核）独立执行**。
- **必须新鲜证据的门禁通过线**：
  1. `claude plugin validate --strict plugins/ideo-scrum` PASS；`plugin-dev:plugin-validator`（显式 `model: haiku`，0 阻塞 / 0 警告）。
  2. `node --test scripts/check_dsh.mjs` 全绿（覆盖全部相对 `.md` 路径校验、`sprint-kernel` 内联 SGEP 摘录逐字节一致、`< 8,192` cp 分片与描述预算）。
  3. `npm pack --dry-run --json --ignore-scripts` 核实 `sprint-kernel/methods/` 5 篇方法完整入包且已迁出的 3 篇旧路径不再出现。
  4. `python -X utf8 -I scripts/check_docs.py`（0 错）与 `--selftest` 全绿；`python -X utf8 -I scripts/board_check/check.py selftest` 全绿。
  5. 全仓活跃文件 grep 旧路径 `ideo-kernel/methods/(end-state-goal|risk-questions|sprint-map)\.md` 为 **`0` 命中**；三核心内核 grep `memory|wiki|rules-layer` 为 **`0` 命中**；`sprint-kernel/methods/` 中 4 篇 MIT 均 `≤ 50` LF 行、复制版 `how-might-we-questions.md` 与 `ideo-kernel` 原版 `Cleaned Transcription` `0 B` 差且 2 行 CC BY-NC-SA 头完整、`ATTRIBUTION.md` 与 `sprint-kernel/SKILL.md` 头一致。
  6. 卫生与脱敏：全部未改动只读原文 `0 B` diff、新增 diff 脱敏扫描 `0` 命中、UTF-8 无 BOM 全 LF。
- **Outcome Done 与风险回标口径**：`ProductBacklog.md §1.3` 的 4 条 `Outcome Done` 属长期使用信号，本 Test 诚实记为「尚未观察」（不阻断本次 Test）；`§1.2` 的 3 条风险须逐条回标 `是 / 否 / 尚未观察` 且均不得为「否」。

`What → How` 阶段门放行记录（`2026-12-12T10:01:25+08:00[Asia/Shanghai]`）：PO SeaPawn 授权完成 Sprint 37 `## 2. What`（Refinement）并放行进入 **`## 3. How`**，交由 Sprint 37 Developer 评估 `PBI-127` `Size`、复核范围并自主落盘 `## 3. How`（仅授权修改并提交本冲刺日志 `SprintBacklog.md`；**未授权** `Increment` 源码施工、合并、打标或推送）。放行当时 `§1.1` Sprint Goal 快照：「**冲刺专属方法归位与专家／PO 会议补齐**：在 `sprint-kernel` 下建置专属 `methods/` 目录，把冲刺用的目标、风险问题、Map 三篇原创方法从 `ideo-kernel` 迁回并就近复制 HMW，新增面向 `Refinement（What）` 阶段的原创「专家／PO 会议」方法；全仓旧路径清零且许可与三核单向依赖零破坏——照着就能在冲刺各阶段直接取用对应方法，与 IDEO 探索工具箱边界清晰。」

## 3. How

<!-- 已由 PO 于 2026-12-12T10:01:25+08:00[Asia/Shanghai] 放行进入 How，由 Sprint 37 Developer 按 Scrum「够开工即止」与 Developer 自主性要求落盘（单条小冲刺保持紧凑）：
     - 本期不再沿用旧模板的 `# | Work item | Output | Done when` 固定表；
     - `Map` 与挂在 `Map` 上的 `HMW`（不挂 PBI）归入本节按需落盘，结合 5 篇方法落点／命名／许可登记／全仓跨引替换计划与够开工的首批行动即可（执行中可随认知修订）；
     - 补填 `## 2. What` Forecast 表的 `PBI-127` `Size`，若有不清或可行性风险一并标注；完成后停在 `How → Increment` 门禁等待 PO 拍板。 -->

## 4. Increment

<!-- 施工期间运行记录、认知修订、跨会话交接状态与阶段门决策。 -->

## 5. Test

<!-- 正式独立核验、Output Done 与 AC 证据、Outcome 信号、§1.2 风险回标与收官决定。 -->
