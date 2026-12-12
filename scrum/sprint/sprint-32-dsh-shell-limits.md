# Sprint Backlog — Sprint 32 (dsh-shell-limits)

> Started: 2026-12-09 | Closes when the Sprint Goal is met or the Product Owner stops the Sprint | Branch: `worktree-sprint-32-dsh-shell-limits` (tag at close: `sprint-32-dsh-shell-limits`) | Product Owner: SeaPawn | Scrum Master: 主控 SM 会话 | Developer: `sprint-32-dev`（`local_f6cf02df-851e-46e6-a625-fcbdc2762bbc`，模式 2 独立会话，共享本 worktree）
> Now: Closed — 正式 `Sprint Test` 与独立 `veteran-user` 盲审（`有条件满意`，0 阻塞）均已通过，盲审定向微修 **`b24d655`** 已闭合 `SM-L1` / `L1` / `L2-b` / `S2-b`（`M1` 已补录事实偏离，`L2-a` 随收官同步双语 `docs/maintaining*.md:15`），按 PO `2026-12-09 19:44+08:00` 全权授权收官合入 `main` 并归档
> Waiting for PO: None（版本暂保 `0.8.0`、**未推送远端**；改号／`git push` 与 `PBI-118` 等后续事项汇总交总账）
> Definition of Done（单源，不复写）：[产品日志 §1.3](../../ProductBacklog.md#13-definition-of-done)（全产品通用底线，本期重点核验项待 Developer 与 PO 在 §2.2 测试口径段定出）。
> How to write this log: the Memory's *Running a Sprint* section (the memory skill's `SKILL.md`). Work remarks go in chapter 4, Increment notes.

## 1. Why

### 1.1 Sprint Goal

| 承诺 | DSH 读得全、又不拖累主线：在远期重做 DSH 原生插件之前，把现行插件在 DSH 里描述被截短、正文被剪掉导致规矩读不全的问题彻底摸清并修稳，同时把以后控制篇幅的规矩和「DSH 薄壳留主仓还是拆独立分支」定出明确结论；两头都不丢方法论完整性和 Claude Code 的日常触发体验，照着就能安心在 DSH 里跑冲刺。 |
| --- | --- |

