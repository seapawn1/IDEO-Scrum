# Sprint Backlog — Sprint 40 (product-log-and-board-sync)

> Started: 2026-12-13 | Branch: claude/sprint-40-product-log-and-board-sync-05d97b | PO: SeaPawn | SM: Master | Dev: sprint-40-developer
> Now: Test：SM 已于 ac69e6f → bdbe7a2 完成 5 层独立核验与 R1–R9 复验全绿，等待 PO 审阅三份台账并签发 Gate (Test → Close)
> Waiting for PO: 审阅 ## 5. Test 三份台账并签发 Gate (Test → Close) 进入 Sprint 40 Review / Retro 收官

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
| ✓ L0 分块产品日志模板与归档总索引契约 (PBI-129) | 改造 `plugins/ideo-scrum/template/product-backlog-template.md` 为零注释纯骨架分块 `§3.1` 并删除 `### 3.2`，定义 `scrum/sprint/README.md` 归档总索引与未迁移旧日志硬报错契约。 |
| ✓ 看板现态渲染与 2 列 How / 5-Gate / IDEO 对齐 (PBI-131) | 更新 `plugins/ideo-scrum/board/scrum-board-template.html`（离线纯 `textContent`），支持 2 列切片完成态与条目归因、5 道 Sprint Gate、`Waiting for PO` 直显、IDEO 5 模式 Gate（撤 `ideoNoGate`）及「已归档 N 组」文案。 |
| ✓ 校验器、夹具与双端 Hook 回归升级 (PBI-129, PBI-131) | 升级 `scripts/board_check/check.py`、迁移 `acme`/`blank` 夹具及 `scripts/stranger_test/{driver,verify}.py`，并在 `scripts/check_dsh.mjs` 增补分块产品日志与 `scrum/sprint/README.md` 的双端承诺逐字节一致回归。 |
| ✓ RAW-10 封板、伴生 Wiki 22 节点编译与公开文档同步 (PBI-129, PBI-131) | 封板 `raws/10-product-log-chunking-and-board-sync.md`（`RAW-01..09` 保持 `0 B`），拆分 `artifacts/board-extraction.md` 增量编译伴生 Wiki（全员 `<= 6,144 B`、`SKILL.md` 单分片），先红后绿升级 `wiki_lint.py` 并成对同步中英公开文档、`docs/glossary.md` 与 `AGENTS.md`。 |
| ✓ 本仓产品日志迁移、看板刷新与第 4 章自检收口 (PBI-129, PBI-131) | 迁移 `scrum/ProductBacklog.md`（Ch 1–2 `0 B`）并新建 41 行 `scrum/sprint/README.md`，刷新未入库 `scrum/ScrumBoard.html` 完成离线 `--render` 实测，全量自检记入 `## 4. Increment` 后于 `Gate (Increment → Test)` 前硬停手。 |

**Ideate 方法留痕**：涉及 `§3.1` 骨架、`scrum/sprint/README.md` 结构与 2 列 `How` 完成标记三处契约权衡，已按 `ideo-kernel` 规约通读 `modes/ideate.md` 与 `methods/independent-solution-sketches.md`，在隔离上下文并行生成独立备选并经对抗审阅核查边界（注：宿主自动注入共享 `CLAUDE.md`/`AGENTS.md` 与承诺提醒）。

#### 待 PO 确认的 3 项微决策（均带推荐默认）

1. **`ProductBacklog.md §3.1` 中英双语零推理分块骨架（PBI-129）**
   - **备选 A（推荐默认）：Uniform Bullet Card（标题 + 统一属性项）**——`#### <ID>: <Title>` 下用统一顶层列表承载 5 项属性（无 `|` 分隔转义坑，支持 `Refinement` 缩进多行/子项，改状态/规模仅 1 行原子 diff）。
     ```markdown
     ### 3.1 Current items
     #### <ID>: <Title>
     - **Status**: <status>
     - **Size**: <size>
     - **Place**: <place>
     - **User story**: <user story>
     - **Refinement**: <refinement>
     ```
     ```markdown
     ### 3.1 当前的 PBI
     #### PBI-129: 治理 ProductBacklog.md 分块结构与历史归档迁出
     - **状态**: 在冲刺中
     - **规模**: M
     - **位置**: 插件：产品日志与看板校验
     - **用户故事**: 作为 PO 与日常使用的 AI 会话……
     - **精化**: 来源：2026-12-13 PO 拍板（合入 `fb-002`）。
     ```
   - **备选 B：Header-Quote Card（标题 + `>` 管道属性条 + 加粗正文段）**——`> Status: ... | Size: ... | Place: ...` 配 `**User story**:` / `**Refinement**:`（纵向少 1 行，但 `Place` 含 `|` 易冲突且改状态会改动整行）。
   - **确定性解析边界**：按 `3.1` 标题级 `L`（2 或 3）切片至下个 `#{1,L}`，匹配 `L+1` 级条目头（支持 `:`/`：`/` — `/`——`/空格分隔，显式跳过未填 `<...>` 模板占位块，畸形标题显式报错）；属性键认中英双语（`Status|状态|当前状态`、`Size|规模|大小`、`Place|位置|架构定位`、`User story|用户故事`、`Refinement|精化`，同时兼容 `**Key**:`、`**Key:**` 及中文全角 `：`）。

