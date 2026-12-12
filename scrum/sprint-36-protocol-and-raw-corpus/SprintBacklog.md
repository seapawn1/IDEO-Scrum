# Sprint Backlog — Sprint 36 (protocol-and-raw-corpus)

> Started: 2026-12-12 | Branch: sprint-36-protocol-and-raw-corpus | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: SeaPawn + Sprint 36 Developer
> Now: SM 已于 2026-12-12T14:40+08:00 在 47c14b4 上完成独立 ## 5. Test（全绿、0 阻塞 / 0 警告），停在 Gate (Test → Close) 前呈 PO Review
> Waiting for PO: Review 验收、2 处核心内核 Handback 处置、收官磁盘清理（临时中文翻译与残留反馈）及 Gate (Test → Close) / merge main 拍板

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 协议定型、双插件可真关与个人意志原料成库：定稿精简的角色命令、双端通用只读外部视角与带显式阶段门禁的日志模板，把规约层拆成可真正启停的独立伴生插件骨架，并逐主题深度沉淀持久可溯源的个人方法论原料库，让新流程可立即真机试跑并为下期 Wiki 编译备齐高保真弹药。 |
| --- | --- |

本期纳入 `PBI-116`、`PBI-125` 与自 `PBI-109` 拆出的 `PBI-126`；`PBI-127`（`sprint-kernel/methods/` 迁入 3 篇原创 MIT 冲刺方法并剥离冲刺 HMW 耦合）由并行单条冲刺 **Sprint 37（`sprint-37-sprint-kernel-methods`）** 独立承接并优先合入 `main`（共用 `memory/details/` 与 `ATTRIBUTION.md`，本期第 3 棒拆包前同步 `main`）；`PBI-109`（LLM-Wiki / Knowledge Wiki Schema、编译／Analyzer／Lint 脚本、首次全量编译替换旧规约正文与增量维护闭环）顺延为 **Sprint 38（`sprint-38-wiki-compiler-cutover`）** 在 36、37 合入升级后用新流程真机开跑。三核心内核对规约层零反向引用与全部第三方原典摘录 `0 B` 只读红线不变。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 阶段门禁、轻量 How 与 go-ahead 落点相互打架 | 定稿后的冲刺／IDEO 阶段间显式门禁（默认 PO 拍板、明确授权后 Master 代理）、够开工即止的 `How` 与 `go-ahead` 落点，在 3 命令、3 模板与过渡规约中是否口径一致，既不滑向瀑布详设也不削弱关键拦截？ |
| 拆双插件后跨插件唤起、链接或双端真开关失效 | 在 CC 禁用独立伴生插件后，规约层是否从 `/` 菜单与模型技能表彻底消失；启用时跨插件唤起、DSH `Config` schema 挂载期真卸载、承诺／护栏／风险注入与 `check_dsh.mjs` 是否全链路通过？ |
| stakeholder 下沉只读 Agent 后双端失衡或丢角色卡约束 | CC 只读 `stakeholder` Agent 与 DSH 对等配置是否均强制新鲜上下文且禁改源码，调用时强制带入 `ProductBacklog.md §2.1` 角色卡（优先项目专用卡），并守住 Sprint Review 仅由 PO／SM 唤起？ |
| raw 原料库混入发布包或沦为杂乱转录 | 持久 `raws/` 原料目录是否排除在双端发布包外、按主题结构化分篇且保留 PO 原始判断与出处，可供下期 LLM-Wiki 编译直接消费而不丢真意？ |

阶段门（Why → What）：`2026-12-12T09:22:08+08:00[Asia/Shanghai]` — PO SeaPawn 定案上述 `§1.1 Sprint Goal` 与 `§1.2` 4 条风险（`10:40+08:00` 复核确认目标与 4 条风险均无需变更），授权提交 `ProductBacklog.md` 并在独立工作树启动 Sprint 36 Developer（`po-as-developer` 结对模式）。定标当时 `§1.1` Sprint Goal 快照：「协议定型、双插件可真关与个人意志原料成库：定稿精简的角色命令、双端通用只读外部视角与带显式阶段门禁的日志模板，把规约层拆成可真正启停的独立伴生插件骨架，并逐主题深度沉淀持久可溯源的个人方法论原料库，让新流程可立即真机试跑并为下期 Wiki 编译备齐高保真弹药。」

## 2. What

### 2.1 Map

<!-- 按 PO 2026-12-12T10:40 终态定案：§2.1 仅保留纯目标态体验 Map（按需使用、节点可标 PBI 位置），彻底删除冲刺中的 HMW 与 | HMW | PBI | 耦合。 -->

```mermaid
flowchart TD
    PO(["PO（人：价值方向与阶段门最终裁决）"])
    HOST["双端宿主（Claude Code 双插件市场 / DSH Bundle + Config）"]

    M1["1. 宿主真开关启停：主插件 ideo-scrum 常驻，伴生插件 ideo-scrum-wiki 按需启停且关闭零残留 (PBI-125)"]
    M2["2. 召唤 3 角色薄核命令（SM / Dev / Supporter）：加载三核心内核与已启用的 ideo-scrum-wiki:wiki (PBI-116, PBI-125)"]
    M3["3. 维护产品日志（无阶段门禁）：双端自动注入承诺、DoD 护栏与单冲刺风险 (PBI-126)"]
    M4["4. 推进冲刺与多步 IDEO 日志：各执行章末经统一显式阶段门（默认 PO，书面移交后 SM 代理）(PBI-126)"]
    M5["5. §2.1 按需画纯体验 Map（无 HMW）+ §2.2 Refinement 定范围与 AC；§3 How 由 Dev 出纯 Scrum 轻量方案 (PBI-126)"]
    M6["6. Increment 施工与低保真原型探路；按需唤起新鲜只读 Stakeholder Agent 拿角色卡外部视角 (PBI-116, PBI-125)"]
    M7["7. 独立 Test / Review / Retro 收官归档；无状态看板按 §2.2 新锚点从 scrum/ 活日志同步态势 (PBI-126)"]
    M8["8. PO 与 Dev 逐主题深聊沉淀带出处的仓根 raws/ 不可变原料库（不入 docs/ 与双端发布包）(PBI-126)"]
    OUT(["新协议可立即升级真机试跑，并为 Sprint 38 Wiki 编译备齐高保真原料"])

    PO --> HOST --> M1 --> M2 --> M3 --> M4
    M4 --> M5 --> M6 --> M7 --> OUT
    M6 -. "按需开或回 IDEO 模式（同样受阶段门约束）" .-> M4
    PO --> M8 --> OUT
    M4 -. "协议与实战经验反哺" .-> M8
```

### 2.2 Refinement

按 **Scrum 原典 Refinement（SGEP v2026.1）** 在本节定清选中条目（Forecast）、条目级 **Outcome Criteria（价值意图）** 与 **Acceptance Criteria（可验收标准）**、跨条目依赖、已定协议口径、范围红线，以及 DoD 与正式 Test 通过线。条目 **`Size`（依 SGEP 专属 Developer 评估）** 由 Sprint 36 Developer 在重写 `## 3. How` 时复核确认；**不在本节预写 `How` 实现方案**。

#### 本期选中条目、Outcome Criteria 与 Acceptance Criteria（Forecast，来源 `../ProductBacklog.md` `§3.1` @ `666bc9a`）

