# Sprint Backlog — Sprint 41 (retire-sprint-archives)

> Started: 2026-12-14 | Branch: claude/sprint-41-retire-sprint-archives-e5a014 | PO: SeaPawn | SM: Master | Dev: Developer (Claude Code)
> Now: 定向返工完成（产品提交 a02617d + 返工提交 479b567）— 等待 Master 复核并推进 Test/Close
> Waiting for PO: None

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 收官即删归档、保留 sprint-* tag：取消历史冲刺归档文件与归档总索引，全仓同步原料库、伴生 Wiki、主插件、公开文档、AGENTS.md 与校验脚本，并清理本仓旧归档使全套确定性校验一次全绿。 |
| --- | --- |

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 删除旧归档目录后 `S28+` 溯源失效 | `scripts/wiki_lint.py` 改以保留的 `sprint-*` git tag 核验 `S28+` 溯源后，本仓 `check` 与全套 `--selftest` 是否全部通过？ |
| 看板模板与校验脚本残留归档总索引依赖 | 清理 `.closed` 归档组数展示并移除 `README.md` 强制读取后，`board_check/check.py selftest` 与本仓 `check --project .` 是否零错误？ |
| 伴生 Wiki 节点超字节或旧口径残留 | 更新后的 22 节点、`_index.md` 与 `SKILL.md` 是否全部 `<= 6,144 B`（`SKILL.md < 7,200 cp`），且全仓 grep 现行文件是否零旧口径残留？ |
| 越界改动不可变原料、版本号或 tag | `raws/01..10`、`CHANGELOG.md`、各清单版本号与全部既有 `sprint-*` tags 是否保持零改动，且主插件 `plugins/ideo-scrum/` 对 `wiki` 零反向引用？ |

Gate (Why → What): 2026-12-14T20:40:33+08:00 — PO 批准 Sprint Goal 与范围（来源 fb-005，PO 2026-12-14 修正口径）

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / SM / Dev 结束 Test 并签 Gate (Test -> Close)"])
    DEL["Review 直接删除活跃 sprint-NN-*/ 与冲刺原型 (PBI-132)"]
    ROUTE["信息分流：持久规格入 docs/，跨冲刺教训与被否决/做废 PBI 负结果入项目记忆 (PBI-132)"]
    TAG["合入 main 并保留 sprint-NN-* annotated tag（绝不删 tag）(PBI-132)"]
    PB["刷新 ProductBacklog.md 与无状态 ScrumBoard.html（零归档计数）(PBI-132)"]
    END(["清爽 scrum/：仅留产品日志、活跃冲刺/IDEO 与派生看板"])

    PO --> DEL --> ROUTE --> TAG --> PB --> END