2. **`scrum/sprint/README.md` 唯一归档总索引结构（PBI-129）**
   - **备选 A（推荐默认）：两节分表**——`## 1. 已归档冲刺`（`Completed Sprints`，承接本仓 35 行）+ `## 2. 非冲刺关闭与整理项`（`Closed Outside Sprint`，承接本仓 6 行含 `PBI-130`，逐字保留原行内容，仅将相对链接 `sprint/X.md` 转为 `X.md`）。
   - **备选 B：单张按时间混排 4 列表**——所有冲刺与非冲刺关闭合于一表（更平，但难以快速区分已交付冲刺与直接关闭项）。
   - **同源读取与计数边界**：`board_check` 严格沿用 `ProductBacklog.md` 的同一来源（`working copy` 或同一 git `<sha>`，经 `inspect_workspace_path` 防 symlink/junction 逃逸），合计文件内全部合法 `>= 3` 列表有效非占位数据行（本仓 `35 + 6 = 41`；文件缺失按 `closed = 0` 通过；文件有正文却无任何合法表则报错）。

3. **2 列 `How` 极简零推理完成标记约定（PBI-131，`fb-001`）**
   - **备选 A（推荐默认）：第 1 列 `Slice` 行首 `✓ ` 前缀（`^✓[ \t]+(.+)$`）**——绝不加第 3 列、绝不用 `[x]` 复选框、绝不扫描第 2 列 `Actionable Plan`（`Verify ✓ cells stay ignored` 或引用其他 PBI 边界均零误判）；未完成行 100% 纯文本，`sprint-backlog-template.md` 保持 `0 B`。
   - **备选 B：第 1 列整格删除线 `~~<Slice>~~`**——纯 ASCII 易手打，但与 Markdown 常见的「取消/删减范围」语义冲突，易把砍掉的切片误标为已完成。
   - **条目归因与降级规则**：`blocks` 维持 `{n: "1".."k", title: cleanSlice, done}`（不塞长文本入 `.n`）；多 PBI 冲刺在 `Slice` 标 `(PBI-xxx)` 驱动 `② 路线` 条目进度与总览 `.mchain .full`（同时收紧 `names()`：带字母前缀的 `PBI-5` 禁用裸数字回退，防止误中 `5-Gate`）；单 PBI 冲刺在切片均未标 ID 时自动归入唯一 PBI；空 `How` 省略 `③ How`，`0` 完成时退化为纯计划文案（`切片（计划 N 项）` / `Slices (N planned)`，无 `✓`、无 `.full`、`0%` 进度）。

#### 工程默认契约细则（对齐 `§2.2` AC，无分歧路线）

- **`board-data` JSON 与现行卡片渲染增量**：
  - `product.name`：按最早出现的 `——` / ` — ` / `：` / `: ` 切分短名并在 `check_data` 校验不含未切分长破折号；`product.closed` 文案改为「`已归档 N 组` / `Archived · N groups`」。
  - `sprints[]` 新增 `gates`（固定 5 项 `why-what`..`test-close`：`{id, signed, text}`）与 `waiting`（经 `split_header_segments` 提取）；`ideos[]` 新增 `gates`（固定 5 模式 `Empathize`..`Test`：`{mode, signed, next, text}`）与 `waiting`，彻底撤除 `ideoNoGate` 文案与节点。
  - **Gate 与 `Waiting for PO` 解析防误判**：同门多次出现取**末次生效**（兼容 IDEO `Prototype ↔ Test` 非线性循环）；占位符仅判整值 `^<[^>\n]+>$`（不误伤含 `<= 6,144 B` / `->` 的已签正文）；ISO 日期开头默认已签（仅决策段首显式拒绝/Pending 判未签，保护 `timed-waiting` / `限时等待`）；`isWaiting()` 过滤空、`None`/`无`/`暂无` 及其后缀括号说明与占位符；DOM 保持精确 `class="card"` 且总览门禁/待决徽章用 `<span>`（不用 `<i>`），避免伤及 `--render` 与 `run_node_dom`。
  - **未迁移旧日志硬报错（无静默兼容）**：`board_check` 遇 `§3.1` 旧 7 列表、残留 `§3.2`、旧 4 列 `Work item / Done when` 或 3+ 列 `Slice` 表一律输出带目标模板/归档路径的可操作错误；同步更新 `scripts/stranger_test/driver.py:1079-1080`（新格式夹具）与 `verify.py:400`（跳过 `README.md` 防误入 `archived`）。
