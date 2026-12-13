---
id: RAW-10
title: "产品日志 §3.1 统一卡片分块与唯一归档总索引、2 列 How 完成标记、5 道 Gate 及现行看板全面对齐"
captured_at: "2026-12-13T18:15:00+08:00[Asia/Shanghai]"
participants:
  - "Product Owner"
  - "Sprint 40 Scrum Master & Developer (Claude Code)"
status: immutable-raw
sources:
  - "Sprint 40 (PBI-129 & PBI-131) PO 拍板决策与 3 项微决策定案 (2026-12-13)"
  - "plugins/ideo-scrum/template/product-backlog-template.md"
  - "plugins/ideo-scrum/board/scrum-board-template.html"
  - "scripts/board_check/check.py"
  - "plugins/ideo-scrum-wiki/skills/wiki/{SKILL.md,_index.md,artifacts/board-extraction.md}"
supersedes_or_tensions:
  - "覆盖 RAW-03 §1.1、RAW-03 §1.2 与 RAW-06 §1.2 中『ProductBacklog.md §3.1 使用 7 列宽表、§3.2 Done and closed 内联保存已完成/已关闭单行索引』：ProductBacklog.md §3.1 改用统一卡片分块（#### <ID>: <Title> + 5 项粗体属性列表），彻底删除 §3.2 节；所有历史归档与非冲刺关闭项统一迁出至 scrum/sprint/README.md 两节分表唯一总索引"
  - "覆盖 RAW-07 §1.3 与 RAW-09 §1.1 中『2 列 | Slice | Actionable Plan | 严禁打勾且看板输出 blocks: []』：2 列 How 允许在第 1 列 Slice 行首使用 ✓ 空格（^✓[ \\t]+）标记已完成切片（绝不扫描第 2 列 Actionable Plan），多 PBI 在 Slice 注明 (PBI-xxx) 归因，看板机械提取 blocks 渲染切片进度并在 0 完成时优雅降级为纯计划态"
  - "覆盖 RAW-07 §1.3 中『看板忽略整个 scrum/sprint/ 且不展示 5 道 Gate / IDEO 模式门禁 / Waiting for PO』：双端承诺 hook 继续忽略全部 scrum/sprint/，而离线看板机械读取同源 scrum/sprint/README.md 统计已归档总数（缺失按 0 通过），并如实提取展示 Sprint 5 道 Gate、IDEO 5 模式 Gate、非空 Waiting for PO 及按分隔符提取的短产品名；移除过时的 ideoNoGate 文案"
  - "补充 RAW-09 §1.3 的 LLM-Wiki 单节点 <= 6,144 B 防过压原则：从仅余 +9 B 的 artifacts/stateless-board.md 拆分出独立原子节点 artifacts/board-extraction.md（全库 21 → 22 节点，全员 <= 6,144 B 纯 LF，SKILL.md 维持单分片 < 7,200 cp）"
---

# 10 · 产品日志 `§3.1` 统一卡片分块、唯一归档总索引与现行看板全面对齐

## 1. PO 核心判断与演进定案

### 1.1 `ProductBacklog.md §3.1` 统一卡片分块结构与彻底删除 `§3.2`
- **废止 7 列宽表与内联历史尾巴**：长期演进的 7 列宽表会导致单行超长触发读取截断，内联 `§3.2` 使历史归档永久滞留于每次必读的产品日志中。现直切为 **Uniform Bullet Card（统一卡片分块）** 并彻底删除 `### 3.2`：
  1. **纯骨架模板形态**：`plugins/ideo-scrum/template/product-backlog-template.md` 保持第 1–2 章及双端承诺/DoD 护栏表不变（零 `<!--` HTML 注释、零 `wiki` 反向引用），`### 3.1 Current items` 内置单张占位卡片：`#### <ID>: <Title>` 下挂 5 项粗体属性 `- **Status**:` / `- **Size**:` / `- **Place**:` / `- **User story**:` / `- **Refinement**:`（模板不含 `### 3.2`）。
  2. **中英双语与冒号兼容**：实际项目日志可用英文键名或中文键名（`状态` / `规模` / `位置` / `用户故事` / `精化`），卡片标题与属性项同时兼容半角 `:` 与全角 `：`（以及 `**Key**:` 与 `**Key:**` 两种粗体冒号写法）；`Size` 允许空值（未定规模前留空，不写 `TBD`）；单条 `Refinement` 可多行续写或内嵌短表，但严禁在 `§3.1` 放回旧 7 列大表。
  3. **排序、编号防撞号与状态真理**：PBI 编号仍为永不复用的顺序号——**新开 PBI 编号必须同时核对 `§3.1` 活跃卡片与 `scrum/sprint/README.md` 历史归档表取最大编号 `+ 1`（绝不可仅看活跃 `§3.1` 顺延，防收官清空后撞号）**；卡片自上而下顺序即 PO 优先级；PBI `Status` 仍唯一活在 `ProductBacklog.md §3.1`，冲刺日志仅引用编号不复写状态；双端承诺 hook（`commitments.sh`、`dsh/commitments.js`）仅扫第 1 章，零代码改动即可保逐字节一致。

