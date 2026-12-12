# Sprint Backlog — Sprint 38 (wiki-compiler-cutover)

> Started: 2026-12-12 | Branch: claude/sprint-38-wiki-compiler-cutover-c40ab6 | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 38 Developer
> Now: SM 已审定 ## 3. How、并入 PO 15:26:19 两项补充指令（开启 timed-waiting + 双模板补齐第 5 道 Test 前 Gate）并依书面授权代理签 Gate (How → Increment)，Dev 正在执行 4. Increment（Batches 1–4）
> Waiting for PO: None（PO 于 2026-12-12T15:15:27+08:00 书面全权委托 SM，并于 2026-12-12T15:26:19+08:00 补充开启限时等待模式 timed-waiting；SM 推进至独立 ## 5. Test 完成，严格停在 Gate Test → Close / Sprint Review 前向 PO 报告待整批审定）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 可自演进且有据可查的方法论 Wiki：用遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链维基百科正式替换伴生插件里的过渡规约，每条核心规约都能追到不可变原料或原典出处、单页紧凑易读且跨宿主校验全过，并跑通「新反馈入原料库 → AI 增量编译与 Lint 查矛盾 → diff 审阅」的长期维护闭环——照着就能在日常多项目里按图索骥调用全部方法论，也能随实战经验持续增量演进而不失真。 |
| --- | --- |

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 扫描 4 条大转录与旧记忆时混入已淘汰旧口径或本机隐私 | 预处理抽取与 Analyzer 核查后，最终编译出的 Wiki 是否严格遵循 L0–L3 权威优先级（零回流 Design Sprint / 4 列工作项 / 冲刺常驻 HMW / 旧 scrum/documents/ 口径），且零混入本仓私有工程技、本机路径或个人隐私？ |
| Wiki 编成空泛百科或单页过胖导致检索漏读与双端截断 | 编译产物是否保留顶层高密度导航 + 专题互链页，单页体积控制在跨宿主一次读取友好的紧凑范围（目标 ≤ 6 KB）且满足 DSH < 8,192 cp 分片与 CC/DSH <= 500 / 1024 描述预算，不会比过渡规约更难检索？ |
| 溯源标注流于形式或与 L0 纯原典主插件口径打架 | 是否每条核心规约均挂有可核验出处（raws/、官方原典或经 PO 确认的记忆／转录），并经 Lint／Analyzer 核实零断链、零孤儿页、零与主插件 3 内核／3 命令／3 模板／只读 stakeholder 矛盾？ |
| 增量维护只停在纸面而跑不通真实闭环 | 是否用一条真实新增原料（或隔离夹具演练）实际跑通「新增原料 → 增量编译 → 结构与矛盾 Lint → diff 审阅」全流程，证明未来不靠人工全量重写即可增量更新 Wiki？ |

Gate (Why → What): `2026-12-12T14:54:41+08:00[Asia/Shanghai]` — PO SeaPawn 确认上述 `§1.1 Sprint Goal`、`§1.2` 4 条风险与随期 4 处尾项并放行进入 `2. What` Refinement。定标当时 `§1.1` Sprint Goal 原文快照：「可自演进且有据可查的方法论 Wiki：用遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链维基百科正式替换伴生插件里的过渡规约，每条核心规约都能追到不可变原料或原典出处、单页紧凑易读且跨宿主校验全过，并跑通「新反馈入原料库 → AI 增量编译与 Lint 查矛盾 → diff 审阅」的长期维护闭环——照着就能在日常多项目里按图索骥调用全部方法论，也能随实战经验持续增量演进而不失真。」

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / 实战多项目反馈"])
    AI["AI 角色会话（Master / Developer / Supporter / Stakeholder）"]

    M1["1. 新实践／反馈沉淀为不可变原料档 raws/NN-*.md（附 _schema.md 与 _log.md）(PBI-109)"]
    M2["2. 预处理与 Analyzer 对照 L0–L3 原料及脱敏转录核查增量与矛盾 (PBI-109)"]
    M3["3. 按 raws/_schema.md 增量编译纯英文互链 Wiki（15 子页硬卡 <= 6 KB、挂符号化 Provenance）(PBI-109)"]
    M4["4. 运行 scripts/wiki_lint.py（断链 / 孤儿 / 体积 / 溯源 / L0–L3 反回流 / 脱敏）与双端回归 (PBI-109)"]
    M5["5. SM 独立 Test + veteran-user 外部审阅全绿后，PO 在 Review 整批审定成品与 diff (PBI-109)"]
    M6["6. 日常多项目双端（CC / DSH）启用 ideo-scrum-wiki:wiki，1 次 Read 拿全单页并按图索骥 (PBI-109)"]

    E(["可自演进、有据可查、跨宿主顺手的方法论 Wiki 稳定运转"])

    PO --> M1 --> M2 --> M3 --> M4 --> M5 --> M6 --> E
    AI --> M6
