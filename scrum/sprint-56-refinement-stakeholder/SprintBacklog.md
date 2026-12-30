# Sprint Backlog — Sprint 56 (refinement-stakeholder)

> Started: 2026-12-30 | Branch: claude/sprint-56-refinement-stakeholder-fb2c58 | PO: SeaPawn | SM: Master | Dev: Developer
> Now: Increment 完成自检待交卷：冻结源码 SHA d421b6c 已通过全套 13 项确定性校验与 plugin-validator，推分支开 PR 跑 CI 后停在 Gate (Increment → Test) 前待 Master 独立验收
> Waiting for PO: None（Master 全权统筹 ## 5. Test 独立验收，PR 合并前向 PO 总汇报）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | **冲刺前段顺畅、Stakeholder 轻装前移**：冲刺模板与内核以 Refinement 居中承接 Why 与 What、衔接 Map/HMW 并与 ideo-kernel 精简对齐；Stakeholder 减负并打通前中段调用链，人与 AI 遇难题照着就能先精化、拉外部视角再发散，小改动也不卡仪式。 |
| --- | --- |

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 模板/章节调整导致双端钩子注入或看板解析静默退化，或破坏既有冲刺日志兼容（一手证据：`render.sh:78-80`、`commitments.js:40`、`scrum-board-server.py:71-145` 强依赖现行章节与 Gate 锚点） | 改完模板与解析后，CC 钩子承诺/风险注入、DSH 注入、`scrum-board-server.py` 与 `board_check` 在新模板与既有旧冲刺日志上是否全部零退化且通过全量确定性校验？ |
| `Refinement` 置中与 `What` 衔接 `HMW` 后，小改动反被卡成假仪式，或难题下 AI 仍留逃生门静默跳过发散（一手痛点 + Sprint 37 伪 HMW 教训） | 在「路径清晰小改」与「高不确定难题」对照验证中，是否做到小改无需硬填伪 HMW/冗余图即可直通施工，而难题下 Developer 无法静默跳过发散？ |
| `ideo-kernel` 弱化正文原创区分时误伤版权归属，或热路径负担与 DSH 分片反而加重（仓库授权规则 + DSH 7,200 码点分片上限） | 改后的 `ideo-kernel` 与 `sprint-kernel` 是否保持顶栏/`ATTRIBUTION.md`/单卡文件头版权归属 100% 准确、零 `CC BY-NC-SA` 渗入 `sprint-kernel`，且热路径字数与 DSH 分片数不高于现状？ |
| Stakeholder 前移沦为「改两行也拉代理」的保姆噪音，或冷启动依旧过重（一手实测：`stakeholder.md:6` 强制预载双内核致单次短审耗 160 s / 107k tokens） | 改后的 `stakeholder.md` 与调用线索是否让前段短咨询默认免预载双内核即可轻量启动，且对照测试里仅在高不确定/外部体验节点主动召唤、机械内部小改不打扰？ |

- [x] Gate (Why → What) — 2026-12-30 PO 拍板 Sprint Goal 与 4 条风险并授权启动 Developer 工作树

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO 与 AI 角色开冲刺：## Why 定目标与风险（无门禁）"])
    R["1. 进入 ## Refinement 对齐范围/AC/风险，按需用 ideo-kernel 前段方法，过 Gate Ref→What (PBI-160, PBI-161)"]
    SH["2. 遇盲区/外部体验不确定时，免预载双内核轻装召唤 Stakeholder (PBI-162)"]
    W["3. ## What 承接 ### Map 与按需 ### HMW；小改免仪式直通，难题禁自免跳过发散 (PBI-160)"]
    H["4. ## How / ## Increment / ## Test 顺序推进；双端钩子与看板零退化双兼容新旧日志 (PBI-160, PBI-161, PBI-162)"]
    E(["难题先精化、拉外部视角再发散；小改轻快不卡仪式"])

    PO --> R --> W --> H --> E
    R -. "前段形成性咨询" .-> SH -.-> R
    W -. "关键取舍/外部视角" .-> SH -.-> H
