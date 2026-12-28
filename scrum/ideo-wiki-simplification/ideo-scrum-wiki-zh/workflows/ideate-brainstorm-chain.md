---
name: ideate-brainstorm-chain
description: "先头脑风暴再收敛的 `Ideate` 工作流：外层品味碰撞、仅携带纯问题框架且串联三个方法的隔离子代理、三种筛选视角分散配给，以及 `### Proposal` 收敛。"
aliases: ["brainstorm-first Ideate", "three-lens brainstorm staggering", "pure problem frame brief", "Ideate 3-method subagent chain"]
sources: [RAW-04#1.3, RAW-05#1.1, RAW-05#1.2, RAW-05#1.3, MiniGuide-2010, Bootleg-2018, S31, S35]
updated: "2026-12-24"
---

# 先发散后收敛的 `Ideate` 流程链与三视角隔离子代理

无论 `Ideate` 是在 `<track>/scrum/ideo-<suffix>/IdeoBacklog.md`（`## 3. Ideate`）中独立运行，还是按需引入 `SprintBacklog.md ## 3. How`，构思阶段都不得跳过 d.school 头脑风暴发散而直接画收敛方案草图（五模式分诊、`### Proposal`、原型与收官见 [[ideo-discovery-and-prototypes]]）。

```mermaid
flowchart TD
    OUTER["外层 PO/SM 头脑风暴 + 跨域扫描<br/>（碰撞 PO 品味基线；0 候选池/摘要下传）"] --> BRIEF["纯问题框架简报：<br/>POV + HMW + Guidelines + 品味 + 宿主边界"]
    BRIEF --> L1["子代理 A：头脑风暴（12-15）→ 理性选择 → 草图"]
    BRIEF --> L2["子代理 B：头脑风暴（12-15）→ 最可能带来惊喜 → 草图"]
    BRIEF --> L3["子代理 C：头脑风暴（12-15）→ 孤注一掷（+ 可选自由通道）→ 草图"]
    L1 & L2 & L3 --> BODY["## 3. Ideate 正文：精炼要点、提炼后的选项对比与品味碰撞"]
    BODY --> PROP["### Proposal：定案方向（或 2-3 个 Prototype-to-Decide 候选）"]
```

## 外层品味碰撞头脑风暴与先例扫描

- 在 PO/SM 所在的外部主线程开启 `Ideate`，按需调用 `brainstorming.md`，以暴露隐藏假设并尽早锁定 PO 的品味基线。可配合基于真实故事的 `cross-domain-reference-scan.md`，将 3–5 个具体先例拆解为 `Borrow`/`Leave behind` 机制卡；但此法绝不能替代用户共情（区别于 `analogous-empathy.md`）。[RAW-04#1.3, RAW-05#1.1, RAW-05#1.3, Bootleg-2018, S31]
- 外层头脑风暴与先例扫描须与子代理提示词严格隔离：绝不把 Master 预筛过的点子池、先例摘要或原始先例卡喂给提案子代理，确保每个子代理 100% 只看到纯问题框架。针对单一机制的定向实验，须等各路独立提案返回*之后*再单独开展。[RAW-04#1.3, RAW-05#1.3, Bootleg-2018, S31, S35]

## 隔离子代理、三视角分散筛选与 `### Proposal` 分工

- 派发上下文干净的全新子代理（绝不使用对话分叉 fork），提示词中**只**放纯问题框架：`POV + HMW + Design Guidelines + confirmed PO taste baselines + objective host physical bounds`（即 POV、HMW、设计准则、已确认的 PO 品味基线与客观宿主物理边界）。须明确禁止其阅读或抄写当前仓库的实现源码，以免旧代码锚定发散方向；同时说明宿主自动挂载的 `AGENTS.md`/`CLAUDE.md` 仅作为外层环境背景，不用于收窄设计空间。[RAW-04#1.3, RAW-05#1.3, Bootleg-2018, S31, S35]
- 每个隔离子代理在各自干净的上下文中，依次走完原生 `ideo-kernel` 的三步方法链：(1) `brainstorming.md`——围绕真正不同的机制生成 `12–15` 条不加评判的点子；(2) `brainstorm-selection.md`——挑出种子方向并快速推演出 `2–3` 个结构变体，避免滑向平庸安全的折中方案；(3) `independent-solution-sketches.md`——产出一张无需前置上下文即可看懂的提案卡（含三步走查、真实 UI/CLI 文案、关键权衡与未决风险），并随卡附上内部头脑风暴清单与筛选理由。[RAW-05#1.3, Bootleg-2018, S35]
- 若多个子代理运行在**同一模型**上，须将 `brainstorm-selection.md` 中的三条 Bootleg 经典筛选视角分散配给各通道——通道 A：`Rational choice`（理性选择），通道 B：`Most likely to delight`（最可能带来惊喜），通道 C：`Long shot`（孤注一掷），并可选另加一条不受限的高推理对照通道——以免同源权重收敛到如出一辙的安全折中。落盘 `IdeoBacklog.md` 时，精炼的外层头脑风暴要点、提炼后的竞争方案对比（切忌将约 45 条原始子代理点子整段贴入日志）以及无诱导的 PO 品味碰撞记录，应**直接写在 `## 3. Ideate` 下（`### Proposal` 之上）**；而最终推进到 `Prototype` 或 `Close` 的**定案／选定方案**（跑 `prototype-to-decide.md` 时为 `2–3` 个入围候选）则写入**无编号的 `### Proposal`**（兼容 `### 方案` / `### 原型方案`，或写进 `SprintBacklog.md ## 3. How`；不采用圆点投票，2026-12-12 前曾写作 `"never vote"`）。[RAW-04#1.3, RAW-05#1.2, RAW-05#1.3, MiniGuide-2010, Bootleg-2018, S31, S35]

## 相关节点

- [[ideo-discovery-and-prototypes]]（`workflows/ideo-discovery-and-prototypes.md`）—— `IdeoBacklog.md`、`### Proposal`、原型与收官
- [[lightweight-how-and-build]]（`workflows/lightweight-how-and-build.md`）—— 将 `Ideate` 引入 `## 3. How`
- [[terms-and-templates]]（`artifacts/terms-and-templates.md`）—— 净室 `<= 50` 行 MIT 方法与纯模板
- [[context-protection]]（`roles/context-protection.md`）—— SM 上下文保护与干净的子代理简报
