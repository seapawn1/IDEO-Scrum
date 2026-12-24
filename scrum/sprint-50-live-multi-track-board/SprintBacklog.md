# Sprint Backlog — Sprint 50 (本地常驻看板自动刷新与单/多轨冲刺进度实时监测服务)

> Started: 2026-12-24 | Branch: sprint-50-live-multi-track-board | PO: SeaPawn | SM: Master (full delegation, 2026-12-24T16:13:03+08:00) | Dev: sprint-50-dev
> Now: 独立 ## 5. Test 三份证据台账已在终态产品提交 a277b5c 上全部核验通过，签发 Gate (Test → Close) 合入 main 收官并进入 v0.10.1 发布
> Waiting for PO: None（PO 已全权书面授权串联完成 Sprint 49、Sprint 50、发布 v0.10.1、清理分支推送远端并更新本机插件）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 看板常驻自刷与单多轨自适应：一键启动本地只读看板服务即可自动识别仓库内单条或多条 `scrum/` 轨道，在保持单轨舒展排版与离线静态页兼容的同时提供多轨耦合态势总览，并按文件与分支指纹实时无感刷新冲刺切片与门禁进度（遇非原子保存半截落盘自动护快照防闪退），照着就能零人工介入实时掌握全局冲刺进展。 |
| --- | --- |

> 背景（表外，不进承诺）：继 `Sprint 49` 封死正式 3 列 `## 3. How` 静态提取契约后，集中落地 `PBI-149`（整合 `fb-048` 本地 launcher 常驻服务与单/多 `scrum/` 自动识别监测、`fb-006` 服务端实时扫描无感刷新及 `fb-038` 单项目多 `scrum/` 扩容适配），彻底免除 Supporter 或 Master 人工生成看板的负担。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 编辑器非原子截断或流式写入引发看板闪空白或前端崩溃 | 当编辑器以 `0 B` 截断打开日志或写出未含闭合 `Gate`/章节锚点的半截文件时，常驻服务是否按轨道保留最近一次有效快照、标记 `stale` 待重读，且前端绝不闪空或抛未捕获异常？ |
| 多 `scrum/` 自动发现误扫测试夹具、worktree 或越界软链 | 在含 `.ideo-scrum-tracks` 权威清单或无清单自动发现的仓库中，服务是否精准排除 `fixtures/`、`node_modules/`、`.claude/worktrees/`、嵌套 `.git` 与越界软链/Junction，且单轨仓保持零多轨冗余控件的舒展排版、多轨仓清晰展示各轨耦合进度？ |
| 动态自刷逻辑破坏离线 `file://` 纯净度或 `board_check` 模板壳对等校验 | 共用同一份 `scrum-board-template.html` 时，离线 `file://` 打开静态 `ScrumBoard.html` 是否保持零网络请求（`0` `fetch`/`EventSource`）、零 `innerHTML` 且 100% 通过 `board_check check --project .`，而 `http://127.0.0.1` 服务模式下按指纹无感重绘并保持当前选中轨道与卡片 `#hash` 不跳动？ |
| 新增常驻服务脚本破坏双宿主打包白名单、只读安全边界或伴生 Wiki `6,144 B` 上限 | 服务脚本随 `plugins/ideo-scrum/board/` 分发并接入 `.claude/launch.json` 后，是否默认仅绑定 `127.0.0.1` 只读响应（拒绝非 `GET`/`HEAD` 与路径穿越）、零第三方依赖，且 `check_pack.mjs`、`check_dsh.mjs`、`wiki_lint.py`（全部节点 `<= 6,144 B` 纯 LF）、`check_docs.py` 与双插件 `claude plugin validate --strict` 全绿通过？ |

Gate (Why → What): 2026-12-24T18:08:00+08:00 — Master 依 PO 全权书面授权（2026-12-24T16:13:03+08:00）重读 `§1.1 Sprint Goal` 后签发进入 What，召唤 Developer 完成规模评估与边界盘点

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / 下游单轨或多轨项目开发者"]) --> S1["1. 通过 .claude/launch.json 或 CLI 一键启动本地只读看板服务 127.0.0.1 (PBI-149)"]
    S1 --> S2["2. 自动识别轨道拓扑：对齐 .ideo-scrum-tracks 与安全自动发现，排除夹具/worktree/软链 (PBI-149)"]
    S2 --> S3["3. 自适应渲染：单轨保持零冗余舒展排版，多轨顶部呈现全局各轨 Sprint 切片/Gate/Waiting 耦合总览与切换 (PBI-149)"]
    S3 --> S4["4. 实时无感监测：按工作区文件与本地 refs/heads 指纹增量刷新，保持当前轨道与卡片 #hash 不跳动 (PBI-149)"]
    S4 --> S5["5. 非原子落盘护航：遇 0 B 截断或未闭合 Gate 半截写入保留上一有效快照并标 stale，离线 file:// 保持零网络请求兼容 (PBI-149)"]
    S5 --> E(["6. 完全无需 Supporter 或 Master 介入，打开本地网页即实时掌握全部 Scrum 与冲刺进度"])
```

### 2.2 Refinement

- **选中条目与 Developer 复杂度规模评估（Selected PBIs: PBI-149）**：

| PBI | 复杂度规模（`Size`，由 Developer 评估） | 评估依据 |
| --- | :---: | --- |
| `PBI-149` | `L` | 跨运行态服务、双模前端模板、启动器配置、三处校验器与规约/双语文档的完整闭环：需新建零外部依赖的 `plugins/ideo-scrum/board/scrum-board-server.py`（含对齐 `commitments.sh` 的多轨发现、对齐 `check.py` 的 3 列 `How` 提取归属、`WatcherSnapshotState` 时域防闪退与 `127.0.0.1` 只读白名单路由）、升级 `scrum-board-template.html` 支持单/多轨自适应与指纹无感刷新且 100% 兼容 `file://` 离线与 `check.py --render` / `run_node_dom()` 契约。 |

