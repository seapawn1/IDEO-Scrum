# Sprint Backlog — Sprint 37 (sprint-kernel-methods)（已归档）

> Started: 2026-12-12 | Closed: 2026-12-12 | Branch: claude/sprint-37-sprint-kernel-methods-5b7529（已 `--no-ff` 合入 `main` @ `c0ca851`） | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 37 Developer
> Status: 已收官归档（`PBI-127` 完成，版本保持 `0.8.2` 暂不发版，tag `sprint-37-sprint-kernel-methods`）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | **冲刺专属方法归位与冲刺 HMW 剥离**：在 `sprint-kernel` 下建置专属 `methods/` 目录，将目标、风险问题与纯体验 Map 三篇原创 MIT 方法从 `ideo-kernel` 迁回，并彻底剥离 `sprint-map` 及冲刺流程与 HMW / PBI 表的耦合（`HMW` 留守 `ideo-kernel` 纯按需调用）；全仓旧路径清零、只读原典 `0 B` 且三核单向零反向引用——照着就能在冲刺 `Why` 与 `§2.1 Map` 就近取用专属方法，与 IDEO 探索工具箱边界清晰。 |
| --- | --- |

### 1.2 Risk & Fear Questions（收官回标）

| 风险 | 验证问题 | 收官回标 |
| --- | --- | --- |
| 剥离冲刺 HMW 耦合时误改 Bootleg 原文或残留旧表说法 | `sprint-map.md` 瘦身为 `§2.1` 纯体验图后是否彻底清除 `\| HMW \| PBI \|` 与看板旧绑定；`ideo-kernel/methods/{how-might-we-questions,point-of-view,journey-map}.md` 仅更新 `Use Before`/`Use Notes`、其 `Cleaned Transcription` 是否严格 `0 B`，且 `sprint-kernel/` 保持零 `CC BY-NC-SA 4.0` 渗入？ | **是** |
| 迁移 3 篇方法后残留旧路径死链或破坏三核单向解耦 | 全仓活跃文件对旧 `ideo-kernel/methods/{end-state-goal,risk-questions,sprint-map}.md` 路径与旧位置说明的引用是否清零，且三核心内核对 `memory / wiki / rules-layer` 仍保持 `0` 反向引用？ | **是** |
| 与并行 Sprint 36 共用文件冲突或破坏双端校验 | Sprint 37 优先合入 `main` 后，`claude plugin validate --strict`、`plugin-validator`（`haiku`）、`check_dsh.mjs`（含 `< 8,192` cp 分片、SGEP 2,501 字内联摘录 `0 B` 与子文件相对链接断言）与 `check_docs.py` 是否全绿，且共用文件（4 份 `memory/details/`、`ATTRIBUTION.md`）能干净合入供 Sprint 36 同步？ | **是** |

## 2. 关键决策与交付压缩（`PBI-127`，`Size: S`，增量提交 `ddb413d`）

