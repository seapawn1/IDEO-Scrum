---
name: stage-gates
description: "五道显式 Sprint 阶段门、五道 IDEO 模式门、目标重读检查、行内 git 边界，以及设门把关的 Increment 至 Test 职责交接。"
aliases: ["Gate", "read-the-goal", "git scope at gate", "stage transition permission", "canonical event full read", "gate scope upgrade", "planning-only zero source diff", "role-neutral gate format"]
sources: [RAW-01#1.2, RAW-01#1.3, RAW-02#1.3, RAW-02#1.4, RAW-04#1.2, RAW-05#1.2, RAW-06#1.1, RAW-07#1.1, RAW-08#1.1, RAW-08#1.4, RAW-12#1.3, SGEP-2026.1, S30, S31, S34, S35, S36, S37]
updated: "2026-12-24"
---

# 阶段门与职责交接

显式的 `Gate` 行既为真人 PO 提供清晰的节奏检查点，又不削弱 Developer 的自主权。

```mermaid
flowchart TD
    WHY["1. Why：目标与风险"] --> G1{"Gate (Why -> What)"}
    G1 -- "SM 拉起团队与 worktree" --> WHAT["2. What：冲刺地图与精化"]
    WHAT --> G2{"Gate (What -> How)"}
    G2 --> HOW["3. How：轻量计划"]
    HOW --> G3{"Gate (How -> Increment)<br/>锁定行内 git 范围"}
    G3 --> INC["4. Increment：施工、第 4 章与 Developer 停步待签"]
    INC --> G4{"Gate (Increment -> Test)<br/>PO / 获授权 SM / timed-waiting"}
    G4 --> TEST["5. Test：独立核验"]
    TEST --> G5{"Gate (Test -> Close)"}
    G5 --> CLOSE["收官：Review、Retro 与合入 main"]
```

## 签署权限与目标重读（`read-the-goal`）

- 每道 `Gate` 获批前都必须停在 `Waiting for PO`：仅认可草稿绝不算过门。同级会话发来的通知，只触发 SM 回到磁盘核查状态；若无 PO 直接批准，也没有带日期的 `PO (via Supporter)` 原话转达（[[supporter-relay]]），这类通知绝不能用来代签未获授权的阶段门、合入或发布。`Gate` 行保持角色中立（`role-neutral gate format`），因为获授权的 SM（[[delegation-and-authority]]）与 5 分钟的 [[timed-waiting]] 都享有对等的签署权。[RAW-01#1.2, RAW-02#1.4, RAW-04#1.2, RAW-07#1.1, S35, S36]
- 签署任何 Sprint `Gate` 前，都要先重读 `SprintBacklog.md §1.1` 中的 `Sprint Goal` 表格原文（`read-the-goal`，见 [[commitments-and-dod]]），但不要把 `§1.1` 内容抄进 Gate 行；流程一旦回退，下游的已授权限随之失效。[RAW-04#1.2, S35]
- 进入或推进任一 Sprint 阶段或 Scrum 事件前，先完整通读 `sprint-kernel` 的 `events/` 与 `scrum-kernel` 的 `references/` 中对应的规范原文（`canonical event full read`），不能只看 `SKILL.md` 里的表格（[[commitments-and-dod]]）。[RAW-01#1.3, SGEP-2026.1, S35]

## 五道显式的 Sprint 阶段门

- `Gate (Why -> What)` 在确立可观察的 `§1.1 Sprint Goal` 以及 2–5 条可核查的 `§1.2 Risk & Fear Questions` 后，为 `## 1. Why` 收口；此门一签，SM 随即拉起团队会话与 worktree（[[team-and-refinement]]）。[RAW-04#1.2]
- `Gate (What -> How)` 在范围明确，且 `Test` 方法与通过线已于 `§2.2` 冻结后，为 `## 2. What` 收口（[[independent-test]]）。[RAW-04#1.2, RAW-06#1.1]
- 整个 `## 3. How` 期间，只允许编辑 `<track>/scrum/sprint-NN-<suffix>/SprintBacklog.md`（单根或 `.` 轨道下为 `scrum/...`），严守源码零改动（`planning-only zero source diff`）。在 `Gate (How -> Increment)` 签署前，源码、测试、配置、`<track>/scrum/ProductBacklog.md`（[[product-log]]）以及所有兄弟轨道的 `scrum/` 均须保持 `0 B` 差异，且不得产生产品提交、升版本号、`merge`、`tag` 或 `push`。[RAW-04#1.2, RAW-12#1.3, S30, S31, S34, S37]
- `Gate (How -> Increment)` 为 `## 3. How` 收口（2026-12-12 前曾为不可授权的 `Go-ahead:`），并当场锁定行内 Git／动作边界与并行排除项。在 `po-as-developer` 模式下（[[five-roles]]），PO 可在当前窗口内直接放行并同步给 SM。若冲刺中途扩大范围（`gate scope upgrade`），须原样保留最初的 Gate 行，另起一行追加带日期的升级说明。[RAW-02#1.3, RAW-04#1.2, S31, S36]
- `Gate (Increment -> Test)` 为 `## 4. Increment` 收口（2026-12-12 前曾只有四道门，Test 前不设门）。Developer 必须在此停步，让该门保持待签、`## 5. Test` 保持空白（[[increment-and-handback]]）；随后由 PO、获授权的 SM（`master-full-delegate`，见 [[delegation-and-authority]]）或主动开启的 [[timed-waiting]] 签署，方才开启 `## 5. Test`（[[independent-test]]）。[RAW-04#1.2, RAW-08#1.1, RAW-08#1.4]
- `Gate (Test -> Close)` 凭独立核验的证据为 `## 5. Test` 收口，决定进入 Review、Retro 与收官（[[sprint-close-and-retro]]），或是退回返修。[RAW-04#1.2, RAW-06#1.1]

## 五道非线性的 IDEO 模式门

- 在 `<track>/scrum/ideo-<suffix>/IdeoBacklog.md` 中（[[ideo-discovery-and-prototypes]]），五模式（`Empathize`、`Define`、`Ideate`、`Prototype`、`Test`）各以 `Gate (<Mode> -> <Next mode or Close>)` 收尾；其中补入了 `Gate (Prototype -> <Next mode or Close>)`（2026-12-12 前曾只有四道模式门，`4. Prototype <-> 5. Test` 之间不设门）。获授权的 SM 或 [[timed-waiting]] 享有对等签署权，同时允许 `Prototype` 与 `Test` 围绕单一变量快速迭代。[RAW-05#1.2, RAW-08#1.1, RAW-12#1.3]

## 相关节点

- [[delegation-and-authority]]（`roles/delegation-and-authority.md`）—— 获授权的 SM 权限
- [[supporter-relay]]（`roles/supporter-relay.md`）—— PO 原话转达
- [[timed-waiting]]（`workflows/timed-waiting.md`）—— 5 分钟软门兜底
- [[team-and-refinement]]（`workflows/team-and-refinement.md`）—— `What` 之前拉起团队
- [[increment-and-handback]]（`workflows/increment-and-handback.md`）—— 第 4 章停步待签
- [[independent-test]]（`workflows/independent-test.md`）—— 第 5 章独立核验
- [[five-roles]]（`roles/five-roles.md`）—— `po-as-developer` 签署
