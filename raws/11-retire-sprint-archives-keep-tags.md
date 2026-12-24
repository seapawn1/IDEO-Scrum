---
id: RAW-11
title: "取消历史冲刺归档文件与自动打 tag（Sprint/IDEO 统一收官即删、保留既有历史 tag 与三路分流）"
captured_at: "2026-12-14T20:55:00+08:00[Asia/Shanghai]"
participants:
  - "Product Owner"
  - "Sprint 41 & Sprint 45 Scrum Master & Developer (Claude Code)"
  - "Sprint 48 Scrum Master & Developer (Claude Code)"
updated_at: "2026-12-24"
status: active-raw
sources:
  - "Sprint 41 (PBI-132, 来源 fb-005) PO 2026-12-14 拍板修正口径与 Gate (How -> Increment) 书面授权"
  - "Sprint 45 (PBI-140) PO 2026-12-22 定调（统一 Sprint 与独立 IDEO 的 Review/Retro 收官闭环，取消收官自动打 sprint-* tag、改为默认不打仅 PO 显式指定时才打，永久保留既有历史 tag）"
  - "Sprint 48 (PBI-143 fb-038, PBI-145 fb-040/042) PO 2026-12-24 定调（独立 IDEO 收口删 IdeoBacklog.md 与已合入分支但允许保留未应用 ideo-*/ 原型且零残留胶囊；撤回强制 sketches/ 外置；ScrumBoard.html 追踪态中性化并交在场 Supporter 或按需查看时刷新）"
  - "plugins/ideo-scrum/board/scrum-board-template.html"
  - "plugins/ideo-scrum/template/ideo-backlog-template.md"
  - "plugins/ideo-scrum/skills/ideo-kernel/methods/cross-domain-reference-scan.md"
  - "scripts/wiki_lint.py"
  - "scripts/board_check/check.py"
  - "scripts/stranger_test/{verify,driver}.py"
  - "plugins/ideo-scrum-wiki/skills/wiki/{SKILL.md,_index.md,artifacts/scrum-workspace.md,workflows/sprint-close-and-retro.md}"
supersedes_or_tensions:
  - "覆盖 RAW-03 §1.1、RAW-06 §1.2 与 RAW-10 §1.2 中『收官将 SprintBacklog.md 压缩归档至 scrum/sprint/sprint-NN-<suffix>.md 并维护 scrum/sprint/README.md 两节分表归档总索引』：Sprint 与独立 IDEO 收官统一走 Review（验收／结论落账、Sprint 直接整夹删除活跃 scrum/sprint-NN-<suffix>/，独立 IDEO 删除已收口 scrum/ideo-<suffix>/IdeoBacklog.md 与已合入分支及已应用/废弃物而允许保留未应用原型、刷新 ProductBacklog.md、持久规格归入 docs/）与 Retro（跨期教训与负结果单条入项目记忆），彻底取消 scrum/sprint/ 归档目录与归档总索引；scrum/ 仅留 ProductBacklog.md、无状态派生 ScrumBoard.html、活跃 sprint-NN-*/ 与活跃（或仅存未应用原型的）ideo-*/"
  - "覆盖 RAW-06 §2.2 及本篇 2026-12-14 初版中『每次冲刺收官合入 main 后必须自动打同名 sprint-NN-<suffix> annotated tag』：取消收官自动打 sprint-* tag 的强制要求，改为收官单次提交直接合入 main、默认不打 tag，仅在 PO 显式指定（如发版或里程碑）时才创建 annotated tag；全部既有历史 sprint-* tag（及后续 PO 指定 tag）永久保留，严禁执行任何 git tag -d（2026-12-22 PBI-140）"
  - "覆盖 RAW-03 §1.2、RAW-10 §1.1 与 RAW-10 §1.2 中编号与关闭项规则：新开 PBI 编号须同时核对 ProductBacklog.md 第 3 章与 Git 提交历史（git log -p -- scrum/ProductBacklog.md，兼容既有 sprint-* tag 附注）取历史最大号 + 1，新开冲刺编号从 Git 提交历史曾出现的 scrum/sprint-<NN>-*/、既有 git tag -l 'sprint-*' 与活跃分支取最大 NN + 1；非冲刺关闭、合并或否决的条目直接从 main 上 ProductBacklog.md 第 3 章移出、提交说明记原因，架构/技术路线级否决结论（ADR）可入 docs/，纯流程/实验踩坑类负结果单条写入项目记忆防重复踩坑"
  - "覆盖 RAW-10 §1.3 与 RAW-10 §1.4 中『离线看板与 board_check 读取同源 scrum/sprint/README.md 统计已归档组数（Archived · N groups / 已归档 N 组）』：移除 scrum-board-template.html 归档组计数 UI 与 board_check 对归档总索引的读取依赖；Product 卡片不再渲染已归档组数徽章"
---

# 11 · 取消历史冲刺归档文件与自动打 tag（统一轻快收官、保留既有历史 `sprint-*` tag）

