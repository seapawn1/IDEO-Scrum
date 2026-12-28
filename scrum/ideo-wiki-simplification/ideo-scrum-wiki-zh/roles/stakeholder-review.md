---
name: stakeholder-review
description: "一档只读 Stakeholder 规则（底层工具权限锁定只读）、`§2.1` 角色卡扮演方式、可见性边界与召唤规则（与 stakeholder-sandbox 配对）。"
aliases: ["stakeholder-table", "role card", "read-only stakeholder", "satisfaction gap review", "role-card visibility boundary", "project stakeholder agents", "stakeholder vs code reviewer", "single-persona stakeholder seat"]
sources: [RAW-02#1.1, RAW-02#1.2, RAW-02#2, RAW-03#1.2, RAW-04#1.1, RAW-06#1.1, RAW-06#1.2, RAW-07#1.2, RAW-12#1.2, RAW-12#1.3, SGEP-2026.1, S28, S29, S30, S31, S33, S34, S35]
updated: "2026-12-26"
---

# Stakeholder 评审、一档只读隔离与角色卡

外部的 Stakeholder 批判意见须由全新子代理给出：它扮演 `<track>/scrum/ProductBacklog.md §2.1`（单根或 `.` 轨道时为 `scrum/`）中的一张角色卡（`role card`），不带施工者偏见，也不改动仓库。Stakeholder 分为两档：本文覆盖的是**一档只读评审者**，交互式 UX 改动所需的**二档隔离沙盒动手体验者**（运行在 `%TEMP%`/`/tmp` 沙盒中）则见 [[stakeholder-sandbox]]。

## 只读隔离与角色卡选择

- **一档只读评审者**：CC 核心 `agents/stakeholder.md`（仅开放 `Read, Grep, Glob, Skill`，禁用 `Write, Edit, NotebookEdit, Bash, Agent`）、DSH 的 `stakeholder`（`write: false, edit: false, maxDepth: 1`，见 [[dsh-runtime]]），以及只读的项目读者卡（`*reader*`），均通过工具权限硬锁为只读、保持 `0 B` 改动。它们依次加载 `ideo-kernel` 与 `scrum-kernel`，用于纯文档、约定、架构、对外分享以及 SGEP 人设评审（[[escalation-tiers]]）。[RAW-02#1.1, RAW-02#2, RAW-07#1.2]
- 外部人设统一维护在 `<track>/scrum/ProductBacklog.md §2.1 Stakeholders` 表中（表头为 `Who | What they want | When to summon`，可选 `Perspective and boundary` 列，即 `stakeholder-table`）；表为空时须先询问 PO（[[product-log]]）。在多轨 CC 会话中，`SubagentStart` 会将锁定轨道的承诺注入 `ideo-scrum:stakeholder` 与从业者角色卡，同时跳过外部顾问与盲测通配符（`first-time-*`、`*stranger*`、`*reader*`，见 `role-card visibility boundary`）；因此，在带承诺的会话里做盲测陌生人／读者评审时，须使用按盲测规则命名的 `.claude/agents/` 角色卡，或在不含 `scrum/` 的纯公开 `%TEMP%`/`/tmp` 副本中运行。每个人设只占一个席位（`single-persona stakeholder seat`），避免固定代理数量膨胀——每次传入一行 `§2.1` 记录（或一张 `.claude/agents/` 角色卡），未点名时须先询问。[RAW-02#2, RAW-03#1.2, RAW-06#1.2, RAW-12#1.2, RAW-12#1.3, SGEP-2026.1, S34]
- 遇到交互式 UX 改动时，派一个无需预配的 `%TEMP%`/`/tmp` 二档沙盒子会话，并带上一张 `§2.1` 角色卡（[[stakeholder-sandbox]]）。如有需要，也可把 PO 点名的 `§2.1` 人设固化为项目根目录下 `kebab-case` 命名的 `.claude/agents/<name>.md` 角色卡，沿用 `§2.1` 原文措辞（`project stakeholder agents`）；但绝不能放进用户全局目录，也不得做成类似 `Supporter` 的写入型角色（[[supporter-relay]]），在 CC 上须由全新子会话加载。[RAW-02#2, RAW-03#1.2, RAW-06#1.1, S30, S34]
- 每张角色卡都通过可见性边界（`role-card visibility boundary`）与按序加载内核来限定范围：从业者（practitioner）可查看完整产品、日志与反馈；首次接触的陌生人（first-time stranger）只能阅读已交付的成品、`README` 及其中链接的公开文档，不得接触任何内部日志、`raws/`、`AGENTS.md`、git 历史或记忆；公开读者（public reader）仅可阅读已发布的作品或指定转交的草稿。[RAW-02#1.1, RAW-02#2, RAW-03#1.2, S28, S33]

## 形成性召唤与正式召唤的边界

- 施工中途，任何角色（包括 Developer）都可以召唤全新的一档 `stakeholder` 获取仅供过程参考的形成性人设反馈（formative，不替代正式验收）。召唤时须明确指定 `§2.1` 角色卡、`Subject matter expert (SME)` 或 `Governance` 身份，免得它停下来反问；遇有未决权衡时，可配合伴生 `second-opinion` 使用（[[escalation-tiers]]）。但到了 `## 5. Test`（[[independent-test]]）与 Sprint Review（[[sprint-close-and-retro]]），只有 PO 或 SM 才能召唤一档或二档 Stakeholder，绝不能由施工者召唤，且提示词中须剔除召唤者自身的倾向（[[context-protection]]）。[RAW-02#1.2, RAW-02#2, RAW-06#1.2, SGEP-2026.1, S30]
- Stakeholder 负责对照自身期望、可见的 AC 与结果完成（`Outcome Done`）信号（[[commitments-and-dod]]）评判交付物，不替代产出完成（`Output Done`）测试套件：应开门见山指出不加粉饰的满意度落差，并揭露自动化脚本无法察觉的真实使用变数（如手写日志、worktree 操作体验）。[RAW-02#1.2, RAW-02#2, RAW-06#1.1, RAW-06#1.2, SGEP-2026.1, S29, S35]
- 按改动涉及的交互面与文档匹配人设与档位。凡交互式或运行时 UX 有改动，召唤从业者并经 [[stakeholder-sandbox]] 走二档沙盒；纯约定类改动走一档；重大重构前须在 `## 3. How` 阶段就召唤从业者，纯内部缺陷修复可跳过。涉及安装、入口、`README`、快速上手或迁移的改动，召唤首次接触的陌生人。对外分享内容召唤一档公开读者。若属一次性需求，先临时内联一张角色卡，待反复使用时再固化为文件。[RAW-02#1.2, RAW-02#2, RAW-03#1.2, RAW-06#1.1, S33]
- Stakeholder 人设应始终运行在原生子代理或会话中，以保留原生技能与可见性边界（`stakeholder vs code reviewer`）；外部跨模型 CLI 评审者仅做纯粹的代码评审，除非 PO 明确要求在一份隔离且仅含公开内容的副本上开展跨模型 UX 评审。[RAW-02#1.2, RAW-02#2, RAW-06#1.1, S33]
- 当 Stakeholder 评审正在进行时，非紧急的 PO 修改应等它在冻结提交上审完后再成批处理，以免行号变动影响对照。合入后才发现的评审缺陷，应登记为 `<track>/scrum/ProductBacklog.md` 中的新 PBI，而非在冲刺之外直接给 `main` 打补丁（[[sprint-setup-and-splitting]]）。[RAW-02#2, RAW-04#1.1, RAW-06#1.1, RAW-06#1.2, RAW-12#1.3, S29, S31]

## 相关节点

- [[stakeholder-sandbox]]（`roles/stakeholder-sandbox.md`）—— 二档沙盒体验者与 4 条红线
- [[five-roles]]（`roles/five-roles.md`）—— 角色入口
- [[escalation-tiers]]（`roles/escalation-tiers.md`）—— L1/L2/L3 升报与伴生 `second-opinion` 边界
- [[context-protection]]（`roles/context-protection.md`）—— 评审分派
- [[product-log]]（`artifacts/product-log.md`）—— `§2.1` 角色卡
- [[independent-test]]（`workflows/independent-test.md`）—— 第 5 章 Test
- [[dsh-runtime]]（`architecture/dsh-runtime.md`）—— DSH 挂载
