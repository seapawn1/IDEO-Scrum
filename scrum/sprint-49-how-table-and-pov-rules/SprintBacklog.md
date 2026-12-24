# Sprint Backlog — Sprint 49 (三列 How 状态独立契约、解析加固与 IDEO POV 详略规约)

> Started: 2026-12-24 | Branch: sprint-49-how-table-and-pov-rules | PO: SeaPawn | SM: Master (full delegation, 2026-12-24T16:13:03+08:00) | Dev: sprint-49-dev
> Now: 独立 ## 5. Test 三份证据台账已在终态产品提交 39ff3ab 上全部核验通过，签发 Gate (Test → Close) 合入 main 收官并接续开启 Sprint 50
> Waiting for PO: None（PO 已全权书面授权串联完成 Sprint 49、Sprint 50、发布 v0.10.1、清理分支推送远端并更新本机插件）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 状态独立归槽与 POV 详略分明：冲刺日志 `## 3. How` 升级为首列独立标完成、表内精炼写计划、细则下沉表外的正式三列表，并把静态提取与 PBI 归属校验一次加固到位；IDEO 日志 `§2.1` 明确三列表极简提炼与下方四段式展开分工，照着就能写出渲染端庄且零 AI 可确定性提取的日志。 |
| --- | --- |

> 背景（表外，不进承诺）：落地 `ideo-how-table` 五模式探索收口的加固版方案 A+（`PBI-148` / `fb-047`）与审阅期顺带发现的 IDEO `§2.1 Point of View` 详略分工规约（`PBI-147` / `fb-050`），彻底根治旧 2 列表首格硬塞 `✓ ` 与切片名黏连错位的失序感，同时为紧随其后的 `Sprint 50` 本地常驻看板自动监测服务（`PBI-149`）封死确定性静态解析底座。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 纯骨架空表头在关闭伴生 Wiki 时引发首填误写 `[x]`/`Yes` 而静默吞状态 | 当用户在 `## 3. How` 首列误填 `[x]`、`[ ]`、`Yes`、`Done`、`✔`、`✅` 或在第 2 列残留行首/标签后 `✓` 时，`board_check` 是否逐行报出精确行号与“首列填 `✓` 或留空”的可自愈指引且零静默降级？ |
| 切片标题含连字符技术词或反斜杠竖线导致归属误杀与列切分错位 | 面对含 `UTF-8`、`Tier-2`、`fb-048`、`RAW-02`、`test_PBI-1_lock`、`(PBI-10..11)` 简写、合法双反斜杠 `C:\foo\\|`、尾反斜杠吞竖线、表内断行及前文行内三反引号的样本时，`board_check` 是否按已知 PBI ID 与奇偶反斜杠规则零误报通过正例并精准拦截负例？ |
| 三列表与 POV 规约同步撑爆伴生 Wiki `6,144 B` 上限或造成 `raws/` 时间倒挂 | 同批更新 `raws/` 与伴生 Wiki 节点后，是否全部 Wiki 文件均 `<= 6,144 B`（纯 LF）、`wiki_lint` 活跃正文退休日表头校验（含旧 2 列表头负例红灯自测）与 `check_docs` 双语对等检查均零报错且零时间倒挂？ |
| 模板切换期本冲刺日志自身与夹具旧表引发门禁自锁 | 按契约切换规约在 `## 4. Increment` 原子迁移本冲刺日志 `## 3. How` 与 `board_check/fixtures/acme` 夹具后，`commitments.sh`、`check_dsh.mjs`、`board_check selftest` 与双插件 `claude plugin validate --strict` 是否全绿通过？ |

Gate (Why → What): 2026-12-24T16:22:00+08:00 — Master 依 PO 全权书面授权（2026-12-24T16:13:03+08:00）重读 `§1.1 Sprint Goal` 后签发进入 What，召唤 Developer 完成规模评估与边界盘点

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    ACT(["PO / 下游开发者与 AI 角色"]) --> S1["1. 开启 IDEO 探索进入 Define：§2.1 三列表极简短语提炼，下方四段式展开叙事细节 (PBI-147)"]
    S1 --> S2["2. 进入 Sprint ## 3. How：从纯骨架三列表起草计划，表内 1–2 句精炼行动、细则沉入表外圆点列表 (PBI-148)"]
    S2 --> S3["3. 签过 Gate (How → Increment) 推进施工：已完成切片在首列 Done 独立填 ✓，未完留空，标题保持左对齐干净秩序 (PBI-148)"]
    S3 --> S4["4. 看板与校验器提取：奇偶反斜杠切分、严格 3 列与首列词表校验、按已知 PBI ID 与 _ 边界精准归属切片进度 (PBI-148)"]
    S4 --> E(["5. 渲染版面端庄清爽，误填可凭一行报错一次自愈，零 AI 确定性喂给静态看板与常驻监测服务"])
