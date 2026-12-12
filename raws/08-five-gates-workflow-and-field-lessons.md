---
id: RAW-08
title: "双模板第 5 道 Test 前 Gate、废止禁开 Workflow 错误旧规、冲刺 3 篇 MIT 方法与 11 条跨项目实战原则"
captured_at: "2026-12-12T15:50:00+08:00[Asia/Shanghai]"
participants:
  - "Product Owner"
  - "Sprint 38 Developer & Scrum Master (Claude Code)"
status: immutable-raw
sources:
  - "Sprint 38 PO 当面指令与四项纠偏 (2026-12-12T15:26–15:48+08:00)"
  - "plugins/ideo-scrum/template/{sprint-backlog-template,ideo-backlog-template}.md"
  - "plugins/ideo-scrum/skills/{sprint-kernel,ideo-kernel}/SKILL.md & methods/*.md"
  - "Sprint 37 归档与提交 47c14b4 / 0cc33e2"
  - "跨项目实战复盘通用方法论原则（全脱敏蒸馏）"
supersedes_or_tensions:
  - "覆盖 RAW-01 §2（总览流图 Increment → Test 无门标注）以及 RAW-04 §1.2 与 §2 中『全冲刺 4 道 Gate、Increment 与 Test 之间不设 Gate』：sprint-backlog-template.md 在 ## 4. Increment 末尾正式增设第 5 道 Gate (Increment → Test)，全冲刺统一为 5 道显式 Gate"
  - "覆盖 RAW-05 §1.2 与 §2 中『IDEO 4 道模式 Gate、4. Prototype 与 5. Test 之间不设门』：ideo-backlog-template.md 在 ## 4. Prototype 末尾正式增设第 5 道 Gate (Prototype → <Next mode or Close>)，IDEO 五模式统一为 5 道非线性显式模式 Gate"
  - "废止并覆盖 RAW-02 §1.2 第 34 行『明确任务范围时禁开多视角 Workflow』的错误外推限制：改为按任务复杂度与上下文负载主动编排多智能体 Workflow（大语料扫描、Knowledge Wiki 四阶段编译与增量归并、多维对抗核查主动用 Workflow；仅机械微改免开）"
  - "废止早期 Sprint 31 以会话数（S=1–2、M=3–5、L=>5 会话）折算 PBI Size 的试行口径：Developer 评估 Size 仅反映改动耦合度与验证复杂度，绝不用会话数作单位"
---

# 08 · 双模板第 5 道 `Test` 前 `Gate`、废止禁开 `Workflow` 错误旧规、冲刺 3 篇 MIT 方法与 11 条跨项目实战原则

## 1. PO 核心判断与演进定案

### 1.1 双模板补齐第 5 道 `Test` 前 `Gate`：冲刺 5-Gate 与 IDEO 5-Gate（覆盖 `RAW-04 §1.2` 与 `RAW-05 §1.2` 无门条款）
- **修复双模板缺第 5 道 `Test` 前门禁的结构对称缺陷**（PO `2026-12-12T15:26:19+08:00` 拍板纠偏，正式覆盖 `RAW-04 §1.2` 与 `RAW-05 §1.2` 的旧 4-Gate 无门条款）：
  1. **冲刺日志 5 道显式 `Gate`（`sprint-backlog-template.md`）**：在 `## 4. Increment` 末尾增补 **`Gate (Increment → Test): <Pending, or timestamp — decision>`**，使单期 Sprint 的五章（`1. Why`、`2. What`、`3. How`、`4. Increment`、`5. Test`）每章末尾均由一道显式 `Gate` 收束（依次为 `Gate (Why → What)`、`Gate (What → How)`、`Gate (How → Increment)`、`Gate (Increment → Test)`、`Gate (Test → Close)`，共 **5 道显式冲刺门禁**）。
  2. **IDEO 探索日志 5 道非线性显式模式 `Gate`（`ideo-backlog-template.md`）**：在 `## 4. Prototype` 末尾增补 **`Gate (Prototype → <Next mode or Close>): <Pending, or timestamp — decision>`**，使 `1. Empathize`、`2. Define`、`3. Ideate`、`4. Prototype`、`5. Test` 五个非线性模式每章末尾均具备 `Gate (<Mode> → <Next mode or Close>)`（共 **5 道显式模式门禁**）；`Prototype` 与 `Test` 仍紧密围绕单一变量迭代设计，但模式推进、折返或收口均通过显式模式 `Gate` 留痕。
  3. **签门权限与流畅度丝毫不减**：与其余所有 `Gate` 一致，`Gate (Increment → Test)` 与 `Gate (Prototype → <Next mode or Close>)` 保持角色中立格式——未放权时由人类 PO 明确放行；PO 书面放权给 Scrum Master 后（`master-full-delegate`），Master 拥有 100% 对等权限在核验第 4 章完工状态后直接代签 `Gate (Increment → Test)` 并无缝启动独立 `## 5. Test`；显式开启 `timed-waiting` 时亦支持带默认推荐方案的 5 分钟单发 `CronCreate` 软门禁推进。

