# Sprint Backlog — Sprint 49 (三列 How 状态独立契约、解析加固与 IDEO POV 详略规约)

> Started: 2026-12-24 | Branch: sprint-49-how-table-and-pov-rules | PO: SeaPawn | SM: Master (full delegation, 2026-12-24T16:13:03+08:00) | Dev: sprint-49-dev
> Now: 已完成 ## 2. What（目标体验 Map、自由精化与 5. Test 判据冻结）并签发 Gate (What → How)，交 Developer 起草 ## 3. How 切片方案（0 B 产品源码改动）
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

| Slice | Actionable Plan |
| --- | --- |

Gate (How → Increment): Pending

## 4. Increment

Gate (Increment → Test): Pending

## 5. Test

Gate (Test → Close): Pending
