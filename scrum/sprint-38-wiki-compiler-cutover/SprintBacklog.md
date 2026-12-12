# Sprint Backlog — Sprint 38 (wiki-compiler-cutover)

> Started: 2026-12-12 | Branch: claude/sprint-38-wiki-compiler-cutover-c40ab6 | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 38 Developer
> Now: SM 独立 ## 5. Test 已在终版代码提交 919a9c2 上 100% 全绿收口（5 层核验 0 阻塞 / 0 警告），并依 PO 2026-12-13T00:31:23+08:00 书面全权授权代理签 Gate (Test → Close)，进入收官归档、合入 main、v0.9.0 改号推送与本机双端升级
> Waiting for PO: None（PO 于 2026-12-13T00:31:23+08:00 书面全权授权：「现在给你授权，直到全部做完，并且推送后，更新完本机插件之后结束。」）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 可自演进且有据可查的方法论 Wiki：用遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链维基百科正式替换伴生插件里的过渡规约，每条核心规约都能追到不可变原料或原典出处、单页紧凑易读且跨宿主校验全过，并跑通「新反馈入原料库 → AI 增量编译与 Lint 查矛盾 → diff 审阅」的长期维护闭环——照着就能在日常多项目里按图索骥调用全部方法论，也能随实战经验持续增量演进而不失真。 |
| --- | --- |

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 扫描大范围转录与旧记忆时混入已淘汰旧口径或本机隐私 | 预处理抽取与 Analyzer 核查后，最终编译出的 Wiki 是否严格遵循 L0–L3 权威优先级（零回流 Design Sprint / 4 列工作项 / 冲刺常驻 HMW / 旧 scrum/documents/ / 旧 4-Gate 无 Test 前门禁 / 错误禁开 Workflow 口径），且零混入本仓私有工程技、本机路径、兄弟私有仓名或个人隐私？ |
| Wiki 编成空泛百科或单页过胖导致检索漏读与双端截断 | 编译产物是否采用真 Knowledge Wiki 深度拓扑（`_index.md` `Where to start` 导览 + `SKILL.md` 入口 + 按语义域拆分的原子互链节点），单节点体积控制在跨宿主一次读取友好的紧凑范围（硬上限 ≤ 6 KB）且满足 DSH < 8,192 cp 分片与 CC/DSH <= 500 / 1024 描述预算，比旧过渡规约更好检索？ |
| 溯源标注流于形式或与 L0 纯原典主插件口径打架 | 是否每条核心规约均挂有可核验符号化出处（`[source: ... \| as-of: ...]` 指向 `raws/`、官方原典或经确认的归档／实战经验），并经 Lint／Analyzer 核实零断链、零孤儿节点、零遗留 `MOVED TO` 桩、零与主插件 3 内核／3 命令／3 模板（5-Gate）／只读 stakeholder 矛盾？ |
| 增量维护只停在纸面而跑不通真实闭环 | 是否用真实新增原料 `RAW-08`（及隔离变异夹具演练）实际跑通「新增原料 → 增量 Extract/Analyze/Organize 与 `_log.md` 记账 → 结构与矛盾 Lint → diff 审阅」全流程，证明未来不靠人工全量重写即可增量更新 Wiki？ |

Gate (Why → What): `2026-12-12T14:54:41+08:00[Asia/Shanghai]` — PO SeaPawn 确认上述 `§1.1 Sprint Goal`、`§1.2` 4 条风险与随期 4 处尾项并放行进入 `2. What` Refinement。定标当时 `§1.1` Sprint Goal 原文快照：「可自演进且有据可查的方法论 Wiki：用遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链维基百科正式替换伴生插件里的过渡规约，每条核心规约都能追到不可变原料或原典出处、单页紧凑易读且跨宿主校验全过，并跑通「新反馈入原料库 → AI 增量编译与 Lint 查矛盾 → diff 审阅」的长期维护闭环——照着就能在日常多项目里按图索骥调用全部方法论，也能随实战经验持续增量演进而不失真。」

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / 跨项目实战反馈与历史对话"])
    AI["AI 角色会话（Master / Developer / Supporter / Stakeholder）"]

    M1["1. 预处理与立宪：仓外脱敏抽取 Sprint 28–37 全量 Master/Dev 对话并切批，种入只读 raws/_schema.md (PBI-109)"]
    M2["2. Knowledge Wiki 四阶段 Workflow 构建：Extractors 并行建点 → Resolver 解悬疑 → Analyzers 逐批反向对账 → Organizer 去重拆页与编 _index.md (PBI-109)"]
    M3["3. 真实增量演练：封板 RAW-08（含双模板第 5 道 Gate、37 方法、废止禁 Workflow 旧误与跨仓原则）跑增量归并 + _log.md 记账 (PBI-109)"]
    M4["4. 机械与对抗双重体检：wiki_lint.py（Agent Knowledge 10 项图健康度 + 体积/溯源/反回流/脱敏）+ 双端全套校验 (PBI-109)"]
    M5["5. SM 独立 ## 5. Test + veteran-user 外部视角全绿后，停在 Gate (Test → Close) 呈 PO Review 整批审定 (PBI-109)"]
    M6["6. 日常多项目双端（CC / DSH）按 _index.md Where to start 与 [[wikilinks]] 单次 Read 拿全 <= 6 KB 原子节点 (PBI-109)"]

    E(["结构彻底重塑、有据可查、可增量自演进的方法论 Knowledge Wiki 稳定运转"])

    PO --> M1 --> M2 --> M3 --> M4 --> M5 --> M6 --> E
    AI --> M6
```

### 2.2 Refinement

Selected PBIs: PBI-109
- **估点与单期收口**：Developer 评估 `Size: L`，单期闭环收口（注：`2026-12-13` 按 Codex `CM9` 将 `Selected PBIs: PBI-109` 独立成行，使 `board_check` 正确关联 `PBI-109`）。
- **PO 书面授权与 `15:26–15:39` 当面纠偏全记录（按时间序留痕）**：
  1. **`2026-12-12T15:03:09+08:00` & `15:15:27+08:00` 既定口径与全权委托**：纯英文 Wiki、开启跨仓实战记忆脱敏轻捞、做好后由 PO 在 Sprint Review 整批通读成品、收官确认后合并发 `v0.9.0`；PO 原话——「现在我就开始授权。现在我都把后面的工作授权给你。我打算出去逛一会儿。哦，有问题的话向我报告。」SM 获权推进至独立 `## 5. Test` 完成，**精准停在 `Gate (Test → Close)`（Sprint Review）前向 PO 报告，严禁擅自 `merge main`、改 `0.8.2 → 0.9.0`、发版或 `git push`**。
  2. **`2026-12-12T15:26:19+08:00` 两项补充指令**：
     - 开启 Sprint 38 `timed-waiting`（PO 限时等待授权模式，仅对 Review 前确需 PO 裁决的未授权阻断点附默认推荐方案并设 5 分钟单发 `CronCreate`，不可逆对外动作永不超时自动放行）；
     - **修复双模板缺第 5 道 Test 前 `Gate` 的缺陷**：`sprint-backlog-template.md` 在 `## 4. Increment` 后补 `Gate (Increment → Test)`，`ideo-backlog-template.md` 在 `## 4. Prototype` 后补 `Gate (Prototype → <Next mode or Close>)`，并入本期 **`RAW-08`** 覆盖旧「4 道门 / Test 前无门禁」条款并全仓同步。
  3. **`2026-12-12T15:34:31+08:00`～`15:39:52+08:00` 在 Developer 会话的 4 项关键纠偏（触发本轮回退重写日志并与 Master 互认）**：
     - **纠偏 ①（深度编译重塑 Wiki 结构，彻底否决照搬旧 13→15 `details/` 外壳）**：PO 原话——「最终的插件结构，我希望你深度编译 Wiki 这个 Skill，就是未必是和我们以前的那个结构一样，很多点都可以大胆地拆分，大胆的增加删除的……要是真和之前结构一样我觉得就完全错了。」→ **彻底移除旧 `details/` 平铺外壳**，按真 Knowledge Wiki 语义域与原子概念大胆拆分、增删重编（同步更新全仓脚本与文档外链，旧 `details/*.md` 活跃引用清零）。
     - **纠偏 ②（严格以 Anthropic Knowledge Wiki 方法论为依据建 `Workflow`）**：PO 原话——「扫描的时候，我建议你建一个工作流……你要以 Knowledge Wiki 他们的方法论为依据，你知道吗？」→ 严格依据 `references/anthropic-knowledge-wiki/managed-agents/knowledge-wiki/`（`distill_documents_into_knowledge_wiki.ipynb` + `prompts/{lead,analyzer,organizer}_system.md` + `utilities.py:wiki_lint`）的 **Agent Knowledge 格式**与 **四阶段动态工作流（`Seeded _schema.md` + `Extractors → Resolver → Analyzers → Organizer`）** 构建。
     - **纠偏 ③（废止 SM 自定的「派单 brief 默认禁开 Workflow」错误惯例）**：PO 原话——「谁说的？什么叫旧惯例？什么时候说的？那这个惯例是错的，要改一下。」→ 经查明该条系 `2026-12-10` Sprint 34 Retro 时 SM 因一次 4 项机械小清理而自行过度外推写入项目记忆 `no-workflow-on-explicit-task-brief.md`（非 PO 原话），并在 Sprint 36 被带入 `RAW-02:34`；现已更正项目记忆，并在 **`RAW-08`** 显式声明 `supersedes_or_tensions` 废止 `RAW-02:34` 该句错误限制。
     - **纠偏 ④（纯对话脱敏扫描扩大至 v0.8 / Sprint 28 以来全部 Master + Developer 对话，且开工前先重写日志与 Master 互认）**：PO 原话——「从 0.8 以后的，我觉得都可以拿进来的。从 28 之后，包括 28，我觉得都可以拿进来扫描。包括 Master 的对话、Developer 对话，都可以的。」「你在正式开始所有工作之前，把冲刺日志重新再写一下，然后交给 master，互相的确认，然后再开始 increment。」
