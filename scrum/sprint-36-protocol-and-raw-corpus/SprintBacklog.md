# Sprint Backlog — Sprint 36 (protocol-and-raw-corpus)

> Started: 2026-12-12 | Branch: sprint-36-protocol-and-raw-corpus | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 36 Developer
> Now: Why 已定案，What（§2.2 Refinement）薄版框架已按 Scrum 要求落盘，待 PO 进场与 Developer 共同细化并放行进 How
> Waiting for PO: 进入 Developer 会话共同核清 §2.2 中的 6 项待决技术／协议议题，并确认结束 What、放行进入 How

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 协议定型、双插件可真关与个人意志原料成库：定稿精简的角色命令、双端通用只读外部视角与带显式阶段门禁的日志模板，把规约层拆成可真正启停的独立伴生插件骨架，并逐主题深度沉淀持久可溯源的个人方法论原料库，让新流程可立即真机试跑并为下期 Wiki 编译备齐高保真弹药。 |
| --- | --- |

本期纳入 `PBI-116`、`PBI-125` 与自 `PBI-109` 拆出的 `PBI-126`；`PBI-109`（LLM-Wiki / Knowledge Wiki Schema、编译／Analyzer／Lint 脚本、首次全量编译替换旧规约正文与增量维护闭环）留作 **Sprint 37（`sprint-37-wiki-compiler-cutover`）** 在本期合入升级后用新流程真机开跑。三核心内核对规约层零反向引用与全部第三方原典摘录 `0 B` 只读红线不变。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 阶段门禁、轻量 How 与 go-ahead 落点相互打架 | 定稿后的冲刺／IDEO 阶段间显式门禁（默认 PO 拍板、明确授权后 Master 代理）、够开工即止的 `How` 与 `go-ahead` 落点，在 3 命令、3 模板与过渡规约中是否口径一致，既不滑向瀑布详设也不削弱关键拦截？ |
| 拆双插件后跨插件唤起、链接或双端真开关失效 | 在 CC 禁用独立伴生插件后，规约层是否从 `/` 菜单与模型技能表彻底消失；启用时跨插件唤起、DSH `Config` schema 挂载期真卸载、承诺／护栏／风险注入与 `check_dsh.mjs` 是否全链路通过？ |
| stakeholder 下沉只读 Agent 后双端失衡或丢角色卡约束 | CC 只读 `stakeholder` Agent 与 DSH 对等配置是否均强制新鲜上下文且禁改源码，调用时强制带入 `ProductBacklog.md §2.1` 角色卡（优先项目专用卡），并守住 Sprint Review 仅由 PO／SM 唤起？ |
| raw 原料库混入发布包或沦为杂乱转录 | 持久 `raw/` 原料目录是否排除在双端发布包外、按主题结构化分篇且保留 PO 原始判断与出处，可供下期 LLM-Wiki 编译直接消费而不丢真意？ |

开期授权（`2026-12-12T09:22:08+08:00[Asia/Shanghai]`）：PO SeaPawn 确认双期切分与 `PBI-126` 拆分，定案上述 `§1.1 Sprint Goal` 与 `§1.2` 4 条风险，授权提交 `ProductBacklog.md`（`cec329b`，不提交 `scrum/documents/feedback/`）并在独立工作树启动 Sprint 36 Developer（`po-as-developer` 结对模式，Refinement 前召齐角色）；**未授权** `How`、施工、合并、打标或推送。定标当时 `§1.1` Sprint Goal 快照：「协议定型、双插件可真关与个人意志原料成库：定稿精简的角色命令、双端通用只读外部视角与带显式阶段门禁的日志模板，把规约层拆成可真正启停的独立伴生插件骨架，并逐主题深度沉淀持久可溯源的个人方法论原料库，让新流程可立即真机试跑并为下期 Wiki 编译备齐高保真弹药。」

## 2. What

