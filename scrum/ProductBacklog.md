# Product Backlog — IDEO-Scrum

## 1. 产品

### 1.1 Product

| 承诺 | IDEO-Scrum——面向单人与 AI 协同的跨宿主方法论插件，以 Scrum Sprint 为唯一交付主轨、IDEO 五模式为按需探索工具箱，引导人与多 AI 会话把项目从想法推进到可验收增量。 |
| --- | --- |

> **形态与边界**：当前作为 Claude Code 双插件市场（核心主插件 `ideo-scrum` + 可选工作约定伴生插件 `ideo-scrum-wiki`）与 DeepSeek Harness（DSH）bundle 分发、共用同一份方法论正文；只提供方法论引导、流程规约与轻量化辅助工具（3 个角色命令、只读 `stakeholder` Agent、三核心内核 Skill 与可物理真卸载的伴生 Wiki 规约层、纯格式骨架日志模板、承诺／护栏／风险双端注入、只读离线看板），不做项目管理软件或团队协同平台（不接 JIRA / Linear，不另存任务状态），也不做通用大模型执行或编排底座。所有事实与状态只留在项目的 Markdown 日志与 Git 历史中。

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
| **Supporter**（常驻 AI 秘书） | 交代的事说得清、有出处，账面与实际一致，待 PO 问题一次收齐不漏 | 常驻 0 决策助手：按 PO 或 Master 要求刷新看板、整理已敲定产品日志、汇总态势，并把 PO 原话带时间出处（`PO (via Supporter)`）逐字转交 Master 或 Developer；自身不做任何决策、不审阅、不改源码（所有决策由 Master 或 PO 处理） | 刷新看板、汇总进度、整理已定账本与跨会话原话传话 |
| **下游项目 AI 会话**（Master / Dev / 子代理） | 入口顺序明确、原文按需直达、描述与正文不被关键截断、上下文可控 | 仅靠主插件三核心内核、可真卸载的伴生 Wiki 规约层（CC 禁用 `ideo-scrum-wiki`、设 `IDEO_SCRUM_RULES=off` 或 DSH `config.rules = "off"` 时不加载）与所在项目日志运作，不依赖作者私人配置 | 无头回归、触发测试、跨宿主加载与长会话上下文验证 |
| **AI 宿主平台**（CC / DSH，非人） | 清单、frontmatter、hook（POSIX `sh`）、bundle 入口及描述/上下文预算符合宿主契约 | Claude Code marketplace 规范与 DeepSeek Harness bundle 规范 | 改结构/清单/hook、改分发适配、宿主版本升级前后 |

### 2.2 Architecture

```mermaid
flowchart TD
    PO(["PO（solo 开发者，人）"])
    AI["AI 角色会话（SM / Dev / 独立 Stakeholder）"]
    SP["Supporter（常驻支持）"]

    H["① 安装与宿主入口（Claude Code 双插件市场 / DSH bundle，共用正文）"]
    R["② 召唤角色加载内核（ideo → scrum → 按需 sprint → 可选伴生 Wiki）"]
    PB["③ 产品日志（Product · Goal · DoD · Context · PBI）"]
    IDEO["IDEO 五模式工具箱（共情 · 定义 · 构思 · 原型 · 测试；多轮开 IdeoBacklog）"]
    PL["④ Sprint Planning（Why → What 自由精化 → How 轻量方案）"]
    GA["⑤ 阶段门放行（Gate，默认 PO 或获权 Master）"]
    INC["⑥ Increment 施工（原型不进增量）"]
    TST["⑦ Test 与独立审阅（经 Gate Increment→Test 交非施工方核验 DoD 与 AC）"]
    REV["⑧ Sprint Review（冲刺归档至 scrum/sprint/ · 保鲜产品日志）"]
    RET["⑨ Retrospective（可复用教训分条写入记忆）"]
    OBS["态势与防漂移（承诺／护栏／风险注入 · 双端真开关 · 只读离线看板）"]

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
    PO -. "阶段门禁或全权代理" .-> GA
    GA --> INC
    IDEO -. "假设验证：低保真原型" .-> INC
    INC --> TST
    IDEO -. "学习型用户测试（区分于 DoD 验收）" .-> TST
    TST --> REV
    IDEO -. "已落地或废弃时经 Review+Retro 收口清理" .-> REV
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
| 核心方法论内核 | `plugins/ideo-scrum/skills/{ideo-kernel,scrum-kernel,sprint-kernel}/` | 单向被依赖（零 `memory`／`wiki`／`rules-layer` 反向引用）：`ideo-kernel`（开放触发，单一 `## Use Protocol`，`modes/` 5 篇 + `methods/` 42 篇含 38 篇 Bootleg 2018 与 4 篇原创 MIT，5 列方法表）、`scrum-kernel`（召唤触发，SG2020／SGEP v2026.1 与 4 份工件摘录）、`sprint-kernel`（召唤触发，5 份事件摘录、`methods/` 3 篇原创 MIT 冲刺专属方法与五阶段按需 IDEO 映射，零 `CC BY-NC-SA`） | CC & DSH 共用 |
| 独立伴生规约层（Wiki） | `plugins/ideo-scrum-wiki/`（`skills/wiki/`、`hooks/`） | 单向引用主插件组件名，承载按 LLM-Wiki 与 Knowledge Wiki 规范编译的纯英文 4 域 21 原子节点知识图谱（`roles/`、`artifacts/`、`workflows/`、`architecture/`，单页 ≤ 6 KB，行级 `[source \| as-of]` 溯源与 `[[slug]]` 互链）+ `_index.md` + `SKILL.md`（含 Master 全权代理／限时等待、5 道 `Gate`、轻量 `How`、`scrum/sprint/` 布局与 `artifacts/stateless-board.md`）；CC 经 `PostToolUse(Skill)` + `SessionStart(compact)` 精准唤起、禁用即零残留卸载，DSH 经非 volatile `Config.rules`（`"wiki"` / `"memory"` / `"off"`）挂载期真启停 | CC & DSH 共用 |
| 角色命令与只读 Stakeholder | `plugins/ideo-scrum/commands/`、`plugins/ideo-scrum/agents/stakeholder.md`、`dsh/`、`cordis.patch.yml` | `master`、`developer`、`supporter` 三个薄核命令（去个人私货化）+ 单源硬件级只读 `stakeholder` Agent（CC 锁只读工具，DSH 挂只读 `preset-stakeholder` 与 `maxDepth: 1` `stakeholder` 工具）；DSH 由 `dsh/chunks.js` 承担 ≤500 字符短描述与 <8,192 码点分片、`dsh/index.js` 承担挂载期 `Config` 规约开关与压缩重装提示（含 `dsh/locale/{en,zh}.json`） | 正文共用；入口与预算各自适配 |
| 纯骨架模板与只读看板 | `plugins/ideo-scrum/template/`、`plugins/ideo-scrum/board/` | 零 HTML 备注的产品／冲刺（5 道 `Gate`）／IDEO（5 道 `Gate`）三份纯格式骨架模板，与 `board/scrum-board-template.html` 单页无状态离线看板（提取规则在 `plugins/ideo-scrum-wiki/skills/wiki/artifacts/stateless-board.md`） | CC & DSH 共用 |
| 承诺与风险注入 | `plugins/ideo-scrum/hooks/`（`hooks.json`、`commitments.sh`）、`dsh/commitments.js` | 注入 `Product`、`Product Goal`、`§1.3` DoD 护栏（仅认 `Guardrail`／`护栏`）与单开冲刺 `Sprint Goal` 及 `§1.2` 本期风险（`Risk`／`风险`首列，自动忽略 `scrum/sprint/` 归档夹）；可用 `IDEO_SCRUM_COMMITMENTS=off` 关闭 | CC & DSH 各自适配 |
| 清单、原料库、文档与校验 | `.claude-plugin/marketplace.json`、双插件 `plugin.json`、`package.json`、`raws/`、`ATTRIBUTION.md`、`CHANGELOG.md`、`README*.md`、`docs/`、`scripts/`、`.claude/agents/` | CC 双插件市场／清单与 DSH 包配置（物理排除 `raws/`）；不可变方法论原料库与编译宪法 `raws/`（`01–08`、`_schema.md`、`_log.md`）；授权署名、更新记录、中英 README、`docs/`（含 `ExpertNotes.md`）；校验脚本（`wiki_lint.py`、`check_dsh.mjs`、`check_docs.py`、`board_check/check.py`、`stranger_test/`）；`.claude/agents/` 三张只读角色卡仅本仓自用 | 仓库级 |

