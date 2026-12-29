---
name: dual-host-architecture
description: "核心 ideo-scrum 与可选 ideo-scrum-wiki 之间的单向零耦合拆分，以及 Claude Code 侧的零残留物理开关与 hooks。"
aliases: ["unidirectional plugin decoupling", "ideo-scrum-wiki toggle", "zero reverse-reference", "IDEO_SCRUM_RULES"]
sources: [RAW-01#1.1, RAW-02#1.1, RAW-07#1.2, RAW-08#1.3, RAW-12#1.1, RAW-12#1.2, S29, S33, S35]
updated: "2026-12-26"
---

# 双插件单向边界与 Claude Code 开关

IDEO-Scrum 将标准方法论（`ideo-scrum`）与可选的工作约定（`ideo-scrum-wiki`）分离。核心 `ideo-scrum` 不含任何 Wiki 引用，`raws/` 始终排除在发布包之外，双宿主均提供零残留的物理开关（DeepSeek Harness 的运行时、分块与预载见 [[dsh-runtime]]）。

## 双插件单向拆分（`zero reverse-reference`）

- 核心 `ideo-scrum` 交付标准方法论与纯骨架：`SG2020`、`SGEP 2026.1`、d.school 各模式与 42 篇 `ideo-kernel` 方法（38 篇 *Bootleg* `CC BY-NC-SA 4.0` + 4 篇 `MIT`），以及 3 篇 `sprint-kernel` `MIT` 方法。`CC BY-NC-SA` 内容因此隔离在 `ideo-kernel` 内，唯一例外是 `ideo-backlog-template.md` `§2.1` 的 *We met...* POV 句式（[[ideo-discovery-and-prototypes]]）。[RAW-01#1.1, RAW-07#1.2, RAW-08#1.3]
- 核心 `ideo-scrum` 还交付精简命令（`master`、`developer`、`supporter`）、只读 `agents/stakeholder.md`、零注释模板、看板模板与承诺 hook。工作约定（`ideo-scrum-wiki:wiki`）以及伴生的按需技能 `second-opinion`（`skills/second-opinion/SKILL.md`）和工具层严格只读的 `agents/advisor.md`（`ideo-scrum-wiki:advisor`，`model: inherit`，`effort: max`，`tools: ["Read"]`，[[escalation-tiers]]）则仅置于 `ideo-scrum-wiki`。[RAW-01#1.1, RAW-02#1.1, RAW-07#1.2]
- 强制单向解耦（`zero reverse-reference`）：`plugins/ideo-scrum/`（含各技能 frontmatter 中的 `description`）与 `dsh/chunks.js` 不得出现 `ideo-scrum-wiki`、`skills/wiki`、`skills/memory` 或 `rules-layer` 的任何引用，因此启停约定层不会改动核心插件的任何字节。[RAW-02#1.1, RAW-07#1.2]
- 所有 `skills/*/**/*.md` 子文档中的技能内链接（写法如 `methods/<peer>.md`、`modes/<mode>.md`，绝不写 `./<peer>.md`）以及 `<= 2` 跳的跨内核链接，均锚定到 `skills/<skill>/`（即 `Base directory` / `resourceBase`）。在 `ideo-scrum-wiki` 内部引用 `ideo-scrum` 的文件时，只写裸文件名而不写跨插件路径，因为市场中的独立插件分别位于不同的缓存根目录下（[[five-roles]]、[[terms-and-templates]]）。[RAW-02#1.1, RAW-07#1.2, S35]
- 仓库根目录的 `raws/`（`_schema.md`、`_log.md`、`active-raw` 下的 `01..NN-*.md`）始终排除在双宿主发布包之外。其中 `_schema.md`、`raws/` 的取舍理由（为何如此、被否决选项、反例）及 `git diff` 审阅由人负责；链接、`_index.md`、`_log.md` 以及出处与篇幅上限则由 AI 与 lint 维护。[RAW-01#1.1, RAW-07#1.2]

## Claude Code 的物理开关与 hook 召唤（`ideo-scrum-wiki toggle`）

- 独立的 `.claude-plugin/marketplace.json` 打包方式可避免静态扫描 `skills/` 产生残留。在 `/plugin` 中禁用 `ideo-scrum-wiki` 后，其技能（`wiki`、`second-opinion`）、`advisor` 子代理与 hooks 会一并卸载，`/` 菜单和子代理列表中不留任何残留；DSH 的 `Config.rules` 与这一行为一一对应（[[dsh-runtime]]）。[RAW-02#1.1, RAW-07#1.2]
- 在 Claude Code 中启用后，`wiki` 的 `description` 与 `PostToolUse`（`matcher: "Skill"`，匹配 `scrum-kernel`/`sprint-kernel`；即使在 `scrum/` 尚未创建的空白起步仓库中也生效，[[product-log]]）会共同召唤 `ideo-scrum-wiki:wiki`，对一般任务不产生打扰。核心 `commitments.sh` 则覆盖 `SessionStart`、`UserPromptSubmit`、`PreToolUse`、`PostToolUse` 与 `SubagentStart`，在 `$CLAUDE_PLUGIN_DATA/ideo-scrum-commitments/` 下管理单根承诺与多轨 `.track`/`.fp` 锁（[[commitments-and-dod]]）。在 `SessionStart` 的 `compact` 事件中，两个 hook 的两段式 `LC_ALL=C awk` 扫描器都仅校验 `transcript_path` 是否为可读的非符号链接普通文件（`[ -f ] && [ ! -L ] && [ -r ]`，不依赖 `.git` 或 `scrum/`，空仓库中同样有效）。具体输出条件如下：核心 `commitments.sh` 的角色检查独立于 `.track`/`.fp` 执行，仅在本会话激活过 `/ideo-scrum:master|developer|supporter`（或对应的角色 `Skill`）时输出，遇到 `scrum-kernel`/`sprint-kernel`/`wiki` 或写入 `scrum/` 时绝不输出；伴生 `wiki-trigger.sh`（不维护状态文件）仅在本会话激活过 `ideo-scrum` 角色命令／`Skill`、调用过 `scrum-kernel`/`sprint-kernel`/`wiki` `Skill`，或通过 `Edit`/`Write`/`NotebookEdit` 写过 `<track>/scrum/` 路径时输出。两者在非角色的普通会话中均保持沉默，且都要求技能正文完整，不接受摘要或既往调用记录。[RAW-07#1.2, RAW-12#1.1, RAW-12#1.2, S33]
- 在无头对照运行中，设置 `IDEO_SCRUM_RULES=off`（对新会话与 `--resume` 会话均生效）会抑制 `PostToolUse` 提示，并在 `SessionStart` 发出退出声明（opt-out），不附加任何 L0 软跳过措辞。[RAW-02#1.1, RAW-07#1.2, S29, S33]

## 相关节点

- [[dsh-runtime]]（`architecture/dsh-runtime.md`）—— DSH 开关、分块与预载
- [[five-roles]]（`roles/five-roles.md`）—— 内核加载顺序
- [[terms-and-templates]]（`artifacts/terms-and-templates.md`）—— 纯模板
- [[ideo-discovery-and-prototypes]]（`workflows/ideo-discovery-and-prototypes.md`）—— 42 方法工具箱
- [[commitments-and-dod]]（`artifacts/commitments-and-dod.md`）—— 承诺 hook
- [[stakeholder-review]]（`roles/stakeholder-review.md`）—— `stakeholder.md`
- [[escalation-tiers]]（`roles/escalation-tiers.md`）—— 伴生 `second-opinion` 与 L1/L2/L3 边界
- [[departures]]（`architecture/departures.md`）—— 唯一偏离
