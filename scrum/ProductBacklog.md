# Product Backlog — IDEO-Scrum

## 1. 产品

### 1.1 Product

| 承诺 | IDEO-Scrum——面向单人与 AI 协同的跨宿主方法论插件，以 Scrum Sprint 为唯一交付主轨、IDEO 五模式为按需探索工具箱，引导人与多 AI 会话把项目从想法推进到可验收增量。 |
| --- | --- |

> **形态与边界**：当前作为 Claude Code 单插件市场（核心插件 `ideo-scrum`）与 DeepSeek Harness（DSH）bundle 分发、共用同一份方法论正文；只提供方法论引导与轻量化辅助工具（3 个角色命令、全权限 `stakeholder` 外部评审 Agent、三核心内核 Skill、纯格式骨架日志模板、承诺／护栏／风险双端注入、本地常驻自刷与离线双模只读看板），不做项目管理软件或团队协同平台（不接 JIRA / Linear，不另存任务状态），也不做通用大模型执行或编排底座。个人工作约定层由外部私有仓自行维护，所有事实与状态只留在项目的 Markdown 日志与 Git 历史中。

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

> 召唤独立 Stakeholder 子代理时指定一行作为角色卡，它按所给「视角与边界」以宿主完整工具权限开展外部评审或端到端实测（不替 Developer 改源码、不替 PO 拍板）；Supporter 为常驻支持会话（SGEP 中 Stakeholder 的一种），不替代独立外部审阅。

| 谁 | 想要什么 | 视角与边界 | 何时召唤 |
| --- | --- | --- | --- |
| **SeaPawn（PO，人）** | 在多项目日常里顺手落地 IDEO + Scrum，把握产品方向与关键品味 | 唯一人类角色；拥有 Product / Sprint Goal、优先级、阶段放行、承诺变更与对外发布决定权 | 每个阶段门禁、冲刺事件、方向与品味裁决 |
| **熟手**（重度 solo 开发者） | 跨项目、跨宿主（CC / DSH）流程自动跟着插件走，不用反复口述规矩，断线或压缩后能接上 | 可看全部：插件、产品日志、冲刺日志、实战反馈 | 按需在 Sprint Review 或高风险交互改动后验证顺手度 |
| **陌生人**（首次安装者） | 装上就知道第一句说什么、术语清楚，不问作者也能走完首个冲刺 | 仅看插件、`README` 及其直链文档（不看本仓内部日志与作者记忆） | 体验测试；涉及入口、快速上手、术语或安装迁移时按需召唤 |
| **读者**（公开分享受众） | 不装插件也能读懂并套用 solo + AI 的 Scrum 与设计思维做法 | 仅看公开发布的文章、网页或视频，或本次召唤明确交付评审的待发布分享草稿（不看本仓其他内部日志与作者记忆） | 公开方法论分享草稿评审（PBI-12） |
| **Supporter**（常驻 AI 秘书） | 交代的事说得清、有出处，账面与实际一致，待 PO 问题一次收齐不漏 | 常驻 0 决策助手：协助维持整体协作与运营通畅、汇总态势与已定账本，并把 PO 原话带时间出处（`PO (via Supporter)`）逐字转交 Master 或 Developer；自身不做任何决策、不审阅、不改源码 | 汇总进度、整理已定账本与跨会话原话传话 |
| **下游项目 AI 会话**（Master / Dev / 子代理） | 入口顺序明确、原文按需直达、描述与正文不被关键截断、上下文可控 | 仅靠主插件三核心内核与所在项目日志运作，不依赖作者私人配置 | 回归、触发测试、跨宿主加载与长会话上下文验证 |
| **AI 宿主平台**（CC / DSH，非人） | 清单、frontmatter、hook（POSIX `sh`）、bundle 入口及描述/上下文预算符合宿主契约 | Claude Code marketplace 规范与 DeepSeek Harness bundle 规范 | 改结构/清单/hook、改分发适配、宿主版本升级前后 |

