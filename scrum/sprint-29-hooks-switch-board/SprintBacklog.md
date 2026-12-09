# Sprint Backlog — Sprint 29 (hooks-switch-board)

> Started: 2026-12-09 | Closes when the Sprint Goal is met or the Product Owner stops the Sprint | Branch: `worktree-sprint-29-hooks-switch-board` (tag at close: `sprint-29-hooks-switch-board`) | Product Owner: SeaPawn | Scrum Master: `# [master]-[main]-[manage sprint]` | Developer: `sprint-29-dev` (`local_a0296da2-fc3f-4e1f-8f88-47d0c0d4ec0d`，共享本 worktree)
> Now: Increment 施工与 Sprint Test 已获 PO 授权（2026-12-09 12:12+08:00），已交 `sprint-29-dev` 执行工作项 1–6 及 T1–T8；完成后由 Master 独立审阅，在 Review 与 Retro 之前向 PO 汇报
> Waiting for PO: None（直至全部施工与 Test 完成、进入 Review/Retro 之前）
> How to write this log: the Memory's *Running a Sprint* section (the memory skill's `SKILL.md`).
> Keep every heading, even the ones filled later; add none. Work remarks go in chapter 4, Increment notes; an optional explanation of the commitment may follow its table (Memory `templates-record-outputs`, `goal-fixed`, `commitment-table`).

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 底线可见、规约可控、看板不失真：补齐日常运转最基础的承诺呈现与开关能力，让 AI 在不撑爆上下文的前提下随时看得见 DoD 底线、按需停用或切换规约层，且看板一眼读清待办含义。 |
| --- | --- |

> 说明（表外）：服务当前 Product Goal「实战可用与机制自洽」，先收口无需 PO 额外上下文的 4 个基础项（`PBI-108`、`PBI-110`、`PBI-113`、`PBI-114`），也为后续 `PBI-109`（Wiki 替换 Memory）和 `PBI-107`（Sprint 日志去 DoD 节）铺好前置能力。

### 1.2 Definition of Done