```

### 2.2 Refinement

选中条目：PBI-160, PBI-161, PBI-162

> **同步基线**：工作树已快进对齐本地 `main`（`c90a650`，含 `0f1b833` 常设 PR 边界与 `c90a650` 关闭 `PBI-163`）。本冲刺自身日志暂沿用现行 5 章骨架直至新双兼容解析器合入，避免施工期影响运行中的看板服务。完整 Output / Outcome Done 护栏见 `../ProductBacklog.md`（`§1.3`）。

#### 冻结定案（2026-12-30，PO 拍板 S1 无序号模板 + Master 经授权锁定 5 项开放点）

1. **`PBI-160` 模板骨架（采纳 PO 拍板的 S1 全篇无序号 5 门方案）**：
   - 章节顺序：`## Why`（`### Sprint Goal` / `### Risk & Fear Questions`，**不设门禁**）→ `## Refinement` + `- [ ] Gate (Refinement → What)` → `## What`（`### Map` / `### HMW`）+ `- [ ] Gate (What → How)` → `## How` + `- [ ] Gate (How → Increment)` → `## Increment` + `- [ ] Gate (Increment → Test)` → `## Test` + `- [ ] Gate (Test → Close)`。
   - **双兼容硬要求**：`render.sh`、`commitments.js`、`scrum-board-server.py`、`scrum-board-template.html`、`scripts/board_check/` 必须零退化同时兼容新无序号模板（`Refinement → What`、`## How`/`## Increment`）与既有旧 5 章有号日志（`Why → What`、`## 2. What`/`## 3. How`/`## 4. Increment`）。
   - **双轨 HMW 与堵死自免逃生门**：模板 `### HMW` 保持零注释零占位行；`sprint-kernel/SKILL.md` 明写「路径清晰低风险小改可留空/省略 `Map` 与 `HMW` 直通 `How`；凡 `Risk & Fear Questions` 已标风险或存在设计/架构/体验不确定性或方案分歧时，必须先写中立 `HMW`（外链 `../ideo-kernel/methods/how-might-we-questions.md`，严禁复制正文、守住零 `CC BY-NC-SA`）再进 `How` 发散比选，禁止 Developer 自行豁免跳过（豁免须在 Gate 由 PO 明确放行）」。
   - 范围边界：仅 `sprint-backlog-template.md` 去序号；`product-backlog-template.md` 与 `ideo-backlog-template.md` 维持原样。
2. **`PBI-161` `ideo-kernel` 精简与阶段对齐**：
   - 方法目录 5 篇原标 `Why` 方法全转 `Refinement`（`Interview for Empathy`、`Scope the Challenge`、`Point of View` → `Refinement`；`Journey Map`、`Why-How Laddering` → `Refinement, What`），且 **`How Might We Questions` 由 `—` 改为 `What`**；同步对应单卡 `Use Before` 与 `§2.1` → `### Map` 引用。
   - `## Use Protocol` 精简为 2 条（合并「读全卡/路径清晰免仪式」与「先观察现象/盲区直问 PO」），移除正文「38 vs 4 原创」反复区分表述；顶栏 `> Source:`/`> License:`、`ATTRIBUTION.md` 与 42 篇单卡文件头原样保留零版权漂移。
   - 热路径与 DSH 分片基线：`ideo-kernel/SKILL.md` 严格小于现状 18,190 B / 16,925 cp 且 ≤3 分片；`sprint-kernel/SKILL.md` 维持 ≤2 分片（现状 13,077 B / 12,073 cp / 2 分片）。
