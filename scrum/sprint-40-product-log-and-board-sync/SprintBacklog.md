# Sprint Backlog — Sprint 40 (product-log-and-board-sync)

> Started: 2026-12-13 | Branch: claude/sprint-40-product-log-and-board-sync-05d97b | PO: SeaPawn | SM: Master | Dev: sprint-40-developer
> Now: Increment：Gate (How → Increment) 已签发，Developer 正在工作树分支施工 ## 4. Increment
> Waiting for PO: None（Developer 施工中，待完成第 4 章自检停在 Gate (Increment → Test)）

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
| L0 分块产品日志模板与归档总索引契约 (PBI-129) | 改造 `plugins/ideo-scrum/template/product-backlog-template.md` 为零注释纯骨架分块 `§3.1` 并删除 `### 3.2`，定义 `scrum/sprint/README.md` 归档总索引与未迁移旧日志硬报错契约。 |
| 看板现态渲染与 2 列 How / 5-Gate / IDEO 对齐 (PBI-131) | 更新 `plugins/ideo-scrum/board/scrum-board-template.html`（离线纯 `textContent`），支持 2 列切片完成态与条目归因、5 道 Sprint Gate、`Waiting for PO` 直显、IDEO 5 模式 Gate（撤 `ideoNoGate`）及「已归档 N 组」文案。 |
| 校验器、夹具与双端 Hook 回归升级 (PBI-129, PBI-131) | 升级 `scripts/board_check/check.py`、迁移 `acme`/`blank` 夹具及 `scripts/stranger_test/{driver,verify}.py`，并在 `scripts/check_dsh.mjs` 增补分块产品日志与 `scrum/sprint/README.md` 的双端承诺逐字节一致回归。 |
| RAW-10 封板、伴生 Wiki 22 节点编译与公开文档同步 (PBI-129, PBI-131) | 封板 `raws/10-product-log-chunking-and-board-sync.md`（`RAW-01..09` 保持 `0 B`），拆分 `artifacts/board-extraction.md` 增量编译伴生 Wiki（全员 `<= 6,144 B`、`SKILL.md` 单分片），先红后绿升级 `wiki_lint.py` 并成对同步中英公开文档、`docs/glossary.md` 与 `AGENTS.md`。 |
| 本仓产品日志迁移、看板刷新与第 4 章自检收口 (PBI-129, PBI-131) | 迁移 `scrum/ProductBacklog.md`（Ch 1–2 `0 B`）并新建 41 行 `scrum/sprint/README.md`，刷新未入库 `scrum/ScrumBoard.html` 完成离线 `--render` 实测，全量自检记入 `## 4. Increment` 后于 `Gate (Increment → Test)` 前硬停手。 |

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

Gate (Increment → Test): Pending

## 5. Test

Gate (Test → Close): Pending
