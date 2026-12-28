---
name: independent-test
description: "由非施工方主持的 `## 5. Test`：冻结 `§2.2` 通过线、校准检查脚本，并按三类证据记录完成核验。"
aliases: ["reviewer-required", "tests-criteria-first", "record-the-tests", "check-script-misses", "chapter 5 Test", "isolated runtime probes", "red-light gate self-test", "verification-shrink-not-skip"]
sources: [RAW-02#1.2, RAW-02#2, RAW-04#1.2, RAW-05#1.3, RAW-06#1.1, RAW-06#1.2, RAW-06#2.2, RAW-07#1.1, RAW-07#1.3, RAW-08#1.1, RAW-08#1.4, RAW-08#1.5, SGEP-2026.1, S28, S29, S30, S31, S32, S33, S35, S36, S37]
updated: "2026-12-24"
---

# 独立的 `## 5. Test` 与三类证据记录

`## 5. Test` 将施工者与核验者分离（`reviewer-required`）：Developer 将其留白不写，由 SM 对照冻结的 `§2.2` 通过线，分三类证据完成核验。

## 由非施工方主持（`reviewer-required`）

- 在 `Gate (Increment -> Test)` 开启 `## 5. Test` 之后（[[stage-gates]]、[[increment-and-handback]]），施工者（含 `po-as-developer`）须让 `## 5. Test` 保持原样，不派任何 `Test` 子代理，也绝不自审（[[departures]]）；此处与 IDEO 的 `Test` 模式不同（[[ideo-discovery-and-prototypes]]）。[RAW-04#1.2, RAW-05#1.3, RAW-06#1.1, RAW-07#1.1, RAW-08#1.1, RAW-08#1.4, S35]
- `## 5. Test` 默认由 SM 主持（[[context-protection]]），并综合以下核验手段：承诺核查（非看板 Sprint 跳过 worktree 内 `ScrumBoard.html` 的检查，[[stateless-board]]）、测试套件与校验器子代理、零偏见的 `review` 子代理（覆盖大 diff 以及 SM 改动的 1–2 个文件）、运行时探针，以及两档 Stakeholder 批判性审阅（[[stakeholder-review]]）。其中，纯文档／规则／架构改动由一档只读评审者 `stakeholder` 负责，交互式 UX 改动由二档隔离沙盒动手体验者（`%TEMP%`/`$TMPDIR`/`/tmp`）负责。注意字面满足 AC 不等于自动通过，还需核查 UX、跨文件回归与满意度落差，并逐条记明处置结果（采纳、记为偏离或立为 PBI）。[RAW-02#1.2, RAW-02#2, RAW-04#1.2, RAW-06#1.1, RAW-07#1.3, RAW-08#1.4, RAW-08#1.5, S32]
- 遇到重大改动或 PO 提出要求时，应在确定性检查**之后**、Review 之前，运行跨模型 CLI 评审：对 `origin/main..HEAD` 执行一轮主审，后续复核串行推进。它们充当只读、不驻留守护进程的代码评审者，而非 [[stakeholder-review]]。调用时须确认 `git status` 干净、零残留进程，记录所用模型 ID，并先核实其给出的 `file:line` 线索。[RAW-02#1.2, RAW-06#1.1, RAW-06#2.2, RAW-08#1.4, S28, S33, S36]

## 冻结判据与检查校准（`tests-criteria-first`）

- 在 `## 5. Test` 开启前，先在 `§2.2` 冻结测试方法与通过线（[[team-and-refinement]]）；探针须先在非考卷基线上试跑，跑完后绝不放宽通过线。常规 Sprint 需对受影响面执行确定性检查、校验器、运行时探针与 Stakeholder 审阅。只要 CLI 命令、UI／视图、hook／命令、会话／状态持久化或安装／迁移等交互体验面有改动，就必须至少安排一次二档隔离沙盒动手体验者（`%TEMP%`/`$TMPDIR`/`/tmp`）实跑（[[stakeholder-sandbox]]、[[stakeholder-review]]），纯只读评审绝不能替代；重型整套无头或陌生人回归套件仅在 PO 点名时运行。[RAW-02#1.2, RAW-02#2, RAW-04#1.2, RAW-06#1.1, RAW-08#1.5, S29]
- 检查脚本的严格程度不应超过约定本身，须按根因逐项校准（`check-script-misses`）。改动脚本、解析器或路径逻辑时，应核对测试计数，做一次门禁拦截自测——证明各道门在真实或变异反例上确实会失败，并明写机械检查的盲区（`red-light gate self-test`）。测试还须覆盖多种形态的反例、子文档链接与解析器陷阱（`####`、`**:**`、键名冲突）；宁可缩小样本，也绝不跳过检查（`verification-shrink-not-skip`）。[RAW-06#1.1, RAW-08#1.5, S33, S36, S37]
- 负面测试的提示词不得夹带暗示放行的措辞。遇到超时时，应查看流日志以区分是加载失败还是目录循环（预留约 360–420 秒余量）；若需重跑替换，须保留原始输出，并维持原冻结的 SHA 不变。[RAW-06#1.1, S28]

## 三类证据记录（`record-the-tests`）

- 将产出完成（`Output Done`）、AC 与风险／隔离检查绑定到同一冻结提交 SHA（diff 审计期间 Developer 保持 `0 B` 改动冻结，修复项合并为一次返修提交）。修复后须在新 SHA 上重跑受影响的检查，由 SM 逐行审计 diff，并注明沿用原结论的零差异项。[RAW-06#1.1, SGEP-2026.1, S29, S30, S31, S32, S33, S36]
- 执行 UI、离线 HTML、挂载或压缩检查（`isolated runtime probes`）时，应以宿主日志（`skill-invocation`/`runtime-context`，绝不采信模型自述）或实机 DOM 状态为准（`navigator.onLine === false`、`<details>` 的 `open`、`checkVisibility()`、高度差）。[RAW-02#1.2, RAW-06#1.1, S29, S30, S32]
- 当 UI 命令会绕过目标代码路径时（如 `/compact` 对比 `ToolResultPruner`，[[dsh-runtime]]），需增设一个应当失败的正对照。探针应在私有的无 BOM UTF-8 临时目录／profile 中运行，禁止执行 `dsh plugin add`、禁止回显 `?token=`、也禁止绑定 `main` 的 `cwd` 或全权限；清理删除前务必先解除 junction 链接。[RAW-02#1.2, RAW-06#1.1, S29, S30, S32]
- 原始输出统一存放在仓库外，`## 5. Test` 只写摘要；提到已退役术语时改写转述，并拆分夹具字符串，防止 grep 自查误命中。[RAW-06#1.1, RAW-06#2.2, S29, S30]
- 结果完成（`Outcome Done`，[[commitments-and-dod]]）须与产出完成（`Output Done`）分开记录；长期信号标为 `not yet observed`（尚未观察到），不阻塞 `Test`。[RAW-06#1.1, SGEP-2026.1]
- 逐条凭证据回答 `§1.2` 风险为 `Yes`、`No` 或 `Not yet observed`；强制风险若缺乏证据或结果为 `No`，则拦下 `Gate (Test -> Close)`。[RAW-04#1.2, RAW-06#1.1]
- 所有门禁检查、diff／CLI 评审与 `stakeholder` 批判性审阅，都必须在 PO 于 `Gate (Test -> Close)` 检阅**之前**完成（[[stage-gates]]、[[sprint-close-and-retro]]）。[RAW-02#1.2, RAW-06#1.1, RAW-06#1.2, RAW-08#1.4]

## 相关节点

- [[context-protection]]（`roles/context-protection.md`）—— SM
- [[increment-and-handback]]（`workflows/increment-and-handback.md`）—— 第 4 章
- [[team-and-refinement]]（`workflows/team-and-refinement.md`）—— `§2.2`
- [[stakeholder-review]]（`roles/stakeholder-review.md`）—— 一档角色卡
- [[stakeholder-sandbox]]（`roles/stakeholder-sandbox.md`）—— 二档沙盒实跑
- [[dsh-runtime]]（`architecture/dsh-runtime.md`）—— DSH
- [[sprint-close-and-retro]]（`workflows/sprint-close-and-retro.md`）—— 收官