- **验收与结果判据（Acceptance & Outcome Criteria，仅写增量可核约束）**：
  1. **AC-149-1（零依赖独立常驻服务与 Launcher 一键启动）**：在 `plugins/ideo-scrum/board/scrum-board-server.py` 交付纯 Python 3 标准库（`python -I -X utf8` 可在任意下游仓独立运行，不依赖本仓私有 `scripts/board_check/`，且全文含注释/标识符零 `\b(memory|wiki|rules-layer)\b` 反向引用）的本地常驻只读看板服务；默认绑定 `127.0.0.1`（读取 `--port` / `PORT` 环境变量，默认 `8765`，支持 `--once` / `--dump-json` 或 `--selftest` 供确定性测试）；仅允许 `GET`/`HEAD`（其余方法返 `405`），设置 `Cache-Control: no-store` 与 `X-Content-Type-Options: nosniff`，仅开放白名单路由（`/` 与 `/scrum/ScrumBoard.html` 渲染实时页、`/api/board` 返回带 `fingerprint` 的实时数据并支持 `?since=<fp>` 轻量未变响应、以及限定在已校验轨道 `scrum/` 内的安全只读日志查看路由，严拒任意仓文件目录遍历、`..`、反斜杠与越界软链）；更新 `.claude/launch.json` 的 `scrum-board` 指向该常驻服务。
  2. **AC-149-2（单/多 `scrum/` 自动识别与 `commitments.sh` 100% 轨道发现对齐）**：服务自动扫描传入 `--project` 仓库：若仓根存在 `.ideo-scrum-tracks` 则以其为权威清单（拦截软链/非法清单并显式报告告警，绝不静默退回单根）；无清单时按根 `.` + BFS（`max_depth=5, max_dirs=3000`，跳过 27 类测试/夹具/构建/隐藏目录段、全部软链/Windows Junction 与嵌套 `.git`/`.claude/worktrees/*`）发现全部合格 `<track>/scrum/`（含工作区与该轨关联本地 `refs/heads/` 活跃 `ProductBacklog.md`、`sprint-*/SprintBacklog.md`、`ideo-*/IdeoBacklog.md`）；提取规则与 `Sprint 49` 加固后的 3 列 `## 3. How`、已知 PBI ID + `_` 边界归属、5 道 Sprint/IDEO `Gate` 完全一致。
  3. **AC-149-3（`WatcherSnapshotState` 非原子写入防闪退保护）**：实现按轨道与日志粒度的有效快照状态机（落地并泛化 `scrum/ideo-how-table/prototype/how_parser_proto.py` 的 `WatcherSnapshotState`）：当活跃日志文件处于编辑器 `0 B`/纯空白截断帧，或 `SprintBacklog.md` 尚未写出 `## 3. How` 之后的闭合锚点（`Gate (How` / `## 4.`），或在已有历史有效快照时遭遇瞬态半截语法错误，服务保留最近一次有效快照、在轨道状态上标记 `stale: true` 与原因摘要待后续重读恢复，绝不清空已渲染切片或令接口报 `500`。
  4. **AC-149-4（双模 `scrum-board-template.html`：单轨舒展、多轨耦合总览、无感自刷与离线 `file://` 纯净度）**：在同一份 `plugins/ideo-scrum/board/scrum-board-template.html`（严禁 `innerHTML`、严禁 `\b(memory|wiki|rules-layer)\b`、保留 `.panel { min-width: 0 }` 与精确 `class="card"` / `pbi` / `node sprint` / `ideo-pill` 计数契约及 `run_node_dom()` 最小 Mock 兼容）中：① 单根单轨或静态 `file://` 打开 `scrum/ScrumBoard.html` 时保持现行舒展双栏排版、零多轨冗余栏且**零网络请求与定时器**（仅在 `D.live === true` 且 `http:`/`https:` 且存在 `window.fetch` 时启用实时指纹轮询/刷新）；② 发现多条轨道（或单非根子产品轨道）时，顶部自动展示多轨耦合态势总览条/矩阵（直观并列各轨名称/路径、活跃 Sprint 切片进度 `✓ d / t`、`Gate g/5`、`Waiting for PO` 提醒与 `stale` 标记），支持一键切换当前检视轨道，且自动刷新重绘时完整保留当前选中轨道、当前卡片 `#hash` 与滚动位置。
  5. **AC-149-5（打包/校验门禁、伴生 Wiki 与公开双语文档同步及已落地原型退役）**：更新 `scripts/check_pack.mjs`（`REQUIRED_EXACT_PATHS` 与 `--selftest` 纳入 `scrum-board-server.py`）、`scripts/check_dsh.mjs`（`moved.board` 与 `decoupledFiles` 纳入 `scrum-board-server.py`）与 `scripts/board_check/check.py`（增补常驻服务单/多轨发现、`WatcherSnapshotState` 截断护航、HTTP 只读安全路由与双模模板渲染回归自测）；同步更新 `raws/{07,10,12}-*.md`（均保持 `updated_at: "2026-12-24"` 零时间倒挂）与 `raws/_log.md`、伴生 Wiki（`stateless-board.md`、`supporter-relay.md` 等全部 `<= 6,144 B` 纯 LF）、中英 `README*.md`、`docs/quick-start*.md`、`docs/glossary.md`（保持 `check_docs.py` 双语结构对等）；由于 `how-table` 原型（3 列解析 + `WatcherSnapshotState`）已全部转化为正式产品代码，在本冲刺收官时按 `sprint-close-and-retro.md` 一并退役清理 `scrum/ideo-how-table/`。
  - **Outcome Criteria**：PO 在单轨仓或多 `scrum/` Monorepo 中通过 preview / launcher 打开看板后，推进冲刺改写 `SprintBacklog.md`（打勾 `✓`、签 `Gate`、改 `Now`）无需呼叫 Supporter 或 Master，页面在秒级内无感更新且编辑器保存瞬间绝不闪屏。

- **范围外硬边界（Out of Scope）**：
  - 不涉及 `PBI-124` 的整体视觉风格重做（Claude Design）、`plugins/ideo-scrum/icon.png` 图标重设计或 `fb-030` DSH 原生 Cordis UI 插件重构；
  - 不改动 `plugins/ideo-scrum/hooks/commitments.sh`、`plugins/ideo-scrum-wiki/hooks/wiki-trigger.sh`、`dsh/*`、`cordis.patch.yml`、三份纯骨架 Markdown 模板、d.school/SGEP 原典摘录、版本号清单及工作树内 `scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`（施工期严守 `0 B` diff）。

- **本冲刺聚焦的 `§1.3` DoD 护栏与冻结的 `## 5. Test` 验证判据（`tests-criteria-first`）**：
  1. **确定性门禁与 HTTP/多轨自测**：7 项云端 CI 同构命令 + 双插件及市场根 `claude plugin validate --strict` + `scrum-board-server.py --selftest` + `board_check check --project .`（全部 `exit 0`）；验证测试条数只增不减且植错必红。
  2. **独立异构只读深审（`reviewer-required`）**：在冻结的产品提交 SHA 上运行单遍只读 `codex exec -s read-only`（`%TEMP%` `stdin` 自足包，零锁仓），重点审计路径穿越/软链逃逸、`127.0.0.1` 只读方法限制、`WatcherSnapshotState` 竞态、多轨发现一致性与 DOM 零 `innerHTML` 安全。
  3. **双档 Stakeholder 验收（含实机预览与第二档 `%TEMP%` 沙盒实跑）**：
     - Master 实机 HTTP 验证：启动本地常驻服务，实测 `/`、`/api/board`、非法 `POST`（`405`）、路径穿越拦截（`403`/`404`）与前端控制台零报错；
     - 第二档 `%TEMP%` 隔离沙盒亲手实跑（`veteran-user`）：在 `%TEMP%` 一次性隔离沙盒内构造「单轨项目」与「含 `.ideo-scrum-tracks` / 自动发现 + `fixtures/` 干扰项的多 `scrum/` Monorepo」两套真实夹具，亲手启动 `scrum-board-server.py`，实测实时打勾 `✓` 无感刷新、`0 B` 截断与未闭合 `Gate` 半截写入时 `stale: true` 保快照不闪退、以及离线静态 `ScrumBoard.html` 零网络请求与 `board_check` 兼容（严守真实仓 `0 B` diff 并在退出前删净沙盒）。

Gate (What → How): 2026-12-24T18:13:00+08:00 — Master 依 PO 全权书面授权重读 `§1.1 Sprint Goal` 后签发进入 How；`§2.1 Map`、`§2.2` `PBI-149`（`Size: L`）AC 与 `## 5. Test` 冻结判据已锁定，当前除 `SprintBacklog.md` 外全仓保持 `0 B` diff

## 3. How

