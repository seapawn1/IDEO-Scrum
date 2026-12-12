---
id: RAW-07
title: "无状态看板新契约、双端双插件真开关边界与官方指南有意偏离表"
captured_at: "2026-12-12T11:56:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
status: draft-v1-awaiting-po-review
sources:
  - "Sprint 36 PO 结对定案 (2026-12-12T10:17–11:35+08:00：伴生插件命名 ideo-scrum-wiki:wiki、PostToolUse(Skill) 精准唤起、§2.1 去 HMW 与 §2.2 留白后的看板兼容、轻量 How 与 4 道 Gate)"
  - "plugins/ideo-scrum/skills/memory/SKILL.md (The Scrum board 4 条 & departures) & details/{board,departures}.md @ 0.8.2"
  - "scrum/ProductBacklog.md PBI-124, PBI-125, PBI-126"
  - "dsh/{index,chunks,commitments}.js & plugins/ideo-scrum/hooks/commitments.sh"
  - "MEMORY.md (core-kernels-unidirectional-decoupling, git-for-each-ref-full-refname, markdown-header-pipe-regex-ascii-keys, html-board-verify-offline-and-details)"
supersedes_or_tensions:
  - "看板冲刺选目提取从『死锁 §2.1 | HMW | PBI | 表』升级为『扫描整个 ## 2. What（兼容任意含 PBI 列表、显式 Selected PBIs 行及自由精化引用）』"
  - "官方指南偏离表第 3 条从旧版『构建前写重型工作项表并等孤立 Go-ahead』校准为『开发者自主拟定轻量涌现式 How，阶段切换经显式 Gate (How → Increment) 放行（支持 PO 书面移交下 Master 代签）』，并显式补齐对 d.school 圆点投票的有意偏离"
---

# 07 · 无状态看板新契约、双端双插件真开关边界与官方指南有意偏离表

## 1. PO 核心判断与原话理由

### 1.1 双插件物理分家与双宿主「真开关」机制 `[PBI-125 / PO 已拍板 · 2026-12-12]`
- **命名与单向零依赖铁律**：
  - 主插件 **`ideo-scrum`**（`./plugins/ideo-scrum`）与独立伴生规约插件 **`ideo-scrum-wiki`**（`./plugins/ideo-scrum-wiki`，内设技能 `wiki`，Claude Code 全限定调用名 **`ideo-scrum-wiki:wiki`**，DSH 技能名 **`wiki`**）并列登记于 `.claude-plugin/marketplace.json`。
  - **100% 单向依赖**：`plugins/ideo-scrum/` 内的 3 核心内核、3 纯格式模板、3 薄核命令（`master` / `developer` / `supporter`）、只读 `agents/stakeholder.md` 与 `commitments.sh` 对 `wiki / memory / rules-layer` 保持 **0 字节反向引用**。
  - **跨插件禁写相对路径链接**：因 Claude Code 将不同插件缓存在彼此隔离的兄弟版本目录树下（`~/.claude/plugins/cache/<mkt>/<plugin>/<ver>/`），`ideo-scrum-wiki` 指向主插件组件时一律用组件名／技能名文字指代（如 `ideo-scrum:scrum-kernel`、主插件 `template/sprint-backlog-template.md`），绝不写 `../../template/*` 相对 Markdown 链接；仅同一技能目录内部（如 `details/*.md` 或未来 Wiki 内部互链页）使用相对链接。
- **Claude Code 端零噪声精准唤起与真卸载**（PO `2026-12-12 11:31–11:35+08:00` 核定）：
  - **启用时**：依靠「`ideo-scrum-wiki:wiki` 自身的 `description` 触发词」+「伴生插件自带 `hooks/hooks.json` 的 **`PostToolUse`（`matcher: "Skill"`）** 精准拦截钩子」双保险——平时聊天、写代码、调其他工具或单独用 `ideo-kernel` 头脑风暴时 **0 触发、0 噪声**；仅当模型调用 `Skill` 加载了 `scrum-kernel` 或 `sprint-kernel`（3 个角色命令必调）时，通过官方 `hookSpecificOutput.additionalContext` 紧贴注入一行提示让模型继续加载 `ideo-scrum-wiki:wiki`（另配 `SessionStart` `compact` 保障压缩续接，且保留 `IDEO_SCRUM_RULES=off` 环境变量供无头对照臂测试单向静默关闭）。
  - **禁用时**：用户在 CC 禁用 `ideo-scrum-wiki` 后，其技能与钩子被宿主连根卸载，`/` 菜单、技能列表与系统上下文 **100% 零残留**。