### 2.2 Architecture

```mermaid
flowchart TD
    PO(["PO（solo 开发者，人）"])
    AI["AI 角色会话（SM / Dev / 独立 Stakeholder）"]
    SP["Supporter（常驻支持）"]

    H["① 安装与宿主入口（Claude Code 单插件市场 / DSH bundle，共用正文）"]
    R["② 召唤角色加载内核（ideo → scrum → 按需 sprint）"]
    PB["③ 产品日志（Product · Goal · DoD · Context · PBI）"]
    IDEO["IDEO 五模式工具箱（共情 · 定义 · 构思 · 原型 · 测试；按需裁剪组合、灵活落位）"]
    PL["④ Sprint Planning（Why → What 自由精化 → How 轻量方案）"]
    GA["⑤ 阶段门放行（Gate，默认 PO 或获权 Master）"]
    INC["⑥ Increment 施工（原型不进增量）"]
    TST["⑦ Test 与独立审阅（经 Gate Increment→Test 交非施工方核验 DoD 与 AC）"]
    REV["⑧ Sprint / IDEO Review（删除活跃日志 · 未应用 IDEO 原型可留 · 保鲜产品日志）"]
    RET["⑨ Retrospective（经验按适用性归位：DoD / AGENTS.md / docs / 项目记忆）"]
    OBS["态势与防漂移（承诺／护栏／风险注入 · 本地常驻单/多轨自刷与离线看板）"]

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
| 核心方法论内核 | `plugins/ideo-scrum/skills/{ideo-kernel,scrum-kernel,sprint-kernel}/` | 单向独立核心：`ideo-kernel`（开放触发，单一 `## Use Protocol`，`modes/` 5 篇 + `methods/` 42 篇含 38 篇 Bootleg 2018 与 4 篇原创 MIT，支持任意落位、冲刺嵌套与自由裁剪模式）、`scrum-kernel`（召唤触发，SG2020／SGEP v2026.1 与 4 份工件摘录）、`sprint-kernel`（召唤触发，5 份事件摘录、`methods/` 3 篇原创 MIT 冲刺专属方法与五阶段按需 IDEO 映射，零 `CC BY-NC-SA`） | CC & DSH 共用 |
| 角色命令与全权限 Stakeholder | `plugins/ideo-scrum/commands/`、`plugins/ideo-scrum/agents/stakeholder.md`、`dsh/{src,locale}/`、`cordis.patch.yml` | `master`、`developer`、`supporter` 三个薄核命令 + 全权限外部评审 `stakeholder` Agent（CC 继承主对话全工具集，DSH `preset-stakeholder` 解锁文件读写编辑并按平台挂 shell/web 工具）；DSH 由 `dsh/src/chunks.js` 承担 ≤500 字符短描述与按 7,200 码点预算切分（保渲染正文 <8,192 cp）、`dsh/src/index.js` 承担纯三核挂载与条件式 `ideo-scrum:core` 重装提示（含 `dsh/locale/{en,zh}.json`） | 正文共用；入口与预算各自适配 |
| 纯骨架模板与只读看板 | `plugins/ideo-scrum/template/`、`plugins/ideo-scrum/board/` | 零 HTML 备注的产品（分块卡片 `## 3`）／冲刺（5 道 `Gate` + `## 3. How` 正式 3 列 `\| Done \| Slice \| Actionable Plan \|` 表头与首列独立 `✓` 切片状态）／IDEO（可裁剪五模式 + `### Proposal` 方案小节，兼容冲刺嵌套 `For: ../SprintBacklog.md`）三份纯格式骨架模板，与 `board/scrum-board-server.py` 本地常驻单/多轨自刷只读看板服务（`127.0.0.1`，支持嵌套 `scrum/sprint-*/ideo-*/` 与动态裁剪 Gate、软链防线、非原子落盘快照保护与 `--write-static` 导出）及 `board/scrum-board-template.html` 双模单页无状态看板 | CC & DSH 共用 |
| 承诺与风险注入 | `plugins/ideo-scrum/hooks/`（`hooks.json`、`commitments.sh`、`lib/*.sh`）、`dsh/src/commitments.js` | 注入 `Product`、`Product Goal`、`§1.3` DoD 护栏（仅认 `Guardrail`／`护栏`）与单开冲刺 `Sprint Goal` 及 `§1.2` 本期风险（`Risk`／`风险`首列，仅扫本轨 `<track>/scrum/sprint-*/` 活动路径；CC 5 事件钩子以 87 行 POSIX 薄入口 + 8 个 `hooks/lib/*.sh` 库模块支持真 Monorepo 多产品开场中立名片、单会话选轨与仓外跨 Worktree 锁轨及 `SubagentStart` 通用跳过 `*:advisor \| advisor` 护栏，单根仓保零感知快车道）；可用 `IDEO_SCRUM_COMMITMENTS=off` 关闭 | CC & DSH 各自适配 |
| 清单、归档参考、文档与校验 | `.claude-plugin/marketplace.json`、`plugins/ideo-scrum/.claude-plugin/plugin.json`、`package.json`、`.github/`、`ATTRIBUTION.md`、`CHANGELOG.md`、`README*.md`、`docs/`、`dsh/test/`、`scripts/` | CC 单插件市场／清单、DSH 包配置（正向白名单 `cordis.patch.yml` / `dsh/src/` / `dsh/locale/`，物理排除 `dsh/test/`、`docs/`、`scrum/`、`scripts/`）与云端 Ubuntu（真实 `dash` + `mawk`）8 项确定性 CI + PR 模板 + 不可变 SHA `Release` 工作流；授权署名、更新记录、中英 README、`docs/`（含 `ExpertNotes.md`、`monorepo-scrum-design.md`、`pr-ci-dod-agents-guide.md` 与 `docs/archive/{raws,ideo-scrum-wiki-zh}/` 历史参考原料）；模块化校验套件（`dsh/test/`、`scripts/hooks_test/`、薄聚合 `scripts/check_dsh.mjs`、`check_docs.py`、`check_pack.mjs`、`check_release.mjs`、模块化包 `scripts/board_check/`、`stranger_test/`） | 仓库级 |

