# IDEO-Scrum 方法论原料库（`raws/`）

本目录是 **IDEO-Scrum 个人方法论与实战规约的原料层（Active Topical Raw Corpus）**，对标 Karpathy **LLM-Wiki** 三层架构（`Raw sources → The wiki → The schema`）中的第一层与 Anthropic **Knowledge Wiki** 的溯源（Provenance）规范，供伴生插件 **`plugins/ideo-scrum-wiki/`（技能 `ideo-scrum-wiki:wiki`）** 编译与增量维护。

## 1. 四块资产的物理隔离边界

| 资产位置 | 性质 | 放什么 | 是否进入双端发布包 / 外部手册 |
| --- | --- | --- | --- |
| 主插件 `plugins/ideo-scrum/` | 公共标准框架 + 纯格式骨架 | 三大原典内核（`ideo-kernel`、`scrum-kernel`、`sprint-kernel`）、零备注纯格式模板（`template/*.md`）、原典角色入口（`commands/{master,developer,supporter}.md` + 只读 `agents/stakeholder.md`）、事实承诺提取钩子 | **是**（主发布物；对 `wiki` 与个人私货 **0 引用**） |
| 仓根 `raws/`（本目录） | 个人意志与实战规约活跃原料层（按主题就地修订，Git 留史） | PO 逐条审定拍板的方法论意志、权力与限时等待机制、全新精简 `scrum/` 目录架构、SuperAgent 编排纪律、解耦后的 5 张校准流程图及唯一官方指南偏离 | **否**（仅入本仓 Git 版本控制；严格排除在 `docs/` 外部文档、CC 双插件目录与 DSH `package.json` `files` 之外） |
| 伴生插件 `plugins/ideo-scrum-wiki/` | 编译产物层（工作约定，可真关） | 承载由 `raws/` 编译维护的互链方法论 Wiki（现行 `Memory` 的「顶层高密度 `SKILL.md` 导航 + 下层专题页」正是其同构雏形；Sprint 36 先按新定案重写同步过渡规约，Sprint 38 跑通自动化 Wiki 编译切流） | **是**（独立可选伴生插件；在 CC 禁用或 DSH `Config.rules="off"` 时物理卸载零残留） |
| 项目工作区 `scrum/` 与 `docs/` | 项目开发账本与持久文档 | `scrum/` 仅放 `ProductBacklog.md`、派生 `ScrumBoard.html` 及活跃工作夹 `sprint-NN-*/`、`ideo-*/`（**已废止历史冲刺归档夹、归档总索引与日常收官自动打 tag**；历史追溯靠 git 提交历史与永久保留的既有／PO 指定 `sprint-*` tag）；持久架构与规格归仓根 `docs/`，跨期教训与被否决/做废项负结果归项目记忆 | `scrum/` **否**；公开手册按需入 `docs/` |

## 2. 活跃主题篇目索引（`01–12`，含校准流程图）