- **收敛后的核心范围与契约**：
  1. **语料范围与 L0–L3 权威分层（上层严格覆盖下层，晚近定案覆盖早期过渡说法）**：
     - **L0 只读基底（一致性护栏，零反向引用、零 `CC BY-NC-SA` 搬运）**：三核心内核、3 薄核角色命令、单源只读 `agents/stakeholder.md`、升级为 **5-Gate** 的 3 份纯骨架日志模板、双端 `commitments` 钩子、看板模板、`dsh/`。
     - **L1 最高权威主原料**：仓根不可变 `raws/01–07`（只读 `0 B`）+ 本期新增不可变 **`raws/08-five-gates-workflow-and-field-lessons.md`（`RAW-08`）** + **v0.8（Sprint 28，含 28）以来全量 Master 与 Developer 纯对话脱敏语料**（经盘点涵盖 `~/.claude/projects/S--IDEO-Scrum*` 下 **15 条真实 Master / Developer `.jsonl` 会话**：主检出 Master `be5a91e5`、`f646fa49` 及分叉会话 `30aae80e` / `d188a5fd` 的独有尾部对话，连同 Sprint 29–37 全部 11 条独立 Developer / WI 子工作树会话，外加补齐 Sprint 28 全记录的 `scrum/sprint/sprint-28`～`37*.md`）。
     - **L2 历史经验与跨仓脱敏通用原则**：旧过渡 `wiki` 14 份（逐条销账标 `split / merged / reshaped / pruned`，严禁原样照搬旧壳）、本仓通用方法论记忆、`ProductBacklog.md`、`docs/ExpertNotes.md`、以及 PO 批准的跨仓脱敏通用实战原则（验收只缩范围不跳真检、检验闸门须先在真/变异反例亮红灯并明示盲区、先非考试集试跑再正式验收、AC 全过 ≠ 自动绿灯、决定判据语义的路线先过 PO 检查点、不用会话数作 `Size` 单位、写产品日志先听 PO、日志与产物提交分开、AI 守原则直说提醒、`compact` 保留重点 + 不乱打扰在忙会话 + 合并人工确认点，以及按任务复杂度主动用 `Workflow`）。
     - **L3 方法论与结构蓝本**：本地 `references/anthropic-knowledge-wiki/`（Agent Knowledge 节点格式、4 阶段构建工作流、阅读成本优化与 10 项图 Lint）、`references/karpathy-llm-wiki/`（`Raw sources → The wiki → The schema` 三层分离、`index.md` + `log.md` 增量维护闭环）、`references/dsh-superagent-prototype-zh/` 与 `docs/` 公开术语。
  2. **双平面物理边界与全新深度编译 Wiki 形态**：
     - **仓内编译维护面（仅留本仓 Git，绝不打入 CC 插件、`npm pack` 或 `docs/`）**：`raws/_schema.md`（Agent Knowledge 节点/slug/aliases/wikilink/provenance/reading-cost 宪法与增量 SOP）、`raws/_log.md`（`## [YYYY-MM-DDTHH:MM:SS+08:00] ingest|compile|lint | ...` 演进账）、`raws/01..08-*.md`。
     - **分发产物面（`plugins/ideo-scrum-wiki/skills/wiki/`，全纯英文）**：
       - 根目录设 **`_index.md`**（Knowledge Wiki 标准总目录：顶部 `<= 40` 行 `## Where to start` 领域入口导览 + 按 `## <domain>` 分组的 `[[slug]]` 单行全节点目录，`<= 6 KB`）与 **`SKILL.md`**（2 键 frontmatter `name: wiki` + `description <= 500` 字；正文含 Wiki 阅读与溯源/`CONFLICT:`/`was X until <date>` 使用协议 + 全流程 `flowchart TD` + 完整节点路由锚点，保持 `> 8,192 cp` 约 `10–13 KB` 兼容 DSH 自动分片与正控校验）。
       - 彻底删除旧 `details/` 目录，改为按方法论语义域组织多目录**原子知识节点**（如 `roles/`、`artifacts/`、`workflows/`、`architecture/`，预计 **18–26 个高内聚原子节点**，由四阶段工作流按真实概念边界大胆拆细、增设高价值独立节点并砍除模板复读空话）：每个节点带标准 YAML frontmatter（`name` === 文件名 stem、`description`、`aliases`、`sources`、`updated`），跨节点同时提供裸 slug `[[wikilink]]` 图边与反引号锚定 Skill 根的 `` `<domain>/<slug>.md` `` 路径（同时通过 Knowledge Wiki 图边校验与 CC/DSH `Base directory` 实存校验，零 `../` 跨插件逃逸），每条事实一行一事（1–2 句）并以 `[source: <ID> | as-of: <YYYY-MM-DD>]` 收尾，**所有子节点与 `_index.md` 100% 硬卡 `<= 6,144 B`（`6 KB`）**。
  3. **4 处随期小尾项 + 全仓 5-Gate 与新 Wiki 路径同步**：
     - `plugins/ideo-scrum/template/sprint-backlog-template.md` 补 `Gate (Increment → Test)`，`ideo-backlog-template.md` 补 `Gate (Prototype → <Next mode or Close>)`；
     - `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md:8-9,21-22,56`（校准署名头 `:8-9`、去 `:21` IDEO 归档张力、`:22` 对齐 5 道显式模式 `Gate`、`:56` 对齐 `target Sprint experience flow`）与 `methods/cross-domain-reference-scan.md:42`（旧 `scrum/documents/` → `docs/`、`scrum/sprint/`）；
     - `scripts/check_dsh.mjs`（收口 Sprint 37 `N1`、Sprint 35 `N6`，扩展 `relRefRe` 校验新 Wiki 全部语义子目录并保留 `details|IDEO-modes|memory|design-kernel` 断链拦截，Test 11 新增双端 `commitments.sh` + `dsh/commitments.js` 对 `scrum/sprint/` 三形态归档零泄漏零假多冲刺负例，测试总数保持 `>= 13` 零丢删）；
     - 同步更新 `scripts/check_docs.py`（`DEPARTURES_FILE` 指向新 `architecture/departures.md`）、`scripts/board_check/check.py`（5-Gate 夹具与提示语）、`.gitignore`、`ATTRIBUTION.md`、`README*.md`、`docs/{glossary,maintaining*,quick-start*}.md`（严守中英双语文档 1:1 章节/列表/表格/代码块/链接结构对齐），活跃文件旧 `details/` 路径与旧 4-Gate 表述清零。
- **范围红线（不做 / 冻结 `0 B`）**：
  - 不做 `PBI-111`（自动做梦）、`PBI-124`（看板重设计与图标）、`PBI-100`（DSH 深度原生插件）；
  - 38 篇 Bootleg `Cleaned Transcription`、5 篇 `modes/*.md`、SG2020/SGEP 原典摘录（含 `sprint-kernel` 2,501 字内联摘录）、`dsh/chunks.js`、`RAW-01..07`、`AGENTS.md`/`CLAUDE.md` 与版本号 `0.8.2` 严格保持 **`0 B`**；
  - 仓外脱敏转录与构建期临时 `open_questions/` / `MOVED TO` 桩文件严禁残留入包或污染仓库；`raws/` 严格排除在 `docs/` 与双端发布包外。