## 3. Product Backlog Items

> 编号仅作唯一枚举，不代表优先级（取新号须同时核对 `## 3` 与 Git 提交历史——`git log -p -- scrum/ProductBacklog.md`，兼容既有带 PBI 编号的 `sprint-*` tag 附注——取历史最大号 `+ 1`）；精化只记决定、来源与开放点，做法留到冲刺日志（PO 2026-11-13）。历史冲刺回溯靠 `git` 提交历史（及永久保留的既有或 PO 显式指定 `sprint-*` annotated tag，日常收官默认不自动打 tag），持久架构／规格入 `docs/`，跨冲刺教训与被否决／做废 PBI 负结果按适用性归位（DoD / `AGENTS.md` / `docs/` / 项目记忆）。

### PBI-12：方法论分享——公开系列

- **状态**：待选
- **规模**：L
- **位置**：产品之外：分享线
- **用户故事**：作为读者，我想要一套公开的方法论分享（系列文章、网页或视频），讲清 solo + AI 怎么用 Scrum 和设计思维，以便不装插件也能学会、用到自己的项目里
- **精化**：置顶 #1（PO 2026-12-09 指定放首行，**2026-12-30 PO 拍板由「以后」移入「待选」**）：尚未成熟，预计结合 SuperAgent 理论再构思；公开发布前须核 d.school 非商业授权并经 PO 确认。素材：[ExpertNotes.md](../docs/ExpertNotes.md)、`git show 3f43476:scrum/documents/five-stage-mapping.svg`（旧三段图，用前需改）。来源：2026-10-24 PO 改为方法论分享。

