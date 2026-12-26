# Sprint Backlog — Sprint 51 (伴生插件迁入独立 second-opinion 与默认 effort: max 只读 advisor)

> Started: 2026-12-26 | Branch: claude/sprint-51-companion-second-opinion-62bdc1 | PO: SeaPawn | SM: Master (full delegation, 2026-12-26T22:17:53+08:00) | Dev: sprint-51-dev
> Now: PO 已于 2026-12-27T00:23:58+08:00 书面授权对外推送、PR 合入与 v0.10.2 小版本发布，已签发 Gate (Test → Close)，正推送分支开启 GitHub PR 验证 7 步云端 Ubuntu CI 后合入 main 收官
> Waiting for PO: None（PO 已于 2026-12-27T00:23:58+08:00 正式授权对外推送、PR 合入与 v0.10.2 发布）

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
| ✓ | 伴生 `second-opinion` 技能与默认 `effort: max` 只读 `advisor` 迁入 (PBI-150) | 在 `plugins/ideo-scrum-wiki/` 新建纯 LF 的 `agents/advisor.md`（`model: inherit` + `effort: max`、`tools: ["Read"]` 与完整只读 `disallowedTools`，对齐 `ideo-scrum-wiki:advisor`）与 `skills/second-opinion/SKILL.md`（保留显式触发与四要素去偏简报契约）。将模型策略统一升级为宿主无关口径（默认请求宿主最高可用推理档位 + `max` 思考强度并支持单次显式覆盖：CC `Agent` 默认显式传 `model: "fable"` 与 `effort: "max"` 且超 4 短别名诚实停步，DSH 走 `advisor` 工具 `modelSelection` 路由）。 |
| ✓ | DSH 挂载期动态装配、`rules: "off"` 物理零残留与打包清单对齐 (PBI-150) | 保持静态 `cordis.patch.yml` `0 B` diff，在 `dsh/chunks.js` 增补 `second-opinion` 零反向引用目录短描述（`<= 480` 字符），并在 `dsh/index.js` 实现仅 `mode === 'wiki'`（含 `'memory'` 别名）时注册按需 `second-opinion` 技能及经 `ctx.inject(['loader', 'agentPresets'])` 动态挂载纯 `Read` 只读 `advisor` 预设与子代理工具（`maxDepth: 1, modelSelection: true`）。切至 `rules: "off"` 或 `dispose()` 时确保技能、预设、工具与提示段物理零残留卸载且 `offRouting`/`offContextText` 明文禁调，同时在 `package.json` `"files"` 纳入 `"plugins/ideo-scrum-wiki/agents/"` 并同步 `dsh/locale/{en,zh}.json`。 |
| ✓ | 退役旧 `roles/second-opinion.md` 并无损拆分 `roles/escalation-tiers.md` (PBI-150) | 物理删除旧借壳 `stakeholder` 的 `plugins/ideo-scrum-wiki/skills/wiki/roles/second-opinion.md`，新建独立节点 `roles/escalation-tiers.md`（`<= 6,144 B` 纯 LF）无损承接意图优先分类、`L1/L2/L3` 流程图、沉默或超时永不授权 L3 硬红线及 Master/Dev 形成性参考边界。同步刷新伴生 Wiki `SKILL.md`、`_index.md`、`roles/{delegation-and-authority,context-protection,stakeholder-review,stakeholder-sandbox}.md`、`workflows/timed-waiting.md` 与 `architecture/{dual-host-architecture,dsh-runtime}.md` 的互链与双端伴生表述。 |
| ✓ | 活跃原料 `raws/`、仓库规约与双语公开文档同步 (PBI-150) | 就地演进 `raws/02-roles-and-superagent-orchestration.md`（按需字面核对 `raws/07-board-departures-and-dual-host-boundary.md` 且不刷旧文件 `updated_at` 防时间倒挂）、`raws/_schema.md` 与 `raws/_log.md`，更新 `AGENTS.md` 及伴生清单描述（`.claude-plugin/marketplace.json`、`plugins/ideo-scrum-wiki/.claude-plugin/plugin.json`）。同步修订中英结构 100% 对等的 `README*.md`、`docs/quick-start*.md`、`docs/maintaining*.md` 与 `docs/glossary.md`，清零活跃层 `roles/second-opinion.md` 路径与旧独立市场命名空间残留。 |
| ✓ | 双端契约回归、打包自检加固与全套施工自检收口 (PBI-150) | 更新 `scripts/check_pack.mjs`（补齐伴生 `SKILL.md` 与 `advisor.md` 必含断言及 `--selftest` 植错必红用例）与 `scripts/check_dsh.mjs`（迁入并强化 `second-opinion` frontmatter/LF/`effort: max`/去偏/防绕过/零耦合断言、技能相对链接扫描及 DSH `mode === 'wiki'` vs `rules: "off"` 动态挂载与 `dispose()` 零残留单测，按需在 `scripts/wiki_lint.py` 增补旧路径活跃防回归检查）。跑通云端 CI 同构 7 步确定性检查、受控红灯→绿灯自证与 3 路 `claude plugin validate --strict`，将自检证据记入 `## 4. Increment` 后在 `Gate (Increment → Test): Pending` 前硬停手（保持 `## 5. Test` 空白）。 |