| PBI | 主题 | Size（Dev 估） | Outcome Criteria（价值意图） | Acceptance Criteria（条目级产出标准，不重复产品级 DoD） |
| --- | --- | --- | --- | --- |
| `PBI-116` | 全过程角色与 SuperAgent 编排约束（3 命令终态定稿） | M | 日常多会话协作按 3 条极简命令即可守清职责边界、免闭门二传失真，关闭规约层时依然能跑通基本协作 | 主插件角色命令收敛为 `scrum-master`、`developer`、`supporter` 3 个（删 `commands/stakeholder.md`）并按 SuperAgent 薄核思路定稿（清晰边界、原始引用 + `≤ 30` 词短便签派单、不可变授权、超范围退单、Master 护上下文、有独立 Dev 时 Refinement 前召齐角色且解耦 worktree 限制、并行小冲刺 WIP 护栏）；关闭伴生规约插件时 3 命令配合三核心内核、3 模板与承诺注入仍可维持最小闭环运作 |
| `PBI-125` | 规约层双端真开关（独立伴生插件骨架）与通用只读 Stakeholder Agent | M | 用户在双宿主桌面端可一键真正关闭个人规约层（不留菜单／上下文噪声），外部视角审阅的隔离与只读要求从口述升级为宿主硬约束 | 依托 `.claude-plugin/marketplace.json` 拆出独立伴生插件 **`ideo-scrum-wiki`**（`./plugins/ideo-scrum-wiki`，内设技能 **`wiki`**，CC 调用 `ideo-scrum-wiki:wiki`），CC 禁用后从 `/` 菜单与模型技能列表彻底零残留，启用时跨插件唤起可用（本期平移微调过渡旧规约并消解硬冲突，正式 Wiki 正文留 Sprint 38 `PBI-109`）；DSH `dsh/index.js` 补导出 `export const Config` schema（默认 `'wiki'` 兼容 `'memory'` 别名与 `'off'`）实现挂载期真卸载；双端落地单源通用只读 `stakeholder` Agent（CC `agents/stakeholder.md` + DSH 对等可配方案，新鲜上下文、禁写／禁 `Bash`／禁再委派、调用时带入 `ProductBacklog.md §2.1` 角色卡且优先项目专用卡、Sprint Review 仅 PO／SM 唤起） |
| `PBI-126` | 3 模板与阶段门禁定型、`scrum/` 目录架构定案及持久 `raws/` 原料库采集 | L | 新模板与阶段门禁可立即升级用于 Sprint 38 真机试跑（不滑向瀑布详设、权责清晰、无冲刺 HMW 八股），且高保真个人方法论原料库成体系落盘，让下期 Wiki 编译有据可循 | ① 3 份日志模板终态定稿：`SprintBacklog.md` 保留 `§2.1 Map`（纯目标态体验图、按需）与 `§2.2 Refinement`，**彻底删除冲刺中所有 `HMW` 与 `\| HMW \| PBI \|` 耦合**（`HMW` 留守 `ideo-kernel` 纯按需调用）；`## 3. How` 回归纯 Scrum 轻量方案（「够开工即止 + 执行中可改」、删旧固定 4 列 `Work item` 表与孤立 `Go-ahead:`，不含 `Map` 与 `HMW`）；冲刺与 IDEO 日志各执行章末统一显式阶段门禁（默认 PO 拍板，仅 PO 书面授权后 Master 代理并留据；产品日志不设），同步校准 `departures`；② `scripts/board_check/check.py` 适配新锚点（扫 `## 2.` 首张含 `PBI` 列表 + 行内 `Selected PBIs:` 兜底，100% 向后兼容）且 `selftest` 全绿；③ 定案完整 `scrum/` 目录架构；④ PO 与 Developer 逐主题深聊沉淀结构化、带出处元信息的持久仓根 **`raws/`** 原料库，严格排除在 `docs/` 与双端发布包外 |

#### 已定协议口径与交由 Developer 在 `## 3. How` 重写确认的边界

- **PO 已最终拍板的硬口径（`10:17` + `10:40–10:41+08:00`）**：
  1. **模板终态**：`§2.1 Map`（纯体验图、按需、**零 HMW**）+ `§2.2 Refinement` + 纯 Scrum 轻量 `## 3. How`（**无 `Map`、无 `HMW`、无旧固定 4 列 `Work item` 表、无孤立 `Go-ahead:`**）；冲刺与 IDEO 日志统一章末显式阶段门禁，产品日志不设。
  2. **命名定案**：独立伴生插件 **`ideo-scrum-wiki`**（`./plugins/ideo-scrum-wiki`，内部技能 **`wiki`**，CC 调用 `ideo-scrum-wiki:wiki`）；持久原料库落**仓根 `raws/`**（不入 `docs/` 与双端发布包）。
  3. **结对推进三棒节奏**：第 1 棒（PO + Dev 逐块深聊现行 `Memory` 6 大章 + SuperAgent 并落盘仓根 `raws/`）→ 第 2 棒（PO + Dev 全文定死 3 命令 + 1 只读 Agent + 3 模板）→ 第 3 棒（同步并行 Sprint 37 `main` 基线后，AI Dev 独立收口双插件拆包、DSH `Config` & 只读 `stakeholder`、`check.py`、公开文档与全套自检）。
  4. **与并行 Sprint 37（`PBI-127`）一刀切零冲突分工**：**Sprint 36 严格不碰任何方法文件与三核心内核文件**（`sprint-map.md`、`how-might-we-questions.md`、`end-state-goal.md`、`risk-questions.md`、`{ideo,scrum,sprint}-kernel/SKILL.md` 全部由 Sprint 37 独占先做并优先合入 `main`）；Sprint 36 第 3 棒拆包 `skills/memory/` → `plugins/ideo-scrum-wiki/`、改 `ATTRIBUTION.md` 与 `scripts/check_dsh.mjs` 前先同步 `refs/heads/main`。
- **范围与只读红线**：
  1. 明确不在本期：`PBI-127`（并行 Sprint 37）、`PBI-109`（Sprint 38）、`PBI-100 / 111 / 124`（以后）；主检出 `scrum/documents/feedback/` 不提交。
  2. 全部第三方原典摘录（38 篇 Stanford d.school Bootleg `Cleaned Transcription`、5 篇 `modes/*.md`、SG2020 与 SGEP 2026.1 摘录含 `sprint-kernel` 内联 2,501 字 `Sprint Backlog`）保持 **`0 B` 改动**。
  3. 三核心内核（`skills/{ideo-kernel,scrum-kernel,sprint-kernel}/` 及 `dsh/chunks.js` 短描述）保持 `memory / wiki / rules-layer` **零反向引用**。
  4. 未经 PO 直接授权，不改版本号（保持 `0.8.2`）、不改 `AGENTS.md` / `CLAUDE.md`、不执行 `merge / tag / release / push`。

#### DoD 链接、核验重点与正式 `Sprint Test` 通过线

