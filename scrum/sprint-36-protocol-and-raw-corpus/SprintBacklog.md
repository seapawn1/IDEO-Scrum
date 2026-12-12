# Sprint Backlog — Sprint 36 (protocol-and-raw-corpus)

> Started: 2026-12-12 | Branch: sprint-36-protocol-and-raw-corpus | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 36 Developer
> Now: ## 3. How 已由 Sprint 36 Developer 落盘（含 Forecast Size 评估、Map+HMW、关键技术方案取舍与首批行动），停在 How → Increment 阶段门禁待 PO 审定放行
> Waiting for PO: 审定 ## 3. How 方案与 3 项关键取舍（伴生技能名 wiki、统一阶段门行取代独立 Go-ahead、wiki-raw/ 7 篇深聊主题清单），并决定 How → Increment 放行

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

| PBI | 主题 | Size（Dev 估） | Outcome Criteria（价值意图） | Acceptance Criteria（条目级产出标准，不重复产品级 DoD） |
| --- | --- | --- | --- | --- |
| `PBI-116` | 全过程角色与 SuperAgent 编排约束（3 命令终态定稿） | M | 日常多会话协作按 3 条极简命令即可守清职责边界、免闭门二传失真，关闭规约层时依然能跑通基本协作 | 主插件角色命令收敛为 `scrum-master`、`developer`、`supporter` 3 个并按 SuperAgent 薄核思路定稿（清晰边界、原始引用短便签派单、不可变授权、超范围退单、Master 护上下文、有独立 Dev 时 Refinement 前召齐角色且解耦 worktree 限制）；关闭伴生规约插件时 3 命令仍可维持最小闭环运作 |
| `PBI-125` | 规约层双端真开关（独立伴生插件骨架）与通用只读 Stakeholder Agent | M | 用户在双宿主桌面端可一键真正关闭个人规约层（不留菜单／上下文噪声），外部视角审阅的隔离与只读要求从口述升级为宿主硬约束 | 依托 `.claude-plugin/marketplace.json` 拆出独立伴生插件（暂定名 `ideo-scrum-wiki`），CC 禁用后从 `/` 菜单与模型技能列表彻底零残留，启用时跨插件唤起可用（本期平移过渡旧规约并消解硬冲突，正式 Wiki 正文留 Sprint 37 `PBI-109`）；DSH `dsh/index.js` 补导出 `export const Config` schema 实现挂载期真卸载；双端落地通用只读 `stakeholder` Agent（CC `agents/stakeholder.md` + DSH 对等可配方案，新鲜上下文、禁写／禁 `Bash`／禁再委派、调用时带入 `ProductBacklog.md §2.1` 角色卡且优先项目专用卡、Sprint Review 仅 PO／SM 唤起） |
| `PBI-126` | 3 模板与阶段门禁定型、`scrum/` 目录架构定案及持久 `wiki-raw/` 原料库采集 | L | 新模板与阶段门禁可立即升级用于 Sprint 37 真机试跑（不滑向瀑布详设、权责清晰），且高保真个人方法论原料库成体系落盘，让下期 Wiki 编译有据可循 | 3 份日志模板终态定稿（收敛轻量 `How` 口径、冲刺与 IDEO 日志阶段间显式门禁默认 PO／书面授权后 Master 代理、门禁落点裁决，同步校准 `departures` 与 `scripts/board_check/check.py` 抽取锚点）；定案完整 `scrum/` 目录架构；PO 与 Developer 逐主题深聊沉淀结构化、带出处的持久 `wiki-raw/` 原料库，且严格排除在双端发布包外 |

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

<!-- 本节采用新版轻量 How 结构：不再设旧模板的 `# | Work item | Output | Done when` 固定表；由 Developer 绘出目标态 Map 与挂在 Map 节点／脉络上的 HMW，定清核心技术取舍、并行冲刺同步点与够开工的首批行动拆解（施工中可随新认知演进）。 -->

### 范围复核与 `Size` 评估

