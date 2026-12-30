# Sprint Backlog — Sprint 55 (gate-simplify)

> Started: 2026-12-30 | Branch: claude/sprint-55-gate-simplify-98a04c | PO: SeaPawn | SM: Master | Dev: Developer (Sprint 55)
> Now: Test 独立验收已通过（Master 审计 `8d3c34c` 全部 15 份文件 diff、4 项 P1 闭环与防测试软腐烂并全量复跑 11 项冻结校验全绿），正式进入 Sprint Review
> Waiting for PO: 审阅并批准合入 `main`（`refs/heads/claude/sprint-55-gate-simplify-98a04c`）与收官清理，以及确认后续是否发新版本（如 `v0.10.5`）或留待本批统一推送

## 1. Why

### 1.1 Sprint Goal

| 承诺 | **阶段门一眼看清、零套话**：Sprint 与 IDEO 日志里的每道阶段门像 `How` 切片表一样在扫读中瞬间分清是否已放行，不再被时间戳、签发人或固定套话淹没；只读看板、双端模板与校验忠实反映每道门的开合且不破坏既有日志兼容，扫一眼就能知道推进到哪一道门。 |
| --- | --- |

> **背景与边界（表外）**：PO 日常口头拍板、AI 落盘，痛点在于 `.md` 中 Gate 混在正文中不显眼且元信息冗余（时间戳由 Git 历史承载、签发人默认为 PO、`git scope` 默认仅本地提交、驳回理由留正文/对话）。「一点击穿唤醒 AI 会话」与「减少 Gate 签发零碎 commit」单留作后续议题，不纳入本冲刺；看板继续保持纯只读。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 极简无尾文 Gate 触发常驻看板半写护栏或悬停错显（一手源码审计：`scrum-board-server.py:1939,1949` 缺冒号或空尾文会锁 `stale: true`，`scrum-board-template.html:830` 空尾文已签门 tooltip 会误显 `Pending`） | 当日志使用无时间戳、无签发人的极简已签/未签 Gate 时，常驻看板能否正常清除 `stale` 并准确展示开合状态与悬停提示，同时在真实半截断写时仍护住旧快照？ |
| 新 Gate 格式与 `## 3. How` 表格边界或历史日志兼容互相干扰（一手源码审计：`GATE_LEAD_RE` / `HOW_CLOSE_ANCHOR_RE` 负责截断 `How` 表，且旧分支与 `scripts/stranger_test/verify.py` 仍含旧式冒号 Gate） | `scrum-board-server.py`、`scripts/board_check/` 与 `scripts/stranger_test/verify.py` 三处解析是否保持一致：不吞表、不与 `How` 列 `✓` 混淆、继续向后兼容旧式冒号 Gate 与拒签语，且 IDEO `<Next mode or Close>` 未替换时强制未签？ |
| 去掉 Gate 行内显式 `git scope` 与驳回说明后，执行期授权边界或退回状态被误读（二手流程推断：`quick-start` 强调 `How → Increment` 授权边界，且退回返工门必须未开） | 在默认 Gate 行不堆叠时间戳、签发人、git 范围与驳回长文的前提下，默认本地提交边界与退回返工状态在真实冲刺与陌生人检验中是否做到零误放行且一眼可读？ |

Gate (Why → What): 2026-12-30T07:43:39+08:00 — PO 批准 Why 并放行进入 What

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    A(["PO 与 AI 协作者"]) --> S1["1. 按模板创建 Sprint 或 IDEO 日志 (PBI-155)"]
    S1 --> S2["2. PO 口头拍板，AI 以极简状态标记更新 Gate (PBI-155)"]
    S2 --> S3["3. PO 扫读 .md 日志，瞬间分清每道门开合状态 (PBI-155)"]
    S3 --> S4["4. 只读看板与校验脚本忠实提取并兼容旧日志 (PBI-155)"]
    S4 --> E(["5. 全程零套话、零半写卡死，清晰推进至下一阶段"])
