# Sprint Backlog — Sprint 35 (core-skills-rewrite)

> Started: 2026-12-10 | Branch: sprint-35-core-skills-rewrite | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 35 Developer
> Now: 已收官并归档（2026-12-10 22:39+08:00；合并提交 `c24deb0`，含 N1/N2 补丁 `8f50140`，关闭 `PBI-115`，Retro 记忆 `core-kernels-unidirectional-decoupling.md` 已落盘）
> Waiting for PO: None

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 科班且边界清晰的核心技能与命令：以各方法论原作者的原典要求为准绳，重点重写 3 个核心内核 Skill（深做 ideo-kernel 及方法触发描述），并过渡理顺 4 个角色命令边界与 3 份模板配合，让核心引导忠实科班、优雅且能被准确唤起。 |
| --- | --- |

核心主战场为 3 个内核 Skill（`skills/{ideo-kernel,scrum-kernel,sprint-kernel}/`）；4 个角色命令与 3 份日志模板仅按需联动涉入、不锁终稿；`skills/memory/` 主体、奥卡姆剃刀式大刀重构及结合 SuperAgent 的命令／模板终态定稿均归 `PBI-109`；第三方原文摘录（38 篇 Stanford d.school Bootleg `Cleaned Transcription`、5 篇 `IDEO-modes/`、Scrum Guide 2020 与 SGEP 2026.1 原文摘录）只读 `0 B`。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 偏离方法论原作者本意 | 3 个核心内核的自有正文对照 `scrum-guide-2020.md`、`scrum-guide-expansion-pack-2026.1.md` 与 d.school 2010/2018 原典时，是否把个人约定与科班教学划清、无与原典冲突的表述（有意偏离均明确指回 `departures.md`）？ |
| 方法触发仍泛、实战叫不准 | 45 篇 `ideo-kernel` 方法的 `Trigger` 列与 `Use Before`（及 4 命令 + 3 内核顶层 `description`）是否具体到真实场景与症状、同类有区分度，且守住 CC `1024` 字符上限与 DSH `500 / 8192` cp 预算？ |
| 角色命令边界模糊或过度提前定稿 | 4 个角色命令（`scrum-master` / `developer` / `stakeholder` / `supporter`）是否明确各自权责边界与禁止越界项、互不串权，同时不把需等 SuperAgent 研究的编排终态提前写死？ |
| 越界改动 `memory/`、模板或原文 | 本期是否严守不动 `skills/memory/` 主体、3 份模板仅做必要最小配合（不推翻 Sprint 34 瘦身结构），且全部第三方原文摘录 `0 B` 改动？ |

开期授权（`2026-12-10 18:59+08:00`）：PO SeaPawn 确认 Sprint 35 分层与草案 v2 并按「Refinement 前召齐全部角色 + 模式 X」启动（授权 `Why`、`§2.1 Map` 与 Developer 只读备料以备三方 `§2.2 Refinement`；**未授权** `How`、施工、合并、打标或推送）。定标当时 `§1.1` Sprint Goal 快照：「科班且边界清晰的核心技能与命令：以各方法论原作者的原典要求为准绳，重点重写 3 个核心内核 Skill（深做 ideo-kernel 及方法触发描述），并过渡理顺 4 个角色命令边界与 3 份模板配合，让核心引导忠实科班、优雅且能被准确唤起。」

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    U(["PO 发起任务或抛出模糊问题"])
    S1["1. 唤起对应角色命令：边界严明、加载顺序明确、过渡理顺 (PBI-115)"]
    S2["2. 进入 scrum-kernel：按 SG2020 / SGEP 守住产品、未来状态 Product Goal 与工件承诺 (PBI-115)"]
    S3["3. 进入 ideo-kernel：Empathize 不抢跑且遇盲区直问、Define 锚定问题、Ideate 分离发散与收敛、凭 Trigger 选准方法 (PBI-115)"]
    S4["4. 进入 sprint-kernel：按 SGEP 冲刺事件衔接 Why / What / How / Increment / Test，并按需配合 3 份模板 (PBI-115)"]
    E(["3 核心内核科班扎实、4 命令边界清晰，各司其职助 PO 拍板与交付"])

    U --> S1 --> S2 --> S3 --> S4 --> E
```

| HMW | PBI |
| --- | --- |
| 我们如何对照 SG2020、SGEP 2026.1 与 d.school 原典校准 3 个核心内核自有正文，把「科班教学」与「个人约定」说清楚？ | PBI-115 |
| 我们如何重点重做 `ideo-kernel` 及其 45 篇方法的 `Trigger` / `Use Before`，兼顾科班严谨度与实战一眼叫得准？ | PBI-115 |
| 我们如何在不提前锁死 SuperAgent 终态的前提下，划清并写优雅 4 个角色命令的职责边界与禁止越界项（及 3 份模板的必要最小配合）？ | PBI-115 |
| 我们如何在不破坏科班味道的前提下，自然融入既有实战观察（`FB-008` 产品未来状态、`FB-010` Empathize 先记现象、`FB-013` Ideate 隔离代理发散、遇盲区自然直问 PO）？ | PBI-115 |

### 2.2 Refinement

采用**薄 Refinement + `po-as-developer` 逐批结对共创**：PO 将亲自加入 Developer 共同完成 `## 3. How`（定分批切片）与 `## 4. Increment`（先抽样定调、对着真稿撞品味；拍价值／范围与阶段门禁时为 PO，共创措辞与结构时为 Developer 一份子）。以下只锁范围、只读禁区、默认出发点与校验硬红线，**结对写稿时均可对着真稿现场微调**：

- **协作与范围分层（`PBI-115`）**：
  - **核心主战场**：`plugins/ideo-scrum/skills/{ideo-kernel,scrum-kernel,sprint-kernel}/`（重点深做 `ideo-kernel` 及其 45 篇方法触发段），以 SG2020、SGEP 2026.1 与 Stanford d.school 2010/2018 原典为准绳。
  - **过渡联动（非终稿，后续 `PBI-109` 结合 SuperAgent 再定稿）**：`plugins/ideo-scrum/commands/{scrum-master,developer,stakeholder,supporter}.md`（理顺 6 处边界／自足性冲突，不锁死编排终态）与 `plugins/ideo-scrum/template/{product,sprint,ideo}-backlog-template.md`（仅极简 1 行注释配合，零表头／列名／hook 改动）。
