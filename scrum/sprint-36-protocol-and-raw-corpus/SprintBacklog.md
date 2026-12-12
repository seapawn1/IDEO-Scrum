# Sprint Backlog — Sprint 36 (protocol-and-raw-corpus)

> Started: 2026-12-12 | Branch: sprint-36-protocol-and-raw-corpus | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 36 Developer
> Now: Why 与 What（Refinement）已由 PO 确认收口，已放行进入 ## 3. How（交由 Sprint 36 Developer 估 Size 并自主落盘 How）
> Waiting for PO: 待 Sprint 36 Developer 完成 ## 3. How 后审定并决定 How → Increment 放行

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 协议定型、双插件可真关与个人意志原料成库：定稿精简的角色命令、双端通用只读外部视角与带显式阶段门禁的日志模板，把规约层拆成可真正启停的独立伴生插件骨架，并逐主题深度沉淀持久可溯源的个人方法论原料库，让新流程可立即真机试跑并为下期 Wiki 编译备齐高保真弹药。 |
| --- | --- |

本期纳入 `PBI-116`、`PBI-125` 与自 `PBI-109` 拆出的 `PBI-126`；`PBI-127`（`sprint-kernel/methods/` 建置）由并行单条冲刺 **Sprint 37（`sprint-37-sprint-kernel-methods`）** 独立承接并优先合入 `main`（共用 `memory/details/` 与 `ATTRIBUTION.md`，本期施工／合入前同步 `main`）；`PBI-109`（LLM-Wiki / Knowledge Wiki Schema、编译／Analyzer／Lint 脚本、首次全量编译替换旧规约正文与增量维护闭环）顺延为 **Sprint 38（`sprint-38-wiki-compiler-cutover`）** 在 36、37 合入升级后用新流程真机开跑。三核心内核对规约层零反向引用与全部第三方原典摘录 `0 B` 只读红线不变。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 阶段门禁、轻量 How 与 go-ahead 落点相互打架 | 定稿后的冲刺／IDEO 阶段间显式门禁（默认 PO 拍板、明确授权后 Master 代理）、够开工即止的 `How` 与 `go-ahead` 落点，在 3 命令、3 模板与过渡规约中是否口径一致，既不滑向瀑布详设也不削弱关键拦截？ |
| 拆双插件后跨插件唤起、链接或双端真开关失效 | 在 CC 禁用独立伴生插件后，规约层是否从 `/` 菜单与模型技能表彻底消失；启用时跨插件唤起、DSH `Config` schema 挂载期真卸载、承诺／护栏／风险注入与 `check_dsh.mjs` 是否全链路通过？ |
| stakeholder 下沉只读 Agent 后双端失衡或丢角色卡约束 | CC 只读 `stakeholder` Agent 与 DSH 对等配置是否均强制新鲜上下文且禁改源码，调用时强制带入 `ProductBacklog.md §2.1` 角色卡（优先项目专用卡），并守住 Sprint Review 仅由 PO／SM 唤起？ |
| raw 原料库混入发布包或沦为杂乱转录 | 持久 `raw/` 原料目录是否排除在双端发布包外、按主题结构化分篇且保留 PO 原始判断与出处，可供下期 LLM-Wiki 编译直接消费而不丢真意？ |

开期授权（`2026-12-12T09:22:08+08:00[Asia/Shanghai]`）：PO SeaPawn 确认双期切分与 `PBI-126` 拆分，定案上述 `§1.1 Sprint Goal` 与 `§1.2` 4 条风险，授权提交 `ProductBacklog.md`（`cec329b`，不提交 `scrum/documents/feedback/`）并在独立工作树启动 Sprint 36 Developer（`po-as-developer` 结对模式，Refinement 前召齐角色）；**未授权** `How`、施工、合并、打标或推送。定标当时 `§1.1` Sprint Goal 快照：「协议定型、双插件可真关与个人意志原料成库：定稿精简的角色命令、双端通用只读外部视角与带显式阶段门禁的日志模板，把规约层拆成可真正启停的独立伴生插件骨架，并逐主题深度沉淀持久可溯源的个人方法论原料库，让新流程可立即真机试跑并为下期 Wiki 编译备齐高保真弹药。」

## 2. What

<!-- 本期试用 PO 2026-12-12 构想：What 阶段收敛为单节 Refinement（不含 Map 与 HMW；Map 与挂在 Map 上的 HMW 移入 ## 3. How 由 Developer 按 Scrum 自主权落盘，待本期 PBI-126 正式定稿模板并同步 check.py 抽取锚点）。 -->

### Refinement