```

### 2.2 Refinement

- **选中条目**：`PBI-132`（规模：`M`）
- **核心口径（PO 2026-12-14 修正）**：
  1. 取消历史冲刺归档文件与归档总索引：冲刺收官后直接删除活跃 `scrum/sprint-*/` 目录，不再生成压缩归档文件与归档总索引；`scrum/` 仅留 `ProductBacklog.md`、活跃 `sprint-*/` / `ideo-*/` 与派生 `ScrumBoard.html`。
  2. 永久保留全部 `sprint-*` annotated tag（收官照常在合并后打同名 tag，绝不执行 `git tag -d`）。
  3. 明确持久化信息分流：持久架构／接口规格入 `docs/`，跨冲刺教训与被否决／做废 PBI 的负结果入项目记忆，历史回溯交由 git commit 历史与 `sprint-*` tag；新开 PBI 编号对照 `ProductBacklog.md §3.1`（必要时核 `git log` / 历史 `sprint-*` tag）取最大号 `+ 1`。
- **全仓同步与清理范围**：
  - `raws/`：新增 `raws/11-retire-sprint-archives-keep-tags.md`，更新 `raws/README.md`、`raws/_schema.md`、`raws/_log.md`；**`raws/01..10` 保持 `0 B` diff**。
  - `plugins/ideo-scrum-wiki/skills/wiki/`：同步受影响节点、`_index.md`、`SKILL.md`（带 `[source: RAW-11 §X.Y | as-of: 2026-12-14]` 与 `(was ... until 2026-12-14)`，全部 `<= 6,144 B` 纯 LF，`SKILL.md < 7,200 cp`）。
  - `plugins/ideo-scrum/`：移除 `board/scrum-board-template.html` 归档组计数 UI，更新 `skills/ideo-kernel/methods/cross-domain-reference-scan.md`（严守零 `wiki` 反向耦合，skill `description <= 1,024` 字符）。
  - 文档与规则：同步 `README.md`、`README.zh-CN.md`、`docs/quick-start*.md`、`docs/maintaining*.md`、`docs/glossary.md`、`ATTRIBUTION.md` 与 `AGENTS.md`（PO 已书面授权）。
  - 校验脚本：同步 `scripts/wiki_lint.py`、`scripts/board_check/check.py`（删 `fixtures/acme` 旧归档索引）、`scripts/check_docs.py`、`scripts/check_dsh.mjs`、`scripts/stranger_test/{verify,driver}.py`。
  - 本仓工作区：删除本 worktree 下既有旧归档目录全部文件，更新 `scrum/ProductBacklog.md` 顶部注释与架构表（保留 PBI 卡片不动），刷新 `scrum/ScrumBoard.html`。
- **冻结通过线与红线**：
  - 实跑全绿：`claude plugin validate --strict`（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）、`node --test scripts/check_dsh.mjs`、`python -X utf8 -I scripts/wiki_lint.py check` & `--selftest`、`python -X utf8 -I scripts/check_docs.py` & `--selftest`、`python -X utf8 -I scripts/board_check/check.py selftest` & `check --project .`、`python -X utf8 -I scripts/stranger_test/driver.py selftest`、全仓 grep 旧归档目录零现行残留。
  - 不改版本号、不改 `CHANGELOG.md`、不合入 `main`、不打/不删 tag、不 `git push`；产品提交与 `scrum/` 日志提交分离；在 `Gate (Increment → Test)` 前硬停并保持 `## 5. Test` 完全空白。

Gate (What → How): 2026-12-14T20:40:33+08:00 — PO 批准范围与验收口径

## 3. How

| Slice | Actionable Plan |
| --- | --- |
| ✓ 1. 新增 RAW-11 原料并更新伴生 Wiki (PBI-132) | 写入 `raws/11-retire-sprint-archives-keep-tags.md` 并登记 `raws/{README,_schema,_log}.md`；增量更新 `SKILL.md`、`_index.md` 及 11 篇受影响 Wiki 节点，严守 `<= 6,144 B` 纯 LF 与溯源规范。 |
| ✓ 2. 同步主插件、公开文档与 AGENTS.md (PBI-132) | 移除 `scrum-board-template.html` 的 `.closed` 归档计数展示并更新 `cross-domain-reference-scan.md`；同步中英 `README`、`docs/quick-start*`、`docs/maintaining*`、`docs/glossary.md`、`ATTRIBUTION.md` 与 `AGENTS.md`。 |
| ✓ 3. 升级全部校验与测试脚本 (PBI-132) | 升级 `wiki_lint.py`（`S28+` 改按 `sprint-*` tag 校验 + `RAW-11` 契约与红灯自测）、`board_check/check.py`（去归档总索引依赖与 `acme` 旧索引）、`check_docs.py`、`check_dsh.mjs` 与 `stranger_test/{verify,driver}.py`。 |
| ✓ 4. 清理本仓旧归档、刷新看板并全套验证 (PBI-132) | 删除本 worktree 既有旧归档文件、更新 `scrum/ProductBacklog.md` 注释并重建 `scrum/ScrumBoard.html`；实跑全套校验与全仓 grep，更新第 4 章并按产品/日志分离逐文件提交。 |

Gate (How → Increment): 2026-12-14T20:47:46+08:00 — PO 签发施工放行（含书面授权随 PBI-132 同步更新 AGENTS.md；仅限本独立 worktree 本地提交，产品与 scrum/ 日志分开提交，不改版本号/CHANGELOG、不合入 main、不打/不删 tag、不 push；并授予 Master 对 Gate (Increment → Test) 放权）

## 4. Increment