- **默认出发点（SM 依 Developer 只读诊断裁定）**：
  1. **三份核心内核「先科班、后约定」**：先忠实呈原典（修 `ideo-kernel:42` 发散／收敛硬二分、补 Transitions 与 Test 双目标；修 `scrum-kernel:54-61` 角色归属、`:67-73` 四事件 vs `Refinement`、`:8/:50/:56` 并补 `FB-008` SG2020 `:257` 产品未来状态与 `end-state-goal.md`；修 `sprint-kernel:26-29` 补 Planning Topic 3 `How` 与 `:43` 区分学习型原型测试 vs 交付验收），后单列 solo+AI 约定与偏离索引（含 `ideate.md` 投票 vs `independent-solution-sketches.md` 禁投票）；靠删重复保 `scrum-kernel` 与 `sprint-kernel` **各守 2 片**。
  2. **`ideo-kernel` 45 篇方法触发段双层披露**：表 `Trigger` 改写为「症状词 + 同族区分」（打破 `44/45` 逐字复制），完整前置输入、solo+AI 适配（含 `Use Notes`）与 `Do Not Use When` 改用分流写进各 `methods/*.md`，同步修正 5 篇 `Modes` 主次顺序；优先**稳守 3 片**（`How`/样板阶段若确需删 `:50-54` 重复纯名录或扩片，由 PO 当场拍板）。
  3. **既有实战观察落点**：`FB-010`（Empathize 先记现象不抢跑盘工具）、`FB-013`（Ideate 隔离代理广度发散 + 主会话撞品味）与「遇盲区自然主动向 PO 发问」落在 `ideo-kernel/SKILL.md` 约定段、相关方法 `Use Notes` 与 `sprint-kernel` 轻指引；仅在 `methods/independent-solution-sketches.md:34` `Handover` 补 1 句撞品味，其余 MIT 原创 `Method` 正文默认不动。
  4. **4 个角色命令最小过渡清理**：`SprintBacklog.md` 归属暂写「SM 护持 Why/What 与阶段门记录，Dev 维护 How/Increment 执行日志」（修 `developer.md:32` `"accountable for the Sprint"` 对齐 SG2020）；`scrum-master.md:60` 与 `departures.md` 保持一致并区分「流程／DoD 完备性核对」vs「技术审查／外部价值评审」；`stakeholder.md:34,39` 聚焦外部价值／`Outcome Done`／外部可见 AC 并明示 `:39` 指工程测试；SM 与 Dev 补 `Define` 及子代理按需加载 `sprint-kernel`；`developer.md:41` 去纯软件窄化与单列 Retro；`supporter.md:2,22,32` 将硬编码 `plugin files` 改为 `the Product's source`，明确 `:22` 为转录 PO/SM 已定精化。
  5. **模板与顶层 `description`**：默认同步补 `product:19`（`FB-008`）、`sprint:39,43` 与 `ideo:9,17` 的极简 1 行注释（结对时可裁剪）；顶层 `description` 仅改 `supporter.md:2` 及角色边界必改词，3 个内核 `description` 与 `dsh/chunks.js` `DSH_COMPACT_DESCRIPTIONS` 默认冻结（`How`/`Increment` 若需改须同步过 `check_dsh.mjs`）。
- **只读 `0 B` 禁区**：全部 38 篇 d.school Bootleg `Cleaned Transcription`（CC BY-NC-SA 4.0）、5 篇 `IDEO-modes/*.md`、SG2020／SGEP 原文摘录（含 `sprint-kernel/SKILL.md:69-87` 内联 `Sprint Backlog` 摘录）、`skills/memory/` 主体（接口无断链则 `0 B`）、`scrum/documents/**`、`CHANGELOG.md`、`AGENTS.md`、`CLAUDE.md`、`.claude/agents/*.md`、版本号（`0.8.1`）。
- **DoD 与 Test 校验线**：完整适用 [ProductBacklog.md](../../ProductBacklog.md)（`§1.3` Definition of Done）；因 PO 亲自下场共创实现，**收官由非施工者（SM 主审 + 必要时独立只读子代理）执行正式 `Sprint Test`**。必跑门禁：`claude plugin validate --strict plugins/ideo-scrum`、`plugin-dev:plugin-validator`（`model: haiku`，0 阻塞）、`node --test scripts/check_dsh.mjs`（含 CC `1024` / DSH `500` & `< 8192` cp / SGEP 摘录逐字节一致）、`npm pack --dry-run --json --ignore-scripts`、`python -X utf8 -I scripts/check_docs.py` 及 `--selftest`、全部 7 篇原创 MIT 方法 `≤ 50` LF 行、只读 `0 B` diff 与脱敏扫描，外加 3–5 个口语场景静态对照抽检新版 `Trigger` / `Use Before`（默认不跑无头 CLI）。

`What` 阶段记录（`2026-12-10 19:15+08:00`）：PO SeaPawn 委派 SM 定稿薄版 `§2.2 Refinement` 并声明亲自加入 Developer 结对做 `How` 与 `Increment`（原话：「你定稿吧。按照你的理解来做吧，来说明吧。我真的懒得去审这几个角色了。因为我作为 PO，其实我到正式做的时候，我是要加入 Developer 的，包括说 How。因为我这次要亲自下场。」）；当时 `§1.1` Sprint Goal 快照：「科班且边界清晰的核心技能与命令：以各方法论原作者的原典要求为准绳，重点重写 3 个核心内核 Skill（深做 ideo-kernel 及方法触发描述），并过渡理顺 4 个角色命令边界与 3 份模板配合，让核心引导忠实科班、优雅且能被准确唤起。」**阶段门状态**：`§2.2` 薄版精化已落盘，待 PO 显式确认结束 `What` 并放行进入 `## 3. How`（未在 Developer 侧擅自代写 `How`）。

`What → How` 阶段门授权（`2026-12-10 19:19+08:00`）：PO SeaPawn 回复引用 `「结束 What，放行进 How」` 明确答复原话「可以。」——**正式结束 `What`，授权进入 `## 3. How`**（由 PO 按 `po-as-developer` 亲自与 Developer 结对制定分批切片与方案；**未授权**进入 `## 4. Increment` 施工、改源码、合并、打标或推送）。当时 `§1.1` Sprint Goal 快照：「科班且边界清晰的核心技能与命令：以各方法论原作者的原典要求为准绳，重点重写 3 个核心内核 Skill（深做 ideo-kernel 及方法触发描述），并过渡理顺 4 个角色命令边界与 3 份模板配合，让核心引导忠实科班、优雅且能被准确唤起。」

## 3. How

### 3.1 结对方案与路线取舍（逐篇过稿记点 → 全局综合一次性落盘）

- **路线取舍（`IDEO Ideate` 两路对比，PO `2026-12-10 19:28+08:00` 拍板路线 B）**：
  - *路线 A（边过边改源码）*：每聊完一篇立刻落盘该文件；缺点是后续篇目撞出的新想法、术语或边界微调容易牵动前面已改文件反复返工。
  - *路线 B（逐篇线性过稿记账 → 最后综合一次性修改，**选定**）*：按 **3 个核心技能 → 4 个角色命令 → 3 份日志模板** 共 10 站挨个往下过；**PO 不直接操作文件，只逐篇指出修改点与品味想法**；Developer 当场复述确认并记入 `## 4. Increment` 批注账本（过稿期间不动任何插件／模板源码）；10 站全部过完后，Developer 先把跨篇批注综合拉通（消解术语、职责与引用冲突），再一次性完成全部文件修改与门禁校验。
- **10 站线性过稿顺序**：
  1. **3 个核心技能（主战场）**：① `skills/ideo-kernel/SKILL.md`（含正文「先科班、后约定」分层 + 45 行方法 `Trigger` 表与 `methods/*.md` 双层触发标尺，按需点看单篇方法）→ ② `skills/scrum-kernel/SKILL.md` → ③ `skills/sprint-kernel/SKILL.md`。
  2. **4 个角色命令（过渡理顺，不锁 SuperAgent 终态）**：④ `commands/scrum-master.md` → ⑤ `commands/developer.md` → ⑥ `commands/stakeholder.md` → ⑦ `commands/supporter.md`。
  3. **3 份日志模板（最小配合）**：⑧ `template/product-backlog-template.md` → ⑨ `template/sprint-backlog-template.md` → ⑩ `template/ideo-backlog-template.md`。