```

### 2.2 Refinement

- **选中条目与 Developer 复杂度规模评估（Selected PBIs: PBI-147, PBI-148）**：

| PBI | 复杂度规模（`Size`，由 Developer 评估） | 评估依据 |
| --- | :---: | --- |
| `PBI-147` | `S` | 纯伴生规约与术语层澄清（`raws/05-*`、`ideo-discovery-and-prototypes.md`、`docs/glossary.md`），主插件 `ideo-backlog-template.md` 保 `0 B` 纯骨架；唯一硬约束为贴顶节点 `6,140 / 6,144 B` 无损去冗控容。 |
| `PBI-148` | `L` | 跨层契约直切升级：覆盖主插件 `sprint-backlog-template.md`、`raws/{09,10}`（严守零时间倒挂）、7 份伴生 Wiki 文档、中英 `README`/`quick-start`/`glossary`/`pr-ci-dod-agents-guide`、`board_check/check.py`（全套加固解析与已知 ID 归属 + 内联/目录夹具同步迁移）、`wiki_lint.py` 活跃退休日表头防回归及 `check_dsh.mjs` 骨架断言。 |

- **验收与结果判据（Acceptance & Outcome Criteria，仅写 `ProductBacklog.md` 增量约束与可核边界）**：
  1. **`PBI-147`（IDEO `§2.1 Point of View` 详略分工，`fb-050`）**：
     - **AC-147-1**：`plugins/ideo-scrum/template/ideo-backlog-template.md` 保持 `0 B` 改动（零 HTML 注释、零内联说明）；`raws/05-ideo-toolbox-and-disposable-prototypes.md`（保持 `updated_at: "2026-12-24"`）、`plugins/ideo-scrum-wiki/skills/wiki/workflows/ideo-discovery-and-prototypes.md`（修后 `<= 6,144 B` 纯 LF，不丢既有规则与 `[RAW-*]` 溯源尾标）及 `docs/glossary.md`（保持 5 列填满与 `GLOSSARY_TERMS` 不变）明确写入 `§2.1` 上方 `| User | Need | Insight |` 三列表用极简短语提炼骨架、下方 `**We met** ...` 四段式承载背景与洞察细节展开。
     - **Outcome Criteria**：后续开 `IdeoBacklog.md` 时 AI 角色不再把长难句重复塞满 `§2.1` 三窄列与四段式两处，PO 一眼扫清 `User / Need / Insight` 锚点。
  2. **`PBI-148`（冲刺日志 `## 3. How` 正式 3 列表契约与提取校验加固，`fb-047`）**：
     - **AC-148-1（L0 纯骨架与 L1/L2/公开文档对齐）**：`plugins/ideo-scrum/template/sprint-backlog-template.md` `## 3. How` 升级为 `| Done | Slice | Actionable Plan |` + `| :---: | --- | --- |`（2 行空表头、零占位行、零 HTML 注释）；同步更新 `raws/{09,10}-*.md`（均设 `updated_at: "2026-12-24"`，`raws/04-*` 不设 `updated_at` 确保 `prepare-corpus` 零时间倒挂）与 `raws/{README,_log}.md`；同步更新伴生 Wiki `SKILL.md`、`_index.md`、`lightweight-how-and-build.md`（含 `(was 2-column | Slice | Actionable Plan | with column-1 ✓ prefix until 2026-12-24)` 退休日标记，写明表内 1–2 句精炼行动计划、微决策/路径/含 `||` 命令下沉表外圆点列表）、`board-extraction.md`、`stateless-board.md`、`terms-and-templates.md`、`increment-and-handback.md`（全部 `<= 6,144 B` 纯 LF 且 `SKILL.md < 7,200 cp` 单分片）；同步更新中英 `README*.md`（含下游旧 2 列/4 列表迁移提示）、`docs/quick-start*.md`（写明签过 `Gate (How → Increment)` 后施工期在首列填 `✓`，保持中英结构严格对等）、`docs/glossary.md` 与 `docs/pr-ci-dod-agents-guide.md`。
     - **AC-148-2（`board_check` 解析与已知 PBI 归属加固）**：以原型 `scrum/ideo-how-table/prototype/how_parser_proto.py` v2 为蓝本升级 `scripts/board_check/check.py` 与 `fixtures/acme/` 及内联自测夹具——① 支持中英 3 列表头（`Done/完成 | Slice/切片 | Actionable Plan/行动计划/可执行计划`）及任意合法 `:?-+:?` 分隔行与无外框 GFM 表；② 采用奇偶反斜杠正则 `(?<!\\)(?:\\\\)*\|` 切分单元格，逐行严格要求 3 列并分流 `< 3` 列（缺列或尾 `\` 吞竖线）与 `> 3` 列（未转义 `|`）报错文案；③ 首列仅认 `✓` 为 `done: true`、空白（及只读兼容 `-`/`—`）为 `done: false`，对 `[x]`/`[ ]`/`Yes`/`Done`/`✔`/`✅` 等非法值及第 2 列行首或 `(PBI-xxx)` 标签后残留 `✓` 报精确行号与可自愈提示；④ 复用严格 CommonMark 围栏判定（防行内 ```` ```foo``` ```` 吞表），拦截表内空行断表孤儿块、重复 `How` 表、缺分隔行、旧 2 列表与 4+ 列表，并在 `Gate (How → Increment)` 已签且 `0` 数据行时发告警；⑤ 按已知 `ProductBacklog.md ## 3` PBI ID 集合与同前缀族 + `_` 词边界 `(?<![A-Za-z0-9_-])...(?![A-Za-z0-9_-])` 校验多 PBI 冲刺切片归属（放行 `UTF-8`/`Tier-2`/`fb-*`/`RAW-*` 与非纯数字括号，支持专用括号纯数字 ID，显式拦截 `(PBI-10..11)` 区间简写与未知 PBI ID）。
     - **AC-148-3（`wiki_lint.py` 与 `check_dsh.mjs` 防回归门禁）**：更新 `scripts/wiki_lint.py` 的 `check_raw09_contract` 至 3 列骨架并增加伴生 Wiki 活跃正文残留旧 2 列 `How` 表说法（剥离 frontmatter、代码围栏与 `was ... until` 从句）的防回归检查及正反例红灯自测（同步更新 `EXPECTED_SELFTEST_CASES`）；更新 `scripts/check_dsh.mjs` 增加 `sprint-backlog-template.md` 3 列骨架断言并迁移内联测试夹具。
     - **Outcome Criteria**：`SprintBacklog.md ## 3. How` 源码与渲染预览彻底告别对号挤歪切片名，施工打勾 `git diff` 聚焦首列窄槽，且新人/AI 即使关闭 Wiki 盲填误写 `[x]` 也能凭 1 行校验报错一次改对。

- **范围外硬边界（Out of Scope）**：
  - 不在本冲刺实现本地常驻自动刷新看板服务或多 `scrum/` 看板 UI（归 `Sprint 50` / `PBI-149`）；不删除 `scrum/ideo-how-table/prototype/*`（其中 `WatcherSnapshotState` 留供 `Sprint 50` 落地后清理）；
  - 不改动 `plugins/ideo-scrum/board/scrum-board-template.html`、`plugins/ideo-scrum/hooks/commitments.sh`、`plugins/ideo-scrum-wiki/hooks/wiki-trigger.sh`、`dsh/*`、`cordis.patch.yml`、d.school `## Cleaned Transcription` 原文、版本号清单及工作树内 `scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`（均严守 `0 B` diff）。

