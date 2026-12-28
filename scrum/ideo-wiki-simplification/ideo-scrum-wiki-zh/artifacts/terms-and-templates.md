---
name: terms-and-templates
description: "纯骨架 L0 模板、简洁明了的日志术语、工作约定偏离记录、先落盘再评审的迭代流程，以及冻结原文保护规则。"
aliases: ["pure-skeleton templates", "working-convention deviations", "file-first review", "canonical log names", "three-line live-state header", "Occam's razor conventions", "clean-room method authoring"]
sources: [RAW-01#1.1, RAW-02#1.1, RAW-02#1.2, RAW-03#1.2, RAW-04#1.1, RAW-04#1.3, RAW-05#1.2, RAW-05#1.3, RAW-06#1.1, RAW-06#1.2, RAW-07#1.2, RAW-08#1.1, RAW-08#1.3, RAW-09#1.1, RAW-09#1.3, RAW-10#1.1, RAW-10#1.4, RAW-11#1.1, RAW-12#1.3, SG2020, MiniGuide-2010, Bootleg-2018, S29, S30, S31, S32, S33, S34, S35, S37]
updated: "2026-12-24"
---

# 规范日志术语、纯骨架模板与评审迭代

核心 `ideo-scrum` 的模板是不含注释的纯骨架；本 Wiki 承载工作约定，并在磁盘上以冻结引文的方式迭代。

## 纯骨架模板与规范简称（`canonical log names`）

- 核心模板均不含任何 `<!-- ... -->` 注释（`pure-skeleton templates`；`scrum-board-template.html` 也不含 `wiki` 字样），确保关闭 `ideo-scrum-wiki` 后不泄漏任何规则。这些模板包括：无顶部 `>` 行且 `## 3` 为分块卡片的 `product-backlog-template.md`、`## 3. How` 为两行 `| Done | Slice | Actionable Plan |` 的 `sprint-backlog-template.md`，以及 `ideo-backlog-template.md`。引用时只写裸文件名（[[dual-host-architecture]]）。[RAW-01#1.1, RAW-02#1.1, RAW-03#1.2, RAW-09#1.1, RAW-10#1.1]
- 模板与日志中禁用插件路径、标题锚点哈希（如 `#13-definition-of-done`，在非英文日志中会失效）以及 slug；统一写成 `<track>/scrum/ProductBacklog.md (§1.3)`（单根或 `.` 根轨道时为 `scrum/ProductBacklog.md (§1.3)`）。[RAW-01#1.1, RAW-03#1.2, RAW-07#1.2, RAW-12#1.3, S35]
- 日志采用直白通用的名称，并在当前产品的 `<track>/scrum/` 下解析：`ProductBacklog.md`（*产品日志*，无页头、无阶段门）、`sprint-NN-<suffix>/SprintBacklog.md`（*冲刺日志*，含 `Why`..`Test`）、`ideo-<suffix>/IdeoBacklog.md`（*IDEO 日志*，`2. Define` 含 `2.1 POV` + `2.2 HMW`；`## 3. Ideate` 下、`Gate (Ideate -> <Next mode or Close>)` 之前另有无编号 `### Proposal`，中文日志写作 `### 方案` 或 `### 原型方案`，`board_check` 为向后兼容将其视为可选，[[ideo-discovery-and-prototypes]]）。[RAW-03#1.2, RAW-04#1.1, RAW-05#1.2, RAW-05#1.3, RAW-12#1.3, SG2020]
- `sprint-backlog-template.md` 与 `ideo-backlog-template.md` 均包含五道阶段门（[[stage-gates]]），含 `Gate (Increment -> Test)` 与 `Gate (Prototype -> <Next mode or Close>)`（2026-12-12 前曾为四道门）。[RAW-08#1.1]
- `SprintBacklog.md` 与 `IdeoBacklog.md` 顶部的 `>` 行头最多三行实时状态（`Started:`/`Opened:`、`Now:`、`Waiting for PO:`），不写任何规则（[[session-handoff]]）。[RAW-01#1.1, RAW-04#1.3, S34]
- 区分两种 `Test`：`IdeoBacklog.md ## 5. Test` 是对原型做形成性探索，用于修正 POV，绝不是验收凭证（[[ideo-discovery-and-prototypes]]）；`SprintBacklog.md ## 5. Test` 则用来核验 `Output`/`Outcome Done` 与 `§1.2` 风险（[[independent-test]]）。[RAW-05#1.3, RAW-06#1.1, SG2020, Bootleg-2018]
- 保持技能 frontmatter 可移植：各内核不写死 `model`、`effort` 或 `context: fork`（[[dual-host-architecture]]）。[RAW-02#1.1, RAW-07#1.2, S35]

## 约定、偏离与篇幅控制

- `ideo-scrum-wiki` 由精简的 `SKILL.md` 经 `_index.md` 路由，后者是唯一完整的主题节点目录（不加 `[dev,sm]`/`*Supplement*` 之类标签）。约定贴合场景就照做，不贴合就在 `SprintBacklog.md ## 4. Increment` 或当前活跃的 `IdeoBacklog.md` 中记下偏离。[RAW-01#1.1, RAW-03#1.2, RAW-09#1.3]
- 遵循奥卡姆剃刀原则：省去不言自明的列与基础说明；MIT 方法删减重复表述，保持在 `<= 50` 个 LF 行以内。[RAW-01#1.1, RAW-03#1.2, RAW-04#1.3, S31, S34]
- 控制日志、`SKILL.md`、`_index.md` 与各 Wiki 节点的体积（`<= 6,144 B`，不写超长单行），确保一次 `Read` 即可读完，不撞 `~10 KB` 截断上限。[RAW-01#1.1, RAW-03#1.2, RAW-04#1.3, RAW-09#1.3, RAW-10#1.1, RAW-10#1.4, RAW-11#1.1]

## 先落盘再评审与冻结原文（`file-first review`）

- 草稿先写入工作树文件再评审（`file-first review`，取代把整段正文贴进对话的 `full-text-review`）。细小的对齐问题交给 SM 或子代理核对，把 PO 的评审精力留给整稿与品味判断（[[context-protection]]、[[independent-test]]）。[RAW-02#1.2, RAW-04#1.3, S29, S32]
- PO 原话、已签承诺／Gate 以及规范引文一律逐字保留。编辑 `Use Before`/`Use Notes`/`SKILL.md` 时，d.school 的 `## Cleaned Transcription` 与 SGEP 摘录必须保持 `0 B` 改动。[RAW-01#1.1, RAW-04#1.3, RAW-06#1.2, S37]
- 7 篇净室编写的 MIT 方法（`ideo-kernel` 4 篇、`sprint-kernel` 3 篇）均须包含 `## Method`（`License: MIT`）、中性示例以及 `> Source:`/`> License:`。`## Cleaned Transcription` 只用于 d.school 的 `CC BY-NC-SA` 原文；严禁复制、改写或借用商业书籍的步骤与案例。[RAW-01#1.1, RAW-08#1.3, Bootleg-2018, S30, S31, S35]
- 署名须自足：行内注明具体版本与许可（2010 *Mini-Guide* `CC BY-NC-SA 3.0 Unported`、2018 *Bootleg* `CC BY-NC-SA 4.0`、`MIT`）；文件头的出处说明一跳可达，不设 `> 2` 跳才到达 `ATTRIBUTION.md` 的链接；示例统一用 `UTC`，日志时间用本地时间。[RAW-01#1.1, RAW-02#1.1, MiniGuide-2010, Bootleg-2018, S31, S33]

## 相关节点

- [[dual-host-architecture]]（`architecture/dual-host-architecture.md`）—— 拆分
- [[product-log]]（`artifacts/product-log.md`）—— 产品日志
- [[commitments-and-dod]]（`artifacts/commitments-and-dod.md`）—— 承诺
- [[increment-and-handback]]（`workflows/increment-and-handback.md`）—— 偏离
- [[ideo-discovery-and-prototypes]]（`workflows/ideo-discovery-and-prototypes.md`）—— IDEO 的 `Test`
- [[independent-test]]（`workflows/independent-test.md`）—— 冲刺的 `Test`