- **架构与机器硬护栏（综合修改阶段必守）**：
  - **原典与约定分层**：对照 `scrum-guide-2020.md`、`scrum-guide-expansion-pack-2026.1.md` 与 d.school 2010/2018 原典划清科班教学与 solo+AI 约定（有意偏离指回 `../memory/details/departures.md`）；保留 `ideo-scrum rules-layer: off` 豁免分支与跨技能相对路径（`../<skill>/...`，父跳 `≤ 2`，四技能具体相对链接总数 `≥ 95`）。
  - **容量与契约**：CC 顶层 `description ≤ 1024`；DSH 目录描述 `≤ 500`（若改 3 内核描述须同步 `dsh/chunks.js` `DSH_COMPACT_DESCRIPTIONS` 与 `scripts/check_dsh.mjs`）；DSH 分片默认稳守 `ideo-kernel` 3 片、`scrum-kernel` 2 片、`sprint-kernel` 2 片且 260 字符深路径 `rendered < 8192` cp；7 篇原创 MIT 方法均 `≤ 50` LF 行；`sprint-kernel/SKILL.md` 末尾 `## Sprint Backlog` 内联摘录与 `scrum-artifact-sprint-backlog.md` 逐字节一致。
  - **只读 `0 B` 禁区**：38 篇 Bootleg `Cleaned Transcription`、5 篇 `IDEO-modes/*.md`、SG2020／SGEP 原文摘录、`skills/memory/` 主体、`scrum/documents/**`、`CHANGELOG.md`、`AGENTS.md`、`CLAUDE.md`、`.claude/agents/*.md`、版本号 `0.8.1`。

### 3.2 工作项表

| # | Work item | Output | Done when |
| --- | --- | --- | --- |
| WI-1 | **过稿记账（上）：3 个核心技能**——按 `ideo-kernel`（含 45 方法触发标尺）→ `scrum-kernel` → `sprint-kernel` 挨个过稿，采集 PO 全部修改点与品味批注 | `SprintBacklog.md` §4 核心技能批注账本 | ✓ 2026-12-10 3 份核心技能及 45 篇方法触发重写的全部口味、取舍点逐条记清并经 PO 当场确认，插件源码仍保持 `0 B` 未动 |
| WI-2 | **过稿记账（下）：4 个角色命令 + 3 份日志模板**——按 `scrum-master` → `developer` → `stakeholder` → `supporter` → 3 份模板挨个过稿，收齐 10 站批注并拉通跨篇一致性 | `SprintBacklog.md` §4 完整 10 站批注总表与综合改动清单 | ✓ 2026-12-10 4 命令过渡边界与 3 模板配合点全部记清，跨篇无术语／权责矛盾，形成一次性综合修改定稿清单 |
| WI-3 | **综合施工（主战场）**——按综合清单一次性重写 3 个核心 `SKILL.md` 及 `ideo-kernel/methods/*.md`（`Use Before` / `Use Notes` / `Do Not Use When` 与 5 篇 `Modes` 顺序，含 `independent-solution-sketches.md` 1 句撞品味） | `skills/{ideo,scrum,sprint}-kernel/SKILL.md`、`skills/ideo-kernel/methods/*.md` | ✓ 2026-12-10 科班与约定分层到位、`FB-008/010/013` 与盲区直问自然融入、7 篇原创 MIT `≤ 50` LF 行、原文摘录 `0 B`、DSH 分片预算达标 |
| WI-4 | **综合施工（联动）与全套门禁自检**——一次性修改 4 个 `commands/*.md` 与按需联动的 `template/*.md`，执行全套静态／验证门禁并交 PO 过目微调 | `commands/*.md`、`template/*.md`、`SprintBacklog.md` §4 自检记录与分支提交 | ✓ 2026-12-10 `--strict`、`plugin-validator`（Haiku，0 阻塞）、`check_dsh.mjs`、`npm pack --dry-run`、`check_docs.py`（含 `--selftest`）、只读 `0 B` diff 与脱敏扫描全绿，移交 SM 执行正式 `§5 Test` |

Go-ahead: 2026-12-10 19:33+08:00，SM 审阅 §3 How 通过（0 阻塞），PO SeaPawn 直接确认原话「Go ahead!」——放行进入 `## 4. Increment`（`po-as-developer` 结对执行 `WI-1–WI-4`；Git 权限：仅限当前分支 `sprint-35-core-skills-rewrite` 本地 `commit`，先提交 `§3 How`，施工期按站／按批提交；**不含 `merge`、`tag`、`release`、`push`**，亦不改 `main` 主检出、`skills/memory/` 主体、版本号 `0.8.1` 或任何 `0 B` 只读文件）。定标当时 `§1.1` Sprint Goal 快照：「科班且边界清晰的核心技能与命令：以各方法论原作者的原典要求为准绳，重点重写 3 个核心内核 Skill（深做 ideo-kernel 及方法触发描述），并过渡理顺 4 个角色命令边界与 3 份模板配合，让核心引导忠实科班、优雅且能被准确唤起。」

## 4. Increment

### 4.1 10 站逐篇过稿批注账本（按独立模块 fork 施工会话保护主上下文）

> - **过稿顺序微调**（PO `2026-12-10 21:07+08:00` 指定）：第 2 站先过 `sprint-kernel/SKILL.md`，第 3 站再过 `scrum-kernel/SKILL.md`（与第 1 站新增 `Sprint Stage` 列直接衔接）。
> - **上下文保护与并行施工微调**（PO `2026-12-10 21:11–21:38+08:00` 拍板）：第 1 站由独立 fork 子会话 `local_6977d472-0f1c-4c53-acec-40b8a647ede9`（分支 `refs/heads/claude/brave-matsumoto-a96429`）落盘；第 2 站 `sprint-kernel` 待第 3 站 `scrum-kernel` 过完后合并 fork 一个子会话施工，保护主会话上下文。
> - **跨三核追加总原则——单向依赖解耦与 `memory/` 精华回融（PO `2026-12-10 21:32–21:46+08:00` 拍板，范围微调备案）**：`Memory` 可以单向引用 3 个核心内核，**3 个核心内核（`ideo-kernel`、`sprint-kernel`、`scrum-kernel`）从顶层 `description`（含 `dsh/chunks.js` `DSH_COMPACT_DESCRIPTIONS`）到正文及方法备注，一律彻底移除 `## The Memory`、`../memory/*`、`(Memory ...)` 与 `ideo-scrum rules-layer: off` 补丁句**。同时按两者触发性质做对称权衡：① 开放触发的 `ideo-kernel` 将自身方法论习惯与调用规矩**合并进唯一一个 `## Use Protocol` 章节**（不并存 `Working Disciplines` 与 `Use Protocol` 两个相近章节）；② 召唤触发的 `scrum-kernel` 与 `sprint-kernel` 不另设工作纪律节（仅保留原典必读要求），将三内核原 `## The Memory` 独有精华（起草 Product Goal / Sprint Why / What / How 前必读原典与模板注释表、缺全文停手与误用重读规矩、模板路径映射、`FB-010`/`FB-013`/盲区问 PO 与 `modes/` 路径同步）最小化回融至 `skills/memory/`（不做 `PBI-109` Wiki 重构）。

