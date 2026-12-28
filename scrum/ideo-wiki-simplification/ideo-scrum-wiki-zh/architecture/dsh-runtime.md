---
name: dsh-runtime
description: "DeepSeek Harness 的 Config.rules 物理开关、精简目录条目映射、>8,192 cp 续块分块、首轮角色预载与压缩后重载。"
aliases: ["DSH Config.rules", "DSH continuation chunks"]
sources: [RAW-02#1.1, RAW-07#1.2, RAW-09#1.3, S29, S30, S32]
updated: "2026-12-26"
---

# DeepSeek Harness 运行时、开关与安全分块

DeepSeek Harness（DSH）通过 `dsh/index.js` 与 `dsh/chunks.js` 直接挂载 `plugins/ideo-scrum/` 与 `plugins/ideo-scrum-wiki/` 中共享的标准源文件。这样既不用维护分叉的 Markdown 副本，又能实现切换零残留，且免受 `ToolResultPruner` 影响（跨插件边界与 Claude Code 开关见 [[dual-host-architecture]]）。

## DSH 物理开关（`DSH Config.rules`）

- `dsh/index.js` 在挂载与重载时解析非易失（non-volatile）的 Schemastery `Config`（`rules: 'wiki' | 'memory' | 'off'`，默认 `'wiki'`，`'memory'` 为历史兼容别名）；若设置了环境变量 `IDEO_SCRUM_RULES`，则以其去除首尾空白后的值覆盖 `config.rules`（[[dual-host-architecture]]）。[RAW-07#1.2, S29]
- 将 `rules` 设为 `'off'` 会触发重启并物理卸载 `wiki`、按需技能 `second-opinion` 以及动态挂载的只读 `advisor` preset／工具，不留任何注册项、预载内容或角色 `toolMapping` 残留（`offRouting`/`offContextText` 也明确禁止调用 `wiki`、`second-opinion` 或 `advisor`）。若值为无法识别的字符串或非字符串类型，则安全回退到 `'wiki'`（若未安装则回退到 `'off'`），并输出一条脱敏的 `ideo-scrum:rules` 诊断日志（值仅限 `[A-Za-z0-9._-]`，长度 `<= 32` 字符）。[RAW-02#1.1, RAW-07#1.2, S29]

## 目录描述与安全分块（`DSH continuation chunks`）

- 共享的 Claude 技能保持完整篇幅（`description <= 1,024` 字符；绝不裁剪共享 Markdown，也不另维护容易漂移的 `dsh/` 副本）。同时不靠 `cordis.patch.yml` 覆盖 preset，也不通过 `systemPrompt.section()` 或 `runtime-context` 全量注入正文。[RAW-07#1.2, S30, S32]
- 对于超过 500 字符且可由模型调用的技能描述（三个核心内核加伴生 `second-opinion`，不含任何 `ideo-scrum-wiki`/`skills/wiki`/`skills/memory`/`rules-layer` 字符串），`dsh/chunks.js` 会将其映射为 `<= 480` 个 UTF-16 码元的目录条目。若遇到未映射且 `> 500` 字符的 `modelInvocable` 技能则直接抛错；`/role` 命令保留完整原文。[RAW-07#1.2, S30, S32]
- 将 `> 8,192` cp 的技能拆分为 `*-2`/`*-3` 续块（`userInvocable: false, modelInvocable: true`），确保计入 XML 与 260 字符 `&` 转义路径开销*之后*仍 `< 8,192` cp，且署名／表头与 `resourceBase` 位于同一块，以免在压缩期被 `ToolResultPruner` 截断（手动 `/compact` 会跳过剪枝器；实机剪枝探针见 [[independent-test]]）。精简后的 `wiki` 与 `second-opinion` 的 `SKILL.md`（正文 `< 7,200` cp）各自单块即可完整容纳，因此均无 `*-2` 续块。[RAW-07#1.2, RAW-09#1.3, S30, S32]

## 角色预载、压缩恢复与只读子代理

- DSH 的 `/master`、`/developer`、`/supporter` 通过首轮 `user/message` 预载未切分的 `ideo-kernel`、`scrum-kernel` 与已启用的 `wiki`（从而绕过 `tool/result` 剪枝）；`sprint-kernel`（`1 -> 2...`）与伴生 `second-opinion` 则严格按需加载（[[five-roles]]）。[RAW-02#1.1, RAW-07#1.2, S32]
- 压缩后经独立 `runtime-context` 重载的内容涵盖 `wiki` 与 `sprint-kernel`。在 `rules: 'off'` 下，`sprint-kernel` 重载照常生效，而 `offContextText` 会禁止调用 `wiki`、`second-opinion`、`advisor` 及读取 `plugins/ideo-scrum-wiki/`，同时向角色子代理传入 `ideo-scrum rules-layer: off`。[RAW-07#1.2, S29, S32]
- DSH 通过 `cordis.patch.yml` 静态挂载核心只读 `stakeholder`（`agents/stakeholder.md`，`write: false, edit: false, maxDepth: 1`，[[stakeholder-review]]）。仅当 `Config.rules` 启用（`'wiki'` 或 `'memory'`）时，DSH 才通过 `ctx.inject(['loader', 'agentPresets'])` 动态挂载只读 `advisor`（不改动 `cordis.patch.yml`；其定义为 `plugins/ideo-scrum-wiki/agents/advisor.md`，`dsh-tool-fs` 设为 `write: false, edit: false`，不含任何搜索、技能或 shell 工具，`maxDepth: 1, modelSelection: true`，且不写死 `reasoningEffort`，[[escalation-tiers]]）。[RAW-02#1.1, RAW-07#1.2]

## 相关节点

- [[dual-host-architecture]]（`architecture/dual-host-architecture.md`）—— 双插件拆分与 Claude Code 开关
- [[five-roles]]（`roles/five-roles.md`）—— 内核加载顺序
- [[stakeholder-review]]（`roles/stakeholder-review.md`）—— 只读 `stakeholder`
- [[escalation-tiers]]（`roles/escalation-tiers.md`）—— 伴生 `second-opinion` 与 L1/L2/L3 边界
- [[commitments-and-dod]]（`artifacts/commitments-and-dod.md`）—— 承诺注入
- [[independent-test]]（`workflows/independent-test.md`）—— 实机 `ToolResultPruner` 探针
- [[terms-and-templates]]（`artifacts/terms-and-templates.md`）—— 可移植 frontmatter