- **DoD 基线与冻结 `## 5. Test` 通过线（`tests-criteria-first`）**：
  - 完整适用 [ProductBacklog.md §1.3](../ProductBacklog.md)；Developer 完成 `## 4. Increment` 后**严格停在 `Gate (Increment → Test)` 前，保持 `Gate (Increment → Test): 待定` 与 `## 5. Test` 完全留空交回 SM**：
    1. `claude plugin validate --strict` 三处（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）全 PASS；`plugin-dev:plugin-validator`（显式 `model: haiku`）0 阻塞 / 0 警告。
    2. `node --test scripts/check_dsh.mjs`（`>= 13` 项全绿，覆盖新 Wiki 全部子目录相对链接实存、`< 8,192 cp` 分片、描述预算与 Test 11 三形态归档负例）；`npm pack --dry-run --json --ignore-scripts` 核实包含新 Wiki 全部文件且 **`0` `raws/` / `0` 旧 `details/` / `0` 临时桩或转录 / `0` `hooks/`**。
    3. `python -X utf8 -I scripts/wiki_lint.py check` **0 错 0 警告**（融合 Knowledge Wiki `utilities.py:wiki_lint` 10 项图校验——0 `dangling_links`、0 `path_links`、0 `bad_slugs`、0 `name_mismatch`、0 `split_aliases`、0 `shared_aliases`、0 残留 `MOVED TO` `stubs`、0 `not_indexed`、0 `indexed_missing`、100% 子节点与 `_index.md` **`<= 6,144 B`**——外加 100% 核心事实挂可解析 `[source: ... | as-of: ...]` Provenance、0 `../` 逃逸、0 旧口径/4-Gate/禁 Workflow 回流、0 本机路径/兄弟私有仓名/凭据、L0 零反向引用）；`--selftest` 12+ 组变异反例与近邻合法正例全绿。
    4. `python -X utf8 -I scripts/check_docs.py`（0 错）与 `--selftest`、`scripts/board_check/check.py selftest`、`scripts/stranger_test/driver.py selftest` 全绿；`sh -n` 双 hook OK 且双端 `commitments` 同构通过；全仓活跃文件 grep 旧 `skills/wiki/details/` 命中为 `0`。
    5. 真实增量闭环（Commit A 基线 → `RAW-08` Commit B 增量 `ingest → compile → _log.md → wiki_lint.py → git diff`）证据完整；Knowledge Wiki 四阶段 `Workflow` 构建记录可查；独立只读 diff 复核子代理确认全部冻结文件 `0 B` 与 0 阻塞缺陷；**Codex 独立只读异构审阅**（依 `2026-12-12T15:47:48+08:00` PO 指示在 PO 过目前于 `## 5. Test` 内执行：冻结被审分支不并行提交、只读模式、一次跑完、审完立即停 broker，0 阻塞）；新鲜只读 `veteran-user` stakeholder 审阅新 Wiki 深度结构与检索顺手度 0 阻塞。

Gate (What → How): `2026-12-12T15:50:00+08:00[Asia/Shanghai]` — SM `# [master]-[main]-[manage sprint]` 逐行复核新版 `2. What`（`ebaf264`）并补入 PO `2026-12-12T15:47:48+08:00` 指示的 `## 5. Test` Codex 独立只读审阅门禁，依 PO `15:15:27` 全权授权与 `15:26–15:47` 全部补充指令代理重签通过（取代原 `15:18:00` 旧签行）。放行当时 `§1.1` Sprint Goal 原文快照：「可自演进且有据可查的方法论 Wiki：用遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链维基百科正式替换伴生插件里的过渡规约，每条核心规约都能追到不可变原料或原典出处、单页紧凑易读且跨宿主校验全过，并跑通「新反馈入原料库 → AI 增量编译与 Lint 查矛盾 → diff 审阅」的长期维护闭环——照着就能在日常多项目里按图索骥调用全部方法论，也能随实战经验持续增量演进而不失真。」

## 3. How

严格以 Anthropic **Knowledge Wiki**（`references/anthropic-knowledge-wiki/managed-agents/knowledge-wiki/`）与 Karpathy **LLM-Wiki** 方法论为依据，设计如下够开工即止的纯 Scrum 轻量方案（无 4 列工作项表）：

### 3.1 预处理与立宪：Sprint 28–37 全量对话脱敏切批 + `raws/_schema.md`

1. **仓外确定性语料脱敏与 `~120 KB` 标准切批（`scripts/wiki_lint.py prepare-corpus --out-dir <external-temp-dir>`）**：
   - **双根防入库硬熔断**：`--out-dir` 若落在当前 worktree 根或 git common-dir 主仓根（`S:\IDEO-Scrum`）内立即拒绝退出。
   - **全量覆盖与分叉去重**：纳入：① `raws/01–07`（7 份 L1 主原料）；② L0 只读契约摘要包与 L2 历史材料（旧过渡 `wiki` 14 份、`scrum/sprint/sprint-28`～`37*.md`、`docs/ExpertNotes.md`、`ProductBacklog.md §§1–2`、本仓通用方法论记忆）；③ **Sprint 28–37 全量 15 条 Master + Developer `.jsonl` 转录**（对 `f646fa49` 与其分叉会话 `30aae80e`、`d188a5fd` 按消息记录去重公共前缀、仅保留各自分叉后的独有对话轮次；剥净全部 `tool_use` / `tool_result` / `<system-reminder>` / `attachment` / `api-request*`，正则抹除盘符路径、MSYS 路径、家目录用户名、邮箱、密钥令牌与兄弟私有项目名）。
   - **Provenance 头与 `120,000` 字符分批**：照 Knowledge Wiki Cell 09 & Cell 14 规范，每个标准化文本顶部打上 `[SOURCE: <doc-id> | tier: <L0|L1|L2> | as-of: <YYYY-MM-DD> | authority_note: ...]`，超长转录切分为保留同一 `[SOURCE]` 头的连续分片并装入 `batch-01..batch-NN`（每批 `<= ~120,000` 字符，约 10–14 个批次），确保每个 Extractor 与 Analyzer 都能在单次上下文内 **100% 读完全批、绝不半途截断**。
2. **种入只读 `raws/_schema.md`（Knowledge Wiki Agent Knowledge 宪法）与 `raws/_log.md`**：
   - 定义 **Slug 与目录规则**：仅小写字母、数字与单连字符（`^[a-z0-9]+(?:-[a-z0-9]+)*$`）；节点按方法论真实语义域归入 `roles/`（角色、权力上限、上下文保护、传话与外部视角）、`artifacts/`（`scrum/` 极简工作区、固定承诺与 DoD 钩子契约、产品日志、无状态看板、核心术语与模板边界）、`workflows/`（阶段门禁、5 分钟限时等待、冲刺建立与切分、团队前置与自由精化、轻量 `How` 与一次性原型、独立 `Test` 与反例红灯、收官归档与单条 Retro、IDEO 顶层并列孵化与无文档收口、跨会话日志交接）、`architecture/`（双插件单向零耦合与双端物理真开关、唯一官方指南有意偏离 `departures`）四大域（允许 Extractor/Organizer 按语料实情自由增删或合并原子节点，彻底摆脱旧 13 篇束缚）。
   - 定义 **节点 YAML Frontmatter 与正文行级规则**：
     - 子节点统一含 `name: <slug>`、`description: "<what & when to read>"`、`aliases: ["<surface forms / rule handles>", ...]`（每个别名双引号包裹防逗号切裂）、`sources: [<ID>, ...]`、`updated: "YYYY-MM-DD"`；
     - 正文遵循 Knowledge Wiki **Reading-cost 铁律**：顶部紧接 frontmatter 给出最关键的现行有效规约（含任何 `was X until <date>` 更替与 `CONFLICT:` 标记），其下按 `## <Topic>` 组织**一行一事（1–2 句短陈述，零第一人称对话叙事）**，每条末尾必挂 `[source: <ID> | as-of: <YYYY-MM-DD>]`；跨节点提及概念一律写裸 slug `[[<other-slug>]]` 图边（并在首次提及或文末 `## Related nodes` 附反引号 `` `<domain>/<other-slug>.md` `` 供 CC/DSH 按 `Base directory` 直读）；每个子节点与 `_index.md` 硬卡 **`<= 6,144 B`**。

### 3.2 四阶段 Knowledge Wiki 动态构建工作流（通过 `Workflow` 工具执行）

严格对齐 `distill_documents_into_knowledge_wiki.ipynb` Cell 10–18 的四角色四阶段流水线，在仓外构建沙箱目录挂载完成后执行单次完整四阶段 `Workflow`：
1. **Phase 1 — `Extract`（并行 `parallel`：每批 1 个 `wiki-extractor`，失败自动重试 1 次）**：
   - 先读 `_schema.md`；通读本批全部文件；按实体／概念唯一身份 `Glob` 查重后建点或定向增补既有节点（合并别名入 `aliases`，写后读回校验防并发丢行）；遇晚近原料推翻早期转录旧规（如废除 Design Sprint、去 4 列工作项、去冲刺 HMW、废除 `scrum/documents/`）按 L0–L3 与时间纪律收口；把本批发现的跨文档悬疑或待核张力按 **Single-Writer 规则**仅写入 `open_questions/<batch-slug>.md`。
2. **Phase 2 — `Resolve`（屏障后单实例 `wiki-resolver`）**：
   - 汇总 `open_questions/*.md` 按重要性排队，先交叉检索已提取 Wiki 节点，再查 L0 主插件与 L1 `raws/` 原件，把确凿答案附 `[source | as-of]` 写入目标节点并标 `RESOLVED -> [[slug]]`（无法解决标 `CONFIRMED UNRESOLVABLE` 或 `CONFLICT:`，绝不脑补）。
3. **Phase 3 — `Analyze`（Resolver 完成后并行 `parallel`：每批 1 个 `wiki-analyzer`，遵循 `analyzer_system.md` + `STEERING`）**：
   - 拿着原批次重读已建好的 Wiki：核对事实真伪与 L0–L3 权威序（绝不让早期被淘汰探讨或 AI 推测覆盖 PO 已记录裁决）、补齐首轮漏掉的具体触发条件／因果机制／踩坑教训、执行 **Placement 自足铁律**（确保读单一角色或工件节点不会漏掉它的核心硬边界）、修补全图 `[[wikilinks]]` 并在 `escalations.md` 标记任何疑似旧词残留或超长风险点。
