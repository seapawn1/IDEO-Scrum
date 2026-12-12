# Product Backlog — IDEO-Scrum

> Product Owner: SeaPawn | Started: 2026-07-22

## 1. 产品

### 1.1 Product

| 承诺 | IDEO-Scrum——面向单人与 AI 协同的跨宿主方法论插件，以 Scrum Sprint 为唯一交付主轨、IDEO 五模式为按需探索工具箱，引导人与多 AI 会话把项目从想法推进到可验收增量。 |
| --- | --- |

> **形态与边界**：当前作为 Claude Code 插件与 DeepSeek Harness（DSH）bundle 分发、共用同一份方法论正文；只提供方法论引导、流程规约与轻量化辅助工具（角色入口、三核心内核 Skill 与可开关的 Memory 规约层、日志模板、承诺／护栏／风险双端注入、只读离线看板），不做项目管理软件或团队协同平台（不接 JIRA / Linear，不另存任务状态），也不做通用大模型执行或编排底座。所有事实与状态只留在项目的 Markdown 日志与 Git 历史中。

### 1.2 Product Goal

| 承诺 | 实战可用与机制自洽：让插件在多项目、多会话的真实日常使用中（Claude Code 与 DSH）稳定运转——AI 少靠口述也能守住承诺与角色边界、长会话不因篇幅与检索失控，且 IDEO 探索与 Scrum 交付同样成熟顺手。 |
| --- | --- |

> **长期愿景（表外，不进承诺）**：成为单人与 AI 长期协同的随身方法论底座——从规则集演进为结构化、可互链、忠于原文的方法论知识库，让懂或想学 Scrum 与设计思维的人都能直接拿来用。
> **常态**：日常使用中攒下的小修小补随时登记、按需开小冲刺处理，不单列为目标。

### 1.3 Definition of Done

**Outcome Done**

| 护栏 | 信号 |
| --- | --- |
| 角色守规约、少靠口述 | 多项目日常按角色入口即可守住承诺、门禁与边界，同类纠偏不反复出现 |
| 压缩重开与换端可续接 | 压缩、重开或在 CC / DSH 间切换时，仅凭日志与 hook 即可接稳现状与下一步 |
| IDEO 先发散、助拍板 | 模糊或有分歧时先发散后收敛，给出实质差异备选并留存测试证据 |
| 凭公开文档可走通首冲刺 | 懂 Scrum 的新用户仅凭插件与公开文档即可完成安装、首冲刺与看看板 |

**Output Done**

| 护栏 | 标准 |
| --- | --- |
| 源文忠实与授权合规 | 第三方摘录忠实原版、文件头与 `ATTRIBUTION.md` 一致，严守 CC BY-NC-SA 非商业边界 |
| 自足、无死链与旧值 | 不依赖未言明私有环境；文档与内部链接零死链，改名／迁移后活文件旧值清零 |
| 双端共正文且校验通过 | CC 与 DSH 共用 `plugins/ideo-scrum/` 正文；`claude plugin validate --strict` 与 `check_dsh.mjs` 通过（动结构／hook 补跑 `plugin-validator`） |
| 日志看板同步、零泄密 | 产品日志、冲刺日志与看板一致，原型不混入增量，版本号与中英 README 同步，零凭据／令牌残留 |

> 全产品通用底线；无头回归、触发与陌生人体验测试仅在 PO 点名或单条 PBI 要求时运行；日期用 UTC+8，操作细则见 [AGENTS.md](../AGENTS.md)。

## 2. Context

### 2.1 Stakeholders

> 召唤独立 Stakeholder 子代理时指定一行作为角色卡，它只看「视角与边界」允许的范围；Supporter 为常驻支持会话（SGEP 中 Stakeholder 的一种），不替代独立外部审阅。

| 谁 | 想要什么 | 视角与边界 | 何时召唤 |
| --- | --- | --- | --- |
| **SeaPawn（PO，人）** | 在多项目日常里顺手落地 IDEO + Scrum，把握产品方向与关键品味 | 唯一人类角色；拥有 Product / Sprint Goal、优先级、阶段放行、承诺变更与对外发布决定权 | 每个阶段门禁、冲刺事件、方向与品味裁决 |
| **熟手**（重度 solo 开发者） | 跨项目、跨宿主（CC / DSH）流程自动跟着插件走，不用反复口述规矩，断线或压缩后能接上 | 可看全部：插件、产品日志、冲刺日志、实战反馈 | Sprint Review 看增量；改规约、模板或 hook 前验顺手度（.claude/agents/veteran-user.md） |
| **陌生人**（首次安装者） | 装上就知道第一句说什么、术语清楚，不问作者也能走完首个冲刺 | 仅看插件、`README` 及其直链文档（不看本仓内部日志与作者记忆） | 体验测试；Review 涉及入口、快速上手、术语或安装迁移时（.claude/agents/first-time-user.md） |
| **读者**（公开分享受众） | 不装插件也能读懂并套用 solo + AI 的 Scrum 与设计思维做法 | 仅看公开发布的文章、网页或视频，或本次召唤明确交付评审的待发布分享草稿（不看本仓其他内部日志与作者记忆） | 公开方法论分享草稿评审（PBI-12）（.claude/agents/public-reader.md） |
| **Supporter**（常驻 AI 秘书） | 交代的事说得清、有出处，账面与实际一致，待 PO 问题一次收齐不漏 | 按 PO 或 SM 要求整理产品日志（仅登记／更新已敲定事项）、刷新看板、汇总进度、原话传话；**不负责**排序、定目标、拍板、审阅或改插件源码，冲刺与 IDEO 日志由各自会话维护，范围／条目变更与放行决定须经 SM 转交与记录；权限／配置／`CLAUDE.md`／`AGENTS.md`／推送／发版仅在 PO 授权后原话转达（宿主确认仍在执行会话完成） | 登记 PBI、刷新看板、汇总进度、归集 `Waiting for PO` 与跨会话传话 |
| **下游项目 AI 会话**（SM / Dev / 子代理） | 入口顺序明确、原文按需直达、描述与正文不被关键截断、上下文可控 | 仅靠插件核心内核、可开关的 Memory 规约层（`IDEO_SCRUM_RULES=off` 或 DSH `config.rules = "off"` 时跳过）与所在项目日志运作，不依赖作者私人配置 | 无头回归、触发测试、跨宿主加载与长会话上下文验证 |
| **AI 宿主平台**（CC / DSH，非人） | 清单、frontmatter、hook（POSIX `sh`）、bundle 入口及描述/上下文预算符合宿主契约 | Claude Code marketplace 规范与 DeepSeek Harness bundle 规范 | 改结构/清单/hook、改分发适配、宿主版本升级前后 |

### 2.2 Architecture

```mermaid
flowchart TD
    PO(["PO（solo 开发者，人）"])
    AI["AI 角色会话（SM / Dev / 独立 Stakeholder）"]
    SP["Supporter（常驻支持）"]

    H["① 安装与宿主入口（Claude Code 插件 / DSH bundle，共用正文）"]
    R["② 召唤角色加载内核（ideo → scrum → CC主角色/按需 sprint → 可选 Memory）"]
    PB["③ 产品日志（Product · Goal · DoD · Context · PBI）"]
    IDEO["IDEO 五模式工具箱（共情 · 定义 · 构思 · 原型 · 测试；多轮开 IdeoBacklog）"]
    PL["④ Sprint Planning（Why → What 精化 → How 方案计划）"]
    GA["⑤ PO 放行（go-ahead）"]
    INC["⑥ Increment 施工（原型不进增量）"]
    TST["⑦ Test 与独立审阅（核验 DoD 与验收条件）"]
    REV["⑧ Sprint Review（归档冲刺/IDEO 日志 · 保鲜产品日志）"]
    RET["⑨ Retrospective（可复用教训分条写入记忆）"]
    OBS["态势与防漂移（承诺／护栏／风险注入 · 规则开关 · 只读离线看板）"]

    E(["交付达标增量，持续推进 Product Goal"])

    PO --> H
    H --> R
    AI --> R
    R --> PB
    SP -. "整理日志 / 刷新看板 / 原话传话" .-> PB

    PB --> PL
    IDEO -. "白纸或目标不清：Empathize / Define" .-> PB
    IDEO -. "Why/What/How：Empathize / Define / 按需 Ideate" .-> PL
    PL --> GA
    PO -. "阶段门禁授权" .-> GA
    GA --> INC
    IDEO -. "假设验证：低保真原型" .-> INC
    INC --> TST
    IDEO -. "学习型用户测试（区分于 DoD 验收）" .-> TST
    TST --> REV
    IDEO -. "已收尾日志归档至 documents/ideo/" .-> REV
    REV --> PB
    REV --> RET
    RET --> E
    REV --> E

    PB -. "只读" .-> OBS
    PL -. "只读（活冲刺日志）" .-> OBS
    IDEO -. "只读（若开 IdeoBacklog，仅看板）" .-> OBS
    OBS -.-> PO
    OBS -.-> AI
```