- **范围与容量复核（无异议、不退单）**：`## 2. What` 中 4 项协议大方向已全部由 PO 拍板，且 `PBI-127`（并行 Sprint 37）与 `PBI-109`（Sprint 38 Wiki 编译器与全量编译）已切离本期，边界清晰无歧义。
- **Forecast `Size` 评估**：
  - `PBI-116` = **`M`**：3 个角色命令按 SuperAgent 薄核重写、移除第 4 命令并同步双端角色注册与公开文档引用，范围收敛。
  - `PBI-125` = **`M`**：`.claude-plugin/marketplace.json` 双插件拆分、过渡规约迁入伴生插件与去跨插件死链、DSH `export const Config` 挂载期真卸载、双端同源只读 `stakeholder` Agent 及 `check_dsh.mjs` 适配，涉及多处清单与宿主契约但无需重写规约正文。
  - `PBI-126` = **`L`**：含 3 模板 + 统一阶段门禁 + `departures` + `board_check/check.py` 新抽取锚点 + `scrum/` 目录架构定案，以及 `po-as-developer` 逐主题深度采集仓根 `wiki-raw/` 原料库；工程部分轻量可快收，主要容量留给与 PO 的高保真逐篇深聊，`M + M + L` 在当前结对模式下容量匹配、不过载。

### Target-State Map & HMW（挂接于 Map 节点／脉络）

```mermaid
flowchart TD
    PO(["PO（人：价值方向与阶段门最终裁决）"])
    HOST["双端宿主（Claude Code 双插件市场 / DSH Bundle + Config）"]

    M1["M1. 宿主真开关启停：主插件 ideo-scrum 常驻，伴生规约插件按需启停且关闭零残留"]
    M2["M2. 召唤 3 角色薄核命令（SM / Dev / Supporter）：加载三核心内核与已启用的伴生规约"]
    M3["M3. 维护产品日志（无阶段门禁）：双端自动注入承诺、DoD 护栏与单冲刺风险"]
    M4["M4. 推进冲刺与多步 IDEO 日志：每章收尾经统一显式阶段门（默认 PO，书面移交后 SM 代理）"]
    M5["M5. What 单节精化定范围与 AC；How 由 Dev 绘 Map+HMW 并出够开工的轻量方案"]
    M6["M6. Increment 施工与低保真原型探路；按需唤起新鲜只读 Stakeholder Agent 拿角色卡外部视角"]
    M7["M7. 独立 Test / Review / Retro 收官归档；无状态看板按新锚点从 scrum/ 活日志同步态势"]
    M8["M8. PO 与 Dev 逐主题深聊沉淀带出处的仓根 wiki-raw/ 不可变原料库（双端打包物理排除）"]
    OUT(["新协议可立即升级真机试跑，并为 Sprint 38 Wiki 编译备齐高保真原料"])

    PO --> HOST --> M1 --> M2 --> M3 --> M4
    M4 --> M5 --> M6 --> M7 --> OUT
    M6 -. "按需开或回 IDEO 模式（同样受阶段门约束）" .-> M4
    PO --> M8 --> OUT
    M4 -. "协议与实战经验反哺" .-> M8
```

| Map 节点／脉络 | HMW（面向方案空间的开放问题，不绑定 PBI） |
| --- | --- |
| `M1 → M2`（伴生规约启停与角色入口衔接） | 我们如何让规约层在双端关闭时从菜单、技能表与上下文中彻底消失，同时让 3 个薄核角色命令无需报错即可靠三核心内核与模板独立跑通最小闭环？ |
| `M4 → M5`（统一显式阶段门与够开工的 `How`） | 我们如何在冲刺与 IDEO 日志的阶段切换处保持明确的授权拦截（默认 PO、书面授权后 SM 代理），又不把 `How` 与放行机制异化成死板的瀑布详设审批？ |
| `M6`（外部视角从口述守则升为宿主硬约束） | 我们如何在 CC 与 DSH 双端共用同一份外部视角定义，由宿主硬性保证每次审阅均为新鲜上下文、严禁改源码／跑 Shell／再委派，且强制绑定项目角色卡？ |
| `M5 → M7`（单节自由精化与看板确定性抽取） | 我们如何让 `What` 保持贴合 Scrum 原典的自由精化表达（不强塞冗余映射表），同时让看板校验脚本依然能无歧义、向后兼容地提取本期选中条目？ |
| `M8`（个人意志原料高保真沉淀与零发布污染） | 我们如何把与 PO 的逐主题口述判断沉淀为结构统一、出处可核查且永不混入双端发布包的持久原料，让下期 Wiki 编译不丢真意也不洗成套话？ |

