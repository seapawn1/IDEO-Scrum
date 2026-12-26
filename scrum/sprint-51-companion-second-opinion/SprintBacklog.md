# Sprint Backlog — Sprint 51 (伴生插件迁入独立 second-opinion 与默认 effort: max 只读 advisor)

> Started: 2026-12-26 | Branch: claude/sprint-51-companion-second-opinion-62bdc1 | PO: SeaPawn | SM: Master (full delegation, 2026-12-26T22:17:53+08:00) | Dev: sprint-51-dev
> Now: 已完成 ## 2. What（目标体验 Map、PBI-150 Size L 自由精化与 5. Test 判据冻结）并签发 Gate (What → How)，交 Developer 起草 3 列 ## 3. How（0 B 产品源码改动）
> Waiting for PO: None（PO 已于 2026-12-26T22:17:53+08:00 全权书面授权推进至独立 ## 5. Test 全量门禁，在 git push / 开 PR 等 L3 对外红线前硬停步待 PO 授权）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 伴生独立第二意见满档深思与零残留启停：用户在 Claude Code 或 DSH 开启伴生规约层时，可随时通过显式请求唤起去偏独立第二意见并默认以最高推理档位与满档思考强度审阅原始材料，关闭伴生规约层后第二意见入口与子代理连根卸载零残留，且 L1/L2/L3 决策升级红线在知识库中无损承接；照着就能在单一伴生载体里拿满档独立反证且绝不污染主插件原典边界。 |
| --- | --- |

> 背景（表外，不进承诺）：跨仓协同落地 `fb-041`（与 `SeaPawn-Plugins` `PBI-036` 第 ①–③ 项对应）——修复跨模型唤起 `advisor` 未设 `effort` 时落回模型默认 `medium` 的思考强度缺陷，将独立 `second-opinion` 技能与硬件只读 `advisor` 子代理统一收口至伴生插件 `plugins/ideo-scrum-wiki/` 并实现双端动态启停与宿主无关模型档位表述，同时清理旧 `roles/second-opinion.md` 借壳 `stakeholder` 表述并将 `L1/L2/L3` 决策升级分级无损独立留存。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 跨模型派发 `advisor` 丢失满档思考强度或越界静默回退 | 在 Claude Code 中通过 `second-opinion` 唤起 `ideo-scrum-wiki:advisor` 时，`agents/advisor.md` frontmatter 是否设 `model: inherit` + `effort: max` 且技能默认显式传最高推理档位（CC 原生 4 短别名默认 `fable`）与 `effort: "max"`（支持用户按单次指令显式覆盖 `model` 或 `effort`，超出 4 别名诚实停步零静默回退），而在 DSH 中是否不硬编码 Claude 专有别名或触发 `UNSUPPORTED_REASONING_EFFORT` 的静态 `agentOptions`，改为通过宿主 `modelSelection` 按需请求最高可用推理路由与最高支持思考强度？ |
| DSH 动态装配破坏 `rules: "off"` 物理零残留、本地 link 解析或零安装 CI | 在严守主插件 `plugins/ideo-scrum/` 与静态 `cordis.patch.yml` `0 B` diff 的前提下，DSH `mode === 'wiki'`（含 `'memory'` 兼容别名）是否动态注册按需 `second-opinion` 技能（不混入角色命令 turn-1 预载）与仅开放只读文件读取能力的 `advisor` 预设及子代理工具（本地 link 挂载无 `ERR_MODULE_NOT_FOUND`），切至 `rules: "off"`（或 `IDEO_SCRUM_RULES=off`）时技能、预设、工具与提示段物理零残留卸载，且无 `@deepseek-ai/*` 的零安装 CI（`node --test scripts/check_dsh.mjs`）全绿通过？ |
| 删除旧 `roles/second-opinion.md` 导致 `L1/L2/L3` 红线丢失、死链或撑爆 `6,144 B` 预算 | 删除旧借壳 `stakeholder` 的 `roles/second-opinion.md` 后，原混写的 `L1/L2/L3` 决策升级分级（意图分类、流程图、沉默／超时永不授权 L3 硬红线与形成性参考边界）是否无损拆入独立 `roles/escalation-tiers.md`（全套 Wiki 节点保持纯 LF 且 `<= 6,144 B`），并同步更新 `_index.md`、`SKILL.md`、关联节点、`raws/`（零 `updated_at` 时间倒挂）、`AGENTS.md` 与中英双语公开文档使 `wiki_lint.py`、`check_docs.py` 与 `check_pack.mjs` 全绿？ |
| 迁入资产残留旧独立插件命名空间、CRLF 或突破主插件单向解耦 | 迁入 `plugins/ideo-scrum-wiki/` 的技能与 `agents/advisor.md` 及伴生契约测试是否全部保持纯 LF、清零旧独立胶囊命名空间与外部市场安装指令，同时 `dsh/chunks.js` 目录短描述（`<= 480` 字符）保持零 `ideo-scrum-wiki` 反向引用、主插件 `plugins/ideo-scrum/` 全目录保持 `0 B` diff？ |

