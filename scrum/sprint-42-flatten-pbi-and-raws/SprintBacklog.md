# Sprint Backlog — Sprint 42 (flatten-pbi-and-raws)

> Started: 2026-12-22 | Branch: claude/sprint-42-flatten-pbi-and-raws-ac0b57 | PO: SeaPawn | SM: Master (PO full-delegated before Review & Retro) | Dev: Developer (Claude Code)
> Now: PO 已签发 Gate (Test → Close) 进入 Review 与 Retro，待 PO 确认新增 PBI 与 Retro 记忆勾选后执行单提交收官
> Waiting for PO: 确认 Sprint 42 Review 新增 PBI 勾选、fb-033 关闭及 Retro 候选记忆是否写入，批准后执行收官合入 main 与打 sprint-42-flatten-pbi-and-raws tag

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 扁平产品日志与可就地演进的原料库：PO 与 AI 读、写或校验任意产品日志时，PBI 卡片直接挂在第 3 章下、结构一眼自洽且未迁移旧层级立刻暴露清晰迁移指引；后续修订方法论规约时可直接按主题就地更新 `raws/` 并由 Git 留史、全套校验一次全绿，不再为小改被迫堆叠补丁式原料文件。 |
| --- | --- |

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 删除 `### 3.1` 后校验器对漏改 `####` 卡片或残余英文小标题静默放行／误吞（一手：`check.py:835` 与 `PBI_HEADING_RE`） | 对孤立 `3.1`/`3.2` 标题、漏升的 `#### <ID>`（含混排）与 `Current items`/`Done and closed` 残余小标题，`board_check` 是否全部报错并提示迁移，同时仍放行合法卡片内 `####` 子注与代码围栏？ |
| 贴顶伴生 Wiki 节点同步后突破 `6,144 B` 硬上限（一手：`dual-host-architecture.md` 仅余 `2 B`，另有 5 篇余 `18–43 B`） | 同步 `PBI-136` 与 `PBI-137` 后，全部 22 个 Wiki 节点与 `_index.md` 是否保持 `<= 6,144 B` 纯 LF（`SKILL.md < 7,200 cp`）且 `wiki_lint check` 零错？ |
| 松绑 `raws/` 不可变后溯源日期失真或误删被引节号致静默断链（一手：`extract_doc_as_of` 键顺序 bug） | 就地修订 `raws/` 为 `status: active-raw` + `updated_at` 后，`wiki_lint` 是否优先读取 `updated_at`、接受 `_log.md` `revise` 动词，并在删／改被引 `### X.Y` 或使用非法 `status` 时立刻 fail-closed？ |
| 全仓旧 `3.1` 口径同步不全或越界改动版本号与历史记录 | 冻结豁免表之外全仓 grep 活文件是否零 `3.1`/`§3.1` 残留，且插件版本号（`0.9.3`）、`CHANGELOG.md` 与既有 `sprint-*` tags 是否全部零改动？ |

Gate (Why → What): 2026-12-22T13:00:00+08:00 — SM 依 PO 全权授权（2026-12-22 原话授权至 Review 与 Retro 之前）复读 §1.1 Sprint Goal 后签发进入 What

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / AI 维护产品日志或修订规约"])
    TPL["产品日志扁平化：## 3 下直挂 ### <ID>: <Title> 卡片 (PBI-136)"]
    CHK["严格拒旧护栏：board_check 与 wiki_lint 拦截 3.1 / #### 漏升 / 残余小标题 (PBI-136)"]
    RAW["松绑 raws/ 不可变：active-raw + updated_at + _log.md revise，就地修订相关 raws/ (PBI-137)"]
    SYNC["全仓同步伴生 Wiki（<= 6,144 B）、中英文档、AGENTS.md 与本仓 ProductBacklog.md (PBI-136, PBI-137)"]
    END(["层级干净自洽、原料就地可演化且全套确定性校验全绿"])

    PO --> TPL --> CHK --> SYNC --> END
    PO --> RAW --> SYNC
```

### 2.2 Refinement

| PBI | Size（Developer 估尺） | 本期边界与核心口径 |
| --- | --- | --- |
| PBI-136 | M | 移除 `ProductBacklog.md` 孤立 `### 3.1`，PBI 卡片直挂 `## 3` 下（`### <ID>: <Title>`，5 字段不变）；`board_check` 收紧 `item_lvls = {sec_lvl + 1}` 并硬拒三类未迁移形态；同步 L0 模板、`sprint-map.md`、伴生 Wiki、中英文档、测试夹具与本仓 `ProductBacklog.md`（下游各项目产品日志列为发版后同步项，不混入本冲刺） |
| PBI-137 | S | 松绑 `raws/`「只增不改」限制，改为按主题就地修订并依托 Git 历史 + append-only `raws/_log.md` 留痕；**锁定本冲刺不合并／不重编号 `raws/01..11`**，保留原文件 ID、`captured_at` 与被引 `## X`/`### X.Y` 节号，统一迁为 `status: active-raw` + `updated_at` 并修复 `wiki_lint.py` 溯源与日期提取 |

