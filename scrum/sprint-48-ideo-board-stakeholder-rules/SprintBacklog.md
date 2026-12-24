# Sprint Backlog — Sprint 48 (看板职责剥离、IDEO 发散内联收口与双档 Stakeholder)

> Started: 2026-12-24 | Branch: sprint-48-ideo-board-stakeholder-rules | PO: SeaPawn | SM: Master (full delegation, 2026-12-24T09:48:54+08:00) | Dev: sprint-48-dev
> Now: 已完成 Why 与 Pre-What 精化并签发 Gate (What → How)，交 Developer 起草极简 2 列 ## 3. How 切片计划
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

Gate (How → Increment): Pending

## 4. Increment

Gate (Increment → Test): Pending

## 5. Test

Gate (Test → Close): Pending