## 1. PO 核心判断与演进定案

### 1.1 统一 Sprint / IDEO 轻快收官即删，取消自动打 `sprint-*` tag（永久保留既有历史 tag）
- **Sprint 与独立 IDEO 统一走 Review + Retro 轻快收官，直接删除活跃夹、零归档文件**：
  1. 历史冲刺 `.md` 归档文件、归档总索引与每次日常小冲刺机械累积的 tag 会持续增加噪音；同时 Sprint 与独立 IDEO 探索在收官心智上完全同源。
  2. 经 PO `2026-12-14`（`PBI-132`）、`2026-12-22`（`PBI-140`）与 `2026-12-24`（`PBI-143/145`）定案：Sprint（通过 `Gate (Test → Close)` 后）与独立 IDEO（探索收口后）采用**同一套轻快 Review + Retro 收官动作**——Review 完成验收／结论回写，**Sprint 直接整夹删除活跃 `scrum/sprint-NN-<suffix>/`（含冲刺内一次性探路原型），独立 IDEO 删除已收口 `scrum/ideo-<suffix>/IdeoBacklog.md`、已合入本地 `ideo-<suffix>` 分支及已应用／废弃临时物（未应用的原型如 `prototype/*` 可保留在 `scrum/ideo-<suffix>/` 下不删）**，**不再**生成任何归档文件或归档总索引，刷新 `scrum/ProductBacklog.md` 并将持久规格归入 `docs/`；Retro 将跨期可复用教训与被否决／做废项负结果单条写入项目记忆；随后以单次收官提交合入 `main`、清理已合入分支与 worktree（单根／锁根 `.` 的 `scrum/ScrumBoard.html` 仅在在场 `Supporter` 或按需查看时刷新）。
  3. 精简后的 `scrum/` 工作区只包含常驻产品日志 `scrum/ProductBacklog.md`、无状态派生视图 `scrum/ScrumBoard.html`（下游项目可纳入 Git 跟踪亦可本地忽略，`.worktreeinclude` 排除且 Developer 工作树保持 `0 B`），以及进行中的活跃夹 `scrum/sprint-NN-<suffix>/` 与并行探索夹（或仅存未应用原型的）`scrum/ideo-<suffix>/`。
- **默认不自动打 `sprint-*` tag，仅按 PO 显式指定打 tag（红线：永久保留既有 tag、绝不删 tag）**：
  1. 日常 Sprint 与独立 IDEO 收官合入 `main` 后**默认不再自动打 `sprint-*` tag**；仅当 PO 显式指定（如发版 `v*` 或重要里程碑）时才创建 annotated tag（若 PO 指定打里程碑 `sprint-*` tag，仍在删活跃夹后的收官提交上打并在 `-m` 写明目标与关闭 PBI）。
  2. 仓库既有历史 `sprint-*` annotated tag（如 `sprint-28..44`）及后续任何 PO 指定创建的 tag **一律永久保留，严禁执行任何 `git tag -d`**；回读已删终版日志统一靠 Git 提交历史（如 `git log --all -p -- "scrum/sprint-NN-*/SprintBacklog.md"`；对带历史 tag 的冲刺亦可用 `<tag>~1:scrum/<tag>/SprintBacklog.md`）。

### 1.2 持久化信息分流规约、PBI 编号与非冲刺关闭项处置
- **三路持久化信息分流**：
  1. **持久架构、接口、设计规格、架构／技术路线级否决结论（ADR，便于跨宿主 CC / DSH 可见）与公开手册** → 沉淀到仓库根目录 `docs/`（按需从 `ProductBacklog.md` 或 `README` 链接），不留在冲刺或 IDEO 日志里随收官消失。
  2. **跨期可复用教训与纯流程／实验踩坑类被否决／做废项的负结果** → 一条一档写入宿主项目记忆（Retro 记忆 + 负结果记忆，明确写清为何否决或为何走不通以防后续会话重复踩坑），绝不塞进 `scrum/`、`CLAUDE.md` 或 `AGENTS.md`。
  3. **过程历史追溯** → 交由 Git 提交历史（及既有保留／PO 显式指定的 `sprint-*` annotated tag）承担。
- **PBI 与冲刺编号防撞号（`numbers-not-ranks`）**：
  - 废止归档总索引且取消未来冲刺自动打 tag 后，新开 PBI 编号须同时核对 `scrum/ProductBacklog.md` 第 3 章与 Git 提交历史（`git log -p -- scrum/ProductBacklog.md`，兼容既有带 PBI 编号的 `sprint-*` tag 附注）取历史最大号 `+ 1`，确保编号永不复用、不重排；新开冲刺编号从 Git 提交历史曾出现的 `scrum/sprint-<NN>-*/`、既有 `git tag -l 'sprint-*'` 与活跃分支取最大 `NN + 1`。