- **DoD 基线**：完整适用 [ProductBacklog.md](../ProductBacklog.md)（`§1.3` Definition of Done，不弱化任何标准）。因 PO 亲自下场结对，**正式 `## 5. Test` 须由非施工者（SM 主审 + `plugin-dev:plugin-validator` 显式派发 `model: haiku` + 独立只读复核子代理）独立执行**。
- **必须新鲜证据的门禁通过线**：
  1. `claude plugin validate --strict`（主插件 `ideo-scrum` 与伴生插件 `ideo-scrum-wiki` 均 PASS）；`plugin-dev:plugin-validator`（`model: haiku`，0 阻塞 / 0 警告）。
  2. `node --test scripts/check_dsh.mjs` 全绿（覆盖双端路径、`Config` schema、3 命令 + 只读 `stakeholder` 方案、SGEP 内联摘录逐字节一致、`< 8,192` cp 分片与 ≤500/1024 描述预算）。
  3. `npm pack --dry-run --json --ignore-scripts` 核实双端必需文件完整入包且仓根 `raws/` 严格排除在发布包外。
  4. `python -X utf8 -I scripts/check_docs.py`（0 错）与 `--selftest` 全绿；`python -X utf8 -I scripts/board_check/check.py selftest` 全绿（含新 `## 2.` 双模 PBI 抽取锚点用例）；`python -X utf8 -I scripts/stranger_test/driver.py selftest` 通过。
  5. `sh -n plugins/ideo-scrum/hooks/commitments.sh` 与双端 hook 同构验证（含 `Product` / `Product Goal` / `§1.3` 护栏 / 单冲刺 `Sprint Goal` 与 `§1.2` 本期风险）。
  6. 真开关与只读边界实证：CC 禁用 `ideo-scrum-wiki` 后 `/` 菜单与模型技能列表零残留、启用后跨插件可唤起；DSH `Config` schema 挂载期启停可核验；`stakeholder` Agent 工具白名单仅限只读且禁写／禁 `Bash`／禁再委派。
  7. 红线与卫生：全部第三方只读原文 `0 B` diff、三核心内核 `memory | wiki | rules-layer` `0` 命中、退役词 `0` 回流、全量新增 diff 脱敏扫描 `0` 命中、UTF-8 无 BOM 全 LF。
  8. 临时中文翻译禁入库与收官删除（PO `2026-12-12T12:11+08:00` 追加硬验收标准）：过渡用 Memory 中文翻译 `references/ideo-scrum-memory-zh/` 严禁进入 git 追踪或合入 `main`（`git ls-files`、分支 diff 与 `main` 合并树均 `0` 命中）；Sprint 36 收官合并时彻底删除主检出与工作树磁盘上的该目录。
- **Outcome Done 与风险回标口径**：`ProductBacklog.md §1.3` 的 4 条 `Outcome Done` 属跨项目长期使用信号，本 Test 诚实记为「尚未观察」（不阻断本次 Test）；`§1.2` 的 4 条风险须逐条回标 `是 / 否 / 尚未观察` 且均不得为「否」。

阶段门（What → How）：`2026-12-12T10:41:02+08:00[Asia/Shanghai]` — PO SeaPawn 拍板终态（保留 `§2.1 Map` 纯体验流、`§2.2 Refinement`，彻底删除冲刺 HMW 与 PBI 耦合，`## 3. How` 回归纯 Scrum 轻量要求），授权重组织本冲刺日志并放行 Sprint 36 Developer 按最新方案重写 `## 3. How`（仅授权修改并提交本冲刺日志 `SprintBacklog.md`；**未授权** `Increment` 源码施工、合并、打标或推送）。放行当时 `§1.1` Sprint Goal 快照：「协议定型、双插件可真关与个人意志原料成库：定稿精简的角色命令、双端通用只读外部视角与带显式阶段门禁的日志模板，把规约层拆成可真正启停的独立伴生插件骨架，并逐主题深度沉淀持久可溯源的个人方法论原料库，让新流程可立即真机试跑并为下期 Wiki 编译备齐高保真弹药。」

## 3. How

<!-- 纯 Scrum 轻量方案（够开工即止，执行中随新认知动态调整；不含 Map、HMW、旧 4 列 Work item 固定表及孤立 Go-ahead 行）。 -->

### 1. 范围与 `Size` 复核

- **复核结论（无歧义、不过载、不退单）**：`PBI-116 = M`、`PBI-125 = M`、`PBI-126 = L`。全部方法文件与三核心内核 `SKILL.md` 的冲刺去 `HMW` 改动已划归并行 Sprint 37（`PBI-127`）独占完成，本期工程面更纯粹，主要结对带宽留给 `raws/` 逐块深聊与 7 份核心协议原件定稿。

### 2. 三棒结对推进顺序与分工（`po-as-developer`）

> **核心节奏**：先把 `Memory` 每一个点与方法论意志聊透落盘 `raws/`，再在完全对齐的基础上一起把 3 命令 + 1 Agent + 3 模板全文定死，最后全部拆包、宿主适配与校验脚本由 AI 独立全权收口（避免先写原件再推倒返工，并天然错开并行 Sprint 37）。

| 棒次 | 范围与交付物 | 结对分工 |
| --- | --- | --- |
| **第 1 棒（思想与规约先行）** | 以现行 `skills/memory/SKILL.md`（6 大章 73 条 + 14 份 `details/*.md`）+ SuperAgent 编排为核对底表，分 **5 块**逐条过筛（留／改／砍／扩充「为什么」）：<br/>① 角色、权责、阶段门与 SuperAgent 编排 → `01-philosophy-and-commitments.md`、`02-roles-and-superagent-orchestration.md`<br/>② 产品日志与 `scrum/` 四层目录全貌 → `03-product-log-and-scrum-architecture.md`<br/>③ 冲刺流转、统一阶段门、轻量 `How` 与收官 → `04-sprint-flow-gates-and-lightweight-how.md`、`06-closing-review-retro-and-release.md`<br/>④ IDEO 五模式工具箱、IDEO 日志门禁与一次性原型 → `05-ideo-toolbox-and-disposable-prototypes.md`<br/>⑤ 只读看板、指南偏离与双宿主边界 → `07-board-departures-and-dual-host-boundary.md`<br/>同步建立 `raws/README.md` 并锁定第 3 棒过渡规约微调清单 | **人类 Dev 深度介入（主讲意志与取舍）** + AI Dev 摆现行条目对照、追问盲区、核历史出处并成文落盘 |
| **第 2 棒（7 份核心协议原件定死）** | 承接第 1 棒敲死口径，逐份起草并全文锁版：<br/>• **3 个薄核命令**：`plugins/ideo-scrum/commands/{scrum-master,developer,supporter}.md`（删 `commands/stakeholder.md`）<br/>• **1 个单源只读 Agent**：`plugins/ideo-scrum/agents/stakeholder.md`<br/>• **3 份日志模板**：`plugins/ideo-scrum/template/{product,sprint,ideo}-backlog-template.md` | **人类 Dev 深度介入（逐字把关结构与措辞定稿）** + AI Dev 起草全文供圈阅修订，确认即锁版 |
| **第 3 棒（工程底座独立收口）** | 同步并行 Sprint 37 `refs/heads/main` 基线；完成隔离临时 DSH profile 冒烟探路（验毕即删，不入增量）、拆出 `plugins/ideo-scrum-wiki/`（`ideo-scrum-wiki:wiki`，平移微调过渡规约并清零跨插件死链）、更新 `.claude-plugin/marketplace.json`、DSH `dsh/index.js` `export const Config` + `cordis.patch.yml` 只读 `stakeholder` 挂载 + `package.json`、`commitments.sh`、`scripts/board_check/check.py` 新锚点、本仓 `.claude/agents/*.md`、公开文档（`README*.md` / `docs/*` / `ATTRIBUTION.md`）及全套校验（`--strict`、`check_dsh.mjs`、`npm pack`、`check_docs.py`、`check.py selftest`、`stranger_test selftest`） | **AI Dev 独立全权收口**（不占用人类注意力，全部跑绿后移交主会话 SM 开启独立 `## 5. Test`） |

### 3. 核心工程取舍与并行同步边界