```

### 2.2 Refinement

- **选中条目与估点**：`Selected PBIs: PBI-109`（Developer 独立评估 `Size: L`，单期可控收口，不再拆期）。
- **PO 书面授权记录（`2026-12-12T15:15:27+08:00[Asia/Shanghai]` + `2026-12-12T15:26:19+08:00[Asia/Shanghai]` 补充）**：
  - `15:15:27+08:00` 全权授权原话——「现在我就开始授权。现在我都把后面的工作授权给你。我打算出去逛一会儿。哦，有问题的话向我报告。」结合 PO 同日 `15:03:09+08:00` 既定口径（纯英文 Wiki、开启跨仓记忆脱敏轻捞、做好后由 PO 在 Review 整批通读成品、收官确认后合并发 `v0.9.0`），SM 依 `master-full-delegate` 代理签行 `Gate (What → How)`、`Gate (How → Increment)`、`Gate (Increment → Test)` 并独立完成完整 `## 5. Test`（含 `veteran-user` 外部审阅），**精准停在 `Gate (Test → Close)`（Sprint Review）前向 PO 报告待整批审定，绝不擅自 `merge main`、`v0.9.0` 改号、发版或 `git push`**。
  - `15:26:19+08:00` 两项补充指令原话——①「我希望你补充开启 Sprint 38 的『PO 限时等待授权模式（`timed-waiting`，按 `plugins/ideo-scrum-wiki/skills/wiki/details/gates.md` 现行规约执行）』，还是等到 review 之前，然后……向我报告，停止向我报告就可以。」（若 Review 前遇需 PO 裁决的未授权阻断点，按 `timed-waiting` 附默认推荐方案并设 5 分钟单发 `CronCreate`；Review 前停手报告、不可逆动作永不超时自动放行）；②「我还发现一个超级大 bug。就是我们之前定的是 increment 和 test 之间没有放 Gate，不不不，这个也是要放的……包括说原型和 test 之间也要放这个 Gate……反正就是这两个模板，test 之前都没有 Gate，这个要放的。这个点我希望先这一次就顺手修改掉。」→ 立即并入 Sprint 38 Batch 3 / `RAW-08`：双模板补齐第 5 道 Gate（`sprint-backlog-template.md` 增 `Gate (Increment → Test)`、`ideo-backlog-template.md` 增 `Gate (Prototype → <Next mode or Close>)`），`RAW-01..07` 保持不可变 `0 B`，由 `RAW-08` `supersedes_or_tensions` 正式覆盖旧「4 Gate / Test 前无门禁」条款并全仓同步（Wiki、`docs/quick-start*.md`、`docs/glossary.md`、`README*.md`、`scripts/board_check/check.py` 与 `scripts/wiki_lint.py` 反回流校验）。