| 编号与文件 | 核心内容 | 内嵌校准流程图 |
| --- | --- | --- |
| [01-philosophy-and-commitments.md](01-philosophy-and-commitments.md) | 双插件「纯骨架 vs 工作约定 Wiki」总哲学、`Memory ≈ Wiki` 结构同构认知、Master 与 PO **100% 可获授权力上限对等 + L1/L2/L3 三层升报边界（沉默永不授权 L3）**、可选 **「PO 限时等待授权模式（`CronCreate` 5 分钟单发软门禁 + 不可逆与 L3 硬熔断）」**、固定承诺与起草前原典必读 | 图 1：全流程总图 |
| [02-roles-and-superagent-orchestration.md](02-roles-and-superagent-orchestration.md) | **Master 头号铁律（保护自身上下文，剥离看板刷新杂务）**、编排与分层审阅调度（亲审 vs `review` 子代理 vs **双档 Stakeholder：硬件只读审阅者 vs `%TEMP%`/`/tmp` 隔离沙盒实际体验者**）、**插件自足独立去偏第二意见（复用 `ideo-scrum:stakeholder` 指派 SGEP 身份、强推理模型档位、Dev 形成性边界）**、**进 `What` 前先拉齐团队与各工作树**、Supporter **0 决策纯传话与日常看板刷新定位**、Developer 技术主权与超范围 `handback`、跨插件直呼组件／模板名 | — |
| [03-product-log-and-scrum-architecture.md](03-product-log-and-scrum-architecture.md) | **极简 `scrum/` 架构与奥卡姆剃刀砍除模板复读废话后的 `ProductBacklog.md` 核心规约**（归档夹条款已由 `RAW-11` 废止） | 图 2：产品日志流转图 |
| [04-sprint-flow-gates-and-lightweight-how.md](04-sprint-flow-gates-and-lightweight-how.md) | `solo + AI` 按验证与结构边界切分冲刺、Sprint 与 Git 分支 1:1 联动、显式 `Gate`（已由 `RAW-08` 升级为 5 道 `Gate`）、去冲刺 HMW、`§2.2` 自由精化、轻量 `How`（已由 `RAW-09`/`RAW-10` 定型为正式三列表 `Done \| Slice \| Actionable Plan`）、落盘文件直审迭代、检查点与按会话推进注意事项 | 图 3：单期 Sprint 流转图 |
| [05-ideo-toolbox-and-disposable-prototypes.md](05-ideo-toolbox-and-disposable-prototypes.md) | IDEO 与 Sprint 顶层并列地位、**`ideo-backlog-template.md` `## 3. Ideate` 独立不编号 `### Proposal` 小节与主日志自然内联（撤回 `PBI-138` 强制外置 `sketches/`）**、**`Define` 双轨 `POV + HMW`（`§2.1` 三列表极简短语提炼 + 四段式展开细节分工）**、非线性模式 `Gate`（已由 `RAW-08` 升级为 5 道模式 `Gate`）、**外层脑暴碰撞品味 + 隔离子代理纯问题框内嵌 `Brainstorming → Selection → Sketch` 三维选种防撞脸链（不诱导投票）**、**`Prototype` 与日志并重及收口保留未应用 `ideo-*/` 原型** | 图 4：IDEO 五模式与收口流转图 |
| [06-closing-review-retro-and-release.md](06-closing-review-retro-and-release.md) | 正式 `## 5. Test` 独立审阅（含交互体感改动必跑第二档实际体验者）与三账分记、Review 与产品日志保鲜（归档文件与自动打 tag 条款已由 `RAW-11` 覆盖为统一收官即删、默认不自动打 tag、永久保留既有 `sprint-*` tag）、Retro 独立单条可检索记忆、单提交收官与 worktree 安全退出顺序 | — |
| [07-board-departures-and-dual-host-boundary.md](07-board-departures-and-dual-host-boundary.md) | 无状态看板（**职责划归 `Supporter`／按需查看，Git 追踪态中性化**）与自由 `## 2. What` 提取契约、CC `PostToolUse(Skill)` + `SessionStart(compact)` `transcript_path` 条件核对 + DSH `Config` 双端真开关、**唯一 1 条官方指南有意偏离（`only-po-human`）** 与常规 AI 协作注意事项区分 | 图 5：无状态看板派生图 |
| [08-five-gates-workflow-and-field-lessons.md](08-five-gates-workflow-and-field-lessons.md) | **双模板补齐第 5 道 `Test` 前 `Gate`（冲刺 5-Gate 与 IDEO 5-Gate，覆盖 `RAW-04/05` 无门条款）**、**废止禁开 `Workflow` 错误旧规**、`sprint-kernel/methods/` 3 篇冲刺 MIT 方法归位、Dev 硬停手与 Master 多手段 `Test` 调度、**11 条全脱敏跨项目通用实战原则** | 5-Gate Sprint & IDEO 校准流转图 |
| [09-template-role-wiki-entry-polish.md](09-template-role-wiki-entry-polish.md) | **冲刺模板 `## 3. How` 正式三列表（`\| Done \| Slice \| Actionable Plan \|`，表内精炼行动、细则下沉表外）**、**`supporter.md`「PO 秘书」小注与 `master.md` 原典授权限定**、**LLM-Wiki 原生双入口瘦身（`SKILL.md <= 6,144 B` 单分片 + `_index.md` 唯一目录）** 与双端校验契约同步 | 正式三列 `How` 与双入口检索校准图 |
| [10-product-log-chunking-and-board-sync.md](10-product-log-chunking-and-board-sync.md) | **`ProductBacklog.md ## 3` 扁平卡片分块（`### <ID>: <Title>` + 5 项粗体属性；废除孤立子标题与内联归档节）**、**3 列 `How` 首列 `Done` `✓` 提取加固（奇偶反斜杠切分、已知 PBI ID + `_` 词边界归属与可自愈报错）及 Sprint 5-Gate / IDEO 5-Gate / Waiting / 短产品名看板对齐**、**伴生 Wiki 拆出 `artifacts/board-extraction.md`**（归档总索引与归档组数条款已由 `RAW-11` 废止） | 分块产品日志与看板提取校准图 |
| [11-retire-sprint-archives-keep-tags.md](11-retire-sprint-archives-keep-tags.md) | **统一 Sprint / IDEO 轻快收官（Sprint 整夹删净，独立 IDEO 删 `IdeoBacklog.md` 与已合入分支并允许保留未应用 `ideo-*/` 原型、零归档文件、默认不自动打 `sprint-*` tag、永久保留既有历史 tag）**、**三路持久化信息分流（`docs/` 持久规格、项目记忆教训与负结果、git 提交历史 + 既有 tag 回溯）** 与看板／校验脚本全仓同步 | 统一收官即删与三路分流校准图 |
| [12-monorepo-track-isolation.md](12-monorepo-track-isolation.md) | **Claude Code Monorepo 多独立产品 `<track>/scrum/` 单会话选轨与不串轨机制**（单根快车道逐字节零回归、多轨 `SessionStart` 仅出 `路径｜Product` 中立名片、两类硬切选轨零新 Skill、仓外 `.track`/`.fp` 跨 Worktree 锁与三不变量、`SubagentStart` 分流与 `start_session` `Active Scrum track:` 口令、轨道化查号／收官删夹防误伤及子轨禁覆写根看板） | Monorepo 选轨与轨道化隔离校准图 |

## 3. 就地修订与演进规矩

本批 `01–12` 均标记为 `status: active-raw`：规约演进时**按主题直接就地修订对应 `raws/NN-*.md`**（保留 `id: RAW-NN`、`captured_at` 与仍被 Wiki 引用的 `## X` / `### X.Y` 节号，更新或补写 `updated_at: "YYYY-MM-DD"`），仅在新增全新顶层方法论主题时才开 `NN+1-*.md`。变更历史依托 Git diff（`git log -p -- raws/`）与 append-only 的 `raws/_log.md`（动词 `ingest | revise | compile | lint`）双层留痕，驱动 Knowledge Wiki 增量编译与机械 Lint。