<!-- 本期试用 PO 2026-12-12 构想：What 阶段收敛为单节 Refinement（不写 Map 与 HMW，留待 ## 3. How 由 Developer 按需自用；待本期 PBI-126 正式定稿模板并同步 check.py 抽取锚点）。 -->

### 2.2 Refinement

采用 **Scrum 原典薄版 Refinement + `po-as-developer` 结对**：本节只锁定选中条目（Forecast）、验收条件草案、范围／只读红线、待 PO 与 Developer 共同拍板的 6 项开放议题，以及 DoD 与正式 Test 通过线；**不预写任何 `Map`、`HMW` 或 `How` 实现方案**（`How` 归 Developer 与结对 PO 自主规划）。

#### 本期选中条目与验收条件草案（Forecast，来源 `../ProductBacklog.md` `§3.1`）

| PBI | 主题 | 条目级可验收条件草案（不重复产品级 DoD） |
| --- | --- | --- |
| `PBI-116` | 全过程角色与 SuperAgent 编排约束（3 命令终态定稿） | 主插件角色命令收敛为 `scrum-master`、`developer`、`supporter` 3 个并按 SuperAgent 薄核思路定稿（清晰边界、原始引用短便签派单、不可变授权、超范围退单、Master 护上下文、有独立 Dev 时 Refinement 前召齐角色且解耦 worktree 限制）；在关闭伴生规约插件时 3 命令仍可维持最小闭环运作 |
| `PBI-125` | 规约层双端真开关（独立伴生插件骨架）与通用只读 Stakeholder Agent | 依托 `.claude-plugin/marketplace.json` 拆出独立伴生插件（暂定名 `ideo-scrum-wiki`），CC 禁用后从 `/` 菜单与模型技能列表彻底零残留，启用时跨插件唤起可用（本期平移过渡旧规约并消解硬冲突，正式 Wiki 正文留 Sprint 37 `PBI-109`）；DSH `dsh/index.js` 补导出 `export const Config` schema 实现挂载期真卸载；双端落地通用只读 `stakeholder` Agent（CC `agents/stakeholder.md` + DSH 对等可配方案，新鲜上下文、禁写／禁 `Bash`／禁再委派、调用时带入 `ProductBacklog.md §2.1` 角色卡且优先项目专用卡、Sprint Review 仅 PO／SM 唤起） |
| `PBI-126` | 3 模板与阶段门禁定型、`scrum/` 目录架构定案及持久 `wiki-raw/` 原料库采集 | 3 份日志模板终态定稿（收敛轻量 `How` 口径、冲刺与 IDEO 日志阶段间显式门禁默认 PO／书面授权后 Master 代理、`go-ahead` 落点裁决，同步校准 `departures` 与 `scripts/board_check/check.py` 抽取锚点）；定案完整 `scrum/` 目录架构；PO 与 Developer 逐主题深聊沉淀结构化、带出处的持久 `wiki-raw/` 原料库，且严格排除在双端发布包外 |

#### 范围边界与只读红线

- **明确不在本期**：`PBI-109`（LLM-Wiki / Knowledge Wiki Schema、编译／Analyzer／Lint 脚本、首次全量编译替换旧规约正文与增量维护闭环 → Sprint 37）、`PBI-100 / 111 / 124`（→ 以后）；主检出 `scrum/documents/feedback/` 中待处理的 solo+AI 冲刺切分反馈暂不入库（后续由 PO 决定是否收编进 `wiki-raw/`）。
- **只读 `0 B` 与架构红线**：
  1. 全部第三方原典摘录（38 篇 Stanford d.school Bootleg `Cleaned Transcription`、5 篇 `modes/*.md`、SG2020 与 SGEP 2026.1 摘录含 `sprint-kernel` 内联 `Sprint Backlog`）保持 **`0 B` 改动**。
  2. 三核心内核（`skills/{ideo-kernel,scrum-kernel,sprint-kernel}/` 及 `dsh/chunks.js` 短描述）继续保持 `memory / wiki / rules-layer` **零反向引用**（守住 Sprint 35 单向依赖解耦）。
  3. 未经 PO 直接授权，不改版本号（保持 `0.8.2`）、不改 `AGENTS.md` / `CLAUDE.md`、不执行 `merge` / `tag` / `release` / `push`。