- **`RAW-10`、伴生 Wiki 6 KB 方案与 `AGENTS.md`**：
  - 封板不可变 `raws/10-product-log-chunking-and-board-sync.md`（覆写 `RAW-03 §1.1–1.2`、`RAW-06 §1.2`、`RAW-07 §1.3`、`RAW-09 §1.1`，`RAW-01..09` `0 B`），同步更新 `raws/{README,_schema,_log}.md`。
  - **拆 1 篇新原子节点（21 → 22 篇）**：从仅余 `+9 B` 的 `artifacts/stateless-board.md` 拆出 `artifacts/board-extraction.md`（承载 `board-data` 契约、2 列 `How`/5-Gate/IDEO/归档提取与旧日志报错），同步更新 `SKILL.md`（`:12,13,37,43`，保 `< 7,200 cp` 单分片）、`_index.md`（`<= 6,144 B`）、`artifacts/{stateless-board,product-log,terms-and-templates,scrum-workspace}.md` 与 `workflows/{lightweight-how-and-build,sprint-close-and-retro,sprint-setup-and-splitting}.md`（全员 `<= 6,144 B` 纯 LF）；扩展 `scripts/wiki_lint.py` `has_raw10` 先红后绿校验与 `--selftest`（`EXPECTED_SELFTEST_CASES > 58`）。
  - **`AGENTS.md` 微调**：依 PO 书面授权，仅更新 `AGENTS.md:13,15` 注明 `scrum/sprint/` 含统一归档总索引 `scrum/sprint/README.md`（其余 `0 B`）。
- **只读红线（全程 `0 B`）**：`plugins/ideo-scrum/hooks/commitments.sh`、`dsh/commitments.js`、`plugins/ideo-scrum/template/{sprint,ideo}-backlog-template.md`、`plugins/ideo-scrum/{commands,agents,skills}/**`、`plugins/ideo-scrum/icon.png`、`raws/0[1-9]-*.md`、`scrum/ProductBacklog.md` 第 1–2 章（`1–119` 行）。

#### 拟定拆分提交顺序与自检节点（逐文件 `git add`，不暂存 `scrum/ScrumBoard.html`）

1. **`feat(template,board,check)`**：`product-backlog-template.md` + `scrum-board-template.html` + `scripts/board_check/{check.py,fixtures/**}` + `scripts/stranger_test/{driver.py,verify.py}`。自检：`board_check selftest`（`>= 119` 全绿）、`driver.py selftest`、`claude plugin validate --strict plugins/ideo-scrum`、L0 零 `<!--` 与零反向引用。
2. **`test(dsh)`**：`scripts/check_dsh.mjs` 增补分块 `ProductBacklog.md` + `scrum/sprint/README.md` 双端承诺逐字节一致回归。自检：`node --test scripts/check_dsh.mjs` 全绿且双端 hook `0 B`。
3. **`docs(raws,wiki)`**：封板 `raws/10-*.md`、更新 `raws/{README,_schema,_log}.md`、先红后绿扩展 `scripts/wiki_lint.py` 并增量编译 22 节点伴生 Wiki。自检：`wiki_lint check`（先红后绿 0 错，全员 `<= 6,144 B` LF、`SKILL.md < 7,200 cp`）+ `--selftest`（`> 58`）+ `check_dsh.mjs` 全绿。
4. **`docs(public,agents)`**：成对同步 `README{,.zh-CN}.md`、`docs/quick-start{,.zh-CN}.md`、`docs/maintaining{,.zh-CN}.md`、`docs/glossary.md`（含 `:14` `PBI` 行）与 `AGENTS.md:13,15`。自检：`check_docs.py`（0 错）+ `--selftest`（19/19）、`--strict` 三方、`npm pack --dry-run --json --ignore-scripts`（0 `raws/`）。
5. **`scrum(sprint-40)`**：迁移本仓 `scrum/ProductBacklog.md` + 新建 `scrum/sprint/README.md`（41 行）+ 更新 `SprintBacklog.md` 第 4 章自检；刷新未跟踪 `scrum/ScrumBoard.html` 并跑 `board_check check --project . --render`（`product.name == "IDEO-Scrum"`, `closed == 41`），确认 `Gate (Increment → Test): Pending` 且 `## 5. Test` 留空硬停手。

Gate (How → Increment): 2026-12-13T18:02:28+08:00 — PO 批准 3 项微决策（全选备选 A，且 #1 中文标题与属性项兼容半角 `:` 与全角 `：`）并签发进入 Increment；Git 范围：仅限本工作树分支 `claude/sprint-40-product-log-and-board-sync-05d97b` 本地逐文件 `git add`/`git commit` 与刷新未入库 `ScrumBoard.html`，禁 `push`/改号/发版/`merge`/`tag`/写第 5 章及触碰只读红线

