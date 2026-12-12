# Sprint Backlog — Sprint 36 (protocol-and-raw-corpus)

> Started: 2026-12-12 | Branch: sprint-36-protocol-and-raw-corpus | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: SeaPawn + Sprint 36 Developer
> Now: ## 3. How 已按人类 Developer（SeaPawn）意见重排为三棒顺序（① 先逐点深聊扩充敲定 Memory 全集 → ② 结对定稿 3 命令 + 1 Agent + 3 模板 → ③ AI Dev 独立收口全部工程与校验），待 PO 放行 How → Increment
> Waiting for PO: 确认重排后的 ## 3. How 并显式放行进入 ## 4. Increment（含授权本分支本地 commit），随即开聊 Memory 第 1 块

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
  - `PBI-126` = **`L`**：含 3 模板 + 统一阶段门禁 + `departures` + `board_check/check.py` 新抽取锚点 + `scrum/` 目录架构定案，以及 `po-as-developer` 逐主题深度采集仓根 `raws/` 原料库；工程部分轻量可快收，主要容量留给与 PO 的高保真逐篇深聊，`M + M + L` 在当前结对模式下容量匹配、不过载。

### Target-State Map & HMW（挂接于 Map 节点／脉络）

```mermaid
flowchart TD
    PO(["PO（人：价值方向与阶段门最终裁决）"])
    HOST["双端宿主（Claude Code 双插件市场 / DSH Bundle + Config）"]

    M1["M1. 宿主真开关启停：主插件 ideo-scrum 常驻，伴生插件 wiki 按需启停且关闭零残留"]
    M2["M2. 召唤 3 角色薄核命令（SM / Dev / Supporter）：加载三核心内核与已启用的 wiki:wiki"]
    M3["M3. 维护产品日志（无阶段门禁）：双端自动注入承诺、DoD 护栏与单冲刺风险"]
    M4["M4. 推进冲刺与多步 IDEO 日志：每章收尾经统一显式阶段门（默认 PO，书面移交后 SM 代理）"]
    M5["M5. What 单节精化定范围与 AC；How 由 Dev 绘 Map+HMW 并出够开工的轻量方案"]
    M6["M6. Increment 施工与低保真原型探路；按需唤起新鲜只读 Stakeholder Agent 拿角色卡外部视角"]
    M7["M7. 独立 Test / Review / Retro 收官归档；无状态看板按新锚点从 scrum/ 活日志同步态势"]
    M8["M8. PO 与 Dev 逐主题深聊沉淀带出处的仓根 raws/ 不可变原料库（双端打包物理排除）"]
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
  - 厘清 4 层职责并在伴生规约 `details/folders.md`、`ProductBacklog.md §2.2` 与 `raws/` 统一口径：① `scrum/ProductBacklog.md`（唯一产品级活账本与唯一 PBI 状态源）；② `scrum/ScrumBoard.html`（纯派生无状态离线视图）；③ `scrum/sprint-NN-<suffix>/SprintBacklog.md` 与 `scrum/ideo-<suffix>/IdeoBacklog.md`（执行期活工作夹，原型在冲刺收官前清理，测试证据留存）；④ `scrum/documents/{sprint,ideo,feedback}/`（已归档历史冲刺日志、已归档 IDEO 日志与测试证据、跨项目一次性反馈收件箱）——与仓根跨项目方法论不可变原料库 `raws/` 及面向外部用户的公开手册 `docs/` 严格正交分离。

#### 2. CC 独立伴生插件骨架、跨插件引用与 `IDEO_SCRUM_RULES` 收口（`PBI-125` 技术输入 ①）

- **双插件清单与一步到位命名（PO 2026-12-12 定名：插件名 `wiki` + 技能名 `wiki`）**：
  - `.claude-plugin/marketplace.json`（市场名 `ideo-scrum`）登记两个独立插件：`ideo-scrum`（`./plugins/ideo-scrum`，安装 ID `ideo-scrum@ideo-scrum`）与 **`wiki`**（`./plugins/wiki`，安装 ID `wiki@ideo-scrum`，配独立 `.claude-plugin/plugin.json` `{"name": "wiki", ...}`，版本同为 `0.8.2`——市场作用域自带 `@ideo-scrum`，无需在插件名重复 `ideo-scrum-` 前缀）。
  - **技能命名**：伴生技能目录一步到位定为 `plugins/wiki/skills/wiki/SKILL.md`（`name: wiki`；CC 全限定调用名 **`wiki:wiki`**、斜杠简写 `/wiki`，与官方／自有同名单技能插件如 `feedback:feedback`、`second-opinion:second-opinion` 一致；DSH 技能名 **`wiki`**）。本期装入消解硬冲突后的过渡规约并在开篇标明「Sprint 36 过渡规约（待 Sprint 38 `PBI-109` 替换为编译版互链 Wiki）」，避免 Sprint 38 二次破坏性改名（仅需留意用户环境不与第三方同名 `wiki` 插件混装即可）。
- **跨插件相对路径断链根治**：
  - 因 CC 缓存将两插件安装在平级独立版本目录，伴生插件内所有原指向主插件的 `../../template/*`、`../../board/*`、`../ideo-kernel/*`、`../scrum-kernel/*`、`../sprint-kernel/*` Markdown 相对文件链接全部改为**组件标识文字引用**（如 `` `ideo-scrum:ideo-kernel` (`methods/sprint-map.md`) ``、`` `ideo-scrum` `template/sprint-backlog-template.md` ``），仅对伴生插件内部 `details/*.md` 保留相对链接；同步将 `scripts/check_docs.py` 的 `DEPARTURES_FILE` 更新至 `plugins/wiki/skills/wiki/details/departures.md`。
- **3 命令弱耦合唤起与 `commitments.sh` `IDEO_SCRUM_RULES` 去留权衡**：
  - 3 命令加载完核心内核后写明：若当前会话可用技能中存在 `wiki:wiki`（且上下文未标记 `ideo-scrum rules-layer: off`），调用 `Skill` 加载之；若伴生插件 `wiki@ideo-scrum` 已在 CC 中禁用（不在技能表），视为规约层关闭直接跳过，不报错、不直读文件。CC 禁用 `wiki` 插件后，`/` 菜单与模型技能列表 **100% 零残留**。
  - **`commitments.sh` 取舍**：移除主插件内探测 `skills/wiki/SKILL.md` 是否存在的跨插件文件检查（插件分目录缓存后必失真）与复杂的 `.rules` 会话恢复状态机；**仅保留极简 `IDEO_SCRUM_RULES=off` 单向环境变量注入**（默认未设时零输出，全由 CC 插件启停原生决定；仅在无头对照测试临时注入 `IDEO_SCRUM_RULES=off` 时输出一行跳过提示，免去测试改用户全局插件开关）。

#### 3. DSH `export const Config` 真卸载、打包白名单与双端同源只读 `stakeholder` Agent（`PBI-125` 技术输入 ②）

- **DSH `export const Config` 与挂载期真卸载（基于本机 DSH `0.2.3-alpha.4` 源码核实）**：
  - 经核查 `@deepseek-ai/dsh-settings/src/schema.ts`，DSH 识别 `@deepseek-ai/schemastery` schema 实例，且**非 `.volatile()` 的普通配置字段在经 `configEditor` 或 profile patch 更新时会自动触发插件重挂载（重新执行 `apply(ctx, config)`）**，天然达成挂载期真卸载。
  - 为同时满足 DSH 运行时与本仓无 `node_modules` 的 `node --test scripts/check_dsh.mjs`，`dsh/index.js` 采用顶层 `await import('@deepseek-ai/schemastery').catch(...)` 动态加载宿主 Schemastery（纯 Node 单测环境回退到具备相同 callable 校验、`type: 'object'`、`dict`、`meta` 与 `.toJSON()` 契约的轻量同构 Schema 构造器），导出 `export const Config`：`rules` 枚举为 `'wiki' | 'memory' | 'off'`，默认 `'wiki'`（`'memory'` 作为向后兼容别名指向同一伴生规约目录 `../plugins/wiki/skills/wiki/`；`'off'` 在 `apply()` 中完全不注册、不预载规约技能）。
- **`package.json` `files` 白名单**：
  - 更新为包含 `"plugins/ideo-scrum/agents/"` 与 `"plugins/wiki/skills/"`（移除旧 `plugins/ideo-scrum/skills/memory/` 后仍由 `plugins/ideo-scrum/skills/` 覆盖三核心内核），**绝不列入 `raws/`**，由 `npm pack --dry-run` 门禁硬核验。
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

#### 5. 仓根 `raws/` 命名、定位、出处元信息规范与深聊底表（`PBI-126` 技术输入 ④）

- **定位与物理隔离（定案放仓根 `raws/`，不进 `docs/`）**：
  - 采纳 PO 命名去 `wiki-` 前缀，直接建于**仓根 `raws/`**（入 Git 追踪，借鉴 Karpathy LLM-Wiki 的**不可变真源层**与 Anthropic Knowledge Wiki 的 **Provenance 溯源头**）。
  - **为何独立放仓根 `raws/` 而不进 `docs/`**：现行 `docs/` 100% 承载给**外部首次安装者（陌生人角色卡）**阅读的公开双语手册与术语表（`quick-start`、`maintaining`、`glossary`），在陌生人体验测试中陌生人可读 `docs/` 但严禁接触作者内部过程记录与个人意志笔记；将 `raws/` 独立于顶层，与 `plugins/`（交付插件）、`docs/`（外部公开手册）、`scrum/`（本仓开发日志）形成四块正交顶层目录。同时 CC 双插件目录在 `./plugins/*`、DSH `package.json` 用白名单 `files`，双端发布包天然且强制 `0` 混入。
- **文件命名与单篇结构**：设 `raws/README.md`（说明不可变原则与字段约定）+ 编号主题文件 `raws/<NN>-<topic-slug>.md`。每篇采用统一 YAML frontmatter（`id`、`title`、`captured_at` 带 `+08:00[Asia/Shanghai]`、`participants`、`status: immutable-raw`、`sources` 列表含 `po-dialogue / memory / sprint-archive / external-reference` 精确锚点、`supersedes_or_tensions` 标注与旧规约的冲突或演进）+ 正文三段式（① **PO 核心判断与个人意志（含原话／取舍理由与反模式厌恶）**；② **机制边界、触发条件与豁免场景**；③ **主张 → 出处溯源对照表**，供 Sprint 38 Extractor / Analyzer 逐条核查）。
- **以现行 `Memory` 全集为底表逐点扩充敲定（6 大章 73 条 + SuperAgent 吸收点 → 7 篇 `raws/` 原料档）**：以现行 `skills/memory/SKILL.md` 的 6 大板块与 14 份 `details/*.md` 为核对底表，逐条过筛（留／改／砍／扩充为什么），既沉淀为 `raws/` 不可变真源，也同步锁定第 2 棒协议定稿口径与第 3 棒伴生过渡规约微调清单：
  1. **块 1（角色、权责与 SuperAgent 编排）**：对应 `Who does what, and who decides`（13 条 + `roles.md` / `gates.md` / `goal-fixed.md`）+ SuperAgent 吸收点 + 只读 `stakeholder` Agent → 落盘 `01-philosophy-and-commitments.md` 与 `02-roles-and-superagent-orchestration.md`。
  2. **块 2（产品日志与 `scrum/` 目录全貌）**：对应 `The product log`（20 条 + `product-log.md`）与 `About these rules` 目录规则（`folders.md`）→ 落盘 `03-product-log-and-scrum-architecture.md`。
  3. **块 3（冲刺运行、统一阶段门、轻量 `How` 与收官）**：对应 `Running a Sprint`（31 条 + `sprint.md` / `refinement.md` / `closing.md` / `handoff.md`）→ 落盘 `04-sprint-flow-gates-and-lightweight-how.md` 与 `06-closing-review-retro-and-release.md`。
  4. **块 4（IDEO 五模式工具箱、IDEO 日志门禁与一次性原型）**：对应 `The five modes and the IDEO log`（5 条 + `ideo-ending.md`）→ 落盘 `05-ideo-toolbox-and-disposable-prototypes.md`。
  5. **块 5（只读看板、术语偏离与双宿主／伴生 Wiki 边界）**：对应 `The Scrum board`（4 条 + `board.md`）与 `About these rules`（`names.md` / `flow-maps.md` / `departures.md` + 双端真开关与 Wiki 演进边界）→ 落盘 `07-board-departures-and-dual-host-boundary.md`。

#### 6. 与并行 Sprint 37（`PBI-127`）的无冲突同步策略

- **天然错峰优势**：按人类 Developer 拍板的顺序，第 1 棒（`raws/` 逐块深聊扩充）与第 2 棒（3 命令 + 1 Agent + 3 模板定稿）在前半程**完全不触碰**与并行 Sprint 37（`sprint-37-sprint-kernel-methods`）共用的 `skills/memory/details/{sprint,refinement,product-log,goal-fixed}.md`、`ATTRIBUTION.md` 与 `scripts/check_dsh.mjs`，为 Sprint 37 优先合入 `main` 留出充足时间窗。
- **强制同步卡点（Sync Gate）**：本冲刺绝不触碰 `skills/sprint-kernel/` 及任何 `PBI-127` 范围；在第 3 棒动手执行 `skills/memory/` → `plugins/wiki/` 目录搬迁、改 `ATTRIBUTION.md` 与 `scripts/check_dsh.mjs` 前，先向 SM 核实并 `git merge refs/heads/main` 吸收 Sprint 37 已合入改动（若届时仍在途，则在最终合入 `main` 前再次同步并重跑全套校验）。

### 够开工的三棒结对推进顺序与分工（按人类 Developer 意见定案）

> 核心原则：**先由人类 + AI 把方法论意志与 `Memory` 每一个点聊透敲死，再在完全对齐的基础上一起把 3 命令 + 1 Agent + 3 模板定死，最后所有工程拆包、宿主适配与脚本校验由 AI 独立全权收口**（彻底避免先写命令／模板、聊完思想又推倒重改）。

| 棒次 | 范围与交付物 | 结对分工 |
| --- | --- | --- |
| **第 1 棒（思想与规约先行）** | 按现行 `Memory` 6 大章 73 条 + SuperAgent 编排逐块深聊扩充，敲定每一条规则的去留、扩充意志与边界，逐篇落盘仓根 `raws/`（`README.md` + `01–07` 原料档）并锁定伴生过渡规约改动点 | **人类 Dev 深度介入（主讲意志与取舍）** + AI Dev 摆现行条目对照、追问盲区、核历史出处并成文落盘 |
| **第 2 棒（核心协议原件定死）** | 承接第 1 棒已敲定的全部口径，逐份全文定稿 **3 个角色命令**（`scrum-master`、`developer`、`supporter`）、**1 个只读 Agent**（`agents/stakeholder.md`）与 **3 份日志模板**（`product`、`sprint`、`ideo`） | **人类 Dev 深度介入（亲自把关结构与字面定稿）** + AI Dev 起草全文供圈阅修订，确认即锁版 |
| **第 3 棒（工程底座独立收口）** | 同步并行 Sprint 37 `main` 基线；完成临时 DSH 冒烟探路、拆出 `plugins/wiki/`（`wiki@ideo-scrum`、`wiki:wiki`，平移微调过渡规约并清零跨插件死链）、`.claude-plugin/marketplace.json`、DSH `export const Config` + `cordis.patch.yml` 只读 `stakeholder` 挂载 + `package.json`、`commitments.sh`、`board_check/check.py` 新锚点、原创方法备注、公开文档同步及全套自检（`--strict`、`check_dsh.mjs`、`npm pack`、`check_docs.py`、`check.py selftest`） | **AI Dev 独立全权收口**（零打扰人类注意力，全部跑绿后交主会话 SM 开启独立 `## 5. Test`） |

阶段门（How → Increment）：Pending — 待 PO SeaPawn 显式放行进入 `## 4. Increment`（及授权本分支施工期本地 `commit`）。

## 4. Increment

<!-- 施工期间运行记录、认知修订、跨会话交接状态与阶段门决策。 -->

## 5. Test

<!-- 正式独立核验、Output Done 与 AC 证据、Outcome 信号、§1.2 风险回标与收官决定。 -->
