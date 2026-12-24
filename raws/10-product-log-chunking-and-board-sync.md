---
id: RAW-10
title: "产品日志 ## 3 扁平卡片分块、3 列 How 确定性提取与归属加固、5 道 Gate 及现行看板全面对齐"
captured_at: "2026-12-13T18:15:00+08:00[Asia/Shanghai]"
participants:
  - "Product Owner"
  - "Sprint 40 Scrum Master & Developer (Claude Code)"
  - "Sprint 49 Scrum Master & Developer (Claude Code)"
  - "Sprint 50 Scrum Master & Developer (Claude Code)"
updated_at: "2026-12-24"
status: active-raw
sources:
  - "Sprint 40 (PBI-129 & PBI-131) PO 拍板决策与 3 项微决策定案 (2026-12-13)"
  - "ideo-how-table 五模式探索收口与 Sprint 49 (PBI-148, 来源 fb-047) PO 拍板定案 (2026-12-24)"
  - "Sprint 50 (PBI-149, 来源 fb-048 & fb-006) plugins/ideo-scrum/board/scrum-board-server.py & scrum-board-template.html (2026-12-24)"
  - "plugins/ideo-scrum/template/{product-backlog-template,sprint-backlog-template}.md"
  - "plugins/ideo-scrum/board/scrum-board-template.html"
  - "scripts/board_check/check.py"
  - "plugins/ideo-scrum-wiki/skills/wiki/{SKILL.md,_index.md,artifacts/board-extraction.md}"
supersedes_or_tensions:
  - "覆盖 RAW-03 §1.1、RAW-03 §1.2 与 RAW-06 §1.2 中的旧宽表与内联归档节：ProductBacklog.md 第 3 章直挂统一卡片分块（### <ID>: <Title> + 5 项粗体属性列表），移除孤立子标题层级并彻底删除内联归档节（原 scrum/sprint/README.md 归档总索引已由 RAW-11 废止）"
  - "覆盖 RAW-07 §1.3、RAW-09 §1.1 初版与本篇 2026-12-13 初版中『2 列 | Slice | Actionable Plan | 第 1 列行首加 ✓ 空格』：2026-12-24 PBI-148 正式升级为 3 列 | Done | Slice | Actionable Plan |（首列独立仅认 ✓ 为完成、空白及只读 -/— 为未完，严拦 [x]/[ ]/Yes/Done/✔/✅ 及第 2 列行首或 (PBI-xxx) 后残留勾号），采用奇偶反斜杠切分单元格、严格 CommonMark 围栏、无外框 GFM 表兼容与 < 3 / > 3 列差异化自愈报错，并按已知 ProductBacklog.md ## 3 PBI ID 集合与 _ 词边界精准归因（放行 UTF-8/Tier-2/fb-*/RAW-*，支持专用纯数字括号 ID，显式报错拦截 PBI-10..11 简写）"
  - "覆盖 RAW-07 §1.3 中『看板不展示 5 道 Gate / IDEO 模式门禁 / Waiting for PO』：离线看板如实提取展示 Sprint 5 道 Gate、IDEO 5 模式 Gate、非空 Waiting for PO 及按分隔符提取的短产品名；移除过时的 ideoNoGate 文案（归档组计数已由 RAW-11 移除）"
  - "补充 RAW-09 §1.3 的 LLM-Wiki 单节点 <= 6,144 B 防过压原则：从仅余 +9 B 的 artifacts/stateless-board.md 拆分出独立原子节点 artifacts/board-extraction.md，全员 <= 6,144 B 纯 LF，SKILL.md 维持单分片 < 7,200 cp"
---

# 10 · 产品日志 `## 3` 扁平卡片分块、唯一归档总索引（superseded by RAW-11）与现行看板全面对齐

## 1. PO 核心判断与演进定案

