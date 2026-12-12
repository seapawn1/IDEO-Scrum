# Sprint Backlog — Sprint 39 (template-role-polish)（已归档）

> Started: 2026-12-13 | Closed: 2026-12-13 | Branch: claude/ecstatic-rhodes-2bebab（已 `--no-ff` 合入 `main` @ `fc11d61`） | PO: SeaPawn | SM: Master (main) | Dev: Sprint 39 Developer
> Status: 已收官归档（`PBI-128` 完成，随后单独提交发版 `v0.9.1`，tag `sprint-39-template-role-polish`）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 模板角色轻打磨与新规首跑闭环：让冲刺计划切片结构清晰却不回流重型任务表、角色薄核身份与授权边界直白无歧义，并在真实小冲刺里走通新版五道门禁、伴生 Wiki 检索与原料增量编译闭环——照着就能在日常小改中一眼看清切片与职责、顺畅检索规约并稳妥演进知识库。 |
| --- | --- |

### 1.2 Risk & Fear Questions（收官回标）

| 风险 | 验证问题 | 收官回标 |
| --- | --- | --- |
| How 两列表滑回任务清单或与旧规冲突 | 模板与经 `RAW-09` 增量编译后的伴生 Wiki 是否明确 `## 3. How` 仅留两列无状态切片计划、进度归 `## 4. Increment`，且消除了「禁表」旧口径冲突与看板/校验脚本解析异常？ | **是** |
| 角色薄核补注伤及原典或模糊默认边界 | 改动后的角色薄核是否完整保留原 SGEP/SG2020 段落、保持主插件零反向引用伴生 Wiki，且未放宽 Supporter 零决策底线与 Master 未获授权时的默认边界？ | **是** |
| 入口精简未解截断反致丢失完整节点目录 | （*v0.9.0 首跑一手观察*）瘦身 `SKILL.md` 为原生入口指向 `_index.md` 后，实测加载 `ideo-scrum-wiki:wiki` 与读取 `_index.md` 是否均单次完整不截断（`<= 6,144 B` / DSH 单分片 `< 7,200 cp`），且通过双端预算与 `wiki_lint`？ | **是** |
| 小冲刺图省事跳过新 5-Gate 与增量编译 | 本期是否完整跑通 5 道 `Gate` 与「新增 `RAW-09` → 增量编译与 `_log.md` 记账 → `wiki_lint` 校验」闭环，并如实记录 `v0.9.0` 首跑摩擦点？ | **是** |

## 2. 阶段门禁与 PO 授权链（原话留痕）

1. **`Gate (Why → What)`**：`2026-12-13T01:12:27+08:00` — PO SeaPawn 签行放行，确认 Sprint Goal、4 条风险及纳入 `PBI-128` 全部四项（含 `master.md` 授权限定与 LLM-Wiki 原生双入口瘦身）。
2. **`Gate (What → How)`**：`2026-12-13T01:40:31+08:00` — PO SeaPawn 签行放行进入 `3. How`（采纳 Developer 独立评定 `Size: M`、薄核措辞与分支口径）。
3. **PO 书面全权授权**（`2026-12-13T01:46:45+08:00`）— PO 原话：「现在我开始授权。我现在授权给你，最后带领团队完成整个插件的。推送。版本可以设成0.9.1。推送完之后，更新本机的插件。全部授权给你。」
4. **`Gate (How → Increment)`**：`2026-12-13T01:46:45+08:00` — SM 依 PO 同刻书面全权委托代理签行放行，批准 `## 3. How` 5 切片与 4 项默认值；锁定 Developer 施工期仅限本工作树分支逐文件本地提交（先红后绿、源码与日志分提交），红线文件全程 `0 B` diff，停在 `Gate (Increment → Test): Pending`。
5. **`Gate (Increment → Test)`**：`2026-12-13T02:01:00+08:00` — SM 核验 Developer 第 4 章交接（`2c8ac86 → a962bca → 323563a`）干净停手且 `## 5. Test` 完全留空后，重读 `§1.1 Sprint Goal` 依 PO 全权授权代理签行冻结分支进入独立 `## 5. Test`。
6. **`Gate (Test → Close)`**：`2026-12-13T02:21:00+08:00` — SM 核验返工终版 `7f2124f` 4 层独立核验 0 阻塞 / 0 警告、Output Done 4/4 与 `§1.2` 四风险 4/4「是」，重读 `§1.1 Sprint Goal` 后依 PO 全权授权代理签行放行收官与 `v0.9.1` 独立发版流程。

