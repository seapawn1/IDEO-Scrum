# Sprint Backlog — Sprint 37 (sprint-kernel-methods)

> Started: 2026-12-12 | Branch: claude/sprint-37-sprint-kernel-methods-5b7529 | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 37 Developer
> Now: ## 3. How 轻量方案与 PBI-127 Size: S 已由 Sprint 37 Developer 落盘提交，停在 How → Increment 阶段门禁等待 PO 审定放行
> Waiting for PO: 审定 ## 3. How（含新增专家／PO 会议方法 `expert-po-session.md` 命名与骨架、Map+HMW 及跨引清零方案）并决定 How → Increment 放行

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
| `PBI-127` | `sprint-kernel` 方法库建置（迁移冲刺专属方法、复制 HMW 与新增专家／PO 会议） | S | 在冲刺各阶段可直接从 `sprint-kernel/methods/` 取用对应方法（`Why` 目标与风险问题、`Refinement（What）` 专家／PO 会议、`How` Map 与 HMW），与 `ideo-kernel` 通用探索工具箱边界清晰且全仓零死链、零许可违规 | ① 在 `plugins/ideo-scrum/skills/sprint-kernel/methods/` 建齐 5 篇方法：迁入 3 篇原创 MIT（`end-state-goal.md`、`risk-questions.md`、`sprint-map.md`，并同步从 `ideo-kernel/methods/` 移除）、就近复制 1 篇 HMW（`how-might-we-questions.md`，完整保留 d.school Bootleg `CC BY-NC-SA 4.0` 两行文件头与 `Cleaned Transcription` 原文）、新增 1 篇纯原创 MIT（`≤ 50` LF 行、零商业书摘录）的「专家／PO 会议」方法对应 `Refinement（What）` 阶段；② 严格对齐 Sprint 36 新阶段归属：`Why` 挂 `end-state-goal` / `risk-questions`、`Refinement（What）` **不再挂 `Map` 与 `HMW`** 改为挂「专家／PO 会议」、`How` 归入 `sprint-map` 与复制版 `how-might-we-questions`（且 `HMW` 挂在 `Map` 节点／脉络上，不再挂 PBI），同步修正 `sprint-map.md`、`risk-questions.md`（去掉旧 `§2.2` 子编号引用）、两处 `how-might-we-questions.md` 的 `Use Before`/`Use Notes`、`sprint-kernel/SKILL.md` 五阶段表、`ideo-kernel/SKILL.md` 目录与 `Use Protocol` 及相关 `memory/details/` 的旧归类；③ 全仓活跃文件对旧 `ideo-kernel/methods/{end-state-goal,risk-questions,sprint-map}.md` 路径引用清零（`scrum-kernel/SKILL.md`、`ideo-kernel/methods/{point-of-view,journey-map}.md` 跨引、`memory/details/{sprint,refinement,product-log,goal-fixed}.md` 等均用合法相对路径），且同步登记 `ATTRIBUTION.md` 与 `sprint-kernel/SKILL.md` 顶部许可头 |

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

### 目标态 Map 与挂在 Map 上的 HMW

```mermaid
flowchart TD
    PO(["PO / 领域专家（人）"])
    AI(["AI 角色会话（SM / Dev / 子代理）"])

    S1["1. 加载三核心内核（单向零规约反向引用）与可选规约层"]
    S2["2. Why：读取 sprint-kernel/methods/{end-state-goal,risk-questions}.md 定目标与风险问题"]
    S3["3. Refinement（What）：按需读取 sprint-kernel/methods/expert-po-session.md 集中补盲区、定 AC 与规模"]
    S4["4. How：按需读取 sprint-kernel/methods/{sprint-map,how-might-we-questions}.md 画目标流并在 Map 脉络上挂 HMW"]
    S5["5. 按需探索：跨核调用 ideo-kernel（5 模式 + 42 篇通用探索方法：38 Bootleg + 4 MIT）做田野、构思发散与低保真原型"]
    S6["6. 双端分发与门禁校验（CC --strict / DSH <8192 cp 分片与子文件相对链接校验 / ATTRIBUTION 与双语文档一致）"]
    E(["冲刺各阶段就近直取专属方法，与 IDEO 通用探索工具箱边界清晰且零死链、零许可违规"])

    PO --> S2
    PO --> S3
    AI --> S1 --> S2 --> S3 --> S4 --> S6 --> E
    S2 -. "用户痛点未明" .-> S5
    S4 -. "多路线发散 / 原型试错" .-> S5
    S5 -. "探索结论回流拍板" .-> S3
    S5 -. "候选方案回流收敛" .-> S4
```

