# Product Backlog — IDEO-Scrum

## 1. 产品

### 1.1 Product

| 承诺 | IDEO-Scrum——面向单人与 AI 协同的跨宿主方法论插件，以 Scrum Sprint 为唯一交付主轨、IDEO 五模式为按需探索工具箱，引导人与多 AI 会话把项目从想法推进到可验收增量。 |
| --- | --- |

> **形态与边界**：当前作为 Claude Code 双插件市场（核心主插件 `ideo-scrum` + 可选工作约定伴生插件 `ideo-scrum-wiki`）与 DeepSeek Harness（DSH）bundle 分发、共用同一份方法论正文；只提供方法论引导、流程规约与轻量化辅助工具（3 个角色命令、只读 `stakeholder` Agent、三核心内核 Skill、可物理真卸载的伴生 Wiki 规约层与按需去偏 `second-opinion` 技能及默认 `effort: max` 只读 `advisor` Agent、纯格式骨架日志模板、承诺／护栏／风险双端注入、本地常驻自刷与离线双模只读看板），不做项目管理软件或团队协同平台（不接 JIRA / Linear，不另存任务状态），也不做通用大模型执行或编排底座。所有事实与状态只留在项目的 Markdown 日志与 Git 历史中。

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

> 召唤独立 Stakeholder 子代理时指定一行作为角色卡，它只看「视角与边界」允许的范围（纯文档／规约走第一档只读审阅，交互与运行态体感走第二档 `%TEMP%`/`/tmp` 隔离沙盒实际体验）；Supporter 为常驻支持会话（SGEP 中 Stakeholder 的一种），不替代独立外部审阅。

