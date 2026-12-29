# Sprint Backlog — Sprint 54 (ideo-kernel-slim)

> Started: 2026-12-30 | Branch: claude/sprint-54-ideo-kernel-slim-f2d4b3 | PO: SeaPawn | SM: Master | Dev: Developer (Sprint 54)
> Now: Test 独立验收全部通过 — `ideo-kernel` 仅留 1–3 条并删第 3 条 Sprint 尾句、`v0.10.4` 全量对齐、`AGENTS.md` 全套确定性校验绿灯，停在 `Gate (Test → Close)` / Sprint Review 门前
> Waiting for PO: 进入 Sprint Review & Retro — 请审阅 diff 并决定签发 `Gate (Test → Close)`、本地合入 `refs/heads/claude/sprint-54-ideo-kernel-slim-f2d4b3` 至 `S:\IDEO-Scrum` `main` 及后续 `v0.10.4` 发版/PR/Tag 授权

## 1. Why

### 1.1 Sprint Goal

| Commitment | **核心 `ideo-kernel` 极简对齐并备妥 `v0.10.4`**：`plugins/ideo-scrum/skills/ideo-kernel/SKILL.md` 的 `Use Protocol` 仅保留 1–3 条并删去第 3 条中的 Sprint 尾句，仓内零死链、零旧引用残留，且 `v0.10.4` 版本清单、双语 README 与 `CHANGELOG.md` 全量对齐并通过 `AGENTS.md` 确定性校验集，照着就能直接进入独立 Test 与后续授权发版。 |
| --- | --- |

### 1.2 Risk & Fear Questions

| Risk | Question |
| --- | --- |
| 删除 `ideo-kernel/SKILL.md` 第 4–6 条与第 3 条 Sprint 尾句后，DSH 分片器单测（如 `chunks.test.mjs` `>=17.5 KB` / `>=3 chunks` 或 `bundle.test.mjs` `>=2 chunks` / `>=60` 相对链接）或文档校验可能因体积或引用变化而红灯 | 瘦身完成且保留 frontmatter 与目录表后，`node --test "dsh/test/*.test.mjs" "scripts/hooks_test/*.test.mjs"`、`node --test scripts/check_dsh.mjs` 与 `python -X utf8 -I scripts/check_docs.py`（含 `--selftest`）是否全部零失败通过？ |
| 升级 `0.10.3` → `0.10.4` 若遗漏 `plugin.json`、`package.json`、中英 `README`、`CHANGELOG.md` 任一处或格式失配，会导致发版与打包检查失败；或施工误触冻结文件 | 全量运行 `node scripts/check_release.mjs`（含 `--selftest`）、`node scripts/check_pack.mjs`（含 `--selftest`）、`npm pack --dry-run --json --ignore-scripts`、`claude plugin validate --strict` 后是否全绿，且 `AGENTS.md`、`CLAUDE.md`、`scrum/ProductBacklog.md` 与 `sprint-kernel/SKILL.md` 均保持 `0 B` diff？ |

Gate (Why → What): 2026-12-30T03:16+08:00 — PO 明确批准直接开冲刺推进

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    A(["PO / 跨宿主使用者"]) --> S1["1. 瘦身 ideo-kernel Use Protocol 仅留 1–3 条并删第 3 条 Sprint 尾句 (PBI-157)"]
    S1 --> S2["2. 审计 frontmatter、校验脚本与单测引用，确认零死链与零旧引用 (PBI-157)"]
    S2 --> S3["3. 对齐 v0.10.4 版本号、双语 README 与 CHANGELOG (PBI-157)"]
    S3 --> E(["全套校验绿灯、停在 Gate (Increment → Test)"])
```

### 2.2 Refinement

| PBI | 概要 | 规模 |
| --- | --- | :---: |
| `PBI-157` | 瘦身 `ideo-kernel` Use Protocol（仅留 1–3 条并删 Sprint 句）并发布 `v0.10.4` | S |

#### PBI-157: 瘦身 `ideo-kernel` Use Protocol（仅留 1–3 条并删 Sprint 句）并发布 `v0.10.4`

- **规模**：S
- **验收标准（AC）**：
  1. `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md` 的 `## Use Protocol` 仅保留第 `1`、`2`、`3` 条，整段删除第 `4`、`5`、`6` 条；第 `3` 条删去 `or staging an expert-interview ritual; after drafting a goal, pair fragile premises with checkable failure questions (../sprint-kernel/methods/risk-questions.md)`，以 `...ask the Product Owner directly and naturally as a partner instead of guessing.` 干净收尾。
  2. `plugins/ideo-scrum/skills/sprint-kernel/SKILL.md` 中的 `risk-questions.md` 引用保持不动；审计 `ideo-kernel/SKILL.md` frontmatter `description`、`scripts/check_docs.py`、`dsh/test/` 等仓内检查，确保零死链、零对已删 4–6 条的陈旧引用且表述一致（frontmatter 保持简洁有效）。
  3. 将版本由 `0.10.3` 统一对齐为 `0.10.4`：`plugins/ideo-scrum/.claude-plugin/plugin.json`、`package.json`、`README.md`、`README.zh-CN.md`，并在 `CHANGELOG.md` 顶部按既有格式新增简洁的 `## [0.10.4] — 2026-12-30` 条目。
  4. `AGENTS.md` 全部标准本地校验集（含 `claude plugin validate --strict`、`dsh/test`、`hooks_test`、`check_dsh`、`check_release`、`check_pack`、`check_docs`、`board_check`、`scrum-board-server --selftest`、`npm pack --dry-run --json --ignore-scripts`）全部通过。
