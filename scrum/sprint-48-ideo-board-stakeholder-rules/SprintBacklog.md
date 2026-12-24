# Sprint Backlog — Sprint 48 (看板职责剥离、IDEO 发散内联收口与双档 Stakeholder)

> Started: 2026-12-24 | Branch: sprint-48-ideo-board-stakeholder-rules | PO: SeaPawn | SM: Master (full delegation, 2026-12-24T09:48:54+08:00) | Dev: sprint-48-dev
> Now: 独立 ## 5. Test 三份证据台账已在终态产品提交 d91f193 上全部核验通过（含 plugin-validator、零偏见对抗审阅、Codex 异构只读审阅、陌生人只读盲测与熟手隔离沙盒实跑探针），推送终态提交跑云端 Ubuntu CI 终验并签发 Gate (Test → Close) 进入合入与收官
> Waiting for PO: None（PO 已全权授权经 PR + CI 闭环，并在全部收官后升 minor 版本至 0.10.0 更新本机插件）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 职责归位、发散见真章与双档验真：看板刷新彻底从 Master 主流程摘归 Supporter 与按需辅助，IDEO 走通头脑风暴发散链并在日志内联收口独立方案小节、允许保留未应用的 `ideo-*/` 原型，同时把 Stakeholder 分成只读审阅与隔离沙盒亲手实跑两档，照着就能在探索、交付与体验验收时各司其职不走过场。 |
| --- | --- |

> 背景（表外，不进承诺）：集中消化 `IDEO-Scrum` 全部 5 条待办反馈（`fb-038`、`fb-039`、`fb-040`、`fb-042`、`fb-043` → `PBI-143`–`PBI-146`），纠偏 Master 边推进边刷看板、Ideate 跳过头脑风暴、`PBI-138` 过度外置 `sketches/` 与一刀切删未应用原型、以及交互类改动 Stakeholder 只读看代码不实跑四处实战痛点。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 保留未应用原型的 `ideo-*/` 引发残留胶囊或钩子误扰 | 收口删除 `scrum/ideo-<suffix>/IdeoBacklog.md` 与已合入 `ideo-<suffix>` 分支、仅在仓内保留未应用 `scrum/ideo-<suffix>/prototype/*` 时，`board_check` 与双端承诺钩子是否均 `0` 报错、`0` 告警且不产出幽灵 `ideos` 胶囊？ |
| 多条规约合改撑爆伴生 Wiki `6,144 B` 单节点红线或造成时间倒挂 | 同批修订 `scrum-workspace`、`context-protection`、`five-roles`、`sprint-close-and-retro`、`stakeholder-review`、`ideo-discovery-and-prototypes` 等贴顶节点与 `raws/` 后，是否全部 Wiki 文件均 `<= 6,144 B`（纯去重或干净拆页而非电报压缩丢规则）、`prepare-corpus` 零时间倒挂且 `wiki_lint.py` 零报错？ |
| 开放 `Bash` 的实际体验者角色卡越界污染真实工作树或宿主家目录 | `.claude/agents/{veteran-user,first-time-user}.md` 启用第二档 `Bash` 实跑时，是否同时守住主插件 `agents/stakeholder.md` 硬件只读零改动、`SubagentStart` 盲测隔离不变，且在隔离真机 `claude-magpie.cmd -p` 探针中仅落盘 `%TEMP%`/`/tmp` 而保持真实工作树 `0 B` diff？ |
| 剥离 Master 看板职责后误伤单会话用户按需看看板闭环 | 摘除 Master 施工期/非看板 `## 5. Test`/收官强制刷看板负担并修正硬编码 `gitignored` 表述后，单会话用户在显式要求查看看板（如 `stranger_test` `5_board`）时是否仍可按需顺畅产出合规 `ScrumBoard.html`？ |

Gate (Why → What): 2026-12-24T10:14:00+08:00 — Master 依 PO 全权授权（2026-12-24T09:48:54+08:00）重读 `§1.1 Sprint Goal` 后签发进入 What，并完成 Pre-What Developer 工作树建支与规模评估

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / 下游用户与 AI 角色"]) --> S1["1. 开启探索或冲刺：Master 专注承诺与门禁，看板交 Supporter / 按需查看时刷新 (PBI-143)"]
    S1 --> S2["2. IDEO Ideate：外层头脑风暴碰撞品味 + 隔离子代理内嵌 Brainstorming → Selection → Sketch (PBI-144)"]
    S2 --> S3["3. IdeoBacklog 内联记录要点并在 ## 3. Ideate 末收口不编号 ### Proposal 方案小节 (PBI-145)"]
    S3 --> S4["4. 原型落入 ideo-*/prototype/ 与日志并重；收口删日志与已合入分支，未应用原型可留存不删 (PBI-145)"]
    S4 --> S5["5. 进入 ## 5. Test：纯文档走只读 Stakeholder，交互体感改动由实际体验者在隔离沙盒亲手实跑 (PBI-146)"]
    S5 --> E(["6. 探索内聚不丢资产、Master 零看板杂务干扰、交互缺陷在实跑中暴露收口"])
```

### 2.2 Refinement

| PBI | 规模 | 本期纳入范围 |
| --- | --- | --- |
| PBI-143 | S | 剥离 Master 施工期与非看板 `## 5. Test` 刷看板负担，划归 `Supporter`／按需查看时刷新，并清理硬编码 `gitignored` 漂移（`fb-038`） |
| PBI-144 | S | 固化 `Ideate` 外层头脑风暴与隔离方案子代理内嵌 `brainstorming → brainstorm-selection → independent-solution-sketches` 方法链及同模型三维选种防撞脸锁（`fb-039`） |
| PBI-145 | M | `ideo-backlog-template.md` `## 3. Ideate` 增设不编号 `### Proposal` 小节，撤回强制外置 `sketches/` 口径，明确未应用 `ideo-*/` 原型收口可保留不删及常驻校验（`fb-040`、`fb-042`） |
| PBI-146 | M | 建立 Stakeholder「只读审阅者 vs 隔离沙盒实际体验者」双档机制，升级本仓体验型角色卡与 `## 5. Test` 交互实跑门槛（`fb-043`） |