- **SM 依 PO 全权授权拍板的 6 项冻结口径**：
  1. **`AGENTS.md`（`:11,49`）同步授权**：依据 PO 全权授权与 `master-full-delegate` 批准同步更新，书面原话留痕于本日志第 4 章。
  2. **`raws/01..11` 不合并**：本冲刺保持 `raws/01..11` 独立编号与被引节号不变（锁定 `PBI-137` 为 **S**），不新增 `RAW-12`。
  3. **`raws/` 就地修订宽度**：直接按 `PBI-137` 新机制就地修订 `raws/10`、`raws/11`、`raws/README.md`、`raws/_schema.md`，并顺带清理 `raws/03`、`raws/06`、`raws/07` 共 8 处 `§3.1` 残留与 `raws/01:63` 旧 `7 列 PBI` 残留，同步追加 `raws/_log.md` `revise` 条目。
  4. **`raws/` 字段与行尾规范**：frontmatter 统一 `status: active-raw`、`updated_at: YYYY-MM-DD`；`wiki_lint.py` 的 `extract_doc_as_of()` 优先级改为 `("updated_at", "updated", "captured_at", "date")` 并在 `load_raw_registry()` 校 ISO 日期（仅校 `bullet_as_of >= raw_captured_date`，不强绑无关条目）；`raws/_log.md` 扩动词为 `ingest|revise|compile|lint`；`.gitattributes` 扩 `raws/*.md text eol=lf`（保留 CRLF 检测自测）。
  5. **严格拒旧契约（`strict legacy log errors`）**：`board_check` 在未围栏全文本硬扫 `^#{2,4}\s*3\.[12]\b`（第 3 章定位器限 H1/H2），收紧 `item_lvls = {sec_lvl + 1}`，拦截无 `###` 时的独立 `#### <ID>` 及混排 `#### <ID>`（含 PBI 形态或后续字段），并在 `PBI_HEADING_RE` 前硬拒无编号残余小标题（`Current items` / `Current PBIs` / `Done and closed` / `Archived items` / `当前的 PBI` / `已完成与已关闭`），均给出迁移至 `product-backlog-template.md` 的清晰提示；保留合法卡片内不含字段的 `####` 子注与代码围栏放行；同步更新 `fixtures/acme`（H1→H2）、`fixtures/blank`、`check_dsh.mjs` 与 `driver.py` 内联夹具。
  6. **零 `3.1` grep 豁免表与版本号**：豁免范围冻结为 `CHANGELOG.md`、`raws/_log.md`、`ATTRIBUTION.md` 许可证版本号、Wiki `(was ... until YYYY-MM-DD)` / `; was ... until YYYY-MM-DD` 退场注记、校验器报错文本与负例自测、活跃 `SprintBacklog.md` 及本仓 `ProductBacklog.md` 中 `PBI-136` 卡片自身叙述；**插件版本号保持 `0.9.3` 不动**（内容与改号分离），`CHANGELOG.md` 与所有 `sprint-*` tags 保持 `0 B` diff。
- **冻结 `## 5. Test` 通过线（确定性校验 + 红灯变异 + 独立盲审与 Stakeholder）**：
  - **12 条确定性命令全绿**：
    1. `python -X utf8 -I scripts/wiki_lint.py check --repo-root .`（22 节点 + `_index.md` 均 `<= 6,144 B` 纯 LF，`SKILL.md < 7,200 cp`，0 错）
    2. `python -X utf8 -I scripts/wiki_lint.py --selftest`（`> 73` 例全绿）
    3. `python -X utf8 -I scripts/board_check/check.py selftest`（`> 158` 例全绿）
    4. `python -X utf8 -I scripts/board_check/check.py check --project . --page "<temp>/ScrumBoard.html" --template plugins/ideo-scrum/board/scrum-board-template.html --render`（`ok: true`，0 错 0 警）
    5. `python -X utf8 -I scripts/check_docs.py` & `python -X utf8 -I scripts/check_docs.py --selftest`
    6. `python -X utf8 -I scripts/stranger_test/driver.py selftest`
    7. `node --test scripts/check_dsh.mjs`（`13/13`）
    8. `npm pack --dry-run --json --ignore-scripts`（0 `raws/`，0 `scrum/`）
    9. `claude plugin validate --strict plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`（三端全过）
    10. 全仓 grep 豁免外零 `3.1`/`§3.1` 残留、L0 主插件零 `wiki` 反向耦合、版本号 `0.9.3` 与 `CHANGELOG.md` 零改动、零凭据／私路径泄露。
  - **7 组新增红灯变异自测**（Dev 在 `## 4. Increment` 落地，SM 在 `## 5. Test` 独立核验）：
    1. `board_check #1`：退休日 `### 3.1 Current items` / `### 3.1 当前的 PBI`（含／不含外层 `## 3.`）与 `## 3.1` 均 `ok == False` 并报迁移指引；
    2. `board_check #2`：独立 `#### PBI-1:` 与混排 `### PBI-1` 后跟 `#### PBI-2` + 字段均 `ok == False`；合法卡片内不含字段的 `#### Sub-note inside Refinement` `ok == True`；
    3. `board_check #3`：`## 3.` 下直挂 `### Current items` / `### Done and closed` / `### 当前的 PBI` `ok == False`；直挂旧 7 列表报 `legacy table format`；
    4. `board_check #4`：代码围栏内 `### 3.1` / `#### PBI-99` `ok == True` 且 0 警；H2→H3 多分隔符与 H1→H2（`acme`）全绿；
    5. `wiki_lint #5`：L0 模板变异（重引 `### 3.1`、退回 `#### <ID>:`、直挂 7 列表、删任一 5 字段）均失败；
    6. `wiki_lint #6`：Wiki 活跃正文／Mermaid 注入 `§3.1`/`### 3.1`/`3.1 PBIs`/`#### <ID>:` 失败；`(was ... until YYYY-MM-DD)` / `; was ... until YYYY-MM-DD` 内放行；
    7. `wiki_lint #7`：`raws/` 就地编辑 `status: active-raw` + `updated_at` 通过且 `prepare_corpus()` 取新日期；删／改被引 `### 1.1` 时 `verify_source_token()` 失败；`status: immutable-raw` 或 `draft` 失败；`raws/_log.md` 接受 `revise` 且拒非法动词／时间戳。
  - **独立定性核验（`## 5. Test` 由 SM 派发）**：全新零偏置只读 diff 盲审 + 独立只读 `veteran-user` Stakeholder 审阅模板与 `raws/` 顺手度；所有 `§1.2` 风险问题逐条填清证据结论。