```

### 2.2 Refinement

选中条目：PBI-155

- **规模估时**：`S`（前提：看板 JSON schema 维持二态 `signed: bool` 且看板维持纯只读；若扩展第三态 UI 则升为 `M`）。
- **验收标准（仅锁结果与边界，具体 Markdown 符号与排版留到 `3. How` 对比选定）**：
  - **AC-155-1（极简一眼可辨的模板骨架）**：`sprint-backlog-template.md`（5 道 Sprint Gate）与 `ideo-backlog-template.md`（5 道 IDEO 模式 Gate）使用极简视觉状态标记，不要求默认填写时间戳、签发人、`git scope` 固定套话或驳回长文；未签与已签状态在 `.md` 扫读中一眼可辨、且与 `## 3. How` 切片列 `✓` 层次清晰；模板保持零 HTML 注释纯骨架。
  - **AC-155-2（看板纯只读与双解析器 100% 一致）**：`plugins/ideo-scrum/board/scrum-board-server.py` 与 `scripts/board_check/` 对新格式 Gate 的解析结果完全一致；看板严格维持只读（仅 `GET`/`HEAD`，无写回、无前端点签）；空尾文已签 Gate 在 `scrum-board-template.html` 上正确点亮且悬停提示不误显 `Pending`；IDEO 模式门目标仍为 `<...>` 占位符时强制未签（`signed: false, next: ""`）。
  - **AC-155-3（防半写护栏与 `## 3. How` 边界零干扰）**：常驻看板 `WatcherSnapshotState` 对极简无尾文 Sprint/IDEO Gate 正常清除 `stale`，同时在真实半截断写时仍保留上一份有效快照；紧邻 `## 3. How` 表格的新 Gate（含竖线等字符）稳定截断表格、不被误吞，且 `## 3. How` 切片表继续严守列 1 `✓` 契约。
  - **AC-155-4（向后兼容与周边契约同步）**：解析器向后兼容既有旧式冒号 Gate 与拒签语（待 PO 确认）；`dsh/test/bundle.test.mjs` 模板骨架断言与 `scripts/stranger_test/verify.py`（含 `driver.py selftest`）同步支持新 Gate 语义且防未勾误放行。
  - **AC-155-5（双端单源与公开文档一致）**：CC 与 DSH 共用同一份 `plugins/ideo-scrum/` 源码；公开文档（`docs/quick-start.md`、`docs/quick-start.zh-CN.md` 等）中与新 Gate 极简边界冲突的说明同步校准，零死链、无旧值残留。
- **红线与非目标**：
  - 看板保持纯只读；不做点击回写、不做跨会话唤醒；不改变 Gate commit 粒度规范（两项留待后续登记 Backlog）。
  - `plugins/ideo-scrum/` 保持纯核心零反向耦合；不触碰 `AGENTS.md`、`CLAUDE.md`、`scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`（收官 Review 再刷新）与 `docs/archive/`。
  - 保留 `scripts/board_check/check.py` 公开门面导出契约（`SPRINT_GATE_SPECS`、`match_sprint_gate`、`match_ideo_gate`、`is_gate_signed`、`sprint_gates`、`ideo_gates`）。
- **冻结 `## 5. Test` 验证方法与通过线**：
  - 确定性全量验证 0 失败：`claude plugin validate --strict plugins/ideo-scrum`、`claude plugin validate --strict .`、`node --test "dsh/test/*.test.mjs" "scripts/hooks_test/*.test.mjs"`、`node --test scripts/check_dsh.mjs`、`python -X utf8 -I scripts/board_check/check.py selftest`、`python -X utf8 -I plugins/ideo-scrum/board/scrum-board-server.py --selftest`、`python -X utf8 -I scripts/check_docs.py`（含 `--selftest`）、`node scripts/check_pack.mjs`（含 `--selftest`）、`npm pack --dry-run --json --ignore-scripts`、`python -X utf8 -I scripts/stranger_test/driver.py selftest`。
  - 新增专项回归覆盖：极简未签/已签/空尾文/带短注/勾+拒签词防误放行、IDEO `<Next mode or Close>` 占位符拦截、常驻看板半写截断与恢复、`## 3. How` 紧邻新 Gate 截断、Node DOM 悬停提示与状态点、旧冒号格式兼容。
  - 独立审阅闭环：独立检验完整 diff、逐条给出 `§1.2` 三项验证问题的实证结论，并核验 `ProductBacklog.md §1.3` DoD 护栏。