- **价值结果标准（Outcome Criteria）**：Master 全程聚焦承诺、门禁与验收而不再边干活边刷看板；做 `Ideate` 时自然走通头脑风暴发散与隔离子代理内嵌选种成案，探索日志内联好读且未落地的有价值原型可安全留在 `ideo-*/`；涉及钩子、命令、CLI 或 UI 等交互体感改动时，体验型 Stakeholder 真在隔离沙盒里亲手跑出体感反馈而非干读源码。
- **验收标准（Acceptance Criteria，含 Pre-What 核实的授权与边界约束）**：
  1. **`AC-1` 看板职责剥离与追踪态中性化（`PBI-143`）**：同步修订 `RAW-02/05/07/11`、伴生 Wiki（`SKILL.md`、`supporter-relay.md`、`context-protection.md`、`stateless-board.md`、`scrum-workspace.md`、`product-log.md`、`sprint-close-and-retro.md`、`ideo-discovery-and-prototypes.md`）、双语 `README*.md`、`docs/quick-start*.md` 与获授权范围内的 `AGENTS.md`——明确日常看板维护归属零决策 `Supporter`（无 `Supporter` 时仅在用户显式要求查看看板或收官后按需由轻量辅助生成，兼容单会话 `stranger_test` `5_board`），摘除 Master 施工期刷看板、非看板冲刺 `## 5. Test` 核查 worktree 看板等要求；去掉把 `scrum/ScrumBoard.html` 写死为必 `gitignored` 的失真表述（保留 `.worktreeinclude` 排除与 Developer 工作树 `0 B` 禁改看板红线）。
  2. **`AC-2` `Ideate` 头脑风暴原生发散链与防撞脸隔离（`PBI-144`）**：在 `ideo-kernel/SKILL.md`（不动 `description` frontmatter，保持 `894 <= 1024` 字符与对 Wiki `0` 反向耦合，DSH 分片 `< 8,192 cp`）、`brainstorming.md` 与 `brainstorm-selection.md` 的插件约定节（严守 d.school `## Cleaned Transcription` 与 `modes/ideate.md` `0 B` diff）、MIT 原创方法 `independent-solution-sketches.md` 与 `cross-domain-reference-scan.md`（严守 `<= 50` LF 行、校准先例扫描第 4 步不向隔离子代理喂预过滤脑暴池/先例摘要），以及 `RAW-04/05`、Wiki `ideo-discovery-and-prototypes.md` 与 `lightweight-how-and-build.md` 中落地四要点：① 外层按需 `Brainstorming`（配故事化先例对齐）碰撞 PO 品味底线；② 隔离子代理只收纯问题框（`POV + HMW + Design Guidelines + 已确认品味底线 + 客观宿主物理边界`），在干净上下文自主跑完 `Brainstorming`（12–15 条零评判点子）→ `Brainstorm selection` → `Independent Solution Sketches`（完整可冷读方案卡，附内部风暴清单与选种理由）；③ 同模型多路并行借 `brainstorm-selection.md` 原典三维选种视角（`Rational choice`、`Most likely to delight`、`Long shot`）错开极点（可配 1 路无限制高推理对照）；④ 明示禁读/抄现行实现源码，宿主自动挂载的 `AGENTS.md`/`CLAUDE.md` 仅作外壳背景。
  3. **`AC-3` `IdeoBacklog` 不编号 `### Proposal` 小节、撤回强制 `sketches/` 外置与保留未应用原型（`PBI-145`）**：① `plugins/ideo-scrum/template/ideo-backlog-template.md` 在 `## 3. Ideate` 下、`Gate (Ideate → <Next mode or Close>)` 前新增纯骨架不编号三级标题 `### Proposal`（零 HTML 注释；伴生 Wiki 注明中文日志对应 `### 方案` 或 `### 原型方案`，且 `board_check` 对旧日志/早期阶段日志保持向后兼容不强制报错）；② 撤回 `PBI-138`「日志只留极简摘要、发散池与方案强制外置 `sketches/`」规则，联动更新 `ideo-kernel/SKILL.md`、`RAW-05/06/11`、`raws/README.md`、关联 Wiki 节点、双语 `README*.md`、`docs/quick-start*.md`、`docs/glossary.md` 与 `AGENTS.md`——主日志照常内联记录关键发散/脑暴摘要、独立方案小节与 `## 5. Test` 证据（可链向同夹原型，不要求建 `sketches/` 或外置文档索引）；③ 明确 `<track>/scrum/ideo-<suffix>/` 下原型（如 `prototype/`）对标 Sprint `Increment` 与日志同等重要（仍严禁混入正式产品增量），收口时删除已收口 `IdeoBacklog.md` 与已合入本地 `ideo-<suffix>` 分支（防 `board_check` 分支扫描复活旧胶囊），而已应用/废弃物清理、**未应用的原型可保留在 `ideo-<suffix>/` 下不删**；④ 在 `scripts/check_dsh.mjs`、`scripts/wiki_lint.py` 与 `scripts/board_check/check.py` 增补模板 `### Proposal` 与「删 `IdeoBacklog.md` + 留 `ideo-<suffix>/prototype/*` 零胶囊/零告警」常驻自测。
  4. **`AC-4` Stakeholder 只读审阅者与隔离沙盒实际体验者双档分流（`PBI-146`）**：① 主插件 `plugins/ideo-scrum/agents/stakeholder.md`、`cordis.patch.yml` 与本仓 `.claude/agents/public-reader.md` 保持 `0 B` 硬件只读（第一档「只读审阅者」：`Read, Grep, Glob, Skill`，服务纯文档、规约、架构合规与 `second-opinion`）；② 升级本仓 `.claude/agents/{veteran-user,first-time-user}.md`（保留原 `name` 以守住 `SubagentStart` 注入/盲测分流契约）：`tools: Read, Grep, Glob, Skill, Bash`、`disallowedTools: Write, Edit, NotebookEdit, Agent`，并在卡片正文写入双档切换与四条硬沙盒红线（纯文档召唤时 `0` `Bash`；交互体感召唤时必须在 `%TEMP%`/`$TMPDIR`/`/tmp` 一次性目录配隔离 `CLAUDE_CONFIG_DIR`/`CLAUDE_PLUGIN_DATA` 或临时 DSH profile 亲手实跑日常工作流，保持真实工作树 `0 B` diff、零提交/标签、零 `git push`/`gh`/外部写操作、零触碰真实家目录配置）；③ 同步更新 `RAW-02/06`、Wiki（`stakeholder-review.md`、`independent-test.md`、`context-protection.md`、`five-roles.md`）及双语文档——规定凡涉及钩子、命令/技能触发、`/compact` 续接、多轨选轨、看板/UI、CLI、安装迁移等交互体感改动，`§2.2` 冻结 `## 5. Test` 门槛须至少包含一路第二档「实际体验者」隔离沙盒实跑（本仓用体验型角色卡，未建卡下游仓或 DSH 派承载单张 `§2.1` 角色卡的隔离沙盒体验子会话），纯只读审阅不可替代；④ 全部 Wiki 文件保持纯 LF 且 `<= 6,144 B`（贴顶节点优先去重或干净拆页同步 `_index.md`，禁电报式删规则）。
- **明确不纳入范围（Out of Scope）**：`plugins/ideo-scrum/hooks/commitments.sh` 与 `dsh/commitments.js` 代码逻辑（保持 `0 B`）、`plugins/ideo-scrum/board/scrum-board-template.html`（保持 `0 B`）、主插件 `plugins/ideo-scrum/agents/stakeholder.md` 与 `cordis.patch.yml`（保持 `0 B`）、多轨看板重构（归 `PBI-124`）、工作树内 `scrum/ProductBacklog.md` 与 `scrum/ScrumBoard.html`（工作树内保持 `0 B`，收官在 `main` 刷新 `ProductBacklog.md`），以及 `0.10.0` 版本号升级（按规矩在冲刺合入收官后单独提交发布）。
- **冻结 `## 5. Test` 验收门槛（Frozen Test Bars）**：
  1. **确定性与云端 Ubuntu CI 7/7 全绿 + 插件严格校验**：`claude plugin validate --strict`（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）+ `plugin-dev:plugin-validator`（显式 `model: haiku`），本地与 PR 触发的 GitHub Actions `ubuntu-latest` CI 全部 7 步（`check_dsh.mjs`、`wiki_lint.py check` & `--selftest` 含外部临时目录 `prepare-corpus` 无时间倒挂、`check_docs.py` & `--selftest`、`board_check/check.py selftest`、`check_pack.mjs` & `--selftest`）全绿，并对新增校验断言执行受控红灯→修绿自证。
  2. **非构建者双路独立代码/规约审查**：派全新零偏见只读 `review` 子代理 + 单遍跨模型 `codex exec -s read-only`（经 `stdin` 自足包投喂规格与完整 diff，零子壳调用）独立审计全部改动文件、MIT 行数上限、d.school 原文 `0 B` diff、双插件零反向耦合与测试断言防软腐烂。
  3. **双档 Stakeholder 实战双验**：① 第一档只读审阅：派全新进程内只读 `ideo-scrum:stakeholder`（承载 `陌生人` 角色卡，仅看公开插件、`README*`、`docs/*`）独立核验新模板、原型留存与双档说明的可理解度；② 第二档实际体验者沙盒实跑（规避主会话启动时旧 `.claude/agents/` 缓存限制）：在 `%TEMP%` 隔离工作区副本以 `claude-magpie.cmd -p` 启动全新会话调用更新后的 `veteran-user` 实际体验者（配最小白名单环境与隔离 `CLAUDE_PLUGIN_DATA`），由其亲手用 `Bash` 在 `%TEMP%` 沙盒内演练「`IdeoBacklog.md` `### Proposal` 创建 → 收口删 `IdeoBacklog.md` 保留未应用 `ideo-*/prototype/` → 运行 `board_check` 与 `commitments.sh` 验证零幽灵胶囊零干扰」，从会话流日志核实原生 `Bash` 命中且真实工作树保持 `0 B` diff。

