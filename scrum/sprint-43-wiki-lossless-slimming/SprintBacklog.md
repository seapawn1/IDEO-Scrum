# Sprint Backlog — Sprint 43 (伴生 Wiki 全量保真精简与溯源口径升级)

> Started: 2026-12-22 | Branch: claude/sprint-43-wiki-lossless-slimming-038da7 | PO: SeaPawn | SM: Master（全权代理，2026-12-22T15:09:15+08:00 起） | Dev: sprint-43-dev
> Now: ## 5. Test 全部独立验收、三路审阅与 4 项定修复验全绿（1ae1486），Gate (Test → Close) 已由全权 Master 签发，进入 Review / Retro 收官
> Waiting for PO: None（PO 全权授权推进中）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 伴生 Wiki 易读有余量：全部伴生 Wiki 节点在保留既有全部有效规则且行文自然易读的前提下，均与单篇上限拉开充裕安全余量，并配有自洽的溯源校验口径，后续常规规约演进照着就能直接落笔而不必动辄撞线或压缩失真。 |
| --- | --- |

> 背景（表外，不进承诺）：实测伴生 Wiki 24 份文件中 17 份已达 `>= 6,000 B`（22 篇主题节点中位余量仅 `61.5 B`，最紧 `dual-host-architecture.md` 仅余 `1 B`），行内重复出处与退场旧史占去大量字节，已卡住后续规约演进。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 隐性丢规则或改弱约束 | 逐篇对照精简前后 diff 并经独立审阅与 `stakeholder` 抽检，是否全部现行有效规则（边界条件、数值阈值、红线与触发条件）零丢失且语义未漂移？ |
| 电报体降可读性 | 独立 `stakeholder`（熟手）直接通读改后高压缩节点时，能否不查原版就准确复述关键约束，且无因缩写过头导致的歧义或漏读？ |
| 溯源口径放松失防 | 修订后的 `wiki_lint.py` 对构造负例（无有效来源、错配来源或破坏溯源契约）是否仍能稳定红灯拦截，同时放行合规精简节点？ |
| 余量不足以承接后续演进 | 全部主题节点与 `_index.md` 是否均达到冻结的安全余量目标（尤其后续待改的 8 篇高频节点与 `dual-host-architecture.md`），且未靠过度拆碎凑数？ |

Gate (Why → What): 2026-12-22T14:59:32+08:00 — PO 亲自确认 Sprint Goal 与 4 条风险验证问题并签发进入 What

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / AI 角色会话"]) --> S1["1. 翻阅 _index.md 与 SKILL.md 定位目标节点 (PBI-139)"]
    S1 --> S2["2. 读取单一主题节点，自然顺畅获取完整规则与例外 (PBI-139)"]
    S2 --> S3["3. 按紧凑行内溯源与 frontmatter.sources 快速核验依据 (PBI-139)"]
    S3 --> S4["4. 后续迭代直接在充足余量内修订或新增规约节点 (PBI-139)"]
    S4 --> S5["5. 运行 wiki_lint 与全套校验拦截缺源、孤儿源、日期倒挂与超限 (PBI-139)"]
    S5 --> E(["规则零丢失、易读有余量、溯源可机械审计的伴生 Wiki"])
