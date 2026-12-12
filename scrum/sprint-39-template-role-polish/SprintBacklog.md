# Sprint Backlog — Sprint 39 (template-role-polish)

> Started: 2026-12-13 | Branch: claude/ecstatic-rhodes-2bebab | PO: SeaPawn | SM: Master (main) | Dev: Sprint 39 Developer
> Now: 5. Test 全绿闭环（SM 依 PO 全权委托代签 Gate (Test → Close)，进入 Review/Retro 收官归档）
> Waiting for PO: None

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 模板角色轻打磨与新规首跑闭环：让冲刺计划切片结构清晰却不回流重型任务表、角色薄核身份与授权边界直白无歧义，并在真实小冲刺里走通新版五道门禁、伴生 Wiki 检索与原料增量编译闭环——照着就能在日常小改中一眼看清切片与职责、顺畅检索规约并稳妥演进知识库。 |
| --- | --- |

> 背景（表外）：`v0.9.0` 升级后的首个实战 dogfooding 冲刺，落定 `## 3. How` 切片表、角色薄核精准措辞与 LLM-Wiki 原生双入口瘦身，同时以真实冲刺实测 `v0.9.0` 5-Gate 与 `RAW-09` 增量编译闭环。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| How 两列表滑回任务清单或与旧规冲突 | 模板与经 `RAW-09` 增量编译后的伴生 Wiki 是否明确 `## 3. How` 仅留两列无状态切片计划、进度归 `## 4. Increment`，且消除了「禁表」旧口径冲突与看板/校验脚本解析异常？ |
| 角色薄核补注伤及原典或模糊默认边界 | 改动后的角色薄核是否完整保留原 SGEP/SG2020 段落、保持主插件零反向引用伴生 Wiki，且未放宽 Supporter 零决策底线与 Master 未获授权时的默认边界？ |
| 入口精简未解截断反致丢失完整节点目录 | （*v0.9.0 首跑一手观察*）瘦身 `SKILL.md` 为原生入口指向 `_index.md` 后，实测加载 `ideo-scrum-wiki:wiki` 与读取 `_index.md` 是否均单次完整不截断（`<= 6,144 B` / DSH 单分片 `< 7,200 cp`），且通过双端预算与 `wiki_lint`？ |
| 小冲刺图省事跳过新 5-Gate 与增量编译 | 本期是否完整跑通 5 道 `Gate` 与「新增 `RAW-09` → 增量编译与 `_log.md` 记账 → `wiki_lint` 校验」闭环，并如实记录 `v0.9.0` 首跑摩擦点？ |

Gate (Why → What): 2026-12-13T01:12:27+08:00 — PO SeaPawn 签行放行，确认 Sprint Goal、4 条风险及纳入 PBI-128 全部四项（含 `master.md` 授权限定与 LLM-Wiki 原生双入口瘦身）。

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / AI 角色会话"]) --> S1["1. 召唤角色加载薄核与伴生 Wiki (PBI-128)"]
    S1 --> S2["2. 单次读全轻量 SKILL.md 并由 _index.md 直达 21 节点 (PBI-128)"]
    S2 --> S3["3. 开工前在 SprintBacklog ## 3. How 填入极简两列切片计划 (PBI-128)"]
    S3 --> S4["4. 按 5-Gate 推进施工并将进度留在 ## 4. Increment (PBI-128)"]
    S4 --> S5["5. 经 RAW-09 增量编译与双端门禁校验更新知识库 (PBI-128)"]
    S5 --> E(["模板角色无歧义、Wiki 入口零截断、新规增量闭环跑通"])