#### 产品组成与宿主边界

| 层 | 仓库位置 | 职责 | 宿主覆盖 |
| --- | --- | --- | --- |
| 核心方法论内核 | `plugins/ideo-scrum/skills/{ideo-kernel,scrum-kernel,sprint-kernel}/` | 单向被依赖（零 `memory`／`rules-layer` 反向引用）：`ideo-kernel`（开放触发，单一 `## Use Protocol`，`modes/` 5 篇 + `methods/` 42 篇含 38 篇 Bootleg 2018 与 4 篇原创 MIT，5 列方法表）、`scrum-kernel`（召唤触发，SG2020／SGEP v2026.1 与 4 份工件摘录）、`sprint-kernel`（召唤触发，5 份事件摘录、`methods/` 3 篇原创 MIT 冲刺专属方法与五阶段按需 IDEO 映射，零 `CC BY-NC-SA`） | CC & DSH 共用 |
| 可开关规约层（Memory） | `plugins/ideo-scrum/skills/memory/` | 单向引用三核心内核，承载全角色共享规则清单与 `details/` 细则（含起草必读细则、模板映射与 `details/board.md`）；默认启用，可用 `IDEO_SCRUM_RULES=off` 或 DSH `config.rules = "off"` 关闭（预留 `wiki` 槽位） | CC & DSH 共用 |
| 角色入口与 DSH 适配 | `plugins/ideo-scrum/commands/`、`dsh/`、`cordis.patch.yml` | `scrum-master`、`developer`、`stakeholder`、`supporter` 四角色入口；CC 中 SM／Dev 按序加载三核 + 可选 Memory，`stakeholder`／`supporter` 加载 `ideo`／`scrum` + 可选 Memory；DSH 预载 `ideo`／`scrum` + 可选 Memory（`sprint-kernel` 按需加载），并由 `dsh/chunks.js` 承担 ≤500 字符短描述与 <8,192 码点分片、`dsh/index.js` 承担挂载期规约层开关与压缩重装提示（含 `dsh/locale/{en,zh}.json`） | 正文共用；入口与预算各自适配 |
| 日志模板与只读看板 | `plugins/ideo-scrum/template/`、`plugins/ideo-scrum/board/` | 产品／冲刺／IDEO 三份日志模板，与 `board/scrum-board-template.html` 单页只读离线看板（看板约定在 `skills/memory/details/board.md`） | CC & DSH 共用 |
| 承诺与风险注入 | `plugins/ideo-scrum/hooks/`（`hooks.json`、`commitments.sh`）、`dsh/commitments.js` | 注入 `Product`、`Product Goal`、`§1.3` DoD 护栏（仅认 `Guardrail`／`护栏`）与单开冲刺 `Sprint Goal` 及 `§1.2` 本期风险（`Risk`／`风险`首列）；可用 `IDEO_SCRUM_COMMITMENTS=off` 关闭。CC 挂在 `SessionStart` 与 `UserPromptSubmit`（并传递非默认 `IDEO_SCRUM_RULES` 状态）；DSH 通过命名上下文 `ideo-scrum:commitments` 每轮重读工作区 | CC & DSH 各自适配 |
| 清单、文档与校验 | `.claude-plugin/marketplace.json`、`plugins/ideo-scrum/.claude-plugin/plugin.json`、`package.json`、`ATTRIBUTION.md`、`CHANGELOG.md`、`README*.md`、`docs/`、`scripts/`、`.claude/agents/` | CC 市场／插件清单与 DSH 包配置；授权署名、更新记录、中英 README、`docs/`（`quick-start*.md`、`maintaining*.md`、`glossary.md`）；校验脚本（`check_dsh.mjs`、`check_docs.py`、`board_check/check.py`、`stranger_test/`）；`.claude/agents/` 三张角色卡仅本仓自用，不随插件分发 | 仓库级 |

## 3. Product Backlog Items

> 编号仅作唯一枚举，不代表优先级；精化列只记决定、来源与开放点，做法留到冲刺日志（PO 2026-11-13）。七列写法见插件 Memory 的 `item-columns`。

### 3.1 当前的 PBI

