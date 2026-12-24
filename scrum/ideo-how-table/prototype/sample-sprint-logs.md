# `## 3. How` 加固版方案 A+ 三尺度真实排版原型（仅供视觉与试读评估，不进正式增量）

> 本文件将方案 A+（正式 3 列表 `| Done | Slice | Actionable Plan |` + 表内 1–2 句精炼行动计划、实现细则下沉表外列表）放在三种真实尺度下同屏展示：**① 纯骨架空模板态**、**② 半小时单 PBI 迷你冲刺态**、**③ 刚收官的 `Sprint 48`（4 条 PBI、5 切片重度冲刺）完整重排对照态**。

---

## 样本 1 · L0 纯骨架空模板态（模拟 `sprint-backlog-template.md` 零注释直开）

```markdown
## 3. How

| Done | Slice | Actionable Plan |
| :---: | --- | --- |

Gate (How → Increment): <Pending, or timestamp — decision and git scope>
```

渲染效果（新建冲刺尚未填写切片时，空表干净自解释，无虚假 `<Slice>` 占位行）：

| Done | Slice | Actionable Plan |
| :---: | --- | --- |

---

## 样本 2 · 极端端 A：半小时单 PBI 迷你冲刺（1 完成 + 1 未完）

### `# Sprint Backlog — Sprint 49 (dsh-stakeholder-baseurl-fix)`（节选 `## 2. What` – `## 3. How`）

选中条目：PBI-133

### `## 3. How`

| Done | Slice | Actionable Plan |
| :---: | --- | --- |
| ✓ | 修正 `cordis.patch.yml` 预设路径解析与包导出 | 改用基于包名导出的相对解析替换指向用户 profile 目录的 `baseUrl`，并补齐 `package.json` `exports`。 |
| | 同步 `check_dsh.mjs` 断言与隔离 profile 实机核验 | 更新静态字面量校验，并在临时 DSH `0.3.0-rc.4` profile 验证 `stakeholder` 预设零 `ENOENT` 加载。 |

Gate (How → Increment): 2026-12-24T16:00:00+08:00 — PO 批准开工（仅限本分支本地提交）

---

## 样本 3 · 极端端 B：多 PBI 重度冲刺（真实 `Sprint 48` 完整重排：3 完成 + 2 未完施工中态）

> 对照原 `Sprint 48` 痛点：原版把 `✓`、`(PBI-143, PBI-144, PBI-145, PBI-146)` 与标题挤在第 1 列，又把 300–500 字路径细节全塞进第 2 列。改用 **A+** 后，状态独立居中、每格收敛为 1–2 句可行动计划，文件边界与微决策自然沉入表下普通列表。

### `# Sprint Backlog — Sprint 48 (ideo-board-stakeholder-rules)`（节选 `## 2. What` – `## 3. How`）

选中条目：PBI-143, PBI-144, PBI-145, PBI-146

### `## 3. How`

| Done | Slice | Actionable Plan |
| :---: | --- | --- |
| ✓ | (PBI-144, PBI-145) 主插件 L0 模板与 IDEO 发散方法链精修 | 在 `ideo-backlog-template.md` `## 3. Ideate` 补纯骨架 `### Proposal`；更新 `ideo-kernel` 4 篇方法文档落地三维选种防撞脸锁，撤回强制外置 `sketches/`。 |
| ✓ | (PBI-146) 本仓双档 Stakeholder 体验型角色卡沙盒升级 | 保持主插件 `stakeholder.md` 与 `public-reader.md` 硬件只读；升级两张体验角色卡支持 `%TEMP%` 一次性隔离沙盒亲手实跑并锁死四条红线。 |
| ✓ | (PBI-143, PBI-144, PBI-145, PBI-146) 原料库 `raws/` 就地演进与零时间倒挂留痕 | 就地修订主主题篇 `RAW-02/05/07/11` 并刷 `updated_at`；对仅补衔接锚点的 `RAW-04/06` 不刷 `updated_at` 以杜绝语料时间倒挂。 |
| | (PBI-143, PBI-144, PBI-145, PBI-146) 伴生 Wiki 图谱同步与双语文档对齐 | 同步更新 `ideo-scrum-wiki` 关联节点（全员保 `<= 6,144 B`，超限则拆页、禁电报删规则），并成对刷新中英 `README`、`quick-start` 与 `glossary`。 |
| | (PBI-145) 常驻校验与红绿回归自测 | 在 `check_dsh.mjs`、`wiki_lint.py` 与 `board_check/check.py` 增补 `### Proposal` 骨架断言及仅留未应用 `ideo-*/prototype/*` 时的零幽灵胶囊正反自测。 |

- **关键技术微决策**：
  1. **`raws/` 零时间倒挂**：仅实质演进的主主题篇写 `updated_at: "2026-12-24"`，`RAW-04/06` 维持原 `captured_at`（`2026-12-12`）。
  2. **贴顶 `<= 6,144 B` 节点控容**：先借撤回 `sketches/` 去冗余，若 `stakeholder-review.md` 仍超 `6,050 B` 则拆出独立 `stakeholder-sandbox.md` 同步 `_index.md`。
  3. **检查脚本不严于约定**：`### Proposal` 仅锁主插件模板骨架，`board_check` 对既有活跃 `IdeoBacklog.md` 保持可选向后兼容。
- **文件读写边界锁**：
  - **可写白名单**：`plugins/ideo-scrum/template/ideo-backlog-template.md`、`ideo-kernel` 4 篇方法文档、`.claude/agents/{veteran-user,first-time-user}.md`、`raws/`、`ideo-scrum-wiki`、公开文档及三处校验脚本。
  - **硬只读保护（`0 B`）**：`commitments.sh`、`wiki-trigger.sh`、`dsh/*`、`cordis.patch.yml`、`stakeholder.md`、`public-reader.md`、`scrum-board-template.html`、d.school 原典摘录及版本号清单。

Gate (How → Increment): 2026-12-24T10:20:00+08:00 — Master 依 PO 全权授权放行施工（仅限本分支按文件逐个本地提交，禁 push / tag / merge / PR）