- **已拍板边界（PO 2026-12-30T07:51:50+08:00 批准 What）**：
  1. 旧式冒号 Gate 保持向后兼容读取（含 `GATE_REFUSE_LEAD_RE`）；
  2. 只读看板维持二态 `signed: bool`（仅修空尾文已签门 tooltip，锁定规模 `S`）。

Gate (What → How): 2026-12-30T07:51:50+08:00 — PO 批准 What（规模 S，旧冒号向后兼容 + 看板二态）并放行进入 How

## 3. How

| Done | Slice | Actionable Plan |
| :---: | --- | --- |
| ✓ | 1. 模板与公开文档校准 (PBI-155) | 将 `plugins/ideo-scrum/template/sprint-backlog-template.md`（5 道 Sprint Gate）与 `ideo-backlog-template.md`（5 道 IDEO 模式 Gate）改为极简无加粗 GFM 复选框 `- [ ] Gate (...)`；同步校准 `docs/quick-start.md` 与 `docs/quick-start.zh-CN.md` 中 `Gate (How → Increment)` 默认本地提交边界措辞。 |
| ✓ | 2. 双解析器与常驻半写护栏 (PBI-155) | 同步更新 `plugins/ideo-scrum/board/scrum-board-server.py` 与 `scripts/board_check/{constants,parser,how_table}.py`：支持 `- [ ]` / `- [x]`（含可选加粗与可选 `—` / `:` 短注）及旧冒号格式双解析；`[ ]` 恒判 `signed=False`，`[x]` 保留拒签词（`GATE_REFUSE_LEAD_RE`）与 IDEO `<...>` 目标占位符 fail-closed；更新 `GATE_LEAD_RE`、`HOW_CLOSE_ANCHOR_RE` 与 IDEO `WatcherSnapshotState`（允许复选框空尾文不清错 `stale`，半截未闭合与旧冒号半写继续锁 `stale`）；保持 `check.py` 公开门面导出不变。 |
| ✓ | 3. 只读看板 tooltip 修复 (PBI-155) | 更新 `plugins/ideo-scrum/board/scrum-board-template.html`（`:830` 与 zh/en `STR`），空尾文已签门悬停显示已放行文案而非 `Pending`，严格保持看板只读与二态 `signed: bool` schema 不变。 |
| ✓ | 4. DSH 骨架守卫与陌生人验真对齐 (PBI-155) | 更新 `dsh/test/bundle.test.mjs`（`:294-336`）模板骨架正则与负例；更新 `scripts/stranger_test/verify.py`（`GO_AHEAD_LINE` / `has_granted_go_ahead`）及 `driver.py` selftest 支持复选框 Gate 并防未勾误放行。 |
| ✓ | 5. 夹具更新与全量专项回归 (PBI-155) | 刷新 `scripts/board_check/fixtures/acme/` 示例日志，在 `selftest_rules.py`、`scrum-board-server.py --selftest`、`driver.py selftest` 补齐复选框/空尾文/半写/DOM tooltip/旧兼容专项回归，并跑通 `AGENTS.md` 全部确定性校验集（不动 `scrum/ScrumBoard.html`、冻结文件与 `docs/archive/`）。 |