Gate (What → How): 2026-12-22T13:00:00+08:00 — SM 依 PO 全权授权复读 §1.1 Sprint Goal 后签发进入 How（规划期仅改本 SprintBacklog.md，源码、文档与 ProductBacklog.md 保持 0 B diff）

## 3. How

> `§2.2` 六项口径已定且路径清晰，无需额外 `Ideate`；施工严格分产品提交与 `scrum/` 日志提交，逐文件 `git add`，不碰 `CHANGELOG.md`、版本号 `0.9.3` 与 `sprint-*` tags。

| Slice | Actionable Plan |
| --- | --- |
| ✓ (PBI-137) 松绑 `raws/` 规约与 `wiki_lint.py` | 同步修订 `raws/README.md`、`raws/_schema.md`、`AGENTS.md:11,49`、`scrum/ProductBacklog.md:118` 与 `.gitattributes`（扩 `raws/*.md text eol=lf`），将 `raws/01..11` frontmatter 迁为 `status: active-raw`。更新 `wiki_lint.py` 的 `load_raw_registry()`、`extract_doc_as_of()` 与 `prepare_corpus()` tier 标签并补红灯自测 `#7`（先红后绿）。 |
| ✓ (PBI-136) L0 模板与 `board_check` 扁平化重构 | 删除 `product-backlog-template.md` 的 `### 3.1` 并将卡片升为 `### <ID>: <Title>`，同步 `sprint-map.md:12,24`。收紧 `scripts/board_check/check.py`（未围栏全文前扫 `3.1`/`3.2`、限 H1/H2 定位第 3 章、`item_lvls = {sec_lvl + 1}`、硬拒无编号残余小标题与混排漏升 `####`、保合法 `####` 子注），同步 `fixtures/acme`（H1→H2 与 `:2021,2451`）、`fixtures/blank`、`check_dsh.mjs:911-947`、`driver.py:1080` 并补红灯自测 `#1–#4`（`> 158` 例）。 |
| ✓ (PBI-136) `wiki_lint.py` 新契约与 `raws/` 就地清理 | 收紧 `check_raw10_contract()` 与 `retired_checks`（模板禁 `3.1`/`#### <ID>`、Wiki 活跃正文与 Mermaid 禁独立 `§3.1`/`3.1 PBIs`/`#### <ID>`、保 `was` 从句放行、`prepare_corpus:1499` 改 `1-3`）并补红灯自测 `#5–#6`（`> 73` 例）。按 `PBI-137` 就地修订 `raws/10,11,03,06,07`（8 处 `§3.1`）与 `raws/01:63`（`7 列 PBI`），保留所有被引用节号并追加 `raws/_log.md` `revise` 条目。 |
| ✓ (PBI-136, PBI-137) 伴生 Wiki 控盘同步 | 同步 `SKILL.md`、`_index.md`、`product-log.md`、`board-extraction.md`、`stateless-board.md`、`scrum-workspace.md`、`terms-and-templates.md`、`sprint-close-and-retro.md`、`sprint-setup-and-splitting.md` 及 `dual-host-architecture.md`，全员保持 `<= 6,144 B` 纯 LF（`SKILL.md < 7,200 cp`）。不新增 `RAW-12` 溯源开销，且误报文件（`delegation-and-authority.md`、`commitments-and-dod.md`、`independent-test.md`、`ATTRIBUTION.md:46,57`）保持 `0 B`。 |
| ✓ (PBI-136) 中英文档与本仓 `ProductBacklog.md` 切换 | 同步 `README.md`、`README.zh-CN.md`、`docs/glossary.md`、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`，并原子扁平化 `scrum/ProductBacklog.md` 第 3 章（`## 3` 直挂 `### PBI-...`、同步 `:116,122`）。不触碰 `PBI-136` 卡片自述、`CHANGELOG.md` 与 `0.9.3` 版本号。 |
| ✓ (PBI-136, PBI-137) 全量校验与 `## 4` 停手 | 串行跑齐 `§2.2` 12 条确定性命令（临时目录生成并 `--render` 验 `ScrumBoard.html`、豁免外零 `3.1` grep、三端 `plugin validate --strict` 与 `npm pack --dry-run`）。将变更清单、校验证据与 PO 授权留痕写入 `## 4. Increment`，保持 `Gate (Increment → Test): Pending` 与 `## 5. Test` 空白停手。 |