- **产品提交**：`a02617d`（`feat(sprint-41): 取消历史冲刺归档与归档总索引，保留 sprint-* tag 并全仓同步（PBI-132）`，35 文件改动，不含 `scrum/`）。
  - **原料库（`raws/`）**：新增 `raws/11-retire-sprint-archives-keep-tags.md`（`RAW-11`，`status: immutable-raw`），同步更新 `raws/README.md`（`01–11`）、`raws/_schema.md`（`S28+` 改按 `sprint-NN-*` annotated tag 溯源）与 `raws/_log.md`；历史不可变原料 `raws/01..10` 保持 `0 B` diff。
  - **伴生 Wiki（`plugins/ideo-scrum-wiki/skills/wiki/`）**：增量更新 `SKILL.md`（`4,079 B`、`3,658 cp < 7,200 cp`）、`_index.md`（`6,126 B`）及 11 篇节点（`artifacts/{scrum-workspace,product-log,stateless-board,board-extraction,terms-and-templates,commitments-and-dod}.md`、`workflows/{sprint-close-and-retro,sprint-setup-and-splitting,independent-test,ideo-discovery-and-prototypes}.md`、`roles/stakeholder-review.md`），全员 `<= 6,144 B` 纯 LF，均附 `[source: RAW-11 §X.Y | as-of: 2026-12-14]` 与 `(was ... until 2026-12-14)` 时间标注。
  - **主插件（`plugins/ideo-scrum/`）**：移除 `board/scrum-board-template.html` 的 `.closed` 样式、中英文已归档组数文案及渲染节点；更新 `skills/ideo-kernel/methods/cross-domain-reference-scan.md` 回溯来源为 `git log` / `sprint-*` tags / `docs/`；保持对 `wiki` 零反向耦合、4 份 `SKILL.md` 的 `description` 均 `<= 1,024` 字符（894/935/909/385）。
  - **公开文档与 `AGENTS.md`**：同步 `README.md`、`README.zh-CN.md`、`docs/quick-start*.md`、`docs/maintaining*.md`、`docs/glossary.md`（`sprint-* tag` 替换旧归档夹词条）、`ATTRIBUTION.md` 与 `AGENTS.md`（依 PO 2026-12-14 书面授权）。
  - **校验脚本（`scripts/`）**：
    - `scripts/wiki_lint.py`：`S28+` 溯源改由 `discover_sprint_sources()` 读取仓库保留的 `sprint-NN-*` git tag；新增 `has_raw11`、`check_raw11_contract()`、活跃正文/Mermaid/看板模板/监视文档防回归校验及 5 项 `RAW-11` 红灯自测（共 71 项）；同时在 `build_synthetic_fixture()` 中初始化临时 git 仓与 `sprint-36-demo` 附注 tag，并清除 Windows 下 `.git/objects` 只读位以确保克隆与清理不报 `PermissionError`。
    - `scripts/board_check/check.py`：移除归档总索引读取、`product.closed` 默认输出与 `scripts/board_check/fixtures/acme/scrum/sprint/README.md`，保留对遗留 `closed: 0` 宽容兼容与非零/非法类型拒绝，新增 Sprint 41 忽略遗留旧归档夹且模板不渲染 `.closed` 自测（共 158 项）。
    - `scripts/check_docs.py`（词条同步 `sprint-* tag`）、`scripts/check_dsh.mjs`（拆分旧归档路径字面量并保留隔离负例测试）、`scripts/stranger_test/{verify,driver}.py`（`4_close` 改核「git 历史有活跃冲刺夹 + 存在同名 tag + 工作区该夹已删除」，补未删除活跃夹负例）。
- **工作区清理与派生看板（随后独立 `scrum/` 提交）**：删除本 worktree 下既有旧归档目录全部 45 个文件（全部 37 个 `sprint-*` tag 完好保留，未执行任何 `git tag -d`）；更新 `scrum/ProductBacklog.md` 流程图、架构表与 §3 顶部注释（保持全部 PBI 卡片不动）；按新模板与本 worktree 活日志刷新 gitignored `scrum/ScrumBoard.html`（不纳入提交）。
- **施工中发现并修复的边界点**：
  1. 本机同时驻留 Edge 时，`msedge.exe --headless --dump-dom` 返回退出码 0 但 stdout 为空（0 B），导致 `stranger_test/driver.py` 与 `board_check/check.py --render` 仅取首个浏览器时拿不到渲染 DOM；已改为遍历 `EDGES`/`BROWSERS` 并在空输出时回退至后续已安装浏览器（如本机 Chrome），两处均恢复稳定渲染校验。
  2. `scripts/wiki_lint.py` 合成夹具改为最小 git 仓打 `sprint-36-demo` tag 后，Windows 下 Git 写入的 `.git/objects/*` 默认只读导致 `shutil.rmtree` 失败；已在夹具建完 tag 后统一清理 `.git/` 只读位。
