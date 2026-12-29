# Sprint Backlog — Sprint 53 (modular-architecture)

> Started: 2026-12-29 | Branch: claude/sprint-53-modular-architecture-cccc0f | PO: SeaPawn | SM: Master | Dev: IDEO-Scrum # [dev]-Sprint 53
> Now: Close — Master 三层独立 5. Test（锚定最终代码基线 `1f95223`）全绿，准备推送开 PR 并验通 Ubuntu 云端 CI 后合入收官
> Waiting for PO: None（PO 已于 2026-12-29T19:05:16+08:00 全权授权 Sprint 53 至 PR 合并本地收官，Review & Retro 留待三期结束后统一主持）

## 1. Why

### 1.1 Sprint Goal

| Commitment | 纯粹单插件核心仓完成模块化架构升级：`dsh/` 收拢为 `src/` + `test/` + `locale/`，3,283 行单体钩子 `plugins/ideo-scrum/hooks/commitments.sh` 与两座巨型测试/校验文件（188 KB `scripts/check_dsh.mjs`、234 KB `scripts/board_check/check.py`）按职责拆分为清晰小模块，AI 修改或排障只需按需读对应模块，且零行为回归、零测试削弱、全套本地与 Ubuntu 云端 CI 全绿。 |
| --- | --- |

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 移动 `cordis.patch.yml` 至 `dsh/` 会触及本机无法验证的 DSH `0.2.x` `baseUrl` 路径假设；且若 `package.json` `files` 或 `check_pack.mjs` 只做零星负例检查，仍可能漏入旧 `dsh/*.js`、遗漏仓根 `cordis.patch.yml` 或混入未授权 `dsh/*` | 保持 `cordis.patch.yml` 在仓根不动、`package.json` 删宽泛 `"dsh/"` 改正向白名单 `"dsh/src/"` + `"dsh/locale/"`，且 `check_pack.mjs` 强制路径闭包规则（除根部 `cordis.patch.yml` 外全部 `dsh/` 入包路径必属 `dsh/src/**` 或 `dsh/locale/**`）后，DSH Node 合约/`apply()` 模拟单测与 `check_pack.mjs`（含 `npm pack` 实清单）是否全绿？ |
| 拆分 3,283 行 `commitments.sh` 为 `hooks/lib/*.sh` 在 Windows Git Bash 与 Ubuntu `dash`/`mawk` 下存在三类隐患：① 0-fork `$0` 反斜杠折叠与 `S47-39` 延迟门（`<1.2s`）；② `. "${HOOK_DIR}/lib/<mod>.sh" || exit 0` 可能把模块缺失静默掩盖为成功；③ 静态护栏若只扫入口文件会放行子模块里的 bashism/CRLF/旧词 | 五条 hook 路由（`SessionStart`/`UserPromptSubmit`/`PreToolUse`/`PostToolUse`/`SubagentStart`）+ 关开关 + 单/多轨 + 压缩重载 + 故意缺 1 个库文件的 fail-safe 行为与 8 模块全载校验，以及覆盖全部 `hooks/lib/*.sh` 的静态护栏，在 Windows Git Bash（含 `S47-39` 实测）与 Ubuntu CI 真实 `dash`/`mawk` 下是否全部通过？ |
| 拆包 234 KB `scripts/board_check/check.py` 在 Python `-I` 隔离模式下易触发 `ModuleNotFoundError`，且 `stranger_test/{driver,verify}.py` 通过 `importlib` 动态加载并直取模块符号；另须防越界改动 `PBI-124`/`PBI-155` 共享语义 | `board_check/check.py` 在 `-I` 下完成 `check`/`ref`/`selftest`（`≥242`）三路 CLI，新增按 `stranger_test` 真实 `importlib` 路径验证全部公开符号兼容的测试，且 Windows 本地 `driver.py selftest` 全绿，是否零语义漂移？ |
| 拆分 188 KB `scripts/check_dsh.mjs` 仅核总数 `≥69` 无法防止双入口文件集漂移、漏导、空壳替换或断言缩水 | 机械核对薄聚合入口 `scripts/check_dsh.mjs` 与目录入口 `dsh/test` + `scripts/hooks_test` 解析到完全相同的测试文件集合与测试名称清单、0 fail、0 skip，且经 `git diff` 与 `codex-review` 核验零断言削弱后，是否全部通过？ |