- **冻结与操作边界**：不修改 `AGENTS.md`、`CLAUDE.md`、`scrum/ProductBacklog.md`；严禁 `git push`、打 tag 或开 PR；在隔离 worktree 分支按逻辑切片本地提交，完成 `## 4. Increment` 后严格停在 `Gate (Increment → Test)` 且保持 `## 5. Test` 完全留空。

Gate (What → How): 2026-12-30T03:16+08:00 — PO 明确批准直接开冲刺推进

## 3. How

| Done | Slice | Actionable Plan |
| :---: | --- | --- |
| ✓ | S1: 瘦身 `ideo-kernel` Use Protocol 与引用审计 (PBI-157) | 编辑 `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md`：`## Use Protocol` 仅留 1–3 条、整段删除 4–6 条，并删除第 3 条末尾 Sprint 句使之收尾于 `...instead of guessing.`；核查 frontmatter `description`（保留 `Prototypes are rough, quick and disposable, built to learn and never formal Increments`）及 `sprint-kernel/SKILL.md`、`dsh/src/chunks.js`、`dsh/test/`、`scripts/` 零死链与零陈旧引用，本地提交 Slice 1。 |
| ✓ | S2: 对齐 `v0.10.4` 补丁版本与 `CHANGELOG.md` (PBI-157) | 将 `0.10.3` 同步更新为 `0.10.4` 于 `plugins/ideo-scrum/.claude-plugin/plugin.json`、`package.json`、`README.md`、`README.zh-CN.md`，在 `CHANGELOG.md` 顶部按现有格式新增 `## [0.10.4] — 2026-12-30` 简洁条目，本地提交 Slice 2，随后跑通全套校验并在 Slice 3 补齐 `## 4. Increment` 证据。 |

Gate (How → Increment): 2026-12-30T03:16+08:00 — PO 明确批准直接开冲刺推进

## 4. Increment

### 变更摘要与提交切片（基准 `main` `2d7124a`，代码终态 `7361762`）

- **Planning (`6377838`)**：创建 `scrum/sprint-54-ideo-kernel-slim/SprintBacklog.md`（记录 PO 批准的 `Why` / `What` / 2-slice `How` 与三道已签 Gate）。
- **Slice 1 (`1b95a4a`)**：瘦身 `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md` 的 `## Use Protocol`——仅保留第 1–3 条，整段删除第 4–6 条，并删除第 3 条末尾 `or staging an expert-interview ritual; after drafting a goal, pair fragile premises with checkable failure questions (\`../sprint-kernel/methods/risk-questions.md\`)`，使第 3 条收尾于 `...instead of guessing.`。
  - 审计结论：`ideo-kernel/SKILL.md` frontmatter `description` 简洁一致（保留 `Prototypes are rough, quick and disposable, built to learn and never formal Increments` 与 `Does not itself summon Scrum.`）；`sprint-kernel/SKILL.md` 内的 `risk-questions.md` 引用完好未动；`dsh/src/chunks.js`、`dsh/test/`、`scripts/check_docs.py` 与仓内活文档零死链、零指向已删第 4–6 条的陈旧引用。
- **Slice 2 (`7361762`)**：将 `0.10.3` 同步对齐至 `0.10.4`（`plugins/ideo-scrum/.claude-plugin/plugin.json`、`package.json`、`README.md`、`README.zh-CN.md`），并在 `CHANGELOG.md` 顶部按既有格式新增 `## [0.10.4] — 2026-12-30` 条目。
- **冻结边界核验**：`git diff main...HEAD -- scrum/ProductBacklog.md AGENTS.md CLAUDE.md plugins/ideo-scrum/skills/sprint-kernel/SKILL.md` 为空（`0 B` diff）；`git diff --check main...HEAD` 零问题；未执行 `git push`、未打 tag、未开 PR。

### Developer 确定性自检证据（锚定代码基线 `7361762`）