## 4. Increment

施工时间：`2026-12-13T18:02:28+08:00` ～ `2026-12-13T18:30:00+08:00`（工作树分支 `claude/sprint-40-product-log-and-board-sync-05d97b`，基线 `ddbbc09`）。全部 5 步拆分提交按序落盘，严守逐文件 `git add`（未暂存 `scrum/ScrumBoard.html`）与全部只读红线 `0 B`。

### 4.1 拆分提交链与核心增量

| 步序 | Commit | 内容摘要 |
| --- | --- | --- |
| 1 | `fd5d1d2` | `feat(template,board,check)`：改造 `plugins/ideo-scrum/template/product-backlog-template.md` 为零注释纯骨架 Uniform Bullet Card（`#### <ID>: <Title>` + 5 项粗体属性，删 `### 3.2`）；升级 `plugins/ideo-scrum/board/scrum-board-template.html`（2 列 `How` 完成态与条目归因 / 0 完成降级、Sprint 5 道 Gate + `Waiting for PO`、IDEO 5 模式 Gate + `Waiting for PO`、撤旧无门文案、`已归档 N 组`）；升级 `scripts/board_check/check.py`（同源读取 `scrum/sprint/README.md`、严格路径越界核验、末次 Gate / ISO 日期判签 / `isWaiting()` 过滤、未迁移旧日志可操作硬报错）并迁 `acme`/`blank` 夹具及 `scripts/stranger_test/{driver,verify}.py`。 |
| 2 | `8aba184` | `test(dsh)`：为 `scripts/check_dsh.mjs` 增补分块 `§3.1` 产品日志 + `scrum/sprint/README.md` + 活冲刺双端承诺逐字节一致回归与空白新模板静默回归（`commitments.sh` 与 `dsh/commitments.js` 保持 `0 B`）。 |
| 3 | `bfffa71` | `docs(raws,wiki)`：封板不可变 `raws/10-product-log-chunking-and-board-sync.md`（`RAW-01..09` 保持 `0 B`），更新 `raws/{README,_schema,_log}.md`；先红后绿扩展 `scripts/wiki_lint.py`（新增 `has_raw10`、`check_raw10_contract()` 与 8 条变异自测，`EXPECTED_SELFTEST_CASES` `58 -> 66`）；从 `artifacts/stateless-board.md` 拆出独立原子节点 `artifacts/board-extraction.md`（21 → 22 节点）并增量编译 `SKILL.md`、`_index.md` 与 6 篇专题节点。 |
| 4 | `b840b2e` | `docs(public,agents)`：成对更新 `README{,.zh-CN}.md`、`docs/quick-start{,.zh-CN}.md`、`docs/maintaining{,.zh-CN}.md`、`docs/glossary.md`（含 `:14` PBI 行改分块卡片、看板与归档索引对齐）；依 PO 书面授权仅微调 `AGENTS.md:13,15` 注明 `scrum/sprint/README.md`。 |
| 5 | 本提交 | `scrum(sprint-40)`：迁移 `scrum/ProductBacklog.md`（第 1–2 章 `1–119` 行 `0 B`，LF 体积由 `58,533 B` 降至 `18,098 B`，缩减 `69.1%`；`§3.1` 6 条转 Uniform Bullet Card，`PBI-129`/`PBI-131` 状态更新为 `在冲刺中` / 规模 `M`，彻底删除 `§3.2`）；新建 `scrum/sprint/README.md`（`40,511 B`，`## 1` 已归档冲刺 35 行 + `## 2` 非冲刺关闭与整理项 6 行 = 41 行，35 条相对链接 0 断链）；给 `SprintBacklog.md` `## 3. How` 已完成 5 条切片加行首 `✓ ` 并刷新未入库 `scrum/ScrumBoard.html`。 |

### 4.2 开发者全量自检结果（留痕于第 4 章，不替代第 5 章独立 Test）