Gate (What → How): 2026-12-24T10:14:00+08:00 — Master 依 PO 全权授权重读 `§1.1 Sprint Goal` 后签发进入 How（授权范围含 `AGENTS.md` 对齐同步，锁定 `§2.2` AC 与冻结 Test 门槛）

## 3. How

| Slice | Actionable Plan |
| --- | --- |
| ✓ (PBI-144, PBI-145) 主插件 L0 模板与 IDEO 发散方法链精修 | 在 `ideo-backlog-template.md` `## 3. Ideate` 末、`Gate (Ideate → <Next mode or Close>)` 前补纯骨架 `### Proposal`（零 HTML 注释）；更新 `ideo-kernel/SKILL.md`（不动 `description`，保 `< 8,192 cp` 分片与零 Wiki 耦合）、`brainstorming.md`/`brainstorm-selection.md` 约定节（d.school `## Cleaned Transcription` 与 `modes/ideate.md` 严守 `0 B` diff）及 MIT 方法 `independent-solution-sketches.md`/`cross-domain-reference-scan.md`（均 `<= 50` LF 行，落地外层脑暴碰撞品味 + 隔离子代理纯问题框自主跑 `Brainstorming → Selection → Sketch` 三维选种防撞脸锁，并撤回强制外置 `sketches/`）。 |
| ✓ (PBI-146) 本仓双档 Stakeholder 体验型角色卡沙盒升级 | 保持主插件 `plugins/ideo-scrum/agents/stakeholder.md`、`cordis.patch.yml` 与 `.claude/agents/public-reader.md` `0 B` 硬件只读；升级 `.claude/agents/{veteran-user,first-time-user}.md`（保留原 `name` 守住 `SubagentStart` 分流契约，设 `tools: Read, Grep, Glob, Skill, Bash`、`disallowedTools: Write, Edit, NotebookEdit, Agent`），写入纯文档召唤 `0` `Bash` 与交互体感召唤须在 `%TEMP%`/`$TMPDIR`/`/tmp` 一次性目录配隔离配置亲手实跑、保真实工作树 `0 B` diff、禁外部写操作与禁碰真实家目录四条硬红线。 |
| ✓ (PBI-143, PBI-144, PBI-145, PBI-146) 原料库 `raws/` 就地演进与零时间倒挂留痕 | 就地修订实质演进的主主题篇 `RAW-02/05/07/11`（刷 `updated_at: "2026-12-24"` 并保留/补齐 `supersedes_or_tensions` 显式优先级保留条款）及 `raws/README.md`，对正文仍含 `RAW-08/09/11` 旧被覆盖历史条文的 `RAW-04/06` 仅补衔接说明与 `supersedes_or_tensions` 锚点而**不写 `updated_at`**（使 `extract_doc_as_of` 维持 `2026-12-12`，杜绝 `prepare-corpus` 时间倒挂），同步在 `raws/_log.md` 追加 `+08:00[Asia/Shanghai]` `revise` 记录。 |
| ✓ (PBI-143, PBI-144, PBI-145, PBI-146) 伴生 Wiki 图谱同步（`<= 6,144 B`）与双语文档对齐 | 同步更新 `ideo-scrum-wiki` 关联节点（`SKILL.md`、`supporter-relay`、`context-protection`、`five-roles`、`stakeholder-review`、`stateless-board`、`scrum-workspace`、`product-log`、`terms-and-templates`、`sprint-close-and-retro`、`ideo-discovery-and-prototypes`、`lightweight-how-and-build`、`independent-test`）并刷 `updated: "2026-12-24"`（借撤回 `PBI-138` 冗余与同节点去重保 `<= 6,144 B`；若单节点仍贴顶则干净拆页同步 `_index.md`，禁电报删规则）；成对同步 `README*.md`、`docs/quick-start*.md`、`docs/glossary.md` 与获授权的 `AGENTS.md`，追加 `raws/_log.md` `compile` 记录。 |
| ✓ (PBI-145) 常驻校验与红绿回归自测（`check_dsh` / `wiki_lint` / `board_check`） | 在 `scripts/check_dsh.mjs`、`scripts/wiki_lint.py` 与 `scripts/board_check/check.py` 增补 `ideo-backlog-template.md` `### Proposal` 纯骨架断言、Wiki 撤回强制外置 `sketches/` 防回归规则、以及「收口删 `IdeoBacklog.md` 与已合入分支、仅保留 `scrum/ideo-<suffix>/prototype/*` 时 `board_check` 与承诺钩子零报错/零告警/零幽灵 `ideos` 胶囊」正反自测（不对既有活跃 `IdeoBacklog.md` 强制要求 `### Proposal`），跑通本地确定性校验并追加 `raws/_log.md` `lint` 记录。 |

- **关键技术微决策（Micro-Decisions）**：
  1. **`raws/` 零时间倒挂（`updated_at` vs `supersedes_or_tensions`）**：严格遵循 `_schema.md §2`——仅对实质演进的主主题文件 `raws/{02,05,07,11}-*.md` 写入 `updated_at: "2026-12-24"` 并保留 `显式优先级保留` 条款；`raws/{04,06}-*.md` 因正文仍留有被 `RAW-08/09/11` 覆盖的早期 4-Gate / 归档夹历史描述，仅补衔接说明与 `supersedes_or_tensions` 指向而**绝不新增 `updated_at`**，使 `wiki_lint.py` 的 `extract_doc_as_of()` 继续提取其 `captured_at`（`2026-12-12`），确保 `prepare-corpus` 零时间倒挂。
  2. **贴顶 `<= 6,144 B` Wiki 节点控容策略**：在 `scrum-workspace.md`（`5,859 B`）、`context-protection.md`（`5,857 B`）、`five-roles.md`（`5,771 B`）、`sprint-close-and-retro.md`（`5,687 B`）、`stakeholder-review.md`（`5,640 B`）、`ideo-discovery-and-prototypes.md`（`5,607 B`）中，先撤回 `PBI-138` 强制 `sketches/` 外置冗余并归并同节点重复限定词（目标 `<= 6,000 B`，纯 LF）；若 `stakeholder-review.md` 完整写入双档与四条硬沙盒红线后仍超 `6,050 B`，则按 `_schema.md` 干净拆出独立 `roles/` 节点并同步 `_index.md`，绝不用电报式缩写丢规则。
  3. **MIT `<= 50` LF 行与检查脚本不严于约定**：`independent-solution-sketches.md` 与 `cross-domain-reference-scan.md` 保持 `<= 50` LF 行（校准 `cross-domain-reference-scan.md` 第 4 步：纯问题框隔离子代理禁喂 Master 预过滤脑暴池或合并先例摘要，仅在单子代理对照实验需锚定单一原始机制卡时按单卡隔离投喂）；新增 `### Proposal` 结构断言仅锁 `ideo-backlog-template.md` 骨架，`board_check` 对历史及早期活跃 `IdeoBacklog.md` 保持 100% 向后兼容。