3. **`PBI-162` Stakeholder 减负与前中段调用链**：
   - `agents/stakeholder.md`：L6 默认不预载双内核（仅 prompt 明确要求审查方法论规约本身时按序加载 `ideo-kernel` → `scrum-kernel`）；L3 与 L25–26 拓宽覆盖前中段形成性咨询（问题、风险、Refinement、方案草稿、原型）；L29 正向写明前中段 PO/SM/Dev 皆可发起形成性咨询、正式 Sprint Review 仅 PO/SM 发起；`# Identity`（L8–21）原样保留。
   - 调用链：`sprint-kernel/SKILL.md` 接住 SGEP `Refinement` 原文下的 Stakeholder 参与及前中段节点；`commands/{master,developer}.md` 仅在 `# Code of Conduct` 各补 1 条精炼线索（不动 `# Identity` 原文），明确机械内部小改不打扰；`dsh/src/index.js:66` 放宽支持按当下问题动态赋身份而不限于 `§2.1` 表；同步更新 `docs/quick-start{,.zh-CN}.md` Stakeholder 提示。

#### 冻结 Size 与验收标准（AC）

| PBI | Size | 冻结验收标准 |
| --- | :---: | --- |
| `PBI-160` | **M** | `AC-1`：S1 无序号纯骨架模板落地且零 HTML 注释；双端钩子、看板服务/HTML、`board_check` 对新无序号日志与旧 5 章日志全部零退化并通过全量确定性测试；`sprint-kernel` 零 `CC BY-NC-SA` 且写死双轨 HMW/防自免规则；方法卡与双语 `quick-start` 同步且 `check_docs.py` 全绿 |
| `PBI-161` | **S** | `AC-2`：`ideo-kernel/SKILL.md` `Use Protocol` 精简为 2 条且正文不再区分 38 vs 4、6 篇方法 `Sprint Stage` 与单卡引用同步完成；顶栏/`ATTRIBUTION.md`/单卡文件头版权 100% 准确；`ideo-kernel` 字节/码点严格低于 18,190 B / 16,925 cp（≤3 分片），`sprint-kernel` 维持 2 分片 |
| `PBI-162` | **S** | `AC-3`：`stakeholder.md` 默认免预载双内核、覆盖前中段形成性咨询并正向区分前中段 vs 正式 Sprint Review 权限且 `# Identity` 0 改动；`sprint-kernel`、`master.md`、`developer.md`、`dsh/src/index.js:66` 与双语 `quick-start` 打通前中段召唤且明禁机械小改噪音 |

#### 冻结 `## 5. Test` 门槛（T1 + 云端 CI）

- **Developer 本地自检（`## 4. Increment`）**：跑通 `AGENTS.md` 全套确定性校验 + 新增新旧冲刺日志双兼容/体积分片回归断言，本地 commit 完成后按 `AGENTS.md`（`0f1b833`）常设授权推送冲刺分支并向 `main` 开 PR 跑 Ubuntu CI，留空 `## 5. Test` 交回 Master。
- **Master 独立验收（`## 5. Test`）**：1 轮对抗 diff 审查（只修 P0/P1）+ Ubuntu CI 全绿 + `T1` 轻量对照验证（纯公开插件禁用私有 `wiki`，1 组清晰小改 + 1 组高不确定难题，核实 Risk #2 / Risk #4）。

- [x] Gate (What → How) — 2026-12-30T20:00:48+08:00 PO 拍板 S1 无序号模板定案，Master 签发 What → How

## 3. How