1. **模板、统一阶段门与 3 命令薄核（`PBI-116` / `PBI-126`）**：
   - `sprint-backlog-template.md` 保留 `### 2.1 Map`（纯目标态体验 `flowchart TD`，按需使用，**零 HMW**）+ `### 2.2 Refinement`，`## 3. How` 仅留纯 Scrum 轻量引导（删除固定 4 列 `Work item` 表与孤立 `Go-ahead:`）；`sprint-backlog-template.md` 与 `ideo-backlog-template.md` 各实际执行章末统一落显式门禁行 `Gate (<Stage> → <Next / Close>): ...`（中文 `阶段门（…）：…`，默认 PO 拍板，仅在 PO 书面移交覆盖该跃迁时由 SM 代理并注明出处；`How → Increment` 门禁一并写清 git 授权范围；`product-backlog-template.md` 不设门禁）。同步校准 `details/departures.md` 第 3 条及 `README*.md` `How it differs` 镜像表（`docs/glossary.md` 保留 35 词白名单并更新释义）。
   - 3 命令按 `dsh-superagent-prototype` 薄核定稿（Master 护上下文、原始引用 + `≤ 30` 词短便签派单、不可变书面移交、有独立 Dev 时 Refinement 前召齐角色并解耦 worktree、并行小冲刺控 WIP；Dev 自主掌 `How` 与一次性低保真探路原型、超范围显式退单 `handback`；Supporter 常驻无决策杂务与带时间出处逐字转达 `PO (via Supporter)`）；关闭伴生插件时 3 命令自带核心加载顺序、模板定位与阶段门底线，维持独立最小闭环。
   - `scrum/` 四层目录定案：`ProductBacklog.md`（唯一活账本与 PBI 状态源）、`ScrumBoard.html`（纯派生无状态视图）、`sprint-NN-*/` 与 `ideo-*/`（活工作夹，原型收官前清理、测试证据留存）、`documents/{sprint,ideo,feedback}/`（历史归档与一次性反馈收件箱），与仓根不可变方法论原料库 `raws/` 及外部用户公开手册 `docs/` 正交分离。
2. **CC 双插件真开关与跨插件去死链（`PBI-125`）**：
   - `.claude-plugin/marketplace.json` 登记 `ideo-scrum`（`./plugins/ideo-scrum`）与 `ideo-scrum-wiki`（`./plugins/ideo-scrum-wiki`，技能 `skills/wiki/SKILL.md` → `ideo-scrum-wiki:wiki`，版本 `0.8.2`）。伴生规约内所有原指向主插件的跨目录相对链接全改为组件名文字引用（防 CC 独立缓存树断链，同步更新 `check_docs.py` `DEPARTURES_FILE`）；3 命令仅在当前会话技能表存在 `ideo-scrum-wiki:wiki`（且未标 `rules-layer: off`）时加载，CC 禁用 `ideo-scrum-wiki` 后 `/` 菜单与技能表零残留且不报错。`commitments.sh` 砍掉跨插件文件探测，仅保留极简 `IDEO_SCRUM_RULES=off` 单向无头测试覆盖。
3. **DSH `export const Config` 真卸载与双端单源只读 `stakeholder`（`PBI-125`）**：
   - 依 DSH `0.2.3-alpha.4` `@deepseek-ai/dsh-settings` 源码契约，`dsh/index.js` 以顶层 `await import('@deepseek-ai/schemastery').catch(...)`（配无 `node_modules` 单测同构轻量桩）导出非 volatile `Config`（`rules: 'wiki' | 'memory' | 'off'`，默认 `'wiki'`，`'memory'` 为向后兼容别名，`'off'` 触发重挂载真卸载）；`package.json` `files` 纳入 `"plugins/ideo-scrum/agents/"` 与 `"plugins/ideo-scrum-wiki/skills/"` 并物理排除 `raws/`。
   - 以 `plugins/ideo-scrum/agents/stakeholder.md` 为双端唯一真源：CC 侧锁 `tools: Read, Grep, Glob, Skill` + `disallowedTools: Write, Edit, NotebookEdit, Bash, Agent`（强制传入 `ProductBacklog.md §2.1` 角色卡、优先项目专用卡、Sprint Review 禁施工者自唤）；DSH 侧在 `cordis.patch.yml` 挂只读 `preset-stakeholder`（`!!js` 单源读取 `agents/stakeholder.md` 正文，`tool-fs` 设 `write: false, edit: false`，仅配 `tool-fs-search` 与 `tool-skill`，零 Shell 零 Workflow）+ `spawn` 后端 `toolName: stakeholder`（`maxDepth: 1` 禁再委派）。**探路点**：第 3 棒起步先在临时 DSH profile 冒烟验证该挂载组合；若 Host 层 `tool-subagent` 作用域受限，则切备选由 `dsh/index.js` 基于 `ctx.tools` + `ctx.subagents` 直接封装同名只读工具。
4. **`scripts/board_check/check.py` 新锚点与 `raws/` 元信息规范（`PBI-126`）**：
   - `sprint_selected_items()` 扩为扫描整个 `## 2.` 章：① 优先取首张含 `PBI` 列的合法表（原生命中 `§2.2` Forecast 表并 100% 兼容历史日志）；② 无表时兜底匹配显式行 `Selected PBIs: ...` / `选中条目：...`（保留多号切分、`—` 跳过与 `NEW` warning）；`work_item_table()` 在 `## 3.` 无旧 4 列表时原样返回 `[]`。
   - 仓根 `raws/<NN>-<topic-slug>.md` 统一采用 YAML frontmatter（`id`、`title`、`captured_at` `+08:00[Asia/Shanghai]`、`participants`、`status: immutable-raw`、`sources` 精确锚点、`supersedes_or_tensions`）+ 正文三段保真体（PO 核心判断与原话理由 / 机制边界与豁免 / 主张→出处对照表）。
5. **与并行 Sprint 37（`PBI-127`）一刀切零冲突卡点**：
   - 本冲刺**绝不触碰** `sprint-map.md`、`how-might-we-questions.md`、`end-state-goal.md`、`risk-questions.md` 及 `{ideo,scrum,sprint}-kernel/SKILL.md`；第 1、2 棒与 Sprint 37 零文件交集，第 3 棒执行 `skills/memory/ → plugins/ideo-scrum-wiki/skills/wiki/` 搬迁、改 `ATTRIBUTION.md` 与 `scripts/check_dsh.mjs` 前先对齐 `refs/heads/main`。

阶段门（How → Increment）：`2026-12-12T10:53:38+08:00[Asia/Shanghai]` — PO SeaPawn 显式放行进入 **`## 4. Increment`**，授权按上述三棒节奏推进施工与本分支本地 `commit`（**未授权**正式 `Test`、改版本 `0.8.2`、改 `AGENTS.md` / `CLAUDE.md`、`merge`、`tag`、`release` 或 `push`；严格不碰 Sprint 37 独占的方法与三核心内核文件，第 3 棒拆包前先同步 `refs/heads/main`）。放行当时 `§1.1` Sprint Goal 快照：「协议定型、双插件可真关与个人意志原料成库：定稿精简的角色命令、双端通用只读外部视角与带显式阶段门禁的日志模板，把规约层拆成可真正启停的独立伴生插件骨架，并逐主题深度沉淀持久可溯源的个人方法论原料库，让新流程可立即真机试跑并为下期 Wiki 编译备齐高保真弹药。」

## 4. Increment

