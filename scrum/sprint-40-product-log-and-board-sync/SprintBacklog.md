# Sprint Backlog — Sprint 40 (product-log-and-board-sync)

> Started: 2026-12-13 | Branch: claude/sprint-40-product-log-and-board-sync-05d97b | PO: SeaPawn | SM: Master | Dev: sprint-40-developer
> Now: Gate (What → How) 已签发，Developer 正在独立起草 ## 3. How
> Waiting for PO: None（等待 Developer 提交 ## 3. How 草案）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 轻薄产品日志与忠实看板：长期运行的产品日志保持轻薄易读、不再被历史归档与超长单行大表拖进截断；现行看板如实呈现当前插件系统的冲刺进展、阶段门禁与条目状态，开页一眼看清做到哪、还差什么。 |
| --- | --- |

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 旧格式产品日志兼容与迁移断档 | 新版 `board_check` 与看板提取规约面对尚未迁移的 7 列旧产品日志（或尚无 `scrum/sprint/README.md` 的项目）时，是否能明确兼容或给出可操作提示而非静默漏项／崩溃？ |
| 非冲刺关闭项归档位与计数失真 | 原 `§3.2` 迁出至 `scrum/sprint/README.md` 后，不经冲刺直接关闭的条目（如 `PBI-130`）是否有唯一、无歧义的归档去处与看板归档计数口径？ |
| 2列How进度提取回引复杂表或误判 | 看板提取 2 列 `How`、条目完成态与 5 道 Gate 时，是否仅靠零推理的确定性轻量约定（不迫使 `How` 回退多列臃肿表），且在空白或刚开冲刺时不误报完成？ |
| 产品日志重排波及双端承诺注入 | 产品日志改分块、迁出 `§3.2` 及新增 `RAW` 编译进伴生 Wiki 后，双端承诺／风险 hook 抽取与伴生 Wiki 体积（单节点 `<= 6,144 B`、`SKILL.md` 单分片）是否仍逐字节一致且无回归？ |

Gate (Why → What): 2026-12-13T17:25:21+08:00 — PO 批准 Sprint Goal 与 4 条风险验证问题并放行进入 What，拉起独立 Developer worktree 会话

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / 熟手"])
    AI["AI 会话（SM / Dev / Supporter）"]
    S1["1. 读取轻薄分块 ProductBacklog.md，零历史尾巴干扰 (PBI-129)"]
    S2["2. 按需查阅唯一归档总索引 scrum/sprint/README.md (PBI-129)"]
    S3["3. 冲刺推进 5 道 Gate、2 列 How 与 IDEO 模式并落盘轻量状态 (PBI-131)"]
    S4["4. 机械提取日志生成离线 ScrumBoard.html 并经 board_check 校验 (PBI-129, PBI-131)"]
    E(["开页一眼看清做到哪道 Gate、哪些条目已完成、还差什么，且产品日志长期轻薄"])

    PO --> S1
    AI --> S1
    S1 --> S2 --> S3 --> S4 --> E
    PO --> S4
```

### 2.2 Refinement

选中条目：PBI-129、PBI-131

| PBI | Size（Dev 独立评定） | 核心范围 |
| --- | --- | --- |
| PBI-129 | M | `ProductBacklog.md` `§3.1` 改分块结构、删除 `§3.2` 并统一迁出至 `scrum/sprint/README.md`（含 `fb-002`） |
| PBI-131 | M | 修复 `fb-001` 回归并将现行看板对齐当前插件系统（2 列 `How`/完成态、5 道 Gate、IDEO 模式、短名与本仓刷新） |

**已定边界与验收标准（不锁 `How` 具体实现与语法）**

1. **`PBI-129`（产品日志分块与归档迁出）**
   - **分块结构与彻底删 `§3.2`**：`plugins/ideo-scrum/template/product-backlog-template.md` 与本仓 `scrum/ProductBacklog.md` 取消 `§3.1` 7 列宽表改用分块标题结构（须提供可零推理机械提取 `id`/`title`/`status`/`size` 的中英双语锚点，具体格式由 Dev 在 `How` 提案）；彻底删除 `### 3.2` 节（模板与本仓均不保留）。
   - **唯一历史归档总索引**：新建 `scrum/sprint/README.md` 统一承接全部历史归档（本仓现有 41 行：35 行冲刺/1.x 归档 + 6 行非冲刺关闭/整理含 `PBI-130`）；允许 `scrum/sprint/` 存放该索引且不干扰活跃冲刺扫描与双端 hook。
   - **直切新格式与可操作报错**：不保留旧 7 列 / 内联 `§3.2` / 旧 4 列 `How` 的静默兼容回退；`scripts/board_check/check.py` 遇未迁移旧日志须给出明确可操作的迁移提示（不静默漏项或崩溃），遇无 `scrum/sprint/README.md` 的空白新项目按 `closed = 0` 正常通过；本仓日志与 `board_check` 夹具本期直接迁至新格式。
   - **轻薄度与硬红线**：本仓 `ProductBacklog.md` 迁出 ~70% 历史归档且消除 `§3.1` 单行超长表（不硬压 `§2` 至 `<= 10 KB`）；严禁修改第 1 章（`§1.1`–`§1.3`）及 `## 2.` 分界，双端承诺 hook 代码零改动（在 `scripts/check_dsh.mjs` 增补新格式双端逐字节一致回归）。
   - **Outcome Criteria**：新开 AI 会话读取本仓 `ProductBacklog.md` 无需跨越 40 KB 历史尾巴即可完整读取活跃条目。