| Done | Slice | Actionable Plan |
| :---: | --- | --- |
| ✓ | S1: 无序号冲刺模板、方法卡与双语指南同步 (PBI-160) | 按 S1 重写 `plugins/ideo-scrum/template/sprint-backlog-template.md`（无序号 6 节 5 门纯骨架），同步去序号章节引用至 `sprint-kernel/methods/{end-state-goal,risk-questions,sprint-map}.md` 与双语 `docs/quick-start{,.zh-CN}.md`（EN/ZH 结构严格一致） |
| ✓ | S2: 双端钩子与看板新旧日志双兼容解析 (PBI-160) | 在 `hooks/lib/render.sh`（守 POSIX `dash+mawk` 禁区）与 `dsh/src/commitments.js` 的 `isPastChapter1` 补入 `refinement`/`精化`；升级 `scrum-board-server.py`、`scrum-board-template.html`、`scripts/board_check/` 语义识别 `## How`/`## Increment`/`## Refinement`/`## What`（兼容旧 `## 2.`/`## 3.`/`## 4.`）、`WatcherSnapshotState` 闭合锚点，以及首槽兼容 `refinement-what`（`Ref→What`）与旧 `why-what`（`Why→What`） |
| ✓ | S3: ideo-kernel 使用协议精简与阶段对齐 (PBI-161) | 精简 `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md` `## Use Protocol` 为 2 条并移出正文 38 vs 4 原创区分，更新 5 篇 `Why` 方法为 `Refinement`、`How Might We Questions` 为 `What`，同步 `interview-for-empathy.md` / `scope-the-challenge.md` / `journey-map.md` 引用，严守顶栏/`ATTRIBUTION.md`/42 篇单卡版权头 0 漂移 |
| ✓ | S4: Stakeholder 减负与前中段调用链打通 (PBI-162, PBI-160) | 更新 `agents/stakeholder.md`（L3、L6 默认免预载双内核、L25–26 形成性咨询、L29 正向权限边界，不动 `# Identity`）、`sprint-kernel/SKILL.md`（frontmatter、`Refinement` 行、双轨 `What`/`HMW`/`Ideate` 防自免条款与前中段 Stakeholder 线索，保 SGEP 逐字摘录与 2 分片上限）、`commands/{master,developer}.md`（仅 `# Code of Conduct` 各补 1 条且禁机械小改噪音）、`dsh/src/index.js:66` 与 `dsh/src/chunks.js:10` |
| ✓ | S5: 模板、双兼容与体积分片回归及全量自检 (PBI-160, PBI-161, PBI-162) | 更新 `dsh/test/bundle.test.mjs` 的 S1 模板强断言并增补 `ideo-kernel` 缩容与 `sprint-kernel` ≤2 分片/零 `CC BY-NC-SA` 断言；在 `hooks_test/`、`dsh/test/commitments.test.mjs`、`scripts/board_check/` 与 `scrum-board-server.py --selftest` 补齐无序号新模板与旧 5 章日志双兼容回归；跑通 `AGENTS.md` 全套确定性校验并在 `## 4. Increment` 留痕 |

#### 关键实现护栏（含 Master 开工前预审 3 P0 / 3 P1 硬护栏）

- **P0-1（`## How Might We` 防误匹配 + 4 处锚点统一）**：`HOW_SECTION_RE` 收紧 `How` 后继边界为 `^##[ \t]+(?:(?:[34]\.[ \t]*)?How(?=[ \t]*(?:$|[^A-Za-z0-9 \t]))|3\.(?![ \t]*(?:What|Refinement|HMW)(?:$|[^A-Za-z])|[ \t]*How[ \t]+[A-Za-z]))`（`re.I`，杜绝误命中 `## How Might We` / `## How to ...`），`scrum-board-server.py` 与 `scripts/board_check/how_table.py` 统一复用；`HOW_CLOSE_ANCHOR_RE` 与 `_is_how_close_anchor` 同步支持 `## Increment` / `## 4.`（排除 `## 4. How`、兼容 `## 5. Increment`），若调 `staleReason` 同步自测。
- **P0-2（`sprint_selected_items()` 逐节回落防空节截断）**：`scrum-board-server.py` 与 `scripts/board_check/parser.py` 改为按候选节顺序逐节尝试——先扫 `## Refinement` / `## 精化`（有条目或命中显式行即返）→ 再扫 `## What` / `## 2.` → 回落无外层 H2 的 `### 2.[12]`（保留 `selftest_core.py` B2 回归）。
- **P0-3（`sprint_gates()` 恒定 5 门 + `emptyPlaceholder` + 双语 `gateShort`）**：`_SPRINT_GATE_CORE` 接 `Refinement|Why|What|How|Increment|Test`，`sprint_gates()` 恒返 5 门（首槽混写时 `refinement-what` 优先，仅显式 `Why → What` 时输出 `why-what`，空文档/`emptyPlaceholder` 一致默认 `refinement-what`）；`scrum-board-template.html` `zh`/`en` 两处 `gateShort` 同步映射 `'refinement-what': 'Ref→What'` 与 `'why-what': 'Why→What'`。
- **P1-4（DSH 描述 ≤480 字符 + SGEP 逐字摘录禁区 + Part 2 分片预算）**：`dsh/src/chunks.js:10` 压缩措辞补 `Refinement` 严格 `<= 480` 字符；`sprint-kernel/SKILL.md:39-59` SGEP 原文摘录 0 改动；新增正文落于 Part 2（L61–84）确保 2 分片且 260 字符深路径渲染 `< 8,192` cp。
- **P1-5（POSIX `mawk` 八进制 + 第三处 `_is_past_chapter_1`）**：`hooks/lib/render.sh` 用八进制分支 `if (htext ~ /^精化($|[ \t:(]|\357\274\232|\357\274\210)/) return 1`（严禁 `[...]` 内写 UTF-8/全角），与 `dsh/src/commitments.js` 及 `scripts/stranger_test/verify.py:188-190` 三处对等。
- **P1-6（遗漏文件与 ≤50 LF 行上限）**：同步更新 `cordis.patch.yml:11`（`preset-stakeholder` `description`）、`docs/quick-start{,.zh-CN}.md:32-58`（含 L46 去章号且 EN/ZH 结构 1:1）、`ideo-kernel/methods/design-guidelines.md:28`（仅改 MIT `Use Notes`，不动 `Cleaned Transcription`）；`sprint-kernel/methods/{end-state-goal,risk-questions,sprint-map}.md` 原地改写并严守 `<= 50` LF 行上限；`commands/{master,developer}.md` 与 `agents/stakeholder.md` 的 `# Identity` 逐字不动；`scrum/ScrumBoard.html` 全程不触碰。