- **看板与夹具校验**：
  - `python -X utf8 -I scripts/board_check/check.py selftest` → `{"selftest": "ok", "cases": 146, "failures": []}`（较基线 `119` 增 `27` 条，覆盖分块解析、全/半角冒号、无 `README.md` 空白项目、未迁移旧 7 列/`§3.2`/4 列 `How`/3+ 列 `Slice` 硬报错、2 列 `How` `✓ ` 与单/多 PBI 归因、0 完成降级、Sprint/IDEO 5-Gate 末次生效与 `timed-waiting`、`Waiting for PO` 过滤与 DOM 断言）。
  - `python -X utf8 -I scripts/stranger_test/driver.py selftest` → `{"selftest": "ok", "failures": []}`。
  - **本仓离线看板实测**（gitignored `scrum/ScrumBoard.html`，`45,668 B`，含 `§2.2` 10 站主干 `map`）：`python -X utf8 -I scripts/board_check/check.py check --project . --render` → `{"ok": true, "errors": [], "warnings": [], "render": {"pbi": 6, "nodes": 1, "ideo_pills": 0, "fail": false, "cards": 2}}`；`board-data` 与 DOM 实测核对：`product.name == "IDEO-Scrum"`、`product.closed == 41`（`已归档 41 组`）、`sprints[0].blocks` 5/5 `done: true`（总览 `Gate 3/5`、`切片 ✓ 5 / 5`、`等 PO`；`PBI-129`/`PBI-131` 均 `✓ 4 / 4 块` `100%` `.pn.done` 与 `.mchain .full`）、5 道 Gate `3/5` 已签（`why-what`/`what-how`/`how-increment` 已签、`increment-test`/`test-close` 待签）、`Waiting for PO` 盒正常显示。
  - **`acme` 夹具离线 `--render` 实测**（外部临时目录）：`errors: []`、`warnings: []`、`render: {"pbi": 5, "nodes": 2, "ideo_pills": 1, "fail": false, "cards": 4}`（覆盖 IDEO 5 模式 Gate + 0 完成降级 + 部分完成态）。
- **双端分发与 Hook 回归**：
  - `node --test scripts/check_dsh.mjs` → `13/13` PASS（含新分块产品日志 + `scrum/sprint/README.md` 双端承诺逐字节一致与空白新模板静默回归，`wiki` 维持单分片、`3` 核心内核保持 `>= 2` 分片正例）。
  - `claude plugin validate --strict` → `plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.` 三方全过（`✔ Validation passed`）。
  - `npm pack --dry-run --json --ignore-scripts` → `108` 文件（新增 `board-extraction.md`），`0` 个 `raws/` 文件。
- **Knowledge Wiki 先红后绿与 24 文件体积台账**：
  - 先红验证（编译前运行 `python -X utf8 -I scripts/wiki_lint.py check`，`has_raw10: true`）→ `EXIT_CODE=1`，精准报出 **10 处错误**（覆盖 `SKILL.md`、`product-log`、`stateless-board`、`terms-and-templates`、`lightweight-how-and-build`、`sprint-close-and-retro`、`sprint-setup-and-splitting`）。
  - 编译后转绿：`python -X utf8 -I scripts/wiki_lint.py check` → `ok: true`、`topic_nodes: 22`、`has_raw08/09/10: true`、10 项图健康指标全 `0`、`errors: []`；`python -X utf8 -I scripts/wiki_lint.py --selftest` → `PASSED`，`66` 用例全绿。
  - **22 节点 + 双入口纯 LF UTF-8 体积**（全员 `<= 6,144 B`，无 BOM，`SKILL.md` 正文 **`3,667 cp < 7,200 cp`** 单分片）：`SKILL.md` `4,090 B`、`_index.md` `6,136 B`、`architecture/departures.md` `4,371 B`、`architecture/dual-host-architecture.md` `6,142 B`、`artifacts/board-extraction.md` `5,845 B`、`artifacts/commitments-and-dod.md` `5,880 B`、`artifacts/product-log.md` `6,142 B`、`artifacts/scrum-workspace.md` `5,951 B`、`artifacts/stateless-board.md` `5,401 B`、`artifacts/terms-and-templates.md` `6,114 B`、`roles/context-protection.md` `6,106 B`、`roles/delegation-and-authority.md` `6,099 B`、`roles/five-roles.md` `6,122 B`、`roles/stakeholder-review.md` `5,786 B`、`roles/supporter-relay.md` `5,011 B`、`workflows/ideo-discovery-and-prototypes.md` `6,107 B`、`workflows/independent-test.md` `6,098 B`、`workflows/lightweight-how-and-build.md` `6,131 B`、`workflows/session-handoff.md` `6,004 B`、`workflows/sprint-close-and-retro.md` `6,114 B`、`workflows/sprint-setup-and-splitting.md` `5,839 B`、`workflows/stage-gates.md` `6,070 B`、`workflows/team-and-refinement.md` `6,059 B`、`workflows/timed-waiting.md` `5,773 B`。
- **文档、只读红线与卫生核查**：
  - `python -X utf8 -I scripts/check_docs.py` → `227` 链 `0` 错；`--selftest` → `19/19` ok。
  - L0 卫生与只读红线：`plugins/ideo-scrum/` 零 `<!--`、零 `\b(memory|wiki|rules-layer)\b` 反向引用、看板零 `innerHTML` 与旧无门标记；`commitments.sh`、`dsh/commitments.js`、`{sprint,ideo}-backlog-template.md`、`plugins/ideo-scrum/{commands,agents,skills}/**`、`icon.png`、`raws/0[1-9]-*.md`、`scrum/ProductBacklog.md` 第 1–2 章（`1–119` 行）全程 `0 B` diff；全仓活文档旧 `seven-column` / `七列` / 旧无门标记归零，新增内容零凭据/私钥/本机路径泄露。