- **本冲刺聚焦的 `§1.3` DoD 护栏与冻结的 `## 5. Test` 验证判据（`tests-criteria-first`）**：
  1. **确定性门禁与受控红灯自测**：7 项云端 CI 同构命令（`node --test scripts/check_dsh.mjs`、`python -X utf8 -I scripts/wiki_lint.py check` 与 `--selftest`、`python -X utf8 -I scripts/check_docs.py` 与 `--selftest`、`python -X utf8 -I scripts/board_check/check.py selftest`、`node scripts/check_pack.mjs` 与 `--selftest`）+ 双插件及市场根 `claude plugin validate --strict` + 本冲刺分支实时 `board_check` 提取核验（全部 `exit 0`）；核实 `board_check` 与 `wiki_lint` 测试条数只增不减且植错必红。
  2. **独立代码与异构盲审（`reviewer-required`）**：在冻结的产品提交 SHA 上运行单遍只读 `codex exec -s read-only`（`stdin` 自足包，零锁目录），逐行核实所有 `file:line` 线索。
  3. **双档 Stakeholder 验收（`stakeholder-review` + `stakeholder-sandbox`）**：
     - 第一档只读审阅：召唤 `first-time-user`（或 `ideo-scrum:stakeholder` 陌生人角色卡，仅看公开 `README`、`quick-start*`、`glossary` 与模板，`0` `Bash`）盲审 3 列 `How` 与 `§2.1 POV` 公开上手清晰度；
     - 第二档隔离沙盒亲手实跑：由于 `## 3. How` 模板契约与 `board_check` CLI 报错交互体感变更，召唤 `veteran-user` 在一次性 `%TEMP%` 隔离沙盒（严守 4 条沙盒红线：隔离 `HOME`/`GIT_CONFIG_*`、真实仓与 `.git` refs `0 B` diff、零外发、退出前删净 `%TEMP%`）亲手实跑多 PBI 3 列 `How` 起草、施工打勾、故意错填 `[x]`/`(PBI-10..11)`/`UTF-8` 触发报错自愈及 `board_check` 提取闭环。

Gate (What → How): 2026-12-24T16:25:00+08:00 — Master 依 PO 全权书面授权重读 `§1.1 Sprint Goal` 后签发进入 How；`§2.1 Map`、`§2.2` 范围/AC 与 `## 5. Test` 三路冻结判据已锁定，当前除 `SprintBacklog.md` 外全仓保持 `0 B` diff

## 3. How

| Done | Slice | Actionable Plan |
| :---: | --- | --- |
| ✓ | (PBI-148) L0 冲刺纯骨架模板与本冲刺日志三列表原子切换 | 将 `sprint-backlog-template.md` 的 `## 3. How` 升级为 2 行纯骨架三列表（首列 `Done` 居中，零注释与零占位行）。签过 `Gate (How → Increment)` 进入第 4 章后，同步将本冲刺 `SprintBacklog.md ## 3. How` 原子迁移为三列表。 |
| ✓ | (PBI-147, PBI-148) 原料库 `raws/` 就地演进与零时间倒挂留痕 | 就地修订 `raws/05-*`（补 `§2.1 POV` 三列表极简短语提炼与下方四段式细节展开分工）及 `raws/{09,10}-*.md`（升级三列 `How` 状态独立首列、表外细则下沉与严校验报错，同步清理 `raws/11-*` 流图标签）。保持 `RAW-04` `0 B` 不动并将 `RAW-05/09/10` 统一对齐 `updated_at: "2026-12-24"`，刷新 `raws/{README,_log}.md`。 |
| ✓ | (PBI-147, PBI-148) 伴生 Wiki 节点无损控容与公开双语文档同步 | 更新 `ideo-scrum-wiki` 的 `SKILL.md`、`_index.md` 及 6 个专题节点（`ideo-discovery-and-prototypes.md` 无损去冗保 `<= 6,144 B` 落地 `§2.1 POV` 分工；`lightweight-how-and-build.md` 等 5 篇切换三列 `How` 契约与退休日标记）。成对更新中英 `README*.md`、`docs/quick-start*.md`、`docs/glossary.md` 与 `docs/pr-ci-dod-agents-guide.md`。 |
| ✓ | (PBI-148) `board_check` 解析归属加固及 `wiki_lint` / `check_dsh` 门禁自测同步 | 按 `how_parser_proto.py` v2 升级 `scripts/board_check/check.py`（中英三列表与无外框表、奇偶反斜杠切分、`< 3`/`> 3` 列分流提示、首列 `✓`/空值与第 2 列残留勾号拦截、严格围栏/断行/重复表/旧表报错及已知 PBI ID + `_` 边界归属）并迁移 `fixtures/acme/` 与内联夹具。同步升级 `scripts/wiki_lint.py`（3 列模板契约与活跃正文旧 2 列表防回归及红灯自测）与 `scripts/check_dsh.mjs`（3 列模板断言与夹具）。 |

