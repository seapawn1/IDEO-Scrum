---
id: RAW-07
title: "无状态看板新路径契约、双端真开关边界与唯一一条官方指南有意偏离"
captured_at: "2026-12-12T13:17:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
  - "Sprint 44 & Sprint 45 Scrum Master & Developer (Claude Code)"
  - "Sprint 48 Scrum Master & Developer (Claude Code)"
  - "Sprint 50 & Sprint 51 Scrum Master & Developer (Claude Code)"
updated_at: "2026-12-24"
status: active-raw
sources:
  - "Sprint 36 PO 结对逐条审定原话 (2026-12-12T10:17–13:10+08:00)"
  - "plugins/ideo-scrum/skills/memory/SKILL.md & details/{board,departures,flow-maps}.md @ 0.8.2"
  - "dsh/{index,chunks,commitments}.js & scripts/board_check/check.py"
  - "Sprint 44 (PBI-134, commit c08ac25) plugins/ideo-scrum/hooks/commitments.sh & plugins/ideo-scrum-wiki/hooks/wiki-trigger.sh"
  - "Sprint 48 (PBI-143, fb-038, commit a495fd4) PO 2026-12-24 定调（摘清看板维护职责——剥离 Master 施工期与非看板 Test 刷看板负担并划归 Supporter／按需辅助，清理硬编码 gitignored 表述）"
  - "Sprint 50 (PBI-149, fb-048 & fb-006) plugins/ideo-scrum/board/{scrum-board-server.py,scrum-board-template.html} & .claude/launch.json（本地 127.0.0.1 常驻只读单/多轨自动刷新看板服务与 WatcherSnapshotState 非原子落盘防闪退）"
supersedes_or_tensions:
  - "与官方指南的有意偏离表（departures）从旧版 6 条大幅收敛为唯一 1 条真偏离：『只有 Product Owner 必须由人类担任，其余角色均可由 AI 担任』（其余旧项或本就符合原典精神，或归回 AI 会话协作的常规注意事项）"
  - "看板活跃日志发现同步适配全新 scrum/ 目录架构：忽略常驻归档夹 scrum/sprint/（并向后兼容忽略旧项目遗留的 scrum/documents/），仅读取 scrum/sprint-*/SprintBacklog.md 与 scrum/ideo-*/IdeoBacklog.md"
  - "彻底废除旧 roles.md:23 的 IDEO_SCRUM_RULES=off 软跳过旧说明，全面切换为双端物理真开关；将看板流转图解耦归入本篇"
  - "同步 Sprint 44 (c08ac25, PBI-134) SessionStart(compact) transcript_path 双插件条件核对钩子：扫描器仅校验可读非符号链接常规文件 transcript_path（不依赖 .git 或 scrum/，空仓亦生效）；主插件 commitments.sh（唯一维护 .fp 指纹）独立于 .fp 仅在激活过 ideo-scrum 角色命令/Skill 时输出，伴生 wiki-trigger.sh（无 .fp）仅在激活过角色、调用过 scrum-kernel/sprint-kernel/wiki Skill 或通过 Edit/Write/NotebookEdit 写过 scrum/ 时输出，非角色常规会话静默并核对完整正文"
  - "摘清看板维护职责并中性化 Git 追踪态（2026-12-24 PBI-143）：日常刷新 scrum/ScrumBoard.html 从 Master 施工主流程与非看板冲刺 ## 5. Test 中剥离，划归常驻零决策 Supporter（无 Supporter 时仅在用户显式查看看板或收官后按需由轻量辅助生成）；去掉把 ScrumBoard.html 写死为必 gitignored 的表述（保留 .worktreeinclude 排除与 Developer 工作树 0 B 禁改看板）"
  - "升级为本地常驻单/多轨自刷服务 + 离线静态快照双模看板（2026-12-24 PBI-149，整合 fb-048/fb-006）：新增纯标准库 plugins/ideo-scrum/board/scrum-board-server.py（默认绑定 127.0.0.1，GET/HEAD 只读白名单路由 + no-store/nosniff，100% 对齐 commitments.sh 单/多轨发现并内置按轨道与日志粒度的 WatcherSnapshotState 护快照防 0 B 截断或半截写入闪退），共用双模 scrum-board-template.html（单根舒展双栏、多轨顶部耦合态势总览条、HTTP 按指纹就地无感刷新并保选中轨道/#hash/滚动位置，离线 file:// 保零网络请求零定时器与静态 scrum/ScrumBoard.html 兼容），彻底免除本地实时预览时人工或 AI 刷新看板的介入"
  - "显式优先级保留：本篇 §1.3 与 §2 流图中『忽略常驻归档夹 scrum/sprint/』早期过渡说明仍由 RAW-11（彻底取消 scrum/sprint/ 归档目录与归档总索引，看板仅从活跃日志派生且移除归档组计数）显式优先覆盖"