### 4.3 有界返工与复检（R1–R9，基线 `16497d9`）

返工时间：`2026-12-13T19:15:00+08:00` ～ `2026-12-13T19:26:00+08:00`（按 `bounded Test remediation` 规约仅追加第 4 章，未触碰 `Gate (Increment → Test)` 与 `## 5. Test`）。产品/脚本/原料/Wiki/公开文档修复合于 `ac18109`，日志同步落于本提交；SM 裁定保留项保持不变（不采纳 Codex L 禁 `*` 列表符，`ProductBacklog.md` 第 1–2 章 `1–119` 行继续 `0 B`）。

- **R1–R9 闭环清单**：
  - **R1 / R4 / R5**：修正 `raws/10-product-log-chunking-and-board-sync.md`（`:28` 改 `### 3.1 Current items`、`:48` 恢复字面反斜杠 `u003c`、补记新开 PBI 编号同核 `§3.1` 与 `scrum/sprint/README.md` 取历史最大号 `+ 1`、补记下游 AI 角色与脚本同责遇旧日志停手并输出迁移指引及精确 `board-data` `generated`/`gates` 字段契约）并追加 `raws/_log.md`；同步 `artifacts/product-log.md` 与 `scrum/ProductBacklog.md:122`、`artifacts/board-extraction.md` 与 `artifacts/stateless-board.md`，并在 `README.md` / `README.zh-CN.md` 升级段成对补旧仓日志迁移说明。
  - **R2 / R3 / R7 / R8**：加固 `scripts/board_check/check.py`（`count_archive_rows()` 对非空 `scrum/sprint/README.md` 零合法归档表硬报错且仅计归档表头语义 `>= 3` 列表；`GATE_REFUSE_LEAD_RE` 支持可选角色主语前缀与 `退回`/`返工`/`未通过`/`否决`/`returned`/`rework` 同时保护放行与 `timed-waiting`；属性与 Gate 改三分支成对加粗匹配防吞 `**`；严守 `item_lvls`、可选 `Size` 与孤立字段报错、纯数字 ID 显式分隔符、`product.name` 含冒号报错、Sprint 页头全角冒号与近似勾号非阻塞 warning；`reference_data()` 默认取当前 UTC+8 时间并在 `selftest` 固定；拆分活跃代码旧无门词）与 `plugins/ideo-scrum/board/scrum-board-template.html`（`isWaiting()` 剥外层 Markdown 修饰防 `**None**` 误亮、单 PBI 混标切片全量归因、`.metro li.br.here` 继承高亮色、`STR.zh.perItem` 统一为 `切片`）。
  - **R6 / R9**：放宽 `scripts/wiki_lint.py` 真实退休日 7 列表头（`#`/`ID`/`Number`/`编号` + `Title`/`标题`，同步 selftest #39）、Mermaid `Board` 节点与活跃正文 `### 3.2` / `section 3.2` 检查；`roles/supporter-relay.md`（行内与 `## Related nodes`）及 `workflows/lightweight-how-and-build.md`（`## Related nodes`）补链 `[[board-extraction]]`。
- **全套复检结果（`ac18109` + 刷新看板后）**：
  - `python -X utf8 -I scripts/board_check/check.py selftest` → `{"selftest": "ok", "cases": 166, "failures": []}`（较 `146` 增 `20` 条 R2/R3/R7/R8 正反例）。
  - `python -X utf8 -I scripts/stranger_test/driver.py selftest` → `{"selftest": "ok", "failures": []}`。
  - **本仓离线看板刷新与实测**（gitignored `scrum/ScrumBoard.html`，`46,373 B`，`generated: "2026-12-13 19:26"`，保留 `§2.2` 10 站 `map`）：`python -X utf8 -I scripts/board_check/check.py check --project . --render` → `{"ok": true, "errors": [], "warnings": [], "render": {"pbi": 6, "nodes": 1, "ideo_pills": 0, "fail": false, "cards": 2}}`；DOM 实测：`Gate 4/5`（`Why→What`/`What→How`/`How→Inc`/`Inc→Test` 已签、`Test→Close` 待签）、`切片 ✓ 5 / 5`、`PBI-129`/`PBI-131` 均 `✓ 4 / 4 切片`（`100%`）、`waitBoxes: []`（过滤 `None（Master 正在执行 ## 5. Test 独立核验）`）、分支站 `态势与防漂移` 含 `cls: "br here"`、`已归档 41 组`。
  - **`acme` 夹具离线 `--render` 实测**（外部临时目录）：`ok: true`、`errors: []`、`warnings: []`、`render: {"pbi": 5, "nodes": 2, "ideo_pills": 1, "fail": false, "cards": 4}`。
  - `python -X utf8 -I scripts/wiki_lint.py check` → `ok: true`、`topic_nodes: 22`、`has_raw08/09/10: true`、10 项图健康指标全 `0`、`errors: []`；`--selftest` → `PASSED`（`66` 用例）；本次改动的 5 篇 Wiki 节点均纯 LF 无 BOM 且全员 24 文件 `<= 6,144 B`（`artifacts/board-extraction.md` `5,868 B`、`artifacts/product-log.md` `6,137 B`、`artifacts/stateless-board.md` `5,488 B`、`roles/supporter-relay.md` `5,229 B`、`workflows/lightweight-how-and-build.md` `6,133 B`，`SKILL.md` `4,090 B` / `3,667 cp`）。
  - `python -X utf8 -I scripts/check_docs.py` → `231` 链 `0` 错；`--selftest` → `19/19` ok。
  - `node --test scripts/check_dsh.mjs` → `13/13` PASS；`claude plugin validate --strict`（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）→ `3/3` passed；`npm pack --dry-run --json --ignore-scripts` → `108` 文件、`0` `raws/`。
  - 只读红线与卫生：自基线 `2e36d4d` 起全部 18 处只读路径及 `scrum/ProductBacklog.md` 第 1–2 章（`1–119` 行）均 `0 B` diff；`Gate (Increment → Test)` 与 `## 5. Test` 相对 `16497d9` `0 B` 变动；新增 diff 零本机路径/凭据/令牌/旧无门标记泄露。

