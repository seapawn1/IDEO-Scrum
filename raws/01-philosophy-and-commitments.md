---
id: RAW-01
title: "双插件边界哲学、人类注意力经济学与固定承诺机制"
captured_at: "2026-12-12T11:55:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
status: draft-v1-awaiting-po-review
sources:
  - "Sprint 36 PO 结对定案 (2026-12-12T11:02–11:46+08:00)"
  - "plugins/ideo-scrum/skills/memory/SKILL.md @ 0.8.2 (only-po-human, goal-fixed, po-owns-commitments, commitment-table, stage-gates, rule-labels)"
  - "plugins/ideo-scrum/skills/memory/details/{gates,goal-fixed,names}.md @ 0.8.2"
  - "references/dsh-superagent-prototype-zh/docs/{000-philosophy,002-authorization}.md"
  - "AGENTS.md (全权授予红线)"
supersedes_or_tensions:
  - "废除在主插件 template/*.md 的 HTML 注释与 commands/*.md 的自写段落中夹带个人流派规约的做法；个人方法论思想 100% 迁入 raws/ → ideo-scrum-wiki"
---

# 01 · 双插件边界哲学、人类注意力经济学与固定承诺机制

## 1. PO 核心判断与原话理由

### 1.1 主插件只留原典与纯格式骨架，个人思想全部外置进 Wiki `[PO 已拍板 · 2026-12-12]`
- **核心裁决**：主插件 `ideo-scrum` 必须保持高度纯粹与中立——只提供经检验的公开方法论原典（Stanford d.school、Scrum Guide 2020、SGEP 2026.1）、零备注的纯格式日志模板（只规定章节与表头格式）、原典角色定义入口，以及纯事实提取的承诺注入钩子；凡是我们自己总结的工作习惯、流派取舍、备注说明与多会话编排细则，一律移出主插件，沉淀至 `raws/` 并由 LLM 编译进独立伴生插件 `ideo-scrum-wiki`。
- **PO 原话依据（2026-12-12 11:02–11:35+08:00）**：
  - 关于模板剥离备注：「我们的模板就让它简单一点……你这种备注的字啊，全都删了，并且把它们融入到未来的 Wiki 当中去。这些备注会误导人……出现在这里的话，我们的 Scrum 这个插件就会有了我们的思想了，但是我不想让它有我们的思想，我想让它放在外面去，我想让我自己的思想都在 wiki 里面去……把它的格式写好就完事了，别的啥都不用。」
  - 关于角色命令剥离自写身份与杂项规矩：「因为这些东西都是自己写的呀，自己写的其实会有很多不确定性的东西，所以我就不太想让它放在这个里面……删了之后把这些内容全部总结起来，当作 Wiki 的备料，到时候直接让 LLM 编译到 Wiki 里面去。」
- **机制收益**：
  1. **真开关名副其实**：关闭 `ideo-scrum-wiki` 后，主插件不再通过模板注释或命令夹带私货；
  2. **消除半截备注误导**：防止 AI 建日志时把 `<!-- ... -->` 抄进正式日志充数，或只看半句注释就跳过完整规约；
  3. **高频演进解耦**：个人工作流随时迭代只重编 `ideo-scrum-wiki`，主插件协议长期稳定。

### 1.2 单人与多 AI 协同的注意力经济学（`only-po-human`）`[现行基线 + SuperAgent 对齐]`
- **唯一人类铁律**：整个体系中，**只有 Product Owner 必须由人类担任**，Scrum Master、Product Developer、Supporter 与外部 Stakeholder 均可由 AI 会话担任。
- **注意力是最稀缺资源**：在 `solo + AI` 模式下，瓶颈从来不是 AI 写字或跑命令的体力，而是**唯一人类的注意力、品味判断与最终责任（human-in-the-loop）**。AI 会话负责穷举检索、隔离发散、代码实现、机械校验与日志整理；人类 PO 把带宽集中在四件事上：**定目标与优先级、碰撞具体方案品味、把控关键阶段门（或显式书面放权）、对对外动作与最终价值承担责任**。

### 1.3 承诺固定、计划灵活与机器零推理注入（`goal-fixed`、`commitment-table`、`po-owns-commitments`）`[现行基线 + PO 已拍板]`
- **什么固定，什么可变**：
  - **固定（仅 PO 可改）**：产品陈述（`ProductBacklog.md §1.1`）、`Product Goal`（`ProductBacklog.md §1.2`）、`Definition of Done`（`ProductBacklog.md §1.3` 的 `Outcome Done` 与 `Output Done`，冲刺中途绝不弱化）、以及当期 `Sprint Goal`（`SprintBacklog.md §1.1`）。只有 PO 有权更改承诺，也只有 PO 有权在 Sprint Goal 已无法实现或失去意义时取消 Sprint。
  - **灵活（随认知加深动态调整）**：承诺之下的选目范围（Forecast PBIs）、条目级验收标准（AC）、轻量技术方案（`How`）与实施步骤，均可围绕固定目标在冲刺中协商调整，并在日志第 4 章（`Increment`）记录调整原因。