| 谁 | 想要什么 | 视角与边界 | 何时召唤 |
| --- | --- | --- | --- |
| **SeaPawn（PO，人）** | 在多项目日常里顺手落地 IDEO + Scrum，把握产品方向与关键品味 | 唯一人类角色；拥有 Product / Sprint Goal、优先级、阶段放行、承诺变更与对外发布决定权 | 每个阶段门禁、冲刺事件、方向与品味裁决 |
| **熟手**（重度 solo 开发者） | 跨项目、跨宿主（CC / DSH）流程自动跟着插件走，不用反复口述规矩，断线或压缩后能接上 | 可看全部：插件、产品日志、冲刺日志、实战反馈 | Sprint Review 看增量；改规约、模板或 hook 前验顺手度（.claude/agents/veteran-user.md，交互改动走隔离沙盒实跑） |
| **陌生人**（首次安装者） | 装上就知道第一句说什么、术语清楚，不问作者也能走完首个冲刺 | 仅看插件、`README` 及其直链文档（不看本仓内部日志与作者记忆） | 体验测试；Review 涉及入口、快速上手、术语或安装迁移时（.claude/agents/first-time-user.md，交互改动走隔离沙盒实跑） |
| **读者**（公开分享受众） | 不装插件也能读懂并套用 solo + AI 的 Scrum 与设计思维做法 | 仅看公开发布的文章、网页或视频，或本次召唤明确交付评审的待发布分享草稿（不看本仓其他内部日志与作者记忆） | 公开方法论分享草稿评审（PBI-12）（.claude/agents/public-reader.md，只读） |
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
    REV["⑧ Sprint / IDEO Review（删除活跃日志 · 未应用 IDEO 原型可留 · 保鲜产品日志）"]
    RET["⑨ Retrospective（跨冲刺教训与负结果分条写入记忆）"]
    OBS["态势与防漂移（承诺／护栏／风险注入 · 双端真开关 · 本地常驻单/多轨自刷与离线看板）"]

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
| 独立伴生规约层（Wiki） | `plugins/ideo-scrum-wiki/`（`skills/{wiki,second-opinion}/`、`agents/advisor.md`、`hooks/`） | 单向引用主插件组件名，承载按 LLM-Wiki 与 Knowledge Wiki 规范编译的纯英文双入口知识图谱（轻量单分片入口 `SKILL.md` ≤ 6 KB / < 7,200 cp → 唯一完整目录 `_index.md` ≤ 6 KB → 4 域 27 原子节点含 `roles/escalation-tiers.md` 与 `artifacts/board-extraction.md`，全员 ≤ 6 KB，行级 `[RAW-NN#X.Y, ...]` 溯源与 `[[slug]]` 互链）以及按需显式召唤的去偏 `second-opinion` 技能（单分片 < 7,200 cp）与默认 `effort: max` 纯 `Read` 硬件只读 `advisor` 子代理；CC 经 `PostToolUse(Skill)` + `SessionStart(compact)` 精准唤起、禁用即连同 `second-opinion` 与 `advisor` 零残留卸载，DSH 经非 volatile `Config.rules`（`"wiki"` / `"memory"` / `"off"`，含 `createFallbackSchema()` Standard Schema v1 `~standard.validate`）挂载期动态注册并在 `"off"` 时物理零残留卸载 | CC & DSH 共用 |
| 角色命令与只读 Stakeholder | `plugins/ideo-scrum/commands/`、`plugins/ideo-scrum/agents/stakeholder.md`、`dsh/`、`cordis.patch.yml` | `master`、`developer`、`supporter` 三个薄核命令（去个人私货化，含 `supporter` PO 秘书与日常看板维护定位及 `master` 授权/兼任精准边界）+ 单源硬件级只读 `stakeholder` Agent（第一档只读审阅：CC 锁只读工具，DSH 挂只读 `preset-stakeholder` 与 `maxDepth: 1` `stakeholder` 工具；交互体感改动走第二档 `%TEMP%`/`/tmp` 隔离沙盒实际体验）；DSH 由 `dsh/chunks.js` 承担 ≤500 字符短描述与按 7,200 码点预算切分（保渲染正文 <8,192 cp；三核心内核分片，瘦身 `wiki` 单分片）、`dsh/index.js` 承担挂载期 `Config` 规约开关与压缩重装提示（含 `dsh/locale/{en,zh}.json`） | 正文共用；入口与预算各自适配 |
| 纯骨架模板与只读看板 | `plugins/ideo-scrum/template/`、`plugins/ideo-scrum/board/` | 零 HTML 备注的产品（分块卡片 `## 3`）／冲刺（5 道 `Gate` + `## 3. How` 正式 3 列 `\| Done \| Slice \| Actionable Plan \|` 表头与首列独立 `✓` 切片状态）／IDEO（5 道 `Gate` + `## 3. Ideate` 不编号 `### Proposal` 方案小节）三份纯格式骨架模板，与 `board/scrum-board-server.py` 本地常驻单/多轨自刷只读看板服务（`127.0.0.1`，含非原子落盘快照保护与 `--write-static` 导出）及 `board/scrum-board-template.html` 双模单页无状态看板（架构与提取规则在 `plugins/ideo-scrum-wiki/skills/wiki/artifacts/{stateless-board,board-extraction}.md`） | CC & DSH 共用 |
| 承诺与风险注入 | `plugins/ideo-scrum/hooks/`（`hooks.json`、`commitments.sh`）、`dsh/commitments.js` | 注入 `Product`、`Product Goal`、`§1.3` DoD 护栏（仅认 `Guardrail`／`护栏`）与单开冲刺 `Sprint Goal` 及 `§1.2` 本期风险（`Risk`／`风险`首列，仅扫本轨 `<track>/scrum/sprint-*/` 活动路径；CC 5 事件钩子支持真 Monorepo 多产品开场中立名片、单会话选轨与仓外跨 Worktree 锁轨及 `SubagentStart` / `start_session` 护栏，单根仓保零感知快车道）；可用 `IDEO_SCRUM_COMMITMENTS=off` 关闭 | CC & DSH 各自适配 |
| 清单、原料库、文档与校验 | `.claude-plugin/marketplace.json`、双插件 `plugin.json`、`package.json`、`.github/workflows/`、`raws/`、`ATTRIBUTION.md`、`CHANGELOG.md`、`README*.md`、`docs/`、`scripts/`、`.claude/agents/` | CC 双插件市场／清单、DSH 包配置（物理排除 `raws/`）与云端 Ubuntu 确定性 CI；活跃方法论原料库与编译宪法 `raws/`（按主题就地修订、Git 留史）（`01–12`、`_schema.md`、`_log.md`）；授权署名、更新记录、中英 README、`docs/`（含 `ExpertNotes.md`、`monorepo-scrum-design.md`）；校验脚本（`wiki_lint.py`、`check_dsh.mjs`、`check_docs.py`、`check_pack.mjs`、`board_check/check.py`、`stranger_test/`）；`.claude/agents/` 三张本仓自用角色卡（`public-reader` 硬件只读，`veteran-user` / `first-time-user` 支持隔离沙盒实际体验） | 仓库级 |