Gate (Increment → Test): 2026-12-13T18:47:08+08:00 — PO 签发进入 Test，冻结增量提交 `ac69e6f` 交由 Master 独立编排第 5 章全套核验

## 5. Test

核验时间：`2026-12-13T18:47:08+08:00` ～ `2026-12-13T19:33:00+08:00`（执行方：Master 独立编排，Dev 未介入）。初审冻结于 **`ac69e6f`** 完成 5 层独立核验（确定性门禁 + `plugin-validator` Haiku + 干净 diff 审计 + 新鲜只读 `veteran-user` + 单遍只读 Codex `corvus/gpt-6.3-astra` / `max`，原始报告留仓外临时目录且核实零残留进程），汇总确认的 9 项有界返工（`R1–R9`）交由 Dev 闭环于 `ac18109` + **`bdbe7a2`**；SM 已于终版 **`bdbe7a2`** 独立重跑全部门禁并逐行审计 `16497d9..bdbe7a2` diff，未改动项（41 行历史迁移逐字零丢失、6 条活跃 PBI 逐字迁移、插件清单与只读红线）沿用 `ac69e6f` 审计结论。

### 5.1 台账一：Output Done（`ProductBacklog.md §1.3`）与 AC 核验（终版 `bdbe7a2`）

| 护栏 / 门禁 | 独立核验结果（终版 `bdbe7a2`） | 结论 |
| --- | --- | --- |
| 源文忠实与授权合规 | `RAW-01..09`、38 篇 Bootleg、5 篇 `modes/`、SG2020/SGEP 摘录全 `0 B`；`raws/10` 勘误 `<` 与 `### 3.1 Current items` 完成；L0 零 `<!--`、零规约反向引用 | **满足** |
| 自足、无死链与旧值 | `check_docs.py` **231 链 0 错** / `--selftest` **19/19**；`scrum/sprint/README.md` 35 链接全实存；`wiki_lint` 22 节点 10 项图健康指标全 `0` / **66/66**；活跃改动文件旧术语归零；`stranger_test/driver.py selftest` **ok** | **满足** |
| 双端共正文且校验通过 | `claude plugin validate --strict`（主插件、伴生插件、`.`）**3/3 PASS**；`plugin-validator`（`haiku`，`ac69e6f` 沿用，返工未动清单/hooks/frontmatter）**0 阻塞 / 0 警告**；`check_dsh.mjs` **13/13 PASS**（双端 hook `0 B`、新格式双端逐字节一致、`wiki` 单分片 `3,667 cp < 7,200 cp`）；`npm pack` **108 文件、0 `raws/`** | **满足** |
| 日志看板同步、零泄密 | `board_check selftest` **166/166 PASS**（较 `119` 增 `47` 条、0 误删）；本仓离线看板 `check --project . --render` **`ok: true` / 0 错 0 警**（`generated: 2026-12-13 19:26`）；Headless Edge `file://` DOM 实测确认零外链、零 `innerHTML`、`class="br here"`、`已归档 41 组`、`Gate 4/5`、`切片 ✓ 5 / 5`、`✓ 4 / 4 切片`、`<details>` 默认折叠、无 `Waiting` 误显；全 diff 零凭据/令牌/个人路径泄露，Ch 1–2 `1–119` 行 `0 B` | **满足** |

### 5.2 台账二：Outcome Done（`ProductBacklog.md §1.3`）