Gate (Why → What): 2026-12-29T22:59:30+08:00 — Master 依 PO 2026-12-29T19:05:16+08:00 全权授权签发通过（2026-12-29T23:08+08:00 吸收独立 second-opinion 审阅意见补强风险项）

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    DEV(["AI / 维护者修改或排障"])
    DSH["1. dsh/ 分层：dsh/src/ + dsh/test/ + dsh/locale/，包路径闭包门禁（PBI-156）"]
    HK["2. commitments.sh 薄入口 + hooks/lib/*.sh 8 模块，五路行为与缺模块容错覆盖（PBI-156）"]
    TST["3. check_dsh.mjs 拆入 dsh/test/ + scripts/hooks_test/，双入口集合等价校验（PBI-156）"]
    BC["4. board_check/ 按职责与 selftest 拆包，check/ref/selftest 与 stranger_test 门面兼容（PBI-156）"]
    CI["5. 同步 ci.yml、check_pack.mjs、AGENTS.md 与维护文档，明确 Ubuntu CI / Windows 本地边界"]
    E(["模块化低上下文高可维护核心仓，零行为回归、零测试削弱"])

    DEV --> DSH --> CI
    DEV --> HK --> CI
    DEV --> TST --> CI
    DEV --> BC --> CI
    CI --> E