| 编号 | 标题 | 用户故事 | 架构定位 | 当前状态 | 规模 | 精化 |
| --- | --- | --- | --- | --- | --- | --- |
| PBI-12 | 方法论分享——公开系列 | 作为读者，我想要一套公开的方法论分享（系列文章、网页或视频），讲清 solo + AI 怎么用 Scrum 和设计思维，以便不装插件也能学会、用到自己的项目里 | 产品之外：分享线 | 以后 | L | 置顶 #1（PO 2026-12-09 指定放首行，暂不选）：尚未成熟，预计结合 SuperAgent 理论再构思；公开发布前须核 d.school 非商业授权并经 PO 确认。素材：[ExpertNotes.md](documents/ExpertNotes.md)、`git show 3f43476:scrum/documents/five-stage-mapping.svg`（旧三段图，用前需改）。来源：2026-10-24 PO 改为方法论分享。 |
| PBI-100 | DSH 深度原生插件重构 | 作为用 DSH 的熟手，我想把 DSH 重构为深度原生插件（含自定义模式与 Web UI，同时共用核心方法论正文），以便摆脱组合式分发限制、发挥 DSH 原生能力 | 分发：DSH（①② 入口与宿主适配） | 以后 | L | 置顶 #2（PO 2026-12-09 指定放 `PBI-12` 后，远期做；原第一步「现行薄壳原型解耦与截断修复」已于 Sprint 32 / `PBI-112` 完成）。本条聚焦深度原生 Cordis 插件重构：自定义 Web UI、专属 `IDEO-Scrum` 模式、原生配置与钩子。**底线**：核心方法论正文继续单源共用，不分裂两套规则；涉及大量 tradeoff 待后续细聊。 |
| PBI-111 | 可选自动做梦／自演化机制 | 作为 PO，我想有一个可开关的自动「做梦」机制，定期扫描本地项目记录并提出或执行对插件自身的改进，以便插件能随真实使用持续自演化 | 插件：自演化扩展（DSH 优先／CC 待研） | 以后 | L | 置顶 #3（PO 2026-12-09 指定放 `PBI-12`、`PBI-100` 下，远期做；来源 `FB-007` LLM-Wiki 机制）。与 `PBI-109`（静态互链 Wiki，不做梦）并列独立，作为额外可选开关；DSH 侧较易落地，Claude Code 侧难度较高，需评估安全与人工确认边界。 |
| PBI-124 | 看板系统重新设计（维护方式、整体模板与插件图标） | 作为 PO，我想重新设计整个看板系统（包含维护方式与整体 HTML 模板）及插件图标，以便看板与插件在视觉与日常维护体验上统一、简洁顺手 | 插件：`plugins/ideo-scrum/board/`、`plugins/ideo-scrum/icon.png`、看板约定与 `scripts/board_check/` | 以后 | 待估 | 来源：2026-12-10 PO 提出，放「以后」组末尾（排 `PBI-12`、`PBI-100`、`PBI-111` 之后）。整体重做看板维护机制与 HTML 模板，届时拟借助 Claude Design 设计；**2026-12-12 PO 补充**：更新看板系统时一并重新设计插件图标 `plugins/ideo-scrum/icon.png`（届时同步检视 DSH 图标导出与伴生插件图标视觉一致性）。 |
| PBI-109 | 方法论 Wiki 重构：以互链维基百科替代纯 Memory | 作为 PO，我想把现行 Memory 规则集重构为遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链方法论维基百科（正式替换过渡旧规约），以便沉淀更系统、有据可查且可增量自演进的方法论理解 | 插件：独立伴生插件 `ideo-scrum-wiki`（及编译／Lint 脚本） | 待选 | L | 来源：`FB-005`（2026-11-29 互链方法论维基百科），并承接 PO 2026-12-09 对原 `PBI-101` 的意图（「Memory 已定型，重新设计即做成 Wiki」），另并入 `SP-2`（`product-log-changes` 变更历史留 Git 与归档）与 Sprint 35 延后项 `N3–N6`。不含自动做梦（已拆入 `PBI-111`）。**双期切分（PO 2026-12-12 拍板并复核确认不合并）**：协议／3 命令／3 模板／门禁／`scrum/` 架构、双插件骨架与持久 `raws/` 原料库采集拆入 `PBI-126` 并同 `PBI-116`、`PBI-125` 进 **Sprint 36**；本条预定 **Sprint 38（`sprint-38-wiki-compiler-cutover`，待 36、37 收口后专心开跑）**，预设目标：「可自演进且有据可查的方法论 Wiki：用遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链 Wiki 正式替换独立插件内的过渡旧规约，配齐结构与矛盾校验脚本，并跑通『新反馈入原料库 → AI 增量编译 → diff 审阅』的长期维护闭环。」**扫描范围与权威分层（PO 2026-12-12 确认，冲突时上层覆盖下层）**：① **L0 只读基底**（一致性护栏，不改写）：36 终态三核心内核、3 命令、`agents/stakeholder.md`、3 模板、`hooks/`、`board/`、`dsh/`（零冲突、零 `CC BY-NC-SA` 搬运）；② **L1 最高权威主原料**：仓根 `raws/` + 4 条关键本地会话转录（本仓主 SM 会话 35/36/37 拍板段 + Sprint 35/36/37 独立 worktree Developer 结对转录，预处理仅抽对话正文、剥离工具输出并脱敏，用于 Analyzer 漏料对照）；③ **L2 历史经验与实战教训**：36 平移的过渡旧规约 15 份（逐条标保留/改写/作废）、本仓项目记忆库中跨项目通用方法论条目（排除本仓工程技）、`ProductBacklog.md`、`scrum/documents/feedback/`、v0.8 后冲刺归档（`sprint-28`～`37*.md`）与 `ExpertNotes.md`；另含可选轻捞：按关键字扫其它实战仓记忆标题，由 PO 勾挑纳入；④ **L3 结构蓝本**：本地 `references/karpathy-llm-wiki/`、`references/anthropic-knowledge-wiki/`、`references/dsh-superagent-prototype-zh/` 与 `docs/` 术语对齐；**显式排除**：临时测试转录、其余早期杂散转录、已淘汰 Design Sprint / 4 列工作项 / 冲刺常驻 HMW 旧口径、原始 PDF/DOCX 与一切本机路径／隐私。核心页由 PO 逐页审定，每条规则强制挂出处（Provenance）并由 Analyzer 对照原件核查。 |
| PBI-116 | 全过程角色与 SuperAgent 编排约束（3 命令终态定稿） | 作为 PO，我想结合 SuperAgent 原型从全过程视角梳理各角色的分工、编排与上下文边界（收敛为 3 个角色命令），以便多会话协作边界严明、不臃肿且为 Wiki 奠定清晰的角色骨架 | 插件：角色入口 `commands/`（联动 `PBI-125`、`PBI-126`） | 在 Sprint 36 | 待估 | PO 2026-12-09 新增构想，2026-12-12 拍板纳入 **Sprint 36**（参考已译 `references/dsh-superagent-prototype-zh/`）。核心诉求：① 结合 `PBI-125` 将 `stakeholder` 下沉为只读 Agent，角色命令收敛为 **3 个**（`scrum-master`、`developer`、`supporter`），按 SuperAgent 薄核思路定稿；② 收纳 `FB-001`（Super-agent 角色映射）、`FB-006`（Master 保护上下文：维护产品与冲刺日志，不写代码、不做大段多轮外部检索/源码通读，调研交 Dev/子代理、审阅交 Stakeholder）、`FB-002`（Refinement 归属）、`SP-4`（Why 后召 Dev 进 What 或由 Master 代劳）、`SP-3`（并行小冲刺 WIP 护栏）、`refinement-summon-all-roles`（有独立 Dev 时 Refinement 前召齐全部角色，并解耦角色权责与宿主 worktree 限制，无 Dev 时免重仪式）；③ 吸收 SuperAgent 派单（原始引用+短便签）、不可变授权、超范围退单等纪律，待 Sprint 36 Refinement 与 Developer 结对细化。 |
| PBI-125 | 规约层双端真开关（独立伴生插件骨架）与通用只读 Stakeholder Agent | 作为 PO，我想把个人规约层拆成独立伴生插件并在双端实现真正的可视化启停（关闭后零残留），同时将 Stakeholder 下沉为双端可配的通用只读 Agent，以便按需减载且把外部视角的隔离与只读要求升为宿主硬约束 | 插件／分发：`.claude-plugin/marketplace.json`、独立伴生插件 `ideo-scrum-wiki`、`dsh/` 与 `agents/stakeholder.md` | 在 Sprint 36 | 待估 | 来源：2026-12-10 PO 提出，2026-12-12 拍板确认方向并纳入 **Sprint 36**。包含两块：① **双插件真开关骨架**：趁 Sprint 35 已完成三核心内核单向零依赖解耦，依托 `.claude-plugin/marketplace.json` 拆出独立伴生插件（暂定名 `ideo-scrum-wiki`），CC 禁用后从 `/` 菜单与模型技能列表彻底零残留；本期先平移并微调过渡旧规约（改跨插件技能名引用、消除与新模板／命令的硬冲突，正式 Wiki 正文留 Sprint 37 `PBI-109` 替换）；DSH 侧在 `dsh/index.js` 为 `config.rules` 补导出 Cordis `export const Config` schema（挂载期真卸载），并核通双端承诺／护栏／风险注入与校验脚本。② **通用只读 `stakeholder` 独立 Agent（双端可配）**：PO 确认 `stakeholder` 从命令下沉为只读 Agent（原 4 命令收敛为 3 命令）；CC 提供 `agents/stakeholder.md`（新鲜上下文 + 只读、禁写／禁 Bash／禁再委派），DSH 设计可操作的对等配置／注册方案（正文同源），调用时要求带入 `ProductBacklog.md §2.1` 角色卡（优先项目专用卡）并守住 Sprint Review 仅由 PO／SM 唤起。具体实现与细节待 Sprint 36 Refinement 与 Developer 商定。 |
| PBI-126 | 3 模板与阶段门禁定型、`scrum/` 目录架构定案及持久 `raws/` 原料库采集 | 作为 PO，我想把 3 份日志模板、阶段门禁与轻量 `How` 定稿，讲清整个 `scrum/` 目录架构，并逐主题深度沉淀持久可溯源的个人方法论原料库，以便新流程可立即升级试跑并为 Sprint 38 的 LLM-Wiki 编译备齐高保真原料 | 插件与仓根：`template/`、`scripts/board_check/` 与仓根不入包目录 `raws/` | 在 Sprint 36 | 待估 | 来源：2026-12-12 PO 拍板从 `PBI-109` 拆出纳入 **Sprint 36**。包含三块：① **3 份模板与门禁／规划深度定型（PO 2026-12-12 终态定案）**：`SprintBacklog.md` 的 `## 2. What` 保留 `### 2.1 Map`（纯目标态体验 `Map`，按需）与 `### 2.2 Refinement`（Scrum Forecast 与精化），**彻底删除冲刺中的 `HMW` 及 `| HMW | PBI |` 耦合**（`HMW` 留守 `ideo-kernel` 纯按需调用）；`## 3. How` 回归纯 Scrum 轻量方案（「够开工即止 + 执行中可改」，高不确定性先小原型探路，守住 Developer 自主出方案红线，删旧固定 4 列工作项表与孤立 `Go-ahead:`，同步校准 `departures`）；冲刺与 IDEO 日志阶段间增设统一显式门禁（产品日志不设；默认须 PO 同意，仅在 PO 明确书面授权后可由 Master 代理并留据）；同步适配 `scripts/board_check/check.py` 改从 `## 2.` Forecast 表／行内锚点抽取 PBI。② **`scrum/` 完整目录架构定案**：厘清各子目录、活日志、归档与看板的职责及关系（供 `raws/` 与下期 Wiki 完整阐述）。③ **持久仓根 `raws/` 原料库深度采集（不入 `docs/` 与双端发布包）**：PO 与 Developer 逐主题深聊现行 `Memory` 每一块、SuperAgent 映射与个人意志，逐篇整理落盘为结构化不可变原料文档（`scrum/documents/feedback/` 中待处理的 solo+AI 冲刺切分反馈暂留收件箱、后续按需收编）。 |