Gate (Why → What): 2026-12-26T22:43:00+08:00 — Master 依 PO 全权书面授权（2026-12-26T22:17:53+08:00）重读 `§1.1 Sprint Goal` 后签发进入 What，已在独立工作树拉齐 `sprint-51-dev` 完成规模评估与双宿主事实探底

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    U(["PO / 下游双宿主项目使用者"]) --> S1["1. 开启伴生规约层 ideo-scrum-wiki 或 DSH rules=wiki (PBI-150)"]
    S1 --> S2["2. 在待决问题上显式请求独立第二意见（自然语言或 /second-opinion） (PBI-150)"]
    S2 --> S3["3. second-opinion 技能剥离既有立场与草稿，打包中立问题、约束与原始材料路径/内联事实 (PBI-150)"]
    S3 --> S4["4. 唤起全新只读 advisor 子代理：默认请求宿主最高可用推理档位 + max 思考强度独立举证裁定 (PBI-150)"]
    S4 --> S5["5. 原样交回带出处结论供用户或获权 SM 按 L1/L2/L3 升级分级决策；关闭伴生层时物理零残留卸载 (PBI-150)"]
    S5 --> E(["在单一伴生载体获得满档去偏独立反证，主插件保持纯原典零耦合"])
```

### 2.2 Refinement

- **选中条目**：`PBI-150`
- **开发者估码（`Size`）**：**`L`**（跨 Claude Code 与 DSH 双宿主动态挂载/`rules: "off"` 物理零残留机制、伴生 Wiki 知识图谱节点替换与全仓多源双语文档/打包校验脚本联动、以及隔离沙盒实机验证）
- **验收标准（Acceptance Criteria，仅聚焦新增增量契约，不重复 `ProductBacklog.md` 原话）**：
  1. **AC-150-1（伴生插件迁入、`effort: max` 默认与硬件只读 `advisor` 契约）**：在 `plugins/ideo-scrum-wiki/` 下落地 `skills/second-opinion/SKILL.md` 与 `agents/advisor.md`（严禁触碰 `plugins/ideo-scrum/` 任何文件）：
     - `agents/advisor.md` 保持纯 LF 换行，frontmatter 显式声明 `name: advisor`、`model: inherit`、`effort: max`、`color: cyan`、`tools: ["Read"]` 及完整只读 `disallowedTools`（禁写、编辑、Shell、子代理、Workflow、消息、网络与 `mcp__*`），单行 `description` 含 `<example>` 且对齐 `ideo-scrum-wiki:advisor` 与 `/ideo-scrum-wiki:second-opinion`（及短命令 `/second-opinion`）命名空间；
     - `skills/second-opinion/SKILL.md` 保持显式用户请求触发（`NEVER invoke proactively`，不含 `disable-model-invocation` 锁），保留去偏简报四要素（中立问题、约束、优先磁盘绝对路径+混合/纯聊天内联客观材料、模型/思考强度覆盖）与诚实原样交付契约；默认显式请求**宿主最高可用推理档位 + `max` 思考强度**，支持用户按单次指令显式覆盖模型或思考强度：在 Claude Code `Agent` 工具下显式传 `subagent_type: "ideo-scrum-wiki:advisor"`、默认 `model: "fable"`（支持显式 `fable|opus|sonnet|haiku`，超出 4 原生短别名或不可用时立即诚实停步询问、零静默回退/映射）及默认 `effort: "max"`（用户单次指定合法档位时按指令覆盖）；在 DSH `advisor` 子代理工具下走宿主 `modelSelection` 路由机制（不硬编码 Claude 专有别名，也不在模型不支持时盲传导致 `UNSUPPORTED_REASONING_EFFORT`）。
  2. **AC-150-2（旧 `roles/second-opinion.md` 退役、`L1/L2/L3` 无损拆入 `roles/escalation-tiers.md` 与全仓引用对齐）**：
     - 物理删除旧借壳 `stakeholder` 的 `plugins/ideo-scrum-wiki/skills/wiki/roles/second-opinion.md`；鉴于 `roles/delegation-and-authority.md` 当前 `5,382 B` 并入后超 `6,144 B` 上限，新建独立节点 `plugins/ideo-scrum-wiki/skills/wiki/roles/escalation-tiers.md`（`[[escalation-tiers]]`），无损承接意图优先分类、`L1 / L2 / L3` 决策与升级分级（含 Mermaid `flowchart TD` 流程图、**沉默或超时永不授权 L3** 硬红线）及 Master/Dev 设计施工期形成性参考与正式 `## 5. Test` 的边界（当需独立反证时可按需调用伴生 `second-opinion` 或第一档只读 `stakeholder` 视角，不再将第二意见写死为仅借壳 `stakeholder`）；
     - 同步更新伴生 Wiki `SKILL.md`、`_index.md`、`roles/{delegation-and-authority,context-protection,stakeholder-review,stakeholder-sandbox}.md`、`workflows/timed-waiting.md`、`architecture/{dual-host-architecture,dsh-runtime}.md`，以及 `raws/02-roles-and-superagent-orchestration.md`、`raws/07-board-departures-and-dual-host-boundary.md`（按需同步双端伴生资产边界，严守 `updated_at` 不压过 `RAW-08..12` 零时间倒挂）、`raws/_schema.md`、`raws/_log.md`、`AGENTS.md`、`.claude-plugin/marketplace.json` / `plugins/ideo-scrum-wiki/.claude-plugin/plugin.json` 描述（若涉及伴生能力范围说明）、中英 `README*.md`、`docs/quick-start*.md` 与 `docs/glossary.md`（保持 `check_docs.py` 双语结构与链接 100% 对等）；
     - 活跃伴生插件、活跃 Wiki 节点、`AGENTS.md`、公开文档（`README*.md`、`docs/quick-start*.md`、`docs/glossary.md`）及 `dsh/` 中零残留 `roles/second-opinion.md` 路径、旧独立市场安装指令（`second-opinion@seapawn`）与旧 `second-opinion:advisor` / `/second-opinion:second-opinion` 命名空间（显式豁免不触碰的主核 `plugins/ideo-scrum/hooks/commitments.sh:3211`、`scripts/check_dsh.mjs` `S47-34` 主核钩子回归夹具、`docs/monorepo-scrum-design.md` 主核钩子设计记录、`CHANGELOG.md` 历史版本记录与 `raws/_log.md` 既有历史编译记录）。
  3. **AC-150-3（DSH 挂载期动态装配、`rules: "off"` 物理零残留与打包/测试护栏）**：
     - 静态 `cordis.patch.yml` 保持 `0 B` diff（零 `second-opinion` / `advisor` 静态声明）；
     - `dsh/chunks.js` `DSH_COMPACT_DESCRIPTIONS` 补齐 `'second-opinion'` `<= 480` UTF-16 字符目录短描述映射（单分片 `< 8,192 cp`，且严禁出现 `ideo-scrum-wiki`、`skills/wiki`、`skills/memory` 或 `rules-layer` 等反向引用词）；
     - `dsh/index.js` 仅在伴生规约层激活（`mode === 'wiki'`，含 `'memory'` 兼容别名）时动态注册按需 `second-opinion` 技能（不进入 `/master`、`/developer`、`/supporter` 的 turn-1 `rolePrelude`，压缩续接与按需调用正常可用）并通过宿主 loader 动态挂载仅开放只读 `Read` 能力的 `advisor` 预设与 `advisor` 子代理工具（`maxDepth: 1`、`modelSelection: true`，不挂搜索/Skill/Shell/写编辑工具，兼容本地 link 包挂载且不硬编码触发 `UNSUPPORTED_REASONING_EFFORT` 的默认参数）；当 `config.rules === 'off'`（或 `IDEO_SCRUM_RULES=off`）或插件 dispose 时，`second-opinion` 技能、`advisor` 预设与 `advisor` 工具全部物理零残留卸载，且 `offRouting` / `offContextText` 明确禁止调用 `second-opinion` 或 `advisor`；同时保持无 `@deepseek-ai/*` 依赖的零安装 CI 完全兼容；
     - `package.json` `"files"` 纳入 `"plugins/ideo-scrum-wiki/agents/"`（配合既有 `"plugins/ideo-scrum-wiki/skills/"`），同步更新 `scripts/check_pack.mjs`（`REQUIRED_EXACT_PATHS` 与 `--selftest` 植错必红）及 `scripts/check_dsh.mjs`（迁入并强化原 `second-opinion.test.js` 全部 frontmatter/LF/`effort: max`/去偏/防绕过/无耦合契约断言，新增 DSH `mode === 'wiki'` vs `rules: "off"` 动态挂载与 `dispose()` 零残留测试）。
  - **Outcome Criteria**：PO 或下游熟手在 Claude Code 或 DSH 开启伴生插件时，无需另装独立 `second-opinion` 插件即可通过自然语言或 `/second-opinion` 获得默认满档推理与思考强度的无偏独立反证；关闭伴生规约层时双端均彻底回到纯三原典零残留状态。