- **贴顶伴生 Wiki 节点字节控盘策略（目标全员 `<= 6,144 B` 纯 LF，严禁电报式丢规则）**：
  - `dual-host-architecture.md`（6,142 B，余 **2 B**）：L17 删 `immutable `（`-10 B` → `6,132 B`），以中性描述替代而不加 `(was ...)`。
  - `_index.md`（6,126 B，余 **18 B**）：L24 `chunked §3.1 cards` → `chunked PBI cards`（`-1 B`），L26 `chunked §3.1` → `chunked PBIs`（`0 B`），净余 `19 B`。
  - `product-log.md`（6,121 B，余 **23 B**）：9 处 `§3.1`/`3.1`/`#### <ID>` 分别改 `## 3`/`PBI`/`### <ID>`（约 `-12 B` → `~35 B` 余量），L39 合并 `; was §3.1/#### until 2026-12-22` 并先删同段冗余介词保规则完整，落盘后实测字节并验证 `TEMPORAL_WAS_CLAUSE_RE` 放行。
  - `sprint-setup-and-splitting.md`（6,112 B，余 **32 B**）：L18 `§3.1` → `## 3`（`-1 B` → `33 B` 余量）。
  - `terms-and-templates.md`（6,109 B，余 **35 B**）：L15 `chunked §3.1 cards` → `chunked PBI cards`（`-1 B` → `36 B` 余量）。
  - `sprint-close-and-retro.md`（6,101 B，余 **43 B**）：L28 `delete done §3.1 cards` → `delete done cards`（`-5 B` → `48 B` 余量）。
  - 其余 4 篇余量充裕（`board-extraction.md` 201 B、`scrum-workspace.md` 311 B、`stateless-board.md` 740 B、`SKILL.md` 2,065 B）。
- **需在 `Gate (How → Increment)` 前拍板的 3 个微决策（均附默认方案）**：
  1. `updated_at` 覆盖范围与格式：仅给本轮就地修订了正文的 `raws/01,03,06,07,10,11` 写 `updated_at: 2026-12-22`（仅翻 `status` 的 `02,04,05,08,09` 不虚标）；`load_raw_registry()` 默认校验 `YYYY-MM-DD`（兼容 `+08:00` 时间戳）并拒非法格式。
  2. `raws/_log.md` 标题校验严格度：现行 `wiki_lint.py:565-571` 仅查“至少 1 条合法”，默认改为**逐条校验 `_log.md` 全部 `^## ` 标题**（接纳 `ingest|revise|compile|lint`），先核实既有历史标题全合规后启用，以兑现红灯 `#7`“拒非法动词／时间戳”。
  3. `bullet_as_of` 与 `raws/` 关系：默认只增校 `bullet_as_of >= raw_captured_date`（防早于创建日的错标，不强绑无关旧条目跟随 `updated_at` 刷日期）。

Gate (How → Increment): 2026-12-22T13:03:00+08:00 — SM 依 PO 全权授权复读 §1.1 Sprint Goal 后签发进入 Increment，批准全部 3 项微决策默认方案（仅改正文文件标 updated_at / 逐条校 _log.md 全部 ^## 标题 / 仅增校 bullet_as_of >= raw_captured_date）。Git 边界：仅允许在当前工作树分支 `claude/sprint-42-flatten-pbi-and-raws-ac0b57` 内逐文件 `git add` 并本地提交（产品改动与 `scrum/` 日志改动分提交，禁提交 gitignored `scrum/ScrumBoard.html`）；严禁触碰主工作区 `main`、`CHANGELOG.md`、版本号 `0.9.3` 及任意 `sprint-*` tag；严禁 `merge` / `tag` / `push` / 删活跃冲刺夹；完工后勾选 `## 3. How` 首列 `✓ `、写 `## 4. Increment` 并在 `Gate (Increment → Test): Pending` 与空白 `## 5. Test` 前硬止汇报。

## 4. Increment