```

### 2.2 Refinement

- **选中条目**：`PBI-128`（Dev 独立复杂度评定：**`Size: M`**，较初估 `S` 上调——因并入项 ④ 跨 5 层约 16–20 文件，含紧绷字节余量压缩与两套强断言反转，但无运行时算法重构）。
- **验收标准（AC）**：
  1. **`## 3. How` 极简 2 列表**：`plugins/ideo-scrum/template/sprint-backlog-template.md` `## 3. How` 补纯骨架 2 行表头 `| Slice | Actionable Plan |` + `| --- | --- |`（零占位行、零编号、零复选框、零状态列、零 HTML 备注）；`scripts/board_check/check.py` 解析安全跳过并在 `selftest` 补 1 条 2 列 `Slice | Actionable Plan` 回归用例。
  2. **角色薄核与文档校准**：
     - `plugins/ideo-scrum/commands/supporter.md` `# Identity`（`:9`）补一句「作为 Product Owner 的秘书」定位小注，**`:11-13` 原 SGEP 段落逐字 `0 B` 改动**，零决策底线不变；同步对齐英文公开文档（`README.md`、`docs/quick-start.md`、`docs/glossary.md`）称呼（中文版已有「秘书」）。
     - `plugins/ideo-scrum/commands/master.md` **`:11-36` SG2020 原文保 `0 B` 改动**；`:54` 补「未经 PO 明确授权」限定，`:55` 按 SG2020 精准限定为「未经 PO 约定兼任 Developer，且不代其他 Developer 规定 How」，同步更新 `:2` frontmatter `description` 末尾对应短语；`plugins/ideo-scrum/**` 全量保持零 `\b(memory|wiki|rules-layer)\b` 反向引用。
  3. **LLM-Wiki 原生双入口瘦身**：`plugins/ideo-scrum-wiki/skills/wiki/SKILL.md` 瘦身为原生入口（保留核心使用规则、含 `Gate (Increment -> Test)` 的总览 Mermaid 图且去掉 `table-free` 字样、明确指向 `_index.md`，去除与 `_index.md` 重复的 21 节点列表），压至 **`<= 6,144 B`**（自动落入 DSH `7,200 cp` 单分片与 `~10 KB` 桥接免截断区间）；`_index.md`（`<= 6,144 B`）作为唯一完整的 21 节点目录。
  4. **`RAW-09` 封板、增量编译与跨宿主校验契约同步**：
     - 仓根封板不可变 `raws/09-*.md`（`RAW-01..08` 保持 `0 B` diff），`supersedes_or_tensions` 显式覆写旧 `How` 禁表与 `SKILL.md > 8,192 cp` 全目录口径并登记 `raws/README.md`；同步更新 `raws/_schema.md`、`raws/_log.md` 与中英 `docs/maintaining*.md`（`dsh/index.js:193` 保持泛化措辞不动）。
     - 同步更新 `scripts/wiki_lint.py`（`SKILL.md <= 6,144 B` 且指向 `_index.md`、`_index.md` 100% 分域覆盖 21 节点、新增 `has_raw09` 防旧口径回归红灯、同步 `selftest` 用例）与 `scripts/check_dsh.mjs`（`:215-238` 与 `:611` 将 `wiki` 拆出改为断言 1-chunk / `!skills.has('wiki-2')` / `simulatePruner === null`，3 核心内核继续保留 `>= 2` 分片与剪枝正例）。
     - 经真实增量编译更新受影响 Wiki 节点（如 `lightweight-how-and-build`、`stateless-board`、`five-roles`、`supporter-relay`、`terms-and-templates`、`_index.md`、`SKILL.md`；经核 `dual-host-architecture.md` 若无需改动保 `0 B` diff），全部节点严格 `<= 6,144 B` 纯 LF 且保持 frontmatter 与正文行级溯源 1:1 相等。
- **Outcome Criteria**：加载 `ideo-scrum-wiki:wiki` 单次看全入口并经 `_index.md` 无猜测直达 21 节点；`## 3. How` 一眼扫清切片且进度不回流第 3 章；本冲刺自身完整走通 5-Gate 与 `RAW-09` 增量闭环并记录 `v0.9.0` 首跑实测摩擦点。
- **范围之外（Out of Scope）**：不改版本号、不发版（内容与改号分开提交，收官后再由 PO 决定是否发 `v0.9.1`）；不动 `RAW-01..08`、3 核心内核原文与 38 篇 Bootleg/SGEP 摘录；不刷新 `scrum/ScrumBoard.html`（留至收官）；不动 `PBI-124`、`PBI-100`；工作树沿用当前受管分支 `claude/ecstatic-rhodes-2bebab`（收官打同名 tag `sprint-39-template-role-polish`，避免重命名导致宿主追踪脱节）。
- **重点关注 `§1.3` DoD 与冻结 `## 5. Test` 过线口径**：
  - 机械门禁全绿：`claude plugin validate --strict`（主插件、伴生插件、`.`）、`plugin-dev:plugin-validator`（`haiku`）、`node --test scripts/check_dsh.mjs`、`python scripts/wiki_lint.py check` & `--selftest`（含新 `SKILL.md` 单片/指向 `_index.md` 与 `has_raw09` 防回归变异）、`python scripts/check_docs.py` & `--selftest`、`python scripts/board_check/check.py selftest`、`npm pack --dry-run --json --ignore-scripts`（确认 `raws/` 0 入包）、L0 零 `\b(memory|wiki|rules-layer)\b` 复核、`RAW-01..08` 与 SG2020/SGEP 摘录 `0 B` diff 复核。
  - 独立审阅：SM 干净上下文 diff 复核 + 1 轮新鲜只读 `veteran-user` 审阅（重点验 `How` 2 列表与 LLM-Wiki 双入口顺手度；无头测试默认不跑，除非 PO 点名）。