---

# 07 · 无状态看板新路径契约、双端真开关边界与唯一一条官方指南有意偏离

## 1. PO 核心判断与原话理由

### 1.1 与官方指南的有意偏离：全体系有且仅有唯一 1 条真偏离
- **核心裁决**（PO `2026-12-12 13:00+08:00` 逐条审定 `departures.md` 后拍板：「本质上来说，有意偏离只有一个点，就是只有 PO 必须由人类担任，其他的都可以让 AI。其他的都不算有意偏离，其他都可以说是注意事项」）：

| 本插件做法 | 官方指南 | 原因 |
| --- | --- | --- |
| **只有 Product Owner 必须由人类担任**，其余角色（Scrum Master、Product Developer、Supporter、Stakeholder）均可由 AI 担任 | SGEP v2026.1：`Product Owner` 与 `Scrum Master` *"must be human"*，且 *"At least one Product Developer should be human"* | 单人人类与多 AI 会话协同时，由唯一人类把持最终价值方向与问责（`human in the loop`），其余流程编排、构建、杂务与外部审视均交由受监督的 AI 角色执行 |

- **为什么旧版其余 5 条全部从「有意偏离表」中剔除**：
  1. *旧「PO 与 SM 共同决定条目」* → Scrum Guide 2020 本就明文允许 PO 将职责委派给他人（Master / Supporter 的权限本就源自 PO 授予），不算偏离，直接删；
  2. *旧「构建须等待 go-ahead」* → 技术方案本就可交由 Developer 自主决定，设立 `Gate` 只是为了让 PO 自然参与节奏把关，与 Scrum 并不冲突，直接删；
  3. *旧「必须有审阅者（Reviewer）」* → 引入独立审阅方（Master / 子代理 / Stakeholder）与团队遵守 Definition of Done 完全一致、毫不矛盾，直接删；
  4. *旧「检查点替代 Daily Scrum」* 与 *旧「不设 Sprint 截止日」* → 均属于 AI 按对话轮次而非自然日历工作的**常规实战注意事项**（且遇到卡点随时拉同步站会排查依然很有用），归回 `RAW-04` 冲刺常规规约，不再列作对指南的背离。

### 1.2 双插件物理真开关与双端宿主边界（彻底淘汰旧软开关话术）
- **单向零耦合结构**：
  - `.claude-plugin/marketplace.json` 并列提供主插件 **`ideo-scrum`** 与独立伴生工作约定插件 **`ideo-scrum-wiki`**（承载 **`ideo-scrum-wiki:wiki`**、按需去偏 **`second-opinion`** 技能与默认 `effort: max` 纯 `Read` 只读 **`agents/advisor.md`**）；主插件内全部文件与 `dsh/chunks.js` 对 `ideo-scrum-wiki / skills/wiki / skills/memory / rules-layer` 保持 **0 字节反向提及**；
  - `ideo-scrum-wiki` 指向主插件模板或内核时一律直呼主插件组件／文件名，绝不写跨插件 `../../` 相对链接；仓根 `raws/` 绝不打入任何一端发布包。