- **PO 全权授权留痕（`master-full-delegate`）**：PO 于 `2026-12-22` 书面原话授权 SM 全权推进本冲刺至 Review 与 Retro 之前——「这次冲刺我全权授权给你。你来做就好。最后到 review 和 retro 之前向我报告。」授权覆盖本冲刺阶段门禁（`Why → What`、`What → How`、`How → Increment`、`Increment → Test`）、按规同步修订 `AGENTS.md`（`:11,49`）与独立 `## 5. Test`；硬止边界：`Gate (Test → Close)` 保持 `Pending`，绝不合入 `main`、绝不删活跃冲刺夹、绝不打 tag、绝不 `git push`、绝不改版本号 `0.9.3`，完成 `## 5. Test` 后向 PO 报告进入 Review 与 Retro。
- **施工提交序列（产品提交与 `scrum/` 日志提交分离，逐文件 `git add`）**：
  - `1b0ef71`（产品 / `PBI-137`）：松绑 `raws/` 不可变限制为 `status: active-raw`（`raws/README.md`、`raws/_schema.md`、`AGENTS.md:11,49`、`.gitattributes` 扩 `raws/*.md text eol=lf`、`raws/01..11` 翻 `status`），更新 `scripts/wiki_lint.py`（`load_raw_registry` 校 `active-raw` + ISO 日期 + 逐条校 `_log.md` 全部 `^## ` 标题接纳 `ingest|revise|compile|lint`、`extract_doc_as_of` 优先 `updated_at`、`bullet_as_of >= raw_captured_date`、`tier: L1-PRIMARY-RAW`、红灯自测 `#7` 73→80 例）。
  - `6ca0427`（产品 / `PBI-136`）：扁平化 `plugins/ideo-scrum/template/product-backlog-template.md` 与 `sprint-map.md:12,24`；收紧 `scripts/board_check/check.py`（未围栏全文前扫 `3.1`/`3.2`、限 H1/H2 定位第 3 章、删 `:835` H4 回退改为 `item_lvl = sec_lvl + 1`、硬拒无编号残余小标题与混排漏升 `####`、保合法 `####` 子注）；同步 `fixtures/acme`（H1→H2 与 `:2021,2451`）、`fixtures/blank`、`check_dsh.mjs` 与 `driver.py:1080`，补红灯 `#1–#4`（158→168 例）。
  - `0c6857c`（产品 / `PBI-136`）：收紧 `scripts/wiki_lint.py` `check_raw10_contract()` / `retired_checks`（模板禁 `3.1`/`#### <ID>`、Wiki 正文与 Mermaid 禁独立 `§3.1`/`3.1 PBIs`/`#### <ID>`、保 `was` 从句放行、`prepare_corpus:1499` 改 `1-3`）并补红灯 `#5–#6`（80→87 例）；就地修订 `raws/{01,03,06,07,10,11}`（标 `updated_at: "2026-12-22"`，清 8 处 `§3.1` 与 `01:63` `7 列 PBI`，保全部被引节号）、`raws/README.md:27`、`raws/_schema.md:68` 并追加 `raws/_log.md` `revise` 条目（先红捕获 9 篇未迁 Wiki）。
  - `ed86916`（产品 / `PBI-136, PBI-137`）：同步 10 篇伴生 Wiki（均纯 LF `<= 6,144 B`）：`SKILL.md` 4,080 B（4,079 cp）/ `_index.md` 6,122 B（余 22 B）/ `dual-host-architecture.md` 6,143 B（余 1 B）/ `product-log.md` 6,126 B（余 18 B）/ `board-extraction.md` 6,029 B（余 115 B）/ `stateless-board.md` 5,396 B（余 748 B）/ `scrum-workspace.md` 5,829 B（余 315 B）/ `terms-and-templates.md` 6,108 B（余 36 B）/ `sprint-close-and-retro.md` 6,093 B（余 51 B）/ `sprint-setup-and-splitting.md` 6,111 B（余 33 B）；红→绿 `wiki_lint check` 0 错。
  - `87a3960`（产品 / `PBI-136`）：同步 `README.md`、`README.zh-CN.md`、`docs/glossary.md`、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`。
  - `0f1ad09`（`scrum/` 日志 / `PBI-136, PBI-137`）：扁平化 `scrum/ProductBacklog.md` 第 3 章（删 `### 3.1 当前的 PBI`、9 张卡片 `####`→`###`、更新 `:116,118,122`），未动其他卡片状态／正文与 `PBI-136` 自述。
  - `c2c8fa2`（产品 / `PBI-136`）：清理 `scripts/check_dsh.mjs:911` 注释中的旧 `3.1/3.2` 字样并重跑 `check_dsh.mjs`（13/13 过）。
