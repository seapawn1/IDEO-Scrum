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
    REV["⑧ Sprint / IDEO Review（删除活跃夹 · 默认不打 tag · 保鲜产品日志）"]
    RET["⑨ Retrospective（跨冲刺教训与负结果分条写入记忆）"]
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
| 独立伴生规约层（Wiki） | `plugins/ideo-scrum-wiki/`（`skills/wiki/`、`hooks/`） | 单向引用主插件组件名，承载按 LLM-Wiki 与 Knowledge Wiki 规范编译的纯英文双入口知识图谱：轻量单分片入口 `SKILL.md`（≤ 6 KB / < 7,200 cp，核心规则 + 5-Gate 图 + 路由至 `_index.md`）→ 唯一完整目录 `_index.md`（≤ 6 KB）→ 4 域 25 原子节点（`roles/`、`artifacts/` 含 `board-extraction.md`、`workflows/`、`architecture/`，全员 ≤ 6 KB，行级 `[source \| as-of]` 溯源与 `[[slug]]` 互链）；CC 经 `PostToolUse(Skill)` + `SessionStart(compact)` 精准唤起、禁用即零残留卸载，DSH 经非 volatile `Config.rules`（`"wiki"` / `"memory"` / `"off"`）挂载期真启停 | CC & DSH 共用 |
| 角色命令与只读 Stakeholder | `plugins/ideo-scrum/commands/`、`plugins/ideo-scrum/agents/stakeholder.md`、`dsh/`、`cordis.patch.yml` | `master`、`developer`、`supporter` 三个薄核命令（去个人私货化，含 `supporter` PO 秘书定位与 `master` 授权/兼任精准边界）+ 单源硬件级只读 `stakeholder` Agent（CC 锁只读工具，DSH 挂只读 `preset-stakeholder` 与 `maxDepth: 1` `stakeholder` 工具）；DSH 由 `dsh/chunks.js` 承担 ≤500 字符短描述与按 7,200 码点预算切分（保渲染正文 <8,192 cp；三核心内核分片，瘦身 `wiki` 单分片）、`dsh/index.js` 承担挂载期 `Config` 规约开关与压缩重装提示（含 `dsh/locale/{en,zh}.json`） | 正文共用；入口与预算各自适配 |
| 纯骨架模板与只读看板 | `plugins/ideo-scrum/template/`、`plugins/ideo-scrum/board/` | 零 HTML 备注的产品（分块卡片 `## 3`）／冲刺（5 道 `Gate` + `## 3. How` 极简 2 列 `\| Slice \| Actionable Plan \|` 表头与行首 `✓ ` 切片标记）／IDEO（5 道 `Gate`）三份纯格式骨架模板，与 `board/scrum-board-template.html` 单页无状态离线看板（架构与提取规则在 `plugins/ideo-scrum-wiki/skills/wiki/artifacts/{stateless-board,board-extraction}.md`） | CC & DSH 共用 |
| 承诺与风险注入 | `plugins/ideo-scrum/hooks/`（`hooks.json`、`commitments.sh`）、`dsh/commitments.js` | 注入 `Product`、`Product Goal`、`§1.3` DoD 护栏（仅认 `Guardrail`／`护栏`）与单开冲刺 `Sprint Goal` 及 `§1.2` 本期风险（`Risk`／`风险`首列，仅扫本轨 `<track>/scrum/sprint-*/` 活动路径；CC 5 事件钩子支持真 Monorepo 多产品开场中立名片、单会话选轨与仓外跨 Worktree 锁轨及 `SubagentStart` / `start_session` 护栏，单根仓保零感知快车道）；可用 `IDEO_SCRUM_COMMITMENTS=off` 关闭 | CC & DSH 各自适配 |
| 清单、原料库、文档与校验 | `.claude-plugin/marketplace.json`、双插件 `plugin.json`、`package.json`、`.github/workflows/`、`raws/`、`ATTRIBUTION.md`、`CHANGELOG.md`、`README*.md`、`docs/`、`scripts/`、`.claude/agents/` | CC 双插件市场／清单、DSH 包配置（物理排除 `raws/`）与云端 Ubuntu 确定性 CI；活跃方法论原料库与编译宪法 `raws/`（按主题就地修订、Git 留史）（`01–12`、`_schema.md`、`_log.md`）；授权署名、更新记录、中英 README、`docs/`（含 `ExpertNotes.md`、`monorepo-scrum-design.md`）；校验脚本（`wiki_lint.py`、`check_dsh.mjs`、`check_docs.py`、`check_pack.mjs`、`board_check/check.py`、`stranger_test/`）；`.claude/agents/` 三张只读角色卡仅本仓自用 | 仓库级 |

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

### PBI-124：看板系统重新设计