- **范围外硬边界（Out of Scope）**：
  - 严禁修改核心主插件 `plugins/ideo-scrum/` 下任何文件（`plugins/ideo-scrum/hooks/commitments.sh:3211` 在多轨 `SubagentStart` 中将 `second-opinion:*` 放宽为通用 `*:advisor` 留待后续允许触碰主插件的冲刺按需处理，不在本冲刺越界修改）、严禁修改静态 `cordis.patch.yml`；
  - 不修改 `SeaPawn-Plugins` 仓库文件（跨仓另一腿独立处理）、不修改本机 `~/.claude` 或 `~/.dsh` 已安装插件配置、不改动各清单与 `README` 版本号（`0.10.1` 保持不变）、不改工作树内 `scrum/ProductBacklog.md` 与 `scrum/ScrumBoard.html`（严守 `0 B` diff）；
  - 未经 PO 逐项明文授权前，严禁执行 `git push`、`gh pr create`、打发版/`sprint-*` tag 或任何外部写操作（L3 对外红线硬停步）。

- **本冲刺聚焦的 `§1.3` DoD 护栏与冻结的 `## 5. Test` 验证判据（`tests-criteria-first`）**：
  1. **确定性门禁与植错红灯自证**：云端 CI 同构 7 步命令（`node --test scripts/check_dsh.mjs`、`wiki_lint.py check` & `--selftest` + `%TEMP%` `prepare-corpus`、`check_docs.py` & `--selftest`、`board_check/check.py selftest`、`check_pack.mjs` & `--selftest`）+ 双插件及市场根 3 路 `claude plugin validate --strict` 全部 `exit 0`；验证测试条数只增不减，并对新增校验项做受控红灯→绿灯自证。
  2. **结构校验、技能审阅与异构独立代码深审（`reviewer-required`）**：因新增伴生插件 `agents/advisor.md` 与 `skills/second-opinion/SKILL.md`，在冻结的产品提交 SHA 上派发 `plugin-dev:plugin-validator`（`model: haiku`）、`plugin-dev:skill-reviewer` 及单遍只读异构深审 `codex exec -s read-only`（`%TEMP%` `stdin` 自足包，零锁仓），重点审计双端动态卸载零残留、DSH link 解析与 `UNSUPPORTED_REASONING_EFFORT` 防护、`L1/L2/L3` 无损迁移与主插件 `0 B` 边界。
  3. **实机运行时探针与第二档 `%TEMP%` 隔离沙盒 Stakeholder 亲手体验**：
     - 本机 DSH `0.3.0-rc.4` 真实模块加载隔离探针：验证 `mode === 'wiki'` 下真实 `@deepseek-ai/dsh-agent-preset` 与 `@deepseek-ai/dsh-tool-subagent` 动态挂载只读 `advisor`（零写/零搜索/零 Shell 工具）与 `second-opinion` 技能，以及 `rules: "off"` 与 `dispose()` 物理零残留；
     - 第二档 `%TEMP%` 隔离沙盒实际体验者（`veteran-user`）：在 `%TEMP%` 一次性目录配隔离配置（严守四条硬沙盒红线与真实仓 `0 B` diff），亲手实跑伴生插件启用态（`--plugin-dir` 加载 `ideo-scrum` + `ideo-scrum-wiki` 核验 `second-opinion` / `ideo-scrum-wiki:advisor` 可见性与去偏满档契约）vs 禁用态（仅加载 `ideo-scrum` 物理零残留）及 DSH 双态切换体感，退出前解绑并删净临时沙盒。