- [x] Gate (How → Increment) — 2026-12-30T20:10:00+08:00 Master 经 PO 全权授权预审通过并放行开工（含 3 P0 / 3 P1 护栏入账；施工期本地提交，交卷进 Test 时按 AGENTS.md 常设授权推送特性分支开 PR 跑 CI）

## 4. Increment

- **冻结源码提交**：`d421b6c`（基于本地 `main` `c90a650`，32 files changed, +596/-164；`scrum/ScrumBoard.html` 0 改动；`# Identity` 逐字不动；`sprint-kernel/SKILL.md:39-59` SGEP 摘录 0 改动；顶栏/`ATTRIBUTION.md`/42 篇单卡版权头 0 改动）。
- **核心交付与 3 P0 / 3 P1 护栏闭环**：
  - `S1 (PBI-160)`：`sprint-backlog-template.md` 落盘 S1 无序号纯骨架（`## Why` 无门 → `## Refinement` + `Gate (Refinement → What)` → `## What` 含 `### Map` / `### HMW` + `Gate (What → How)` → `## How` / `## Increment` / `## Test`）；`sprint-kernel/methods/{end-state-goal,risk-questions,sprint-map}.md` 同步去序号且分别维持 **48 / 44 / 44 LF 行**（均 ≤50）；双语 `docs/quick-start{,.zh-CN}.md` 1:1 对齐。
  - `S2 (PBI-160)`：`hooks/lib/render.sh`（纯 LF、POSIX `mawk` 八进制 `\357\274\232` / `\357\274\210`）、`dsh/src/commitments.js` 与 `scripts/stranger_test/verify.py` 三处 `_is_past_chapter_1` 补齐 `refinement`/`精化`；`scrum-board-server.py`、`scrum-board-template.html`（`zh`/`en` 双语 `gateShort`）与 `scripts/board_check/` 落实 P0-1（`HOW_SECTION_RE` 防 `## How Might We` / `## 3. What` 误匹配、`INCREMENT_SECTION_RE` 闭合锚点）、P0-2（`sprint_selected_items` 按 `## Refinement`/`## 精化` → `## What`/`## 2.` → `### 2.[12]` 逐节回落）与 P0-3（`sprint_gates` 恒定 5 门、首槽双兼容 `refinement-what` 与旧 `why-what`、`emptyPlaceholder` 默认 `refinement-what`）；顺手清理 `hooks/hooks.json` 与 `hooks/commitments.sh` 残留 `section 1.2 Sprint Risks` 描述。
  - `S3 (PBI-161)`：`ideo-kernel/SKILL.md` `## Use Protocol` 精简为 2 条、正文去 38 vs 4 原创区分，5 篇 `Why` 方法转 `Refinement`、`How Might We Questions` 改为 `What`；同步 `interview-for-empathy.md`、`scope-the-challenge.md`、`journey-map.md`、`design-guidelines.md`（仅 MIT 注记，零触碰 `Cleaned Transcription`）。
  - `S4 (PBI-162, PBI-160)`：`agents/stakeholder.md` 改为默认免预载双内核、拓宽前中段形成性咨询并正向区分 PO/SM/Dev（前中段）与 PO/SM（正式 Sprint Review）；`sprint-kernel/SKILL.md` 落盘 `Refinement` 行、双轨 `What`/`HMW`/`Ideate` 防自免规则与前中段 Stakeholder 线索（零 `CC BY-NC-SA`）；`commands/{master,developer}.md` 仅在 `# Code of Conduct` 各补 1 条且禁机械小改噪音；`dsh/src/index.js:66`、`cordis.patch.yml:11` 与 `dsh/src/chunks.js:10`（455/480 字符）同步完成。
  - `S5`：新增 S1 模板强断言、热路径体积/分片/版权回归、`Refinement`/`精化` 双端钩子同构、P0-1/P0-2/P0-3 双解析器与 DOM 胶囊标签、S1 `WatcherSnapshotState` 及 `verify._is_past_chapter_1` 回归。