- **非冲刺关闭、已满足或被否决 PBI 的处置**：
  - 经 `pre-Sprint origin check` 或 PO 拍板不经冲刺直接关闭的条目，在 `main` 上直接从 `scrum/ProductBacklog.md` 第 3 章移出，在提交说明记录关闭原因；属于方向被否决或实验证伪的负结果，同步单条写入项目记忆。

### 1.3 看板、双端承诺 hook、主插件、文档与校验脚本全仓对齐
- **无状态看板（`scrum-board-template.html`）与 `board_check`**：
  - `scrum/ScrumBoard.html` 仅从活跃日志（`scrum/ProductBacklog.md`、`scrum/sprint-*/SprintBacklog.md`、`scrum/ideo-*/IdeoBacklog.md`）机械派生，彻底移除归档总索引读取与 `product.closed` 归档组数展示（模板删除 `.closed` 样式、中英文 `closed` 文案与渲染节点）。
  - `scripts/board_check/check.py` 移除对归档总索引的读取与校验依赖（仅识别存在 `IdeoBacklog.md` 的活跃探索，自动忽略同夹 `prototype/` 子目录乃至已收口删除 `IdeoBacklog.md` 与已合入分支后仅保留未应用原型的 `scrum/ideo-<suffix>/` 目录，确保零报错、零告警、零幽灵胶囊），规范输出 `product` 不再包含 `closed` 字段（对遗留 `closed: 0` 宽容兼容，对非零或非法类型 `closed` 报错），并将旧内联归档节报错迁移指引改指向「删除旧归档节，历史留 git 提交（与既有保留的 `sprint-*` tag）、持久规格入 `docs/`、教训与负结果入项目记忆」。
- **双端承诺 hook 与主插件自足性**：
  - `commitments.sh` 与 `dsh/commitments.js` 仅扫描 `scrum/ProductBacklog.md` 与单开活跃 `scrum/sprint-*/SprintBacklog.md`，天然忽略下游仓库可能尚未清理的遗留归档目录，零反向引用 `wiki`。
  - `plugins/ideo-scrum/skills/ideo-kernel/methods/cross-domain-reference-scan.md` 将本地回溯来源对齐为 `Grep`、`git log`、`sprint-*` tags、`docs/`（零旧归档路径）。
- **知识库校验与外部体验校验同步**：
  - `scripts/wiki_lint.py` 的 `discover_sprint_sources()` 与 `prepare-corpus` 同时从仓库保留的 `sprint-[0-9]*-*` git tag 与已提交 Git 历史出现过的 `scrum/sprint-<NN>-*/SprintBacklog.md`（`NN >= 28`）发现有效 `S28+` 溯源（既兼容历史 `S28..S44` tag，也原生支持无 tag 新冲刺 `S45+`），配齐 `has_raw11` 契约与 `--selftest` 正反红灯回归。
  - `scripts/check_docs.py` 与 `docs/glossary.md` 保留 `sprint-* tag` 词条并将其定义对齐为「永久保留的历史里程碑 tag 及仅按 PO 显式指定创建的可选 tag」，中英 `README`、`docs/quick-start*.md`、`docs/maintaining*.md`、`ATTRIBUTION.md` 与 `AGENTS.md` 全部清零「收官必打 tag」旧说法。
  - `scripts/stranger_test/{verify,driver}.py` 的 `4_close` 收官校验改以「git 历史出现过 `scrum/sprint-*/` + 工作区与 `HEAD` 树中活跃 `scrum/sprint-*/` 均已删净（若存在可选同名 tag，则该 tag 树中亦须已删净）+ 无遗留归档目录」为通过标准，不再强制要求打 tag 或生成归档文件。

## 2. 校准流图（Sprint / IDEO 统一收官即删、默认不打 tag、保留历史 tag 与三路分流）

```mermaid
flowchart TD
    PB["scrum/ProductBacklog.md<br/>1.1-1.3 Commitments/DoD + 2.x Context + Ch 3 Chunked Cards"]
    SP["scrum/sprint-NN-*/SprintBacklog.md<br/>5 Gates + Waiting + 2-col How"]
    ID["scrum/ideo-*/IdeoBacklog.md (inline notes + ### Proposal)<br/>+ co-equal prototype/ + 5 Mode Gates"]
    CL["Unified Closeout: Review & Retro<br/>Delete active sprint-NN-*/ or closed IdeoBacklog.md & merged branch (unapplied ideo-*/ prototypes may stay; no archive file)"]
    DOCS["docs/ (durable architecture, specs & rejection ADRs)"]
    MEM["Project Memory (cross-period lessons & rejected/abandoned negative results)"]
    GIT["1 closing commit -> main merge (default no tag; optional PO-requested tag; keep historical sprint-* tags)"]
    BD["scrum/ScrumBoard.html (derived from active logs via Supporter / on-demand view)"]

    PB --> SP
    PB -. "multi-step discovery" .-> ID
    SP & ID --> CL
    CL --> DOCS
    CL --> MEM
    CL --> GIT
    CL -- "refresh Ch 3" --> PB
    PB & SP & ID -. "mechanical extract" .-> BD
```