### 核心技术方案与关键取舍

#### 1. 统一阶段门禁、轻量 `How`、3 命令薄核与 `scrum/` 目录架构（`PBI-116` / `PBI-126`）

- **显式阶段门禁与取消独立 `Go-ahead:` 行（消除两套机制打架）**：
  - **统一格式**：`sprint-backlog-template.md`（5 章：`Why / What / How / Increment / Test`）与 `ideo-backlog-template.md`（5 模式章：`Empathize / Define / Ideate / Prototype / Test`，允许非线性跳入／回退，仅在实际执行的章节收尾处落门禁）统一在章末落一行显式门禁记录：
    - 英文：`Gate (<Stage> → <Next / Close>): <Pending, or timestamp + PO decision (or SM under written handover <ref>) + authorized scope>`
    - 中文：`阶段门（<当前章> → <下一章／收官>）：<Pending，或时间戳 + PO 决定（或 SM 依书面移交 <出处> 代理）+ 授权范围>`
    - `product-backlog-template.md` 不设阶段门禁。
  - **收口 `Go-ahead`**：删除 `sprint-backlog-template.md` `## 3. How` 末尾单独的 `Go-ahead:` 行，将其完全并入 `Gate (How → Increment)`（在该门禁记录中一并写明本次施工的 git 授权边界，如仅本地 commit、不含 merge/tag/push）。同步更新伴生规约 `details/gates.md`、`details/sprint.md`、`details/ideo-ending.md` 及 `details/departures.md` 第 3 条（连同 `README.md` / `README.zh-CN.md` 的 `How it differs` 逐字镜像表，保 `check_docs.py` 通过；`docs/glossary.md` 保留 `go-ahead` 与 `the Map` 词条名以满足 35 词白名单，仅更新释义指向 `How → Increment` 阶段门与 `## 3. How`）。
- **轻量 `How` 模板定型**：
  - `sprint-backlog-template.md` 的 `## 2. What` 收敛为单节 `### Refinement`（头部提示给出轻量选中 PBI 锚点 + 自由精化范围、AC、DoD 链接与核验重点、章末 `Gate (What → How)`）。
  - `## 3. How` 去掉固定 4 列工作项表，改为三块轻量骨架提示：① 目标态 `Map`（`flowchart TD`）与挂在 `Map` 节点／脉络上的 `HMW` 表（`| Map node / flow | HMW |`，不再挂 PBI；简单单路径小冲刺允许按需从简）；② 关键方案取舍与高不确定处的低保真原型探路点；③ 够开工的首批行动拆解（执行中可随认知动态调整）与章末 `Gate (How → Increment)`。同步更新原创 MIT 方法 `skills/ideo-kernel/methods/sprint-map.md`（`≤ 50` LF 行，零规约层反向引用）与 `how-might-we-questions.md` 的 `Use Before / Use Notes`（不动 `Cleaned Transcription` `0 B`）。