- **文件读写边界锁（File Bounds Lock）**：
  - **可写白名单（Writable）**：`plugins/ideo-scrum/template/ideo-backlog-template.md`、`plugins/ideo-scrum/skills/ideo-kernel/SKILL.md`、`plugins/ideo-scrum/skills/ideo-kernel/methods/{brainstorming,brainstorm-selection,independent-solution-sketches,cross-domain-reference-scan}.md`、`.claude/agents/{veteran-user,first-time-user}.md`、`raws/{02,04,05,06,07,11}-*.md`、`raws/{README,_log}.md`、`plugins/ideo-scrum-wiki/skills/wiki/{SKILL,_index}.md` 及关联 `roles/`、`artifacts/`、`workflows/` 节点、`README.md`、`README.zh-CN.md`、`docs/{quick-start,quick-start.zh-CN,maintaining,maintaining.zh-CN,glossary}.md`（`maintaining*.md` 仅在需同步双档/自测口径时成对微调，否则保 `0 B`）、`AGENTS.md`、`scripts/{check_dsh.mjs,wiki_lint.py}`、`scripts/board_check/check.py`、以及本日志 `scrum/sprint-48-ideo-board-stakeholder-rules/SprintBacklog.md`（日志提交与产品提交严格分离）。
  - **硬只读保护（Read-Only `0 B`）**：`plugins/ideo-scrum/hooks/commitments.sh`、`plugins/ideo-scrum-wiki/hooks/wiki-trigger.sh`、`dsh/*`、`cordis.patch.yml`、`plugins/ideo-scrum/agents/stakeholder.md`、`.claude/agents/public-reader.md`、`plugins/ideo-scrum/board/scrum-board-template.html`、`plugins/ideo-scrum/skills/ideo-kernel/modes/*.md`、`brainstorming.md` 与 `brainstorm-selection.md` 的 `## Cleaned Transcription` 原典段落、版本号清单文件（`plugin.json` / `marketplace.json` / `package.json`），以及工作树内 `scrum/ProductBacklog.md` 与 `scrum/ScrumBoard.html`。

Gate (How → Increment): 2026-12-24T10:20:00+08:00 — Master 依 PO 全权授权重读 `§1.1 Sprint Goal` 后签发放行施工；Git 与文件边界锁：仅限在工作树分支 `sprint-48-ideo-board-stakeholder-rules` 按文件逐个 `git add` 提交可写白名单文件（产品提交与 `SprintBacklog.md` 日志提交严格分离），硬只读列表（含 `commitments.sh`、`wiki-trigger.sh`、`dsh/*`、`cordis.patch.yml`、`plugins/ideo-scrum/agents/stakeholder.md`、`.claude/agents/public-reader.md`、`scrum-board-template.html`、`modes/*.md`、d.school `## Cleaned Transcription`、版本号清单及工作树内 `scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`）严守 `0 B` diff，严禁 Developer 执行 `git push`、`git tag`、`merge` 或开启 PR，完工后停在 `Gate (Increment → Test): Pending` 且 `## 5. Test` 完全留空

## 4. Increment

- **PO 书面授权与补充原话留痕（Verbatim PO Written Handover）**：
  - `2026-12-24T09:48:54+08:00` PO 原话：「Master，我们现在的 feedback 里面有好几个你这个项目下面的反馈，我现在全权授权给你请你帮我将这些反馈全部处理掉可以通过 PR 的方式，我现在全权授权给你」
  - `2026-12-24` PO (via Supporter) 补充原话：「现在全权授权。补充一条：最后往往前推版本的时候，等所有东西都处理好了，往前推一个小版本（minor），并更新本机所有插件，尤其是 Claude Code 上的插件一定要更新掉。」
- **产品提交（与日志提交严格分离，按文件逐一 `git add`）**：
  - `b416bea`（`b416bea148f8232ddadc83fd0054eb58ec6ac32f`）：`feat(sprint-48): 剥离 Master 看板职责、落地 Ideate 发散链与 Proposal 内联收口及双档 Stakeholder（PBI-143..146）`（`44 files changed, 586 insertions(+), 238 deletions(-)`）。
- **按切片交付摘要与边界核对**：
  1. **Slice 1 — 主插件 L0 模板与 IDEO 发散方法链（`PBI-144`、`PBI-145`）**：
     - `plugins/ideo-scrum/template/ideo-backlog-template.md`：在 `## 3. Ideate` 下、`Gate (Ideate → <Next mode or Close>)` 前新增纯骨架不编号 `### Proposal`（`0` HTML 注释，对 `wiki` `0` 反向引用）。
     - `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md`：保持 `description` frontmatter `0 B` 不变（`894 <= 1024` 字符），更新 `Use Protocol` 第 4–6 条与方法目录触发描述，明确外层头脑风暴碰撞品味 + 纯问题框隔离子代理内嵌 `Brainstorming → Selection → Sketch` 方法链，撤回强制外置 `sketches/` 口径，强调 `ideo-*/prototype/` 与日志同等重要且收口可留存未应用原型。
     - `plugins/ideo-scrum/skills/ideo-kernel/methods/{brainstorming,brainstorm-selection}.md`：仅更新 `## Use Notes` 约定节（d.school `## Cleaned Transcription` 原典段落与 `modes/*.md` 经字节级核对保持 `0 B` diff），落地外层脑暴与同模型多路三维错位选种视角（`Rational choice`、`Most likely to delight`、`Long shot` + 可选无限制高推理对照）。
     - `plugins/ideo-scrum/skills/ideo-kernel/methods/{independent-solution-sketches,cross-domain-reference-scan}.md`：两份 MIT 原创方法均控制在 `48 <= 50` LF 行；`cross-domain-reference-scan.md` 第 4 步校准为不向隔离子代理投喂 Master 预过滤脑暴池或合并先例摘要（仅单子代理对照实验测单一机制时传单张原始卡），`independent-solution-sketches.md` 固化 4 步「纯问题框 → 12–15 条零评判脑暴 → 错位选种 → 可冷读方案卡（附内部风暴清单与选种理由）」及禁读/抄现行实现源码（`AGENTS.md`/`CLAUDE.md` 仅作外壳背景）。
  2. **Slice 2 — 双档 Stakeholder 体验型角色卡沙盒升级（`PBI-146`）**：
     - 主插件 `plugins/ideo-scrum/agents/stakeholder.md`、`cordis.patch.yml` 与 `.claude/agents/public-reader.md` 保持 `0 B` 硬件只读（第一档「只读审阅者」）。
     - 升级 `.claude/agents/{veteran-user,first-time-user}.md`：保留原 `name`（守住 `commitments.sh` `SubagentStart` 向 `veteran-user` 注入承诺而跳过 `first-time-*`/`public-reader` 的多轨盲测隔离契约），设 `tools: Read, Grep, Glob, Skill, Bash`、`disallowedTools: Write, Edit, NotebookEdit, Agent`，写入纯文档召唤 `0` `Bash` 与交互体感召唤四条硬沙盒红线（`%TEMP%`/`$TMPDIR`/`/tmp` 一次性目录配隔离 `CLAUDE_CONFIG_DIR`/`CLAUDE_PLUGIN_DATA` 或临时 DSH profile 亲手实跑、真实工作树 `0 B` diff 零提交/标签、零 `git push`/`gh`/外部写、零触碰真实家目录并在退出前清理临时沙盒；`first-time-user` 额外严禁借 `Bash` 或读工具窥探内部 `scrum/`、`raws/`、`AGENTS.md`、git 历史或记忆）。
  3. **Slice 3 — `raws/` 就地演进与零时间倒挂留痕（`PBI-143`..`PBI-146`）**：
     - 实质演进的主主题文件 `raws/{02,05,07,11}-*.md` 更新 `updated_at: "2026-12-24"` 并保留/补齐 `supersedes_or_tensions` 显式优先级保留条款，同步 `raws/README.md`；正文仍含被 `RAW-08/09/11` 覆盖历史条文的 `raws/{04,06}-*.md` 仅补衔接指向与 `supersedes_or_tensions` 而**不写 `updated_at`**（仓外 `%TEMP%` 实测 `prepare-corpus` 确认 `RAW-04` 与 `RAW-06` 均维持 `as-of: 2026-12-12`，`12/12` RAW 文档零时间倒挂）；`raws/_log.md` 依序追加 `revise`、`compile`、`lint` 三条 `+08:00[Asia/Shanghai]` 记录，全目录保持纯 LF（`0` `\r\n`）。
  4. **Slice 4 — 伴生 Wiki 图谱同步（`29` 文件全量 `<= 6,144 B` 纯 LF）与双语文档对齐**：
     - 更新 `SKILL.md`（单分片 `< 7,200 cp`）、`_index.md` 与 `15` 个既有主题节点，并按 `## 3. How` 微决策 2 从超 `6,050 B` 的贴顶节点干净拆出 `roles/stakeholder-sandbox.md`（`4,361 B`，承载第二档实际体验者、启动期缓存子会话规则、`## 5. Test` 交互门槛与四条硬沙盒红线）与 `workflows/ideate-brainstorm-chain.md`（`3,968 B`，承载外层品味碰撞脑暴、纯问题框三方法子代理链与三维错位选种），总主题节点 `27` 个（含根入口共 `29` 个 `.md`），最大文件 `workflows/sprint-close-and-retro.md` `6,037 B <= 6,144 B`，全量纯 LF（`0` `\r\n`、`0` BOM），零电报式删规则。
     - 成对同步 `README.md`、`README.zh-CN.md`（首行版本 `v0.9.4` 与 `departures.md` 对照表 `0 B` 不动）、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`、`docs/glossary.md` 与获授权的 `AGENTS.md`（`docs/maintaining*.md` 核对无需改动保持 `0 B`）。
  5. **Slice 5 — 常驻校验与红绿回归自测（`PBI-143`..`PBI-146`）**：
     - `scripts/check_dsh.mjs`：新增 `ideo-backlog-template.md` `### Proposal` 骨架位置断言及 `S48-01` 子测试（覆盖收口删 `IdeoBacklog.md` 后仅留含诱饵承诺表的 `scrum/ideo-*/prototype/*` 时 DSH `readCommitments` 与 CC `commitments.sh` 均零干扰、`ideo-kernel` 4 篇 MIT 方法 `<= 50` LF 行、以及双档 Stakeholder 4 张卡片 `name`/`tools`/`disallowedTools`/沙盒红线契约）。
     - `scripts/wiki_lint.py`：新增 `ideo-backlog-template.md` 不编号 `### Proposal` 顺序校验、活跃 Wiki 正文强制 `sketches/` 外置与硬编码必 `gitignored` 看板两项防回归规则（兼容 `(was ... until ...)` 历史从句与中性策略近邻正例），`EXPECTED_SELFTEST_CASES` 由 `105` 升至 `110`。
     - `scripts/board_check/check.py`：新增 `Sprint 48` 自测组（验证含 `### Proposal` / `### 方案` 与旧版不含 `### Proposal` 的 `IdeoBacklog.md` 均向后兼容通过；以负例对照证明收口未删本地 `ideo-<suffix>` 分支会由分支扫描复活胶囊，而删 `IdeoBacklog.md` + 删已合入 `ideo-<suffix>` 分支 + 保留 `scrum/ideo-<suffix>/prototype/*` 时 `ideos == []`、`0` 报错、`0` 告警）。