### 4.1 结对认知修订与 7 份核心协议原件 + `raws/` 初版落盘（`2026-12-12T11:02–12:06+08:00[Asia/Shanghai]`）

1. **核心架构边界提纯（PO SeaPawn 结对拍板）**：
   - **主插件 `ideo-scrum` 彻底去个人私货化**：3 份日志模板（`plugins/ideo-scrum/template/{product,sprint,ideo}-backlog-template.md`）清空全部 `<!-- ... -->` 指导备注与 `ProductBacklog` 顶部无解析依赖的 `> Product Owner | Started` 行，仅保留纯格式骨架；3 个角色命令与 1 个只读 `stakeholder` Agent 亦剥离全部自写流派细则（`Memory` 引用、旧 4 列工作项表、转达微格式、SuperAgent 派单细则与第 2 段强制子代理背三大内核规定），统一为「首段核心内核加载 + `# Identity`（1 句入场 + SG2020 / SGEP 2026.1 原典角色正文）+（`master` / `developer` 专设 `# Guard the Pillars and the Values`）+ 精炼 `# Code of Conduct`」，对 `memory / wiki / rules-layer` 保持 **0 字节引用**。剥离出的全部自写规约与 SuperAgent 编排全量转入仓根 `raws/` 供 Wiki 编译。
   - **命令改名与模板／门禁微调定案**：
     - `commands/scrum-master.md` 改名为 **`commands/master.md`**（消除 `/ideo-scrum:scrum-master` 双重 `scrum` 前缀，正文保留 `Scrum Master` 学名）；`commands/developer.md` `# Identity` 升级为 SGEP 2026.1 `Product Developer` 原典权责（去人类限制后与 `master` 篇幅 1:1 均衡）；删除 `commands/stakeholder.md`，新增 `plugins/ideo-scrum/agents/stakeholder.md`（硬件级只读 + 加载 `ideo → scrum`）。
     - `sprint-backlog-template.md`：`§2.1 Map` 仅留纯图格式（零 HMW），`§2.2 Refinement` 彻底留白（不设固定表，第 3 棒同步放宽 `board_check/check.py` 兼容自由精化排版），**砍掉 `Increment → Test` 之间的冗余门禁**（施工完毕转独立 `Test` 属职责交接而非向 PO 讨许可），全冲刺固化为 **4 道 `Gate`**（`Why → What`、`What → How`、`How → Increment`、`Test → Close`，均支持书面移交下 Master 代签）。
     - `ideo-backlog-template.md`：`## 2. Define` 固化 `### 2.1 Point of View`（三要素表 + Bootleg 四段加粗填空句式，第 3 棒同步 `main` 后补入 `ATTRIBUTION.md §3.2`）与 `### 2.2 How Might We` 表，**砍掉 `Prototype → Test` 之间的门禁**（守护 d.school *Design in tandem* 连体实验），全日志固化为 **4 道非线性模式 `Gate`**。
   - **伴生插件精准唤起定案**：CC 侧 `plugins/ideo-scrum-wiki` 采用 `wiki` `description` + `hooks/hooks.json` 的 `PostToolUse`（`matcher: "Skill"`，仅在加载 `scrum-kernel` / `sprint-kernel` 时经 `hookSpecificOutput.additionalContext` 注入提示，配 `SessionStart` `compact`）双保险，平时 0 噪声、禁用 0 残留。
2. **`raws/` 初版全量落盘与阶段自检**：
   - 已建立 `raws/README.md` 与 `raws/01–07` 共 8 份结构化原料档（标 `status: draft-v1-awaiting-po-review`，完整收纳原 `Memory` 6 章 83 条 + 14 份 `details/*.md`、剥离自模板与命令的全部规约、SuperAgent 编排及 `20261212-0903` 冲刺切分反馈）。
   - 自检：`claude plugin validate --strict plugins/ideo-scrum` **PASS**（识别 `commands: developer, master, supporter` + `agents: stakeholder`）；全部新增／修改文件 UTF-8 无 BOM、全 LF（`CR=0`）。
3. **PO 追加验收与收官红线（`2026-12-12T12:11:08+08:00[Asia/Shanghai]`）**：过渡用 `references/ideo-scrum-memory-zh/`（Memory 中文翻译文档）严禁进入 git 追踪或合入 `main`，Sprint 36 收官合并时同步彻底删除主检出与工作树磁盘副本（已同步落入 `§2.2` 门禁通过线第 8 条）。

### 4.2 PO 逐条审定封板 `raws/` 与并行 Sprint 37 `main` 基线同步（`2026-12-12T12:18–13:18+08:00[Asia/Shanghai]`）

1. **仓根 `raws/` 原料库逐章过筛封板（提交 `d04f13e`）**：
   - PO SeaPawn 对照现行规约逐章完成修订拍板，`raws/README.md` 与 `raws/01–07` 共 8 份原料档全部封板为 `status: immutable-raw`。
   - 固化增补裁决：① Master 全程保护上下文，在 `2. What`（Refinement）前召齐角色并建立隔离工作树，获 PO 书面授权后享 100% 平权决策上限；另立可选 **`PO 限时等待授权模式`**（PO 显式开启后，单次 `CronCreate(recurring: false)` 计时 5 分钟、PO 回复即 `CronDelete` 撤单、超时由 Master 在授权边界内代决留痕；`git push`、公开发版、删未合入成果与外部写操作等不可逆对公动作永不超时放行）；② 指南偏离收束为仅 **1 条**真偏离（`only-po-human`）；③ 彻底退役旧紧耦合长流程图档，代以 5 份解耦阶段职责 Mermaid 图；④ 极简 `scrum/` 目录架构定案：彻底废除旧归档中间层与一次性反馈收件箱，历史冲刺直归 `scrum/sprint/sprint-NN-<suffix>.md`，跨期大型参考文档迁归仓根 `docs/`（`ExpertNotes.md` → `docs/ExpertNotes.md`），`scrum/ideo-*/` 探索结论回流后直接关闭、不另建归档文件。
   - PO 交接嘱托（`13:16:46+08:00`）：现行过渡规约（`plugins/ideo-scrum-wiki/skills/wiki/`）将作为 Sprint 38 Wiki 编译的直接基板，必须力保文字与最新拍板口径 100% 准确对齐；第 3 棒剩余工程交 AI Developer 独立收口。
2. **同步并行 Sprint 37 基线（合并提交 `db8b33f`）**：
   - 第 3 棒拆包前合并 `refs/heads/main`（含 Sprint 37 `PBI-127` @ `c0ca851` 与 `f06bac7`），无冲突承接 `sprint-kernel/methods/` 3 篇原创 MIT 方法与 `ATTRIBUTION.md` 最新基线。

### 4.3 第 3 棒双插件拆包、DSH 真开关与只读 `stakeholder`、目录迁移及自检收口（`2026-12-12T13:18–14:12+08:00[Asia/Shanghai]`）

