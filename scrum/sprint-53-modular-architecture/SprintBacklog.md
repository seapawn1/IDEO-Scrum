# Sprint Backlog — Sprint 53 (modular-architecture)

> Started: 2026-12-29 | Branch: claude/sprint-53-modular-architecture-cccc0f | PO: SeaPawn | SM: Master | Dev: IDEO-Scrum # [dev]-Sprint 53
> Now: How — Master 依 PO 全权授权落盘 1. Why 与 2. What 并签发 Gate (What → How)，交 Developer 拟定 ## 3. How
> Waiting for PO: None（PO 已于 2026-12-29T19:05:16+08:00 全权授权 Sprint 53 至 PR 合并本地收官，Review & Retro 留待三期结束后统一主持）

## 1. Why

### 1.1 Sprint Goal

| Commitment | 纯粹单插件核心仓完成模块化架构升级：`dsh/` 收拢为 `src/` + `test/` + `locale/`，3,283 行单体钩子 `plugins/ideo-scrum/hooks/commitments.sh` 与两座巨型测试/校验文件（188 KB `scripts/check_dsh.mjs`、234 KB `scripts/board_check/check.py`）按职责拆分为清晰小模块，AI 修改或排障只需按需读对应模块，且零行为回归、零测试削弱、全套本地与 Ubuntu 云端 CI 全绿。 |
| --- | --- |

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 移动 `cordis.patch.yml` 至 `dsh/` 会触及本机无法验证的 DSH `0.2.x` `baseUrl` 路径假设（`./plugins/...` vs `../plugins/...`，而 `fb-018` 留归 `PBI-100`）；`dsh/src/index.js` 相对路径多升一级易指偏 | 保持 `cordis.patch.yml` 留在仓根不动、同步修正 `dsh/src/index.js` 与 `package.json` 正向白名单（`dsh/src/`、`dsh/locale/`）后，DSH 集成测试与 `check_pack.mjs`（确认 `dsh/test/` 0 文件入包）是否全绿？ |
| 拆分 3,283 行 `commitments.sh` 为 `hooks/lib/*.sh` 在 Windows Git Bash 下若误用 `$(dirname "$0")` fork 或未折叠反斜杠会打穿 `S47-39`（`<1.2s`）延迟红线或破坏 `RL2` 单测，且静态护栏若只扫入口文件会放行子模块里的 bashism/CRLF/旧词 | 采用 0-fork 纯 POSIX `$0` 反斜杠折叠解析 `HOOK_DIR`、将静态护栏（LF、`sh -n`、禁 `find`/bashism/旧词）覆盖全部 `hooks/lib/*.sh` 且适配 `RL2` 后，全量钩子测试与 `S47-39` 延迟门、Haiku `plugin-validator` 与 Ubuntu 真 `dash`/`mawk` CI 是否全部通过？ |
| 拆包 234 KB `scripts/board_check/check.py` 在 Python `-I` 隔离模式下易触发 `ModuleNotFoundError`，且 `stranger_test/{driver,verify}.py` 通过 `importlib` 动态加载并直取模块符号 | 在 `board_check/check.py` 顶部引导 `sys.path` 并完整 re-export 全部公开符号后，`python -X utf8 -I scripts/board_check/check.py selftest`（`≥242`）与 `driver.py selftest` 是否零修改通过？ |
| 拆分 188 KB `scripts/check_dsh.mjs` 易在搬迁中漏掉用例或产生测试软腐烂 | 拆包为 `dsh/test/*.test.mjs` + `scripts/hooks_test/*.test.mjs`（保留薄聚合入口 `scripts/check_dsh.mjs`）后，直接按目录运行与经薄入口运行是否均保住全部 `≥69` 项测试零失败、零跳过？ |

Gate (Why → What): 2026-12-29T22:59:30+08:00 — Master 依 PO 2026-12-29T19:05:16+08:00 全权授权签发通过

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    DEV(["AI / 维护者修改或排障"])
    DSH["1. dsh/ 清晰分层：dsh/src/ + dsh/test/ + dsh/locale/，正向白名单零测试入包（PBI-156）"]
    HK["2. commitments.sh 薄入口 + hooks/lib/*.sh 8 个纯 POSIX 模块，全量静态护栏覆盖（PBI-156）"]
    TST["3. check_dsh.mjs 拆入 dsh/test/ + scripts/hooks_test/（保薄入口 + 目录并行跑测）（PBI-156）"]
    BC["4. board_check/ 按职责与 selftest 拆包，兼容 python -I 与 stranger_test 门面（PBI-156）"]
    CI["5. 同步 ci.yml、check_pack.mjs、AGENTS.md 与维护文档，全套本地 + Ubuntu CI 全绿"]
    E(["模块化低上下文高可维护核心仓，零行为回归、零测试削弱"])

    DEV --> DSH --> CI
    DEV --> HK --> CI
    DEV --> TST --> CI
    DEV --> BC --> CI
    CI --> E