2. **`PBI-131`（现行看板修复与当前插件系统对齐）**
   - **`③ How` 与 `② 路线` 完成态（`fb-001`）**：保留 `sprint-backlog-template.md` `## 3. How` 纯 2 列 `| Slice | Actionable Plan |` 骨架（绝不回退 4 列追踪表），引入极简零推理确定性完成标记约定（不让 AI 读第 4 章正文臆测，具体标记语法由 Dev 在 `How` 提案），使冲刺卡正常展示 `③ How` 切片及完成态并驱动 `② 路线` 条目完成色/进度；未标完成时平滑降级为纯计划展示、不误报完成。
   - **5 项现态对齐**：在现行视觉骨架内补齐——① `③ How` 2 列切片与 `② 路线` 完成态；② 冲刺卡 5 道 `Gate`（`Why→What`..`Test→Close`）已签/待签状态条及 `Waiting for PO` 非空直显；③ IDEO 卡移除过时 `ideoNoGate` 措辞并展示 5 模式/5 道 `Gate` 状态；④ 修复 `product.name` 按 `——`/` — ` 切分短名（不再塞 77 字整句）；⑤ 归档计数读取 `scrum/sprint/README.md` 总行数，中英文文案改为「`已归档 N 组` / `Archived · N groups`」；刷新本仓 `scrum/ScrumBoard.html`（含 `§2.2` 主干 `map`）与夹具。
   - **Out of Scope（留 `PBI-124`）**：不做视觉/CSS 重设计、不重画 `icon.png`、不改变无状态离线拷贝契约（纯 `textContent`、100% 离线、`<` 转义）；`§1.2` 风险继续仅由 hook 注入、不上看板。
   - **Outcome Criteria**：打开离线 `scrum/ScrumBoard.html` 无需翻 Markdown 原文，一眼看清走到哪道 Gate、哪些切片/条目已完成、还差什么及是否等 PO。

3. **原料库、伴生 Wiki、公开文档与 `AGENTS.md`**
   - 封板不可变 `raws/10-<topic>.md`（`RAW-01..09` 保持 `0 B`），更新 `raws/{README,_log}.md` 并增量编译伴生 Wiki；允许清理废弃冗余或按需拆分 1–2 篇新原子节点并同步 `_index.md`（全员 `<= 6,144 B` 纯 LF、`SKILL.md` 保单分片 `< 7,200 cp`）。
   - 中英公开文档成对同步（含 `docs/glossary.md` 等）；L0 主插件严守零 `<!--` 注释与零 `\b(memory|wiki|rules-layer)\b` 反向引用；PO 已书面授权按需微调 `AGENTS.md` 涉及 `scrum/sprint/README.md` 或产品日志的表述（无须改则保持 `0 B`）。

**焦点 `§1.3` DoD 与冻结的 `## 5. Test` 验证方案（Dev 留空第 5 章硬停手，由 SM 独立执行）**

- **确定性门禁与自测**：`claude plugin validate --strict`（双插件 + `.`）；`plugin-dev:plugin-validator`（`haiku`，0 阻塞 / 0 警告）；`node --test scripts/check_dsh.mjs`（全绿，含新格式双端 hook 逐字节一致与单分片断言）；`python -X utf8 -I scripts/wiki_lint.py`（先红后绿 0 错 + `--selftest` 全绿，`EXPECTED_SELFTEST_CASES >= 58` 不减）；`python -X utf8 -I scripts/board_check/check.py selftest`（全绿且用例数 `>= 119` 不减，覆盖分块/无 `README.md`/未迁移旧日志提示/2 列 `How`/5-Gate/IDEO/正反负例）+ 本仓与活跃冲刺夹具离线 `--render` 实测（含 `navigator.onLine === false`、零控制台错、DOM 可见性）；`python -X utf8 -I scripts/check_docs.py`（0 错 + `--selftest` 19/19）；`python -X utf8 -I scripts/stranger_test/driver.py selftest`；`npm pack --dry-run --json --ignore-scripts`（0 `raws/`）。
- **独立审查与 Stakeholder 验收**：① 冻结 SHA 干净 diff 审计（核只读文件 `0 B`、旧七列表述清零、测试数无删减、解析边界陷阱）；② 单遍只读 Codex 异构审阅（`--no-daemon`，因跨模板/`check.py`/Wiki 节点变更）；③ 新鲜只读 `veteran-user` 评审新版产品日志可读性、2 列 `How` 轻量标记负担与看板现态顺手度。
- **通过线**：Output Done 4/4、全部 AC 达标、4 条 `§1.2` 风险验证问题全为「是」、零未闭环阻塞项。

Gate (What → How): 2026-12-13T17:40:10+08:00 — PO 签发进入 How，交由独立 Developer 起草 ## 3. How

## 3. How

| Slice | Actionable Plan |
| --- | --- |

Gate (How → Increment): Pending

## 4. Increment

Gate (Increment → Test): Pending

## 5. Test

Gate (Test → Close): Pending