- **已拍板的双平面架构与 4 项综合决定**：
  1. **分发产物面 vs 仓内编译维护面物理分离**：
     - **分发产物面（入 CC 插件与 `npm pack`）**：`plugins/ideo-scrum-wiki/skills/wiki/SKILL.md`（纯英文，frontmatter 严守 `name` + `description <= 500` 字，正文兼任顶层全流程总图 + 分类 `_index` 目录 + 规则句柄总览，DSH 自动切分均 `< 8,192 cp`）+ **`15` 篇纯英文 `details/*.md`**（保留 `details/` 目录名兼容全部外部脚本与公开文档；仅拆分超 `6 KB` 的两页：`roles.md` → `roles.md` + `orchestration.md`，`sprint.md` → `sprint.md` + `verification.md`，**15 个子页全部硬卡 `<= 6,144 B`**，跨宿主单次 `Read` 拿全且免疫 DSH `8,192 cp` 剪枝）。
     - **仓内维护面（不入 `docs/` 与双端发布包）**：`raws/_schema.md`（LLM-Wiki 第三层 Schema：L0–L3 权威优先级、子页 frontmatter、符号 Provenance ID 语法、`CONFLICT:` / `was X until <date>` 标注规范、`Ingest → Compile → Lint → Analyzer → Diff` 作业流）+ `raws/_log.md`（`## [YYYY-MM-DDTHH:MM:SS+08:00] ingest|compile|lint | ...` 演进流水账）+ 不可变 `raws/01..NN-*.md`。
  2. **互链与符号化 Provenance 契约**：
     - `details/*.md` 顶部统一配轻量化 YAML frontmatter（`name`、`description`、`sources`、`updated`）；
     - 跨页互链统一锚定 Skill 根目录写 `` `details/<slug>.md` ``（`SKILL.md` 可用 Markdown 相对链接 `[details/<slug>.md](details/<slug>.md)`），**严禁跨出插件根的 `../` 逃逸链接**；
     - 核心规约挂稳定符号化 Provenance（`[RAW-04 §1.2]`、`[SG2020]`、`[SGEP-2026.1]`、`[Bootleg-2018]`、`[RETRO:<slug>]`），**严禁把本机路径、用户名、外部私有项目名（如兄弟仓名）写入公开分发 Wiki**，由仓内 `scripts/wiki_lint.py` 机械反查所有符号 ID 对应实存锚点。
  3. **真实增量闭环（`RAW-08`）+ 跨仓实战记忆脱敏精炼**：
     - 已封板 `RAW-01..07` 保持不可变一字不改；先基于 `RAW-01..07` + L1 4 条仓外脱敏转录对照 + L2 过渡 `wiki` 14 份清账编译基线 Wiki，再正式封板 **`raws/08-sprint-methods-test-dispatch-and-field-lessons.md`（`RAW-08`）** 真实跑通一次 `ingest → compile → lint → diff` 增量更新并记入 `raws/_log.md`（同时在 `scripts/wiki_lint.py --selftest` 保留隔离变异夹具自动化回归）。
     - `RAW-08` 承接：① Sprint 37 `sprint-kernel/methods/` 3 篇原创 MIT 归位与去冲刺 HMW 终态；② `47c14b4` Dev 第 4 章末硬停手留白第 5 章与 Master 四手段 `5. Test` 调度；③ PO `15:03` 批准从跨仓实战记忆脱敏提炼的通用方法论原则（验收只缩范围不跳真检、检验闸门须先在真/变异反例亮红灯并明示盲区、先非考试集试跑再正式验收、AC 全过 ≠ 自动绿灯、决定判据语义的路线先过 PO 检查点、不用会话数作 `Size` 单位、写产品日志先听 PO、日志与产物提交分开、AI 守原则直说提醒、`compact` 保留重点 + 不乱打扰在忙会话 + 合并人工确认点），**严格按奥卡姆剃刀自然融入对应页面、不膨胀句柄、100% 去除私有项目名与本机路径**。
  4. **4 处随期小尾项闭环（同步纳入 `ideo-kernel/SKILL.md:21`）**：
     - `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md`：校准 `:21`（去旧 `"and archive them at Sprint Review"` 张力，改为中立原典表述）与 `:22`（去旧 `"with no stage gates between modes"` 张力），顺修 `:8-9`（Sprint 35 `N3`）与 `:56`（Sprint 37 `N2` `"target Sprint experience flow"`）；
     - `plugins/ideo-scrum/skills/ideo-kernel/methods/cross-domain-reference-scan.md:42`：旧 `scrum/documents/` 校准为 `docs/` 与 `scrum/sprint/`；
     - `scripts/check_dsh.mjs`：收口 Sprint 37 `N1`（清理 `rel.includes('<')` / `readdirSync` / 全路径 `..` 检查）与 Sprint 35 `N6`，并在 Test 11 增补 **CC `commitments.sh` + DSH `dsh/commitments.js` 双端 `scrum/sprint/` 三形态归档（`sprint-00-closed.md`、`SprintBacklog.md`、`sprint-99-dir/SprintBacklog.md`）零污染隔离负例**；
     - 若新增 `orchestration.md` / `verification.md`，同步校准 `README*.md`、`docs/`、`ATTRIBUTION.md` 与 `check_docs.py` 对应链接。
- **范围红线（不做 / 冻结）**：
  - 不做 `PBI-111`（自动做梦）、`PBI-124`（看板+图标）、`PBI-100`（DSH 原生重构）；
  - 全部 38 篇 Bootleg `Cleaned Transcription`、5 篇 `modes/*.md`、SG2020/SGEP 摘录（含 `sprint-kernel` 2,501 字内联原典）、`dsh/chunks.js`、`AGENTS.md`/`CLAUDE.md` 与 `0.8.2` 版本号保持 **`0 B`**（`v0.9.0` 改号发版留 38 Review 验收后单独提交）；
  - L1 4 条本地 `.jsonl` 转录的预处理脱敏中间文本一律输出至仓外临时目录，严禁入库或入包；`raws/` 继续排除在 `docs/` 与双端发布包外。