### 1.2 废止「派单 brief 默认禁开 `Workflow`」错误惯例，改按任务复杂度主动编排 `Workflow`（覆盖 `RAW-02 §1.2` 该句）
- **溯源纠偏与正式废止**（PO `2026-12-12T15:35–15:38+08:00` 当面质询并下令废止）：`RAW-02 §1.2` 中「明确任务范围时禁开多视角 `Workflow`」并非 PO 原话，而是 Sprint 34 一次 4 项小清理复盘中将「机械微改不必开重型编排」错误外推成一刀切禁令。现正式废止该句错误限制。
- **按任务复杂度与认知尺度使用 `Workflow` 的现行准则**：
  1. **主动启用 `Workflow` 的场景**：凡面对单会话上下文难以一次吃透或易产生同源盲区的工作——包括大范围语料／转录扫描、Knowledge Wiki 四阶段构建与增量归并（`Extract → Resolve → Analyze → Organize`）、跨目录迁移核查、多视角方案评审与对抗式完备性审计（`Completeness Critic` / `Adversarial Verify`）——角色应主动编写确定性 `Workflow` 脚本并行分治与交叉核验；
  2. **分层配模型与内存安全波次**：`Workflow` 各阶段显式按职责分层配置模型与推理强度（宽幅提取／初筛用高性价比快层，冲突裁决、反向对账 `Analyze`、图谱重组 `Organize` 与对抗审查必须用强模型层，绝不用弱裁判），并在内存受限机器上先核空闲内存、按安全并发波次运行且坚持写后读回校验；
  3. **免开 `Workflow` 的边界**：仅在 1–2 文件机械微改、事实一查即明的短问答或纯对话轮次中直接单会话处理；同时 Developer 施工期使用 `Workflow` 仅服务于 `## 3. How` / `## 4. Increment` 构建与自检，绝不越界替代 Master 在 `Gate (Increment → Test)` 之后的正式 `## 5. Test`。

### 1.3 Sprint 37 冲刺内核方法归位（3 篇 MIT 方法入 `sprint-kernel/methods/`）与主插件纯原典尾项校准
- **7 篇作者原创 MIT 方法双核分工定型**（承接 Sprint 37 `0cc33e2`）：
  - `sprint-kernel/methods/` 专收 3 篇冲刺期原创 MIT 方法：`end-state-goal.md`（`Why` 终态价值目标）、`risk-questions.md`（`Why` 失败假设反转风险对）、`sprint-map.md`（`What §2.1` 5–15 步纯目标态体验流程图，零常驻 HMW），每篇控制在 `≤ 50` LF 行、零 `CC BY-NC-SA` 第三方混入；
  - `ideo-kernel/methods/` 承载 42 篇五模式探索方法（38 篇 Stanford d.school *Bootleg* `CC BY-NC-SA 4.0` 方法 + 4 篇作者原创 MIT 方法 `scope-the-challenge.md`、`cross-domain-reference-scan.md`、`independent-solution-sketches.md`、`interaction-storyboard.md`）；`how-might-we-questions.md` 与 `journey-map.md` 留在 `ideo-kernel`（`how-might-we-questions.md` 标 `Sprint Stage: —`，冲刺日志彻底不设常驻 HMW）。
