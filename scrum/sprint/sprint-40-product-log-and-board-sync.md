# Sprint Backlog — Sprint 40 (product-log-and-board-sync)（已归档）

> Started: 2026-12-13 | Closed: 2026-12-13 | Branch: claude/sprint-40-product-log-and-board-sync-05d97b（已 `--no-ff` 合入 `main` @ `b9a1e17`） | PO: SeaPawn | SM: Master (main) | Dev: Sprint 40 Developer
> Status: 已收官归档（`PBI-129`、`PBI-131` 完成，关闭 `fb-001`/`fb-002`，随后单独提交发版 `v0.9.2`，tag `sprint-40-product-log-and-board-sync`）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 轻薄产品日志与忠实看板：长期运行的产品日志保持轻薄易读、不再被历史归档与超长单行大表拖进截断；现行看板如实呈现当前插件系统的冲刺进展、阶段门禁与条目状态，开页一眼看清做到哪、还差什么。 |
| --- | --- |

### 1.2 Risk & Fear Questions（收官回标）

| 风险 | 验证问题 | 收官回标 |
| --- | --- | --- |
| 旧格式产品日志兼容与迁移断档 | 新版 `board_check` 与看板提取规约面对尚未迁移的 7 列旧产品日志（或尚无 `scrum/sprint/README.md` 的项目）时，是否能明确兼容或给出可操作提示而非静默漏项／崩溃？ | **是** |
| 非冲刺关闭项归档位与计数失真 | 原 `§3.2` 迁出至 `scrum/sprint/README.md` 后，不经冲刺直接关闭的条目（如 `PBI-130`）是否有唯一、无歧义的归档去处与看板归档计数口径？ | **是** |
| 2 列 How 进度提取回引复杂表或误判 | 看板提取 2 列 `How`、条目完成态与 5 道 Gate 时，是否仅靠零推理的确定性轻量约定（不迫使 `How` 回退多列臃肿表），且在空白或刚开冲刺时不误报完成？ | **是** |
| 产品日志重排波及双端承诺注入 | 产品日志改分块、迁出 `§3.2` 及新增 `RAW` 编译进伴生 Wiki 后，双端承诺／风险 hook 抽取与伴生 Wiki 体积（单节点 `<= 6,144 B`、`SKILL.md` 单分片）是否仍逐字节一致且无回归？ | **是** |

## 2. 阶段门禁与 PO 授权链

1. **`Gate (Why → What)`**：`2026-12-13T17:25:21+08:00` — PO 批准 Sprint Goal、4 条风险验证问题与 `PBI-131` 边界并放行进入 `What`，拉起独立 Developer worktree 会话（独立评定 `PBI-129: M`、`PBI-131: M`，同入 Sprint 40）。
2. **`Gate (What → How)`**：`2026-12-13T17:40:10+08:00` — PO 拍板直切新格式、彻底删除 `ProductBacklog.md` 归档节、统一迁入 `scrum/sprint/README.md`、5 项现态对齐范围及授权按需微调 `AGENTS.md`，签发进入 `How`。
3. **`Gate (How → Increment)`**：`2026-12-13T18:02:28+08:00` — PO 批准经隔离 `Ideate` 收敛的 3 项微决策（全部备选 A，且 `#1` 中英文标题与属性兼容半角 `:` 与全角 `：`）并签发进入 `Increment`，锁定本地工作树逐文件提交范围与全部只读红线。
4. **`Gate (Increment → Test)`**：`2026-12-13T18:47:08+08:00` — PO 签发进入 `Test`，冻结 5 步拆分提交 `ac69e6f` 交由 Master 独立编排 5 层核验。
5. **`Gate (Test → Close)`**：`2026-12-13T19:34:20+08:00` — PO 批准签发进入 `Close`，指定独立发版 `v0.9.2`，并授权合入 `main`、收官归档、Retro 记忆、推送及升级本机双端插件。

## 3. 交付压缩（`PBI-129` M、`PBI-131` M；提交链 `6e8cfd2 → 7365289 → 6322b59 → ddbbc09 → fd5d1d2 → 8aba184 → bfffa71 → b840b2e → ac69e6f → 16497d9 → ac18109 → bdbe7a2 → 06fefa2 → 79d7bf3 → b9a1e17`）