- **DoD 基线与冻结 `## 5. Test` 通过线（`tests-criteria-first`）**：
  - 完整适用 [ProductBacklog.md §1.3](../ProductBacklog.md)（不弱化任何标准）；Developer 完成 `4. Increment` 与第 4 章自检后**必须保持 `## 5. Test` 完全留空硬停手交回 Master**，由 SM 独立执行正式 `## 5. Test`：
    1. `claude plugin validate --strict` 三处（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）全 PASS；`plugin-dev:plugin-validator`（显式 `model: haiku`）0 阻塞 / 0 警告。
    2. `node --test scripts/check_dsh.mjs` 全绿（含新增 Test 11 双端 `scrum/sprint/` 三形态归档零污染负例、`< 8,192 cp` 分片、描述预算与子文档相对链接实存）；`npm pack --dry-run --json --ignore-scripts` 核实包含全部 16 份编译 Wiki 文件且 **`0` `raws/` / `0` 临时转录 / `0` `hooks/`** 混入。
    3. `python -X utf8 -I scripts/wiki_lint.py check` **0 错 0 警告**（15 子页 100% `<= 6,144 B`、100% 核心规约挂可解析 Provenance、0 孤儿页、0 断链、0 跨插件 `../` 逃逸、0 淘汰口径回流、0 本机路径/私有仓名/凭据）；`python -X utf8 -I scripts/wiki_lint.py --selftest` 全部正反例全绿（含变异反例证明每条 Lint 规则均会真实亮红灯）。
    4. `python -X utf8 -I scripts/check_docs.py`（0 错）与 `--selftest`、`scripts/board_check/check.py selftest`、`scripts/stranger_test/driver.py selftest` 均全绿；`sh -n` 双 hook OK 且双端 `commitments` 同构通过。
    5. 真实增量闭环（`RAW-08` `ingest → compile → _log.md → wiki_lint.py → diff`）证据完整；干净上下文 Analyzer 对照 `raws/` 与 4 条仓外脱敏转录核查 0 实质漏料与 0 L0–L3 冲突；独立只读 diff 复核子代理确认冻结原典 `0 B` 与 0 阻塞缺陷；新鲜只读 `veteran-user` stakeholder 审阅新 Wiki 检索顺手度 0 阻塞。

Gate (What → How): `2026-12-12T15:18:00+08:00[Asia/Shanghai]` — SM `# [master]-[main]-[manage sprint]` 依 PO SeaPawn `2026-12-12T15:15:27+08:00` 书面全权授权（结合 PO `15:03:09` 既定四项口径）代理签行，锁死上述 `2.1 Map`、`2.2 Refinement`（`Size: L`）与冻结 `## 5. Test` 通过线，放行 Sprint 38 Developer 同步本地 `refs/heads/main`（`037639f`）并起草纯 Scrum 轻量 **`## 3. How`**（仅授权修改并提交本冲刺日志 `SprintBacklog.md`，严禁提前改动业务/插件/脚本源码或跨过 `Gate (How → Increment)`）。放行当时 `§1.1` Sprint Goal 原文快照：「可自演进且有据可查的方法论 Wiki：用遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链维基百科正式替换伴生插件里的过渡规约，每条核心规约都能追到不可变原料或原典出处、单页紧凑易读且跨宿主校验全过，并跑通「新反馈入原料库 → AI 增量编译与 Lint 查矛盾 → diff 审阅」的长期维护闭环——照着就能在日常多项目里按图索骥调用全部方法论，也能随实战经验持续增量演进而不失真。」

## 3. How

`2. What` 已锁死双平面架构、15 子页切分与 `RAW-08` 增量闭环路线，不存在多路线分歧，免开额外 `Ideate`，直接给出够开工即止的轻量涌现方案（不设 4 列工作项表）：

### 3.1 仓内维护面与符号化 Provenance 契约（`raws/`，不入发布包）