- **主插件 `ideo-kernel/SKILL.md` 自足与零耦合校准**：顶部 `> Source:` / `> License:` 内联写清 *Bootleg* 官方出处与仓库／包根 `ATTRIBUTION.md`；测试证据保留在所服务日志中（不写「在 Sprint Review 归档 IDEO 日志」，契合 `scrum/ideo-<suffix>/` 无归档文件收口）；`IdeoBacklog.md` 明确对应五章显式模式 `Gate`。

### 1.4 Developer 在 `Gate (Increment → Test)` 前硬停手与 Master 多手段独立 `Test` 调度
- **结构化的第 4/5 章硬边界**（强化 `47c14b4` 并在第 5 道 `Gate` 下彻底消除歧义）：
  - Developer（含共享上下文子会话）完成代码／文档构建、清理构建期临时文件、将全部自检输出记入 `## 4. Increment` 并在授权边界内完成本地提交后，**必须在 `Gate (Increment → Test)` 前硬停手**——严格保持 `Gate (Increment → Test)` 待定且 `## 5. Test` 完全留空交回 Master，严禁自行跨门填写 `## 5. Test` 或私派正式验收子代理；
  - `Gate (Increment → Test)` 签署放行后，由非施工方 Scrum Master 接管 `## 5. Test`：为死守自身上下文窗口并获取独立硬证据，按改动性质组合 **① 承诺与流程亲审、② 自动化测试／校验执行子代理、③ 零偏见干净上下文 `review` / 对抗核查子代理（必要时在确定性门禁全绿后叠加跨模型只读无守护进程 CLI Code Reviewer，先核文件行号实证再集中单次修复重验）、④ 浏览器／隔离沙箱／临时 profile 运行态探针、⑤ 只读 `stakeholder` 角色卡外部挑刺**，按冻结 commit SHA 分记 Output Done、Outcome Done 与 `§1.2` 风险回标，停在 `Gate (Test → Close)` 呈 PO 整批审定。

