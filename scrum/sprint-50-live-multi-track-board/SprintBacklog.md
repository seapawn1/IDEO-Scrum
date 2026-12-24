# Sprint Backlog — Sprint 50 (本地常驻看板自动刷新与单/多轨冲刺进度实时监测服务)

> Started: 2026-12-24 | Branch: sprint-50-live-multi-track-board | PO: SeaPawn | SM: Master (full delegation, 2026-12-24T16:13:03+08:00) | Dev: sprint-50-dev
> Now: 已完成 ## 2. What（目标体验 Map、PBI-149 Size L 自由精化与 5. Test 判据冻结）并签发 Gate (What → How)，交 Developer 起草 3 列 ## 3. How（0 B 产品源码改动）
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

Gate (How → Increment): Pending

## 4. Increment

Gate (Increment → Test): Pending

## 5. Test

Gate (Test → Close): Pending