#### 第 1 站：`plugins/ideo-scrum/skills/ideo-kernel/`（`2026-12-10 20:50–21:07+08:00` 结对拟定）

1. **YAML Frontmatter（`:1-4`）**：保留 `name` + `description`（894 字）不动；不新增额外 YAML 开关（`disable-model-invocation`、`context: fork` 等留归 `PBI-116` SuperAgent）。
2. **文件头 `> Source:` / `> License:`（`:8-9`）**：遵守两行头规矩，从 800+ 字大幅压缩为两短行（约 1/4 长度），细账统一指回子文件头与根目录 `ATTRIBUTION.md`。
3. **删无意义时间戳行（`:15`）**：删除 `*(Author's methodology design for solo + AI teams...)*`（后续第 2、3 站同款时间戳括号句一并清理）。
4. **目录重命名 `IDEO-modes/` → `modes/`**：将 `plugins/ideo-scrum/skills/ideo-kernel/IDEO-modes/` `git mv` 为小写 `modes/`（与 `methods/` 对称；5 篇 d.school 原典文件内容严格 `0 B` 不变）；综合施工同一提交内同步全仓 14 处活跃引用与脚本断言（`ATTRIBUTION.md`、`docs/glossary.md`、`memory/details/{sprint,product-log,ideo-ending}.md` 路径字面量、`scripts/check_dsh.mjs`、`scripts/check_docs.py` 等；`scrum/documents/` 历史归档按规矩不回改）。
5. **插件纪律抽离科班正文、收拢至 `## The Memory`（`:17-19` + 原 `:25-30`）**：`skills/memory/SKILL.md` 已含 `diverge-first` / `prototype-not-increment` / `keep-test-evidence`，不改 `memory/SKILL.md`；将原 `:25-30` 从科班五模式节抽走，连同 `FB-010`（Empathize 先记现场现象/故事/原话，不抢跑盘工具或方案）、遇盲区自然主动向 PO 发问、`FB-013`（Ideate 多路线隔离子代理广度发散 + 主会话拿具象方案与 PO 撞隐性品味，由 PO 直拍、明标偏离 d.school 圆点投票）及 `risk-questions.md` 提示一并精炼收拢进上方 `## The Memory`（保留 `rules-layer: off` 豁免句，清除全篇重复 3–4 次的车轱辘话）。
6. **`## Use Protocol` 前移（原 `:108-115` → 提至 `## The Memory` 下方、科班五模式与大表之前）**：在 DSH 第 1 分片即交代清楚调用规矩——① 如何结合 `Modes`、`Sprint Stage`（说明方法既可独立探索、也服务 Sprint 五阶段，`—` 代表不限特定阶段的通用方法）与 `Trigger` 选方法；② 用前必读 `methods/<file>.md` 全文、禁只报方法名；③ 路径直白的小改动免套方法仪式（轻量退出）；④ 1 句划清原典正文与项目约定段。
7. **科班五模式节保真 +「价值归人、交互含人+AI」+ 波浪节奏（`:21-43`）**：
   - `:23` 保留 IDEO / Stanford d.school **human-centered** 科班定义（终极价值与品味锚定在人），紧接 1 句现代演进：在人机协同与 Agent 产品中，直接交互的使用者（users / actors）既可以是人也可以是 AI 会话，共情观察与原型测试同样覆盖人或 AI 使用者。
   - `:34-40` 五模式表引用改为 `modes/*.md`，删 `:39` 混入的 `never a formal Increment`，右列 `Read when` 自然覆盖 `people or AI users/actors`。
   - `:42` 修正发散/收敛硬二分，按 d.school 原典写清 **flare / focus 波浪交替**、4 个关键模式衔接（`Unpack`、`POV → HMW`、`带 2–3 个候选进原型`、`Prototype-Test 联动设计`）及 Test 双目标（既调方案，也反哺共情／修正 POV）。
8. **删表前两处冗余（`:50-54` 五行纯名录 + `:56` 版权与 7 篇名单复读）**：腾出 ~1,700 cp 预算给方法表，确保加列与扩写 `Trigger` 后仍稳守 DSH **3 片**。
9. **`## Method Catalog` 新增第 3 列 `Sprint Stage`**：
   - 表头定为 5 列：`| Method | Modes | Sprint Stage | Document | Trigger |`（综合施工时同步更新 `scripts/check_dsh.mjs:1155,1176,1181` 的 4 列表头断言）。
   - 7 篇原创 MIT 方法与高频联动 Bootleg 方法标注对应 Sprint 阶段（如 `Why`、`What`、`How`、`How, Increment`、`Test`），纯通用田野／激发方法标 `—` 不硬凑。
10. **45 篇方法双层触发升级 + 细节对齐**：表 `Trigger` 写精炼「对话症状词 + 同族区分」，打破 `44/45` 逐字复制；各 `methods/*.md`（不动 38 篇 `Cleaned Transcription` `0 B`）展开 `Use Before`（前置输入）、`Use Notes`（solo+AI 实操）与 `Do Not Use When`（反例与改用分流）；对齐 5 篇表与文件头 `Modes` 主次顺序；`methods/independent-solution-sketches.md:34` `Handover` 补 1 句与 PO 撞品味并守 `≤ 50` LF 行。
11. **追加（`21:32–21:46+08:00` 单向依赖解耦 + 单一 `## Use Protocol` 合并）**：移除 `ideo-kernel/SKILL.md` 及 `methods/*.md` 中所有 `Memory` / `../memory/*` / `rules-layer: off` 字样，并将 `Working Disciplines` 与 `Use Protocol` **合并为唯一一个紧凑的 `## Use Protocol` 章节**（消除两节并列割裂感；全篇仅保留 `The Shared Toolbox` → `Use Protocol` → `IDEO Design Thinking & the Five Modes` → `Method Catalog` 四节）。

#### 第 2 站：`plugins/ideo-scrum/skills/sprint-kernel/SKILL.md`（`2026-12-10 21:32–21:38+08:00` 结对定案）