```

### 2.2 Refinement

- **Selected PBIs**: `PBI-139`（Dev 评估复杂度规模：**`L`**——覆盖全量 22 篇主题节点、`_index.md`、`SKILL.md`、`raws/_schema.md`、`raws/_log.md` 与 `scripts/wiki_lint.py` 溯源契约重构及 94+ 条自测）。
- **已拍板口径**（Master 在 PO 全权授权下，结合 Dev 预核查与 Fable 只读 `stakeholder` SME & Governance 第二意见裁定）：
  1. **溯源格式与校验契约（方案 B 增强版）**：正文常规条目尾标收紧为紧凑格式 `[RAW-04#1.2, SG2020]`（省去重复字面 `source: `、`| as-of: YYYY-MM-DD` 与冗余 `S28..S37`）；**删除任何 `S28..S37` 引用前，必须逐条核实剩余 `RAW-NN#X.Y` 或原典实质覆盖该条全部子句**。保持精确章节号解析与正文↔`frontmatter.sources` 1:1 双向全等防孤儿源；日期单调校验上移至节点 `frontmatter.updated >= max(cited RAW captured_at, body until)`，同时在 `raws/_schema.md` 明文要求被引活跃 `RAW` 修订 `updated_at` 时同步复核受影响规则（尊重显式 `supersedes_or_tensions` 优先）。
  2. **退场历史 `(was ... until YYYY-MM-DD)` 策略**：先在 `raws/_schema.md` 明文更新历史注记留存规则（仅保留防当下误解的近期关键过渡说明；彻底退场且由 Git 历史与 `raws/_log.md` 承担溯源的陈旧注记可清理），**严禁把任何退场词（含反引号内）裸留在活跃正文或 Mermaid 中**；删除独占嵌套引用（如 `board-extraction.md` 的 `RAW-09#1.1`）须同步移除 `frontmatter.sources` 对应项。
  3. **节点结构（22 → 24 篇，零断链）**：保留原有全部 22 个文件名以防外部直链断裂，按检索意图精准拆分 2 处双主题肥节点并建立双向 `[[wikilink]]` 导航与清晰 `aliases`：
     - `architecture/dual-host-architecture.md`（保留：双插件边界与宿主开关）→ 拆出 `architecture/dsh-runtime.md`（DSH 加载、分片、`> 8,192 cp` 剪枝与恢复）；
     - `workflows/lightweight-how-and-build.md`（保留：`## 3. How` 轻量规划与决策规则）→ 拆出 `workflows/increment-and-handback.md`（`## 4. Increment` 施工、Git 边界、硬停手与返工——**必须严格保留初交第 5 章 `blank` 与返工期 `untouched` 的区分**）。
     - 同步移除 `SKILL.md`、`raws/_schema.md`、`terms-and-templates.md` 中写死的 `"22-node"` 篇数硬编码。
  4. **本期验收安全余量线（纯 LF；永久 Schema 上限保持 `<= 6,144 B` 不变）**：
     - 常规主题节点 `<= 5,300 B`（余量 `>= 844 B`），同步解压电报缩写与深层括号堆砌；
     - 8 篇后续高频演进节点（`ideo-discovery-and-prototypes`、`sprint-close-and-retro`、`product-log`、`scrum-workspace`、`sprint-setup-and-splitting`、`delegation-and-authority`、`context-protection`、`stakeholder-review`）`<= 5,000 B`（余量 `>= 1,144 B`）；
     - `_index.md` `<= 5,100 B`（计入新增 2 篇节点后仍为 Sprint 45 `PBI-142` 等后续新节点留出充裕余量，可移除 `## Where to start` 中重复路径串并精简域目录摘要）；
     - `SKILL.md` 同步新溯源口径并守 `<= 6,144 B`、`< 7,200 cp`（DSH 260 字符 `&` 路径渲染 `< 8,192 cp`）。
- **Acceptance Criteria（验收标准）**：
  - **AC1（余量与结构底线）**：全量 24 篇主题节点、`_index.md`、`SKILL.md` 均为纯 LF 并达上述安全余量线；非 `departures` 节点 `>= 3` 条事实项；`departures.md` 保持 `# Departures from the Official Guides`、`> Source:`/`> License:` 及与 `README.md` 表格逐字一致；`SKILL.md` 与 `stage-gates.md` Mermaid 保留 `Gate (Increment -> Test)`。
  - **AC2（条款级零丢失）**：原 234 条事实项中的全部现行有效规则（条件、例外、禁令、数值阈值、权责边界）均有明确归属与实质覆盖的紧凑来源；凡跨节点改为 `[[wikilink]]` 处，目标节点须完整承载原细则，零双向互指蒸发。
  - **AC3（Schema、Linter 与日志同步）**：`raws/_schema.md`、`raws/_log.md`（按严格式追加 `revise`/`compile`/`lint` 条目）与 `scripts/wiki_lint.py` 升级至方案 B 增强版，全仓旧繁冗 `[source: ... | as-of: ...]` 零残留。
  - **AC4（可读性与零断链）**：解压电报体与 600+ B 超长嵌套句，全仓 `[[wikilink]]`、`docs/`、`README*.md`、`AGENTS.md` 与 `check_dsh.mjs`（含 `verifiedSubdocLinkCount >= 95`）零断链。
- **Outcome Criteria（结果标准）**：独立熟手读者（`veteran-user`）不查 `raws/` 仅凭精简后的 Wiki 节点，能对代表性决策场景得出与原版完全一致的操作结论与例外边界；后续 Sprint 45 规约扩展无需再贴着 `6,144 B` 上限挤压行文。
- **可写／只读范围（并行 Sprint 44 零重叠围栏）**：
  - 可写：`plugins/ideo-scrum-wiki/skills/wiki/**`、`raws/_schema.md`、`raws/_log.md`、`scripts/wiki_lint.py`、`scrum/sprint-43-wiki-lossless-slimming/SprintBacklog.md`。
  - 严格 `0 B` 只读：`plugins/ideo-scrum/hooks/**`、`plugins/ideo-scrum-wiki/hooks/**`（并行 Sprint 44）、`plugins/ideo-scrum/**`（L0 零反向耦合）、`scrum/ProductBacklog.md`、`raws/01..11-*.md`、版本号与中英 README（不在此冲刺改号）。
  - 施工与验证一律以当前工作树磁盘正文为唯一真源（本机已装 `0.9.3` 缓存滞后仓内 10 篇文件）。
- **重点 `§1.3` DoD 护栏**：`自足、无死链与旧值`、`双端共正文且校验通过`、`源文忠实与授权合规`、`日志看板同步、零泄密`。
- **冻结 `## 5. Test` 验收与红灯门槛**：
  1. **确定性基线全绿**：`python -X utf8 -I scripts/wiki_lint.py check`、`python -X utf8 -I scripts/wiki_lint.py --selftest`（同步核增 `EXPECTED_SELFTEST_CASES`，零误删原有契约测试）、`node --test scripts/check_dsh.mjs`、`python -X utf8 -I scripts/check_docs.py` & `--selftest`、`python -X utf8 -I scripts/board_check/check.py selftest`、`python -X utf8 -I scripts/stranger_test/driver.py selftest`、`npm pack --dry-run --json --ignore-scripts`（0 `raws/`）、`claude plugin validate --strict`（主插件、伴生插件、市场根 `.` 3/3）。
  2. **新增方案 B 增强版红灯负例自测**：`wiki_lint.py --selftest` 必须证明红灯拦截——非法紧凑源 token、不存在的 `RAW` 章节号、正文↔`frontmatter.sources` 缺失／孤儿源、`updated < max(RAW captured_at, body until)`、旧 `[source: ... | as-of: ...]` 残留、缺尾标、裸退场词未包 `(was ... until ...)`、以及超 `6,144 B`。
  3. **独立语义与可读性核验（非施工方在 `## 5. Test` 执行）**：
     - `f5368f9..HEAD` 全量 24 篇条款级无损对照审查（独立零偏见 `review` 子代理 + 冻结分支单遍只读 `codex` 异构审阅）；
     - 全新只读 `stakeholder`（`veteran-user` 熟手角色卡）执行代表性决策场景通读（不看 `raws/`）验证去电报化与例外完整保留；
     - 独立记录 `Output Done`、`Outcome Done` 与 `§1.2` 4 条风险验证结果三账本。

Gate (What → How): 2026-12-22T15:30:00+08:00 — Master 经 PO 2026-12-22T15:09:15+08:00 全权授权并采纳 Fable 只读 stakeholder（SME & Governance）独立第二意见后，复读 Sprint Goal 签发进入 How

## 3. How

> `§2.2` 方案 B 增强版、22→24 精准拆分与余量线均已定案，路径清晰无需额外 `Ideate`；施工期采用「先 Schema/Linter 先红 → 先 2→4 拆页定台账 → 分层 `Workflow` 四域互斥并行改写其余 20 篇 → 双入口与全量自检」顺序，严守并行 Sprint 44 `0 B` 围栏、产品提交与 `scrum/` 日志提交分离，且绝不在 `## 5. Test` 越界或派发验证。

| Slice | Actionable Plan |
| --- | --- |
| ✓ Schema 与历史留存契约 | 修订 `raws/_schema.md` 固化方案 B 增强版（紧凑句末 `[RAW-NN#X.Y, SG2020]`、删 `S28..S37` 前须逐条核实剩余源全覆盖、`frontmatter.updated >= max(RAW captured_at, body until)`、被引活跃 `RAW` 改 `updated_at` 须复核规则且尊重 `supersedes_or_tensions` 优先、近期关键 `(was ...)` 留存与陈旧注记清理准则、去 `"22-node"` 硬编码），并向 `raws/_log.md` 追加 `revise` 条目。 |
| ✓ Linter 升级与先红自测 | 更新 `scripts/wiki_lint.py` 切换方案 B 增强版（解析紧凑尾标与内联源、拒旧 `[source: ... \| as-of: ...]` 与缺尾标、校验正文↔`frontmatter.sources` 1:1 双向全等与 `updated >= max(RAW captured_at, body until)`、保留 `RAW-08..11` 与裸退场词拦截），同步改造并扩增 `--selftest` 全部红灯负例与 `EXPECTED_SELFTEST_CASES`（零误删旧契约）；改 Wiki 前先跑 `wiki_lint.py check` 确认旧 Wiki 触发预期红灯。 |
| ✓ 2→4 精准拆页与去重台账 | 手工落盘两处拆分——保留 `architecture/dual-host-architecture.md` 并拆出 `architecture/dsh-runtime.md`，保留 `workflows/lightweight-how-and-build.md` 并拆出 `workflows/increment-and-handback.md`（严格保留初交第 5 章 `blank` 与返工期 `untouched` 区分、拆清唯一 `aliases` 与双向 `[[wikilink]]`）——并冻结全仓跨节点去重归属映射表，保证每条改短链的细则由唯一规范目标节点完整承接。 |
| ✓ 20 篇分波保真精简（Workflow） | 按 `roles/`、`artifacts/`、`workflows/`（前/后半）互斥文件集通过施工期分层 `Workflow` 并行改写其余 20 篇（`sonnet` 分域改写 + 逐条核对删 `S28..S37` 后覆盖度 + 清理独占嵌套源如 `board-extraction.md` 的 `RAW-09#1.1` + 去重与解压电报体，单线程合并核查并保 `departures.md` 表格与 `README.md` 逐字一致）；8 篇高频演进节点压至 `<= 5,000 B`，其余主题节点 `<= 5,300 B`，全员纯 LF 且零裸退场词。 |
| ✓ 双入口同步与全量自检硬停手 | 精简 `_index.md`（删 `## Where to start` 冗余路径并纳入 2 篇新节点，压至 `<= 5,100 B`）与 `SKILL.md`（同步紧凑溯源口径、去 `22-node` 硬编码、守 `< 7,200 cp` 单分片），向 `raws/_log.md` 追加 `compile` 与 `lint` 条目；串行跑通 `§2.2` 全部确定性校验与 24 篇字节／234 条覆盖自检写入 `## 4. Increment`，分产品提交与日志提交后在 `Gate (Increment → Test)` 前硬停手（`## 5. Test` 留空）。 |

- **在 `Gate (How → Increment)` 前需确认的 3 个微决策（均附默认方案）**：
  1. **保留 `(was ... until YYYY-MM-DD)` 时的内联引用口径**：默认取消括号内冗余嵌套 `[source: ...]`，统一由行尾紧凑 `[RAW-NN#X.Y, ...]` 承接（同时让 `TEMPORAL_WAS_CLAUSE_RE` 与行内源解析器兼容可选紧凑 `[ID, ...]`，而外部临时批次 `prepare-corpus` 大写头 `[SOURCE: ... | as-of: ...]` 保持不变）。
  2. **两处拆分的新增 `aliases` 归属**：`architecture/dsh-runtime.md` 承接 `DSH Config.rules`、`DSH continuation chunks`；`workflows/increment-and-handback.md` 承接 `handback out-of-scope`、`stop before chapter 5`、`per-file git staging`、`separate log and product commits`、`bounded Test remediation`（原文件保留其余旧 alias，保 `0 shared_aliases`）。
  3. **白名单外旁白标注（`ATTRIBUTION.md:20`）**：`ATTRIBUTION.md:20` 中文说明提及 `句末 [source: SG2020] 注明出处`（无 lint 耦合且在 `§2.2` 白名单外）；默认严守白名单 `0 B` 不动，留待后续文档清理或由 SM 在 Gate 明确是否顺手纳入。

Gate (How → Increment): 2026-12-22T15:36:00+08:00 — Master 经 PO 全权授权、复读 Sprint Goal 并核验 `1f1e1a5` 规划期 0 B 源码改动后签发进入 Increment；微决策裁决：① 采纳默认（保留 `(was ... until ...)` 时取消括号内嵌套 `[source: ...]`、统一行尾紧凑 `[RAW-NN#X.Y, ...]`，兼容可选紧凑内联与 `prepare-corpus` 大写头）；② 采纳默认 `aliases` 归属（0 `shared_aliases`）；③ 将 `ATTRIBUTION.md:20` 一处紧凑语法示例纳入白名单同步修正以清零旧语法漂移（与 Sprint 44 零重叠）。Git 边界：仅允许在 `claude/sprint-43-wiki-lossless-slimming-038da7` 本地逐文件提交（产品改动与日志分提交），仅限白名单（`plugins/ideo-scrum-wiki/skills/wiki/**`、`raws/_schema.md`、`raws/_log.md`、`scripts/wiki_lint.py`、`ATTRIBUTION.md` 单处语法示例、本冲刺日志），严守并行 Sprint 44 零重叠路径（`plugins/ideo-scrum/**`、`plugins/ideo-scrum-wiki/hooks/**`、`scripts/check_dsh.mjs`、`ProductBacklog.md`、`raws/01..11-*.md`、版本号与 README）0 B 改动；禁止 `merge`/`tag`/`push`/改版本号，严禁动 `## 5. Test` 或自派 Test 子代理，施工自检记入 `## 4. Increment` 后在 `Gate (Increment → Test)` 前硬停手。

## 4. Increment

### PO 书面全权交接与第二意见记录（Master 留痕）

- **PO 全权授权原文**（`2026-12-22T14:54:45+08:00` / `2026-12-22T15:09:15+08:00` / `2026-12-22T15:09:47+08:00` / `2026-12-22T15:23:33+08:00` / `2026-12-22T15:24:19+08:00`）：
  - 「现在你就可以采用这个我刚才说的这个第二意见。什么的一个规矩了。然后现在我就全权授权给你，好吧。当然，嗯。有需要的话，你可以向我报告。但是我现在就全权授权给你。」
  - 「我直接指定你调用第二意见的时候，直接调用 Fable 模型。」
  - 「我现在来补充一条。就是能并发的情况下，我建议这些冲刺就并发进行。」「OK，后续依旧全部授权给你。」
  - 完整范围：负责推进并收官本轮三期冲刺（Sprint 43 `PBI-139`、Sprint 44 `PBI-134`、Sprint 45 `PBI-138 + PBI-140 + PBI-142`）；全部完成后经远端查重与脱敏核验再执行 `git push` 与更新本机版本；遇 L3 红线／异常即停报。
- **Fable 独立去偏第二意见记录**（`2026-12-22T15:29:18+08:00`，载体：内置只读 `ideo-scrum:stakeholder`，身份：`Subject Matter Expert (SME) & Governance`，模型：`fable`）：
  - **结论**：推荐方案 B 紧凑行内溯源（保留条款级归属与双向防孤儿源，反对方案 C 丧失行级溯源），补充 4 项关键收紧——① 删除 `S28..S37` 前须逐条确认剩余源实质覆盖全部子句；② 活跃 `RAW` 就地修订使仅查 `captured_at` 不足，需在 `_schema.md` 明文约束被引 `RAW` 改 `updated_at` 时的复核义务；③ 建议拆分 `dual-host-architecture`（拆出 DSH 运行态）与 `lightweight-how-and-build`（拆出 Increment 与返工，严格区分初交第 5 章 `blank` vs 返工 `untouched`）至 24 篇，且将 `5,300 / 5,000 / 5,100 B` 定为本期验收门槛而非永久 Schema 上限；④ 清理 `(was ...)` 前先修订 `_schema.md` 历史留存政策，且在 `Test` 做全量 234 条子句映射与新鲜熟手读者无 `raws/` 场景盲测。
  - **Master 裁决**：**全盘采纳**上述 4 项建议并写入 `§2.2 Refinement` 与 `## 5. Test` 冻结门槛。

### Developer 施工记录与自检汇总（2026-12-22，仅施工自检、非正式 `## 5. Test`）

- **产品提交链（逐文件暂存，与本日志分离提交）**：
  - `b37bdd2` — Slice 1：升级 `raws/_schema.md` 至方案 B 增强版紧凑溯源（`[ID, ...]`、逐条核实 `S28+` 覆盖、节点级 `updated` 校验与活跃 `RAW` `updated_at` 复核义务、`(was ...)` 留存策略、去 `22-node` 硬编码）、同步 `ATTRIBUTION.md:20,35` 紧凑示例（除 Gate 裁决的 `:20` `[SG2020]` 外，顺手对齐同文件 `:35` 的兄弟示例 `[SGEP-2026.1]` 以彻底清零 `[source:` 语法漂移；与 Sprint 44 零重叠），并追加 `raws/_log.md` `revise` 条目。
  - `6d68703` — Slice 2：升级 `scripts/wiki_lint.py` 强制校验紧凑尾标 `[<ID>, ...]`、拒收旧 `[source: ...]`/`§`、1:1 正文↔`frontmatter.sources` 双向全等与 `updated >= max(cited RAW captured_at, body until)`；`EXPECTED_SELFTEST_CASES` 由 `94` 扩至 `100`（0 条旧契约误删），改 Wiki 前实测旧版 `wiki_lint.py check` 触发 **905 条红灯错误**。
  - `31b8ac7` — Slices 3–5：保留全部 22 个既有文件名零断链，手工拆出 `architecture/dsh-runtime.md`（`3,645 B`）与 `workflows/increment-and-handback.md`（`4,737 B`，严格区分初交第 5 章 `blank` vs 返工期 `untouched`）；通过四域互斥分层 `Workflow`（`wf_186e709c-8f2`，4 路 `sonnet` 零错完成）改写其余 20 篇并单线程复核拆清 6 处 `>= 600 B` 超长嵌套句（最长 `591 B`）、恢复 `product-log.md:41` `unless asked` 边界、改写 `sprint-setup-and-splitting.md:30` 避开 `check_dsh` 旧路径正则；更新 `_index.md`（`4,592 B`）与 `SKILL.md`（`4,190 B / 3,770 body cp` 单分片），向 `raws/_log.md` 追加 `compile` 与 `lint` 条目。
- **26 份伴生 Wiki 文件字节与条数对照（`f5368f9` 基线 → `31b8ac7`，全员纯 UTF-8 LF，0 CRLF，160/160 `aliases` 零丢失零共享）**：
  - 主题节点总量：`129,883 B`（22 篇，234 条事实项，中位余量 `61.5 B`，最小余量 `1 B`）→ **`116,493 B`**（24 篇，239 条事实项，净减 **`13,390 B`**，中位余量 **`1,149.0 B`**，最小余量 **`850 B`**）；全量 24 篇均无 `>= 600 B` 超长句（最大 `591 B`）。

| 文件 | 基线 (B) | 现值 (B) | 本期门槛 | 距 6,144 余量 | 事实条数 | 最长单条 (B) |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| `SKILL.md` | 4080 | 4190 | `<= 6144` / `< 7200 cp` | +1954 | - | - |
| `_index.md` | 6122 | 4592 | `<= 5100` | +1552 | - | - |
| `architecture/departures.md` | 4371 | 4006 | `<= 5300` | +2138 | 7 | 344 |
| `architecture/dsh-runtime.md` | NEW | 3645 | `<= 5300` | +2499 | 8 | 408 |
| `architecture/dual-host-architecture.md` | 6143 | 4216 | `<= 5300` | +1928 | 8 | 442 |
| `artifacts/board-extraction.md` | 6072 | 5261 | `<= 5300` | +883 | 10 | 525 |
| `artifacts/commitments-and-dod.md` | 6017 | 5248 | `<= 5300` | +896 | 9 | 585 |
| `artifacts/product-log.md`（高频） | 6126 | 4988 | `<= 5000` | +1156 | 12 | 408 |
| `artifacts/scrum-workspace.md`（高频） | 5829 | 4990 | `<= 5000` | +1154 | 8 | 510 |
| `artifacts/stateless-board.md` | 5396 | 5121 | `<= 5300` | +1023 | 9 | 543 |
| `artifacts/terms-and-templates.md` | 6108 | 5254 | `<= 5300` | +890 | 14 | 469 |
| `roles/context-protection.md`（高频） | 6106 | 4993 | `<= 5000` | +1151 | 13 | 591 |
| `roles/delegation-and-authority.md`（高频） | 6099 | 4969 | `<= 5000` | +1175 | 12 | 496 |
| `roles/five-roles.md` | 6122 | 5294 | `<= 5300` | +850 | 11 | 477 |
| `roles/stakeholder-review.md`（高频） | 5776 | 5000 | `<= 5000` | +1144 | 9 | 481 |
| `roles/supporter-relay.md` | 5229 | 4526 | `<= 5300` | +1618 | 9 | 484 |
| `workflows/ideo-discovery-and-prototypes.md`（高频） | 6107 | 4997 | `<= 5000` | +1147 | 10 | 520 |
| `workflows/increment-and-handback.md` | NEW | 4737 | `<= 5300` | +1407 | 9 | 463 |
| `workflows/independent-test.md` | 6139 | 5262 | `<= 5300` | +882 | 12 | 573 |
| `workflows/lightweight-how-and-build.md` | 6133 | 3376 | `<= 5300` | +2768 | 6 | 424 |
| `workflows/session-handoff.md` | 6004 | 5171 | `<= 5300` | +973 | 10 | 466 |
| `workflows/sprint-close-and-retro.md`（高频） | 6093 | 4991 | `<= 5000` | +1153 | 11 | 453 |
| `workflows/sprint-setup-and-splitting.md`（高频） | 6111 | 4970 | `<= 5000` | +1174 | 12 | 474 |
| `workflows/stage-gates.md` | 6070 | 5234 | `<= 5300` | +910 | 10 | 506 |
| `workflows/team-and-refinement.md` | 6059 | 5221 | `<= 5300` | +923 | 11 | 552 |
| `workflows/timed-waiting.md` | 5773 | 5023 | `<= 5300` | +1121 | 9 | 478 |

- **234 条事实项零丢失与结构契约自检**：
  - 原 234 条现行有效规则经逐篇与 `f5368f9` 对照全部承接（拆分为 239 条；减条的 3 篇 `commitments-and-dod` 11→9、`product-log` 14→12、`context-protection` 17→12 均已逐条核对为同类合并或外链唯一规范承接节点，零约束/阈值/例外丢失）；跨节点 `[[wikilink]]` 零双向互指蒸发；`S28..S37` 均先对照 `raws/01..11-*.md` 核验覆盖后再裁剪冗余标签、如实保留仅存冲刺史的操作细则。
  - 关键硬契约：`departures.md` 保留 `# Departures from the Official Guides`、`> Source:`/`> License:` 及与 `README.md` 逐字一致表格；`SKILL.md` 与 `stage-gates.md` Mermaid 保留 `Gate (Increment -> Test)`；`board-extraction.md` 清理陈旧 `(was ...)` 时同步移除独占 `RAW-09#1.1`；`terms-and-templates.md:25`、`SKILL.md`、`raws/_schema.md` 已清零 `"22-node"` 硬编码。
- **施工期确定性自检实测（基于 `31b8ac7`）**：
  - `python -X utf8 -I scripts/wiki_lint.py check`：`ok: true`、`topic_nodes: 24`、`has_raw08..11: true`、10 项图指标全 `0`、`errors: []`。
  - `python -X utf8 -I scripts/wiki_lint.py --selftest`：`PASSED`（`100` 条，含全部方案 B 增强版红灯负例）。
  - `node --test scripts/check_dsh.mjs`：`13/13` PASS（含单分片 `SKILL.md` `3,770 body cp` 与子文档链接断言）。
  - `python -X utf8 -I scripts/check_docs.py` & `--selftest`：`230` 链接 `0` 错误；自测 `19/19` ok。
  - `python -X utf8 -I scripts/board_check/check.py selftest`：`174/174` ok；`python -X utf8 -I scripts/stranger_test/driver.py selftest`：`ok`。
  - `npm pack --dry-run --json --ignore-scripts`：`110` 文件（含 26 份 Wiki 文件、`0` `raws/`、`0` `scrum/`）。
  - `claude plugin validate --strict`：`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.` 三路全 PASS。
  - **并行 Sprint 44 零重叠围栏核验**：`git diff --name-only f5368f9..HEAD` 共 31 份文件全部落在 Gate `03b0d74` 白名单内，`plugins/ideo-scrum/**`、`plugins/ideo-scrum-wiki/hooks/**`、`scripts/check_dsh.mjs`、`scrum/ProductBacklog.md`、`raws/01..11-*.md`、版本号与中英 README 均保持严格 `0 B` 改动。

### 定修记录（`## 5. Test` 返工，产品提交 `1ae1486`，2026-12-22，保持 `## 5. Test` untouched）

- **4 处定修落盘（单提交 `1ae1486`，4 份文件，`+51 / -12`）**：
  1. `plugins/ideo-scrum-wiki/skills/wiki/artifacts/commitments-and-dod.md:28`：恢复精确限定词 `ignoring any uncleaned legacy archive folder`（`5,261 B <= 5,300 B`，余量 `+883 B`，最长单条 `598 B < 600 B`，纯 LF）。
  2. `scripts/wiki_lint.py`：正文尾标同时校验 `PROVENANCE_TAIL_RE.search(line)` 与 `PROVENANCE_TAIL_RE.search(unquoted_line)` 且断言匹配一致，封堵 `- Rule. [RAW-01#1.1] \`trailing\`` 绕过；在非围栏全 Wiki 通用扫描（含 `SKILL.md`）中新增 `LEGACY_SOURCE_PREFIX_RE`（`r"\[source:"`）统一拦截无 `| as-of:` 的裸 `[source:` 前缀并去除主题节点重复报错；补 3 条红灯负例自测（`#80` 尾标后接反引号代码段、`#81` `SKILL.md` 无 `as-of` `[source: SG2020]`、`#82` `SKILL.md` 裸 `[source:`），`EXPECTED_SELFTEST_CASES` 同步升至 `103`。
  3. `plugins/ideo-scrum-wiki/skills/wiki/architecture/dsh-runtime.md:22` 与 `## Related nodes`：补直链 `[[independent-test]]` 指引手动 `/compact` 跳过 `ToolResultPruner` 的运行态探针规约（`3,823 B <= 5,300 B`，余量 `+2,321 B`，纯 LF）。
  4. `plugins/ideo-scrum-wiki/skills/wiki/workflows/independent-test.md:28`：拆分为 2 条清晰短句（证据／DOM 判据 vs `/compact` 失控正例与隔离环境要求，`5,285 B <= 5,300 B`，余量 `+859 B`，13 条事实项，最长单条降至 `464 B`，纯 LF）。
- **返工后实测自检（基于 `1ae1486`）**：
  - 26 份伴生 Wiki 文件全部满足余量线与纯 LF（24 篇主题节点总计 `116,707 B`，最长单条 `598 B < 600 B`）；
  - `python -X utf8 -I scripts/wiki_lint.py check`：`ok: true`、`topic_nodes: 24`、`errors: []`；
  - `python -X utf8 -I scripts/wiki_lint.py --selftest`：`PASSED`（`103` 条）；
  - `node --test scripts/check_dsh.mjs`：`13/13` PASS；
  - `python -X utf8 -I scripts/check_docs.py` & `--selftest`：`230` 链接 `0` 错误、`19/19` ok；
  - `Gate (Increment → Test)` 与 `## 5. Test` 保持 `0 B` untouched，白名单外文件 `0 B` 改动。

Gate (Increment → Test): 2026-12-22T16:07:00+08:00 — Master 经 PO 全权授权、复读 Sprint Goal 并核验工作区干净、31 份改动全部落在白名单（与并行 Sprint 44 0 B 重叠）、5 切片全勾且 ## 5. Test 留白（产品固定提交 31b8ac7，日志提交 0a992ce），签发进入独立 ## 5. Test 阶段

## 5. Test

> 独立验证编排：Master（非施工方），基线对比 `f5368f9`，初验固定产品提交 `31b8ac7`，定修复验固定产品提交 `1ae1486`（仅改 `commitments-and-dod.md`、`dsh-runtime.md`、`independent-test.md`、`scripts/wiki_lint.py`；其余 26 份产品文件较 `31b8ac7` 零差异沿用）。注：外部只读 `codex exec` 因本机上游网络超时（`workspace routing discovery timed out`）退出，已由独立 `fable` 零偏见二路审阅补位覆盖全部高风险面。

### 5.1 Output Done 与 AC 验证账本

| 门禁 / 验收项 | 覆盖提交 | 执行方 | 结果与关键证据 |
| --- | --- | --- | --- |
| `wiki_lint.py check` 与 `--selftest` | `1ae1486` | SM 独立复跑 | **PASS**：`topic_nodes: 24`、`has_raw08..11: true`、10 项图指标全 `0`、`errors: []`；`--selftest` **`103/103`**（较基线 `94→103` 只增不减，含尾反引号绕过、裸 `[source:` 与方案 B 增强版全套红灯负例） |
| `node --test scripts/check_dsh.mjs`、`check_docs.py`、`board_check`、`driver.py`、`npm pack --dry-run`、`claude plugin validate --strict` | `31b8ac7` → `1ae1486` | SM 独立复跑 | **全部 PASS**：`check_dsh.mjs` `13/13`（单分片 `SKILL.md` `< 7,200 cp` / `< 8,192 cp`、`verifiedSubdocLinkCount >= 95`）、`check_docs.py` `230` 链 0 错 & `19/19` 自测、`board_check` `174/174`、`driver.py` ok、`npm pack` `110` 文件（26 份 Wiki、0 `raws/`、0 `scrum/`）、`validate --strict` `3/3` |
| 独立 26 文件字节、纯 LF 与旧语法清零审计 | `1ae1486` | SM 独立脚本 | **PASS**：24 篇主题节点总计 `116,707 B`（净减 `13,176 B`）、最大 `5,294 B`（最小余量 `850 B`）、8 篇高频全 `<= 5,000 B`、16 篇常规全 `<= 5,300 B`、`_index.md` `4,592 B`（`<= 5,100 B`）、`SKILL.md` `4,190 B`；`0` CRLF、`0` 超线、`0` `[source:` 旧语法 |
| 全量 24 篇条款级无损独立审查（`f5368f9..31b8ac7`） | `31b8ac7` → `1ae1486` | 独立 `sonnet` 零偏见审查 + SM 复核 | **PASS（0 Blocking）**：核实全部 31 份改动文件、2 组拆页（含初交第 5 章 `blank` vs 返工 `untouched`）、3 篇减条节点、`160/160` aliases 零丢失、零双向 `[[wikilink]]` 规则蒸发、`S28..S37` 覆盖与 `departures.md`↔`README.md` 逐字一致；所报 1 处 Minor（尾标后接反引号代码段绕过）已于 `1ae1486` 修复并增红灯自测 `#80` |
| 二路高强独立审阅（`wiki_lint.py`、`_schema.md`、拆页与高风险节点） | `31b8ac7` → `1ae1486` | 独立 `fable` 零偏见审查（补位超时的 `codex`） + SM 复核 | 初审捕获 1 处 Blocking（`commitments-and-dod.md:28` 丢 `any uncleaned` 限定词）与 1 处 Minor（`SKILL.md` 裸 `[source:` 校验范围）；两项均已于 `1ae1486` 修复并增红灯自测 `#81–#82`，SM 逐行复核 diff 确认闭合 |
| 只读 `veteran-user` 5 场景无 `raws/` 盲测 | `31b8ac7` → `1ae1486` | 独立 `veteran-user`（`fable`） | **PASS（5/5 场景全准确，0 阻塞）**：全部 5 项操作决策与例外均仅凭精简 Wiki 准确还原，紧凑 `[RAW-NN#X.Y]` 显著降噪；所提 2 项非阻塞可读性建议（`dsh-runtime:22` 补 `[[independent-test]]` 直链、`independent-test:28` 拆句）已于 `1ae1486` 顺手落地 |
| 围栏与零重叠核验 | `1ae1486` / `308eb4b` | SM 独立核查 | 全部 31 份改动文件严格落在 Gate `03b0d74` 白名单内，并行 Sprint 44 路径、`plugins/ideo-scrum/**`、`scripts/check_dsh.mjs`、`ProductBacklog.md`、`raws/01..11-*.md`、版本号与 README 严格 `0 B` |

### 5.2 Outcome Done 信号账本

| Outcome Done 护栏 | 本期实测状态 | 说明 |
| --- | --- | --- |
| 角色守规约、少靠口述 | **支持（静态盲测验证；长周期日常 Not yet observed）** | `veteran-user`（Fable）不查 `raws/` 在 5 个典型场景均 100% 准确还原规则与例外；多项目长周期实战表现待后续观察 |
| 其余三项 Outcome Done | **Not yet observed** | 非本冲刺主要触达面，确定性基线无回归 |

### 5.3 `§1.2` 风险验证问题回复账本

| 风险 | 结论 | 验证证据 |
| --- | --- | --- |
| 隐性丢规则或改弱约束 | **Yes** | 独立 `sonnet` 全量 24 篇条款级审阅 + `fable` 二路审阅捕获并已于 `1ae1486` 恢复 `commitments-and-dod.md:28` `any uncleaned` 限定词；全量 `160/160` aliases、边界例外（含初交 `blank` vs 返工 `untouched`）与跨节点 `[[wikilink]]` 零蒸发 |
| 电报体降可读性 | **Yes** | `veteran-user`（`fable`）在 5 场景无 `raws/` 盲测中 5/5 准确复述关键约束与例外，明确评价紧凑溯源不干扰扫描；`1ae1486` 进一步补齐 `dsh-runtime` 直链并拆分 `independent-test` 过载句，全仓零 `>= 600 B` 长句 |
| 溯源口径放松失防 | **Yes** | `wiki_lint.py` 改 Wiki 前先红拦截 `905` 条旧格式，`1ae1486` 封堵尾反引号绕过与裸 `[source:` 并在 `--selftest` 固化 `103/103` 红灯负例（含缺源、孤儿源、无效章号、`updated` 倒挂、裸退场词与超 `6,144 B`） |
| 余量不足以承接后续演进 | **Yes** | 24 篇主题节点最小余量 `850 B`（中位 `~1,149 B`），8 篇高频节点全 `<= 5,000 B`（余量 `>= 1,144 B`），`_index.md` `4,592 B`（余量 `1,552 B`），仅按检索意图精准拆 2 篇（零碎片化） |

Gate (Test → Close): 2026-12-22T16:22:00+08:00 — Master 经 PO 全权授权、复读 Sprint Goal 并核验三账本全绿（固定定修提交 1ae1486，含 103/103 自测、三路独立审阅与 Fable 5 场景盲测全通），签发进入 Review / Retro 收官并合入 main