### 开发者本地自检证据（2026-12-30，源码 `d421b6c`）

| 校验项 | 结果 | 关键指标 / 说明 |
| --- | :---: | --- |
| `claude plugin validate --strict plugins/ideo-scrum` & `.` | **PASS** | 2/2 通过（含 `hooks.json` 尾项清理后复验） |
| `node --test "dsh/test/*.test.mjs" "scripts/hooks_test/*.test.mjs"` | **PASS** | 74/74 通过（0 失败；含 `hooks.json`/`commitments.sh` 尾项后复验 `bundle` + `parity-dod-risks` 7/7） |
| `node --test scripts/check_dsh.mjs` | **PASS** | 74/74 通过（0 失败） |
| `node scripts/check_release.mjs` & `--selftest` | **PASS** | v0.10.5 对齐；selftest 12/12 |
| `node scripts/check_pack.mjs` & `--selftest` + `npm pack --dry-run` | **PASS** | 85 entries（`hasTest: false`，零测试/文档/scrum 渗入）；selftest 37/37 |
| `python -X utf8 -I scripts/check_docs.py` & `--selftest` | **PASS** | 53 链接 0 错，EN/ZH 1:1 对齐；selftest 17/17 |
| `python -X utf8 -I scripts/board_check/check.py selftest` | **PASS** | **302/302** 通过（+11 条 Sprint 56 回归，含 `zh`/`en` DOM `Ref→What` 核验） |
| `python -X utf8 -I plugins/ideo-scrum/board/scrum-board-server.py --selftest` | **PASS** | **80/80** 通过（+5 条 S1 `WatcherSnapshotState` / `emptyPlaceholder` / 锚点回归） |
| `python -X utf8 -I scripts/stranger_test/driver.py selftest` | **PASS** | `selftest: ok`（含 `_is_past_chapter_1` `Refinement`/`精化` 6 组用例） |
| `plugin-dev:plugin-validator` 独立结构扫描 | **PASS** | 0 严重问题，158/158 插件相对路径有效；Warning #1 已于 `d421b6c` 收口并复验 |
| 热路径与 DSH 分片实测（Risk #3） | **PASS** | `ideo-kernel`: **17,484 B**（基线 18,190 B, **-706 B**）/ **16,229 cp** / **3 分片**（深路径最大 7,983 cp < 8,192）；`sprint-kernel`: **13,562 B** / **12,543 cp** / **2 分片**（深路径最大 6,987 cp < 8,192）；合计 **31,046 B < 31,267 B 基线（-221 B）**；紧凑描述 `476 / 476 / 455` ≤ 480 |
| `sh -n` + LF 行尾核查（`commitments.sh` / `render.sh`） | **PASS** | 0 语法错，0 CRLF，八进制转义完整 |