按 **Scrum 原典 Refinement（SGEP v2026.1）** 在本节定清选中条目（Forecast）、条目级 **Outcome Criteria（价值意图）** 与 **Acceptance Criteria（可验收标准）**、跨条目依赖、已定协议口径、留给 Developer 的技术权衡边界、范围红线，以及 DoD 与正式 Test 通过线。条目 **`Size`（依 SGEP 专属 Developer 评估）** 由 Developer 接手 `## 3. How` 时补填并复核范围无歧义；**不在本节预写 `Map`、`HMW` 或 `How` 实现方案**（按 SGEP，条目与 AC 在施工中如遇新认知可与 PO 共同演进）。

#### 本期选中条目、Outcome Criteria 与 Acceptance Criteria（Forecast，来源 `../ProductBacklog.md` `§3.1`）

| PBI | 主题 | Size（待 Dev 估） | Outcome Criteria（价值意图） | Acceptance Criteria（条目级产出标准，不重复产品级 DoD） |
| --- | --- | --- | --- | --- |
| `PBI-116` | 全过程角色与 SuperAgent 编排约束（3 命令终态定稿） | 待估 | 日常多会话协作按 3 条极简命令即可守清职责边界、免闭门二传失真，关闭规约层时依然能跑通基本协作 | 主插件角色命令收敛为 `scrum-master`、`developer`、`supporter` 3 个并按 SuperAgent 薄核思路定稿（清晰边界、原始引用短便签派单、不可变授权、超范围退单、Master 护上下文、有独立 Dev 时 Refinement 前召齐角色且解耦 worktree 限制）；关闭伴生规约插件时 3 命令仍可维持最小闭环运作 |
| `PBI-125` | 规约层双端真开关（独立伴生插件骨架）与通用只读 Stakeholder Agent | 待估 | 用户在双宿主桌面端可一键真正关闭个人规约层（不留菜单／上下文噪声），外部视角审阅的隔离与只读要求从口述升级为宿主硬约束 | 依托 `.claude-plugin/marketplace.json` 拆出独立伴生插件（暂定名 `ideo-scrum-wiki`），CC 禁用后从 `/` 菜单与模型技能列表彻底零残留，启用时跨插件唤起可用（本期平移过渡旧规约并消解硬冲突，正式 Wiki 正文留 Sprint 37 `PBI-109`）；DSH `dsh/index.js` 补导出 `export const Config` schema 实现挂载期真卸载；双端落地通用只读 `stakeholder` Agent（CC `agents/stakeholder.md` + DSH 对等可配方案，新鲜上下文、禁写／禁 `Bash`／禁再委派、调用时带入 `ProductBacklog.md §2.1` 角色卡且优先项目专用卡、Sprint Review 仅 PO／SM 唤起） |
| `PBI-126` | 3 模板与阶段门禁定型、`scrum/` 目录架构定案及持久 `wiki-raw/` 原料库采集 | 待估 | 新模板与阶段门禁可立即升级用于 Sprint 37 真机试跑（不滑向瀑布详设、权责清晰），且高保真个人方法论原料库成体系落盘，让下期 Wiki 编译有据可循 | 3 份日志模板终态定稿（收敛轻量 `How` 口径、冲刺与 IDEO 日志阶段间显式门禁默认 PO／书面授权后 Master 代理、门禁落点裁决，同步校准 `departures` 与 `scripts/board_check/check.py` 抽取锚点）；定案完整 `scrum/` 目录架构；PO 与 Developer 逐主题深聊沉淀结构化、带出处的持久 `wiki-raw/` 原料库，且严格排除在双端发布包外 |

#### 跨条目依赖顺序（供 Refinement 排定次序参考）

- **`PBI-125`（双插件拆包契约 + `stakeholder` 下沉只读 Agent）** → 决定 `PBI-116` 3 命令如何弱耦合调用伴生插件与外部视角 Agent，以及过渡旧规约的跨插件引用写法。
- **`PBI-126`（3 模板骨架 + 阶段门禁 + `scrum/` 目录架构）** → 决定 `PBI-116` 3 命令引用的阶段流转口径与 `scripts/board_check/check.py` 新锚点，同时也构成 `wiki-raw/` 原料库的核心主题之一。
- **`wiki-raw/` 逐主题深度采集（`PBI-126`）** → 可与工程骨架改造错峰或承接协议定案后展开，但须确保最终原料与已定稿的 3 命令／只读 Agent／3 模板口径一致。

#### 范围边界与只读红线