### 1.5 跨项目实战蒸馏的 11 条通用方法论原则（全脱敏）
1. **验收只缩样本范围，不跳真实核验（`verification-shrink-not-skip`）**：算力、内存或时间受限时缩小被测样本切片，绝不跳过真实执行路径或拿静态代码阅读冒充运行证据。
2. **检验闸门须先在真／变异反例亮红灯并明示盲区（`red-light gate self-test`）**：编写或修改 lint／check 脚本时，既不让脚本严于约定本身（防误杀合规产物），也必须通过隔离变异自测证明每项规则在损坏反例上必亮红灯，并明示机械检查覆盖不到的语义盲区。
3. **先在非考试集／基线样本预演校准，再冻结进正式验收**：探针、迁移脚本与评测判据先在基线或非正式样本上试跑排错；`§2.2` 通过线一旦过 `Gate (What → How)` 冻结，严禁事后弱化标准凑通过。
4. **字面 AC 全过不等于自动绿灯**：逐项满足字面验收条件只是底线，审阅仍须核查端到端使用顺手度、跨文件一致性回归与 `stakeholder` 视角满意度落差。
5. **重定义「证明语义或价值边界」的技术路线先过 PO 检查点**：常规工程实现由 Developer 自主定夺，但凡某条技术路线会改变「什么算验证通过、什么算质量达标或用户可感知行为边界」，定案前必须先向 PO（或获权 Master）亮明取舍确认。
6. **严禁用会话数充当 PBI `Size` 单位（`complexity-based PBI sizing`）**：Developer 评估 `Size`（`S` / `M` / `L`）仅衡量架构耦合度、改动波及面与验证复杂度，正式废除早期按「1–2 / 3–5 / >5 个会话」折算 `Size` 的试行口径。
7. **写产品日志先听 PO 原意、先查仓内事实（`listen-first product log`）**：起草或修订 `ProductBacklog.md` 前先倾听 PO 对痛点与产品定位的原始表达，并用 Git 历史查清既有条目来源与现成能力，再把真待定问题附默认建议一次性请 PO 拍板。
8. **`scrum/` 日志提交与产品交付物提交分离（`separate log and product commits`）**：规划／交接日志提交与代码／技能／文档交付物提交分开落盘，保证提交历史与增量 `diff` 审阅干净可追溯。
9. **AI 守原则独立核验、第一句直说反驳（`candor-over-sycophancy`）**：面对带确认倾向的提问或含事实／架构缺陷的前提，先独立核实代码与证据；前提有误或方案次优时第一句直接指明问题与权衡，绝不顺杆迎合。
10. **定向 `/compact` 保留重点、不打扰在忙会话、合并人工确认点**：深度会话优先说明保留重点做定向 `/compact`（压缩恢复后必重读磁盘原件）而非草率换会话丢上下文；严禁向处于 `working` 或正与 PO 结对的兄弟会话发催促 ping；人工确认项合并成单轮带推荐默认值的清单减少打断。
11. **按任务复杂度分层启用 `Workflow`**：大语料提取、知识维基构建与增量编译、多维对抗审查主动用多阶段 `Workflow` 编排，机械微改单会话直改。

## 2. 校准后的 5-Gate 单期 Sprint 与 5-Gate IDEO 流转图

```mermaid
flowchart TD
    WHY["1. Why：§1.1 Sprint Goal + §1.2 Risk | Question"] --> G1{"Gate (Why → What)"}
    G1 -- "SM 拉齐团队会话与隔离 worktrees" --> WHAT["2. What：按需 §2.1 纯体验 Map + §2.2 自由精化"]
    WHAT --> G2{"Gate (What → How)"}
    G2 --> HOW["3. How：轻量涌现方案（多路线取舍时拉 Ideate）"]
    HOW --> G3{"Gate (How → Increment)<br/>内联写明 git 与动作授权边界"}
    G3 --> INC["4. Increment：施工、自检留第 4 章、Dev 硬停手"]
    INC --> G4{"Gate (Increment → Test)<br/>PO / 获权 SM / 限时等待放行"}
    G4 --> TEST["5. Test：SM 多手段独立核验与三账留证"]
    TEST --> G5{"Gate (Test → Close)"}
    G5 --> CLOSE["收官：Review 归档 scrum/sprint/ + Retro 单条记忆 + 单提交 ff 合入与附注 Tag"]
```

```mermaid
flowchart TD
    EMP["1. Empathize"] --> IG1{"Gate (Empathize → {Next mode or Close})"}
    IG1 --> DEF["2. Define：§2.1 双轨 POV + §2.2 HMW"]
    DEF --> IG2{"Gate (Define → {Next mode or Close})"}
    IG2 --> IDE["3. Ideate：空白子代理发散 + 品味碰撞（不诱导投票）"]
    IDE --> IG3{"Gate (Ideate → {Next mode or Close})"}
    IG3 --> PRO["4. Prototype：一次性单变量粗糙原型（禁入 Increment）"]
    PRO --> IG4{"Gate (Prototype → {Next mode or Close})"}
    IG4 --> TST["5. Test：真实参与者行为验证（可折返任一模式）"]
    TST --> IG5{"Gate (Test → {Next mode or Close})"}
    IG5 -- "收口（落地或放弃）" --> ICLOSE["Review 回写日志（0 IDEO 归档档）+ Retro 进记忆 + 整夹删净（不打 Tag）"]
```
