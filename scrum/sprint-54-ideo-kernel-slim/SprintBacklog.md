# Sprint Backlog — Sprint 54 (ideo-kernel-slim)

> Started: 2026-12-30 | Branch: claude/sprint-54-ideo-kernel-slim-f2d4b3 | PO: SeaPawn | SM: Master | Dev: Developer (Sprint 54)
> Now: Increment — 已按 PO 批准启动 Sprint 54，执行 Slice 1（`ideo-kernel` 瘦身）与 Slice 2（`v0.10.4` 版本对齐）
> Waiting for PO: None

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
| | S1: 瘦身 `ideo-kernel` Use Protocol 与引用审计 (PBI-157) | 编辑 `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md`：`## Use Protocol` 仅留 1–3 条、整段删除 4–6 条，并删除第 3 条末尾 Sprint 句使之收尾于 `...instead of guessing.`；核查 frontmatter `description`（保留 `Prototypes are rough, quick and disposable, built to learn and never formal Increments`）及 `sprint-kernel/SKILL.md`、`dsh/src/chunks.js`、`dsh/test/`、`scripts/` 零死链与零陈旧引用，本地提交 Slice 1。 |
| | S2: 对齐 `v0.10.4` 补丁版本与 `CHANGELOG.md` (PBI-157) | 将 `0.10.3` 同步更新为 `0.10.4` 于 `plugins/ideo-scrum/.claude-plugin/plugin.json`、`package.json`、`README.md`、`README.zh-CN.md`，在 `CHANGELOG.md` 顶部按现有格式新增 `## [0.10.4] — 2026-12-30` 简洁条目，本地提交 Slice 2，随后跑通全套校验并在 Slice 3 补齐 `## 4. Increment` 证据。 |

Gate (How → Increment): 2026-12-30T03:16+08:00 — PO 明确批准直接开冲刺推进

## 4. Increment

Gate (Increment → Test): Pending

## 5. Test

Gate (Test → Close): Pending