1. **主插件规约清零与伴生插件 `ideo-scrum-wiki` 基板对齐（`PBI-116` / `PBI-125`）**：
   - 主插件移除旧规约目录（15 文件），精简 `plugins/ideo-scrum/hooks/{hooks.json,commitments.sh}` 为纯承诺／护栏／单冲刺风险注入（仅保留 `IDEO_SCRUM_COMMITMENTS=off`），清理 `plugins/ideo-scrum/board/scrum-board-template.html` 内旧规约路径提示与 IDEO 旧无门禁标签（统一为 `共享工具箱 · 无独立承诺` / `Shared toolbox · no separate commitment`），达成 `plugins/ideo-scrum/**` 对 `memory / wiki / rules-layer` **0 命中**。
   - `.claude-plugin/marketplace.json` 登记 `ideo-scrum` 与 `ideo-scrum-wiki`（版本均保持 `0.8.2`）；新建 `plugins/ideo-scrum-wiki/`（`.claude-plugin/plugin.json`、`icon.png`、`hooks/{hooks.json,wiki-trigger.sh}`、`skills/wiki/SKILL.md` 及 13 份 `details/*.md`，退役旧 `flow-maps.md`）。全部跨插件引用改为组件名文字引用（零跨缓存相对路径死链），并将 `one-master`、4 道冲刺 `Gate`、4 道 IDEO `Gate`、可选 5 分钟限时等待授权、单一 `only-po-human` 偏离、极简 `scrum/sprint/` 归档、`details/board.md` 完整 JSON 键结构与字面量 `\u003c` 防闭合说明（同步修正 `raws/07:45` 同类转义）逐条校准到位。
2. **DSH `export const Config` 真卸载与双端单源硬件级只读 `stakeholder`（`PBI-125`）**：
   - `dsh/index.js` 动态加载 `@deepseek-ai/schemastery`（配无 `node_modules` 单测同构轻量桩）导出非 volatile `Config`（`rules: 'wiki' | 'memory' | 'off'`，默认 `'wiki'`，`'memory'` 向后兼容映射 `'wiki'`，切 `'off'` 触发重挂载真卸载 `wiki` 全部别名）；`roles` 收敛为 `['master', 'developer', 'supporter']`；同步更新 `dsh/locale/{en,zh}.json`。
   - `cordis.patch.yml` 新增 `preset-stakeholder`（`!!js` 基于 `baseUrl` 单源读取 `./plugins/ideo-scrum/agents/stakeholder.md` 剥离 YAML frontmatter 并补 DSH `skill` 映射头，仅挂载 `tool-fs` `{ write: false, edit: false }`、`tool-fs-search` 与 `tool-skill`）及 `tool-stakeholder`（`@deepseek-ai/dsh-tool-subagent`，`provider: spawn`、`maxDepth: 1`、`modelSelection: true`）；`package.json` `files` 纳入 `plugins/ideo-scrum/agents/` 与 `plugins/ideo-scrum-wiki/skills/`，物理排除仓根 `raws/`。
3. **`scrum/` 极简目录迁移、校验脚本与中英文文档同步（`PBI-126`）**：
   - `git mv` 历史冲刺归档至 `scrum/sprint/*`、`ExpertNotes.md` 至 `docs/ExpertNotes.md`，`git rm` 旧中间目录 README 与旧 IDEO 归档档；刷新 `scrum/ProductBacklog.md`（删顶部元数据行、更新 `§1.1` / `§2.1` / `§2.2` 架构图与组件表 / `§3.1–3.2` 路径及 Dev 估点 `M / M / L`，`§1.1–1.3` 承诺与 DoD 表头正文 `0` 改动）。
   - 同步更新 `.claude/agents/{first-time-user,veteran-user,public-reader}.md`（补 `disallowedTools` 硬只读 + 可选 `ideo-scrum-wiki:wiki`）、`scripts/board_check/check.py`（`## 2.` 首张 `PBI` 表 + `Selected PBIs:` / `选中条目：` 兜底并忽略 `scrum/sprint/`）、`scripts/check_dsh.mjs`、`scripts/check_docs.py`（`DEPARTURES_FILE` 与 35 词 `GLOSSARY_TERMS`）、`scripts/stranger_test/{driver,verify}.py`，以及 `ATTRIBUTION.md`、`README*.md`、`docs/{quick-start*,maintaining*,glossary}.md`。
4. **超范围显式退单（`Handback`）与主检出收官提醒**：
   - **严守 `Gate (How → Increment)` 冻结边界显式 `Handback`**：依门禁红线，三核心内核及全部方法文件（`plugins/ideo-scrum/skills/{ideo,scrum,sprint}-kernel/**`）保持 **`0 B` 改动**。核心内核内既有的两处旧表述——① `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md:22` 的 `"with no stage gates between modes"`（与新 4 道 IDEO `Gate` 存在表述张力）；② `plugins/ideo-scrum/skills/ideo-kernel/methods/cross-domain-reference-scan.md:42` 提及已退役的旧归档子目录——原样保留未动，显式 `Handback` 交 SM / PO 后续统筹。
   - **主检出收官清理提醒**：本工作树严守隔离边界未触碰主检出 `S:\IDEO-Scrum`；收官合入 `main` 时请 SM 同步删除主检出（及工作树移除前）磁盘上的未追踪目录 `references/ideo-scrum-memory-zh/` 与主检出未入库的残留反馈收件箱目录。
5. **第 4 章开发者自检汇总（正式 `## 5. Test` 留交 SM 独立执行）**：
   - 语法与插件严格校验：`sh -n plugins/ideo-scrum/hooks/commitments.sh` 与 `sh -n plugins/ideo-scrum-wiki/hooks/wiki-trigger.sh` 均 `exit 0`；`claude plugin validate --strict` 于 `plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.` 三处全 PASS（0 warning）；`plugin-dev:plugin-validator`（`model: haiku`）双插件均 **0 阻塞 / 0 警告**。
   - DSH 隔离冒烟、打包与双端单测：仓外临时 `DSH_HOME` 调本机 DSH `0.2.3-alpha.4`（`ELECTRON_RUN_AS_NODE=1`，测毕即删、零触碰用户 `desktop`/`web` profile）实测 `cordis.patch.yml` 3 项 `validateOptions: []`、真 `@deepseek-ai/schemastery` `Config`（`volatile: false`，`wiki` / `memory` / `off` 合法值与非法值拦截通过）、`preset-stakeholder` 单源正文求值与只读工具集 `[ 'read', 'glob', 'grep', 'skill' ]` + `tool-stakeholder`（`maxDepth: 1`）挂载通过；`npm pack --dry-run --json --ignore-scripts` 打包 **98 文件**（含 `stakeholder.md` 与 `wiki/SKILL.md`，`raws/`、旧规约目录与 `hooks/` 均 `0` 混入）；`node --test scripts/check_dsh.mjs` **12/12 PASS**。
   - 文档、看板与陌生人测试：`python -X utf8 -I scripts/check_docs.py`（7 文档 204 链接 `errors: []`）及 `--selftest`（**19/19 PASS**）；`python -X utf8 -I scripts/board_check/check.py selftest`（**114/114 PASS**，实读本仓抽出 `['PBI-116', 'PBI-125', 'PBI-126']`、`security_errors: []`）；`python -X utf8 -I scripts/stranger_test/driver.py selftest`（**ok**）。
   - 红线与卫生：`git diff f06bac7 -- plugins/ideo-scrum/skills/{ideo,scrum,sprint}-kernel/ dsh/chunks.js` 为 **`0 B`**；`plugins/ideo-scrum/**` 规约层反向引用 **`0` 命中**；`git ls-files references/` 为空（**`0` 追踪**）；本期全部新增／修改文本文件 UTF-8 无 BOM 全 LF（`CR=0`），新增 diff 脱敏扫描 **`0` 命中**。

### 4.4 独立只读 diff 复核发现项（`B1/B2/N1–N5`）与 PO `5. Test` 边界强化一次性收口（`2026-12-12T14:27–14:37+08:00[Asia/Shanghai]`）