- **关键技术微决策（Micro-Decisions）**：
  - **双端模型与思考强度协议**：`agents/advisor.md` 固定 `model: inherit` + `effort: max` + `tools: ["Read"]`（纯 LF）；`skills/second-opinion/SKILL.md` 统一声明「默认请求宿主最高可用推理档位 + `max` 思考强度，允许用户按单次指令显式覆盖」——CC `Agent` 侧显式传 `subagent_type: "ideo-scrum-wiki:advisor"`、默认 `model: "fable"`（严守 `fable|opus|sonnet|haiku` 四原生短别名边界，越界或账号不可用立即诚实停步询问、零静默回退或映射）与默认 `effort: "max"`；DSH `advisor` 工具侧绝不在静态 `ToolSubagent` 配置中硬编码 `agentOptions.reasoningEffort`（避免不支持 `max` 的路由触发 `UNSUPPORTED_REASONING_EFFORT`）且不开启 `modelDiscovery: true`（避免与宿主默认 `subagent` 工具重复注册 `list_subagent_models`），改为在宿主 `list_subagent_models` 可用且跨路由已授权时先查最高可用推理路由及其支持的最高档 `reasoning_effort` 并同传 `provider` + `model` + `reasoning_effort`，否则省略三参沿用当前路由默认。
  - **DSH 本地 link 兼容动态挂载与零安装 CI 隔离**：`dsh/index.js` 顶层 `export const inject = ['skills', 'systemPrompt', 'workingDirectory']` 保持不变；`mode !== 'off'` 时将 `second-opinion` 作为按需技能经 `expandModelSkill` 注册（**不混入** `/master`、`/developer`、`/supporter` 的 turn-1 `rolePrelude`，并在 `toolMapping` 补充 DSH 下 `advisor` 只读工具映射），同时在 `typeof ctx.inject === 'function'` 时通过 `ctx.inject(['loader', 'agentPresets'], async (child) => ...)` 调用 `child.loader.import('@deepseek-ai/dsh-agent-preset')` 与 `child.loader.import('@deepseek-ai/dsh-tool-subagent')`（走 profile 级 `baseUrl` 拦截器解析，兼容无 `peerDependencies` 的本地 link 检出），先挂载仅含 `dsh-persona` + `dsh-agent-instructions` + `dsh-time-context` + `dsh-tool-fs`（`{ write: false, edit: false }`，零搜索/Skill/Shell 工具）的 `advisor` 预设并待其就绪后再挂载 `ToolSubagent`（`provider: 'spawn', toolName: 'advisor', agentPreset: 'advisor', maxDepth: 1, modelSelection: true`），依托 Cordis 子 fiber 生命周期确保切至 `rules: "off"` 或 `dispose()` 时物理零残留，且零安装 CI（无 `@deepseek-ai/*`）不崩并可通过 mock `loader`/`agentPresets`/`tools`/`subagents` 单测覆盖。
  - **目录短描述零反向引用与原料时间戳防倒挂**：`dsh/chunks.js` `DSH_COMPACT_DESCRIPTIONS['second-opinion']` 控制在 `<= 480` 字符，采用无前缀 `/second-opinion` 与只读 `advisor` 表述，零 `ideo-scrum-wiki`、`skills/wiki`、`skills/memory` 或 `rules-layer` 字样；修订 `raws/02-roles-and-superagent-orchestration.md`（及按需字面同步 `raws/07-board-departures-and-dual-host-boundary.md`）时不刷旧文件 `updated_at` 以免压过 `RAW-08..12`，统一在 `raws/_log.md` 追加本次演进与编译日志。