| Map 节点／脉络 | HMW（挂在 Map 上，不挂 PBI） |
| --- | --- |
| `S3`（`Refinement (What)` 补盲区） | 我们如何能在精化阶段帮 AI 先穷尽仓内事实、再用一轮结构化提问向 PO／领域专家补齐约束与品味，既不写成商业书流程也不和 `ideo-kernel` 日常自然直问打架？ |
| `S4 ↔ S5`（两核 `HMW` 与 `Map` 边界） | 我们如何能在 `sprint-kernel` 就近提供 `sprint-map` 与复制版 `how-might-we-questions` 的同时，完整守住 d.school `CC BY-NC-SA 4.0` 署名、`Cleaned Transcription` `0 B` 只读及跨核 `Base directory` 相对链接零死链？ |
| `S1 → S6`（跨引清零与并行合入） | 我们如何能在最小化触碰与 Sprint 36 共用文件的前提下清零全仓旧路径与旧 `§2.1` 归类，并让校验脚本自动兜住子目录相对路径与 `< 8,192` cp 分片预算？ |

### 规模复核与核心设计取舍（够开工即止）

- **范围复核与 `Size` 评估**：已通读 `## 1. Why`、`## 2. What` 及必读源文（`scrum-event-sprint-planning.md`、`scrum-artifact-{product,sprint}-backlog.md`、`modes/{define,ideate}.md`、`details/{sprint,refinement,gates,goal-fixed}.md`）。`PBI-127` 边界清晰、无多路线架构分歧，评为 **`S`（1 个施工会话完成迁移／新写／跨引清零与自检 + 1 次独立 `Sprint Test` 审阅收官）**，不派生多余子代理。
- **新增第 5 篇原创 MIT 方法设计（`sprint-kernel/methods/expert-po-session.md`）**：
  - **命名与定位**：文件名定为 `expert-po-session.md`，标题 `# Expert & PO Session`，归属 `Refinement（What）`；与 Knapp《Sprint》商业书名及摘录彻底隔离，亦与面向终端用户田野故事的 `../ideo-kernel/methods/interview-for-empathy.md` 区分清晰。
  - **篇幅与 4 节统一骨架（目标 `42–48 ≤ 50` LF 行，纯原创 MIT）**：
    1. **标准头部（8 行）**：`> Source: Plugin author's original method (2026-12-12)` + `> License: MIT`、`# Expert & PO Session`、`> Modes: Empathize, Define` + `Read rule` + `Text status`（与同目录其余 3 篇原创 MIT 格式一致）。
    2. **`## Use Before`**：进入 Sprint `## 2. What`（`Refinement`），当候选 PBI 涉及领域盲区、既有系统隐性约束、边界取舍或 PO 隐性品味，须在锁定 Acceptance Criteria 与 Developer 估 `Size` 前集中澄清时使用。
    3. **`## Method`（`Purpose` + 4 步 `Steps` + 通用 `UTC` 中立示例）**：① 先穷尽仓内代码、日志与既有承诺，绝不把仓库已有事实推给人类重答；② 将真盲区（范围取舍、领域边界规则、品味禁忌、明确不做项）归拢为单轮编号议题，每题附背景与推荐默认项；③ 追问反例、失败边界与可观察信号，只收约束与价值判断、不把 `How` 实现强塞进 `What`；④ 当场沉淀为 `## 2. What` 的已定边界、Outcome / Acceptance Criteria 与 DoD 核验重点。中立示例延续同套 `Bookmark Checker` CLI 场景（与 `end-state-goal`、`risk-questions`、`sprint-map` 构成连贯四件套，时区用 `UTC`）。
    4. **`## Use Notes` & `## Do Not Use When`**：点明在日常 Empathize 遇零星盲区直接自然问 PO（呼应 `ideo-kernel/SKILL.md:19`），仅在 `What` 精化需要集中排雷时启用本方法；小而直白的条目免此仪式，且不替代对真实终端用户的 `../ideo-kernel/methods/interview-for-empathy.md`。