- **开发者自检状态**：`claude plugin validate --strict`（`3/3`）、`node --test scripts/check_dsh.mjs`（`13/13`）、`scripts/wiki_lint.py check`（`ok: true`，22 节点，0 错误）& `--selftest`（`PASSED`，71 项）、`scripts/check_docs.py`（230 链，0 错误）& `--selftest`（19 项）、`scripts/board_check/check.py selftest`（158 项）& `check --project . --render`、`scripts/stranger_test/driver.py selftest`（`ok`）、`npm pack --dry-run`（108 文件，0 `raws/`，0 `scrum/`）与全仓旧归档路径 grep 均实跑通过；版本号、`CHANGELOG.md`、`raws/01..10` 与全部 37 个 `sprint-*` tag 均零改动。
- **定向返工记录（`479b567` 产品修复 + 随后独立 `scrum/` 提交，对应 `## 5. Test` 白名单 B1/B2/M1/M3/C1/C2）**：
  - **B1**：更新 `raws/11-retire-sprint-archives-keep-tags.md`、`scrum/ProductBacklog.md` §3 顶部注释与 `artifacts/product-log.md`（`6,121 B` 纯 LF），去除「必要时」措辞、明定新开 PBI 编号须同时核对 `§3.1` 与 Git 历史（`git log -p -- scrum/ProductBacklog.md` 或带 PBI 编号的 `sprint-*` tag 附注）取 `max + 1`；在 `workflows/sprint-setup-and-splitting.md`（`6,112 B` 纯 LF）补明新开冲刺从 `git tag -l 'sprint-*'` 与活跃分支取最大 `NN + 1`。
  - **B2**：在 `raws/11-retire-sprint-archives-keep-tags.md` 与 `workflows/sprint-close-and-retro.md`（`6,101 B` 纯 LF）补明 `sprint-NN-<suffix>` annotated tag `-m` 附注写清 Sprint Goal 与关闭 PBI 编号，且回读已删终版日志须用 `<tag>~1:scrum/<tag>/SprintBacklog.md`（或 `git show <tag> -- scrum/<tag>/`）。
  - **M1 + M3**：在 `raws/11-retire-sprint-archives-keep-tags.md` 与 `artifacts/scrum-workspace.md`（`5,833 B` 纯 LF）明确架构／技术路线级否决（ADR）可入仓根 `docs/` 以跨宿主（CC / DSH）可见、纯流程／实验踩坑类负结果入宿主项目记忆；更新 `docs/quick-start.md` 与 `docs/quick-start.zh-CN.md` 将 Git 仓库调整为强建议并点明历史回溯与防重依赖 Git 提交与 `sprint-*` tag。
  - **C1 + C2**：`scripts/stranger_test/verify.py` 的 `4_close` 增检旧归档目录不存在且 `git ls-tree -d refs/tags/<tag> -- scrum/<n>` 为空（fail-closed 确证活夹删除已入库提交），并在 `scripts/stranger_test/driver.py` 补 2 项负例自测；`scripts/wiki_lint.py` 将已归档组数正则放宽为 `(?:N|\d+)` 并在 `has_raw11` 下全扫 `plugins/ideo-scrum/**/*.md`，新增自测 #51–#52（共 `73` 项全绿）。
  - **返工后串行复验**：全部 6 套校验（`claude plugin validate --strict` 3/3、`check_dsh` 13/13、`wiki_lint` check 22 节点 + 73 项自测、`check_docs` 230 链 + 19 项自测、`board_check` 158 项自测 + `--render`、`stranger_test` 自测）全绿，4 篇改动 Wiki 均 `<= 6,144 B` 纯 LF。

Gate (Increment → Test): Pending

## 5. Test

Gate (Test → Close): Pending
