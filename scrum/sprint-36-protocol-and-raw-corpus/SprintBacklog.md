# Sprint Backlog — Sprint 36 (protocol-and-raw-corpus)

> Started: 2026-12-12 | Branch: sprint-36-protocol-and-raw-corpus | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: SeaPawn + Sprint 36 Developer
> Now: 已按 PO 2026-12-12T10:41 终态定案重组 ## 2. What（保留 §2.1 Map 纯体验流 + §2.2 Refinement，彻底删除冲刺 HMW 与 PBI 耦合），放行 Sprint 36 Developer 按纯 Scrum 轻量要求重写 ## 3. How
> Waiting for PO: 待 Sprint 36 Developer 重写完成 ## 3. How 后汇总呈报，由 PO 审定并决定 How → Increment 放行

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

| PBI | 主题 | Size（待 Dev 复核） | Outcome Criteria（价值意图） | Acceptance Criteria（条目级产出标准，不重复产品级 DoD） |
| --- | --- | --- | --- | --- |
| `PBI-116` | 全过程角色与 SuperAgent 编排约束（3 命令终态定稿） | M（待复核） | 日常多会话协作按 3 条极简命令即可守清职责边界、免闭门二传失真，关闭规约层时依然能跑通基本协作 | 主插件角色命令收敛为 `scrum-master`、`developer`、`supporter` 3 个（删 `commands/stakeholder.md`）并按 SuperAgent 薄核思路定稿（清晰边界、原始引用 + `≤ 30` 词短便签派单、不可变授权、超范围退单、Master 护上下文、有独立 Dev 时 Refinement 前召齐角色且解耦 worktree 限制、并行小冲刺 WIP 护栏）；关闭伴生规约插件时 3 命令配合三核心内核、3 模板与承诺注入仍可维持最小闭环运作 |
| `PBI-125` | 规约层双端真开关（独立伴生插件骨架）与通用只读 Stakeholder Agent | M（待复核） | 用户在双宿主桌面端可一键真正关闭个人规约层（不留菜单／上下文噪声），外部视角审阅的隔离与只读要求从口述升级为宿主硬约束 | 依托 `.claude-plugin/marketplace.json` 拆出独立伴生插件 **`ideo-scrum-wiki`**（`./plugins/ideo-scrum-wiki`，内设技能 **`wiki`**，CC 调用 `ideo-scrum-wiki:wiki`），CC 禁用后从 `/` 菜单与模型技能列表彻底零残留，启用时跨插件唤起可用（本期平移微调过渡旧规约并消解硬冲突，正式 Wiki 正文留 Sprint 38 `PBI-109`）；DSH `dsh/index.js` 补导出 `export const Config` schema（默认 `'wiki'` 兼容 `'memory'` 别名与 `'off'`）实现挂载期真卸载；双端落地单源通用只读 `stakeholder` Agent（CC `agents/stakeholder.md` + DSH 对等可配方案，新鲜上下文、禁写／禁 `Bash`／禁再委派、调用时带入 `ProductBacklog.md §2.1` 角色卡且优先项目专用卡、Sprint Review 仅 PO／SM 唤起） |
| `PBI-126` | 3 模板与阶段门禁定型、`scrum/` 目录架构定案及持久 `raws/` 原料库采集 | L（待复核） | 新模板与阶段门禁可立即升级用于 Sprint 38 真机试跑（不滑向瀑布详设、权责清晰、无冲刺 HMW 八股），且高保真个人方法论原料库成体系落盘，让下期 Wiki 编译有据可循 | ① 3 份日志模板终态定稿：`SprintBacklog.md` 保留 `§2.1 Map`（纯目标态体验图、按需）与 `§2.2 Refinement`，**彻底删除冲刺中所有 `HMW` 与 `\| HMW \| PBI \|` 耦合**（`HMW` 留守 `ideo-kernel` 纯按需调用）；`## 3. How` 回归纯 Scrum 轻量方案（「够开工即止 + 执行中可改」、删旧固定 4 列 `Work item` 表与孤立 `Go-ahead:`，不含 `Map` 与 `HMW`）；冲刺与 IDEO 日志各执行章末统一显式阶段门禁（默认 PO 拍板，仅 PO 书面授权后 Master 代理并留据；产品日志不设），同步校准 `departures`；② `scripts/board_check/check.py` 适配新锚点（扫 `## 2.` 首张含 `PBI` 列表 + 行内 `Selected PBIs:` 兜底，100% 向后兼容）且 `selftest` 全绿；③ 定案完整 `scrum/` 目录架构；④ PO 与 Developer 逐主题深聊沉淀结构化、带出处元信息的持久仓根 **`raws/`** 原料库，严格排除在 `docs/` 与双端发布包外 |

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
- **Outcome Done 与风险回标口径**：`ProductBacklog.md §1.3` 的 4 条 `Outcome Done` 属跨项目长期使用信号，本 Test 诚实记为「尚未观察」（不阻断本次 Test）；`§1.2` 的 4 条风险须逐条回标 `是 / 否 / 尚未观察` 且均不得为「否」。

阶段门（What → How）：`2026-12-12T10:41:02+08:00[Asia/Shanghai]` — PO SeaPawn 拍板终态（保留 `§2.1 Map` 纯体验流、`§2.2 Refinement`，彻底删除冲刺 HMW 与 PBI 耦合，`## 3. How` 回归纯 Scrum 轻量要求），授权重组织本冲刺日志并放行 Sprint 36 Developer 按最新方案重写 `## 3. How`（仅授权修改并提交本冲刺日志 `SprintBacklog.md`；**未授权** `Increment` 源码施工、合并、打标或推送）。放行当时 `§1.1` Sprint Goal 快照：「协议定型、双插件可真关与个人意志原料成库：定稿精简的角色命令、双端通用只读外部视角与带显式阶段门禁的日志模板，把规约层拆成可真正启停的独立伴生插件骨架，并逐主题深度沉淀持久可溯源的个人方法论原料库，让新流程可立即真机试跑并为下期 Wiki 编译备齐高保真弹药。」

## 3. How

<!-- 已由 PO 于 2026-12-12T10:41:02+08:00[Asia/Shanghai] 放行按最新定案重写 ## 3. How（纯 Scrum 轻量方案）：
     - 本节不再放 Map 与 HMW（Map 已归 §2.1，冲刺 HMW 已彻底删除），不再沿用旧 4 列 Work item 固定表；
     - 复核 Forecast 表 3 条 PBI 的 Size，保留并精修 PO 已确认的三棒推进节奏（第 1 棒 raws/ 深聊 → 第 2 棒 3 命令 + 1 Agent + 3 模板定稿 → 第 3 棒同步 Sprint 37 main 基线后 AI 独立工程收口）、核心技术取舍（ideo-scrum-wiki:wiki、DSH Config 与只读 stakeholder 探路原型、check.py 新锚点、raws/ 规范）与并行 Sprint 37 零冲突边界（绝不碰 sprint-map.md / how-might-we-questions.md / 三核 SKILL.md）；
     - 完成后仅提交 SprintBacklog.md，停在阶段门（How → Increment）向 SM 回报呈 PO。 -->

## 4. Increment

<!-- 施工期间运行记录、认知修订、跨会话交接状态与阶段门决策。 -->

## 5. Test

<!-- 正式独立核验、Output Done 与 AC 证据、Outcome 信号、§1.2 风险回标与收官决定。 -->