- **`sprint-kernel/methods/` 其余 4 篇改造与两份 HMW 分工**：
  - `end-state-goal.md`（`git mv` 迁入，`Why` + `Product Goal`，49 行 MIT）：同核 `:43` `methods/risk-questions.md` 原生直通。
  - `risk-questions.md`（`git mv` 迁入，`Why`，45 行 MIT）：`:39` 将旧 `### 2.2 Refinement` 校准为 `## 2. What`（`Refinement`）。
  - `sprint-map.md`（`git mv` 迁入并改写，`How`，`≤ 50` LF 行 MIT）：移除全部旧 `### 2.1 Map`、`### 2.2 Refinement`、`| HMW | PBI |` 与看板从 `§2.1` 抽选目的过时说明；重写为在 `## 3. How` 按需绘制 5–15 步目标态 `flowchart TD`（参与者置顶、实现结果置底），并将轻量 HMW（`methods/how-might-we-questions.md`）挂在 `Map` 关键节点／交接脉络上（不再挂 PBI）以打开方案设计；`:49` 跨核引用按 `Base directory` 改为 `../ideo-kernel/methods/journey-map.md`。
  - 两份 `how-might-we-questions.md`（顶部 2 行 `CC BY-NC-SA 4.0` 头与 `:14-23` `## Cleaned Transcription` 逐字节 `0 B` 不动）：
    - **`sprint-kernel/methods/` 复制版（面向 `Sprint How`）**：`Use Before` / `Use Notes` 改写为在 `## 3. How` 画出 `Sprint Map`（`methods/sprint-map.md`）后，针对图上高不确定或有取舍的节点／脉络挂方案中立的 HMW（不挂 PBI）；`:32` 隐藏跨核链接由 `methods/interview-for-empathy.md` 修正为 `../ideo-kernel/methods/interview-for-empathy.md`。
    - **`ideo-kernel/methods/` 原版（面向通用 `Define → Ideate`）**：`:12` 去掉 `(or pairing selected Sprint PBIs with problem angles in §2.1)`；`:28` 去掉旧 `§2.1` `| HMW | PBI |` 句，改为轻指冲刺 `## 3. How` 在 `Sprint Map` 上挂 HMW 时就近用 `../sprint-kernel/methods/how-might-we-questions.md` 与 `../sprint-kernel/methods/sprint-map.md`；`:32` 保持同核 `methods/interview-for-empathy.md`。
- **三核 `SKILL.md`、全仓跨引清零与并行共用文件最小改动清单**：
  - `sprint-kernel/SKILL.md`：`:8-9` 顶部补 d.school Bootleg `CC BY-NC-SA 4.0`（仅覆盖 `methods/how-might-we-questions.md`）与 4 篇原创 MIT 声明；`:11` 导言补 `methods/`；在 `## The Scrum Events in the Expansion Pack` 与 `:38` SGEP 分隔线（或 `:59` `## Sprint Backlog` 摘录分隔线之后）增设 `## Sprint Methods` 5 篇方法表（严保 `:39-58` 3 行 CC BY-SA 4.0 头与 2,501 字 `## Sprint Backlog` 内联摘录 **`0 B`**）；`:65-71` 五阶段表更新为 `Why`（`methods/end-state-goal.md`、`methods/risk-questions.md` + `../ideo-kernel/modes/empathize.md`）、`What`（`methods/expert-po-session.md` + `../ideo-kernel/modes/define.md`）、`How`（`methods/sprint-map.md`、`methods/how-might-we-questions.md` + `../ideo-kernel/modes/ideate.md`、`cross-domain-reference-scan.md`、`independent-solution-sketches.md`）。
  - `ideo-kernel/SKILL.md` 与保留 Bootleg 跨引：`SKILL.md:8,13,46` 计数 `45 → 42`（`38 of 42`，原创 MIT `7 → 4`）；`:19` 改指 `../sprint-kernel/methods/risk-questions.md` 并微调盲区直问措辞与 `expert-po-session.md` 互补；`:56` `Journey Map` Trigger 括号对齐 `Sprint How` 目标流；`:69` `How Might We Questions` 的 `Sprint Stage` 列由 `What, How` 改为 `How` 并删 `§2.1` 尾巴；删除 `:73-75` 已迁出 3 行。`ideo-kernel/methods/point-of-view.md:32` 与 `journey-map.md:32`（`Cleaned Transcription` `0 B`）分别改指 `../sprint-kernel/methods/end-state-goal.md` 与 `../sprint-kernel/methods/sprint-map.md`（同步改 `Sprint §2.1` 为 `Sprint How`）。
  - `scrum-kernel/SKILL.md:86,92`：3 处旧路径改指 `../sprint-kernel/methods/{end-state-goal,risk-questions}.md`。三核全文维持 `memory | wiki | rules-layer` **0 引用**。
  - **与 Sprint 36 共用文件（最小必要改动，优先合入 `main`）**：`memory/details/goal-fixed.md:32`（1 处路径）、`product-log.md:10`（2 处路径）、`refinement.md:3,7,11`（移除 `sprint-map`/`how-might-we-questions` 与旧 `§2.1` 前置，改指 `../sprint-kernel/methods/expert-po-session.md`）、`sprint.md:19-21,30-32`（`Why` 改新路径、`What` 改挂 `expert-po-session.md` 并去旧 `§2.1` 3 步链、`How` 补入 `sprint-map` + `how-might-we-questions`）；`ATTRIBUTION.md:5,44,64`（拆列 `4 + 4 = 8` 篇原创 MIT、`ideo-kernel` 42 篇、`§3.2` 补登 `sprint-kernel/methods/how-might-we-questions.md`）。
  - **外部文档计数同步（不动 Sprint 36 专属区域）**：同步 `README.md:171`、`README.zh-CN.md:171` 与 `docs/glossary.md:3,5`（7 份 → `ideo-kernel` 与 `sprint-kernel` 各 4 份共 8 份原创 MIT 方法）；**明确不动** `docs/glossary.md:19,42`、`docs/quick-start*.md:53`、`memory/SKILL.md:57`、`memory/details/{board,flow-maps}.md` 与 `README*.md` `How it differs` 表（留给 Sprint 36 `PBI-126`）。