- **DeepSeek Harness（DSH）端 `export const Config` 挂载期真卸载与单源只读 `stakeholder`**：
  - `dsh/index.js` 按 `@deepseek-ai/dsh-settings` 契约导出非 volatile 的 Schemastery `Config`（`rules: 'wiki' | 'memory' | 'off'`，默认 `'wiki'`，兼容 `'memory'` 别名）：设为 `'off'` 时 Cordis 自动重挂载插件，`wiki` 从技能表、角色预载与压缩重放上下文中彻底消失；启用时经 `dsh/chunks.js` 自动按 `< 8,192` UTF-16 码点安全分片并保证大表格表头跨片重复。
  - `stakeholder` 以 `plugins/ideo-scrum/agents/stakeholder.md` 为双端唯一正文真源：DSH 侧配只读工具集（`tool-fs` 锁死 `write: false, edit: false` + `tool-fs-search` + `tool-skill`，零 Shell 零 Workflow，`maxDepth: 1` 禁再委派），与 CC 侧硬件级只读边界严格对等。
  - 仓库根目录 `raws/` 严格排除在 `package.json` `files` 白名单与两个 CC 插件目录之外，绝不随发布包下发。

### 1.2 无状态只读看板（`scrum/ScrumBoard.html`）与新模板提取适配 `[PBI-126 / 衔接远期 PBI-124]`
- **看板只读不掌权（`one-board`、`board-owns-nothing`、`board-writer`）**：`scrum/ScrumBoard.html` 由便宜模型或常驻 `supporter` 在日志变更或 PO 想看全局时，直接拷贝 `scrum-board-template.html` 并仅替换 `<script type="application/json" id="board-data">` 占位行生成（每个 `<` 转义为 `<`，纯离线渲染无外链请求）。看板不持有任何状态，删掉随时可从日志重算；是否纳入 Git 提交由各项目自定。
- **跨分支活日志发现纪律**：优先读当前工作区磁盘文件（`"working copy"`）；工作区没有的活跃冲刺／IDEO 日志，用 `git for-each-ref --format='%(refname)%09%(objectname)%00' refs/heads` 与 `git ls-tree -r --name-only -z <40sha>` 按最新提交读取（防同名 tag 歧义与中文路径转义漏读），忽略 `scrum/documents/` 历史归档。所有带 `★` 的承诺、标题、状态与 `Now` 字段必须脚本机械逐字提取，严禁模型凭记忆手打缩写；IDEO 头部 `>` 行仅按顶层反引号外管道符配 ASCII 键名（`Question:` / `For:` / `Now:`）切分。
- **适配 Sprint 36 纯骨架模板的新提取契约**（对齐 `board-check-only-what-conventions-ask`）：
  1. **冲刺入选 PBI（`sprints[].items`）**：不再死找已废除的 `§2.1 | HMW | PBI |` 表，改为扫描整个 `## 2. What` 章——① 优先取首张含 `PBI` 列的合法表格（100% 兼容历史日志与自建精化表）；② 无表时匹配显式行 `Selected PBIs: ...` / `选中条目：...`；③ 仍无时兼容自由精化排版，绝不强制要求 `§2.2` 必须画表（自动剥离反引号与尖括号占位符，跳过横杠与未登记 `NEW` 占位符并去重）；
  2. **冲刺工作项（`sprints[].blocks`）**：`## 3. How` 已回归纯轻量方案、无固定 4 列 `Work item` 表时，合法返回空数组 `[]`，不报任何错误或警告。
  - *(注：看板整体视觉与维护机制的彻底重设计已单列远期条目 `PBI-124`，待日后专项重做。)*

## 2. 与官方指南的 7 处有意偏离校准表（`departures`）

> 凡本体系有意偏离 Scrum Guide 2020、SGEP v2026.1 或 Stanford d.school *Bootleg* 之处，均集中在此表阐明真实原因，确保改动任何一条前先看清底层取舍：

