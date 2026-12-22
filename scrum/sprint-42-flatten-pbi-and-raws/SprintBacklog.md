# Sprint Backlog — Sprint 42 (flatten-pbi-and-raws)

> Started: 2026-12-22 | Branch: claude/sprint-42-flatten-pbi-and-raws-ac0b57 | PO: SeaPawn | SM: Master (PO full-delegated before Review & Retro) | Dev: Developer (Claude Code)
> Now: SM 已落盘 Why + What 并依 PO 全权授权签发至 Gate (What → How)，等待 Developer 起草 ## 3. How
> Waiting for PO: None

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

| Slice | Actionable Plan |
| --- | --- |

Gate (How → Increment): Pending

## 4. Increment

- **PO 全权授权留痕（`master-full-delegate`）**：PO 于 `2026-12-22` 书面原话授权 SM 全权推进本冲刺至 Review 与 Retro 之前——「这次冲刺我全权授权给你。你来做就好。最后到 review 和 retro 之前向我报告。」授权覆盖本冲刺阶段门禁（`Why → What`、`What → How`、`How → Increment`、`Increment → Test`）、按规同步修订 `AGENTS.md`（`:11,49`）与独立 `## 5. Test`；硬止边界：`Gate (Test → Close)` 保持 `Pending`，绝不合入 `main`、绝不删活跃冲刺夹、绝不打 tag、绝不 `git push`、绝不改版本号 `0.9.3`，完成 `## 5. Test` 后向 PO 报告进入 Review 与 Retro。

Gate (Increment → Test): Pending

## 5. Test

Gate (Test → Close): Pending