- **3 命令按 SuperAgent 薄核定稿（关规约层仍可独立闭环）**：
  - 主插件 `plugins/ideo-scrum/commands/` 收敛为 `scrum-master.md`、`developer.md`、`supporter.md`（移除 `commands/stakeholder.md`），参照 `dsh-superagent-prototype` 收紧为薄核结构：
    - `scrum-master`（对齐 Orchestrator）：守流程、日志与阶段门，默认任过程与 DoD 独立核验人；**严护主上下文**（不写源码、不做大段多轮外部检索或全仓源码通读，调研交 Dev／子代理，外部视角交只读 `stakeholder` Agent）；**原始引用 + `≤ 30` 词短便签派单**（不替 Dev 编造实现计划或检查清单）；**不可变书面移交**（仅在 PO 书面移交覆盖的具体决策内代理并留据，审阅权不等于过门权）；**Refinement 前召齐与 worktree 解耦**（有独立 Dev 时进 `What` 前召齐 PO+SM+Dev，工作树由写代码的 Dev 持有；无独立 Dev 时免重仪式；并行小冲刺守 WIP 护栏）。
    - `developer`（对齐 Worker）：自主负责 `How`（`Map + HMW`、多路线隔离发散后与 PO 碰撞品味、够开工计划）、一次性低保真原型探路（严禁入正式增量）、`Increment` 运行交接记录与交付质量；对超出当前 Sprint 承诺／授权范围或过载的需求执行**显式退单（handback）**交 SM／PO 裁决，绝不私自扩范围或隐瞒阻塞；施工中可唤起只读 `stakeholder` Agent 拿形成性反馈，Sprint Review 禁自评。
    - `supporter`（常驻无决策支持）：仅承接不碰源码、不含价值／过程判断的常驻事务（按已敲定结论整理产品日志、刷新看板、汇总日志、归集 `Waiting for PO` 并附时间出处逐字转达 `PO (via Supporter)`），范围／条目／阶段门决定一律交 SM 记录。
  - **关规约层最小闭环**：3 命令内直接写明核心内核加载顺序、模板相对定位与阶段门／DoD 底线，不硬编码裸 `Memory` 规则名作前置死锁；伴生规约未启用时仅静默跳过规约技能，协作不断链。
- **`scrum/` 完整目录架构定案**：
  - 厘清 4 层职责并在伴生规约 `details/folders.md`、`ProductBacklog.md §2.2` 与 `wiki-raw/` 统一口径：① `scrum/ProductBacklog.md`（唯一产品级活账本与唯一 PBI 状态源）；② `scrum/ScrumBoard.html`（纯派生无状态离线视图）；③ `scrum/sprint-NN-<suffix>/SprintBacklog.md` 与 `scrum/ideo-<suffix>/IdeoBacklog.md`（执行期活工作夹，原型在冲刺收官前清理，测试证据留存）；④ `scrum/documents/{sprint,ideo,feedback}/`（已归档历史冲刺日志、已归档 IDEO 日志与测试证据、跨项目一次性反馈收件箱）——与仓根跨项目方法论不可变原料库 `wiki-raw/` 严格正交分离。

#### 2. CC 独立伴生插件骨架、跨插件引用与 `IDEO_SCRUM_RULES` 收口（`PBI-125` 技术输入 ①）

- **双插件清单与一步到位命名（推荐 `ideo-scrum-wiki` + 技能名 `wiki`）**：
  - `.claude-plugin/marketplace.json` 登记两个独立插件：`ideo-scrum`（`./plugins/ideo-scrum`）与 `ideo-scrum-wiki`（`./plugins/ideo-scrum-wiki`，配独立 `.claude-plugin/plugin.json` 与图标／说明，版本同为 `0.8.2`）。
  - **技能命名取舍**：推荐伴生技能目录一步到位定为 `plugins/ideo-scrum-wiki/skills/wiki/SKILL.md`（`name: wiki`，CC 全限定名 `ideo-scrum-wiki:wiki`，DSH 技能名 `wiki`）。本期装入消解硬冲突后的过渡规约并在开篇标明「Sprint 36 过渡规约（待 Sprint 38 `PBI-109` 替换为编译版互链 Wiki）」，避免 Sprint 36 用 `memory`、Sprint 38 再二次破坏性改名。
- **跨插件相对路径断链根治**：
  - 因 CC 缓存将两插件安装在平级独立版本目录，伴生插件内所有原指向主插件的 `../../template/*`、`../../board/*`、`../ideo-kernel/*`、`../scrum-kernel/*`、`../sprint-kernel/*` Markdown 相对文件链接全部改为**组件标识文字引用**（如 `` `ideo-scrum:ideo-kernel` (`methods/sprint-map.md`) ``、`` `ideo-scrum` `template/sprint-backlog-template.md` ``），仅对伴生插件内部 `details/*.md` 保留相对链接；同步将 `scripts/check_docs.py` 的 `DEPARTURES_FILE` 更新至 `plugins/ideo-scrum-wiki/skills/wiki/details/departures.md`。