> **对准 Product Goal / 背景与硬约束（表外，不进承诺）**：
> - 承接 Product Goal「在多项目、多会话的真实日常使用中（Claude Code 与 DSH）稳定运转——长会话不因篇幅与检索失控」。对应 `PBI-112`（[产品日志 §3.1](../../ProductBacklog.md#31-当前的-pbi) 行 136，基线 `8d22185`），涵盖 ① 描述截断、② 正文剪枝与过渡期篇幅／适配规范、③ 现行 DSH 薄壳迁独立分支解耦 vs 留主仓评估；**不含**远期深度原生插件重构（`PBI-100`）。
> - **PO 硬约束 ①（CC 正文绝对不能动）**：不为了迁就 DSH 的截断／剪枝上限去改动 `plugins/ideo-scrum/` 下的 Claude Code 方法论正文与 `description`（`skills/*/SKILL.md`、`commands/*.md`、`skills/*/references/**`、`skills/*/methods/**`）。若实测发现不改 CC 就彻底无解，须上报 PO 裁决，不得擅改。
> - **PO 硬约束 ②（过渡期可用原型定位）**：远期 `PBI-100` 才会做 DSH 深度原生插件，当前薄壳只是过渡期可用原型——方案须**轻量、低维护、可丢弃、不过度设计**。
> - **基线长度实测（`main` `8d22185`，LF 字符数；`dsh/index.js:67-83` 原样透传）**：`ideo-kernel/SKILL.md` total=14,083 / body=13,147 / desc=894（并行 Sprint 30+31 合入后预计约 16.3–16.7 KB）；`scrum-kernel/SKILL.md` total=13,456 / body=12,470 / desc=943；`sprint-kernel/SKILL.md` total=13,602 / body=12,618 / desc=940；`memory/SKILL.md` total=13,014 / body=12,624 / desc=353；`commands/scrum-master.md` body=8,912 / desc=729；`commands/supporter.md` body=8,273 / desc=977；`commands/stakeholder.md` body=6,472 / desc=599；`commands/developer.md` body=6,393 / desc=630。另有 `rolePrelude()` 将多份内核拼接进角色入口。

### 1.2 风险假设／恐惧问题

> *悲观未来视角：假设本冲刺做完后在 DSH 日常使用中仍出问题或反过来拖累主仓，最可能是以下「必须为真的前提」没成立。终局在 `## 5. Test` 按「是／否／尚未观察」逐条回标。*

| # | 必须为真的前提 | 来源（一手 / 二手） | 要回答的风险问题 |
| --- | --- | --- | --- |
| Q1 | 2026-11 测到的 500 字截断与 8192 字剪枝，在当前安装的 DSH 版本里仍存在，且没法只靠宿主配置或注册接口绕开 | **一手（旧）+ 二手**（`ProductBacklog.md:136` 记 2026-11-23 DSH `0.2.3-alpha.2` 与 2026-11-26 `FB-004`；当前版本尚未用 `dsh-doc` 复核） | 在当前本机 DSH 版本下，技能／角色描述和正文（含 `rolePrelude` 拼接后）是否仍会被实际截断或剪枝？ |
| Q2 | **在不改 CC 正文与 `description` 的前提下**，DSH 适配层／注册方式（或分支方案）能避开描述截断，且不丢关键触发词与「召唤才加载」语义 | **二手**（`8d22185` 实测 7/8 入口 `description` 为 599–977 字；结合 PO `18:21+08:00` 硬约束「CC 正文绝对不能动」） | 不改动 `plugins/ideo-scrum/` 原有 `description` 时，所选 DSH 过渡方案能否在 DSH 不截丢关键触发词，同时保持 Claude Code 侧零改动、零退化？ |
| Q3 | **在不改 CC 正文的前提下**，DSH 过渡方案（如 `dsh/` 运行时分发／拆段／路径引导／注册接口等）能让 DSH 会话实际不再被剪枝，且 AI 仍能顺利摸到全部规则而不漏读 | **二手**（`8d22185` 实测 4 个 `SKILL.md` 正文 12.5–13.1K 字，2 个角色命令 8.3–8.9K 字；Sprint 30+31 后 `ideo-kernel` 约 16.3–16.7 KB） | 按过渡方案处理后，DSH 实测会话日志里是否真正不再剪枝，且从入口到任意 `references/`／`methods/` 仍保持 `≤ 2` 跳可达？ |
| Q4 | 选定的「留主仓 vs 拆独立分支」方案足够轻量（契合过渡期原型定位），且不会把方法论正文分裂成两份各自漂移 | **二手**（`AGENTS.md:10` 与 `ProductBacklog.md:130` 要求两宿主共正文；PO `18:21+08:00` 强调 DSH 目前仅过渡用、偏原型） | 对比「现行 DSH 薄壳迁独立分支」与「留主仓」后，选定方案能否在不过度设计与不分裂两份方法论正文的前提下，避免 DSH 的限制反向卡住 Claude Code 迭代？ |

**阶段决定记录（`Why`）**：

- `2026-12-09 18:21+08:00` — **开启 Sprint 32（`PBI-112`，首次试跑模式 2）并锁定 `Why` 与两条硬约束**（决策者：PO SeaPawn；当时 `§1.1` Sprint Goal 原文快照：`DSH 读得全、又不拖累主线：在远期重做 DSH 原生插件之前，把现行插件在 DSH 里描述被截短、正文被剪掉导致规矩读不全的问题彻底摸清并修稳，同时把以后控制篇幅的规矩和「DSH 薄壳留主仓还是拆独立分支」定出明确结论；两头都不丢方法论完整性和 Claude Code 的日常触发体验，照着就能安心在 DSH 里跑冲刺。`；**PO 原话**：「我觉得没什么问题。第1件事我觉得可以啊。我说实话，CC 的正文是绝对不能动的。至于你们。怎么解决这个问题？那我就不知道了。反正 CC 的正文不能动，但是 DSA 是。因为现在还是一个过渡状态嘛，对吧。本身还是过渡用。怎么做，反正你们想想吧。」「因为最后面才会要深度地去做一次。DSH 的，一个深度的插件，现在还是一个。只是。可以用的一个东西，有点偏原型，有一点点偏。」〔注：`DSA` 为语音转写 `DSH`〕；**分工授权**：采用 **模式 2**，SM 仅定 `Why` 与并行边界，交由 `sprint-32-dev` 在本 worktree 查 `dsh-doc` 并起草 `## 2. What` 后直接与 PO 精化拍板，**不含**施工 `go-ahead` 与 `git commit / merge / tag / push`；若 `dsh-doc` 实测发现需调整 Sprint Goal，按 `scrum-event-sprint-planning.md:28` 可在 Planning 结束前由 PO 与 Developer 共同微调并同步通知 SM，原快照行不改）。

## 2. What

> **模式 2 交接说明（给 `sprint-32-dev`）**：本章由 Developer 先调用 **`dsh-doc`** 核实当前本机 DSH 真实行为，再起草 `§2.1 Map`（含 `PBI-112` 规模估点）与 `§2.2 Refinement`（含 verified DSH 事实、严守「CC 正文不动 + 轻量过渡」的候选修法对比、「留主仓 vs 拆独立分支」对比、草拟 `AC-112-*`、`T1–Tn`、DoD 重点核验项与待 PO 拍板的 `D1..Dn` 决策项），停下来与 PO 确认后再写 `## 3. How`。

**原条目全文快照（来自 `main` `8d22185` `scrum/ProductBacklog.md:136`，2026-12-09）**：

| # | 标题 | 用户故事 | 位置 | 状态 | 规模 | 备注 |
| --- | --- | --- | --- | --- | --- | --- |
| PBI-112 | DSH 现行薄壳原型修复与解耦评估（500 字描述 / 8192 字剪枝） | 作为用 DSH 的熟手，我想修复现行 DSH 薄壳原型下技能描述被截到 500 字符、SKILL.md 超 8192 字符被剪枝的问题，并评估现行 DSH 代码迁出独立分支解耦 vs 留主仓，以便深度重构前正常使用且不拖累 Claude Code | 分发：DSH／`skills/*/SKILL.md` | 待选 | 待估 | PO 2026-12-09 合并原 `PBI-100` 第一步与两个现行 Bug：① 技能清单描述截断到 500 字符（2026-11-23，DSH 0.2.3-alpha.2）；② `FB-004`（`SKILL.md` 超 DSH 8192 字符剪枝阈值，2026-11-26；v0.8.0 三内核 + `memory` 均约 12.8–13.6 KB），含制定 `SKILL.md` 篇幅／拆分规范；③ 评估现行 DSH 薄壳原型迁出到独立分支以与 Claude Code 解耦 vs 留在主仓。远期深度原生插件重构见 `PBI-100`。 |

**并行隔离边界（三线并行：与 Sprint 30 / 31 零冲突）**：

- **严格只读／禁碰**：`plugins/ideo-scrum/**`（Sprint 30 改 `ideo-kernel`/`sprint-kernel`/`memory`/`template`/`board`，Sprint 31 改 `ideo-kernel`/`sprint-kernel`/`memory`/`commands`/`template`；且 PO 已下令 **CC 正文绝对不能动**）、`ATTRIBUTION.md`、`scrum/ProductBacklog.md`（仅在 `main` 上维护）、`AGENTS.md` / `CLAUDE.md`、版本号（保持 `0.8.0`）、用户真实 DSH `desktop` / `web` profile（如需实测另建临时 profile、写无 BOM JSON，严禁用 `dsh plugin add`）。
- **勿顺手吞并 `PBI-118`**：Sprint 29 遗留的 `dsh/commitments.js` DoD 双表解析缺陷（与 `hooks/commitments.sh` 配对）已登记在 `PBI-118`，本期不静默顺修。
- **可调研与潜在改动面**（仅经 PO `go-ahead` 后动）：`dsh/`、`package.json`、`cordis.patch.yml`、`scripts/check_dsh.mjs`，以及本冲刺文档（`scrum/sprint-32-dsh-shell-limits/`）。

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / DSH 熟手使用者（人）"])
    AI["DSH / Claude Code AI 角色会话"]

    S1["1. 单源方法论正文（plugins/ideo-scrum/** 严格只读不动）"]
    S2["2. Claude Code 原生加载（description ≤ 1024，SKILL.md 全文直读）"]
    S3["3. DSH 薄壳注册层（dsh/index.js 留主仓独立目录，零侵入 CC）"]
    S4["4. DSH 清单描述层（3 个超限内核映射 ≤ 480 字紧凑描述，0 截断保护栏）"]
    S5["5. DSH 角色直呼通道（/role rolePrelude 走 user/message，首轮完整预载）"]
    S6["6. DSH skill 工具与压缩重载通道（超限内核自动按章节分片 ≤ 7500 码点 < 8192）"]
    S7["7. 共享 resourceBase 解析（各分片直指原技能目录，references/methods ≤ 2 跳可达）"]
    S8["8. 校验守门（check_dsh.mjs 硬断言 500/8192 边界 + 隔离临时 profile 压缩验真）"]

    END(["两宿主共正文稳定跑冲刺：CC 零改动零退化，DSH 描述不丢词且长会话压缩零中段剪枝"])

    S1 --> S2
    S1 --> S3
    S3 --> S4
    S3 --> S5
    S3 --> S6
    PO --> S5
    AI --> S4
    S4 --> S6
    S5 --> S7
    S6 --> S7
    S2 --> END
    S7 --> S8
    S8 --> END
```

| 编号 | 地图落点 |
| --- | --- |
| PBI-112 | 步骤 `3 → 4 / 5 / 6 → 7 → 8`（**规模估点：`M`，预计 3 会话**——依 `details/product-log.md:22` `S`=1–2、`M`=3–5、`L`=>5 会话口径：① Planning `What + How` 1 会话；② `dsh/` 运行时紧凑描述与自动分片 + `scripts/check_dsh.mjs` 含 17 KB 增长夹具单测 1 会话；③ 隔离临时 DSH WebUI 内置浏览器实测与会话日志压缩零剪枝取证 + SM 独立审阅收官 1 会话） |

### 2.2 Refinement

**零、POV 与 HMW 问题归属（依 `details/refinement.md` 七步法）**

- **POV（逐字取自 `PBI-112` 用户故事）**：作为用 DSH 的熟手，我想修复现行 DSH 薄壳原型下技能描述被截到 500 字符、`SKILL.md` 超 8192 字符被剪枝的问题，并评估现行 DSH 代码迁出独立分支解耦 vs 留主仓，以便深度重构前正常使用且不拖累 Claude Code。
- **HMW 问题展开与归属划分**：

  | # | How Might We 问题 | 归属 | 当前状态 |
  | --- | --- | --- | --- |
  | HMW-1 | 我们如何在**不碰 `plugins/ideo-scrum/**` 一字一句**的前提下，让 DSH `<available_skills>` 清单既不因 500 字截断丢掉关键触发词与「召唤才加载」负向护栏，又不在宿主升级时炸掉内置 preset？ | 事实由 `dsh-doc` 一手查清；Developer 提备选，**PO 拍板 `D1`** | 已查清，待 PO 定 |
  | HMW-2 | 我们如何用最轻、可随时丢弃的 `dsh/` 过渡机制，避开 DSH 长会话压缩对 `> 8192` 码点 `tool/result` 的中段挖空，同时自动接住 Sprint 30+31 合入后涨至 `~16.7 KB` 的 `ideo-kernel/SKILL.md` 并保住 `≤ 2` 跳可达？ | 事实由 `dsh-doc` 一手查清；Developer 提 4 方案对比，**PO 拍板 `D1 / D2`** | 已查清，待 PO 定 |
  | HMW-3 | 在远期 `PBI-100` 深度原生插件到来前，我们如何安放这 ~350 行 DSH 薄壳代码，既不给日常 Claude Code 主线迭代添乱，又不制造双分支合并税与方法论正文漂移？ | Developer 给利弊评估，**PO 拍板 `D3`** | 已评估，待 PO 定 |

---

**① 本机 DSH 实核事实表（`dsh-doc` 一手查验，零猜测）**

> **核验锚点**：`$LOCALAPPDATA/Programs/DeepSeek Harness/DeepSeek Harness.exe`（`ELECTRON_RUN_AS_NODE=1` 只读直查 `resources/app.asar/dsh/node_modules/@deepseek-ai/*` 源码与配置目录；零触碰用户 `~/.dsh` profile）。

| 核查维度 | 本机一手实核结论（DSH `0.2.3-alpha.4` / Electron `44.11.5`） | 精确源码与配置依据（`app.asar` 内） | 对本插件（`8d22185` + Sprint 30/31 增量）的实际影响 |
| --- | --- | --- | --- |
| **本机版本与 `engines.dsh`** | 已装 `@deepseek-ai/dsh` **`0.2.3-alpha.4`**；当前根 `package.json` 的 `"engines": { "dsh": ">=0.2.2-rc.5 <0.3.0" }` 合法匹配，无需改版本范围 | `@deepseek-ai/dsh/package.json`（`version: "0.2.3-alpha.4"`） | 版本声明现成兼容，可正常挂载 |
| **`500` 字描述截断（是否存在及精确位置）** | **仍存在，且仅作用于 `modelInvocable: true` 的 `<available_skills>` 模型清单**：`DEFAULT_CATALOG_DESCRIPTION_MAX_LENGTH = 500`；`catalogDescription()` 先把空白归一为单空格，长度 `> 500`（UTF-16 码元）时硬截为 **`slice(0, 497) + '...'`**；`SkillSummary.whenToUse` 字段虽存在，但 **`dsh-tool-skill` 渲染清单时完全忽略 `whenToUse`** | `@deepseek-ai/dsh-tool-skill/src/index.ts:30, 55-63, 239-240, 421-424` | ① **3 个内核被腰斩**：`ideo-kernel`（`894→500`，截在 `"Every role loads this shared toolbox first:"` 处，丢掉五模式方法词、`IdeoBacklog`、原型禁进增量与「不召唤 Scrum」边界）；`scrum-kernel`（`943→500`，截断在负向规则半句 `"without such a summons, ..."`）；`sprint-kernel`（`940→500`，截断在半个词 `"not a s..."`）。<br>② **`memory`（`353` 字）未截断**。<br>③ **4 个角色命令（`/scrum-master` 等）不受影响**：因 `dsh/index.js:99` 设为 `modelInvocable: false`，根本不进 `<available_skills>`；Web/Desktop `/` 菜单走 `SessionSkillCatalog.list()`，**全文返回 `description` 不截断**（`@deepseek-ai/dsh-api-session-controller/src/skill-catalog.ts:78-87`） |
| **通道 A：清单技能 `skill` 工具加载（`8192` 剪枝真相）** | **首次调用返回时不截断，但会话压缩（自动压力触发或手动 `/compact`）时按 `8192` Unicode 码点硬剪中段！**<br>1) `dsh-skill` 与 `dsh-skill-filesystem` 加载无字数上限；Web `standard/ptc/cordis` preset 未挂载 `spill-policy`（`dsh-base:445` 亦高达 `12500` tokens），故刚调完 `skill` 当轮全文可见。<br>2) **剪枝真凶**：`@deepseek-ai/dsh-compaction-tool-result-pruner` 默认 **`thresholdChars: 8192`、`headChars: 4096`、`tailChars: 1024`**——压缩触发时扫描 `session.surface.nodes` 上所有 `tool/result` 事件，将 `> 8192` 码点（含 `<skill_content>` 包装约 395 字）的文本永久替换为 **`前 4096 码点 + "\n\n[... tool result middle pruned ...]\n\n" + 后 1024 码点`** | `@deepseek-ai/dsh-skill/src/index.ts:179-192`；`@deepseek-ai/dsh-compaction-tool-result-pruner/src/config.ts:7-14`、`src/index.ts:83-180`；`presets/standard.patch.yml:80-85` | 4 个 `modelInvocable` 技能渲染后长度全部超限：`ideo-kernel` `13,648` 码点（Sprint 30+31 合入后约 **`16,700–17,100` 码点**）、`scrum-kernel` `12,978`、`sprint-kernel` `13,101`、`memory` `13,117`。一旦跑长冲刺触发压缩，**每个技能中段被挖掉 `7,850–12,000` 字（60%–70% 的方法表与规约条目蒸发）**，且表面仍留着残缺 `tool/result`。*(注：`read` 工具返回同样是 `tool/result`，单次读超 `8192` 码点在压缩时也会被剪中段。)* |
| **通道 B：角色命令 `/<role>` 的 `rolePrelude()` 拼接真相** | **首轮不走 `tool/result`，完全不受 `8192` 剪枝；但压缩后重载会二次踩进通道 A 剪枝陷阱！**<br>1) 用户输入 `/scrum-master` 等时，`dsh-tool-skill` 在 `agent/pre-step` 注入的是 **`user/message`**（`source: { kind: 'skill-invocation', name, form: 'instructions' }`），`ToolResultPruner` 只扫 `tool/result`，故首轮 ~45–48 KB 拼接全文 **100% 完整送达**。<br>2) 长会话触发 `dsh-compaction-basic` 摘要时，该 `user/message` 被浓缩为摘要；随后 `dsh/index.js:121` 的 `ideo-scrum:memory` 提醒模型调 **`skill` 工具**重载 `memory`（及冲刺中调 `skill` 加载 `sprint-kernel`），返回的 `> 13,000` 码点 `tool/result` 在下一轮压缩时即被 `8192` 剪掉中段 | `@deepseek-ai/dsh-tool-skill/src/index.ts:198-225`；`@deepseek-ai/dsh-compaction-basic/README.md:135, 181`；`dsh/index.js:93-123` | 解释了为何短会话直呼 `/scrum-master` 看似正常，而真实长冲刺（压缩后重载 `memory` / 中途加载 `sprint-kernel` / 不带角色直呼 `ideo-kernel`）会丢规矩——必须把 **`skill` 工具通道**修到单次结果 `< 8192` 码点 |
| **通道 C：`systemPrompt.section()` 与 `context()`** | 二者均无 `8192` 上限且不属 `tool/result`（压缩后 `section` 重建完整 system head，`context` 被摘要替换后自动重放）；**但均不适合塞入数十 KB 全量技能正文** | `@deepseek-ai/dsh-system-prompt/src/index.ts:64-120`；`@deepseek-ai/dsh-agent-loop/src/runtime-context.ts:61-90` | ① 全局 `section()` 会让非 `ideo-scrum` 普通编程会话每轮白背 ~15K tokens 且违背 `scrum/sprint`「召唤才加载」；中途动态挂 `section()` 则打断前缀缓存。<br>② `runtime-context.ts:83` 把所有动态 `context()` 拼成**同一条**快照消息——只要 `workingDirectory`、`time-context` 或 `commitments` 任一变化，就会把整包数十 KB 再次追加进历史，造成严重 token 膨胀 |
| **有无官方配置／注册接口免改代码绕开** | `tool-skill` 虽支持 `config.catalogDescriptionMaxLength`，`tool-result-pruner` 虽支持 `config.thresholdChars`，**但第三方 bundle 无法安全单改这两个字段**；唯一干净的官方接口是 **`dsh/index.js` 自身调用的 `ctx.skills.register()`** | `@deepseek-ai/dsh-web-app/cordis.patch.yml:631-663`；`presets/standard.patch.yml:42, 80`；`dsh-doc` `compositions.md:50-61`、`composition-reference.md:10` | Web/Desktop 禁用了 Host 层 `tool-skill` 与 `tool-result-pruner`，改在 `preset-standard` / `ptc` / `cordis` 的 `config.plugins` 数组内挂载；Cordis patch 对 `preset-*` 的 `config` 是**整块覆盖、不深度合并**，覆写即硬绑死当前 DSH 版本的 137 行 preset 清单 |

- **对照 `§1.1` Sprint Goal 核验（依 `read-the-goal`）**：一手事实完全印证 `Q1–Q4` 的风险指向，现行 `§1.1` Sprint Goal 准确无误，无需调整承诺原文。

---

**② 500 字描述截断 + 8192 字正文剪枝的轻量过渡方案对比（全部严守「CC `plugins/ideo-scrum/**` 零改动」）**

- **共用的 500 字描述层解法（方案 A / B / C 共用，仅约 20 行常量 + 断言）**：
  - 在 `dsh/` 内为唯一受影响的 **3 个超 500 字 `modelInvocable` 内核**（`ideo-kernel`、`scrum-kernel`、`sprint-kernel`）维护一份 `≤ 480` 字的 DSH 紧凑路由描述映射（完整保留 `ideo-kernel` 五模式与方法触发词 +「不召唤 Scrum」边界，以及 `scrum-kernel` / `sprint-kernel` 的 `Use only when summoned` + 日志文件名 +「泛问不加载」负向护栏）；`memory`（`353` 字）与 4 个 `/role` 命令（`modelInvocable: false`，不进 `<available_skills>`）原样透传 `plugins/ideo-scrum/` 字段。
  - 在 `scripts/check_dsh.mjs` 增加硬断言：所有 `dsh/` 注册且 `modelInvocable !== false` 的技能，空白归一后 `description.length <= 500`（零 `...` 截断），且必含各自核心触发与负向护栏关键词。

- **针对 8192 字 `ToolResultPruner` 正文剪枝的 4 个实质差异过渡方案对比**：

| 方案 | 核心做法（均不改 `plugins/ideo-scrum/**` 一字） | 过渡期实现与维护成本 | 风险与局限 | `≤ 2` 跳可达？ | Sprint 30+31 涨至 `~16.7 KB` 适应力 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| **方案 A：运行时按章节自动分片注册（推荐）** | ① `/<role>` 的 `rolePrelude()` 保持 `user/message` 全文直注不拆（首轮 0 额外调用）；<br>② `skill` 工具注册的 4 个技能（三内核 + `memory`）：`dsh/` 按渲染后总长（单片预算 `≤ 7,500` 码点 `< 8192`，留足 `<skill_content>` 包装裕量）在 `## ` 二级标题／表格行边界（续表自动复刻表头）**运行时自动切分为主技能 `<name>` + 续片 `<name>-2`（必要时 `-3`）**；<br>③ 主技能末尾自动附 1 行强制续载指令与续片章节目录；续片 `userInvocable: false, modelInvocable: true`，**共享原技能 `resourceBase`**，描述固定为 `≤ 160` 字禁误触短句；同步更新压缩后 `ideo-scrum:memory` 重载提示词 | **极低**：纯 `dsh/` 内 ~70 行无依赖切分函数 + `check_dsh.mjs` 单测；后续 CC 任意增删 `SKILL.md` 字数均**自动重算分片、零手工维护**；`PBI-100` 时整包可弃 | `<available_skills>` 清单多出 4–5 行简短 `- <kernel>-2: Continuation...`（共约 600 字）；直接调 `skill` 或压缩后重载时模型需同轮或连步调 2–3 个分片 | **是**（主片与续片 `resourceBase` 均直指原 `skills/<kernel>` 目录，到 `references/` / `methods/` 仍为 `1–2` 跳） | **自动无感适配**（`14 KB` 切 2 片，涨至 `16.7 KB` 或 `PBI-115` 扩写自动切 3 片，单片永 `< 8192`） | **★ 推荐** |
| **方案 B：瘦骨架 `skill` + `read(offset, limit)` 分窗读原盘** | ① `/<role>` 全文预载同 A；<br>② `skill` 注册超 `8192` 时，`dsh/` 只返回前 ~5,500 字 + 原盘 `SKILL.md` 绝对路径与各 `##` 章节精确起止行号表，指令模型用 `read(file_path, offset, limit≤120)` 分窗补读后半截（不注册 `-2` 续片技能） | **低**：`dsh/` 约 45 行行号索引生成器，`<available_skills>` 零新增行 | **双漏点风险**：① `read` 结果也是 `tool/result`，模型若未传 `limit` 一次读完 14–17 KB，压缩时照样被 `8192` 剪掉中段；② 便宜模型可能只看前 5,500 字偷懒不调 `read`，漏掉底部的 45 篇方法表或后半规约 | **是**（`SKILL.md` 索引 → `read` 原文件分段 → `references/` / `methods/` 仍 `≤ 2` 跳） | 自动重算行号，但文件越长所需 `read` 窗口越多、模型漏读率越高 | 备选（防呆弱于 A） |
| **方案 C：拦截 `skill` 动态挂载会话级 `systemPrompt.section`** | 模型调 `skill` 时返回 `< 1 KB` 短回执，同时通过 `agent/created` + `sessionProjections` 从会话日志折叠已加载技能集，动态注册到 `agent.ctx.systemPrompt.section()`（永不走 `tool/result`） | **高（过度设计）**：需写 Cordis 会话投影、恢复重放与双重 disposer 生命周期（`practices.md` 原则 1–2），实质提前做 `PBI-100` | 会话中途动态增改 `system/message` 会打断 LLM 前缀缓存（`compaction-basic` README:195）；违背 PO 硬约束 ②「过渡原型须轻量」 | **是** | 单 section 无 `8192` 上限，但长期挤占 system head | 不推荐（过重） |
| **方案 D：`cordis.patch.yml` 覆写官方 `preset-standard` 等阈值** | 在 `cordis.patch.yml` 中覆写 `id: preset-standard` / `ptc` / `cordis`，将 `catalogDescriptionMaxLength` 改 `1024`、`thresholdChars` 改 `24576` | **极脆弱（高升级维护税）**：Cordis patch 整块替换 `preset-*` 的 `config`，必须硬拷贝 DSH `0.2.3-alpha.4` 整份 137 行 preset 定义 | DSH 每次小版本升级增改内置工具都会被本插件旧副本覆盖或直接激活报错；且污染用户在 Web 编辑器保存的 preset 与全会话其他工具剪枝策略 | **是** | 若以后涨超 `24576` 又要再改硬编码阈值 | **否决** |

- **配套拟定的「过渡期篇幅与跨端分工规矩」（回应 Sprint Goal「以后控制篇幅的规矩」，待 PO 在 `D2` 拍板）**：
  1. **Claude Code 侧按自身规律自然演进，绝不被 DSH `500 / 8192` 反绑**：CC 顶层 `description` 继续只守 **CC `1024` 字符上限**与触发区分度（`AGENTS.md:26-29`）；CC `SKILL.md` 正文按方法论完整性、自足性与 `≤ 2` 跳分层（操作细则进 `details/`、`references/`、`methods/`）自然演进，不为迁就 DSH 删减正文或在 `plugins/ideo-scrum/` 内强拆碎片文件。
  2. **DSH 窄口全部由 `dsh/` 薄壳层吸收 + `check_dsh.mjs` 自动守门**：`500` 字清单描述上限由 `dsh/` 紧凑描述表承担，`8192` 字 `tool/result` 剪枝阈值由 `dsh/` 运行时自动分片承担；每次改插件跑既有的 `node --test scripts/check_dsh.mjs`（`AGENTS.md:18`）即可自动校验所有 DSH 注册项 `description ≤ 500` 且所有 `skill` 渲染分片 `< 8192` 码点——普通扩写 `SKILL.md` 正文零人工同步，仅新增／删除顶层 `SKILL.md` 或改顶层触发边界时更新 `dsh/` 对应紧凑描述。

---

**③ 仓库形态评估：「现行 DSH 薄壳留主仓 `main`（R1）」vs「迁出独立分支解耦（R2）」**

| 评估维度 | **选项 R1：现行 DSH 薄壳继续留主仓 `main`（推荐）** | **选项 R2：迁出到独立长寿分支（如 `dsh-prototype`），`main` 删 `dsh/` 等** |
| --- | --- | --- |
| **现行代码体量与物理隔离度** | 运行时仅 `dsh/index.js` + `dsh/commitments.js` + `dsh/locale/` + 根 `package.json` + `cordis.patch.yml`（总计 **< 450 行**），与 `plugins/ideo-scrum/` 目录完全正交（本期与 Sprint 30 / 31 三线并行**零文件冲突**已实证） | 为 < 450 行薄壳单独维护一条长期分支，还要在 `main` 上全仓清零 `README*.md`、`docs/`、`AGENTS.md`、`ProductBacklog.md` 的根目录双端分发说明（改动面反而远大于修 bug 本身） |
| **共正文维护成本与防漂移（`Q4`）** | **零跨分支同步**：`dsh/index.js` 单源直读 `../plugins/ideo-scrum/`；Sprint 30、31、`PBI-115`、`PBI-109` 一合入 `main`，DSH 端即刻同步最新方法论正文，**绝对不会分裂或滞后** | **持续合并税 + 时间轴漂移**：每次 `main` 改方法论都必须切去 `dsh-prototype` 手动 `git merge main`；一旦漏合，DSH 用户跑的就是过期旧规矩 |
| **对 Claude Code 主线迭代的干扰** | 采用方案 A 后，DSH 的 `500 / 8192` 不再反向限制 CC 字数；日常仅跑 1 条 `< 1s` 的 `node --test scripts/check_dsh.mjs`，对 CC 迭代几乎**零负担** | `main` 省掉 `< 1s` 的 `check_dsh.mjs`，但换来跨分支追平与双端文档口径分裂的心智负担 |
| **PO 日常本机挂载体验** | PO 的 DSH `desktop` profile 本地链接直接指主检出即可长期稳定工作，切回 `main` 或打冲刺 tag 均不断链 | 主检出一留在 `main` 就没有 `package.json` / `dsh/`，DSH 插件直接失联报错；PO 必须在盘上额外常驻挂一个专供 DSH 的 worktree 目录 |
| **向远期 `PBI-100` 过渡的成本** | 几百行纯 JS 薄壳随时可原地替换；等 `PBI-100` 真正引入 Web UI 构建链、专属模式或独立依赖时，再按实际工程体量决定留子目录还是拆包／拆仓，一步到位 | 现在拆一次过渡分支、改一遍全仓文档，等 `PBI-100` 深度重做时还要再改第二次，违背「过渡期低维护、不过度折腾」原则 |

- **Developer 推荐结论**：**选 R1（过渡期继续留主仓 `main`）**——此前觉得 DSH「拖累主仓」的根源是担心 `500 / 8192` 逼着 CC 改短 `SKILL.md`；一旦由 `dsh/` 自动分片吸收限制，留主仓既保住 100% 单源零漂移，又没有任何维护负担。把仓库／目录结构拆分留给远期 `PBI-100` 按深度原生架构统一决策。

---

**④ 明确不做（Out of scope）**

1. **严禁触碰 `plugins/ideo-scrum/**`**：不改任何 `SKILL.md`、`commands/*.md` 的正文与 `description`，不改 `references/**`、`methods/**`、`template/**`、`board/**`、`hooks/**`。
2. **不做 `PBI-100` 深度原生重构**：不开发 DSH Web UI 组件／Slot、不建自定义 Agent Preset 模式、不引入前端构建链或复杂 Cordis 会话投影服务。
3. **不顺手吞并 `PBI-118`**：不动 `dsh/commitments.js` 的 DoD 双表解析逻辑及规约层开关遗留细项，保持单责。
4. **不碰禁区文件与真实用户环境**：不改 `scrum/ProductBacklog.md`（收官由 SM 在 `main` 更新）、`ATTRIBUTION.md`、`AGENTS.md` / `CLAUDE.md`、版本号（保持 `0.8.0`）；绝不触碰用户 `~/.dsh` 下的 `desktop` / `web` profile，绝不执行 `dsh plugin add`。

---

**⑤ 草案验收条件（`AC-112-*`）与草案 `Test` 验证口径（`T1–T5` + DoD 映射）**

- **草案验收条件（Acceptance Criteria）**：
  - **`AC-112-1`（CC 零改动护栏）**：`git diff main...HEAD -- plugins/ideo-scrum/` 输出严格为空（0 文件、0 行改动），`claude plugin validate --strict plugins/ideo-scrum` 0 错通过。
  - **`AC-112-2`（DSH 500 字描述零截断与语义保真）**：`dsh/` 注册的所有 `modelInvocable !== false` 技能，经空白归一后的 `description` 长度严格 `≤ 500` 字符（经 DSH `catalogDescription(..., 500)` 处理后与原文逐字相等、零 `...` 截尾）；3 个核心内核保留各自关键触发词与「召唤才加载／不自动召唤 Scrum」负向护栏；4 个 `userInvocable: true, modelInvocable: false` 角色命令保持完整描述与调用策略不变。
  - **`AC-112-3`（DSH 8192 字剪枝免疫与未来增长自适应）**：`dsh/` 注册的所有 `modelInvocable !== false` 技能，经 DSH `renderSkillContent()` 包装后的完整文本长度严格 `< 8192` Unicode 码点（触发 `ToolResultPruner` `thresholdChars: 8192` 时 0 字被剪）；拼接同一内核全部分片后完整覆盖原 `SKILL.md` 全部章节与表格行（零丢行、续表表头完好），各分片 `resourceBase` 均指向原技能目录，到任意 `references/` 与 `methods/` 保持 `≤ 2` 跳可达；在模拟 Sprint 30+31 合入后 `ideo-kernel/SKILL.md` 扩至 `≥ 17 KB` 的夹具下无需改代码自动多分片并全过断言；`/<role>` 的 `rolePrelude()` 首轮全文预载顺序（`ideo-kernel → scrum-kernel → memory → role`）与 `rules: "off"` 行为保持兼容。
  - **`AC-112-4`（篇幅分工规矩与仓库形态定案落盘）**：经 PO 拍板的「过渡期跨端篇幅分工规矩」与「DSH 薄壳留主仓 vs 拆独立分支」明确结论及理由完整记入本冲刺日志（收官归档至 `scrum/documents/sprint/` 并同步产品日志 `PBI-112` / `PBI-100` 备注口径）。
  - **`AC-112-5`（DSH 打包与隔离环境实证）**：`npm pack --dry-run --json --ignore-scripts` 完整包含新增／修改的 `dsh/` 模块且无多余脏文件；按 `D4` 选定深度完成验证（推荐含隔离临时 `DSH_HOME` / `DSH_AGENTS_HOME` 下真实 DSH `0.2.3-alpha.4` 会话日志取证：`skill-catalog` 零 `...` 截断、`skill` 加载后执行 `/compact` 零 `[... tool result middle pruned ...]`、`/scrum-master` `skill-invocation` 与 `runtime-context` 正常）。

- **草案 `Test` 验证项（`T1–T5`，测试前锁定通过线，依 `tests-criteria-first`）**：

  | 编号 | 验证方法 | 硬通过线（Pass line） |
  | --- | --- | --- |
  | `T1` | **隔离与格式基线校验**：`git diff main...HEAD -- plugins/ideo-scrum/ ATTRIBUTION.md AGENTS.md CLAUDE.md scrum/ProductBacklog.md` + `claude plugin validate --strict plugins/ideo-scrum` + LF / 零泄密扫描 | 禁区 diff 0 行；`--strict` 0 错误 0 警告；变更文件纯 LF，全仓 0 私网地址／凭据／令牌 |
  | `T2` | **`check_dsh.mjs` 自动化契约与剪枝边界单测**：`node --test scripts/check_dsh.mjs` | 既有承诺／开关测试全绿 + 新增断言全绿：① 全部 `modelInvocable` 技能 `catalogDescription(desc, 500) === normDesc`（0 `...`）；② 全部 `modelInvocable` 技能 `codePointLength(renderSkillContent(skill)) < 8192`；③ 分片拼回覆盖原 `SKILL.md` 100% 章节与表行且 `resourceBase` 解析 `../<kernel>/...`、`methods/...`、`references/...` `≤ 2` 跳零死链；④ `17 KB+` 膨胀夹具自动切 3 片全过；⑤ `rolePrelude` 顺序与 `IDEO_SCRUM_RULES=off` 全过 |
  | `T3` | **DSH 分发包清单核验**：`npm pack --dry-run --json --ignore-scripts` | `files` 清单覆盖全部 `dsh/*.js`、`dsh/locale/*.json`、`cordis.patch.yml` 及引用的 `plugins/ideo-scrum/` 资源，0 临时文件或测试垃圾混入 |
  | `T4` | **本机 DSH `0.2.3-alpha.4` 隔离临时 WebUI + 本窗口内置浏览器（`mcp__Claude_Browser__*`）与会话日志双验**（建无 BOM UTF-8 临时 profile、零读取凭据、不动用户 `desktop`/`web` profile） | 同时检查内置浏览器 WebUI 与持久化 `session.v4.jsonl.zstd`（不靠模型口头复述）：① `/` 菜单 4 角色完整描述可见且无 `*-2` 续片混入，`skill-catalog` 事件无 `...` 截尾；② `/scrum-master` 产生完整 `skill-invocation` + `runtime-context`，调 `skill` 连载多分片后执行无参 `/compact` 能正常回放 `runtime-context` 并触发多片重载；③ 额外用本机 `@deepseek-ai/dsh-compaction-tool-result-pruner` 实核全部 `skill` `tool/result`（配 `> 8192` 未切分正例对照），`compaction/prune` 与 `[... tool result middle pruned ...]` 严格为 **0** |
  | `T5` | **SM 独立审阅 + `Q1–Q4` 风险问题终局回标**（依 `reviewer-required`） | 非施工者（主控 SM 会话或独立审阅子代理）逐条核对 `AC-112-1..5` 与产品日志 `§1.3` DoD 0 阻塞；`§1.2` `Q1–Q4` 全部有实证回标 |

- **[产品日志 §1.3 Definition of Done](../../ProductBacklog.md#13-definition-of-done) 本期核验口径（依 `dod-in-product-log`、`record-the-tests`）**：
  - **Output Done 重点核验项**：① *内容自足、≤2 跳可达、无死链旧值*（重点核分片 `resourceBase` `≤ 2` 跳与无死链，`T2`）；② *CC/DSH 共正文且轻测校验通过*（重点核单源共正文、`--strict`、`check_dsh.mjs`、`npm pack` 及 `T4` 隔离环境会话日志，`T1–T4`）；③ *日志看板版本同步、原型隔离、零泄密*（重点核日志状态一致、UTC+8、无原型混入、仓内零凭据与私网地址，`T1/T5`）。
  - **Output Done 条件未触发／沿用基线项**：*源文忠实、署名与非商授权合规*（本期 `plugins/ideo-scrum/**` 与 `ATTRIBUTION.md` 0 改动，`dsh/` 新增纯运行时适配代码属仓库自有代码，不引入新第三方摘录，`T1` diff 为证）。
  - **Outcome Done 观察口径**：本期直接支撑 *压缩重开与换端可凭日志续接* 与 *角色自走守规约、少靠口述* 在 DSH 侧的底座修复（通过 `T2/T4` 验证压缩后规约不再被剪空）；跨多项目长期日常体感在 `## 5. Test` 按实证如实标注「部分观察（隔离实测通过，跨项目日常待持续观察）」，不夸大宣称全量 Outcome 已完结。

---

**⑥ 待 PO 拍板的决策清单（`D1–D5`，已全部由 PO 拍板定案）**

| 编号 | 待拍板问题 | 备选方案 | PO 最终定案（`2026-12-09 18:52 / 18:54+08:00`） |
| --- | --- | --- | --- |
| **`D1`** | **DSH 500 字描述截断 + 8192 字正文剪枝的过渡修法** | **A**（`dsh/` 紧凑描述 + `/role` 保全文预载 + `skill` 工具超限内核自动按章节／表行分片） / **B** / **C** / **D** | **✓ 定案 A + 补充压缩后 `sprint-kernel` 重载提醒**（CC `plugins/ideo-scrum/**` 严格一字不动） |
| **`D2`** | **以后控制篇幅与跨端适配的规矩** | **G1**（CC 按 `1024` 与方法论自足性自然演进，`500/8192` 全由 `dsh/` + `check_dsh.mjs` 吸收） / **G2** | **✓ 定案 G1** |
| **`D3`** | **现行 DSH 薄壳的仓库形态** | **R1**（过渡期继续留主仓 `main`，待远期 `PBI-100` 深度重做时再定结构） / **R2** | **✓ 定案 R1** |
| **`D4`** | **本期 `Test` 的 DSH 验证深度** | **V1**（`T1–T3` + `T4` 临时 DSH 实测） / **V2** | **✓ 定案 V1（PO 指定用本窗口内置浏览器打开临时 DSH WebUI 实测 + 会话日志核验）** |
| **`D5`** | **阶段门禁（`What → How`）** | 结束 `What` 并授权起草 `## 3. How`（写完交主控 SM 审阅，再由 PO 放行 `go-ahead`） | **✓ 已授权进入 `How`**（远端 `git push` 暂不执行） |

**阶段决定记录（`What`）**：

- `2026-12-09 18:52+08:00` & `18:54+08:00` — **拍板锁定 `## 2. What` 全部决策（`D1=A` 含冲刺压缩重载提醒、`D2=G1`、`D3=R1`、`D4=V1` 本窗口内置浏览器 WebUI 实测、`PBI-112` 规模 `M`），结束 `What` 精化并授权进入 `## 3. How`**（决策者：PO SeaPawn；当时 `§1.1` Sprint Goal 原文快照：`DSH 读得全、又不拖累主线：在远期重做 DSH 原生插件之前，把现行插件在 DSH 里描述被截短、正文被剪掉导致规矩读不全的问题彻底摸清并修稳，同时把以后控制篇幅的规矩和「DSH 薄壳留主仓还是拆独立分支」定出明确结论；两头都不丢方法论完整性和 Claude Code 的日常触发体验，照着就能安心在 DSH 里跑冲刺。`；**PO 原话**：「啊，我不定了，就按照你。最基本的想法就是按照你的推荐来做就行了。按照你的推荐来做就行了，我不订了。我做完之后，然后直接做 How 做 How 之后，呃让 master 去审阅。然后我给你放行。」「但反正我要提几个点。然后我就不会放心了。首先你不能动我 CC 的技能。我不管你 DSA 是怎么做，但是你 CC 你不能动。就是 CC 相关的那个插件，你不能动。然后就是最后你做测试的时候，你可以去用我们的 WebUI。就是你就可以在这个窗口当中打开啊。就用内置浏览器去打开，然后去做测试。啊，最后更新插件了。嗯，是反正是你，嗯，不过这个好像不着急，推送到远端还不着急，还早，那就前面这两个点吧，你知道就行。」；**授权范围**：仅授权起草 `## 3. How` 并交主控 Scrum Master 审阅，**未授权**施工写代码、git 提交或远端推送）。

## 3. How

| # | Work item | Output | Done when |
| --- | --- | --- | --- |
| 1 | `112-a` 实现 DSH 紧凑清单描述映射、三层确定性分片器与压缩双项重载提示（CC 零改动） | 新建 `dsh/chunks.js`（纯函数：3 条 `≤ 480` 字紧凑描述 + CRLF 归一 + 围栏／署名／表格感知的三层码点分片器）并接入 `dsh/index.js`（保 `rolePrelude` 吃未切分原文，展开 `modelInvocable` 主片与 `<name>-2` / `-3` 续片，更新 `activeRouting`、`offRouting`、`ideo-scrum:<carrier>` 与 `offContextText` 压缩重载提示） | ✓ 2026-12-09 `dsh/` 在默认 `memory` 与 `IDEO_SCRUM_RULES=off` 下均无错挂载且 `dispose()` 清零；`git diff main...HEAD -- plugins/ideo-scrum/ ATTRIBUTION.md AGENTS.md CLAUDE.md docs/ scrum/ProductBacklog.md` 输出严格为空（0 字节改动） |
| 2 | `112-b` 升级并扩展 `scripts/check_dsh.mjs` 契约单测（含 260 字长路径、17.5KB 膨胀夹具与剪枝器免疫）及打包校验 | 更新 `scripts/check_dsh.mjs` 既有 5 处断言以兼容续片且不弱化角色预载与 `rules=off` 保证；新增 `catalogDescription(≤ 500)` 零 `...`、260 字含 `&` 深路径 `renderSkillContent < 8192` 码点、无损拼回与续表表头、SGEP 署名绑定、`17.5 KB`（45 方法）膨胀夹具三分片、`ToolResultPruner` 正反例单测；执行 `T1–T3` | ✓ 2026-12-09 `node --test scripts/check_dsh.mjs` 100% 通过；`claude plugin validate --strict plugins/ideo-scrum` 0 错 0 警告；`npm pack --dry-run --json --ignore-scripts` 覆盖 `dsh/chunks.js` 与 `dsh/index.js` 且 0 脏文件 |
| 3 | `112-c` 隔离临时 DSH `0.2.3-alpha.4` WebUI + 本窗口内置浏览器（`mcp__Claude_Browser__*`）与持久化日志 `T4` 实测及清理 | 建无 BOM UTF-8 临时 profile `s32-t4`（Junction 链向本 worktree，零读取凭据、不动真实 `desktop`/`web` profile）；用内置浏览器打开临时 WebUI 实测 `/` 菜单、`/scrum-master`、多分片 `skill` 加载、无参 `/compact` 与重载，并用本机 `ToolResultPruner` + `session.v4.jsonl.zstd` 解码取证；安全解 Junction 停服清理，脱敏证据归档仓外 | ✓ 2026-12-09 WebUI 与 `session.v4.jsonl.zstd` 均实证 `skill-catalog` 0 处 `...`、`skill` `tool/result` 全部 `< 8192` 码点、`ToolResultPruner` 实跑返回 `null`（正例 `> 8192` 必触发 `PRUNE_MARKER`）且 0 处 `compaction/prune`；临时进程／目录清零，用户正式 `desktop`/`web` profile 前后哈希一致 |
| 4 | `112-d` 落盘 `G1 / R1` 定案与 `T1–T4` 实证至第 4、5 章，零泄密终检并移交主控 SM 独立审阅（`T5`） | 在 `SprintBacklog.md` `## 4` 与 `## 5. Test` 完整填入 `T1–T4` 证据路径、`AC-112-1..5` 与产品日志 `§1.3` Output/Outcome Done 逐项核对及 `Q1–Q4` 回标；执行全仓 LF、零 token/URL/凭据残留与禁区 0 diff 终检，更新头部移交主控 SM | ✓ 2026-12-09 `SprintBacklog.md` 第 3–5 章与 `AC-112-1..5` 完整闭环，全仓 0 私网地址／token／凭据残留、`plugins/ideo-scrum/**` 0 diff，已就绪待主控 SM 执行 `T5` 独立审阅与收官 |

---

**零、总体架构与严格文件边界（单主路线 `D1=A + D2=G1 + D3=R1 + D4=V1`）**

```mermaid
flowchart TD
    DISK["plugins/ideo-scrum/skills/*/SKILL.md & commands/*.md（100% 只读零改动）"]
    READ["dsh/index.js :: readEntry() 读取原始 description + 未切分正文"]
    PRE["rolePrelude(rawEntries) → 4 个 /role 命令（modelInvocable: false，首轮 user/message 全文预载）"]
    SPLIT["dsh/chunks.js :: expandModelSkill(entry)"]
    DESC["DSH_COMPACT_DESCRIPTIONS（3 个超限内核 ≤ 480 字；memory 353 字直通；续片 ≤ 146 字）"]
    TIER["splitSkillBody(lfBody, effectiveBudget ≤ 7200 cp)：Tier1 ## 章节+署名绑定 → Tier2 块与表格续表头 → Tier3 行/码点兜底"]
    REG["ctx.skills.register() 注册 <name> 与 <name>-2 / -3（共享原 path 与 resourceBase）"]
    CTX["systemPrompt.context：ideo-scrum:commitments + 压缩后双独立重载提示（memory/carrier + sprint-kernel）"]

    DISK --> READ
    READ --> PRE
    READ --> SPLIT
    SPLIT --> DESC
    SPLIT --> TIER
    DESC --> REG
    TIER --> REG
    PRE --> REG
    READ --> CTX
```

- **全冲刺可写文件白名单（仅 4 个路径，与并行 Sprint 30 / 31 绝对零交集）**：
  1. `dsh/chunks.js`（新建，约 95 行纯 ESM 无外部依赖模块，随 `package.json` 既有 `"files": ["dsh/", ...]` 自动入包，无需改 `package.json` 与 `cordis.patch.yml`）；
  2. `dsh/index.js`（小幅接入 `expandModelSkill()`，保持 `rolePrelude()` 吃未切分原文，更新路由与压缩重载提示词）；
  3. `scripts/check_dsh.mjs`（升级既有 5 处断言并新增 500/8192/深路径/17.5KB 膨胀/剪枝器正反例单测）；
  4. `scrum/sprint-32-dsh-shell-limits/SprintBacklog.md`（本冲刺日志；临时测试数据与归档日志一律放仓外）。
- **硬禁区（0 字节改动）**：`plugins/ideo-scrum/**`、`ATTRIBUTION.md`、`AGENTS.md`、`CLAUDE.md`、`scrum/ProductBacklog.md`、`dsh/commitments.js`（严守不吞并 `PBI-118`）、以及 Sprint 30 / 31 正在改动的 `docs/maintaining*.md`（收官合流后如须补 1 句维护说明，由 SM 在主线统筹，本期绝不跨线触碰）。

---

**一、DSH 紧凑清单描述与续片描述精确规格（解决 `500` 字截断）**

1. **三内核紧凑描述表（`DSH_COMPACT_DESCRIPTIONS`，空白归一后严格 `≤ 480` 字，零 `<` / `>` / `&` 实体膨胀）**：
   - **`ideo-kernel`（`476` 字，原 CC `894` 字不动）**：
     `"Use when brainstorming or diverging, framing problems, goals or journey maps, understanding users, making rough disposable prototypes, testing user reactions (even without IDEO), or for IDEO, five modes/five-stage method, named design-thinking methods, IdeoBacklog.md, or what people want or counts as good. Invoke before answering. Covers Empathize, Define, Ideate, Prototype, Test (interviews, POV, HMW); prototypes are never formal Increments. Does not itself summon Scrum."`
   - **`scrum-kernel`（`471` 字，原 CC `943` 字不动）**：
     `"Use only when summoned: a role command, naming ideo-scrum or scrum-kernel, or creating/editing ProductBacklog.md (product log/产品日志), SprintBacklog.md (sprint log/冲刺日志), or IdeoBacklog.md (IDEO log/IDEO 日志). Invoke before answering. General Scrum, Product Backlog, Goal, DoD or role questions without a summons: answer normally without loading. Pair with ideo-kernel and Memory; covers Product, Product Goal, DoD, roles and artifacts, not running a Sprint (sprint-kernel)."`
   - **`sprint-kernel`（`475` 字，原 CC `940` 字不动）**：
     `"Use only when summoned to open, run, resume or close a Sprint: a role command for Sprint work, naming ideo-scrum or sprint-kernel, or creating/editing ProductBacklog.md (product log/产品日志) or SprintBacklog.md (sprint log/冲刺日志) for a Sprint. Invoke before answering. General Sprint, Goal, Planning, Review or Retro questions alone: answer normally without loading. Read Memory Sprint rules and scrum-kernel first; covers Why, What, How, Increment, Test and close (no end date)."`
   - **透传与未来载体防呆**：`memory`（`353` 字 `≤ 500`）与 4 个 `/role`（`modelInvocable: false`，不进 `<available_skills>`）原样使用磁盘 `description`；若未来 `memory` 或新增 `wiki`（`PBI-109`）的 `modelInvocable` 描述空白归一后 `> 500` 且未在 `DSH_COMPACT_DESCRIPTIONS` 登记，`expandModelSkill()` 直接抛错，由 `check_dsh.mjs` 在提交前硬拦截，绝不静默截出 `...`。

2. **续片（`<name>-2`、`<name>-3`）注册元数据与链式防跳片描述（`≤ 146` 字）**：
   - `name`: `${baseName}-${part}`（`part` 从 `2` 递增，匹配 DSH `SKILL_NAME = /^[a-z0-9]+(?:-[a-z0-9]+)*$/`）；
   - `invocation`: `{ userInvocable: false, modelInvocable: true }`（人类 `/` 选择器经 `isUserInvocable` 过滤不可见，仅模型 `skill` 工具可调）；
   - `path` 与 `resourceBase`: 与主片 `<name>` **完全相同**（`resourceBase: { kind: 'directory', path: dirname(entry.path) }`；已核 `@deepseek-ai/dsh-skill/src/index.ts:375,483` 仅按 `name` 唯一索引，允许多注册项共享 `path` 与 `resourceBase`）；
   - `description`（设 `prev = part === 2 ? name : `${name}-${part - 1}``）：
     `` `Use only when continuing ${name} (part ${part}/${total}) right after ${prev}, or reloading ${name} after compaction; never load standalone.` ``（强制 `1 → 2 → 3` 顺序链式加载，防模型从主片直跳 `-3` 漏掉 `-2`）。

---

**二、运行时三层确定性分片算法规格（`dsh/chunks.js`，彻底免疫 `8192` 码点剪枝）**

1. **对抗核验修正的码点预算与长路径动态钳制（为什么从 `7500` 收紧到 `7200` + 动态钳制）**：
   - **CRLF 统一归一**：Windows `autocrlf` 检出下每份 `SKILL.md` 含 `83–110` 个 `\r`（`ToolResultPruner` 的 `Array.from(text).length` 会把每个 `\r` 算作 1 码点）；分片前统一 `raw.replace(/\r\n?/g, '\n').trim()`，既省 ~100 码点又保证跨 Windows / macOS / Linux 切分边界逐字一致。
   - **长路径包装开销实算**：DSH `renderSkillContent()` 固定模板开销为 `289 + cpLen(escapeAttr(skillName)) + cpLen(escapeText(baseDir))` 码点。在含 `&` 转义（`&amp;`）的 260 字极端 Windows 工作树路径下，包装占 `564–613` 码点，加上中间分片首尾续载横幅（`≤ 260` 码点）共占 `789–873` 码点——若裸正文取 `7500` 会达 `8325 > 8192`（且 `memory/SKILL.md` 若只切 2 片，第 2 片裸正文 `7577` 码点在深路径下会达 `8231 > 8192` 被剪！）。
   - **精确预算公式**：设 `MAX_PRUNER_CP = 8191`、`BANNER_RESERVE_CP = 260`、`wrapperCp = 289 + cpLen(escapeAttr(`${name}-99`)) + cpLen(escapeText(resourceBase.path))`，取 **`effectiveBudget = Math.min(7200, MAX_PRUNER_CP - wrapperCp - BANNER_RESERVE_CP)`**。
   - **实测分片结果（含极端 260 字路径渲染总长全部 `≤ 8073 < 8192` 码点）**：
     - `ideo-kernel`（现 `13,147` LF 码点）→ **3 片**；Sprint 30+31 合入涨至 `~17.5 KB`（45 篇方法）→ 仍稳切 **3 片**（无需改一行代码）；
     - `memory`（现 `12,624` LF 码点）→ **3 片**（`[5043, 6131, 1443]` 码点，深路径下亦零溢出）；
     - `scrum-kernel`（现 `12,470` LF 码点）→ **2 片**；
     - `sprint-kernel`（现 `12,618` LF 码点）→ **2 片**。

2. **三层无损切分规则（`splitSkillBody(raw, effectiveBudget)`）**：
   - **Tier 1（代码块外顶层 `## ` 章节贪心打包 + 署名块原子绑定）**：跟踪 CommonMark 代码围栏（`3+` 反引号或波浪线，支持 4 反引号嵌套 3 反引号），仅在围栏外识别 `^ {0,3}## (?!#)`；若 `## ` 正上方紧邻独立 `---` 分隔线（前面为空行／表格／围栏，排除 Setext 二级标题）及 `> Source:` / `> License:` 引用块，将其原子并入该 `## ` 章节（确保 `sprint-kernel` 末尾 SGEP `CC BY-SA 4.0` 署名永远与 `## Sprint Backlog` 同片，绝不悬空留在上一片末尾）。单章 `≤ effectiveBudget` 时整章不拆，相邻章以 `\n\n` 贪心合入当前片。
   - **Tier 2（超大单章内块级与 GFM 表格行切分，专治 45 篇 `## Method Catalog` ~10,000 码点单章）**：仅当单个 `## <Heading>` 章节自身 `> effectiveBudget` 时触发；先剥离行内配对反引号与 `\|` 再识别真实 GFM 管道表格，按顶层块顺序装填，续片顶部自动补 `## <Heading..120cp> (continued)\n\n`；用 `!hasBody` 守卫禁止把孤立标题甩成空片；表格跨片时强制要求 `表头行 + 分隔行 + 首条数据行` 同时放得下才开表（消除 0 行孤立表头），装满整行数据后换片并在下一片开头自动复刻 `## <Heading> (continued)\n\n` + 原表头行 + 分隔行。
   - **Tier 3（流式行边界与代理对安全码点兜底）**：若极端单块（如超 7200 字无空行列表或超大代码块）超预算，按行流式切分，跨片自动补齐代码围栏闭合与重开行（以及自动闭合未闭合的 EOF 围栏，防止分片底部的续载提示被吞进代码块）；若单行无换行仍超预算，按 `Array.from(line)` 码点切片，绝不劈开 UTF-16 代理对（`text.isWellFormed() === true`）。

3. **首尾续载横幅与 `rolePrelude()` 隔离**：
   - 单片技能（`total === 1`）：零横幅，原样输出 LF 正文。
   - 多片技能（`total >= 2`）：
     - 第 `k > 1` 片顶部：`> [Part ${k}/${total} of ${name} — continued from ${prev}]\n\n`；
     - 第 `k < total` 片底部：`\n\n---\n> [Continued in part ${k + 1}/${total}: call \`skill\` with \`{"name":"${name}-${k + 1}"}\` now before acting on \`${name}\`.]`（末片 `k === total` 不带底部续载提示）。
   - **`rolePrelude()` 隔离不变量**：`dsh/index.js` 先从 `readEntry()` 得到未切分的 `rawEntries`，传给 `rolePrelude(rawEntries, ...)` 组装 4 个 `/role` 命令正文（保留 100% 原始无横幅全文预载），随后才对 `rawEntries` 调用 `expandModelSkill()` 注册进 `ctx.skills.register()`。

---

**三、角色路由提示与压缩后双独立重载提示（`dsh/index.js`）**

- **`activeRouting(noun)`**：
  `The IDEO and Scrum kernels and ${noun} are already loaded below, in full and in that order; do not call \`skill\` again for them or their continuation parts (\`*-2\`, \`*-3\`) while their text remains in this conversation. For Scrum Sprint work, load \`sprint-kernel\` and each continuation part it names (such as \`sprint-kernel-2\`), unless its full instructions are already in this conversation; whenever you or a subagent you brief load a split skill via \`skill\`, load its continuation parts in order too. Use \`read\` with an absolute file path based on the kernel that named the resource, not a search of the project.`
  *(注：完整保留既有子串 `"and the Memory are already loaded below"`，兼容 `check_dsh.mjs:274` 反向断言。)*
- **`offRouting`**：同构补充 `memory-*` 禁调、派子代理须显式传达 `ideo-scrum rules-layer: off`，以及加载 `sprint-kernel` 时连载其续片。
- **压缩后 `runtime-context` 双独立子句（回应 PO 拍板的补充项，避免不对称压缩漏载）**：
  - 当规约层开启（`ideo-scrum:${carrier.id}`，`order: 120`）：
    `ideo-scrum ${carrier.label}: if you are working as an ideo-scrum role: (1) when the full text of the \`${carrier.id}\` skill (including any continuation parts) is no longer in this conversation, for example because the conversation was compacted, call the \`skill\` tool with \`{"name":"${carrier.id}"}\` and each continuation part it names before going on; (2) when doing Scrum Sprint work and the full text of \`sprint-kernel\` (including any continuation parts) is not in this conversation (for example because the conversation was compacted), call \`skill\` with \`{"name":"sprint-kernel"}\` and each continuation part it names before going on.`
  - 当 `rules: "off"`（`ideo-scrum:rules` 的 `offContextText`，`order: 120`；`ideo-scrum:memory` 继续保持不挂载）：保留原有 `memory` / `memory-*` 豁免声明，并在末尾追加上述子句 `(2)` 的 `sprint-kernel` 压缩重载提醒。

---

**四、`scripts/check_dsh.mjs` 升级与新增单测矩阵（`T2`）**

1. **既有 5 处断言无损升级（零弱化原有保障）**：
   - `L53` 键集合断言：拆分为「主入口序列严格等于 `[...kernels, 'memory', ...roles]`」+「每个内核后紧跟连续的 `2..N` 续片键，4 个角色 0 续片，`!skills.has('design-kernel') && !skills.has('designer')` 继续成立」；
   - `L57–59` 路径与 `resourceBase`：用 `baseName = role ? name : name.replace(/-\d+$/, '')` 校验所有主片与续片均指向 `plugins/ideo-scrum/skills/${baseName}/SKILL.md` 及对应目录；
   - `L60` 描述断言：4 个角色与 `memory` 主片继续严格 `=== expected.description`；3 个核心内核主片断言 `≤ 480` 字及正负向护栏关键词；全部续片断言 `{ userInvocable: false, modelInvocable: true }` 与 `≤ 160` 字链式描述；
   - `L61 & L73` 正文断言：`if (role)` 继续严格断言 `ideo-kernel → scrum-kernel → memory → role` 100% 未切分原文预载顺序且不含 `sprint-kernel`；`if (!role)` 升级为跨 `[<base>, <base>-2, ...]` 剥离横幅与重复续表头后的 **100% 无损双射还原断言**；
   - `L232–301` 压缩提示与 `PBI-108` `rules: "off"` 断言：断言 `rules: "off"` 时主族等于 `[...kernels, ...roles]` 且 **`!some(k => k === 'memory' || /^memory-\d+$/.test(k))`**（严防泄漏 `memory-2` / `memory-3`），同时核验压缩重载提示同时覆盖 `${carrier.id}` 与 `sprint-kernel`。
2. **新增专项单测**：
   - 复刻 DSH `catalogDescription(desc, 500)` 与 `renderSkillContent()`（代入含 `&` 的 260 字深层 Windows 路径）及 `ToolResultPruner` 码点修剪逻辑：断言所有 `modelInvocable` 注册项 `0` 处 `...` 截断、渲染码点全部 `< 8192`、`text.isWellFormed() === true`、纯 LF 无 `\r`、且 `ToolResultPruner` 对切分后分片全部返回 `null`（对未切分原技能正例必返回含 `[... tool result middle pruned ...]` 的裁剪结果）；
   - 构造 `≥ 17.5 KB`（模拟 Sprint 30+31 合入后 45 篇方法表）的 `ideo-kernel` 夹具、强制切在 `## Sprint Backlog` 前的 SGEP 署名夹具、含管道符代码围栏与 0 行表头边界夹具、双字节 emoji 代理对超长行夹具，逐一验证自动分片与无损还原。

---

**五、本窗口内置浏览器（`mcp__Claude_Browser__*`）+ 隔离临时 DSH WebUI 实测规程（`T4`）**

1. **前置只读保护快照**：记录 `%USERPROFILE%\.dsh\profiles\desktop` 与 `web` 下配置文件的 SHA-256 只读哈希基线；**严守 `dsh-doc` `cc-runtime.md:69` 安全红线**：绝不读取、打印、搜索或拷贝任何 `.env`／密钥／凭据文件，绝不改动 `desktop` / `web` profile，绝不运行 `dsh plugin add`。
2. **构建无 BOM 临时 profile 与仓外私有样例项目（按 `nit-1` 改用当前用户私有 `%LOCALAPPDATA%\Temp\s32-dsh-t4\`）**：
   - 在 `%LOCALAPPDATA%\Temp\s32-dsh-t4\sample-proj` 初始化最小临时 Git 仓库（含 `AGENTS.md`、`scrum/ProductBacklog.md` 承诺表与 `scrum/sprint-01-demo/SprintBacklog.md`，勿用全用户可读的 `C:\Users\Public\`）；
   - 新建独立临时 profile `s32-t4`（测完即删）：用 Node `fs.writeFileSync(..., 'utf8')` 写入**无 BOM UTF-8** 的 `package.json`（`dsh.profile.bundles` 仅列 `@deepseek-ai/dsh-base`、`@deepseek-ai/dsh-web-app`、`@seapawn/ideo-scrum`，依赖写 `link:S:/IDEO-Scrum/.claude/worktrees/sprint-32-dsh-shell-limits`）与空 `cordis.patch.yml`，并用 `cmd /c mklink /J` 将 `node_modules\@seapawn\ideo-scrum` 链向本 worktree。
3. **后台拉起本机 DSH `0.2.3-alpha.4` Web 服务（零 token 外泄）**：
   - 使用 `ELECTRON_RUN_AS_NODE=1` 执行 `"$LOCALAPPDATA/Programs/DeepSeek Harness/DeepSeek Harness.exe" "$LOCALAPPDATA/Programs/DeepSeek Harness/resources/app.asar/dsh/node_modules/@deepseek-ai/dsh/lib/bin.js" --profile s32-t4 --no-open --host 127.0.0.1 --port 18765`（`--profile` 置前，避开 `launch.json` 看板端口 `8765`）；
   - stdout/stderr 重定向至私有目录 `%LOCALAPPDATA%\Temp\s32-dsh-t4\web.log`（绝不向终端、日志、截图、摘要或汇报打印含 `?token=` 的内容）。
4. **在本窗口内置浏览器打开 WebUI 并做交互实测（回应 PO 指定要求）**：
   - 调用 `mcp__Claude_Browser__preview_start`（仅传 `url` 打开 `127.0.0.1:18765` 鉴权入口，不传 `name`；DSH `host-authentication-token` 完成本机 cookie 交换后地址栏不留 token），若窗格隐藏则调 `mcp__ccd_view__show_pane`（`pane: "preview"`）展示给 PO；
   - 在临时 WebUI 中新建绑定 `sample-proj` 的 **Standard** 会话：① 输入 `/` 用 `read_page` + `computer({ action: "screenshot" })` 验证 4 个角色完整描述可见且 `*-2`/`*-3` 不混入人类菜单；② 发送 `/scrum-master` 只读指令，驱动模型调用 `skill` 连载 `sprint-kernel` + `sprint-kernel-2` 与 `ideo-kernel` + `ideo-kernel-2` + `ideo-kernel-3`；③ 待 `idle` 后发送无参 `/compact` 验证历史压缩，再发追问验证 `ideo-scrum:memory` 触发 `memory` 多分片重载。*(降级预案：若本机 DSH 环境未配可用在线模型路由，则在 WebUI 完成 `/` 菜单与前端挂载取证，并通过 `@deepseek-ai/dsh-llm-replay` 无密钥会话回放跑通 `skill-catalog`、`skill` 加载与压缩管线，或请 PO 在内置浏览器窗格点选既有模型，全程不读凭据。)*
5. **防假阳性真剪枝器核验 + `session.v4.jsonl.zstd` 原生日志取证**：
   - **关键防坑**：已从源码核实手动 `/compact`（`compactNow`）不调 `toolResultPruner.pruneSession()`（后者仅在 `compactPressure` / `context-overflow` 触发）；因此除 WebUI `/compact` 外，必须用 `ELECTRON_RUN_AS_NODE=1` 直接加载本机 `app.asar` 内的 `@deepseek-ai/dsh-compaction-tool-result-pruner` 实例，对持久化会话中所有 `skill` `tool/result` 实跑 `pruneContent()` / `pruneSession()`，并配未切分原技能作正向对照（证实在未切分时必出 `[... tool result middle pruned ...]`，切分后 100% 返回 `null`）；
   - 用 Node 内置 `zlib.zstdDecompressSync` 解码持久化 `session.v4.jsonl.zstd`，硬核对 5 项原生事件（`skill-catalog` 0 `...`、`skill-invocation` 三内核顺序预载、`runtime-context` 压缩前后重放、全部 `skill` `tool/result` `< 8192` 码点、`0` 处 `compaction/prune` 与 `PRUNE_MARKER`）；仅把脱敏摘要与无 token 截图存入仓外 `S:\IDEO-Scrum-Archives\sprint-32-dsh-shell-limits\t4\`。
6. **Windows 安全拆解清理**：关闭内置浏览器测试标签页 → `taskkill /PID <PID> /T /F` 停服 → **先 `cmd /c rmdir` 解除 `node_modules\@seapawn\ideo-scrum` Junction 并确认本 worktree `dsh/index.js` 完好** → 删除临时 profile `s32-t4` 与 `%LOCALAPPDATA%\Temp\s32-dsh-t4\` → 复核正式 `desktop` / `web` profile 哈希与第 1 步完全一致。

---

**Key choices**

1. **裸正文预算从 `7500` 收紧为 `7200` + 动态长路径钳制（`memory` 与 `ideo-kernel` 均切 3 片）**：三视角对抗核验实测发现，260 字含 `&` 的 Windows 路径包装 + 中间片首尾横幅最高占 `873` 码点，`7500` 预算会溢出到 `8325 > 8192`，且 `memory/SKILL.md` 切 2 片时第 2 片达 `7577` 码点同样会在深路径下越线；收紧至 `Math.min(7200, 8191 - wrapperCp - 260)` 后，全部分片在极端路径下 `≤ 8073 < 8192` 码点，彻底堵死边界溢出。
2. **抽离无依赖纯函数模块 `dsh/chunks.js`，保持 `dsh/index.js` 极简薄壳**：把紧凑描述表与三层分片纯函数独立放在 `dsh/chunks.js`，既让 `dsh/index.js` 保持 ~150 行清晰可读，又让 `scripts/check_dsh.mjs` 可直接导入 `splitSkillBody` 喂入 `17.5 KB` 膨胀夹具与极端边界夹具做毫秒级单测，且远期 `PBI-100` 到来时整个 `dsh/` 可一键替换。
3. **`rolePrelude()` 严格消费未切分原文，仅 `modelInvocable` 的 `skill` 注册走分片**：确保敲 `/scrum-master` 等角色命令开局时依旧 1 次 `user/message` 完整注入三内核全文（零横幅噪声、零额外工具调用），仅在按需调 `skill` 或压缩后重载时启用 `< 8192` 分片防剪枝。
4. **压缩后 `runtime-context` 拆为两条互不耦合的独立判断（`${carrier.id}` + `sprint-kernel`）**：因 `dsh-compaction-basic` 保留最近若干轮历史，可能出现「`memory` 刚重载还在、但更早加载的 `sprint-kernel` 已被压入摘要」（或反之）；两条独立子句并把 `sprint-kernel` 子句同步进 `offContextText`，覆盖所有压缩切点与 `rules: "off"` 模式。
5. **本期绝不触碰 `docs/maintaining*.md`**：核查共享笔记确认并行中的 Sprint 30 与 Sprint 31 均修改 `docs/maintaining*.md`；严守本冲刺白名单仅改 `dsh/` 与 `scripts/check_dsh.mjs`，确保三线合入 `main` 时 **100% 零合并冲突**。

**Risks and open points**

1. **手动 `/compact` 不触发 `ToolResultPruner` 造成的假阳性风险（已闭环）**：`T4` 不单看手动 `/compact` 界面回执，强制增加通过 `ELECTRON_RUN_AS_NODE=1` 调用本机真实 `@deepseek-ai/dsh-compaction-tool-result-pruner` 跑持久化 `tool/result` + 未切分正例对照的硬关卡。
2. **`T4` 测试期间任意大文件无界 `read` 干扰剪枝计数**：`ToolResultPruner` 对大于 `8192` 码点的普通 `read` 工具结果同样会剪枝；`T4` 脚本按工具名与调用 ID 精确核查 `skill` 工具结果 `0` 剪枝，并在执行无界大文件 `read` 前完成 `skill` 加载与剪枝校验。
3. **Windows Junction 误递归删除风险（已设硬顺序）**：清理临时 profile 前强制先跑 `cmd /c rmdir` 解掉 `@seapawn/ideo-scrum` Junction 并校验本 worktree `dsh/index.js` 存在，绝不直接对未解绑 Junction 的父目录跑递归删除。
4. **并行冲刺合流与收官跟进事项（留交 SM 收官统筹）**：① Sprint 30 + 31 合入 `main` 后 `ideo-kernel/SKILL.md` 将增至 `~16.7 KB`（`112-b` 已用 `17.5 KB` 夹具预验三分片无感吸收，后收官的一方合流后再跑一遍 `node --test scripts/check_dsh.mjs` 即可）；② 三线全部合入 `main` 后，可由主控 SM 按需决定是否在 `docs/maintaining*.md` 第 15 行顺补半句分片注册说明；③ 收官执行 `git worktree remove` 前须按记忆核查 `desktop` profile 未指向本 worktree；④ 按 PO `18:54+08:00` 指示，本期收官后暂不执行 `git push` 推送远端。

- **SM 独立审阅（`2026-12-09 19:25+08:00`，基于 `worktree-sprint-32-dsh-shell-limits` @ `8d22185`）**：**PASS（0 阻塞，4 条 nit，施工随手带修）**——已亲算 3 条紧凑描述精确长度 `476 / 471 / 475` 字（均 `≤ 480`，零 `<`/`>`/`&`），确认 4 文件白名单严守「CC 插件 `plugins/ideo-scrum/**` 一字不动 + 过渡期轻量原型 + 不动 `dsh/commitments.js`」。4 条 nit：`nit-1`（`L327, L331`）`T4` 临时目录含 `?token=` 的 `web.log` 改放当前用户私有 `%LOCALAPPDATA%\Temp\s32-dsh-t4\`（勿放 `C:\Users\Public\`），绝不在日志／摘要／汇报中回显 token；`nit-2`（`L348, L355`）事实更正——Sprint 30（已合 `main` `7fdf02d`）与 Sprint 31 均未改动 `docs/maintaining*.md`，但本期仍维持不碰 `docs/` 的 4 文件白名单不变；`nit-3`（`L210, L275`）开工可先 `git merge --ff-only main` 追平 `7fdf02d`（0 冲突，直接吃 Sprint 30 新版 `ideo-kernel`），`dsh/chunks.js` 补 `effectiveBudget >= 1000` 守卫防极端路径死循环，若改动 `offContextText` 与 `PBI-118` ② 相邻则在 `§4` 注明且不宣称关闭 `PBI-118`；`nit-4`（`L212–213`）写入 `## 5. Test` 时显式标明「开发者施工自检与 `T4` 实测证据（不代表正式 Sprint Test 已通过）」，本分支本地 commit 后停在正式 `Sprint Test` 前交 SM 独立审阅。

Go-ahead: `2026-12-09 19:33+08:00` — **PO 批准 `## 3. How`（附 SM 4 条 nit）并放行施工 `112-a`～`112-d`（含内置浏览器临时 DSH WebUI 实测）至本分支本地提交、停在正式 `Sprint Test` 前**（决策者：PO SeaPawn；原话：「`全部同意你的推荐`」；当时 `§1.1` Sprint Goal 原文快照：`DSH 读得全、又不拖累主线：在远期重做 DSH 原生插件之前，把现行插件在 DSH 里描述被截短、正文被剪掉导致规矩读不全的问题彻底摸清并修稳，同时把以后控制篇幅的规矩和「DSH 薄壳留主仓还是拆独立分支」定出明确结论；两头都不丢方法论完整性和 Claude Code 的日常触发体验，照着就能安心在 DSH 里跑冲刺。`；**授权边界**：仅修改 4 文件白名单〔`dsh/chunks.js`、`dsh/index.js`、`scripts/check_dsh.mjs`、`scrum/sprint-32-dsh-shell-limits/SprintBacklog.md`〕，`plugins/ideo-scrum/**`、`dsh/commitments.js`、`scrum/ProductBacklog.md`、`AGENTS.md`、`CLAUDE.md`、版本号 `0.8.0` 及用户真实 `desktop`/`web` profile 严格 0 改动；允许本分支本地 commit；**不含**合入 `main`、`tag`、`release`、`push`）。

## 4. Increment notes

- `2026-12-09 18:21+08:00` — SM 原生创建工作树 `S:\IDEO-Scrum\.claude\worktrees\sprint-32-dsh-shell-limits`（分支 `worktree-sprint-32-dsh-shell-limits`），从 `origin/main` `0fd1c43` 执行 `git merge --ff-only main` 追平本地 `main` **`8d22185`**（依记忆 `enter-worktree-check-local-main`）。沿用 Sprint 30 定案的新 `2 + 2` 模板结构，写入已锁定的 `## 1. Why`、两条 PO 硬约束与模式 2 并行边界（本期与 Sprint 30 / 31 **零文件冲突**）。
- `2026-12-09 18:21+08:00` — **协作模式记录**：本冲刺为首次按 **模式 2（SM+PO 定 `Why` 与边界 → Dev+PO 直接推进 `What + How + 施工` → SM 独立审阅与收官）** 试跑，实操体感将直接喂给后续 `PBI-116`。
- `2026-12-09 18:40+08:00` — `sprint-32-dev`（`local_f6cf02df-851e-46e6-a625-fcbdc2762bbc`）完成本机 DSH `0.2.3-alpha.4` 一手实核并在 `cwd` 切入本 worktree 后直接将 `## 2. What` 写入 `SprintBacklog.md`（首轮因初始 `cwd` 落在主检出被跨 worktree 保护钩子拦截曾暂存共享笔记，现已直接落盘，主检出与 `plugins/ideo-scrum/**` 均保持 0 修改）。实核清三条核心事实：① `500` 字截断位于 `@deepseek-ai/dsh-tool-skill`（仅截 `modelInvocable` 的 `<available_skills>` 清单为 `497 + '...'`，3 个内核被截、4 个 `/role` 不进该清单不受截断）；② `8192` 字剪枝并非加载期截断，而是 `@deepseek-ai/dsh-compaction-tool-result-pruner` 在压缩／`/compact` 时将 `> 8192` Unicode 码点的 `tool/result` 改写为 `4096 头 + marker + 1024 尾`（4 个技能压缩即丢 60%–70% 中段；`/<role>` `rolePrelude` 首轮走 `user/message` 不被剪，但压缩后按提示调 `skill` 重载 `memory` / `sprint-kernel` 会二次踩入剪枝）；③ Web/Desktop 将 `tool-skill` 与 `tool-result-pruner` 嵌在 `preset-*` 内，Cordis patch 覆写会整块替换内置 preset 极脆弱。据此完成 `§2.1 Map`（估点 `M`）与 `§2.2 Refinement`（A–D 四方案对比、R1/R2 仓库形态评估、`AC-112-1..5`、`T1–T5` 与 `D1–D5`），停在 `What` 阶段门禁等待 PO 拍板（`## 3. How` 按 `stage-gates` 尚未起草）。
- `2026-12-09 18:46+08:00` — **模式 2 实操反馈（供 `PBI-116` 与收官 Retro）**：PO 原话指示「那看来以后让你来建工作书吧，我去了。还是不要让 master 去建工作书了，以后。」〔注：`工作书` 为语音转写 `工作树`〕——根因是 Master 先 `EnterWorktree` 再以 `use_worktree: false` 拉起子会话时，子会话初始 `cwd` 仍落主检出并触发首轮跨 worktree 编辑拦截；后续改为 Master 留主检出、由 `start_session(use_worktree: true)` 原生带树拉起 Developer 或由 Developer 进场自行 `EnterWorktree`（后追平本地 `main`），即可首轮直写零中转。
- `2026-12-09 19:22+08:00` — PO 于 `18:52 / 18:54+08:00` 拍板采纳 `D1–D4` 全部推荐方案（`A + G1 + R1 + V1`，含补充冲刺压缩重载提示与指定 `T4` 用本窗口内置浏览器打开临时 DSH WebUI 实测，重申 `plugins/ideo-scrum/**` 一字不动、远端推送暂不急）并授权起草 `## 3. How`。`sprint-32-dev` 运行三视角只读对抗核验工作流后完成 `## 3. How` 落盘（修正裸正文预算为 `7200` + 动态长路径钳制防 `memory` 及 260 字深路径溢出、补齐 SGEP 署名块绑定与手动 `/compact` 不调 `ToolResultPruner` 的真剪枝器正反例核验、顺修 `§2.1` `PBI-112` 单元格反引号以兼容 `board_check`，并避开 Sprint 30/31 在改的 `docs/maintaining*.md` 保三线绝对零冲突）。当前停在 `How` 审阅与 `go-ahead` 门禁前，仓内源码与 `plugins/ideo-scrum/**` 保持 0 修改。
- `2026-12-09 20:06+08:00` — **按 PO `Go-ahead`（`19:33+08:00`）与 SM 4 条 nit 完成 `112-a`～`112-d` 全部施工与 `T1–T4` 开发者自检**：
  1. **基线追平与 4 条 SM nit 逐项落实**：
     - 开工首步执行 `git merge --ff-only main` 从 `8d22185` 无冲突追平 **`7fdf02d`**（直接吃入 Sprint 30 合入的 41 方法版 `ideo-kernel/SKILL.md` 15,133 字节）；
     - `nit-1`（私有临时目录与零 token 回显）：`T4` 全程使用当前用户私有 `%LOCALAPPDATA%\Temp\s32-dsh-t4\` 存放临时 `web.log`、隔离 `sessions` 与 `storages`（未触碰 `C:\Users\Public\`），通过本机 `127.0.0.1` 302 鉴权跳转服务换取 Cookie 打开 WebUI，终端 stdout、浏览器调用入参、仓外归档与本日志均 **0 处回显 `?token=`、凭据或提供方地址**；
     - `nit-2`（`docs/maintaining*.md` 事实更正）：更正 `§3 Key choices #5 / Risks #4` 中关于并行冲刺改动文件的表述——经复核，Sprint 30（已合入 `main` `7fdf02d`）与 Sprint 31 均未修改 `docs/maintaining*.md`；本期仍严守 4 文件可写白名单不碰 `docs/**`；
     - `nit-3`（极端路径预算下限守卫与 `PBI-118` 边界）：`dsh/chunks.js` 在 `effectiveChunkBudget()` 与 `splitSkillBody()` 均增设 `MIN_CHUNK_BUDGET_CP = 1000`（`budget < 1000` 抛 `RangeError`）防超长路径退化循环；`dsh/index.js` 在 `offContextText` 尾部补充冲刺工作压缩后重载 `sprint-kernel` 及续片的子句——该行与 `PBI-118` ②（`rules: "off"` 全链路一致性）相邻，但本期仅覆盖 `PBI-112` 压缩后分片重载语义，**不宣称关闭 `PBI-118`**，且 `dsh/commitments.js` 保持 **0 字节改动**；
     - `nit-4`（`## 5. Test` 阶段定性与停手红线）：在 `## 5. Test` 显式标注 `5.1 开发者施工自检与 T4 实测证据（不代表正式 Sprint Test 已启动或已通过）` 并留出 `5.2` 供主控 SM 独立审阅（`T5`）；在本分支分两笔干净提交（功能代码测试提交 + 冲刺日志证据提交）后即停手，不合入 `main`、不打 `tag`、不 `push`。
  2. **`112-a` / `112-b` 实现与契约单测（基于 `7fdf02d`，`plugins/ideo-scrum/**` 0 字节改动）**：
     - 新建 `dsh/chunks.js`（266 行零外部依赖纯 ESM）并接入 `dsh/index.js`（142 行）：3 条超 500 字内核描述映射为 `≤ 480` 字紧凑描述（`ideo-kernel` `476`、`scrum-kernel` `471`、`sprint-kernel` `475`；`memory` `353` 原样直通），三层码点分片器（`## ` 章节与 `---`+`> Source:/License:` 署名同行绑定 → 段内块与 Markdown 表格重复 `## <Heading> (continued)` + 双行表头无孤表头 → 围栏安全行／`Array.from` 代理对安全码点兜底）在 `7fdf02d` 下将 4 个模型可调技能切为 10 片（`ideo-kernel` 3 片：`5766 / 7655 / 2367` cp；`memory` 3 片：`5577 / 6893 / 1881` cp；`scrum-kernel` 2 片：`6353 / 7087` cp；`sprint-kernel` 2 片：`6916 / 7362` cp；续片 `userInvocable: false, modelInvocable: true`），`rolePrelude()` 继续消费未切分原文按 `ideo-kernel → scrum-kernel → memory → role` 全文预载；
     - 升级并扩展 `scripts/check_dsh.mjs` 至 12 组契约单测（`12/12` 全绿），覆盖 500 字 `catalogDescription` 零 `...` 截尾、260 字含 `&` Windows 深路径 `< 8192` cp 校验、100% 无损双射拼回、全 10 片全部具体相对链接（`≥ 60` 处）`≤ 2` 跳实存校验、`≥ 18.8 KB` 65 方法膨胀夹具自动三分片续表表头、SGEP `CC BY-SA 4.0` 署名绑定、四反引号嵌套围栏、Emoji 代理对 `isWellFormed()`、`ToolResultPruner` 正反例、长技能名深路径钳制与 Tier-3 边界及 `RangeError` 守卫。
  3. **`G1`（跨端篇幅分工规矩）与 `R1`（薄壳留主仓 `main`）定案结论落盘（对应 `AC-112-4`）**：
     - **`G1`（过渡期跨端篇幅分工规矩）**：Claude Code 侧 `plugins/ideo-scrum/**` 继续仅受自身 `description ≤ 1024` 与方法论自然可读性／自足性约束，**不设迁就 DSH 的 `500 / 8192` 字数上限**；DSH 的 `500` 字 `<available_skills>` 截断与 `8192` 码点 `ToolResultPruner` 剪枝完全由 `dsh/chunks.js` + `scripts/check_dsh.mjs` 吸收（若未来新增超 `500` 字 `modelInvocable` 技能，`expandModelSkill()` 直接抛 `RangeError` 并在 `check_dsh.mjs` 阻断提醒补紧凑描述，正文增长则自动自适应增片）；
     - **`R1`（仓库形态定案）**：现行 DSH 薄壳（`dsh/*.js` `< 600` 行零外部依赖 ESM + `dsh/locale/` + 根 `package.json` + `cordis.patch.yml`）在远期 `PBI-100` 深度原生插件重构前**继续留在主仓 `main`**，不拆独立分支，从而保持 100% 单源共正文零漂移与本机 profile 挂载不断链；待 `PBI-100` 引入原生 UI／专属模式时再统一决策包结构。
  4. **`112-c`（`T4` 内置浏览器 DSH `0.2.3-alpha.4` WebUI + 持久化日志 + 真实剪枝器双验与清理）**：
     - 建无 BOM UTF-8 临时 profile `~/.dsh/profiles/s32-t4`（Junction 指向本 worktree，保留官方默认 `preset-standard` 以激活真实 500 字截断与 8192 码点剪枝器，并将 `session-persistence-jsonl` 与 `storage-json` 重定向至 `%LOCALAPPDATA%\Temp\s32-dsh-t4\`），通过本窗口内置浏览器打开 `http://127.0.0.1:10192/` 实测 `/` 菜单、首轮 `/scrum-master` 连载 `sprint-kernel`（1–2）与 `ideo-kernel`（1–3）、无参 `/compact` 及次轮未点名技能下由 `runtime-context` 自动驱动 `memory`（1–3）与 `sprint-kernel`（1–2）重载；
     - 用 `node:zlib` `zstdDecompressSync` 解码持久化 `session.v4.jsonl.zstd`（93 条事件）并通过 `ELECTRON_RUN_AS_NODE=1` 调用本机真实 `@deepseek-ai/dsh-compaction-tool-result-pruner` 逐条实测全部 10 条持久化 `skill` `tool/result`（`10/10` 返回 `null`、最高 `7655 < 8192` cp、最小余量 `537` cp、`0` 处 `PRUNE_MARKER`；未切分 `ideo-kernel` 正例 `14664 → 5159` cp 必触发 `PRUNE_MARKER`）；
     - 脱敏截图与量化证据归档于仓外 `S:\IDEO-Scrum-Archives\sprint-32-dsh-shell-limits\t4\`；随后关停浏览器标签页与进程树，**先用 `cmd /c rmdir` 安全解绑 Junction 并核验本 worktree `dsh/index.js` 与 `dsh/chunks.js` 完好**，再彻底删除 `s32-t4` 与 `%LOCALAPPDATA%\Temp\s32-dsh-t4\`，最后复核用户正式 `desktop` 与 `web` profile 共 6 个配置文件 SHA-256 与测前基线 **100% 逐字节一致**。
  5. **提交前对抗审查（`wf_d2d2de33-f8b`）收敛与 `T4` 证据沿用依据（依记忆 `review-commit-vs-evidence-commit`）**：提交前运行三视角只读对抗审查 + 独立复核工作流，安全脱敏与 4 文件白名单全过，顺手加固 `dsh/chunks.js` 4 处仅在 `≥ 33` 字长技能名深路径钳制／Tier-3 超长行尾随行与纯元数据前置块／EOF 裸围栏下触发的边界（第 42、87–95、135、177–200 行）并在 `scripts/check_dsh.mjs` 补齐对应回归单测与全分片链接遍历；复测确认 4 个现行技能全部 10 个注册分片的文本与渲染码点数（`5766 / 7655 / 2367`、`6353 / 7087`、`6916 / 7362`、`5577 / 6893 / 1881` cp）与 `T4` 运行时 **100% 逐字一致**，故 `T4` 实测证据完整有效沿用。
- `2026-12-09 19:44+08:00` — **PO 全权授权记录（逐字原文）**：PO SeaPawn 明确授权主控 SM 自动完成包括 Sprint 32 在内的 Review 与 Retro 收官全流程——原话：「`你来做就行，现在给你们授权，每个都做到review retro自动完成，每个都做完即可，中间不需要我来参与了，包括32，好吧？全都全部自动施工完毕即可`」。**仍须回 PO 的 5 条红线（本次均严格未触碰）**：① 修改 `Product` / `Product Goal` 或弱化 `DoD`；② 变更版本号（继续保持 `0.8.0`）与 `git push`／远端发布；③ 取消冲刺；④ 推翻 PO 已明说的规矩（含 `plugins/ideo-scrum/**` CC 正文与 `description` 0 字节改动、过渡期轻量原型定位、不改 `AGENTS.md` / `CLAUDE.md`、不改用户真实 DSH `desktop`/`web` profile）；⑤ PO 点名要看的品味裁决。依记忆 `full-delegation-keep-the-checks`，全权下仍保留独立轻测、全新 `veteran-user` 盲审、每项裁决书面理由与收官复核，不做橡皮图章。
- `2026-12-09 20:52+08:00` — **盲审定向微修提交（`b24d655`）**：针对独立 `veteran-user` 盲审（`有条件满意`，0 阻塞）与 SM diff 复核发现，`sprint-32-dev` 在本分支仅修改 `dsh/index.js:60` 与 `scripts/check_dsh.mjs` 完成单笔提交 **`b24d655`**（闭合 `SM-L1`、`L1`、`L2-b`、`S2-b`），`dsh/chunks.js`、`plugins/ideo-scrum/**`、`dsh/commitments.js` 均 0 改动；两文件均经核纯 LF（`CR=0`）且零宽／BOM 不可见字符命中为 `0`。`M1` 事实说明：经复核截图 `03-turn2-post-compact-reload.jpg` 与 `sprint-32-dev` 确认，`T4` 会话在内置浏览器交互时实际绑定目录为主检出 `S:\IDEO-Scrum`（未切 `sample-proj`，界面权限档为「完全权限」），而非 `§3 五.2/4` 计划的隔离目录；该会话 93 条事件共 10 次工具调用且全部为只读 `skill`（写／改／终端类工具调用严格为 **0**），截图 `03`（`20:00`）底部的「`已编辑 19 个文件 (+593 -34)`」卡片系同期并行 Sprint 31 合入 `main` 并收官（`19:54:36` `ddc4da4` `18 files, +593 -33` → `20:01:35` `1d2ffe1` `19 files, +594 -34`）被 DSH 工作区 tracker 捕获，主仓未被 `T4` 污染。

## 5. Test

**5.1 开发者施工自检与 `T4` 实测证据（不代表正式 `Sprint Test` 已启动或已通过）**

> *说明（依 `nit-4` 与 Memory `reviewer-required`、`stage-gates`）：以下为 `sprint-32-dev` 在 `worktree-sprint-32-dsh-shell-limits`（基线 `main` `7fdf02d`，代码与单测提交 **`0d169ff`**）完成的开发者施工自检与 `T1–T4` 实证记录；正式 `Sprint Test` 判定与 `Q1–Q4` 终局定稿由主控 Scrum Master 在 `5.2` 独立审阅完成。*

1. **`T1–T4` 验证执行汇总与硬通过线核对**

| 编号 | 执行命令／方法 | 实测数据与证据 | 对照预设通过线 |
| --- | --- | --- | --- |
| **`T1`** | `git diff main...HEAD -- plugins/ideo-scrum/ dsh/commitments.js package.json cordis.patch.yml docs/ README.md README.zh-CN.md ATTRIBUTION.md AGENTS.md CLAUDE.md scrum/ProductBacklog.md` + `claude plugin validate --strict plugins/ideo-scrum` + 全变更文件 LF 与敏感词扫描 | ① 相对分叉基线 `7fdf02d`（三点 `main...HEAD`）禁区文件 diff **0 字节**，变更严格限于 4 文件白名单（`dsh/chunks.js`、`dsh/index.js`、`scripts/check_dsh.mjs`、`scrum/sprint-32-dsh-shell-limits/SprintBacklog.md`）；② `claude plugin validate --strict plugins/ideo-scrum` 输出 `✔ Validation passed`（0 错 0 警告）；③ 4 个变更文件全部 `hasCR=false`（纯 LF），全仓与仓外归档 0 处 `?token=` 实值／API key／提供方私有地址 | **达标** |
| **`T2`** | `node --test scripts/check_dsh.mjs` | **12/12 测试全绿（0 失败）**：① 10 个 `modelInvocable` 技能经 `catalogDescription(..., 500)` 处理后 **0 处 `'...'` 截尾**（主片 `476 / 471 / 475 / 353` 字，续片 `123–144` 字）；② 260 字含 `&` Windows 深路径下 `renderDshSkillContent()` 最高 `< 8192` Unicode 码点；③ 4 个技能分片 `reassembleChunks()` 100% 无损还原原章节与全部表行，全 10 片全部具体相对路径（`≥ 60` 处）`≤ 2` 跳零死链；④ `≥ 18.8 KB`（65 方法）膨胀夹具自动切 3 片并重复 `## Method Catalog (continued)` 与表头；⑤ SGEP `CC BY-SA 4.0` 署名同行绑定、嵌套四反引号围栏、Emoji 代理对 `isWellFormed()`、`rolePrelude` 未切分顺序、`IDEO_SCRUM_RULES=off` 零 `memory*` 泄漏、长技能名深路径钳制与 Tier-3 边界及 `RangeError` 守卫全绿 | **达标** |
| **`T3`** | `npm pack --dry-run --json --ignore-scripts` | 包名 `@seapawn/ideo-scrum@0.8.0`（基线 `7fdf02d`），共 **95 个文件**（`unpackedSize: 555,695 B`），完整包含 `dsh/chunks.js`（12,750 B）、`dsh/index.js`（8,779 B）、`dsh/commitments.js`、`dsh/locale/*.json`、`cordis.patch.yml`、`ATTRIBUTION.md` 及 `plugins/ideo-scrum/` 资源，**0 临时文件或测试脏文件混入** | **达标** |
| **`T4`** | 临时无 BOM profile `s32-t4` + 本窗口内置浏览器（`mcp__Claude_Browser__*`）打开本机 DSH `0.2.3-alpha.4` WebUI + `session.v4.jsonl.zstd` 解码 + `ELECTRON_RUN_AS_NODE=1` 调用本机真实 `@deepseek-ai/dsh-compaction-tool-result-pruner` 双验 | 仓外脱敏归档：`S:\IDEO-Scrum-Archives\sprint-32-dsh-shell-limits\t4\`（`01-slash-menu.jpg`、`02-turn1-multipart-and-compact.jpg`、`03-turn2-post-compact-reload.jpg`、`t4-evidence.json`）。① **WebUI `/` 菜单与清单**：DOM 实测 4 个 `仅用户` 角色完整描述（`636 / 735 / 605 / 983` 字）与 4 个主技能全部可见，**0 个 `*-2` / `*-3` 续片混入 `/` 菜单**；10 个 `modelInvocable` 技能清单 **0 处 `'...'` 截尾**、**0 个角色泄漏进 `<available_skills>`**；② **首轮 `/scrum-master` 与多分片连载**：`skill-invocation` 完整注入 `50,499` 码点未切分预载正文（`ideo-kernel → scrum-kernel → memory → Role instructions`，含第 41 方法 `Feedback Capture Matrix`）；会话自动按脚标连载 `sprint-kernel`（`6916` cp）→ `sprint-kernel-2`（`7362` cp）与 `ideo-kernel`（`5766` cp）→ `ideo-kernel-2`（`7655` cp）→ `ideo-kernel-3`（`2367` cp），准确答出末节 `### Commitment: Sprint Goal` 与 `Use Protocol` 第 `6` 步；③ **无参 `/compact` 与压缩后自动重载**：执行 `/compact`（`seq=49` `compaction/summary` 压缩 16 条历史约 23,755 tokens）后，次轮在提示词未点名任何技能的情况下，由重放的 `runtime-context`（`seq=60`）自动驱动按序重载 `memory`（`5577` cp）→ `memory-2`（`6893` cp）→ `memory-3`（`1881` cp）及 `sprint-kernel`（`6916` cp）→ `sprint-kernel-2`（`7362` cp），准确答出 `memory-3` 末条规矩 `departures` 与 `sprint-kernel-2` SGEP 版权年份 `2025`；④ **本机真实 `ToolResultPruner` 逐条核验**：全部 **10/10** 条持久化 `skill` `tool/result` 经真实 `ToolResultPruner.prototype.pruneContent`（`thresholdChars: 8192, headChars: 4096, tailChars: 1024`）实跑均返回 **`null`**（最高 `7655 < 8192` cp，最小安全余量 `537` cp，`0` 处 `[... tool result middle pruned ...]`）；未切分 `ideo-kernel` 正例对照（`14,664` cp）被真实剪枝器剪至 `5,159` cp 并命中 `PRUNE_MARKER`；⑤ **安全拆解与零污染核验**：先 `cmd /c rmdir` 解绑 Junction（确认本 worktree `dsh/` 完好）再清空 `s32-t4` 与 `%LOCALAPPDATA%\Temp\s32-dsh-t4\`，正式 `desktop` / `web` profile 全部 6 个文件测前测后 SHA-256 **100% 逐字节一致** | **达标** |

2. **验收条件（`AC-112-1` ～ `AC-112-5`）开发者自检对照**

| 验收条件 | 自检结果 | 对应证据 |
| --- | --- | --- |
| **`AC-112-1`（CC 零改动护栏）** | **满足** | `git diff main...HEAD -- plugins/ideo-scrum/` 为 0 字节；`claude plugin validate --strict plugins/ideo-scrum` 0 错通过（`T1`） |
| **`AC-112-2`（DSH 500 字描述零截断与语义保真）** | **满足** | `ideo-kernel` `476`、`scrum-kernel` `471`、`sprint-kernel` `475`、`memory` `353` 字及 6 个续片 `123–144` 字均 `≤ 500` 字且零 `...` 截尾；保留「召唤才加载／不自动召唤 Scrum」负向护栏；4 角色保持 `userInvocable: true, modelInvocable: false` 完整描述（`T2`、`T4` `01-slash-menu.jpg` 与 `t4-evidence.json`） |
| **`AC-112-3`（DSH 8192 字剪枝免疫与未来增长自适应）** | **满足** | 全部 10 个分片渲染后 `1881–7655 < 8192` cp（260 字含 `&` 深路径单测同样 `< 8192` cp），真实 `ToolResultPruner` 10/10 返回 `null`；无损双射拼回 100% 覆盖原章节与表格行且 `resourceBase` 保持原目录 `≤ 2` 跳零死链；`≥ 18.8 KB` 65 方法夹具无需改代码自动三分片全过；`rolePrelude` 顺序与 `rules: "off"` 行为全绿（`T2`、`T4`） |
| **`AC-112-4`（篇幅分工规矩与仓库形态定案落盘）** | **满足** | PO 拍板的 `D2=G1`（CC 按 1024 与自足性演进，DSH 限制由 `dsh/` 吸收）与 `D3=R1`（过渡期继续留主仓 `main`，结构拆分留待 `PBI-100`）及完整对比理由已落盘于本日志 `§2.2`、`§3` 与 `§4` |
| **`AC-112-5`（DSH 打包与隔离环境实证）** | **满足** | `npm pack --dry-run --json --ignore-scripts` 95 文件覆盖 `dsh/chunks.js` 与 `dsh/index.js` 且 0 脏文件（`T3`）；本窗口内置浏览器 DSH `0.2.3-alpha.4` WebUI + `session.v4.jsonl.zstd` + 真实剪枝器取证闭环且正式 profile 零改动（`T4`） |

3. **[产品日志 §1.3 Definition of Done](../../ProductBacklog.md#13-definition-of-done) 开发者自检对照**

| DoD 维度 | 条目 | 自检结论与证据映射 |
| --- | --- | --- |
| **Output Done** | 源文忠实、署名与非商授权合规 | **沿用基线（未引入新第三方摘录）**：`plugins/ideo-scrum/**` 与 `ATTRIBUTION.md` 0 字节改动；分片器在 `sprint-kernel-2` 保持 SGEP `CC BY-SA 4.0` 署名块与 `## Sprint Backlog` 同片共现（`T1`、`T2` Test 12、`T4` 次轮答出 `2025`） |
| **Output Done** | 内容自足、≤2 跳可达、无死链旧值 | **满足**：全部分片复用原技能 `path` 与 `resourceBase`，`../<kernel>/...`、`methods/...`、`references/...`、`details/...`、`events/...` 全部 `≤ 2` 跳实存可达且零死链（`T2` Test 1） |
| **Output Done** | CC/DSH 共正文且轻测校验通过 | **满足**：`dsh/` 单源直读 `plugins/ideo-scrum/`；`claude plugin validate --strict plugins/ideo-scrum`、`node --test scripts/check_dsh.mjs`（12/12）、`npm pack --dry-run` 与 `T4` 持久化 `session.v4.jsonl.zstd` 全部通过（`T1–T4`） |
| **Output Done** | 日志看板版本同步、原型隔离、零泄密 | **满足**：未改版本号（保持 `0.8.0`），一次性测试夹具与归档严格置于仓外并在测后清空临时目录，所有时间戳采用 UTC+8，全仓与仓外归档 0 凭据／令牌／提供方私有地址（`T1`、`T4`） |
| **Outcome Done** | 角色自走守规约、少靠口述 / 压缩重开与换端可凭日志续接 | **部分观察（隔离实测通过，跨项目日常待持续观察）**：`T4` 已在真实 DSH `0.2.3-alpha.4` WebUI 实证 `/compact` 后无需人工点名技能即可由 `runtime-context` 自动按序重装 `memory`（1–3）与 `sprint-kernel`（1–2）且零中段剪枝；跨多项目长期日常体感留待合入 `main` 后持续观察 |

4. **`§1.2` 风险假设／恐惧问题（`Q1–Q4`）开发者实证预回标（供主控 SM `T5` 复核）**

| # | 预回标 | 一手实证依据 |
| --- | --- | --- |
| **Q1** | **是** | `app.asar` 源码与 `T4` 实证确认：本机 DSH `0.2.3-alpha.4` 仍在 `@deepseek-ai/dsh-tool-skill` 硬截 `<available_skills>` 描述至 `500` 字（`497 + '...'`），并在 `@deepseek-ai/dsh-compaction-tool-result-pruner` 将 `> 8192` Unicode 码点的 `tool/result` 剪为 `4096 头 + PRUNE_MARKER + 1024 尾`（正例 `14664 → 5159` cp）；Web/Desktop 将二者封在 `preset-*` 内，不便仅靠外部配置绕开 |
| **Q2** | **是** | 在 `plugins/ideo-scrum/**` **0 字节改动**下，`dsh/chunks.js` 以 `476 / 471 / 475` 字紧凑描述保住触发词与「召唤才加载／不自动召唤 Scrum」护栏，10 个 `modelInvocable` 技能在 `<available_skills>` 中 0 处 `'...'` 截尾，4 个 `/role` 入口在 `/` 菜单保持完整描述且无续片污染（`T1`、`T2`、`T4`） |
| **Q3** | **是** | `T4` 持久化 `session.v4.jsonl.zstd` 与本机真实 `ToolResultPruner` 实证全部 10 条持久化 `skill` `tool/result` 均 `< 8192` cp（最高 `7655` cp，10/10 返回 `null`、`0` 处剪枝标记），`/compact` 后自动连载 `memory` 1–3 与 `sprint-kernel` 1–2 读到末行规矩，且全部分片 `resourceBase` 到 `references/`／`methods/` 保持 `≤ 2` 跳零死链（`T2`、`T4`） |
| **Q4** | **是** | 选定 `D2=G1` + `D3=R1`：薄壳总计 `< 600` 行零外部依赖 ESM 继续留主仓 `main`，既 100% 单源共正文零漂移、不断开本机 profile 挂载，又由 `dsh/` 自动吸收 `500/8192` 限制与 `≥ 18.8 KB` 未来增长，不再反向束缚 Claude Code 迭代 |

---

**5.2 主控 Scrum Master 独立审阅与正式 `Sprint Test`（`T5`，`2026-12-09 20:54+08:00`）**

- **正式结论**：**PASS（通过，准予合入 `main` 并按单次收官提交归档）**。
- **审阅提交与证据提交分离登记（依记忆 `review-commit-vs-evidence-commit`）**：
  - 功能与单测基线提交：**`0d169ff`**（日志提交 **`86aa309`**，分支基线 `7fdf02d`）——SM 亲跑 `node --test scripts/check_dsh.mjs`（12/12）、`claude plugin validate --strict plugins/ideo-scrum`（通过）、`npm pack --dry-run --json --ignore-scripts`（95 文件、`555,695 B`，含 `dsh/chunks.js` 与 `dsh/index.js`）、敏感词／token／私有地址扫描（0 命中），并在只读干跑中对照 `main`（`1d2ffe1`）45 篇方法版 `ideo-kernel/SKILL.md` 实测分片为 `[5633, 7671, 3631]` cp（全部 `< 8192`）；独立 `veteran-user` 盲审亦基于 `0d169ff` / `86aa309` 完成。
  - `T4` 实机与真剪枝器证据：取自仓外脱敏归档 `S:\IDEO-Scrum-Archives\sprint-32-dsh-shell-limits\t4\`（`t4-evidence.json` + 3 张截图）。SM 已实查 `~/.dsh/profiles/{desktop,web}` 均无 worktree／`sprint-32` 引用、`~/.dsh/profiles/*s32*` 与 `%LOCALAPPDATA%\Temp\s32-dsh-t4\` 均已清除，记录 `desktop`（`package.json` `7ac8cb8b…`、`cordis.yml` `c300dcf2…`、`cordis.patch.yml` `bb8324c1…`）与 `web`（`43150ee3…`、`c300dcf2…`、`b894b775…`）只读状态正常。
  - 定向复修提交：**`b24d655`**——仅改动 `dsh/index.js:60`（字面 `U+FEFF` → ASCII `\uFEFF`，运行时语义 100% 等价）与 `scripts/check_dsh.mjs`（扩容校验与同源哨兵），`dsh/chunks.js` **0 字节改动**，故 `T4` 实测与真剪枝器证据 100% 沿用有效。
- **独立 Stakeholder 盲审结论**：召唤全新只读项目 Agent `.claude/agents/veteran-user.md`（熟手，派发 `model: opus`；*注：依记忆 `magpie-model-name-check-by-readback`，子代理回执未回传底层实际模型 ID，此处仅记派发参数*），给出 **「有条件满意」（0 阻塞 `B`、1 中 `M1`、3 轻 `L1–L3`、2 建议 `S1–S2`）**；叠加 SM diff 亲查发现 **`SM-L1`**。逐项裁决与闭环理由：

| 编号 | 级别 | 来源 | 裁决与状态 | 落点与理由 |
| --- | --- | --- | --- | --- |
| **`M1`** | 中 | `veteran-user` | **采纳 · 已闭环（不重跑 `T4`）** | `T4` 实测会话交互时绑定主检出 `S:\IDEO-Scrum`（非 `sample-proj`、权限为「完全权限」），已于 `§4` 补录完整事实偏离；93 事件中 10 次工具调用全为只读 `skill`（0 写操作），截图 `03`（`20:00`）的「`已编辑 19 个文件 (+593 -34)`」核实为并行 Sprint 31 合入 `main` 所致（`ddc4da4` `18f +593 -33` → `1d2ffe1` `19f +594 -34`），`t4-evidence.json` 原生事件与真剪枝器正反例仍真实有效。同步沉淀 Retro 记忆。 |
| **`SM-L1`** | 轻 | SM diff 复核 | **采纳 · 已闭环（`b24d655`）** | `dsh/index.js:60` 还原意外展开的字面 `U+FEFF` 为 ASCII `\uFEFF`，全 3 份 JS 文件 `CR=0` 且零宽字符 `0` 命中。 |
| **`L1`** | 轻 | `veteran-user` | **采纳 · 已闭环（`b24d655`）** | `scripts/check_dsh.mjs` `relRefRe` 扩入 `memory\|wiki`，补回此前漏检的 19 处 `../memory/...` 跨技能链接（`7fdf02d` 基线实测 `93 → 112` 处全绿，下限升至 `>= 95`）。 |
| **`L2-b`** | 轻 | `veteran-user` | **采纳 · 已闭环（`b24d655`）** | `scripts/check_dsh.mjs` 补齐 `scrum-kernel`/`sprint-kernel` 对 `Memory`/`Wiki` 的同源存在性哨兵及 `not running a Sprint` / `no end date` 尾句断言，防 `PBI-109`/`PBI-115` 静默漂移。 |
| **`L2-a`** | 轻 | `veteran-user` | **采纳 · 随收官同步** | 三线均已合流、不再并行冲突，保持本特性分支 4 文件白名单纯净，随 `main` 收官提交同步 `docs/maintaining.md:15` 与 `docs/maintaining.zh-CN.md:15` 一句分片注册与双重载口径并跑 `check_docs.py`。 |
| **`S2-b`** | 建议 | `veteran-user` | **采纳 · 已闭环（`b24d655`）** | `scripts/check_dsh.mjs` 对 `reassembleChunks(parts)` 对称归一 `\n{3,}`，避免未来单章双空行误报。 |
| **`L3`** | 轻 | `veteran-user` | **暂缓 · 留待后续** | Tier-2 超 `7200` cp 单章中段 `###` 小标题尾悬空在现行 45 篇 `ideo-kernel`（唯一超 7.2K 单章 `## Method Catalog` 无 `###`）零触发；按过渡期轻量原型定位不改 `dsh/chunks.js`，保 `T4` 代码零偏移。待 `PBI-109`/`PBI-115` 出现含 `###` 的超 7.2K 单章时补 3 行前置 `flush()`。 |
| **`S1`** | 建议 | `veteran-user` | **暂缓 · 留待 `PBI-100`** | 压缩后多片重载走串行多步工具轮次属过渡期可接受折中，不额外将动态分片清单耦合进 `runtime-context`。 |
| **`S2-a`** | 建议 | `veteran-user` | **暂缓 · 不改 `T4` 快照** | `scrum-kernel`/`sprint-kernel` 紧凑描述中 `a role command` 已有上下文限定且语义清晰，不改 `dsh/chunks.js` 以免偏离 `T4` 实测 `471/475` 字清单快照。 |

- **验收条件（`AC-112-1..5`）终局核定**：**5/5 满足**（CC `plugins/ideo-scrum/**` 与 `dsh/commitments.js` 0 字节改动；紧凑描述 `476/471/475/353` 字与续片 `123–144` 字在 `<available_skills>` 0 截尾且 4 角色完整；全分片 `< 8192` cp、真实 `ToolResultPruner` 10/10 返回 `null`、未切分正例 `14664 → 5159` 命中剪枝、相对链接扩容至 `../memory/*` 全部 `≤ 2` 跳可达；`D2=G1` 与 `D3=R1` 结论落盘；`npm pack` 与隔离 profile 实证完成且清理干净）。
- **DoD（[产品日志 §1.3](../../ProductBacklog.md#13-definition-of-done)）终局分层核定**：
  - **Output Done（4/4 满足）**：① 源文与授权合规（沿用基线零新增摘录，SGEP `CC BY-SA 4.0` 署名块与 `## Sprint Backlog` 同片绑定）；② 内容自足、≤2 跳可达、无死链旧值（`check_dsh.mjs` `L1` 扩容后全分片实存全绿）；③ CC/DSH 共正文且轻测通过（见下条合入 `main` 复跑记录）；④ 日志、版本号（暂保 `0.8.0`）、原型隔离（`M1` 偏离已如实补注）、零泄密（扫描 0 命中）全部到位。
  - **Outcome Done（部分观察，不外推）**：隔离 DSH `0.2.3-alpha.4` WebUI 已实证 `/compact` 后自动按序重载 `memory`（1–3）与 `sprint-kernel`（1–2）且零中段剪枝；跨多项目长期日常使用体感留待合入 `main` 后持续观察。
- **`§1.2` 风险假设／恐惧问题（`Q1–Q4`）终局回标**：**`Q1`：是**｜**`Q2`：是**｜**`Q3`：是**（隔离单会话与真剪枝器已实证；跨多项目长期观察中）｜**`Q4`：是**（`D2=G1` + `D3=R1` 落地）。
- **`PBI-118` 边界注明**：`dsh/index.js:20-21` 已顺带补齐 DSH 侧 `offRouting` / `offContextText` 向子代理透传 `ideo-scrum rules-layer: off`（仅涵盖 `PBI-118` ② 的 DSH 半边）；`plugins/ideo-scrum/hooks/commitments.sh`、`dsh/commitments.js` 及 `PBI-118` 其余全部条目与 Codex 全量复扫均未触碰，**`PBI-118` 保持开放不关闭**。
- **合入 `main`（45 篇方法基线，合并提交 `387e318`）后终验记录**：`1d2ffe1..387e318` 禁区路径 diff **0 字节**；SM 亲跑 `node --test scripts/check_dsh.mjs` **12/12 全绿**（`ideo-kernel` `5633 / 7671 / 3631` cp、`scrum-kernel` `6308 / 7042` cp、`sprint-kernel` `6898 / 7317` cp、`memory` `5532 / 6667 / 1836` cp，全部 10 个模型可调分片 `< 8192` cp，4 角色完整注册共 14 项，`verifiedLinkCount = 118`）、`claude plugin validate --strict plugins/ideo-scrum` **通过**、`npm pack --dry-run --json --ignore-scripts` **99 文件**（`unpackedSize: 573,531 B`，45 篇方法，含 `dsh/chunks.js` 与 `dsh/index.js`）。