4. **Phase 4 — `Organize`（全部 Analyzer 完成后独占单实例 `wiki-organizer`，遵循 `organizer_system.md` + `STEERING`）**：
   - 合并重叠／同义节点（留 `MOVED TO [[survivor]]` → 全库 grep 重指所有 `[[old-slug]]` → 物理清除全部 `MOVED TO` 桩及构建期临时 `open_questions/`、`escalations.md`）；将任何超 `6,144 B` 的大节点拆成互链子页；修齐 `departures.md` 标题与 `README.md` `"How it differs from textbook Scrum"` 表逐字对齐契约；生成完整 `_index.md`（顶部 `<= 40` 行 `## Where to start` + 按域全目录，零漏标零悬空）与 `SKILL.md`（2 键 frontmatter `description <= 500`、正文 `10–13 KB` > `8,192 cp`）。
5. **运行记录核验（Knowledge Wiki `lead_system.md` & `Check what ran` 铁律）**：
   - 任一 `Extract` 批次重试 1 次后仍失败则立即熔断整轮工作流（绝不基于残缺语料继续整合）；工作流结束时由脚本／`journal.jsonl` 强制核对 `{batches_expected, batches_extracted, documents_filed, resolved, unresolvable, still_open, batches_analyzed, organized, index_entries, failures}`，断言 `batches_expected == batches_extracted == batches_analyzed` 且 `documents_filed` 100% 覆盖输入批次文件、零静默漏批。

### 3.3 机械体检器（`scripts/wiki_lint.py`）与分批增量实证链

- **`scripts/wiki_lint.py`（融合 Knowledge Wiki `utilities.py:wiki_lint` 10 项图健康度 + 本仓 7 类红线）**：
  - `check` 零容忍断言：① Knowledge Wiki 10 项图检查（`dangling_links == 0`、`path_links == 0`、`bad_slugs == 0`、`name_mismatch == 0`、`split_aliases == 0`、`shared_aliases == 0`、`stubs == 0`、`not_indexed == 0`、`indexed_missing == 0`、全部子节点与 `_index.md` `oversized (> 6,144 B) == 0`）+ `SKILL.md` 双键 frontmatter（`description <= 500`、`> 8,192 cp`）与 UTF-8 无 BOM 纯 LF；② 所有反引号 `` `<domain>/<slug>.md` `` 相对 `skills/wiki/` 100% 实存且 **0 `../` 逃逸**；③ 100% 事实行与 `sources` 的符号 Provenance（`RAW-NN §X.Y`、`SG2020`、`SGEP-2026.1`、`MiniGuide-2010`、`Bootleg-2018`、`S28..37`）反查实存，含原典引文页配 `> Source:` / `> License:`；④ L0–L3 反回流禁词（Design Sprint / 4 列 `Work item` / `mark-done` / 冲刺常驻 HMW / 活跃 `scrum/documents/` / `relay-limits` / 旧 6 项死禁区 / 旧 4-Gate 无 Test 前门禁 / 错误禁开 `Workflow`）；⑤ 0 本机路径／用户名／兄弟私有仓名／凭据；⑥ 主插件 `plugins/ideo-scrum/**` 对 `wiki|memory|rules-layer` 0 反向引用；⑦ `package.json` `files` 0 `raws/` 混入。
  - `--selftest`：在隔离临时夹具注入 **14+ 组变异反例**（覆盖上述全部 10 项图错误 + 超 `6 KB` + 假 `RAW-99` + 4-Gate/禁 Workflow/旧词回流 + 路径/兄弟仓名泄漏 + L0 反向引用）及近邻合法正例，确保每道闸门在真反例上必亮红灯且零误伤。
- **四步施工与真实增量编译闭环顺序（待 SM 互认重签 `Gate (How → Increment)` 后启动）**：
  1. **Batch 1（随期小尾项与校验基础设施准备）**：完成 `ideo-kernel/SKILL.md:8-9,21-22,56`、`cross-domain-reference-scan.md:42` 与 `scripts/check_dsh.mjs`（`N1/N6`、新 Wiki 语义目录 `relRefRe` 扩展、Test 11 双端 `scrum/sprint/` 三形态归档零污染负例）。
  2. **Batch 2（基线构建 — 独立本地 Commit A）**：落盘 `raws/_schema.md`、`raws/_log.md` 与 `scripts/wiki_lint.py`（跑通 `--selftest`）；仓外脱敏切批 `RAW-01..07` + Sprint 28–37 全量 15 条转录 + L0/L2 语料，运行四阶段 **Knowledge Wiki `Workflow`** 产出全新深度结构 `plugins/ideo-scrum-wiki/skills/wiki/`（删除旧 `details/`），同步校准 `check_docs.py`、`board_check/check.py`、`.gitignore`、`ATTRIBUTION.md`、`README*.md`、`docs/*.md` 新路径链接，跑过基线校验后**单独提交 Commit A**（`RAW-01..07` 保持 `0 B`）。
  3. **Batch 3（`RAW-08` + 双模板 5-Gate 真实增量编译 — 独立本地 Commit B）**：更新 `sprint-backlog-template.md` 与 `ideo-backlog-template.md` 补齐第 5 道 Test 前 `Gate`；封板不可变 **`raws/08-five-gates-workflow-and-field-lessons.md`（`RAW-08`）**（收编双模板 5-Gate 修正、废止禁开 `Workflow` 错误旧规、Sprint 37 3 篇冲刺 MIT 方法、`47c14b4` Dev 硬停手与 Master 四手段 `Test` 调度、11 条跨仓脱敏通用实战原则）并更新 `raws/README.md`；按 `_schema.md` 执行真实增量 `Workflow`（增量 Extract/Analyze/Organize 受影响节点、写入 `(was 4 gates with no gate before Test until 2026-12-12, [source: RAW-08 §1.1 | as-of: 2026-12-12])` 演进历史、追加 `raws/_log.md`），同步刷新全仓 5-Gate 文档与 `board_check` / `wiki_lint.py` 4-Gate 反回流校验；跑全套门禁自检与干净上下文完备性复核后**单独提交 Commit B**，留存 `git diff Commit-A..Commit-B` 真实增量闭环铁证。
  4. **Batch 4（清场与第 4 章交接记录、在 `Gate (Increment → Test)` 前硬停手）**：物理删净仓外临时脱敏语料目录，在 `SprintBacklog.md` `## 4. Increment` 完整记入提交链、旧 14 文件 → 新知识图谱转型销账单、`Workflow` 四阶段运行统计、增量 `diff` 证据与自检结果并提交，**严格保持 `Gate (Increment → Test): 待定` 与 `## 5. Test` 完全留空交回 SM**。

Gate (How → Increment): `2026-12-12T15:50:00+08:00[Asia/Shanghai]` — SM `# [master]-[main]-[manage sprint]` 逐行审定新版 `## 3. How`（`ebaf264`：Anthropic Knowledge Wiki 四阶段动态 `Workflow` + Sprint 28–37 全量 15 条 Master/Dev 脱敏切批 + 全新语义域深度 Wiki 拓扑 + `wiki_lint.py` 10 项图校验 + 双模板 5-Gate 与 `RAW-08` 真实增量闭环），依 PO SeaPawn `2026-12-12T15:15:27+08:00` 全权授权及 `15:26–15:47` 补充指令代理重签放行进入 `4. Increment`（取代原 `b33805b` 旧签行）。
- **授予的 git 与动作范围**：仅授权在当前 Sprint 38 工作树分支 `claude/sprint-38-wiki-compiler-cutover-c40ab6` 本地提交（Batches 1–4 含独立基线 Commit A 与 `RAW-08` 增量 Commit B）及在仓外临时目录执行四阶段 Knowledge Wiki `Workflow`；**严禁 `merge main`、`tag`、改版本号 `0.8.2 → 0.9.0`、发版、`git push`、改 `AGENTS.md`/`CLAUDE.md`/`dsh/chunks.js`/`RAW-01..07` 或任意第三方只读原典（38 篇 Bootleg `Cleaned Transcription` / 5 篇 `modes/*.md` / SG2020 & SGEP 摘录）**。
- **4 条 SM 审定补充护栏**：
  1. **Workflow 并发波次与内存安全**：启动 `Extract` / `Analyze` 并行阶段前先核空闲内存，按安全波次控并发（建议每波并发 `<= 4` 个子代理）并坚持写后读回校验，防 OOM 强杀与热点节点并发覆盖丢行；
  2. **全仓路径同步与 `relRefRe` 覆盖**：同步更新 `scripts/check_dsh.mjs` `relRefRe` 同时覆盖 `_index.md` 与新语义域目录（保持 `>= 13` 项测试零丢删），并全仓 grep 确认活跃文件（含 `scripts/`、`docs/`、`README*.md`、`ATTRIBUTION.md`、`plugins/`）旧 `skills/wiki/details/` 命中归零；
  3. **Commit A 与 Commit B 各自独立全绿**：Commit A（`RAW-01..07` + Sprint 28–37 基线）与 Commit B（`RAW-08` + 5-Gate + 废止禁 Workflow 增量更新）均须独立过 `wiki_lint.py check`、`check_dsh.mjs` 与 `check_docs.py`，`git diff Commit-A..Commit-B` 干净呈现真实增量闭环；
  4. **第 5 章前硬停手**：Batch 4 物理删净仓外临时脱敏目录与构建期 `open_questions/` / `escalations.md` / `MOVED TO` 桩，在 `## 4. Increment` 写全提交链、14→新图谱销账单、四阶段 `Workflow` 统计、增量 `diff` 证据与自检摘要并提交后，**严格停在 `Gate (Increment → Test)` 前，保持 `Gate (Increment → Test): 待定` 与 `## 5. Test` 完全留空交回 SM**（随后由 SM 独立执行完整 `## 5. Test` 含 Codex 只读异构审阅与 `veteran-user` 审阅）。