- **状态**：待选
- **规模**：待估
- **位置**：插件：`plugins/ideo-scrum/board/`、`plugins/ideo-scrum/icon.png`、看板约定与 `scripts/board_check/`
- **用户故事**：作为 PO，我想重新设计整个看板系统（包含维护方式与整体 HTML 模板）及插件图标，以便看板与插件在视觉与日常维护体验上统一、简洁顺手
- **精化**：来源：2026-12-10 PO 提出（2026-12-12 PO 由「以后」调为「待选」）。整体重做看板维护机制与 HTML 模板，届时拟借助 Claude Design 设计；**2026-12-12 PO 补充**：更新看板系统时一并重新设计插件图标 `plugins/ideo-scrum/icon.png`（届时同步检视 DSH 图标导出与伴生插件图标视觉一致性）；**2026-12-22 PO 分诊并入 `fb-006`**：同步评估看板服务端实时扫描自动更新（与简化后的 `scrum/` 结构对接，以及看板整体定位再思考）。**2026-12-23 PO 并入 `fb-030`**：设计时须一并权衡三条边界——(a) CC 端静态 HTML 看板去留（是否直接删掉、专做 DSH 原生交互看板）；(b) 通用插件看板 vs SeaPawn 自用专属看板的拆分（共享底层解析还是彻底分开）；(c) 个人自用工作台（看板、番茄、反馈、日记等）留 `SeaPawn` 私有工作区，不掺入对外通用插件。**2026-12-24 摘录 `fb-038` 扩容要求**：看板重做时须支持扩容并做好单项目多 `scrum/` 轨道适配（看板维护职责剥离另由 `PBI-143` 落地）。

### PBI-100：DSH 深度原生插件重构

- **状态**：待选
- **规模**：L
- **位置**：分发：DSH（①② 入口与宿主适配）
- **用户故事**：作为用 DSH 的熟手，我想把 DSH 重构为深度原生插件（含自定义模式与 Web UI，同时共用核心方法论正文），以便摆脱组合式分发限制、发挥 DSH 原生能力
- **精化**：2026-12-12 PO 由「以后」调为「待选」；原第一步「现行薄壳原型解耦与截断修复」已于 Sprint 32 / `PBI-112` 完成。本条聚焦深度原生 Cordis 插件重构：自定义 Web UI、专属 `IDEO-Scrum` 模式、原生配置与钩子。**底线**：核心方法论正文继续单源共用，不分裂两套规则；涉及大量 tradeoff 待后续细聊。**2026-12-22 PO 分诊并入三项输入**：① **`fb-014`**：评估移除或放宽 `package.json` 的 `engines.dsh` 版本门禁（当前 `<0.3.0` 硬上限在 DSH `0.3.0-rc.x` 被跳过）；② **`fb-015`**：评估 1.0.0 采用 npm 分发与预编译产物（规避 `pnpm>=10` `prepare`/`allowBuilds` 阻力）；③ **`fb-021`**：角色分权薄 UI 插件方向（借壳 `dsh-timeline` 四机制与右侧栏/停靠条，同时严守 Git Markdown 唯一真源、不另存状态）。

### PBI-133：修复 DSH 0.3.0-rc.4 Stakeholder 预设因 `baseUrl` 指向 profile 目录报 `ENOENT`

- **状态**：待选
- **规模**：S
- **位置**：分发：DSH（①② 入口与宿主适配）
- **用户故事**：作为用 DSH 的熟手，我想在 DSH `0.3.0-rc.4` 中启用 `@seapawn/ideo-scrum` 时 Stakeholder 预设能正常加载而不报 `ENOENT`，以便在 DSH 内顺利召唤只读 Stakeholder 评审
- **精化**：**2026-12-22 PO 核实后立项（来源：`fb-018`，已核实属实）**：`cordis.patch.yml:17` 使用 `new URL('./plugins/ideo-scrum/agents/stakeholder.md', baseUrl)`，在 `@deepseek-ai/dsh-agent-preset` 子插件上下文中 `baseUrl` 指向用户 profile 目录（`~/.dsh/profiles/web/`）而非 `@seapawn/ideo-scrum` 包根，导致加载即报 `ENOENT` 标红失败。同步核查 `package.json` `exports`（缺 `./package.json` 等导出）及 `scripts/check_dsh.mjs:368` 静态字面量断言，并在隔离 DSH `0.3.0-rc.4` profile 实机验通。

### PBI-141：为 IDEO-Scrum 仓库建立 GitHub PR 与 CI 自动化维护流程