1. **修复阻塞缺陷（`B1`、`B2`）**：
   - **`B1`（`scripts/check_dsh.mjs` 完整还原 13/13 回归集）**：自 `refs/heads/main:scripts/check_dsh.mjs` 完整恢复第 13 条单测 `PBI-112: chunker handles >=17.5KB 45+ method tables...`（含 `effectiveChunkBudget`、`splitSkillBody` 导入），并在第 12 条 `Sprint 33 (PBI-118)` 测试中恢复 6 项 `.fp` 与双端承诺安全／同构回归（`poisonedBase/ideo-scrum-commitments` 符号链接目录读写双拒、`victim.fp -> sentinelFile` 防截断与 `RL3` `prune_ext` 符号链接免疫、`RM1`、`RL1` `0xE2` 边界、`RL2` POSIX `:` 反斜杠保留、`RS2` 重复顶层 JSON 元数据键 last-value-wins）。
   - **`B2`（`scripts/board_check/check.py` 新 `## 2.` PBI 抽取 3 处修复）**：① 无外层 `## 2.` 从 `### 2.1`/`### 2.2` 起扫时将终止正则收严为 `^###\s+(?![2]\.)`，避免 `#### Forecast` 子标题提前截断；② `SELECTED_PBIS_LINE_RE` 支持冒号内置加粗（`- **Selected PBIs:**`、`**选中条目：**`）并剥离词首尾 `*`，杜绝 `**` 混入条目号；③ 仅认显式 `Selected PBIs` / `选中条目` / `本期选中条目` / `入选条目` 行（与 `details/board.md:24` 严格一致），防止自由散文 `- **Forecast**: ...` 将普通英文词误拆为假 PBI token；同步在 `check.py selftest` 新增 3 组实测断言（用例数升至 **117**）。
2. **收口非阻塞项（`N1–N5`）**：
   - **`N1`（`scripts/stranger_test/{verify,driver}.py`）**：`GO_AHEAD_LINE` 与首分句剥离冒号后 `**` 等强调／反引号包裹，修复 `**Gate (How → Increment):** None` / `No` / `**阶段门（How → Increment）：** 无` 绕过 `^` 锚定否决词的漏判，并补齐 `driver.py selftest` 正反例。
   - **`N2`（`plugins/ideo-scrum-wiki/hooks/wiki-trigger.sh` + `check_dsh.mjs`）**：改用无 `RS=""` 的字符级深度感知 `LC_ALL=C awk` JSON 解析器，将 `"skill"` 严格限定于顶层 `"tool_input"` 对象（`depth == 2`），`.git` 边界补齐 `[ -e "$dir/.git" ] || [ -L "$dir/.git" ]`，并在 `check_dsh.mjs` 增补 `tool_response` 含同名 `"skill":"scrum-kernel"` 及多空行文本时的静默负例。
   - **`N3`（`dsh/index.js:128`）**：行内原始不可见 `U+FEFF` 字节替换为 ASCII 转义字面量 `﻿`。
   - **`N4`（`.gitignore:11`）**：看板生成说明路径更新为 `plugins/ideo-scrum-wiki/skills/wiki/details/board.md`。
   - **`N5`（`raws/07-board-departures-and-dual-host-boundary.md:49`）**：对齐 `details/board.md:24` 与 `check.py` 两级确定性抽取契约（标注正文／Map `PBI-xxx` 兜底仅属后续 Wiki 演进可选方向）。
3. **补强 PO 提出并经 SM 确认的两项 `5. Test` 边界规约（`14:18–14:23+08:00`）**：
   - 在 `plugins/ideo-scrum-wiki/skills/wiki/{SKILL.md,details/sprint.md,details/roles.md}` 与 `raws/{02,04}` 明确写死：① **Developer 到第 5 章前硬停手留白**（`4. Increment` 与 `5. Test` 间无 `Gate` 仅代表 Master 接手核验无需先向 PO 讨许可，绝不等于 Dev 可跨进第 5 章；Dev 完第 4 章提交后必保 `## 5. Test` 留空并停手交回 Master，严禁自填第 5 章或私派子代理代跑正式 `Test`）；② **Master 在 `5. Test` 护上下文的多手段独立验证调度清单**（按改动性质组合自动化测试／`validator` 执行子代理、干净上下文 `review`／对抗子代理、浏览器／隔离沙箱／临时 profile 运行态探针与只读 `stakeholder` Agent）。
4. **增量复检结果（`## 5. Test` 保持留空）**：
   - `sh -n` 双 hook 脚本 `exit 0`；`claude plugin validate --strict` 三处全 PASS；`node --test scripts/check_dsh.mjs` **13/13 PASS**（`wiki` 三分片渲染后分别为 `6,033 / 6,671 / 3,011 < 8,192` cp）；`check_docs.py` **204 链 0 错** + `--selftest` **19/19 PASS**；`board_check/check.py selftest` **117/117 PASS**；`stranger_test/driver.py selftest` **ok**；冻结红线（三核心内核、`dsh/chunks.js`、`AGENTS.md`、`CLAUDE.md`、`0.8.2` 版本号）**`0 B` diff**；全部修改文件 UTF-8 无 BOM 全 LF（零内嵌原始 `U+FEFF`），新增 diff 脱敏扫描 **`0` 命中**。

## 5. Test

> 独立测试执行方：Scrum Master（`# [master]-[main]-[manage sprint]`）+ `plugin-dev:plugin-validator`（显式 `model: haiku`，实报 `Gemini 4 Hydrogen (Medium)`）+ 独立只读 diff 复核子代理（`Explore`）。
> 证据与审阅基准：首轮全量只读 diff 审阅与 `plugin-validator` 在 **`7536913`** 执行，抓出 `B1`/`B2` 与 `N1–N5`；Developer 在 **`47c14b4`**（`7536913..47c14b4`，14 文件，`plugins/ideo-scrum/`、`dsh/chunks.js`、`AGENTS.md`、`CLAUDE.md` 与 `0.8.2` 版本号均为 `0 B` diff）一次性完成修复并补强 PO 两项 `5. Test` 边界规约；以下门禁与实测证据均在 **`47c14b4`** 上独立重取验证（停在 `Gate (Test → Close)` 前，未执行 Review / Retro / merge / tag / push）。

### 5.1 独立门禁与实测证据（基准：`47c14b4`；`7536913` 基线已承接）

