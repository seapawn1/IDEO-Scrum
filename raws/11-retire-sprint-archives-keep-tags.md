---
id: RAW-11
title: "取消历史冲刺归档文件与归档总索引（收官即删、保留 sprint-* tag 与持久化信息分流）"
captured_at: "2026-12-14T20:55:00+08:00[Asia/Shanghai]"
participants:
  - "Product Owner"
  - "Sprint 41 Scrum Master & Developer (Claude Code)"
updated_at: "2026-12-22"
status: active-raw
sources:
  - "Sprint 41 (PBI-132, 来源 fb-005) PO 2026-12-14 拍板修正口径与 Gate (How -> Increment) 书面授权"
  - "plugins/ideo-scrum/board/scrum-board-template.html"
  - "plugins/ideo-scrum/skills/ideo-kernel/methods/cross-domain-reference-scan.md"
  - "scripts/wiki_lint.py"
  - "scripts/board_check/check.py"
  - "plugins/ideo-scrum-wiki/skills/wiki/{SKILL.md,_index.md,artifacts/scrum-workspace.md,workflows/sprint-close-and-retro.md}"
supersedes_or_tensions:
  - "覆盖 RAW-03 §1.1、RAW-06 §1.2 与 RAW-10 §1.2 中『收官将 SprintBacklog.md 压缩归档至 scrum/sprint/sprint-NN-<suffix>.md 并维护 scrum/sprint/README.md 两节分表归档总索引』：冲刺收官后直接删除活跃 scrum/sprint-NN-<suffix>/ 目录与冲刺临时原型，彻底取消 scrum/sprint/ 归档目录与 scrum/sprint/README.md 归档总索引；scrum/ 仅留 ProductBacklog.md、派生 ScrumBoard.html 与活跃 sprint-NN-*/、ideo-*/"
  - "重申并加固 RAW-06 §2.2：保留全部既有与新建 sprint-NN-<suffix> annotated tag 作为冲刺里程碑标志，-m 附注写清 Sprint Goal 与关闭 PBI 编号，绝不执行任何 git tag -d；历史冲刺追溯交由 git commit 历史与 sprint-* annotated tag 承担（回读已删终版日志用 <tag>~1:scrum/<tag>/SprintBacklog.md 或 git show <tag> -- scrum/<tag>/）"
  - "覆盖 RAW-03 §1.2、RAW-10 §1.1 与 RAW-10 §1.2 中『新开 PBI 编号须核 scrum/sprint/README.md 取 max+1；非冲刺关闭项记入 scrum/sprint/README.md §2』：新开 PBI 编号须同时核对 ProductBacklog.md 第 3 章与 Git 历史（git log -p -- scrum/ProductBacklog.md 或带 PBI 编号的 sprint-* tag 附注）取历史最大号 + 1，新开冲刺编号从 git tag -l 'sprint-*' 与活跃分支取最大 NN + 1；非冲刺关闭、合并或否决的条目直接从 main 上 ProductBacklog.md 第 3 章移出、提交说明记原因，架构/技术路线级否决结论（ADR）可入 docs/，纯流程/实验踩坑类负结果单条写入项目记忆防重复踩坑"
  - "覆盖 RAW-10 §1.3 与 RAW-10 §1.4 中『离线看板与 board_check 读取同源 scrum/sprint/README.md 统计已归档组数（Archived · N groups / 已归档 N 组）』：移除 scrum-board-template.html 归档组计数 UI 与 board_check 对归档总索引的读取依赖；Product 卡片不再渲染已归档组数徽章"
---

# 11 · 取消历史冲刺归档文件与归档总索引（收官即删、保留 `sprint-*` tag）

## 1. PO 核心判断与演进定案

### 1.1 废止历史冲刺归档目录与归档总索引，保留 `sprint-*` annotated tag
- **收官即删活跃冲刺夹，不再生成归档文件**：
  1. 历史冲刺 `.md` 归档文件与归档总索引文件会随迭代持续累积过时口径，不仅占用上下文，还容易误导后续 AI 会话把旧设计当成现行事实。
  2. 经 PO 2026-12-14 修正 `fb-005` 定案：冲刺通过 `Gate (Test → Close)` 后，Review 动作**直接删除**活跃 `scrum/sprint-NN-<suffix>/` 目录及其中的一次性探路原型，**不再**生成压缩归档文件，彻底取消 `scrum/sprint/` 归档目录与 `scrum/sprint/README.md` 归档总索引。
  3. 精简后的 `scrum/` 工作区只包含两份常驻文件（Git 跟踪的 `scrum/ProductBacklog.md`、gitignored 无状态派生视图 `scrum/ScrumBoard.html`）以及进行中的分支绑定活跃夹 `scrum/sprint-NN-<suffix>/` 与并行探索夹 `scrum/ideo-<suffix>/`。
- **永久保留全部 `sprint-*` annotated tag（红线：绝不删 tag）**：
  1. 冲刺收官合入 `main` 后，照常创建与冲刺夹同名的 annotated tag `sprint-NN-<suffix>` 作为冲刺里程碑锚点，并在 `-m` 附注中写清 Sprint Goal 与关闭 PBI 编号（供 `git tag -n` 速查与新开 PBI 防撞号）；同名分支与 worktree 随即删除。
  2. 严禁执行任何 `git tag -d` 删除既有或新建 `sprint-*` tag；因收官先删活跃冲刺夹再打 tag，回读已删终版冲刺日志须用 `<tag>~1:scrum/<tag>/SprintBacklog.md`（或 `git show <tag> -- scrum/<tag>/`）。