- **单行承诺表与护栏列硬契约**：
  - `Product`、`Product Goal`、`Sprint Goal` 一律使用单行双列表 `| Commitment | <准确原文，不加粗> |`（中文 `| 承诺 | <原文> |`），全文件唯一，表下补充背景不属于承诺正文；
  - `ProductBacklog.md §1.3` 拆为 `**Outcome Done**`（`| Guardrail | Signal |` / `| 护栏 | 信号 |`）与 `**Output Done**`（`| Guardrail | Standard |` / `| 护栏 | 标准 |`）；
  - 当工作区仅有一个活跃 Sprint 时，双端承诺钩子同步提取 `SprintBacklog.md §1.2` 的 `Risk`（`风险`）列作为非承诺类风险提醒；
  - `IdeoBacklog.md` 不设独立承诺，通过头部 `For:` 挂载并继承所服务日志的承诺。
- **起草任何 Goal 前的原典必读红线**：哪怕只是在聊天窗口里随口提一个 `Product Goal` 或 `Sprint Goal` 候选草稿，起草前也必须先完整读取对应原典与方法文件（`scrum-artifact-product-backlog.md` / `scrum-guide-2020.md` Product Goal 段 / `scrum-artifact-sprint-backlog.md` / `scrum-event-sprint-planning.md` / `end-state-goal.md` / `risk-questions.md`）。目标必须写成**交付后可观察的价值终态**，绝不写成任务清单、功能罗列或空泛口号。

## 2. 机制边界与豁免

### 2.1 PO 书面放权（Written Handover）与 6 条绝对不可移交红线 `[PO 已拍板 + 现行基线]`
- **常规阶段决定可书面移交**：为节省人类注意力，PO 可以显式将特定范围的审阅权乃至阶段门（`Gate`）放行权书面移交给 Scrum Master（原话须带时间与出处记入日志，如第 4 章或门禁行，由 SM 在授权边界内代签并留据，最终责任仍归 PO）。
- **即使 PO 说「全部放权」，仍必须回到 PO 本人的 6 条铁律**：
  1. 修改 `Product` 陈述、`Product Goal`、`Sprint Goal` 或削弱 `Definition of Done`；
  2. 取消当前 Sprint；
  3. 执行 `git push`、打正式发版 `release` 或向外部服务发布内容等不可逆对外动作；
  4. 修改宿主安全权限／设置或仓库顶层 `CLAUDE.md` / `AGENTS.md`（跨会话转达不算直接点头的会话授权，且宿主权限弹窗仍由 PO 亲点）；
  5. 推翻 PO 此前在对话或日志中明确说过的话；
  6. PO 点名要求亲自过目的方案品味或关键交付件。

### 2.2 工作约定的弹性与偏离留痕（`working conventions`、`rule-labels`）`[现行基线待复核]`
- Wiki 中的规约属于实战工作约定而非僵死教条：适用时严格遵守以减少口述成本；当某条约定在具体场景下明显不合脚时，允许有意偏离，但**必须在当期日志（`SprintBacklog.md ## 4. Increment` 或 `IdeoBacklog.md` 对应章）写明实际做法与偏离理由**，严禁静默违约。
- 来源标签区分：无额外标签为经实战确认的作者实践；标 `Supplement（补充）` 为推断待验证项；标 `Decide on the spot（现场决定）` 为不设死规矩、当场决断项。

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 | 状态 |
| --- | --- | --- |
| 主插件剥离全部模板备注与自写角色规约，个人思想全归 `raws/` → `ideo-scrum-wiki` | Sprint 36 PO 结对原话（`2026-12-12T11:02–11:38+08:00`） | **PO 已拍板** |
| 仅 PO 必须为人类，AI 扮演其余角色并守住人类最终问责 | `Memory: only-po-human`、`details/departures.md` #1、SGEP `human in the loop` | 现行定案 |
| 单行 `Commitment` 表、`§1.3` 双层 `Guardrail` 表与单冲刺 `§1.2` `Risk` 钩子自动注入 | `Memory: commitment-table`、`details/goal-fixed.md`、`PBI-113`、`PBI-123` | 现行定案 |
| 起草 Goal 前强制通读原典与 `end-state-goal` / `risk-questions` | `Memory: goal-fixed`、`details/goal-fixed.md`、`sprint-kernel/SKILL.md` | 现行定案 |
| 书面移交可覆盖 `Gate`，但 6 类高敏与价值事项永不移交 | Sprint 36 PO 原话（`2026-12-12T11:11+08:00`）、`details/roles.md`、`AGENTS.md` | **PO 已拍板** |
| 规约允许有意偏离但必须在日志第 4 章／对应章写清原因 | `Memory` 导言、`details/names.md`（`rule-labels`） | 待 PO 复核 |

## 4. 待 PO 深聊拍板焦点

1. **全权放权的 6 条红线**：上面 §2.1 列的 6 条「即使说全部放权也必须回找你」的红线，有没有多了嫌烦、或者漏掉想补的？
2. **`Supplement` / `Decide on the spot` 标签去留**：未来编译成正式 Wiki 后，还需要保留原 `Memory` 里那种 `*Supplement*` 标签吗，还是直接进 Wiki 的都是你认可的规矩、拿不准的根本不写进 Wiki？