- **状态**：待选
- **规模**：待估
- **位置**：仓库工程基建（`.github/workflows/`、PR 模板／分支保护约定、`AGENTS.md` 与校验脚本）
- **用户故事**：作为维护 IDEO-Scrum 仓库的 PO，我想把本仓库改造成基于 GitHub PR 与自动化 CI 的维护方式，以便每次改动在合并进 `main` 前由 CI 自动跑全套确定性校验、提升质量防线并减轻本地手动门禁负担
- **精化**：**2026-12-22 PO 提出并确认入库**：目标是为本仓建立标准的 GitHub PR + CI 维护流程——在 `.github/workflows/` 落地快速确定性 CI（覆盖 `wiki_lint`、`board_check selftest`、`check_docs`、`driver selftest`、`check_dsh.mjs`、`npm pack --dry-run` 及清单校验等），并同步更新本仓 `AGENTS.md` 与合入维护约定。**2026-12-23 PO 并入 `fb-029`**（面向整个 IDEO-Scrum 插件/市场仓补齐 GitHub PR、CI、常驻自动化测试资产与合并冲突角色分工，要点见 `fb-029` 原文）。**2026-12-23 Sprint 46（[PR #1](https://github.com/seapawn1/IDEO-Scrum/pull/1) / `f5898ad`）已完成阶段 1**：落地 `.github/workflows/ci.yml`（5 组 7 入口快速确定性云端 CI，`ubuntu-latest` + `fetch-depth: 0`）、`scripts/check_pack.mjs`（含 27 项 `--selftest`）、受控红灯→修绿自证与首个完整 PR 合并闭环，并沉淀职责边界指南至 `docs/pr-ci-dod-agents-guide.md`。**剩余阶段 2（留待后续冲刺）**：在 `ideo-scrum-wiki` 落地 `fb-029`（含 PR 模式下「开 PR 即通过 `Gate (Increment → Test)`」去重、三类合并冲突分工与收官流程对齐）、更新本仓 `AGENTS.md`、评估 `driver.py selftest` 与是否开启公开仓 `main` 分支保护。

### PBI-143：摘清看板维护职责——剥离 Master 施工期刷看板动作并收归 Supporter／按需辅助

- **状态**：待选
- **规模**：待估
- **位置**：规约与文档：`raws/`、`plugins/ideo-scrum-wiki/skills/wiki/`、`README*.md`、`docs/` 与 `AGENTS.md`
- **用户故事**：作为协同推进冲刺的 PO 与 Scrum Master，我想把 `scrum/ScrumBoard.html` 的日常派生刷新职责从 Master 主流程中剥离、明确划归常驻零决策 `Supporter`（或查看时按需交轻量辅助刷新），以便 Master 专注承诺、门禁与验收编排而不边做事边维护看板
- **精化**：**2026-12-24 依 PO 全权授权分诊立项（来源：`fb-038`）**：PO 明确指出「Master 边做事边维护看板不可取，应该把职责摘清楚」。同步清理 `stateless-board.md`、`scrum-workspace.md`、`RAW-11` 中与本仓 `a495fd4` 已纳入 Git 追踪相矛盾的硬编码 `gitignored` 表述，废止非看板冲刺在 `## 5. Test` 要求 Master 核查 worktree 看板及中途改日志强绑 Master 刷看板的写法（收官后仅在在场 `Supporter` 或按需查看时刷新；多轨扩容需求已并入 `PBI-124`）。

### PBI-144：强化 IDEO `Ideate` 原生发散链路与隔离子代理内嵌头脑风暴方法链

- **状态**：待选
- **规模**：待估
- **位置**：方法与规约：`plugins/ideo-scrum/skills/ideo-kernel/`、`raws/` 与 `plugins/ideo-scrum-wiki/skills/wiki/workflows/`
- **用户故事**：作为用 IDEO + Scrum 做方案发散的 PO 与 AI 角色，我想让 `Ideate` 显式走通外层头脑风暴与隔离方案子代理内嵌的 `Brainstorming → Brainstorm selection → Independent Solution Sketches` 原生方法链，以便不再跳过头脑风暴直奔同质化折中方案
- **精化**：**2026-12-24 依 PO 全权授权分诊立项（来源：`fb-039`，固化 `ideo-monorepo-scrum` 获 PO 认同路线）**：① 外层发散先按需用 `brainstorming.md`（配故事化先例扫描）炸开视野并碰撞 PO 品味底线；② 派发隔离只读方案子代理时禁喂 Master 预过滤脑暴池或先例摘要，仅传纯问题框（`POV` + `HMW` + `Design Guidelines` + 已确认品味底线 + 客观宿主边界），由各子代理在干净上下文自主执行 `brainstorming.md`（12–15 条零评判点子）→ `brainstorm-selection.md` → `independent-solution-sketches.md`（完整可冷读方案卡并附内部风暴清单与选种理由）；③ 同模型并行借 `brainstorm-selection.md` 原典选种维度（`Rational choice` / `Most likely to delight` / `Long shot`）错开极点防撞脸（可配 1 路无限制高推理对照）；④ 严守禁抄现行源码与 `AGENTS.md`/`CLAUDE.md` 仅作外壳背景的隔离底线，且 L0 d.school `Cleaned Transcription` 保持 `0 B` 改动与零反向耦合。

### PBI-145：`IdeoBacklog` 模板 `## 3. Ideate` 增设独立不编号方案小节，撤回强制外置 `sketches/` 并允许收口保留未应用 `ideo-*/` 原型

- **状态**：待选
- **规模**：待估
- **位置**：模板、规约与校验：`plugins/ideo-scrum/template/ideo-backlog-template.md`、`plugins/ideo-scrum/skills/ideo-kernel/SKILL.md`、`raws/`、`plugins/ideo-scrum-wiki/skills/wiki/`、`README*.md`、`docs/`、`AGENTS.md` 与 `scripts/`
- **用户故事**：作为开展独立 IDEO 探索的 PO 与团队，我想在 `IdeoBacklog.md` 的 `## 3. Ideate` 末尾拥有对标 Sprint `How` 的独立不编号方案小节，按常规把重要脑暴与方案摘要直接记入主日志（不再强制拆出 `sketches/` 外置文件），并将 `ideo-*/` 下的原型定位为与日志同等重要、收口时未应用的原型可保留不删，以便探索记录自然内聚且有价值的未落地原型资产不被一刀切清空
- **精化**：**2026-12-24 依 PO 全权授权合并分诊立项（来源：`fb-040`、`fb-042`）**：① `ideo-backlog-template.md` 在 `## 3. Ideate` 下、`Gate (Ideate → <Next mode or Close>)` 前预置单个不编号三级子标题 `### Proposal`（中文日志对应 `### 方案` 或 `### 原型方案`，纯骨架零 HTML 注释）；② 撤回 `PBI-138`「日志只留摘要、方案与头脑风暴全外置独立文件 `sketches/`」口径——主日志照常内联记录关键脑暴/发散要点、定版方案与 `## 5. Test` 证据（可链向同夹原型，不要求建 `sketches/` 或外置文档索引）；③ 突出 `Prototype`（对标 Sprint `Increment`，落于 `<track>/scrum/ideo-<suffix>/` 如 `prototype/`，严禁混入正式产品增量），收口时删除已收口 `IdeoBacklog.md`（及已应用/废弃临时物），但未应用的原型可保留在 `ideo-<suffix>/` 下不删，且确保钩子与 `board_check` 对仅留未应用原型的 `ideo-<suffix>/` 零误报、零残留胶囊。

### PBI-146：Stakeholder 拆分为只读审阅者与隔离沙盒实际体验者两档

- **状态**：待选
- **规模**：待估
- **位置**：角色规约与代理卡：`raws/`、`plugins/ideo-scrum-wiki/skills/wiki/`、`.claude/agents/`、`README*.md`、`docs/`（主插件 `agents/stakeholder.md` 保持硬件只读零破坏）
- **用户故事**：作为验收交互增量的 PO 与 Scrum Master，我想把 Stakeholder 区分为「只读审阅者」与「实际体验者（Hands-on Experiencer）」两档——文档/规约类走硬件只读审阅，交互体感类让熟手/陌生人角色卡在一次性隔离沙盒里亲手实跑日常操作，以便抓出只读看代码发现不了的真实卡手差距
- **精化**：**2026-12-24 依 PO 全权授权分诊立项（来源：`fb-043`）**：① 第一档「只读审阅者」沿用主插件硬件只读 `ideo-scrum:stakeholder`（及 `.claude/agents/public-reader.md`，仅 `Read, Grep, Glob, Skill`），服务纯文档、规约、架构合规与 `second-opinion`；② 第二档「实际体验者」覆盖一切涉及交互与运行态体感的改动（钩子提示/拦阻、斜杠命令与技能触发、安装迁移、`/compact` 续接、多轨选轨、看板/UI、`start_session`、CLI 等）——本仓 `.claude/agents/{veteran-user,first-time-user}.md` 开放 `Bash`（仍禁 `Write, Edit, NotebookEdit, Agent` 直改源码）并硬约束仅在 `%TEMP%`/`/tmp` 一次性隔离目录或临时 profile 实跑、保持真实工作树 `0 B` 零改动、禁 `git push` 与外部服务写操作，下游或 DSH 亦可派隔离沙盒体验子会话承载单张 `§2.1` 角色卡亲手试跑；③ `## 5. Test` 冻结门槛明确：凡触及交互体感改动，须至少一路由实际体验者亲手实跑出证，纯只读审阅不可替代。