- **施工期自检输出摘要（非 `## 5. Test` 正式门禁；串行跑齐 `§2.2` 12 条命令）**：
  - `wiki_lint.py check --repo-root .`：`ok: true`，`topic_nodes: 22`，`oversized: 0`，`errors: []`（且先红验过 9 篇旧 `§3.1` 节点均被拦）。
  - `wiki_lint.py --selftest`：`PASSED`，`cases_verified: 87`（含红灯 `#5–#7`）。
  - `board_check/check.py selftest`：`ok`，`cases: 168`，`failures: []`（含红灯 `#1–#4` 与围栏免疫）。
  - 临时目录 `ScrumBoard.html` `--render`：`ok: true`，`errors: []`，`warnings: []`，`pbi: 9, nodes: 1, ideo_pills: 1, cards: 3, fail: false`（跑完已删临时目录）。
  - `check_docs.py`：`230` 链 `0` 错；`--selftest`：`ok`，`19` 例。
  - `stranger_test/driver.py selftest`：`ok`，`0` 败。
  - `node --test scripts/check_dsh.mjs`：`13/13` 过（`c2c8fa2` 后复跑仍 `13/13` 过）。
  - `npm pack --dry-run --json --ignore-scripts`：`108` 文件，`bad_raws_or_scrum: []`。
  - `claude plugin validate --strict`（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）：三端全过。
  - 边界与红线核验：`9338b21..HEAD` 对禁碰集合（`CHANGELOG.md`、`delegation-and-authority.md`、`commitments-and-dod.md`、`independent-test.md`、`ATTRIBUTION.md`、三份清单与 `package.json`）`0 B` diff；版本号均为 `0.9.3`；L0 主插件对 `raws/`/`wiki` 零反向引用；豁免表外全仓 `(?<!\d)3\.1(?!\d)|§3\.1` 命中 `0`（注：`driver.py:298` 为 `Python before 3.12`）；24 份 Wiki 文件全 `<= 6,144 B` 纯 LF、`SKILL.md` `4,079 cp < 7,200 cp`；14 份 `raws/*.md` 全纯 LF 且 11 份全 `active-raw`；新增行无凭据／真实私路径泄露（仅 `raws/_schema.md:68` 原有隐私规约举例 `C:\Users\`）。
- **硬停手说明**：未运行 `Test` 子代理，未执行 `merge` / `tag` / `push`，保持 `Gate (Increment → Test): Pending` 与 `## 5. Test` 完全空白。
- **定向返工记录（`bounded Test remediation`，提交 `5cb9a30`；保留 SM 已签 `Gate (Increment → Test)` 与空白 `## 5. Test`）**：
  - **R1**：`raws/_schema.md:24` 写明 `supersedes_or_tensions` 显式覆盖始终高于 `updated_at` 且仅作字面清理的历史文件不刷 `updated_at`；移除了 `raws/{01,03,06,07}-*.md` 的 `updated_at`（保正文清理与 `status: active-raw`），仅 `raws/{10,11}-*.md` 保留 `updated_at: "2026-12-22"`。
  - **R2**：8 篇改动 Wiki 节点 frontmatter `updated` 均同步 `"2026-12-22"`，`product-log.md:39`、`board-extraction.md:16,29`、`dual-host-architecture.md:17` 条目 `as-of` 同步 `2026-12-22`（全员 `<= 6,144 B` 纯 LF：`dual-host-architecture.md` `6,143 B`、`product-log.md` `6,126 B`、`board-extraction.md` `6,072 B`）；`wiki_lint.py` 增校 `tail as-of >= until_date` 与 `frontmatter.updated >= max(body as-of)`（补 2 条红灯自测）；更新 `raws/_log.md:3` 补入 `revise`、`.gitattributes:7` 注释改 `raws/*.md`，并追加本次 `compile` + `lint` 留痕。
  - **R3**：`scripts/board_check/check.py` 四处迁移报错改用自足表述 `ideo-scrum's product-backlog-template.md`（`:824-827` 改为不写死 H2/H3 的升一级提示）；`LEGACY_SUBSEC_HEADING_RE` 增补 `当前条目`、`现有条目`；引入 `in_refinement` / `in_refinement_subnote` 修复合法 `Refinement` 内 `#### 1：备选路线`、`#### FB-014：` 与非粗体 `- 位置：` 误杀（仍硬拒 `#### PBI-2`、粗体 `Status/状态` 或 `>=2` 粗体字段）；`check_page()` 在 `format_errors` 非空时短路 `check_data()` 消除 `"the log lists []"` 噪音；`board-extraction.md:29` 补写具体迁移步骤（删 `3.1`／孤立子标题、升 `####`→`###`、保 `Refinement` `####` 子注）。
  - **R4**：`wiki_lint.py:771`（Mermaid）增补 `#{2,4}\s*3\.1\b|####\s*(?:<ID>|[A-Za-z]+-\d+)\s*:`，`:1014`（`retired_checks`）增补 `\b3\.1\s+(?:PBIs?|Current\s+items|当前的\s*PBI)\b|####\s*(?:<ID>|[A-Za-z]+-\d+)\s*:` 并补 5 条红灯自测（保 `was` 从句放行）。
  - **返工后全量串行复验全绿**：`wiki_lint check`（22 节点，`oversized: 0`，`errors: []`）、`wiki_lint --selftest`（`94` 例，87→94）、`board_check selftest`（`174` 例，168→174）、临时 `ScrumBoard.html --render`（`ok: true`，0 错 0 警，`pbi: 9, cards: 3`）、`check_docs.py`（`230` 链 0 错 / `--selftest` `19` 例）、`driver.py selftest`（`ok`）、`check_dsh.mjs`（`13/13`）、`npm pack --dry-run`（`108` 文件，0 `raws/` / 0 `scrum/`）、`claude plugin validate --strict`（`3/3`）；豁免外 `(?<!\d)3\.1(?!\d)|§3\.1` 命中 `0`；24 份 Wiki `<= 6,144 B` 纯 LF、`SKILL.md` `4,079 cp`；14 份 `raws/*.md` 纯 LF 且 11 份全 `active-raw`。

Gate (Increment → Test): 2026-12-22T13:16:00+08:00 — SM 依 PO 全权授权复读 §1.1 Sprint Goal 并核验工作树干净、禁碰集合 0 B diff 与空白 ## 5. Test 后签发进入独立 Test（冻结基线 `4fdfb86`）

## 5. Test

> 独立验证由 SM（非施工方）在冻结基线 `4fdfb86` 上启动四路并行检验（SM 确定性套件 + `opus` 零偏置 diff 盲审 + `veteran-user` / `first-time-user` 两路只读 Stakeholder），并将一手核实的 4 组缺陷收拢为单次白名单返工（`R1–R4`，产品提交 `5cb9a30` + 日志提交 `8f2f78d`）；以下全部确定性证据均由 SM 在返工后冻结提交 `8f2f78d` 上独立重跑并逐行审阅 diff 验证通过（未改动源码或禁碰集合）。

### 5.1 Output Done 与确定性验证台账（基线 `4fdfb86` → 复验基线 `8f2f78d`）

