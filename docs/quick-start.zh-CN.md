# 快速上手

本指南带你从装好 IDEO-Scrum 插件走到第一个冲刺收官。你在 Claude Code 或 DeepSeek Harness（DSH）里担任 Product Owner，Scrum Master 在旁协助。插件术语见[词汇表](glossary.md)。

## 开始之前

- 安装唯一的 `ideo-scrum` 插件（见 [README](../README.zh-CN.md#安装)。
- 使用 Git 仓库，以便从提交历史回溯冲刺并检查编号不重用。如尚未初始化，可让 Scrum Master 运行 `git init`。

## 1. 叫出 Scrum Master

在 Claude Code 中：

```text
/ideo-scrum:master
```

在 DSH Standard 会话中：

```text
/master
```

说说你在做什么。角色会加载共用的 IDEO 与 Scrum 内核；需要时再加载 Sprint 指引。产品价值与方向由你决定。Stakeholder 可以使用宿主提供的工具做外部评估，但不会接管实现工作或 Product Owner 的决策。

## 2. 写产品日志

Scrum Master 和你一起写 `scrum/ProductBacklog.md`：产品、Product Goal、完成的定义和初始条目。承诺表逐字记录产品陈述与目标。若还说不清这些内容，先用 IDEO Empathize 与 Define 探索，再作承诺。

## 3. 开一个冲刺

请 Scrum Master 开一个冲刺并开始 Why。冲刺对应一条分支和一个文件夹，例如 `scrum/sprint-01-<名字>/`，依次经过六个章节与五道阶段门：

| 阶段 | 工作 | 阶段门 |
| --- | --- | --- |
| Why | 定下 Sprint Goal 与风险问题 | — |
| Refinement | 选定并精化条目、验收标准、规模与测试门槛 | `Refinement → What` |
| What | 画目标体验并在有不确定性时写中立 HMW（清晰小改可跳过） | `What → How` |
| How | 拟定轻量方案（不确定条目先发散再收敛） | `How → Increment` |
| Increment | 构建并记录开发者自检 | `Increment → Test` |
| Test | 独立核验增量 | `Test → Close` |

每道阶段门都是极简复选框（`- [ ] Gate (...)` → `- [x] Gate (...)`），需要你或获你授权的 Master 明确放行。认可 How 方案本身不等于授权施工：勾选 `Gate (How → Increment)` 即默认授权本地提交范围（如需推送或开 PR 等更大 Git 范围，须另行明确授权并按需加简短备注）。

## 4. 施工与测试

Developer 构建增量，并在 `## Increment` 记录自检。Developer 在 `Gate (Increment → Test)` 前停手；该门开放前，`## Test` 保持空白，之后交给独立测试。测试方法与通过标准在 `Refinement` 阶段冻结。施工者不审自己的正式 Test。

## 5. 收官

Test 通过并签署 `Gate (Test → Close)` 后，Review 删除活跃冲刺夹、更新产品日志，并把长期规格归入 `docs/`。Retro 将可复用经验写入项目记忆。冲刺历史留在 Git。推送与公开发版都需要明确授权。

## 迷路了怎么办

- 想知道进展时，问 Scrum Master；它会读取冲刺日志的 `Now` 和 `Waiting for PO`。
- 用本地 `scrum-board-server.py` 打开看板，或请 Scrum Master 写出离线快照。
- 研究用户需要或尚未解决的方案选择时，请求合适的 IDEO 模式，或用插件模板新建 IDEO 日志。
- 在任意节点（Refinement、风险核查、关键方案取舍或 Review）需要外部视角时，可给 `stakeholder` Agent 一张产品日志中的角色卡，或按当下问题指定一个具体身份。Stakeholder 按该视角评估，不接管实现工作或 Product Owner 的决策。