## 3. Product Backlog Items

> 编号仅作唯一枚举，不代表优先级（取新号须同时核对 `## 3` 与 Git 提交历史——`git log -p -- scrum/ProductBacklog.md`，兼容既有带 PBI 编号的 `sprint-*` tag 附注——取历史最大号 `+ 1`）；精化只记决定、来源与开放点，做法留到冲刺日志（PO 2026-11-13）。卡片分块写法见伴生 Wiki 的 `numbers-not-ranks`；历史冲刺回溯靠 `git` 提交历史（及永久保留的既有或 PO 显式指定 `sprint-*` annotated tag，日常收官默认不自动打 tag），持久架构／规格入 `docs/`，跨冲刺教训与被否决／做废 PBI 负结果入项目记忆。

### PBI-12：方法论分享——公开系列

- **状态**：以后
- **规模**：L
- **位置**：产品之外：分享线
- **用户故事**：作为读者，我想要一套公开的方法论分享（系列文章、网页或视频），讲清 solo + AI 怎么用 Scrum 和设计思维，以便不装插件也能学会、用到自己的项目里
- **精化**：置顶 #1（PO 2026-12-09 指定放首行，暂不选）：尚未成熟，预计结合 SuperAgent 理论再构思；公开发布前须核 d.school 非商业授权并经 PO 确认。素材：[ExpertNotes.md](../docs/ExpertNotes.md)、`git show 3f43476:scrum/documents/five-stage-mapping.svg`（旧三段图，用前需改）。来源：2026-10-24 PO 改为方法论分享。

### PBI-111：可选自动做梦／自演化机制

- **状态**：以后
- **规模**：L
- **位置**：插件：自演化扩展（DSH 优先／CC 待研）
- **用户故事**：作为 PO，我想有一个可开关的自动「做梦」机制，定期扫描本地项目记录并提出或执行对插件自身的改进，以便插件能随真实使用持续自演化
- **精化**：置顶 #2（PO 2026-12-09 指定放「以后」组，远期做；来源 `FB-007` LLM-Wiki 机制）。与 `PBI-109`（静态互链 Wiki，不做梦）并列独立，作为额外可选开关；DSH 侧较易落地，Claude Code 侧难度较高，需评估安全与人工确认边界。

### PBI-154：剥离个人工作约定 Wiki 至 `seapawn-plugins`，让 `IDEO-Scrum` 回归纯粹框架

- **状态**：待选
- **规模**：待估
- **位置**：伴生插件与分发契约（`plugins/ideo-scrum-wiki/`、`.claude-plugin/marketplace.json`、`dsh/`、`package.json`、主插件 `plugins/ideo-scrum/` 相关清理与外部仓 `seapawn-plugins`）
- **用户故事**：作为与多个 AI 角色协作的 PO，我想把带有个人偏好与细节要求的伴生工作约定从公开的 `IDEO-Scrum` 仓库剥离并迁入私有 `seapawn-plugins`，让公开的 `IDEO-Scrum` 保持纯粹干净，同时保留可按需演进的极简个人工作约定。
- **精化**：**2026-12-28T20:40:32+08:00 立项；2026-12-29 经 `ideo-wiki-simplification` 收口并完成分诊定案（来源：`fb-052`、`fb-054`）**：29 篇 / 161 KB 百科式伴生 Wiki 不仅 token 沉重、维护耗神，还把情境做法写成普适指令压制 AI 常识判断（如按 diff 可自选的测试被逼成全套）。PO 拍板**从公开仓整包撤出伴生插件 `plugins/ideo-scrum-wiki/`**（含 `skills/wiki/`、`second-opinion` 与 `advisor`，同步清理 `dsh/`、`marketplace.json`、`package.json`、`scripts/wiki_lint.py`、`check_pack.mjs` 与 `check_dsh.mjs`），让 `IDEO-Scrum` 回归单插件纯粹框架。**本轮已沉淀共识与落地范围**：① 4 文件极简原型保留在 `scrum/ideo-wiki-simplification/prototype/` 作为种子移交私有 `SeaPawn-Plugins`（对应 `PBI-039`，`second-opinion` 留 `SeaPawn-Plugins` 独立维护）；② 同步清理主插件 `ideo-kernel` 中已被 PO 废除的「外层头脑风暴」措辞；③ 落实 `fb-054`（**2026-12-29 PO 明确拍板**）：不在 Wiki 里给 Stakeholder 堆砌过多条条框框，直接将主插件 `plugins/ideo-scrum/agents/stakeholder.md`（及 DSH 预设）的工具权限拉满至与主对话完全一致（移除 `tools`/`disallowedTools` 阉割限制，让它啥都能做、可直接执行端到端验证等任意操作）。仓库整理（`PBI-153`）与发版 PR（`PBI-141`）仍分项跟踪。