- **放行当时 `§1.1` Sprint Goal 原文快照**：「可自演进且有据可查的方法论 Wiki：用遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链维基百科正式替换伴生插件里的过渡规约，每条核心规约都能追到不可变原料或原典出处、单页紧凑易读且跨宿主校验全过，并跑通「新反馈入原料库 → AI 增量编译与 Lint 查矛盾 → diff 审阅」的长期维护闭环——照着就能在日常多项目里按图索骥调用全部方法论，也能随实战经验持续增量演进而不失真。」

## 4. Increment

### 4.1 四批交付提交链（`separate log and product commits`）

| 批次 | 提交 SHA | 交付范围与核验状态 |
| --- | --- | --- |
| **Batch 1** | `2146684` | 收口 4 处随期小尾项：`plugins/ideo-scrum/skills/ideo-kernel/SKILL.md:8-9,21-22,56`（内联 Bootleg URL 与 `ATTRIBUTION.md`、中性化测试证据措辞、5 道显式模式 `Gate`、`target Sprint experience flow`）、`methods/cross-domain-reference-scan.md:42`（`docs/`、`scrum/sprint/`，48 LF 行）、`scripts/check_dsh.mjs`（收口 `N1`/`N6`，扩展 `relRefRe` 覆盖 `_index.md` 与新语义域并保留旧 `details/` 断链拦截，新增双端 Test 11 三形态 `scrum/sprint/` 归档隔离负例，`13/13` PASS） |
| **Batch 2（基线 Commit A）** | `23f2ca8` | 落盘仓根维护面 `raws/_schema.md`、`raws/_log.md`、`.gitattributes`（锁定 Wiki 与 `_schema.md`/`_log.md` 跨平台纯 LF 检出）与 `scripts/wiki_lint.py`（含 10 项 Agent Knowledge 图健康度、frontmatter `sources` 对行级 `[source]` 全覆盖断言、双根仓外路径强守卫与 **21 项正负变异 `--selftest`**）；按四阶段 `Workflow` 重编 `plugins/ideo-scrum-wiki/skills/wiki/`（彻底删除 `details/` 13 篇，建成 `_index.md` + `SKILL.md` + 四大域 **21 篇原子互链节点**），同步迁移全仓 11 处 `skills/wiki/details/` 外链，独立通过全套校验 |
| **Batch 3（增量 Commit B）** | `5474eaf` | 补齐双模板第 5 道 `Test` 前门禁（`sprint-backlog-template.md` 增 `Gate (Increment → Test)`，`ideo-backlog-template.md` 增 `Gate (Prototype → <Next mode or Close>)`）；封板不可变 `raws/08-five-gates-workflow-and-field-lessons.md`（`RAW-08`，`raws/01..07` 保持 `0 B`）并登记 `raws/README.md`；执行 5-agent 增量编译与双透镜对抗审查 `Workflow` 更新 `_index.md`、`SKILL.md` 与 12 篇受影响节点、追加 `raws/_log.md` 三阶段账目、同步全仓 5-Gate 文档与夹具，独立通过全套 11 项门禁 |
| **Batch 4（清场与交接）** | *本提交* | 物理删净仓外临时脱敏语料目录，写入本 `## 4. Increment` 转型销账单、四阶段 `Workflow` 对账、增量 `diff` 证据与自检汇总，严格在 `Gate (Increment → Test)` 前硬停手交回 SM |

### 4.2 旧 14 份过渡文件 → 新 23 份 Knowledge Wiki 图谱转型销账单

旧 `plugins/ideo-scrum-wiki/skills/wiki/details/`（13 篇）已物理删除，全仓活跃受管文件（`plugins/`、`docs/`、`README*.md`、`ATTRIBUTION.md`、`.gitignore`、`scripts/`）旧 `skills/wiki/details/` 引用归零：