### PBI-111：可选自动做梦／自演化机制

- **状态**：待选
- **规模**：L
- **位置**：插件：自演化扩展（DSH 优先／CC 待研）
- **用户故事**：作为 PO，我想有一个可开关的自动「做梦」机制，定期扫描本地项目记录并提出或执行对插件自身的改进，以便插件能随真实使用持续自演化
- **精化**：置顶 #2（PO 2026-12-09 指定立项，**2026-12-30 PO 拍板由「以后」移入「待选」**；来源 `FB-007` LLM-Wiki 机制）。与 `PBI-109`（静态互链 Wiki，不做梦）并列独立，作为额外可选开关；DSH 侧较易落地，Claude Code 侧难度较高，需评估安全与人工确认边界。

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
- **精化**：2026-12-12 PO 由「以后」调为「待选」（**2026-12-29 PO 明确本批暂不做，并将原 `PBI-133` 直接并入本条**）；原第一步「现行薄壳原型解耦与截断修复」已于 Sprint 32 / `PBI-112` 完成。本条聚焦深度原生 Cordis 插件重构：自定义 Web UI、专属 `IDEO-Scrum` 模式、原生配置与钩子。**底线**：核心方法论正文继续单源共用，不分裂两套规则；涉及大量 tradeoff 待后续细聊。**已并入四项输入**：① **`fb-014`**：评估移除或放宽 `package.json` 的 `engines.dsh` 版本门禁（当前 `<0.3.0` 硬上限在 DSH `0.3.0-rc.x` 被跳过）；② **`fb-015`**：评估 1.0.0 采用 npm 分发与预编译产物（规避 `pnpm>=10` `prepare`/`allowBuilds` 阻力）；③ **`fb-021`**：角色分权薄 UI 插件方向（借壳 `dsh-timeline` 四机制与右侧栏/停靠条，同时严守 Git Markdown 唯一真源、不另存状态）；④ **`fb-018`（2026-12-29 原 `PBI-133` 并入）**：修复 DSH `0.3.0-rc.4` 中 `cordis.patch.yml:17` 使用 `new URL('./plugins/ideo-scrum/agents/stakeholder.md', baseUrl)` 因 `baseUrl` 指向 profile 目录（`~/.dsh/profiles/web/`）而非包根导致 Stakeholder 预设报 `ENOENT` 加载失败，同步核查 `package.json` `exports`（补 `'./package.json'`）及 `dsh/test/bundle.test.mjs` 静态字面量断言并在隔离 DSH profile 实机验通。

### PBI-158：体系化重写 IDEO-Scrum 开发者文档并双路分发至 `docs/` 与 CC/DSH `wiki` 插件技能

- **状态**：待选
- **规模**：待估
- **位置**：文档与双端插件分发：`docs/` 及 CC / DSH `wiki` 技能
- **用户故事**：作为 PO 与 AI 协作者，我想由 PO 像写论文与开发者文档一样亲自体系化编写整套 IDEO + Scrum 方法论与工作规约（采用 Diátaxis 四象限结构），并双路分发——整体替换本仓 `docs/`，同时将精简硬规格与动作层分发为面向 Claude Code 与 DSH 双端的 `wiki` 插件技能，以便人类深度思考与 AI 低税运行彻底解耦、共用同一真源
- **精化**：**2026-12-30 PO 拍板立项（来源：Sprint 20 取消复盘与个人亲笔维护定案）**：① **写作方式与四象限骨架**：由 PO 亲自逐篇编写、追求论文级严谨度与开发者文档清晰度，参考 Diátaxis 四象限物理隔离——`reference/`（AI 必读冷酷硬规格：角色权限、阶段门禁、IDEO 模式与先共情红线、日志/worktree/看板契约）、`how-to/`（AI 按需单跳动作手册）、`explanation/`（人读深度原理、设计决策与反模式，AI 运行时零加载）、`tutorials/`（新人端到端走完首个冲刺）；② **双路分发目标**：一份源稿双路落地——(a) 整体替换本仓 `docs/`；(b) 将精简可机读层同步分发为 CC 与 DSH 双端 `wiki` 插件技能（衔接伴生插件仓替换或单源构建）；③ **开放点（待后续计划与精化定案）**：单源构建与公私内容边界（本公开仓 `docs/` vs 伴生插件仓 `wiki` 技能如何拆分/同步）、与 `PBI-12`（方法论公开分享）及 `1.0.0` 发版前置条件的协同排期；起草时参考现有 [docs/archive/ideo-scrum-wiki-zh/](../docs/archive/ideo-scrum-wiki-zh/README.md) 归档原料。