| Done | Slice | Actionable Plan |
| :---: | --- | --- |
| ✓ | 单/多轨发现与提取引擎 (PBI-149) | 在 `plugins/ideo-scrum/board/scrum-board-server.py` 实现零第三方依赖的轨道拓扑扫描（100% 对齐 `.ideo-scrum-tracks` 清单与 5 层/3000 目录 BFS 排除规则）及工作区加本轨 `refs/heads/` 活跃日志提取（对齐 3 列 `How`、已知 PBI 归属、5 道 Gate 与 `§2.2` 骨干路线确定性抽提）。 |
| ✓ | 非原子保存快照护航与增量指纹 (PBI-149) | 为常驻服务接入按 `(track, log)` 粒度的 `WatcherSnapshotState` 状态机与轻量元数据指纹缓存，遇 `0 B` 截断、缺 `Gate (How`/`## 4.` 闭合锚点或瞬态半截语法错误时保留最近有效快照并标 `stale: true` 与原因摘要。 |
| ✓ | `127.0.0.1` 只读白名单服务与启动器接入 (PBI-149) | 完成默认绑定 `127.0.0.1` 的 HTTP 只读路由（仅放行 `GET`/`HEAD` 否则返 `405`，配 `no-store`、`nosniff`、`/api/board?since=<fp>` 与防穿越/软链的 `/log` 只读查看路由）及 `--dump-json`/`--write-static`/`--selftest` CLI，并更新 `.claude/launch.json`。 |
| ✓ | 双模看板模板多轨耦合总览与无感自刷 (PBI-149) | 升级 `plugins/ideo-scrum/board/scrum-board-template.html`（零 `innerHTML`、零规约层词耦合），在离线 `file://` 与单根单轨下保持零网络请求与原舒展双栏排版，在多轨或非根子轨顶部渲染耦合态势总览条并在 HTTP 模式下按指纹就地重绘且保留选中轨道、`#hash` 与滚动位置。 |
| ✓ | 双端打包与看板回归门禁加固 (PBI-149) | 将 `scrum-board-server.py` 纳入 `plugins/ideo-scrum/skills/scrum-kernel/SKILL.md` 目录索引、`scripts/check_pack.mjs` 与 `scripts/check_dsh.mjs` 解耦/可达白名单，并在 `scripts/board_check/check.py` 增补多轨发现、截断护航、只读路由拦截与双模 DOM 回归自测。 |
| ✓ | 活跃原料、伴生 Wiki 字节预算收口与双语文档同步 (PBI-149) | 就地更新 `raws/{07,10,12}-*.md`（保 `updated_at: "2026-12-24"` 零倒挂）与 `raws/_log.md`，在 `<= 6,144 B` 纯 LF 预算内无损同步伴生 Wiki 看板/秘书节点及中英 `README*.md`、`docs/quick-start*.md`、`docs/glossary.md`（及成对 `docs/maintaining*.md`）。 |

- **核心架构与安全微决策（Architecture & Safety Micro-Decisions）**：
  1. **零依赖独立常驻服务与只读安全路由（`plugins/ideo-scrum/board/scrum-board-server.py`）**：纯 Python 3 标准库实现（`python -I -X utf8` 可在无 `scripts/board_check/` 的任意下游仓独立启动），全文（含注释、文档串、标识符与提示文本）严守**零** `\b(memory|wiki|rules-layer)\b` 匹配以通过 `check_dsh.mjs` 解耦断言；默认绑定 `127.0.0.1`（读取 `--port` / `PORT` 环境变量，默认 `8765`，支持 `--port 0`、`--project`、`--dump-json`/`--once`、`--write-static [<out.html>]` 与 `--selftest`）；仅允许 `GET`/`HEAD`（其余方法一律返 `405` + `Allow: GET, HEAD`），强制响应 `Cache-Control: no-store` 与 `X-Content-Type-Options: nosniff`；严格白名单路由仅开放 `/` 与 `/scrum/ScrumBoard.html`（注入带 `live: true`、`fingerprint`、`tracks` 及首轨顶层兼容字段的实时 HTML，`<` 统一转义为 `\u003c`）、`/api/board`（支持 `?since=<fp>` 未变时返 `{unchanged: true, fingerprint}` 轻量 JSON）、以及限定在已校验轨道 `<track>/scrum/` 活跃日志集合（仅限 `ProductBacklog.md`、`sprint-<id>/SprintBacklog.md`、`ideo-<id>/IdeoBacklog.md`）内的只读纯文本路由 `/log?track=<track>&file=<rel>`（兼容单根 `/scrum/<active-log>` 只读别名），严拒 `..`、反斜杠、编码穿越、符号链接/Windows Junction 及任意非白名单仓文件（返 `403`/`404`）。
  2. **与 `commitments.sh` 100% 同构的轨道发现与双源提取**：完整对齐 `commitments.sh`（1047–1360 行）判定谓词——仓根存在 `.ideo-scrum-tracks` 时以其为唯一权威清单（若清单为软链/非普通可读文件或有效轨道数为 `0`，标记 `manifest.state = "invalid"` 并显式透出告警原因，绝不静默退回单根 `.`；显式清单项允许默认排除目录段名）；无清单时按根 `.` 优先 + 逐层确定性 BFS（`max_depth = 5, max_dirs = 3000`，跳过全部 27 类测试/夹具/构建/隐藏目录段，拦截符号链接与 Windows Junction 并放行普通云盘重解析点，绝不跨越任何形态的嵌套 `.git` 以天然隔离 `.claude/worktrees/*` 与 submodule，超限或第 5 层存在未探查非排除子目录时置 `scanComplete: false`）；每条合格轨道按工作区优先 + 剥离继承 `GIT_*` 环境变量后的本轨本地 `refs/heads/`（`%(refname)%09%(objectname)%00` + `ls-tree -z`）发现活跃日志，3 列 `How`、已知 PBI + `_` 词边界归属与 5 道 Sprint/IDEO `Gate` 解析与 `Sprint 49` `board_check` 完全一致，并从 `§2.2` `flowchart TD` 确定性清洗序号与括号抽提合规 `product.map`。
  3. **按 `(track, log)` 粒度的 `WatcherSnapshotState` 非原子写入护航**：泛化落地 `how_parser_proto.py` 状态机——当工作区活跃日志处于编辑器 `0 B`/纯空白截断帧，或 `SprintBacklog.md` 已进入 `## 3.` 却缺失闭合锚点（`Gate (How` / `## 4.`），或在已有有效历史快照的前提下遭遇半截写入引发的瞬态解析错误，状态机保留该日志/轨道的最近一次有效快照，在日志与轨道对象标记 `stale: true` 及 `staleReason`（纳入 `fingerprint` 供前端温和提示），绝不闪空切片或抛 HTTP `500`，待下一帧完整保存后自动恢复 `stale: false`；结合文件 `(mtime_ns, size)` 与 `.git` 引用指纹快筛，无变更轮询零 `git` 子进程开销。
  4. **双模 `scrum-board-template.html` 多轨耦合条、离线零请求与就地无感重绘**：保持 `main#app > section#ov + section#cards` 结构、`.panel { min-width: 0 }`、纯 DOM API（零 `innerHTML`）与零规约层词耦合；多轨（`tracks.length > 1`）或单非根子轨（`tracks[0].track !== '.'`）时在 `#app` 顶部动态挂载 `grid-column: 1 / -1` 多轨耦合态势总览条，使用独立类名（`track-bar`、`track-item`、`track-stat`、`stale-badge`、`live-badge`，绝不污染 `render_counts()` 与 `run_node_dom()` 受检的 `card` / `pbi` / `node sprint` / `ideo-pill` 精确计数）并列展示各轨名称/路径、活跃 Sprint `✓ d / t`、`Gate g/5`、`Waiting for PO` 与 `stale` 标记；单根 `.` 轨道与离线静态 `ScrumBoard.html` 不渲染多轨条、兼容 `run_node_dom()` 最小 Mock（不强假设 `insertBefore`）；实时轮询严格门控于 `D && D.live === true && typeof location !== 'undefined' && /^https?:$/i.test(location.protocol || '') && typeof window !== 'undefined' && typeof window.fetch === 'function'`，保证 `file://` 与 `run_node_dom()` **零 `fetch`、零定时器**；指纹变化就地重绘时完整保留当前选中轨道、`#hash` 卡片路由、PBI 高亮、`Now` `<details>` 展开态与滚动位置。
  5. **内核可达性、Wiki `6,144 B` 字节预算与工作树 `ScrumBoard.html` `0 B` 校验策略**：为满足 `check_dsh.mjs:504-508` 核心 `SKILL.md` 对 `moved.board` 全文件的导航可达断言，在 `plugins/ideo-scrum/skills/scrum-kernel/SKILL.md` 的 `Reference Catalog` 补入 `../../board/scrum-board-server.py`（纯方法论中性描述，零规约层词）；对贴顶的 `artifacts/board-extraction.md`（现 `6,122 B`）与 `artifacts/stateless-board.md`（现 `5,980 B`）做无损字面紧缩（完整保留全部规则、`[RAW-*]` 尾标与 `(was ... until YYYY-MM-DD)` 退休日标记，全员 `<= 6,144 B` 纯 LF 且 `SKILL.md < 7,200 cp`），`raws/{07,10,12}-*.md` 保持 `updated_at: "2026-12-24"` 零倒挂；因工作树内已追踪的旧快照 `scrum/ScrumBoard.html` 在施工期严守 `0 B` diff，静态页核验以 `scrum-board-server.py --project . --write-static <temp.html>` 输出至仓外 `%TEMP%` 后运行 `board_check check --project . --page <temp.html> --render` 验证 `exit 0`；`scrum/ideo-how-table/` 原型在 `## 4. Increment` 保持 `0 B` 未触碰供 `## 5. Test` 对照，留待 `Gate (Test → Close)` 后收官 Review 一并退役清理。