- **开发者施工期自检摘要（Developer Chapter 4 Self-Checks；正式非构建者验收留待 `## 5. Test`）**：

| 自检项 | 命令 / 方法 | 结果 |
| --- | --- | --- |
| 插件清单严格校验 | `claude plugin validate --strict`（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`） | `3/3` 通过（`0` error / `0` warning） |
| 双端适配与钩子套件 | `node --test scripts/check_dsh.mjs` | `70/70` 全部通过（含新增 `S48-01`） |
| 新增断言受控红→绿自证 | 临时移除模板 `### Proposal` 与 `veteran-user.md` `Bash` 触发 `check_dsh.mjs` 精确红灯后字节级还原复跑绿灯 | 红灯精确命中预期断言，还原后 `0 B` 差异绿灯通过 |
| 伴生 Wiki 图谱与 110 例突变自测 | `python3 -X utf8 -I scripts/wiki_lint.py check` & `--selftest` | `ok: true`（`topic_nodes: 27`，10 项图指标全 `0`，最大 `6,037 B` 纯 LF）；`--selftest` `110/110` `PASSED` |
| 仓外 `%TEMP%` 语料准备零时间倒挂 | `python3 -X utf8 -I scripts/wiki_lint.py prepare-corpus --out-dir <temp>`（验完即删临时夹） | `12/12` RAW 正常导出，`RAW-04/06` 保持 `as-of: 2026-12-12`，零时间倒挂 |
| 双语公开文档与词汇表对等校验 | `python3 -X utf8 -I scripts/check_docs.py` & `--selftest` | `241` 链接 `0` 报错；`--selftest` `19/19` 通过 |
| 看板提取、留存原型与分支扫描自测 | `python3 -X utf8 -I scripts/board_check/check.py selftest` | `180/180` 通过（`0` failures） |
| DSH 打包白名单与自测 | `node scripts/check_pack.mjs` & `--selftest` | `ok: true`（`113` entries，`wikiTopicNodes: 27`）；`--selftest` `27/27` 通过 |
| 硬只读与隐私脱敏边界核对 | `git diff refs/heads/main -- <14 项硬只读路径>`、d.school `## Cleaned Transcription` 比对与全量 diff 凭据扫描 | 硬只读与原典段落全量 `0 B` diff，diff 凭据/路径泄漏 `0` 命中 |