- **`raws/_schema.md`（LLM-Wiki 第三层编译与维护规范）**：
  - **L0–L3 权威覆盖铁律**：冲突时严格上层覆盖下层（L0 主插件只读原典与骨架 > L1 `raws/01..NN-*.md` + 4 条仓外脱敏拍板转录 > L2 过渡 14 份 `wiki` 清账 + 本仓及 PO 批准跨仓脱敏通用原则 + `ProductBacklog.md` + `scrum/sprint/sprint-28..37*.md` + `docs/ExpertNotes.md` > L3 `references/` 结构蓝本与 `docs/` 术语）。
  - **Frontmatter 与跨宿主体积硬预算**：
    - `SKILL.md` frontmatter **严格仅保留 `name: wiki` 与单行双引号 `description`（`<= 500` 字符）**，100% 兼容 `dsh/index.js:128` 与 `check_dsh.mjs:72,180`；`SKILL.md` 正文保持 `10–13 KB`（`> 8,192 cp`，DSH 自动无损切为 2 片且每片 `< 8,192 cp`，满足 `check_dsh.mjs:209,229` 分片与剪枝正控断言）。
    - `details/*.md` 全部 15 个子页统一配 4 键 YAML frontmatter（`name: <slug>` 与文件名一致、单行双引号 `description`、`sources: [...]` 非空符号 ID 列表、`updated: "YYYY-MM-DD"`），单页物理字节硬卡 **`<= 6,144 B`（`6 KB`）**，跨宿主单次 `Read` 免截断。
  - **符号化 Provenance ID 与锚点解析规则**（零跨插件相对链接、零本机路径）：
    - `RAW-NN` / `RAW-NN §X.Y` → 反查 `raws/NN-*.md`（`id: RAW-NN`、`status: immutable-raw` 及对应 `## X.` / `### X.Y` 标题实存）；
    - `SG2020`、`SGEP-2026.1`、`MiniGuide-2010`、`Bootleg-2018` → 反查 `ATTRIBUTION.md` 已登记原典（凡含原典逐字引述的子页保留顶部 `> Source:` / `> License:` 两行并与 `ATTRIBUTION.md` 对齐）；
    - `S<28..37>` → 反查 `scrum/sprint/sprint-<NN>-*.md`；`RETRO:<slug>` → 仅允许引用 `raws/_schema.md` 登记的通用脱敏方法论记忆 slug（绝不出现 `S:\SeaPawn-Memory\` 或兄弟私有仓名）；
    - 演进更替统一写 `(was X until YYYY-MM-DD, [RAW-NN])`，未决张力标 `CONFLICT: ...`。
  - **增量维护五步 SOP**：`1. 新增 immutable-raw 原料档（声明 supersedes_or_tensions）→ 2. 按 _schema.md 增量改写受影响子页与 SKILL.md _index 并追加 raws/_log.md → 3. 跑 scripts/wiki_lint.py check → 4. 干净上下文 Analyzer 对照新原料核查零漏料零矛盾 → 5. git diff 审阅提交`。
- **`raws/_log.md`**：按 `## [YYYY-MM-DDTHH:MM:SS+08:00[Asia/Shanghai]] <ingest|compile|lint> | <summary>` 仅追加记录每次原料入库、编译与体检。

### 3.2 分发产物面 16 文件纯英文互链 Wiki 映射（`plugins/ideo-scrum-wiki/skills/wiki/`）