- **关键技术微决策（Key Micro-Decisions）**：
  1. **契约切换期两步走（Schema-Cutover Atomic Migration）**：`How` 规划期保持本冲刺 `SprintBacklog.md ## 3. How` 为现行已安装的 2 列 `| Slice | Actionable Plan |` 表；待 `Gate (How → Increment)` 签发进入 `## 4. Increment` 后，与 `sprint-backlog-template.md`、`scripts/board_check/fixtures/acme/scrum/sprint-{01-alpha,02-beta}/SprintBacklog.md` 及 `check.py` / `wiki_lint.py` / `check_dsh.mjs` 内联测试夹具同批原子切换为 3 列 `| Done | Slice | Actionable Plan |` + `| :---: | --- | --- |`，杜绝过渡期门禁自锁。
  2. **`raws/` 零时间倒挂（`updated_at` Zero-Inversion Plan）**：`raws/04-sprint-flow-gates-and-lightweight-how.md`（及 `RAW-01..03, 06..08, 12`）保持 `0 B` 不动、不补刷 `updated_at`；`raws/05-*` 维持 `updated_at: "2026-12-24"`，`raws/09-*`（新增字段）与 `raws/10-*`（由 `"2026-12-22"` 推进）统一设为 `updated_at: "2026-12-24"`，`raws/11-*` 仅同步 `:69` 流图节点标签 `2-col How` → `3-col How` 并保持既有 `updated_at: "2026-12-24"` 不变，确保 `prepare-corpus` 编年与显式 `supersedes_or_tensions` 零时间倒挂。
  3. **贴顶 Wiki 节点无损控容（`<= 6,144 B` 纯 LF）**：`ideo-discovery-and-prototypes.md` 当前 `6,140 B`（仅余 `4 B`）、`stateless-board.md` 当前 `5,980 B`；通过精简同义连接词与冗余修饰语实现零规则删减、零 `[RAW-*]` 溯源尾标丢失的无损紧缩，确保 `SKILL.md`（`< 7,200 cp` 单分片）、`_index.md` 与 6 个专题节点均严格 `<= 6,144 B` 纯 LF，并在 `lightweight-how-and-build.md` 写入 `(was 2-column | Slice | Actionable Plan | with column-1 ✓ prefix until 2026-12-24)` 退休日标记。
  4. **`board_check` 解析加固与 `WatcherSnapshotState` 边界分流**：在 `scripts/board_check/check.py` 完整落地 `how_parser_proto.py` v2 的静态提取与归属校验（中英三列表头、无外框 GFM 表、严格 CommonMark 围栏、奇偶反斜杠 `(?<!\\)(?:\\\\)*\|` 切分、`< 3` 尾反斜杠吞竖线与 `> 3` 未转义 `|` 差异化自愈报错、首列仅认 `✓` 为 `True` 与空白/`-`/`—` 为 `False`、第 2 列行首及 `(PBI-xxx)` 后残留勾号报错、表内空行断表孤儿块/重复表/缺分隔行/旧 2 列与 4+ 列表拦截、已签 `Gate (How → Increment)` 下 `0` 切片告警，以及接入 `read_project` 已知 `ProductBacklog.md ## 3` PBI ID 集合与 `(?<![A-Za-z0-9_-])...(?![A-Za-z0-9_-])` 边界的多 PBI 归属、纯数字括号 ID 支持与 `(PBI-10..11)` / `(PBI-10/11)` / `(PBI-10, 11)` 简写拦截）；常驻监听防抖状态机 `WatcherSnapshotState` 留归 `Sprint 50`（`PBI-149`），且 `scrum/ideo-how-table/prototype/*` 保持 `0 B` 不动。
  5. **`wiki_lint.py` 活跃正文防回归分句守卫**：在升级 `check_raw09_contract` 至 3 列骨架断言的同时，复用去 frontmatter、去代码围栏、去 `(was ... until YYYY-MM-DD)` 从句及解包行内反引号后的分句检查，拦截伴生 Wiki 活跃正文与 Mermaid 流图残留的 `2-col` / `2-column` `How` 或 `| Slice | Actionable Plan |` 旧说法（放行退休日历史从句与迁移否定说明），配齐正反变异红灯自测并同步更新 `EXPECTED_SELFTEST_CASES`。