- **`## 5. Test` 有界返工记录（Bounded `Test` Remediation — `R-01`..`R-06`，产品提交 `59d856b` / `59d856b7f0f76c75e88aa5fe1a96967c70333727`）**：
  - **SM 可写白名单扩权备案（SM Whitelist Expansion Approval）**：依 Master 显式书面授权，对 `plugins/ideo-scrum/skills/scrum-kernel/SKILL.md:103` 执行 2 词陈旧文案清理（`"Canonical structure and comments"` → `"Canonical pure-skeleton structure"`，frontmatter `description` `0 B` 改动、对伴生 Wiki `0 B` 反向耦合）。
  - **单提交批量整改清单（`23` 个文件，`+226 / -81`，保持 `Gate (Increment → Test)` 与 `## 5. Test` `0 B` 未触碰）**：
    1. **`R-01`（`scripts/wiki_lint.py` 正则精度与反引号／折行防绕过）**：新增 `normalize_active_prose_units()` 合并段落／列表项内单换行折行、剥离 `(was ... until YYYY-MM-DD)` 后将行内 `` `token` `` 解包为 `token`（保留文本而非删空 code span）；将 `PBI-143` 硬编码 `gitignored` 检查收敛至同分句 `ScrumBoard`/`scrum-board` 邻近作用域（杜绝 `Ensure .env.local stays gitignored` 误报，同时拦住 `` `scrum/ScrumBoard.html` stays `gitignored` ``、`` `scrum/ScrumBoard.html` is gitignored `` 与无 `root` 的 ``gitignored `scrum/ScrumBoard.html` ``）；扩展 `PBI-145` 拦住反引号与跨行折行的 ``offloading `raw pools` / `brainstorm pools` / `proposals` to `sketches/` ``、`` `IdeoBacklog` / `IdeoBacklog.md` concise summary `` 与 ``concise `IdeoBacklog.md` + subfolders``；新增 `.env.local` 正向近邻与反引号／折行负向突变自测（`EXPECTED_SELFTEST_CASES: 110 -> 117`）。
    2. **`R-02`（`.claude/agents/{veteran-user,first-time-user}.md` 沙盒红线加固 + `scripts/check_dsh.mjs` `S48-01`）**：红线 1 泛化为隔离的应用／插件配置与数据目录；红线 2 明令严禁建／删分支（branch）与任何 `.git` 引用变更（核对 `git status --porcelain`、`HEAD` 与本地分支／tag 列表不变）；红线 4 明令**严禁读取或改写**宿主真实 `~/.claude`、`~/.dsh`（含 `~/.dsh/profiles/*`）、宿主凭据与项目记忆，并要求**返回前先解除 junction／软链再彻底清理 `%TEMP%` / `$TMPDIR` / `/tmp` 临时沙盒目录**、内联回报运行证据摘要；同步收紧 `check_dsh.mjs` `S48-01` 断言。
    3. **`R-03`（`raws/05-ideo-toolbox-and-disposable-prototypes.md` Mermaid 门禁旁路修复）**：将第 73 行 `M1 & G1 --> M2` 修正为 `G1 --> M2`，确保 `1. Empathize` 严格经由 `G1{"Gate (Empathize → Next/Close)"}` 进入 `2. Define`。
    4. **`R-04`（去作者私语化第二档 Stakeholder 文档与快速上手）**：在 `RAW-02`、`roles/{stakeholder-sandbox,stakeholder-review}.md`、`workflows/independent-test.md`、`README*.md`、`docs/quick-start*.md` 中首推零前置通用路径（直接派承载 `<track>/scrum/ProductBacklog.md §2.1` 角色卡的 `%TEMP%`/`/tmp` 沙盒子会话，`.claude/agents/<name>.md` 作为可选复用卡片，移除 `"Upgrade project-root..."` 迁移私语），写明 `SubagentStart` 盲测跳过 glob（`first-time-*`、`*stranger*`、`*reader*`）及全新 `claude -p` 子会话直跑盲测人格须将 `cwd` 设在仅含公开产物的 `%TEMP%` 副本（或子会话内经 `Agent` 调起）以防顶层 `SessionStart` 泄漏内部承诺，并将交互表面泛化为用户产品通用面（`CLI commands, UI/views, hooks/commands, session/state persistence, or install/migration`）；从 `docs/glossary.md:30` 移除未随包分发的 `public-reader`。
    5. **`R-05`（统一 `## 3. Ideate` → `### Proposal` 语义、`2–3` 变体数与未应用 `prototype/*` 生命周期）**：对齐 `ideo-kernel/SKILL.md:21-22`、`independent-solution-sketches.md:22`、`RAW-05`、`workflows/{ideate-brainstorm-chain,ideo-discovery-and-prototypes,sprint-close-and-retro}.md`、`artifacts/scrum-workspace.md`、`README*.md`、`docs/quick-start*.md` 与 `docs/glossary.md`——在 `## 3. Ideate` 正文（`### Proposal` 之上）精炼记录外层脑暴要点、隔离子代理竞争方案对比与 PO 品味碰撞（绝不把 ~45 条子代理原始点子整坨贴入主日志），在 `### Proposal`（`### 方案` / `### 原型方案`）内收口写入拍板进入 `Prototype`／`Close` 的选定方案（或走 `prototype-to-decide.md` 的 `2–3` 个候选），子变体数统一为 `2–3`，显式点名 `prototype/`、独立 IDEO 开局分支（`main`、当前分支或 `ideo-<name>` 分支）以及收口保留「暂未采纳或延后跟进的未应用 `prototype/*` 直至后续冲刺采纳或淘汰」，并清理 `scrum-kernel/SKILL.md:103` `"and comments"`。
    6. **`R-06`（单窗口 vs 双窗口看板请求路由与中英收官后按需刷新对等）**：在 `artifacts/stateless-board.md`、`roles/context-protection.md`、`README*.md:144`、`docs/quick-start*.md:87` 与 `docs/glossary.md:20` 写清 `/ideo-scrum:supporter` 运行于**独立**秘书会话；单窗口仅开 SM 会话时，用户按需查看／刷新或收官后要求刷新看板由 SM 委派轻量辅助子代理读取 `stateless-board.md` + `board-extraction.md` 生成，无需切换 SM 角色也不打断冲刺推进，并拉齐中英 `README` 收官后按需刷新口径；补充 `raws/_log.md` `revise` 审计条目。
  - **返工后全套确定性复检结果（Post-Remediation Re-Checks on `59d856b`）**：
    - `claude plugin validate --strict`（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）：`3/3` 通过（`0` error / `0` warning）。
    - `node --test scripts/check_dsh.mjs`：`70/70` 全部通过（含收紧红线 1/2/4 后的 `S48-01` 及受控红→绿突变验证）。
    - `python3 -X utf8 -I scripts/wiki_lint.py check` & `--selftest`：`ok: true`（`29` 个 Wiki `.md` 全量纯 LF 且 `<= 6,144 B`，最大 `workflows/ideo-discovery-and-prototypes.md` `6,140 B`，10 项图谱指标全 `0`）；`--selftest` `117/117` `PASSED`（含受控 `.env.local` 近邻绿灯与反引号折行红→绿实测）。
    - 仓外 `%TEMP%` `prepare-corpus`：`12/12` RAW 正常导出（`RAW-04`、`RAW-06` 维持 `as-of: 2026-12-12`，零时间倒挂，临时夹已删净）。
    - `python3 -X utf8 -I scripts/check_docs.py` & `--selftest`：`245` 链接 `0` 报错；`--selftest` `19/19` 通过。
    - `python3 -X utf8 -I scripts/board_check/check.py selftest`：`180/180` 通过。
    - `node scripts/check_pack.mjs` & `--selftest`：`ok: true`（`113` entries，`wikiTopicNodes: 27`）；`--selftest` `27/27` 通过。
    - 硬只读 `14` 项路径与 d.school `## Cleaned Transcription` 原典段落：相对 `refs/heads/main` 全量 `0 B` diff，全量 diff 零凭据／私密路径泄漏。