- **双端真启停机制**（替代已作废的旧 `roles.md:23` 软跳过说明）：
  - **Claude Code 端**：启用 `ideo-scrum-wiki` 时，由 `wiki` 的 `description` + 伴生插件自带 `PostToolUse`（`matcher: "Skill"`，仅在调用 `scrum-kernel` 或 `sprint-kernel` 时经 `hookSpecificOutput.additionalContext` 精准提醒加载 `ideo-scrum-wiki:wiki`）+ `SessionStart`（`source == "compact"` 时双插件的两段式 `LC_ALL=C awk` 扫描器均只校验 `transcript_path` 为可读非符号链接常规文件 `[ -f ] && [ ! -L ] && [ -r ]`，不依赖 `.git` 或 `scrum/` 存在、空仓也生效，而 `.git` 边界内的非符号链接 `scrum/ProductBacklog.md` 查根仅在 `commitments.sh` 的 `emit_commitments()` 执行：主插件 `commitments.sh` 作为唯一维护 `.fp` 承诺指纹文件的钩子，其 `SessionStart(compact)` 角色核对独立于 `.fp` 运行，**仅**在会话激活过 `ideo-scrum` 角色命令 `/ideo-scrum:master|developer|supporter` 或对应 `Skill` 时输出，不因 `scrum-kernel` / `sprint-kernel` / `wiki` 或写 `scrum/` 触发；伴生插件 `wiki-trigger.sh` **无** `.fp` 文件，其 `SessionStart(compact)` 仅在会话激活过 `ideo-scrum` 角色命令／`Skill`、调用过 `scrum-kernel` / `sprint-kernel` / `wiki` `Skill`、或通过 `Edit` / `Write` / `NotebookEdit` 写过 `scrum/` 路径时输出；两插件在非角色常规会话中均 100% 静默，且均强调须核对上下文中是否仍保留完整技能正文而非摘要或历史调用记录）零噪声唤起，同时按需暴露 `/second-opinion`（`/ideo-scrum-wiki:second-opinion`）与 `ideo-scrum-wiki:advisor`；在 CC `/plugin` 禁用 `ideo-scrum-wiki` 后，技能（`wiki`、`second-opinion`）、只读 `advisor` 子代理与钩子被宿主连根卸载，`/` 菜单、技能列表与子代理表 **100% 零残留**（仅保留 `IDEO_SCRUM_RULES=off` 供无头对照测试静默关闭）。
  - **DSH 端**：`dsh/index.js` 导出非 volatile 的 Schemastery `export const Config`（`rules: 'wiki' | 'memory' | 'off'`，默认 `'wiki'`）：启用时按 `< 8,192` UTF-16 码点安全分片注册 `wiki` 与按需 `second-opinion`（`second-opinion` 不进角色命令 turn-1 预载），并在不动静态 `cordis.patch.yml` 的前提下由 `ctx.inject(['loader', 'agentPresets'])` 从 `plugins/ideo-scrum-wiki/agents/advisor.md` 动态挂载纯 `Read` 只读 `advisor` 预设与子代理工具（`maxDepth: 1, modelSelection: true`）；设为 `'off'` 时触发重挂载真卸载，`wiki`、`second-opinion` 与 `advisor` 预设／工具物理零残留且角色 `toolMapping` 不残留 `advisor` 提示、`offRouting`/`offContextText` 明文禁调。主插件只读 `stakeholder` 则继续由 `cordis.patch.yml` 从 `plugins/ideo-scrum/agents/stakeholder.md` 静态单源挂载（`write: false, edit: false, maxDepth: 1`）。

### 1.3 无状态双模看板（常驻只读自刷服务 `scrum-board-server.py` 与离线快照 `scrum/ScrumBoard.html`）契约
- **常驻只读单/多轨实时自刷与离线静态快照双轨并存（`PBI-143`、`PBI-149`）**：
  1. **本地常驻实时模式（零 AI 介入主力形态）**：通过 `.claude/launch.json`（`scrum-board`）或 `python -I -X utf8 plugins/ideo-scrum/board/scrum-board-server.py --project .` 启动纯标准库本地只读服务（默认绑定 `127.0.0.1`、`--port`/`PORT` 默认 `8765`，仅接受 `GET`/`HEAD` 其余返 `405`，带 `Cache-Control: no-store` 与 `X-Content-Type-Options: nosniff`，仅开放 `/`、`/scrum/ScrumBoard.html`、`/api/board?since=<fp>` 与限定已校验轨道活跃日志的 `/log?track=&file=` 只读路由）；服务按与 `commitments.sh` 100% 同构的规则自动识别单根或 Monorepo 多 `<track>/scrum/` 轨道，单根 `.` 保舒展双栏排版，多轨（或单非根子轨）顶部渲染耦合态势总览条（并列各轨切片 `✓ d / t`、`Gate g/5`、`Waiting for PO` 与 `stale` 状态），前端按指纹增量无感就地重绘并完整保留当前选中轨道、`#hash`、`Now` 展开态与滚动位置；服务端内置按 `(track, log)` 粒度的 `WatcherSnapshotState`，遇编辑器 `0 B` 截断、未达 `## 3.` 半截流式落盘、缺 `Gate (How`/`## 4.` 闭合锚点或瞬态语法错误时保留上一有效快照并标 `stale: true`，绝不闪空或报 `500`。
  2. **离线静态单轨快照模式（`scrum/ScrumBoard.html`）**：共用同一份 `scrum-board-template.html`（纯 `textContent` 零 `innerHTML`，每个 `<` 转义为 `\u003c`），可通过 `--write-static` 或在需要纯离线文件快照时由零决策 `supporter`（无 `supporter` 时按需由轻量辅助，不打断 Master 施工期与非看板 `## 5. Test`）生成单根/`.` 轨道的 `scrum/ScrumBoard.html`；通过 `file://` 打开时**零 `fetch`、零定时器**，纯离线无外链；无论下游项目将其纳入 Git 跟踪还是本地忽略，均排除在 `.worktreeinclude` 外且严禁 Developer 在工作树内暂存或修改（整体视觉模板与图标重设计留 `PBI-124`）。
