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
    REV["⑧ Sprint Review（删除活冲刺夹 · 保留 sprint-* tag · 保鲜产品日志）"]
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
| 独立伴生规约层（Wiki） | `plugins/ideo-scrum-wiki/`（`skills/wiki/`、`hooks/`） | 单向引用主插件组件名，承载按 LLM-Wiki 与 Knowledge Wiki 规范编译的纯英文双入口知识图谱：轻量单分片入口 `SKILL.md`（≤ 6 KB / < 7,200 cp，核心规则 + 5-Gate 图 + 路由至 `_index.md`）→ 唯一完整目录 `_index.md`（≤ 6 KB）→ 4 域 22 原子节点（`roles/`、`artifacts/` 含 `board-extraction.md`、`workflows/`、`architecture/`，全员 ≤ 6 KB，行级 `[source \| as-of]` 溯源与 `[[slug]]` 互链）；CC 经 `PostToolUse(Skill)` + `SessionStart(compact)` 精准唤起、禁用即零残留卸载，DSH 经非 volatile `Config.rules`（`"wiki"` / `"memory"` / `"off"`）挂载期真启停 | CC & DSH 共用 |
| 角色命令与只读 Stakeholder | `plugins/ideo-scrum/commands/`、`plugins/ideo-scrum/agents/stakeholder.md`、`dsh/`、`cordis.patch.yml` | `master`、`developer`、`supporter` 三个薄核命令（去个人私货化，含 `supporter` PO 秘书定位与 `master` 授权/兼任精准边界）+ 单源硬件级只读 `stakeholder` Agent（CC 锁只读工具，DSH 挂只读 `preset-stakeholder` 与 `maxDepth: 1` `stakeholder` 工具）；DSH 由 `dsh/chunks.js` 承担 ≤500 字符短描述与按 7,200 码点预算切分（保渲染正文 <8,192 cp；三核心内核分片，瘦身 `wiki` 单分片）、`dsh/index.js` 承担挂载期 `Config` 规约开关与压缩重装提示（含 `dsh/locale/{en,zh}.json`） | 正文共用；入口与预算各自适配 |
| 纯骨架模板与只读看板 | `plugins/ideo-scrum/template/`、`plugins/ideo-scrum/board/` | 零 HTML 备注的产品（分块卡片 `## 3`）／冲刺（5 道 `Gate` + `## 3. How` 极简 2 列 `\| Slice \| Actionable Plan \|` 表头与行首 `✓ ` 切片标记）／IDEO（5 道 `Gate`）三份纯格式骨架模板，与 `board/scrum-board-template.html` 单页无状态离线看板（架构与提取规则在 `plugins/ideo-scrum-wiki/skills/wiki/artifacts/{stateless-board,board-extraction}.md`） | CC & DSH 共用 |
| 承诺与风险注入 | `plugins/ideo-scrum/hooks/`（`hooks.json`、`commitments.sh`）、`dsh/commitments.js` | 注入 `Product`、`Product Goal`、`§1.3` DoD 护栏（仅认 `Guardrail`／`护栏`）与单开冲刺 `Sprint Goal` 及 `§1.2` 本期风险（`Risk`／`风险`首列，仅扫 `scrum/sprint-*/` 活动路径）；可用 `IDEO_SCRUM_COMMITMENTS=off` 关闭 | CC & DSH 各自适配 |
| 清单、原料库、文档与校验 | `.claude-plugin/marketplace.json`、双插件 `plugin.json`、`package.json`、`raws/`、`ATTRIBUTION.md`、`CHANGELOG.md`、`README*.md`、`docs/`、`scripts/`、`.claude/agents/` | CC 双插件市场／清单与 DSH 包配置（物理排除 `raws/`）；活跃方法论原料库与编译宪法 `raws/`（按主题就地修订、Git 留史）（`01–11`、`_schema.md`、`_log.md`）；授权署名、更新记录、中英 README、`docs/`（含 `ExpertNotes.md`）；校验脚本（`wiki_lint.py`、`check_dsh.mjs`、`check_docs.py`、`board_check/check.py`、`stranger_test/`）；`.claude/agents/` 三张只读角色卡仅本仓自用 | 仓库级 |

## 3. Product Backlog Items