### PBI-124：看板系统重新设计

- **状态**：待选
- **规模**：待估
- **位置**：插件：`plugins/ideo-scrum/board/`、`plugins/ideo-scrum/icon.png`、看板约定与 `scripts/board_check/`
- **用户故事**：作为 PO，我想重新设计整个看板系统的整体视觉模板与插件图标，并厘清跨宿主与公私工作台的远期架构边界，以便看板与插件在视觉与宿主形态演进上统一简洁
- **精化**：来源：2026-12-10 PO 提出（2026-12-12 PO 由「以后」调为「待选」；**2026-12-29 PO 明确本批暂不做**）。整体重做看板视觉与 HTML 模板，届时拟借助 Claude Design 设计；**2026-12-12 PO 补充**：更新看板系统时一并重新设计插件图标 `plugins/ideo-scrum/icon.png`（届时同步检视 DSH 图标导出与伴生插件图标视觉一致性）；**2026-12-23 PO 并入 `fb-030`**：设计时须一并权衡三条远期边界——(a) CC 端静态 HTML 看板去留（是否远期精简并专做 DSH 原生交互看板）；(b) 通用插件看板 vs SeaPawn 自用专属看板的拆分（共享底层解析还是彻底分开）；(c) 个人自用工作台（番茄、反馈、日记等）留 `SeaPawn` 私有工作区，不掺入对外通用插件。**2026-12-24 去重分流**：原挂在本条下的「本地常驻服务端实时扫描自动刷新（`fb-006`）」与「单/多 `scrum/` 轨道自动发现及活跃 Sprint 实时监测（`fb-048`、`fb-038` 扩容诉求）」已由 PO 拍板单列为 `PBI-149` 并于 Sprint 50 交付落地，本条聚焦整体视觉模板重做、图标重设计与 `fb-030` 远期宿主形态重构。

### PBI-100：DSH 深度原生插件重构

- **状态**：待选
- **规模**：L
- **位置**：分发：DSH（①② 入口与宿主适配）
- **用户故事**：作为用 DSH 的熟手，我想把 DSH 重构为深度原生插件（含自定义模式与 Web UI，同时共用核心方法论正文），以便摆脱组合式分发限制、发挥 DSH 原生能力
- **精化**：2026-12-12 PO 由「以后」调为「待选」（**2026-12-29 PO 明确本批暂不做，并将原 `PBI-133` 直接并入本条**）；原第一步「现行薄壳原型解耦与截断修复」已于 Sprint 32 / `PBI-112` 完成。本条聚焦深度原生 Cordis 插件重构：自定义 Web UI、专属 `IDEO-Scrum` 模式、原生配置与钩子。**底线**：核心方法论正文继续单源共用，不分裂两套规则；涉及大量 tradeoff 待后续细聊。**已并入四项输入**：① **`fb-014`**：评估移除或放宽 `package.json` 的 `engines.dsh` 版本门禁（当前 `<0.3.0` 硬上限在 DSH `0.3.0-rc.x` 被跳过）；② **`fb-015`**：评估 1.0.0 采用 npm 分发与预编译产物（规避 `pnpm>=10` `prepare`/`allowBuilds` 阻力）；③ **`fb-021`**：角色分权薄 UI 插件方向（借壳 `dsh-timeline` 四机制与右侧栏/停靠条，同时严守 Git Markdown 唯一真源、不另存状态）；④ **`fb-018`（2026-12-29 原 `PBI-133` 并入）**：修复 DSH `0.3.0-rc.4` 中 `cordis.patch.yml:17` 使用 `new URL('./plugins/ideo-scrum/agents/stakeholder.md', baseUrl)` 因 `baseUrl` 指向 profile 目录（`~/.dsh/profiles/web/`）而非包根导致 Stakeholder 预设报 `ENOENT` 加载失败，同步核查 `package.json` `exports`（补 `'./package.json'`）及 `scripts/check_dsh.mjs:368` 静态字面量断言并在隔离 DSH profile 实机验通。