| # | 本体系做法 | 官方原典规定 | 有意偏离的真实原因（`solo + AI` 语境） |
| --- | --- | --- | --- |
| 1 | **只有 Product Owner 必须由人类担任**，Master / Developer / Supporter / Stakeholder 均可由 AI 担任 | SGEP v2026.1：`Product Owner` 与 `Scrum Master` *"must be human"*，且 *"At least one Product Developer should be human"* | 单人人类开发者与多 AI 会话协同时，由唯一人类死守价值、品味与最终责任（`human in the loop`），执行与流程编排交由受监督的 AI 角色承担 |
| 2 | **Product Owner 与 Master 共同梳理条目与选目**（Dev 评估容量与 `Size`） | Scrum Guide 2020：Planning 中 *"the Developers select items from the Product Backlog"* | 单人 PO 掌控全局价值与试跑节奏，Master 与 Developer 辅助把关依赖与盘子大小是否危及 Sprint Goal |
| 3 | **Developer 自主拟定轻量涌现式 `How`，但跨入施工须经显式 `Gate (How → Increment)` 放行**（默认 PO，书面移交范围内可由 Master 代签并明示 git 边界） | Scrum Guide 2020：如何将条目转化为增量 *"is at the sole discretion of the Developers"*，无阶段放行门 | AI 会话一旦方向跑偏或越权执行 `merge / push` 破坏半径大；保留 Developer 对技术方案的设计自主权与轻量性，同时用显式 `Gate` 锁死开工准入与 git 授权边界 |
| 4 | **以事件／受阻触发的检查点（Checkpoints）替代固定每日站会** | Scrum Guide 2020：Daily Scrum 是 *"a 15-minute event for the Developers"*（按自然日固定时间地点） | AI 按会话与任务流推进而非按自然日上下班；在阶段门、遇到阻塞或 PO 问询时对照 Sprint Goal 检查更贴合实际 |
| 5 | **正式 `Test` 强制独立审阅者（施工者永不自审）** | Scrum Guide 2020：由 Developers 团队内部集体对遵守 DoD 负责，无独立审阅关 | 单个 AI 施工会话对自身盲区与幻觉存在自证偏见，必须换一双干净眼睛（Master 或全新独立只读子代理）对照冻结标准核验 |
| 6 | **冲刺按 Sprint Goal 收官，不设日历截止日**（且按验证与结构边界而非人类双周疲劳切分冲刺） | Scrum Guide 2020：Sprint 是 *"fixed length events of one month or less"* | AI 无工时疲劳且单期跨度可短至半小时、长至多会话大特性；由人类 PO 在检查点监控防拖沓，比硬卡日历天数更聚焦目标达成 |
| 7 | **IDEO 发散后用空白子代理隔离草拟 + 与 PO 碰撞具体品味拍板，绝不投票** | Stanford d.school *Bootleg*：团队头脑风暴后常通过圆点投票（dot voting / post-it voting）筛选候选 | 单人人类 PO + 多 AI 会话中，让 AI 投票只是模型概率复读；隔离防锚定后把具体形态摆到台面激发人类 PO 的隐性品味裁决才真实有效 |

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 | 状态 |
| --- | --- | --- |
| 伴生插件定名 `ideo-scrum-wiki`（`ideo-scrum-wiki:wiki`），主插件零反向引用，跨插件去相对死链 | `PBI-125`、Sprint 36 PO 定案（`2026-12-12T10:17–11:35+08:00` / `2504b69`） | **PO 已拍板** |
| CC 侧以 `PostToolUse(Skill)` 精确匹配 `scrum/sprint-kernel` + `description` 双保险唤起 `wiki` | Sprint 36 PO 定案（`2026-12-12T11:31–11:35+08:00`）、CC Hooks 官方文档 | **PO 已拍板** |
| DSH 侧导出非 volatile `export const Config` 实现挂载期真卸载，单源挂载只读 `stakeholder` | `PBI-125`、`SprintBacklog.md §3.3`、DSH `0.2.3-alpha.4` `@deepseek-ai/dsh-settings` 源码 | 现行工程定案 |
| 看板无状态单向派生、适配 `## 2. What` 自由精化与 `## 3. How` 无工作项表 | `Memory: one-board`、`board-owns-nothing`、`details/board.md`、Sprint 36 PO 定案 | **PO 已拍板** |
| 7 处官方指南有意偏离（校准第 3、第 6 条并纳编第 7 条 d.school 禁投票偏离） | `details/departures.md`、`ideo-kernel/SKILL.md` Use Protocol #4、Sprint 36 新协议 | 待 PO 复核确认 |

## 4. 待 PO 深聊拍板焦点

1. **7 处有意偏离表**：上面 §2 把以前散落在 `ideo-kernel` 里的第 7 条（偏离 d.school 圆点投票，改用子代理隔离 + PO 品味碰撞）也正式收编进总偏离表，并把第 3、6 条按今天的新协议校准了——这 7 条偏离的措辞你觉得准不准？
2. **现行看板规则在 Wiki 里的篇幅**：鉴于你已经列了远期 `PBI-124`（看板系统整体重设计），在目前这一版 Wiki 原料里，看板那套 JSON 字段细节（`product.map` 截断规则等）是先原样保留保证过渡期能跑，还是你有想先砍掉的累赘？
