# Sprint Backlog — Sprint 31 (ideo-extra-methods)

> Started: 2026-12-09 | Closes when the Sprint Goal is met or the Product Owner stops the Sprint | Branch: `worktree-sprint-31-ideo-extra-methods` (tag at close: `sprint-31-ideo-extra-methods`) | Product Owner: SeaPawn | Scrum Master: 当前会话 | Developer: `sprint-31-dev`（`local_0a0d4962-a933-4f9b-99fe-b5b04524c539`，共享本 worktree）
> Now: Test（选项 A 篇幅瘦身 + `M1`/`L1` 打包修订已完成并提交 `1da193c`，全套复验 PASS，交回 SM 逐字复核并收官合入 `main`） — PO 于 `2026-12-09 19:44+08:00` 全部放权自动推进至 Review & Retro 收官
> Waiting for PO: None（PO 已于 `2026-12-09 19:44+08:00` 全部放权至收官；当前待 Scrum Master 逐字复核 4 篇瘦身方法后执行 Review & Retro 收官合入 `main`）
> Definition of Done（单源，不复写）：[产品日志 §1.3](../ProductBacklog.md#13-definition-of-done)（全产品通用底线，本期重点核验项见 §2.2 测试口径段）。
> How to write this log: the Memory's *Running a Sprint* section (the memory skill's `SKILL.md`). Work remarks go in chapter 4, Increment notes.

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 工具趁手、发散不撞车：遇到复杂或陌生设计题时，在 IDEO 工具箱里就能直接拿来定界、参考跨界做法、独立出多变体草图并铺出分镜，不必另起设计冲刺或翻找分散规矩；AI 知道何时主动借力参考，也不会互相趋同。 |
| --- | --- |

> **说明（表外，不进承诺）**：服务 Product Goal「实战可用与机制自洽——且 IDEO 探索与 Scrum 交付同样成熟顺手」。乐观终点愿景，不写具体做法（`not how`）；与 Sprint 30（`sprint-30-ideo-sprint-board`）**错峰并行**，**Sprint 30 先合 `main`**，本冲刺随后合并 `main` 完成共用文件衔接。

### 1.2 风险假设／恐惧问题

> *悲观未来视角：假设几个月后将本冲刺改动用到多项目日常探索里却失败或被弃用，最可能是以下「必须为真的前提」没成立。终局在 `## 5. Test` 按「是／否／尚未观察」逐条回标（版权红线属 DoD Output Done，见 §2.2 测试口径段）。*

| # | 必须为真的前提 | 来源（一手 / 二手） | 要回答的恐惧问题 |
| --- | --- | --- | --- |
| Q1 | 跨界参考快扫（原闪电演示）的重要性与触发时机足够清晰，AI 会在发散前主动调用 | **一手**（PO 2026-12-09 强调「3-1 任务非常非常重，一定要做好，尤其写清重要性与什么时候用」） | 今后遇到有成熟先行实践或需要参考调研的设计题时，AI 会不会真的在动手画方案前主动调用跨界参考快扫并提炼可迁移机制，而不是闭门硬想或生搬一家竞品？ |
| Q2 | 将防趋同的隔离子代理做法从常驻 Memory 迁入独立草图方法后，不会在日常发散中丢失 | **二手**（`memory/SKILL.md:88` 常驻加载 vs `methods/*.md` 按需打开的加载差异） | 移除 Memory 中的该纪律条文后，日后需要多套差异化方案时，AI 还会不会把不同参考分给互不可见的子代理，而不是退回共用一份摘要、产出趋同方案？ |
| Q3 | 新增 4 篇后方法库扩至 45 篇，仍能与既有相近方法一眼区分、不增加选型负担 | **二手**（既有 38 篇 + Sprint 30 3 篇 + 本期 4 篇 = 45 篇；邻近 `analogous-empathy`、`describe-your-concept`、`storytelling`、`prototype-to-decide`；另关联 `PBI-112` 篇幅约束） | 方法库扩到 45 篇后，你和 AI 能不能一眼分清这 4 篇与既有相近方法的边界，而不因列表变长更难想起用哪个？ |
| Q4 | 4 篇原创方法单页贴合 solo + AI，轻量可执行、无多人线下仪式残留 | **一手**（PO 2026-12-09 明确拒绝任何团队投票仪式） | 这 4 篇方法落到单人加 AI 的真实探索中时，步骤是否顺手可执行，而没有残留多人线下白板式的冗余仪式？ |

**阶段决定记录（`Why`）**：

- `2026-12-09 17:20+08:00` — **开启 Sprint 31（错峰并行，Sprint 30 先合 `main`）**（决策者：PO SeaPawn；并强调 `3-1` 跨界参考快扫／原闪电演示「任务非常重、一定要做好，尤其说明重要性与什么时候用」；原话：「同意你的建议。」「所以说我们这个闪电演示要做好，这个东西要给他做好。并且你要说明它的重要性嘛，对吧？就是说尤其是什么时候用的时候，这个确实很重要。OK，那就开始干吧。」）。
- `2026-12-09 17:24–17:25+08:00` — **纠偏重建规范工作树**：删除宿主随机名工作树的旧会话 `local_0bc282d2-6aa9-4e2f-93f9-1ff47afc1d41`（残留目录 `sleepy-gauss-6d3c31` 待回主检出摘除），SM 原生建 `sprint-31-ideo-extra-methods` 并追平本地 `main` `632c534`（原话：「行吧，那你既然暂停了，你就把原先的那个工作书给删掉，然后原先的对话给删掉，重新开吧。」）。
- `2026-12-09 17:29+08:00` — **正式锁定 Sprint Goal 并确认 Q1–Q4、启用新 `1.2` 风险假设／恐惧问题标题，放行 What**（决策者：PO SeaPawn；锁定目标原文快照：`工具趁手、发散不撞车：遇到复杂或陌生设计题时，在 IDEO 工具箱里就能直接拿来定界、参考跨界做法、独立出多变体草图并铺出分镜，不必另起设计冲刺或翻找分散规矩；AI 知道何时主动借力参考，也不会互相趋同。`；依据原话：「可以，我觉得问题不大，但是你那个1.2，我觉得有问题。这个1.2不应该是这个风险假设恐惧问题吗，你为什么还写的是 DOD 啊，我们之前不是说了吗，DOD 不要了……其他的我觉得还挺好的，我觉得看起来问题不大。」）。

## 2. What

### 2.1 Map