- **`SKILL.md`（入口总图 + 分类 `_index` 目录 + 规则句柄总览）**：顶部保留全流程 `flowchart TD`、阅读协议（先扫 `_index` 再按需 `Read` `details/<slug>.md`、`CONFLICT:` 语义、有意偏离记入冲刺第 4 章或对应 IDEO 章）；中部设 5 大领域分类 `_index`（覆盖全部 15 个 `details/*.md` 的一句话职责与触发时机）及带 `[Provenance]` 的紧凑规则句柄。
- **15 篇 `details/*.md`（纯英文、全员 `<= 6,144 B`、跨页互链统一锚定 Skill 根写 `` `details/<slug>.md` ``、零 `../` 逃逸）**：
  1. **超 `6 KB` 双页拆分**：
     - `roles.md`（五方权责表、`role-entry` 按序加载、工具子代理免背三核、CC/DSH 物理真开关、只读 `stakeholder`、`supporter-relay` 0 决策纯传话）+ 新增 **`orchestration.md`**（`master-context-first` 护上下文、`<= 30` 词派单与锁范围禁开多余 `Workflow`、1–2 文件直做 vs 独立/共享 Dev、`po-as-developer`、`master-full-delegate` 100% 权力上限、不乱打扰在忙会话）；
     - `sprint.md`（1:1 分支、`sprint-splitting` 按串行验证与防乱切分、起草前原典与 `sprint-kernel/methods/` 3 篇 MIT 方法必读、`lightweight-how` 去 4 列表、检查点与随时拉站会、`direct-file-review`、路线涉判据语义先过 PO 检查点、日志与产物提交分开）+ 新增 **`verification.md`**（`tests-criteria-first` 冻结通过线、验收只缩范围不跳真检、检验闸门先在真/变异反例亮红灯并明示盲区、先非考试集试跑再正式验收、Dev 第 4 章末硬停手留空 `## 5. Test`、Master 四手段 `5. Test` 调度、AC 全过 ≠ 自动绿灯、三账实证与 `check-script-misses`）。
  2. **其余 11 页就地编译升级（注入 frontmatter、跨页互链、符号 Provenance 与脱敏通用原则，奥卡姆剃刀去模板复读废话，不膨胀句柄）**：
     - `gates.md`（4 道冲刺 `Gate` + 4 道 IDEO 模式 `Gate`、AI 守原则直说提醒、`timed-waiting` 5 分钟单发软门禁与不可逆硬熔断）；
     - `goal-fixed.md`（固定承诺 vs 灵活计划、单行承诺表与护栏/风险零推理提取契约、起草 Goal 前必读全原典）；
     - `product-log.md`（写产品日志先听 PO、空白页共情禁 `TBD`、事实自查并合并人工确认点带推荐项提问、全局 DoD、角色卡与顶层人机图禁技术详设、`numbers-not-ranks`、`status-lives-here`、不用会话数作 `Size` 单位、`acceptance-written-once`）；
     - `refinement.md`（`team-before-what` 进 `What` 前开齐团队与各 worktree、`§2.1` 按需纯体验 Map 零 HMW、`§2.2` Scrum 自由精化）；
     - `handoff.md`（`log-is-the-handoff`、`compact` 保留重点、跨会话/跨工具接力与超范围 `handback`）；
     - `closing.md`（Review 压缩入 `scrum/sprint/`、产品日志保鲜、Retro 单条独立记忆、单提交收官与 worktree 安全退出顺序、对外动作显式授权）；
     - `ideo-ending.md`（1–2 方法内联 vs 顶层并列长驻 `scrum/ideo-*/`、`Define` 双轨 `POV+HMW`、空白子代理隔离发散碰撞品味不诱导投票、Review 动作无归档文档 + Retro 记忆 + 无 Tag 整夹删净）；
     - `board.md`（无状态派生、忽略 `scrum/sprint/`、`## 2. What` 两级确定性抽取与 `\u003c` 转义）；
     - `folders.md`（极简 `scrum/` 5 项布局与大参考文档归 `docs/`）；
     - `names.md`（核心术语表与纯骨架模板 vs 工作约定边界）；
     - `departures.md`（唯一 1 条 `only-po-human` 偏离表，**严守 `Here` 与 `Why` 列与 `README.md` `"How it differs from textbook Scrum"` 逐字一致**以通过 `check_docs.py`）。

### 3.3 仓外转录脱敏与结构／矛盾校验器（`scripts/wiki_lint.py`）

单文件 Python 标准库脚本（`python -X utf8 -I scripts/wiki_lint.py`），零外部依赖：
- **`sanitize-transcripts --out-dir <external-temp-dir>`**：硬校验输出路径位于仓库根之外（指向仓内直接拒绝退出）；流式读取 4 条 L1 `.jsonl`（主 SM 会话 `f646fa49...` 截取 Sprint 35–37 窗口 + Sprint 35/36/37 三条 worktree 会话），仅抽取 `user` / `assistant` 对话正文，剥离全部 `tool_use` / `tool_result` / `attachment` / `api-request*` 块，并正则抹除 Windows/POSIX 本机路径、用户名、令牌/密钥、提供方地址与兄弟私有仓名。
- **`check`**：机械执行 7 类零容忍校验（任一违规输出 JSON 诊断并 `exit 1`）：① `SKILL.md` 双键 frontmatter（`description <= 500`、`> 8,192 cp`）与 15 子页 4 键 frontmatter + **`<= 6,144 B`** + UTF-8 无 BOM 纯 LF；② `SKILL.md` 对 `details/*.md` 100% 覆盖（0 孤儿页）、0 断链、0 `../` 逃逸；③ 每条核心规约与 `sources` 的符号 Provenance ID 100% 反查到实存 `raws/NN-*.md` 标题锚点或 `ATTRIBUTION.md` / `scrum/sprint/`，以及 `raws/{_schema,_log}.md` 合规；④ L0–L3 反回流禁词扫描（拆分旧词防脚本自命中，保留 `departures.md` 与无头 `IDEO_SCRUM_RULES=off` 合法语境）；⑤ 0 本机路径／用户名／兄弟私有仓名／凭据；⑥ `plugins/ideo-scrum/**` 对 `wiki|memory|rules-layer` 0 反向引用；⑦ `package.json` `files` 0 `raws/` 混入。
- **`--selftest`**：在临时隔离目录拷贝合法基准夹具，逐项注入 10+ 组变异反例（超 `6 KB`、孤儿页、断链、`../` 逃逸、伪造 `RAW-99` / `§9.9`、淘汰旧词回流、本机路径与兄弟仓名泄漏、`SKILL.md` frontmatter 越界、CRLF/BOM、L0 反向引用）与近邻合法正例，证明每道闸门在真反例上必亮红灯且对合法近邻句零误伤。