1. **顶层 `description`（`:3`）与 `dsh/chunks.js` 同步去 `Memory`**：摘掉 `read the Memory's Sprint rules` 字眼（同步更新 `dsh/chunks.js` `DSH_COMPACT_DESCRIPTIONS['sprint-kernel']`），保持 `check_dsh.mjs:224-233` 正则与同步断言全绿。
2. **文件头与开场段（`:8-11`）+ 删两处时间戳句（`:13`、`:45`）**：保留 `:8-9` 精简两短行署名；`:11` 删掉指向 `Memory` 的半句，仅保留 `events/`、`../../template/sprint-backlog-template.md` 与 `../scrum-kernel/SKILL.md`；`:13` 与 `:45` 两处 `*(Author's ...)*` 全删。
3. **整节删除 `## The Memory` 及旧重复表格（`:15-31`）**：彻底移除 `## The Memory`、`../memory/*` 路径表、`Why/What` 重复起草表及 `rules-layer: off` 补丁句；非 Memory 的核心工件引用（`../../template/sprint-backlog-template.md`、`../scrum-kernel/references/scrum-artifact-{product,sprint}-backlog.md`）精炼并入事件与阶段指引。
4. **第一核心 `## The Scrum Events in the Expansion Pack`（原 `:47-66` 提至最前）**：在节首**加粗强约束**——进入或推进任一冲刺大阶段／事件前，**必须先完整读取 `events/` 下对应的事件原典文件**（只看本页摘要表不算已读）；并点明持续精化见 `../scrum-kernel/references/scrum-artifact-product-backlog.md`。
5. **中间保留 `## Sprint Backlog` 原典摘录及三行署名头（原 `:69-88`）**：保留 `:69-71` 三行 `> Source / > License / > Local reference` 合规署名块与 `:73-88` SGEP 逐字原文 `0 B` 不动。
6. **末尾收尾 `## Using IDEO Modes Across a Sprint`（原 `:33-44` 移至全篇最后）**：
   - `:35` 导语不再单独加粗拔高 `How corresponds to Ideate`，改为平实举例并去掉 `Memory` 引用，路径统一改为小写 `../ideo-kernel/modes/...`。
   - `:37-43` 五阶段表保持精干不盲目扩张，**`What` 行补入 `../ideo-kernel/modes/define.md`** 实现五模式完整对称（`Why`: `modes/empathize.md` + `end-state-goal.md` + `risk-questions.md`；`What`: `modes/define.md` + `sprint-map.md` + `how-might-we-questions.md`；`How`: `modes/ideate.md` + `cross-domain-reference-scan.md` + `independent-solution-sketches.md`；`Increment`: `modes/prototype.md`，明示粗糙可丢弃原型不进正式 Increment；`Test`: `modes/test.md`，明示学习型原型测试区别于 Output Done / Sprint Review 正式验收）；集成时同步更新 `scripts/check_dsh.mjs:266` 摘录末尾切片边界，稳守 DSH **2 片**。

#### 第 3 站：`plugins/ideo-scrum/skills/scrum-kernel/SKILL.md` + 三核 `Memory` 精华回融（`2026-12-10 21:43–21:46+08:00` 结对定案）

1. **顶层 `description`（`:3`）与 `dsh/chunks.js` 同步去 `Memory`**：摘掉 `and the Memory`（同步更新 `dsh/chunks.js` `DSH_COMPACT_DESCRIPTIONS['scrum-kernel']`），保持 `check_dsh.mjs:220-233` 全绿。
2. **文件头 `:8` 补 `v2026.1` + 删 `:23` 时间戳句**：删除 `*(Author's methodology design...)*`。
3. **整节移除 `## The Memory`（`:25-37`），不另设工作纪律节，独有精华融回 `skills/memory/`**：
   - `scrum-kernel/SKILL.md` 内彻底清零 `## The Memory`、`../memory/*` 与 `rules-layer: off` 补丁句；将纯 Scrum 模板指引 `../../template/product-backlog-template.md` 与 `../../board/scrum-board-template.html` 收入底部 `Reference Catalog`。
   - **回融至 `skills/memory/`（不丢信息、不重构结构）**：将 `scrum-kernel:29-36` 与 `sprint-kernel:19-31` 独有的「起草 Product Goal / Sprint Why / What / How 前必读原典、方法与模板注释清单 + 缺全文停手 + 被 PO 指误用时重读原文再改」及具体模板相对路径，精准融回 `memory/SKILL.md`（1–2 行指针，稳守 3 片）与 `memory/details/{goal-fixed,product-log,sprint,refinement,ideo-ending}.md`（同时在 `memory/details/{product-log,sprint,ideo-ending}.md` 将 `IDEO-modes/` 同步改为小写 `modes/`，并在 `ideo-ending.md` 同步 `FB-010`、盲区问 PO、`FB-013`）。
4. **`## Elements of Scrum` 科班校准（`:38-81`）**：
   - `Scrum Values`（`:50`）点出支撑经验主义三支柱与信任；
   - `Roles / Accountabilities`（`:52-63`）按 SG2020 + SGEP 拆清两层：**Scrum Team 内部三职责**（PO 补「单一个人、可委派工作但问责不转移」、SM、Product Developers）vs **团队外部与环境主体**（Stakeholder、Supporter 支持型 Stakeholder、AI 受监督协作伙伴与开发能力扩展但**不替代人类终极问责 `human accountability`**，替代原 `:63` `Memory` 引用）；
   - `Scrum Events & Activities`（`:65-74`）将持续活动 `Refinement`（SGEP 可作可选事件）从 4 个正式事件下分层列出，并指回 `../sprint-kernel/SKILL.md`。
5. **`## The Scrum Artifacts` 加粗必读 + `FB-008`（`:84-107`）**：节首加粗强调定义或审视任一工件／承诺前**必须完整读取 `references/` 下对应原典文件**；在 Product Backlog / Product Goal 处嵌入 `FB-008` SG2020 原典锚点句 `"describes a future state of the product"`（防功能拼盘）并关联 `../ideo-kernel/methods/end-state-goal.md`。
6. **`## Working with the IDEO Kernel` 移至全篇末尾（原 `:19-22`）**：去掉两处 `(Memory ...)` 标注，保留空白页跑 Empathize/Define 填产品日志与多方法探索开 `IdeoBacklog.md`（`../../template/ideo-backlog-template.md`），稳守 DSH **2 片**。

#### 第 8–10 站：`plugins/ideo-scrum/template/{product,sprint,ideo}-backlog-template.md`（`2026-12-10 22:01+08:00` PO 一次过完）

1. **三份模板统一去断链与去 `Memory` 规则名孤儿标签**：清理三份模板 HTML 注释中残留的 `(increment-notes)`（第 4 章改名后遗留）、`(stage-gates)`、`(how-is-a-plan)` 等 `Memory` 规则 slug 及在用户项目目录内无法解析的插件内部相对路径（如 `IDEO-modes/ideate.md`、`methods/*.md`），让用户项目里的模板注释 100% 自足无断链。
2. **`sprint-backlog-template.md` 6 处精修**：
   - `:18`（`§1.2`）：大砍冗余——删掉 hooks 注入解释与烦琐的 `verbatim §1.1 snapshot`，仅留极简一句风险配可验问题说明。
   - `:27`（`§2.1 Map`）：模板注释放松并按自然思维链点明 `先画 5–15 步目标流 flowchart TD → 提炼 HMW 切口 → 对应挂上 PBI（若无对应项 — 则先评估是否补登记新 PBI）`（去掉看板内部 `omitted from board items` 细节；详细思维链融回 `memory` 的 `select-items` / `sprint.md`）。
   - `:39`（`§2.2 Refinement`）：修复怪异且在中文日志下必断链的 `../ProductBacklog.md#13-definition-of-done`，改为中英通用的 `../ProductBacklog.md (§1.3 Definition of Done)`。
   - `:43`（`§3 How`）：清除 `IDEO-modes/ideate.md` 断链与注释里的 `✓ <date> when done` 细节（看板识别 `✓` 的规则留 `memory` `mark-done` 承载，不塞进空白模板）。
   - `:48`（`Go-ahead:`）：删掉复杂的 `git reach, and verbatim §1.1 goal snapshot`，极简为 `Go-ahead: <Pending, or date and Product Owner's decision>`。
   - `:52`（`§4 Increment`）：清掉过期的 `(`increment-notes`)` 标签，保留简洁交接记录提示。