Gate (What → How): 2026-12-13T01:40:31+08:00 — PO SeaPawn 签行放行进入 3. How（确认 Size: M、薄核措辞与分支口径）。

## 3. How

| Slice | Actionable Plan |
| --- | --- |
| L0 模板与看板回归 | 在 `plugins/ideo-scrum/template/sprint-backlog-template.md` `## 3. How` 补纯骨架 2 行表头 `\| Slice \| Actionable Plan \|` + `\| --- \| --- \|`（零占位行、零编号/状态/HTML 备注）；在 `scripts/board_check/check.py` `selftest` 补 1 条含 2 列 `Slice \| Actionable Plan` 表的回归用例验证安全返回 `blocks: []`。 |
| L0 角色薄核与英文称呼 | `plugins/ideo-scrum/commands/supporter.md:9` 补「Product Owner's secretary」定位小注（`:11-13` SGEP 原文保 `0 B`），同步对齐英文公开文档（`README.md:15,93,143`、`docs/quick-start.md:87`、`docs/glossary.md:31`）；`plugins/ideo-scrum/commands/master.md:54` 补「未经 PO 明确授权」限定、`:55` 按 SG2020 限定为「未经 PO 约定兼任 Developer 且不代其他 Developer 定 How」、`:2` `description` 同步收口（`:11-36` SG2020 原文保 `0 B`），全 `plugins/ideo-scrum/**` 保零 `\b(memory\|wiki\|rules-layer)\b`。 |
| L1 原料封板与 Schema 同步 | 先更新 `raws/_schema.md`（`:32,40` 将 `SKILL.md` 改为 `<= 6,144 B` / 单分片指向 `_index.md`），再封板不可变 `raws/09-template-role-wiki-entry-polish.md`（`RAW-01..08` 保 `0 B`，`supersedes_or_tensions` 覆写 `RAW-01 §1.1/§1.2`、`RAW-02 §1.2/§1.4`、`RAW-04 §1.3/§2`、`RAW-07 §1.1/§1.2/§1.3`、`RAW-08 §1.1/§2`），登记 `raws/README.md` 并追加 `raws/_log.md` `ingest` 记录。 |
| 校验脚本与双端契约反转 | 更新 `scripts/wiki_lint.py`（强制 `SKILL.md <= 6,144 B` 且 `< 8,192 cp` 并路由 `_index.md`、保留 `_index.md` 21 节点分域覆盖、增 `has_raw09` 防回归红灯、同步合成夹具/`selftest`/`EXPECTED_SELFTEST_CASES` 及 `:1385` `RAW` 范围）并在编译前验证先红；同步更新 `scripts/check_dsh.mjs`（`:215-238` 与 `:611` 拆出 `wiki` 断言 1-chunk / `!skills.has('wiki-2')` / `simulatePruner === null`，3 核心内核保 `>= 2` 分片与剪枝正例）与中英 `docs/maintaining*.md:16`（`dsh/index.js:193` 保持泛化措辞不动）。 |
| `RAW-09` 增量编译与自检停手 | 经轻量增量编译（并行域更新 + 单实例整理 + 只读核查）将 `plugins/ideo-scrum-wiki/skills/wiki/SKILL.md` 瘦身至 `<= 6,144 B`（保留核心规则、含 `Gate (Increment -> Test)` 且去 `table-free` 的总览 Mermaid 与 `_index.md` 入口），等量紧缩并更新受影响节点（`lightweight-how-and-build`、`stateless-board`、`five-roles`、`supporter-relay`、`terms-and-templates`、`_index.md`；核实 `dual-host-architecture.md` 保 `0 B`）确保全部 `<= 6,144 B` 纯 LF 且 frontmatter/正文溯源 1:1 相等，追加 `raws/_log.md` `compile`/`lint` 记录；跑齐 `§2.2` 离线机械自检记入 `## 4. Increment`，严守留空 `## 5. Test` 并停在 `Gate (Increment → Test): Pending`。 |

