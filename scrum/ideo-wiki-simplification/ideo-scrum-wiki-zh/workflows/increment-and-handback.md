---
name: increment-and-handback
description: "限定边界的 `## 4. Increment` 施工、Git 逐文件暂存与越界退回、在 `Gate (Increment -> Test)` 前停步留白第 5 章，以及不触动第 5 章的有界返修。"
aliases: ["handback out-of-scope", "stop before chapter 5", "per-file git staging", "separate log and product commits", "bounded Test remediation"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-02#1.1, RAW-02#1.2, RAW-02#1.3, RAW-02#2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-04#2, RAW-05#1.1, RAW-05#1.3, RAW-06#1.1, RAW-08#1.1, RAW-08#1.4, RAW-08#1.5, S29, S30, S31, S32, S33, S34, S35]
updated: "2026-12-24"
---

# 有界的 `## 4. Increment` 施工、越界退回与 `Test` 前停步待签

`Gate (How -> Increment)` 签署后（[[lightweight-how-and-build]]），Developer 须严格在 worktree 与 Git 边界内施工，发现越界事项就退回给 SM／PO，并在 `Gate (Increment -> Test)` 之前停步待签，绝不触碰 `## 5. Test`。

## 有界施工与越界退回（`handback out-of-scope`）

- 每轮施工落盘任何字节前，必须先做预检：确认所需工具已挂载（遇到 `TOOL_UNMOUNTED` 即停），并核实 worktree 的 `cwd`、分支与 `HEAD`（同时先把本地 `main` fast-forward 到最新）。若发现不匹配（仅在获 SM 授权并重新核验后才允许 `change_directory`）或发生偏离（严禁改动 `main`，也不得读取宿主主目录），必须保持 `0 B` 差异并立即停手。[RAW-02#1.1, RAW-02#1.3, RAW-02#2, S31, S32, S33]
- 严守 `§2.2` 范围、`Gate (How -> Increment)` 锁定的 Git 边界（[[stage-gates]]）以及 [[sprint-setup-and-splitting]] 的共享文件屏障（先合入 `main`，再按 ID 或标题重新定位目标）。暂存时须按路径逐文件执行（`per-file git staging`，即 `git add <file>`，绝不加入 `ScrumBoard.html`），且施工中途不得拉起任何核验子代理（[[context-protection]]）。[RAW-02#1.2, RAW-02#2, RAW-04#1.1, RAW-04#1.2, S29, S30, S31]
- 在 `Sprint Goal` 保持不变的前提下，范围内的小调整可以顺手消化；新冒出的越界事项则退回给 SM／PO，待其登记进 `ProductBacklog.md`（[[product-log]]）并重新划定范围后再议，越界部分保持 `0 B` 差异。[RAW-02#2, RAW-04#1.1, RAW-04#2, S32]
- 遇到模板、hook 或看板结构切换类的 Sprint 时，整个 `How` 阶段都要让 `SprintBacklog.md` 沿用现行已安装的结构，待进入 `## 4. Increment` 再做原子迁移；`ProductBacklog.md` 中其余各行保持 `0 B` 差异。[RAW-01#1.3, RAW-04#1.2, S34]
- 高风险假设可用粗糙、一次性的 `Prototype <-> Test` 产物去探路，但必须严格置于正式增量之外。Sprint 内部产生的临时原型在收官时一并删除；独立的 `scrum/ideo-*/` 文件夹在删除已收口的 `IdeoBacklog.md` 与已合入分支后，仍可保留尚未应用的原型（[[ideo-discovery-and-prototypes]]、[[sprint-close-and-retro]]）。[RAW-02#2, RAW-05#1.1, RAW-05#1.3]
- 将实际改动、Developer 自检结果、按实证做出的转向，以及有意的约定偏离记入 `## 4. Increment`（[[session-handoff]]、[[terms-and-templates]]），并将 `scrum/` 日志提交与产品提交分开（`separate log and product commits`）。[RAW-01#1.1, RAW-04#1.2, RAW-04#1.3, RAW-08#1.5]
- 在 `po-as-developer` 模式下，可为已敲定的单个切片 fork 出一个 worktree 工作会话（切片以外的文件及 `SprintBacklog.md` 均须保持 `0 B` 差异），主会话借此保住主线上下文，完工后再行合入（[[context-protection]]）。[RAW-02#1.2, RAW-04#1.3, S35]

## 在 `Gate (Increment -> Test)` 前停步待签与有界返修（`stop before chapter 5`）

- 首次交付时，完成代码、`## 4. Increment` 自检、清理与本地提交后，必须在 `Gate (Increment -> Test)` **之前**停步——让该门保持待签，**`## 5. Test` 保持完全空白**（2026-12-12 前此处曾不设门），不写任何第 5 章内容，也不拉起任何 `Test` 子代理（[[stage-gates]]、[[independent-test]]）。[RAW-02#2, RAW-04#1.2, RAW-08#1.1, RAW-08#1.4]
- SM 审计期间须保持 `0 B` 差异。若 `## 5. Test` 查出问题并召回 Developer 做有界返修（`bounded Test remediation`），应先执行 `git status`，保住 SM 尚未提交的 `SprintBacklog.md` 改动（[[session-handoff]]）；串行跑完检查后再提交白名单内的修复；返修说明只写进 `## 4. Increment`，对既有的 **`## 5. Test` 原封不动**（严禁抹除或修改 SM 的第 5 章证据）。[RAW-02#2, RAW-04#1.2, RAW-04#2, RAW-06#1.1, S30, S31, S33]

## 相关节点

- [[lightweight-how-and-build]]（`workflows/lightweight-how-and-build.md`）—— 三列 `## 3. How` 规划
- [[stage-gates]]（`workflows/stage-gates.md`）—— `How -> Increment -> Test` 阶段门
- [[sprint-setup-and-splitting]]（`workflows/sprint-setup-and-splitting.md`）—— 共享文件屏障
- [[five-roles]]（`roles/five-roles.md`）—— Developer 执行边界
- [[session-handoff]]（`workflows/session-handoff.md`）—— 第 4 章记录与错峰写入
- [[independent-test]]（`workflows/independent-test.md`）—— 第 5 章独立核验
- [[product-log]]（`artifacts/product-log.md`）—— 越界 PBI
- [[context-protection]]（`roles/context-protection.md`）—— 施工中途不派核验者