- **适配新架构的读取规则**：
  1. **活跃路径**：读取工作区及本地 `refs/heads/` 分支（完整 `%(refname)%09%(objectname)%00` + `ls-tree -z`）中的 `scrum/ProductBacklog.md`、`scrum/sprint-*/SprintBacklog.md`（带横杠的活跃冲刺夹）与 `scrum/ideo-*/IdeoBacklog.md`；**忽略常驻归档夹 `scrum/sprint/`**（同时向后兼容忽略老仓库的 `scrum/documents/`）。
  2. **机械逐字提取**：所有带 `★` 的承诺、PBI 标题／状态／尺寸、冲刺 `Now`、IDEO 顶部 `>` 行的 `Question / For / Now`（仅在顶层反引号外管道符配 ASCII 键名切分）必须脚本逐字提取，禁手打缩写。
  3. **兼容自由精化与轻量 `How`**：现行 `check.py` 与 `details/board.md` 对冲刺入选条目采用两级确定性抽取——扫描整个 `## 2. What`，**① 优先取首张含 `PBI` 列的合法表，② 无表时取显式 `Selected PBIs:` / `选中条目：` 行**（绝不强制 `§2.2` 画表，亦不拆自由 `Forecast:` 散文；至于从 `## 2.` 正文／Map 节点兜底捞 `PBI-xxx` 仅作后续 Wiki 演进可选方向，非当前 `check.py` 实现）；`## 3. How` 无旧 4 列工作项表时 `blocks` 合法置为 `[]`。

## 2. 无状态看板派生流转图（解耦自原 `flow-maps.md` 并校准）

```mermaid
flowchart TD
    LOGS["活日志真源（工作区优先 + 本地 refs/heads/ 分支）<br/>ProductBacklog.md · sprint-NN-*/SprintBacklog.md · ideo-*/IdeoBacklog.md<br/>（自动忽略常驻归档夹 scrum/sprint/）"] --> EXT["脚本机械逐字提取 ★ 字段<br/>（承诺 / ## 3 PBI / ## 2. What 入选条目 / 头部 Now & For）"]
    TPL["主插件 board/scrum-board-template.html"] -- "原样拷贝（一字不改 HTML/CSS/JS）" --> FILL["注入转义后的单行 board-data JSON（< 转 \\u003c）"]
    EXT --> FILL
    FILL --> OUT["scrum/ScrumBoard.html（纯离线只读视图，删后可随时重算）"]
    SU["Supporter（或按需查看时的轻量辅助，剥离自 Master 施工期）"] -. "在场同步或用户查看时按需触发" .-> EXT
```

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 |
| --- | --- |
| 官方指南有意偏离收敛为唯一 1 条 `only-po-human`，其余旧项删除或回归常规注意事项 | Sprint 36 PO 原话（`2026-12-12T13:00+08:00`） |
| 淘汰旧 `roles.md:23` 软开关说明，落地 CC `PostToolUse(Skill)` + DSH `Config` 物理真卸载 | Sprint 36 PO 原话（`2026-12-12T11:31–12:22+08:00`）、`PBI-125` |
| `SessionStart(compact)` 仅核可读非符号链接 `transcript_path`（主插件独立于 `.fp` 仅核角色、伴生插件无 `.fp` 核角色＋`scrum-kernel`/`sprint-kernel`/`wiki`＋`scrum/` 写工具，完整正文判据、非角色静默） | Sprint 44（`2026-12-22`、`PBI-134`、`c08ac25`） |
| 看板忽略新归档夹 `scrum/sprint/`（兼容旧 `scrum/documents/`），兼容 `## 2. What` 无固定表与轻量 `How` | Sprint 36 PO 原话（`2026-12-12T11:15 & 13:10+08:00`）、`details/board.md` |
| 剥离 Master 施工期与非看板 `## 5. Test` 刷看板负担收归 `Supporter`／按需查看，去除 `ScrumBoard.html` 必 `gitignored` 硬编码 | Sprint 48 PO 定调（`2026-12-24`、`fb-038`/`PBI-143`、`a495fd4`） |
| 落地本地 `127.0.0.1` 常驻只读单/多轨自动刷新服务 `scrum-board-server.py`（`WatcherSnapshotState` 防截断闪退）与双模 `scrum-board-template.html`（保离线 `file://` 零请求兼容） | Sprint 50 PO 拍板（`2026-12-24`、`fb-048`/`fb-006`/`PBI-149`） |