- **需确认的微决策默认值（待 `Gate (How → Increment)` 一并确认）**：
  1. **`supporter.md:2` frontmatter `description`**：默认保持 `0 B` 不动（仅改 `:9` `# Identity` 与英文公开文档）；若希望自然语言触发同步包含 `Product Owner's secretary` 可一并补入。
  2. **L0 角色薄核拟稿措辞**（零 `\b(memory|wiki|rules-layer)\b`，`supporter.md:11-13` 与 `master.md:11-36` 保 `0 B`）：
     - `supporter.md:9`：`You are a Supporter of the current project — acting as the Product Owner's secretary for operational chores and faithful relay.`
     - `master.md:2` 末尾：`...without ranking the backlog unless explicitly delegated by the Product Owner, or implementing for Developers unless acting as a Developer by Product Owner agreement.`
     - `master.md:54`：`**Never rank the backlog unilaterally**: backlog priority and value decisions belong to the Product Owner. Without explicit Product Owner delegation, you can advise and ask clarifying questions — never decide for them; when explicitly delegated, follow their stated scope while final accountability stays with the Product Owner.`
     - `master.md:55`：`**Never implement for the Developers**: how to build belongs to the Developers — you may ask "is the Sprint Goal still clear with this approach?", not "you should write it this way", unless you are actively working on Sprint Backlog items as a Developer by explicit Product Owner agreement.`
  3. **英文公开文档 `supporter` 称呼同步点**：默认对齐全部 5 处对应中文已有「秘书」的位置（`README.md:15,93,143`、`docs/quick-start.md:87`、`docs/glossary.md:31` Meaning 列），不碰 `check_docs.py` `selftest` 变异锚点且保中英结构完全同构。
  4. **增量原料命名与提交切分**：原料文件定名 `raws/09-template-role-wiki-entry-polish.md`；施工阶段按「先红（封板 `RAW-09` + 改 `wiki_lint.py` 验红）→ 后绿（增量编译 + `check_dsh`/`board_check`/文档全绿）」分离源码提交与 `SprintBacklog.md` 日志提交；因 `master.md:2` 动到 frontmatter，自检同步校验 `--strict` ×3，留待 `## 5. Test` 派 `plugin-dev:plugin-validator`。
- **施工期本地 Git 授权边界（供 `Gate (How → Increment)` 签注）**：授权仅在工作树分支 `claude/ecstatic-rhodes-2bebab` 逐文件暂存并本地提交本 `How` 范围内改动及 `SprintBacklog.md`；严禁改动 `scrum/ProductBacklog.md`、`raws/01..08-*.md`、SG2020/SGEP/Bootleg 原文摘录、版本号与 `scrum/ScrumBoard.html`，严禁 `merge`、`tag`、`push`。

Gate (How → Increment): 2026-12-13T01:46:45+08:00 — SM 依 PO 同刻书面全权委托代理签行放行，批准 `## 3. How` 5 切片与 4 项默认值；锁定 Developer 施工期 Git 边界为仅限本工作树分支 `claude/ecstatic-rhodes-2bebab` 逐文件本地提交（分离源码与日志提交，先红后绿），`scrum/ProductBacklog.md`、`raws/01..08-*.md`、`supporter.md:11-13`、`master.md:11-36`、原典摘录、版本号与 `scrum/ScrumBoard.html` 全程保 `0 B` diff，严禁 `merge`/`tag`/`push` 与越章写入 `## 5. Test`，完成后硬停在 `Gate (Increment → Test): Pending`。

## 4. Increment

### PO 书面全权授权留痕

- **时间**：`2026-12-13T01:46:45+08:00`（`Asia/Shanghai`）
- **PO 原话**：「现在我开始授权。我现在授权给你，最后带领团队完成整个插件的。推送。版本可以设成0.9.1。推送完之后，更新本机的插件。全部授权给你。」
- **授权范围与底线**：SM 在全权模式下享有 100% 代理决策权直至完成 Sprint 39 施工、独立 `## 5. Test`、Review/Retro 收官归档合入 `main`、独立提交 `v0.9.1` 发版推送（`origin/main` 撞号与脱敏前置核查不省）及升级本机双端插件并读回版本核验；全程保留全部机械门禁与独立/只读审阅，不因全权省掉任何核对点。

### 施工变更与提交链（先红后绿，源码与日志分提交）