*(目标态轻量流程图；完整 `PBI-119` 见 [产品日志 §3.1](../ProductBacklog.md#31-当前的-pbi) 第 140 行，已于 `main` `429741e` 提交并 `ff` 追平至本分支。)*

```mermaid
flowchart TD
    PO(["PO（唯一人类决策者）"])
    AI(["AI 角色会话（探索 / How 构思）"])

    M1["1. 大题开局定界：定义挑战（Empathize · 可选，PBI-119 ① · Q3/Q4）"]
    M2["2. 发散前借力外部：跨界参考快扫 / 原闪电演示（Ideate · 重点，PBI-119 ② · Q1）"]
    M3["3. 独立出差异化方案：多步独立草图 + 融合隔离子代理防趋同、无投票（Ideate，PBI-119 ③ · Q2/Q4）"]
    M4["4. 选中方案铺场景：分镜故事板 10–15 步静态交互分镜（Ideate / Prototype，PBI-119 ④ · Q3/Q4）"]
    MEM["Memory 纪律瘦身：移除 isolated-sketches，保留其余 3 条通用底线（PBI-119 · Q2）"]
    E(["按需取用的 45 篇 IDEO 方法库，不绑死 Sprint 主线"])

    PO --> M1
    AI --> M1
    M1 -. "按需衔接" .-> M2
    M2 -. "不同参考分散喂给不同独立草图" .-> M3
    M3 -. "PO 选定方向后按需铺分镜" .-> M4
    MEM -. "防趋同经验并入" .-> M3
    M4 --> E
```

| 编号 | 地图落点 |
| --- | --- |
| PBI-119 | 步骤 1–4 + Memory 瘦身（规模：`M`） |

### 2.2 Refinement

**原条目全文快照（来自 Sprint 30 工作树 `scrum/ProductBacklog.md:140`，2026-12-09）**

> **PBI-119 — IDEO 方法库补强：新增 4 篇原创方法并移除 `isolated-sketches` 纪律**：作为 PO，我想把原设计冲刺中精选的 4 个高价值缺口方法以作者原创形式补入 `ideo-kernel/methods/`，并将防趋同的隔离子代理做法并入独立草图方法、移去 Memory 中的 `isolated-sketches` 条文，以便不绑死 Sprint 主线也能按需调用更趁手的 IDEO 工具。*(既有 38 篇 d.school + Sprint 30 新增 3 篇 + 本条 4 篇 = **45 篇**；不绑进 Sprint 主线，不进 Sprint 30。)*

**辅助 HMW（轻量，不做归类／分票）**

- `HMW-119a`：如何把「跨界参考快扫（原闪电演示）」的重要性和触发时机写得足够直白具体，使它在补齐 38 篇方法库缺乏独立桌面参考调研缺口的同时，不会被滥用来替代真实用户访谈或盲目抄一家竞品？
- `HMW-119b`：如何把 `isolated-sketches` 的隔离子代理防趋同做法完整沉淀进「多步独立草图」，使 Memory 瘦身且全仓零残留旧句柄，同时 AI 照该单页操作仍不会共用同一份摘要导致趋同？

**一、新增 4 篇作者原创 MIT 方法（不绑进 Sprint 主线，全部放入 `plugins/ideo-scrum/skills/ideo-kernel/methods/`）**

*(统一对齐 Sprint 30 方案 B 骨架：顶部 `> Source: Plugin author's original method (2026-12-09)` 与 `> License: MIT`，后接 `# <Title>`、`> Modes:`、`> Read rule:`、`> Text status:`；四节为 `## Use Before` → `## Method`〔**不用** `## Cleaned Transcription`〕→ `## Use Notes` → `## Do Not Use When`；示例全用自编中立小例，**零 Knapp 原文、零逐句改写、零书中专属商业案例名**；文件名避开现有 38 篇与 Sprint 30 的 3 篇。)*

| # | 方法 | 归属 `Modes` | 核心定位与必含要点 | 与既有 d.school 方法区分 |
| --- | --- | --- | --- | --- |
| ① | **定义挑战**（对应旧 `1-1`） | `Empathize` | 帮大探索开局定界：赌注高低、时机紧迫度、是否卡点、以及「先验证产品与用户接触的表层，再反推底层工程」；仅供按需调用，**不**作为 Sprint 入场门槛 | 既有方法直接进访谈或提炼 POV，无开局定界／先攻表层单页 |
| ② | **跨界参考快扫（旗舰重点 · 原闪电演示，对应旧 `3-1`）** | `Ideate` | **PO 指定重中之重**：在 `Trigger`、`## Use Before` 与 `## Method` 开篇**显式说明其重要性与精确触发时机**（填补现有 38 篇无独立桌面资料／参考检索单页的空缺；发散前、面对已有成熟先行实践或需跨行业借力时优先调用）。步骤：挑 3–5 个同类或异业好方案 → 只拆**可迁移机制**（不抄表层外观）→ 逐条记「借什么 / 不借什么」→ 衔接到独立草图时**将不同参考分散喂给不同独立草图，严禁汇总成一份共用摘要**。`Use Notes` 写清 solo + AI 检索／读仓／外部案例用法 | `analogous-empathy` 偏体验与情绪类比共情；本篇偏快速参考扫描与机制提炼 |
| ③ | **多步独立草图**（对应旧 `3-2`） | `Ideate` | 单个画方案者／子代理内部从零产出扎实方案：记要点 → 粗拟思路 → 快速变出多个版本 → 收敛成**无需口头解释即可看懂的单页自包含方案草图**。**严禁包含任何投票或团队点票机制**。**无缝吸收原 `isolated-sketches` 全套防趋同要点**（见 `details/ideo-ending.md:16`）：需思路真正不同时，派多个互不可见的全新子代理各自独立出图；每个只给问题背景 + 各自不同的参考灵感（或不给），绝不共用同一份参考摘要；明示勿照抄当前实现；若宿主仍注入共享项目指令须在日志注明 | `brainstorming` 偏发散零散点子、`describe-your-concept` 偏收口单一概念；本篇补「多变体推进 + 独立自包含单页 + 多代理隔离防趋同」 |
| ④ | **分镜故事板**（对应旧 `3-5`） | `Ideate, Prototype` | 把 PO 选定方向铺成 **10–15 步首尾连贯的静态界面／交互分镜**（从开场触发到终点结果，暴露衔接断层），作为动手造原型前的蓝图 | `storytelling` 偏讲用户叙事、`scenes-props-roles` 偏线下演练；本篇偏低成本静态交互分镜 |

**二、移除 1 条 Memory 纪律（`632c534` 精确 grep 命中：9 份活插件文件 / 13 处行号）**

*(已定 **D1**〔PO 2026-12-09 17:29+08:00 采纳推荐〕：清理以下活文件时，在 `ideo-ending.md`、`sprint.md` 与 `ideo-backlog-template.md` 顺手补半句**轻指向新独立草图方法**，缓解恐惧问题 Q2，其余处直接移去旧句柄。)*

| 文件 | 命中行（`632c534`） | 计划处理方向（Dev 在 `How` 细化精确替换句） | 是否与 Sprint 30 共用 |
| --- | --- | --- | --- |
| `plugins/ideo-scrum/skills/memory/SKILL.md` | `:88` | 删除该条句柄；其余 3 条（`diverge-first`、`prototype-not-increment`、`keep-test-evidence`）保留 | **是** |
| `plugins/ideo-scrum/skills/memory/details/ideo-ending.md` | `:3, :16` | 删除第 2 条并将条目编号与「four operational disciplines」改准为 3 条；按 D1 补半句轻指新独立草图方法 | 否 |
| `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md` | `:27` | 删除该条项目符号并将「Four operational rules」改准为 3 条（同步更新目录表、按模式计数、署名至 **45 篇**） | **是** |
| `plugins/ideo-scrum/skills/memory/details/flow-maps.md` | `:16, :34, :60, :72` | 节点文案移去旧句柄名 | **是** |
| `plugins/ideo-scrum/skills/memory/details/sprint.md` | `:16` | 移去旧句柄名，按 D1 补半句轻指新独立草图方法 | **是** |
| `plugins/ideo-scrum/skills/sprint-kernel/SKILL.md` | `:35` | 移去旧句柄名 | **是** |
| `plugins/ideo-scrum/commands/developer.md` | `:33` | 移去旧句柄名（Dev 须先 `Read` 核实上下文） | 否 |
| `plugins/ideo-scrum/template/ideo-backlog-template.md` | `:21` | 注释移去旧句柄名，按 D1 补半句轻指新独立草图方法 | 否 |
| `plugins/ideo-scrum/template/sprint-backlog-template.md` | `:37` | 注释移去旧句柄名（合并 Sprint 30 后按新行号修改） | **是** |
| *(另查 `README*.md` / `docs/` 中「4 条纪律」「four disciplines」「隔离子代理」措辞)* | Dev 在 `How` 补查 | 若有受数量 4→3 影响的活文档一并改准 | 待核 |
| *(额外共用文件)* `ATTRIBUTION.md` | §原创、§3、§3.2 | 合并 Sprint 30 后增列本期 4 篇原创 MIT 文件（38 d.school + 7 原创 MIT = 45） | **是** |
| *(额外共用文件)* `scrum/ProductBacklog.md` | `:140`（Sprint 30 内） | 本冲刺收官前合入 Sprint 30 后再于 Review 移至 §3.2 | **是** |

- **豁免不动**：`CHANGELOG.md:8`、`scrum/documents/sprint/sprint-28-drop-design-sprint.md:30`（及历史归档与在办冲刺说明）；`plugins/ideo-scrum/skills/ideo-kernel/IDEO-modes/prototype.md` 及原 38 篇 d.school `methods/*.md` 零改动。

**三、错峰并行规则（与 Sprint 30 协同）**

- **阶段 A（零冲突，可先于 Sprint 30 合入前施工）**：待 `go-ahead` 后编写 4 篇独立原创 `plugins/ideo-scrum/skills/ideo-kernel/methods/*.md` 文件。
- **阶段 B（须等 Sprint 30 先合入 `main` → 本分支 `git merge main` 后再施工）**：改动上述共用文件与全部 9 份活文件的旧句柄移除，更新 `ideo-kernel/SKILL.md`（核准至 45 篇）与 `ATTRIBUTION.md`，再执行全套轻测。

**四、明确不做（Out of scope）**

- 不收录 `1-3` 多视角专家快访、`2-3` Pick a Target、`3-3` 投票、`3-4` 双方案并跑对决，及已有／不必单开的 `2-2` / `4-1` / `4-2` / `5-1` / `5-2` / `5-3`；
- 不新增通用「纯桌面文献检索」单页（本期由 ② 跨界参考快扫先行覆盖参考方案扫描）；
- 不重写原 38 篇 d.school 方法的 `Trigger`（归 `PBI-115` ④），也不在本期回链 `PBI-115` ③；
- 不改 `hooks/`、`dsh/`、看板、4 个顶层 skill 的 YAML `description`（维持 ≤ 1024）、版本号（保持 `0.8.0`）、`AGENTS.md` 或 `CLAUDE.md`。

**五、验收条件（`PBI-119`）**

- `AC-119-1`：`plugins/ideo-scrum/skills/ideo-kernel/methods/` 新增 4 篇独立作者原创 MIT 方法文件（定义挑战、跨界参考快扫、多步独立草图、分镜故事板），合入 Sprint 30 后总数 **45 篇**（38 d.school + 7 原创 MIT）；沿用 Sprint 30 `## Method` 骨架，文件头标作者原创与 `MIT`，自编中立小例，**零 Knapp 原文／逐句改写／专属商业案例**；原 38 篇与 Sprint 30 的 3 篇零改动；文件名不碰撞。
- `AC-119-2`：**跨界参考快扫**在 `ideo-kernel/SKILL.md` 的 `Trigger`、`## Use Before` 与 `## Method` 开篇明确阐明重要性与精确触发时机，包含「3–5 个同类／异业参考 → 提炼可迁移机制 → 借与不借 → 分散喂给独立草图防趋同」完整闭环、`Use Notes`（solo + AI 用法）与 `Do Not Use When`（不替代真实用户访谈）。
- `AC-119-3`：**多步独立草图**不含任何投票或团队点票机制，且完整吸收原 `isolated-sketches`（`details/ideo-ending.md:16`）全部防趋同操作要点（互不可见全新子代理、各自独立参考灵感或无灵感、不共用参考摘要、勿照抄当前实现、宿主注入共享指令须记日志）。
- `AC-119-4`：全部活路径（`plugins/`、`dsh/`、`docs/`、`README*.md`、`scripts/`、`ATTRIBUTION.md`）精确 grep 旧纪律句柄（拆分拼写核验）为 **0**；`four operational disciplines` / 「4 条操作纪律」等同步改准为 3 条（`diverge-first`、`prototype-not-increment`、`keep-test-evidence` 完整保留）；`ideo-ending.md`、`sprint.md` 与 `ideo-backlog-template.md` 按 D1 补半句轻指新独立草图方法。
- `AC-119-5`：`ideo-kernel/SKILL.md`（目录表、按模式分组计数、署名、纪律数）、`ATTRIBUTION.md`（38 d.school + 7 原创 MIT）与受影响双语 `README*.md` / `docs/*.md` 同步准确；`hooks/`、`dsh/` 与 4 个顶层 skill YAML `description` 零改动。

**六、已冻结 `Test` 验证方法与过线标准（于正式 Sprint Test 启动前按 `tests-criteria-first` 冻结并提交）**

- **完整 DoD 底线（不削弱）**：[产品日志 §1.3](../ProductBacklog.md#13-definition-of-done)（常规由承诺 hook 注入，此链接兜底 `IDEO_SCRUM_COMMITMENTS=off` 与 `PBI-118` 未修边界）。
- **本期重点核验项**：① 版权与原创性（4 篇 MIT + `## Method`，零 Knapp 原文／逐句改写／专属案例；原 38 篇与 Sprint 30 3 篇零改动；`ATTRIBUTION.md` 区分 38 + 7 = 45）；② 旧纪律活引用 grep 清零及纪律数 4→3 改准（含 D1 轻指向）；③ 双宿主与打包轻测；④ 双语文档对称与死链；⑤ 账面同步与脱敏（UTC+8、零泄密、不动 `AGENTS.md` / `CLAUDE.md` 与版本号 `0.8.0`）。

| # | 核验项 | 执行方式 | 过线标准 |
| --- | --- | --- | --- |
| T1 | 插件清单与结构 | `claude plugin validate --strict plugins/ideo-scrum` | exit 0，0 errors；4 个顶层 YAML `description` ≤ 1024 且相对 `7fdf02d` 零改动 |
| T2 | DSH、看板自测与打包相对链接 | `node --test scripts/check_dsh.mjs`；`npm pack --dry-run --json --ignore-scripts`；`python -X utf8 -I scripts/board_check/check.py selftest`；跨技能相对路径解析核验 | 全绿（`11/11`、`81/81`）；`methods/` 全部 45 篇入包（包总文件 98）；4 篇新文件相对链接与 3 处 D1 指向 0 缺失 |
| T3 | 双语文档对称与死链 | `python -X utf8 -I scripts/check_docs.py` 与 `--selftest` | 0 errors（188 links checked），`selftest` 19/19 全绿 |
| T4 | 旧纪律清零与数量核对 | 仓外 `python -X utf8 -I -c` 拆分词扫描活路径（`plugins/`、`dsh/`、`docs/`、`README*.md`、`scripts/`、`ATTRIBUTION.md`），核旧纪律句柄、`four operational`（不区分大小写）及排除 `independent-solution-sketches.md` 后的紧邻 `isolated subagent`（不区分大小写） | 0 意外命中；历史归档与 `CHANGELOG.md` 豁免 |
| T5 | 版权红线与既有文件完整 | 核对 4 篇新文件纯 LF、MIT 5 行头（`Text status:` 四节名带反引号）与 `## Method`；拆分词扫描商业书作者／出版商／专属步骤名／案例词（区分未改动的 CC BY-SA 4.0 原文 `scrum-guide-expansion-pack-2026.1.md:530` 学术文献 `[20]`）；`git diff 7fdf02d` 核原 41 篇 `methods/*.md` 与 5 篇 `IDEO-modes/*.md` | 0 意外命中，0 非授权改动（`0 B` diff） |
| T6 | 脱敏与独立审阅 | 扫全部改动行零凭据／令牌／私有地址，日期均 UTC+8；Master 独立审阅 + 收官 Review 前全新独立「熟手」Stakeholder 子代理盲审（重点抽审跨界参考快扫触发清晰度与多步独立草图隔离条款完整性） | 0 泄密，0 阻塞项；回标 `Q1–Q4`（是／否／尚未观察） |

- **默认不跑**：无头 LLM 回归、触发测试与陌生人体验测试（除非 PO 点名启用）。
- **Outcome Done 分列**：Test 与 Output Done 分开记录；待跨项目日常观察项及 `Q1–Q4` 实测反馈据实标「尚未观察」。
- **阶段决定记录（`What`）**：
  - `2026-12-09 17:29+08:00` — **PO 采纳 D1 推荐方案、确认结束 What 并授权进入 How（停在 How 审阅）**（决策者：PO SeaPawn；当时 `§1.1` Sprint Goal 原文快照：`工具趁手、发散不撞车：遇到复杂或陌生设计题时，在 IDEO 工具箱里就能直接拿来定界、参考跨界做法、独立出多变体草图并铺出分镜，不必另起设计冲刺或翻找分散规矩；AI 知道何时主动借力参考，也不会互相趋同。`；已定 **D1**：在 `ideo-ending.md`、`sprint.md` 与 `ideo-backlog-template.md` 移除旧句柄处顺手补半句轻指新独立草图方法；依据原话：「可以，我觉得问题不大……其他的我觉得还挺好的，我觉得看起来问题不大。」；授权范围：仅进入 **How**，由 `sprint-31-dev` 在本 worktree 起草 `## 3. How` 并停在 `How` 待 SM 审阅与 PO 确认，**不含**施工 `go-ahead` 与 `git commit / merge / tag / push` 授权）。

## 3. How

**零、规模估点依据与错峰总体路线**

- **`PBI-119` 规模估点：`M`（依 `details/product-log.md:22` 口径：`S` = 1–2 会话，`M` = 3–5 会话，`L` = >5 会话）**：
  - **阶段 A（约 1.5–2 会话）**：从零原创撰写 4 篇 MIT 方法单页（含 PO 点名重中之重的旗舰篇 ② `cross-domain-reference-scan.md` 与完整承接 5 项防趋同机制的 ③ `independent-solution-sketches.md`），每篇均须走 `outline-first`（已内嵌于本章一并送审）与 `full-text-review` 逐字审阅，并核清版权零污染；
  - **阶段 B（约 1.5–2 会话）**：待 Sprint 30 先合入 `main` 并由本分支 `git merge main` 后，跨 9 份活插件文件（逐行实核共 **16 行**，含 3 处 **D1** 轻指向）移除旧纪律句柄、将纪律计数 `4 → 3` 改准，同步更新 `ideo-kernel/SKILL.md`（`41 → 45` 篇及按模式计数）、`ATTRIBUTION.md`（38 d.school + 7 原创 MIT = 45）与双语 `README*.md` 原创计数口径，最后执行 `T1–T6` 全套校验与独立盲审；
  - 全程预计 3–4 会话，超过 `S`（1–2 会话）上限，但围绕同一方法库补强与纪律收敛目标高度内聚、无需拆条，故定为 **`M`**。
- **单主路线说明**：`What` 阶段已由 PO 于 `2026-12-09 17:29+08:00` 拍板锁定 4 篇收录范围、`## Method` MIT 原创骨架、零投票原则与 **D1** 轻指向策略，无跨路线架构分歧；本章直接固化 4 篇方法的精确接口与逐级大纲、跨文件逐行改动表及阶段 A/B 五个 `≤ 1 会话` 工作项。

---

**一、新增 4 篇作者原创 MIT 方法完整设计（`outline-first`）**

- **统一头部与版权隔离规范（与 Sprint 30 新增 3 篇完全对齐）**：
  - 全部落位 `plugins/ideo-scrum/skills/ideo-kernel/methods/`，文件名避开现有 38 篇 Bootleg 方法及 Sprint 30 新增的 3 篇（`end-state-goal.md`、`risk-questions.md`、`sprint-map.md`）。
  - 顶部固定两行：`> Source: Plugin author's original method (2026-12-09)` 与 `> License: MIT`。
  - `# <Title>` 下方固定三行元信息：`> Modes: <Modes>`、`> Read rule: Read this full method document before using the method. Do not invoke it by name alone.`、`> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (\`Use Before\`, \`Method\`, \`Use Notes\`, and \`Do Not Use When\`) is the plugin's own convention.`
  - 固定四节结构：`## Use Before` → `## Method`（**禁用**专指第三方原文转写的 `## Cleaned Transcription`）→ `## Use Notes` → `## Do Not Use When`。
  - **版权红线**：100% 插件作者面向 solo + AI 协作的原创文字与自编中立软件小工具示例；**零**第三方商业书籍原文摘录、**零**逐句改写、**零**商业书籍专属步骤名与公司／产品／人物案例名。

- **4 篇新方法精确命名、`Modes`、单句 `Trigger` 与边界总表**：

  | 序号 | 精确文件路径 | 英文标题 | `Modes` | `Trigger`（写入 `ideo-kernel/SKILL.md` 方法表，并与各篇 `## Use Before` 首句严格一致） | 与相近既有方法的区分边界 |
  | --- | --- | --- | --- | --- | --- |
  | ① | `methods/scope-the-challenge.md` | `Scope the Challenge` | `Empathize` | `Use at the start of an open-ended or high-stakes exploration to size the stakes, urgency, and stuckness and anchor discovery on the user-facing surface first.` | 既有 `Interview for Empathy` / `Point of View` 直接进入田野访谈或提炼洞察；Sprint 30 `End-State Goal` / `Risk & Fear Questions` 聚焦定目标与翻失败假设；本篇聚焦大探索开局评估投入权重并锁定「先验证用户接触表层、再反推底层系统」，纯按需调用，**不**作 Sprint 入场门槛 |
  | ② | `methods/cross-domain-reference-scan.md` | `Cross-Domain Reference Scan` | `Ideate` | `Use before generating or sketching options when a problem has mature precedents in your domain or adjacent fields — scan 3–5 strong examples to extract transferable mechanisms instead of inventing from a blank page or copying one competitor.` | **旗舰补缺篇**：填补原 38 篇缺独立桌面资料／参考方案快扫单页的空白；区别于去现场观察访谈真人处境与情绪的 `Analogous Empathy`，本篇在发散前快扫 3–5 个同业／异业／自有历史好方案，只拆底层可迁移机制、立「借／不借」边界，并分散喂给下游草图防趋同 |
  | ③ | `methods/independent-solution-sketches.md` | `Independent Solution Sketches` | `Ideate` | `Use when moving from raw ideas or reference mechanisms to concrete, self-contained solution proposals — developing multiple variants step by step, or dispatching isolated fresh subagents with separate inputs so options do not converge.` | `Brainstorming` 偏抛零散短点子，`Describe Your Concept` 偏选定单个点子后补概念说明，`Prototype to Decide` 已进入造原型实测；本篇补齐「单画手多变体递进成自包含单页方案 + 多全新隔离子代理分喂输入防趋同」，**严禁任何投票／贴点仪式** |
  | ④ | `methods/interaction-storyboard.md` | `Interaction Storyboard` | `Ideate, Prototype` | `Use after a direction is chosen and before building a prototype to lay out a 10–15 step end-to-end static interaction sequence and expose missing transitions.` | `Storytelling` 偏用故事脊讲人物冲突叙事，`Scenes/Props/Roles` 偏线下真人道具走场，`Journey Map` 偏梳理现状全周期情绪与触点；本篇在动手造原型前铺出 10–15 格首尾连贯的静态界面／命令交互分镜以暴露衔接断层，充当原型施工蓝图 |

- **逐篇完整逐级章节大纲与内容设计（满足 `outline-first`，每级标题附一句核心内容说明）**：

  1. **① `methods/scope-the-challenge.md`（定义挑战 · `Empathize`）**
     - 一级标题 `Scope the Challenge`（配标准 5 行作者原创 MIT 头部，`Modes: Empathize`）— 声明方法身份、授权与单模式归属。
     - 二级标题 `Use Before` — 触发句（与目录表 `Trigger` 一致），点明在开放式或高成本大探索开局时用于定界与锚定表层切入点。
     - 二级标题 `Method` — 方法正文容器：
       - 三级标题 `Purpose` — 说明面对周期长、底层工程重或迟迟起不了步的大议题时，先判断投入量级并把验证焦点收束到「产品与用户直接接触的表层体验」，避免在未验证用户是否理解与在乎前先埋头造底层基础设施。
       - 三级标题 `Steps` — 4 步法：① **盘点挑战分量（Size the stakes, urgency, and stuckness）**：核查该议题是否属高代价决策（一旦做错返工极重）、紧迫窗口（需快速拿证据定方向）或长期卡壳议题（推进停滞需破局），确认值得开启一轮专门探索而非顺手微调；② **拆出用户接触表层（Locate the user-facing surface）**：找出用户真正感知和交互的那一层界面、命令行输出、配置清单或服务触点，将其与背后的存储、调度或重型引擎剥离开；③ **从表层反推待验核心问题（Slice the surface into answerable questions）**：问清「只要表层长什么样、给出什么反馈，就能验证用户理解并买账」，把大工程切成可用静态页面、CLI 假输出或说明页先行验证的表层切片；④ **划定本轮探索不碰的底层边界（Defer deep plumbing until the surface holds）**：写明在表层反应跑通前暂不投入的底层实现，将定界结论记入当前日志以衔接后续 `Empathize` / `Define` 或 `Prototype`。
       - 三级标题 `Neutral Example` — 自编中立小例：**「个人离线文献批注归档器（Local Note Archiver）」**——开发者原打算先写数周的跨格式全文索引与增量同步引擎；通过本方法识别高返工风险后，锁定表层切入点为「终端检索结果摘要与批注回跳预览格式」，先用静态样例验证检索可读性，暂缓底层索引器开发。
     - 二级标题 `Use Notes` — 强调本篇**仅供大探索按需取用，绝不作为开启 Scrum Sprint 的固定入场门槛**；常规范围清晰的 PBI 直接走 Sprint `Why` / `What` 即可。
     - 二级标题 `Do Not Use When` — 需求与交互表层早已明确的小修小补、例行缺陷修复或纯内部等价重构（无表层不确定性）无需调用。

  2. **② `methods/cross-domain-reference-scan.md`（跨界参考快扫 · `Ideate` · 旗舰重点）**
     - 一级标题 `Cross-Domain Reference Scan`（配标准 5 行作者原创 MIT 头部，`Modes: Ideate`）— 声明方法身份、授权与归属模式 `Ideate`。
     - 二级标题 `Use Before` — 首句与目录表 `Trigger` 严格一致；次句**显式点明其在方法库中的重要性**：填补既有 38 篇 Bootleg 方法偏重真人田野访谈与空手头脑风暴、缺少独立桌面资料检索与现成方案机制快扫单页的关键空白，让团队在动手构思前有章法地借力外部与历史智慧。
     - 二级标题 `Method` — 方法正文容器：
       - 三级标题 `Why This Matters and When to Trigger It` — **开篇讲透重要性与 4 类精确触发时机**：
         - *重要性*：绝大多数组件交互、工作流编排与工程体验难题并非首次出现；不看先行实践对着白纸空想（尤其是让 AI 凭默认概率生成）极易滑向平庸套路，而只盯一家同行竞品又会变成生搬硬套连同别人的历史包袱一起抄来。在发散画草图前先花短时间横向快扫跨界与同业的成熟解法、剥离表层只抽「可迁移机制」，能为下游独立草图提供高密度、差异化的结构原材料。
         - *精确触发时机（满足任一即优先调用）*：① 进入 `Ideate` 或冲刺 `How` 多路线设计前，目标问题（如复杂状态回滚、渐进式引导、多源冲突提示、配置迁移等）在同业工具或邻近行业已有成熟先行实践；② 初轮空手脑暴出的点子高度雷同、困在单一惯性套路里，急需外部异业结构破局；③ 本项目自身代码库、早期归档分支或搁置实验里已有解决局部痛点的半成品或旧思路，重造前值得快扫盘活；④ PO 点名希望先看看外部优秀产品／开源工具如何处理同类阻力再拍板路线。
       - 三级标题 `Steps` — 4 步完整闭环：
         1. **遴选 3–5 个真有长处的跨界／同类／自有参考（Pick 3–5 strong precedents across boundaries）**：围绕当前 HMW 或核心阻力，混合挑选 1–2 个同领域口碑极佳的标杆工具、2–3 个解决相似结构矛盾的异业方案（非直接竞品，往往最具启发性），以及可选的本仓库历史提交或未完成实验（只挑真有亮点的好方案，不审劣质反例凑数）。
         2. **限时快扫，只拆底层可迁移机制（Extract transferable mechanisms, strip surface skin）**：对每个参考只追问「它化解同类摩擦的核心机制是什么？」，剥离其视觉皮相、领域专有名词与重型架构依赖，用一两句话提炼出可跨场景复用的交互契约、反馈节奏、数据结构或文案组织方式。
         3. **逐条立卡写清「借什么／不借什么」（Write Borrow vs. Leave Behind mechanism cards）**：每个参考固定记录四项：`Reference & domain`（来源与原场景）、`Core mechanism`（可迁移机制）、**`Borrow`（借什么）**、**`Leave behind`（不借什么——显式划掉不适合本项目体量或会引入耦合的附属设计）**。
         4. **分散投喂下游独立草图，严禁汇总成一份共用摘要（Distribute references separately to downstream sketches — never one shared summary）**：衔接到 `Independent Solution Sketches`（`./independent-solution-sketches.md`）派生多个隔离子代理时，**将不同的机制卡分别单独分给不同的独立草图子代理（如子代理 A 只拿参考 ①、子代理 B 只拿参考 ②、子代理 C 不拿外部参考作基线），严禁把 3–5 个参考打包成同一份综合摘要同时喂给所有画手**——共用一份摘要会诱导各 AI 子代理拼出雷同的折中方案，令跨界快扫的多样性毁于一旦。
       - 三级标题 `Neutral Example` — 自编中立小例：**「命令行定时备份工具的异常恢复提示（CLI Backup Recovery Prompt）」**——横向快扫 4 个参考：① 数据库 schema 迁移工具的变更预览机制（`Borrow`：执行覆盖前打印受影响路径差异清单；`Leave behind`：远端锁表与版本账本）；② 静态站点构建器的报错定位卡（`Borrow`：错误末尾单行给出可直接复制的一键回滚命令；`Leave behind`：全屏交互式 TUI 面板）；③ 桌面邮件客户端的「撤销操作」暂存区（`Borrow`：覆盖前先移入本地定额隔离目录保留 7 天；`Leave behind`：后台常驻守护进程）；④ 本仓早期废弃脚本中的快照短标识规则（`Borrow`：UTC 时间戳拼 6 位内容哈希防重名）。随后将 ①、②、③ 三张机制卡分别单独派给 3 个独立草图子代理。
     - 二级标题 `Use Notes` — **solo + AI 实战用法**：① AI 会话可主动组合网页搜索／文档读取工具（查外部公开文档、开源仓库 README／CLI 设计）与本地代码检索工具（扫本仓 `git log`、`scrum/documents/` 或既有模块）快速收齐 3–5 张机制卡；② PO 随口提过的喜爱工具或直觉案例优先列入快扫清单；③ 保持轻量化：只产出结构化机制卡（记入所服务日志或 `IdeoBacklog.md` `## 3. Ideate`），绝不膨胀成几十页的竞品市场分析报告。
     - 二级标题 `Do Not Use When` — **三大禁区**：① **绝不替代真实用户访谈与共情（Never a substitute for user empathy）**——当团队连「真实用户在什么情境下卡住、到底在不在乎该问题」都未摸清时，桌面参考快扫给不出用户真实需求，必须先回 `Empathize` 执行 `Interview for Empathy` 等一手共情方法；② 单一明确的小改动无需硬凑外部参考走仪式；③ 严禁把快扫当成像素级照抄一家竞品或把多家功能全塞进一个版本的借口。

  3. **③ `methods/independent-solution-sketches.md`（多步独立草图 · `Ideate` · 无投票 + 完整吸收隔离子代理防趋同）**
     - 一级标题 `Independent Solution Sketches`（配标准 5 行作者原创 MIT 头部，`Modes: Ideate`）— 声明方法身份、授权与归属模式 `Ideate`。
     - 二级标题 `Use Before` — 触发句（与目录表 `Trigger` 一致），涵盖「把零散点子／参考机制推进为自包含具体方案草图」与「派全新隔离子代理分喂输入产出真正差异化路线」双重触发点。
     - 二级标题 `Method` — 方法正文容器：
       - 三级标题 `Purpose` — 说明一句话点子无法直接评估优劣，而多人／多上下文看着同一份示例一起讨论又会迅速趋同；通过「个体内部多步变体递进 + 跨子代理严格上下文隔离」，直接产出若干份具体、自包含、路线真正不同的方案提案供 PO 比较拍板。
       - 三级标题 `Steps for Each Independent Sketch` — 单个画手／子代理内部的 4 步递进法（**全程零投票、零贴点、零匿名打分仪式**）：① **收拢关键上下文（Gather key constraints and assigned input）**：只读入当前目标、风险问题、HMW 与分配给自己的那一份参考机制（或无外部参考），写下必须守住的硬边界；② **粗拟结构骨架（Rough out structural approaches）**：不急于定稿，先把组件关系、交互主干或数据流勾出初步草稿；③ **快速推演多组局部变体（Push rapid variations before settling）**：围绕最有潜力的 1–2 个骨架快速变出 3–4 种不同切法（如反转交互主次、换一种状态承载方式、砍掉一半步骤），打破第一直觉锚定；④ **收敛为单页自包含方案草图（Write one self-explanatory proposal card）**：取最扎实的一版整理成无需作者在旁口头解释即可独立读懂的单页方案（含直观短标题、3 格或分步关键界面／命令交互示意、**真实界面文案或命令输出而非占位符**、核心权衡与主要待验风险）。
       - 三级标题 `Multi-Agent Anti-Convergence Protocol` — **完整融入原 `details/ideo-ending.md:16` 全部 5 项防趋同操作要点**：① **互不可见的全新子代理（Isolated fresh subagents）**：当需要多套思路真正不同的方案时，主会话并行派生多个互不可见的全新子代理（`fresh subagents`，仅凭各自简报起步，绝不用会话 `fork` 或复制当前推理历史）各自按上述 4 步独立出图；② **各自独立参考灵感或无灵感（Separate inspiration per subagent — or none）**：给每个子代理提供相同的问题背景与硬约束，但分配各自不同的单张参考机制卡（来自 `Cross-Domain Reference Scan`），或留一个无外部参考的空白基线子代理；③ **严禁共用同一份参考摘要（Never share one combined example summary）**：绝不把多份参考合成一份通用示例摘要喂给所有子代理，防止它们向同一折中方案坍缩；④ **明示勿照抄当前实现（Do not copy the current implementation）**：在简报中显式要求子代理不要照搬或仅微调仓库现有实现，迫使其从问题本质重想结构；⑤ **宿主注入共享指令须记日志（Note host-injected shared instructions）**：若宿主环境仍自动向子代理注入共享的项目指令文件（如 `CLAUDE.md` / `AGENTS.md` 或承诺钩子），主会话须在所服务日志中如实注明这一共享上下文事实。
       - 三级标题 `Handover for Decision (No Voting)` — 明确产出多份独立自包含方案草图后，**不搞任何团队投票、贴点或计票仪式**：主会话将各方案原样（或配客观维度对照表：核心机制、满足的风险问题、实现／验证代价）呈交唯一人类决策者 **Product Owner** 选定方向（或由 PO 指定其中 2–3 个进入 `Prototype to Decide` 做低保真原型实测对比）。
       - 三级标题 `Neutral Example` — 自编中立小例：承接「CLI 定时备份工具异常恢复」，展示主会话派 3 个互不可见的全新子代理（A 拿 `dry-run` 差异预览卡、B 拿本地定额隔离区卡、C 无外部参考，均声明禁抄现有备份脚本并记下宿主自动加载 `AGENTS.md`），各自历经多变体推演后交回 3 份带真实终端输出文案的自包含单页方案卡，直接呈交 PO 决断。
     - 二级标题 `Use Notes` — 单方案深挖时可由当前 Developer 会话独自走完内部 4 步递进；需要 2–3 条真正不同路线时启用隔离子代理协议；所有草图重逻辑清晰与真实文案，不追求排版美观。
     - 二级标题 `Do Not Use When` — 尚处于需要快速抛洒几十个发散短点子的破冰早期（先用 `Brainstorming`），或方案路线早已单一明确、只需直接写工程任务拆分表时无需调用。

  4. **④ `methods/interaction-storyboard.md`（分镜故事板 · `Ideate, Prototype`）**
     - 一级标题 `Interaction Storyboard`（配标准 5 行作者原创 MIT 头部，`Modes: Ideate, Prototype`）— 声明方法身份、授权与横跨构思收口至原型蓝图的双模式归属。
     - 二级标题 `Use Before` — 触发句（与目录表 `Trigger` 一致），点明在 PO 选定方案方向之后、动手搭建原型之前，用于铺开端到端静态交互序列并提前暴露断层。
     - 二级标题 `Method` — 方法正文容器：
       - 三级标题 `Purpose` — 说明选定方案草图通常只画了最核心的 1–3 个亮点片段，若直接跳进写原型代码／做页面，中途会被大量「用户从哪进、点完跳去哪、报错显示什么」的琐碎空档拖垮；先用 **10–15 步首尾连贯的静态分镜**把完整体验串成一条线，能在零代码成本下暴露衔接断层、统一原型范围。
       - 三级标题 `Steps` — 4 步法：① **锚定真实开场第一格（Anchor a realistic opening trigger）**：不从新功能内部弹窗凭空开场，退后一步从用户在日常工作流中首次发现、唤起或撞见该功能的真实时刻画起（如看到报错行提示、打开日常主面板、敲入 `--help` 或收到通知摘要），让后续测试反应自然可信；② **逐格铺开 10–15 步连贯静态分镜（Lay out 10–15 connected static frames）**：从开场触发一路铺到目标结果达成，每格用简明文字框图、Markdown 分镜表或线框草图写清三要素：`What the user sees`（关键标题、真实按钮／命令文案，拒绝含糊占位词）、`User action`（用户的下一步点击或输入）、`System response / transition`（流向下一格的状态变化）；③ **暴露断层并克制填坑（Expose gaps without inventing scope creep）**：优先复用已选定方案草图中的现成片段；遇到前后接不上的断层时，只补齐验证核心风险假设所必需的最小过渡格，把非核心旁路显式标为「静态死胡同／本原型不响应」，绝不借画分镜现场发明新功能；④ **锁死体验体量并转交造原型（Cap the walkthrough scope for prototyping）**：全套分镜控制在单次用户测试约 15 分钟内可自然走完的长度（10–15 格），由 PO 确认分镜关键取舍后直接作为低保真原型的唯一施工蓝图。
       - 三级标题 `Neutral Example` — 自编中立小例：**「CLI 备份恢复的 12 格静态交互分镜表」**——从第 1 格「用户在终端发现配置损坏、运行 `backup-tool --help` 看见 `restore` 子命令」开场，逐格串起快照列表、差异预览、隔离区空间校验（画分镜时提前暴露出原草图漏掉的「本地隔离区空间不足时如何提示降级」断层并补齐第 7 格）、执行恢复、打印一键撤销口令至第 12 格校验成功，同时显式标注「远端对象存储恢复参数」为静态死胡同不进原型。
     - 二级标题 `Use Notes` — 在纯文本 Markdown 日志中直接用 `Frame # | Scene / UI Copy | User Action | Next State / Gap Note` 四列分镜表或 ASCII 线框块即可高效呈现，无需绘图软件；牢记分镜服务于粗糙、快速、用完即弃的学习型原型（`prototype-not-increment`），绝非正式生产增量的详设文档。
     - 二级标题 `Do Not Use When` — 仅向利益相关者讲述用户痛点故事（用 `Storytelling`）、排演线下真人服务角色与肢体互动（用 `Scenes/Props/Roles` 或 `Improvise to Life`），或仅测试单个孤立文案／单变量微调（用 `Identify a Variable`，无需铺 10–15 格长链）时不用。

---

**二、旧纪律移除、D1 轻指向、45 篇计数与活文档全量改动表**

- **合入 Sprint 30 后的按模式最终计数核准（`38` d.school + `3` Sprint 30 原创 + `4` Sprint 31 原创 = **`45 篇`**）**：
  - `Empathize`：基线 `13` → Sprint 30 后 `14`（`+ Risk & Fear Questions`）→ **本期后 `15`**（`+ Scope the Challenge`）
  - `Define`：基线 `13` → Sprint 30 后 `16`（`+ End-State Goal; Risk & Fear Questions; Sprint Map`）→ **本期后 `16`**（不变）
  - `Ideate`：基线 `13` → Sprint 30 后 `13` → **本期后 `16`**（`+ Cross-Domain Reference Scan; Independent Solution Sketches; Interaction Storyboard`）
  - `Prototype`：基线 `10` → Sprint 30 后 `10` → **本期后 `11`**（`+ Interaction Storyboard`）
  - `Test`：基线 `13` → Sprint 30 后 `13` → **本期后 `13`**（不变）
- **`README*.md`、`docs/`、`dsh/`、`scripts/` 额外扫描核实结论（回应 `§2.2` 二待查项）**：
  - 在 `429741e` 基线下对 `README.md`、`README.zh-CN.md`、`docs/{quick-start,quick-start.zh-CN,glossary,maintaining,maintaining.zh-CN,project-agents,project-agents.zh-CN}.md`、`dsh/`、`scripts/` 做全量正则扫描：**「4 条纪律 / 4 条操作纪律 / four operational / Four operational / 隔离子代理 / 旧纪律句柄」均为 0 命中**（`docs/glossary.md:32` 的 `fresh subagent / 全新子代理` 指向 `names` / `fresh-subagent` 通用词条，与旧纪律无关，保持不动）。
  - **跨冲刺双语联动核对点**：Sprint 30 计划在 `README.md:172` 与 `README.zh-CN.md:172`「License and attribution / 授权与署名」段补注 `ideo-kernel/methods/` 下含作者原创 MIT 方法；阶段 B 执行 `git merge main` 后将立即核查该两处（及 `docs/glossary.md:3`）——若 Sprint 30 写有具体篇数（`3` / `three`），同步改准为 **`7` / `seven`**；若为不带数字的泛指说明则保持零改动。
- **逐文件精确改动清单（全部归入阶段 B 执行；实核 9 份插件活文件共 16 行 + `ATTRIBUTION.md` + `README*.md` 条件联动）**：

  | 文件路径 | 基线行位（`429741e`） | 阶段 B（`git merge main` 后）精确改动内容 | 与 Sprint 30 共用 | D1 / 校验约束 |
  | --- | --- | --- | --- | --- |
  | `plugins/ideo-scrum/skills/memory/SKILL.md` | `:88` | 整行删除 `## The five modes and the IDEO log` 下的旧纪律句柄行；完整保留 `open-ideo-log`、`diverge-first`、`prototype-not-increment`、`keep-test-evidence`、`ideo-log-ends` | **是** | YAML `description`（353 字符）零改动 |
  | `plugins/ideo-scrum/skills/memory/details/ideo-ending.md` | `:3, :13, :15–18` | ① `:3` `the four operational disciplines` → `the three operational disciplines`，句末句柄列表移去旧句柄；② `:13` `## Four operational disciplines` → `## Three operational disciplines`；③ `:15` **按 D1 在第 1 条 `diverge-first` 句末补半句轻指**：`; when distinct self-contained proposals are needed, use ../ideo-kernel/methods/independent-solution-sketches.md.`；④ 删除原 `:16` 第 2 条，将原 `3.`、`4.` 重编号为 `2.`、`3.` | 否 | **D1 落点 1**；跨技能路径用 `../ideo-kernel/...` |
  | `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md` | `:8–9, :19, :25, :27, :51–57` + 方法表 | ① `:8–9` 原创 MIT 方法说明由 Sprint 30 的 3 篇扩为 **7 篇**（38 Bootleg `CC BY-NC-SA 4.0` + 7 原创 `MIT` = **45 篇**）；② **实核新增抓出 `:19` 与 `:25`**：`:19` `the four operational disciplines (diverge first, isolated subagent sketches, ...)` → `the three operational disciplines (diverge first, ...)`，`:25` `Four operational rules` → `Three operational rules`，`:27` 整行删除旧纪律项；③ 按模式分组更新为 `Empathize (15)`、`Define (16)`、`Ideate (16)`、`Prototype (11)`、`Test (13)` 并补入对应方法名，总篇数改为 45；④ `Method Catalog` 表在 `Empathize` 组末插 `Scope the Challenge` 1 行、在 `Ideate` 组末插 `Cross-Domain Reference Scan`、`Independent Solution Sketches`、`Interaction Storyboard` 3 行 | **是** | 原 38 行 + Sprint 30 3 行一字不改；YAML `description`（894 字符）零改动 |
  | `plugins/ideo-scrum/skills/memory/details/flow-maps.md` | `:16, :34, :60, :72` | 4 处 Mermaid 节点／连线文案均移去旧纪律句柄名（保留 `diverge-first` 等其余句柄及 Sprint 30 对冲刺前段与看板源节点的更新） | **是** | 保持 `flowchart TD` 节点引号与语法有效 |
  | `plugins/ideo-scrum/skills/memory/details/sprint.md` | `:16` | 移去括号内旧句柄，**按 D1 补半句轻指**：`read ../ideo-kernel/IDEO-modes/ideate.md first and diverge before converging (diverge-first; for distinct proposals, see ../ideo-kernel/methods/independent-solution-sketches.md); straightforward small changes need no ceremony.` | **是** | **D1 落点 2**；保留 Sprint 30 对 `:19, :41, :64–67` 的改动 |
  | `plugins/ideo-scrum/skills/sprint-kernel/SKILL.md` | `:35`（合入后按段定位） | 在 `## Using IDEO Modes Across a Sprint` 首段移去 `using isolated fresh subagents when distinct approaches are needed; ` 与旧纪律句柄，收束为 `(Memory diverge-first)` | **是** | **严禁触碰**末尾内联 SGEP `Sprint Backlog` 摘录（`check_dsh.mjs` 字节级校验）与 YAML `description` |
  | `plugins/ideo-scrum/commands/developer.md` | `:33` | `(Memory diverge-first, ...)` 移去旧纪律句柄，改为 `(Memory diverge-first)` | 否 | 命令文件不加文件头两行（`AGENTS.md:46`） |
  | `plugins/ideo-scrum/template/ideo-backlog-template.md` | `:21` | `## 3. Ideate` 注释移去旧句柄，**按 D1 补半句轻指**（仿 `sprint-backlog-template.md:37` 写法，免复制到下游项目成死相对路径）：`<!-- Diverge before converging (Memory diverge-first; for distinct self-contained proposals, read \`methods/independent-solution-sketches.md\` in the \`ideo-kernel\` skill); record the ideas or options and the one the Product Owner picked. -->` | **是**（Sprint 30 微调 `:3` `For:`） | **D1 落点 3**；五模式五章标题零增删 |
  | `plugins/ideo-scrum/template/sprint-backlog-template.md` | `:37`（合入后定位 `## 3. How` 注释） | `(Memory diverge-first, ...)` 移去旧纪律句柄，改为 `(Memory diverge-first)` | **是** | 完整保留 Sprint 30 新 `2 + 2` 前段模板改动 |
  | `ATTRIBUTION.md` | `§原创`、`§3`、`§3.2` | 在 Sprint 30（38 + 3 = 41）基础上增列本期 4 篇 MIT 文件名，将 `methods/` 登记总数更新为 **45 篇**（38 篇 2018 Bootleg `CC BY-NC-SA 4.0` + 7 篇插件作者原创 `MIT`） | **是** | 与 7 份原创文件头 `Source` / `License` 一致 |
  | `README.md` & `README.zh-CN.md` | `:172`（条件联动） | 合并 Sprint 30 后核查授权段：若 Sprint 30 写明「3 篇 / three」原创 MIT 方法，则同步改为 **「7 篇 / seven」**；若为泛指无具体数字则零改动 | **是** | 跑 `check_docs.py` 保中英标题／表格／链接 1:1 对称，保持 `**v0.8.0**` |

- **零改动与历史豁免边界**：
  - `plugins/ideo-scrum/skills/ideo-kernel/IDEO-modes/*.md`（含 `prototype.md`）、原 38 篇 d.school `methods/*.md`、Sprint 30 新增 3 篇 `methods/*.md`、`hooks/`、`dsh/`、看板文件、4 个顶层 skill YAML `description`、版本号 `0.8.0`、`AGENTS.md` / `CLAUDE.md` 均 **零改动**；
  - `CHANGELOG.md:8`、`scrum/documents/sprint/sprint-28-drop-design-sprint.md:30`（及 `sprint-29-*.md` 等已归档历史记录）按历史事实豁免不回改；`scrum/ProductBacklog.md` 中 `PBI-119`（因 `f70f442`／`8d22185` 行号已移至 `L139`，阶段 B 合并后按编号 `PBI-119` 定位）仅在收官 Review 时按 `fresh-at-review` 移入 `§3.2`。

---

**三、错峰并行两阶段工作项表（`≤ 1 会话`，待 `go-ahead` 后启动，当前均不打 `✓`）**

- **阶段分界纪律**：**阶段 A**（`119-A1`、`119-A2`）仅涉及 4 个全新独立文件，与 Sprint 30 零文件交集，获得 PO `go-ahead` 后可立即先行撰写并送全文审阅；**阶段 B**（`119-B1`～`119-B3`）触及共用活文件，**硬性等待 Sprint 30 先合入 `main` 并在本分支完成 `git merge main` 后**方可动手。

| # | Work item | Output | Done when |
| --- | --- | --- | --- |
| 119-A1 | [阶段 A · 零冲突可先行] 原创撰写 ① `scope-the-challenge.md` 与 ② 旗舰篇 `cross-domain-reference-scan.md` 并完成全文审阅落盘 | `plugins/ideo-scrum/skills/ideo-kernel/methods/scope-the-challenge.md`、`cross-domain-reference-scan.md` | ✓ 2026-12-09 SM 逐字 `full-text-review` PASS 且 PO 于 `18:34+08:00` 回复「可以，认同」确认；两文件（纯 LF，`4,279 B` / `7,843 B`）具备统一作者原创 MIT 5 行头部与 `Use Before / Method / Use Notes / Do Not Use When` 四节；② 在 `Use Before` 与 `Method` 开篇讲透补齐桌面参考快扫空白的重要性与 4 类精确触发时机，含「3–5 个同业／异业／自有参考 → 拆可迁移机制 → 借与不借卡 → 分散单喂下游草图禁共用摘要」完整闭环、solo + AI 检索用法及「不替代真人访谈」禁区；自编中立小例零商业书籍原文／专属步骤名／案例名 |
| 119-A2 | [阶段 A · 零冲突可先行] 原创撰写 ③ `independent-solution-sketches.md`（融合隔离子代理防趋同、无投票）与 ④ `interaction-storyboard.md` 并完成全文审阅落盘 | `plugins/ideo-scrum/skills/ideo-kernel/methods/independent-solution-sketches.md`、`interaction-storyboard.md` | ✓ 2026-12-09 SM 逐字 `full-text-review` PASS 且 PO 于 `18:34+08:00` 回复「可以，认同」确认（并已将 `:45` `heat-map voting` 泛化为 `sticker scoring`）；两文件（纯 LF，`7,175 B` / `6,420 B`）符合 MIT 原创四节骨架与版权红线；③ 零任何投票／贴点／计票仪式，单画手 4 步多变体递进清晰，且一字不漏吸收原 `details/ideo-ending.md:16` 全部 5 项防趋同操作要点；④ 写清自然开场格、10–15 步连贯静态交互分镜及暴露断层／标死胡同规则 |
| 119-B1 | [阶段 B · 待 Sprint 30 合入 `main` 后] 执行 `git merge main`，清理 8 份活文件旧纪律句柄、改准 3 条纪律并补齐 3 处 D1 轻指向 | 合并最新 `main` 后的 `memory/SKILL.md`、`memory/details/{ideo-ending,flow-maps,sprint}.md`、`sprint-kernel/SKILL.md`、`commands/developer.md`、`template/{ideo-backlog-template,sprint-backlog-template}.md` | ✓ 2026-12-09 本分支快进合入含 Sprint 30 收官的 `main` `7fdf02d`；8 份文件旧纪律句柄清零、`ideo-ending.md` 纪律数 4→3 改准；`ideo-ending.md`、`sprint.md`、`ideo-backlog-template.md` 3 处按 D1（含 `nit-2`）补妥指向 `independent-solution-sketches.md` 的半句轻指引；`sprint-kernel/SKILL.md` 末尾 SGEP 摘录与顶层 YAML `description` 零改动 |
| 119-B2 | [阶段 B · 待 Sprint 30 合入 `main` 后] 更新 `ideo-kernel/SKILL.md`（45 篇目录与 3 条纪律）、`ATTRIBUTION.md`（38+7=45）及双语 `README*.md` / `docs/glossary.md` 原创计数核对 | `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md`、`ATTRIBUTION.md`、`README.md`、`README.zh-CN.md`、`docs/glossary.md` | ✓ 2026-12-09 `ideo-kernel/SKILL.md`（LF `16,425 B`）顶部三处改准为 3 条纪律，按模式分组核准为 `Empathize 15 / Define 16 / Ideate 16 / Prototype 11 / Test 13`，目录表增列 4 篇至 45 篇且原 38 篇 + Sprint 30 3 篇行零改动；`ATTRIBUTION.md` 准确登记 38 Bootleg + 7 原创 MIT = 45；`README.md:172`、`README.zh-CN.md:172` 与 `docs/glossary.md:3,5` 同步由「三份／three」更新为「七份／seven」 |
| 119-B3 | [阶段 B · 施工自检与冻结判据] 冻结 `§2.2` Test 判据、跑通开发期全套轻测与拆分词零残留核验并提请进入 `## 5. Test` | `SprintBacklog.md`（`§2.2` 判据冻结确认、`§4` 与 `## 5. Test` 开发者施工自检证据记录） | ✓ 2026-12-09 `claude plugin validate --strict plugins/ideo-scrum`、`node --test scripts/check_dsh.mjs`（11/11）、`npm pack --dry-run --json --ignore-scripts`（98 文件含 45 篇 `methods/*.md`）、`python -X utf8 -I scripts/check_docs.py`（188 links, 0 errors；`--selftest` 19/19）、`check.py selftest`（81/81）全绿；仓外拆分词扫描确认活路径旧纪律句柄、`four operational`、排除 `independent-solution-sketches.md` 后的紧邻 `isolated subagent` 与版权敏感词均为 0，原 41 篇 `methods/*.md` 与 5 篇 `IDEO-modes/*.md` `git diff 7fdf02d` 为 `0 B`；功能增量已提交为 `a00e426`，现停在正式 `Test` 前报请审阅与放行 |

**Key choices**

- **将 ② `Cross-Domain Reference Scan` 的「重要性 + 何时触发 + 分喂下游防趋同」做在三层入口上（回应 `Q1` 与 PO 重点指示）**：不仅在方法正文开篇专设 `Why This Matters and When to Trigger It` 列出 4 类触发信号，还把核心触发条件与「提炼可迁移机制而非白纸硬想或照抄单一竞品」直接浓缩进 `ideo-kernel/SKILL.md` 目录表的单句 `Trigger` 与文件顶部 `## Use Before`，并在第 4 步硬性规定「不同参考分散单喂下游独立草图、禁汇总共用摘要」，让 AI 只扫目录表就能在构思发散前精准命中它，读完单页就能直接与 ③ 闭环衔接。
- **把防趋同协议迁入 ③ `Independent Solution Sketches` + 3 处 D1 轻指向双保险（回应 `Q2`）**：常驻 `memory/SKILL.md` 移去仅特定构思场景用到的隔离子代理细则，恢复 3 条跨全周期通用底线；同时在 `independent-solution-sketches.md` 的 `Trigger` 中显式保留 `dispatching isolated fresh subagents with separate inputs so options do not converge`，并在 `ideo-ending.md`、`sprint.md`、`ideo-backlog-template.md` 三处发散入口按 **D1** 留下半句相对路径轻指，确保移除常驻纪律后多路线防趋同能力零折损。
- **表内按主模式聚类插入 + 零触碰既有 41 行（回应 `Q3`）**：`Scope the Challenge` 插在 `Empathize` 组末，其余 3 篇插在 `Ideate` 组末，延续既有 `Method Catalog` 从 `Empathize` 到 `Test` 的阅读流向；原 38 篇 Bootleg 行与 Sprint 30 3 行一字不改，既避免与 `PBI-115` ④ 冲突，也将阶段 B 合入 `main` 时的文本冲突面压到最小。
- **`outline-first` 直接内嵌于 `## 3. How` 一次送审**：将 4 篇新持久方法文档的精确文件名、头部、逐级标题与每段内容说明完整写入本章第一部分，使 Scrum Master 审阅 `How` 时即可同步完成大纲把关；获 `go-ahead` 进入阶段 A 后再按 `full-text-review` 提交逐字全文供批注。

**Risks and open points**

- **`ideo-kernel/SKILL.md` 预计净增字节数估算与 `PBI-112` 篇幅边界**：阶段 B 在 `ideo-kernel/SKILL.md` 删除 `:19` 短语与 `:27` 整行约 **`-220 B`**，新增 `:8–9` 署名文件名（约 `+115 B`）、`:51–55` 按模式分组追加 5 处方法名（约 `+134 B`）及 `Method Catalog` 表 4 行（约 `+1,125 B`），**Sprint 31 自身预计净增约 `+1,150 B`（`+1.05 ~ +1.25 KB`）**；叠加 Sprint 30（约 `+0.9 KB`）后全文件约 `16.3–16.7 KB`。顶层 YAML `description` 维持 **894 字符**（`≤ 1024`，零改动）；DSH 宿主对超 8192 字符技能正文的剪枝议题由既有 `PBI-112` 专项统筹，本期不削改原 38 篇正文。
- **验证命令采用「仓外单行拆分词拼接」规避自命中（依记忆 `evidence-script-split-old-words`）**：`T4`（旧纪律句柄、`four operational` 与不区分大小写的 `isolated subagent` 清零）与 `T5`（商业书籍作者／书名／出版社／专属步骤与案例词清零）核验时，不在 `scripts/` 下落盘含完整敏感词的脚本，也不在命令字面量中连写旧词，统一使用 `python -X utf8 -I -c` 在内存中按两段字符串拼接（如 `'isolated-' + 'sketches'`、`'four ' + 'operational'`、`'isolated ' + 'subagent'`）仅扫描活路径（`plugins/`、`dsh/`、`docs/`、`README*.md`、`scripts/`、`ATTRIBUTION.md`），防止测试命令或证据脚本自身制造假阳性命中。
- **阶段 B 等待 Sprint 30 先合入 `main` 的顺序依赖**：`ideo-backlog-template.md`（Sprint 30 微调 `:3` `For:`，本冲刺按 D1 改 `:21` 注释）与 `README*.md:172`（Sprint 30 补注原创 MIT 方法）亦属两期交集文件，已全部纳入阶段 B 清单；在 Sprint 30 合入 `main` 前，本分支绝不提前修改阶段 B 的任何文件，从根源上消除并行合并返工。
- **`hooks/` 与 `dsh/` 零影响确认**：已核实 `dsh/`（含 `dsh/locale/{en,zh}.json`）、`package.json`（按 `plugins/ideo-scrum/skills/` 整目录打包，自动纳入新增 4 篇 `methods/*.md`）与 `hooks/commitments.sh` 均不硬编码方法篇数或旧纪律句柄，无需改动。

- **SM 独立审阅（`2026-12-09 18:13+08:00`，基于 `worktree-sprint-31-ideo-extra-methods` @ `429741e`）**：**PASS（0 阻塞，4 条 nit，施工随手带修）**——`nit-1`：汇总行数 `L154/L241/L297` 的「15 处」改为实核 **16 行**（改动表 `L246` 已含 `ideo-ending.md:13`）；`nit-2`：`cross-domain-reference-scan.md`（`L201`）引兄弟文件用 `./independent-solution-sketches.md`，`ideo-backlog-template.md:21`（`L252`）改仿 `sprint-backlog-template.md:37` 写 `` `methods/independent-solution-sketches.md` in the `ideo-kernel` skill ``；`nit-3`：4 篇头部 `Text status:` 四个节名补反引号（`` `Use Before`, `Method`, `Use Notes`, and `Do Not Use When` ``）以逐字对齐 Sprint 30 `end-state-goal.md:8`，公开插件示例（`L202` 参考 ④）把 `UTC+8` 改为通用 `UTC`；`nit-4`：阶段 B 合入含 `f70f442`／`8d22185` 与 Sprint 30 的 `main` 后按编号 `PBI-119` 定位（原 `L140` 已变为 `L139`），`T4` 拆分扫描补查 `'isolated ' + 'subagent'`（不区分大小写）。

Go-ahead: `2026-12-09 18:15+08:00` — **PO 批准 `How`（含 `outline-first` 四篇大纲）并放行阶段 A（`119-A1` + `119-A2`）**（决策者：PO SeaPawn；引用选项 A 原话：「`go`」；当时 `§1.1` Sprint Goal 原文快照：`工具趁手、发散不撞车：遇到复杂或陌生设计题时，在 IDEO 工具箱里就能直接拿来定界、参考跨界做法、独立出多变体草图并铺出分镜，不必另起设计冲刺或翻找分散规矩；AI 知道何时主动借力参考，也不会互相趋同。`；**授权边界**：仅在 `worktree-sprint-31-ideo-extra-methods` 落盘 4 篇独立原创 MIT 方法文件并带修阶段 A 相关 nit，完成后停在阶段 B 前交 SM 做逐字 `full-text-review` 并等待 Sprint 30 合入 `main`；**不含**阶段 B 共用文件改动，**不含** `git commit / merge / tag / push`）。

Go-ahead（升级至选项 B）: `2026-12-09 18:16+08:00` — PO 将放行范围升级为一次放行阶段 A + B 至本地提交、停在 Test 前（决策者：PO SeaPawn；原话：「走这个把，大胆一点」；当时 `§1.1` Sprint Goal 原文快照：`工具趁手、发散不撞车：遇到复杂或陌生设计题时，在 IDEO 工具箱里就能直接拿来定界、参考跨界做法、独立出多变体草图并铺出分镜，不必另起设计冲刺或翻找分散规矩；AI 知道何时主动借力参考，也不会互相趋同。`；仍硬守 Sprint 30 先合入 `main` 后再进阶段 B；不含合入 `main` / tag / push）。

## 4. Increment notes

- `2026-12-09 17:24+08:00` — 按 PO 指示暂停并删除此前误用宿主随机名工作树 `sleepy-gauss-6d3c31` 的旧会话 `local_0bc282d2-6aa9-4e2f-93f9-1ff47afc1d41`（残留空工作树目录 `sleepy-gauss-6d3c31` 与分支 `claude/sleepy-gauss-6d3c31` 待回主检出摘除）；SM 原生创建 `S:\IDEO-Scrum\.claude\worktrees\sprint-31-ideo-extra-methods`（分支 `worktree-sprint-31-ideo-extra-methods`），从 `0fd1c43` 执行 `git merge --ff-only main` 追平本地 `main` `632c534`（依记忆 `enter-worktree-check-local-main`）。
- `2026-12-09 17:29+08:00` — **约定偏离记录（自狗食）**：按 PO 要求直接提前采用 Sprint 30 定案的新 `2 + 2` 前段模板结构（`1.2 风险假设／恐惧问题` 替代旧 `1.2 Definition of Done`，`2.1 Map` 替代旧 `2.1 Product Backlog Items` 五列重抄表，核验重点与产品 DoD 单行回查链迁入 `§2.2` 六及顶部元信息行；`PBI-119` 原行暂存于 Sprint 30 未提交工作区 `scrum/ProductBacklog.md:140`，快照附于 `§2.2` 开头）。
- `2026-12-09 17:34+08:00` — 已切回主检出 `main` 单独提交 `429741e`（`docs(backlog): 补充 PBI-115 备注 ④⑤ 并登记 PBI-119`），还原 Sprint 30 脏 `ProductBacklog.md`，将本分支 `git merge --ff-only main` 追平至 `429741e`，并已彻底删除残留目录 `sleepy-gauss-6d3c31` 与分支 `claude/sleepy-gauss-6d3c31`。
- `2026-12-09 17:34+08:00` — 当前工作区未提交文件：仅 `scrum/sprint-31-ideo-extra-methods/SprintBacklog.md`（Why 已锁定、What 已定案，已授权进入 How）。
- `2026-12-09 17:55+08:00` — `sprint-31-dev`（`local_0a0d4962-a933-4f9b-99fe-b5b04524c539`）确认 `cwd` 切入本 worktree（`worktree-sprint-31-ideo-extra-methods` @ `429741e`）后，将 `§2.1` 估点（`PBI-119 = M`）及 `## 3. How` 完整方案计划正式写入本日志：固化 4 篇作者原创 MIT 方法（`scope-the-challenge.md`、`cross-domain-reference-scan.md`〔旗舰篇，在 `Trigger`、`Use Before` 与 `Method` 开篇三层讲透重要性、4 类精确触发时机及分散喂下游防趋同闭环〕、`independent-solution-sketches.md`〔零投票，完整吸收全部 5 项隔离子代理防趋同要点〕、`interaction-storyboard.md`）的逐级大纲（`outline-first`）与中立小例；核清 9 份插件活文件共 15 处行位（增抓出 `ideo-kernel/SKILL.md:19, :25`）、3 处 D1 轻指向、45 篇最终按模式计数（`15/16/16/11/13`）、`ATTRIBUTION.md`（38+7=45）及 `README*.md` / `docs/` 扫描结论（纪律措辞 0 命中，阶段 B 核对 `README*.md:172` 原创计数）；拆出阶段 A（2 项）与阶段 B（3 项）共 5 个 `≤ 1 会话` 工作项，估算 `ideo-kernel/SKILL.md` 本期净增约 `+1.15 KB`。现停在 `How` 交 Scrum Master 审阅（未施工、未提交）。
- `2026-12-09 18:19+08:00` — **阶段 A（`119-A1` + `119-A2`）4 篇原创 MIT 方法落盘完成，待 SM 逐字 `full-text-review`**：`sprint-31-dev`（`local_0a0d4962-a933-4f9b-99fe-b5b04524c539`）依 PO `18:15+08:00` 阶段 A `go-ahead` 在本 worktree 新建落盘 `plugins/ideo-scrum/skills/ideo-kernel/methods/{scope-the-challenge,cross-domain-reference-scan,independent-solution-sketches,interaction-storyboard}.md`（LF 换行，暂不在 `119-A1`/`119-A2` 打 `✓`），并一并带入 SM 4 条 nit（`nit-1`：`How` 汇总数由 15 处更正为实核 **16 行**，保留上方 `17:55+08:00` 历史注记原貌不回改；`nit-2`：`cross-domain-reference-scan.md` 兄弟引用采用 `./independent-solution-sketches.md` 且更新阶段 B `ideo-backlog-template.md:21` 计划句式；`nit-3`：4 篇头部 `Text status:` 四节名加反引号对齐 Sprint 30，公开示例用通用 `UTC`；`nit-4`：阶段 B 备注 `ProductBacklog.md` 改按 `PBI-119` 编号定位、`T4` 补查不区分大小写的 `'isolated ' + 'subagent'`）。所有阶段 B 文件与既有文件零改动，零 git 提交，现停步交 Scrum Master 做逐字 `full-text-review`。
- `2026-12-09 18:24+08:00` — **记录 PO 选项 B 授权升级并停在阶段 B 硬屏障前**：按 SM 转交记录 PO `2026-12-09 18:16+08:00` 选项 B 授权升级（原话：「走这个把，大胆一点」；保留 `18:15+08:00` 原 `Go-ahead:` 行不删，在下方追加选项 B 升级行并更新顶部 `Now`）。阶段 A 产物暂不提前单独 commit，待 SM 完成 4 篇新方法逐字 `full-text-review` 且 Sprint 30 合入 `main` 后，再执行 `git merge main` → 阶段 B（`119-B1`～`119-B3`）→ 本分支本地提交，停在 `## 5. Test` 前。
- `2026-12-09 19:10+08:00` — **阶段 A `full-text-review` 通过 + Sprint 30 合入 `main` 解冻 + 阶段 B（`119-B1`～`119-B3`）施工与本地提交完成（停在正式 `Test` 前）**：
  - **阶段 A 逐字审阅与微调**：SM 逐字 `full-text-review` **PASS（0 阻塞）**，PO 于 `2026-12-09 18:34+08:00` 回复原话「可以，认同」（并于 `19:01+08:00` 回复「可以的，执行即可。」确认收官 Sprint 30 联动解冻本分支）；已将 `119-A1`/`119-A2` 标为 `✓ 2026-12-09`，并将 `independent-solution-sketches.md:45` 的 `heat-map voting` 泛化为 `sticker scoring`（文件保持纯 LF，`7,175 B`）。
  - **合并 `main`（`7fdf02d`）**：在 `worktree-sprint-31-ideo-extra-methods` 执行 `git merge main`，零冲突 Fast-forward 至 `7fdf02d`（含 Sprint 30 合并提交 `7029742` 与收官提交 `7fdf02d`，以及 `f70f442`、`8d22185`）。
  - **`119-B1` & `119-B2` 活文件与双语文档更新**：清理全部 9 份插件活文件（基线 16 行）的旧纪律句柄并将纪律数改准为 3 条（保留 `diverge-first`、`prototype-not-increment`、`keep-test-evidence`，完整保留 Sprint 30 的新 `2 + 2` 模板、3 篇原创方法、`product-log.md:10` 及 `sprint-kernel/SKILL.md` 末尾内联 SGEP 摘录）；在 `ideo-ending.md:15`、`sprint.md:16` 与 `ideo-backlog-template.md:21`（仿 `sprint-backlog-template.md` 句式）补齐 3 处 **D1** 轻指向；更新 `ideo-kernel/SKILL.md` 至 **45 篇**（按模式 `15 / 16 / 16 / 11 / 13`，LF 字节数 **`16,425 B`**，相对 `7fdf02d` 的 `15,133 B` 净增 `+1,292 B`，磁盘 `16,540 B`；YAML `description` 维持 `894` 字符零改动）；更新 `ATTRIBUTION.md`（第 5、44、64 行登记 38 Bootleg + 7 原创 MIT = 45 篇）；同步更新 `README.md:172`（`seven original methods`）、`README.zh-CN.md:172`（`七份原创方法`）以及实核抓出的 `docs/glossary.md:3,5`（`seven MIT-licensed methods` / `七份原创方法`）。
  - **本地提交划分（依 `AGENTS.md:22` 逐文件 `git add`）**：① 功能增量提交 **`a00e426`**（`feat(ideo-kernel): 新增 4 篇原创 MIT 方法并收敛 Memory 操作纪律为 3 条 (PBI-119)`，17 files changed, 271 insertions, 32 deletions）；② 本日志与 `§2.2` 判据冻结／开发者自检证据提交紧随其后。`scrum/ProductBacklog.md`、`hooks/`、`dsh/`、`board/`、`.claude/agents/`、`AGENTS.md`、`CLAUDE.md`、版本号 `0.8.0`、原有 41 篇 `methods/*.md` 与 5 篇 `IDEO-modes/*.md` 全部 **0 改动**；未执行合入 `main`、`tag` 或 `push`，现停在正式 Sprint Test 前等待 SM 复核与 PO 阶段授权。
- `2026-12-09 19:44+08:00` — **PO 全部放权记录（依 `AGENTS.md` 逐字登记）**：PO SeaPawn 授权 Sprint 31 与 Sprint 32 自动推进至 Review & Retro 收官完结，**原话**：「你来做就行，现在给你们授权，每个都做到review retro自动完成，每个都做完即可，中间不需要我来参与了，包括32，好吧？全都全部自动施工完毕即可」。**仍回 PO 的事（绝不越权）**：① 改 `Product` / `Product Goal` 或削弱 `DoD`；② 改版本号与 `git push`／对外发布（版本暂保 `0.8.0`，不推送）；③ 取消冲刺；④ 推翻 PO 说过的话（含 Sprint 31 新方法压至 `~50` 行、零投票、保留跨界参考快扫重要性与 5 项防趋同要点；不动 `AGENTS.md` / `CLAUDE.md`）；⑤ PO 点名要看的品味。
- `2026-12-09 19:45+08:00` — **SM 在全权范围内裁定 Sprint 31 修订方案：采用选项 A**（理由：① 落实 PO `19:40+08:00` 硬品味「基本上 50 行左右就可以了，有三个都 60 多行了，不可取」；② 顺手闭合 `veteran-user` 盲审 `M1`，防 Sprint `How` 在 `IDEO_SCRUM_RULES=off` 或未翻 `details/sprint.md:16` 时退回 `IDEO-modes/ideate.md:41` 的三标准投票；③ 顺手修正 SM 审 `How` 时 `nit-2` 引入的 `L1` 相对路径基准差异，将 4 篇新方法统一回 Skill 根目录 `Base directory`，与 Sprint 30 及 `dsh/index.js:17` 一致；与并行 Sprint 32 零文件重叠）。
- `2026-12-09 19:52+08:00` — **执行选项 A 打包修订并完成本地提交 `1da193c`**：`sprint-31-dev`（`local_0a0d4962-a933-4f9b-99fe-b5b04524c539`）仅改动 7 个插件文件并提交 **`1da193c`**（`refactor(ideo-kernel): 精炼 4 篇原创方法至 50 行内并闭合盲审 M1/L1 (PBI-119)`，7 files changed, 76 insertions, 129 deletions）——4 篇新方法行数分别压至 **`42 / 48 / 49 / 46` 行**（纯 LF，`2,962 / 4,644 / 4,341 / 4,015 B`，核心要点零丢失）、4 篇相对路径全部改回 `ideo-kernel` 根目录基准（`L1` 闭合，`missing: []`）、3 处 Sprint `How` 入口补齐非门禁轻指（`M1` 闭合）；`ideo-kernel/SKILL.md` 及其他红线文件 0 改动。复验证据已记入 `### 5.3`，交回 SM 逐字复核并收官。

## 5. Test

> **开发者施工自检声明（依 `stage-gates`、`increment-notes` 与 `review-commit-vs-evidence-commit`）**：以下记录为 **开发者在 Increment 收尾期针对功能增量提交 `a00e426`（相对基线 `7fdf02d`）实跑的施工自检真实输出**，**不代表正式 Sprint Test 阶段已启动或已通过**。正式 Sprint Test 须待 PO 明确阶段放行，并完成 Scrum Master 独立审阅与全新「熟手」Stakeholder 子代理盲审后方可裁定。

| 对应项 | 实跑命令（于功能增量 `a00e426` 取证） | 真实输出与核验结论 |
| --- | --- | --- |
| **T1** 插件清单与结构 | `claude plugin validate --strict plugins/ideo-scrum` + Python 校验 4 个顶层 `SKILL.md` YAML `description` | `✔ These checks found nothing to report` / `✔ Validation passed`（exit 0，0 error / 0 warning）；4 个顶层 YAML `description` 字符长度分别为 `ideo-kernel: 894`、`scrum-kernel: 943`、`sprint-kernel: 940`、`memory: 353`（均 `≤ 1024`，且与 `7fdf02d` 逐字一致）；`ideo-kernel/SKILL.md` LF 字节数 **`16,425 B`**（磁盘 `16,540 B`） |
| **T2** DSH、打包、看板自测与相对路径 | `node --test scripts/check_dsh.mjs`；`npm pack --dry-run --json --ignore-scripts`；`python -X utf8 -I scripts/board_check/check.py selftest`；Python 相对路径解析核验 | `check_dsh.mjs`：**`11/11 pass`**（含 `sprint-kernel` 内联 SGEP `Sprint Backlog` 逐字节一致性校验通过）；`npm pack`：`@seapawn/ideo-scrum@0.8.0` `entryCount: 98`（`methods/` 全部 **45** 篇入包）；`check.py selftest`：**`81/81 ok`**（`failures: []`）；4 篇新方法内 19 处 `./...` / `../IDEO-modes/...` / `../../memory/...` 相对路径及 3 处 D1 指向共 **22 处** 全部解析存在（0 缺失） |
| **T3** 双语文档对称与死链 | `python -X utf8 -I scripts/check_docs.py`；`python -X utf8 -I scripts/check_docs.py --selftest` | `check_docs.py`：检查 9 份文档（含已更新的 `README.md`、`README.zh-CN.md`、`docs/glossary.md`）、`links_checked: 188`、`errors: []`；`--selftest`：`cases: 19, failures: [], selftest: ok` |
| **T4** 旧纪律清零与数量核对 | 仓外内存 `python -X utf8 -I -c` 拆分词扫描全部活路径（`plugins/`、`dsh/`、`docs/`、`README*.md`、`scripts/`、`ATTRIBUTION.md`） | `'isolated-' + 'sketches'`（不区分大小写）= **0**；`'four ' + 'operational'`（不区分大小写）= **0**；紧邻 `'isolated' + ' subagent'`（不区分大小写）仅命中专门承载防趋同协议的新文件 `independent-solution-sketches.md:22, 65`（排除该新文件后 = **0**）；按模式计数与表内 45 行逐项累加严格一致（`Empathize 15 / Define 16 / Ideate 16 / Prototype 11 / Test 13`） |
| **T5** 版权红线、LF 与既有文件完整 | 二进制字节核验 4 篇新文件 + 拆分词扫描商业书作者／出版商／专属步骤名（含 `heat-map voting`）／案例词 + `git diff 7fdf02d` 核对原 41 篇 `methods/*.md` 与 5 篇 `IDEO-modes/*.md` | 4 篇新文件均为纯 LF（`CR=False, ends_LF=True`）且头部 `Text status:` 与 Sprint 30 逐字一致；全部商业书作者姓氏、专属步骤名、公司／产品／人物案例词在全活路径均为 **0**（唯一一条 `'simon' + ' & schuster'` 位于未动分毫的 CC BY-SA 4.0 原文 `scrum-guide-expansion-pack-2026.1.md:530` 参考文献 `[20] Womack & Jones 1996 Lean Thinking`，属既有 SGEP 学术引用而非设计冲刺书籍）；原 38 篇 Bootleg 方法 + Sprint 30 3 篇方法 + 5 篇 `IDEO-modes/*.md` 相对 `7fdf02d` 的 `git diff` 均为 **`0 B`** |
| **T6（施工自检部分）** 脱敏与边界检查 | 扫描 `git diff 7fdf02d..a00e426` 与本日志全部新增行 | 0 凭据／令牌／私网地址／本地绝对隐私路径（活路径扫描仅有的路径字符串位于既有未改动的 `scripts/stranger_test/driver.py` 测试桩），日志时间戳均为 `UTC+8`，公开英文方法示例使用通用 `UTC`；禁改文件（`scrum/ProductBacklog.md`、`hooks/`、`dsh/`、`board/`、`.claude/agents/`、`AGENTS.md`、`CLAUDE.md`、`0.8.0` 版本号）均为 **0 改动**。*(注：T6 中的 SM 独立审阅、全新 Stakeholder 子代理盲审与 `Q1–Q4` 终局回标留待 PO 授权进入正式 Sprint Test 后执行。)* |

### 5.2 正式 Sprint Test、SM 复跑与独立盲审记录（`2026-12-09 19:42+08:00`，证据功能 SHA：`a00e426`，日志基线：`d4ca0ac`）

- **门禁与 PO 篇幅意见**：
  - `2026-12-09 19:33+08:00` — PO 放行进入正式 `Sprint Test` 并派 `veteran-user`（`熟手`，`model: opus`）独立盲审（原话：「全部同意你的推荐」）。
  - `2026-12-09 19:40+08:00` — PO 审看 4 篇新方法行数后提出硬品味要求（原话：「其实我觉得31的几个技能有点长了，基本上50行左右就可以了，不要那么长，有三个都60多行了，不可取」）。
- **SM 独立复核与全套亲跑校验（功能 SHA：`a00e426`）**：**PASS（0 阻塞）**
  - 红线路径与原有 41 篇 `methods/*.md` 0 改动；4 个顶层 YAML `description` 逐字不变（`894 / 943 / 940 / 353`）；`ideo-kernel/SKILL.md` LF **`16,425 B`**，按模式声明与实数严格等于 `15 / 16 / 16 / 11 / 13`，目录表 **`45` 篇**。
  - `independent-solution-sketches.md:45` 已改 `sticker scoring`；4 篇新方法纯 LF，19 处文件相对链接 `missing: []`；`ATTRIBUTION.md`、`README.md:172`、`README.zh-CN.md:172`、`docs/glossary.md:3,5` 均同步为 `seven`／`七份原创方法`；3 处 **D1** 轻指向准确。
  - 121 份活文件拆分词扫描：旧纪律句柄 `0`、`four operational` `0`、`isolated subagent`（排除新 `independent-solution-sketches.md`）`0`、凭据／用户绝对路径 `0`、交付物版权词 `0`（仅未触碰的上游 SGEP 参考文献既有 1 处书目）。
  - SM 亲跑命令：`claude plugin validate --strict plugins/ideo-scrum` **通过**；`node --test scripts/check_dsh.mjs` **11/11**；`npm pack --dry-run --json --ignore-scripts` → `@seapawn/ideo-scrum 0.8.0`、`entryCount: 98`（`methods/` **45 篇**）；`check_docs.py` **188 链 0 错** / `--selftest` **19/19**；`board_check selftest` **81/81**。
- **独立「熟手」Stakeholder 盲审（`.claude/agents/veteran-user.md`，派发参数 `model: opus`〔注：运行时未返回底层实际模型读回字段，按派发参数记〕，只读无 `Bash`）**：**判定 `有条件满意`（0 阻塞、1 中、2 低、1 建议）**——引用行位均已由 SM 复核证实：

  | 编号 | 严重度 | 位置 | 实核问题摘要 | 建议处置 |
  | --- | --- | --- | --- | --- |
  | M1 | 中 | `template/sprint-backlog-template.md:45`、`skills/sprint-kernel/SKILL.md:35-41`、`commands/developer.md:33`（对照 `IDEO-modes/ideate.md:39-41`） | Sprint `How` 内联构思入口仅指向含团队三标准投票原文的 `IDEO-modes/ideate.md`；在 `IDEO_SCRUM_RULES=off` 或未深翻 `details/sprint.md:16` 时，易漏掉 `cross-domain-reference-scan.md` 与 `independent-solution-sketches.md` | 本期顺手在 `sprint-backlog-template.md:45`、`sprint-kernel/SKILL.md:41`（及 `details/sprint.md:16`）补半句非门禁轻指，或移交 `PBI-115` ③ |
  | L1 | 低 | 新增 4 篇 `methods/*.md` 相对路径（对照 `end-state-goal.md:43` 与 `dsh/index.js:17`） | 本期 4 篇按 SM 审 How 时 `nit-2` 写成以 `methods/` 子目录为基准（`./...`、`../IDEO-modes/...`、`../../memory/...`），与 Sprint 30（`methods/...`）、`memory/details/*.md`（`../ideo-kernel/...`）及 `dsh/index.js:17`（以所属 Skill 根目录 `Base directory` 为基准）混用 | 随本次 50 行瘦身一并统一改为 **Skill 根目录基准**（`methods/...`、`IDEO-modes/...`、`../memory/...`） |
  | L2 | 低 | `SprintBacklog.md:4-5, 39, 310-322` | ① 施工期自检提前写入 `## 5. Test`（后续冲刺留在 `## 4`）；② `:39` 引 `ProductBacklog.md` 行号合入 `7fdf02d` 后现为 `:137` | 本节已补正式 Test 账面，不回改历史快照 |
  | S1 | 建议 | `ProductBacklog.md:137` | 收官移入 `§3.2` 时勿照抄英文旧纪律句柄原词，以免全仓扫描复燃命中 | 收官仿 Sprint 28 用中文「移除原隔离子代理草图 Memory 纪律（4→3 条）」 |

- **Output Done（`ProductBacklog.md §1.3`，4/4 通过，待后续瘦身提交复验）** / **Outcome Done（4/4 尚未观察）** / **`AC-119-1..5`**：全部 5 条 AC 静态与 SM 亲跑均通过。
- **`§1.2` 恐惧问题（`Q1–Q4` 终局回标：`是 / 否 / 尚未观察`）**：
  - `Q1`（跨界参考快扫是否会在发散前被主动调用）：**尚未观察**（待跨项目实战观察；若补 `M1` 可降低冲刺 `How` 漏触风险）
  - `Q2`（防趋同做法迁入独立草图后日常发散是否不丢失）：**尚未观察**（同上）
  - `Q3`（45 篇方法库下能否一眼区分相近方法）：**尚未观察**（熟手盲审确认静态边界清晰，待实战观察）
  - `Q4`（4 篇是否轻量可执行、无多人线下仪式残留）：**尚未观察（PO `19:40+08:00` 指出其中 3 篇超 60 行偏长，待压回 ~50 行）**
- **当前状态**：**待 PO 拍板合并修订范围**（3 篇压回 **≤ 50 行** + 是否同步带修 `M1` 与 `L1`）。

### 5.3 篇幅瘦身与盲审复修验证（2026-12-09 19:52+08:00）

- **证据绑定修订提交 SHA**：**`1da193c`**（`refactor(ideo-kernel): 精炼 4 篇原创方法至 50 行内并闭合盲审 M1/L1 (PBI-119)`，仅改动 7 个授权插件文件：`7 files changed, 76 insertions(+), 129 deletions(-)`；`ideo-kernel/SKILL.md`、`ATTRIBUTION.md`、`README*.md`、`docs/**`、`ProductBacklog.md`、原有 41 篇 `methods/*.md` 与 5 篇 `IDEO-modes/*.md` 均 `0 B` 改动）。
- **4 篇新方法瘦身后精确行数／字节数与 `L1` 路径基准实测**：

  | 文件（`plugins/ideo-scrum/skills/ideo-kernel/methods/`） | LF 行数（`splitlines` / `\n`） | LF 字节数 | 换行与头部／`Trigger` 核验 | `L1` Skill 根目录相对路径解析（以 `ideo-kernel/` 为基准） |
  | --- | --- | --- | --- | --- |
  | `scope-the-challenge.md` | **42 / 42**（`≤ 50`，原 47） | **2,962 B**（原 `4,279 B`） | `CR=False, ends_LF=True`；5 行 MIT 头与 `Use Before` 首句逐字匹配 `Trigger` | `methods/interview-for-empathy.md` → **存在** |
  | `cross-domain-reference-scan.md` | **48 / 48**（`≤ 50`，原 65） | **4,644 B**（原 `7,843 B`） | `CR=False, ends_LF=True`；保留重要性、4 类触发时机、4 行 `Borrow/Leave behind` 表（通用 `UTC`）、分散单喂禁共用摘要、solo+AI 用法与不替代真人访谈；`Use Before` 首句逐字匹配 `Trigger` | `methods/independent-solution-sketches.md`、`methods/analogous-empathy.md`、`IDEO-modes/empathize.md`、`methods/interview-for-empathy.md` → **全部存在** |
  | `independent-solution-sketches.md` | **49 / 49**（`≤ 50`，原 65） | **4,341 B**（原 `7,175 B`） | `CR=False, ends_LF=True`；彻底零投票／`sticker scoring`、单画手 4 步递进（真实文案无占位符）、5 项隔离子代理防趋同一条不漏、3 子代理示例；`Use Before` 首句逐字匹配 `Trigger` | `../memory/SKILL.md`、`methods/cross-domain-reference-scan.md`、`methods/prototype-to-decide.md`、`methods/interaction-storyboard.md`、`methods/brainstorming.md` → **全部存在** |
  | `interaction-storyboard.md` | **46 / 46**（`≤ 50`，原 61） | **4,015 B**（原 `6,420 B`） | `CR=False, ends_LF=True`；真实开场第一格、紧凑 10 格静态 CLI 恢复分镜表（满足 `10–15`）、暴露低磁盘断层、显式标静态死胡同与 `prototype-not-increment`；`Use Before` 首句逐字匹配 `Trigger` | `methods/independent-solution-sketches.md`、`../memory/SKILL.md`、`../memory/details/ideo-ending.md`、`methods/storytelling.md`、`methods/scenes-props-roles.md`、`methods/improvise-to-life.md`、`methods/identify-a-variable.md` → **全部存在** |

- **盲审 `M1` 与 `L1` 闭合核验**：
  - **`M1`（3 处 Sprint `How` 非门禁轻指）**：已在 `template/sprint-backlog-template.md:45`、`skills/sprint-kernel/SKILL.md:41` 与 `skills/memory/details/sprint.md:16` 并列补入 `cross-domain-reference-scan.md` 与 `independent-solution-sketches.md` 轻指（零新门禁；`sprint-kernel/SKILL.md` YAML `description` 940 字符与末尾内联 SGEP 摘录逐字节不变）。
  - **`L1`（路径基准统一）**：4 篇新方法内独立 `./`、`../IDEO-modes/`、`../../memory/` 均为 **0 命中**；全部 17 处文件内路径 + 3 处 `M1` 入口路径按各自所属 Skill 根目录解析 **`missing: []`**。
- **全套轻测与拆分词复跑真实输出（于 `1da193c` 取证）**：
  - `claude plugin validate --strict plugins/ideo-scrum` → **`✔ These checks found nothing to report` / `✔ Validation passed`**（exit 0）；4 个顶层 YAML `description` 维持 `894 / 943 / 940 / 353` 逐字不变；`ideo-kernel/SKILL.md` 自 `a00e426` 零改动（LF `16,425 B`）。
  - `node --test scripts/check_dsh.mjs` → **`tests 11, pass 11, fail 0`**。
  - `npm pack --dry-run --json --ignore-scripts` → **`@seapawn/ideo-scrum@0.8.0`，`entryCount: 98`（`methods/` 全部 45 篇入包，`unpackedSize: 558,797 B`）**。
  - `python -X utf8 -I scripts/check_docs.py` & `--selftest` → **`links_checked: 188, errors: []`**；`--selftest`: **`cases: 19, failures: [], selftest: ok`**。
  - `python -X utf8 -I scripts/board_check/check.py selftest` → **`cases: 81, failures: [], selftest: ok`**。
  - **仓外内存 `python -X utf8 -I -c` 拆分词扫描全活路径**：旧纪律句柄 = **`0`**；`four operational`（不区分大小写）= **`0`**；紧邻 `isolated subagent`（排除专门承载防趋同协议的新 `independent-solution-sketches.md`）= **`0`**；`heat-map voting` = **`0`**；商业书版权敏感词（交付物）= **`0`**（仅未动分毫的上游 SGEP 原文参考文献 `[20]` 既有 1 处）；4 篇新方法内 `utc+8` = **`0`**；改动行凭据／令牌／用户私有绝对路径 = **`0`**；原有 41 篇 `methods/*.md` 与 5 篇 `IDEO-modes/*.md` `git diff 7fdf02d` = **`0 B`**。
