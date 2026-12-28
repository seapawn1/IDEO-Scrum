---
name: board-extraction
description: "精确的 board-data JSON 模式、扁平 `## 3` PBI、三列 `How` 的 `Done` 勾选与已知编号归属、5 道 Sprint/IDEO 阶段门，以及遇到旧格式直接停机报错的规则。"
aliases: ["board-data JSON", "mechanical board extraction", "3-col How slice ticks", "board 5-Gate parsing", "strict legacy log errors"]
sources: [RAW-05#1.2, RAW-05#1.3, RAW-07#1.3, RAW-09#1.1, RAW-10#1.1, RAW-10#1.2, RAW-10#1.3, RAW-10#1.4, RAW-11#1.3, S29, S30, S33, S34, S36]
updated: "2026-12-24"
---

# 看板提取契约（`board-data` JSON）

`board-data` 从活跃日志逐字提取字段，不做任何推断：在常驻 `scrum-board-server.py` 中按轨道写入 `tracks[]`，并借 `WatcherSnapshotState` 的 `stale` 保留旧快照；在静态 `ScrumBoard.html` 中则位于顶层。`Supporter`、`Master` 与 `board_check` 遇到旧格式日志都会直接停下报错（[[stateless-board]]）。

## 产品名与扁平化的 `## 3` PBI

- 输出 `generated: "YYYY-MM-DD HH:MM"`（本地时间）。`product.name` 从 `§1.1 Product` 最早出现的 `——`/` — `/`：`/`: ` 处切出，`Product Goal` 逐字保留。模板在 `:`/`：` 处裁短 Sprint Goal 标签（`<= 24` 字符），PBI 标题则只在 `——`/` — ` 处裁短（绝不在 `:`/`--` 处截断；CSS 保留 `.panel { min-width: 0 }`）。[RAW-07#1.3, RAW-10#1.3, RAW-10#1.4, S29]
- `ProductBacklog.md ## 3` 解析为统一的项目符号卡片：标题形如 `### <ID>: <Title>`，层级为 `## 3` 层数 `+ 1`；带前缀的编号接受 `:`/`：`/` — `/`——`/空格，纯数字编号必须有分隔符，`<ID>: <Title>` 占位符跳过。属性行仅在围栏代码块之外解析，兼容中英双语与加粗写法（`Status`、可选或留空的 `Size`、`Place`、`User story`、`Refinement`；`**Key**:`/`**Key:**`/`：` 均可）（[[product-log]]）。[RAW-10#1.1]
- 输出 `product: {name, statement, goal, source, map}`，不查归档也不显示归档徽标：`scrum-board-template.html` 已移除 `.closed`；`board_check` 接受省略 `closed` 或取值为 `0`，其余值一律拒绝（2026-12-14 前曾从 `scrum/sprint/README.md` 读取 `Archived · N groups` / `已归档 N 组`；[[scrum-workspace]]）。[RAW-10#1.2, RAW-10#1.3, RAW-10#1.4, RAW-11#1.3]

## 冲刺 `What`、三列 `How` 勾选与编号归属

- `## 2. What` 的入选 PBI 分两级提取（[[team-and-refinement]]）：(1) 第一张有效的含 `PBI` 列表格（多编号单元格按 `,`、`/`、`;`、中日韩标点或 `<br/>` 拆分并去重；跳过 `<...>`、纯破折号以及未登记的 `NEW`/`NEW-<n>`，遇到后者发出警告）；或 (2) 显式的 `Selected PBIs:`（`选中条目：`）。绝不从 `Forecast:` 散文里推断提取。[RAW-07#1.3, S34, S36]
- `## 3. How` 只允许有一张三列表 `| Done | Slice | Actionable Plan |`（`完成 | 切片 | 行动计划/可执行计划`；支持无外侧管道符的 GFM 表格，按 CommonMark 识别围栏代码块，按 `(?<!\\)(?:\\\\)*\|` 切分列），由此提取 `blocks`（`{n: "1".."k", title, done}`）。第 1 列为 `✓` 时记 `done: true`，空白/`-`/`—` 时记 `false`。拒绝 `[x]`/`[ ]`/`Yes`/`Done`/`✔`/`✅`、第 2 列为空或混入勾选标记（出现在开头或 `(PBI-xxx)` 之后）、列数 `!= 3`、被空行切开的表格、错误的分隔行以及重复表格；越过 `Gate (How -> Increment)` 后若切片数仍为 `0`，则发出警告（[[lightweight-how-and-build]]）。[RAW-09#1.1, RAW-10#1.3]
- 第 2 列 `Slice` 标题的归属以 `ProductBacklog.md ## 3` 已知编号及前缀族为准，在 `(?<![A-Za-z0-9_-])...(?![A-Za-z0-9_-])` 边界上匹配，不会误伤 `UTF-8`/`Tier-2`/`fb-*`/`RAW-*`/`test_PBI-1_lock`。纯数字编号只在独立的 `(10, 11)` 括号内生效；拒绝 `PBI-10..PBI-12`/`PBI-10..11`/`(PBI-10, 11)` 这类简写以及未知或未入选的编号；入选 PBI 若一个切片也没有，则发出警告。单 PBI 冲刺将未标注切片自动归给唯一入选条目；完成数为 `0` 时显示为 `Slices (N planned)` / `切片（计划 N 项）`，不带 `✓` 或 `.full`。[RAW-07#1.3, RAW-10#1.3, S30, S33]

## 页头、5-Gate 模式与旧格式停机报错

- 顶部的 `>` 行头只在转义与反引号之外，且仅针对带 `:` 的白名单 ASCII 键按 `|` 切分（Sprint/IDEO 页头出现全角 `：` 时给出警告），从中提取 `Now` 与 `Waiting for PO`。`isWaiting()` 会剥离外层 `[*_`~]`，并过滤空值、`None`/`无`/`暂无` 及其附注以及 `<...>` 占位符。[RAW-07#1.3, RAW-10#1.3, S30, S33]
- 输出 5 项数组 `sprints[].gates: [{id, signed, text}]`（`"why-what"`、`"what-how"`、`"how-increment"`、`"increment-test"`、`"test-close"`）与 `ideos[].gates: [{mode, signed, next, text}]`（`"Empathize"`、`"Define"`、`"Ideate"`、`"Prototype"`、`"Test"`）。同一道门以最后一次匹配为准，整值占位符按 `^<[^>\n]+>$` 识别；带 ISO 日期的行默认视为已签，除非句首决策词（前面可带 `PO`/`Master`/`SM` 主语）表明拒绝、待定或返工。`## 3. Ideate` 下无编号的 `### Proposal`（`### 方案`/`### 原型方案`）在 `board_check` 中设为可选，以兼容早期或既有的 `IdeoBacklog.md`（[[timed-waiting]]、[[stage-gates]]、[[ideo-discovery-and-prototypes]]）。[RAW-05#1.2, RAW-05#1.3, RAW-10#1.3, RAW-10#1.4]
- 严禁静默回退（`strict legacy log errors`）：遇到已退役的多列 PBI 表格、孤立的 `3.1`／无编号子标题、未提升的 `####` 卡片（2026-12-22 前曾用 `### 3.1`/`####`）、残留的内联归档（2026-12-13 前曾用 `### 3.2`）、旧式四列 `Work item / Done when` 表格、已退役的两列 `Slice` 表格（2026-12-24 前曾用两列 `| Slice | Actionable Plan |`）、非三列 `Slice` 表格、畸形标题或孤立字段时，`Supporter`、`Master`（包括没有脚本的仓库）与 `board_check` 都绝不输出空条目，也绝不擅自改写日志。[RAW-10#1.4, RAW-11#1.3]
- 一旦命中上述任一旧格式，必须**立即停下并打印迁移步骤**，引导迁至 `product-backlog-template.md` 与 `sprint-backlog-template.md`（三列 `| Done | Slice | Actionable Plan |`，第 1 列用 `✓`）：删掉 `3.1`／孤立子标题，把 `####` 卡片提升为 `###`（保留 `Refinement` 下的 `####` 子注），删掉内联归档（历史留在 Git 提交与保留的 `sprint-*` tag 中，规格归 `docs/`，教训归记忆）。[RAW-09#1.1, RAW-10#1.4, RAW-11#1.3]

## 相关节点

- [[stateless-board]]（`artifacts/stateless-board.md`）
- [[product-log]]（`artifacts/product-log.md`）
- [[scrum-workspace]]（`artifacts/scrum-workspace.md`）
- [[lightweight-how-and-build]]（`workflows/lightweight-how-and-build.md`）
- [[stage-gates]]（`workflows/stage-gates.md`）
- [[team-and-refinement]]（`workflows/team-and-refinement.md`）
- [[supporter-relay]]（`roles/supporter-relay.md`）
- [[timed-waiting]]（`workflows/timed-waiting.md`）