- **Commit 1（先红基线）`2c8ac86`** — `feat(l0,raws,lint): 落地 How 两列表与角色薄核、封板 RAW-09 并启用 wiki_lint 先红门禁 (PBI-128)`（12 文件 `+203/-36`）：
  - `plugins/ideo-scrum/template/sprint-backlog-template.md`：`## 3. How` 补纯骨架 2 行表头 `| Slice | Actionable Plan |` + `| --- | --- |`（零占位行、零编号/复选框/状态列/HTML 备注）；
  - `scripts/board_check/check.py`：`selftest` 新增 PBI-128 2 列 `Slice | Actionable Plan` 回归用例（含 `PBI-1` 与 `✓` 单元格，断言安全返回 `blocks: []`）；
  - `plugins/ideo-scrum/commands/supporter.md:9` 补「Product Owner's secretary」定位小注（`:2` 与 `:11-13` SGEP 原文 `0 B`），同步对齐英文公开文档 5 处（`README.md:15,93,143`、`docs/quick-start.md:87`、`docs/glossary.md:31`）；
  - `plugins/ideo-scrum/commands/master.md:2,54-55` 按 SG2020 精准区分 PO 明确委托排序（问责归 PO）与经 PO 约定以 Developer 身份施工（不代其他 Developer 定 `How`），`:11-36` SG2020 原文 `0 B`；
  - 更新 `raws/_schema.md`（`:31-32,40`），封板不可变 `raws/09-template-role-wiki-entry-polish.md`（`status: immutable-raw`，`RAW-01..08` `0 B`），登记 `raws/README.md` 并追加 `raws/_log.md` `ingest` 记录；
  - 更新 `scripts/wiki_lint.py`（强制 `SKILL.md <= 6,144 B` 且 `< 7,200 cp` 并路由 `_index.md`、保留 `_index.md` 21 节点分域覆盖、增 `has_raw09` 防回归门禁、动态 `:1385` RAW 范围、更新合成夹具与 53 项变异自测）。
- **Commit 2（增量编译转绿）`a962bca`** — `feat(wiki,dsh,docs): 完成 RAW-09 增量编译与单分片 SKILL.md 瘦身并全量转绿 (PBI-128)`（12 文件 `+85/-85`）：
  - 瘦身 `plugins/ideo-scrum-wiki/skills/wiki/SKILL.md`（`14,206 B / 13,670 body cp` → `4,023 B / 3,600 body cp`，保留核心规则、含 `Gate (Increment -> Test)` 且去 `table-free` 的总览 Mermaid 与 `_index.md` 入口），更新 `_index.md`（`5,972 B`，唯一 21 节点目录）及 6 篇受影响节点（`workflows/lightweight-how-and-build.md`、`artifacts/stateless-board.md`、`artifacts/terms-and-templates.md`、`roles/five-roles.md`、`roles/delegation-and-authority.md`、`roles/supporter-relay.md`），等量紧缩保全部 `<= 6,144 B` 纯 LF 且双向溯源 1:1 相等；`architecture/dual-host-architecture.md`（`6,142 B`）经核无矛盾保 `0 B`；
  - 同步 `scripts/check_dsh.mjs`（`:215-238` 与 `:611` 拆出 `wiki` 断言 1-chunk / `!skills.has('wiki-2')` / `simulatePruner === null`，3 核心内核保 `>= 2` 分片与剪枝正例）与中英 `docs/maintaining*.md:16`（`dsh/index.js:193` 保持泛化措辞 `0 B`）；追加 `raws/_log.md` `compile`/`lint` 记录。
- **`v0.9.0` 首跑实测摩擦记录（供 Review / Retro 参考）**：
  1. 原 `14,206 B` `SKILL.md` 在加载时即被 `~10 KB` 桥接截断，瘦身至 `4,023 B` + `_index.md` `5,972 B` 后双入口均可单次完整读取；
  2. 多篇近天花板节点（`lightweight-how-and-build` 仅剩 `16 B`、`terms-and-templates` 仅剩 `19 B`、`five-roles` 仅剩 `21 B`）在增量加注 `RAW-09` 溯源与 `(was ... until ...)` 时极易触顶 `6,144 B`，须先精炼再补注；
  3. Windows 宿主 `Edit` 可能给未列入 `.gitattributes` 强制 LF 的 Markdown 文件带入 CRLF，修改 `raws/` 与 `skills/wiki/` 后须归一化纯 LF。

### 开发者离线自检汇总（基于 `a962bca`；非正式 `## 5. Test`）

- **先红后绿实证**：
  - 编译前（`2c8ac86`）：`python -X utf8 -I scripts/wiki_lint.py check` 返回 `EXIT_CODE=1`（`ok: false`, `has_raw09: true`），精准报 **8 错**（`SKILL.md` `13,670 cp >= 7,200 cp`、`14,206 B` oversized、Mermaid 及正文 `table-free`、`skip reading _index.md`，以及 `_index.md` / `stateless-board.md` / `lightweight-how-and-build.md` 的 `table-free`）；同期 `--selftest` **53/53 PASSED**。
  - 编译后（`a962bca`）：`python -X utf8 -I scripts/wiki_lint.py check` 转绿（`ok: true`, `has_raw08: true`, `has_raw09: true`, `topic_nodes: 21`, 10 项图指标全 `0`, `errors: []`），`--selftest` **53/53 PASSED**。