### 3.2 已完成 / 已关闭的 PBI

> 每个冲刺一行，列出条目编号，细节见出处与 git 历史（PO 2026-11-13：条目多了按条列读不完，偏离原 product-log「每条一行」约定）。Sprint 08 起，出处是 `scrum/documents/` 里归档的冲刺日志。

| 冲刺 | 条目 | 结果 | 出处 |
| --- | --- | --- | --- |
| 1.x（至 2026-08-30） | PBI-1～11 | 1.x 以 v1.0.2 收官；PBI-7～11 于 08-30 废弃 | git 历史；记忆档 sprint-01～05 |
| Sprint 06（2026-08-31～10-24，v2.0.0→v3.2.0） | PBI-13 角色体系（撤销）、14 设计阶段快原则、15 ideo 与设计冲刺融合（关闭）、16 双内核联动；17、18 并入 23，19 并入 20 | 双内核成形 | tag `v2.0.0`、`v3.1.0`；记忆档 sprint-06-dual-kernel-refactor |
| Sprint 07（2026-10-25，v4.0.0） | PBI-20 角色重定义、21 ideo-kernel 改名、22 角色命令自动加载内核、24 全文英文化 | 角色与内核成体系 | tag `sprint-07-done`；记忆档 sprint-07-roles-kernels |
| 精化（2026-11-07） | PBI-26 并入 30（11-08 删去判据）、27 Bot 工作方式研究 | 研究结论用于架构 v1 | [documents/sprint/PBI-27-bot-research.md](documents/sprint/PBI-27-bot-research.md) |
| Sprint 08（2026-11-08，v5.0.0） | PBI-28 设计日志约定、29 ideo-kernel 收窄、34 新建 design-kernel、36 角色命令先加载 ideo-kernel | 设计冲刺进插件 | [documents/sprint/sprint-08-design-kernel.md](documents/sprint/sprint-08-design-kernel.md) |
| Sprint 09（2026-11-08，v5.0.1） | PBI-38 设计日志模板只记产出 | — | [documents/sprint/sprint-09-design-template.md](documents/sprint/sprint-09-design-template.md) |
| Sprint 10（2026-11-08，v5.1.0） | PBI-23 冲刺日志约定、31 产品日志约定、32 角色命令接上约定、37 开设计与接手、39 总览约定 | 流程全部进插件 | [documents/sprint/sprint-10-conventions.md](documents/sprint/sprint-10-conventions.md) |
| Sprint 11（2026-11-09，v5.1.1） | PBI-41 约定按 PO 审阅修订 | — | [documents/sprint/sprint-11-conventions-review.md](documents/sprint/sprint-11-conventions-review.md) |
| Sprint 12（2026-11-09，v5.1.2） | PBI-42 总览挪到 scrum-kernel 根目录 | — | [documents/sprint/sprint-12-overview-to-root.md](documents/sprint/sprint-12-overview-to-root.md) |
| Sprint 13（2026-11-10，版本不动） | PBI-43 Codex 版 | Codex 包由脚本生成，并入 main | [documents/sprint/sprint-13-codex.md](documents/sprint/sprint-13-codex.md) |
| Sprint 14（2026-11-10，v5.2.0） | PBI-40 约定第一次集中修订、47 构思先发散后收敛、48 设计阶段对上五模式、49 约定精调、50 什么时候必须开设计 | 约定精调；白纸题没过线，登记 PBI-52 | [documents/sprint/sprint-14-conventions-tuning.md](documents/sprint/sprint-14-conventions-tuning.md) |
| Sprint 15（2026-11-12，版本不动） | PBI-55 自我反馈 | 反馈进全局记忆 | [documents/ideo/design-feedback-loop.md](documents/ideo/design-feedback-loop.md)、[documents/sprint/sprint-15-feedback-loop.md](documents/sprint/sprint-15-feedback-loop.md) |
| Sprint 16（2026-11-12，版本不动） | PBI-44 内核结构统一、57 加载分层 | 四个内核、按需加载 | [documents/sprint/sprint-16-kernel-structure.md](documents/sprint/sprint-16-kernel-structure.md) |
| Sprint 17（2026-11-13，v6.0.0） | PBI-54 产品日志与冲刺约定修订、58 设计约定修订、56 设计冲刺与五阶段法分清、53 Developer 在别的工具里、52 白纸入口 | 约定改顺、IDEO 日志；题 9、10 的缺口登记 PBI-59 | [documents/sprint/sprint-17-conventions-rewrite.md](documents/sprint/sprint-17-conventions-rewrite.md) |
| 产品日志整理（2026-11-13） | PBI-30 产品化、25 插件小修、46 Codex 小修、59 分界题的直接路径、45 流程命令、33 方法库改写 | 30 拆成 62 教学、63 体验测试、64 发布包装（看板、hook 另有 35、61）；61 拆出 66；25 关闭（③ 删，图标转 64）；46 关闭（Codex 不是核心）；59 删（普通时候不触发是好事，测试结果转为 65 的来源）；45 删（角色命令加约定已够，陌生人真在哪一步迷路再带证据登记）；33 删（与原文优先相反） | git 历史 |
| Sprint 18（2026-11-13，随 Sprint 19 发 v6.0.2） | PBI-66 日志头部、65 加载边界、60 角色说明 | 日志头部统一（承诺小表、Now、Waiting for PO、✓ 完成标记、决定前引用目标）；scrum、sprint、design 召唤才来；Master 在书面授权内代行、PO 助手身份写清。C 组 ideo 自然触发 3/9 没过，转 PBI-67（PO 定）；白纸项目的直接路径不再自动进设计冲刺——65 有意的结果，PBI-52 的直接路径行为就此改变，从角色命令进来照旧 | [documents/sprint/sprint-18-rules-first.md](documents/sprint/sprint-18-rules-first.md) |
| Sprint 19（2026-11-14，发 v6.0.2，连同 Sprint 18） | PBI-35 看板、61 目标常驻 hook | 看板第 1 版：scrum-kernel 的 `conventions/board.md` 与 `board-template.html`，单文件网页，产品卡、冲刺卡、设计卡，只读日志、不存状态，便宜的模型照约定生成；hook：开会话、恢复、压缩后各注一次承诺原文，承诺变了再注，可关，Codex 一并同步。频率测试：不装 hook 也过线，约定是主力、hook 补位。PO 看过真实看板，第 1 版认可，要强审重做，登记 PBI-68 | [documents/sprint/sprint-19-board-hook.md](documents/sprint/sprint-19-board-hook.md) |
| Sprint 20（2026-11-14，v6.0.3） | PBI-68 看板改版、64 发布包装、62 教学、63 体验测试、70 约定小修（七处） | 看板照设计的第 3 版重做成「固定页面 + 一块数据」，三档屏、离线、跟着系统的深浅色，检查脚本 `scripts/board_check/check.py`，便宜的模型能写，PO 看过说「非常好」；README、快速上手、词汇表、CHANGELOG、图标、升级与反馈；七处约定小修；体验测试照 63-a 跑：一组 3 次里两次走完，没有文档的卡点，陌生人一路装插件、开冲刺、收官、看看板 | [documents/sprint/sprint-20-presentable.md](documents/sprint/sprint-20-presentable.md)、[documents/ideo/design-board.md](documents/ideo/design-board.md) |
| Sprint 21（2026-11-21，版本不动，仍 v6.0.3） | PBI-74 看板重做设计冲刺卡、PBI-71 服务产品日志／已收尾的 IDEO 日志处理 | 设计卡重做为「目标原文／地图主线／独立方案区（故事板可选折叠、未选定不编造）」，产品卡与普通 Sprint 卡不变；独立 Sonnet 盲读 B 卡过线，6 组离线环境 42 卡次通过；IDEO 归属按 `For` 实际开放宿主与 `Now` 收尾态对齐 `board-log.md` 第 11、16 条与 `check.py`（13 份独立夹具＋5 负例＋79 项自测）。PO 接受增量与品味并拍板 ①（接受 2010 *Design Process Mini-Guide* 维基存档证据、另立 PBI-84 补双源署名）；「熟手」Review 无阻塞落差，3 条非阻塞建议并入 PBI-79「21+23 合流回验」备注 | [documents/sprint/sprint-21-design-board.md](documents/sprint/sprint-21-design-board.md) |
| Sprint 22（2026-11-21） | PBI-73 独立参谋、PBI-75 项目 Stakeholder 登记 | 参谋只读、手动发起，不传旧评议、不代 PO 决定；登记先预览同意，普通 Agent 与 Workflow 交互双入口各自按名命中。两处入口仅 Claude Code；实际模型三态仍待验证，登记写入职责的口径并入 PO 秘书议题，文档导航留 25 合流。 | [documents/sprint/sprint-22-project-agents.md](documents/sprint/sprint-22-project-agents.md) |
| Sprint 23（2026-11-21） | PBI-76 DoD、PBI-77 阶段放行、PBI-78 承诺、PBI-79 设计归档、PBI-69 Retro | DoD、阶段授权、承诺按原文、设计工作材料保全、Retro 分条记忆；按冻结口径 10/10，s10 定向复测 3/3。跨期核对及 Sprint 21 熟手提出的非阻塞留项见归档。 | [documents/sprint/sprint-23-log-rules.md](documents/sprint/sprint-23-log-rules.md) |
| Sprint 24（2026-11-21） | PBI-80 起草前读原文、PBI-81 顺序加载、PBI-82 内联原文、PBI-83 承诺 hook | 候选四题首稿前读全 12/12 对基线 0/12；四角色 4／3／3／2；Sprint Backlog 原文加载 3/3。两夹具 hook 常态 P50 降约 91%，已测承诺语义不变；未重测全流程 Outcome。 | [documents/sprint/sprint-24-loading-reliability.md](documents/sprint/sprint-24-loading-reliability.md) |
| Sprint 25（2026-11-21） | PBI-72 DSH 分发：验收与跨宿主维护说明 | 两个宿主的 0.6.3 新装、6.0.3 迁移与共用规则读取均在隔离环境取证；保留各自迁移步骤及实调角色边界。Claude 与 DSH 本地候选同为 0.6.3，尚未发布。 | [documents/sprint/sprint-25-dsh-docs.md](documents/sprint/sprint-25-dsh-docs.md) |
| Sprint 26（2026-11-22～11-23，0.7.0 待发布） | PBI-51 ✓ 2026-11-23、92 ✓ 2026-11-23、93 ✓ 2026-11-22、94 ✓ 2026-11-22、95 ✓ 2026-11-22（board-log 不转，留 `board/`，Master 2026-11-23 定）、96 ✓ 2026-11-23、97 ✓ 2026-11-23（board-log 留原处，旧约定删）；98 部分（Outcome 未证，重做见 PBI-101）；登记 101、102、103 | Memory 进插件：`skills/memory/` 清单 103 行、细则 15 个；五份旧约定删；角色入口与 DSH 带上 Memory。验证：角色入口 15/15，DSH 预载 15/15、压缩后重载 3/3，触发七格过一格待研。Outcome 未证：探路 33 条入选 0 条，对照臂不干净；PO 2026-11-23「你决定即可」，Master 定 A 收官 | [documents/sprint/sprint-26-plugin-memory.md](documents/sprint/sprint-26-plugin-memory.md)；审阅 [documents/sprint/sprint-26-plugin-memory-review.md](documents/sprint/sprint-26-plugin-memory-review.md) |
| Sprint 27（2026-11-22～11-23，版本不动，仍是 0.6.3 的未发布候选） | PBI-84 署名（IDEO 五模式双源）、PBI-85 模板与看板归位、PBI-86 Supporter 角色与改称、PBI-89 看板收尾态、PBI-90 入口九条意见 | 新角色 Supporter（秘书）：杂活、PO 的联络点、转达的 PO 意见视同 PO 的、三级分流，各角色叫法统一；模板进插件根 `template/`、看板文件进 `board/`；看板认得收尾待归档的写法（检查脚本也认只在分支上的产品日志）；五个 IDEO 模式文件署名补齐 2010／2018 双源；项目 Agent 与参谋入口九条意见做了八条（不改召唤示例）。触发测试 A 组 9／9、B 组 4／9 对 3／9、C 组 9／9；无头加载 3／3；DSH 实装三条全过；Codex 与熟手视角各提的意见都已修；旧称法与旧路径 grep 只剩放行的归档里的历史记述。 | [documents/sprint/sprint-27-wrap-up.md](documents/sprint/sprint-27-wrap-up.md) |
| 产品日志整理（2026-11-24） | PBI-98 关闭（加载已在 Sprint 26 验完） | 避免与 PBI-101 重复挂账：未证的 Outcome 验收全权由 PBI-101 承接，Q11 触发见 PBI-103（PO 2026-11-24 确认） | git 历史；[documents/sprint/sprint-26-plugin-memory.md](documents/sprint/sprint-26-plugin-memory.md) |
| Sprint 28（2026-11-24，v0.8.0 Breaking） | PBI-104 移除设计冲刺与 Designer、PBI-105 看板去设计卡、PBI-106 Sprint How 放开为方案计划；随 `design-kernel` 移除一并关闭 PBI-103 | 收敛为 Scrum Sprint 单主轨 + IDEO 五模式共享工具箱（4 角色、3 内核 + Memory 84 句柄 + 6 条偏离），保留 4 条操作纪律（先发散再收敛、隔离子代理防趋同、原型不进 Increment、保留测试证据），清零 Knapp《Sprint》15 篇全版权摘录与 `Simon & Schuster` 署名，删遗留 `scrum/sprint-26-plugin-memory/`；看板仅留产品卡与冲刺卡，`board_check` 按表头识别工作项表；Sprint How 放开为方案计划、锚定 `How ↔ Ideate` 并守住 `go-ahead`。验证：S1–S6（含独立 `plugin-validator`、DSH 网页端 4 角色与原生事件）、D1–D6（自测 43/43、文档 188 链 0 错、全仓 grep 0 意外命中）、Codex 对抗审查 8 组修订闭环、无头回归 11 项全过（含 Q11 3/3 覆盖 PBI-103、PO 裁定补测 `B1b` 2/2 与 `Q3-1b` 1/1、0 旧术语命中）；「熟手」与「陌生人」外部 Review 均 0 阻塞且满意；Output Done 7/7 全过，Outcome 本期未新测。 | [documents/sprint/sprint-28-drop-design-sprint.md](documents/sprint/sprint-28-drop-design-sprint.md) |
| 产品日志整理（2026-12-09） | PBI-101、PBI-102 关闭 | 删除 `headless-testing.md` 并松绑默认无头测试后：关闭 PBI-102（远程并发跑测试，PO 确认无必要）；关闭 PBI-101（原 Memory 无头对照效果测试），PO 明确 Memory 已定型、后续重构转向 Wiki 演进，由 PBI-109 承接 | git 历史 |
| Sprint 29（2026-12-09，版本暂保 0.8.0） | PBI-108 可复用规约层开关、PBI-110 看板标题截短修复、PBI-113 承诺 hook 注入 DoD、PBI-114 模板 DoD 表头同步 | 通用规约层开关 `IDEO_SCRUM_RULES` / DSH `config.rules`（预留 `wiki`、fail-closed 回退 `memory`；DSH 挂载期真关闭、CC 复用单进程 `commitments.sh` + 角色/三内核极简豁免）；双端承诺注入扩展 §1.3 Outcome/Output Done 首列短锚点（跳过表头、保留 `IDEO_SCRUM_COMMITMENTS=off`）；模板 §1.3 改为 `Commitment \| Signal` / `Standard` 并同步 `skills/memory/` 与 `stranger_test/verify.py`；看板 `shortOf()` 去冒号切分并补 `.panel { min-width: 0 }`。验证（`01c7459`）：T1–T8 全过（`--strict` 0 错、`description` 0 改、`plugin-validator` Haiku 0 阻塞、`check_dsh.mjs` 11/11、`commitments.sh` 9/9 + 亲跑复核、`board_check selftest` 49/49、`check_docs.py` 188 链 0 错、`npm pack` 91 文件、纯 LF / 0 `find` / 0 泄密）；Output Done 4/4 通过，Outcome 留待跨项目日常观察。 | [documents/sprint/sprint-29-hooks-switch-board.md](documents/sprint/sprint-29-hooks-switch-board.md) |
| 产品日志整理（2026-12-09） | PBI-87 关闭 | 通过现成 `/ideo-scrum:project-stakeholder` 为本仓落盘登记 `熟手`（`.claude/agents/veteran-user.md`）、`陌生人`（`.claude/agents/first-time-user.md`）、`读者`（`.claude/agents/public-reader.md`）；PO 确认现行手动版已够用，关闭 `PBI-87`（不再保留可选自动登记调研；DSH 侧原生识别留待后续 `PBI-100`，其余细节日后按需再提） | git 历史 |
| Sprint 30（2026-12-09，版本暂保 0.8.0） | PBI-107 冲刺前段 `2+2` 与 3 份原创 MIT 方法、PBI-117 看板双挂点 IDEO 展示 | Scrum 维持唯一交付主轨、IDEO 维持按需无门禁共享工具箱（物理目录沿用 `3b` 平级 `scrum/ideo-<suffix>/IdeoBacklog.md`、`For:` 绑定）；`ideo-kernel/methods/` 新增 3 份作者原创 MIT 方法（`end-state-goal.md`、`risk-questions.md`、`sprint-map.md`，均 `## Method` + 自编 CLI 中立示例；目录 38→41 篇，原 38 篇 `CC BY-NC-SA 4.0` 零改动，同步 `ATTRIBUTION.md` 与双语文档）；冲刺模板改对称 `2+2`（`1.1 Sprint Goal`、`1.2 Risk & Fear Questions`、`2.1 Map` 配 2 列索引表、`2.2 Refinement` 轻量 HMW〔去强制 POV 与投票〕并附产品 `§1.3` DoD 单行回查链）；看板 V1+D5 新增顶层 `ideos` 数组、总览冷灰虚线双挂点胶囊（产品圆下与冲刺节点下，`prevBottom` 顺延避让）、宿主卡 `.ideo-att` 轻列表与 4 项轻量 `ideoCard`（0 `innerHTML`、`<` 转义、`safeFolderLog` 中文编码路由、零 IDEO 零占位），`check.py` 扩展头部 `For:` 解析、代码围栏跳过与 81 项 `selftest`。验证（功能 `48fa63c` + 盲审定向修复 `5aa71bb`）：首次启用 `.claude/agents/veteran-user.md`（`model: opus`）盲审判定「有条件满意」（0 阻塞），其中 `M1`（收紧 `META_KEY_RE` 防中文竖线误切并补全角冒号 warning）、`L1`（`product-log.md:10` 并列轻指 `end-state-goal.md`）、`L2`（显式 `--sort=refname` 元组决胜与日志 `§5.2` 勘误补全 `Q5`）、`S1`（`sprint-02-beta` 夹具列名）均已修复验证闭环（`S2` 暂不改）；`board_check selftest` 81/81、`--render` `ok: true`、`--strict` 通过、`description` 0 改（`894/943/940/353`）、`check_dsh.mjs` 11/11、`npm pack` 94 文件（41 篇方法）、`check_docs.py` 188 链 0 错 / `selftest` 19/19，另有 Developer `48fa63c` 150 处相对路径核验与离线双样本 CDP 验真，及 PO 确认 4 张仓外成熟示例（4 冲刺 + 8 IDEO）浅深色截图；Output Done 4/4 通过，Outcome Done 与 `Q1–Q5`（`Q4` 仓外示例初步为是）标「尚未观察」。 | [documents/sprint/sprint-30-ideo-sprint-board.md](documents/sprint/sprint-30-ideo-sprint-board.md) |
| Sprint 31（2026-12-09，版本暂保 0.8.0） | PBI-119 IDEO 方法库补强与移除原隔离子代理草图 Memory 纪律 | 不绑死 Sprint 主线，在 `ideo-kernel/methods/` 新增 4 篇作者原创 MIT 方法（均为纯 LF、统一 MIT 头 + `## Method` + 通用 `UTC` 中立 CLI 示例，经 PO 篇幅要求精炼至 ≤ 50 行）：`scope-the-challenge.md`（42 行 / `2,962 B`，`Empathize`）、`cross-domain-reference-scan.md`（旗舰篇，48 行 / `4,644 B`，`Ideate`，三层讲透重要性、4 类触发时机、`Borrow / Leave behind` 4 字段卡、分散单喂禁共用摘要与不替代真人访谈）、`independent-solution-sketches.md`（49 行 / `4,341 B`，`Ideate`，零投票并完整承接原防趋同隔离子代理 5 项要点）、`interaction-storyboard.md`（46 行 / `4,015 B`，`Ideate, Prototype`，10–15 步静态交互分镜与 10 格恢复示例）。全活路径移除原隔离子代理草图 Memory 纪律句柄，操作纪律由 4 条收敛为 3 条（保留 `diverge-first`、`prototype-not-increment`、`keep-test-evidence`），按 D1 在 `ideo-ending.md:15`、`sprint.md:16`、`ideo-backlog-template.md:21` 补轻指；同步 `ideo-kernel/SKILL.md`（LF `16,425 B`，45 篇，`Empathize 15 / Define 16 / Ideate 16 / Prototype 11 / Test 13`）、`ATTRIBUTION.md`（38 Bootleg `CC BY-NC-SA 4.0` + 7 原创 `MIT` = 45）、`README*.md:172` 与 `docs/glossary.md:3-5`。验证（功能 `a00e426` + 瘦身与盲审修订 `1da193c`）：`veteran-user`（`model: opus`）盲审判定「有条件满意」（0 阻塞），随后按 PO `19:40` 篇幅要求与 `19:44` 全权授权一次性闭环：4 篇压至 `42/48/49/46` 行、闭合 `M1`（`sprint-backlog-template.md:45`、`sprint-kernel/SKILL.md:41`、`details/sprint.md:16` 补非门禁轻指）、闭合 `L1`（4 篇 17 处相对路径统一回 Skill 根目录基准 `missing: []`，对齐 Sprint 30 与 `dsh/index.js:17`）及 `S1`（本行不写英文旧句柄原词）；SM 复核 `--strict` 通过、`check_dsh.mjs` `11/11`、`description` 0 改（`894/943/940/353`），`npm pack` 98 文件（45 篇）、`check_docs.py` 188 链 0 错 / `selftest` 19/19、`board_check selftest` 81/81 及 121 活文件拆分词扫描旧句柄与版权词 0 违规（`a00e426` SM 亲跑 + `1da193c` 仅改 7 插件文件自检复跑）；Output Done 4/4 通过，Outcome Done 与 `Q1–Q4` 标「尚未观察」。 | [documents/sprint/sprint-31-ideo-extra-methods.md](documents/sprint/sprint-31-ideo-extra-methods.md) |
| Sprint 32（2026-12-09，版本暂保 0.8.0） | PBI-112 DSH 现行薄壳原型修复与解耦评估（500 字描述 / 8192 字剪枝） | 首次试跑模式 2（SM+PO 锁 `Why` → Dev+PO 直定 `What + How + 施工` → SM 独立审阅收官），在 `plugins/ideo-scrum/**` 与 `dsh/commitments.js` **0 字节改动**下摸清本机 DSH `0.2.3-alpha.4` 两条上限根因（`@deepseek-ai/dsh-tool-skill` 对 `modelInvocable` `<available_skills>` 硬截 `500` 字；`@deepseek-ai/dsh-compaction-tool-result-pruner` 在压力／溢出压缩期将 `> 8192` 码点 `tool/result` 剪为 `4096 头 + marker + 1024 尾`，而手动 `/compact` 走 `compactNow` 不调剪枝器；`preset-*` 不宜靠 Cordis 覆写）并落地过渡适配（`D1=A`）：新增零外部依赖纯 ESM `dsh/chunks.js`（266 行），将 3 个超限内核映射为 `≤ 480` 字紧凑描述（`ideo-kernel` `476`、`scrum-kernel` `471`、`sprint-kernel` `475`；`memory` `353` 直通；续片 `123–144` 字，`userInvocable: false, modelInvocable: true`），并按 `## ` 章节与 `---`+`> Source:/License:` 署名块绑定、续表重复双行表头、围栏／代理对安全码点边界及动态预算（`≤ 7200` cp，深路径钳制且 `>= 1000` 守卫）确定性切分；更新 `dsh/index.js`（142 行）保持 `/role` `rolePrelude()` 首轮未切分全文预载，并在压缩后 `runtime-context` 增设 `${carrier.id}` 与 `sprint-kernel` 双独立重载子句（`rules: "off"` 下保留 `sprint-kernel` 子句并顺带补齐 DSH 侧子代理 `ideo-scrum rules-layer: off` 透传；`PBI-118` 保持开放不关闭）。定案并落盘 **`D2=G1`**（CC 正文继续仅按 `1024` 与自足性演进，`500/8192` 由 `dsh/` 与 `check_dsh.mjs` 吸收）与 **`D3=R1`**（`PBI-100` 前薄壳继续留主仓 `main`，保 100% 单源零漂移），并随收官同步 `docs/maintaining.md:15` 与 `docs/maintaining.zh-CN.md:15`。验证（功能 `0d169ff` + 盲审微修 `b24d655` + 合并 `387e318`）：仓外 `S:\IDEO-Scrum-Archives\sprint-32-dsh-shell-limits\t4\` 留存内置浏览器 DSH `0.2.3-alpha.4` WebUI + `session.v4.jsonl.zstd` + 本机真实 `ToolResultPruner` 双验（`/` 菜单 4 角色完整且 0 续片；10 个清单 0 截尾；`/compact` 后自动按序重载 `memory` 1–3 与 `sprint-kernel` 1–2；10/10 持久化 `skill` `tool/result` 返回 `null`，未切分正例 `14664 → 5159` cp 命中剪枝）；`veteran-user` 独立盲审（派发 `model: opus`）判定「有条件满意」（0 阻塞），闭合 `M1`（如实补注 `T4` 会话交互绑定 `S:\IDEO-Scrum`、93 事件中 10 次调用全为只读 `skill` 0 写操作，截图 `03` 19 文件卡系同期 Sprint 31 合流）、`SM-L1`（还原 `dsh/index.js:60` ASCII `\uFEFF`）、`L1`（`relRefRe` 扩入 `memory\|wiki`，链接校验 `93 → 112` → 45 篇 `118`）、`L2-a/b`（双语维护文档 + `Memory`/`Wiki` 同源哨兵）与 `S2-b`（空行归一对称），暂缓 `L3`/`S1`/`S2-a` 并记理由。合入 `main`（45 篇方法基线 `387e318`）后 SM 亲跑 `check_dsh.mjs` **12/12**（`ideo-kernel` `5633/7671/3631`、`scrum-kernel` `6308/7042`、`sprint-kernel` `6898/7317`、`memory` `5532/6667/1836` cp 全 `< 8192`，`verifiedLinkCount: 118`）、`--strict` 通过、`npm pack` **99 文件**（`573,531 B`，45 篇方法含 `dsh/chunks.js`）；Output Done 4/4 满足，Outcome Done 隔离单会话实证通过、跨项目日常待持续观察，`Q1–Q4` 全回标「是」。 | [documents/sprint/sprint-32-dsh-shell-limits.md](documents/sprint/sprint-32-dsh-shell-limits.md) |
| Sprint 33（2026-12-10，版本暂保 0.8.0） | PBI-118 Sprint 29 复扫与修补（扩展覆盖 Sprint 29–32 全量净改动 `0fd1c43..187fad0`） | 按 PO 要求先对 `origin/main..187fad0`（66 文件，排除归档冲刺日志）跑单遍只读 `codex exec --no-daemon` 全量盲扫（`gpt-6.2-sol` / `max`，报告 `S:\IDEO-Scrum-Archives\pbi-118-codex-review\report.md`，结果 `1 B / 14 M / 12 L / 4 S`），经 SM 逐条核真去重并与 `PBI-118` (B) ①–⑤ 合并，在 `dsh/chunks.js`、`dsh/index.js`、`AGENTS.md`、`CLAUDE.md`、`CHANGELOG.md`、`plugin.json` 及全部第三方原文 **0 字节改动**下，以模式 2（Developer 独立建树）一次性闭环 **20 项原缺陷**（`B1、M1–M5〔M3 轻防〕、M7–M14、L6–L11`）+ SM 5 条 nit（代码提交 `20f8f94`，16 文件 `+1859/-441`）；随后正式 `Sprint Test` 阶段由 `codex exec --no-daemon` 纯 Code Reviewer 定点复扫 `187fad0..20f8f94`（`gpt-6-astra` / `max`，报告 `s33-recheck-report.md`，结果 `0 B / 5 M / 6 L / 2 S`），在分支单笔提交 `c5889c3`（9 文件 `+359/-97`，含 Test 内批准 `+1` 修正 `scripts/stranger_test/driver.py:1081` 正向夹具缺标题）全数闭环全部 **13 项**（`RM1–RM5`、`RL1–RL6`、`RS1–RS2`），由 SM 逐行复核逻辑 diff 并依据 PO `11:26+08:00` 全权授权收官合入（`f88e2f6`），同步本文件 `§1.3` 边界说明与 `§2.1` 读者草稿评审边界。终验全绿：`sh -n` RC=0、`claude plugin validate --strict plugins/ideo-scrum` 通过、`plugin-dev:plugin-validator`（派发 `haiku`，自报 `Gemini 4 Hydrogen (Medium)`）在 `0ee3a5f` PASS（0 阻塞 / 2 既有 `advisor.md` 警告）且 `c5889c3` 聚焦复验 PASS（0 阻塞 / 0 警告）、`check_dsh.mjs` **13/13**、`board_check selftest` **109/109**（合法看板 `--render` `ok: true` 且已移除 `--allow-file-access-from-files`；`0ee3a5f` 篡改页 `RC=1` 拒启浏览器）、`verify.py` + `driver.py:1081` 离线核验通过、`check_docs.py` **188 链 0 错** / `selftest` **19/19**、`npm pack` **99 文件**（`578,121 B`）；Output Done 4/4 满足、Outcome Done 4/4 标「尚未观察」、`Q1–Q4` 全回标「是」；11 项既有暂缓项（`M6、L1–L5、L12、S1–S4`）留待后续。 | [documents/sprint/sprint-33-codex-review-fixes.md](documents/sprint/sprint-33-codex-review-fixes.md) |
| Sprint 34（2026-12-10，版本暂保 0.8.1） | PBI-120、PBI-121、PBI-122、PBI-123 | 按 PO「奥卡姆剃刀」原则一次闭环四项清理（Developer `sprint-34-developer-occa` 模型自报 `Gemini 4 Carbon (High)`，分支 `sprint-34-occam-cleanup` 代码提交 `0e3bfd0`，`49` 文件 `+1118/-659`，`A: 2 / D: 6 / M: 41`；依 PO `18:20+08:00` 授权 `--no-ff` 合入 `main` @ `e1ed9e2`，保留前置 `PBI-109` 补充 `ffe1f59`）：① **`PBI-121`（S）**：移除 `plugins/ideo-scrum/agents/advisor.md`、`claude-skills/{project-stakeholder,second-opinion}/SKILL.md`、`docs/project-agents*.md` 及全仓活引用（`second-opinion` 与 `advisor.md` 原文固定于 `tag v0.8.1` 已转达 Supporter 另行迁往 `seapawn-plugins` 专供 Claude Code）；`plugin.json` 去 `skills` 字段；保留本仓自用 `.claude/agents/*.md` 三张角色卡；② **`PBI-120`（M）**：`plugins/ideo-scrum/hooks/commitments.sh`（`854` LF 行）与 `dsh/commitments.js` 同步将 `§1.3` DoD 首列破坏性切为仅认 `Guardrail / 护栏`（拒绝旧 `Commitment / 承诺`，单行目标表维持 `Commitment / 承诺`），新增单开冲刺 `§1.2` `Risk / 风险` 首列抽取（标签 `Sprint Risks` / `本期风险`，跳过空／`<...>`／纯横线含 `——`），补 `Context/背景/上下文` 越界守卫与五层语种兜底；③ **`PBI-122`（S）**：保留 `plugins/ideo-scrum/board/` 仅放 `scrum-board-template.html`（仅 4 处路径文案），将原 `14.7 KB` `board-log.md` 精简为单文件 `plugins/ideo-scrum/skills/memory/details/board.md`（`50` LF 行 / `5,189 B`，减约 `65%`）；`scripts/board_check/check.py` 新增 `sprint_selected_items()` 按 `§2.1` `PBI` 列多号切分去重并跳过 `—`/`——`、`NEW` 报非阻塞 warning；④ **`PBI-123`（M）**：三份日志模板表头分别压为 `1 / 3 / 3` 行纯状态、注释压至 `1–2` 行并删防御语；`ProductBacklog` 切为 `## 2. Context`（`§2.1 Stakeholders` + `§2.2 Architecture`）、`§1.3` `Guardrail / 护栏`、第 7 列 `Refinement / 精化`；`SprintBacklog` 切为 `§1.2` `Risk \| Question`、`§2.1` Mermaid 挂 `(PBI-xxx)` + `HMW \| PBI`（HMW 彻底迁离 `§2.2`）、`§2.2 Refinement` 自由无表、`§3` 删固定小标题、`## 4. Increment`；原创 MIT 方法 `risk-questions.md`（`44` 行）与 `sprint-map.md`（`49` 行）同步且 `≤ 50` LF 行；本仓 `ProductBacklog.md` 与归档冲刺日志同步迁移。SM 独立核验（`0e3bfd0`）：`sh -n` 及卫生（`0 CR`/无 BOM/零 `find`/`awk [...]` 纯 ASCII）通过；`claude plugin validate --strict` 通过；`plugin-dev:plugin-validator`（派发 `haiku`，自报 `Gemini 4 Hydrogen (Medium)`）**0 阻塞 / 0 警告**；`check_dsh.mjs` **13/13**；双端实盘与隔离负例 hook 逐字节一致；`npm pack` **99 文件**（`566,405 B`，`0.8.1`）；`check_docs.py` **184 链 0 错** / `--selftest` **19/19**；`board_check selftest` **111/111**；`stranger_test driver.py selftest` **ok**；只读文件（38 篇 Bootleg、5 篇未改 MIT、5 篇 `IDEO-modes`、SG2020/SGEP 摘录、`dsh/{index,chunks}.js`、`.claude/agents/*.md`、版本 `0.8.1`）`0 B`；19 项退休词与密钥／`?token=` 均 `0` 命中。Output Done 4/4 满足、Outcome Done 4/4 标「尚未观察」、`Q1–Q4` 全回标「是」。待发版升级本机插件后向 `rock mass.harness` 发送 DoD 列名迁移反馈。 | [documents/sprint/sprint-34-occam-cleanup.md](documents/sprint/sprint-34-occam-cleanup.md) |
| Sprint 35（2026-12-10，随 v0.8.2 发布） | PBI-115 | PO 亲自 `po-as-developer` 结对完成核心技能原典重写与命令模板过渡清理（Developer `sprint-35-developer-core` 基线 `762e389`，含 `WI-3a` `1dd7e51` 与 `WI-3b` `cb07375`，`72` 文件 `+663/-421`；SM 补 N1/N2 两行 `8f50140`；依 PO `22:37+08:00` 直接确认 `--no-ff` 合入 `main` @ `c24deb0`，保留前置 `PBI-109` 项 `③` 提交 `c1f224a`）：① **三核心内核原典重写与单向依赖解耦**：`ideo-kernel`、`scrum-kernel`、`sprint-kernel`（含 `dsh/chunks.js` 短描述）全部清零 `memory` / `rules-layer` 反向引用；开放触发的 `ideo-kernel` 收束为 4 个 H2（单一 `## Use Protocol`），融入 `FB-010`、`FB-013`、遇盲区自然直问 PO 与禁投票偏离；`sprint-kernel` 五事件必读置顶、保留 `Sprint Backlog` 2501 字内联原典与 3 行 CC BY-SA 4.0 头、五阶段表 `What` 补 `modes/define.md` 并区分交付验收与学习型原型测试；`scrum-kernel` 拆清 Scrum Team 与外部主体／AI、分层 4 正式事件与持续 `Refinement`、补 SGEP `v2026.1` 与 `FB-008` 产品未来状态锚点及 `end-state-goal.md`；原 `## The Memory` 独有起草必读细则、模板路径与 `Map → HMW → PBI` 思维链无损回融至 `skills/memory/`；② **五模式改名与 45 篇双层触发**：五模式目录 `R100` `0 B` 迁为小写 `modes/`（活跃引用全清零），`ideo-kernel` 方法表扩为 5 列（新增 `Sprint Stage`），45 篇 `Trigger === Use Before` 重复由 `44/45` 降至 **`0/45`**，修正 5 篇 `> Modes:` 顺序，7 篇原创 MIT 保持 `42–49 ≤ 50` LF 行；③ **4 命令与 3 模板过渡清理（终态留 `PBI-109`）**：4 命令移除开头 Claude Code / DSH 特殊化并理顺 6 处边界（含 `supporter.md` 去硬编码 `plugin files`）；3 模板清掉 `#13-definition-of-done` 断链、孤儿 `(memory-slug)`、插件内部路径与冗余注释，保留全部 hook／解析表头。SM 独立核验（`762e389` + N1/N2 补丁 `8f50140`）：`claude plugin validate --strict` 通过；`plugin-dev:plugin-validator`（派发 `haiku`，自报 `Gemini 4 Hydrogen (Medium)`）**0 阻塞 / 0 警告**；`Explore` 独立只读复核（自报 `Gemini 4 Neon`）**0 阻塞**；`check_dsh.mjs` **13/13**；`npm pack` **99 文件**；`check_docs.py` **184 链 0 错** / `--selftest` **19/19**；`board_check selftest` **111/111**；`stranger_test selftest` **ok**；`sh -n commitments.sh` **OK**；5 篇 `modes/` 与 38/38 篇 Bootleg 原文 `0 B`；脱敏 0 命中。Output Done 4/4 满足、Outcome Done 4/4「尚未观察」、`§1.2` 风险 4/4「是」；4 项非阻塞小项（`N3–N6`，含 `details/roles.md` 滞后）延 `PBI-109`；Retro 记忆 `core-kernels-unidirectional-decoupling.md` 已落盘。 | [documents/sprint/sprint-35-core-skills-rewrite.md](documents/sprint/sprint-35-core-skills-rewrite.md) |
| Sprint 37（2026-12-12，版本保持 0.8.2，暂不发版） | PBI-127 | 并行单条冲刺完成 `sprint-kernel` 专属方法库建置与冲刺 HMW 耦合剥离（增量子树 `ddb413d`、独立 Test `e9c1ffa`、`--no-ff` 合入 `main` @ `c0ca851`，tag `sprint-37-sprint-kernel-methods`，17 个产物／文档／校验文件）：① **3 篇原创 MIT 冲刺方法归位**：将 `end-state-goal.md`（48 行，`R100` `0 B`）、`risk-questions.md`（44 行，`R100` `0 B`）与瘦身后的 `sprint-map.md`（44 行纯 `§2.1` 目标态体验 `flowchart TD`，清零 HMW / `\| HMW \| PBI \|` / 看板旧耦合）迁入 `sprint-kernel/methods/`，`sprint-kernel/**` 零 `CC BY-NC-SA` 渗入；② **`ideo-kernel` 留守与三核同步**：`how-might-we-questions.md` 留原位纯按需调用，仅清 `:12,:28` 旧 `§2.1` 注记，`point-of-view.md` / `journey-map.md` 改跨核路径（38/38 篇 Bootleg `Cleaned Transcription` `0 B`）；`sprint-kernel/SKILL.md`（保留 2,501 字 SGEP 摘录 `0 B`）增 3 行 `## Sprint Methods` 表且 `What` 去除 HMW；`ideo-kernel/SKILL.md` 收为 42 篇（38 Bootleg + 4 MIT），`scrum-kernel/SKILL.md` 改新路径；三核零规约反向引用；③ **共用文件、署名与校验守卫**：最小化同步 4 份并行共用 `memory/details/`（`goal-fixed`、`product-log`、`refinement`、`sprint`），校准 `ATTRIBUTION.md` 与 `README*.md:171`（`4+3=7` 篇原创 MIT），`scripts/check_dsh.mjs` 新增递归扫描 `skills/*/**/*.md` 子文件相对链接实存断言。SM 独立核验（`ddb413d`）：`claude plugin validate --strict` 通过；`plugin-dev:plugin-validator`（`haiku`）**0 阻塞 / 0 警告**；`Explore` 独立只读复核 **0 阻塞**；`check_dsh.mjs` **13/13**（268 处相对链接实存、`sprint-kernel` 深路径 2 片均 `< 8,192` cp）；`npm pack` **99 文件**（`211,230 B`）；`check_docs.py` **184 链 0 错** / `--selftest` **19/19**；`board_check selftest` **111/111**；`sh -n commitments.sh` **OK**，双端 hook 同构 **`true`（`843` 字）**；活跃旧路径与脱敏均 `0` 命中。Output Done 4/4 满足、Outcome Done 4/4「尚未观察」、`§1.2` 风险 3/3「是」；非阻塞 `N1/N2` 与 5 处并行过渡旧 HMW 位留交 Sprint 36 收口；Retro 2 条记忆已落盘。 | [documents/sprint/sprint-37-sprint-kernel-methods.md](documents/sprint/sprint-37-sprint-kernel-methods.md) |
