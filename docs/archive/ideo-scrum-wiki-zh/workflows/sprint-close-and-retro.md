---
name: sprint-close-and-retro
description: "Sprint 与独立 IDEO 的统一收官流程：Review 清理日志夹（未应用的 `ideo-*/` 原型可保留）、刷新 ProductBacklog、规格归入 `docs/`、Retro 写入记忆，并以单个提交合入 `main`。"
aliases: ["review-at-close", "fresh-at-review", "retro-in-memory", "one-closing-commit", "disputed-points", "zero-residue migration check", "no-pick-no-write", "unified Sprint and IDEO closeout"]
sources: [RAW-01#1.2, RAW-02#1.4, RAW-03#1.1, RAW-03#1.2, RAW-04#1.1, RAW-05#1.1, RAW-05#1.3, RAW-06#1.2, RAW-06#2.1, RAW-06#2.2, RAW-07#1.3, RAW-10#1.2, RAW-11#1.1, RAW-11#1.2, RAW-11#1.3, RAW-12#1.3, S28, S29, S30, S31, S32, S33, S34, S35, S36, S37]
updated: "2026-12-24"
---

# Sprint 与 IDEO 统一收官：Review、Retro 与合入 `main`

通过 `Gate (Test -> Close)` 或进入 IDEO `Close` 后（均不设第 6/7 章），Sprint 与独立 IDEO 共用同一套收官流程：Review 阶段删除冲刺文件夹（独立 IDEO 则删已收口的 `IdeoBacklog.md` 及已合入分支，未应用的 `ideo-*/` 原型可继续保留）、将持久规格归入 `docs/` 并刷新 `ProductBacklog.md`；Retro 阶段将经验教训与负结果写入记忆；最后以单个提交合入 `main`，默认不自动打 tag。

```mermaid
flowchart TD
    G5["Gate (Test -> Close) / IDEO Close"] --> REV["Review：删冲刺夹或 IdeoBacklog 与分支<br/>（保留未应用的 ideo-*/ 原型），刷新产品日志与 docs/"]
    REV --> RET["Retro：教训与负结果 → 记忆（无则 0 条）"]
    RET --> CMT["单个提交 → 退出 worktree → 合入 main<br/>→ 删 worktree/分支（tag 仅按需打；看板交 Supporter 或按需刷新）"]
    CMT --> OUT{"获准 push？"}
    OUT -- "否 / timed-waiting" --> STOP["停留在本地 main"]
    OUT -- "是" --> REL["核对 origin/main 的 tag，执行 push／发版"]
```

## Sprint 与 IDEO 的 Review 及产品日志刷新（`review-at-close`）

- Review 与 Retro 均不设第 6/7 章。只有 PO／SM 可以召集全新的 Stakeholder（[[stakeholder-review]]、[[stakeholder-sandbox]]），施工者绝不可代劳；合入后才发现的问题应记为 `ProductBacklog.md` 的新 PBI（[[sprint-setup-and-splitting]]），不得直接在 `main` 上打补丁。[RAW-04#1.1, RAW-06#1.2, RAW-11#1.1, S29, S31]
- Sprint Review 时，删除活跃的 `<track>/scrum/sprint-NN-<suffix>/`（单根/`.` 轨道下为 `scrum/...`），连同冲刺内部临时原型一并清除，绝不触碰兄弟轨道的 `scrum/`。收官不留归档文件或总索引（[[scrum-workspace]]；2026-12-14 前曾用 `scrum/sprint/` + `README.md`），历史统一通过 Git 提交与保留的 `sprint-*` tag 回溯。[RAW-05#1.1, RAW-05#1.3, RAW-06#1.2, RAW-11#1.1, RAW-12#1.3]
- 独立的 `<track>/scrum/ideo-<suffix>/` 运行（无论最终落地还是中途放弃）同样走这套 Review 回写、Retro 记忆与单个 `main` 提交：删除已收口的 `IdeoBacklog.md`、已合入的本地 `ideo-<suffix>` 分支（以免 `board_check` 误报分支幽灵胶囊），以及已应用或已废弃的条目。但**未采纳或暂缓应用的原型（`prototype/*`）可继续留在 `ideo-<suffix>/` 中**，直到后续落地或退役（2026-12-24 前曾要求整夹删除所有 `ideo-*/` 原型；[[ideo-discovery-and-prototypes]]）。[RAW-05#1.3, RAW-06#1.2, RAW-11#1.1, RAW-11#1.3, RAW-12#1.3]
- 刷新 `<track>/scrum/ProductBacklog.md`（`fresh-at-review`，[[product-log]]）：删掉已完成卡片、退回未完成条目、把持久规格归入仓库根 `docs/`，在 `main` 上清除非 Sprint 范围内已关闭或被否决的 PBI（提交说明须写明理由，负结果另记入记忆），并清理过时表述。[RAW-03#1.2, RAW-06#1.2, RAW-10#1.2, RAW-11#1.1, RAW-11#1.2, RAW-12#1.3]

## Retro 分拣与项目记忆（`retro-in-memory`）

- 由 SM 对争议点（`disputed-points`）进行分拣：后续待办立为 PBI，持久参考归入 `docs/`，经确认的通用底线写入 `§1.3` DoD。[RAW-06#2.1, RAW-11#1.2]
- 将跨 Sprint／IDEO 的经验教训与被否决／放弃项的负结果，各自存为独立的记忆文件（涵盖现象、原因、做法与索引钩子）。未获放权时须等 PO 挑选后再写入（`no-pick-no-write`）；若已获 `"up to merge main"` 授权，则覆盖 Review 与 Retro，完成后停在本地 `main`（[[delegation-and-authority]]）。绝不按 Sprint 打包成合集文件，也不写入 `CLAUDE.md`/`AGENTS.md`；确实无可沉淀内容时记 0 条。[RAW-01#1.2, RAW-03#1.1, RAW-06#2.1, RAW-11#1.2, S30, S33, S34]

## 收官提交与对外边界（`one-closing-commit`）

- 涉及迁移改动时，须做零残留核查（`zero-residue migration check`）：确认旧值零命中（删掉旧文件夹、拆开已退役的检查词元、改写转述日志措辞），并扫描 diff，排查是否泄漏 URL、密钥或私有路径。[RAW-06#2.2, RAW-10#1.2, RAW-11#1.1, S30]
- 仓内的 Review 与 Retro 修改合为单个收官提交，不得把记忆正文抄入仓库；`CHANGELOG.md` 更新与版本号变更须另作独立提交。[RAW-06#2.2, S28, S29, S35]
- 若使用 `.claude/worktrees/`，先停止后台任务、归档子 Developer 会话（活跃的 `cwd` 会锁住 `git worktree remove`；中途放弃的 worktree 从 `main` 上清理），再解除 junction 链接、确认无宿主 profile 指向该目录，最后切回 `main` 并执行 ff-merge。[RAW-06#2.2, RAW-07#1.3, S29, S30, S31, S32, S34]
- 合入 `main` 后默认不自动打 `sprint-*` tag，仅在 PO 明确指定时才打（2026-12-22 前曾自动打 `sprint-NN-<suffix>` tag）。所有既有及 PO 指定新建的 `sprint-*` tag 一律永久保留，绝不执行 `git tag -d`；已删日志可通过 `git log --all -p -- "<track>/scrum/sprint-NN-*/SprintBacklog.md"`（或 `<tag>~1:...`）查阅。随后删除 worktree 与分支（[[stateless-board]]）；单根/`.` 轨道的 `ScrumBoard.html` 刷新交由 [[supporter-relay]] 或按需触发。[RAW-02#1.4, RAW-06#2.2, RAW-07#1.3, RAW-11#1.1, RAW-11#1.3, RAW-12#1.3, S34, S35, S36, S37]
- 未经授权绝不执行 `git push` 或发版（在 [[timed-waiting]] 下同样禁止）。获准后，先核对 `origin/main` 上的 tag（[[delegation-and-authority]]），扫描 `origin/main..HEAD` 是否含密钥，用 `git ls-remote` 确认远端状态，再安全更新本机宿主（更新前先备份 DSH `desktop` 的清单文件）。[RAW-01#1.2, RAW-06#2.2, S33, S35]

## 相关节点

- [[stage-gates]]（`workflows/stage-gates.md`）—— 第 5 道阶段门
- [[scrum-workspace]]（`artifacts/scrum-workspace.md`）—— `scrum/`
- [[product-log]]（`artifacts/product-log.md`）—— 产品日志刷新
- [[ideo-discovery-and-prototypes]]（`workflows/ideo-discovery-and-prototypes.md`）—— IDEO
- [[delegation-and-authority]]（`roles/delegation-and-authority.md`）—— push 授权