- **跨宿主、文档、看板与打包自检**：
  - `node --test scripts/check_dsh.mjs`：**13/13 pass**（`wiki` 单分片无 `wiki-2`、`simulatePruner === null`，3 核心内核 `>= 2` 分片与剪枝正例保持）；
  - `python -X utf8 -I scripts/check_docs.py`：**222 链 0 错**，`--selftest` **19/19 ok**；
  - `python -X utf8 -I scripts/board_check/check.py selftest`：**119/119 ok**（含新增 PBI-128 2 列 `Slice | Actionable Plan` 回归）；
  - `claude plugin validate --strict`：`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.` **3/3 Validation passed**；
  - `npm pack --dry-run --json --ignore-scripts`：**107 文件**，`raws_in_pack: []`；
  - `sh -n`（`commitments.sh` & `wiki-trigger.sh`）通过；`scripts/stranger_test/driver.py selftest` **ok**；`66375bb..a962bca` 密钥与本机路径扫查 **0 命中**。
- **`0 B` 红线与 L0 零回引复核**：
  - `check_dsh.mjs` 13 份 L0 解耦文件整词 `\b(memory|wiki|rules-layer)\b` **0 命中**，`plugins/ideo-scrum/**` 全量逆向引用正则 **0 命中**；
  - 对照 `60657e2` 核实：`scrum/ProductBacklog.md`、`raws/01..08-*.md`、`plugins/ideo-scrum/skills/`、各版本清单、`dsh/{index,chunks}.js`、`dual-host-architecture.md`、`supporter.md:11-13`、`master.md:11-36` 全部 **`0 B` diff**。
- **Wiki 23 文件字节数与余量（纯 LF，全员 `<= 6,144 B`）**：
  - 修改文件：`SKILL.md` **`4,023 B`**（`3,600 body cp`，`+2,121 B`）、`_index.md` **`5,972 B`**（`+172 B`）、`roles/supporter-relay.md` **`5,011 B`**（`+1,133 B`）、`workflows/lightweight-how-and-build.md` **`6,094 B`**（`+50 B`）、`roles/five-roles.md` **`6,097 B`**（`+47 B`）、`roles/delegation-and-authority.md` **`6,099 B`**（`+45 B`）、`artifacts/terms-and-templates.md` **`6,129 B`**（`+15 B`）、`artifacts/stateless-board.md` **`6,135 B`**（`+9 B`）。
  - 未改 15 篇均保持 `4,371–6,142 B`（最小余量 `architecture/dual-host-architecture.md` `6,142 B` / `+2 B`），全量无超限。

### 独立 Test 审阅白名单返工记录（`7f2124f`）

- **源码单提交 `7f2124f`** — `fix(master,wiki,lint,docs): 闭环独立 Test 审阅白名单 7 项问题 (B1/M1/M3/N1-N3/veteran-user #1)`（严格限定白名单 8 文件 `+99/-26`，`SKILL.md:43`、`supporter.md:2`、`raws/01..09` 与 `master.md:11-36` 保 `0 B`）：
  1. `plugins/ideo-scrum/commands/master.md:55`（B1）：按审阅定稿改写 `Never implement for other Developers`，修正 `unless` 挂接位置；
  2. `scripts/wiki_lint.py`（M1 + N1）：锚定 `| Slice | Actionable Plan |` 第 2 行 `[ \t]*$` 并禁止其下直跟数据/占位行；Mermaid `table-free` 扫描扩展至全部 Wiki 文件；`SKILL.md` `_index.md` 路由改在 `strip_temporal_was(strip_fences(sk_body))` 上校验；清理不可达 `DSH_PRUNER_CP` 分支、放宽 `skip (?:reading )?_index.md`、将 `raws` glob 提到循环外，并新增 5 项变异用例（case 33–37，`EXPECTED_SELFTEST_CASES = 58`）；
  3. `plugins/ideo-scrum-wiki/skills/wiki/roles/five-roles.md:29`（M3）：补回 `minus human-only clauses`（**`6,122 B`** / `+22 B`）；
  4. `plugins/ideo-scrum-wiki/skills/wiki/artifacts/terms-and-templates.md:33`（M3）：补回 `step names`（**`6,121 B`** / `+23 B`）；
  5. `plugins/ideo-scrum-wiki/skills/wiki/workflows/lightweight-how-and-build.md:15`（`veteran-user` #1）：明确严格 2 列与 `1–2 concise sentences/cell`（**`6,121 B`** / `+23 B`）；
  6. `docs/maintaining.md:16` 与 `docs/maintaining.zh-CN.md:16`（N2）：对齐 `7,200` 码点分片预算使渲染正文 `< 8,192` 码点；
  7. `raws/_log.md`（N3）：修正 `:45` `check_dsh.mjs` 过时行号为测试项描述，并追加本次返工 `lint` 记录。