> 编号仅作唯一枚举，不代表优先级（取新号须同时核对 `## 3` 与 Git 历史——`git log -p -- scrum/ProductBacklog.md` 或带 PBI 编号的 `sprint-*` tag 附注——取历史最大号 `+ 1`）；精化只记决定、来源与开放点，做法留到冲刺日志（PO 2026-11-13）。卡片分块写法见伴生 Wiki 的 `numbers-not-ranks`；历史冲刺回溯靠 `git` 提交历史与永久保留的 `sprint-*` annotated tag，持久架构／规格入 `docs/`，跨冲刺教训与被否决／做废 PBI 负结果入项目记忆。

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
- **精化**：来源：2026-12-10 PO 提出（2026-12-12 PO 由「以后」调为「待选」）。整体重做看板维护机制与 HTML 模板，届时拟借助 Claude Design 设计；**2026-12-12 PO 补充**：更新看板系统时一并重新设计插件图标 `plugins/ideo-scrum/icon.png`（届时同步检视 DSH 图标导出与伴生插件图标视觉一致性）；**2026-12-22 PO 分诊并入 `fb-006`**：同步评估看板服务端实时扫描自动更新（与简化后的 `scrum/` 结构对接，以及看板整体定位再思考；另留 `fb-030` 开放讨论 CC 静态看板 vs DSH 看板及通用/自用边界）。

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

### PBI-134：`SessionStart(compact)` 钩子按当前角色条件核对并重载缺失核心技能与 Wiki

- **状态**：待选
- **规模**：S
- **位置**：钩子：`plugins/ideo-scrum/hooks/` 与 `plugins/ideo-scrum-wiki/hooks/`
- **用户故事**：作为用 Claude Code 的熟手，我想在长会话触发自动压缩后由主插件与伴生 Wiki 各自的钩子按当前角色提醒核对上下文并仅重载被截断或挤掉的技能，以便既不因 CC 25,000 token 上限静默丢规约，也不在宿主已完整重注入时浪费轮次重复加载
- **精化**：**2026-12-22 PO 分诊立项并补充定调（来源：`fb-012`）**：CC 自动压缩重注入受单篇 5,000 tok / 总量 25,000 tok 静默截断，且 `Read` 读过的子文档（22 篇 Wiki、事件原典等）必丢；但当单会话未超 25K 上限时，CC 原生重注入已完整保留技能正文，旧版无条件命令式「reload via Skill」会导致白重复调用一次工具。改为**双插件各自挂精准 `SessionStart(compact)` 条件核对钩子**（保持主插件零反向耦合）：① 主插件 `commitments.sh` 扫 `transcript_path` 识别最近激活角色（非角色会话零输出），只提醒核对对应核心技能是否完整保留、**已完整在上下文中的直接跳过、仅重调缺失／被截断项**；② 伴生插件 `wiki-trigger.sh` 同步改为按 `transcript_path` 识别角色或 `scrum/` 改动后才出条件核对提醒（已完整保留则跳过，消除普通闲聊盲触发与重复提醒），并保持物理真开关。改动 `hooks/` 属结构变化，收官须跑 `claude plugin validate --strict` 与 `plugin-validator`。

### PBI-135：`hooks` 仿 `CLAUDE.md` 支持 `PostToolUse` 按触摸懒加载子目录 `scrum/` 承诺

- **状态**：待选
- **规模**：待估
- **位置**：钩子：`plugins/ideo-scrum/hooks/`（`hooks.json`、`commitments.sh`）与 `dsh/commitments.js`
- **用户故事**：作为在单仓多轨（如根 `scrum/` + `paper/scrum/` 或 `packages/<plugin>/scrum/`）下使用 Worktree 的熟手，我想在读写任意子目录文件时由钩子像 `CLAUDE.md` 一样自动按触摸懒加载该子树最近的 `scrum/` 承诺表，以便从仓根开 Worktree 也能准确拿到子目录的产品/冲刺承诺而不串轨或漏读
- **精化**：**2026-12-22 PO 分诊立项并进入精化（来源：`fb-031`）**：核心动机为单仓多 `scrum/` 轨道 + Worktree 始终落在仓根 `.claude/worktrees/<name>/`，现行仅靠 `$PWD` 向上查找无法命中子目录 `scrum/`。待精化锁定：触发范围（`PostToolUse(Read|Edit|Write)`）、JSON `additionalContext` 输出与多根签名缓存/压缩清缓存、作用域路径头、同仓防跨仓污染围栏、以及 DSH 端是否同批落地。

### PBI-138：明确独立 `IdeoBacklog.md` 精简摘要与外置发散／过程材料规约

