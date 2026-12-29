---
name: stateless-board
description: "常驻 `127.0.0.1` 的单／多轨 `scrum-board-server.py` 服务（`WatcherSnapshotState`）与离线 `scrum/ScrumBoard.html` 快照。"
aliases: ["ScrumBoard.html", "scrum-board-server.py", "stateless scrum board", "board-owns-nothing", "ideos board capsules", "WatcherSnapshotState"]
sources: [RAW-02#1.2, RAW-02#1.4, RAW-05#1.1, RAW-05#1.3, RAW-07#1.3, RAW-07#2, RAW-10#1.2, RAW-10#1.3, RAW-10#1.4, RAW-11#1.3, RAW-12#1.1, RAW-12#1.3, S28, S29, S30, S33, S34]
updated: "2026-12-24"
---

# 无状态常驻与离线 Scrum 看板（`scrum-board-server.py` 与 `ScrumBoard.html`）

无状态看板（`board-owns-nothing`）基于 `ideo-scrum` 的双模模板 `scrum-board-template.html`，直接从活跃日志派生：既可由 `scrum-board-server.py`（`127.0.0.1`）常驻服务 1..N 条 `<track>/scrum/` 轨道，也可生成单根离线的 `scrum/ScrumBoard.html`（[[board-extraction]]）。

```mermaid
flowchart TD
    LOGS["活跃日志（<track>/scrum + refs/heads/）"] --> EXT["提取 + WatcherSnapshotState"]
    TPL["scrum-board-template.html"] --> INJ["注入转义后的 board-data JSON"]
    EXT --> INJ --> LIVE["scrum-board-server.py（127.0.0.1，1/N 条轨道）"] & OUT["scrum/ScrumBoard.html（file://）"]
```

## 常驻回环服务、`WatcherSnapshotState` 与离线快照

- 运行 `ideo-scrum` 零依赖的 Python 3 脚本 `board/scrum-board-server.py`。`.claude/launch.json` 须传入相对路径 `'.'`／`--project .`，绝不写死检出路径，以免 worktree 误显 `main` 的看板。服务默认绑定 `127.0.0.1`、端口取 `$PORT`/`8765`，支持 `--dump-json`、`--write-static [<out>]` 与 `--selftest`；仅允许 `GET`/`HEAD`（其余返回 `405`），响应头带 `no-store` 与 `nosniff`；白名单路由限于 `/`、`/scrum/ScrumBoard.html`、`/api/board?since=<fp>` 与只读的 `/log?track=&file=`。发现逻辑与 `commitments.sh` 一致：优先读 `.ideo-scrum-tracks` 清单（有误则警告，绝不静默回退到根），否则从 `.` 做 5 层／3000 目录 BFS，跳过 27 类 fixture/test/build/隐藏目录段、符号链接／junction 与嵌套 `.git`。单根 `.` 时保留两列视图（扫描有警告时显示 `.track-warn`），多轨时在顶部加多轨栏（`✓ d / t`、`Gate g/5`、`Waiting`、`stale`）。仅在 `isHttpLive` 时轮询 `/api/board?since=<fp>`（`file://` 下无 `fetch`、无定时器、无 LIVE 徽标），并保留当前请求的轨道、`#hash`、`Now` 与滚动位置。针对 `SprintBacklog.md`、`ProductBacklog.md` 与 `IdeoBacklog.md` 的非原子保存（如临时 `0 B`、尚未写到 `## 3.` 或锚点未闭合），服务按 `(track, log)` 维护 `WatcherSnapshotState` 保留上一份快照并标记 `stale: true`，绝不置空页面或返回 `500`。[RAW-07#1.3, RAW-07#2, RAW-10#1.3, RAW-12#1.1, RAW-12#1.3, S29, S30]
- 离线 `file://` 快照由 `--write-static [<out>]` 生成：将 `scrum-board-template.html` 逐字复制到 `scrum/ScrumBoard.html`，仅替换 `<script type="application/json" id="board-data">` 的内容（`<` 转义为反斜杠加 `u003c`）。脚本拒绝仅有子轨道的 Monorepo 回退到根，也拒绝 `stale` 或出错的日志；渲染全程只用 `textContent`、不用 `innerHTML`；未填充的模板打开为空白，合成预览应放在临时目录。静态 `scrum/ScrumBoard.html` 只服务单根或 `.` 根轨道（绝不被子轨道覆盖），不列入 `.worktreeinclude`，在 Developer 的 worktree 中为 `0 B`；在 `main` 上是否加入 `.gitignore` 按仓库策略决定（2026-12-24 前曾写死为始终 gitignore）。可选的静态刷新由 [[supporter-relay]] 或按需的轻量辅助执行，不再打断冲刺中途或非看板 `## 5. Test` 期间的 SM（2026-12-24 前曾由 SM 在冲刺中途或 Test 阶段刷新）。[RAW-02#1.2, RAW-02#1.4, RAW-07#1.3, RAW-10#1.3, RAW-11#1.3, RAW-12#1.3, S29, S30, S34]

## 活跃路径发现与零归档读取

- 发现顺序为先读工作树中的 `<track>/scrum/{ProductBacklog.md, sprint-*/SprintBacklog.md, ideo-*/IdeoBacklog.md}`（`"working copy"`），再查按轨道限定的本地 `refs/heads/`（完整 refname、40 位 SHA、NUL 分隔的树列表；优先最新提交时间，其次按分支名排序）。[RAW-07#1.3, RAW-12#1.3, S30, S33]
- 视图渲染产品卡（短名、扁平 `## 3` PBI，无归档徽标）、活跃冲刺卡（5 道阶段门、`Waiting for PO`、三列 `How` 进度），以及 `ideos` 胶囊（5 道模式阶段门与 `Waiting for PO`）。[RAW-07#1.3, RAW-10#1.3, RAW-11#1.3]
- 只读活跃日志路径，忽略旧归档、`documents/`、`design-*/` 以及只剩原型的 `ideo-*/` 文件夹。一旦已收口的 `IdeoBacklog.md` 与已合入的 `ideo-<suffix>` 分支被删除，就不会产生幽灵胶囊或多余警告（2026-12-14 前曾读取 `scrum/sprint/README.md`；[[scrum-workspace]]）。[RAW-05#1.3, RAW-07#1.3, RAW-10#1.2, RAW-10#1.3, RAW-11#1.3, S28, S30]
- 每个活跃的 `ideo-*/`（[[ideo-discovery-and-prototypes]]）在 `ideos` 数组中只列一次（无活跃探索时为 `[]`；字段为 `{id, question, for, target, now, waiting, gates, source}`），渲染为冷灰色虚线的 `ideos board capsules`，与实心蓝色的冲刺卡区分。PBI 分组保留 `sprint`/`next`/`later`；`file://` 下使用百分号编码的相对链接，HTTP 下使用 `/log?track=&file=`；哈希路由调用 `decodeURIComponent` 时须做安全兜底。[RAW-05#1.1, RAW-07#1.3, RAW-10#1.3, S30, S33]
- 每个 `ideo-*/` 胶囊通过裸写的 `For: ../ProductBacklog.md`（`"product"`）或 `For: ../sprint-NN-<suffix>/SprintBacklog.md`（已开启的 `"<sprint-id>"`）挂载；若指向已收官冲刺或写成 Markdown 链接，则给出警告并回退为 `"unattached"`。[RAW-05#1.1, RAW-07#1.3, S30, S33]

## 安全、DOM 防护与验证

- 对日志路径与 HTTP 路由，拒绝逃出仓库的符号链接／junction（放行云端重解析点）以及 `..`／反斜杠路径穿越。内部映射使用无原型对象（防 `#toString`/`constructor` 键名冲突），并校验 JSON（禁 `NaN`/`Infinity`、重复 PBI 编号与分组不匹配）。模板须保留精确的 `class="card"` 与 `<span>` 徽标；遇到旧格式日志立即停下并给出迁移步骤。结构检查通过后，补跑 `scrum-board-server.py --selftest` 以及无头 `file://` 的 `--render` 校验（[[board-extraction]]）。[RAW-07#1.3, RAW-10#1.4, RAW-11#1.3, RAW-12#1.1, S33]

## 相关节点

- [[board-extraction]]（`artifacts/board-extraction.md`）
- [[scrum-workspace]]（`artifacts/scrum-workspace.md`）
- [[supporter-relay]]（`roles/supporter-relay.md`）
- [[product-log]]（`artifacts/product-log.md`）
- [[ideo-discovery-and-prototypes]]（`workflows/ideo-discovery-and-prototypes.md`）
- [[sprint-close-and-retro]]（`workflows/sprint-close-and-retro.md`）