- **返工后串行离线自检（基于 `7f2124f`）**：`wiki_lint.py check` `ok: true`（21 节点全 `<= 6,144 B` 纯 LF，10 项图指标全 0）、`wiki_lint.py --selftest` **58/58 PASSED**、`check_dsh.mjs` **13/13 pass**、`check_docs.py` **222 链 0 错** / `--selftest` **19/19 ok**、`board_check/check.py selftest` **119/119 ok**、`claude plugin validate --strict` **3/3 passed**、`npm pack --dry-run` **107 文件（0 `raws/`）**；`## 5. Test` 保持原样空白。

Gate (Increment → Test): 2026-12-13T02:01:00+08:00 — SM 核验 Developer 第 4 章交接（`2c8ac86 → a962bca → 323563a`）工作树干净、`## 5. Test` 完全留空、未越章派审查，重读 `§1.1 Sprint Goal` 后依 PO `2026-12-13T01:46:45+08:00` 书面全权授权代理签行放行，冻结分支进入独立 `## 5. Test`。

## 5. Test

> 由非施工方 Scrum Master 于冻结基线 `a962bca` 与返工终版 `7f2124f` 独立编排 4 层核验，全部取证绑定具体 SHA。

### 5.1 Output Done 与 AC 独立核验（初审 `a962bca` → 返工重验 `7f2124f`）

| 核验层 / 门禁 | 冻结 SHA | 结果 | 关键证据与覆盖说明 |
| --- | --- | --- | --- |
| `claude plugin validate --strict`（主插件 / 伴生插件 / `.`） | `7f2124f` | **PASS（3/3）** | `plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.` 全过，0 错 0 警 |
| `plugin-dev:plugin-validator`（`haiku`） | `a962bca`（沿用至 `7f2124f`） | **PASS（0 严重 / 0 警）** | 核验清单、frontmatter（`master.md:2` 490 字 `<= 500`）、hooks、3 模板与 Wiki 入口；`7f2124f` 未动任何清单/frontmatter/hook，并已复跑 `--strict` 3/3 |
| `node --test scripts/check_dsh.mjs` | `7f2124f` | **PASS（13/13）** | 实证 `wiki` 单分片 / `!skills.has('wiki-2')` / `simulatePruner === null`；3 核心内核维持 `>= 2` 分片与剪枝正例 |
| `scripts/wiki_lint.py check` & `--selftest` | `2c8ac86`（红）→ `7f2124f`（绿） | **PASS（0 错 / 58/58）** | `git archive 2c8ac86` 实证编译前精准报 8 错（`EXIT=1`）；终版 `7f2124f` `ok: true`、`topic_nodes: 21`、`has_raw08/09: true`、10 项图指标全 0、23 文件全 `<= 6,144 B` 纯 LF（`SKILL.md` `4,023 B` / `_index.md` `5,972 B`）；`selftest` 由 49 → 53 → **58/58 PASSED**（零误删旧测） |
| `scripts/check_docs.py` & `--selftest` | `7f2124f` | **PASS（222 链 0 错 / 19/19）** | 7 份中英公开/维护文档链接与双语同构全过 |
| `scripts/board_check/check.py selftest` | `7f2124f` | **PASS（119/119）** | 含新增 PBI-128 2 列 `Slice \| Actionable Plan` 回归用例（`blocks: []`） |
| `scripts/stranger_test/driver.py` & `sh -n` 双 hook | `a962bca`（沿用至 `7f2124f`） | **PASS** | `stranger_test` `ok`，双 hook `sh -n` 零语法错（`7f2124f` `0 B` diff） |
| `npm pack --dry-run`、红线 `0 B` 与脱敏扫描 | `7f2124f` | **PASS** | 打包 **107 文件**、`raws` **0 入包**；L0 `commands/template/agents` 零 `\b(memory\|wiki\|rules-layer)\b`；`supporter.md:11-13`、`master.md:11-36`、`raws/01..08`、`ProductBacklog.md`、`plugins/ideo-scrum/skills/`、`dsh/{index,chunks}.js`、`dual-host-architecture.md` 均 **`0 B` diff**；密钥/私路径 **0 命中** |
| 干净上下文对抗 diff 审计（`sonnet`）+ SM 逐行复核 | `a962bca` → `7f2124f` | **PASS（0 阻塞）** | 初审 0 阻塞 / 3 中（`M1` lint 边界、`M2` `master.md:55`、`M3` 压缩丢失 `minus human-only clauses` / `step names`）/ 4 轻；除 N4（贴顶节点拆页留待 Retro）外全部在 `7f2124f` 闭环并经 SM 逐行 diff 复核确认 |
| 新鲜只读 `veteran-user` 审阅（`sonnet`） | `a962bca` → `7f2124f` | **PASS（阻塞与 #1 已闭环）** | 初评「有条件满意」：唯一阻塞 `master.md:55` `unless` 挂接歧义与建议 #1（`lightweight-how-and-build.md:15` 禁加列/防长单元格）均已在 `7f2124f` 闭环；非阻塞项 #2（`_index.md` `Where to start` 精简与贴顶节点后续拆页）、#3（`supporter.md:2` 暂保 `0 B`）、#4（`SKILL.md:43` 受 `path_links` 规则保留反引号）已透明分流 |