- **`## 5. Test` Codex 只读深审微整改记录（`R-07`：`H1` + `M1`..`M7` + `L1`..`L4`，产品提交 `d91f193` / `d91f193e7db01e742e633a7b744355f269d41b7f`）**：
  - **单提交批量整改清单（`14` 个文件，`+328 / -98`，保持 `Gate (Increment → Test)` 与 `## 5. Test` `0 B` 未触碰）**：
    1. **`H1`（`scripts/board_check/check.py` `GIT_*` 环境剥离与 `git branch -d` 前置校验）**：新增 `_clean_git_env(home_dir=None)` 剥离调用方继承的全部 `GIT_*` 环境变量（`GIT_DIR`、`GIT_WORK_TREE`、`GIT_INDEX_FILE` 等）并统一接入 `git()`、`git_raw()` 与 `git_p145()`（在 `git_p145()` 临时夹具内绑定独立 `HOME`/`USERPROFILE`/`XDG_CONFIG_HOME`、`GIT_CONFIG_NOSYSTEM="1"`、`GIT_CONFIG_GLOBAL=os.devnull`，并在自测中注入污染 `GIT_DIR` 验证 `read_project()` 完全免疫）；将分支清理从 `-D` 收紧为 `git branch -d ideo-retained-proto` 机械自证分支已快进合入 `main`。
    2. **`M1`、`M2`、`M3`、`L1`（`scripts/wiki_lint.py` 与 `scripts/check_dsh.mjs` 分句／语义与无围栏骨架精度）**：
       - **`M1`（`PBI-143` 看板追踪语义）**：按句／分句边界（`[.;!?。；]`）切分去反引号活跃正文，通过 `is_hardcoded_gitignored_board_clause()` 跨全部谓词放行中立／可选策略（`or tracked` / `optional` / `whether`，使 `"ScrumBoard.html is derived. .env.local stays gitignored."`、`"ScrumBoard.html stays gitignored or tracked per repo policy."` 与 ``ScrumBoard.html is gitignored or `tracked` per repo policy.`` 全部通过）并拦截祈使硬编码 `"Keep ScrumBoard.html gitignored."`，补齐 4 项回归自测。
       - **`M2`（`PBI-145` `sketches/` 与仅摘要语义）**：通过 `is_mandatory_sketches_or_summary_only_clause()` 区分肯定强制／祈使（如 `"Full proposals must be stored in sketches/."`、`"Keep IdeoBacklog.md to concise summaries only."`）与否定／显式可选句（如 `"Do not offload raw pools to sketches/."`、`without offloading`、`optionally`），补齐正负向自测。
       - **`M3`（`ideo-backlog-template.md` `### Proposal` 无围栏章节切片）**：在 `wiki_lint.py` 与 `check_dsh.mjs` 中严格截取 `^## 3\. Ideate\b` 至下一 `^##? ` 标题并先剥离代码围栏，断言独立单行 `^### Proposal$` 位于锚定行首 `^Gate \(Ideate (?:→|->) <Next mode or Close>\):` 之前，补充门后错放与代码围栏伪造两项负向自测。
       - **`L1`（`ignore legacy` 分句级豁免）**：将 `ignore legacy` 豁免限制在当前单分句内，不再豁免整条多子句列表项，新增混合子句负向自测（`EXPECTED_SELFTEST_CASES: 117 -> 127`）。
    3. **`M4`、`M5`、`M6`（`.claude/agents/{veteran-user,first-time-user}.md`、`roles/{stakeholder-sandbox,stakeholder-review}.md`、`RAW-02`）**：红线 1/4 明确沙盒内设置隔离 `HOME`/`USERPROFILE`、`XDG_CONFIG_HOME`、`GIT_CONFIG_GLOBAL=/dev/null`（Windows `NUL`）、`GIT_CONFIG_NOSYSTEM=1` 及应用／插件配置数据目录以防 `git` 等子进程隐式读宿主 `~/.gitconfig`，并将真实工作树派发前后 `0 B` 不变性核验（`git status --porcelain`、`HEAD`、分支／tag 列表）明确归于父会话协调方 `SM`/`PO` 以确保盲测角色全程零接触真实仓库（`M4`）；写明多轨会话中 `SubagentStart` 会向通用 `ideo-scrum:stakeholder` 注入锁定轨道承诺，故带承诺会话中的陌生人／读者盲测须用盲测命名 `.claude/agents/` 角色卡（`first-time-*`/`*stranger*`/`*reader*`）或在无 `scrum/` 的公开 `%TEMP%` 副本内运行（`M5`）；红线 3 收紧为严禁执行**任何** `git push` 或 `gh` 命令及外部写操作（`M6`）。
    4. **`M7`（`cross-domain-reference-scan.md`、`ideate-brainstorm-chain.md`、`RAW-05`）**：移除单子代理投喂单张原始先例卡的例外（`cross-domain-reference-scan.md` 保持 `48 <= 50` LF 行），确保隔离方案子代理 100% 仅接收纯问题框（`POV + HMW + Design Guidelines + taste baselines + host bounds`），任何单一外部机制专项实验均在独立方案返回后另行开展。
    5. **`L2`、`L3`、`L4`（`scripts/check_dsh.mjs` `S48-01` 与 `docs/quick-start*.md:87`）**：`S48-01` 解析前导 YAML frontmatter 将 `tools` / `disallowedTools` 作为无序无重复集合比对并断言纯文档 `0` 次 `Bash` 与全 `gh` 禁令（`L2`）；对比无 `scrum/ideo-*/` 的干净基线仓断言 DSH/CC 承诺输出字节级一致且 `stderr` 为空（`L3`）；`docs/quick-start.md:87`（及中文对等行）将 `"omitted from Developer worktrees"` 精准改为 ``excluded from `.worktreeinclude` and kept unchanged in Developer worktrees``（`L4`）；同步追加 `raws/_log.md` `revise` 条目。
  - **`R-07` 返工后全套确定性复检结果（Post-`R-07` Re-Checks on `d91f193`）**：
    - `claude plugin validate --strict`（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）：`3/3` 通过（`0` error / `0` warning）。
    - `node --test scripts/check_dsh.mjs`：`70/70` 全部通过（`0` fail）。
    - `python3 -X utf8 -I scripts/wiki_lint.py check` & `--selftest`：`ok: true`（`29` 个 Wiki `.md` 全量纯 LF 且 `<= 6,144 B`，最大 `6,140 B`，10 项图谱指标全 `0`）；`--selftest` `127/127` `PASSED`。
    - 仓外 `%TEMP%` `prepare-corpus`：`12/12` RAW 正常导出（`RAW-04`、`RAW-06` 维持 `as-of: 2026-12-12`，零时间倒挂，临时夹已删净）。
    - `python3 -X utf8 -I scripts/check_docs.py` & `--selftest`：`245` 链接 `0` 报错；`--selftest` `19/19` 通过。
    - `python3 -X utf8 -I scripts/board_check/check.py selftest`：`180/180` 通过（含污染 `GIT_DIR` 免疫与 `git branch -d` 验证）。
    - `node scripts/check_pack.mjs` & `--selftest`：`ok: true`（`113` entries，`wikiTopicNodes: 27`）；`--selftest` `27/27` 通过。
    - 硬只读 `14` 项路径与 d.school `## Cleaned Transcription` 原典段落：相对 `refs/heads/main` 全量 `0 B` diff，`7` 篇双核 MIT 方法全量 `42`–`48 <= 50` LF 行。

Gate (Increment → Test): 2026-12-24T11:03:00+08:00 — Master 依 PO 全权授权重读 `§1.1 Sprint Goal` 后签发进入独立 `## 5. Test`（冻结产品提交 `b416bea`，工作树 `0 B` diff 锁定供非构建者审计，并推送分支开启 GitHub PR 触发云端 Ubuntu CI）

## 5. Test

> 审阅提交与证据提交映射（`review-commit-vs-evidence-commit`）：初版产品提交为 `b416bea`（在其上完成 `plugin-validator`、零偏见对抗审阅、`陌生人` 只读盲测与首轮云端 Ubuntu CI）；经 `R-01`–`R-06` 有界定修至 `59d856b` 后完成单遍只读 Codex 异构审阅（`gpt-6.3-astra`），再经 `R-07` 微收口至终态产品提交 **`d91f193`**（`b416bea..d91f193` 未改动任何 `plugin.json`/`marketplace.json`/`hooks.json`/`.sh` 清单结构，故 `plugin-validator` 结构结论沿用并在 `d91f193` 复跑 `claude plugin validate --strict` `3/3`；其余确定性套件、SM 逐行 diff 复核、`LP-S48-01` 沙盒实跑与 PR #3 云端 Ubuntu CI 均绑定终态 **`d91f193`**）。

### 5.1 台账一：`Output Done` 与 `AC-1`–`AC-4` 独立核验台账（冻结终态产品提交 `d91f193`）