### PBI-160：调整冲刺模板结构——`Refinement` 居中承接 `Why` 与 `What` 并衔接 `Map`/`HMW`

- **状态**：在 sprint-56-refinement-stakeholder
- **规模**：待估
- **位置**：插件：`plugins/ideo-scrum/template/sprint-backlog-template.md`、`plugins/ideo-scrum/skills/sprint-kernel/`、双端钩子与看板解析
- **用户故事**：作为 PO 与 AI 团队，我想把冲刺日志模板里的 `Refinement` 放在 `Why` 与 `What` 之间承前启后、并在 `What` 中衔接 `Map` 与 `HMW`，以便复杂条目先经精化对齐再自然引出后续发散与方案，减少直接掉进平庸 `How` 的卡手体验
- **精化**：**2026-12-30 PO 拍板立项**：① **结构方向**：按 PO 意见把 `Refinement` 置于冲刺日志中段、一头承接 `Why` 一头承接 `What`，`What` 衔接目标体验 `Map` 与 `HMW`；② **方法边界**：不新增独立「专家会议」方法卡；不把 `HMW` 复制进 `sprint-kernel`（角色已加载 `ideo-kernel`，直接在冲刺日志模板/指引里衔接 `HMW` 即可，守住 `sprint-kernel` 零 `CC BY-NC-SA` 边界）；③ **开放点（待冲刺精化定案）**：`Refinement` 的具体章节/Gate 形态、小改动免假 HMW 仪式税的平衡（回看 Sprint 37 `PBI-127` 教训）、以及 `hooks/lib/render.sh`、`dsh/src/commitments.js`、`board/scrum-board-server.py`、`scripts/board_check/` 与既有活跃冲刺日志的解析兼容与迁移；与 `PBI-161` 配套。来源：2026-12-30 PO 冲刺结构拍板。

### PBI-161：精简 `ideo-kernel` 使用协议并将 `Sprint Stage` 与 `Refinement` 对齐

- **状态**：在 sprint-56-refinement-stakeholder
- **规模**：待估
- **位置**：插件：`plugins/ideo-scrum/skills/ideo-kernel/SKILL.md` 及相关校验
- **用户故事**：作为 PO 与 AI 会话，我想精简 `ideo-kernel` 的使用协议、将方法目录中原标 `Why` 的 `Sprint Stage` 改为 `Refinement` 呼应新冲刺结构，并去掉正文里对「4 篇原创方法」的反复区分，以便内核更短更顺读、与冲刺新节拍对齐
- **精化**：**2026-12-30 PO 拍板立项**：① **三项改动决定**：(a) 方法目录 `Sprint Stage` 列中原标 `Why` 的条目改为 `Refinement` 以呼应 `PBI-160`（开工精化逐条复核）；(b) 删掉 `## Use Protocol` 第 1 条（匹配 `Modes` / `Sprint Stage` / `Trigger` 段），或将其与第 2 条精简融合成更短条款；(c) 正文（`The Shared Toolbox` / `Use Protocol`）中不再反复区分强调「38 篇 Bootleg vs 4 篇原创」，42 篇方法在用法上统一归拢呈现；② **合规红线与开放点**：顶栏 `> Source:` / `> License:`、`ATTRIBUTION.md` 与单卡文件头仍须忠实保留真实著作归属与许可边界（d.school `CC BY-NC-SA` vs 插件作者 `MIT`），避免反向误署版权；同步核查 `scripts/check_docs.py` 与 `dsh/test/` 断言。来源：2026-12-30 PO 拍板。