| 新路径（纯英文 UTF-8 无 BOM 纯 LF） | 终态体积 | 转型处置（`split / merged / reshaped / newly distilled`）与承接的旧文件／新原料 |
| --- | --- | --- |
| `_index.md` | `5,984 B` | **newly distilled**：Knowledge Wiki 标准总目录（顶部 `## Where to start` 按场景导览 + 四大语义域 21 节点完整单行索引） |
| `SKILL.md` | `14,012 B`（`13,481` body cp） | **reshaped**（自旧 `SKILL.md`）：2 键 frontmatter（`description` `385` 字符 `<= 500`）+ 溯源／历史／偏离使用协议 + 5-Gate 全局 `flowchart TD` + 全域路由（DSH `expandModelSkill` 切分为 `wiki` `7,264 cp` 与 `wiki-2` `6,356 cp`，均 `< 8,192 cp`） |
| `architecture/departures.md` | `4,371 B` | **reshaped**（自旧 `details/departures.md`）：保留 `# Departures from the Official Guides`、`> Source:`/`> License:`（SGEP v2026.1 & SG2020 `CC BY-SA 4.0`）及与 `README.md` 逐字一致的 `only-po-human` 单行偏离表，并补齐 5 项回归常规实践说明 |
| `architecture/dual-host-architecture.md` | `6,080 B` | **newly distilled**（自 `RAW-01/02/07` + Sprint 28–37 转录）：双插件单向零耦合、CC `/plugin` 与 DSH `Config.rules` 物理真开关、500 字／8,192 cp 分片与 `npm pack` 排除 `raws/` 边界 |
| `artifacts/scrum-workspace.md` | `5,780 B` | **reshaped**（自旧 `details/folders.md`）：极简 `scrum/` 拓扑、常驻归档夹 `scrum/sprint/` 钩子隔离、顶层并列 `sprint-NN-*/` 与 `ideo-*/`、仓根 `docs/` 与 `raws/` 边界 |
| `artifacts/commitments-and-dod.md` | `5,880 B` | **split & reshaped**（自旧 `details/goal-fixed.md`）：固定承诺、起草前原典必读、失败假设反转 `§1.2` 风险对、双表 `Guardrail` DoD 与双端零推理 `commitments` 注入契约 |
| `artifacts/product-log.md` | `6,142 B` | **reshaped**（自旧 `details/product-log.md` + `RAW-08 §1.5`）：`blank-page` 共情先行、`no-tbd`、`listen-first product log`、`§2.1` 角色卡、`§2.2` 人机体验图与 7 列 PBI 状态／编号铁律 |
| `artifacts/stateless-board.md` | `6,084 B` | **reshaped**（自旧 `details/board.md`）：`scrum/ScrumBoard.html` 无状态派生、自由 `§2.2` PBI 提取、忽略 `scrum/sprint/`、`For:` 挂靠与 `<` JSON 安全规则 |
| `artifacts/terms-and-templates.md` | `6,094 B` | **split & reshaped**（自旧 `details/names.md` + `RAW-08 §§1.1,1.3`）：零备注纯骨架 5-Gate 模板、标准日志术语、工作约定有意偏离留痕、`file-first review`、定稿引文冻结与 7 篇洁净室 MIT 方法规范 |
| `roles/five-roles.md` | `6,133 B` | **split & reshaped**（自旧 `details/roles.md` + `details/names.md` + `RAW-08 §1.4`）：五方角色拓扑、按序加载核心内核（严禁裸读文件冒充、工具子代理免载内核）、`one-master`、`po-as-developer` 与 Developer 在 `Gate (Increment → Test)` 前硬停手边界 |
| `roles/context-protection.md` | `6,128 B` | **split & newly distilled**（自旧 `details/roles.md` + `RAW-02` + `RAW-08 §§1.2,1.4,1.5`）：`master-context-first`、`artifact-led handoff`、**废止一刀切禁 `Workflow` 旧误并确立按复杂度分层 `Workflow` 编排**、`candor-over-sycophancy` 与五手段分层审阅路由 |
| `roles/delegation-and-authority.md` | `5,916 B` | **split & newly distilled**（自旧 `details/gates.md` + `details/roles.md` + `RAW-01 §1.2`）：`master-full-delegate` 100% 权力上限对等（废除旧 6 项永久死禁区）、书面授权留痕、全权下核对点保留与对外不可逆动作硬确认 |
| `roles/supporter-relay.md` | `4,821 B` | **split & reshaped**（自旧 `details/roles.md` + `RAW-02 §1.4`）：0 决策纯传话 `supporter`（废除 `relay-limits`）、`PO (via Supporter): <words>` 原话效力、问题分流与无源码杂务边界 |
| `roles/stakeholder-review.md` | `5,786 B` | **split & newly distilled**（自旧 `details/roles.md` + `details/names.md` + `RAW-02/06`）：硬件级只读 `stakeholder` 子代理、`§2.1` / `.claude/agents/` 角色卡、信息可见性边界与 Review 仅限 PO/SM 召唤铁律 |
| `workflows/stage-gates.md` | `6,080 B` | **split & reshaped**（自旧 `details/gates.md` + `RAW-04/05` + `RAW-08 §§1.1,1.4,2`）：**5 道显式冲刺 `Gate`（含 `Gate (Increment → Test)`）与 5 道非线性 IDEO 模式 `Gate`（含 `Gate (Prototype → <Next mode or Close>)`）**、`read-the-goal`、规划期零源码 diff 与 `Gate (How → Increment)` 内联 git 授权 |
| `workflows/timed-waiting.md` | `5,773 B` | **split & newly distilled**（自旧 `details/gates.md` + `RAW-01 §1.2`）：显式开启的 5 分钟单发 `CronCreate(recurring: false)` 软门禁（避开 `:00`/`:30` 提前抖动、默认推荐方案先行、`CronDelete` 抢占撤销、不可逆对外动作永不自动放行） |
| `workflows/sprint-setup-and-splitting.md` | `5,820 B` | **split & reshaped**（自旧 `details/sprint.md`）：1:1 分支与 `scrum/sprint-NN-<suffix>/` 绑定、无日历截止日、小冲刺保留门禁、按实机试跑依赖与验证复杂度切分冲刺及双线并行共用文件先交屏障 |
| `workflows/team-and-refinement.md` | `6,059 B` | **reshaped**（自旧 `details/refinement.md` + `RAW-02/04` + `RAW-08 §§1.3,1.5`）：`What` 前由 SM 拉齐团队与 `.claude/worktrees/`（追平本地 `main`）、`§2.1` 纯体验 Map（零冲刺 HMW，`sprint-kernel/methods/` 3 篇 MIT 方法）、`§2.2` 自由精化与**按耦合度／验证复杂度评估 `Size`（废除会话数单位）** |
| `workflows/lightweight-how-and-build.md` | `6,130 B` | **split & reshaped**（自旧 `details/sprint.md` + `RAW-04` + `RAW-08 §§1.1,1.4,1.5`）：无表格轻量涌现 `How`（废除 4 列工作项与 `mark-done`）、重定义证明语义路线先过 PO 检查点、按文件 `git add`、日志与产物提交分离、超范围退单及在 `Gate (Increment → Test)` 前硬停手 |
| `workflows/independent-test.md` | `6,130 B` | **split & newly distilled**（自旧 `details/closing.md` + `details/roles.md` + `RAW-06` + `RAW-08 §§1.1,1.4,1.5`）：`Gate (Increment → Test)` 后的非施工方 `## 5. Test`、`§2.2` 判据冻结与非考试集预演、校验脚本反例红灯自测与盲区声明、只缩样本不跳真检、字面 AC 全过 ≠ 自动绿灯与三账分记 |
| `workflows/sprint-close-and-retro.md` | `6,026 B` | **split & reshaped**（自旧 `details/closing.md`）：`Gate (Test → Close)` 后无第 6/7 章的 Review（压缩入 `scrum/sprint/sprint-NN-<suffix>.md`、删活跃夹、刷新 `ProductBacklog.md`）+ Retro 单条项目记忆 + 单收官提交（退 worktree → ff 合入 `main` → 附注 Tag → 删 worktree/分支 → 刷看板） |
| `workflows/ideo-discovery-and-prototypes.md` | `6,107 B` | **reshaped**（自旧 `details/ideo-ending.md` + `RAW-05` + `RAW-08 §§1.1,1.3`）：42+3 方法双核分工、顶层并列 `scrum/ideo-<suffix>/`（分支弹性与未落地长驻）、`Define` 双轨 `POV + HMW`、5 道显式模式 `Gate`、空白子代理隔离发散与品味碰撞（不主动诱导投票）、一次性原型禁入增量及零归档文件收口 |
| `workflows/session-handoff.md` | `6,004 B` | **reshaped**（自旧 `details/handoff.md` + `RAW-04` + `RAW-08 §1.5`）：磁盘日志唯一交接单、顶部三行实时头、跨目录错峰写日志、定向 `/compact` 与压缩后重读原件、禁催促在忙／结对会话、合并人工确认点、第 4 章自检留痕与检查点配同步站会 |

### 4.3 四阶段 Knowledge Wiki `Workflow` 运行统计、`Check what ran` 对账与真实增量闭环证据

1. **仓外脱敏切批与基线四阶段 `Workflow` + `Check what ran` `18/18` 对账**：
   - `scripts/wiki_lint.py prepare-corpus`（双根仓外路径守卫已实测拦截工作树内与主仓 `main` 内输出路径）在仓外临时目录抽取并脱敏 `RAW-01..07`、L0 核心契约、`sprint-28..37` 归档、`ProductBacklog.md`、`docs/ExpertNotes.md` 及 **17 份 Sprint 28–37 Master / Developer `.jsonl` 会话文件（覆盖全部 15 条独立/分叉主线会话）**，共 **27 份文档 / 37 个切片 / 18 个批次（`batch-01..18`，总计 `1,803,167` 字符，单批 `<= 115K` 字符）**，100% 剥除本机路径、用户名、兄弟私有仓名与环境令牌。
   - 基线四阶段工作流 `wf_00d5e4ca-def`（38 子代理：`Extract` 18 + `Resolve` 1 + `Analyze` 18 + `Organize` 1）完成 37/38；按 `§3.2` 第 5 项 `Check what ran` 铁律核查 `journal.jsonl` 定位唯一因宿主服务瞬时重启未返回 `StructuredOutput` 的 `Analyze batch-01`（`RAW-01..07 + L0`），随即补跑 `wf_67190c8d-1b6`（1 `sonnet` `high` Analyzer，`183,157` tokens）达成 **`18/18` 批次 100% 反向对账闭环**，并将检出的 7 项细粒度溯源／细则对齐点（含 frontmatter `sources` 对行内 `[source]` 超集机械校验）全部落入 Commit A（`23f2ca8`）。
2. **`RAW-08` 真实增量编译闭环证据（`git diff 23f2ca8..5474eaf`）**：
   - **Step 1（Ingest & 红灯实证）**：在不触碰 `raws/01..07-*.md`（`0 B` diff）的前提下封板 `raws/08-five-gates-workflow-and-field-lessons.md`（`RAW-08`）并补齐双模板第 5 道 `Gate`；运行 `python -X utf8 -I scripts/wiki_lint.py check`（自动切换 `has_raw08: true`）当场对 Commit A 中 7 份仍含旧 4-Gate / 无门直交 / 一刀切禁 `Workflow` 表述的文件准确亮出红灯（`ok: false`，7 条违规命中）。
   - **Step 2（增量 Extract/Merge → Organize → 双透镜对抗审计 `Workflow`）**：运行 `wf_92c100c2-1d5`（5 `sonnet` 子代理：`2 medium` 分域增量提取归并 → `1 high` 索引重组与 Lint → `2 high` 并行只读对抗完备性 & 图谱隐私挑刺，`5/5` 完成，`772,176` tokens；途中按 SM 提醒立即 `TaskStop` 终止误因 1 字符差异重排的重复任务 `wmgsnz3gf`，并在完工后逐行复核 `git diff 23f2ca8` 全部 518 行差异，确认零重复段落、零丢行、零并发冲突残留）。
   - **Step 3（对抗发现收口与增量 `diff` 审阅）**：双透镜对抗挑刺精准抓出 `README.md:37` 与 `README.zh-CN.md:37` 会话示例残留「完工直接交接第 5 章 Test」旧句、`session-handoff.md:25` 未点名 `Gate (Increment → Test)`、`sprint-close-and-retro.md:15` Mermaid `G4` 编号残留及 `scrum-workspace.md` / `RAW-08` Mermaid `<...>` 标签在 `htmlLabels: true` 下被 DOMPurify 剥离的隐患；逐条修齐并追加 `raws/_log.md` 的 `ingest` / `compile` / `lint` 三条时间序记录后，`git diff 23f2ca8..5474eaf` 仅涉 **25 个文件（`+236 / -124` 行）**，干净呈现含 `(was 4 gates with no gate before Test until 2026-12-12, [source: RAW-08 §1.1 | as-of: 2026-12-12])` 等历史演进标注的真实增量维护闭环。

### 4.4 开发者自检汇总与机械门禁盲区说明（留在第 4 章，严禁跨入第 5 章）