| 核验维度 | 执行主体与方法（非构建者独立核验） | 结果与证据摘要 |
| --- | --- | --- |
| **插件清单与结构严格校验** | `claude plugin validate --strict`（双插件与 `.`，于 `d91f193` 复跑）+ `plugin-dev:plugin-validator`（`model: haiku`，`b416bea` 初审、`b416bea..d91f193` 清单/钩子 `0 B` diff 沿用） | **PASS**：`3/3` 严格校验 `0` error / `0` warning；`359` 条内部反引号路径全可达，双插件与 `package.json`、中英 `README` 版本号 `0.9.4` 对齐，27 个 Wiki 主题节点 frontmatter 与字节上限全部合规。 |
| **全套确定性校验与云端 Ubuntu CI** | 本地全套套件（于 `d91f193` 实跑）+ [PR #3](https://github.com/seapawn1/IDEO-Scrum/pull/3) GitHub Actions `ubuntu-latest`（Node 22 + Python 3.12 + `dash` + `mawk`） | **PASS**：`check_dsh.mjs` `70/70`（含 `S48-01` YAML 集合断言、全 `gh` 禁令及保留原型零诱饵字节级对照与受控红→绿自证）；`wiki_lint.py check`（`29` 文件纯 LF、最大 `6,140 B <= 6,144 B`、10 项图指标全 `0`）& `--selftest` `127/127` + 仓外 `%TEMP%` `prepare-corpus` `12/12` 零时间倒挂；`check_docs.py` `245` 链 + `19/19`；`board_check/check.py selftest` `180/180`（含污染 `GIT_DIR` 免疫与 `git branch -d` 自证）；`check_pack.mjs` `113` 项 + `27/27`。 |
| **源文忠实、MIT 行数与只读/零耦合护栏** | Scrum Master 在 `4b912b4..d91f193` 上直接比对 | **PASS**：`14` 项硬只读路径（`commitments.sh`、`wiki-trigger.sh`、`dsh/*`、`cordis.patch.yml`、`agents/stakeholder.md`、`public-reader.md`、`scrum-board-template.html`、`modes/*.md`、版本清单及工作树 `ProductBacklog.md`/`ScrumBoard.html`）与 d.school `## Cleaned Transcription` 全量 `0 B` diff；双核 `7` 篇 MIT 方法均 `42`–`48 <= 50` LF 行；主插件对伴生 Wiki `0` 反向引用；`origin/main..HEAD` 凭据与私密路径扫描 `0` 命中。 |
| **零偏见对抗审阅 + 单遍只读 Codex 异构审阅** | 全新只读 `Explore` 对抗子代理（`opus`，审 `b416bea`）+ 单遍只读 `codex exec -s read-only`（`gpt-6.3-astra`，`high`，`stdin` 自足包审 `59d856b`，零子壳零锁目录）+ SM 复核 `59d856b..d91f193` | **PASS（18 项发现全部在 `d91f193` 闭环）**：对抗审阅抓出的 `wiki_lint` 无作用域误报与反引号绕过（`R-01`）、角色卡沙盒清理与禁读家目录缺口（`R-02`）、`RAW-05` Mermaid 漏门边（`R-03`），以及 Codex 补抓的 `board_check` 自测剥离继承 `GIT_*`（`H1`）、分句否定/可选语义与无围栏 `### Proposal` 切片（`M1`–`M3`/`L1`）、沙盒 `HOME`/`GIT_CONFIG_GLOBAL` 隔离与多轨盲测分流（`M4`–`M6`）、纯问题框去单先例卡例外（`M7`）及 YAML 集合断言/英文 worktree 措辞（`L2`–`L4`）均已修复并补齐回归自测。 |
| **双档 Stakeholder 实战双验（只读盲测 + 隔离沙盒实跑）** | ① 第一档只读 `ideo-scrum:stakeholder`（承载 `陌生人` 卡，仅读公开插件与 `README*`/`docs/*`）；② 第二档 `claude-magpie.cmd -p --agent veteran-user`（读回 `opencode-go/deepseek-v4.1-flash`，`%TEMP%` 隔离工作区 + 隔离 `CLAUDE_PLUGIN_DATA`） | **PASS**：① `陌生人` 盲测抓出的作者私有角色名外溢、`### Proposal` 收敛前后归属口径不一、单窗口按需刷看板与中英收官表述微差已由 `R-04`–`R-06` 全部收口；② `LP-S48-01` 首轮缺 `CLAUDE_CODE_GIT_BASH_PATH` 构成真实负向对照（`veteran-user` 识别 `Bash` 未挂载并严拒用静态阅读冒充实跑通过），绑定本机 Git Bash 后 `LP-S48-01r2` 挂载 `['Read','Grep','Glob','Skill','Bash']`，按序加载 4 技能并执行 4 次 `Bash` 在 `%TEMP%` 沙盒完成「建 `### Proposal` 日志与诱饵原型 → 合入 `main` 删 `IdeoBacklog.md` 与 `git branch -d ideo-try` 保留 `prototype/demo.txt` → 实跑 `board_check`（`ideos == {}`、`0` 错警）与 `commitments.sh`（`0` `DECOY_PROTO` 泄漏）→ `rm -rf trial-sandbox` 零残留」，父会话前后快照验证工作树与主仓 `0 B` 不变。 |
| **`AC-1`–`AC-4` 逐条裁定** | Scrum Master 综合判定 | **`AC-1` PASS · `AC-2` PASS · `AC-3` PASS · `AC-4` PASS**。 |

### 5.2 台账二：`Outcome Done` 价值信号台账（独立于 `Output Done`）

| `§1.3` Outcome Done 护栏 | 当前观测状态 | 证据与边界说明 |
| --- | --- | --- |
| 角色守规约、少靠口述 | **形成性信号已正验**（跨周长周期信号 `not yet observed`） | 本冲刺全程 Master 未做任何施工期看板刷新；`LP-S48-01` 负控与 `LP-S48-01r2` 正控实证 `veteran-user` 严格按双档规约在缺 `Bash` 时拒假通过、在有 `Bash` 时严守四条红线实跑并自清沙盒。 |
| 压缩重开与换端可续接 | 基线保持（`0` 退化） | 双端钩子代码 `0 B` 未动，`check_dsh.mjs` `70/70` 验证保留未应用 `ideo-*/prototype/*` 时 CC/DSH 承诺输出与无 `ideo-*/` 干净基线逐字节一致。 |
| IDEO 先发散、助拍板 | 规约与骨架已闭环（后续新 IDEO 探索持续观测） | `ideo-kernel` 与 `ideate-brainstorm-chain.md` 已固化外层脑暴碰撞品味 + 纯问题框三方法隔离子代理链与三维选种锁，并与不编号 `### Proposal` 收敛归属完全对齐。 |
| 凭公开文档可走通首冲刺 | **已由 `陌生人` 盲测纠偏闭环** | 清除公开文档中的作者私有角色卡与内部子系统术语，补齐零配置沙盒路径、单/双窗口刷看板方式与独立 IDEO 开局/留存原型说明（`245` 链全绿）。 |

### 5.3 台账三：`§1.2 Risk & Fear Questions` 逐问回填

| `§1.2` 风险 | 结论 | 验证证据 |
| --- | --- | --- |
| 保留未应用原型的 `ideo-*/` 引发残留胶囊或钩子误扰 | **Yes** | `board_check` 自测 `8j`、`check_dsh.mjs` `S48-01` 与 `LP-S48-01r2` 熟手沙盒实跑三重实证：收口删 `IdeoBacklog.md` + `git branch -d ideo-<suffix>` 保留含诱饵表的 `prototype/*` 后，`ideos` 为空、`0` 错警、CC/DSH 承诺输出零干扰（收口指引已依熟手体感显式点明必删已合入本地 `ideo-*` 分支）。 |
| 多条规约合改撑爆伴生 Wiki `6,144 B` 单节点红线或造成时间倒挂 | **Yes** | 干净拆出 `roles/stakeholder-sandbox.md` 与 `workflows/ideate-brainstorm-chain.md`（共 `27` 主题节点 / `29` 文件），全量纯 LF 且 `<= 6,140 B <= 6,144 B`，`prepare-corpus` `12/12` 零时间倒挂，`wiki_lint.py` `127/127` 全绿。 |
| 开放 `Bash` 的实际体验者角色卡越界污染真实工作树或宿主家目录 | **Yes** | 主插件 `agents/stakeholder.md`、`cordis.patch.yml` 与 `public-reader.md` 保 `0 B` 硬件只读；`LP-S48-01r2` 实跑 `4` 次 `Bash` 后 `trial-sandbox` 残留为 `[]`，父会话快照核实工作树与主仓 `status`/`HEAD`/`refs` `0 B` 零变化。 |
| 剥离 Master 看板职责后误伤单会话用户按需看看板闭环 | **Yes** | 摘除 Master 自动/中途刷看板负担后，明确单窗口可向 SM 按需请求（由 SM 委派轻量辅助子代理生成）或双窗口交独立 `Supporter` 会话维护，单会话 `5_board` 按需路径完全兼容。 |

Gate (Test → Close): Pending（待终态提交推送至 PR #3 验证云端 Ubuntu CI 7/7 绿灯后，依 PO 全权授权签发合入 `main` 并执行 Review/Retro 收官与 `v0.10.0` 发版）