3. **`product-backlog-template.md` 与 `ideo-backlog-template.md`**：整体保持现行极简结构不动，仅在 `product:19` 补半句 `future state of the product`（`FB-008`）、在 `ideo:9,17` 极简呼应先记现象与多方向探索，并一并清掉注释里的孤儿 `(memory-slug)`。

#### 第 4–7 站：`plugins/ideo-scrum/commands/{scrum-master,developer,stakeholder,supporter}.md`（`2026-12-10 22:10+08:00` 结对定案）

1. **四命令开头加载段统一去宿主特殊化并精简（`:5-11`）**：按 PO `22:10+08:00` 批注，移除 `Claude Code only` 与 `DeepSeek Harness (DSH)` 的分列特殊化表述，统一精炼为跨宿主自洽的两短段（按序确保所需技能已加载、跳过当前会话已加载/预载项、`rules-layer: off` 时豁免 `memory`；派发子代理时显式告知预载顺序并在涉及 Sprint 工作时一并带 `sprint-kernel`）。
2. **6 处角色职责边界与自足性过渡清理（不提前锁死 `PBI-116` SuperAgent 终态）**：
   - `scrum-master.md`：合并 `# Identity` 重复的书面交接条款；明确冲刺日志过渡分工（SM 护持 `Why`、`What` 与阶段门记录，Dev 维护 `How` 与 `Increment` 执行记录）；五模式协作补齐 **`Define`**（`Empathize, Define, and Test`）；将 `default reviewer` 收准为默认核对「流程合规、透明性与 DoD / 验收标准完备性」（区别于 Dev 技术实现与 Stakeholder 外部价值评审）。
   - `developer.md`：修正 `"accountable for the Sprint"` 为符合 SG2020 的「对 **Sprint Backlog** 与可用 Increment 负责，维护冲刺日志 `How` 与 `Increment` 执行记录」；五模式协作补齐 `Define`；路径同步为 `../skills/ideo-kernel/modes/ideate.md` 并呼应 `FB-013` 隔离子代理发散与 PO 撞品味；`Honor the rhythm` 去纯软件窄化与单列 Retro。
   - `stakeholder.md`：`Reviewing when named` 聚焦外部视角下的 `Outcome Done` 信号、外部可见 AC 与 satisfaction gap（不越界替代 Dev 内部 `Output Done` 自检）；`Take no build work` 明示禁跑的是工程／自动化验证测试，不与 AI 作为用户亲自试用冲突。
   - `supporter.md`：`description`（`985/1024`）与正文 `:32` 将本仓硬编码词 `plugin files` 泛化为 `the Product's source`；`:22` 明确为记录 PO 或 SM 已敲定的状态与精化更新。

### 4.2 PO 全部放权记录（`2026-12-10 22:12+08:00`）

- **PO 原话逐字记录**（`2026-12-10 22:12:44+08:00`，于 Sprint 35 Developer 会话直接下达）：
  > 「现在你就可以正式施工了，你就不需要 fork 对话了，你直接在你这里施工就行了。呃。全部搞完后反正就是你现在我就全部授权给你了，我现在就不参与了，因为我已经全部说完了，然后你干，干完最后。自最后自己这边做完。呃，或者说你最后和 master 配合做完 review 和 retro 之后。然后全部都 merge 到 main 上面。嗯，命名一个版本吧，0.8.2。然后推送到远端。然后。更新我们这台机器上面的相关。插件等等。可以吧。」
- **放权范围与仍回 PO 的事项（按 `AGENTS.md` 规矩明列）**：
  - **本次原话显式授权执行**：完成本冲刺剩余施工与集成 → 移交非施工者 SM（`# [master]-[main]-[manage sprint]`）执行正式 `§5 Test`、配合完成 `Sprint Review` 与 `Sprint Retrospective` → 合入 `main` → 按「内容改动与改号分开提交」升级版本号至 **`0.8.2`** 并打同名冲刺 tag 与版本 tag → **推送至远端 `origin`** → **更新本机 Claude Code 与 DSH（`desktop` profile）相关插件并核验生效版本**。
  - **仍回 PO 的硬红线**：改 `Product Goal`、取消冲刺、推翻 PO 已说过的话、替 PO 拍未定的品味；且若正式 `§5 Test` 出现未决阻塞、远端版本/tag 冲突或脱敏异常，必须立即停机回禀 PO，绝不强行推送发布。

### 4.3 综合施工落盘与开发者门禁自检（正式 `§5 Test` 留空交 SM 独立执行）

- **施工与分支合入轨迹**：
  1. 合入 `WI-3a` 子分支 `refs/heads/claude/brave-matsumoto-a96429`（`1dd7e51` → merge `e01fa96`）：完成 `ideo-kernel/SKILL.md` 四节重构（`The Shared Toolbox` → `Use Protocol` → `IDEO Design Thinking & the Five Modes` → 5 列 `Method Catalog` 含第 3 列 `Sprint Stage`）、五模式目录迁为小写 `modes/`（5 文件 `R100` `0 B`）、45 篇 `methods/*.md` 双层触发重写与 5 篇 `Modes` 顺序对齐、零 `Memory` 引用。
  2. 合入 `WI-3b` 子分支 `refs/heads/claude/compassionate-stonebraker-756e26`（`cb07375` → merge `e1765ba`）：完成 `sprint-kernel/SKILL.md`（五事件必读置顶 → `Sprint Backlog` 原典 → `Using IDEO Modes Across a Sprint` 收尾，补 `What` 行 `modes/define.md`）与 `scrum-kernel/SKILL.md`（拆清 Scrum Team 三责 vs 外部主体/AI、4+1 事件分层、工件原典必读 + `FB-008` 产品未来状态锚点、`Working with the IDEO Kernel` 收尾）、`dsh/chunks.js` 短描述去 `Memory`，并将原 `## The Memory` 独有必读细则与模板路径无损回融至 `skills/memory/`。
  3. 主会话直接完成 `WI-4`：更新 4 个 `commands/*.md`、3 份 `template/*.md`、`memory` 的 `Map → HMW → PBI` 思维链与 `§1.3` 无断链引用，并清零全仓活跃文件（`ATTRIBUTION.md`、`docs/glossary.md`、`scripts/check_dsh.mjs`、`scripts/check_docs.py`）旧大写前缀目录引用。