### 1.1 `ProductBacklog.md` 第 3 章统一卡片分块结构（扁平 `### <ID>: <Title>`）
- **废止 7 列宽表与内联历史尾巴**：长期演进的 7 列宽表会导致单行超长触发读取截断，内联 `§3.2` 使历史归档永久滞留于每次必读的产品日志中。现直切为 **Uniform Bullet Card（统一卡片分块）**，取消孤立子标题并彻底删除内联归档节：
  1. **纯骨架模板形态**：`plugins/ideo-scrum/template/product-backlog-template.md` 保持第 1–2 章及双端承诺/DoD 护栏表不变（零 `<!--` HTML 注释、零 `wiki` 反向引用），`## 3. Product Backlog Items` 下直挂单张占位卡片：`### <ID>: <Title>` 下挂 5 项粗体属性 `- **Status**:` / `- **Size**:` / `- **Place**:` / `- **User story**:` / `- **Refinement**:`（不含孤立子标题与内联归档节）。
  2. **中英双语与冒号兼容**：实际项目日志可用英文键名或中文键名（`状态` / `规模` / `位置` / `用户故事` / `精化`），卡片标题与属性项同时兼容半角 `:` 与全角 `：`（以及 `**Key**:` 与 `**Key:**` 两种粗体冒号写法）；`Size` 允许空值（未定规模前留空，不写 `TBD`）；单条 `Refinement` 可多行续写或内嵌短表，但严禁在第 3 章放回旧 7 列大表或孤立子标题层级。
  3. **排序、编号防撞号与状态真理**：PBI 编号仍为永不复用的顺序号——**新开 PBI 编号必须同时核对第 3 章活跃卡片与 Git 历史 / `sprint-*` tag 取最大编号 `+ 1`（绝不可仅看活跃卡片顺延，防收官清空后撞号）**；卡片自上而下顺序即 PO 优先级；PBI `Status` 仍唯一活在 `ProductBacklog.md` 第 3 章，冲刺日志仅引用编号不复写状态；双端承诺 hook（`commitments.sh`、`dsh/commitments.js`）仅扫第 1 章，零代码改动即可保逐字节一致。

### 1.2 `scrum/sprint/README.md` 两节分表唯一归档总索引（superseded by RAW-11）
- **统一承接全部已归档冲刺与非冲刺关闭项（superseded by RAW-11：`v0.9.3` 已废止仓内冲刺归档与 `scrum/sprint/README.md`）**：
  1. `scrum/sprint/README.md` 是 `scrum/sprint/` 目录下除 `sprint-NN-<suffix>.md` 压缩归档外的唯一索引文件，采用两节分表结构：`## 1. 已归档冲刺`（或英文 `## 1. Archived Sprints`，承接全部冲刺/历史迭代归档，`出处` 链接用同目录相对路径 `[sprint-NN-<suffix>.md](sprint-NN-<suffix>.md)`）与 `## 2. 非冲刺关闭与整理项`（或英文 `## 2. Non-Sprint Closed & Triaged`，承接不经冲刺直接关闭、合并或否决的条目）。
  2. **Review 与日常闭项回写口径**：Sprint Review 压缩归档入 `scrum/sprint/sprint-NN-<suffix>.md` 后，将已完成条目追加到 `scrum/sprint/README.md` 第 1 节并从 `ProductBacklog.md` 第 3 章移除；不经冲刺直接关闭或满足的条目记入 `scrum/sprint/README.md` 第 2 节并从 `## 3` 移除。
  3. **跨工具安全隔离**：双端承诺 hook 继续忽略整个 `scrum/sprint/` 目录（`README.md` 绝不触发承诺或风险注入）；活跃冲刺扫描器与验证脚本跳过 `README.md`（不误收为冲刺归档文件）；无 `scrum/sprint/README.md` 的全新或空白项目按 `closed = 0` 正常通过。