- **3 命令弱耦合唤起与 `commitments.sh` `IDEO_SCRUM_RULES` 去留权衡**：
  - 3 命令加载完核心内核后写明：若当前会话可用技能中存在 `ideo-scrum-wiki:wiki`（且上下文未标记 `ideo-scrum rules-layer: off`），调用 `Skill` 加载之；若伴生插件已在 CC 中禁用（不在技能表），视为规约层关闭直接跳过，不报错、不直读文件。CC 禁用 `ideo-scrum-wiki` 后，`/` 菜单与模型技能列表 **100% 零残留**。
  - **`commitments.sh` 取舍**：移除主插件内探测 `skills/wiki/SKILL.md` 是否存在的跨插件文件检查（插件分目录缓存后必失真）与复杂的 `.rules` 会话恢复状态机；**仅保留极简 `IDEO_SCRUM_RULES=off` 单向环境变量注入**（默认未设时零输出，全由 CC 插件启停原生决定；仅在无头对照测试临时注入 `IDEO_SCRUM_RULES=off` 时输出一行跳过提示，免去测试改用户全局插件开关）。

#### 3. DSH `export const Config` 真卸载、打包白名单与双端同源只读 `stakeholder` Agent（`PBI-125` 技术输入 ②）

- **DSH `export const Config` 与挂载期真卸载（基于本机 DSH `0.2.3-alpha.4` 源码核实）**：
  - 经核查 `@deepseek-ai/dsh-settings/src/schema.ts`，DSH 识别 `@deepseek-ai/schemastery` schema 实例，且**非 `.volatile()` 的普通配置字段在经 `configEditor` 或 profile patch 更新时会自动触发插件重挂载（重新执行 `apply(ctx, config)`）**，天然达成挂载期真卸载。
  - 为同时满足 DSH 运行时与本仓无 `node_modules` 的 `node --test scripts/check_dsh.mjs`，`dsh/index.js` 采用顶层 `await import('@deepseek-ai/schemastery').catch(...)` 动态加载宿主 Schemastery（纯 Node 单测环境回退到具备相同 callable 校验、`type: 'object'`、`dict`、`meta` 与 `.toJSON()` 契约的轻量同构 Schema 构造器），导出 `export const Config`：`rules` 枚举为 `'wiki' | 'memory' | 'off'`，默认 `'wiki'`（`'memory'` 作为向后兼容别名指向同一伴生规约目录 `../plugins/ideo-scrum-wiki/skills/wiki/`；`'off'` 在 `apply()` 中完全不注册、不预载规约技能）。
- **`package.json` `files` 白名单**：
  - 更新为包含 `"plugins/ideo-scrum/agents/"` 与 `"plugins/ideo-scrum-wiki/skills/"`（移除旧 `plugins/ideo-scrum/skills/memory/` 后仍由 `plugins/ideo-scrum/skills/` 覆盖三核心内核），**绝不列入 `wiki-raw/`**，由 `npm pack --dry-run` 门禁硬核验。