- **PO 原型拍板（原型 A，无加粗极简 GFM 复选框）**：PO 于 `prototype/gate-checkbox-prototype.md` 实测点击勾选后确认采用无加粗默认版——Sprint 为 `- [ ] Gate (Why → What)` 等 5 行，IDEO 为 `- [ ] Gate (Empathize → <Next mode or Close>)` 等 5 行；默认不填时间戳、签发人、git 范围（默认本地提交）与驳回长文（退回保持未勾、原因留正文/`Now`/对话）；极少数例外可附 `— <短注>` 或 `: <短注>` 收入 `text`；解析器同步兼容无加粗/加粗复选框与旧式冒号 Gate。（一次性原型文件 `prototype/gate-checkbox-prototype.md` 不进入正式增量，开工前清理。）
- **审查比例计划**：本冲刺规模 `S`、改动聚焦且冻结确定性验证与专项边界矩阵；已于开工前完成 1 轮 `fable/max` 独立 Stakeholder 预审（结论 `PASS WITH P1 REVISIONS`，0 P0，下述 4 项 P1 强制纳入现有切片），随后 Developer 执行施工并在 `## 4. Increment` 记录全量校验实证、留空 `## 5. Test` 交 Master 独立验收。

### 3.2 Stakeholder 开工前预审强制修订（P1-1 ~ P1-4，原位纳入现有 5 切片）

- **P1-1（并入切片 4）**：`scripts/stranger_test/verify.py`（`:29-41, :296-313`）补齐拒签词表（含 `退回返工`/`未通过`/`否决`，与看板对齐），且同快照内同一道 Gate 改为**末次生效**（非首个批准即返回）；补「勾选+拒签词」「旧签后新未勾」两组反例。
- **P1-2（并入切片 2 + 5）**：`plugins/ideo-scrum/board/scrum-board-server.py`（`:73-76, :1963-1978, :2729-2753`）明确复选框门须**完整闭合**才算 Sprint `HOW_CLOSE_ANCHOR_RE` 锚点（避免 `- [x] Gate (How → Incre` 误判闭合），IDEO `gate_modes_seen` 计数与正式 matcher 同源；Sprint 与 IDEO 均验证「完整 → 截断保旧 → 完整恢复」，IDEO 另覆盖末模式正文已写但 Gate 未写场景。
- **P1-3（并入切片 2 + 5）**：`plugins/ideo-scrum/board/scrum-board-server.py:936-940` 与 `scripts/board_check/parser.py:400-407` 同步 `_PENDING_PREFIX_RE` 语义（消除 `Pen` 截断前缀双端分歧）；用同一组输入直接断言两端完整 Gate 数组一致（覆盖 `Pen`、`PO`、日期前缀、`[X]`、加粗、双分隔符与带竖线短注）。
- **P1-4（并入切片 4）**：`dsh/test/bundle.test.mjs`（`:294-336`）对两份实际模板（Sprint 5 道 + IDEO 5 道）全部 10 道预期 Gate 分别断言各出现一次、默认未勾且零尾文，保留现有 `How` 三列表与 `Proposal` 位置负例。

Gate (How → Increment): 2026-12-30T08:08+08:00 — PO 按 4 项 Stakeholder P1 修订签发开工；git scope：仅在当前工作树分支 `claude/sprint-55-gate-simplify-98a04c` 本地按切片提交（不 push、不开 PR、不动 `AGENTS.md`/`CLAUDE.md`/`scrum/ProductBacklog.md`/`scrum/ScrumBoard.html`/`docs/archive/`，一次性原型已于开工前清理）

## 4. Increment

### 4.1 冻结产物提交与切片清单

- **分支与工作树**：`claude/sprint-55-gate-simplify-98a04c`（`S:\IDEO-Scrum\.claude\worktrees\sprint-55-gate-simplify-98a04c`），全部仅本地提交（无 push、无 PR、无 tag）。
- **冻结产物代码 SHA**：`8d3c34c`（自开工基线 `666447b` 起共 5 个产品代码切片提交，`15 files changed, +738/-106`；本章节记录单列为后续日志提交，不修改任何产品代码）。