完整 Definition of Done 见 [产品日志 §1.3](../ProductBacklog.md#13-definition-of-done)（全产品通用底线，本期不削弱）。

**本期重点核验项**（按仓库默认轻测口径；无头回归／触发／体验测试默认不跑，除非 PO 另行点名）：
- **双宿主轻测过线**：`claude plugin validate --strict plugins/ideo-scrum` 与 `node --test scripts/check_dsh.mjs` 通过；因涉及 `hooks/commitments.sh` 与 `dsh/` 改动，另派 `plugin-dev:plugin-validator`（`model: haiku`），并补充 `commitments.sh` / `dsh/commitments.js` 离线夹具实测输出（含表头跳过、多行锚点提取、英文 `Commitment` 兼容、`IDEO_SCRUM_COMMITMENTS=off` 开关）。
- **看板脚本验证**：`python -X utf8 -I scripts/board_check/check.py` 与 `selftest` 通过，新增 `shortOf` 冒号不误截断与 `——` 正常截短回归用例。
- **内容自足与无死链**：`python -X utf8 -I scripts/check_docs.py` 通过；规则变更同步排查跨文件一致性（模板、命令、`dsh/index.js`、`memory`）。
- **账面同步与脱敏**：`ProductBacklog.md`、`SprintBacklog.md` 与 `ScrumBoard.html` 口径一致；仓内零凭据、令牌或私有地址残留；日期采用 UTC+8。

**阶段决定记录**：
- `2026-12-09 11:05+08:00` — PO 授权开启 Sprint 29 并在独立 worktree 内连续起草 Why → 启动 Developer → What → How，整份日志定稿后统一回 PO 放行 `go-ahead`（原话：「你先去开工作树，开完工作树之后。你把冲刺日志…第一部分 why 阶段写进去，然后去开对应的 developer，让 developer 读了之后，你同时去做 what，你做完之后让 developer 去做 how，然后最后都整个冲刺日志定好了，然后让我来放行…后面自动化可以做的应该是 108、110、113、114。」）。
- `2026-12-09` — §1.1 Sprint Goal **草案**已写入上表（`底线可见、规约可控、看板不失真：补齐日常运转最基础的承诺呈现与开关能力，让 AI 在不撑爆上下文的前提下随时看得见 DoD 底线、按需停用或切换规约层，且看板一眼读清待办含义。`）；待 PO 在整份 Planning 审阅时正式确认；按上述授权进入 What 阶段。
- `2026-12-09 12:12+08:00` — **PO 正式确认 Sprint Goal**：`底线可见、规约可控、看板不失真：补齐日常运转最基础的承诺呈现与开关能力，让 AI 在不撑爆上下文的前提下随时看得见 DoD 底线、按需停用或切换规约层，且看板一眼读清待办含义。`（原话：「Go ahead，然后等全部都做完 test，到 review 和 Retrospective 之前向我报告吧。」）

## 2. What

### 2.1 Product Backlog Items

| 编号 | 标题 | 用户故事 | 架构定位 | 规模 |
| --- | --- | --- | --- | --- |
| PBI-108 | 可复用的规约层开关（关闭／切换 memory skill） | 作为 PO，我想用一个通用开关关闭或切换当前内置的 memory skill，以便按需停用规约层，并在未来将 memory 替换为 Wiki 时直接复用同一入口 | 插件：角色入口／Memory／DSH 适配 | M |
| PBI-110 | 修复看板 PBI 标题按冒号误截断 | 作为 PO，我想让看板总览的 PBI 标题按约定仅在「——」处截短而不在冒号处截断，以便一眼看清条目内容（不再只显示「调研」「DSH」） | 插件：只读看板（`scrum-board-template.html`） | S |
| PBI-113 | 承诺注入 hook 扩展：注入 1.3 DoD 并保留开关 | 作为 PO，我想让 `commitments` hook（CC 与 DSH）同步注入产品日志 §1.3 的 DoD 承诺锚点并保留现有总开关，以便 AI 随时守住底线又不撑爆上下文 | 插件：`commitments.sh`／`dsh/commitments.js` | S |
| PBI-114 | 模板同步：§1.3 DoD 表头统一为「承诺 / 信号」与「承诺 / 标准」 | 作为 PO，我想把 `product-backlog-template.md` 的 §1.3 DoD 表头统一改为两列 `承诺 \| 信号` 与 `承诺 \| 标准`，以便新项目与 `commitments` hook 口径一致 | 插件：`template/product-backlog-template.md` | S |

### 2.2 Refinement

> 本节按 `refinement` 七步法，采用 IDEO **Define** 模式（`define.md`）与 **How Might We Questions** 方法（`how-might-we-questions.md`，已全文阅读）对 4 条 PBI 逐条精化。下列为 Master 草案；Developer 侦察完毕后须复述要点并补齐 `PBI-108`、`PBI-113` 规模估量（步骤 6），最终由 PO 确认精化结束（步骤 7）。

#### 1) PBI-108：可复用的规约层开关（关闭／切换 memory skill）
- **POV（逐字取自条目）**：作为 PO，我想用一个通用开关关闭或切换当前内置的 memory skill，以便按需停用规约层，并在未来将 memory 替换为 Wiki 时直接复用同一入口。
- **HMW**：我们怎样让使用者用单一、直观且不绑死 `memory` 名称的入口，按需停用当前规约层，并在未来替换为其他规约形态时无需重新配置？
- **要点归类**：
  - **PO 已定（2026-12-09）**：① 开关必须抽象为通用「规约层开关／模式」（不写死叫 `disable-memory`），未来 `PBI-109` 替换为 Wiki 可直接复用；② 默认行为保持不变（开启当前 `memory`）。
  - **Developer 拟方案**：① 开关命名与取值集合（如默认 `memory` / `off`，预留未来值扩展）；② DSH 侧真关闭（不注册、不预载 `memory`、不注 `ideo-scrum:memory` 提醒）与 Claude Code 侧受静态技能发现限制下的最小可行机制（例如由 hook / 角色入口配合跳过加载，诚实标明宿主边界）；③ 相关维护／用户文档同步位置。
  - **需调研（IDEO）**：无。
- **验收条件**：
  1. 默认未配置时，Claude Code 与 DSH 行为与 v0.8.0 完全一致（继续正常加载 `memory`）。
  2. 设为关闭时，DSH 侧确认不注册 `memory` skill、角色 prelude 不包含 `memory` 正文、不注入 `ideo-scrum:memory` 运行时提示（由 `node --test scripts/check_dsh.mjs` 自动化用例证明）。
  3. 设为关闭时，Claude Code 侧按所选方案生效且有清晰可复核的自动化／夹具验证，同时在文档与注释中如实说明静态技能发现边界，不夸大效果。
  4. 开关名称与取值设计不绑死 `memory` 专用，未来新增 `wiki` 模式无需改名或破除向后兼容。
  5. 遇到未识别的开关值时 fail-safe（不崩溃、hook 仍 `exit 0`），行为有明确定义与测试。

#### 2) PBI-110：修复看板 PBI 标题按冒号误截断
- **POV（逐字取自条目）**：作为 PO，我想让看板总览的 PBI 标题按约定仅在「——」处截短而不在冒号处截断，以便一眼看清条目内容（不再只显示「调研」「DSH」）。
- **HMW**：我们怎样让看板总览在保持紧凑扫读的同时，区分目标短名与 PBI 标题的截短规则，不再把带前缀冒号的条目截成无意义标签？
- **要点归类**：
  - **PO 已定（2026-12-09）**：遵循现行 `board-log.md:38` 约定——目标（Goal）按首个冒号截短，PBI 标题仅按首个 `——`（及对应英文破折号分隔符，如 ` — `）截短，不在 `：` / `: ` 处截断。
  - **Developer 拟方案**：拆分 `scrum-board-template.html` 中目标与 PBI 标题的截短函数（核查全部调用点：总览列表、Sprint 路线图等），保留完整标题 `title` tooltip 与 CSS 省略溢出保护；同步更新 `scripts/board_check/check.py` 回归自测并刷新 worktree 内 `scrum/ScrumBoard.html`（收官回 `main` 后刷新主检出看板）。
  - **需调研（IDEO）**：无。
- **验收条件**：
  1. `Sprint Goal` 短名（`goalShort`）与 `Product` 名称仍按首个冒号截短，`Product Goal` 全文展示无回退。
  2. PBI 标题含 `：` 或 `: `（如 `调研：Stakeholder...`、`DSH：...`）时完整保留冒号后文字，不再被截成 `调研` / `DSH`；含 `——`（如 `方法论分享——公开系列`）时正确截为 `方法论分享`。
  3. `scrum-board-template.html` 全部调用点一致，长标题在窄屏（含 375px 单列）下不撑破布局。
  4. `scripts/board_check/check.py` 及其 `selftest` 通过并覆盖上述正反例。

#### 3) PBI-113：承诺注入 hook 扩展：注入 1.3 DoD 并保留开关
- **POV（逐字取自条目）**：作为 PO，我想让 `commitments` hook（CC 与 DSH）同步注入产品日志 §1.3 的 DoD 承诺锚点并保留现有总开关，以便 AI 随时守住底线又不撑爆上下文。
- **HMW**：我们怎样在会话启动、恢复与变更时把 §1.3 DoD 的关键底线稳稳带进上下文，同时保持低 token 占用并兼容中英文与旧表头日志？
- **要点归类**：
  - **PO 已定（2026-12-09）**：① **仅注入 `承诺` 列短锚点**（不注入冗长的 `信号` / `标准` 全文），附一句指向 `scrum/ProductBacklog.md` §1.3 查阅细则的极短提示；② **保留 `IDEO_SCRUM_COMMITMENTS=off` 总开关**；③ 双端（`plugins/ideo-scrum/hooks/commitments.sh` 与 `dsh/commitments.js`）语义一致。
  - **Developer 拟方案**：① Outcome Done 与 Output Done 子块识别（支持粗体 `**Outcome Done**` / `**Output Done**` 与 `###` 标题两种既有写法，支持中英文 `承诺` / `Commitment`）；② 表头行跳过逻辑（跳过 `\| 承诺 \| 信号 \|`、`\| 承诺 \| 标准 \|`、`\| Commitment \| Signal \|`、`\| Commitment \| Standard \|` 及分隔行 `\| --- \|`，绝不把表头字面量误当正文）；③ 精确输出格式与指纹变更检测（`UserPromptSubmit` 仅在输出变化时复注）；④ 对旧表头（`度量`/`维度`/`Measure`/`Dimension`）或无 DoD 表的产品日志优雅降级（不报错、不误注入）。
  - **需调研（IDEO）**：无。
- **验收条件**：
  1. 本仓现行 `scrum/ProductBacklog.md` 实测：`commitments.sh` 与 `dsh/commitments.js` 均准确输出 `Product`、`Product Goal`、`Outcome Done`（4 条锚点）、`Output Done`（4 条锚点）与 `Sprint Goal`（单开冲刺时），附指向 §1.3 的短提示，且**不含**右侧 `信号`/`标准` 长文与表头字面量。
  2. 英文 `Commitment | Signal` 与 `Commitment | Standard` 夹具在双端均准确提取并输出英文前缀。
  3. 旧表头（`Measure | Signal` / `度量 | 目标信号`）或空 DoD 表格不报错、不污染 `Product` / `Product Goal`、`commitments.sh` 恒 `exit 0`。
  4. `IDEO_SCRUM_COMMITMENTS=off` 时双端均输出空字符串；DoD 锚点文本变更时 `UserPromptSubmit` 触发重注、未变更时不重复注入。
  5. `commitments.sh` 保持纯 POSIX `sh` + 单趟 `awk`、LF 换行、不用 `find`；不引入额外每轮外部进程。

#### 4) PBI-114：模板同步：§1.3 DoD 表头统一为「承诺 / 信号」与「承诺 / 标准」
- **POV（逐字取自条目）**：作为 PO，我想把 `product-backlog-template.md` 的 §1.3 DoD 表头统一改为两列 `承诺 \| 信号` 与 `承诺 \| 标准`，以便新项目与 `commitments` hook 口径一致。
- **HMW**：我们怎样把新项目模板与配套规约里对 §1.3 DoD 表头的说法统一成一套一致口径，让建账即天然兼容承诺注入？
- **要点归类**：
  - **PO 已定（2026-12-09）**：英文模板统一为 `Commitment | Signal`（Outcome Done）与 `Commitment | Standard`（Output Done），中文日志约定为 `承诺 | 信号` 与 `承诺 | 标准`，与 `PBI-113` 配套。
  - **Developer 拟方案**：核查 `plugins/ideo-scrum/template/product-backlog-template.md` 及关联文件（`skills/memory/SKILL.md`、`details/goal-fixed.md`、`details/product-log.md`、`docs/`、`README*.md`、`scripts/`）中是否有与新表头冲突的旧说法（如 `Measure | Signal`、`Dimension | Standard`、`commitment-table` 仅限单行表的表述需明确 §1.1/§1.2 单行、§1.3 多行 `承诺` 列），仅做最小精准同步。
  - **需调研（IDEO）**：无。
- **验收条件**：
  1. `plugins/ideo-scrum/template/product-backlog-template.md` §1.3 两个表头更新为 `| Commitment | Signal |` 与 `| Commitment | Standard |`，注释清楚说明中文对应 `承诺 | 信号` / `承诺 | 标准` 及 `承诺` 列将被 `commitments` hook 注入（宜 10–18 字独立可读）。
  2. 插件内提及 DoD 表头或承诺表形状的规约文件（如 `details/goal-fixed.md`）与新表头无矛盾；不留旧 `Measure | Signal` / `Dimension | Standard` 残留（历史归档除外）。
  3. 同步改动后 `scripts/check_docs.py` 与 `scripts/check_dsh.mjs` 全过。

#### 测试方法与通过线（`tests-criteria-first`，对齐仓库默认轻测）

| 检查项 | 命令 / 方法 | 通过线 | 覆盖 |
| --- | --- | --- | --- |
| T1 Claude 插件严格校验 | `claude plugin validate --strict plugins/ideo-scrum` | 退出码 0，无 error | Output Done + 全部 PBI |
| T2 结构与 hook 独立校验 | `plugin-dev:plugin-validator`（`model: haiku`） | 无阻塞错误（必改项须对 PO 定案） | Output Done（触及 `hooks/`） |
| T3 DSH 分发与适配器单测 | `node --test scripts/check_dsh.mjs`（含新增 `PBI-108` / `PBI-113` 夹具用例） | 全部用例 PASS | `PBI-108`、`PBI-113`、`PBI-114` |
| T4 `commitments.sh` 离线夹具测试 | POSIX `sh` 运行 `plugins/ideo-scrum/hooks/commitments.sh`（中/英/旧表头/空表/变更复注/`off` 开关） | 与 `dsh/commitments.js` 语义完全一致，恒 `exit 0` | `PBI-113` |
| T5 看板脚本与模板截短自测 | `python -X utf8 -I scripts/board_check/check.py selftest` + 校验新生成的 worktree `scrum/ScrumBoard.html` | 0 错；含冒号与 `——` 回归用例全过 | `PBI-110` |
| T6 双语文档与链接校验 | `python -X utf8 -I scripts/check_docs.py` + `git grep` 旧表头 | `errors: []`；排除 `scrum/documents/` 历史归档与本冲刺日志 `SprintBacklog.md` §2.2 题面引用后，活文件旧表头 0 命中（新增单测以拆词拼接构造旧词） | `PBI-114` + Output Done |
| T7 打包白名单检查 | `npm pack --dry-run --json --ignore-scripts` | 无遗漏或多余临时文件 | Output Done |
| T8 脱敏与换行核查 | 扫描 diff 中提供方地址/凭据/令牌；确认 `hooks/commitments.sh` 保持 LF | 0 泄密命中；LF 无 CRLF | Output Done |

- **不跑项（按 `AGENTS.md` 默认轻测）**：无头 LLM 回归、触发矩阵、陌生人体验测试默认不跑；如 PO 在 `go-ahead` 时额外点名则增补。
- **Outcome Done 信号**：本期不阻断 Test；Test 中按真实观察如实记录（未观察项标「尚未观察」）。

**阶段决定记录**：
- `2026-12-09` — Master 完成 §2.1（逐字抄录 4 条）与 §2.2 精化草案；待 Developer（`sprint-29-dev`）侦察完毕复述要点、补齐规模估量并起草 §3 How，整份日志定稿后统一交 PO 确认结束精化并决定 `go-ahead`。
- `2026-12-09 12:12+08:00` — **PO 确认精化结束并冻结范围与 T1–T8 通过线**（保留全部 4 条：`PBI-108` `M`、`PBI-110` `S`、`PBI-113` `S`、`PBI-114` `S`；当时 Sprint Goal：`底线可见、规约可控、看板不失真：补齐日常运转最基础的承诺呈现与开关能力，让 AI 在不撑爆上下文的前提下随时看得见 DoD 底线、按需停用或切换规约层，且看板一眼读清待办含义。`）；授权进入 Increment 与 Sprint Test。

## 3. How

| # | Work item | Output | Done when |
| --- | --- | --- | --- |
| 1 | 114-a 统一产品日志模板 §1.3 DoD 表头并校准 Memory 承诺表条款与检验脚本 | 更新 `plugins/ideo-scrum/template/product-backlog-template.md`（§1.3 两表头改为 `Commitment \| Signal` 与 `Commitment \| Standard`，更新注释写明中文对应 `承诺 \| 信号` / `承诺 \| 标准` 与 10–18 字独立可读锚点约定）；最小化校准 `plugins/ideo-scrum/skills/memory/SKILL.md`（`commitment-table` 行）与 `details/goal-fixed.md`（区分 §1.1/§1.2/Sprint §1.1 单行承诺表与 §1.3 多行 `Commitment`/`承诺` 锚点列，明注看板仅读单行表、hook 兼读两者）；同步 `scripts/stranger_test/verify.py`（排除 §1.3 表头行误判为已填承诺）与 `scripts/board_check/fixtures/acme/scrum/ProductBacklog.md`（§1.3 表头迁为 `承诺 \| 标准`） | 模板 §1.3 表头与注释就位；`memory` 两处微调文字供 PO 逐行过目且与新表头零矛盾；空白英文模板经 `stranger_test/verify.py` 不再误判为 2 条已填承诺；活插件与夹具中旧 DoD 表头清零 |
| 2 | 113-a 扩展双端承诺注入（`hooks/commitments.sh`、`dsh/commitments.js` 与 `check.py` 标题防撞） | 升级 `plugins/ideo-scrum/hooks/commitments.sh`（纯 POSIX `sh` + 单趟 `awk`：八进制去 BOM `^\357\273\277`、`tolower()` 标题识别、§1.3 `Outcome Done` / `Output Done` 粗体与子标题双态识别、表头行跳过、首列短锚点提取、附指向 `scrum/ProductBacklog.md` §1.3 的单行短提示、`.fp` 无尾换行状态比对、保留 `IDEO_SCRUM_COMMITMENTS=off`）与 `dsh/commitments.js`（字节级对齐输出）；在 `scripts/board_check/check.py` `commitments()` 补 DoD / `Product Backlog` 标题排除防撞 | 本仓 `scrum/ProductBacklog.md` 及中/英/单表/旧表头/空表/占位符/`off`/变更复注离线夹具在 POSIX `sh` 与 `readCommitments()` 下输出字节级一致、`commitments.sh` 恒 `exit 0` 且保持纯 LF、正常路径零额外子进程 |
| 3 | 108-a 实现跨宿主规约层开关（`dsh/index.js`、`hooks/commitments.sh` 状态追踪、四角色入口与三内核条件豁免） | `dsh/index.js` 导出 `resolveRules(config, env, hasCarrier)` 并支持 `apply(ctx, config = ctx?.config)`（优先级：非空 `process.env.IDEO_SCRUM_RULES` > `config.rules` > `'memory'`；`off` 时不注册 `memory`、prelude 仅预载 `ideo-kernel` + `scrum-kernel`、动态切换诚实 `roleRouting`、不注册 `ideo-scrum:memory` 并改注 `ideo-scrum:rules`；未知值或未就绪 `'wiki'` fail-closed 回退 `'memory'` 并经 `ideo-scrum:rules` 输出脱敏单行提示）；`cordis.patch.yml` 保持 `config: {}`；`hooks/commitments.sh` 在 `IDEO_SCRUM_COMMITMENTS=off` 与 `find_root_set` 之前零子进程解析 `IDEO_SCRUM_RULES` 并独立维护 `${session}.rules` 状态切换提示，同步 `hooks/hooks.json` 描述；更新 `commands/{scrum-master,developer,stakeholder,supporter}.md`、`skills/{ideo-kernel,scrum-kernel,sprint-kernel}/SKILL.md` 与 `skills/memory/details/roles.md`（在 `ideo-scrum rules-layer: off` 时跳过加载/传参/读 `../memory/*`，保留官方源文与模板必读门禁及全部 frontmatter `description` 不动） | 默认未设或设为 `memory` 时双端与 v0.8.0 行为 100% 一致（CC 钩子零额外字节、DSH 8 技能 + 2 上下文）；设为 `off` 时 DSH 仅注册 7 技能且无 `memory` 预载与重装提示，CC 钩子在空白目录及 `IDEO_SCRUM_COMMITMENTS=off` 下仍可靠输出 `off` 与 `off → memory` 恢复提示，角色与三内核无后门重读且不误触发 `role-entry` 失败停机；未知值与超前 `'wiki'` 安全回退 `'memory'` 且恒 `exit 0` |
| 4 | 110-a 修复看板模板 PBI 标题截短与窄屏网格溢出，扩充 `board_check` 自测并刷新看板 | 修改 `plugins/ideo-scrum/board/scrum-board-template.html`（L250 `shortOf(t)` 改为 `t.split(/——\| — /)[0].trim()` 去掉冒号切分，保留 L252 `goalShort(s)` 冒号切分与 3 处调用点完整 `title` tooltip；L46 `.panel` 补 `min-width:0` 防止窄屏下长标题撑破 `1fr` 网格）；`board-log.md:38` 已合乎目标规则不改动；在 `scripts/board_check/check.py` `selftest()` 增加通过 `node` 最小 DOM 桩实跑模板脚本的冒号保留、`——`/` — ` 截短与 `goalShort` 回归断言；生成并校验本 worktree 的 `scrum/ScrumBoard.html` | `python -X utf8 -I scripts/board_check/check.py selftest` 与本 worktree `ScrumBoard.html` 校验（含 `--render`）0 错；`PBI-87`/`107`/`109`/`113`/`114`/`117` 等含冒号标题不再截成前缀标签，`PBI-12` 按 `——` 正常截为 `方法论分享`，375px 窄屏不横向溢出 |
| 5 | 108-b + 113-b + 114-b 扩充 `scripts/check_dsh.mjs` 自动化单测并同步中英外部文档与语言包 | 在 `scripts/check_dsh.mjs` 新增 `PBI-108`（默认/`off`/`config.rules`/`env > config`/空白裁剪/超前 `wiki`/非法值回退/`dispose`）与 `PBI-113`（中英 §1.3 锚点、单表、占位符、拆分拼接旧表头降级、字节级双端一致性）单测；同步 `README.md`、`README.zh-CN.md`、`docs/maintaining.md`、`docs/maintaining.zh-CN.md`、`docs/glossary.md` 与 `dsh/locale/{en,zh}.json`（补齐 §1.3 DoD 锚点说明、`IDEO_SCRUM_RULES=off` / `config.rules` 用法及 Claude Code 静态技能发现边界） | `node --test scripts/check_dsh.mjs` 全量 PASS；`python -X utf8 -I scripts/check_docs.py` 与 `--selftest` 均为 `errors: []`（中英段落、列表项、表格行与链接 1:1 对齐） |
| 6 | 108-c + 110-b + 113-c + 114-c 全量轻测（T1–T8）、独立 `plugin-validator` 校验与审阅提交闭环 | 顺序跑通 T1–T8 全套检查，派 `plugin-dev:plugin-validator`（`model: haiku`）独立核验 `hooks/` 与插件清单，汇总 `skills/memory/` 逐行变更清单供 Master 与 PO 审阅，并在获授权范围内完成内容提交（与改号严格分离，逐文件 `git add`） | T1–T8 全部一次过线、独立 validator 0 阻塞、活文件旧表头与敏感信息扫描 0 命中、`hooks/commitments.sh` 确认纯 LF，Master 审阅闭环 |

**Ideate 方案发散与选型（`PBI-108`，遵循 `how-is-a-plan`、`diverge-first`、`isolated-sketches`）**

针对 `PBI-108` 在跨宿主（Claude Code 静态技能发现 vs DSH Cordis 运行时注册）与未来 `PBI-109`（Wiki 替换 Memory）上的多路线取舍，已先全文阅读 `IDEO-modes/ideate.md`、`methods/impose-constraints.md` 与 `methods/brainstorm-selection.md`，通过 3 个相互隔离的全新只读子代理按不同约束独立起草方案（宿主统一注入本仓 `CLAUDE.md`/`AGENTS.md`，未共享示例摘要），再按 `Brainstorm selection` 评审收敛：

| 维度 / 候选路线 | 路线 A：复用单进程 `SessionStart`+`UserPromptSubmit` 钩子提示 + 角色/内核条件豁免 + DSH `apply(ctx, config)`（Rational Choice） | 路线 B：新增 Claude Code `PreToolUse(Skill)` 硬拦截拒绝 + 独立钩子脚本 + DSH 运行时开关（Long Shot） | 路线 C：纯静态角色命令判断（无钩子参与） / 面向 `PBI-109` 载体表架构（Most Likely to Delight） |
| --- | --- | --- | --- |
| **环境变量可见性** | **可见**：`commitments.sh` 子进程天然继承 `.claude/settings.json` `"env"` 与 shell 环境 | **可见**，但未配 `UserPromptSubmit` 时漏检会话中途配置切换 | **不可见**：CC 静态命令 Markdown 不展开自定义环境变量；若内嵌 `` !`sh` `` 预处理器会原样泄漏进 `dsh/index.js` 的 `readFileSync` |
| **Windows 每轮进程开销** | **0 新增进程**：复用既有单次 `commitments.sh` 启动，纯 POSIX 参数展开解析开关 | `SessionStart` 与每次 `Skill` 调用额外多派生 `sh.exe` 子进程，回退 Sprint 24 `PBI-83` 耗时优化 | 0，但开关在 CC 侧无法生效 |
| **内核后门重读与 `role-entry` 死锁** | 角色命令与三内核同步标注 `ideo-scrum rules-layer: off` 豁免：既防 `role-entry` 把跳过误判为加载失败停机，也防 `scrum/sprint-kernel` 后门 `Read("../memory/...")` | `PreToolUse` 拒掉 `Skill("ideo-scrum:memory")` 会返回工具错误触发 `role-entry` 停机，且**拦不住**内核直接 `Read("../memory/...")`，仍须改同一批 Markdown | 无法阻断 |
| **轻测可验证性（本期口径）** | **高**：沿用已实机验证的纯文本 `stdout` + `exit 0` 协议，POSIX `sh` 与 `check_dsh.mjs` 可 100% 离线断言 | **低**：引入未在本期实机验证的 `permissionDecision` JSON 协议（且 `hooks.json` 末尾 `; exit 0` 会吞掉 `exit 2`） | 不满足 AC 3 |
| **收敛决定** | **选为主干架构** | **本期的 `PreToolUse` 钩子弃选**；吸纳其 DSH `ideo-scrum:rules` 与 `ideo-scrum:memory` 上下文分离及 `role-entry` 非失败措辞 | **弃选纯静态无钩子做法**；吸纳其**已安装载体注册表（`KNOWN_CARRIERS`）**、独立 `${session}.rules` 状态档与**内核双段式必读门禁** |

- **开关命名选定 `IDEO_SCRUM_RULES`（环境变量，CC & DSH 通用）+ `config.rules`（DSH Cordis 配置项）**：与既有 `IDEO_SCRUM_COMMITMENTS` 构成对称复数名词（`COMMITMENTS` 管日志目标/DoD 承诺，`RULES` 管方法论运作规约层）；避开绑死 `IDEO_SCRUM_MEMORY`（违反 AC 4）、避开已废弃的 `CONVENTIONS`（`check_dsh.mjs:139` 禁词）及与官方指南冲突的 `GUIDE`/`MODE`。

**方案设计（精确文件与接口契约）**

```mermaid
flowchart TD
    ENV["开关输入：IDEO_SCRUM_RULES / DSH config.rules"] --> RES["统一归一化（去首尾空白与 CR；env > config.rules > 'memory'）"]
    RES -->|"'' 或 'memory'"| ON["默认态 memory：CC 0 额外输出；DSH 注册 8 技能 + 预载 3 块 + ideo-scrum:memory"]
    RES -->|"'off'"| OFF["关闭态 off：DSH 7 技能 + 2 内核预载 + offRouting + ideo-scrum:rules；CC 注入 off 指令并记 .rules"]
    RES -->|"超前 'wiki' / 拼写错误 / 非字符串"| SAFE["Fail-closed 回退 memory + 单行脱敏提示（[A-Za-z0-9._-] ≤32 字符，恒 exit 0）"]

    LOG["scrum/ProductBacklog.md §1.1–§1.3 + 单开 Sprint §1.1"] --> PARSE["单趟状态机（commitments.sh POSIX awk / dsh/commitments.js）"]
    PARSE --> OUT["承诺快照：Product + Product Goal + Outcome/Output Done 短锚点 + §1.3 短提示 + Sprint Goal"]

    TPL["scrum-board-template.html"] --> GOAL["goalShort(s)：保留按首个冒号截短（≤24 字）"]
    TPL --> PBI["shortOf(it.title)：仅按 '——' / ' — ' 截短 + .panel { min-width: 0 }"]
```

- **A. `PBI-108` 规约层通用开关（跨宿主机制与 `PBI-109` 平滑演进）**
  - **取值状态机与优先级（双端语义完全一致）**：
    1. 载体表 `KNOWN_CARRIERS = { memory: { id: 'memory', noun: 'the Memory' }, wiki: { id: 'wiki', noun: 'the Wiki' } }`，本期 `DEFAULT_CARRIER = 'memory'`（未来 `PBI-109` 切换时仅改默认常量并放入 `skills/wiki/SKILL.md`，用户配置零迁移）；`cordis.patch.yml` 保持 `config: {}` 不写死 `'memory'`。
    2. 优先级：裁剪首尾 ASCII 空白/CR 后的非空 `process.env.IDEO_SCRUM_RULES` > `config?.rules` > `'memory'`。
    3. 取值判定（严格小写）：空串或 `'memory'` → 启用 `memory`（无警告，CC 0 字节额外输出）；`'off'` → 关闭规约层；`'wiki'` → 检查 `plugins/ideo-scrum/skills/wiki/SKILL.md` 是否在盘上（本期不在盘，按 fail-closed 回退 `'memory'` 并输出 `carrier 'wiki' is not installed; falling back to 'memory'`）；其他任意未知字符串或非字符串（如 YAML `false`、拼写错误 `'of'`、含控制字符输入）→ **fail-closed 回退 `'memory'`**（不放开阶段门禁、不抛错、恒 `exit 0`），并将原始值按 `[A-Za-z0-9._-]` 脱敏截断至 32 字符输出单行诊断。
  - **DSH 侧真关闭（`dsh/index.js`）**：
    - `export function apply(ctx, config = ctx?.config)` 在挂载期调用 `export function resolveRules(config, env, hasCarrier)`：
      - `mode === 'memory'`：与 v0.8.0 完全一致（注册 3 内核 + `memory` + 4 角色共 8 技能，`rolePrelude` 预载 `ideo-kernel → scrum-kernel → memory`，保持原 `roleRouting` 与 `ideo-scrum:memory` `order: 120`）；仅当 `warning` 非空时额外注册 `ideo-scrum:rules`（`order: 121, interpolate: false`）暴露单行回退诊断。
      - `mode === 'off'`：不注册 `memory` 技能（仅 7 技能）；`rolePrelude` 仅预载 `['ideo-kernel', 'scrum-kernel']`；`roleRouting` 切换为诚实文案（去掉 `"and the Memory are already loaded below"`，明示 `ideo-scrum rules-layer: off`，禁止调用 `memory` 或 `read` `skills/memory/`，子代理派发省略 `memory`，豁免内核中 `../memory/` 前置必读）；不注册 `ideo-scrum:memory`，改注册 `ideo-scrum:rules`（`order: 120, interpolate: false`）在每轮及压缩后持续维持 `off` 提示。
  - **Claude Code 侧协作式开关与静态发现边界（`hooks/commitments.sh` + `commands/*.md` + `*-kernel/SKILL.md`）**：
    - `hooks/commitments.sh`：将 `[ "$IDEO_SCRUM_COMMITMENTS" = "off" ]` 移至 `main()` 内 `resolve_rules_layer` 之后，使 `IDEO_SCRUM_RULES` 在空白无 `scrum/` 仓库或关闭承诺注入时照常生效；用纯 POSIX shell 参数展开裁剪空白与脱敏（零外部子进程）；状态写入独立 `${state_dir}/${session:-nosession}.rules`（与 `.fp` 解耦，纳入 `prune()` 清理）：默认未设/`memory` 且无历史 `.rules` 时不落盘、输出 0 字节；`SessionStart` 处于 `off` 或 `warning` 时输出对应单行指令；`UserPromptSubmit` 或 `--resume` 从 `off` 切回默认时删除 `.rules` 并输出单行恢复提示 `ideo-scrum rules-layer: memory (restored to default; load ideo-scrum:memory on role entry).`。
    - 角色命令（`plugins/ideo-scrum/commands/{scrum-master,developer,stakeholder,supporter}.md` 第 5、9、11 行及 `supporter.md:26`）与三内核（`plugins/ideo-scrum/skills/{ideo-kernel,scrum-kernel,sprint-kernel}/SKILL.md` 的 `## The Memory` 节及起草前停机门禁）：**所有 YAML frontmatter `description` 一字不改**（零触发漂移风险），保留全部 `../../template/*`、`../../board/*` 一跳可达链接与 `sprint-kernel` 末尾 SGEP 内联摘录；将起草前必读拆为「始终必读的官方源文摘录 + 模板注释」与「`ideo-scrum rules-layer: off` 时自动豁免且不计入缺失停机的 `ideo-scrum:memory` / `../memory/*`」；`skills/memory/details/roles.md` 同步记录 `IDEO_SCRUM_RULES`。
    - **诚实说明静态边界**：Claude Code 在启动期静态扫描 `skills/*/SKILL.md`，`IDEO_SCRUM_RULES=off` 下 `ideo-scrum:memory` 仍出现在 `/` 列表（其描述本身已是「仅召唤才加载」且用户主动敲 `/ideo-scrum:memory` 仍可展开），但角色入口、子代理委派与内核跳转均不再自动加载或读盘；该边界如实写入注释与中英文档。

- **B. `PBI-113` 双端承诺注入扩展（`hooks/commitments.sh`、`dsh/commitments.js`、`scripts/board_check/check.py`）**
  - **单趟解析状态机（POSIX `awk` 与 Node JS 严格同构）**：
    - `commitments.sh` 在 `FNR == 1` 用 POSIX 八进制 `sub(/^\357\273\277/, "")` 剥离 UTF-8 BOM（禁用 GNU 专属 `\xef`、`(?:...)`、`*?` 与三参 `match`），对标题与粗体子块标记统一 `tolower()` 以对齐 JS `/.../i`。
    - 标题分流（匹配 `^#{1,6}[ \t]`）：① `sprint goal|冲刺目标` → `sprintGoal`（单行表取第 2 列）；② `definition of done|完成的定义|完成定义|(^|[^a-z])dod([^a-z]|$)|outcome done|output done|结果完成|产出完成` → `dod`（优先于 `product` 匹配，杜绝 `### 1.3 产品 DoD` 误落入 `product`；若标题自身含 `outcome done|结果完成` 或 `output done|产出完成` 直接定位子块，否则设为 `auto`）；③ `product goal|产品目标` → `productGoal`；④ 含 `product|产品` 且不含 `product backlog` → `product`；⑤ 其他任何 `#` 标题（如 `## 2.`、`## 3.`）立即重置 `section = none`，防止后续章节表格混入。同步将相同的 DoD / `Product Backlog` 排除保护补入 `scripts/board_check/check.py:126-130`。
    - `section == dod` 内子块与表头跳过：① 独立粗体行 `^[ \t]*\*\*[^*]*(Outcome Done|结果完成)[^*]*\*\*[ \t]*$` 与 `Output Done|产出完成`（不区分大小写，锚定行首 `**` 以免命中 HTML 注释 `<!-- Outcome Done... -->`）分别切入 `outcome` / `output` 子块并重置 `tbl = await_hdr`；② 首行表格校验第 1 列去空白后是否为精确的 `承诺` 或 `Commitment`（若是则记录语言 `dod_key`，`sub == auto` 时按第 2 列 `信号|目标信号|signal` → `outcome`、`标准|standard` → `output` 自动归桶，进入 `await_sep`；若第 1 列为旧表头则整表 `skip_tbl` 静默跳过）；③ 次行校验分隔行 `^[ \t]*\|([ \t]*:?-+:?[ \t]*\|)+[ \t]*$` 后进入 `in_rows`；④ 数据行提取第 1 列（兼容 2 列及以上与单元格内转义竖线 `\|`），忽略空值与 `<...>` 模板占位符，每个子块锁定首张有效表。
  - **冻结字节级双端输出格式**（语言由首个非空 `key` 决定：`product_key → goal_key → dod_key`）：
    - 当 `Product`、`Product Goal` 与 DoD 锚点全空时返回空串 `""`；当无有效 DoD 锚点时**不输出** `Outcome Done`、`Output Done` 与 §1.3 提示行（既有无 DoD 夹具输出与 v0.8.0 逐字一致）。
    - 中文格式（无尾随换行存入 `.fp`，打印时补 `\n`）：
      - `Outcome Done：<锚点1>；<锚点2>；...`（有则输出）
      - `Output Done：<锚点1>；<锚点2>；...`（有则输出）
      - `（DoD 信号与标准细则见 scrum/ProductBacklog.md §1.3）`（任一 DoD 子块非空时输出，紧随 DoD 行之后、`Sprint Goal` 之前）
    - 英文格式：
      - `Outcome Done: <anchor1>; <anchor2>; ...`
      - `Output Done: <anchor1>; <anchor2>; ...`
      - `(See scrum/ProductBacklog.md §1.3 for full DoD signals and standards.)`
    - 本仓现行 `scrum/ProductBacklog.md` 实测仅增加 3 行（约 155 字符 / ~95 tokens），远低于注入信号/标准全文的 ~650 tokens。

- **C. `PBI-114` 模板与规约一致性（`product-backlog-template.md`、`skills/memory/`、`stranger_test/verify.py`）**
  - `plugins/ideo-scrum/template/product-backlog-template.md` §1.3 表头改为 `| Commitment | Signal |` 与 `| Commitment | Standard |`，HTML 注释补充中文对应 `承诺 | 信号` / `承诺 | 标准` 及首列短锚点（宜 10–18 字独立可读）由 `commitments` hook 自动注入。
  - 消除 `commitment-table` 单行表表述矛盾：微调 `skills/memory/SKILL.md:25` 与 `skills/memory/details/goal-fixed.md:19-28`，明确 §1.1 Product、§1.2 Product Goal 与 Sprint §1.1 Sprint Goal 为单行承诺表（首格 `Commitment`/`承诺`、次格全文），§1.3 DoD 为多行表（首列 `Commitment`/`承诺` 放短锚点、次列放 `Signal`/`Standard`），`commitments` hook 兼读两者而看板与 `board_check` 仅读单行表。**按 PO 审阅规矩，所有 `skills/memory/` 改动在审阅时单列逐字 diff 供 PO 逐条过目。**
  - 修复连带脚本与 T6 grep 口径：`scripts/stranger_test/verify.py` 的 `commitment_rows()` 限定只采集非 DoD 节的单行承诺（排除 `Signal`/`Standard`/`信号`/`标准` 表头行）；`scripts/board_check/fixtures/acme/scrum/ProductBacklog.md:15` 更新为 `| 承诺 | 标准 |`；`scripts/check_dsh.mjs` 新增的旧表头兼容夹具采用字符串拼接构造旧词（避免测试脚本自身变成 grep 新命中），T6 `git grep` 明确豁免 `scrum/documents/` 历史归档与本冲刺日志 `SprintBacklog.md` §2.2 的题面引用，其余全仓活文件 0 命中。

- **D. `PBI-110` 看板标题截短与窄屏保护（`scrum-board-template.html`、`scripts/board_check/check.py`）**
  - `plugins/ideo-scrum/board/scrum-board-template.html`：已核实 `goalShort(s)`（L252–255，按 `/：|: /` 截短且 `0 < i <= 24`）与 `shortOf(t)`（L250，仅在 L319 总览胶囊与 L494/L495 Sprint 路线卡片共 3 处对 `it.title` 调用）原本即已分离；直接将 L250 改为 `function shortOf(t) { t = String(t || ''); var s = t.split(/——| — /)[0].trim(); return s || t; }`（不加 ASCII `--`，防止含 `--strict` 等 CLI 参数的标题被误截），并在 L46 `.panel` 增加 `min-width:0;` 消除 `@media (max-width:1100px)` 单列 `1fr` 网格下长标题把卡片撑出 375px 视口的隐患。
  - `plugins/ideo-scrum/board/board-log.md:38` 现行原文已明确规定目标按首个冒号截短、条目按首个 `——` 截短，**无需改动约定正文**。
  - `scripts/board_check/check.py` `selftest()` 增加调用 `node` 执行生成页内联脚本（配最小无布局 DOM 桩，`offsetWidth: 0`）的断言，实证含 `：`/`: ` 标题完整保留、含 `——`/` — ` 标题准确截短、`goalShort` 冒号截短无回退；最后刷新本 worktree `scrum/ScrumBoard.html`（收官合入 `main` 后再由收官流程刷新主检出看板）。

**Key choices**

- **开关定名 `IDEO_SCRUM_RULES`（配 DSH `config.rules`）并采用已安装载体表 `KNOWN_CARRIERS`**：与 `IDEO_SCRUM_COMMITMENTS` 保持命名体系一致，不绑死 `memory`，且 `cordis.patch.yml` 保持空 `config: {}`，使未来 `PBI-109` 切至 `wiki` 时无需迁移用户配置或改名；未知值与未安装载体一律 fail-closed 回退 `'memory'` 并输出脱敏单行提示。
- **Claude Code 侧复用单进程 `commitments.sh` + 独立 `${session}.rules` 状态档，不引 `PreToolUse` 硬拦截**：保持每轮零额外进程派生与 `exit 0` 稳定性，同时彻底解决 `IDEO_SCRUM_COMMITMENTS=off` / 空白仓库下开关失效、`off → memory` 恢复提示被 `.fp` 吞没、`role-entry` 停机死锁与内核后门 `Read("../memory/...")` 四大陷阱。
- **§1.3 DoD 注入采用「分号拼接单行短锚点 + 仅在有锚点时附单行 §1.3 指引」且 POSIX `awk` 纯八进制/标准 ERE 实现**：本仓实测仅增 ~95 tokens，无 DoD 锚点的旧日志与既有测试输出零变化，且在严苛 POSIX `awk`（无 GNU 扩展）下与 `dsh/commitments.js` 字节级一致。
- **看板修复同时补齐 `.panel { min-width: 0 }` 与 `node` 真实脚本自测，不动 `board-log.md`**：既严守冲刺中不改已合意约定的规矩，又防止保留冒号后的 38 字长标题在 375px 窄屏撑破 CSS Grid，并用真实执行模板 JS 替代静态正则猜测。

**Risks and open points**

- **`skills/memory/` 微调须经 PO 逐行审阅**：`PBI-114`（`SKILL.md` `commitment-table`、`details/goal-fixed.md`）与 `PBI-108`（`details/roles.md`）触及插件 Memory 文本；施工阶段须把逐字 diff 单列给 Master 与 PO 过目，不动所有 `SKILL.md` 的 YAML `description` 与 `sprint-kernel` 末尾 SGEP 摘录。
- **中英双语文档强对等校验风险（`check_docs.py`）**：`README*.md`、`docs/maintaining*.md` 每节的标题顺序、列表项数、表格行数、代码块与相对链接必须严格 1:1 对齐，改动后立即跑 `check_docs.py` 与 `--selftest`。
- **`commitments.sh` 换行与双功能耦合风险**：`commitments.sh` 同时承接 `PBI-108`（`.rules`）与 `PBI-113`（`.fp`），须保持 `.rules` 与 `.fp` 完全独立、`$out` 无尾随换行（防每轮重复注入），提交前校验文件为纯 LF（0 CRLF）并跑独立 `plugin-validator`（Haiku）。
- **细微口径对齐说明（无需新立阻塞问题）**：① §2.2 `PBI-110` AC-1 提到「Product Goal / Sprint Goal 短名按冒号截短」，实际看板仅 `Sprint Goal` 有 `goalShort()` 短名、`Product` 有 `product.name`、`Product Goal` 一向只展示全文无短名槽位，Test 阶段按此真实结构核验；② `scrum/ScrumBoard.html` 被 `.gitignore` 忽略，施工期先在本 worktree 生成并验过 `check.py --render`，收官合入 `main` 后再在主检出刷新；③ 待 PO 审定规模估量后，由 Master 同步回填 `ProductBacklog.md` §3.1 与 `SprintBacklog.md` §2.1 的 `规模` 列，以免 `board_check` 报字段不一致。

- **Master §3 How 审阅结论（2026-12-09，不构成施工授权）**：全文核查通过，无阻塞项；已核实 `git status` 除日志外零源码改动、零提交、无新增 `#` 标题。施工附注 3 点（供 `sprint-29-dev` 获 `go-ahead` 后留意）：① `commitments.sh` `prune()` 清理 `*.rules` 时保持与现有 `*.fp` 200 文件阈值互不干扰；② 文档写明 DSH 侧 `IDEO_SCRUM_RULES` / `config.rules` 在挂载期生效（切换需重载/重启），CC 侧在下一轮 prompt 即生效；③ 写入 `ideo/scrum/sprint-kernel/SKILL.md` 的 `off` 豁免句保持极简（2–3 行内），不膨胀正文。

Go-ahead: 2026-12-09 12:12+08:00 — PO（SeaPawn）授权施工（Increment，覆盖 `PBI-108`、`PBI-110`、`PBI-113`、`PBI-114` 全部 4 条）并连贯推进 Sprint Test（T1–T8 轻测 + 独立 `plugin-validator` Haiku + Master 审阅），**在 Sprint Review 与 Retrospective 之前停下向 PO 汇报**。Git 权限范围：仅允许在 `worktree-sprint-29-hooks-switch-board` 分支本地 commit（逐文件 `git add`，**不含**版本改号、merge 到 `main`、tag、发布或 `git push`）。当时 Sprint Goal 快照：`底线可见、规约可控、看板不失真：补齐日常运转最基础的承诺呈现与开关能力，让 AI 在不撑爆上下文的前提下随时看得见 DoD 底线、按需停用或切换规约层，且看板一眼读清待办含义。` PO 原话：「Go ahead，然后等全部都做完 test，到 review 和 Retrospective 之前向我报告吧。」

## 4. Increment notes

- **阶段放权记录（2026-12-09 12:12+08:00）**：PO 原话：「Go ahead，然后等全部都做完 test，到 review 和 Retrospective 之前向我报告吧。」授权自动连贯执行 Increment → Sprint Test → Master 独立审阅，并在 Review / Retro 前停机汇报。**仍回 PO 的事项**：修改 Product Goal / Sprint Goal、版本改号、merge / tag / 推送发布、取消冲刺、推翻 PO 已说决定，以及逐条过目 `plugins/ideo-scrum/skills/memory/` 的逐字 diff。

## 5. Test