```

### 2.2 Refinement

选中条目：PBI-156

- **唯一选入条目**：`PBI-156`（独立估模：`L`），纯架构机械重构——只改文件位置、导入路径与兼容门面，**零行为偏移、零版本号改动、不预做 `PBI-124` 或 `PBI-155` 的任何产品/解析/渲染语义调整、不动暂缓的 `PBI-100` `baseUrl`**。
- **Master 依 PO 全权授权并结合独立 `second-opinion`（`fable` / `max`）审阅拍板的边界决策**：
  1. **`cordis.patch.yml` 留在仓根不动 + 路径闭包白名单**：规避无法在本机实测验证的 DSH `0.2.x` `baseUrl` 风险；`dsh/` 源码收拢至 `dsh/src/`，DSH 测试落 `dsh/test/`；`package.json` `files` 删除 `"dsh/"`、显式保留 `"cordis.patch.yml"` 并加入 `"dsh/src/"` 与 `"dsh/locale/"`；`check_pack.mjs` 强制闭包规则（除根部 `cordis.patch.yml` 外，所有入包 `dsh/` 路径必须匹配 `dsh/src/**` 或 `dsh/locale/**`，拒绝 `dsh/test/**`、旧 `dsh/*.js` 及任何其他 `dsh/*`）。
  2. **双测试入口集合等价（不预写加速结论）**：保留薄聚合入口 `scripts/check_dsh.mjs`（保证 `node --test scripts/check_dsh.mjs` 100% 兼容）并新增目录入口 `node --test dsh/test scripts/hooks_test`；两条入口须机械校验解析到完全一致的测试文件集合且各自 0 fail / 0 skip（实际耗时作为 `5. Test` 观测数据，不作预先承诺）。
  3. **Ubuntu CI vs Windows 本地验收边界显式分层**：
     - **Ubuntu CI（`.github/workflows/ci.yml`，真实 `dash` + `mawk` + `python -X utf8 -I`）**：`node --test dsh/test scripts/hooks_test`、`node --test scripts/check_dsh.mjs`（或集合等价自检）、`check_release.mjs`（+ `--selftest`）、`check_docs.py`（+ `--selftest`）、`board_check/check.py` 的 `selftest` + `check` + `ref`、`scrum-board-server.py --selftest`、`check_pack.mjs`（+ `--selftest`）。
     - **Windows 本地验收**：Windows Git Bash 实跑全套 hooks 与 `S47-39` 延迟门（`<1.2s`）、`python -X utf8 -I -B scripts/stranger_test/driver.py selftest`、`claude plugin validate --strict`（主插件与 `.`）以及独立 Haiku `plugin-dev:plugin-validator`。
  4. **文档与 `AGENTS.md` 同步边界**：授权同步更新 `AGENTS.md`（仓库导航与校验命令）、`README.md`、`README.zh-CN.md`、`docs/maintaining.md`、`docs/maintaining.zh-CN.md` 与 `.github/workflows/ci.yml`；`docs/monorepo-scrum-design.md` 仅在活路径会造成误导处微调。
- **冻结与操作边界**：`scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`、`plugins/ideo-scrum/board/scrum-board-server.py` 保持 `0 B` diff；不改版本号、不打 tag、不 `git push`、不开 PR。

#### PBI-156: 架构模块化重构（`dsh/`、`hooks/commitments.sh`、`scripts/check_dsh.mjs`、`scripts/board_check/`）

- **规模**：L
- **验收标准（AC）**：
  1. **`dsh/` 分层与包路径闭包**：`dsh/{index.js,chunks.js,commitments.js}` 迁入 `dsh/src/`（`dsh/src/index.js` 更新 `plugin` URL 为 `../../plugins/ideo-scrum/`）；`cordis.patch.yml` 留仓根不动、`dsh/locale/` 不动；`package.json` 更新 `exports["."]` 为 `./dsh/src/index.js`、`files` 删 `"dsh/"` 改为正向白名单（保留 `"cordis.patch.yml"`，加入 `"dsh/src/"`、`"dsh/locale/"` 与现有插件路径）；`scripts/check_pack.mjs` 强制闭包规则（除根部 `cordis.patch.yml` 外全部 `dsh/` 入包路径必属 `dsh/src/**` 或 `dsh/locale/**`，拒绝 `dsh/test/**`、旧 `dsh/*.js` 及未授权 `dsh/*`），补全对应正/负 selftest（`≥30` 项）并核验 `npm pack --dry-run` 清单；DSH Node 合约与 `apply()` 模拟单测全绿（诚实注明无本机 DSH `0.2.x` 实机）。
  2. **`hooks/commitments.sh` 模块化拆分与五路行为等价**：3,283 行单体拆为薄入口 `plugins/ideo-scrum/hooks/commitments.sh`（0-fork 纯 POSIX `$0` 反斜杠折叠求 `HOOK_DIR`、按序 `. "${HOOK_DIR}/lib/<mod>.sh" || exit 0`、保留末尾精确两行 `main 2>/dev/null` + `exit 0`）+ `plugins/ideo-scrum/hooks/lib/*.sh`（8 模块：`path.sh`、`json.sh`、`compact.sh`、`state.sh`、`tracks.sh`、`render.sh`、`routing.sh`、`handlers.sh`）；全部 `*.sh` 严守纯 POSIX `sh`、纯 LF、零 `find`、零 `local`/bashism；静态护栏（纯核心扫描与 `S47-01`）覆盖全部 `hooks/lib/*.sh`；补测试验证：① 全部 8 模块均被实际加载；② 故意缺失 1 个库文件时验证既定 fail-safe 行为（exit 0 且不崩溃、不泄脏输出）；③ 五条 hook 路由（`SessionStart`/`UserPromptSubmit`/`PreToolUse`/`PostToolUse`/`SubagentStart`）、`IDEO_SCRUM_COMMITMENTS=off`、单/多轨、跨 worktree、压缩重载与 `S47-39` Windows Git Bash 延迟门均通过；`RL2` 适配直接 `source lib/path.sh`；通过本地 `claude plugin validate --strict`、Haiku `plugin-dev:plugin-validator` 及 Ubuntu CI 真实 `dash`/`mawk` 执行。
  3. **`scripts/check_dsh.mjs` 拆包与双入口集合等价**：按域拆入 `dsh/test/{helpers.mjs,bundle.test.mjs,commitments.test.mjs,chunks.test.mjs}` 与 `scripts/hooks_test/{helpers.mjs,parity-dod-risks.test.mjs,compact-role.test.mjs,edge-variants.test.mjs,monorepo-locking.test.mjs,monorepo-security.test.mjs,monorepo-regressions.test.mjs}`，保留薄聚合入口 `scripts/check_dsh.mjs`；新增机械校验确保 `scripts/check_dsh.mjs` 导入的测试文件清单与 `dsh/test/*.test.mjs` + `scripts/hooks_test/*.test.mjs` 磁盘文件集合 100% 一致，且两条入口均跑通全部 `≥69` 项既有测试（0 fail / 0 skip / 零断言削弱）。
  4. **`scripts/board_check/` 拆包与公共 API 门面兼容**：将 4,288 行 `check.py` 拆为包结构（`__init__.py`、薄 CLI 与公开符号门面 `check.py`、`constants.py`、`discovery.py`、`parser.py`、`how_table.py`、`validator.py`、`fixtures_helper.py`、`selftest_core.py`、`selftest_rules.py`、`selftest_live.py`），绝不改变现有 Gate/解析/渲染/校验语义（不预做 `PBI-124`/`PBI-155`）；在 `python -X utf8 -I` 下跑通 `check`、`ref`、`selftest`（`≥242`）全部三条 CLI 路径；新增按 `stranger_test/{driver,verify}.py` 真实 `importlib.util.spec_from_file_location` 方式加载 `check.py` 并核验全部公开符号与调用可用的契约测试；Windows 本地 `python -X utf8 -I -B scripts/stranger_test/driver.py selftest` 零修改通过。
  5. **文档、CI 分层对齐与全量回归**：同步更新 `.github/workflows/ci.yml`（覆盖双入口/集合等价检查与 `board_check` `check`/`ref`/`selftest`）、`AGENTS.md`、`README*.md`、`docs/maintaining*.md`（按需微调 `docs/monorepo-scrum-design.md` 活路径）；全套检查在各自目标环境全绿，零死链、零过时路径、代码与注释克制精炼。

Gate (What → How): 2026-12-29T23:08:30+08:00 — Master 依 PO 2026-12-29T19:05:16+08:00 全权授权，结合独立 second-opinion（fable/max）5 项补强修订后正式签发，放行进入 How

## 3. How

| Done | Slice | Actionable Plan |
| :---: | --- | --- |
| ✓ | S1: `dsh/` 分层与包路径闭包 (PBI-156) | `git mv` 将 `dsh/{index.js,chunks.js,commitments.js}` 迁入 `dsh/src/`，更新 `dsh/src/index.js` 中 `plugin` URL 为 `../../plugins/ideo-scrum/`（保持仓根 `cordis.patch.yml` 与 `dsh/locale/` 零改动）；更新 `package.json` 的 `exports["."]` 为 `./dsh/src/index.js`，删除宽泛 `"dsh/"` 改为正向白名单 `"cordis.patch.yml"`、`"dsh/src/"`、`"dsh/locale/"`；升级 `scripts/check_pack.mjs` 强制 `dsh/` 路径闭包规则（除根部 `cordis.patch.yml` 外所有入包 `dsh/` 路径必属 `dsh/src/**` 或 `dsh/locale/**`，拒绝 `dsh/test/**`、旧 `dsh/*.js` 及未授权 `dsh/*`），补正/负 selftest 至 `≥30` 项；同步临时导入路径并验证 `check_pack.mjs`（含 `--selftest`）、`npm pack --dry-run` 与 `check_dsh.mjs` 全绿。 |
| ✓ | S2: `commitments.sh` 薄入口与 `hooks/lib/` 8 模块 (PBI-156) | 按现有章节边界拆出 `plugins/ideo-scrum/hooks/lib/{path,json,compact,state,tracks,render,routing,handlers}.sh`（纯 POSIX `sh`、LF-only、0 `find`、0 `local`/bashism、0 `{m,n}`、0 `memory` 字串）；重构 `plugins/ideo-scrum/hooks/commitments.sh` 为薄入口（0-fork 纯 POSIX `$0` 反斜杠折叠求 `HOOK_DIR`，不依赖环境 `CLAUDE_PLUGIN_ROOT`，按序 `. "${HOOK_DIR}/lib/<mod>.sh" \|\| exit 0`，保留末尾精确两行 `main 2>/dev/null` 与 `exit 0`）；`RL2` 改为直接 `source lib/path.sh`；将纯核心扫描与 `S47-01` 扩展覆盖全部 9 个 `.sh` 文件（含 `sh -n`、0 `find`、0 `local`）；新增测试核验 8 模块全载、故意缺失 1 库文件的 fail-safe 静默 `exit 0`、五路事件与 `IDEO_SCRUM_COMMITMENTS=off`、单/多轨、跨 worktree、压缩重载与 Windows `S47-39`（`<1.2s`）；跑通 `claude plugin validate --strict` 与独立 Haiku `plugin-dev:plugin-validator`。 |
| ✓ | S3: `scripts/check_dsh.mjs` 拆包与双入口等价校验 (PBI-156) | 将 3,616 行测试按域迁入 `dsh/test/{helpers.mjs,bundle.test.mjs,commitments.test.mjs,chunks.test.mjs}` 与 `scripts/hooks_test/{helpers.mjs,parity-dod-risks.test.mjs,compact-role.test.mjs,edge-variants.test.mjs,monorepo-locking.test.mjs,monorepo-security.test.mjs,monorepo-regressions.test.mjs}`（逐条迁移零删减断言）；把 `scripts/check_dsh.mjs` 收敛为 ~20 行静态聚合入口；新增机械契约测试解析 `scripts/check_dsh.mjs` 静态 `import` 列表并与磁盘 `dsh/test/*.test.mjs`、`scripts/hooks_test/*.test.mjs` 集合做 100% 等价校验；实跑 `node --test scripts/check_dsh.mjs` 与 `node --test dsh/test scripts/hooks_test` 验证两条入口均通过全部 `≥69` 项（0 fail、0 skip、测试名集合一致）。 |
| ✓ | S4: `scripts/board_check/` 拆包与 `importlib` 门面兼容 (PBI-156) | 将 4,288 行 `check.py` 拆分为 `scripts/board_check/{__init__,constants,discovery,parser,how_table,validator,fixtures_helper,selftest_core,selftest_rules,selftest_live}.py` 与薄 CLI/门面 `check.py`（零解析/渲染/校验语义变更，不碰 `PBI-124`/`PBI-155`）；在 `check.py` 顶部引导 `HERE.parent` 入 `sys.path` 以兼容 Python `-I` 隔离模式与 `spec_from_file_location`，顶层完整 re-export 公开符号（覆盖 `stranger_test/driver.py` 的 `TEMPLATE`/`reference_data`/`make_page` 与 `verify.py` 的 `TEMPLATE`/`check_page` 及 `read_project`/`discover`/`selftest`/`main`）；在 `selftest` 中新增 `importlib.util.spec_from_file_location` 真实加载契约用例；在 `python -X utf8 -I` 下跑通 `selftest`（`≥242`）、`ref`、`check`，并验证 Windows 本地 `python -X utf8 -I -B scripts/stranger_test/driver.py selftest` 零修改全绿。 |
| ✓ | S5: CI、维护文档与 `AGENTS.md` 同步及全量回归收口 (PBI-156) | 更新 `.github/workflows/ci.yml` 覆盖 `node --test dsh/test scripts/hooks_test`、`node --test scripts/check_dsh.mjs`（含双入口集合等价校验）及 `board_check/check.py` 的 `selftest` + 基于 `fixtures/acme` 与仓外临时文件的 `ref`/`check`（避免冲刺期冻结的 `scrum/ScrumBoard.html` 误红）；同步更新 `AGENTS.md`、`README.md`、`README.zh-CN.md`、`docs/maintaining.md`、`docs/maintaining.zh-CN.md`（严守双语结构与代码块一致）及 `docs/monorepo-scrum-design.md` 活路径处；全量跑通本地确定性校验矩阵（含 `check_release`、`check_docs`、`check_pack`、`scrum-board-server --selftest`、`driver.py selftest`、`claude plugin validate --strict` 与 Haiku `plugin-validator`）并核验冻结文件 `0 B` diff。 |

Gate (How → Increment): 2026-12-29T23:14:30+08:00 — Master 依 PO 2026-12-29T19:05:16+08:00 全权授权签发通过，放行 5 片垂直切片本地施工；Git 范围限定仅在隔离工作树分支 `claude/sprint-53-modular-architecture-cccc0f` 按逻辑切片本地提交，保持 `scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`、`plugins/ideo-scrum/board/scrum-board-server.py` `0 B` diff，不改版本号、不打 tag、不 `git push`、不开 PR，保持 `## 5. Test` 留空并停在 `Gate (Increment → Test)` 前

## 4. Increment

### 提交清单（分支 `claude/sprint-53-modular-architecture-cccc0f`，基线 `4f58b4d`）

| 切片 | 提交 SHA | 核心改动 |
| --- | --- | --- |
| S1 | `6083e09` | `dsh/{index,chunks,commitments}.js` → `dsh/src/`（仅更新 `index.js:62` `plugin` URL 为 `../../plugins/ideo-scrum/`）；`package.json` `exports["."]` 指向 `./dsh/src/index.js`、`files` 删 `"dsh/"` 改为正向白名单；`scripts/check_pack.mjs` 实施 `dsh/` 路径闭包规则与 35 项 selftest（`cordis.patch.yml` 留根 0 B 改动） |
| S2 | `12a72c6` + `56aaf28` | `plugins/ideo-scrum/hooks/commitments.sh` 拆为 87 行薄入口（0-fork `$0` 反斜杠折叠 + `${HOOK_DIR%/}` + POSIX `command .` 不可读/缺失静默 fail-safe）+ `hooks/lib/{path,json,compact,state,tracks,render,routing,handlers}.sh` 8 模块（61 函数逐字节保留）；`S47-01` 扩至全 9 个 `.sh`、`RL2` 直源 `lib/path.sh`、新增 `S53-01` 8 模块全载与逐一缺库 fail-safe 测试 |
| S3 | `aa00fdf` | `scripts/check_dsh.mjs` 拆入 `dsh/test/`（4 文件）与 `scripts/hooks_test/`（7 文件）+ 10 行薄聚合 `scripts/check_dsh.mjs`；新增 `S53-02` 静态 `import` 与磁盘 `*.test.mjs` 集合 100% 机械等价校验（`assert.*` 断言总数 `606 → 619`，`+13`，零删减） |
| S4 | `0b184b6` | `scripts/board_check/check.py` 拆为 10 个包模块（`__init__`/`constants`/`discovery`/`parser`/`how_table`/`validator`/`fixtures_helper`/`selftest_{core,rules,live}.py`）+ 薄 CLI/门面 `check.py`（`-I` `sys.path` 引导 + 完整公开符号 re-export），新增 `spec_from_file_location`（`bc` / `board_check_check`）契约用例（242 → 246） |
| S5 | `4834ee4` | 同步 `.github/workflows/ci.yml`（双 JS 入口 + `pipefail`/`NO_COLOR` + 0 fail/0 skip 集合等价校验；`board_check` `selftest` + 基于 `fixtures/acme` 与 `$RUNNER_TEMP` 的 `ref`/`check`）、`AGENTS.md`、`README*.md`、`docs/maintaining*.md` 及 `docs/monorepo-scrum-design.md` 活路径 |

### 本地开发自检证据（锚定 `4834ee4` / `56aaf28`）

- **JS 双入口与集合等价**：
  - `node --test dsh/test scripts/hooks_test`：**73/73 pass**（0 fail / 0 skip，S3 实测 93.1s，最终全套复跑 118.9s）；
  - `node --test scripts/check_dsh.mjs`：**73/73 pass**（0 fail / 0 skip，188.7s / 258.3s）；
  - 机械比对两入口测试名集合：`exact_equal=True`（73 == 73），`S53-02` 磁盘 `*.test.mjs` 与聚合导入集合 100% 一致；
  - `56aaf28` 加固后复跑全部 9 个测试文件 **73/73 pass**（`21 + 14 + 38`）并经 `/usr/bin/dash -n` 与 `/usr/bin/dash` 实时 `SessionStart` 验通。
- **Windows Git Bash `S47-39` 千目录延迟实测（未改 `<1.2s` 门槛）**：`SessionStart = 2167 ms`（`<10s`）、已锁 `UserPromptSubmit = 475 ms`（`<1.2s`）、已锁斜杠命令 `= 875 ms`（`<1.2s`）。
- **`board_check` 与 `stranger_test`（`python -X utf8 -I`）**：
  - `python -X utf8 -I scripts/board_check/check.py selftest`：**246/246 ok**（0 failures，含 4 项 `spec_from_file_location` 门面符号与往返用例）；
  - `ref` + 模板注入 + `check`（`fixtures/acme` → `$TEMP`）：**`ok: true`，0 errors，0 warnings**；
  - `python -X utf8 -I -B scripts/stranger_test/driver.py selftest`：**ok（0 failures）**，零改动 `scripts/stranger_test/`；
  - `python -X utf8 -I plugins/ideo-scrum/board/scrum-board-server.py --selftest`：**67/67 ok**。
- **打包、发版、双语文档与插件严格校验**：
  - `node scripts/check_pack.mjs`：**85 entries / 0 errors**（0 个 `dsh/test/` 文件入包）；`--selftest`：**35/35 ok**（≥30）。**事实澄清**：经核实基线 `package.json` `files` 与 `npm pack` 清单，`plugins/ideo-scrum/hooks/` 仅随 Claude Code 市场插件分发、原本不在 DSH npm tarball 内（基线 `hooks in tarball: []`），本期维持该边界，由 `claude plugin validate --strict`、`S47-01` 与 `S53-01` 覆盖 `hooks/lib/*.sh`。
  - `node scripts/check_release.mjs`：**ok（v0.10.2）** + `--selftest`：**12/12 ok**；
  - `python -X utf8 -I scripts/check_docs.py`：**53 links / 0 errors** + `--selftest`：**17/17 ok**；
  - `claude plugin validate --strict plugins/ideo-scrum` 与 `.`：**双通过**（独立 Haiku `plugin-dev:plugin-validator` 留由 Master 在 `## 5. Test` 执行）。
- **边界与运行态声明**：
  - 冻结文件对比 `4f58b4d` 均为 **`0 B` diff**：`scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`、`plugins/ideo-scrum/board/scrum-board-server.py`、`cordis.patch.yml`、`plugins/ideo-scrum/.claude-plugin/plugin.json`；
  - 本机无 DSH `0.2.x` 运行态，DSH 侧经 Node ESM 合约与 `apply()` 模拟测试验证（`cordis.patch.yml` 保持仓根未动）。
- **审阅返修（`1f95223`）**：吸收 `GPT-6.3 Astra` 全量 6 项 P2 + 2 项卫生项（`monorepo-locking` 解构 `rmRetry`、`ci.yml` 全 6 项计数与 `dash`/`mawk` 强校验、`S53-02` 剥离注释/字串、`package.json exports["."]` 双端强校、`board_check` 多 worktree `sys.modules` 隔离与冷启动 `-I -B` 63 符号门面、`S53-01` 增 `command .` 返回非零与目录占位 lib 容错、`check_pack` 归并多重 `./`、清 7 处 EOF 空行），复验 `dsh/test + monorepo-locking` 32/32、其余裁剪文件 14/14、`check_pack` 85/0 + `--selftest` 37/37、`board_check selftest` 248/248、`driver.py` ok、`git diff --check main..HEAD` 0 输出。

Gate (Increment → Test): 2026-12-30T00:05:00+08:00 — Master 依 PO 2026-12-29T19:05:16+08:00 全权授权签发通过，冻结产物代码基线 `56aaf28`（含增量证据 `6e69147`，全部冻结文件 `0 B` diff），正式进入 Master 独立三层 5. Test

## 5. Test

- **验收范围与基线**：首轮独立三层验收锚定 `56aaf28`（日志 `6e69147`），吸收 `GPT-6.3 Astra` 全部 6 项 P2 + 2 项卫生项返修后终验锚定 **`1f95223`**（日志 `4e376cc`）。全部 6 份冻结文件（`scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`、`plugins/ideo-scrum/board/scrum-board-server.py`、`cordis.patch.yml`、`plugins/ideo-scrum/.claude-plugin/plugin.json`、`.claude-plugin/marketplace.json`）对比 `main` 均为 `0 B` diff；`git diff --check main..HEAD` 零输出退出 0；版本号保持 `0.10.2` 未改。
- **Layer ① 独立确定性全量验证（Master 实跑，锚定 `1f95223`）**：
  - **JS 双入口与 6 计数名称集合等价**：`node --test dsh/test scripts/hooks_test` **73/73 pass**（85s，0 fail / 0 cancelled / 0 skipped / 0 todo）；`node --test scripts/check_dsh.mjs` **73/73 pass**（176s，0 fail / 0 cancelled / 0 skipped / 0 todo）；两入口测试名集合 `exact_equal=True`（73 == 73，目录入口实测耗时减半）。
  - **打包 / 发版 / 文档 / 插件校验**：`node scripts/check_pack.mjs` **85 entries / 0 errors**（0 个 `dsh/test/` 入包，校验 `package.json exports["."]` 在包内）+ `--selftest` **37/37 ok**；`node scripts/check_release.mjs` **ok (`0.10.2`)** + `--selftest` **12/12 ok**；`python -X utf8 -I scripts/check_docs.py` **53 links / 0 errors** + `--selftest` **17/17 ok**；`claude plugin validate --strict plugins/ideo-scrum` 与 `.` 双通过；`/usr/bin/dash -n` 校验全部 9 个 `.sh` 文件通过。
  - **Python 看板与陌生人测试**：`python -X utf8 -I -B scripts/board_check/check.py selftest` **248/248 ok**（含冷启动 `-I -B` 子进程 63 公开门面符号与多 worktree `sys.modules` 隔离验证）；`fixtures/acme` `ref` → 模板注入 → `check` **0 errors / 0 warnings**；`scrum-board-server.py --selftest` **67/67 ok**；`python -X utf8 -I -B scripts/stranger_test/driver.py selftest` **ok（0 failures）**。
  - **独立 Haiku `plugin-dev:plugin-validator`**：**PASS**（0 严重问题，2/2 manifest 有效，9 个 `.sh` 全 LF/POSIX、0 非 POSIX 语法/0 `find`/0 密钥泄漏，116/116 技能相对路径全部解析通过）。
- **Layer ② 跨模型白盒审阅（`GPT-6.3 Astra` `codex-review` `max` 档，只读，Job `cr-20261229T160533Z-6fcf05d2`，锚定 `main..56aaf28`）**：
  - **结论：0 P0 / 0 P1**。确认 `dsh/src/{chunks,commitments}.js` 逐字节一致、`dsh/src/index.js` 仅改插件 URL、61 个 hook 函数逐字节保留、63 个 `board_check` 非自测函数 AST 与 56 处模块赋值未变、676 条自测语句完整保留、零 `PBI-124`/`PBI-155` 语义串界。
  - **6 项 P2 + 2 项卫生项已全部修复（`1f95223`）并由 Master 逐行 diff 审阅及全量回归核销**：① `monorepo-locking.test.mjs` 解构 `rmRetry` 修复 `S47-16` 清理回退路径；② `ci.yml` 校验全部 6 项 Node 汇总计数（`tests==pass==len(names)>=73`、`fail/skipped/cancelled/todo==0`）与 `S53-02` 剥离注释/字串；③ `bundle.test.mjs` 与 `check_pack.mjs` 双端强校 `package.json exports["."]`；④ `board_check/check.py` 多 worktree `sys.modules` 隔离；⑤ `selftest_live.py` 升级为冷启动 `-I -B` 子进程全量 63 公开符号与多 worktree 验证；⑥ `ci.yml` 强制校验 `/bin/sh -> dash` 与 `awk -> mawk`，`S53-01` 补 `command .` 返回非零与目录占位 lib 容错；⑦ `check_pack.mjs` 归并多重 `././` 并补负例；⑧ 清除 7 处 EOF 尾部空行。
- **Layer ③ 实机探针与风险闭环**：
  - `/usr/bin/dash` 实跑缺失模块 fail-safe（`rc=0 / 0 B stdout / 0 B stderr`）与正常 `SessionStart`（`rc=0 / 2365 B / 0 stderr`）通过；
  - 隔离 `claude --plugin-dir "$WT/plugins/ideo-scrum" --setting-sources "" --strict-mcp-config` 实机插件加载与 `SessionStart:startup` 钩子实跑通过（`ideo-scrum@inline 0.10.2`，3 技能 / 3 角色命令 / 1 代理全加载，`hook_response exit_code=0, stdout_len=1357, stderr=""`）；
  - 本机无 DSH `0.2.x` 运行态（`cordis.patch.yml` 留仓根未动），DSH 侧经 Node ESM 合约、`apply()` 模拟与 `npm pack` 实清单验证；Ubuntu 真实 `dash` + `mawk` + Node 22 全套验证经 GitHub PR 云端 CI 闭环。

Gate (Test → Close): 2026-12-30T00:30:00+08:00 — Master 依 PO 2026-12-29T19:05:16+08:00 全权授权签发通过（三层独立 5. Test 锚定 `1f95223` 全绿、Astra 0 P0/0 P1 且 6 P2 + 2 卫生项全核销）；准予推送分支开 PR、验通 Ubuntu 云端 CI 后合入 `main` 并完成本地收官（不改版本号、不打发版 tag，Review & Retro 留待 PO 统一主持）