- **明确不在本期**：`PBI-127`（`sprint-kernel/methods/` 建置 → 并行 **Sprint 37** 独立处理并优先合入 `main`）、`PBI-109`（LLM-Wiki / Knowledge Wiki Schema、编译／Analyzer／Lint 脚本、首次全量编译替换旧规约正文与增量维护闭环 → **Sprint 38**）、`PBI-100 / 111 / 124`（→ 以后）；主检出 `scrum/documents/feedback/` 中待处理的 solo+AI 冲刺切分反馈暂不入库（后续由 PO 决定是否收编进 `wiki-raw/`）。
- **只读 `0 B` 与架构红线**：
  1. 全部第三方原典摘录（38 篇 Stanford d.school Bootleg `Cleaned Transcription`、5 篇 `modes/*.md`、SG2020 与 SGEP 2026.1 摘录含 `sprint-kernel` 内联 `Sprint Backlog`）保持 **`0 B` 改动**。
  2. 三核心内核（`skills/{ideo-kernel,scrum-kernel,sprint-kernel}/` 及 `dsh/chunks.js` 短描述）继续保持 `memory / wiki / rules-layer` **零反向引用**（守住 Sprint 35 单向依赖解耦）。
  3. 未经 PO 直接授权，不改版本号（保持 `0.8.2`）、不改 `AGENTS.md` / `CLAUDE.md`、不执行 `merge` / `tag` / `release` / `push`。

#### 本期已定口径与交由 Developer 在 `How` 自主提案的技术输入

- **已定口径（PO 拍板，不再卡住 `What`）**：
  1. **模板精简结构（`PBI-126`）**：`SprintBacklog.md` 的 `## 2. What` 收敛为单节 `Refinement`（删原 `§2.1 Map`）；`Map` 与挂在 `Map` 上的 `HMW`（不再挂 PBI）迁入 `## 3. How` 由 Developer 自主落盘；`## 3. How` 去掉旧 `| # | Work item | Output | Done when |` 固定表，回归「够开工即止」轻量方案（执行中可修订，高不确定先小原型探路）。
  2. **阶段门禁与 `Go-ahead` 统一（`PBI-126`）**：冲刺与 IDEO 日志阶段间增设显式门禁（产品日志不设；默认须 PO 同意，仅在 PO 明确书面授权后可由 Master 代理并留据）；统一阶段门禁与 `Go-ahead` 落点（不再互相打架）并同步校准 `departures`。
  3. **3 命令薄核与只读 `stakeholder` Agent（`PBI-116` / `PBI-125`）**：角色命令收敛为 `scrum-master`、`developer`、`supporter` 3 个（按 SuperAgent 薄核纪律定稿，关闭伴生插件时配合三核心内核、3 模板与承诺注入维持最小闭环）；`stakeholder` 下沉双端通用只读 Agent（新鲜上下文、禁写／禁 `Bash`／禁再委派，调用时带入 `ProductBacklog.md §2.1` 角色卡且优先项目专用卡，Sprint Review 仅 PO／SM 唤起）。
  4. **双插件真开关与 `wiki-raw/`（`PBI-125` / `PBI-126`）**：拆出独立伴生插件骨架（暂定名 `ideo-scrum-wiki`，本期迁入过渡旧规约并消解硬冲突，CC 禁用零残留；DSH 补 `export const Config` schema 挂载期真卸载）；仓根建持久 `wiki-raw/`（严禁入双端发布包），由 PO 与 Developer 在 `Increment` 逐主题深聊沉淀。
- **交由 Developer 在 `## 3. How` 自主提案的技术输入**（需与 PO 确认取舍的命名或细项在 `How` 一并列明）：
  1. CC 伴生插件跨插件资源／技能引用写法、伴生技能命名与 `commitments.sh` 中 `IDEO_SCRUM_RULES` 去留权衡（`PBI-125`）。
  2. DSH `dsh/index.js` Cordis `export const Config` schema、双端正文共用与 `package.json` `files` 白名单、DSH 对等只读 `stakeholder` Agent 注册／配置形态及 `scripts/check_dsh.mjs` 校验改造（`PBI-125`）。
  3. `scripts/board_check/check.py` 适配新版 `## 2. What` 的 PBI 抽取新锚点与用例（`PBI-126`）。
  4. 仓根 `wiki-raw/` 分篇命名、出处元信息规范与逐主题深聊采集清单草案（`PBI-126`），以及 `PBI-116 / 125 / 126` 的 `Size` 评估。
  5. 并行同步注意：与并行 Sprint 37（`PBI-127`）共用 `skills/memory/details/{sprint,refinement,product-log,goal-fixed}.md`、`ATTRIBUTION.md`（及潜在 `scripts/check_dsh.mjs`），Sprint 37 优先合入 `main`，`How` 需规划好同步 `main` 的时机。