| 切片 | 提交 SHA | 核心变更与对应 P1 修订 |
| :---: | --- | --- |
| 1 | `7d0f4d0` | `sprint-backlog-template.md`（5 道）与 `ideo-backlog-template.md`（5 道）切换为无加粗 GFM 复选框 `- [ ] Gate (...)`；校准 `docs/quick-start.md` 与 `docs/quick-start.zh-CN.md` 的 `Gate (How → Increment)` 默认本地提交边界说明。 |
| 2 | `082d989` | `plugins/ideo-scrum/board/scrum-board-server.py` 与 `scripts/board_check/{constants,parser}.py` 同步支持复选框与旧冒号双解析、`GATE_LEAD_RE` 紧邻 `How` 截断、P1-2 常驻半写护栏（`_is_how_close_anchor` / `_is_incomplete_gate_value` / `_GATE_TRUNCATED_LEAD_RE` / IDEO `gate_modes_seen` 同源 `_parse_ideo_gate`）与 P1-3 `_PENDING_PREFIX_RE` 双端语义同步；保持 `scripts/board_check/check.py` 公开门面导出不变。 |
| 3 | `3983d68` | `plugins/ideo-scrum/board/scrum-board-template.html` 增补 zh/en `gateSigned`（`已放行` / `Signed`）与 `gatePending`（`待放行` / `Pending`），修复空尾文已签门 tooltip 不再误显 `Pending`；维持看板纯只读与二态 `signed: bool` schema。 |
| 4 | `da1a1ed` | `dsh/test/bundle.test.mjs` 实现 P1-4（断言 Sprint 5 道 + IDEO 5 道全部 10 道 Gate 各出现一次、默认未勾且零尾文，保留原有 `How` 负例与 `Proposal` 顺序并新增已勾/尾文负例）；`scripts/stranger_test/{verify,driver}.py` 实现 P1-1（复选框 Go-ahead、对齐拒签词表含 `退回`/`返工`/`未通过`/`否决`/`Pen`、末次生效，及 21 条专项自测）。 |
| 5 | `8d3c34c` | 刷新 `scripts/board_check/fixtures/acme/` 3 份示例日志为复选框 Gate；收紧 `HOW_CLOSE_ANCHOR_RE` 防悬空分隔符；在 `scripts/board_check/selftest_rules.py` 补齐 P1-3 双解析器同输入完整数组一致性断言（含 `Pen`/`PO`/日期前缀/`[X]`/加粗/双分隔符/紧邻 `How` 表带竖线短注/旧兼容末次生效）与 zh/en Node DOM 悬停提示校验；在 `scrum-board-server.py --selftest` 补齐 P1-2 Sprint & IDEO 复选框半写截断、末模式无 Gate、悬空分隔符、`Pen` 前缀与恢复校验。 |

### 4.2 冻结产物全量自检实证（全部运行于 SHA `8d3c34c`）

| 校验项 | 结果 | 实测摘要 |
| --- | :---: | --- |
| `claude plugin validate --strict plugins/ideo-scrum` | PASS | `Validation passed`（`nothing to report`） |
| `claude plugin validate --strict .` | PASS | `Validation passed` |
| `node --test "dsh/test/*.test.mjs" "scripts/hooks_test/*.test.mjs"` | PASS | `73/73` passed，`0` failed |
| `node --test scripts/check_dsh.mjs` | PASS | `73/73` passed，`0` failed |
| `node scripts/check_release.mjs` / `--selftest` | PASS | `ok: true`（`0.10.4`），selftest `12/12` |
| `node scripts/check_pack.mjs` / `--selftest` | PASS | `ok: true`（`85` entries，`4` skillReferenceFiles），selftest `37/37` |
| `npm pack --dry-run --json --ignore-scripts` | PASS | `@seapawn/ideo-scrum@0.10.4`，`entryCount: 85`，`unpackedSize: 711143` |
| `python -X utf8 -I scripts/check_docs.py` / `--selftest` | PASS | `7` docs，`53` links checked，`0` errors；selftest `17/17` |
| `python -X utf8 -I scripts/board_check/check.py selftest` | PASS | `ok`，`291/291` cases，`0` failures（较基线 `248` 新增 `+43`） |
| `python -X utf8 -I plugins/ideo-scrum/board/scrum-board-server.py --selftest` | PASS | `ok`，`75/75` cases，`0` failures（较基线 `67` 新增 `+8` 组 P1-2 护栏） |
| `python -X utf8 -I scripts/stranger_test/driver.py selftest` | PASS | `ok`，`0` failures（含 P1-1 新增 `21` 条复选框/拒签/末次生效断言） |
| `scrum-board-server.py --project . --dump-json` & `board_check.validator.read_project('.')` | PASS | `stale: false`，`errors: []` |