> 行为对照验证（Risk #2 / Risk #4 `T1` 轻量探针）与对抗 diff 审阅留待 `## 5. Test` 由 Master 独立执行；`## 5. Test` 保持完全留空。

### Test 返工补丁记录（2026-12-30，源码 `5166ab6`，针对 Master P1-1 / P1-2）

- **改动范围（严格限于解析器/钩子/回归测试 8 文件，+119/-27）**：`plugins/ideo-scrum/board/scrum-board-server.py`、`scripts/board_check/constants.py`、`scripts/board_check/selftest_rules.py`、`plugins/ideo-scrum/hooks/lib/render.sh`、`dsh/src/commitments.js`、`scripts/hooks_test/parity-dod-risks.test.mjs`、`scripts/stranger_test/verify.py`、`scripts/stranger_test/driver.py`。skills / commands / agents / template / docs 及 `scrum/ScrumBoard.html` 全程 **0 改动**，Master `T1` 行为对照证据无漂移沿用。
- **P1-1 收口**：`HOW_SECTION_RE` 增补无序号及 6 章中文 `## 如何做` / `## 方案` / `## 4. 如何做` 并收紧 `## How-to` / `## 3. How-to` 误匹配拒绝；提取共享 `_INCREMENT_HEADING_CORE` 统一 `INCREMENT_SECTION_RE` 与 `HOW_CLOSE_ANCHOR_RE`（支持 `## 增量` / `## 4. 增量` / `## 5. 增量` 且排除 `## 4. 如何做` / `## 4. 方案`），补齐中文 `WatcherSnapshotState` 闭合实测；三处 `_is_past_chapter_1`（`render.sh` POSIX `mawk` 八进制、`dsh/src/commitments.js`、`stranger_test/verify.py`）对等覆盖全部 5 个无序号中文后续标题（`精化|做什么|如何做|增量|测试`）。
- **P1-2 收口**：`REFINEMENT_SECTION_RE`（`scrum-board-server.py` 与 `scripts/board_check/constants.py` 双处）改为 `2(?:\.[ \t]*|[ \t]+)`，确保 `## 2. Refinement` / `## 2. 精化` 正常命中且优先于 `## 2. What`。

| 返工复验项（源码 `5166ab6`） | 结果 | 关键指标 / 说明 |
| --- | :---: | --- |
| `python -X utf8 -I scripts/board_check/check.py selftest` | **PASS** | **304/304** 通过（新增 P1-1 中文/How-to 与 P1-2 `## 2. Refinement` 对齐回归） |
| `python -X utf8 -I plugins/ideo-scrum/board/scrum-board-server.py --selftest` | **PASS** | **82/82** 通过（新增中文无序号/6 章 `WatcherSnapshotState` 与 P1-1/P1-2 回归） |
| `node --test "dsh/test/*.test.mjs" "scripts/hooks_test/*.test.mjs"` | **PASS** | **74/74** 通过（0 失败；覆盖 7 组中文后续标题双端钩子同构） |
| `python -X utf8 -I scripts/stranger_test/driver.py selftest` | **PASS** | `selftest: ok`（`_is_past_chapter_1` 回归扩至 11 组） |
| `python -X utf8 -I scripts/check_docs.py` | **PASS** | 53 链接 0 错 |
| `node scripts/check_pack.mjs` | **PASS** | 85 entries，0 错 |
| `claude plugin validate --strict plugins/ideo-scrum` & `.` | **PASS** | 2/2 通过 |
| `sh -n` + LF 核查（`render.sh`）& `ScrumBoard.html` diff | **PASS** | 0 语法错，0 CRLF（17,932 B）；`scrum/ScrumBoard.html` 0 改动 |

- [ ] Gate (Increment → Test)

## 5. Test

- [ ] Gate (Test → Close)