| 校验项 | 命令 | 结果 |
| --- | --- | --- |
| Claude 插件严格校验 | `claude plugin validate --strict plugins/ideo-scrum` | PASS（0 errors） |
| 市场清单严格校验 | `claude plugin validate --strict .` | PASS（0 errors） |
| DSH + Hook 目录入口单测 | `node --test "dsh/test/*.test.mjs" "scripts/hooks_test/*.test.mjs"` | PASS（73/73，0 fail / 0 skip / 0 cancelled / 0 todo，118.5s） |
| 聚合入口单测 | `node --test scripts/check_dsh.mjs` | PASS（73/73，0 fail / 0 skip / 0 cancelled / 0 todo，232.2s） |
| 发版版本对齐检查 | `node scripts/check_release.mjs`（含 `--tag v0.10.4`） | PASS（`ok: true`, `version: "0.10.4"`, 0 errors） |
| 发版检查自测 | `node scripts/check_release.mjs --selftest` | PASS（12/12 cases，0 failures） |
| 打包清单检查 | `node scripts/check_pack.mjs` | PASS（`@seapawn/ideo-scrum@0.10.4`，85 entries，4 skill refs，0 errors） |
| 打包检查自测 | `node scripts/check_pack.mjs --selftest` | PASS（37/37 cases，0 failures） |
| 公开文档双语与链接校验 | `python -X utf8 -I scripts/check_docs.py` | PASS（7 docs，53 links，0 errors） |
| 文档校验自测 | `python -X utf8 -I scripts/check_docs.py --selftest` | PASS（17/17 cases，0 failures） |
| 看板校验自测 | `python -X utf8 -I scripts/board_check/check.py selftest` | PASS（248/248 cases，0 failures） |
| 常驻看板服务自测 | `python -X utf8 -I plugins/ideo-scrum/board/scrum-board-server.py --selftest` | PASS（67/67 cases，0 failures） |
| 实包清单预演 | `npm pack --dry-run --json --ignore-scripts` | PASS（`@seapawn/ideo-scrum@0.10.4`，85 entries，220,764 B / 697,084 B unpacked） |
| 本期冲刺日志解析检查 | `board_check.check.read_project('.')` | PASS（0 security_errors，0 format_errors，0 warnings） |

Gate (Increment → Test): 2026-12-30T03:39+08:00 — PO 全权授权 Master 推进至 Review 前闭环；Slice 1–2（`1b95a4a`、`7361762`）与自检证据（`b955613`）齐全

## 5. Test

### 5.1 Master 独立核验（`2026-12-30T03:39+08:00`）

- **改动范围与逐行 diff 核验**：
  - `git diff 2d7124a..1b95a4a -- plugins/ideo-scrum/skills/ideo-kernel/SKILL.md`：`## Use Protocol` 仅留第 1–3 条、整段删除第 4–6 条，第 3 条精准删去 `or staging an expert-interview ritual; after drafting a goal, pair fragile premises with checkable failure questions (../sprint-kernel/methods/risk-questions.md)` 并收尾于 `...instead of guessing.`。
  - `git diff 1b95a4a..7361762`：`plugins/ideo-scrum/.claude-plugin/plugin.json`、`package.json`、`README.md`、`README.zh-CN.md` 全部由 `0.10.3` 统一对齐为 `0.10.4`，`CHANGELOG.md` 顶部新增 `## [0.10.4] — 2026-12-30` 条目。
  - 仓内全文检索已删第 4–6 条与第 3 条尾句短语：除 `ProductBacklog.md`/`SprintBacklog.md` 外零残留；冻结文件（`AGENTS.md`、`CLAUDE.md`、`scrum/ProductBacklog.md`、`plugins/ideo-scrum/skills/sprint-kernel/SKILL.md`）均为 `0 B` diff。
- **全套确定性校验（Master 独立重跑，锚定 `b955613`）**：
  - `claude plugin validate --strict plugins/ideo-scrum` & `.`：PASS（0 errors）
  - `node --test scripts/check_dsh.mjs`：PASS（73/73，0 fail / 0 skip，215.8s）
  - `node --test scripts/hooks_test/monorepo-security.test.mjs`：PASS（21/21，0 fail / 0 skip，60.6s；首轮并发压测时 `S47-26` `dtMs < 1500` 瞬时波动已单跑复现排除，确认为本机并行 CPU 争用而非回归）
  - `node scripts/check_release.mjs`（含 `--tag v0.10.4`）& `--selftest`：PASS（`ok: true`, `version: "0.10.4"`；12/12 cases）
  - `node scripts/check_pack.mjs` & `--selftest`：PASS（`@seapawn/ideo-scrum@0.10.4`, 85 entries, 4 skillReferenceFiles；37/37 cases）
  - `python -X utf8 -I scripts/check_docs.py` & `--selftest`：PASS（7 docs, 53 links, 0 errors；17/17 cases）
  - `python -X utf8 -I scripts/board_check/check.py selftest`：PASS（248/248 cases）
  - `python -X utf8 -I plugins/ideo-scrum/board/scrum-board-server.py --selftest`：PASS（67/67 cases）
  - `npm pack --dry-run --json --ignore-scripts`：PASS（`@seapawn/ideo-scrum 0.10.4`, 85 files）
- **验收结论**：**PASS** — 满足 Sprint Goal、全部 AC 与 DoD，未执行 `git push` / PR / 打 tag / 合并，止步 `Gate (Test → Close)` 待 PO Sprint Review & Retro。

Gate (Test → Close): Pending