| 护栏 / 验证项 | 结论 | 独立实测证据（基线 `8f2f78d`） |
| --- | --- | --- |
| **Output Done：源文忠实与授权合规** | 通过 | `e67c541..8f2f78d` 对 `ATTRIBUTION.md`、第三方原典摘录（`scrum-guide-2020.md`、`scrum-guide-expansion-pack-2026.1.md`、d.school `modes/` 与 38 篇 Bootleg）均保持 `0 B` diff；仅同步 L0 模板 `product-backlog-template.md` 与 MIT 原创 `sprint-map.md`。 |
| **Output Done：自足、无死链与旧值** | 通过 | `check_docs.py` `230` 链 `0` 错（`--selftest` `19` 例全绿）；L0 主插件对 `ideo-scrum-wiki`/`skills/wiki`/`raws/` 反向引用 `0` 命中；`board_check` 四处迁移报错改自足表述 `ideo-scrum's product-backlog-template.md`；豁免表外全仓 `(?<!\d)3\.1(?!\d)|§3\.1` 仅剩 5 处且全在冻结豁免内（Wiki `was ... until 2026-12-22` 2 处 + `ProductBacklog.md` `PBI-136` 自述 3 处）。 |
| **Output Done：双端共正文且校验通过** | 通过 | `node --test scripts/check_dsh.mjs` `13/13` 通过；`claude plugin validate --strict` 三端（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）全过；`npm pack --dry-run --json --ignore-scripts` `108` 文件，`bad_raws_or_scrum: []`；`stranger_test/driver.py selftest` `ok`。 |
| **Output Done：日志看板同步、零泄密** | 通过 | 临时目录渲染 `ScrumBoard.html` 并执行 `board_check check --render` 返回 `ok: true, errors: [], warnings: [], pbi: 9, nodes: 1, ideo_pills: 1, cards: 3, fail: false`；版本号全链（双 `plugin.json`、`package.json`、中英 `README*.md`）守住 `0.9.3`，`CHANGELOG.md` 与全部禁碰集合 `0 B` diff；新增行凭据／私路径／邮箱扫描 `0` 命中。 |
| **`wiki_lint` 全检与红灯自测（`PBI-136`/`137`）** | 通过 | `wiki_lint.py check --repo-root .`：`ok: true`、`topic_nodes: 22`、`has_raw08..11: true`、`oversized: 0`、`errors: []`；24 份 Wiki 文件全 `<= 6,144 B` 纯 LF（最紧 `dual-host-architecture.md` `6,143 B` 余 `1 B`，`product-log.md` `6,126 B` 余 `18 B`，`board-extraction.md` `6,072 B` 余 `72 B`），`SKILL.md` `4,079 cp < 7,200 cp`；`--selftest` `PASSED` **`94`** 例（基线 71 → 87 → 94，含 R2 日期逆序与 R4 Mermaid/正文 `3.1`/`#### <ID>:` 7 条新增红灯）。 |
| **`raws/` 松绑与时间优先级核验（R1）** | 通过 | 14 份 `raws/*.md` 全纯 LF，`01..11` 全 `status: active-raw`；仅 `raws/{10,11}` 设 `updated_at: "2026-12-22"`；实跑 `wiki_lint.py prepare-corpus` 确认 batch-01 头：`RAW-01..08` 均 `as-of: 2026-12-12`、`RAW-09` `2026-12-13`、`RAW-10..11` `2026-12-22`，彻底消除历史清理文件时间倒挂风险；`raws/_log.md` 已补 `revise` 契约并留痕 `revise`/`compile`/`lint`。 |
| **`board_check` 严格拒旧与真实下游试跑（R3）** | 通过 | `board_check/check.py selftest`：`ok`、**`174`** 例（基线 158 → 168 → 174）、`failures: []`；覆盖 `3.1`/`3.2`、中英无编号残余子标题（含 `当前条目`/`现有条目`）、独立与混排 `####` 卡片、`Refinement` 内合法 `####` 子注与非粗体 `- 位置：`、围栏免疫及 `format_errors` 短路消除 `"the log lists []"` 噪音。另对 3 个真实下游中文产品日志只读试跑：迁移前均只报 1 条清晰自足迁移错（0 噪音），内存模拟按提示迁移后分别解析出 `10 / 2 / 11` 张卡片且全部 `0` 错（真含 `Refinement` 内 `####` 子注零误杀）。 |
| **定向返工 `R1–R4` 审阅与零改动承继项** | 通过 | SM 逐行审阅 `4fdfb86..8f2f78d`（18 文件 `+240/-39`）：`R1–R4` 全部闭环且无白名单外改动；`plugins/ideo-scrum/`、`docs/`、`README*.md`、`AGENTS.md`、`scrum/ProductBacklog.md` 在 `4fdfb86..8f2f78d` 间 `0 B` diff，初轮 `4fdfb86` 通过项全部有效承继。 |

### 5.2 Outcome Done 与独立审阅／Stakeholder 反馈台账

- **Outcome Done 信号对照**（与 Output Done 分账，长周期信号诚实标注未观察、不阻塞 Test）：
  - `角色守规约、少靠口述`：**局部近端信号已观察，跨多冲刺长周期 `Not yet observed`** — 伴生 Wiki 22 节点、`AGENTS.md`、`raws/_schema.md` 及双校验脚本已同步扁平结构与 `active-raw` 规约，实际长程少口述效果待后续冲刺日常使用验证。
  - `压缩重开与换端可续接`：**机制链路通过，跨多会话长周期 `Not yet observed`** — `check_dsh.mjs` `13/13` 与 `claude plugin validate --strict` `3/3` 验证双端正文、单块 `SKILL.md` 及 hook 注入无退化。
  - `IDEO 先发散、助拍板`：**Not applicable（本冲刺为路径清晰的规约收口冲刺，未触发额外 IDEO 阶段）**。
  - `凭公开文档可走通首冲刺`：**静态体验通过（`0` 阻塞），真用户冷启动 `Not yet observed`** — `first-time-user` 独立审阅公开入口文档无结构断层或新旧术语冲突。