| 门禁 / 验收项 | 独立复验结果 |
| --- | --- |
| **插件严格校验（`--strict` x3）** | `plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.` 三处 `claude plugin validate --strict` 全部 **PASS**（`RC=0`，0 warning） |
| **`plugin-dev:plugin-validator`（`model: haiku`）** | `7536913` 全量三目标 **PASS（0 阻塞 / 0 警告）**；`47c14b4` 针对更新后的 `wiki-trigger.sh`、`wiki` 技能与 `plugins/ideo-scrum/` `0 B` diff 复验 **PASS（0 阻塞 / 0 警告）** |
| **独立只读 diff 复核（`Explore`）与回弹复测** | `7536913` 审出 `B1`、`B2` 与 `N1–N5`；`47c14b4` 逐项独立复测闭环：`B1` 完整恢复 `PBI-112`（13/13）与 Sprint 33 六项安全／同构回归；`B2` 实测 `#### Forecast`、`*Selected PBIs:*`、中文冒号内置加粗及 `Forecast:` 自由散文 4 组用例全过；`N1` 4 组加粗冒号拒放行用例均返回 `False`、放行返回 `True`；`N2` 实测 `tool_response` 伪造 `skill` 输出为空、多空行格式化 JSON 正常输出 JSON、`-L .git` 已补齐；`N3` 还原 ASCII `﻿`；`N4` / `N5` 口径已对齐 |
| **双端单测（`node --test scripts/check_dsh.mjs`）** | **13/13 PASS**（`15.5s`；覆及双插件注册、`<=500` 描述、`<8,192` cp 分片、SGEP 2,501 字摘录 `0 B`、`Config` schema 与 `memory` 兼容别名、`commitments.sh`/`dsh/commitments.js` 同构、`wiki-trigger.sh` 正反例与伪造负例、Sprint 33 符号链接安全、`PBI-112` 分片极限） |
| **DSH `0.2.3-alpha.4` 真运行时隔离验证** | 经 `ELECTRON_RUN_AS_NODE=1` 加载本机 DSH `0.2.3-alpha.4` `app.asar` 真 `@deepseek-ai/schemastery` 与 `js-yaml` 验证（零触碰用户 `desktop`/`web` profile）：`dsh/index.js` 导出 `Config`（`type: object`、`VOLATILE: false`，默认 `wiki`、`memory`/`off` 合法、非法值抛错拦截）；`apply()` 在 `off` 时彻底卸载 `wiki`/`wiki-2`/`wiki-3`；`cordis.patch.yml` `!!js` 单源剥离 `agents/stakeholder.md` frontmatter（`3,871` 字，`NO_FM: true`），`tool-fs` 锁死 `{ write: false, edit: false }`、`tool-stakeholder` `maxDepth: 1` |
| **双端 Hook 语法与实时同构** | `sh -n` 两脚本均 **OK**；`commitments.sh` 与 `dsh/commitments.js` 在 Sprint 36 工作树实时输出逐字节一致（`PARITY: true`，`735` 字，含 `sprint-36` 承诺与 4 风险）；`wiki-trigger.sh` 仅对 `scrum-kernel`/`sprint-kernel` 及 `SessionStart: compact` 输出，对 `ideo-kernel`、`IDEO_SCRUM_RULES=off` 与 `tool_response` 伪造均静默 |
| **打包边界（`npm pack --dry-run`）** | **`0.8.2` · 98 文件 · `205,856 B`**（`raws/` `0` 混入、旧 `skills/memory/` `0` 混入、CC `hooks/` `0` 混入；完整包含 `agents/stakeholder.md`、3 命令与 `plugins/ideo-scrum-wiki/` 14 份技能文件） |
| **文档、看板与陌生人自测** | `scripts/check_docs.py` 7 文档 **204 链 `errors: []`** / `--selftest` **19/19 PASS**；`scrum/ProductBacklog.md` 34 条相对链接 **0 断链**；`scripts/board_check/check.py selftest` **117/117 PASS**（实读本仓抽出 `['PBI-116', 'PBI-125', 'PBI-126']`，0 warning）；`scripts/stranger_test/driver.py selftest` **ok** |
| **红线、禁追踪与卫生（含门禁第 8 条）** | 6 处冻结路径（三核心内核、`dsh/chunks.js`、`AGENTS.md`、`CLAUDE.md`）相对 `refs/heads/main` 全部 **`0 B` diff**；`plugins/ideo-scrum/**` 规约层反向引用 **`0` 命中**；仓根 `raws/` 8 份（`01–07` 全标 `status: immutable-raw`、`0` 本机路径）；`git ls-files references/` = **`0`**（diff 中 `ideo-scrum-memory-zh` **`0` 命中**）；活跃旧值清零（仅余 `CHANGELOG` / 历史归档 / 本冲刺变更记录 / 冻结 `AGENTS.md`）；全部新增／修改文本文件 UTF-8 无 BOM 全 LF（`CRLF=0`），脱敏扫描实密 **`0` 命中** |

### 5.2 DoD 与 `§1.2` 风险回标

- **Output Done（`ProductBacklog.md §1.3`）**：**4/4 满足**（① 源文忠实与授权合规：`ATTRIBUTION.md` 已补 `ideo-backlog-template.md §2.1` POV 填空句式归属 d.school Bootleg 2018，原典 `0 B`；② 自足、无死链与旧值：跨插件零 `../` 逃逸、活跃旧值清零、204 链 + 34 链 0 错；③ 双端共正文且校验通过：`--strict` x3、`plugin-validator` 0/0、`check_dsh` 13/13、DSH `0.2.3-alpha.4` 真 `schemastery` 实测通过；④ 日志看板同步、零泄密：`board_check` 实读匹配、`0.8.2` 同步、脱敏 `0` 命中、`references/` `0` 追踪）。
- **Outcome Done（`ProductBacklog.md §1.3`）**：**4/4 标「尚未观察」**（跨项目长期日常信号，待收官升级并在 Sprint 38 及后续实战中持续观察）。
- **`§1.2` Risk & Fear Questions 回标（4/4「是」）**：
  1. 阶段门禁、轻量 `How` 与 `go-ahead` 落点是否口径一致？→ **是**（3 纯骨架模板、3 命令、伴生 `wiki` 基板与 `raws/` 均对齐为 4 道冲刺 `Gate` + 4 道 IDEO `Gate` + 无孤立 `Go-ahead:` + 轻量 `How`，`verify.py` 经 `N1` 修复后实测通过）。
  2. 拆双插件后跨插件唤起、链接与双端真开关是否全链路通过？→ **是**（CC 双插件市场校验通过、`wiki-trigger.sh` 深度感知精准唤起且禁用/关闭零残留；DSH 真 `schemastery` 非 volatile `Config` 与 `apply()` 实测 `off` 真卸载）。
  3. `stakeholder` 下沉只读 Agent 后双端是否守住隔离、只读与角色卡边界？→ **是**（CC `agents/stakeholder.md` 锁死只读工具 + `disallowedTools`，DSH `cordis.patch.yml` 单源剥离 frontmatter + `write: false, edit: false` + `maxDepth: 1`；`.claude/agents/` 3 卡同步加固）。
  4. `raws/` 是否排除在发布包外、结构化分篇且保留 PO 原始判断与出处？→ **是**（8 份分篇封板 `immutable-raw`、`npm pack` `0` 混入、`0` 本机路径）。

### 5.3 留交 PO Review 拍板的遗留与收官清单

1. **2 处核心内核冻结边界 `Handback`（本期严守 `0 B` 未改）**：
   - `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md:22` 既有句 `"with no stage gates between modes"`（与新 4 道 IDEO `Gate` 存在表述张力）；
   - `plugins/ideo-scrum/skills/ideo-kernel/methods/cross-domain-reference-scan.md:42` 仍提及已退役的 `scrum/documents/`。
2. **非阻塞留痕（`N6`）**：`scrum/sprint/` 下 15 份迁移后的历史冲刺归档保留 `R100` 不回改（符合 `AGENTS.md` 历史归档原则，内含 38 处旧 `../../` 相对链）。
3. **收官合并时同步执行的磁盘清理确认**：
   - 依门禁通过线第 8 条，收官合入 `main` 时彻底删除磁盘上的主检出与工作树未追踪目录 `references/ideo-scrum-memory-zh/`；
   - 主检出未入库的 `scrum/documents/feedback/20261212-0903-solo-ai-sprint-sizing-not-human-fatigue.md` 已被收编进 `raws/04`，待 PO 在 Review 确认是否同步用 `feedback_tool.py done` 清理（未获确认前不动）。

（待 PO 审阅后签 `Gate (Test → Close)` 并指示是否执行 Review、Retro、合入 `main` 与收官清理。）