## 3. Product Backlog Items

> 编号仅作唯一枚举，不代表优先级；精化列只记决定、来源与开放点，做法留到冲刺日志（PO 2026-11-13）。七列写法见伴生 Wiki 的 `numbers-not-ranks`。

### 3.1 当前的 PBI

| 编号 | 标题 | 用户故事 | 架构定位 | 当前状态 | 规模 | 精化 |
| --- | --- | --- | --- | --- | --- | --- |
| PBI-12 | 方法论分享——公开系列 | 作为读者，我想要一套公开的方法论分享（系列文章、网页或视频），讲清 solo + AI 怎么用 Scrum 和设计思维，以便不装插件也能学会、用到自己的项目里 | 产品之外：分享线 | 以后 | L | 置顶 #1（PO 2026-12-09 指定放首行，暂不选）：尚未成熟，预计结合 SuperAgent 理论再构思；公开发布前须核 d.school 非商业授权并经 PO 确认。素材：[ExpertNotes.md](../docs/ExpertNotes.md)、`git show 3f43476:scrum/documents/five-stage-mapping.svg`（旧三段图，用前需改）。来源：2026-10-24 PO 改为方法论分享。 |
| PBI-111 | 可选自动做梦／自演化机制 | 作为 PO，我想有一个可开关的自动「做梦」机制，定期扫描本地项目记录并提出或执行对插件自身的改进，以便插件能随真实使用持续自演化 | 插件：自演化扩展（DSH 优先／CC 待研） | 以后 | L | 置顶 #2（PO 2026-12-09 指定放「以后」组，远期做；来源 `FB-007` LLM-Wiki 机制）。与 `PBI-109`（静态互链 Wiki，不做梦）并列独立，作为额外可选开关；DSH 侧较易落地，Claude Code 侧难度较高，需评估安全与人工确认边界。 |
| PBI-124 | 看板系统重新设计 | 作为 PO，我想重新设计整个看板系统（包含维护方式与整体 HTML 模板）及插件图标，以便看板与插件在视觉与日常维护体验上统一、简洁顺手 | 插件：`plugins/ideo-scrum/board/`、`plugins/ideo-scrum/icon.png`、看板约定与 `scripts/board_check/` | 待选 | 待估 | 来源：2026-12-10 PO 提出（2026-12-12 PO 由「以后」调为「待选」）。整体重做看板维护机制与 HTML 模板，届时拟借助 Claude Design 设计；**2026-12-12 PO 补充**：更新看板系统时一并重新设计插件图标 `plugins/ideo-scrum/icon.png`（届时同步检视 DSH 图标导出与伴生插件图标视觉一致性）。 |
| PBI-100 | DSH 深度原生插件重构 | 作为用 DSH 的熟手，我想把 DSH 重构为深度原生插件（含自定义模式与 Web UI，同时共用核心方法论正文），以便摆脱组合式分发限制、发挥 DSH 原生能力 | 分发：DSH（①② 入口与宿主适配） | 待选 | L | 2026-12-12 PO 由「以后」调为「待选」；原第一步「现行薄壳原型解耦与截断修复」已于 Sprint 32 / `PBI-112` 完成。本条聚焦深度原生 Cordis 插件重构：自定义 Web UI、专属 `IDEO-Scrum` 模式、原生配置与钩子。**底线**：核心方法论正文继续单源共用，不分裂两套规则；涉及大量 tradeoff 待后续细聊。 |
| PBI-128 | 模板与角色薄核轻打磨（How 极简 2 列表 + Supporter「PO 秘书」小注 + 伴生微调） | 作为 PO 与 Developer，我想在冲刺模板 `## 3. How` 补极简 2 列表（`\| Slice \| Actionable Plan \|`，无编号、无复选框、无状态列），并在 `supporter.md` `# Identity` 补一句「作为 Product Owner 的秘书」定位小注，以便开工前一眼扫清切片计划、Supporter 身份定位更直白，并兼作 v0.9.0 升级后的首期实战验收 | 插件：`plugins/ideo-scrum/template/sprint-backlog-template.md`、`plugins/ideo-scrum/commands/{supporter,master}.md`、伴生 Wiki（新增 `RAW-09` 增量编译）与相关公开文档 | 待选 | S | 来源：2026-12-12 PO 提出并拍板两项：① `## 3. How` 选型（对照 SG2020:197 与 SGEP `vertical slicing` + `actionable plan` 原则，拍板定选方案 A 极简 2 列表 `\| Slice \| Actionable Plan \|`——无编号、无复选框、无状态列、够开工即止且施工中按需更新，进度与提交留在 `## 4. Increment`）；② 已核实 `plugins/ideo-scrum/commands/supporter.md:7-13` `# Identity` 目前仅含 SGEP 通用定义、未提「PO 秘书」，补一小句清晰定位（保留原 SGEP 段落不动）。**Sprint 38 Review 随手并入两项可选微调**：③ `veteran-user` 建议 #4：`commands/master.md:54-55` 的绝对措辞（`"Never rank ... / Never implement"`）在 `L0 > L1` 下补充「未经 PO 授权」限定以消除与 `master-full-delegate` 字面冲突；④ PO Review 观点 #1：实跑 `v0.9.0` 后如仍觉根目录 `_index.md` 冗余，可顺手拍板「删 `_index.md` 单入口」或「瘦身 `SKILL.md`」。**意图**：作为 `v0.9.0` 升级后的首个 dogfooding 小冲刺，一并实测新 5-Gate、新 Knowledge Wiki 检索与 `RAW-09` 增量编译闭环。 |

### 3.2 已完成 / 已关闭的 PBI

> 每个冲刺一行，列出条目编号，细节见出处与 git 历史（PO 2026-11-13：条目多了按条列读不完，偏离原 product-log「每条一行」约定）。Sprint 08 起，出处是 `scrum/sprint/` 里归档的冲刺日志。