- **三路独立定性审阅与处置台账（初轮基线 `4fdfb86`，缺陷均于 `5cb9a30`/`8f2f78d` 复验闭环）**：
  1. **`opus` 零偏置只读 diff 盲审**（Verdict: `PASS WITH NOTES` — `0` Blocker / `3` Major / `2` Minor）：
     - 采纳闭环：`M-1`（`wiki_lint.py` Mermaid 与活跃正文漏拦截 `#{2,4}\s*3\.1`、`3.1 Current items/当前的 PBI`、`#### <ID>:`）→ **R4 已修并补 5 条红灯自测**；`N-2`（`raws/_log.md:3` 缺 `revise`、`.gitattributes:7` 注释仍写 schema/log）→ **R2 已修**。
     - 记录留观：其余措辞细节无正确性或契约缺陷，不阻塞交付。
  2. **`veteran-user` 独立只读 Stakeholder**（`3` 阻塞 + `2` 重要改进 + `2` 远期演进建议）：
     - 采纳闭环：阻塞 #1（`raws/{01,03,06,07}` 刷 `updated_at` 致 `prepare-corpus` 覆盖 `RAW-08/09/11`）→ **R1 已修并实跑 `prepare-corpus` 验证**；阻塞 #2（8 篇改动 Wiki `updated` 滞后、部分条目 `as-of` 早于同句 `until 2026-12-22`、`_log.md` 缺 `compile`/`lint`）→ **R2 已修并写入 `wiki_lint` 机械防线（+2 红灯自测）**；阻塞 #3 + 改进 #1/#2（迁移报错引用下游不存在的源码路径、硬编码 H2/H3、漏中文常见子标题 `当前条目`/`现有条目`、误杀真实 `Refinement` 内 `####` 与非粗体 `- 位置：`、次生 `"the log lists []"` 噪音及 `board-extraction.md` 迁移步缺漏）→ **R3 已修并用 3 个真实下游产品日志实测 0 误杀**。
     - 转 Review/Retro 候选 PBI（不阻塞本冲刺）：① 将 `raws/08..11` 补丁式原料按主题并回 `01..07`（或留作独立新 PBI，本冲刺已冻结不合并）；② 为最紧节点（`dual-host-architecture.md` 余 `1 B`、`independent-test.md` 余 `5 B`）预留 `6,144 B` 呼吸空间。
  3. **`first-time-user` 独立只读 Stakeholder**（`0` 阻塞 / `4` 非回归润色建议）：
     - 处置：确认公开 README / `quick-start` / `glossary` / 模板对新手无阻断；4 条非回归可读性建议（README 首提 `raws/` 补一句面向贡献者的说明、`quick-start` 第 2 步直链模板、首次出现缩写 `HMW`/`AC`/`project memory` 展开、`scrum-kernel/SKILL.md:103` `comments` 措辞对齐零注释模板）留作 Review 候选后续打磨项。

### 5.3 `§1.2` 风险与验证问题逐条结论

| §1.2 风险 | 验证结论 | 对应证据（基线 `8f2f78d`） |
| --- | --- | --- |
| 删除 `### 3.1` 后校验器对漏改 `####` 卡片或残余英文小标题静默放行／误吞 | **Yes**（全部拦清且合法子注与围栏全放行） | `board_check selftest` `174` 例全绿（含 `3.1`/`3.2`、中英 5 类无编号残余小标题、独立/混排 `####` 卡片、`Refinement` 内 `####` 子注与围栏免疫）；3 份真实下游产品日志只读实测：迁移前各报 1 条清晰自足迁移错且 0 噪音，模拟迁移后 `10/2/11` 卡全过 0 误杀。 |
| 贴顶伴生 Wiki 节点同步后突破 `6,144 B` 硬上限 | **Yes**（全员合规） | 24 份 Wiki 文件全部 `<= 6,144 B` 纯 LF（最紧 `dual-host-architecture.md` `6,143 B`、`product-log.md` `6,126 B`、`board-extraction.md` `6,072 B`），`SKILL.md` `4,079 cp < 7,200 cp`，`wiki_lint check` `oversized: 0`、`errors: []`。 |
| 松绑 `raws/` 不可变后溯源日期失真或误删被引节号致静默断链 | **Yes**（优先级正确且断链即 fail-closed） | `prepare-corpus` 实测 `RAW-01..08` 保持 `2026-12-12`、`RAW-09` `2026-12-13`、`RAW-10..11` `2026-12-22`；`wiki_lint --selftest` `94` 例验证 `active-raw`、`updated_at` 优先、`_log.md` `revise`、删改被引节号 fail-closed、非法 `status` fail-closed 及 Wiki `as-of`/`updated` 日期防倒流。 |
| 全仓旧 `3.1` 口径同步不全或越界改动版本号与历史记录 | **Yes**（零越界、零未豁免残留） | 冻结豁免表外全仓 `3.1`/`§3.1` 残留 `0`；插件版本号保持 `0.9.3`；`CHANGELOG.md`、`ATTRIBUTION.md`、三份清单、`package.json` 与既有 `sprint-*` tags 均 `0 B` diff。 |

Gate (Test → Close): 2026-12-22T13:50:21+08:00 — PO 确认「进 Review & Retro」，签发进入 Sprint 42 Review 与 Retrospective（待 PO 拍板候选后续 PBI 与 Retro 记忆后执行收官合入）
