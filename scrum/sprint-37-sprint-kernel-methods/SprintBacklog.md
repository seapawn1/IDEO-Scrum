# Sprint Backlog — Sprint 37 (sprint-kernel-methods)

> Started: 2026-12-12 | Branch: claude/sprint-37-sprint-kernel-methods-5b7529 | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 37 Developer
> Now: 已按 PO 2026-12-12T10:41 终态定案重写 ## 1. Why 与 ## 2. What（仅迁 3 篇原创 MIT 方法、彻底剥离冲刺 HMW 耦合、取消复制 HMW 与专家会议），放行 Sprint 37 Developer 按纯 Scrum 轻量要求重写 ## 3. How
> Waiting for PO: 待 Sprint 37 Developer 重写完成 ## 3. How 后汇总呈报，由 PO 审定并决定 How → Increment 放行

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
| `PBI-127` | `sprint-kernel` 方法库建置（迁入 3 篇原创 MIT 冲刺方法并剥离冲刺 HMW 耦合） | 待 Dev 复核 | 在冲刺 `Why` 与 `§2.1 Map` 可直接从 `sprint-kernel/methods/` 取用 3 篇专属原创方法，冲刺与 HMW / PBI 表彻底解耦，与 `ideo-kernel` 42 篇通用探索工具箱边界清晰且全仓零死链、零许可渗入 | ① 在 `plugins/ideo-scrum/skills/sprint-kernel/methods/` 迁入 3 篇原创 MIT 方法（`end-state-goal.md`、`risk-questions.md`、`sprint-map.md`，并从 `ideo-kernel/methods/` 移除；**不复制 `how-might-we-questions.md`，不新增专家会议方法**；`sprint-kernel/` 保持纯 `CC BY-SA 4.0 + MIT`，零 `CC BY-NC-SA 4.0` 渗入）；② `sprint-map.md` 瘦身为 `§2.1 Map` 纯目标态体验图方法（`≤ 50` LF 行，彻底删除 HMW 步骤、`\| HMW \| PBI \|` 表与看板抽取绑定，跨引 `journey-map.md` 改 `../ideo-kernel/methods/journey-map.md`）；`ideo-kernel/methods/how-might-we-questions.md` 留守 `ideo-kernel`，仅清理其 `Use Before`/`Use Notes` 中关于冲刺 `§2.1` 与 `\| HMW \| PBI \|` 的旧注记（`Cleaned Transcription` 保持 `0 B`）；③ 同步更新 `sprint-kernel/SKILL.md`（新增 3 篇 `## Sprint Methods` 表置于 2,501 字只读 `## Sprint Backlog` 摘录之后，五阶段表 `Why` 挂 `end-state-goal` + `risk-questions`、`What` 仅挂 `methods/sprint-map.md` + `../ideo-kernel/modes/define.md` 且移除 HMW）、`ideo-kernel/SKILL.md`（收为 42 篇：38 Bootleg + 4 MIT，更新行 19 路径、移出 3 行、清 `HMW` 行旧 `§2.1` 尾巴且 `Sprint Stage` 设为 `—` 或纯按需）、`scrum-kernel/SKILL.md`、`ideo-kernel/methods/{point-of-view,journey-map}.md` 跨引、共用 `memory/details/{goal-fixed,product-log,refinement,sprint}.md`、`ATTRIBUTION.md`、`README*.md:171` / `docs/glossary.md:3,5`（总数仍为 7 篇原创 MIT，位置校准为 `ideo-kernel` 4 篇 + `sprint-kernel` 3 篇），全仓活跃文件旧路径清零并补齐 `scripts/check_dsh.mjs` 子文件相对链接校验 |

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

<!-- 已由 PO 于 2026-12-12T10:41:02+08:00[Asia/Shanghai] 放行按收敛后的 3 篇方案重写 ## 3. How（纯 Scrum 轻量方案）：
     - 本节不再放 Map 与 HMW（Map 已归 §2.1，冲刺 HMW 已彻底删除），不再沿用旧 4 列 Work item 固定表；
     - 去掉已取消的 expert-po-session.md 与复制版 HMW，复核 PBI-127 的 Size，精简给出 3 篇迁入与 sprint-map.md 瘦身、how-might-we-questions.md 留守清旧注记、三核 SKILL.md 与 4 份共用 memory/details/ 同步、ATTRIBUTION / README / glossary 4+3=7 位置校准、check_dsh.mjs 子文件链接断言与够开工的首批步骤；
     - 完成后仅提交 SprintBacklog.md，停在阶段门（How → Increment）向 SM 回报呈 PO。 -->

## 4. Increment

<!-- 施工期间运行记录、认知修订、跨会话交接状态与阶段门决策。 -->

## 5. Test

<!-- 正式独立核验、Output Done 与 AC 证据、Outcome 信号、§1.2 风险回标与收官决定。 -->