- **双端同源通用只读 `stakeholder` Agent 架构**：
  - **单一真源**：`plugins/ideo-scrum/agents/stakeholder.md`（同时同步刷新本仓自用的 `.claude/agents/{veteran-user,first-time-user,public-reader}.md` 补齐 `disallowedTools` 与新伴生技能名弱耦合）。
  - **CC 侧**：`plugins/ideo-scrum/agents/stakeholder.md` frontmatter 声明 `name: stakeholder`、`tools: Read, Grep, Glob, Skill`、`disallowedTools: Write, Edit, NotebookEdit, Bash, Agent`——由宿主硬性隔离新上下文、禁写／禁改／禁 `Bash`／禁再派子代理，保留 `Skill` 加载 `ideo-kernel`、`scrum-kernel` 与可选伴生规约；正文强制核验召唤方传入的 `ProductBacklog.md §2.1` 角色卡（提示召唤方：若项目配了专用角色卡 Agent／Preset 则优先用专用卡，通用 `stakeholder` 承接表内任意行；无角色卡即停下追问；Sprint Review 若由施工 Developer 唤起则首句拒出正式评审）。
  - **DSH 侧（不覆盖脆弱的 `preset-standard`）**：经核查 `@deepseek-ai/dsh-agent-preset` 与 `@deepseek-ai/dsh-tool-subagent/src/index.ts`，在根 `cordis.patch.yml` 插入两条声明：
    1. `id: preset-stakeholder`（`@deepseek-ai/dsh-agent-preset`，`id: stakeholder`）：仅挂载 `@deepseek-ai/dsh-persona`（通过 `!!js` 直接读取本包 `plugins/ideo-scrum/agents/stakeholder.md` 去 frontmatter 后的正文，**双端零重复维护**）、`@deepseek-ai/dsh-time-context`、`@deepseek-ai/dsh-tool-fs`（`read: true, readImage: true, write: false, edit: false`）、`@deepseek-ai/dsh-tool-fs-search`、`@deepseek-ai/dsh-tool-skill`——物理不挂任何 Shell、写工具与 `workflow`。
    2. `id: ideo-scrum-tool-stakeholder`（`@deepseek-ai/dsh-tool-subagent`，`provider: spawn`、`toolName: stakeholder`、`agentPreset: stakeholder`、`maxDepth: 1`、`modelSelection: true`）：向标准会话暴露 `stakeholder` 委派工具，每次在 `spawn` 后端拉起无历史的新鲜只读子代理，并以 `maxDepth: 1`（配合 `dsh/index.js` 对 `stakeholder` 子会话的 `tools.restrict(['stakeholder'])`）硬禁再委派。
    - *高不确定处低保真原型探路*：`Increment` 起步先在隔离临时 DSH profile 跑一次挂载冒烟核实 Host 层 `tool-subagent` + `preset-stakeholder` 组合；若 Host 作用域存在边界限制，立即切备选方案——由 `dsh/index.js` 注入 `tools` 与 `subagents` 服务直接注册同名只读委派工具 `stakeholder`。
  - **`scripts/check_dsh.mjs` 升级**：角色命令列表收敛为 `['scrum-master', 'developer', 'supporter']`（断言 `stakeholder` 不在 `/` 命令中），新增 `Config` schema 校验、`rules: "off" / "wiki" / "memory"` 挂载与卸载断言、`cordis.patch.yml` 只读 `preset-stakeholder` 工具集与单源正文一致性测试。

#### 4. `scripts/board_check/check.py` 新版 `What` PBI 抽取锚点（`PBI-126` 技术输入 ③）

- **解析核实**：`commitments.sh` 与 `dsh/commitments.js` 仅读第 1 章，零影响；`check.py` 的 `work_item_table()` 在 `## 3.` 无旧 4 列工作项表时本就合法返回 `blocks: []`，无需强塞工作项表。
- **`sprint_selected_items()` 双模新锚点（100% 向后兼容）**：将扫描范围从死绑 `### 2.1` 扩展至整个 `## 2.` 章（至下一 `## ` 章标题止，跳过代码块）：
  1. **表格优先**：取 `## 2.` 内第一张含 `PBI` 列（大小写不敏感，如本期 Forecast 表 `| PBI | 主题 | Size | ... |` 及历史日志 `| HMW | PBI |`）的合法表格，按首次出现顺序切分多号、去重、跳过纯破折号并对未登记 `NEW` 报非阻塞 warning；
  2. **轻量行内兜底**：若 `## 2.` 内无含 `PBI` 列的表（极简小冲刺免画表场景），匹配显式锚点行 `^(?:>\s*|[-*]\s*)?\*{0,2}(?:Selected PBIs?|PBIs?|选中条目|本期条目)\*{0,2}\s*[:：]\s*(.+)$`，按同一分词与 `NEW` warning 规则提取。
  - `## 3. How` 中的 `HMW` 表因在 `## 3.` 且无 `PBI` 列，彻底零串扰。同步更新伴生规约 `details/board.md` 与 `check.py selftest` 正反例。

#### 5. 仓根 `wiki-raw/` 命名、出处元信息规范与深聊主题清单草案（`PBI-126` 技术输入 ④）