- **开发者全套门禁自检结果（全部通过）**：
  - `claude plugin validate --strict plugins/ideo-scrum`：**`✔ Validation passed`**（`✔ These checks found nothing to report`）。
  - `plugin-dev:plugin-validator`（显式派发 `model: haiku`，自报 `Gemini 4 Hydrogen (Medium)`）：**0 blocking errors, 0 warnings（PASS）**（覆盖 `plugin.json`、4 命令、4 技能与 75 个子文件、hooks、3 模板、看板与安全卫生）。
  - `node --test scripts/check_dsh.mjs`：**13/13 PASS**（含 5 列 `Method Catalog` 续表头断言、`Sprint Backlog` 内联摘录逐字节一致、`rules=off`、双端承诺与护栏注入）。
  - `npm pack --dry-run --json --ignore-scripts`：**99 文件**（`211,240 B` / `594,893 B` unpacked，版本 `0.8.1`，旧目录文件 `0`、新 `skills/ideo-kernel/modes/` 文件 `5`）。
  - `python -X utf8 -I scripts/check_docs.py`：**184 链 0 错**；`--selftest`：**19/19 ok**。
  - `python -X utf8 -I scripts/board_check/check.py selftest`：**111/111 ok**；`python -X utf8 -I scripts/stranger_test/driver.py selftest`：**ok**；`sh -n plugins/ideo-scrum/hooks/commitments.sh`：**OK**。
  - **容量与单向解耦不变量**：4 命令 `description` 为 `599–985 / 1024`；4 技能 `description` 为 `353–935 / 1024`，`DSH_COMPACT_DESCRIPTIONS` 为 `475–476 / 500`；DSH 分片 `ideo-kernel=3`（260 字 `&` 深路径 `7634/7867/5744` cp）、`scrum-kernel=2`（`7121/7052` cp）、`sprint-kernel=2`（`6788/5759` cp）、`memory=3`（`5929/7339/2114` cp），均 `< 8192` cp；3 个核心内核 `memory | rules-layer` **0 命中**。
  - **只读 `0 B`、行数与脱敏核验**：对照基线 `bd1c454`，5 篇 `modes/*.md` `0 B`（`R100`）、38/38 篇 Bootleg 头部与 `Cleaned Transcription` `0 B`、16 份只读源文与配置（SG2020、SGEP、4 `references/`、5 `events/`、`CHANGELOG.md`、`AGENTS.md`、`CLAUDE.md`、`plugin.json`/`package.json` `0.8.1`）`0 B`；7 篇原创 MIT 行数分别为 `42, 48, 44, 49, 48, 49, 46`（均 `≤ 50` LF 行）；活跃非 `scrum/` 文件旧大写前缀目录名 **0 命中**；diff 脱敏扫描（`?token=`、密钥、私有地址）**0 命中**；`git fetch` 核实 `origin/main` 现为 `0.8.1`，`0.8.2` / `v0.8.2` / `sprint-35-core-skills-rewrite` 在远端均未占用。
- **5 个口语场景静态触发对照抽检（`Trigger` 一层识症状分同族 + `Use Before / Do Not Use When` 二层守边界）**：

| # | 真实口语场景 | 一层命中方法（`Sprint Stage`） | 同族区分与二层分流验证 |
| --- | --- | --- | --- |
| 1 | 「用户光在那儿提想要什么按钮、说自己『平时一般』怎么用，没讲真事」 | `Interview for Empathy`（`Why`） | 表 `Trigger` 直击 `feature requests or generic "usually" claims — elicit "last time" lived stories`，并显式与已有原型时的 `Testing with Users` 划开 |
| 2 | 「我截了几张现场图和聊天记录，大家一上来就下结论说用户懒」 | `What? How? Why?`（`—`） | 表 `Trigger` 命中 `jump straight to abstract conclusions — peel a concrete scene`，`Do Not Use When` 明确与抽象阶梯法 `why-how-laddering.md` 分流 |
| 3 | 「痛点看清了，但这块铁板一块，直接想方案老往现成工具上套」 | `How Might We Questions`（`What, How`） | 表 `Trigger` 命中 `monolithic or solution-locked — slice into 3–5 open HMW launchpads`，`Do Not Use When` 拦截把具体工具暗塞进 HMW |
| 4 | 「How 有三条架构路线都有道理，怕在一个上下文里聊着聊着全揉成四不像」 | `Independent Solution Sketches`（`How`） | 表 `Trigger` 命中 `dispatch isolated fresh subagents with separate inputs to collide taste with the PO`，区别于初期冲数量的 `Brainstorming` |
| 5 | 「想测个多智能体自动整理的交互体验，但真写后台管线得干好几天」 | `Wizard of Oz Prototyping`（`Increment, Test`） | 表 `Trigger` 命中 `backend, model, or automation logic is expensive and user value is still unproven — manually simulate behind the curtain` |

## 5. Test

- **正式独立审阅与验证基线**：Developer（`sprint-35-developer-core`，子会话 `WI-3a` `1dd7e51` 与 `WI-3b` `cb07375` 均已并入且工作树干净）提交 `762e3895268e4a576690df98f521c0e391f875a7`（较 `bd1c4549e9357e09733cfab86e9d85cba0cfde71` 变动 `72` 文件 `+663/-421`）。SM（非施工者）于 `2026-12-10 22:26–22:35+08:00` 在 `762e389` 上独立复跑全套门禁并派发两路只读子代理复核：

| 门禁 | 独立核验结果（基线 `762e389`） |
| --- | --- |
| `claude plugin validate --strict plugins/ideo-scrum` | `✔ Validation passed`（0 findings，版本 `0.8.1`，暴露 2 hooks / 4 skills / 4 commands） |
| `plugin-dev:plugin-validator` | 显式派发 `model: haiku`（自报 `Gemini 4 Hydrogen (Medium)`）：**PASS（0 阻塞 / 0 警告 / 2 Info）**（`commands/supporter.md:17` 语境引用 `details/board.md`；`scrum-board-template.html:201` SVG 命名空间与 SGEP 文献引文 `http://`） |
| `Explore` 独立只读内容与口径复核 | 继承默认（自报 `Gemini 4 Neon`）：**PASS（0 阻塞 / 5 非阻塞）**；确认 3 核心内核忠实 SG2020／SGEP 2026.1／d.school 2010–2018、`sprint-kernel` 内联 `Sprint Backlog` 2501 字与 3 行 CC BY-SA 4.0 署名头一致、`skills/memory/` 无损承接必读细则／4 模板路径／`Map → HMW → PBI` 思维链、模板 hook 表头（`Guardrail / 护栏`、`Risk / 风险`、`| HMW | PBI |`）完整、4 命令边界清晰且未锁死 SuperAgent 终态 |
| `node --test scripts/check_dsh.mjs` | **`13/13` PASS**（`25,851ms`；DSH 短描述 `476 / 476 / 475` cp，分片 `ideo-kernel=3`、`scrum-kernel=2`、`sprint-kernel=2`、`memory=3`，均 `< 8192` cp） |
| `npm pack --dry-run --json --ignore-scripts` | `@seapawn/ideo-scrum@0.8.1`，**`99` 文件**（`211,240 B` / unpacked `594,893 B`）；`plugins/ideo-scrum/skills/ideo-kernel/modes/` 5/5 入包，旧大写模式目录 `0` |
| `scripts/check_docs.py` & `--selftest` | **`184` 链，`0` errors**；`--selftest` **`19/19` ok** |
| `scripts/board_check/check.py selftest` | **`111/111` ok** |
| `scripts/stranger_test/driver.py selftest` | `selftest: "ok"`（未跑无头 CLI，依 DoD 默认仅在 PO 点名时运行） |
| `sh -n plugins/ideo-scrum/hooks/commitments.sh` | `SH_OK` |
| 只读 `0 B` 与篇幅卫生 | 5 篇 `modes/*.md` `R100` **`0 B`**；38/38 篇 Bootleg 头部与 `Cleaned Transcription` **`0 B`**（仅预期的 5 篇 `> Modes:` 顺序对齐：`describe-your-concept.md`、`empathetic-data.md`、`i-like-i-wish-what-if.md`、`journey-map.md`、`prototype-for-empathy.md`）；7 篇原创 MIT 行数 `42 / 44 / 46 / 48 / 48 / 49 / 49`（全 `≤ 50` LF，0 CRLF）；顶层 `description` 命令 `599–985 / 1024`（`supporter.md` 985）、技能 `353–935 / 1024`（`scrum-kernel` 935、`sprint-kernel` 909、`ideo-kernel` 894、`memory` 353）；72 文件 0 CRLF / 0 BOM / 0 零宽字符 |
| 单向解耦、方法表与旧词 | 三核心内核及 `dsh/chunks.js` 均 `memory` / `rules-layer` **`0` 命中**；`ideo-kernel/SKILL.md` 4 个 H2（单一 `## Use Protocol`）、45 行 5 列方法表（新增 `Sprint Stage`）、`Trigger === Use Before` **`0/45`**；活跃文件旧大写模式目录名 `0` 命中（仅 `ProductBacklog.md:175` Sprint 34 历史行与归档／本期日志）；退役词新增 `0` |
| 脱敏与远端预检 | `bd1c454..762e389` 与 `origin/main..main` 无真实凭据、令牌或私有路径（仅 Sprint 34/35 自检记录提及脱敏关键词字面量）；`git ls-remote origin` 确认远端 `main` @ `1e1b7152`、`v0.8.1` @ `b474e857`，`v0.8.2` / `0.8.2` / `sprint-34-occam-cleanup` / `sprint-35-core-skills-rewrite` 均未占用 |

