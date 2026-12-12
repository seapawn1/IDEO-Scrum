# Sprint Backlog — Sprint 38 (wiki-compiler-cutover)

> Started: 2026-12-12 | Branch: claude/sprint-38-wiki-compiler-cutover-c40ab6 | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 38 Developer
> Now: SM 已依 PO 授权完成 2. What 综合落盘并签 Gate (What → How)，已派发 Dev 起草 3. How
> Waiting for PO: None（PO 于 2026-12-12T15:15:27+08:00 书面全权委托 SM 推进至独立 ## 5. Test 完成，停在 Gate Test → Close / Sprint Review 前待 PO 整批审定）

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
- **PO 书面授权记录（`2026-12-12T15:15:27+08:00[Asia/Shanghai]`）**：PO SeaPawn 原话——「现在我就开始授权。现在我都把后面的工作授权给你。我打算出去逛一会儿。哦，有问题的话向我报告。」结合 PO 同日 `15:03:09+08:00` 既定口径（纯英文 Wiki、开启跨仓记忆脱敏轻捞、做好后由 PO 在 Review 整批通读成品、收官确认后合并发 `v0.9.0`），SM 依 `master-full-delegate` 代理签行 `Gate (What → How)` 与 `Gate (How → Increment)` 并独立完成完整 `## 5. Test`（含 `veteran-user` 外部审阅），**精准停在 `Gate (Test → Close)`（Sprint Review）前交 PO 整批审定，绝不擅自 `merge main`、`v0.9.0` 改号、发版或 `git push`**。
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

Gate (How → Increment): 待定

## 4. Increment

## 5. Test

Gate (Test → Close): 待定