- **11 项确定性自检（在 Commit B `5474eaf` 上全部通过）**：
  1. `python -X utf8 -I scripts/wiki_lint.py check` → **`ok: true`**（`topic_nodes: 21`，`has_raw08: true`，10 项 Agent Knowledge 图指标全 `0`，全部 21 节点与 `_index.md` `4,371–6,142 B <= 6,144 B` 纯 LF，frontmatter `sources` 100% 覆盖行级 `[source]`，0 隐私／路径／兄弟仓名／旧词残留，L0 零反向引用）；
  2. `python -X utf8 -I scripts/wiki_lint.py --selftest` → **`PASSED`（`cases_verified: 21`）**；
  3. `claude plugin validate --strict plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.` → **3/3 `Validation passed`**；
  4. `node --test scripts/check_dsh.mjs` → **`13/13` PASS**（含新语义域子文档相对路径递归实存断言、`wiki` 双分片 `< 8,192 cp` 与双端 Test 11 三形态归档隔离负例）；
  5. `npm pack --dry-run --json --ignore-scripts` → **`107` 文件，`raws/` 命中 = `0`，`plugins/ideo-scrum-wiki/` 打包 = `23` 文件**；
  6. `python -X utf8 -I scripts/check_docs.py` & `--selftest` → **`204` 链接 `0` 错，19 项 selftest `ok`**（含 `README.md` 与 `architecture/departures.md` 偏离表逐字一致及中英结构对等）；
  7. `python -X utf8 -I scripts/board_check/check.py selftest` → **`117` 项 `ok`**；
  8. `python -X utf8 -I scripts/stranger_test/driver.py selftest` → **`ok`（`0` failures）**；
  9. `sh -n plugins/ideo-scrum/hooks/commitments.sh` & `sh -n plugins/ideo-scrum-wiki/hooks/wiki-trigger.sh` → **退出码 `0`**；
  10. 只读红线 `0 B` 审计（相对分支合并基线 `037639f`）→ **`33` 份冻结文件（`AGENTS.md`、`CLAUDE.md`、`dsh/chunks.js`、`scrum/ProductBacklog.md`、`raws/01..07-*.md`、3 份 `plugin.json`/`package.json` 版本号 `0.8.2`、SG2020/SGEP/5 篇 `modes/*.md` 等）与 `38` 篇 Bootleg `## Cleaned Transcription` 全部 `0 B` diff**；
  11. 仓外临时脱敏语料目录已物理删除并复核不存在，工作树无任何 `open_questions/`、`escalations.md` 或 `MOVED TO` 残留。
- **机械校验盲区与收官随手提醒（遵循 `RAW-08 §1.5` 明示盲区原则）**：
  - `wiki_lint.py` 能机械保证图连通性、字节上限、符号出处实存、L0 零反向引用与已知淘汰词/隐私模式零回流，但**不替代对英文规则摘要语义准确度及真实角色会话检索顺手度的主观审读**（交由 SM 在 `## 5. Test` 结合 Codex 异构只读审阅与 `veteran-user` 外部视角独立检验）。
  - 因 `Gate (How → Increment)` 锁定 `AGENTS.md` 为 `0 B` 禁改红线，`AGENTS.md:61` 括号内仍有一处旧路径说明 `plugins/ideo-scrum-wiki/skills/wiki/details/closing.md`（及 `scrum/ProductBacklog.md` 中的旧 `details/` 与 4-Gate 描述），留待 SM 在收官／Review 阶段获权统一刷新。

Gate (Increment → Test): `2026-12-12T22:45:00+08:00[Asia/Shanghai]` — SM `# [master]-[main]-[manage sprint]` 核验工作树干净、提交链完整（`2146684 → 23f2ca8 → 5474eaf → c83554d`）且 `## 5. Test` 保持完全留空，依 PO SeaPawn `2026-12-12T15:15:27+08:00` 全权授权与 `15:26–15:52` 补充指令代理签行放行进入 SM 独立 `## 5. Test`（冻结被审代码快照 `5474eaf` / 日志快照 `c83554d` 执行确定性门禁、Haiku `plugin-validator`、干净只读 diff 审计、Codex 异构只读审阅与新鲜 `veteran-user` 审阅）。放行当时 `§1.1` Sprint Goal 原文快照：「可自演进且有据可查的方法论 Wiki：用遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链维基百科正式替换伴生插件里的过渡规约，每条核心规约都能追到不可变原料或原典出处、单页紧凑易读且跨宿主校验全过，并跑通「新反馈入原料库 → AI 增量编译与 Lint 查矛盾 → diff 审阅」的长期维护闭环——照着就能在日常多项目里按图索骥调用全部方法论，也能随实战经验持续增量演进而不失真。」

## 5. Test

> 独立核验主体：Scrum Master（`# [master]-[main]-[manage sprint]`）+ `plugin-dev:plugin-validator`（Haiku）+ 2 轮干净上下文只读 diff 审计子代理 + 新鲜只读 `veteran-user` stakeholder + 单遍只读 Codex 异构审阅（`gpt-6.2-astra` / `max`，`--no-daemon -s read-only --ephemeral`，原始报告落仓外 `S:\IDEO-Scrum-Archives\sprint-38-codex-review\report.md`）。
> 终版验证提交：**`919a9c2`**（代码与文档提交链：`2146684` → `23f2ca8` 基线 Commit A → `5474eaf` `RAW-08` 增量 Commit B → `c83554d` 第 4 章 → `defce1d` `Gate (Increment → Test)` → `f94b885` 修 `B1–B3` → `5b7d14b` 修 `V-B1/V-B2` → **`919a9c2`** 全量闭环 Codex 23 项；本日志提交同步补齐 `CM9`）。

### 5.1 多模态独立核验与返工闭环账单

| 核验层 | 受审提交 | 结论 | 发现与闭环实证 |
| --- | --- | --- | --- |
| **1. SM 全套确定性门禁 + 运行态实证** | `defce1d` → `5b7d14b` → **`919a9c2`** | **PASS（0 错）** | 在 **`919a9c2`** 实跑：`claude plugin validate --strict` 三处（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）3/3 PASS；`python -X utf8 -I scripts/wiki_lint.py check` **`ok: true`**（21 节点 / 4 域、`has_raw08: true`、10 项图指标全 `0`、最大节点 `6,142 B <= 6,144 B`、`_index.md` `5,984 B <= 6,144 B`、`SKILL.md` `14,206 B` / `14,092 cp > 8,192 cp`、0 BOM/CRLF）；`wiki_lint.py --selftest` **`49/49` PASS**；`node --test scripts/check_dsh.mjs` **`13/13` PASS**（含 Test 4 递归 23 篇旧名扫描 + Test 11 双端 3 形态 `scrum/sprint/` 归档与纯基线逐字节对齐）；`npm pack --dry-run --json --ignore-scripts` **`107` 文件 / `231,608 B` / `0.8.2` / 23 份 Wiki / 0 `raws` / 0 `details` / 0 `hooks`**；`check_docs.py` **`222` 链 `0` 错** / `--selftest` **`19/19` ok**；`board_check selftest` **`117/117` ok**；`stranger_test selftest` **ok**；`sh -n` 双 hook OK；双端 `commitments` 实盘同构 **`HOOK_PARITY: true`（`793` 字）**；DSH `0.2.3-alpha.4` 真 `app.asar` `@deepseek-ai/schemastery` & `cordis.patch.yml` 冒烟 PASS（`VOLATILE: false`、`wiki/memory/off` 合法、非法值拒收、只读 `stakeholder`）；SM 亲测 `CB1`（拒绝 `~/.claude/projects` 重叠）与 `CB3`（UNC/MSYS/非 ASCII `D:/`/紧邻中文私有词/`github_pat_` 全拦截）通过；活跃文件 grep 旧 `skills/wiki/details/` = **`0`**；`037639f..919a9c2` 全部冻结文件 `0 B` diff。 |
| **2. `plugin-dev:plugin-validator`（Haiku）** | `defce1d` → `5b7d14b` → **`919a9c2`** | **PASS（0 阻塞 / 0 警告）** | 对 `919a9c2` 独立复验双插件清单、3 命令、只读 `stakeholder`、3 核心内核（描述 `894–935` 字、0 反向引用）、伴生 `wiki`（描述 `385` 字、21 节点与修改项零断链/零超限）、双 hook（LF、零 `find`）与 `.claude-plugin/marketplace.json`，结论 **0 阻塞 / 0 警告**。 |
| **3. 干净上下文只读 diff / 脚本 / `RAW-08` 审计** | Round 1 `defce1d`；Round 2 `5b7d14b..919a9c2` | **Round 1 抓出 `B1–B3` → Round 2 PASS（23/23 闭环）** | Round 1 抓出 `scripts/wiki_lint.py` 3 项阻塞（`B1` `subprocess.run` 误插 `newline="\n"` 致双根失效、`B2` `assert_external_out_dir` 漏拦父目录叠加 `shutil.rmtree` 风险、`B3` `read_text(newline="\n")` 毁 CRLF `RAW-01..07` 溯源与 Python ≤ 3.12 兼容）及 `N1–N3` → Dev 于 `f94b885` 全修、SM 亲测复现通过；Round 2 逐项核实 `919a9c2` **23/23 闭环**（含 Python 3.10 AST 语法校验、0 丢删测试、0 冻结文件改动）。 |
| **4. 新鲜只读 `veteran-user` stakeholder 审阅** | `defce1d`（修复落地于 `5b7d14b`） | **有条件满意 → 2/2 阻塞全闭环** | 追查 6 条高频 solo+AI 路径，肯定 4 域深度拓扑、5-Gate 零注释模板与 `timed-waiting`/收官检查清单；抓出 **`V-B1`**（`lightweight-how-and-build.md:33` 返工时误写 `leaving ## 5. Test blank` 与保留 SM 编辑矛盾）与 **`V-B2`**（`docs/glossary.md:32` 死 slug `names-and-subagents` 及 `docs/` 13+ 处失效 `SKILL.md` 旧句柄）→ 均于 `5b7d14b` 闭环（同步 `independent-test.md:15`，`check_docs` 链数升至 `222` 且 0 错），并独立印证 PO 的 `_index.md` vs `SKILL.md` 冗余跳转观察（已在 `SKILL.md:12` 写明已加载 `SKILL.md` 时跳过 `_index.md`）。 |
| **5. 单遍只读 Codex 异构审阅（`gpt-6.2-astra` / `max`）** | `5b7d14b`（修复落地于 `919a9c2` + 本日志 `CM9`） | **原判 `5 B / 15 M / 4 L` → `24/24` 全闭环** | 核实无新增工作树 `codex.exe` broker 进程、工作区 `0 B`；Dev 在 `919a9c2` 一次性闭环全部 **`CB1–CB5`**、**`CM1–CM8, CM10–CM15`** 与 **`CL1–CL4`**（自测扩至 `49/49` 全覆盖 10 项图指标）；SM 于本日志行 49 闭环最后 1 项 **`CM9`**（`board_check` 实测关联 `PBI-109`）。 |