- **定位与物理隔离**：建于仓根 `wiki-raw/`（入 Git 追踪，借鉴 Karpathy LLM-Wiki 的**不可变真源层**与 Anthropic Knowledge Wiki 的 **Provenance 溯源头**）；CC 双插件目录在 `./plugins/*`、DSH `package.json` 用白名单 `files`，双端发布包天然且强制 `0` 混入。
- **文件命名与单篇结构**：设 `wiki-raw/README.md`（说明不可变原则与字段约定）+ 编号主题文件 `wiki-raw/<NN>-<topic-slug>.md`。每篇采用统一 YAML frontmatter（`id`、`title`、`captured_at` 带 `+08:00[Asia/Shanghai]`、`participants`、`status: immutable-raw`、`sources` 列表含 `po-dialogue / memory / sprint-archive / external-reference` 精确锚点、`supersedes_or_tensions` 标注与旧规约的冲突或演进）+ 正文三段式（① **PO 核心判断与个人意志（含原话／取舍理由与反模式厌恶）**；② **机制边界、触发条件与豁免场景**；③ **主张 → 出处溯源对照表**，供 Sprint 38 Extractor / Analyzer 逐条核查）。
- **拟与 PO 逐篇深聊采集的 7 个主题批次草案**：
  1. `01-philosophy-and-commitments.md` — Solo + AI 注意力预算与经验主义哲学、四大承诺、双层 DoD 护栏与六项官方指南有意偏离（`departures`）。
  2. `02-roles-and-superagent-orchestration.md` — 唯一人类 PO + 3 薄核命令 + 只读 `stakeholder` Agent 权责、Master 护上下文、原始引用短便签派单、不可变书面移交、超范围退单（`handback`）、`po-as-developer` 与 Refinement 召齐／worktree 解耦。
  3. `03-product-log-and-scrum-architecture.md` — 一仓一产品日志、`Product Goal` 未来状态锚点、PBI 七列与唯一状态源、`scrum/` 四层目录与归档／反馈／看板职责边界。
  4. `04-sprint-flow-gates-and-lightweight-how.md` — 五阶段流转、统一显式阶段门禁（取代独立 `Go-ahead`）、单节自由 `What`、够开工的轻量 `How`（`Map + HMW`）、并行小冲刺 WIP 护栏与无截止日检查点。
  5. `05-ideo-toolbox-and-disposable-prototypes.md` — Scrum 唯一交付主轨与 IDEO 五模式按需挂载、内联 1–2 方法 vs 带阶段门的 `IdeoBacklog.md`、隔离发散与品味碰撞（禁投票）、一次性低保真原型不入增量与测试证据留存。
  6. `06-closing-review-retro-and-release.md` — 独立审阅禁自评、Sprint Review 日志压缩归档与产品日志保鲜、Retro 仅写单条可复用记忆、单提交收官／tag／对外发布确认边界。
  7. `07-dual-host-and-companion-wiki-boundary.md` — CC / DSH 单源共用、三核心内核零反向依赖、双插件真开关减载与从静态规则集到可自演进 Wiki 的维护观。

#### 6. 与并行 Sprint 37（`PBI-127`）的无冲突同步策略

- **冲突面识别**：并行 Sprint 37（`sprint-37-sprint-kernel-methods`，计划优先合入 `main`）将修改 `plugins/ideo-scrum/skills/memory/details/{sprint,refinement,product-log,goal-fixed}.md`、`ATTRIBUTION.md` 及潜在 `scripts/check_dsh.mjs`，而本冲刺 `PBI-125` 需将 `plugins/ideo-scrum/skills/memory/` **整目录迁往** `plugins/ideo-scrum-wiki/skills/wiki/`。若在 Sprint 37 合入前提前 `git mv` 搬目录，合并时会触发整批 rename/modify 冲突。
- **错峰与强制同步卡点（Sync Gate）**：
  1. 本冲刺**绝不触碰** `plugins/ideo-scrum/skills/sprint-kernel/` 及任何 `PBI-127` 范围文件；
  2. `Increment` 前半程先推进**与 Sprint 37 零文件交集**的工作（DSH 只读 `stakeholder` 挂载探路、3 份模板定稿、`check.py` 新锚点、3 个角色命令重写、`agents/stakeholder.md`、与 PO 逐主题采集 `wiki-raw/`）；
  3. **在执行 `skills/memory/` → `plugins/ideo-scrum-wiki/` 目录搬迁、改 `ATTRIBUTION.md` 与 `scripts/check_dsh.mjs` 之前**，先与 SM 确认 Sprint 37 是否已合入本地 `refs/heads/main`——已合入则立即 `git merge refs/heads/main` 吸收 Sprint 37 最新 `details/*.md` / `ATTRIBUTION.md` / `check_dsh.mjs` 后再一次性拆包搬迁；若届时 Sprint 37 仍在途，则在最终合入 `main` 前再次同步 `refs/heads/main` 并重跑全套门禁。