### PBI-162：前移 Stakeholder 至冲刺前中段并给 `stakeholder.md` 本体微调减负

- **状态**：在 sprint-56-refinement-stakeholder
- **规模**：待估
- **位置**：插件：`plugins/ideo-scrum/agents/stakeholder.md`、`plugins/ideo-scrum/skills/sprint-kernel/SKILL.md`、`plugins/ideo-scrum/commands/{master,developer}.md`、`dsh/src/index.js`
- **用户故事**：作为 PO 与 AI 团队，我想在冲刺前中段（`Refinement`、风险前提检查与关键方案取舍）接通 Stakeholder 召唤链路，并把 `stakeholder.md` 本体调顺减负，以便需要外部视角时能低成本、低摩擦地尽早暴露 satisfaction gap，而不是拖到收尾才想起
- **精化**：**2026-12-30 PO 拍板立项（整合 2026-12-30 熟手 Stakeholder 独立审阅一手证据）**：① **主插件调用链必改**：在 `sprint-kernel/SKILL.md` 接住 SGEP `Refinement` 原文中的 Stakeholder 参与及前中段关键节点；在 `commands/master.md`（Code of Conduct）与 `commands/developer.md` 补齐精炼行为线索；放宽 `dsh/src/index.js:66` 提示语支持按当下问题动态赋身份而不限于 `§2.1` 角色卡表；② **`agents/stakeholder.md` 本体微调**：拓宽 `# Code of Conduct` 第 25–26 行（*every review* / *inspect the deliverable*）覆盖前中段形成性咨询（问题、风险、Refinement、方案草稿）；③ **熟手 Stakeholder 一手实测补充（待开工精化拍板）**：(a) 第 6 行改为**默认不无条件预载双内核**（仅评审对象涉及方法论规约本身时按需加载），消减前段短咨询冷启动税（实测单次短审因强制加载双内核耗 160 s / 107k tokens，DSH 端另叠分片重载）；(b) 第 29 行正向写明前段/中途 PO/SM/Dev 皆可拉起形成性咨询、正式 Sprint Review 仅 PO/SM 发起；(c) 验收对照须含「机械小改不打扰」负例防保姆噪音；与 `PBI-163` 配套。来源：2026-12-30 PO 拍板与熟手 Stakeholder 审阅。

### PBI-163：在私有伴生 `ideo-scrum-wiki` 中补齐 Stakeholder 主动召唤动机

- **状态**：待选
- **规模**：XS
- **位置**：外部私有仓：`seapawn-plugins`（伴生插件 `ideo-scrum-wiki` `roles/roles.md`）
- **用户故事**：作为 PO，我想在伴生 `ideo-scrum-wiki` 里把召唤 Stakeholder 的主动动机写清楚，以便 AI 在自己不够确定、需要第三方视角或寻求外部异见时都能自然想到拉出贴合身份的 Stakeholder，而不仅限于 PO 不在线或收尾验收
- **精化**：**2026-12-30 PO 拍板立项**：当前 `ideo-scrum-wiki` 的 `roles/roles.md` 已写按当下动作动态赋身份及放权/开工前/Test 场景，但缺少核心**召唤动机**；拟补充明确动机——凡是需要第三方参与、自己不够确定、怕陷入单一视角盲区或想寻求外部异见/核验假设时（无论在 Why/Risk、Refinement 还是 How 取舍），均可主动拉出贴合当下动作的 Stakeholder 碰撞（同时守住机械小改不滥用打扰的边界）。落地位置为外部私有伴生插件仓，与公开主插件侧 `PBI-162` 配套。来源：2026-12-30 PO 拍板。
