---
name: commitments-and-dod
description: "固定的工件承诺、结果完成与产出完成双重护栏、起草目标前必读规范原文，以及无需推断的 hook 表格契约。"
aliases: ["goal-fixed", "commitment-table", "dod-in-product-log", "commitments hook", "Outcome Done and Output Done", "failure-assumption inversion", "IDEO_SCRUM_COMMITMENTS", "end-state-goal", "risk-questions"]
sources: [RAW-01#1.2, RAW-01#1.3, RAW-03#1.2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-05#1.1, RAW-07#1.2, RAW-11#1.3, RAW-12#1.1, RAW-12#1.2, SG2020, SGEP-2026.1, S28, S29, S30, S32, S33, S34, S35, S37]
updated: "2026-12-24"
---

# 固定承诺、双重 DoD 与承诺提取

每个周期内承诺保持不变，范围、AC 与 `## 3. How` 则可随实情调整；精确的表头驱动双宿主免推断注入。

## 固定承诺与必读规范（`goal-fixed`）

- 每个周期内，`Product`（`§1.1`）、`Product Goal`（`§1.2`）、双重 `DoD`（`§1.3`）与 `Sprint Goal`（`SprintBacklog.md §1.1`）均保持固定（`goal-fixed`）。范围、AC 与 `How` 可以调整，但不得弱化 `Output Done`，也不得在冲刺中途修改 `§1.1`；确需调整时须先收官或取消本冲刺（[[sprint-setup-and-splitting]]）。`end-state-goal.md` 禁止 Developer 或未获授权的 SM 单方面修改目标，获授权的 SM 则享有对等权限（[[delegation-and-authority]]）。[RAW-01#1.2, RAW-01#1.3, RAW-04#1.1, SG2020, SGEP-2026.1, S30]
- `§1.1 Product` 简明写清是什么、给谁用、怎么用（清单附在下方）；`§1.2 Product Goal` 同一时期只保留一个中期目标，必须先有证据再宣告达成或放弃。转向日期与证据记在 `§1.2` 下方，不另设修订表，并在 Review 时修剪（[[product-log]]）。[RAW-01#1.3, RAW-03#1.2, SG2020, SGEP-2026.1, S29]
- 开放式研究先预设目标或问题（[[ideo-discovery-and-prototypes]]），出现反证后再作修订。[RAW-01#1.3, RAW-05#1.1]
- 起草或核查任何承诺前（含上下文压缩后，[[session-handoff]]），须先从磁盘完整读完 `scrum-kernel` 的 `scrum-artifact-*.md`，以及 `sprint-kernel` 的 `end-state-goal.md` 与 `risk-questions.md`；若此前凭摘要起草，须重读后再修订。目标必须陈述可观察的终态（不写 `"whether..."`、选项清单或待办任务），背景说明放在下方。[RAW-01#1.3, RAW-04#1.3, SG2020, SGEP-2026.1, S30, S35, S37]
- 冲刺 `§1.2` 的风险栏（`2–5` 行，琐碎修复可收起或省略）采用失败假设反转（`failure-assumption inversion`）拟定：每行将一个脆弱前提与一个原子化的 `## 5. Test` 验证问题配对（[[independent-test]]，不捆绑提醒事项）；常设底线仍留在 `§1.3`。[RAW-01#1.3, RAW-04#1.1, RAW-04#1.2, S28, S30, S32]

## 双重完成定义（`dod-in-product-log`）

- `ProductBacklog.md §1.3` 保留两张全产品通用的表：衡量价值的结果完成 `Outcome Done`（`Guardrail | Signal`）与衡量质量的产出完成 `Output Done`（`Guardrail | Standard`）。不另设冲刺级 DoD：单条检查写入 PBI 的 AC（[[product-log]]），本期重点底线写入 `§2.2`（[[team-and-refinement]]）。`Outcome Done` 不纳入缺陷、未完成 PBI、角色习惯、被禁用的测试套件或混杂维度；`Output Done` 只覆盖通用质量与密钥卫生，不写入 `AGENTS.md` 或 Git 杂务。[RAW-01#1.3, RAW-03#1.2, RAW-04#1.3, SGEP-2026.1, S29, S30, S34]

## 免推断的表格契约与 hook（`commitment-table`）

- 第 1 章分三层表头：目标用单行、不加粗的 `| Commitment | <text> |`（`| 承诺 | ... |`）；`§1.3` 底线用 `Guardrail | Signal`/`Standard`（`护栏 | 信号`/`标准`）；`§1.2` 押注用 `Risk | Question`（`风险 | 验证问题`），让前提接受检验而非自我辩护。`commitments.sh` 与 `dsh/commitments.js` 保持字节级一致，注入以分号拼接的首列 `10–18` 字符锚点，并附 `<track>/scrum/ProductBacklog.md §1.3` 指针（单根或 `.` 根轨道时为 `scrum/`）；解析时跳过 `<...>` 与纯破折号行，空 DoD 行直接省略。[RAW-01#1.3, RAW-07#1.2, RAW-12#1.2, S29, S30, S33, S34]
- 两个 hook 都只扫描活跃的 `<track>/scrum/ProductBacklog.md` 与 `sprint-*/SprintBacklog.md`，忽略旧归档目录（2026-12-14 前曾读取 `scrum/sprint/`；[[scrum-workspace]]）。`§1.3` 只匹配 `Guardrail`（`护栏`），拒绝旧表头 `Commitment`；仅当 `n_sprints == 1` 时才注入 `Sprint Risks (<id>):`（`本期风险`）。经去首尾空白的 `IDEO_SCRUM_COMMITMENTS=off` 会关闭承诺注入与多轨护栏，但仍保留精简角色提示（提醒核查 `Now`/`Gate`，[[stage-gates]]）。表头切换期间，`main` 保持旧表头，直至原子合并（[[increment-and-handback]]）。[RAW-01#1.3, RAW-04#1.2, RAW-07#1.2, RAW-11#1.3, RAW-12#1.2, S29, S33, S34, S35]
- 解析范围限定在围栏代码块外的第 1 章（`<= ch1Level`，不误读 `####`、一级标题、第 2 章及后续内容或重复的 DoD）。`UserPromptSubmit` 仅在 `.fp` 指纹变化时重新注入（退出码 `0`）；遇到任何内层 `.git`（含 `scrum/.git`、`sprint-*/.git` 与符号链接）立即终止，并拒绝符号链接形式的状态目录。在多产品或非仅根轨道的 Claude Code 仓库中（DSH 暂缓支持），未锁轨的 `SessionStart` 会输出中性的 `path｜Product` 卡片（不含 Goal/DoD；`.ideo-scrum-tracks` 可覆盖默认排除规则，若格式错误或为空则拦截进入 Scrum，绝不回退到单根），并将 `(common_git_dir, product_root, mode)` 原子锁定到 `$CLAUDE_PLUGIN_DATA/ideo-scrum-commitments/*.track`（`/clear` 重置，父会话不弹横幅，轨道缺失时显式报错且绝不回退到根轨道）。[RAW-01#1.3, RAW-07#1.2, RAW-12#1.1, RAW-12#1.2, S28, S29, S33]

## 相关节点

- [[product-log]]（`artifacts/product-log.md`）—— `ProductBacklog.md`
- [[scrum-workspace]]（`artifacts/scrum-workspace.md`）—— `scrum/` 布局
- [[sprint-setup-and-splitting]]（`workflows/sprint-setup-and-splitting.md`）—— 目标转向
- [[delegation-and-authority]]（`roles/delegation-and-authority.md`）—— 目标权限对等
- [[stage-gates]]（`workflows/stage-gates.md`）—— 目标重读
- [[independent-test]]（`workflows/independent-test.md`）—— 三类证据记录
- [[increment-and-handback]]（`workflows/increment-and-handback.md`）—— 切换边界
- [[dual-host-architecture]]（`architecture/dual-host-architecture.md`）—— hooks