### 待 PO 在 `How → Increment` 门禁拍板的 3 项关键取舍

1. **伴生插件内技能命名**：是否同意伴生插件 `ideo-scrum-wiki` 内的规约技能一步到位命名为 **`wiki`**（CC 为 `ideo-scrum-wiki:wiki`，DSH `config.rules` 默认 `'wiki'` 并兼容 `'memory'` 别名，免去 Sprint 38 二次改名）？
2. **统一阶段门行取代独立 `Go-ahead:`**：是否同意冲刺与 IDEO 日志各执行章节末统一采用 `Gate (<当前章> → <下一章 / Close>): ...`（中文 `阶段门（…）：…`）显式门禁行，正式移除 `## 3. How` 末单独的 `Go-ahead:` 行并同步校准 `departures.md` 第 3 条？
3. **`wiki-raw/` 7 篇深聊主题清单与开聊顺序**：是否同意上述 `01–07` 七篇主题划分与 `YAML frontmatter + 三段保真体` 规范，并在放行进入 `Increment` 后按 `01 → 07` 顺序（或 PO 指定的优先主题）开启第一轮深聊？

### 够开工的首批行动拆解（执行中可随新认知与深聊演进）

1. **探路原型（一次性、不入增量）**：在临时 DSH profile 验证 `0.2.3-alpha.4` 下 `cordis.patch.yml` 挂载 `preset-stakeholder` + `ideo-scrum-tool-stakeholder` 与 `export const Config` 的实际行为，确认主路径或启用 `dsh/index.js` 直接注册委派工具的备选路径，验毕即删临时夹具。
2. **协议底座先行（零 Sprint 37 交集区）**：定稿 3 份日志模板（`template/*.md`）、原创方法 `sprint-map.md` / `how-might-we-questions.md` 备注、3 个薄核角色命令（`commands/{scrum-master,developer,supporter}.md`，删 `commands/stakeholder.md`）、CC 只读 `agents/stakeholder.md`（及本仓 `.claude/agents/*.md` 对齐）与 `scripts/board_check/check.py` 双模 PBI 抽取锚点（跑通 `check.py selftest`）。
3. **`wiki-raw/` 逐主题深度采集（与 PO 结对穿插推进）**：创建仓根 `wiki-raw/README.md`，按 PO 拍板的主题顺序逐篇深聊、逐篇落盘不可变原料文档，确保与已定稿协议完全自洽。
4. **同步 Sprint 37 `main` 基线与双插件拆包收口**：对齐 `refs/heads/main`（吸收 Sprint 37 `PBI-127` 改动）后，拆出 `plugins/ideo-scrum-wiki/`（迁入过渡规约、清零跨插件相对死链、校准 `gates / sprint / refinement / ideo-ending / folders / board / departures`）、更新 `.claude-plugin/marketplace.json`、`commitments.sh`、`dsh/index.js`、`cordis.patch.yml`、`package.json`、公开文档（`README*.md` / `docs/*` / `ATTRIBUTION.md`）与 `scripts/{check_dsh.mjs,check_docs.py}`，跑通全套开发者自检后交 SM 独立开启 `## 5. Test`。

阶段门（How → Increment）：Pending — 待 PO SeaPawn 审定 `## 3. How` 方案与上述 3 项取舍后显式放行进入 `## 4. Increment`（及明确施工期 git 授权边界）。

## 4. Increment

<!-- 施工期间运行记录、认知修订、跨会话交接状态与阶段门决策。 -->

## 5. Test

<!-- 正式独立核验、Output Done 与 AC 证据、Outcome 信号、§1.2 风险回标与收官决定。 -->