- **状态**：待选
- **规模**：待估
- **位置**：伴生 Wiki：`plugins/ideo-scrum-wiki/skills/wiki/workflows/ideo-discovery-and-prototypes.md`、`artifacts/scrum-workspace.md`、`raws/05-ideo-toolbox-and-disposable-prototypes.md` 与 `ideo-backlog-template.md`
- **用户故事**：作为阅读和拍板 IDEO 探索的 PO，我想在插件规约里明确要求 `IdeoBacklog.md` 只保留精简摘要、共识、选定原型方向与阶段门禁，而把参考扫描卡、头脑风暴原始池、候选方案全文和原型脚本统一放到同夹外部文件／子目录并在收官时整夹删净，以便主日志始终一眼可读、不被发散原料淹没
- **精化**：**2026-12-22 PO 提出并确认入库**：起因来自多轮 IDEO 探索实战发现——现行规约虽写明独立 `scrum/ideo-<suffix>/` 在收官时整夹删净，但未明确约束「发散原始材料、参考卡、候选方案全文应外置到同夹子目录（如 `sketches/`、`prototype/`），主日志 `IdeoBacklog.md` 仅留摘要与做原型的收敛方向、不堆长文与全部候选方案」。届时核查 L0 `ideo-backlog-template.md` 骨架与伴生 Wiki / `raws/05` 表述，保持零反向耦合与 `6,144 B` 上限。

### PBI-139：对伴生 Wiki 全部 22 篇子文件与 `_index.md` 做全面保真精简并留出余量

- **状态**：待选
- **规模**：待估
- **位置**：伴生 Wiki：`plugins/ideo-scrum-wiki/skills/wiki/`（全部 22 篇主题子文件与 `_index.md`）及 `raws/_schema.md`、`scripts/wiki_lint.py`
- **用户故事**：作为持续维护伴生 Wiki 的 PO 与 AI 角色，我想在不丢失任何重要规则的前提下，对伴生 Wiki 全部子文件做一次系统性保真精简并拉开与 `6,144 B` 硬上限的安全余量，以便各节点更易读且后续常规演进不再动辄撞上限或被迫压成电报体
- **精化**：**2026-12-22 Sprint 42 Review 登记并经 PO 扩定范围**：实测 24 份 Wiki 文件中已有 **18 份 `>= 5,800 B`**、**15 份余量不足 `95 B`**（最紧 `dual-host-architecture.md` 仅余 `1 B`、`independent-test.md` 余 `5 B`、`lightweight-how-and-build.md` 余 `11 B`、`product-log.md` 余 `18 B`、`_index.md` 余 `22 B`），其中单篇正文行内冗余 `[source: ... S28..S37]` 吃掉 `600–1,250 B`、过期 `(was ... until ...)` 旧史吃掉 `150–354 B`。精简底线：**零丢失重要规则、禁止牺牲可读性压成电报体**；优先从三个安全处减重：① 简化正文行内重复的长串 `S28..S37` 出处清单（与 `frontmatter.sources` 与 `wiki_lint.py` 溯源规则协同评估）；② 清理已退场且无须常驻正文的过期历史注记；③ 合并跨节点重复铺陈的细则改为短 `[[wikilink]]`，必要时对双主题肥节点做清晰拆分，全员保持 `<= 6,144 B` 纯 LF 并留出数百字节以上余量。

### PBI-140：统一 Sprint 与 IDEO 的 Review / Retro 收官流程，并取消收官自动打 `sprint-*` tag

- **状态**：待选
- **规模**：待估
- **位置**：伴生 Wiki（`workflows/sprint-close-and-retro.md`、`workflows/ideo-discovery-and-prototypes.md`、`artifacts/product-log.md`、`artifacts/scrum-workspace.md`、`workflows/sprint-setup-and-splitting.md`）、`raws/`、`AGENTS.md`、公开文档与 `scripts/wiki_lint.py`
- **用户故事**：作为使用 IDEO-Scrum 的 PO，我想让 Sprint 与独立 IDEO 探索采用一致的 Review 与 Retro 收官流程（走完 Review 与 Retro、删活跃夹、合入主干、记忆留痕），并取消收官时自动打 `sprint-*` tag 的强制要求（tag 改为仅在 PO 显式指定如发版或里程碑时才打），以便日常收官更轻快统一、不产生大量机械 tag
- **精化**：**2026-12-22 PO 提出并确认入库**：① **核心目标**：(a) 拉齐 Sprint 与独立 IDEO 的收官动作——二者均走 Review（验收、删活跃夹、刷新 `ProductBacklog.md`、持久规格入 `docs/`）与 Retro（跨期教训与负结果单条写入项目记忆），并完成分支合入 `main`；(b) 删除全仓规约里「收官必须自动打 `sprint-*` tag」的表述，改为收官直接合入 `main` 即可，仅在 PO 明确指定时才打 tag。② **待精化核查的受影响机制**：取消未来冲刺自动打 tag 后，需同步明确 (a) `scripts/wiki_lint.py` 的 `discover_sprint_sources()` 对既有历史 `sprint-*` tag 与未来 `S43+` 溯源的兼容口径（不动既有历史 tag）；(b) 新 PBI 号（`max + 1`）、新冲刺号与已删冲刺终版日志回溯改靠 `git log` / 提交历史；(c) 同步核对 `AGENTS.md`、伴生 Wiki、`raws/11`、`README*.md` 与 `docs/quick-start*.md` 全部说法。