1. **产品日志分块与归档迁出（`PBI-129` / `fb-002`）**：`plugins/ideo-scrum/template/product-backlog-template.md` 取消旧宽表并删除归档节，切为 Uniform Bullet Card（`#### <ID>: <Title>` + 5 项粗体中英属性，兼容 `:`/`：`、可选 `Size`）；本仓 `scrum/ProductBacklog.md` 迁至新结构（`58.5 KB → 18.1 KB` `-69.1%`，第 1–2 章 `1–119` 行增量期 `0 B`），全部 41 行历史记录（35 冲刺 + 6 非冲刺关闭）逐字无损迁入唯一总索引 `scrum/sprint/README.md`；直切新格式并对未迁移旧日志硬报错附迁移指引，空白新仓缺 `README.md` 按 `closed = 0` 通过；`scripts/check_dsh.mjs` 增补分块日志 + 归档索引双端承诺逐字节一致回归（`commitments.sh` 与 `dsh/commitments.js` `0 B`）。
2. **现行看板修复与当前插件系统对齐（`PBI-131` / `fb-001`）**：保持 `sprint-backlog-template.md` 纯 2 列骨架 `0 B`，以首列行首 `^✓[ \t]+` 零推理驱动 `③ How` 切片与 `② 路线` 条目进度/完成色（单 PBI 混标切片全量归因、0 完成退化纯计划、`names()` 禁带前缀 ID 裸数字回退）；冲刺卡补 5 道 `Gate` 状态条与 `Waiting for PO` 非空直显（兼容角色主语驳回词、`timed-waiting` 与外层修饰剥离）；IDEO 卡撤除过时无门文案并展示 5 模式/5 道 `Gate`；修复 `product.name` 按 `——`/` — `/`：`/`: ` 截短名、`.metro li.br.here` 分支站高亮与「`已归档 N 组` / `Archived · N groups`」文案；同步升级 `scripts/board_check/{check.py,fixtures/**}` 与 `scripts/stranger_test/{driver,verify}.py`。
3. **原料库、伴生 Wiki 22 节点与文档同步**：封板不可变 `raws/10-product-log-chunking-and-board-sync.md`（`RAW-01..09` `0 B`），从贴顶节点 `stateless-board.md` 拆出 `artifacts/board-extraction.md`（21 → 22 节点，补全下游 AI 角色停手提示、精确 `gates`/`generated` JSON 契约与新开 PBI 双向取最大号规则；全员 24 文件纯 LF `<= 6,144 B`、`SKILL.md` `3,667 cp < 7,200 cp` 单分片）；先红（10 错）后绿升级 `scripts/wiki_lint.py`；中英成对同步 `README*.md`（含旧仓升级迁移段）、`docs/{glossary,quick-start*,maintaining*}.md` 与 `AGENTS.md:13,15`。

## 4. 独立 `## 5. Test` 与审阅闭环摘要（初审 `ac69e6f` → 返工终版 `bdbe7a2`）

- **5 层独立核验**：① 确定性门禁全绿（`--strict` **3/3**、`check_dsh.mjs` **13/13**、`wiki_lint` 22 节点 10 项全 `0` / **66/66**、`board_check selftest` **166/166** + 离线 `check --project . --render` 0 错 0 警 + Headless Edge `file://` DOM 实测通过、`check_docs` **231 链 0 错 / 19/19**、`stranger_test` **ok**、`npm pack` **108 文件 0 `raws/`**、全部红线 `0 B`、零密漏）；② `plugin-dev:plugin-validator`（`haiku`）**0 阻塞 / 0 警告**；③ 干净独立 diff 审计（`2 B / 5 M / 6 N`）；④ 新鲜只读 `veteran-user`（「有条件满意」，`4 B / 6 N`）；⑤ 单遍只读 Codex（`corvus/gpt-6.3-astra` / `max`，`1 B / 1 M / 1 L`，零残留进程）。
- **有界返工与处置**：去重核实 9 项（`R1–R9`）于 `ac18109` + `bdbe7a2` 全部闭环并由 SM 独立重跑全量门禁与逐行 diff 复核通过；Codex `L`（禁 `*` 列表符）裁定不采纳（保留 `[-*]`）；`ProductBacklog.md:114-118` Ch 2 引用依红线于本 Review 刷新。
- **Output Done**：4/4 满足；**Outcome Done**：本仓产品日志瘦身 `-69.1%` 与 `Ideate` 备选收敛已现正向信号，跨项目长期信号标「尚未观察」；**Retro 记忆**：落盘 3 条独立项目记忆（`pbi-id-check-archive-index.md`、`downstream-migration-ai-role-and-readme-contract.md`、`immutable-raw-escape-and-real-retired-header-lint.md`）。