- **可写文件白名单（Writable File Allowlist，`## 4. Increment` 施工仅限以下路径）**：
  - 伴生插件组件与清单：`plugins/ideo-scrum-wiki/agents/advisor.md`（新建）、`plugins/ideo-scrum-wiki/skills/second-opinion/SKILL.md`（新建）、`plugins/ideo-scrum-wiki/.claude-plugin/plugin.json`、`.claude-plugin/marketplace.json`；
  - 伴生 Knowledge Wiki 图谱：`plugins/ideo-scrum-wiki/skills/wiki/roles/second-opinion.md`（删除）、`plugins/ideo-scrum-wiki/skills/wiki/roles/escalation-tiers.md`（新建）、`plugins/ideo-scrum-wiki/skills/wiki/SKILL.md`、`plugins/ideo-scrum-wiki/skills/wiki/_index.md`、`plugins/ideo-scrum-wiki/skills/wiki/roles/{delegation-and-authority,context-protection,stakeholder-review,stakeholder-sandbox}.md`、`plugins/ideo-scrum-wiki/skills/wiki/workflows/timed-waiting.md`、`plugins/ideo-scrum-wiki/skills/wiki/architecture/{dual-host-architecture,dsh-runtime}.md`；
  - DSH 动态适配与打包清单：`dsh/index.js`、`dsh/chunks.js`、`dsh/locale/en.json`、`dsh/locale/zh.json`、`package.json`；
  - 活跃原料、仓库规约与公开双语文档：`raws/02-roles-and-superagent-orchestration.md`、`raws/07-board-departures-and-dual-host-boundary.md`、`raws/_schema.md`、`raws/_log.md`、`AGENTS.md`、`README.md`、`README.zh-CN.md`、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`、`docs/maintaining.md`、`docs/maintaining.zh-CN.md`、`docs/glossary.md`；
  - 校验测试脚本、换行属性与当期冲刺日志：`.gitattributes`（扩展 `plugins/ideo-scrum-wiki/{agents,skills/second-opinion}/** text eol=lf` 防 Windows `core.autocrlf` 检出转 CRLF）、`scripts/check_dsh.mjs`、`scripts/check_pack.mjs`、`scripts/wiki_lint.py`、`scrum/sprint-51-companion-second-opinion/SprintBacklog.md`（仅更新顶部状态、`## 3. How` 首列 `✓` 与 `## 4. Increment` 施工笔记，保持 `## 5. Test` 完全空白）。
- **硬只读禁改名单（Hard Read-Only Deny-List，全程严守 `0 B` diff）**：
  - 核心主插件全目录：`plugins/ideo-scrum/**`（含 `hooks/commitments.sh`、`agents/stakeholder.md`、`commands/*`、`skills/*`、`template/*`、`board/*`、`.claude-plugin/plugin.json`）；
  - 静态 DSH 补丁与历史设计/署名档案：`cordis.patch.yml`、`CHANGELOG.md`、`docs/monorepo-scrum-design.md`、`ATTRIBUTION.md`、`LICENSE`；
  - 产品日志与派生看板：工作树内 `scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`；
  - 仓外与宿主全局环境：仓外 SeaPawn-Plugins 仓库、本机 `~/.claude/**` 与 `~/.dsh/**` 已安装插件及 profile 配置。

Gate (How → Increment): 2026-12-26T22:50:00+08:00 — Master 依 PO 全权书面授权重读 `§1.1 Sprint Goal` 后签发放行；Git 与动作授权边界：仅允许在工作树分支 `claude/sprint-51-companion-second-opinion-62bdc1` 上对 `## 3. How` 可写文件白名单逐文件暂存并做本地提交（产品代码提交与 `scrum/` 日志提交严格分离），严禁修改 `plugins/ideo-scrum/**`、`cordis.patch.yml`、工作树 `scrum/ProductBacklog.md` 与 `scrum/ScrumBoard.html`（全程 `0 B` diff），严禁改版本号、`git merge main`、`git tag`、`git push`、`gh pr create` 或触碰本机 `~/.claude`/`~/.dsh`；注意 `dsh/index.js` 在 `rules: "off"` 下注入 `/master`、`/developer`、`/supporter` 的 `toolMapping` 不得残留已挂载 `advisor` 的提示；完成后在 `Gate (Increment → Test): Pending` 前硬停手并保持 `## 5. Test` 完全空白
Gate (How → Increment): 2026-12-26T22:51:00+08:00 — Master 施工前追加白名单微扩充（`gate scope upgrade`）：将 `.gitattributes` 纳入可写白名单以保 Windows `core.autocrlf` 新克隆下 `plugins/ideo-scrum-wiki/{agents,skills/second-opinion}/**` 纯 LF 检出，其余 Git 与硬只读边界不变

## 4. Increment

- **PO 全权书面委托记录（`written handover`，`2026-12-26T22:17:53+08:00`）**：
  - **PO 原话**：「我建议分成两个冲刺，36直接现在就可以做掉了其实。现在你就可以直接负责做掉，然后我们同步开始codex这条线，36现在我就交给你全权负责了，好吧？你开始」
  - **授权范围与 L3 停步边界**：PO 全权委托 Scrum Master 负责落地 `fb-041` / `SeaPawn-Plugins` `PBI-036` 第 ①–③ 项的 `IDEO-Scrum` 伴生插件迁入冲刺（涵盖 `PBI-150` 登记、Sprint 51 `Why`/`What`/`How`/`Increment` 各阶段门签发与非构建者独立 `## 5. Test` 全量门禁）；严守 `outward-needs-po` 与 `L3` 对外不可逆红线——未经 PO 逐项明文授权前，不执行 `git push`、`gh pr create`、发版打 tag 或修改本机已安装插件配置，完成独立 `## 5. Test` 后停在 `Waiting for PO` 待推送／待开 PR 状态。

- **产品代码交付与切片落地记录（产品独立提交：`56202bc`，`36 files changed`，严守可写白名单与硬只读 `0 B` diff）**：
  1. **切片 1（伴生 `second-opinion` 技能、默认 `effort: max` 只读 `advisor` 与 `.gitattributes` LF 守卫）**：
     - 新建纯 LF `plugins/ideo-scrum-wiki/agents/advisor.md`（`4,843 B`，frontmatter 声明 `name: advisor`、`model: inherit`、`effort: max`、`color: cyan`、`tools: ["Read"]` 与完整 11 项只读 `disallowedTools`，单行 `description` 含 `<example>` 并对齐 `ideo-scrum-wiki:advisor` 与 `/ideo-scrum-wiki:second-opinion` / `/second-opinion`）；
     - 新建纯 LF `plugins/ideo-scrum-wiki/skills/second-opinion/SKILL.md`（`7,729 B`，正文 `< 7,200 cp` 保持 DSH 单分片零 `second-opinion-2`；保留显式召唤、`NEVER invoke proactively` 与四要素去偏简报契约；默认请求宿主最高可用推理档位 + `max` 思考强度并支持单次显式覆盖——CC `Agent` 默认显式传 `subagent_type: "ideo-scrum-wiki:advisor"`、`model: "fable"` 与 `effort: "max"` 并严守 `fable|opus|sonnet|haiku` 四原生短别名越界停步零静默回退；DSH 侧调用 `advisor` 工具配合可选 `list_subagent_models` 查询可用推理路由与最高支持 `reasoning_effort`，不可查时省略三参规避 `UNSUPPORTED_REASONING_EFFORT`）；
     - 扩展 `.gitattributes` 锁定 `plugins/ideo-scrum-wiki/agents/** text eol=lf` 与 `plugins/ideo-scrum-wiki/skills/second-opinion/** text eol=lf`。
  2. **切片 2（DSH 动态装配、`rules: "off"` 物理零残留与打包清单对齐）**：
     - 静态 `cordis.patch.yml` 保持 `0 B` diff；`dsh/chunks.js` 新增 `DSH_COMPACT_DESCRIPTIONS['second-opinion']`（`461 <= 480` 字符，零 `ideo-scrum-wiki`/`skills/wiki`/`skills/memory`/`rules-layer` 反向引用）；
     - `dsh/index.js` 导出 `createAdvisorPresetConfig` 与 `ADVISOR_SUBAGENT_TOOL_CONFIG`（`{ provider: 'spawn', toolName: 'advisor', agentPreset: 'advisor', maxDepth: 1, modelSelection: true }`，零静态 `agentOptions.reasoningEffort` 与 `modelDiscovery`），仅在伴生规约层激活（`mode === 'wiki'`，兼容 `'memory'` 别名）时注册按需 `second-opinion` 技能（不进入 `/master`、`/developer`、`/supporter` turn-1 `rolePrelude`）并通过 `ctx.inject(['loader', 'agentPresets'])` 先注册纯 `Read` 只读 `advisor` 预设（仅含 `dsh-persona` + `dsh-agent-instructions` + `dsh-time-context` + `dsh-tool-fs` `{ write: false, edit: false }`，零搜索/Skill/Shell 工具）再经 `child.loader.import('@deepseek-ai/dsh-tool-subagent')` 挂载 `advisor` 工具（带异步中途 `dispose()` 竞态与 `import` 失败回滚清理）；`rules: "off"` 下使用不含 `advisor` 提示的 `coreToolMapping`，且 `offRouting`/`offContextText` 明文禁调 `wiki`、`second-opinion` 与 `advisor`；
     - `package.json` `"files"` 新增 `"plugins/ideo-scrum-wiki/agents/"`，同步 `dsh/locale/{en,zh}.json`。
  3. **切片 3（退役旧 `roles/second-opinion.md` 与新建 `roles/escalation-tiers.md`）**：
     - 物理删除 `plugins/ideo-scrum-wiki/skills/wiki/roles/second-opinion.md`，新建 `plugins/ideo-scrum-wiki/skills/wiki/roles/escalation-tiers.md`（`5,577 B <= 6,144 B` 纯 LF）无损承接意图优先分类、`L1/L2/L3` `flowchart TD` 流程图、沉默或超时永不授权 L3 硬红线及 Master/Dev 形成性参考边界；同步刷新伴生 Wiki `SKILL.md`（`4,845 B`）、`_index.md`（`5,521 B`）、`roles/{delegation-and-authority,context-protection,stakeholder-review,stakeholder-sandbox}.md`、`workflows/timed-waiting.md` 与 `architecture/{dual-host-architecture,dsh-runtime}.md`。
  4. **切片 4（活跃原料 `raws/`、仓库规约与双语公开文档同步）**：
     - 就地修订 `raws/02-roles-and-superagent-orchestration.md`、`raws/07-board-departures-and-dual-host-boundary.md`（保持 `updated_at: "2026-12-24"` 零时间倒挂）、`raws/_schema.md` 与 `raws/_log.md`，同步 `AGENTS.md`、`.claude-plugin/marketplace.json`、`plugins/ideo-scrum-wiki/.claude-plugin/plugin.json` 及中英双语结构 100% 对等的 `README*.md`、`docs/quick-start*.md`、`docs/maintaining*.md`、`docs/glossary.md`。
  5. **切片 5（门禁脚本加固与开发者施工期确定性自检——非正式 `## 5. Test`）**：
     - 加固 `scripts/check_pack.mjs`（必含伴生 `advisor.md` 与 `second-opinion/SKILL.md`，`--selftest` 扩至 `30` 项）、`scripts/wiki_lint.py`（扩展 `dsh/chunks.js` 零反向引用与活跃文档旧路径防回归，`--selftest` 扩至 `149` 项）与 `scripts/check_dsh.mjs`（新增 `S51-01`..`S51-03` 伴生契约、DSH 动态挂载/中途异步 `dispose()` 竞态/本机 `@deepseek-ai/dsh@0.3.0-rc.4` 真实 Schemastery Schema 核验及全仓活跃旧值清零断言，总顶层套件扩至 `74` 项）。
     - **开发者自检结果汇总**（全程零验证子代理，所有 `%TEMP%` 夹具已即测即删）：
       - `node --test scripts/check_dsh.mjs`：`74/74` 全通（`exit 0`）；
       - `%TEMP%` 受控植错红灯→绿灯自证（`0 B` 真实仓污染）：① `advisor.md` 改 `effort: high` → `S51-01` 必红；② `SKILL.md` 注入旧 `second-opinion:advisor` → `S51-01` 必红；③ `dsh/index.js` `coreToolMapping` 残留 `advisor` → `PBI-108 & PBI-125` `rules=off` 必红；还原后全绿；
       - `python -X utf8 -I scripts/wiki_lint.py check`（`ok: true`，`27` 主题节点、`29` 文件纯 LF 均 `<= 6,138 B <= 6,144 B`，10 项图指标全 `0`）、`--selftest`（`PASSED`，`149/149`）与 `%TEMP%` `prepare-corpus`（`ok: true`，`12/12` `RAW` 零时间倒挂）；
       - `python -X utf8 -I scripts/check_docs.py`（`266` 链接，`0` 错误）& `--selftest`（`19/19` ok）；
       - `python -X utf8 -I scripts/board_check/check.py selftest`（`234/234` ok）；
       - `node scripts/check_pack.mjs`（`116` 条目，`ok: true`）& `--selftest`（`30/30` ok）；
       - `claude plugin validate --strict`：`.`、`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki` 3 路全部 `Validation passed`（`exit 0`）；
       - 硬只读禁改名单（`plugins/ideo-scrum/**`、`cordis.patch.yml`、`scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`、`CHANGELOG.md`、`docs/monorepo-scrum-design.md`、`ATTRIBUTION.md`、`LICENSE`）全量 `0 B` diff，脱敏扫描零凭据／令牌命中。

- **首轮 `## 5. Test` 有界微整改记录（`bounded Test remediation`，产品修复独立提交：`a40903e`，`5 files changed`，保持已签发 `Gate (Increment → Test)` 与 `## 5. Test` 完全未触碰）**：
  - **`R-01`（`dsh/index.js` `createFallbackSchema()` Standard Schema v1 `~standard.validate` 补齐与真实 `@deepseek-ai/cordis` 实跑断言）**：在 `createFallbackSchema()` 的 `make(...)` 中为每个 schema 函数挂载 `fn['~standard'] = { version: 1, vendor: 'ideo-scrum', validate(input) { ... } }`（合法值返回 `{ value }`、非法值返回 `{ issues }`），修复无本地 `@deepseek-ai/schemastery` 的本地 link 检出被真实 `@deepseek-ai/cordis` `resolveConfig()` 加载时读取 `undefined.validate` 抛 `TypeError` 的缺陷；在 `scripts/check_dsh.mjs` `S51-02` 新增 `Config['~standard']` 与显式 `createFallbackSchema()` 校验单测，并在本机存在全局 `@deepseek-ai/dsh` 时使用真实 `@deepseek-ai/cordis` `Context`/`Service` + 真实 `@deepseek-ai/dsh-tool-subagent` 实跑 `liveCtx.plugin(dshIndexMod, { rules: 'wiki' })`（断言 `wikiFiber.state === 2`、挂载 `second-opinion` + `advisor` preset + `advisor` tool，`dispose()` 与 `{ rules: 'off' }` 全部物理零残留）。
  - **`R-02`（`dsh/index.js` post-import 挂载异常与 `toolFiber.dispose` 异常的幂等 preset 回滚）**：将 `loader.import`、`unwrapExports`、`child.plugin(ToolSubagent, ...)` 及 `mountedFiber.state === 3`（`FiberState.FAILED`）统一纳入同一 `try/catch` 幂等回滚 `unregisterPreset`，并在 `child.effect` 卸载回调中使用 `try { ... } finally { const cleanup = unregisterPreset; unregisterPreset = null; if (cleanup) return cleanup() }` 确保 `toolFiber.dispose()` 抛异常时仍必定卸载 `advisor` preset；在 `S51-02` 补齐 `failPluginMount`、`failFiberState` 与 `failToolDispose` 三项故障注入回滚断言。
  - **`R-03`（`DSH_COMPACT_DESCRIPTIONS['second-opinion'] <= 480` 显式预算锁）**：在 `S51-02` 显式断言 `normalizeCatalogDescription(DSH_COMPACT_DESCRIPTIONS['second-opinion']).length <= 480`（当前 `461` 字符）。
  - **`R-04`（无 `list_subagent_models` 显式覆盖诚实停步与 `escalation-tiers.md` L2 唤起授权澄清）**：在 `plugins/ideo-scrum-wiki/skills/second-opinion/SKILL.md`（`8,083 B`，正文 `< 7,200 cp` 单分片）明确 `list_subagent_models` 不可用且无自定义覆盖时省略三参，若用户显式指定了无法核实的模型路由或 `reasoning_effort` 覆盖则立即诚实停步不调用 `advisor`；在 `plugins/ideo-scrum-wiki/skills/wiki/roles/escalation-tiers.md`（`5,773 B <= 6,144 B` 纯 LF）点明 PO 书面 L2 放权（PO 不在场）或角色工作流显式唤起即构成合规按需授权；同步更新 `raws/_log.md` 并在 `S51-01`/`S51-03` 锁定断言。
  - **`R-05`（冲刺日志本机盘符脱敏）**：将 `SprintBacklog.md` `## 3. How` 硬只读名单中的本机盘符路径改为无盘符中性表述「仓外 SeaPawn-Plugins 仓库」。
  - **串行复跑门禁结果**：`node --test scripts/check_dsh.mjs`（`74/74` `exit 0`）、`wiki_lint.py check`（`27` 主题节点、`29` 文件纯 LF `<= 6,138 B`、10 图指标全 `0`）& `--selftest`（`149/149`）、`%TEMP%` `prepare-corpus`（`ok: true`）、`check_docs.py`（`266` 链接 `0` 错误）& `--selftest`（`19/19`）、`board_check/check.py selftest`（`234/234`）、`check_pack.mjs`（`116` 条目）& `--selftest`（`30/30`）及 `.` / `plugins/ideo-scrum` / `plugins/ideo-scrum-wiki` 3 路 `claude plugin validate --strict` 全部 `exit 0`。
- **PO L3 对外推送、PR 合入与 `v0.10.2` 小版本发布书面授权记录（`2026-12-27T00:23:58+08:00`）**：
  - **上下文确认顺序**：「你一旦批准对外步骤，我将按安全切流顺序执行：IDEO-Scrum 收官推送开 PR 过 7 步云端 CI 合入 → 本机更新 ideo-scrum-wiki → 卸载本机 second-opinion@seapawn → 推送本仓 main（39a980c）并更新 seapawn 市场 → 关闭 fb-041」
  - **PO 授权原话**：「同意授权，并且更新一个小小版本，最后更新本机相关插件」

Gate (Increment → Test): 2026-12-26T23:28:00+08:00 — Master 依 PO 全权书面授权重读 `§1.1 Sprint Goal` 并核实 `## 3. How` 五项 `✓`、产品提交 `56202bc` 与日志提交 `82bf35f` 分离及硬只读名单 `0 B` diff 后签发；冻结产品提交 `56202bc`（工作树 Developer 保持 `idle` `0 B` diff），开启非构建者独立 `## 5. Test`

## 5. Test

> 非构建者独立验收主持：Scrum Master（主检出 `main`，工作树 Developer 全程 `idle` 冻结）。首轮冻结产品提交为 `56202bc`（日志 `82bf35f` / `a74961b`），经单轮有界微整改 `R-01`–`R-05` 后，终态产品证据绑定于 **`a40903e`**（`a40903ee6c3aee37e924189d1c793b4e0b29f5fc`，日志 `55ad508`）。`56202bc..a40903e` 仅改动 `dsh/index.js`、`plugins/ideo-scrum-wiki/skills/second-opinion/SKILL.md`、`plugins/ideo-scrum-wiki/skills/wiki/roles/escalation-tiers.md`、`raws/_log.md` 与 `scripts/check_dsh.mjs` 共 5 文件（均由 SM 逐行复审并在 `a40903e` 全套复跑通过）；其余 31 个产品文件（含 `agents/advisor.md`、双清单、`package.json`、`.gitattributes`、`dsh/chunks.js`、`dsh/locale/*`、`AGENTS.md`、其余 Wiki 节点与 7 份中英公开文档）`0 B` 改动，首轮审阅证据有效沿用。所有原始测试流、JSONL 与审阅全文均留存仓外 `%TEMP%/s51-test-20261226/`。

### 5.1 台账一：`Output Done` 与 `AC-150-1`–`AC-150-3` 核验台账（绑定终态产品 SHA `a40903e`）

| 检验维度 | 执行者 / 运行时模型读回 | 结果与关键证据（终态 SHA `a40903e`） |
| --- | --- | --- |
| **云端 CI 同构 7 步确定性门禁与测试条数防退化** | Scrum Master 在 `a40903e` 独立执行 | **PASS（7/7 全绿，`exit 0`，测试条数只增不减）**：① `node --test scripts/check_dsh.mjs` **`74/74`** 通过（`0` 失败、`0` 跳过，`171.1s`，含新增 `S51-01..03` 伴生契约、故障注入幂等回滚与本机 `@deepseek-ai/cordis@0.3.0-rc.4` 真实例挂载/零残留测试）；② `wiki_lint.py check` `ok: true`（`27` 主题节点、`29` 文件纯 LF 均 `<= 6,138 B <= 6,144 B`，10 项图指标全 `0`）；③ `wiki_lint.py --selftest` **`149/149`** `PASSED`（基线 `147` → `149`）+ 仓外 `%TEMP%` `prepare-corpus` `ok: true`（`47` 份文档、`12/12` `RAW` 零 `updated_at` 时间倒挂）；④ `check_docs.py` `266` 条链接 `0` 错误；⑤ `check_docs.py --selftest` `19/19` ok；⑥ `board_check/check.py selftest` `234/234` ok；⑦ `check_pack.mjs` `116` 条目 `ok: true`（含伴生 `agents/advisor.md` 与 `skills/second-opinion/SKILL.md`）+ `--selftest` **`30/30`** ok（基线 `27` → `30`）。 |
| **SM 受控植错红灯→绿灯自证（`red-light gate self-test`）** | Scrum Master 在 `%TEMP%` 独立副本实测（真实仓 `0 B` diff） | **PASS（`9_sm_redlight.json`）**：① 将 `agents/advisor.md` `effort: max` 改为 `effort: medium` → `S51-01` `exit 1` 必红；② 移除 `dsh/index.js` `createFallbackSchema()` 的 `fn['~standard']` → `S51-02` `exit 1` 必红；③ 移除 `package.json` `"plugins/ideo-scrum-wiki/agents/"` → `check_pack.mjs` `exit 1` 必红；还原后 `exit 0` 全绿。 |
| **插件清单与结构严格校验** | `plugin-dev:plugin-validator`（显式 `model: haiku`，读回 `mythos-magpie-1379853576[1m]` / Gemini Helium Medium，于 `56202bc`）+ SM 在 `a40903e` 复跑 3 路 CLI | **PASS（`0` Critical，3/3 `Validation passed`，`exit 0`）**：`claude --version` `2.1.356` 下，市场根 `.`、`plugins/ideo-scrum` 与 `plugins/ideo-scrum-wiki`（正确暴露 `skills: ideo-scrum-wiki:second-opinion`、`skills: ideo-scrum-wiki:wiki`、`agents: ideo-scrum-wiki:advisor`）全通；双清单与 `package.json`、中英 `README` 版本号一致保持 `0.10.1`；`advisor.md` 与 `second-opinion/SKILL.md` 纯 LF 无 BOM。 |
| **技能与图谱质量独立审阅** | `plugin-dev:skill-reviewer`（读回 `mythos-magpie-4459653765[1m]`，于 `56202bc`）+ SM 复审 `a40903e` | **PASS（`0` Critical、`0` Major）**：确认 `second-opinion/SKILL.md` 触发边界（`915 <= 1,024` 字符，`NEVER invoke proactively`）、四要素去偏简报、双端模型与思考强度协议及 `roles/escalation-tiers.md` `L1/L2/L3` 拆分完整清晰；所提 2 项边缘可判定性建议已于 `R-04`（`a40903e`）闭环。 |
| **异构只读代码深审（`codex exec -s read-only`）** | `OpenAI Codex v0.178.0`（`gpt-6.3-astra`，`reasoning effort: max`，`%TEMP%` `stdin` 自足包 `286 KB`，零锁仓）+ SM 复审 `a40903e` | **PASS（`0` High；1 Medium + 2 Low 已全数收口于 `a40903e`）**：Codex 捕获的 post-import `unwrapExports`/`child.plugin` 异常与 `toolFiber.dispose` 异常下 `advisor` preset 回滚缺口已由 `R-02`（`try/finally` + `FiberState.FAILED` 幂等回滚与 3 项故障注入单测）修复；`<= 480` 字符目录预算断言已由 `R-03` 锁死；连同 SM 实机探针捕获的 `createFallbackSchema()` Standard Schema v1 `~standard.validate` 缺口已由 `R-01` 修复并接入真实 `@deepseek-ai/cordis` 实跑单测。 |
| **双宿主实机运行时与隔离无头 CLI 探针（`isolated runtime probes`）** | SM 独立运行本机 `@deepseek-ai/dsh@0.3.0-rc.4` 真 `@deepseek-ai/cordis` 探针 + `claude-magpie.cmd -p` 隔离无头流式探针（读回 `opencode-go/deepseek-v4.1-flash[1m]`） | **PASS（宿主级 `system:init` 与 `tool_use` 实证，非模型口头复述）**：① **DSH `0.3.0-rc.4` 真 Cordis**：`rules: 'wiki'`/`'memory'` 下 `fiber.state === 2`，按需注册 `second-opinion`（不进角色 turn-1 `rolePrelude`）并动态挂载纯 `Read` `advisor` 预设与 `advisor` 工具（无 `list_subagent_models` 冲突）；`dispose()` 与 `rules: 'off'`（及 `IDEO_SCRUM_RULES=off`）下技能、预设、工具及 `tool:advisor:depth` 上下文全部归零、角色 `coreToolMapping` 零 `advisor` 残留。② **Claude Code 无头双态对照（`LP-S51-01/01b/02`）**：仅挂 `--plugin-dir plugins/ideo-scrum` 时 `system:init` 零 `ideo-scrum-wiki:second-opinion` 与 `ideo-scrum-wiki:advisor` 残留；加挂 `--plugin-dir plugins/ideo-scrum-wiki` 后宿主注册上述两项，且同题对照旧独立胶囊（传 `effort: null` 复现 `fb-041` 缺陷），新 `ideo-scrum-wiki:second-opinion` 完整剥离用户「强烈倾向直接调到 300s 上线」偏见（`promptHasBiasLeak: false`）并显式发起 `Agent(subagent_type: "ideo-scrum-wiki:advisor", model: "fable", effort: "max")`。 |
| **第二档 `%TEMP%` 隔离沙盒 Stakeholder 亲手实跑** | `.claude/agents/veteran-user.md`（`熟手`，读回 `mythos-magpie-3115306916[1m]` / Gemini Carbon High，于 `a40903e`） | **PASS（`0` Blocking，建议放行 `Gate (Test → Close)`）**：在 `%TEMP%/s51-vet-4Rdtib` 全隔离环境拷入无 `node_modules` 公开交付包亲手实跑 CC 双态校验、钩子交互与 DSH link 零依赖双态挂载/卸载，退出前删净沙盒（`0` 残留）；父会话 SM 前后快照比对 `diff -u` 确认主仓与工作树 `status`/`HEAD`/`refs` **`0 B` 零变化**。所提 4 项非阻断观察（`NB-01` 主核 `commitments.sh:3211` 后续期放宽为通用 `*:advisor | advisor`、`NB-02` `wiki-trigger.sh` `IDEO_SCRUM_RULES=off` 无头对照文案同步禁调伴生第二意见、`NB-03` 跨仓收口后卸载旧独立插件并在 `CHANGELOG.md` 提示及标准 CC 账号 `model: opus` 示例、`NB-04` 超大文件行号锚点提示与词汇表单列词条）均属范围外或跨期体验打磨，留作后续冲刺与发版收口候选，本期不做越界改动。 |
| **硬只读禁改与公开仓脱敏防线** | Scrum Master 在 `b7d3e46..HEAD` 直接比对 | **PASS**：`plugins/ideo-scrum/**`、`cordis.patch.yml`、`CHANGELOG.md`、`docs/monorepo-scrum-design.md`、`ATTRIBUTION.md`、`LICENSE` 及工作树 `scrum/ProductBacklog.md`、`scrum/ScrumBoard.html` 全量 **`0 B` diff**；整段分支 diff 凭据、令牌与本机盘符私密路径扫描 **`0` 命中**。 |

### 5.2 台账二：`Outcome Done` 价值信号台账（独立于 `Output Done`）

| `§1.3` Outcome Done 护栏 | 当前观测状态 | 证据与边界说明 |
| --- | --- | --- |
| 角色守规约、少靠口述 | **形成性信号已正验**（跨项目长周期信号 `not yet observed`） | `LP-S51-01b` 在轻量模型（`deepseek-v4.1-flash`）上无需人工补充规矩即自动剥离强烈倾向语句并显式传 `model: "fable"` + `effort: "max"` 派发 `ideo-scrum-wiki:advisor`；`veteran-user` 沙盒实跑零越界。 |
| 压缩重开与换端可续接 | **双端实测保持（`0` 退化）** | DSH `dsh/chunks.js` 保持 `wiki` 与 `second-opinion` 单分片 `< 7,200 cp`（免 `ToolResultPruner` 截断），`rules` 启停与压缩重装上下文在真 Cordis 实例下完整闭环。 |
| IDEO 先发散、助拍板 | 基线保持（`0` 退化） | 核心 `ideo-kernel` 42 篇方法与模板 `0 B` 未动；伴生 `second-opinion` 为开放权衡补齐默认满档思考强度的无偏反证入口。 |
| 凭公开文档可走通首冲刺 | **中英双语对等通过** | `README*.md`、`docs/quick-start*.md`、`docs/maintaining*.md` 与 `docs/glossary.md` 已同步伴生 `second-opinion`/`advisor`、`roles/escalation-tiers.md` 与双端零残留开关说明，`check_docs.py` `266` 链全绿。 |

### 5.3 台账三：`§1.2 Risk & Fear Questions` 逐问回填

| `§1.2` 风险 | 结论 | 验证证据 |
| --- | --- | --- |
| 跨模型派发 `advisor` 丢失满档思考强度或越界静默回退 | **Yes** | `agents/advisor.md` 声明 `model: inherit` + `effort: max`，`second-opinion/SKILL.md` 默认显式传 CC `model: "fable"` + `effort: "max"`（超 4 短别名诚实停步），`LP-S51-01` vs `LP-S51-01b` 同题无头实跑验证由旧 `effort: null` 升级为 `effort: "max"`；DSH 侧禁静态 `agentOptions.reasoningEffort`、无 `list_subagent_models` 时对未核实覆盖诚实停步，彻底规避 `UNSUPPORTED_REASONING_EFFORT`。 |
| DSH 动态装配破坏 `rules: "off"` 物理零残留、本地 link 解析或零安装 CI | **Yes** | `plugins/ideo-scrum/**` 与 `cordis.patch.yml` `0 B` diff；`dsh/index.js` 补齐 `createFallbackSchema()` Standard Schema v1 `~standard.validate` 与 `try/finally` + `FiberState.FAILED` 幂等回滚，在本机真 `@deepseek-ai/cordis@0.3.0-rc.4` + `@deepseek-ai/dsh-tool-subagent` 及零安装 `check_dsh.mjs`（`74/74`）下实证 `rules: 'wiki'` 动态挂载、`rules: 'off'` 与 `dispose()` 100% 物理零残留。 |
| 删除旧 `roles/second-opinion.md` 导致 `L1/L2/L3` 红线丢失、死链或撑爆 `6,144 B` 预算 | **Yes** | 旧节点已删除，新建 `roles/escalation-tiers.md`（`5,773 B <= 6,144 B` 纯 LF）无损承接意图分类、`L1/L2/L3` 流程图、沉默/超时永不授权 L3 硬红线与形成性边界；`wiki_lint.py`（`27` 节点 10 指标全 `0`、`149/149` 自检、`12/12` `RAW` 零时间倒挂）、`check_docs.py`（`266` 链）与 `check_pack.mjs`（`116` 条目 / `30/30` 自检）全绿。 |
| 迁入资产残留旧独立插件命名空间、CRLF 或突破主插件单向解耦 | **Yes** | `.gitattributes` 锁定伴生 `agents/**` 与 `skills/second-opinion/**` 纯 LF 检出；`S51-01`/`S51-03` 与 `wiki_lint.py` 证实活跃层旧路径与旧独立命名空间清零、`dsh/chunks.js`（`461 <= 480` 字符）零 `ideo-scrum-wiki` 反向引用、主核 `plugins/ideo-scrum/**` `0 B` diff。 |

Gate (Test → Close): 2026-12-27T00:28:00+08:00 — Master 依 PO 书面授权（`2026-12-27T00:23:58+08:00`）重读 `§1.1 Sprint Goal` 并确认终态产品提交 `a40903e` 三份独立验证台账全绿后签发；放行推送分支开启 GitHub PR 验证 7 步云端 Ubuntu CI 全绿后合入 `main`、执行 Review/Retro 单提交收官并发布 `v0.10.2`