### 1.2 `scrum/sprint/README.md` 两节分表唯一归档总索引
- **统一承接全部已归档冲刺与非冲刺关闭项**：
  1. `scrum/sprint/README.md` 是 `scrum/sprint/` 目录下除 `sprint-NN-<suffix>.md` 压缩归档外的唯一索引文件，采用两节分表结构：`## 1. 已归档冲刺`（或英文 `## 1. Archived Sprints`，承接全部冲刺/历史迭代归档，`出处` 链接用同目录相对路径 `[sprint-NN-<suffix>.md](sprint-NN-<suffix>.md)`）与 `## 2. 非冲刺关闭与整理项`（或英文 `## 2. Non-Sprint Closed & Triaged`，承接不经冲刺直接关闭、合并或否决的条目）。
  2. **Review 与日常闭项回写口径**：Sprint Review 压缩归档入 `scrum/sprint/sprint-NN-<suffix>.md` 后，将已完成条目追加到 `scrum/sprint/README.md` 第 1 节并从 `ProductBacklog.md §3.1` 移除；不经冲刺直接关闭或满足的条目记入 `scrum/sprint/README.md` 第 2 节并从 `§3.1` 移除。
  3. **跨工具安全隔离**：双端承诺 hook 继续忽略整个 `scrum/sprint/` 目录（`README.md` 绝不触发承诺或风险注入）；活跃冲刺扫描器与验证脚本跳过 `README.md`（不误收为冲刺归档文件）；无 `scrum/sprint/README.md` 的全新或空白项目按 `closed = 0` 正常通过。

### 1.3 2 列 `How` 完成标记、5 道 Gate 与现行看板全面对齐
- **2 列 `How` 轻量完成标记（零复杂表回流）**：
  1. `SprintBacklog.md ## 3. How` 继续保持极简 2 列 `| Slice | Actionable Plan |`（中英表头），不做 4 列追踪表；开发完成某条切片时，仅在第 1 列 `Slice` 行首加 `✓ `（`^✓[ \t]+`）标记完成，绝不扫描第 2 列 `Actionable Plan`（避免正文里提到 `✓` 引发误报）；详细施工记录、提交 SHA 与自检结果继续留在 `## 4. Increment`。
  2. 多 PBI 冲刺在 `Slice` 文本注明 `(PBI-xxx)` 供看板精确归因（带字母前缀的 ID 如 `PBI-5` 禁止退化为裸数字匹配，防 `5-Gate` 等数字误伤）；单 PBI 冲刺的切片未写 ID 时自动归因给该唯一 PBI。
  3. 看板 `blocks` 输出 `{n: "1".."k", title: cleanSlice, done}`；当全部切片 `done == false`（刚开冲刺或尚未完成任何切片）时优雅降级为纯计划展示（如「切片（计划 N 项）」/ `Slices (N planned)`，不渲染空进度条完成态与 `✓`）。