### PBI-141：为 IDEO-Scrum 仓库建立 GitHub PR 与 CI 自动化维护流程

- **状态**：待选
- **规模**：待估
- **位置**：仓库工程基建（`.github/workflows/`、PR 模板／分支保护约定、`AGENTS.md` 与校验脚本）
- **用户故事**：作为维护 IDEO-Scrum 仓库的 PO，我想把本仓库改造成基于 GitHub PR 与自动化 CI 的维护方式，以便每次改动在合并进 `main` 前由 CI 自动跑全套确定性校验、提升质量防线并减轻本地手动门禁负担
- **精化**：**2026-12-22 PO 提出并确认入库**：目标是为本仓建立标准的 GitHub PR + CI 维护流程——在 `.github/workflows/` 落地快速确定性 CI（覆盖 `wiki_lint`、`board_check selftest`、`check_docs`、`driver selftest`、`check_dsh.mjs`、`npm pack --dry-run` 及清单校验等），并同步更新本仓 `AGENTS.md` 与合入维护约定。待开冲刺精化锁定：CI 运行矩阵（系统/运行时版本与是否含浏览器渲染）、PR 模板与合并策略，以及是否顺带纳入开放反馈 `fb-029`（面向 `ideo-scrum-wiki` 的通用 PR+CI、常驻测试资产与合并冲突角色分工规约）。

### PBI-142：伴生 Wiki 新增独立去偏第二意见节点（复用 `stakeholder` 与 L1/L2/L3 决策边界）

- **状态**：待选
- **规模**：待估
- **位置**：伴生 Wiki（新增独立节点如 `roles/second-opinion.md`，`roles/delegation-and-authority.md`、`roles/context-protection.md`、`roles/stakeholder-review.md` 与 `_index.md` 短引用）与 `raws/`（`01`/`02`）
- **用户故事**：作为在全权授权下把冲刺交给 Master 推进、同时希望团队关键权衡更稳健的 PO，我想在伴生 Wiki 单设一篇自足的「独立去偏第二意见」指南，规范 Master 与 Developer 复用内置只读 `stakeholder` 获取高水平独立反证的做法，并划清即使全权也必须硬停升报 PO 的三层边界，以便重要决策更稳健且绝不越权拍板
- **精化**：**2026-12-22 PO 提出并定调入库（拟并入 Sprint 45 与 `PBI-138`、`PBI-140` 同批落地）**：① **插件独立自足**：单设伴生 Wiki 节点写清去偏打包流程（剥离前置讨论、己方草稿与倾向，只传待决问题、硬约束与一手原始材料），**严禁点名绑定任何外部插件／技能名**，保持插件市场独立性；② **载体复用与护栏**：复用到双端硬件只读 `ideo-scrum:stakeholder`，但须写死两条防卡壳约束——(a) 召唤时必须显式指派具体 SGEP 身份（体验／产品题传 `§2.1` 角色卡，技术／可行性题传 `Subject matter expert (SME)`，规范／流程题传 `Governance`），避免触发 `stakeholder.md` 无身份停手反问；(b) 因 `stakeholder` 先载两内核有开销，仅用于**重要、高成本或确实拿不准的决策**；③ **强模型档位要求**：明确要求使用**强推理高能力模型档位**（不硬编码特定厂商版本号以保跨宿主自足，严禁降级为轻量快模型做评判；若宿主受限则按 `model-alias readback` 如实披露并核对实际模型）；④ **Master 与 Developer 共用边界**：Dev 仅限设计／施工期**形成性参考**，**严禁替代 `## 5. Test` 正式独立审阅**（`reviewer-required`），涉及范围、AC、品味或跨角色流程决策仍交 SM／PO；⑤ **L1/L2/L3 三层决策与升报边界**：L1 PO 在场（未放权）由 PO 拍板，不绕开 PO 主动调用；L2 PO 全权且不在场时，在书面授权范围内的不确定权衡由 SM 主动发起并吸收反证后拍板，要点与采纳／否决理由写入冲刺日志；L3 即使已全权，外发／不可逆红线（`outward-needs-po`）以及更改 `Product`／`Product Goal`、推翻 PO 明确品味或既定否决、重大方向转弯，除非书面交接明文逐项豁免，否则只能先整理第二意见利弊与推荐方案后**硬停升报 PO**（同步评估收紧现行 `delegation-and-authority.md` 避死锁口径）。