#### DoD 链接、核验重点与正式 `Sprint Test` 通过线

- **DoD 基线**：完整适用 `../ProductBacklog.md`（`§1.3` Definition of Done，不弱化任何标准）。因 PO 亲自下场结对，**正式 `## 5. Test` 须由非施工者（SM 主审 + `plugin-dev:plugin-validator` 显式派发 `model: haiku` + 独立只读复核子代理）独立执行**。
- **必须新鲜证据的门禁通过线**：
  1. `claude plugin validate --strict`（主插件与新伴生插件均 PASS）；`plugin-dev:plugin-validator`（`model: haiku`，0 阻塞 / 0 警告）。
  2. `node --test scripts/check_dsh.mjs` 全绿（覆盖新双端路径、`Config` schema、3 命令 + 只读 `stakeholder` 方案、SGEP 内联摘录逐字节一致、`< 8,192` cp 分片与 ≤500/1024 描述预算）。
  3. `npm pack --dry-run --json --ignore-scripts` 核实双端必需文件完整入包且 `wiki-raw/` 严格排除在发布包外。
  4. `python -X utf8 -I scripts/check_docs.py`（0 错）与 `--selftest` 全绿；`python -X utf8 -I scripts/board_check/check.py selftest` 全绿（含新模板 PBI 抽取锚点用例）；`python -X utf8 -I scripts/stranger_test/driver.py selftest` 通过。
  5. `sh -n plugins/ideo-scrum/hooks/commitments.sh` 与双端 hook 同构验证（含 `Product` / `Product Goal` / `§1.3` 护栏 / 单冲刺 `Sprint Goal` 与 `§1.2` 本期风险）。
  6. 真开关实证：CC 侧禁用伴生插件后 `/` 菜单与模型技能表零残留、启用后跨插件可唤起；DSH `Config` schema 挂载期启停可核验。
  7. 红线与卫生：全部第三方只读原文 `0 B` diff、三核心内核 `memory | wiki | rules-layer` `0` 命中、退役词 `0` 回流、全量新增 diff 脱敏扫描 `0` 命中、UTF-8 无 BOM 全 LF。
- **Outcome Done 与风险回标口径**：`ProductBacklog.md §1.3` 的 4 条 `Outcome Done` 属跨项目长期使用信号，本 Test 诚实记为「尚未观察」（不阻断本次 Test）；`§1.2` 的 4 条风险须逐条回标 `是 / 否 / 尚未观察` 且均不得为「否」。

`What → How` 阶段门放行记录（`2026-12-12T09:55:39+08:00[Asia/Shanghai]`）：PO SeaPawn 审定 `## 2. What`（Refinement）补齐 3 处口径后显式结束 `What` 并放行进入 **`## 3. How`**，授权交由 Sprint 36 Developer 评估 `PBI-116 / 125 / 126` `Size`、复核范围并自主落盘 `## 3. How`（仅授权修改并提交本冲刺日志 `SprintBacklog.md`；**未授权** `Increment` 源码施工、合并、打标或推送）。放行当时 `§1.1` Sprint Goal 快照：「协议定型、双插件可真关与个人意志原料成库：定稿精简的角色命令、双端通用只读外部视角与带显式阶段门禁的日志模板，把规约层拆成可真正启停的独立伴生插件骨架，并逐主题深度沉淀持久可溯源的个人方法论原料库，让新流程可立即真机试跑并为下期 Wiki 编译备齐高保真弹药。」

## 3. How

<!-- 已由 PO 于 2026-12-12T09:55:39+08:00[Asia/Shanghai] 放行进入 How，由 Sprint 36 Developer 按 Scrum「够开工即止」与 Developer 自主性要求落盘：
     - 本期不再沿用旧模板的 `# | Work item | Output | Done when` 固定表；
     - `Map` 与 `HMW` 归入本节（`HMW` 挂在 `Map` 节点／脉络上，不再挂 PBI），结合关键技术取舍、并行 Sprint 37 同步点与够开工的首批行动拆解即可（执行中可随认知修订）；
     - 补填 `## 2. What` Forecast 表的 3 条 PBI `Size`，若有不清或可行性风险一并标注；完成后停在 `How → Increment` 门禁等待 PO 拍板。 -->

## 4. Increment

<!-- 施工期间运行记录、认知修订、跨会话交接状态与阶段门决策。 -->

## 5. Test

<!-- 正式独立核验、Output Done 与 AC 证据、Outcome 信号、§1.2 风险回标与收官决定。 -->