| 冲刺 | 条目 | 结果 | 出处 |
| --- | --- | --- | --- |
| 1.x（至 2026-08-30） | PBI-1～11 | 1.x 以 v1.0.2 收官；PBI-7～11 于 08-30 废弃 | git 历史；记忆档 sprint-01～05 |
| Sprint 06（2026-08-31～10-24，v2.0.0→v3.2.0） | PBI-13 角色体系（撤销）、14 设计阶段快原则、15 ideo 与设计冲刺融合（关闭）、16 双内核联动；17、18 并入 23，19 并入 20 | 双内核成形 | tag `v2.0.0`、`v3.1.0`；记忆档 sprint-06-dual-kernel-refactor |
| Sprint 07（2026-10-25，v4.0.0） | PBI-20 角色重定义、21 ideo-kernel 改名、22 角色命令自动加载内核、24 全文英文化 | 角色与内核成体系 | tag `sprint-07-done`；记忆档 sprint-07-roles-kernels |
| 精化（2026-11-07） | PBI-26 并入 30（11-08 删去判据）、27 Bot 工作方式研究 | 研究结论用于架构 v1 | [sprint/PBI-27-bot-research.md](sprint/PBI-27-bot-research.md) |
| Sprint 08（2026-11-08，v5.0.0） | PBI-28 设计日志约定、29 ideo-kernel 收窄、34 新建 design-kernel、36 角色命令先加载 ideo-kernel | 设计冲刺进插件 | [sprint/sprint-08-design-kernel.md](sprint/sprint-08-design-kernel.md) |
| Sprint 09（2026-11-08，v5.0.1） | PBI-38 设计日志模板只记产出 | — | [sprint/sprint-09-design-template.md](sprint/sprint-09-design-template.md) |
| Sprint 10（2026-11-08，v5.1.0） | PBI-23 冲刺日志约定、31 产品日志约定、32 角色命令接上约定、37 开设计与接手、39 总览约定 | 流程全部进插件 | [sprint/sprint-10-conventions.md](sprint/sprint-10-conventions.md) |
| Sprint 11（2026-11-09，v5.1.1） | PBI-41 约定按 PO 审阅修订 | — | [sprint/sprint-11-conventions-review.md](sprint/sprint-11-conventions-review.md) |
| Sprint 12（2026-11-09，v5.1.2） | PBI-42 总览挪到 scrum-kernel 根目录 | — | [sprint/sprint-12-overview-to-root.md](sprint/sprint-12-overview-to-root.md) |
| Sprint 13（2026-11-10，版本不动） | PBI-43 Codex 版 | Codex 包由脚本生成，并入 main | [sprint/sprint-13-codex.md](sprint/sprint-13-codex.md) |
| Sprint 14（2026-11-10，v5.2.0） | PBI-40 约定第一次集中修订、47 构思先发散后收敛、48 设计阶段对上五模式、49 约定精调、50 什么时候必须开设计 | 约定精调；白纸题没过线，登记 PBI-52 | [sprint/sprint-14-conventions-tuning.md](sprint/sprint-14-conventions-tuning.md) |
| Sprint 15（2026-11-12，版本不动） | PBI-55 自我反馈 | 反馈进全局记忆 | [sprint/sprint-15-feedback-loop.md](sprint/sprint-15-feedback-loop.md) |
| Sprint 16（2026-11-12，版本不动） | PBI-44 内核结构统一、57 加载分层 | 四个内核、按需加载 | [sprint/sprint-16-kernel-structure.md](sprint/sprint-16-kernel-structure.md) |
| Sprint 17（2026-11-13，v6.0.0） | PBI-54 产品日志与冲刺约定修订、58 设计约定修订、56 设计冲刺与五阶段法分清、53 Developer 在别的工具里、52 白纸入口 | 约定改顺、IDEO 日志；题 9、10 的缺口登记 PBI-59 | [sprint/sprint-17-conventions-rewrite.md](sprint/sprint-17-conventions-rewrite.md) |
| 产品日志整理（2026-11-13） | PBI-30 产品化、25 插件小修、46 Codex 小修、59 分界题的直接路径、45 流程命令、33 方法库改写 | 30 拆成 62 教学、63 体验测试、64 发布包装（看板、hook 另有 35、61）；61 拆出 66；25 关闭（③ 删，图标转 64）；46 关闭（Codex 不是核心）；59 删（普通时候不触发是好事，测试结果转为 65 的来源）；45 删（角色命令加约定已够，陌生人真在哪一步迷路再带证据登记）；33 删（与原文优先相反） | git 历史 |
| Sprint 18（2026-11-13，随 Sprint 19 发 v6.0.2） | PBI-66 日志头部、65 加载边界、60 角色说明 | 日志头部统一（承诺小表、Now、Waiting for PO、✓ 完成标记、决定前引用目标）；scrum、sprint、design 召唤才来；Master 在书面授权内代行、PO 助手身份写清。C 组 ideo 自然触发 3/9 没过，转 PBI-67（PO 定）；白纸项目的直接路径不再自动进设计冲刺——65 有意的结果，PBI-52 的直接路径行为就此改变，从角色命令进来照旧 | [sprint/sprint-18-rules-first.md](sprint/sprint-18-rules-first.md) |
| Sprint 19（2026-11-14，发 v6.0.2，连同 Sprint 18） | PBI-35 看板、61 目标常驻 hook | 看板第 1 版：scrum-kernel 的 `conventions/board.md` 与 `board-template.html`，单文件网页，产品卡、冲刺卡、设计卡，只读日志、不存状态，便宜的模型照约定生成；hook：开会话、恢复、压缩后各注一次承诺原文，承诺变了再注，可关，Codex 一并同步。频率测试：不装 hook 也过线，约定是主力、hook 补位。PO 看过真实看板，第 1 版认可，要强审重做，登记 PBI-68 | [sprint/sprint-19-board-hook.md](sprint/sprint-19-board-hook.md) |
| Sprint 20（2026-11-14，v6.0.3） | PBI-68 看板改版、64 发布包装、62 教学、63 体验测试、70 约定小修（七处） | 看板照设计的第 3 版重做成「固定页面 + 一块数据」，三档屏、离线、跟着系统的深浅色，检查脚本 `scripts/board_check/check.py`，便宜的模型能写，PO 看过说「非常好」；README、快速上手、词汇表、CHANGELOG、图标、升级与反馈；七处约定小修；体验测试照 63-a 跑：一组 3 次里两次走完，没有文档的卡点，陌生人一路装插件、开冲刺、收官、看看板 | [sprint/sprint-20-presentable.md](sprint/sprint-20-presentable.md) |
| Sprint 21（2026-11-21，版本不动，仍 v6.0.3） | PBI-74 看板重做设计冲刺卡、PBI-71 服务产品日志／已收尾的 IDEO 日志处理 | 设计卡重做为「目标原文／地图主线／独立方案区（故事板可选折叠、未选定不编造）」，产品卡与普通 Sprint 卡不变；独立 Sonnet 盲读 B 卡过线，6 组离线环境 42 卡次通过；IDEO 归属按 `For` 实际开放宿主与 `Now` 收尾态对齐 `board-log.md` 第 11、16 条与 `check.py`（13 份独立夹具＋5 负例＋79 项自测）。PO 接受增量与品味并拍板 ①（接受 2010 *Design Process Mini-Guide* 维基存档证据、另立 PBI-84 补双源署名）；「熟手」Review 无阻塞落差，3 条非阻塞建议并入 PBI-79「21+23 合流回验」备注 | [sprint/sprint-21-design-board.md](sprint/sprint-21-design-board.md) |
| Sprint 22（2026-11-21） | PBI-73 独立参谋、PBI-75 项目 Stakeholder 登记 | 参谋只读、手动发起，不传旧评议、不代 PO 决定；登记先预览同意，普通 Agent 与 Workflow 交互双入口各自按名命中。两处入口仅 Claude Code；实际模型三态仍待验证，登记写入职责的口径并入 PO 秘书议题，文档导航留 25 合流。 | [sprint/sprint-22-project-agents.md](sprint/sprint-22-project-agents.md) |
| Sprint 23（2026-11-21） | PBI-76 DoD、PBI-77 阶段放行、PBI-78 承诺、PBI-79 设计归档、PBI-69 Retro | DoD、阶段授权、承诺按原文、设计工作材料保全、Retro 分条记忆；按冻结口径 10/10，s10 定向复测 3/3。跨期核对及 Sprint 21 熟手提出的非阻塞留项见归档。 | [sprint/sprint-23-log-rules.md](sprint/sprint-23-log-rules.md) |
| Sprint 24（2026-11-21） | PBI-80 起草前读原文、PBI-81 顺序加载、PBI-82 内联原文、PBI-83 承诺 hook | 候选四题首稿前读全 12/12 对基线 0/12；四角色 4／3／3／2；Sprint Backlog 原文加载 3/3。两夹具 hook 常态 P50 降约 91%，已测承诺语义不变；未重测全流程 Outcome。 | [sprint/sprint-24-loading-reliability.md](sprint/sprint-24-loading-reliability.md) |
| Sprint 25（2026-11-21） | PBI-72 DSH 分发：验收与跨宿主维护说明 | 两个宿主的 0.6.3 新装、6.0.3 迁移与共用规则读取均在隔离环境取证；保留各自迁移步骤及实调角色边界。Claude 与 DSH 本地候选同为 0.6.3，尚未发布。 | [sprint/sprint-25-dsh-docs.md](sprint/sprint-25-dsh-docs.md) |
| Sprint 26（2026-11-22～11-23，0.7.0 待发布） | PBI-51 ✓ 2026-11-23、92 ✓ 2026-11-23、93 ✓ 2026-11-22、94 ✓ 2026-11-22、95 ✓ 2026-11-22（board-log 不转，留 `board/`，Master 2026-11-23 定）、96 ✓ 2026-11-23、97 ✓ 2026-11-23（board-log 留原处，旧约定删）；98 部分（Outcome 未证，重做见 PBI-101）；登记 101、102、103 | Memory 进插件：`skills/memory/` 清单 103 行、细则 15 个；五份旧约定删；角色入口与 DSH 带上 Memory。验证：角色入口 15/15，DSH 预载 15/15、压缩后重载 3/3，触发七格过一格待研。Outcome 未证：探路 33 条入选 0 条，对照臂不干净；PO 2026-11-23「你决定即可」，Master 定 A 收官 | [sprint/sprint-26-plugin-memory.md](sprint/sprint-26-plugin-memory.md)；审阅 [sprint/sprint-26-plugin-memory-review.md](sprint/sprint-26-plugin-memory-review.md) |
| Sprint 27（2026-11-22～11-23，版本不动，仍是 0.6.3 的未发布候选） | PBI-84 署名（IDEO 五模式双源）、PBI-85 模板与看板归位、PBI-86 Supporter 角色与改称、PBI-89 看板收尾态、PBI-90 入口九条意见 | 新角色 Supporter（秘书）：杂活、PO 的联络点、转达的 PO 意见视同 PO 的、三级分流，各角色叫法统一；模板进插件根 `template/`、看板文件进 `board/`；看板认得收尾待归档的写法（检查脚本也认只在分支上的产品日志）；五个 IDEO 模式文件署名补齐 2010／2018 双源；项目 Agent 与参谋入口九条意见做了八条（不改召唤示例）。触发测试 A 组 9／9、B 组 4／9 对 3／9、C 组 9／9；无头加载 3／3；DSH 实装三条全过；Codex 与熟手视角各提的意见都已修；旧称法与旧路径 grep 只剩放行的归档里的历史记述。 | [sprint/sprint-27-wrap-up.md](sprint/sprint-27-wrap-up.md) |
| 产品日志整理（2026-11-24） | PBI-98 关闭（加载已在 Sprint 26 验完） | 避免与 PBI-101 重复挂账：未证的 Outcome 验收全权由 PBI-101 承接，Q11 触发见 PBI-103（PO 2026-11-24 确认） | git 历史；[sprint/sprint-26-plugin-memory.md](sprint/sprint-26-plugin-memory.md) |
| Sprint 28（2026-11-24，v0.8.0 Breaking） | PBI-104 移除设计冲刺与 Designer、PBI-105 看板去设计卡、PBI-106 Sprint How 放开为方案计划；随 `design-kernel` 移除一并关闭 PBI-103 | 收敛为 Scrum Sprint 单主轨 + IDEO 五模式共享工具箱（4 角色、3 内核 + Memory 84 句柄 + 6 条偏离），保留 4 条操作纪律（先发散再收敛、隔离子代理防趋同、原型不进 Increment、保留测试证据），清零 Knapp《Sprint》15 篇全版权摘录与 `Simon & Schuster` 署名，删遗留 `scrum/sprint-26-plugin-memory/`；看板仅留产品卡与冲刺卡，`board_check` 按表头识别工作项表；Sprint How 放开为方案计划、锚定 `How ↔ Ideate` 并守住 `go-ahead`。验证：S1–S6（含独立 `plugin-validator`、DSH 网页端 4 角色与原生事件）、D1–D6（自测 43/43、文档 188 链 0 错、全仓 grep 0 意外命中）、Codex 对抗审查 8 组修订闭环、无头回归 11 项全过（含 Q11 3/3 覆盖 PBI-103、PO 裁定补测 `B1b` 2/2 与 `Q3-1b` 1/1、0 旧术语命中）；「熟手」与「陌生人」外部 Review 均 0 阻塞且满意；Output Done 7/7 全过，Outcome 本期未新测。 | [sprint/sprint-28-drop-design-sprint.md](sprint/sprint-28-drop-design-sprint.md) |
| 产品日志整理（2026-12-09） | PBI-101、PBI-102 关闭 | 删除 `headless-testing.md` 并松绑默认无头测试后：关闭 PBI-102（远程并发跑测试，PO 确认无必要）；关闭 PBI-101（原 Memory 无头对照效果测试），PO 明确 Memory 已定型、后续重构转向 Wiki 演进，由 PBI-109 承接 | git 历史 |
| Sprint 29（2026-12-09，版本暂保 0.8.0） | PBI-108 可复用规约层开关、PBI-110 看板标题截短修复、PBI-113 承诺 hook 注入 DoD、PBI-114 模板 DoD 表头同步 | 通用规约层开关 `IDEO_SCRUM_RULES` / DSH `config.rules`（预留 `wiki`、fail-closed 回退 `memory`；DSH 挂载期真关闭、CC 复用单进程 `commitments.sh` + 角色/三内核极简豁免）；双端承诺注入扩展 §1.3 Outcome/Output Done 首列短锚点（跳过表头、保留 `IDEO_SCRUM_COMMITMENTS=off`）；模板 §1.3 改为 `Commitment \| Signal` / `Standard` 并同步 `skills/memory/` 与 `stranger_test/verify.py`；看板 `shortOf()` 去冒号切分并补 `.panel { min-width: 0 }`。验证（`01c7459`）：T1–T8 全过（`--strict` 0 错、`description` 0 改、`plugin-validator` Haiku 0 阻塞、`check_dsh.mjs` 11/11、`commitments.sh` 9/9 + 亲跑复核、`board_check selftest` 49/49、`check_docs.py` 188 链 0 错、`npm pack` 91 文件、纯 LF / 0 `find` / 0 泄密）；Output Done 4/4 通过，Outcome 留待跨项目日常观察。 | [sprint/sprint-29-hooks-switch-board.md](sprint/sprint-29-hooks-switch-board.md) |
| 产品日志整理（2026-12-09） | PBI-87 关闭 | 通过现成 `/ideo-scrum:project-stakeholder` 为本仓落盘登记 `熟手`（`.claude/agents/veteran-user.md`）、`陌生人`（`.claude/agents/first-time-user.md`）、`读者`（`.claude/agents/public-reader.md`）；PO 确认现行手动版已够用，关闭 `PBI-87`（不再保留可选自动登记调研；DSH 侧原生识别留待后续 `PBI-100`，其余细节日后按需再提） | git 历史 |
| Sprint 30（2026-12-09，版本暂保 0.8.0） | PBI-107 冲刺前段 `2+2` 与 3 份原创 MIT 方法、PBI-117 看板双挂点 IDEO 展示 | Scrum 维持唯一交付主轨、IDEO 维持按需无门禁共享工具箱（物理目录沿用 `3b` 平级 `scrum/ideo-<suffix>/IdeoBacklog.md`、`For:` 绑定）；`ideo-kernel/methods/` 新增 3 份作者原创 MIT 方法（`end-state-goal.md`、`risk-questions.md`、`sprint-map.md`，均 `## Method` + 自编 CLI 中立示例；目录 38→41 篇，原 38 篇 `CC BY-NC-SA 4.0` 零改动，同步 `ATTRIBUTION.md` 与双语文档）；冲刺模板改对称 `2+2`（`1.1 Sprint Goal`、`1.2 Risk & Fear Questions`、`2.1 Map` 配 2 列索引表、`2.2 Refinement` 轻量 HMW〔去强制 POV 与投票〕并附产品 `§1.3` DoD 单行回查链）；看板 V1+D5 新增顶层 `ideos` 数组、总览冷灰虚线双挂点胶囊（产品圆下与冲刺节点下，`prevBottom` 顺延避让）、宿主卡 `.ideo-att` 轻列表与 4 项轻量 `ideoCard`（0 `innerHTML`、`<` 转义、`safeFolderLog` 中文编码路由、零 IDEO 零占位），`check.py` 扩展头部 `For:` 解析、代码围栏跳过与 81 项 `selftest`。验证（功能 `48fa63c` + 盲审定向修复 `5aa71bb`）：首次启用 `.claude/agents/veteran-user.md`（`model: opus`）盲审判定「有条件满意」（0 阻塞），其中 `M1`（收紧 `META_KEY_RE` 防中文竖线误切并补全角冒号 warning）、`L1`（`product-log.md:10` 并列轻指 `end-state-goal.md`）、`L2`（显式 `--sort=refname` 元组决胜与日志 `§5.2` 勘误补全 `Q5`）、`S1`（`sprint-02-beta` 夹具列名）均已修复验证闭环（`S2` 暂不改）；`board_check selftest` 81/81、`--render` `ok: true`、`--strict` 通过、`description` 0 改（`894/943/940/353`）、`check_dsh.mjs` 11/11、`npm pack` 94 文件（41 篇方法）、`check_docs.py` 188 链 0 错 / `selftest` 19/19，另有 Developer `48fa63c` 150 处相对路径核验与离线双样本 CDP 验真，及 PO 确认 4 张仓外成熟示例（4 冲刺 + 8 IDEO）浅深色截图；Output Done 4/4 通过，Outcome Done 与 `Q1–Q5`（`Q4` 仓外示例初步为是）标「尚未观察」。 | [sprint/sprint-30-ideo-sprint-board.md](sprint/sprint-30-ideo-sprint-board.md) |
| Sprint 31（2026-12-09，版本暂保 0.8.0） | PBI-119 IDEO 方法库补强与移除原隔离子代理草图 Memory 纪律 | 不绑死 Sprint 主线，在 `ideo-kernel/methods/` 新增 4 篇作者原创 MIT 方法（均为纯 LF、统一 MIT 头 + `## Method` + 通用 `UTC` 中立 CLI 示例，经 PO 篇幅要求精炼至 ≤ 50 行）：`scope-the-challenge.md`（42 行 / `2,962 B`，`Empathize`）、`cross-domain-reference-scan.md`（旗舰篇，48 行 / `4,644 B`，`Ideate`，三层讲透重要性、4 类触发时机、`Borrow / Leave behind` 4 字段卡、分散单喂禁共用摘要与不替代真人访谈）、`independent-solution-sketches.md`（49 行 / `4,341 B`，`Ideate`，零投票并完整承接原防趋同隔离子代理 5 项要点）、`interaction-storyboard.md`（46 行 / `4,015 B`，`Ideate, Prototype`，10–15 步静态交互分镜与 10 格恢复示例）。全活路径移除原隔离子代理草图 Memory 纪律句柄，操作纪律由 4 条收敛为 3 条（保留 `diverge-first`、`prototype-not-increment`、`keep-test-evidence`），按 D1 在 `ideo-ending.md:15`、`sprint.md:16`、`ideo-backlog-template.md:21` 补轻指；同步 `ideo-kernel/SKILL.md`（LF `16,425 B`，45 篇，`Empathize 15 / Define 16 / Ideate 16 / Prototype 11 / Test 13`）、`ATTRIBUTION.md`（38 Bootleg `CC BY-NC-SA 4.0` + 7 原创 `MIT` = 45）、`README*.md:172` 与 `docs/glossary.md:3-5`。验证（功能 `a00e426` + 瘦身与盲审修订 `1da193c`）：`veteran-user`（`model: opus`）盲审判定「有条件满意」（0 阻塞），随后按 PO `19:40` 篇幅要求与 `19:44` 全权授权一次性闭环：4 篇压至 `42/48/49/46` 行、闭合 `M1`（`sprint-backlog-template.md:45`、`sprint-kernel/SKILL.md:41`、`details/sprint.md:16` 补非门禁轻指）、闭合 `L1`（4 篇 17 处相对路径统一回 Skill 根目录基准 `missing: []`，对齐 Sprint 30 与 `dsh/index.js:17`）及 `S1`（本行不写英文旧句柄原词）；SM 复核 `--strict` 通过、`check_dsh.mjs` `11/11`、`description` 0 改（`894/943/940/353`），`npm pack` 98 文件（45 篇）、`check_docs.py` 188 链 0 错 / `selftest` 19/19、`board_check selftest` 81/81 及 121 活文件拆分词扫描旧句柄与版权词 0 违规（`a00e426` SM 亲跑 + `1da193c` 仅改 7 插件文件自检复跑）；Output Done 4/4 通过，Outcome Done 与 `Q1–Q4` 标「尚未观察」。 | [sprint/sprint-31-ideo-extra-methods.md](sprint/sprint-31-ideo-extra-methods.md) |
| Sprint 32（2026-12-09，版本暂保 0.8.0） | PBI-112 DSH 现行薄壳原型修复与解耦评估（500 字描述 / 8192 字剪枝） | 首次试跑模式 2（SM+PO 锁 `Why` → Dev+PO 直定 `What + How + 施工` → SM 独立审阅收官），在 `plugins/ideo-scrum/**` 与 `dsh/commitments.js` **0 字节改动**下摸清本机 DSH `0.2.3-alpha.4` 两条上限根因（`@deepseek-ai/dsh-tool-skill` 对 `modelInvocable` `<available_skills>` 硬截 `500` 字；`@deepseek-ai/dsh-compaction-tool-result-pruner` 在压力／溢出压缩期将 `> 8192` 码点 `tool/result` 剪为 `4096 头 + marker + 1024 尾`，而手动 `/compact` 走 `compactNow` 不调剪枝器；`preset-*` 不宜靠 Cordis 覆写）并落地过渡适配（`D1=A`）：新增零外部依赖纯 ESM `dsh/chunks.js`（266 行），将 3 个超限内核映射为 `≤ 480` 字紧凑描述（`ideo-kernel` `476`、`scrum-kernel` `471`、`sprint-kernel` `475`；`memory` `353` 直通；续片 `123–144` 字，`userInvocable: false, modelInvocable: true`），并按 `## ` 章节与 `---`+`> Source:/License:` 署名块绑定、续表重复双行表头、围栏／代理对安全码点边界及动态预算（`≤ 7200` cp，深路径钳制且 `>= 1000` 守卫）确定性切分；更新 `dsh/index.js`（142 行）保持 `/role` `rolePrelude()` 首轮未切分全文预载，并在压缩后 `runtime-context` 增设 `${carrier.id}` 与 `sprint-kernel` 双独立重载子句（`rules: "off"` 下保留 `sprint-kernel` 子句并顺带补齐 DSH 侧子代理 `ideo-scrum rules-layer: off` 透传；`PBI-118` 保持开放不关闭）。定案并落盘 **`D2=G1`**（CC 正文继续仅按 `1024` 与自足性演进，`500/8192` 由 `dsh/` 与 `check_dsh.mjs` 吸收）与 **`D3=R1`**（`PBI-100` 前薄壳继续留主仓 `main`，保 100% 单源零漂移），并随收官同步 `docs/maintaining.md:15` 与 `docs/maintaining.zh-CN.md:15`。验证（功能 `0d169ff` + 盲审微修 `b24d655` + 合并 `387e318`）：仓外 `S:\IDEO-Scrum-Archives\sprint-32-dsh-shell-limits\t4\` 留存内置浏览器 DSH `0.2.3-alpha.4` WebUI + `session.v4.jsonl.zstd` + 本机真实 `ToolResultPruner` 双验（`/` 菜单 4 角色完整且 0 续片；10 个清单 0 截尾；`/compact` 后自动按序重载 `memory` 1–3 与 `sprint-kernel` 1–2；10/10 持久化 `skill` `tool/result` 返回 `null`，未切分正例 `14664 → 5159` cp 命中剪枝）；`veteran-user` 独立盲审（派发 `model: opus`）判定「有条件满意」（0 阻塞），闭合 `M1`（如实补注 `T4` 会话交互绑定 `S:\IDEO-Scrum`、93 事件中 10 次调用全为只读 `skill` 0 写操作，截图 `03` 19 文件卡系同期 Sprint 31 合流）、`SM-L1`（还原 `dsh/index.js:60` ASCII `\uFEFF`）、`L1`（`relRefRe` 扩入 `memory\|wiki`，链接校验 `93 → 112` → 45 篇 `118`）、`L2-a/b`（双语维护文档 + `Memory`/`Wiki` 同源哨兵）与 `S2-b`（空行归一对称），暂缓 `L3`/`S1`/`S2-a` 并记理由。合入 `main`（45 篇方法基线 `387e318`）后 SM 亲跑 `check_dsh.mjs` **12/12**（`ideo-kernel` `5633/7671/3631`、`scrum-kernel` `6308/7042`、`sprint-kernel` `6898/7317`、`memory` `5532/6667/1836` cp 全 `< 8192`，`verifiedLinkCount: 118`）、`--strict` 通过、`npm pack` **99 文件**（`573,531 B`，45 篇方法含 `dsh/chunks.js`）；Output Done 4/4 满足，Outcome Done 隔离单会话实证通过、跨项目日常待持续观察，`Q1–Q4` 全回标「是」。 | [sprint/sprint-32-dsh-shell-limits.md](sprint/sprint-32-dsh-shell-limits.md) |
| Sprint 33（2026-12-10，版本暂保 0.8.0） | PBI-118 Sprint 29 复扫与修补（扩展覆盖 Sprint 29–32 全量净改动 `0fd1c43..187fad0`） | 按 PO 要求先对 `origin/main..187fad0`（66 文件，排除归档冲刺日志）跑单遍只读 `codex exec --no-daemon` 全量盲扫（`gpt-6.2-sol` / `max`，报告 `S:\IDEO-Scrum-Archives\pbi-118-codex-review\report.md`，结果 `1 B / 14 M / 12 L / 4 S`），经 SM 逐条核真去重并与 `PBI-118` (B) ①–⑤ 合并，在 `dsh/chunks.js`、`dsh/index.js`、`AGENTS.md`、`CLAUDE.md`、`CHANGELOG.md`、`plugin.json` 及全部第三方原文 **0 字节改动**下，以模式 2（Developer 独立建树）一次性闭环 **20 项原缺陷**（`B1、M1–M5〔M3 轻防〕、M7–M14、L6–L11`）+ SM 5 条 nit（代码提交 `20f8f94`，16 文件 `+1859/-441`）；随后正式 `Sprint Test` 阶段由 `codex exec --no-daemon` 纯 Code Reviewer 定点复扫 `187fad0..20f8f94`（`gpt-6-astra` / `max`，报告 `s33-recheck-report.md`，结果 `0 B / 5 M / 6 L / 2 S`），在分支单笔提交 `c5889c3`（9 文件 `+359/-97`，含 Test 内批准 `+1` 修正 `scripts/stranger_test/driver.py:1081` 正向夹具缺标题）全数闭环全部 **13 项**（`RM1–RM5`、`RL1–RL6`、`RS1–RS2`），由 SM 逐行复核逻辑 diff 并依据 PO `11:26+08:00` 全权授权收官合入（`f88e2f6`），同步本文件 `§1.3` 边界说明与 `§2.1` 读者草稿评审边界。终验全绿：`sh -n` RC=0、`claude plugin validate --strict plugins/ideo-scrum` 通过、`plugin-dev:plugin-validator`（派发 `haiku`，自报 `Gemini 4 Hydrogen (Medium)`）在 `0ee3a5f` PASS（0 阻塞 / 2 既有 `advisor.md` 警告）且 `c5889c3` 聚焦复验 PASS（0 阻塞 / 0 警告）、`check_dsh.mjs` **13/13**、`board_check selftest` **109/109**（合法看板 `--render` `ok: true` 且已移除 `--allow-file-access-from-files`；`0ee3a5f` 篡改页 `RC=1` 拒启浏览器）、`verify.py` + `driver.py:1081` 离线核验通过、`check_docs.py` **188 链 0 错** / `selftest` **19/19**、`npm pack` **99 文件**（`578,121 B`）；Output Done 4/4 满足、Outcome Done 4/4 标「尚未观察」、`Q1–Q4` 全回标「是」；11 项既有暂缓项（`M6、L1–L5、L12、S1–S4`）留待后续。 | [sprint/sprint-33-codex-review-fixes.md](sprint/sprint-33-codex-review-fixes.md) |
| Sprint 34（2026-12-10，版本暂保 0.8.1） | PBI-120、PBI-121、PBI-122、PBI-123 | 按 PO「奥卡姆剃刀」原则一次闭环四项清理（Developer `sprint-34-developer-occa` 模型自报 `Gemini 4 Carbon (High)`，分支 `sprint-34-occam-cleanup` 代码提交 `0e3bfd0`，`49` 文件 `+1118/-659`，`A: 2 / D: 6 / M: 41`；依 PO `18:20+08:00` 授权 `--no-ff` 合入 `main` @ `e1ed9e2`，保留前置 `PBI-109` 补充 `ffe1f59`）：① **`PBI-121`（S）**：移除 `plugins/ideo-scrum/agents/advisor.md`、`claude-skills/{project-stakeholder,second-opinion}/SKILL.md`、`docs/project-agents*.md` 及全仓活引用（`second-opinion` 与 `advisor.md` 原文固定于 `tag v0.8.1` 已转达 Supporter 另行迁往 `seapawn-plugins` 专供 Claude Code）；`plugin.json` 去 `skills` 字段；保留本仓自用 `.claude/agents/*.md` 三张角色卡；② **`PBI-120`（M）**：`plugins/ideo-scrum/hooks/commitments.sh`（`854` LF 行）与 `dsh/commitments.js` 同步将 `§1.3` DoD 首列破坏性切为仅认 `Guardrail / 护栏`（拒绝旧 `Commitment / 承诺`，单行目标表维持 `Commitment / 承诺`），新增单开冲刺 `§1.2` `Risk / 风险` 首列抽取（标签 `Sprint Risks` / `本期风险`，跳过空／`<...>`／纯横线含 `——`），补 `Context/背景/上下文` 越界守卫与五层语种兜底；③ **`PBI-122`（S）**：保留 `plugins/ideo-scrum/board/` 仅放 `scrum-board-template.html`（仅 4 处路径文案），将原 `14.7 KB` `board-log.md` 精简为单文件 `plugins/ideo-scrum/skills/memory/details/board.md`（`50` LF 行 / `5,189 B`，减约 `65%`）；`scripts/board_check/check.py` 新增 `sprint_selected_items()` 按 `§2.1` `PBI` 列多号切分去重并跳过 `—`/`——`、`NEW` 报非阻塞 warning；④ **`PBI-123`（M）**：三份日志模板表头分别压为 `1 / 3 / 3` 行纯状态、注释压至 `1–2` 行并删防御语；`ProductBacklog` 切为 `## 2. Context`（`§2.1 Stakeholders` + `§2.2 Architecture`）、`§1.3` `Guardrail / 护栏`、第 7 列 `Refinement / 精化`；`SprintBacklog` 切为 `§1.2` `Risk \| Question`、`§2.1` Mermaid 挂 `(PBI-xxx)` + `HMW \| PBI`（HMW 彻底迁离 `§2.2`）、`§2.2 Refinement` 自由无表、`§3` 删固定小标题、`## 4. Increment`；原创 MIT 方法 `risk-questions.md`（`44` 行）与 `sprint-map.md`（`49` 行）同步且 `≤ 50` LF 行；本仓 `ProductBacklog.md` 与归档冲刺日志同步迁移。SM 独立核验（`0e3bfd0`）：`sh -n` 及卫生（`0 CR`/无 BOM/零 `find`/`awk [...]` 纯 ASCII）通过；`claude plugin validate --strict` 通过；`plugin-dev:plugin-validator`（派发 `haiku`，自报 `Gemini 4 Hydrogen (Medium)`）**0 阻塞 / 0 警告**；`check_dsh.mjs` **13/13**；双端实盘与隔离负例 hook 逐字节一致；`npm pack` **99 文件**（`566,405 B`，`0.8.1`）；`check_docs.py` **184 链 0 错** / `--selftest` **19/19**；`board_check selftest` **111/111**；`stranger_test driver.py selftest` **ok**；只读文件（38 篇 Bootleg、5 篇未改 MIT、5 篇 `IDEO-modes`、SG2020/SGEP 摘录、`dsh/{index,chunks}.js`、`.claude/agents/*.md`、版本 `0.8.1`）`0 B`；19 项退休词与密钥／`?token=` 均 `0` 命中。Output Done 4/4 满足、Outcome Done 4/4 标「尚未观察」、`Q1–Q4` 全回标「是」。待发版升级本机插件后向 `rock mass.harness` 发送 DoD 列名迁移反馈。 | [sprint/sprint-34-occam-cleanup.md](sprint/sprint-34-occam-cleanup.md) |
| Sprint 35（2026-12-10，随 v0.8.2 发布） | PBI-115 | PO 亲自 `po-as-developer` 结对完成核心技能原典重写与命令模板过渡清理（Developer `sprint-35-developer-core` 基线 `762e389`，含 `WI-3a` `1dd7e51` 与 `WI-3b` `cb07375`，`72` 文件 `+663/-421`；SM 补 N1/N2 两行 `8f50140`；依 PO `22:37+08:00` 直接确认 `--no-ff` 合入 `main` @ `c24deb0`，保留前置 `PBI-109` 项 `③` 提交 `c1f224a`）：① **三核心内核原典重写与单向依赖解耦**：`ideo-kernel`、`scrum-kernel`、`sprint-kernel`（含 `dsh/chunks.js` 短描述）全部清零 `memory` / `rules-layer` 反向引用；开放触发的 `ideo-kernel` 收束为 4 个 H2（单一 `## Use Protocol`），融入 `FB-010`、`FB-013`、遇盲区自然直问 PO 与禁投票偏离；`sprint-kernel` 五事件必读置顶、保留 `Sprint Backlog` 2501 字内联原典与 3 行 CC BY-SA 4.0 头、五阶段表 `What` 补 `modes/define.md` 并区分交付验收与学习型原型测试；`scrum-kernel` 拆清 Scrum Team 与外部主体／AI、分层 4 正式事件与持续 `Refinement`、补 SGEP `v2026.1` 与 `FB-008` 产品未来状态锚点及 `end-state-goal.md`；原 `## The Memory` 独有起草必读细则、模板路径与 `Map → HMW → PBI` 思维链无损回融至 `skills/memory/`；② **五模式改名与 45 篇双层触发**：五模式目录 `R100` `0 B` 迁为小写 `modes/`（活跃引用全清零），`ideo-kernel` 方法表扩为 5 列（新增 `Sprint Stage`），45 篇 `Trigger === Use Before` 重复由 `44/45` 降至 **`0/45`**，修正 5 篇 `> Modes:` 顺序，7 篇原创 MIT 保持 `42–49 ≤ 50` LF 行；③ **4 命令与 3 模板过渡清理（终态留 `PBI-109`）**：4 命令移除开头 Claude Code / DSH 特殊化并理顺 6 处边界（含 `supporter.md` 去硬编码 `plugin files`）；3 模板清掉 `#13-definition-of-done` 断链、孤儿 `(memory-slug)`、插件内部路径与冗余注释，保留全部 hook／解析表头。SM 独立核验（`762e389` + N1/N2 补丁 `8f50140`）：`claude plugin validate --strict` 通过；`plugin-dev:plugin-validator`（派发 `haiku`，自报 `Gemini 4 Hydrogen (Medium)`）**0 阻塞 / 0 警告**；`Explore` 独立只读复核（自报 `Gemini 4 Neon`）**0 阻塞**；`check_dsh.mjs` **13/13**；`npm pack` **99 文件**；`check_docs.py` **184 链 0 错** / `--selftest` **19/19**；`board_check selftest` **111/111**；`stranger_test selftest` **ok**；`sh -n commitments.sh` **OK**；5 篇 `modes/` 与 38/38 篇 Bootleg 原文 `0 B`；脱敏 0 命中。Output Done 4/4 满足、Outcome Done 4/4「尚未观察」、`§1.2` 风险 4/4「是」；4 项非阻塞小项（`N3–N6`，含 `details/roles.md` 滞后）延 `PBI-109`；Retro 记忆 `core-kernels-unidirectional-decoupling.md` 已落盘。 | [sprint/sprint-35-core-skills-rewrite.md](sprint/sprint-35-core-skills-rewrite.md) |
| Sprint 37（2026-12-12，版本保持 0.8.2，暂不发版） | PBI-127 | 并行单条冲刺完成 `sprint-kernel` 专属方法库建置与冲刺 HMW 耦合剥离（增量子树 `ddb413d`、独立 Test `e9c1ffa`、`--no-ff` 合入 `main` @ `c0ca851`，tag `sprint-37-sprint-kernel-methods`，17 个产物／文档／校验文件）：① **3 篇原创 MIT 冲刺方法归位**：将 `end-state-goal.md`（48 行，`R100` `0 B`）、`risk-questions.md`（44 行，`R100` `0 B`）与瘦身后的 `sprint-map.md`（44 行纯 `§2.1` 目标态体验 `flowchart TD`，清零 HMW / `\| HMW \| PBI \|` / 看板旧耦合）迁入 `sprint-kernel/methods/`，`sprint-kernel/**` 零 `CC BY-NC-SA` 渗入；② **`ideo-kernel` 留守与三核同步**：`how-might-we-questions.md` 留原位纯按需调用，仅清 `:12,:28` 旧 `§2.1` 注记，`point-of-view.md` / `journey-map.md` 改跨核路径（38/38 篇 Bootleg `Cleaned Transcription` `0 B`）；`sprint-kernel/SKILL.md`（保留 2,501 字 SGEP 摘录 `0 B`）增 3 行 `## Sprint Methods` 表且 `What` 去除 HMW；`ideo-kernel/SKILL.md` 收为 42 篇（38 Bootleg + 4 MIT），`scrum-kernel/SKILL.md` 改新路径；三核零规约反向引用；③ **共用文件、署名与校验守卫**：最小化同步 4 份并行共用 `memory/details/`（`goal-fixed`、`product-log`、`refinement`、`sprint`），校准 `ATTRIBUTION.md` 与 `README*.md:171`（`4+3=7` 篇原创 MIT），`scripts/check_dsh.mjs` 新增递归扫描 `skills/*/**/*.md` 子文件相对链接实存断言。SM 独立核验（`ddb413d`）：`claude plugin validate --strict` 通过；`plugin-dev:plugin-validator`（`haiku`）**0 阻塞 / 0 警告**；`Explore` 独立只读复核 **0 阻塞**；`check_dsh.mjs` **13/13**（268 处相对链接实存、`sprint-kernel` 深路径 2 片均 `< 8,192` cp）；`npm pack` **99 文件**（`211,230 B`）；`check_docs.py` **184 链 0 错** / `--selftest` **19/19**；`board_check selftest` **111/111**；`sh -n commitments.sh` **OK**，双端 hook 同构 **`true`（`843` 字）**；活跃旧路径与脱敏均 `0` 命中。Output Done 4/4 满足、Outcome Done 4/4「尚未观察」、`§1.2` 风险 3/3「是」；非阻塞 `N1/N2` 与 5 处并行过渡旧 HMW 位留交 Sprint 36 收口；Retro 2 条记忆已落盘。 | [sprint/sprint-37-sprint-kernel-methods.md](sprint/sprint-37-sprint-kernel-methods.md) |
| Sprint 36（2026-12-12，版本保持 0.8.2，暂不发版） | PBI-116、PBI-125、PBI-126 | PO 结对 + AI 收口完成主插件纯原典去私货化、独立伴生插件 `ideo-scrum-wiki` 双端真开关、单源只读 `stakeholder` Agent、极简 `scrum/sprint/` 架构与仓根不可变 `raws/` 原料库（`3d9a09d`→`d04f13e`→`7536913`→修复 `47c14b4`→独立 Test `1aec88f`→`--no-ff` 合入 `main` @ `56b8c52`，tag `sprint-36-protocol-and-raw-corpus`）：① **主插件薄核（`PBI-116`/`126`）**：3 纯骨架模板（冲刺留 `§2.1` 纯体验 Map 与 `§2.2` 自由留白、零 HMW、轻量 `How` 与 4 道 `Gate`；IDEO 固化 `POV`+`HMW` 与 4 道 `Gate`；产品日志无门禁）、3 命令（`master` 改名自 `scrum-master`、`developer` 升 SGEP `Product Developer`、`supporter`）、单源只读 `agents/stakeholder.md`；移除 `skills/memory/`，`plugins/ideo-scrum/**` 零规约反向引用；② **双端真开关与单源只读 Agent（`PBI-125`）**：`.claude-plugin/marketplace.json` 登记双插件，`plugins/ideo-scrum-wiki/` 承接 `wiki` 技能（14 份精准校准作 Sprint 38 基板）与深度感知 `wiki-trigger.sh`；DSH `dsh/index.js` 导出非 volatile `export const Config`（`wiki\|memory\|off`）真卸载，`cordis.patch.yml` 单源剥离 `stakeholder.md` 且锁死 `{ write: false, edit: false }` 与 `maxDepth: 1`；③ **原料库与极简目录（`PBI-126`）**：仓根落盘 `raws/README.md` + `01–07`（`status: immutable-raw`，排除在 `docs/` 与发包外）；废除 `scrum/documents/`（历史冲刺归 `scrum/sprint/`、`ExpertNotes.md` 归 `docs/`），同步适配 `board_check`、`check_dsh`、`check_docs`、`stranger_test` 与中英公开文档。SM 独立核验（`7536913` 独立 diff 复核抓出 `B1/B2/N1–N5` 并于 `47c14b4` 全闭环）：`--strict` x3、`plugin-validator`（`haiku`）0/0、`check_dsh` **13/13**、DSH `0.2.3-alpha.4` 真 `schemastery` 实测通过、`npm pack` **98 文件**、`check_docs` **204 链 0 错** / `--selftest` **19/19**、`board_check` **117/117**、`stranger_test` **ok**、双端 hook 同构 **`true`（735 字）**、三核心内核与 `dsh/chunks.js` `0 B` diff、`references/` `0` 追踪、UTF-8 全 LF 零实密；Output Done 4/4 满足、Outcome Done 4/4「尚未观察」、`§1.2` 四风险 4/4「是」；2 处核心内核 `Handback` 转交 Sprint 38 `PBI-109`，Retro 3 条记忆已落盘，磁盘临时中文翻译与已收编反馈已同步清净。 | [sprint/sprint-36-protocol-and-raw-corpus.md](sprint/sprint-36-protocol-and-raw-corpus.md) |
| Sprint 38（2026-12-12～13，汇总 Sprints 36–38 发 v0.9.0） | PBI-109 | 按 Anthropic Knowledge Wiki 四阶段动态 `Workflow` 与 Karpathy LLM-Wiki 三层架构彻底重构伴生插件 `ideo-scrum-wiki` 并完成双模板 5-Gate 修正与 `RAW-08` 真实增量编译闭环（`2146684 → 23f2ca8` 基线 Commit A → `5474eaf` `RAW-08` 增量 Commit B → `f94b885` → `5b7d14b` → `919a9c2` → `e511ff4` → `--no-ff` 合入 `main` @ `2ea54f9`，tag `sprint-38-wiki-compiler-cutover`）：① **深度知识图谱重构**：深扫 Sprint 28–37 全量 15 条脱敏 Master/Dev 转录 + `RAW-01..07`（`18/18` 批次 `Check what ran` 对账），彻底删除旧 `details/` 13 篇，建成 4 域 **21 篇原子互链节点**（`roles/` 5、`artifacts/` 5、`workflows/` 9、`architecture/` 2，全员 `4,371–6,142 B <= 6,144 B` 纯 LF）+ `_index.md`（`5,984 B`）+ `SKILL.md`（`14,206 B` / `14,092 cp`，`:12` 显式免重复读 `_index.md`），落盘 `raws/{_schema,_log}.md` 与 `scripts/wiki_lint.py`（10 项图健康度 + 双向 1:1 溯源 + 零 `rmtree` 安全准备器 + **49/49 正反变异自测**）；② **双模板 5-Gate 与 `RAW-08` 增量闭环**：`sprint-backlog-template.md:40` 补 `Gate (Increment → Test)`、`ideo-backlog-template.md:33` 补 `Gate (Prototype → <Next mode or Close>)`，封板不可变 `RAW-08`（`RAW-01..07` `0 B`）覆盖旧 4-Gate 与禁 `Workflow` 旧误并吸纳 11 条跨仓脱敏原则，实证 `wiki_lint` 先红后绿与 `23f2ca8..5474eaf`（25 文件 `+236/-124`）增量闭环；③ **随期尾项与全仓同步**：校准 `ideo-kernel/SKILL.md:8-9,21-22,56` 与 `cross-domain-reference-scan.md:42`（L0 零反向引用，38 篇 Bootleg 与 5 篇 `modes/` `0 B`），`check_dsh.mjs`（13/13）强化 Test 4 递归 23 篇旧名扫描与 Test 11 双端 3 形态归档纯基线全等，全仓活跃文件旧 `details/` 归零、`docs/` 旧平铺句柄全迁直链（`check_docs` **222 链 0 错**）。SM 5 层独立核验全绿（`919a9c2`）：`--strict` x3、`plugin-validator`（`haiku`）0/0、两轮干净 diff 审计（Round 1 抓 `B1–B3` 闭环于 `f94b885`，Round 2 复核 Codex 23/23）、新鲜只读 `veteran-user`（「有条件满意」，抓 `V-B1/V-B2` 闭环于 `5b7d14b`）、单遍只读 Codex 异构审阅（`gpt-6.2-astra` / `max`，`5 B / 15 M / 4 L` → **`24/24` 全闭环**于 `919a9c2` + `e511ff4`）、`npm pack` **107 文件**、`board_check` **117/117**、`stranger_test` ok、DSH `0.2.3-alpha.4` 真 `schemastery` 通过；Output Done 4/4 满足、`§1.2` 四风险 4/4「是」；依 PO `2026-12-13T00:31:23+08:00` 全权授权收官同步 `AGENTS.md:61`、落盘 3 条 Retro 记忆并单独提交 `v0.9.0` 发版推送与本机双端升级。 | [sprint/sprint-38-wiki-compiler-cutover.md](sprint/sprint-38-wiki-compiler-cutover.md) |