- **文件读写边界锁定（File Bounds Lock）**：
  - **可写白名单（Writable Whitelist，仅在 `Gate (How → Increment)` 签发后允许修改）**：
    - 冲刺日志：`scrum/sprint-50-live-multi-track-board/SprintBacklog.md`（`Now`、`## 3. How` 首列 `✓` 与 `## 4. Increment`，严禁触碰 `## 5. Test`）
    - 主插件看板与内核目录索引：`plugins/ideo-scrum/board/scrum-board-server.py`（新建）、`plugins/ideo-scrum/board/scrum-board-template.html`、`plugins/ideo-scrum/skills/scrum-kernel/SKILL.md`（仅 `Reference Catalog` 登记 `../../board/scrum-board-server.py`）
    - 启动器与校验门禁脚本：`.claude/launch.json`、`scripts/board_check/check.py`、`scripts/check_pack.mjs`、`scripts/check_dsh.mjs`
    - 活跃原料与维护日志：`raws/07-board-departures-and-dual-host-boundary.md`、`raws/10-product-log-chunking-and-board-sync.md`、`raws/12-monorepo-track-isolation.md`、`raws/_log.md`
    - 伴生 Wiki 节点（全部 `<= 6,144 B` 纯 LF）：`plugins/ideo-scrum-wiki/skills/wiki/SKILL.md`、`plugins/ideo-scrum-wiki/skills/wiki/_index.md`、`plugins/ideo-scrum-wiki/skills/wiki/artifacts/stateless-board.md`、`plugins/ideo-scrum-wiki/skills/wiki/artifacts/board-extraction.md`、`plugins/ideo-scrum-wiki/skills/wiki/artifacts/scrum-workspace.md`、`plugins/ideo-scrum-wiki/skills/wiki/roles/supporter-relay.md`、`plugins/ideo-scrum-wiki/skills/wiki/workflows/sprint-close-and-retro.md`
    - 公开双语文档（保 `check_docs.py` 结构对等）：`README.md`、`README.zh-CN.md`、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`、`docs/glossary.md`、`docs/maintaining.md`、`docs/maintaining.zh-CN.md`
  - **只读 `0 B` 保护边界（Read-Only `0 B` Protection）**：
    - `plugins/ideo-scrum/hooks/*`、`plugins/ideo-scrum-wiki/hooks/*`、`dsh/*`、`cordis.patch.yml`
    - `package.json`、`plugins/*/.claude-plugin/plugin.json`、`.claude-plugin/marketplace.json`、`CHANGELOG.md`、`AGENTS.md`、`CLAUDE.md`
    - `plugins/ideo-scrum/template/*`、`plugins/ideo-scrum/commands/*`、`plugins/ideo-scrum/agents/stakeholder.md`、`plugins/ideo-scrum/icon.png` 及全部 d.school / SG2020 / SGEP 原典摘录
    - `raws/{01..06,08,09,11}-*.md`、`raws/_schema.md`、`raws/README.md`
    - 工作树内 `scrum/ProductBacklog.md`、`scrum/ScrumBoard.html` 与 `scrum/ideo-how-table/**`（`ideo-how-table` 留待 `Gate (Test → Close)` 后在收官 Review 一并退役删除）

Gate (How → Increment): 2026-12-24T18:20:00+08:00 — Master 依 PO 全权书面授权重读 `§1.1 Sprint Goal` 后签发放行施工；Git 与文件边界锁：仅限在分支 `sprint-50-live-multi-track-board` 按路径逐文件 `git add` 提交上方可写白名单内的产品/脚本/原料/规约/文档文件（产品提交与 `SprintBacklog.md` 日志提交严格分离，施工完成后在 `## 3. How` 首列 `Done` 填 `✓`），硬只读列表（含 `commitments.sh`、`wiki-trigger.sh`、`dsh/*`、`cordis.patch.yml`、三份 Markdown 模板、`icon.png`、d.school/SG2020/SGEP 原典摘录、版本号清单、`AGENTS.md` 及工作树内 `scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`、`scrum/ideo-how-table/**`）严守 `0 B` diff；严禁 Developer 执行 `git push`、`git tag`、`merge` 或派 `Test` 子代理，完工提交后硬停在 `Gate (Increment → Test): Pending` 且保持 `## 5. Test` 完全留空

## 4. Increment

### 4.1 PO 全权书面交接原话留痕（`written handover`）

- **`2026-12-24T16:09+08:00`（PO 原话）**：`"合回 main 开冲刺 / 而且，我发现fb06和48有点像，可能我们之前已经有类似的PBI了，那你就看着弄好吧。反正这回你要解决两个冲刺，一个how这一个，另一个就是48这个线，两个冲刺。"`
- **`2026-12-24T16:13:03+08:00`（PO 原话）**：`"现在我全权授权给你，你帮我处理掉所有内容，最后升级一个版本号，0.10.1吧。然后注意，全部做完时候，应该处理掉所有分支，历史的旧分支也应该删除，只留main分支即可，远端也是一样，最后全部做完应该推送到远端，并且更新本机插件。"`

### 4.2 产品交付摘要（提交 `426f3a3`）

- **产品提交 SHA**：`426f3a3`（`426f3a39bbbeb264c8f3c0ba8caedc589f3b0b4a`，严格按单文件路径逐个 `git add` 暂存可写白名单内 24 个文件，与本冲刺日志提交物理分离；全部硬只读保护文件——含 `plugins/ideo-scrum/hooks/commitments.sh`、`plugins/ideo-scrum-wiki/hooks/wiki-trigger.sh`、`dsh/*`、`cordis.patch.yml`、三份 Markdown 模板、`icon.png`、d.school/SG2020/SGEP 原典摘录、版本号清单、`AGENTS.md` 及工作树内 `scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`、`scrum/ideo-how-table/**`——均保持 `0 B` diff）。
- **切片 1（`PBI-149` · 单/多轨发现与提取引擎）**：在 `plugins/ideo-scrum/board/scrum-board-server.py` 交付零第三方依赖、纯 Python 3 标准库实现（`python -I -X utf8` 可在无 `scripts/board_check/` 的任意下游仓库独立运行，全文含注释/标识符零 `\b(?:memory|wiki|rules-layer)\b` 匹配）：100% 对齐 `commitments.sh` 轨道发现谓词（`.ideo-scrum-tracks` 权威清单拦截软链/非法清单并显式透出 `manifest.warning`、绝不静默退回单根 `.`；无清单时按根 `.` + 5 层/3000 目录确定性 BFS，跳过全部 27 类排除目录段、符号链接/Windows Junction 与嵌套 `.git`/`.claude/worktrees/*`），按工作区优先 + 剥离继承 `GIT_*` 后的本轨 `refs/heads/`（完整 `refname` + 40 位 SHA + `ls-tree -z`）提取活跃日志，100% 对齐 `Sprint 49` 加固的 3 列 `| Done | Slice | Actionable Plan |`、已知 `ProductBacklog.md ## 3` PBI ID + `_` 词边界归属、5 道 Sprint/IDEO `Gate` 与 `§2.2` `flowchart TD` 确定性 `product.map` 抽提。
- **切片 2（`PBI-149` · 非原子保存快照护航与增量指纹）**：泛化落地按 `(track, log)` 粒度的线程安全 `WatcherSnapshotState` 状态机与工作区 `(mtime_ns, size)` + `.git` 引用元数据快筛缓存（无变更轮询零 `git` 子进程开销）：当活跃日志遭遇编辑器 `0 B`/纯空白截断、不完整 UTF-8 字节流、`## 3.` 前流式截断、`SprintBacklog.md` 写出 `## 3.` 却尚未写出 `Gate (How`/`## 4.` 闭合锚点、或在已有历史有效快照时遭遇瞬态半截语法错误，服务保留最近一次有效快照并在日志/轨道标记 `stale: true` 与 `staleReason`，绝不清空已渲染切片或抛 HTTP `500`，待下一帧完整落盘后自动恢复 `stale: false`。
- **切片 3（`PBI-149` · `127.0.0.1` 只读白名单服务与启动器接入）**：默认绑定 `127.0.0.1`（读取 `--port` / `PORT` 环境变量，默认 `8765`，支持 `--port 0`、`--project`、`--track`、`--dump-json`/`--once`、`--write-static` 与 `--selftest`）；仅允许 `GET`/`HEAD`（其余方法一律返 `405` + `Allow: GET, HEAD`），强制输出 `Cache-Control: no-store` 与 `X-Content-Type-Options: nosniff`；白名单路由仅开放 `/` 与 `/scrum/ScrumBoard.html`、`/api/board`（支持 `?since=<fp>` 未变轻量响应）及限定在已发现轨道活跃日志集合内的 `/log?track=<track>&file=<rel>`（兼容单根 `/scrum/<active-log>` 只读别名），严拒 `..`、反斜杠、编码穿越、软链/Junction 与非白名单仓文件（返 `403`/`404`）；同步将 `.claude/launch.json` 的 `scrum-board` 切换至 `scrum-board-server.py`。
- **切片 4（`PBI-149` · 双模看板模板多轨耦合总览与无感自刷）**：升级 `plugins/ideo-scrum/board/scrum-board-template.html`（零 `innerHTML`、零规约层词耦合、保留 `.panel { min-width: 0 }` 与精确 `class="card"` / `pbi` / `node sprint` / `ideo-pill` 计数契约）：离线 `file://` 与 `run_node_dom()` 严格保持**零 `fetch`、零定时器**；单根 `.` 轨道隐藏 `#tracks` 保持原舒展双栏排版；多轨、单非根子轨或非法 `.ideo-scrum-tracks` 时在顶部挂载 `grid-column: 1 / -1` 多轨耦合态势总览条（直观并列各轨名称/路径、活跃 Sprint `✓ d / t`、`Gate g/5`、`Waiting` 与 `stale` 胶囊，支持一键切轨）；HTTP 实时模式下按指纹就地重绘并同步重排 `layout()` 后恢复 `(scrollX, scrollY)`，完整保留当前选中轨道、`#hash` 卡片路由、PBI 高亮与 `Now` `<details>` 展开态。
- **切片 5（`PBI-149` · 双端打包与看板回归门禁加固）**：在 `plugins/ideo-scrum/skills/scrum-kernel/SKILL.md` `Reference Catalog` 补入 `../../board/scrum-board-server.py`（纯方法论中性描述，零规约层词）；在 `scripts/check_pack.mjs`（`REQUIRED_EXACT_PATHS` 与 `--selftest` 第 28 例）和 `scripts/check_dsh.mjs`（`moved.board` 与 `decoupledFiles`）纳入 `scrum-board-server.py`；扩展 `scripts/board_check/check.py` `run_node_dom()` 支持 `protocol`/`search`/`click_track`/`fetchCalls`/`timerCalls`/`trackBtns`/`stalePills`，并新增 `8l` 节 9 项回归自测（总计 `229` 例）。
- **切片 6（`PBI-149` · 活跃原料、伴生 Wiki 字节预算收口与双语文档同步）**：就地更新 `raws/{07,10,12}-*.md`（均保持 `updated_at: "2026-12-24"` 零时间倒挂）与 `raws/_log.md`，无损更新 6 份伴生 Wiki 文件（连同白名单内复核的 `workflows/sprint-close-and-retro.md` 全员 `<= 6,144 B` 纯 LF，零规则删减、零 `[RAW-*]` 尾标或 `(was ... until YYYY-MM-DD)` 退休日标记丢失），并成对同步 `README.md`、`README.zh-CN.md`、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`、`docs/maintaining.md`、`docs/maintaining.zh-CN.md` 与 `docs/glossary.md`。伴生 Wiki 节点体积与码点数如下：

| 伴生 Wiki 文件 | 字节数（上限 `6,144 B`） | 码点数（`SKILL.md < 7,200 cp`） | 行尾 |
| --- | :---: | :---: | :---: |
| `plugins/ideo-scrum-wiki/skills/wiki/SKILL.md` | `4,773 B` | `4,771 cp`（单分片） | LF |
| `plugins/ideo-scrum-wiki/skills/wiki/_index.md` | `5,506 B` | `5,438 cp` | LF |
| `plugins/ideo-scrum-wiki/skills/wiki/artifacts/stateless-board.md` | `6,036 B` | `6,022 cp` | LF |
| `plugins/ideo-scrum-wiki/skills/wiki/artifacts/board-extraction.md` | `6,136 B` | `6,002 cp` | LF |
| `plugins/ideo-scrum-wiki/skills/wiki/artifacts/scrum-workspace.md` | `6,094 B` | `6,072 cp` | LF |
| `plugins/ideo-scrum-wiki/skills/wiki/roles/supporter-relay.md` | `5,334 B` | `5,314 cp` | LF |
| `plugins/ideo-scrum-wiki/skills/wiki/workflows/sprint-close-and-retro.md`（未改动复核） | `6,080 B` | `6,067 cp` | LF |

### 4.3 开发者自检结果（仅属第 4 章施工自检，不替代 `## 5. Test` 独立验收）

- `python -B -I -X utf8 plugins/ideo-scrum/board/scrum-board-server.py --selftest`：`selftest: "ok"`，`33 / 33` 通过（覆盖零规约层词耦合、纯 LF 注入、单/多轨 BFS 与 `.ideo-scrum-tracks` 非法清单零静默回退、Windows Junction/软链拦截、`WatcherSnapshotState` `0 B`/`## 3.` 前/未闭合 `How` 锚点/瞬态语法错误快照护航与恢复、跨轨 `refs/heads/` 提取、以及 `127.0.0.1` 实机 `GET`/`HEAD`、`POST -> 405` 与路径穿越 `403`/`404` 拦截）。
- 外部 `%TEMP%` 静态导出与无头 DOM 校验（保工作树 `scrum/ScrumBoard.html` `0 B` diff）：`scrum-board-server.py --project . --write-static <temp.html>` + `board_check/check.py check --project . --page <temp.html> --render` 返回 `ok: true, errors: [], warnings: [], render: {pbi: 7, nodes: 1, ideo_pills: 1, fail: false, cards: 3}`（临时文件已删净）。
- `python -B -I -X utf8 scripts/board_check/check.py selftest`：`selftest: "ok"`，`229 / 229` 通过；`read_project(Path('.'))` 对打勾后 `SprintBacklog.md` 实测 `0` `security_errors`、`0` `format_errors`、`0` `warnings`，精确提取 `6 / 6` 条 `done == True` 切片。
- `node --test scripts/check_dsh.mjs`：`70 / 70` 通过，`0` 失败。
- `node scripts/check_pack.mjs` & `node scripts/check_pack.mjs --selftest`：`ok: true`（`entryCount: 114, skillReferenceFiles: 4, wikiTopicNodes: 27, errors: []`），`--selftest` `28 / 28` 通过。
- `python -B -I -X utf8 scripts/wiki_lint.py check`、`--selftest` 与外部 `%TEMP%` `prepare-corpus`：`check` `ok: true`（`27` 个主题节点、`0` 错误）、`--selftest` `147 / 147` `PASSED`、外部临时目录 `prepare-corpus` `ok: true`（`44` 文档 / `12` 份 `01_l1_*` 按 `01..12` 严格升序零时间倒挂，临时目录已删净）。
- `python -B -I -X utf8 scripts/check_docs.py` & `--selftest`：`7` 份双语公开文档、`248` 条链接、`0` 错误；`--selftest` `19 / 19` 通过。
- `claude plugin validate --strict`（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki` 与 `.`）：`3 / 3` 全部 `Validation passed`。

### 4.4 Test 定向微整改记录（提交 `a277b5c`，保持 `Gate (Increment → Test)` 与 `## 5. Test` 100% 未触碰）

- **微整改产品提交 SHA**：`a277b5c`（`a277b5c387005fdc8295fe9ef6e54ecefdcc8e67`，按单文件路径逐个 `git add` 暂存白名单内 10 个文件，与本日志提交物理分离；全部硬只读保护文件保持 `0 B` diff）。
- **`R-01`（`scrum-board-server.py` · `H1` 空选定集格式化参数补齐 & `M5` 空 `ProductBacklog.md` 权威空集校验）**：补齐 `attribute_slices_to_pbis` 空 `selected_pbis` 分支缺失的第 3 个参数 `title`；当 `ProductBacklog.md` 合法解析为 `0` 条目时向 `attribute_slices_to_pbis` 传入权威空集合 `set()`（不再退化为 `None`），并同步 `id_universe | selected_set` 前缀收集，确保零条目产品日志依然严格拒绝幽灵选定/引用 PBI。
- **`R-02`（`scrum-board-server.py` · `H2` 分支单根前置入 `fs_tok`、`M1` 内容 `sha256` 摘要、`M2`/`M4` 瞬态 Git/FS 容错 & 非法清单去重）**：在计算 `_workspace_fs_token` 前先完成含分支单根 `.` 回退在内的有效 `tracks_list` 判定，并将工作区活跃 `scrum/**/*.md` 的 `sha256` 内容摘要纳入 `fs_tok`（消除同尺寸/保 `mtime` 修改及分支单根 PB 下工作区冲刺编辑的漏刷）；新增 `git_raw_checked`/`git_text_checked` 严禁将 `rc != 0` 的瞬态 `git` 失败缓存为空分支/空树/`None` blob，在 `os.listdir`/目录扫描或 `git` 瞬态失败时将既有有效 watcher 保活为 `stale: true` 而不误删 `last_good`（同时对 `POST`/`PUT`/`DELETE` 小请求体先有界排空再回 `405` 消除 Windows Winsock `RST`，并对非法 `.ideo-scrum-tracks` 的顶层 `warnings` 与 `errors` 去重）。
- **`R-03`（`scrum-board-server.py` · `H3` 非围栏有序闭合锚点 & `M3` 产品/IDEO 半截落盘快照保护）**：`SprintBacklog.md` 闭合锚点（`Gate (How` / `## 4.`）改为通过 `iter_unfenced()` 仅在非围栏 `## 3. How` 标题行**严格之后**匹配（杜绝前文 ```` ```markdown ```` 围栏示例伪造闭合锚点）；为 `ProductBacklog.md` 增补 `§1.1`/`§1.2` 承诺表未闭合、缺非围栏 `## 3` 及 `last_good` 有条目时在 `## 3` 标题后截断为空/半截卡片标题的 `stale` 护航，为 `IdeoBacklog.md` 增补 `last_good` 存在时仅写头部缺非围栏 `## ` 模式体或截断丢失末尾 `Test` 模式 `Gate (` 闭合行的 `stale` 护航。
- **`R-04`（`scrum-board-server.py` · `L1`/`H4`/`M6` `--write-static [OUT]` 安全与易用性加固）**：`--write-static` 升级为 `nargs="?", const=""`（省略路径默认写入 `<project>[/<track>]/scrum/ScrumBoard.html` 并立即退出）；未传 `--track`（默认 `.`）而仓根 `.` 非合格轨道（如仅含子轨的 Monorepo 或非法 `.ideo-scrum-tracks`）时返回非零退出码并提示显式传 `--track <subpath>` 与输出路径，绝不静默拿子轨覆写根 `scrum/ScrumBoard.html`；目标轨道或任一日志处于 `stale: true` 或含错误时严拒写出半截静态快照。
- **`R-05`（`scrum-board-template.html` & `scripts/board_check/check.py` · `M7`..`M10` & `L3`）**：单根面板隐藏多轨条但存在 `scanComplete === false` 或清单跳行等发现告警时在总览区渲染非侵入 `.track-warn` 横幅（零污染 `card`/`fail` 计数）；分离用户请求的 `requestedTrackKey` 与回退 `resolvedTrackKey`，使轨道闪断重现后自动恢复原选轨道；前端 `names()` 对齐服务端（前缀 ID 按 `[^A-Za-z0-9_-]` 边界大小写不敏感匹配，纯数字 ID 匹配独立括号数字组，使 `Implement (pbi-1)` 与 `Run 10 checks (11)` 1:1 对等）；以 `isHttpLive` 统一门控 `/log?track=` 链接与 `LIVE`/`实时` 徽标（`file://` 打开 `live: true` 数据时保持相对链接且不亮假 `LIVE` 标）；在 `check.py` `run_node_dom()` 挂载完整 `app > tracks + ov + cards` 树并新增 `L3` 真实异步轮询回调重绘测试，断言指纹变化重绘后 `Now` `<details>` 展开态、`#hash` 卡片视图、`requestedTrackKey` 与 `(scrollX, scrollY)` 完整保留。
- **`R-06` & `R-07`（伴生 Wiki 零规则折损控容 & 下游公开双语文档澄清）**：`artifacts/stateless-board.md`（`6,065 B <= 6,144 B` 纯 LF）补回 `.claude/launch.json` 必须服务相对路径 `'.'` / `--project .`（禁硬编码检出路径防 worktree 显示 `main`）及结构校验通过后再跑无头 `--render`；`artifacts/board-extraction.md`（`6,094 B <= 6,144 B` 纯 LF）补回可选 `### Proposal` 兼容早期/既有 `IdeoBacklog.md` 说明；成对更新 `README.md`、`README.zh-CN.md`、`docs/quick-start.md`、`docs/quick-start.zh-CN.md` 与 `docs/glossary.md`，明确区分下游已装项目 `<plugin-root>/board/scrum-board-server.py --project .` 与本仓路径、写全 `http://127.0.0.1:8765`（`--port`）及 `--write-static scrum/ScrumBoard.html`（省略路径默认写入并退出），并彻底清理公开文档中的内部类名 `WatcherSnapshotState`。
- **微整改后开发者自检复跑（全部 12 项全绿，仅属第 4 章自检）**：`scrum-board-server.py --selftest` `52 / 52` `ok`；`board_check/check.py selftest` `234 / 234` `ok` 且 `read_project('.')` `0` 错误 `0` 告警提取 `6 / 6` 已完成切片；外部 `%TEMP%` `--write-static` + `board_check check --project . --page <temp.html> --render` `ok: true`（`0` 错误 `0` 告警，已删净）；`wiki_lint.py check` `ok: true`（`27` 节点全 `<= 6,144 B` 纯 LF）与 `--selftest` `147 / 147` `PASSED`；`check_docs.py` `248` 链接 `0` 错误与 `--selftest` `19 / 19` `ok`；`check_pack.mjs` `114` 条目 `0` 错误与 `--selftest` `28 / 28` `ok`；`node --test scripts/check_dsh.mjs` `70 / 70` 通过；双插件与市场根 `claude plugin validate --strict` `3 / 3` `Validation passed`。

Gate (Increment → Test): 2026-12-24T19:04:30+08:00 — Master 依 PO 全权书面授权重读 `§1.1 Sprint Goal`，核实 Developer 硬停手边界（`## 5. Test` 完全留空、产品提交 `426f3a3` 与日志提交 `92be7c3` 严格分离、硬只读列表 `0 B` diff）后签发开启独立 `## 5. Test`（冻结被审产品提交 `426f3a39bbbeb264c8f3c0ba8caedc589f3b0b4a`）

## 5. Test

> **独立测试分工与提交对账（Non-Builder Ownership & Commit Provenance）**：本章全部验证由非构建者（`Master`、内置浏览器 `Claude_Browser`、异构只读 `codex exec` `gpt-6.3-astra`、第一档硬件只读 `first-time-user` 与第二档 `%TEMP%` 隔离沙盒实机体验者 `veteran-user`）在 `Gate (Increment → Test)` 签发后独立执行；Developer `sprint-50-dev` 未执行正式测试亦未编辑本章。依据 `review-commit-vs-evidence-commit.md`，严格区分**初版受审产品提交** `426f3a3`（`426f3a39bbbeb264c8f3c0ba8caedc589f3b0b4a`）与 `R-01`–`R-07` 微整改后的**终态证据产品提交** `a277b5c`（`a277b5c387005fdc8295fe9ef6e54ecefdcc8e67`）。

### 5.1 证据台账一：执行与确定性门禁台账（Deterministic & Browser Preview Execution Ledger）

| 核验项 | 取证提交 | 命令 / 探针 | 实际结果 | 判定 |
| --- | :---: | --- | --- | :---: |
| 硬只读禁区零变更核查 | `a277b5c` | `git diff 7bf73e8..a277b5c -- plugins/ideo-scrum/hooks/ plugins/ideo-scrum/template/ plugins/ideo-scrum/commands/ plugins/ideo-scrum/agents/ .claude/agents/ cordis.patch.yml dsh/ scrum/ScrumBoard.html` | `0 B` diff（全部硬只读清单文件与仓内 `scrum/ScrumBoard.html` 零触碰） | PASS |
| 常驻看板服务全量自测（含 `R-01`..`R-04` 回归） | `a277b5c` | `python -B -I -X utf8 plugins/ideo-scrum/board/scrum-board-server.py --selftest` | `52 / 52` 用例通过（覆盖单轨/多轨拓扑、`.ideo-scrum-tracks` 权威与非法清单、27 类排除目录/软链/Junction、`WatcherSnapshotState` `0 B`/残缺 UTF-8/未闭合锚点 `stale` 快照保护、`sha256` 同秒同长摘要与仅分支根 `.` 轮询、`--write-static` 默认路径与 `stale`/非根阻断、`405` 请求体排空与路径穿越拦截） | PASS |
| 看板解析器与无头 DOM 轮询重绘自测（含 `R-05`） | `a277b5c` | `python -B -I -X utf8 scripts/board_check/check.py selftest` | `234 / 234` 用例通过（含 `L3` 真实异步轮询回调重绘保留 `Now` `<details>` 展开态、`#hash` 卡片视图、`requestedTrackKey` 闪断恢复与 `(scrollX, scrollY)` 滚动位置，以及 `names()` 大小写不敏感与纯数字括号归属 1:1 对等） | PASS |
| 离线静态快照导出 + Node VM `--render` 模板壳对等校验 | `a277b5c` | `%TEMP%` 导出 `--write-static` → `python -B -I -X utf8 scripts/board_check/check.py check --project . --page <temp.html> --render` | `{"ok": true, "errors": [], "warnings": [], "render": {"pbi": 7, "nodes": 1, "ideo_pills": 1, "fail": false, "cards": 3}}`；`file://` 离线模式下 `0` `fetch`/定时器调用、`0` `innerHTML`，临时文件已清零 | PASS |
| 内置浏览器实机预览（`.claude/launch.json` `scrum-board`） | `426f3a3`（沿用依据：`a277b5c` 仅加固边界防护与 `isHttpLive` 门控，主渲染与 `/api/board` 协议不变，且已被 `234/234` `run_node_dom()` 异步重绘覆盖） | `preview_start {name: "scrum-board"}` → `http://localhost:8765/` → `read_console_messages` / `read_network_requests` / `preview_logs` / `screenshot` | `http://localhost:8765/` 正常渲染 `● 实时` 徽标、`Sprint 50` 冲刺卡、`Gate 4/5`、`切片 ✓ 6 / 6` 及 `PBI-149` 胶囊；`/api/board?since=...` 返回 `200 OK` + `Cache-Control: no-store`；浏览器控制台与服务端日志 `0` 错误；预览关闭后仓内 `scrum/ScrumBoard.html` 仍为 `0 B` diff | PASS |
| 伴生 Wiki 活跃正文与容量门禁（含 `R-06`） | `a277b5c` | `python -B -I -X utf8 scripts/wiki_lint.py check` & `--selftest` | `check`: `ok: true`（`SKILL.md` `4,773 B / 4,771 cp < 7,200 cp` 单分片，`_index.md` `5,506 B`，全部 `27` 主题节点 `<= 6,144 B` 纯 LF，零 `raws/` 时间倒挂）；`--selftest`: `147 / 147` `PASSED` | PASS |
| 公开双语文档与锚点完整性校验（含 `R-07`） | `a277b5c` | `python -B -I -X utf8 scripts/check_docs.py` & `--selftest` | `248` 条内部链接与标题锚点 `0` 错误；`--selftest`: `19 / 19` `ok` | PASS |
| npm/DSH 打包白名单与双端零反向耦合校验 | `a277b5c` | `node scripts/check_pack.mjs` & `--selftest`；`node --test scripts/check_dsh.mjs` | `check_pack`: `114` 条目 `0` 错误（含 `board/scrum-board-server.py`）、`28 / 28` 自测通过；`check_dsh`: `70 / 70` 通过（`plugins/ideo-scrum/` 零 `memory`/`wiki`/`rules-layer` 反向泄露） | PASS |
| Claude Code 双插件与市场清单严格校验 | `a277b5c` | `claude plugin validate --strict plugins/ideo-scrum` / `plugins/ideo-scrum-wiki` / `.` | `3 / 3` 均输出 `✔ Validation passed` | PASS |

### 5.2 证据台账二：对抗审查与双档 Stakeholder 处置台账（Adversarial & Stakeholder Disposition Ledger）

| 审查通道 | 受审提交 | 发现摘要 | 处置结论与终态核验（`a277b5c`） |
| --- | :---: | --- | --- |
| 异构只读 `codex exec` 深审（`gpt-6.3-astra`，`-s read-only` 经 `stdin` 自足包单遍盲审） | `426f3a3` | 检出 `H1`..`H4`、`M1`..`M10`、`L1`..`L5`：空 `selected_pbis` 占位符 `TypeError` 与 `0` 条目 PB 集合真值、`sha256` 同秒同长盲区与仅分支根 `.` 轮询跳过、`git` 失败误缓存与 `OSError` 误清 `last_good`、`## 3. How` 前围栏伪闭合锚点与 PB/IDEO 半截保存、`--write-static` 非根误覆写与 `stale` 静态放行、单根发现告警隐藏、`requestedTrackKey` 闪断丢失、`names()` 大小写/数字括号归属不对等、`file://` `isHttpLive` 门控、Wiki 2 条细则遗漏及公开文档内部类名泄露 | **全部采纳并闭环于 `R-01`..`R-07`（`a277b5c`）**：新增针对性回归断言，服务端自测由 `40 → 52`、`board_check` 自测由 `230 → 234`，`wiki_lint` 保持 `<= 6,144 B` 零规则折损，复跑全绿 |
| 第一档硬件只读 Stakeholder：`first-time-user`（陌生人，仅读插件与公开双语文档） | `426f3a3` | 指出公开文档 `README` / `quick-start` 混写本仓源码路径 `plugins/ideo-scrum/board/scrum-board-server.py` 与下游已装路径、未写明 `--write-static` 可省略路径直接刷新 `scrum/ScrumBoard.html` 并退出、以及暴露内部类名 `WatcherSnapshotState`（另顺带提示 `README` 升级示例残留旧号 `(0.9.4)`，归入紧随其后的 `v0.10.1` 发布提交统一刷新） | **全部采纳并闭环于 `R-04` + `R-07`（`a277b5c`）**：中英 `README`、`quick-start` 与 `glossary` 已明确区分 `<plugin-root>/board/scrum-board-server.py --project .` 与本仓路径、支持无参 `--write-static` 默认输出并清零内部类名；`check_docs.py` `248` 链接 `0` 错误 |
| 第二档 `%TEMP%` 隔离沙盒实机体验者 Stakeholder：`veteran-user`（熟手，一次性 `%TEMP%` 单轨 + 多轨 Monorepo 夹具亲手启停 HTTP 服务） | `426f3a3` | 实跑 `19` 项单轨/多轨 HTTP、只读安全与半截保存破坏性探针，`0` 阻塞缺陷；提出 `2` 条打磨建议：① `--write-static` 支持省略输出路径；② `POST`/`PUT` 返回 `405` 前排空小请求体防 Windows Winsock `RST`。沙盒前后核验真实工作树 `git status` `0 B` 变更、`git for-each-ref` SHA256 恒为 `1bb2c7aa860d1cb5855e96cb4b4ef064804eb1fdbeff6d3aa269d9566e8525ee`、真实家目录零触碰且 `%TEMP%` 夹具与后台进程已 100% 清零 | **2 条打磨建议全部采纳并闭环于 `R-02` + `R-04`（`a277b5c`）**：`--write-static [OUT]` 已支持省略路径默认写入，`_drain_small_request_body()` 已彻底消除 Windows Winsock `405` 连接重置 |

### 5.3 证据台账三：需求、`§1.3` DoD 与 `§1.2` 风险问题逐条验收台账（Acceptance, DoD & Risk Verification Ledger）

| 验收维度 / `§1.2` 风险验证问题 | 证据锚点（`a277b5c`） | 结论 |
| --- | --- | :---: |
| `PBI-149`（`fb-048` + `fb-006` + `fb-038`）：一键启动本地常驻只读网页服务，自动识别单/多 `scrum/` 轨道并实时无感刷新冲刺与门禁进度，免除人工维护负担 | `plugins/ideo-scrum/board/scrum-board-server.py` + `.claude/launch.json` `scrum-board` 实机浏览器预览（`http://localhost:8765/` `● 实时`）+ `veteran-user` `%TEMP%` 单轨/多轨 19 项实跑全通 | **Yes** |
| 风险 1：编辑器 `0 B` 截断或未含闭合 `Gate`/章节锚点的半截落盘时，是否保留上一有效快照、标 `stale` 且前端绝不闪空或报错？ | `WatcherSnapshotState` + `iter_unfenced()` 有序闭合锚点校验覆盖 `SprintBacklog.md`、`ProductBacklog.md` 与 `IdeoBacklog.md`；`scrum-board-server.py --selftest`（`52/52`）与 `veteran-user` 半截覆写实测均保持 `last_good` + `stale: true` 零闪屏，完整落盘后自动恢复 `stale: false` | **Yes** |
| 风险 2：多 `scrum/` 自动发现是否精准对齐 `.ideo-scrum-tracks` 并排除测试夹具、worktree、嵌套 `.git` 与越界软链/Junction，单轨零冗余、多轨清晰耦合？ | 100% 对齐 `commitments.sh` 权威清单（非法清单报 `invalid` 不静默回退 `.`）与 27 类目录/软链/Junction 排除规则；单轨隐藏多轨切换条（有告警时显示 `.track-warn`），多轨渲染全局耦合脉冲条并支持 `requestedTrackKey` 闪断自愈 | **Yes** |
| 风险 3：离线 `file://` 打开静态 `ScrumBoard.html` 是否零网络请求、零 `innerHTML` 且通过 `board_check`，HTTP 模式下重绘是否保持选中轨道与 `#hash` 不跳动？ | `isHttpLive` 严格门控轮询、`/log` 路由与 `LIVE` 徽标，`file://` 下 `0` `fetch`/定时器、`0` `innerHTML`；`--write-static` 产物通过 `board_check --render`（`cards: 3, pbi: 7, fail: false`），`L3` 异步重绘测试证实轨道、`#hash`、`Now` 展开态与滚动位置完整保留 | **Yes** |
| 风险 4：常驻服务是否严守 `127.0.0.1` 只读安全边界、零第三方依赖，且双端打包、伴生 Wiki `<= 6,144 B` 纯 LF、文档链接与 `--strict` 全绿？ | 默认绑定 `127.0.0.1`、仅放行白名单 `GET`/`HEAD`（其余 `405`）、拦截路径穿越与越界软链；`check_pack`（`114` 条目 `28/28`）、`check_dsh`（`70/70`）、`wiki_lint`（`27` 节点 `<= 6,144 B` `147/147`）、`check_docs`（`248` 链接 `19/19`）与 `claude plugin validate --strict`（`3/3`）全绿 | **Yes** |
| `§1.3 Output Done`（源文授权、零死链与旧值、双端校验通过、日志看板同步与零泄密） | `ATTRIBUTION.md` 与第三方摘录未变更且零 `CC BY-NC-SA` 混入、文档 `248` 链接 `0` 死链、双端 `validate --strict` 与 `check_dsh`/`check_pack` 全绿、零凭据/私有路径残留 | **PASS** |
| `§1.3 Outcome Done`（凭公开文档可走通首冲刺与看看板 / 多项目日常零人工介入实时掌握多轨态势） | `first-time-user` 与 `veteran-user` 已验证当前交付面的文档清晰度与单/多轨实时自刷闭环；跨多项目长期日常使用的持续稳定信号属长周期观测项 | **Observed (short-term) / Long-horizon signals not yet observed** |

Gate (Test → Close): 2026-12-24T19:53:00+08:00 — Master 依 PO 全权书面授权（2026-12-24T16:13:03+08:00）重读 `§1.1 Sprint Goal`，核实终态产品提交 `a277b5c` 上三份独立验证证据台账与 4 项风险问题全部通过且满足 `§1.3 Definition of Output Done`，签发进入 Sprint 50 Review & Retro 收官合入 `main`