### 5.2 Output Done 与条目判据实证账（对照 `ProductBacklog.md §1.3`）

| Output Done 护栏 / 判据 | 状态 | 证据（提交 `919a9c2`） |
| --- | --- | --- |
| **源文忠实与授权合规** | **满足** | 38 篇 Bootleg `Cleaned Transcription`、5 篇 `modes/*.md`、SG2020/SGEP 摘录与 `RAW-01..07` 全部 `0 B` diff；`ideo-kernel/SKILL.md:8-9` 对齐 `ATTRIBUTION.md:63`；`SKILL.md:71` 与 `dual-host-architecture.md:15` 准确注明 `ideo-backlog-template.md` §2.1 四段式 *We met…* 例外（`CM13`）；`departures.md` 双头强制且与 `README.md` 逐字一致（`CM5` + `check_docs`）。 |
| **自足、无死链与旧值** | **满足** | `wiki_lint.py check` 10 项图指标全 `0`；`check_dsh.mjs` 递归实存校验与 Test 4 23 篇旧名扫描全过；`check_docs.py` **222 链 0 错**；活跃文件旧 `skills/wiki/details/` = **`0`**；L0 主插件 0 反向引用。 |
| **双端共正文且校验通过** | **满足** | `claude plugin validate --strict` 3/3、`plugin-validator`（Haiku）0/0、`check_dsh.mjs` 13/13、DSH `0.2.3-alpha.4` 真 `schemastery` 通过、`npm pack` 107 文件（23 份 Wiki / 0 `raws` / 0 `details` / 0 `hooks`）。 |
| **日志看板同步、零泄密** | **满足** | `board_check selftest` 117/117、`CM9` 修正后实测关联 `PBI-109`、双端 `commitments` 同构 `true`（`793` 字）；`wiki_lint.py` 共享强脱敏覆盖全部 `CB3` 向量 0 命中；仓外临时脱敏目录已物理删净，Codex 报告留仓外。 |
| **真实增量维护闭环（`PBI-109`）** | **满足** | `git diff 23f2ca8..5474eaf`（25 文件 `+236/-124`）留存完整 `RAW-08` `ingest → compile → _log.md → lint（先红后绿）→ diff` 证据，`wiki_lint.py --selftest` 49/49 固化正反变异回归；双模板 5-Gate 同步落地。 |

### 5.3 Outcome Done 信号账（对照 `ProductBacklog.md §1.3`）

| Outcome Done 护栏 | 状态 | 实证与观察边界 |
| --- | --- | --- |
| **角色守规约、少靠口述** | **尚未观察（跨项目日常待验证）** | `veteran-user` 盲审 6 条高频路径确认 4 域语义检索与 5-Gate 清晰可用（`V-B1/V-B2` 已修清）；真实跨项目日常效果待 `v0.9.0` 升级后以 `PBI-128` 实跑观察。 |
| **压缩重开与换端可续接** | **部分实证（静态与冒烟通过，长周期实跑待观察）** | `session-handoff.md`、`wiki-trigger.sh`、DSH `runtime-context` 双片重载与 21 节点 `<= 6,144 B`（免 10 KB MCP 截断）均通过门禁与实测；多期真实压缩续接留待升级后观察。 |
| **IDEO 先发散、助拍板** | **尚未观察（跨项目日常待验证）** | `ideo-backlog-template.md` 补齐 5-Gate、`ideo-kernel/SKILL.md:21-22,56` 与 `ideo-discovery-and-prototypes.md` 口径对齐；真实探索会话待后续观察。 |
| **凭公开文档可走通首冲刺** | **部分实证（文档一致，真陌生人无头未跑）** | `README*.md`、`docs/quick-start*.md`（含 `CM12`）、`docs/glossary.md`（222 链 0 错）与 `stranger_test selftest` 全绿；按 `AGENTS.md` 默认未跑无头体验测试。 |

### 5.4 `§1.2` 风险验证问题回标

| 风险 | 结论 | 依据 |
| --- | --- | --- |
| 1. 扫描大范围转录与旧记忆时混入已淘汰旧口径或本机隐私 | **是（风险已受控）** | 严格按 L0–L3 覆盖与 `RAW-08` 废止旧口径；Codex 抓出的 `CB1–CB5` 准备器与脱敏盲区已在 `919a9c2` 全闭环并经 `49/49` 自测 + SM 亲测验证；公开发布 Wiki 0 隐私/本机路径/兄弟仓名/淘汰词残留。 |
| 2. Wiki 编成空泛百科或单页过胖导致检索漏读与双端截断 | **是（风险已受控）** | 4 域 21 个高内聚原子节点（`4,371–6,142 B <= 6,144 B`）+ `_index.md`（`5,984 B`）+ DSH 双分片 `< 8,192 cp` 的 `SKILL.md`；`veteran-user` 6 路径实测确认优于旧平铺规约。 |
| 3. 溯源标注流于形式或与 L0 纯原典主插件口径打架 | **是（风险已受控）** | `wiki_lint.py` 机械校验行级 `[source: ... \| as-of: ...]`（含 `+`/缩进子列表与 `was` 行内溯源）与 frontmatter `sources` 双向 1:1 对齐并反查实存锚点；Codex 抓出的 `CM10/CM11/CM13/CM14/CL1` 语义张力已全部收平，L0 主插件 0 反向引用。 |
| 4. 增量维护只停在纸面而跑不通真实闭环 | **是（风险已受控）** | Commit A（`23f2ca8`）→ `RAW-08` 先亮红灯 → 5-agent 增量工作流 + Commit B（`5474eaf`，25 文件 `+236/-124`）+ `raws/_log.md` 实证完整，且修复 `CB5`/`CM15` 使后续 `S38+` / `RAW-09+` 增量准备与动态 `as-of` 可靠。 |

Gate (Test → Close): `2026-12-13T00:32:00+08:00[Asia/Shanghai]` — SM `# [master]-[main]-[manage sprint]` 核验终版代码 `919a9c2`（含 `CM9` 本日志补齐）5 层独立核验全部 0 阻塞 / 0 警告，依 PO SeaPawn `2026-12-13T00:31:23+08:00` 书面全权授权（「现在给你授权，直到全部做完，并且推送后，更新完本机插件之后结束。」）代理签行通过进入 Sprint Review / Retro 收官、合入 `main`、独立提交 `v0.9.0` 改号、推送 `origin` 及升级本机双端插件。代理 Review 决定记录：① `_index.md` vs `SKILL.md` 保持 `919a9c2` 已验态（`SKILL.md:12` 已明令跳过 `_index.md` 免运行时重复读，避免在 Codex 终审后做未复审结构大手术，将是否删 `_index.md` 单入口记入 `PBI-128` 可选评估项）；② 随收官刷新 `AGENTS.md:61` 与 `scrum/ProductBacklog.md`（并将 `veteran-user` 建议 #4 `commands/master.md:54-55` 措辞软化并入 `PBI-128` 备选说明）。放行当时 `§1.1` Sprint Goal 原文快照：「可自演进且有据可查的方法论 Wiki：用遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链维基百科正式替换伴生插件里的过渡规约，每条核心规约都能追到不可变原料或原典出处、单页紧凑易读且跨宿主校验全过，并跑通「新反馈入原料库 → AI 增量编译与 Lint 查矛盾 → diff 审阅」的长期维护闭环——照着就能在日常多项目里按图索骥调用全部方法论，也能随实战经验持续增量演进而不失真。」