#### 待 PO 与 Developer 共同拍板的 6 项开放议题（来自 Developer `cec329b` 一手只读摸底）

1. **双插件跨插件引用与真开关契约（`PBI-125`）**：伴生插件独立进 CC cache 目录后跨插件资源引用写法、主插件 3 命令无报错弱耦合伴生插件方式，以及 `commitments.sh` 中 `IDEO_SCRUM_RULES` 在 CC 侧保留兼容还是收口。
2. **DSH `Config` schema 与双端包路径（`PBI-125`）**：`dsh/index.js` Cordis `export const Config` 声明方式、伴生插件目录与 `package.json` `files` 白名单共用正文路径，以及 `scripts/check_dsh.mjs` 校验边界。
3. **`stakeholder` 只读 Agent 双端对齐（`PBI-125` / `PBI-116`）**：CC `agents/stakeholder.md` 最小只读工具白名单（是否含 `Skill`、显式禁写／禁 `Bash`／禁再委派），以及 DSH 侧可落地的对等只读 Agent 注册／配置形态。
4. **模板精简骨架与 `board_check` 新锚点（`PBI-126`）**：PO 初步构想（`What` 收敛为单节 `Refinement`、`Map`/`HMW` 迁入 `How` 且 `HMW` 挂 `Map` 上不挂 PBI）是否定案，以及 `scripts/board_check/check.py` 抽取本期 PBI 清单的新解析锚点。
5. **阶段门禁、轻量 `How` 与 `Go-ahead` 统一口径（`PBI-126`）**：冲刺与 IDEO 日志阶段间显式门禁格式（默认 PO vs 书面授权 Master 代理）、轻量 `How` 与首批工作项口径、`Go-ahead` 去留或前移（如「是否做 Scrum」等前置门禁）与 `departures` 校准。
6. **3 命令无规约层最小闭环与 `wiki-raw/` 规范（`PBI-116` / `PBI-126`）**：关闭伴生规约插件时 3 命令须自带的最小闭环边界，以及仓根 `wiki-raw/` 的分篇命名、出处元信息格式与逐主题深聊采集清单。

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

`What` 框架落盘记录（`2026-12-12T09:29:00+08:00[Asia/Shanghai]`）：按 PO `09:27:46+08:00[Asia/Shanghai]` 指示落盘 `§1 Why` 与 `§2 What`（`§2.2 Refinement` 薄版 Scrum 框架，不含 `Map` / `HMW` / `How`）；当前 `§1.1` Sprint Goal 快照：「协议定型、双插件可真关与个人意志原料成库：定稿精简的角色命令、双端通用只读外部视角与带显式阶段门禁的日志模板，把规约层拆成可真正启停的独立伴生插件骨架，并逐主题深度沉淀持久可溯源的个人方法论原料库，让新流程可立即真机试跑并为下期 Wiki 编译备齐高保真弹药。」**阶段门状态**：`What` 尚未结束，待 PO 与 Developer 共同完成上述 6 项 Refinement 拍板并由 PO 显式授权进入 `## 3. How`。

## 3. How

<!-- 待 PO 结束 What 并授权进入 How 后，由 Developer（与结对 PO）按「够开工即止」自主填写轻量方案（按需使用 Map / HMW / IDEO Ideate）、关键取舍与首批 <= 1 session 工作项表。 -->

| # | Work item | Output | Done when |
| --- | --- | --- | --- |

Go-ahead: Pending

## 4. Increment

<!-- 施工期间运行记录、认知修订、跨会话交接状态与阶段门决策。 -->

## 5. Test

<!-- 正式独立核验、Output Done 与 AC 证据、Outcome 信号、§1.2 风险回标与收官决定。 -->