### 1.2 持久化信息分流规约、PBI 编号与非冲刺关闭项处置
- **三路持久化信息分流**：
  1. **持久架构、接口、设计规格、架构／技术路线级否决结论（ADR，便于跨宿主 CC / DSH 可见）与公开手册** → 沉淀到仓库根目录 `docs/`（按需从 `ProductBacklog.md` 或 `README` 链接），不留在冲刺日志里随收官消失。
  2. **跨冲刺可复用教训与纯流程／实验踩坑类被否决／做废 PBI 的负结果** → 一条一档写入宿主项目记忆（Retro 记忆 + 负结果记忆，明确写清为何否决或为何走不通以防后续会话重复踩坑），绝不塞进 `scrum/`、`CLAUDE.md` 或 `AGENTS.md`。
  3. **过程历史追溯** → 交由 Git 提交历史与永久保留的 `sprint-*` annotated tag 承担。
- **PBI 与冲刺编号防撞号（`numbers-not-ranks`）**：
  - 废止归档总索引后，新开 PBI 编号须同时核对 `scrum/ProductBacklog.md` 第 3 章与 Git 历史（`git log -p -- scrum/ProductBacklog.md` 或带 PBI 编号的 `sprint-*` tag 附注）取历史最大号 `+ 1`，确保编号永不复用、不重排；新开冲刺编号从 `git tag -l 'sprint-*'` 与活跃分支取最大 `NN + 1`。
- **非冲刺关闭、已满足或被否决 PBI 的处置**：
  - 经 `pre-Sprint origin check` 或 PO 拍板不经冲刺直接关闭的条目，在 `main` 上直接从 `scrum/ProductBacklog.md` 第 3 章移出，在提交说明记录关闭原因；属于方向被否决或实验证伪的负结果，同步单条写入项目记忆。

### 1.3 看板、双端承诺 hook、主插件、文档与校验脚本全仓对齐
- **无状态看板（`scrum-board-template.html`）与 `board_check`**：
  - `scrum/ScrumBoard.html` 仅从活跃日志（`scrum/ProductBacklog.md`、`scrum/sprint-*/SprintBacklog.md`、`scrum/ideo-*/IdeoBacklog.md`）机械派生，彻底移除归档总索引读取与 `product.closed` 归档组数展示（模板删除 `.closed` 样式、中英文 `closed` 文案与渲染节点）。
  - `scripts/board_check/check.py` 移除对归档总索引的读取与校验依赖，规范输出 `product` 不再包含 `closed` 字段（对遗留 `closed: 0` 宽容兼容，对非零或非法类型 `closed` 报错），并将旧内联归档节报错迁移指引改指向「删除旧归档节，历史留 git 提交与 `sprint-*` tag、持久规格入 `docs/`、教训与负结果入项目记忆」。
- **双端承诺 hook 与主插件自足性**：
  - `commitments.sh` 与 `dsh/commitments.js` 仅扫描 `scrum/ProductBacklog.md` 与单开活跃 `scrum/sprint-*/SprintBacklog.md`，天然忽略下游仓库可能尚未清理的遗留归档目录，零反向引用 `wiki`。
  - `plugins/ideo-scrum/skills/ideo-kernel/methods/cross-domain-reference-scan.md` 将本地回溯来源对齐为 `Grep`、`git log`、`sprint-*` tags、`docs/`（零旧归档路径）。
- **知识库校验与外部体验校验同步**：
  - `scripts/wiki_lint.py` 的 `S28+` 溯源校验改以仓库保留的 `sprint-NN-*` git tag 为准（支持无归档目录校验），新增 `has_raw11` 契约与活跃正文/Mermaid/模板/监视文档防回归校验及对应 `--selftest` 用例。
  - `scripts/check_docs.py` 与 `docs/glossary.md` 将旧归档夹词条替换为 `sprint-* tag`，中英 `README`、`docs/quick-start*.md`、`docs/maintaining*.md`、`ATTRIBUTION.md` 与 `AGENTS.md` 同步去除旧归档路径与死链。
  - `scripts/stranger_test/{verify,driver}.py` 的 `4_close` 收官校验改以「git 历史出现过 `sprint-*` 夹 + 存在同名 tag + 工作区活跃 `sprint-*` 夹已删除」为通过标准，不再要求生成归档文件。

## 2. 校准流图（收官即删活跃夹、保留 `sprint-*` tag 与三路分流）

```mermaid
flowchart TD
    PB["scrum/ProductBacklog.md<br/>1.1-1.3 Commitments/DoD + 2.x Context + Ch 3 Chunked Cards"]
    SP["scrum/sprint-NN-*/SprintBacklog.md<br/>5 Gates + Waiting + 2-col How"]
    ID["scrum/ideo-*/IdeoBacklog.md<br/>5 Mode Gates + Waiting"]
    CL["Gate (Test -> Close): Review & Retro<br/>Delete active sprint-NN-*/ & prototypes (no archive file)"]
    DOCS["docs/ (durable architecture & specs)"]
    MEM["Project Memory (cross-Sprint lessons & rejected PBI negative results)"]
    GIT["main merge + retained sprint-NN-* annotated tag (never delete tag)"]
    BD["scrum/ScrumBoard.html (derived from active logs only)"]

    PB --> SP
    SP --> CL
    CL --> DOCS
    CL --> MEM
    CL --> GIT
    CL -- "refresh Ch 3" --> PB
    PB & SP & ID -. "mechanical extract" .-> BD
```