Gate (What → How): 2026-12-26T22:45:00+08:00 — Master 依 PO 全权书面授权重读 `§1.1 Sprint Goal` 后签发进入 How；`§2.1 Map`、`§2.2` `PBI-150`（`Size: L`）AC 与 `## 5. Test` 冻结判据已锁定，当前除 `SprintBacklog.md` 外全仓保持 `0 B` diff

## 3. How

| Done | Slice | Actionable Plan |
| :---: | --- | --- |

Gate (How → Increment): Pending

## 4. Increment

- **PO 全权书面委托记录（`written handover`，`2026-12-26T22:17:53+08:00`）**：
  - **PO 原话**：「我建议分成两个冲刺，36直接现在就可以做掉了其实。现在你就可以直接负责做掉，然后我们同步开始codex这条线，36现在我就交给你全权负责了，好吧？你开始」
  - **授权范围与 L3 停步边界**：PO 全权委托 Scrum Master 负责落地 `fb-041` / `SeaPawn-Plugins` `PBI-036` 第 ①–③ 项的 `IDEO-Scrum` 伴生插件迁入冲刺（涵盖 `PBI-150` 登记、Sprint 51 `Why`/`What`/`How`/`Increment` 各阶段门签发与非构建者独立 `## 5. Test` 全量门禁）；严守 `outward-needs-po` 与 `L3` 对外不可逆红线——未经 PO 逐项明文授权前，不执行 `git push`、`gh pr create`、发版打 tag 或修改本机已安装插件配置，完成独立 `## 5. Test` 后停在 `Waiting for PO` 待推送／待开 PR 状态。

Gate (Increment → Test): Pending

## 5. Test

Gate (Test → Close): Pending