## 3. 交付压缩（`PBI-128` M，提交链 `bf55c18 → b11abec → db9b2ac → 66375bb → 2c8ac86 → a962bca → 323563a → 2ae44ab → 7f2124f → 53a451b → 497c43c → fc11d61`）

1. **L0 模板与看板回归（`2c8ac86`）**：`plugins/ideo-scrum/template/sprint-backlog-template.md` `## 3. How` 补纯骨架 2 行表头 `| Slice | Actionable Plan |` + `| --- | --- |`（零占位行、零编号/复选框/状态/HTML 备注）；`scripts/board_check/check.py` `selftest` 补 2 列切片表回归用例（**119/119 ok**）。
2. **L0 角色薄核与英文称呼校准（`2c8ac86` + `7f2124f`）**：`plugins/ideo-scrum/commands/supporter.md:9` 补「Product Owner's secretary」定位小注（`:2` 与 `:11-13` 原 SGEP 段落 `0 B` diff），同步对齐英文公开文档 5 处（`README.md:15,93,143`、`docs/quick-start.md:87`、`docs/glossary.md:31`）；`plugins/ideo-scrum/commands/master.md:2,54-55` 按 SG2020 精准限定 PO 委托排序（问责归 PO）与经 PO 约定兼任 Developer（无条件禁止代其他 Developer 规定 `How`），`:11-36` SG2020 原文保 `0 B` diff，L0 零 `\b(memory|wiki|rules-layer)\b` 命中。
3. **LLM-Wiki 原生双入口瘦身与 `RAW-09` 增量编译闭环（`2c8ac86 → a962bca → 7f2124f`）**：更新 `raws/_schema.md`、封板不可变 `raws/09-template-role-wiki-entry-polish.md`（`RAW-01..08` `0 B` diff）并登记 `raws/README.md` 与 `raws/_log.md`；反转 `scripts/wiki_lint.py` 契约并实证 `2c8ac86` 先红 8 错（`EXIT=1`）→ `a962bca` 转绿；将 `plugins/ideo-scrum-wiki/skills/wiki/SKILL.md` 由 `14,206 B` 瘦身至 **`4,023 B`（`3,600 body cp < 7,200 cp` 单分片）** 路由至唯一完整 21 节点目录 `_index.md`（`5,972 B`），同步增量更新 6 篇受影响节点（全部 `<= 6,144 B` 纯 LF 且双向溯源 1:1 相等，`dual-host-architecture.md` `6,142 B` 保 `0 B`）；同步 `scripts/check_dsh.mjs` 单分片 `wiki` 断言（3 核心内核维持 `>= 2` 分片与剪枝正例）与中英 `docs/maintaining*.md:16`。

## 4. 独立 `## 5. Test` 与审阅闭环摘要（冻结 `a962bca` → 返工终版 `7f2124f`）

- **4 层独立核验**：① SM 机械门禁全绿（`claude plugin validate --strict` **3/3**、`check_dsh.mjs` **13/13**、`wiki_lint.py check` **0 错 / 21 节点 / 10 项图指标全 0** & `--selftest` **58/58 PASSED**、`check_docs.py` **222 链 0 错 / 19/19**、`board_check` **119/119**、`stranger_test` **ok**、`sh -n` 双 hook 通过、`npm pack` **107 文件 0 `raws/`**、全部红线 `0 B` diff、零密漏）；② `plugin-dev:plugin-validator`（`haiku`）**0 严重 / 0 警告**；③ 干净上下文对抗 diff 审计（`sonnet`）0 阻塞 / 3 中（`M1` lint 边界、`M2` `master.md:55`、`M3` 压缩丢失 `minus human-only clauses` 与 `step names`）/ 4 轻；④ 新鲜只读 `veteran-user`（`sonnet`）「有条件满意」（独立抓出阻塞项 `master.md:55` `unless` 挂接歧义与建议 #1 `lightweight-how-and-build.md:15` 防加列/防长单元格）。
- **返工与非阻塞分流**：B1 / M1 / M3 / N1–N3 / `veteran-user` #1 全部在 `7f2124f` 单次白名单返工闭环并经 SM 逐行 diff 审计与重跑全量门禁通过；非阻塞观察（`_index.md` `Where to start` 去冗余与贴顶节点后续按需拆页、`supporter.md:2` 暂维持 `0 B`、`SKILL.md:43` 维持反引号受 `path_links` 约束）记入 Retro 记忆与后续演进参考。
- **Output Done**：4/4 满足；**Outcome Done**：单分片入口免截断已实证，其余跨项目长期信号标「尚未观察」；**Retro 记忆**：落盘 2 条独立项目记忆（`llm-wiki-native-entry-and-byte-headroom.md`、`english-clause-attachment-and-lint-active-body.md`）。