- **文件读写边界锁（File Bounds Lock）**：
  - **可写白名单（Writable Whitelist）**：
    - 本冲刺日志（1 处）：`scrum/sprint-49-how-table-and-pov-rules/SprintBacklog.md`（仅顶部 `> Now:`、`## 3. How` 与 `## 4. Increment`；绝不动第 1、2、5 章及各 `Gate` 签字行）；
    - L0 冲刺模板（1 处）：`plugins/ideo-scrum/template/sprint-backlog-template.md`；
    - 方法论原料层（6 处）：`raws/05-ideo-toolbox-and-disposable-prototypes.md`、`raws/09-template-role-wiki-entry-polish.md`、`raws/10-product-log-chunking-and-board-sync.md`、`raws/11-retire-sprint-archives-keep-tags.md`（仅 `:69` 流图标签）、`raws/README.md`、`raws/_log.md`；
    - 伴生 Wiki 层（8 处）：`plugins/ideo-scrum-wiki/skills/wiki/SKILL.md`、`plugins/ideo-scrum-wiki/skills/wiki/_index.md`、`plugins/ideo-scrum-wiki/skills/wiki/workflows/{ideo-discovery-and-prototypes,lightweight-how-and-build,increment-and-handback}.md`、`plugins/ideo-scrum-wiki/skills/wiki/artifacts/{board-extraction,stateless-board,terms-and-templates}.md`；
    - 公开文档层（6 处）：`README.md`、`README.zh-CN.md`、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`、`docs/glossary.md`、`docs/pr-ci-dod-agents-guide.md`；
    - 校验脚本与夹具层（5 处）：`scripts/board_check/check.py`、`scripts/board_check/fixtures/acme/scrum/sprint-{01-alpha,02-beta}/SprintBacklog.md`、`scripts/wiki_lint.py`、`scripts/check_dsh.mjs`。
  - **硬只读保护（Read-Only `0 B` Protection）**：
    - L0 其余资产：`plugins/ideo-scrum/template/{ideo-backlog-template,product-backlog-template}.md`、`plugins/ideo-scrum/board/scrum-board-template.html`、`plugins/ideo-scrum/hooks/commitments.sh`、`plugins/ideo-scrum/commands/*.md`、`plugins/ideo-scrum/agents/stakeholder.md`、`plugins/ideo-scrum/skills/**`（含全部 d.school `## Cleaned Transcription` 原典摘录）；
    - 伴生钩子、DSH 与发布清单：`plugins/ideo-scrum-wiki/hooks/wiki-trigger.sh`、`dsh/*`、`cordis.patch.yml`、`package.json`、`.claude-plugin/marketplace.json`、`plugins/*/.claude-plugin/plugin.json`、`CHANGELOG.md`、`ATTRIBUTION.md`、`AGENTS.md`、`CLAUDE.md`、`.claude/agents/*.md`、`scripts/{check_docs.py,check_pack.mjs,stranger_test/*}`；
    - 其余原料、原型与工作区账本：`raws/{01,02,03,04,06,07,08,12}-*.md`、`raws/_schema.md`、`scrum/ideo-how-table/prototype/*`、`scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`。

Gate (How → Increment): 2026-12-24T16:35:00+08:00 — Master 依 PO 全权书面授权重读 `§1.1 Sprint Goal` 后签发放行施工；Git 与文件边界锁：仅限在分支 `sprint-49-how-table-and-pov-rules` 按路径逐文件 `git add` 提交上方可写白名单内的 26 个产品/原料/规约/文档/校验文件（产品提交与 `SprintBacklog.md` 日志提交严格分离，并在第 4 章将本日志 `## 3. How` 原子迁移为三列表打勾），硬只读列表（含 `ideo-backlog-template.md`、`scrum-board-template.html`、`commitments.sh`、`wiki-trigger.sh`、`dsh/*`、`cordis.patch.yml`、d.school `## Cleaned Transcription`、版本号清单、`AGENTS.md`、`scrum/ideo-how-table/prototype/*` 及工作树内 `scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`）严守 `0 B` diff；严禁 Developer 执行 `git push`、`git tag`、`merge` 或派 `Test` 子代理，完工提交后硬停在 `Gate (Increment → Test): Pending` 且保持 `## 5. Test` 完全留空

## 4. Increment

### 4.1 PO 全权书面交接原话留痕（`written handover`）

- **`2026-12-24T16:09+08:00`（PO 原话）**：`"合回 main 开冲刺 / 而且，我发现fb06和48有点像，可能我们之前已经有类似的PBI了，那你就看着弄好吧。反正这回你要解决两个冲刺，一个how这一个，另一个就是48这个线，两个冲刺。"`
- **`2026-12-24T16:13:03+08:00`（PO 原话）**：`"现在我全权授权给你，你帮我处理掉所有内容，最后升级一个版本号，0.10.1吧。然后注意，全部做完时候，应该处理掉所有分支，历史的旧分支也应该删除，只留main分支即可，远端也是一样，最后全部做完应该推送到远端，并且更新本机插件。"`

### 4.2 产品交付摘要（提交 `a09c112`）

- **产品提交 SHA**：`a09c112`（`a09c1125d92749e9b14053e8eb688566ad3fc158`，严格按单文件路径逐个 `git add` 暂存白名单内 26 个文件，与本日志提交物理分离；全部硬只读保护文件如 `ideo-backlog-template.md`、`scrum-board-template.html`、`commitments.sh`、`wiki-trigger.sh`、`dsh/*`、`cordis.patch.yml`、`RAW-01..04/06..08/12`、`scrum/ideo-how-table/prototype/*`、`scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`、`AGENTS.md` 与版本号清单均保持 `0 B` diff）。
- **切片 1（`PBI-148` · L0 纯骨架模板与本冲刺日志原子切换）**：将 `plugins/ideo-scrum/template/sprint-backlog-template.md` `## 3. How` 升级为 2 行纯骨架三列表 `| Done | Slice | Actionable Plan |` + `| :---: | --- | --- |`（零注释、零占位行），并在本节同步完成本冲刺 `SprintBacklog.md ## 3. How` 三列表与首列 `✓` 原子迁移。
- **切片 2（`PBI-147`, `PBI-148` · 原料库 `raws/` 就地演进与零时间倒挂）**：就地修订 `raws/05-ideo-toolbox-and-disposable-prototypes.md`（保持 `updated_at: "2026-12-24"`，写入 `§2.1 Point of View` 三列表极简短语提炼骨架 + 下方 `We met ...` 四段式展开背景与洞察细节分工）、`raws/09-template-role-wiki-entry-polish.md`（补 `updated_at: "2026-12-24"`）与 `raws/10-product-log-chunking-and-board-sync.md`（推进 `updated_at: "2026-12-24"`），同步 `raws/11-retire-sprint-archives-keep-tags.md:69` 流图节点标签（`3-col How`）、`raws/README.md` 与 `raws/_log.md`（保持 `RAW-04` `0 B` 无 `updated_at`，确保 `prepare-corpus` 零时间倒挂）。
- **切片 3（`PBI-147`, `PBI-148` · 伴生 Wiki 无损控容与公开双语文档同步）**：同步更新 8 份伴生 Wiki 文件（纯 LF、零规则删减、零 `[RAW-*]` 溯源尾标丢失，`lightweight-how-and-build.md` 写入 `(was 2-column | Slice | Actionable Plan | with column-1 ✓ prefix until 2026-12-24)` 退休日标记）及 `README.md`、`README.zh-CN.md`、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`、`docs/glossary.md`、`docs/pr-ci-dod-agents-guide.md`。8 份触及的伴生 Wiki 文件体积与码点数如下：

| 伴生 Wiki 文件 | 字节数（上限 `6,144 B`） | 码点数（`SKILL.md < 7,200 cp`） | 行尾 |
| --- | :---: | :---: | :---: |
| `plugins/ideo-scrum-wiki/skills/wiki/SKILL.md` | `4,674 B` | `4,672 cp`（单分片） | LF |
| `plugins/ideo-scrum-wiki/skills/wiki/_index.md` | `5,462 B` | `5,394 cp` | LF |
| `plugins/ideo-scrum-wiki/skills/wiki/workflows/ideo-discovery-and-prototypes.md` | `6,125 B` | `6,080 cp` | LF |
| `plugins/ideo-scrum-wiki/skills/wiki/workflows/lightweight-how-and-build.md` | `4,743 B` | `4,705 cp` | LF |
| `plugins/ideo-scrum-wiki/skills/wiki/workflows/increment-and-handback.md` | `4,895 B` | `4,876 cp` | LF |
| `plugins/ideo-scrum-wiki/skills/wiki/artifacts/board-extraction.md` | `6,125 B` | `5,993 cp` | LF |
| `plugins/ideo-scrum-wiki/skills/wiki/artifacts/stateless-board.md` | `5,980 B` | `5,968 cp` | LF |
| `plugins/ideo-scrum-wiki/skills/wiki/artifacts/terms-and-templates.md` | `5,662 B` | `5,631 cp` | LF |

- **切片 4（`PBI-148` · `board_check` 解析归属加固及 `wiki_lint` / `check_dsh` 门禁自测同步）**：在 `scripts/board_check/check.py` 落地中英三列表与无外框 GFM 表提取、奇偶反斜杠 `(?<!\\)(?:\\\\)*\|` 切分、表外列表与行内反引号管道豁免（防表外微决策提及 `` `| Slice | Actionable Plan |` `` 误触无外框伪表）、`< 3` / `> 3` 列分流自愈提示、首列 `✓`/空值（只读兼容 `-`/`—`）与非法词及第 2 列行首/标签后勾号报错、严格 CommonMark 围栏/表内断行孤儿块/重复表/缺分隔行/旧 2 列与 4+ 列表拦截、已签 `Gate (How → Increment)` 下 `0` 切片告警，以及接入 `read_project` 已知 `ProductBacklog.md ## 3` PBI ID 集合与 `_` 边界的多 PBI 归属、纯数字括号 ID 与 `(PBI-1..3)` / `(PBI-1/3)` / `(PBI-1, 3)` / `(PBI-1–3)` 简写报错（`WatcherSnapshotState` 按约留归 Sprint 50），同步迁移 `fixtures/acme/scrum/sprint-{01-alpha,02-beta}/SprintBacklog.md` 与内联夹具；在 `scripts/wiki_lint.py` 升级 `check_raw09_contract` 三列骨架与 Mermaid 检查，并新增剥离 frontmatter、代码围栏与 `was ... until` 从句后的分句级旧 2 列 `How` 防回归谓词（豁免 `How Might We` 与显式退休日/否定迁移从句）及 10 项正反变异自测（`EXPECTED_SELFTEST_CASES: 127 → 137`）；在 `scripts/check_dsh.mjs` 增补 `sprint-backlog-template.md` 三列纯骨架红绿断言并迁移内联夹具。

### 4.3 开发者施工期自检记录（注：仅属第 4 章开发者自检，不替代第 5 章非构建者独立验收）

- `node --test scripts/check_dsh.mjs`：`70 / 70` 通过（`0` 失败）。
- `python -X utf8 -I scripts/wiki_lint.py check` & `--selftest`：`ok: true`（`topic_nodes: 27`，10 项图谱指标全 `0`），自测 `PASSED`（`137 / 137` 用例通过）；外部一次性临时目录 `prepare-corpus` 暂存 `44` 份文档（`12 / 12` 份 `01_l1_*` RAW 原料零时间倒挂，测试后已删净临时目录）。
- `python -X utf8 -I scripts/check_docs.py` & `--selftest`：`248` 条链接、`0` 错误，自测 `19 / 19` 通过。
- `python -X utf8 -I scripts/board_check/check.py selftest`：`ok`（`208 / 208` 用例通过，较基线 `180` 净增 `+28` 项正反覆盖）；实时 `board_check.read_project(Path('.'))` 解析本迁移后 `SprintBacklog.md`：`format_errors == []`、`warnings == []`、提取 `4` 条 `done == True` 切片。
- `node scripts/check_pack.mjs` & `--selftest`：`ok: true`（`113` 打包条目，`wikiTopicNodes: 27`），自测 `27 / 27` 通过。
- `claude plugin validate --strict`（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）：`3 / 3` 全部 `Validation passed`。

### 4.4 Test 审阅受控微整改记录（`R-01`..`R-06`，产品提交 `39ff3ab`）

- **微整改产品提交 SHA**：`39ff3ab`（`39ff3ab86cee245bc4c405edf3e97fa3b3be2768`，按单文件路径逐个 `git add` 暂存白名单内 13 个文件，与本日志提交物理分离，且保持 `Gate (Increment → Test)` 与空白 `## 5. Test` 100% 未触碰）。
- **`R-01`（`scripts/board_check/check.py` · 无外框表 `- | ...` 行与表外 `||` 列表续行防误判）**：在表块内（`cur` 非空）优先将 `^-[ \t]*\|`（如 `- | - | -` 分隔行与 `- | ...` 待办末行）识别为表行，避免被圆点列表规则提前截断；表块外跟踪列表上下文 `in_list_item`（空行/标题/引用/`Gate` 清零）并要求无外框候选行在剥离行内反引号与 `\|` 后至少含一个独立单竖线 `(?<!\|)\|(?!\|)`，彻底杜绝缩进 `npm test || exit 1` 等续行误报 `orphaned table rows`。
- **`R-02`（`scripts/board_check/check.py` · `known_pbi_ids` 权威校验与归属报错 `line NN:` 行号）**：传入 `known_pbi_ids` 时不再与 `selected_set` 并集自证，若 `## 2. What` 或切片引用不在 `ProductBacklog.md ## 3` 中的未知 ID（如 `PBI-99`）均直接报错；新增 `_how_slices_with_lines` 将 1-indexed 源行号传入 `attribute_slices_to_pbis`（对外 `how_slices` 与 `blocks` `{n, title, done}` 契约保持不变），使归属/简写报错统一携带 `line NN: slice #k`。
- **`R-03`（`scripts/board_check/check.py` · 独立数字括号边界与 PBI 区间/逗号简写精确边界）**：纯数字 PBI 括号匹配收紧为 `(?<![A-Za-z0-9_])\(...\)`（防止 `DECIMAL(10,2)` 误记数字 PBI `2`）；简写拦截同时覆盖完整 ID 区间（`PBI-10..PBI-12`、`PBI-10–PBI-12`、`PBI-10—PBI-12`）与缩写区间/斜杠（`PBI-10..12`、`PBI-10–12`、`PBI-10/12`），并将逗号裸数字简写严格限定在显式括号/方括号标签 `(PBI-10, 11)` 内，零误杀 `PBI-10, 50% rollout` 与 `(PBI-11, 2 files)` 散文。
- **`R-04`（`scripts/board_check/check.py` · 模板占位双格判定、多组标签后勾号、首列严格词表与行内代码反斜杠保留）**：仅在 `done` 为空且 `Slice` 与 `Actionable Plan` 同为整格 `<...>` 占位（或空）时按模板占位跳过（确保 `| | <https://example.org> | Verify the redirect |` 正常提取）；`COL2_LEGACY_TICK_RE` 支持多组前导 `(PBI-...)`/`[PBI-...]` 标签后勾号拦截；待办 `Done` 格严格限 `""`、`"-"`、`"—"`（拦截 `---`/`——`/`–`/`-—`）；单元格反转义保留行内代码反引号内字面反斜杠（如 `` `\\server\share` ``）。
- **`R-05`（`scripts/wiki_lint.py` & `scripts/check_dsh.mjs` · 模板整节水平空白校验与退休日 2 列扫描精度加固）**：双端统一剥离围栏并用水平 `[ \t]*` 锚定校验整个 `sprint-backlog-template.md ## 3. How` 节（拦截围栏伪造、跨行表头格与前置散文/旧表）；`wiki_lint.py` 新增无外框 `Slice | Actionable Plan` 与中文 `| 切片 | 行动计划/可执行计划 |` 退休日 2 列表头识别（零误伤无外框 3 列 `Done | Slice | Actionable Plan`），细化大写阶段名 `How`（放行 `"How to fill the 2-column Risk table"`）、跨内嵌否定（放行 `"How must never use a 2-column table."`）、无逗号并列肯定转折切分（拦截 `"Reject 4-col tables and use 2-col How."`）及 Mermaid 节点级 `was ... until` 与否定豁免，同步更新 `EXPECTED_SELFTEST_CASES: 137 → 147`。
- **`R-06`（伴生 Wiki 零规则折损与公开双语文档澄清）**：`board-extraction.md`（`6,122 B <= 6,144 B` LF）恢复 `0`-done 计划态 `(no ✓/.full)` 说明；`ideo-discovery-and-prototypes.md`（`6,136 B <= 6,144 B` LF）恢复 `"allowing ... prototype/* to remain"` 自由裁量语气；`lightweight-how-and-build.md`（`4,954 B <= 6,144 B` LF）、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`（实核 `docs/quick-start.md:36,41` 磁盘原文已为 `| --- | --- |`）、`README.md:86`、`README.zh-CN.md:86` 与 `docs/glossary.md:13` 明确 `Actionable Plan` 格 1–2 句精炼计划、多 PBI 在 `Slice` 列内联标注 `(PBI-xxx)`、施工期首列严格填 `✓`（未完留空、禁 `[x]`）及 `dual-form POV + HMW table`；`raws/10-product-log-chunking-and-board-sync.md` 旧归档索引段落补标 `(superseded by RAW-11)` 并在 `raws/_log.md` 追加 `revise` 记录。
- **微整改后开发者自检复跑（仅属第 4 章自检）**：`node --test scripts/check_dsh.mjs` `70 / 70` 通过；`wiki_lint.py check` `ok: true`（`27` 节点全 `<= 6,144 B` 纯 LF）与 `--selftest` `147 / 147` `PASSED`（外部临时目录 `prepare-corpus` `44` 文档 / `12` 份 `01_l1_*` 零时间倒挂，已删净）；`check_docs.py` `248` 链接 `0` 错误与 `--selftest` `19 / 19` 通过；`board_check/check.py selftest` `220 / 220` `ok` 且实时 `read_project('.')` `0` 错误 `0` 告警提取 `4` 条 `done == True` 切片；`check_pack.mjs` `113` 条目与 `--selftest` `27 / 27` `ok`；双插件与市场根 `claude plugin validate --strict` `3 / 3` `Validation passed`。

Gate (Increment → Test): 2026-12-24T17:12:30+08:00 — Master 依 PO 全权书面授权重读 `§1.1 Sprint Goal`，核实 Developer 硬停手边界（`## 5. Test` 完全留空、产品提交 `a09c112` 与日志提交 `3aa03c2` 严格分离、硬只读列表 `0 B` diff）后签发开启独立 `## 5. Test`（冻结被审产品提交 `a09c1125d92749e9b14053e8eb688566ad3fc158`）

## 5. Test

### 5.1 台账一：`Output Done` 与验收判据（审阅提交 `a09c112` → 终态证据提交 `39ff3ab`）

- **提交链与审计锚点分离（`review-commit-vs-evidence-commit`）**：初轮独立审阅与双档沙盒盲测锚定在产品提交 `a09c112`（`a09c1125d92749e9b14053e8eb688566ad3fc158`）；针对三路审阅检出的 `R-01`–`R-06` 边缘解析与公开文档澄清，Developer 提交单次有界微整改 `39ff3ab`（`39ff3ab86cee245bc4c405edf3e97fa3b3be2768`，13 文件），Master 在终态提交 `39ff3ab` 上独立重跑全部 10 项门禁并审计逐行 diff。
- **确定性门禁与边界复检（终态 `39ff3ab` 实测，全部 `exit 0`）**：
  - **硬只读保护文件核验**：`git diff --stat cd7119c..HEAD` 对 `ideo-backlog-template.md`、`product-backlog-template.md`、`scrum-board-template.html`、`hooks/`、`dsh/`、`cordis.patch.yml`、d.school `## Cleaned Transcription`、`RAW-04`、`scrum/ideo-how-table/prototype/*`、工作树 `scrum/ProductBacklog.md` / `scrum/ScrumBoard.html`、`AGENTS.md` 及全部版本号清单文件均为 `0 B` diff。
  - `node --test scripts/check_dsh.mjs`：`70 / 70` pass（`0` fail，含去围栏水平空白锚定的 `sprint-backlog-template.md ## 3. How` 3 列骨架红绿断言）。
  - `python -X utf8 -I scripts/wiki_lint.py check` & `--selftest`：`ok: true`（`topic_nodes: 27`，10 项图谱指标全 `0`，全部 29 份 Wiki 文件均 `<= 6,144 B` 纯 LF，`SKILL.md` `4,674 B / 4,672 cp < 7,200 cp` 单分片），自测 `PASSED`（`cases_verified: 147`，较基线 `127` 净增 `+20` 项正反变异红灯自测）；外部临时目录 `prepare-corpus` `12 / 12` RAW 原料零时间倒挂。
  - `python -X utf8 -I scripts/check_docs.py` & `--selftest`：`248` 条链接、`errors: []`（中英结构严格对等，`glossary.md` 5 列完整），自测 `19 / 19` `ok`。
  - `python -X utf8 -I scripts/board_check/check.py selftest` & 实时提取：`220 / 220` `ok`（较基线 `180` 净增 `+40` 项正反自测）；本分支 `SprintBacklog.md` 实时提取 `4` 条 `done == True` 切片、`0` 错误、`0` 告警。
  - `node scripts/check_pack.mjs` & `--selftest`：`ok: true`（`entryCount: 113`，`raws/` 等仓内私有目录零泄露），自测 `27 / 27` `ok`。
  - `claude plugin validate --strict`（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）：`3 / 3` `Validation passed`。
- **AC 逐项达成核对**：`AC-147-1`（`ideo-backlog-template.md` `0 B` 纯骨架，`raws/05-*`、`ideo-discovery-and-prototypes.md` `6,136 B`、`glossary.md` 明确 `§2.1` 三列表短语提炼 vs 四段式细节展开）、`AC-148-1`（L0 3 列纯骨架 + L1/L2 + 双语公开文档同步）、`AC-148-2`（`board_check` 3 列/无外框 GFM 表、奇偶反斜杠、代码段反斜杠保留、`< 3`/`> 3` 分流报错、首列严格词表、第 2 列多组标签后残留勾号拦截、表外 `||` 续行豁免及权威 `known_pbi_ids` + `_` 边界归属）、`AC-148-3`（`wiki_lint` 147 例与 `check_dsh` 70 例防回归）全部通过。

### 5.2 台账二：异构只读审阅与双档 Stakeholder 验收及处置闭环

| 审阅通道 | 角色 / 模型与隔离边界 | 核心发现 | 处置结果（终态 `39ff3ab`） |
| --- | --- | --- | --- |
| 异构只读代码深审 | `OpenAI Codex v0.178.0`（实读模型 `gpt-6.3-astra`，`effort: max`，`-s read-only` + `%TEMP%` `stdin` 自足包，零子壳、零锁仓；临时包与输出文件已删净） | `H1` 无外框 `- \| ...` 行被列表规则吞片；`H2` `known_pbi_ids` 并入 `selected_set` 自证未知 ID；`H3` `DECIMAL(10,2)` 误记数字 PBI；`H4` `<https://...>` 单格尖括号误判占位行；`M1`–`M5` 多标签旧勾/首列破折号/完整区间简写与逗号散文/表外 `\|\|` 续行/行内代码反斜杠；`M6`–`M9` 模板跨行 `\s*` 与退休日 2 列分句否定范围；`L1`–`L4` Wiki 细则词与 `RAW-10` 旧归档标注 | **全部采纳修入 `R-01`–`R-06`（`39ff3ab`）**，并将全部反例转化为 `board_check`（`+12` 例至 `220`）与 `wiki_lint`（`+10` 例至 `147`）常驻回归用例 |
| 第一档只读盲审 | `first-time-user`（陌生人角色卡，`0` 次 `Bash`，仅读 7 份公开文档与纯骨架模板） | 肯定首列 `Done` 施工打勾与 `§2.1 POV` 术语解释清晰；指出公开 `README*` / `quick-start*` 未说明多 PBI 下 `Slice` 列内联 `(PBI-xxx)` 归属、`Actionable Plan` 句长归属与 `glossary.md:13` `dual POV + HMW tables` 英文复数歧义（另记 `README:70` 旧版号提示留发版步统一同步） | **全部采纳修入 `R-06`（`39ff3ab`）**，双语 `check_docs.py` `248` 链接与结构对等全绿（`README:70` 版本示例在 `v0.10.1` 发版提交同步更新） |
| 第二档隔离沙盒亲手实跑 | `veteran-user`（熟手角色卡，`%TEMP%/vet-s49-sandbox-*` 独立沙盒，隔离 `HOME`/`GIT_CONFIG_*`/清 `GIT_*`；实跑前后主仓 `HEAD=7c47cda`、`git status` 空、`refs` SHA256 `895734c4...` 字节级一致，沙盒已删净） | 17 组正反实跑验证 `UTF-8`/`Tier-2`/`fb-048`/`RAW-02`/`C:\foo\\\|` 零误报且 `[x]`/`Yes`/旧勾/简写报错可一眼自愈；独立捕获 `POS-2a` 无外框 `- \| ...` 待办行误判列表项缺陷，并建议归属报错附带 `line NN:` 行号 | **全部采纳修入 `R-01`、`R-02`（`39ff3ab`）**：无外框 `- \| ...` 末行与 `- \| - \| -` 分隔行均正常提取，归属报错统一携带 `line NN: slice #k` |

### 5.3 台账三：`§1.2` 风险验证闭环与 `Outcome Done` 信号

| `§1.2` 风险问题 | 结论 | 实证依据 |
| --- | :---: | --- |
| 首列误填 `[x]`/`Yes` 或第 2 列残留行首/多组标签后 `✓` 时是否报精确行号与可自愈提示且零静默降级？ | **Yes** | `veteran-user` 沙盒 `NEG-1..4` 与 `check.py selftest`（含 `(PBI-10) (PBI-11) ✓` 多标签用例）逐行报精确 `line NN:` 与首列填 `✓`/留空指引 |
| 含 `UTF-8`/`Tier-2`/`fb-048`/`RAW-02`/`test_PBI-1_lock`/`DECIMAL(10,2)`/`(PBI-10..PBI-12)`/`C:\foo\\\|`/代码段 `` `\\server\share` ``/表外 `\|\|` 续行时是否零误报正例并精准拦截负例？ | **Yes** | `veteran-user` `POS-1..2b`/`NEG-5..11` 与 `check.py` `220/220` 自测全部验证通过 |
| 更新 `raws/` 与伴生 Wiki 后是否全员 `<= 6,144 B` 纯 LF、`wiki_lint` 退休日 2 列表头校验与 `check_docs` 双语对等零报错且零时间倒挂？ | **Yes** | 29 份 Wiki 文件最大 `6,136 B <= 6,144 B` 纯 LF，`wiki_lint` `147/147`、`check_docs` `19/19`、`prepare-corpus` `12/12` 零时间倒挂 |
| 原子迁移本冲刺日志与 `fixtures/acme` 后，`commitments.sh`、`check_dsh.mjs`、`board_check selftest` 与双插件 `--strict` 是否全绿？ | **Yes** | `SessionStart`/`UserPromptSubmit` 钩子正常注入承诺，`check_dsh` `70/70`、`board_check` `220/220`、`validate --strict` `3/3` 全绿 |

- **`Outcome Done` 信号观察**：
  - `角色守规约、少靠口述` & `凭公开文档可走通首冲刺`：**已观察到正向证据**（`first-time-user` 只读盲审与 `veteran-user` 17 组沙盒实跑证实三列 `How` 契约、报错自愈与 `§2.1 POV` 详略分工清晰顺手）；
  - `压缩重开与换端可续接`：**已观察到正向证据**（本冲刺跨越 Claude Desktop 真实重启后仅凭磁盘 `SprintBacklog.md` 与 `SessionStart:resume` 承诺钩子零失真续接完成整改）；
  - 跨外部多项目长期实战信号：`not yet observed`（不阻塞本冲刺收官）。

Gate (Test → Close): 2026-12-24T18:04:00+08:00 — Master 依 PO 全权书面授权重读 `§1.1 Sprint Goal`，确认终态产品提交 `39ff3ab` 通过全部确定性门禁、异构只读深审与双档 Stakeholder 验收及回归复检，签发放行进入 Sprint Review 与 Retrospective 收官合入 `main`