### 3.4 分批施工与真实增量编译闭环顺序（放行后执行）

1. **Batch 1 — 4 处随期小尾项与双端 `scrum/sprint/` 负例守卫**：
   - 修改 `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md:8-9,21-22,56` 与 `methods/cross-domain-reference-scan.md:42`（严守 38 篇 Bootleg `Cleaned Transcription`、5 篇 `modes/*.md`、SG2020/SGEP 摘录、`dsh/chunks.js`、`AGENTS.md`/`CLAUDE.md` 与 `0.8.2` 版本号 **`0 B`**）；
   - 修改 `scripts/check_dsh.mjs`（收口 Sprint 37 `N1` 与 Sprint 35 `N6`，在 Test 11 补齐 CC `commitments.sh` + DSH `dsh/commitments.js` 对 `scrum/sprint/{sprint-00-closed.md,SprintBacklog.md,sprint-99-dir/SprintBacklog.md}` + 活跃冲刺的三形态零泄漏零假多冲刺隔离负例）并跑通 `node --test scripts/check_dsh.mjs`。
2. **Batch 2 — 维护面落盘、L1 转录脱敏核查与 `RAW-01..07` 基线 Wiki 编译（独立本地 Commit A）**：
   - 落盘 `raws/_schema.md`、`raws/_log.md` 与 `scripts/wiki_lint.py` 并跑通 `--selftest`；
   - 导出 4 条 L1 脱敏转录至仓外临时目录，核对 `RAW-01..07` 与过渡 14 份 `wiki` 保留／改写／作废清单；
   - 编译基于 `RAW-01..07` 的基线 `SKILL.md` + 15 篇 `details/*.md`，同步更新 `ATTRIBUTION.md`、`README*.md`、`docs/{glossary,maintaining*,quick-start*}.md` 对应链接（`check_docs.py` 全过），通过 `wiki_lint.py check` 后**单独提交基线编译 Commit A**（`RAW-01..07` 保持 `0 B`）。
3. **Batch 3 — 封板 `RAW-08` 并真实跑通增量编译闭环（独立本地 Commit B）**：
   - 新建不可变 `raws/08-sprint-methods-test-dispatch-and-field-lessons.md`（`RAW-08`），承载 Sprint 37 3 篇冲刺 MIT 方法归位、`47c14b4` Dev 硬停手与 Master 四手段 `5. Test` 调度、以及 PO 批准的跨仓脱敏通用实战原则；
   - 严格按 `raws/_schema.md` 五步 SOP 对受影响页面与 `SKILL.md` 执行增量编译、挂 `[RAW-08 §...]` 溯源并追加 `raws/_log.md` 记录；
   - 跑全套开发者自检（`wiki_lint.py check` & `--selftest`、`claude plugin validate --strict` 三处、`check_dsh.mjs`、`npm pack --dry-run`、`check_docs.py` & `--selftest`、`board_check selftest`、`stranger_test selftest`、`sh -n` 双 hook、全部冻结原典 `0 B` diff 校验）后**单独提交增量编译 Commit B**，使 `git diff Commit-A..Commit-B` 留存可逐行审阅的真实增量闭环证据。
4. **Batch 4 — 第 4 章自检续接记录与第 5 章前硬停手**：
   - 清理仓外临时脱敏转录文件，在 `SprintBacklog.md` `## 4. Increment` 完整记入提交链、14 → 16 页清账、增量闭环 `diff` 证据与开发者自检摘要并提交日志，**严格保持 `## 5. Test` 完全留空并立即停手交回 SM**。