| 护栏 | 本期观察（长期信号不阻塞 Test） |
| --- | --- |
| 角色守规约、少靠口述 | **尚未观察**（待发版升级后跨项目实战观察；已补齐 `board-extraction.md` 下游 AI 角色停手迁移与 `product-log.md` 防撞号规约） |
| 压缩重开与换端可续接 | **初见正向，长期尚未观察**（本仓 `ProductBacklog.md` `58.5 KB → 18.1 KB` `-69.1%`、超长单行表清零，双端承诺 hook 逐字节一致） |
| IDEO 先发散、助拍板 | **本期已实证，长期持续观察**（`How` 阶段以隔离 `Ideate` 备选收敛 3 项微决策） |
| 凭公开文档可走通首冲刺 | **尚未观察**（`stranger_test` 自测通过、中英 `README` 升级迁移与 `docs/glossary.md` 已同步；全流程无头陌生人体验未点名加跑） |

### 5.3 台账三：`§1.2` 风险验证问题回答（4/4「是」）

| 风险 | 验证结论与证据（`bdbe7a2`） |
| --- | --- |
| 旧格式产品日志兼容与迁移断档 | **是** — 直切新格式不留静默回退；`board_check` 对旧 7 列、残留归档节、4 列 `How`、3+ 列 `Slice` 均报可操作迁移指引，对缺 `scrum/sprint/README.md` 空白新仓按 `closed = 0` 通过；`board-extraction.md` 要求无脚本下游仓的 AI 角色停手提示，中英 `README` 升级段已补迁移说明 |
| 非冲刺关闭项归档位与计数失真 | **是** — 本仓 41 行（35 冲刺 + 6 非冲刺关闭）逐字无损迁入 `scrum/sprint/README.md` 两节分表；`count_archive_rows` 与 `ProductBacklog.md` 同源读取且限定归档语义 `>= 3` 列表头，非空零归档表硬报错，文案改「`已归档 N 组` / `Archived · N groups`」；`product-log.md` 与导语锁定取新 PBI 号同核 `§3.1` 与 `README.md` 最大号 `+1` |
| 2 列 How 进度提取回引复杂表或误判 | **是** — `sprint-backlog-template.md` `0 B` 保持纯 2 列骨架；首列行首 `^✓[ \t]+` 零推理驱动 `③ How` 与 `② 路线`，单 PBI 混标切片全量归因、0 完成退化纯计划、`names()` 禁带前缀 ID 裸数字回退；5 道 Sprint Gate 与 IDEO 5 模式 Gate 末次生效并兼容角色主语驳回词与 `timed-waiting`，`Waiting for PO` 剥外层修饰过滤空/无 |
| 产品日志重排波及双端承诺注入 | **是** — `ProductBacklog.md` Ch 1–2 与 `commitments.sh`/`dsh/commitments.js` 全程 `0 B`；`check_dsh.mjs` **13/13** 含分块日志 + `README.md` 双端逐字节一致回归；`raws/10` 封板、`RAW-01..09` `0 B`，24 篇 Wiki 全员纯 LF `<= 6,144 B`，`SKILL.md` `3,667 cp < 7,200 cp` 单分片 |

### 5.4 多视角审查与缺陷处置汇总

- **干净独立 diff 审计（`ac69e6f`）**：`2 B / 5 M / 6 N` → `B1`（`count_archive_rows` 非空无表静默 0）、`B2`（`raws/10:28,48` 标题与 `<`）、`M1–M5`（`wiki_lint` 真实旧表头、加粗键值吞 `**`、H2 下 `####` 误拆、单 PBI 混标切片、纯数字 ID）、`N1–N5` 全部于 `ac18109` 闭环并独立复核；`N6`（`ProductBacklog.md:116,118` Ch 2 指向）因增量红线留 Sprint 40 Review 刷新。
- **新鲜只读 `veteran-user`（`ac69e6f`，「有条件满意」）**：`4 B / 6 N` → `B1`（下游 AI 角色停手提示 + README 迁移段）、`B2`（新号防撞）、`B3`（Gate 角色主语驳回词）、`B4`（`board-extraction.md` 精确 `gates`/`generated` 契约）及 `N1–N6`（`.br.here` 高亮、`ref` 当前 UTC+8 时间、可选 `Size`、全角冒号/近似勾号 warning、`supporter-relay`/`lightweight-how-and-build` 互链）全部于 `ac18109` + `bdbe7a2` 闭环。
- **单遍只读 Codex（`corvus/gpt-6.3-astra` / `max`，`ac69e6f`）**：`1 B / 1 M / 1 L` → `B`（无关表虚增 `closed`）与 `M`（无正文畸形表静默计 0）均于 `ac18109` 闭环；`L`（禁 `*` 列表符）SM 裁定**不采纳**，保留 `[-*]` 避免误伤合法 Markdown。

Gate (Test → Close): 2026-12-13T19:34:20+08:00 — PO 批准签发进入 Close，指定独立发版 v0.9.2，授权合入 main、收官归档、Retro 记忆、推送并升级本机双端插件