### 4.3 边界与红线核对

- **禁止修改文件**：`git diff --name-only df89c9d..8d3c34c -- AGENTS.md CLAUDE.md scrum/ProductBacklog.md scrum/ScrumBoard.html docs/archive/` 输出为空（`0 B` 改动）。
- **纯核心零反向耦合**：`git diff 666447b..8d3c34c -- plugins/ideo-scrum/` 对 `ideo-scrum-wiki` / `SeaPawn-Memory` / `rules-layer` / `seapawn-plugins` 命中 `0` 条；`git diff --check 666447b..8d3c34c` 无空白或冲突问题。
- **看板只读与门面不变**：`scrum-board-server.py` 仅保留 `GET`/`HEAD`、`signed: bool` 二态 schema，未引入前端点签或写回；`scripts/board_check/check.py` 公开门面导出由 `selftest_live.py` 校验通过。
- **停步边界**：`## 5. Test` 保持完全空白，停于 `Gate (Increment → Test): Pending` 交回 Master 启动独立 Test。

Gate (Increment → Test): 2026-12-30T08:36+08:00 — PO 通知 55 完工、Master 放行并完成独立 Test

## 5. Test

- **独立核验结论（2026-12-30T08:36+08:00，Master 独立执行，被测冻结产品 SHA `8d3c34c`）**：**全部通过（PASS）**，可进入 Sprint Review。
- **逐行 Diff、4 项 P1 预审修订与防测试软腐烂审计（`666447b..8d3c34c`，`15 files changed, +738 / -106`）**：
  - **边界与纯核心红线**：`AGENTS.md`、`CLAUDE.md`、`scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`、`docs/archive/` 均 `0 B` diff；`plugins/ideo-scrum/` 对伴生私有仓零反向耦合；`git diff --check` 零空白/冲突错误；`scrum-board-template.html` 与 `scrum-board-server.py` 严守只读（`GET`/`HEAD`）与二态 `signed: bool` schema，`check.py` 公开门面导出不变。
  - **P1-1（`scripts/stranger_test/{verify,driver}.py`）**：已闭环——对齐拒签词表（含 `退回`/`返工`/`否决`/`未通过`/`待签`/`Pen`）、改为同快照末次生效并新增 21 条专项反例（含勾选+拒签词、旧签后新未勾）。
  - **P1-2（`plugins/ideo-scrum/board/scrum-board-server.py`）**：已闭环——`_is_how_close_anchor` + 收紧后的 `HOW_CLOSE_ANCHOR_RE` + `_is_incomplete_gate_value` + `_GATE_TRUNCATED_LEAD_RE` 拦截截断复选框门与悬空分隔符；IDEO `gate_modes_seen` 改用同源 `_parse_ideo_gate`；新增 8 组 Sprint/IDEO 半写截断、末模式无门与恢复回归。
  - **P1-3（`scrum-board-server.py` vs `scripts/board_check/{constants,parser}.py`）**：已闭环——双端同步 `_PENDING_PREFIX_RE` 与 `is_gate_signed(val, checked)` 完全一致；`selftest_rules.py` 以同输入直接对比两端完整数组（含 `Pen`/`PO`/日期前缀/`[X]`/加粗/双分隔符/紧邻 `How` 带竖线短注/旧冒号兼容）并验证中英文 Node DOM 悬停提示（`已放行`/`待放行`、`Signed`/`Pending`）。
  - **P1-4（`dsh/test/bundle.test.mjs`）**：已闭环——对 Sprint 5 道与 IDEO 5 道全部 10 道门分别断言各出现 1 次、默认未勾且零尾文，保留原有 `How` 负例与 `Proposal` 顺序并补齐已勾/尾文负例（无测试软腐烂）。