- **审阅后补丁（`8f50140ab110de333a723a60958bba715963e7e7`）与结论沿用说明**：
  - **N1（已修）**：`plugins/ideo-scrum/skills/ideo-kernel/methods/point-of-view.md:12` 为两处新引入的裸文件名补齐 `methods/` 前缀（`methods/story-share-and-capture.md`、`methods/surprise-to-insights-leap.md`），修复后 4 技能非原典/非日志裸 `.md` 引用降至 `0`。
  - **N2（已修）**：`plugins/ideo-scrum/skills/memory/details/sprint.md:21` 将 `../ideo-kernel/modes/ideate.md` 移入 `when multiple routes or tradeoffs exist` 条件括号内，消除与同文 `:28`、`sprint-kernel/SKILL.md:63` 及 `commands/developer.md:28` 按需口径的轻微歧义。
  - **沿用理由**：`8f50140` 仅改 2 行 Markdown 非 frontmatter、非原典、非脚本正文（均已规范为 LF），不触及清单、hook、描述或第三方摘录，故沿用 `762e389` 上 `plugin-dev:plugin-validator` 与 `Explore` 的 PASS 结论，并在随后 `0.8.2` 版本提交前于 `main` 复跑 `claude plugin validate --strict`、`node --test scripts/check_dsh.mjs` 与 `python -X utf8 -I scripts/check_docs.py`。
- **延后至 `PBI-109` 的非阻塞观察（4 项，N3–N6）**：
  - **N3**：`plugins/ideo-scrum/skills/ideo-kernel/SKILL.md:8-9` 署名头省略了 `ATTRIBUTION.md` 位于仓库／DSH 包根目录的说明与 Bootleg URL（单文件 CC 头均完整，无授权缺口）。
  - **N4**：4 个 `commands/*.md:5-7` 将 `in which case Memory citations below are waived` 挂在 `:7` 子代理句末而非 `:5` 主会话句上。
  - **N5**：未改动的 `plugins/ideo-scrum/skills/memory/details/roles.md:15-18,35` 暂落后新版 4 命令（SM 漏 `Define`、未分 `Why/What` vs `How/Increment`、仍含两处 `review or edit plugin files`），归 `PBI-109` 统一替换。
  - **N6**：`scripts/check_dsh.mjs:236` `relRefRe` 已切为 `modes`，后续可按需保留旧目录名交替匹配以防回流。
- **Output Done（4/4 满足）**：源文忠实与授权合规 ✓；自足、无死链与旧值 ✓（N1 已补）；双端共正文且校验通过 ✓；日志看板同步、零泄密 ✓。
- **Outcome Done（4/4 尚未观察）**：均为跨会话／跨项目实战或新用户首冲刺长期观察信号，待 `0.8.2` 升级本机插件后持续观察。
- **§1.2 风险回标（4/4 是）**：
  - `偏离方法论原作者本意`：**是**（三核心内核按 SG2020／SGEP 2026.1／d.school 2010–2018 校准，solo+AI 约定收束至 `ideo-kernel` 唯一 `## Use Protocol` 与 `skills/memory/`，投票偏离显式说明）。
  - `方法触发仍泛、实战叫不准`：**是**（45 篇 `Trigger === Use Before` 由 `44/45` 降至 `0/45`，新增 `Sprint Stage` 列，5 个口语场景静态对照通过，顶层与 DSH 短描述／分片均守预算）。
  - `角色命令边界模糊或过度提前定稿`：**是**（理顺 6 处边界并去掉宿主特殊化，未锁死待 SuperAgent 研究的编排终态）。
  - `越界改动 memory/、模板或原文`：**是**（全部第三方原文摘录 `0 B`；3 模板仅做最小断链与冗余清理、保留全部 hook 表头；`skills/memory/` 精华回融、五模式改名 `modes/` 及三内核去 `Memory` 短描述均为 PO 结对期间亲自拍板并在 `§4.1` 逐项备案的范围微调，未大改 `memory/` 主体）。
- **Sprint Review 与收官决定（`2026-12-10 22:39+08:00`）**：
  - 先已于 Developer 会话 `2026-12-10 22:12:44+08:00` 记录 PO 全权放权原话（`§4.2`），并经 PO 于 **`2026-12-10 22:37+08:00` 在 SM 主会话直接确认**：「同意你的建议，你直接做就行，到最后推送改版本就可以了。」
  - 在 `main` 先单独提交前置 `PBI-109` 项 `③`（`c1f224a`），`--no-ff` 合入 `refs/heads/sprint-35-core-skills-rewrite`（`c24deb0`，含 N1/N2 补丁 `8f50140`），关闭 `PBI-115`、归档本日志至 `scrum/documents/sprint/sprint-35-core-skills-rewrite.md`、归档 3 个已完成子会话并清理工作树与分支、重刷本地看板，随后按「内容与改号分开提交」依次补 `CHANGELOG.md` 与升级 **`0.8.2`**、打 `sprint-35-core-skills-rewrite` 与 `v0.8.2` tag、脱敏终扫后推送 `origin` 并升级本机 Claude Code 插件与 DSH `desktop` profile。
- **Sprint Retrospective 记忆（已落盘）**：
  - 个人记忆目录 `core-kernels-unidirectional-decoupling.md`（已在 `MEMORY.md` 索引）：三核心内核与 `dsh/chunks.js` 短描述单向被依赖、零 `Memory` / `rules-layer` 反向引用，起草必读细则、模板路径与 `Map → HMW → PBI` 思维链留在 `skills/memory/`。