- **范围收敛决策（PO `2026-12-12T10:40–10:41+08:00`）**：取消初拟的「复制 `how-might-we-questions.md` 进 `sprint-kernel/methods/`」与「新增专家／PO 会议」，确立冲刺模板保留 `§2.1 Map`（纯体验流、按需）+ `§2.2 Refinement`、彻底删除冲刺常驻 HMW 及 `| HMW | PBI |` 耦合；`PBI-127` 独立并行单条冲刺优先合入 `main`。
- **5 类 17 文件交付（`b5e27f8..ddb413d`）**：
  1. **迁入 `sprint-kernel/methods/`（3 篇纯原创 MIT，`≤ 50` LF 行）**：`end-state-goal.md`（48 行，`R100` `0 B`）、`risk-questions.md`（44 行，`R100` `0 B`）、`sprint-map.md`（瘦身为 44 行纯目标态体验流 `flowchart TD`，彻底删 HMW / `| HMW | PBI |` / `NEW` / 看板旧绑定，跨核链改 `../ideo-kernel/methods/journey-map.md`）；`sprint-kernel/**` 零 `CC BY-NC-SA` 渗入。
  2. **`ideo-kernel/methods/` 留守清理（3 文件，原文区 `0 B`）**：`how-might-we-questions.md` 留原位仅清 `:12,:28` 旧 `§2.1` 注记；`point-of-view.md:32` 与 `journey-map.md:32` 改跨核路径；38/38 篇 Bootleg 许可头与 `Cleaned Transcription` `0 B`。
  3. **三核心内核 `SKILL.md`（3 文件）**：`sprint-kernel/SKILL.md` 在 2,501 字只读 SGEP 内联摘录（`0 B`）后增设 3 行 `## Sprint Methods` 表，五阶段表 `What` 仅留 `methods/sprint-map.md` + `define.md`；`ideo-kernel/SKILL.md` 收为 42 篇（38 Bootleg + 4 MIT，`HMW` `Sprint Stage` 设为 `—`）；`scrum-kernel/SKILL.md:86,92` 改新路径；三核零规约反向引用。
  4. **并行共用 `memory/details/`（4 文件）**：最小化同步 `goal-fixed.md`、`product-log.md`、`refinement.md`、`sprint.md`（迁路径并去 `What` 旧 HMW 绑定）。
  5. **署名、双语 README 与校验守卫（4 文件）**：`ATTRIBUTION.md:5,44,64` 与 `README*.md:171` 拆列 `4 + 3 = 7` 篇原创 MIT（`docs/glossary.md` 按实核保持 `0 B`）；`scripts/check_dsh.mjs` 新增递归扫描 `skills/*/**/*.md` 子文件相对链接实存断言。

## 3. 独立 `## 5. Test` 与收官决定（证据基准：`ddb413d` · `e9c1ffa`）

- **SM 独立门禁全绿**：`claude plugin validate --strict plugins/ideo-scrum` **PASS**；`plugin-dev:plugin-validator`（显式 `model: haiku`）**PASS（0 阻塞 / 0 警告）**；独立只读 diff 复核子代理（`Explore`）**PASS（0 阻塞）**；`node --test scripts/check_dsh.mjs` **13/13**（覆盖 `SKILL.md` 116 + 子文件 152 共 **268 处**相对链接实存、SGEP 2,501 字摘录 `0 B`、260 字符深路径 `sprint-kernel` 2 片全 `< 8,192` cp）；`npm pack --dry-run` **99 文件**（`211,230 B`，`0.8.2`）；`check_docs.py` **184 链 0 错** / `--selftest` **19/19**；`board_check selftest` **111/111**；`sh -n commitments.sh` **OK**，双端 hook 同构 **`true`（`843` 字）**；活跃旧路径 `0` 命中、三核反向引用 `0` 命中、UTF-8 无 BOM 全 LF、脱敏 `0` 命中。
- **DoD 与非阻塞留痕**：Output Done **4/4 满足**，Outcome Done **4/4「尚未观察」**，`§1.2` 风险 **3/3「是」**。非阻塞项 `N1`（`check_dsh.mjs:258,265,266` 改 `readdirSync` / 全路径 `..` / 清死代码）与 `N2`（`ideo-kernel/SKILL.md:56` 括号措辞对齐）及 5 处并行过渡旧 HMW 位（`memory/SKILL.md:57`、`details/{board,flow-maps}.md`、`template/sprint-backlog-template.md`、`docs/glossary.md:19`）留交并行 Sprint 36 收口。
- **Review & 收官决定（`2026-12-12T11:24:48+08:00[Asia/Shanghai]`）**：PO SeaPawn 确认 Review、Retro 与合入 `main` 收官（保持版本 `0.8.2`、暂不推送远端）。已 `--no-ff` 合入 `main`（`c0ca851`），归档本日志、刷新 `ProductBacklog.md`、打 tag `sprint-37-sprint-kernel-methods`，并落盘 2 条 Retro 记忆（`sprint-strip-standing-hmw-keep-map.md`、`check-dsh-subdoc-relative-links.md`）。