- **Output Done 4/4**：源文忠实与授权合规（满足）；自足、无死链与旧值（满足）；双端共正文且校验通过（满足）；日志看板同步、零泄密（满足，看板将于收官合入 `main` 后刷新）。
- **机械门禁盲区说明**：离线脚本不测真实多会话 LLM 对 `master.md:55` 与 `## 3. How` 2 列表的长期遵从度，已由 `veteran-user` 审阅与 `Outcome Done` 持续观察补位。

### 5.2 Outcome Done 观察（独立于 Output Done）

| 护栏 | 本期观察状态 | 说明 |
| --- | --- | --- |
| 角色守规约、少靠口述 | 尚未观察（本冲刺内狗粮正向） | 本冲刺内 Dev 严格守住 5-Gate 与 `0 B` 红线；`master.md:55` 与 `supporter.md:9` 的跨项目长期效果留待 `v0.9.1` 实战观察 |
| 压缩重开与换端可续接 | 部分验证（单分片入口已证实） | 本冲刺实测瘦身后的 `SKILL.md`（`4,023 B`）与 `_index.md`（`5,972 B`）均单次无截断读取；跨端长期续接留待日常观察 |
| IDEO 先发散、助拍板 | 尚未观察 | 本期为纯确定性打磨冲刺，未触发 IDEO 发散 |
| 凭公开文档可走通首冲刺 | 尚未观察 | 未点名跑陌生人无头体验测试；英文文档称呼与 `check_docs` 已同步 |

### 5.3 `§1.2` Risk & Fear Questions 回标

| 风险 | 回标 | 证据摘要（`7f2124f`） |
| --- | --- | --- |
| How 两列表滑回任务清单或与旧规冲突 | **是** | `sprint-backlog-template.md` 仅设 2 行纯骨架表头，`lightweight-how-and-build.md:15` 明确无编号/打勾/状态且严格 2 列、每格 1–2 简句、进度归第 4 章；`wiki_lint` 全文件 Mermaid 禁回流 `table-free` 且 `board_check` 119/119 跳过无异常 |
| 角色薄核补注伤及原典或模糊默认边界 | **是** | `supporter.md:11-13` 与 `master.md:11-36` 逐字 `0 B` diff，`master.md:55` 已修正 `unless` 挂接为无条件禁止代其他 Developer 定 `How`，L0 零 `\b(memory\|wiki\|rules-layer)\b` 命中 |
| 入口精简未解截断反致丢失完整节点目录 | **是** | `SKILL.md` 压至 `4,023 B`（`3,600 body cp < 7,200 cp`）、`_index.md` `5,972 B`（唯一 21 节点目录），双入口均 `< 6,144 B` 避开 `~10 KB` 桥接截断与 DSH 双分片，`check_dsh` 13/13 与 `wiki_lint` 58/58 全过 |
| 小冲刺图省事跳过新 5-Gate 与增量编译 | **是** | 完整跑通全部 5 道 `Gate` 与 `RAW-09` 封板 → `wiki_lint` 先红（8 错）→ 增量编译转绿 → 4 层独立核验与 1 轮返工闭环，并在 `## 4. Increment` 记录 3 条 `v0.9.0` 首跑实测摩擦 |

Gate (Test → Close): 2026-12-13T02:21:00+08:00 — SM 核验终版代码 `7f2124f` 4 层独立核验 0 阻塞 / 0 警告、Output Done 4/4 与 `§1.2` 四风险 4/4「是」，重读 `§1.1 Sprint Goal` 后依 PO `2026-12-13T01:46:45+08:00` 书面全权授权代理签行放行，进入 Review/Retro 收官归档与 `v0.9.1` 独立发版流程。