- **现行看板 5 项忠实对齐**：
  1. **产品短名**：`product.name` 从 `§1.1 Product` 原文按最早出现的 `——` / ` — ` / `：` / `: ` 切分取前段短名，不再整句溢出标题栏。
  2. **归档组计数**：`board_check` 与看板严格与 `ProductBacklog.md` 同源读取 `scrum/sprint/README.md`（同一工作区或同一 git `<sha>`，经路径越界安全校验），合计所有合法 `>= 3` 列表有效非占位数据行，文案标为「已归档 N 组」/ `Archived · N groups`。
  3. **Sprint 5 道 Gate 与 `Waiting for PO`**：机械提取 `why-what`、`what-how`、`how-increment`、`increment-test`、`test-close` 5 道 Gate 状态与正文，以及单行 `Waiting for PO`；同门多次出现取**末次生效**；占位符仅判整值 `^<[^>\n]+>$`（保护含 `<=` / `->` 的真实签字）；ISO 日期开头默认已签（仅决策段首显式拒绝/Pending 判未签，保护 `timed-waiting` / `限时等待`）；`Waiting` 过滤空值、`None`/`无`/`暂无` 及其后缀括号说明与占位符。
  4. **IDEO 5 模式 Gate 与 `Waiting for PO`**：机械提取 `Empathize`、`Define`、`Ideate`、`Prototype`、`Test` 5 模式 Gate（含 `next` 下一跳与末次生效，适配非线性 `Prototype ↔ Test` 回环）及非空 `Waiting for PO`，彻底移除过时的「IDEO 无 Gate」提示。
  5. **离线与安全红线不变**：看板保持 100% 离线、纯 `textContent`（零 `innerHTML`）、`<` 转义为 `\u003c`、`scrum/ScrumBoard.html` 保持 gitignored 不入库。

### 1.4 直切新格式可操作报错、伴生 Wiki 拆页与跨宿主校验
- **直切新格式、无静默回退（AI 角色与校验脚本同责）**：无论是 `scripts/board_check/check.py` 还是无校验脚本的下游项目 AI 角色（`Supporter` / `Master`），面对未迁移旧日志（`§3.1` 旧 7 列表、残留 `§3.2`、旧 4 列 `Work item / Done when`、3+ 列 `Slice` 表、孤立属性行、或非空却无任何合法 `>= 3` 列归档表的 `scrum/sprint/README.md`），一律停手并输出可操作迁移指引（指向目标模板与 `scrum/sprint/README.md`），绝不静默产出空条目、崩溃或越权改写项目日志；同时明确 `board-data` 精确字段契约（`generated: "YYYY-MM-DD HH:MM"`、`sprints[].gates: [{id, signed, text}]` 固定 5 个 `id`：`why-what`/`what-how`/`how-increment`/`increment-test`/`test-close`、`ideos[].gates: [{mode, signed, next, text}]` 固定 5 模式、`scrum/sprint/README.md` 归档表须 `>= 3` 列且含归档语义表头）。
- **伴生 Wiki 拆页保 `<= 6,144 B`**：从贴顶的 `artifacts/stateless-board.md` 拆出独立原子节点 `artifacts/board-extraction.md` 承接 `board-data` 契约、2 列 `How`/5-Gate/IDEO/归档提取与旧格式报错规约（全库 21 → 22 节点），全员严格维持 `<= 6,144 B` 纯 LF 且 `SKILL.md` 保 `< 7,200 cp` 单分片，不以电报压缩牺牲规则完整性。
- **校验体系同步升级**：`scripts/wiki_lint.py` 新增 `has_raw10` 防回归规则（检验 `product-backlog-template.md` 分块结构与零 `§3.2`、全库 Mermaid 禁留 `7-col`/`-> 3.2`/看板忽略 `scrum/sprint/`、活跃正文禁留 `§3.2`/7 列/无勾选 `How`/`ideoNoGate`）；`scripts/check_dsh.mjs` 增补分块产品日志 + `scrum/sprint/README.md` 双端承诺逐字节一致回归。

## 2. 校准流图（分块产品日志、唯一归档总索引与忠实看板提取）

```mermaid
flowchart TD
    PB["scrum/ProductBacklog.md<br/>1.1-1.3 Commitments/DoD + 2.x Context + 3.1 Chunked Cards (no 3.2)"]
    AR["scrum/sprint/README.md<br/>1. Archived Sprints + 2. Non-Sprint Closed (sole index)"]
    SP["scrum/sprint-NN-*/SprintBacklog.md<br/>5 Gates + Waiting + 2-col How (leading tick in col 1)"]
    ID["scrum/ideo-*/IdeoBacklog.md<br/>5 Mode Gates + Waiting"]
    HK["Dual-host Commitments Hooks<br/>(Ch 1 of PB + active Sprint only; ignores all scrum/sprint/)"]
    BD["scrum/ScrumBoard.html<br/>(offline board-data: short name, 3.1 cards, README groups, 2-col How ticks, 5 Sprint & 5 IDEO Gates)"]

    PB --> HK
    SP --> HK
    PB --> BD
    AR -- "same-source group count" --> BD
    SP --> BD
    ID --> BD
```