- **独立复跑全量冻结验证集（SHA `8d3c34c`）**：
  - `claude plugin validate --strict plugins/ideo-scrum` & `.`：双双 PASS
  - `node --test "dsh/test/*.test.mjs" "scripts/hooks_test/*.test.mjs"`：PASS（`73/73`，`0` failed）
  - `node --test scripts/check_dsh.mjs`：PASS（`73/73`，`0` failed）
  - `node scripts/check_release.mjs` & `--selftest`：PASS（`ok: true`, `0.10.4`；`12/12`）
  - `node scripts/check_pack.mjs` & `--selftest`：PASS（`ok: true`, `85` entries；`37/37`）
  - `npm pack --dry-run --json --ignore-scripts`：PASS（`@seapawn/ideo-scrum@0.10.4`, `85` entries, `222980 B` tarball）
  - `python -X utf8 -I scripts/check_docs.py` & `--selftest`：PASS（`7` docs, `53` links, `0` errors；`17/17`）
  - `python -X utf8 -I scripts/board_check/check.py selftest`：PASS（`291/291`, `0` failures）
  - `python -X utf8 -I plugins/ideo-scrum/board/scrum-board-server.py --selftest`：PASS（`75/75`, `0` failures）
  - `python -X utf8 -I scripts/stranger_test/driver.py selftest`：PASS（`ok`, `0` failures）
  - `scrum-board-server.py --project . --dump-json`：PASS（`errors: []`, `stale: false`, `5/5` blocks, `gates: [T,T,T,F,F]`）
- **§1.2 风险问题实证答复**：
  1. 极简无尾文 Gate 触发半写卡 `stale` 或悬停错显 `Pending` → **yes（已证实解决）**：`server --selftest`（`75/75`）证实极简无尾文复选框门清 `stale`、真实截断/悬空分隔符/`Pen`/末模式缺门保旧快照；Node DOM 实测中英悬停分别为 `已放行`/`待放行` 与 `Signed`/`Pending`。
  2. 与 `## 3. How` 边界、历史冒号日志及 `stranger_test` 互相干扰 → **yes（已证实一致）**：`selftest_rules.py`（`291/291`）与 `driver.py selftest` 实证零空行紧邻 `How` 表带竖线短注不吞表、三处解析器对新复选框与旧冒号格式/拒签语/IDEO `<...>` 占位符 100% 一致。
  3. 去掉行内默认 `git scope` 与驳回套话后授权边界或退回状态被误读 → **yes（静态与陌生人校验已验证，真实新冲刺长期体感待后续观察）**：`docs/quick-start*.md` 已明确勾选 `Gate (How → Increment)` 即默认本地提交范围，且 `verify.py` / 看板对未勾与勾+拒签词零误放行。
- **Output Done 与未覆盖项说明**：全部 4 条 Output Done 护栏通过（源文未动、`docs` 零死链、CC/DSH 单源校验全绿、零泄密）；**未覆盖项**：静态 `scrum/ScrumBoard.html` 刷新按规约留待 PO Review 收官节点在 `main` 上执行；若需发布新版本（如 `v0.10.5`）并刷新本机 CC/DSH 插件缓存，需 PO 在 Review 中另行拍板。

Gate (Test → Close): Pending