### PBI-141：为 IDEO-Scrum 仓库建立 GitHub PR 与 CI 自动化维护流程

- **状态**：待选
- **规模**：待估
- **位置**：仓库工程基建（`.github/workflows/`、PR 模板／分支保护约定、`AGENTS.md` 与校验脚本）
- **用户故事**：作为维护 IDEO-Scrum 仓库的 PO，我想把本仓库改造成基于 GitHub PR 与自动化 CI 的维护方式，以便每次改动在合并进 `main` 前由 CI 自动跑全套确定性校验、提升质量防线并减轻本地手动门禁负担
- **精化**：**2026-12-22 PO 提出并确认入库**：目标是为本仓建立标准的 GitHub PR + CI 维护流程——在 `.github/workflows/` 落地快速确定性 CI（覆盖 `wiki_lint`、`board_check selftest`、`check_docs`、`driver selftest`、`check_dsh.mjs`、`npm pack --dry-run` 及清单校验等），并同步更新本仓 `AGENTS.md` 与合入维护约定。**2026-12-23 PO 并入 `fb-029`**（面向整个 IDEO-Scrum 插件/市场仓补齐 GitHub PR、CI、常驻自动化测试资产与合并冲突角色分工，要点见 `fb-029` 原文）。**2026-12-23 Sprint 46（[PR #1](https://github.com/seapawn1/IDEO-Scrum/pull/1) / `f5898ad`）已完成阶段 1**：落地 `.github/workflows/ci.yml`（5 组 7 入口快速确定性云端 CI，`ubuntu-latest` + `fetch-depth: 0`）、`scripts/check_pack.mjs`（含 27 项 `--selftest`）、受控红灯→修绿自证与首个完整 PR 合并闭环，并沉淀职责边界指南至 `docs/pr-ci-dod-agents-guide.md`。**2026-12-29 分诊收束剩余阶段 2**：随 `PBI-154` 撤出伴生 Wiki，原 `fb-029` 中的通用个人 PR/CI、防测试软腐烂与合并冲突分工分流至 `SeaPawn-Plugins` `PBI-039`；本条剩余工作收敛为——补齐 **Release PR（发版 PR）** 与 PR 模板、更新本仓 `AGENTS.md` 合入维护约定，并评估 `driver.py selftest` 与是否开启公开仓 `main` 分支保护，随本批（`PBI-154`/`PBI-153`）一并收尾关闭。

### PBI-151：伴生第二意见跨钩子收尾——主核多轨 `SubagentStart` 通用跳过 `*:advisor`

- **状态**：待选
- **规模**：S
- **位置**：主核多轨钩子边界（`plugins/ideo-scrum/hooks/commitments.sh`、`docs/monorepo-scrum-design.md` 与 `scripts/check_dsh.mjs`）
- **用户故事**：作为在多产品 Monorepo 环境使用 IDEO-Scrum 的熟手，我想让主核 `commitments.sh` 多轨 `SubagentStart` 以无插件名耦合的通用模式跳过外部 `advisor` 子代理，以便多轨会话去偏第二意见完全零串扰
- **精化**：**2026-12-27 Sprint 51 Review 由 `veteran-user` 实跑发现转入（`NB-01`、`NB-02`；Sprint 51 因严守主插件 `plugins/ideo-scrum/` `0 B` 红线未越界修改）**：① 将 `plugins/ideo-scrum/hooks/commitments.sh:3211` 多轨 `SubagentStart` 中的旧 `second-opinion:*` 放宽为不出现伴生插件字样的通用 `*:advisor | advisor`（同步 `docs/monorepo-scrum-design.md` 与 `scripts/check_dsh.mjs` `S47-34` 断言）；② **2026-12-29 定案消解**：随 `PBI-154` 整包撤出 `plugins/ideo-scrum-wiki/`，原第 ② 项（`wiki-trigger.sh` 的 `IDEO_SCRUM_RULES=off` 对照臂）随之消解，本条仅剩第 ① 项。

### PBI-152：强化 IDEO 灵活性——取消 `ideo-<suffix>/` 必放 `scrum/` 硬限制，明确模板按需裁剪与自由组合

- **状态**：待选
- **规模**：待估
- **位置**：插件核心、模板与看板（`plugins/ideo-scrum/skills/ideo-kernel/SKILL.md`、`plugins/ideo-scrum/template/ideo-backlog-template.md`、`plugins/ideo-scrum/board/scrum-board-server.py`）
- **用户故事**：作为使用 IDEO 五模式的 PO，我想保留「独立文件夹 + `IdeoBacklog.md`」的组织方式，同时取消它必须落在 `scrum/` 下的硬限制，并明确声明 IDEO 模板与五模式高度灵活、可按需裁剪组合，以便在任何位置和场景都能直接从实际需要的模式切入而不被五章固定套路绑死
- **精化**：**2026-12-28 PO 提出并补充确认入库；2026-12-29 分诊并入 `fb-056`**：① **目录位置灵活**：保留「文件夹（`ideo-<suffix>/`）+ `IdeoBacklog.md`（及可选同级原型）」的结构形态，取消必须放在 `<track>/scrum/` 下的硬性限定，按探索所处地位与上下文灵活放置——涵盖独立探索、跨产品探索、以及按 `fb-056` 直接嵌套在活跃冲刺目录内（`scrum/sprint-*/ideo-*/`）；② **模板与模式可自由组合裁剪**：显式声明并强调 IDEO 极强灵活性——不限使用场景与入口位置，日志**不必**从 `Empathize` 起步、也**不必**五章全齐（可直接从 `Define` 开始，也可直接删掉不需要的模式章如跳过/删去 `Ideate` 直奔 `Prototype`，怎么顺手怎么组合）；③ **开放点**：实施时需同步评估 `plugins/ideo-scrum/board/scrum-board-server.py`（扩展发现规则支持嵌套 `scrum/sprint-*/ideo-*/` 及裁剪后非固定五模式解析）、冲刺收官删夹与嵌套未应用原型的保留边界、`template/ideo-backlog-template.md` 头部 `For:` 相对路径与裁剪说明，以及主插件 `ideo-kernel` 表述。

### PBI-153：整理清理 IDEO-Scrum 仓库冗余文档、角色卡与 `AGENTS.md`，让项目回归轻量健康

- **状态**：待选
- **规模**：M
- **位置**：仓库整体结构、外围文档与仓内指令（`docs/`、`raws/`、`.claude/agents/`、`AGENTS.md`）
- **用户故事**：作为维护 IDEO-Scrum 仓库的 PO，我想删掉不再需要的仓内角色卡与冗余文档、归档历史参考原料，并把 `AGENTS.md` 洗回清爽简洁状态，以便整个项目更清爽、舒适、易于持续维护
- **精化**：**2026-12-28 PO 提出；2026-12-29 PO 深度精化定案（随 Sprint 52 实施）**：① **归档历史原料入 `docs/archive/`**：将顶层 `raws/`（15 篇）与暂留于 `scrum/ideo-wiki-simplification/ideo-scrum-wiki-zh/` 的 30 篇中文译稿（迁入前剥离 `README.md` 中的 5 处本机盘符路径）统一归档至 `docs/archive/raws/` 与 `docs/archive/ideo-scrum-wiki-zh/`，供日后手写维护正式 Wiki 参考；既有 `docs/{ExpertNotes,monorepo-scrum-design,pr-ci-dod-agents-guide}.md` 保留原位；② **全删 `.claude/agents/`**：删除 `first-time-user.md`、`public-reader.md`、`veteran-user.md` 全部 3 个本仓自用角色卡，同步清理活文档、`ProductBacklog.md`（收官刷新）与脚本中的死引用；③ **大幅精简清洗 `AGENTS.md`**：删掉多余/过重的历史 Review 流程定论（如强制先跑 Codex 再 Stakeholder、五层重型测试套路、大改约定五步链、已撤伴生 Wiki 段落等），仅保留清晰精简的纯核心仓边界与必要校验命令；④ 同步清理 `README*.md`、`docs/{quick-start*,maintaining*,glossary}.md` 伴生死链并瘦身，确保 `docs/` 零文件进入 npm 分发包。

### PBI-155：简化 Scrum/IDEO 模板 Gate 格式为复选框

- **状态**：待选
- **规模**：S
- **位置**：纯骨架模板与只读看板
- **用户故事**：作为使用 IDEO-Scrum 模板的 PO，我想把 Sprint/IDEO 日志中的 Gate 简化为复选框格式（默认同意人为 PO、可选末尾简洁签名），同时保持看板只读，以便签发门禁更直观简洁、不用反复手写冗长句式
- **精化**：**2026-12-29 PO 分诊立项（来源：`fb-053`；PO 确认重要但回头单独深想再做，不塞进本批）**：PO 已于 2026-12-28 拍板选 A——仅改 `.md` 模板为复选框，`scrum-board-server.py` 与静态 `ScrumBoard.html` 维持只读，暂不做看板直接点签回写。实施范围涵盖 `sprint-backlog-template.md`、`ideo-backlog-template.md`、看板解析与渲染（`scrum-board-server.py`、`scrum-board-template.html`）及 `scripts/board_check/` 校验规则；需明确两项细节：① `Gate (How → Increment)` 的 `git scope` 简洁留痕方式；② 退回/拒绝语义（现行 `GATE_REFUSE_LEAD_RE`）与 `## 3. How` 完成列 `✓` 的视觉区分。

### PBI-156：架构模块化重构——重组 `dsh/` 目录并按职责拆分巨型钩子 `commitments.sh` 与 `scripts/` 测试套件

- **状态**：待选
- **规模**：L
- **位置**：DSH 分发底座、主插件钩子与仓内校验测试基建（`dsh/`、`plugins/ideo-scrum/hooks/`、`scripts/`）
- **用户故事**：作为维护 IDEO-Scrum 仓库并与 AI 协作的 PO，我想把 `dsh/` 重组为清晰的 `src/` + `test/` + `cordis.patch.yml` 结构，并把超长的单体钩子 `commitments.sh` 与巨型脚本/测试套件（如 `check_dsh.mjs`）模块化拆分，以便 AI 修改或排障时只读对应小模块、不再被数千行巨型文件占满上下文
- **精化**：**2026-12-29 PO 在 Sprint 52 精化期间提出并拍板紧接排入 Sprint 53**（先由 Sprint 52 撤净伴生 Wiki 死代码，再对纯粹核心做结构重构，避免返工；参照 `SeaPawn-Plugins` Sprint 15 重构范式）：① **重组 `dsh/` 目录**：将散落脚本收归 `dsh/src/`，DSH 相关测试收归 `dsh/test/`，评估并将 `cordis.patch.yml` 迁入 `dsh/cordis.patch.yml`（同步 `package.json` `exports`/`files`/`dsh.bundle.patch`）；② **模块化拆分 `plugins/ideo-scrum/hooks/commitments.sh`**（3,200+ 行单体 POSIX `sh`）：按职责拆分为清晰可独立读改的子模块/库文件（同时严守 POSIX `sh`、LF 行尾、零 `find` 与 CC `plugin-validator` 校验）；③ **模块化拆分 `scripts/` 巨型脚本与测试**（如 233 KB `check_dsh.mjs` 等）：按校验域拆成独立测试/校验模块与统一入口，同步 `.github/workflows/ci.yml` 保持确定性 CI 全绿。