- **DSH 分片预算与 `scripts/check_dsh.mjs` 补强**：
  - 260 字符深路径实测 `sprint-kernel` 现 2 片（`6788 / 5759` cp，余量 ~3,800 cp），将 `## Sprint Methods` 5 行表（约 1.2k cp）放在 `## Sprint Backlog` 摘录之后可避免挤压首片并稳守 **2 片** `< 8,192` cp（`ideo-kernel` 稳守 3 片、`scrum-kernel` 2 片，顶层与 `dsh/chunks.js` 短描述 `0 B`）。
  - 在 `scripts/check_dsh.mjs` 增补对 `plugins/ideo-scrum/skills/*/**/*.md` 子文件相对路径（锚定所属 `skills/<skill>/` `Base directory`，`parentHops <= 2`）的实存断言，把 `methods/*.md` 与 `details/*.md` 跨核引用纳入自动门禁。

### 够开工的首批执行步骤（待 `How → Increment` 放行后启动）

1. **落盘 `sprint-kernel/methods/` 5 篇方法**：`git mv` 迁入并修订 `end-state-goal.md`、`risk-questions.md`、`sprint-map.md`；复制并按 `How` 分工修订 `how-might-we-questions.md`（核验 `Cleaned Transcription` `0 B` 与 `:32` 跨核链）；新写 `expert-po-session.md`（纯原创 MIT，`≤ 50` LF 行）。
2. **更新三核心内核与 `ideo-kernel` 3 篇方法跨引**：同步 `sprint-kernel/SKILL.md`、`ideo-kernel/SKILL.md`、`scrum-kernel/SKILL.md` 及 `ideo-kernel/methods/{point-of-view,journey-map,how-might-we-questions}.md`，核验 SGEP 内联摘录与 38 篇 Bootleg 原文区 `0 B` diff。
3. **同步共用文件、双语计数与 `check_dsh.mjs` 守卫**：更新 `memory/details/{goal-fixed,product-log,refinement,sprint}.md`、`ATTRIBUTION.md`、`README*.md:171`、`docs/glossary.md:3,5` 与 `scripts/check_dsh.mjs` 子文件链接扫描。
4. **全套自检并提请独立 `Sprint Test`**：运行 `--strict`、`check_dsh.mjs`、`npm pack --dry-run`、`check_docs.py`（含 `--selftest`）、`board_check selftest`、旧路径／三核零反向引用 grep、MIT 行数与 LF／脱敏检查，结果记入 `## 4. Increment` 后停在 `Increment → Test` 门禁回报 SM。

*(当前停在 `How → Increment` 阶段门禁，等待 PO SeaPawn 审定放行前不改动任何插件源码与测试文件。)*

## 4. Increment

<!-- 施工期间运行记录、认知修订、跨会话交接状态与阶段门决策。 -->

## 5. Test

<!-- 正式独立核验、Output Done 与 AC 证据、Outcome 信号、§1.2 风险回标与收官决定。 -->
