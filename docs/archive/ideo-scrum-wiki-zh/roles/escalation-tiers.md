---
name: escalation-tiers
description: "按 PO 意图划分的 L1/L2/L3 决策与升报分档、沉默绝不授权 L3 的红线、伴生 second-opinion 的中立路由，以及形成性参考边界。"
aliases: ["L1 L2 L3 escalation", "no silence L3 approval", "neutral second-opinion brief", "decision intent classification", "formative second opinion"]
sources: [RAW-01#1.2, RAW-02#1.1, RAW-02#1.2, RAW-02#2, RAW-06#1.1, RAW-06#2.2, SG2020, SGEP-2026.1, S33, S36]
updated: "2026-12-26"
---

# L1 / L2 / L3 决策升报分档与中立反对视角

在真人承担价值问责的前提下，SM 与 Developer 按 PO 意图将不确定的高风险权衡划入 L1/L2/L3 三档，借助伴生 `second-opinion`（`advisor`）或一档 `stakeholder` 获取不带倾向的独立反对意见，同时严守每一条 L3 红线、绝不越界拍板。

```mermaid
flowchart TD
    DEC["不确定的高风险权衡"] --> TIER{"L1 / L2 / L3（按 PO 意图）"}
    TIER -- "L1：PO 在场（未放权）" --> ASK["直接问 PO"]
    TIER -- "L2：PO 不在 + 已放权（不涉 L3）" --> SO2["中立的 second-opinion advisor（或一档 stakeholder）"]
    SO2 --> L2ACT["通知 PO；未及时回复 → SM 拍板并记入第 4 章"]
    TIER -- "L3：对外、目标、PO 品味/否决、转向" --> SO3["独立反对视角：利弊 + 推荐"]
    SO3 --> STOP["Waiting for PO 停手等待（沉默 ≠ L3 放行）"]
```

## L1 / L2 / L3 决策与升报分档

- 判断 PO 先前的表态时，应依据决策意图而非口头或书面形式，明确区分「探索性的偏好」与「正式的 PO 裁定、已定的品味承诺或否决」（`decision intent classification`）。[RAW-01#1.2, SG2020]
- **L1（PO 在场，未放权）**：直接将选项呈给真人 PO，切勿自行发起 `second-opinion` 调用来绕过 PO（[[delegation-and-authority]]）。[RAW-01#1.2, SG2020]
- **L2（PO 不在场且有书面放权；位于授权范围内且不触及 L3）**：遇到已签 [[delegation-and-authority]] 授权范围内的不确定权衡（含新证据与 PO 探索性偏好相冲突的情况），先直接或经 [[supporter-relay]] 通知 PO，再获取一份不带倾向的独立反对意见。获取方式有二：一是通过伴生 `second-opinion` 以最高推理强度派出只读 `advisor`（PO 不在场时，书面的 L2 放权即构成有效的明确授权）；二是召唤一档 `stakeholder` 并明确指定 `§2.1`/SGEP 人设（[[stakeholder-review]]）。若未及时收到 PO 回复，由 SM 拍板决定，并在 `SprintBacklog.md ## 4. Increment`（或当前 `IdeoBacklog.md`）记录反证及采纳或拒绝的理由。[RAW-01#1.2, RAW-02#1.2]
- **L3（必须停步升报——优先级永远高于「避免僵局」）**：即使处于全权放权或 [[timed-waiting]] 之下，凡涉及以下事项且未在书面授权中逐项豁免，都必须先整理出不带倾向的利弊分析与推荐意见，标记为 `Waiting for PO`，然后立即停手等待——对外或不可逆操作（`outward-needs-po`：`git push`、公开发版、删除未合入的工作、对外写入）、修改 `Product`/`Product Goal`、推翻 PO 明确的品味裁定或否决，以及重大方向转向。**沉默或超时绝不授权 L3**（`no silence L3 approval`）。[RAW-01#1.2, RAW-06#2.2, SG2020]

## 伴生 `second-opinion` 入口与形成性参考边界

- 伴生插件 `ideo-scrum-wiki` 内置了按需调用的 `second-opinion` 技能（`skills/second-opinion/SKILL.md`）与底层工具权限硬锁只读的 `advisor`（`agents/advisor.md`）。在 CC 上它以 `model: inherit` + `effort: max` 注册为 `ideo-scrum-wiki:advisor`，在 DSH 上则按 [[dsh-runtime]] 以动态只读的 `advisor` preset／工具挂载。当 `ideo-scrum-wiki` 或 `Config.rules` 设为 `"off"` 时，二者会一并卸载、零残留（[[dual-host-architecture]]；2026-12-26 前曾复用 `ideo-scrum:stakeholder` 作为唯一的 `second-opinion` 执行角色）。[RAW-02#1.1, RAW-02#1.2]
- 派出之前，须剥离先前对话中的争论、己方草稿、带倾向的措辞与预设答案（`neutral second-opinion brief`），只传入中立的待决问题、硬约束与干净的一手材料（磁盘上的绝对路径，或剥离倾向后的内联事实）。默认请求宿主可用的最高推理档位与 `max` 思考强度；若宿主模型别名存在限制须提前说明，遇到不支持的模型或强度时如实停下、绝不悄悄回退，并经 `model-alias readback` 核实运行时实际使用的模型（[[context-protection]]）。[RAW-02#1.2, S33, S36]
- Developer 或 SM 可以在 `## 3. How` 或 `## 4. Increment` 阶段显式调用不带倾向的 `second-opinion`（`advisor`）或一档 `stakeholder`（指定 `Subject matter expert (SME)`、`Governance` 或 `§2.1` 角色卡，见 [[stakeholder-review]]）。此类调用严格限于按需的过程参考（`formative second opinion`，与 `second-opinion` 禁止在常规聊天中主动触发的规定一致）：绝不能替代由非施工方主持的 `## 5. Test` 正式验收（`reviewer-required`，见 [[independent-test]]），也不能单方面修改范围、AC、用户可见的品味或跨角色规则——这类变更仍须交由 SM 或 PO 决定（[[five-roles]]）。[RAW-02#2, RAW-06#1.1, SGEP-2026.1]

## 相关节点

- [[delegation-and-authority]]（`roles/delegation-and-authority.md`）—— 100% 上限与放权
- [[timed-waiting]]（`workflows/timed-waiting.md`）—— 5 分钟熔断
- [[stakeholder-review]]（`roles/stakeholder-review.md`）—— 一档 `stakeholder` 与 `§2.1` 角色卡
- [[context-protection]]（`roles/context-protection.md`）—— SM 分派与 `model-alias readback`
- [[dual-host-architecture]]（`architecture/dual-host-architecture.md`）—— 伴生开关
- [[dsh-runtime]]（`architecture/dsh-runtime.md`）—— DSH 动态 `advisor` 挂载
- [[independent-test]]（`workflows/independent-test.md`）—— 非施工方 `## 5. Test`
- [[five-roles]]（`roles/five-roles.md`）—— 角色入口与 Developer 边界