### 1.3 3 列 `How` 确定性提取与归属加固、5 道 Gate 及现行看板全面对齐
- **3 列 `How` 状态独立提取与五重防呆加固（`2026-12-24` `PBI-148` / `fb-047`，淘汰旧 2 列行首 `✓ `）**：
  1. `SprintBacklog.md ## 3. How` 采用正式 3 列 `| Done | Slice | Actionable Plan |`（兼容中英表头 `Done/完成 | Slice/切片 | Actionable Plan/Plan/行动计划/可执行计划`、任意合法 `:?-+:?` 分隔行及无外框 GFM 表，包括 `- | - | -` 与 `- | ...` 行）；采用严格 CommonMark 围栏判定（反引号 info string 不得含反引号，防前文行内 ```` ```foo``` ```` 吞表）与奇偶反斜杠 `(?<!\\)(?:\\\\)*\|` 切分单元格（保留行内代码反引号内字面反斜杠如 `` `\\server\share` ``），逐行严格要求 3 列并分流 `< 3` 列（行未写完或尾 `\` 吞竖线）与 `> 3` 列（未转义 `|`）可自愈报错。
  2. 首列 `Done` 仅认 `✓` 为 `done: true`、留空（及只读兼容单个 `-` 或 `—`，严拦 `---`/`——`/`–`/`-—`）为 `done: false`；对首列误填 `[x]`/`[ ]`/`Yes`/`Done`/`✔`/`✅` 等词以及第 2 列 `Slice` 留空、行首或单/多组 `(PBI-xxx)` 标签后残留 `✓`/`[x]` 一律报精确行号与“首列填 `✓` 或留空”指引（绝不扫描第 3 列 `Actionable Plan`，详细施工记录留在 `## 4. Increment`）；同时拦截表内空行断表孤儿块、重复 `How` 表、缺分隔行、旧 2 列表与旧 4+ 列表，并在 `Gate (How → Increment)` 已签但提取到 `0` 条切片时发告警。
  3. 多 PBI 冲刺在第 2 列 `Slice` 写明完整 `(PBI-xxx)` 归属，严格以 `ProductBacklog.md ## 3` 权威已知 PBI ID 集合为准（不以 `Selected PBIs` 自证不存在的 ID）、结合同前缀族及与 `scrum-board-template.html:339` 同构的 `_` 词边界 `(?<![A-Za-z0-9_-])...(?![A-Za-z0-9_-])` 精确归因并携带 `line NN:` 精确行号报错（零误报放行 `UTF-8`/`Tier-2`/`fb-*`/`RAW-*`/`test_PBI-1_lock`、`DECIMAL(10,2)` 与散文 `PBI-10, 50% rollout`，支持独立括号纯数字 ID 如 `(10)` / `(10, 11)`，显式报错拦截 `PBI-10..PBI-12` / `PBI-10..12` / `PBI-10/12` / `(PBI-10, 11)` 简写及未知或未入选 PBI ID，对多 PBI 下 `0` 切片覆盖的入选 PBI 发告警）；单 PBI 冲刺未写 ID 的切片自动归入该唯一 PBI。
  4. 看板 `blocks` 输出 `{n: "1".."k", title: cleanSlice, done}`；当全部切片 `done == false` 时继续优雅降级为纯计划展示（`Slices (N planned)` / `切片（计划 N 项）`，不渲染空完成态与 `✓`/`.full`）。
- **现行看板 5 项忠实对齐**：
  1. **产品短名**：`product.name` 从 `§1.1 Product` 原文按最早出现的 `——` / ` — ` / `：` / `: ` 切分取前段短名，不再整句溢出标题栏。
  2. **归档组计数（superseded by RAW-11：现行看板已移除归档组计数与 `.closed` 徽章）**：`board_check` 与看板严格与 `ProductBacklog.md` 同源读取 `scrum/sprint/README.md`（同一工作区或同一 git `<sha>`，经路径越界安全校验），合计所有合法 `>= 3` 列表有效非占位数据行，文案标为「已归档 N 组」/ `Archived · N groups`。
  3. **Sprint 5 道 Gate 与 `Waiting for PO`**：机械提取 `why-what`、`what-how`、`how-increment`、`increment-test`、`test-close` 5 道 Gate 状态与正文，以及单行 `Waiting for PO`；同门多次出现取**末次生效**；占位符仅判整值 `^<[^>\n]+>$`（保护含 `<=` / `->` 的真实签字）；ISO 日期开头默认已签（仅决策段首显式拒绝/Pending 判未签，保护 `timed-waiting` / `限时等待`）；`Waiting` 过滤空值、`None`/`无`/`暂无` 及其后缀括号说明与占位符。
  4. **IDEO 5 模式 Gate 与 `Waiting for PO`**：机械提取 `Empathize`、`Define`、`Ideate`、`Prototype`、`Test` 5 模式 Gate（含 `next` 下一跳与末次生效，适配非线性 `Prototype ↔ Test` 回环）及非空 `Waiting for PO`，彻底移除过时的「IDEO 无 Gate」提示。
  5. **双模渲染、离线零请求与非原子保存护快照红线**：`scrum-board-template.html` 纯 DOM API（零 `innerHTML`，`<` 转义为 `\u003c`）；静态 `scrum/ScrumBoard.html`（按仓策略选择 gitignored 或在 `main` 追踪，Developer 工作树严守 `0 B` 禁改）在 `file://` 下保持 100% 离线零 `fetch`/零定时器；常驻只读服务 `scrum-board-server.py` 对每条轨道复用完全一致的 `board-data` 提取契约，并通过按 `(track, log)` 粒度的 `WatcherSnapshotState` 在 `0 B` 截断、未达 `## 3.` 半截落盘、缺失 `Gate (How`/`## 4.` 闭合锚点或瞬态半行语法错误时保留最近有效快照并标 `stale: true`。