Gate (How → Increment): `2026-12-12T15:28:00+08:00[Asia/Shanghai]` — SM `# [master]-[main]-[manage sprint]` 审定 `## 3. How`（`a245d36`）并依 PO SeaPawn `2026-12-12T15:15:27+08:00` 全权授权及 `2026-12-12T15:26:19+08:00` 两项补充指令（`timed-waiting` + 双模板补齐 Test 前第 5 道 Gate）代理签行放行进入 `4. Increment`。
- **授予的 git 与动作范围**：仅授权在当前 Sprint 38 工作树分支 `claude/sprint-38-wiki-compiler-cutover-c40ab6` 本地提交（Batches 1–4 含独立基线 Commit A 与 `RAW-08` 增量 Commit B）；**严禁 `merge main`、`tag`、改版本号 `0.8.2 → 0.9.0`、发版、`git push`、改 `AGENTS.md`/`CLAUDE.md`/`dsh/chunks.js`、改 `RAW-01..07` 或任意第三方只读原典（38 篇 Bootleg `Cleaned Transcription` / 5 篇 `modes/*.md` / SG2020 & SGEP 摘录），严禁擅自启动多视角 `Workflow`**。
- **并入 Batch 3（Commit B）的 PO `15:26:19` 5-Gate 修正与 5 条 SM 审定护栏**：
  1. **双模板与全仓 5-Gate 同步**：在 `plugins/ideo-scrum/template/sprint-backlog-template.md` 的 `## 4. Increment` 后增 `Gate (Increment → Test): <Pending, or timestamp — decision>`，在 `plugins/ideo-scrum/template/ideo-backlog-template.md` 的 `## 4. Prototype` 后增 `Gate (Prototype → <Next mode or Close>): <Pending, or timestamp — decision>`；保持 `RAW-01..07` `0 B`，将 PO `15:26:19` 5-Gate 决定写入 **`RAW-08`** 并显式声明 `supersedes_or_tensions` 覆盖 `RAW-04`/`RAW-05` 旧「4 Gate / Test 前无门禁」条款；Commit B 增量编译 `SKILL.md` 及 `details/{gates,sprint,verification,ideo-ending,names}.md`（带演进注 `(was 4 gates with no gate before Test until 2026-12-12, [RAW-08 §...])`），并同步刷新 `docs/quick-start.md`、`docs/quick-start.zh-CN.md`（保持 EN/ZH 1:1 结构对齐）、`docs/glossary.md`、`README.md`、`README.zh-CN.md`、`scripts/board_check/check.py` 夹具及 `scripts/wiki_lint.py` 反回流禁词（严禁旧「four explicit gates / no gate between 4. Increment and 5. Test / no gate between 4. Prototype and 5. Test」回流正文）。
  2. **`sanitize-transcripts --out-dir` 双根防入库守卫**：同时拒绝落在当前 worktree 根与 git common-dir 主仓根（`S:\IDEO-Scrum`）内的任何路径。
  3. **互链与 `departures.md` 契约**：`details/*.md` 内跨页互链统一用反引号锚定 Skill 根写 `` `details/<slug>.md` ``（兼容 `check_dsh.mjs:279` 且不产生 GitHub 断链）；`details/departures.md` 保留原节标题及与 `README.md` `"How it differs from textbook Scrum"` 逐字一致的 `Here`/`Why` 列以通过 `check_docs.py`。
  4. **体积与分片契约**：`SKILL.md` 严守 2 键 frontmatter（`description <= 500`）与 `> 8,192 cp`（目标 `10–13 KB` 满足 `check_dsh.mjs:209,229`）；15 篇 `details/*.md` 统一 4 键 frontmatter 且 100% `<= 6,144 B`；`RETRO:<slug>` 仅限纯通用方法论 slug（零仓名/机名），已入 `RAW-01..08` 的规约优先直引 `[RAW-NN §X.Y]`。
  5. **测试条数守恒与第 5 章前硬停手**：`scripts/check_dsh.mjs` 严禁丢删既有测试与断言（保持 `>= 13` 项全绿）；Developer 写完 `## 4. Increment` 自检与清账后**必须严格停在 `Gate (Increment → Test)` 之前，保持 `Gate (Increment → Test): 待定` 与 `## 5. Test` 完全留空交回 SM**。
- **放行当时 `§1.1` Sprint Goal 原文快照**：「可自演进且有据可查的方法论 Wiki：用遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链维基百科正式替换伴生插件里的过渡规约，每条核心规约都能追到不可变原料或原典出处、单页紧凑易读且跨宿主校验全过，并跑通「新反馈入原料库 → AI 增量编译与 Lint 查矛盾 → diff 审阅」的长期维护闭环——照着就能在日常多项目里按图索骥调用全部方法论，也能随实战经验持续增量演进而不失真。」

## 4. Increment

Gate (Increment → Test): 待定

## 5. Test

Gate (Test → Close): 待定