```

### 2.2 Refinement

- **唯一选入条目**：`PBI-156`（独立估模：`L`），纯架构模块化重构（零功能需求扩张、零版本号改动、不动暂缓的 `PBI-100` `baseUrl` / `PBI-124` / `PBI-155`）。
- **Master 依 PO 全权授权拍板的 3 项边界决策**：
  1. **`cordis.patch.yml` 留在仓根不动**：规避无法在本机实测验证的 DSH `0.2.x` `baseUrl` 风险（PO 精化原话已允许放仓根）；`dsh/` 源码收拢至 `dsh/src/`，DSH 测试落 `dsh/test/`，`package.json` `files` 改用正向白名单 `"dsh/src/"`、`"dsh/locale/"`（物理杜绝测试入包）。
  2. **测试入口双兼容 + 目录并行加速**：保留薄聚合入口 `scripts/check_dsh.mjs`（~20 行，保证 `node --test scripts/check_dsh.mjs` 100% 兼容跑全 `≥69` 项），同时 `.github/workflows/ci.yml` 改跑 `node --test dsh/test scripts/hooks_test`（跨平台支持 Windows/Ubuntu 且可文件级并行）；两种调用方式均须在自检与验收中跑绿。
  3. **文档与 `AGENTS.md` 同步边界**：授权同步更新 `AGENTS.md`（仓库导航与校验命令）、`README.md`、`README.zh-CN.md`、`docs/maintaining.md`、`docs/maintaining.zh-CN.md` 与 `.github/workflows/ci.yml`；`docs/monorepo-scrum-design.md` 等历史规格保留原叙事，仅在活路径会造成误导处微调。
- **冻结与操作边界**：`scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`、`plugins/ideo-scrum/board/scrum-board-server.py` 保持 `0 B` diff；不改版本号、不打 tag、不 `git push`、不开 PR。

#### PBI-156: 架构模块化重构（`dsh/`、`hooks/commitments.sh`、`scripts/check_dsh.mjs`、`scripts/board_check/`）

- **规模**：L
- **验收标准（AC）**：
  1. **`dsh/` 分层与打包白名单**：`dsh/{index.js,chunks.js,commitments.js}` 迁入 `dsh/src/`（`dsh/src/index.js` 更新 `plugin` URL 为 `../../plugins/ideo-scrum/`）；`cordis.patch.yml` 留仓根不动、`dsh/locale/` 不动；`package.json` 更新 `exports["."]` 为 `./dsh/src/index.js`、`files` 改用正向白名单 `"dsh/src/"` 与 `"dsh/locale/"`；`scripts/check_pack.mjs` 更新精确路径并新增 `dsh/test/` 与 `*.test.mjs` 负向断言及 selftest（`≥30` 项，`npm pack` 确认 `dsh/test/` 0 文件入包）。
  2. **`hooks/commitments.sh` 模块化拆分**：3,283 行单体拆为薄入口 `plugins/ideo-scrum/hooks/commitments.sh`（~85 行，0-fork 纯 POSIX `$0` 反斜杠折叠求 `HOOK_DIR`、按序 `. "${HOOK_DIR}/lib/<mod>.sh" || exit 0`、保留末尾精确两行 `main 2>/dev/null` + `exit 0`）+ `plugins/ideo-scrum/hooks/lib/*.sh`（8 个高内聚模块：`path.sh`、`json.sh`、`compact.sh`、`state.sh`、`tracks.sh`、`render.sh`、`routing.sh`、`handlers.sh`）；全部 `*.sh` 严守纯 POSIX `sh`、纯 LF、零 `find`、零 `local`/bashism、零行为偏移，静态护栏（纯核心扫描与 `S47-01`）扩展覆盖全部 `hooks/lib/*.sh`，`RL2` 适配直接 `source lib/path.sh`；通过 `claude plugin validate --strict` 与 Haiku `plugin-dev:plugin-validator`。
  3. **`scripts/check_dsh.mjs` 拆包**：按域拆入 `dsh/test/{helpers.mjs,bundle.test.mjs,commitments.test.mjs,chunks.test.mjs}` 与 `scripts/hooks_test/{helpers.mjs,parity-dod-risks.test.mjs,compact-role.test.mjs,edge-variants.test.mjs,monorepo-locking.test.mjs,monorepo-security.test.mjs,monorepo-regressions.test.mjs}`，保留薄聚合入口 `scripts/check_dsh.mjs`；`node --test dsh/test scripts/hooks_test` 与 `node --test scripts/check_dsh.mjs` 均跑通全部 `≥69` 项测试（0 失败、0 跳过、零断言削弱）。
  4. **`scripts/board_check/` 拆包**：将 4,288 行 `check.py` 拆为包结构（`__init__.py`、薄 CLI 与公开符号门面 `check.py`、`constants.py`、`discovery.py`、`parser.py`、`how_table.py`、`validator.py`、`fixtures_helper.py`、`selftest_core.py`、`selftest_rules.py`、`selftest_live.py`）；`python -X utf8 -I scripts/board_check/check.py check|ref|selftest`（`≥242` 项）与 `python -X utf8 -I -B scripts/stranger_test/driver.py selftest` 均 100% 零修改通过。
  5. **文档、CI 与全仓回归**：同步更新 `.github/workflows/ci.yml`、`AGENTS.md`、`README*.md`、`docs/maintaining*.md`（按需微调 `docs/monorepo-scrum-design.md` 活路径）；全套检查全绿（`node --test dsh/test scripts/hooks_test`、`node --test scripts/check_dsh.mjs`、`check_docs.py` + `--selftest`、`board_check` `check` + `selftest`、`scrum-board-server.py --selftest`、`check_pack.mjs` + `--selftest`、`check_release.mjs` + `--selftest`、`driver.py selftest`、双 `strict` 校验与 Haiku `plugin-validator`），零死链、零过时路径、代码与注释克制精炼。

Gate (What → How): 2026-12-29T22:59:30+08:00 — Master 依 PO 2026-12-29T19:05:16+08:00 全权授权采纳 Developer 审计建议并签发，放行进入 How

## 3. How

| Done | Slice | Actionable Plan |
| :---: | --- | --- |

Gate (How → Increment): Pending

## 4. Increment

Gate (Increment → Test): Pending

## 5. Test

Gate (Test → Close): Pending