### 1.4 直切新格式可操作报错、伴生 Wiki 拆页与跨宿主校验
- **直切新格式、无静默回退（AI 角色与校验脚本同责）**：无论是 `scripts/board_check/check.py` 还是无校验脚本的下游项目 AI 角色（`Supporter` / `Master`），面对未迁移旧日志（孤立子标题层级、漏升 `####` 卡片、旧 7 列表、残留内联归档节、旧 4 列 `Work item / Done when`、旧 2 列 `| Slice | Actionable Plan |`、非 3 列异常 `Slice` 表或孤立属性行），一律停手并输出可操作迁移指引（指向 `product-backlog-template.md` 与 `sprint-backlog-template.md` 三列表），绝不静默产出空条目、崩溃或越权改写项目日志；同时明确 `board-data` 精确字段契约（`generated: "YYYY-MM-DD HH:MM"`、`sprints[].gates: [{id, signed, text}]` 固定 5 个 `id`：`why-what`/`what-how`/`how-increment`/`increment-test`/`test-close`、`ideos[].gates: [{mode, signed, next, text}]` 固定 5 模式）。
- **伴生 Wiki 拆页保 `<= 6,144 B`**：从贴顶的 `artifacts/stateless-board.md` 拆出独立原子节点 `artifacts/board-extraction.md` 承接 `board-data` 契约、3 列 `How`/5-Gate/IDEO 提取与旧格式报错规约，全员严格维持 `<= 6,144 B` 纯 LF 且 `SKILL.md` 保 `< 7,200 cp` 单分片，不以电报压缩牺牲规则完整性。
- **校验体系同步升级**：`scripts/wiki_lint.py` 新增 `has_raw10` 防回归规则（检验 `product-backlog-template.md` 扁平 `## 3` → `### <ID>` 结构与零孤立子标题/内联归档节、全库 Mermaid 与活跃正文防回归）；`scripts/check_dsh.mjs` 增补分块产品日志双端承诺逐字节一致回归。

## 2. 校准流图（分块产品日志与忠实看板提取）

```mermaid
flowchart TD
    PB["scrum/ProductBacklog.md<br/>1.1-1.3 Commitments/DoD + 2.x Context + Ch 3 Chunked Cards"]
    SP["scrum/sprint-NN-*/SprintBacklog.md<br/>5 Gates + Waiting + 3-col How (Done | Slice | Actionable Plan)"]
    ID["scrum/ideo-*/IdeoBacklog.md<br/>5 Mode Gates + Waiting"]
    HK["Dual-host Commitments Hooks<br/>(Ch 1 of PB + active Sprint only)"]
    BD["scrum/ScrumBoard.html<br/>(offline board-data: short name, Ch 3 cards, 3-col How Done ticks, 5 Sprint & 5 IDEO Gates)"]

    PB --> HK
    SP --> HK
    PB --> BD
    SP --> BD
    ID --> BD
```
