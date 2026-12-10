# Sprint Backlog — Sprint 34 (occam-cleanup)

> Started: 2026-12-10 | Branch: sprint-34-occam-cleanup | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 34 Developer
> Now: 已收官归档（2026-12-10 18:55+08:00；合入 main @ `e1ed9e2`，版本暂保 `0.8.1`；待 PO 确认打 tag、归档子会话与删工作树）
> Waiting for PO: None

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 轻量化主干与三层注入闭环：移除 Claude 专属冗余组件、将看板约定精简归入 Memory、瘦身三份日志模板并统一切齐双端承诺／护栏／风险注入，让插件只留清晰主干且新模板在双端校验与看板中端到端自洽。 |
| --- | --- |

按 PO「奥卡姆剃刀」原则合并清理四项；`second-opinion` 与 `advisor.md` 已交 Supporter 基于 `tag v0.8.1` 迁往 `seapawn-plugins`；`rock mass.harness` 的旧 DoD 列名反馈待本冲刺合并并升级本机插件后发送。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 活文件旧路径与旧列名清零 | `Q1`（二手：全仓 `git grep` 基线摸排）移除 `agents/advisor.md`、`claude-skills/`、`docs/project-agents*.md` 与 `board/board-log.md` 后，排除只读历史归档（`scrum/documents/`、`CHANGELOG.md`、`ProductBacklog.md §3.2` 及收官前保留题面的 `ProductBacklog.md §3.1 PBI-120..123` 与本冲刺日志），全仓活文件是否零残留旧路径／旧列名／旧标题，且 `plugins/ideo-scrum/board/` 仅余 `scrum-board-template.html`？ |
| 双端 hook 破坏性切换与风险注入同构 | `Q2`（一手 + 二手：Sprint 33 `awk` 单字节字符类记忆 + 双端状态机对读）`commitments.sh`（POSIX `sh` + `LC_ALL=C awk`）与 `dsh/commitments.js` 切为 DoD 仅认 `Guardrail / 护栏`（拒绝旧 `Commitment / 承诺`）并抽取 `Sprint §1.2` 的 `Risk / 风险` 首列后，双端在围栏代码、多级标题、无表、仅占位行、中英表头与多冲刺场景下是否同构，且 `Sprint Risks`／`本期风险` 标签与正式承诺明确区分、不泄漏整张两列表？ |
| §2.1 PBI 列多号与占位解析稳健 | `Q3`（二手：`scripts/board_check/check.py` 表解析器摸排）改为从 `SprintBacklog.md §2.1` 按 `PBI` 列提取并去重后，`check.py` 与 `details/board.md` 能否正确处理 `—`／`——` 跳过、`NEW` 占位、同格多号（如 `PBI-120, PBI-122`）、中英表头，以及本仓两份活日志同步迁至新模板后的 `--render` 校验？ |
| 模板与规约瘦身后自足及分片达标 | `Q4`（一手 + 二手：PO 奥卡姆剃刀定案 + `check_dsh.mjs` 1024/500/8192 预算与 `sprint-kernel` SGEP 逐字节守卫）压短三份模板表头与注释、精简 `board-log.md → skills/memory/details/board.md` 及同步原创 MIT 方法（`risk-questions.md`、`sprint-map.md` 各 `≤ 50` LF 行）后，是否未丢失关键写入契约，且顶层 `description` ≤ 1024、DSH 分片 `< 8192` cp、`sprint-kernel` 的 SGEP 原文摘录逐字节未变？ |

开期与阶段授权记录（`2026-12-10 17:29+08:00`）：PO SeaPawn 授权原话「OK，放行开吧。你们。能配合做完 How 之后向我报告，我来放行。」——授权开启 Sprint 34 并完成 Why / What / How 规划（**未授权** Increment 施工、合并、打标或推送）。定标当时 `§1.1` Sprint Goal 快照：「轻量化主干与三层注入闭环：移除 Claude 专属冗余组件、将看板约定精简归入 Memory、瘦身三份日志模板并统一切齐双端承诺／护栏／风险注入，让插件只留清晰主干且新模板在双端校验与看板中端到端自洽。」

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    U(["PO / AI 角色会话 / Supporter"])
    S1["① 加载精简后的核心插件主干：4 角色 + 3 内核 + Memory（移除 advisor 与 claude-skills）(PBI-121 · Q1)"]
    S2["② 按瘦身后的三份模板开写或维护产品／冲刺／IDEO 日志（3 行纯状态头 + 1–2 行极简注释）(PBI-123 · Q1 · Q4)"]
    S3["③ 双端 hook 注入三层上下文：单行 Commitment/承诺 + DoD Guardrail/护栏 + Sprint §1.2 Risk/风险 (PBI-120 · Q2)"]
    S4["④ 凭 skills/memory/details/board.md 与 board/ 模板从 §2.1 PBI 列生成并校验只读看板 (PBI-122 · Q3 · Q4)"]
    E(["⑤ 轻量化插件在 Claude Code 与 DSH 双端零死链、零旧值稳定运转"])

    U --> S1 --> S2 --> S3 --> S4 --> E
```

| HMW | PBI |
| --- | --- |
| 我们如何能移除 Claude 专属冗余组件与扩展文档，让插件只留跨宿主共用主干且零死链？ | PBI-121 |
| 我们如何能把三份日志模板的表头与注释浓缩至最简骨架，同时完整保留下游写作契约？ | PBI-123 |
| 我们如何能在双端同构下把 DoD 破坏性切为 `Guardrail / 护栏`，并把单冲刺 `§1.2` 风险提醒与正式承诺清晰分开？ | PBI-120 |
| 我们如何能把看板规约精简并入 `skills/memory/details/board.md`，并让写入端与 `check.py` 从 `§2.1` `PBI` 列稳定解析去重？ | PBI-122 |

### 2.2 Refinement

- **轻量化取舍与各 PBI 验收标准**
  - **`PBI-121`（移除 Claude 专属 `agents/advisor.md` 与 `claude-skills/`，PO 已定）**：
    - `AC-121-1`：删除 `plugins/ideo-scrum/claude-skills/project-stakeholder/SKILL.md`（不迁移）、`plugins/ideo-scrum/claude-skills/second-opinion/SKILL.md` 与 `plugins/ideo-scrum/agents/advisor.md`（后两者原文已固定于 `tag v0.8.1` `1e1b715` 并交 Supporter 另行迁往 `seapawn-plugins`），同步删除 `docs/project-agents.md` 与 `docs/project-agents.zh-CN.md`；**保留**本仓自用 `.claude/agents/{veteran-user,first-time-user,public-reader}.md`（`0 B` 改动）。
    - `AC-121-2`：移除 `plugins/ideo-scrum/.claude-plugin/plugin.json` 的 `"skills": ["./claude-skills/"]` 字段；清理 `README.md`、`README.zh-CN.md`、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`、`ATTRIBUTION.md:5`、`scripts/check_docs.py:30`、`scripts/check_dsh.mjs:1126` 合成夹具名与 `scrum/ProductBacklog.md §2.2` L118 中的活引用。
  - **`PBI-120`（双端 commitments 三层列名切齐与 Sprint `§1.2` 风险注入，PO 已定）**：
    - `AC-120-1`：`ProductBacklog.md §1.1 Product`、`§1.2 Product Goal` 与 `SprintBacklog.md §1.1 Sprint Goal` 单行表仍仅认 `Commitment`／`承诺`；`ProductBacklog.md §1.3` DoD 多行表**破坏性切换为仅认 `Guardrail`／`护栏`（拒绝旧 `Commitment`／`承诺`）**，DoD 尾注与 `hooks/hooks.json:2` 描述同步反映护栏与风险口径。
    - `AC-120-2`：当且仅当存在单份活动冲刺日志（`n_sprints == 1`）时，双端从 `SprintBacklog.md` 第 1 章 `§1.2`（标题匹配 `Risk` / `Fear` / `风险` / `恐惧`）的首张合法 `| Risk | ... |` / `| 风险 | ... |` 表抽取首列短文本（跳过空值、`<...>` 占位与任意长度纯横线 `-`/`—`/`–`/`——` 占位行，`small-sprint` 无表或全占位时静默跳过，不泄漏第 2 列 `Question` / `验证问题`；`n_sprints > 1` 时与 `Sprint Goal` 一致抑制单冲刺输出），以独立标签 `Sprint Risks (<sprint-id>): ...` / `本期风险（<sprint-id>）：...` 输出在 `Sprint Goal` 之后（若仅冲刺目标或仅风险已填，亦按五层语种兜底独立输出），复用 `.fp` 指纹去重与代码围栏／第 1 章边界守卫（补入 `Context` / `背景` / `上下文` 越界词）。
    - `AC-120-3`：`plugins/ideo-scrum/hooks/commitments.sh`（POSIX `sh` + 单趟 `LC_ALL=C awk`，`[...]` 字符类内严禁出现任何 UTF-8 字面字节或非 ASCII 八进制字节，零 `find` 命令）与 `dsh/commitments.js` 输出逐字节同构；`scripts/check_dsh.mjs` 更新既有 DoD 夹具并新增旧列名拒绝、`Sprint Risks`／`本期风险`、双破折号 `——` 跳过、仅 `护栏`／仅 `风险` 语种识别等回归用例；同步中英文 `README*.md`、`docs/maintaining*.md`、`docs/glossary.md`、`skills/memory/`。
  - **`PBI-122`（保留 `board/` HTML 模板、`board-log.md` 精简迁入 `skills/memory/details/board.md` 并切 `§2.1` `PBI` 列解析，PO 已定）**：
    - `AC-122-1`：`plugins/ideo-scrum/board/` 目录仅保留 `scrum-board-template.html`（`package.json` `files` 保持覆盖）；删除 `plugins/ideo-scrum/board/board-log.md`，新建精简版 `plugins/ideo-scrum/skills/memory/details/board.md`（完整保留发现优先级与 `git for-each-ref` + `ls-tree -z` 跨分支规则、JSON 字段表、`★` 逐字照抄、`\u003c` 转义与复制替换步骤，并明写 `§2.1` `PBI` 列多号切分与 `—`/`NEW` 省略规则，保证写入端与 `check.py` 100% 对齐）。
    - `AC-122-2`：更新 `memory/SKILL.md:97`、`scrum-kernel/SKILL.md:35`、`commands/supporter.md:21`、`scrum-board-template.html:3,7,195,265`、`scripts/board_check/check.py:31,633,678`、`scripts/check_dsh.mjs:296,315`、`scripts/stranger_test/driver.py:1092`、`README*.md:149`、`docs/maintaining*.md:59`、`docs/glossary.md:20`、`.gitignore:11` 与 `ProductBacklog.md:116`，活文件 `board-log` 清零。
    - `AC-122-3`：`details/board.md` 与 `scripts/board_check/check.py` 改为在 `SprintBacklog.md §2.1` 中按表头定位 `PBI` 列提取选中条目并保序去重：忽略代码围栏与非目标表、防护缺列短行、跳过空值/`<...>`/纯横线（`-`/`—`/`–`/`——`）、支持同格多号（逗号／顿号／斜杠／分号／`<br/>` 分隔），遇未登记临时占位 `NEW`（`NEW-<n>`）不入 `items` 并在 `check.py` 输出非阻塞 warning；同步 `scripts/board_check/fixtures/**` 与 `selftest`。
  - **`PBI-123`（瘦身三份日志模板并收口全仓活引用，PO 已定）**：
    - `AC-123-1`：`sprint-backlog-template.md` 与 `ideo-backlog-template.md` 顶部引言压为 3 行纯状态（首行元数据、`Now`、`Waiting for PO`），`product-backlog-template.md` 顶部压为 1 行纯元数据（无 `Now`/`Waiting for PO`）；三份模板所有 `<!-- ... -->` 注释统一压至 1–2 行极简提示，删除重复规约与反 POV／分组／投票等防御性废话。
    - `AC-123-2`：`product-backlog-template.md` 切为 `§1.3` `Guardrail | Signal` / `Guardrail | Standard`（中文 `护栏 | 信号` / `护栏 | 标准`）、`## 2. Context`（含 `### 2.1 Stakeholders` + `### 2.2 Architecture`）、`§3.1` 第 7 列 `Refinement`（中文 `精化`）。
    - `AC-123-3`：`sprint-backlog-template.md` 切为 `§1.2` 2 列 `| Risk | Question |`（中文 `| 风险 | 验证问题 |`）、`§2.1 Map` Mermaid `flowchart TD`（节点挂 `PBI-xxx`）+ 2 列 `| HMW | PBI |`（中英同头）、`§2.2 Refinement` 自由按 Scrum 书写（不设表）、`§3 How` 删除 `**Key choices**` 与 `**Risks and open points**` 固定小标题、`## 4. Increment notes` 改为 `## 4. Increment`。
    - `AC-123-4`：同步 `risk-questions.md` 与 `sprint-map.md`（均保持 `≤ 50` LF 行、Bookmark Checker 中立示例与通用 `UTC`）、`sprint-kernel/SKILL.md:28-29`（SGEP 内联原文摘录 `0 B` 改动）、`skills/memory/`（`SKILL.md` 与相关 `details/*.md`）、`commands/developer.md:33`、`README*.md`、`docs/quick-start*.md`、`docs/glossary.md` + `scripts/check_docs.py:38`、`scripts/stranger_test/{verify.py,driver.py}`，并在施工阶段把本仓 `scrum/ProductBacklog.md` 与本文件 `scrum/sprint-34-occam-cleanup/SprintBacklog.md` 原子迁至新模板结构。

- **完整完成的定义（DoD）与本期核验重点**：完整适用 `../../ProductBacklog.md#13-definition-of-done`（不豁免任何适用标准）。本期重点核验：① 活文件旧路径／旧列名／旧标题清零（`Q1`）；② `commitments.sh` 与 `dsh/commitments.js` 逐字节同构及 `LC_ALL=C awk` 字符类纯 ASCII 卫生（`Q2`）；③ `board_check` `§2.1` `PBI` 列解析、多号去重与本仓双活日志迁移后的离线看板 `--render`（`Q3`）；④ 顶层 `description` ≤ 1024、DSH 分片 `< 8192` cp、两篇原创 MIT 方法 `≤ 50` LF 行及第三方摘录零改动（`Q4`）。
- **Test 校验方法与通过线（施工前冻结）**：
  1. **Shell / Hook 卫生与语法**：`sh -n plugins/ideo-scrum/hooks/commitments.sh` `RC=0`；脚本核验纯 LF（0 `CR`）、无 UTF-8 BOM、零 `find` 命令调用、`LC_ALL=C awk` 的 `[...]` 字符类内 0 非 ASCII 字节与 0 `\200–\377` 八进制字节。
  2. **Claude 插件清单与结构校验**：`claude plugin validate --strict plugins/ideo-scrum` `RC=0`；因改动 `plugin.json`、`hooks/` 并删除 `agents/` 与 `claude-skills/`，必派 `plugin-dev:plugin-validator`（显式 `model: haiku`）达到 **0 阻塞错误**。
  3. **DSH 契约、双端 hook 同构与打包核验**：`node --test scripts/check_dsh.mjs` 全部通过（含本仓实盘双端输出逐字节一致、旧 DoD `Commitment/承诺` 拒绝、新 `Guardrail/护栏` + `Sprint Risks/本期风险` 注入、分片 `< 8192` cp、`sprint-kernel` SGEP 摘录逐字节未变）；`npm pack --dry-run --json --ignore-scripts` 确认 `board/board-log.md`、`claude-skills/`、`agents/`、`hooks/` 不入包且 `board/scrum-board-template.html`、`skills/memory/details/board.md` 在包内。
  4. **双语文档与术语对等校验**：`python -X utf8 -I scripts/check_docs.py` `errors: []` 且 `python -X utf8 -I scripts/check_docs.py --selftest` 全过。
  5. **看板解析自测与本仓渲染核验**：`python -X utf8 -I scripts/board_check/check.py selftest` 全过；基于迁入新模板后的本仓 `ProductBacklog.md` 与 `SprintBacklog.md` 生成临时看板（测试后清理，不污染工作树）跑 `check.py check --project . --page <tmp> --render`，要求 `errors: []` 且 `--render` `ok: true`（`fail: false`）。
  6. **陌生人测试脚本离线自测**：`python -X utf8 -I scripts/stranger_test/driver.py selftest` `selftest: "ok"`（默认不跑无头 CLI 会话，除非 PO 另行点名）。
  7. **只读红线、全仓活文件旧值 grep 清零与脱敏扫描**：
     - `git diff 66dc7a7 --` 核验全部 38 篇 Bootleg 方法整文件、其余 5 篇未触碰原创 MIT 方法整文件、5 篇 `IDEO-modes/*.md`、SG2020/SGEP 摘录、`scrum/documents/**`、`CHANGELOG.md`、`AGENTS.md`、`CLAUDE.md`、`.claude/agents/*.md`、`dsh/index.js`、`dsh/chunks.js` 及 `plugin.json`/`package.json` 版本号（`0.8.1`）均为 **`0 B` 改动**；
     - 区分大小写运行 `git grep` 扫描 18 项退休字面量（`advisor.md`、`second-opinion`、`project-stakeholder`、`claude-skills`、`project-agents`、`board-log`、`Increment notes`、`增量笔记`、`Key choices`、`Risks and open points`、`Map step`、`地图落点`、`> Full Definition of Done:`、`Commitment | Signal`、`Commitment | Standard`、`承诺 | 信号`、`承诺 | 标准`、`Premise that must hold`）：排除只读历史与本期题面区——`scrum/documents/**`、`CHANGELOG.md`、`scrum/sprint-34-occam-cleanup/SprintBacklog.md`（单独核验其迁后 3 行表头、`§1.2`、`§2.1`、`§3` 与 `## 4. Increment` 结构自身零旧标记）、`scrum/ProductBacklog.md` 的 `L135+`（`§3.1` 活动题面备注与 `§3.2` 历史完成记录；**`ProductBacklog.md` 前 134 行仍纳入 0 命中检查**），以及 `scripts/check_dsh.mjs` 用拆分字面量构造的负例——其余全仓活文件 **0 命中**，且 `plugins/ideo-scrum/board/` 下仅余 `scrum-board-template.html`；
     - 提交前全仓扫描私有提供方地址、凭据、密钥与 `token` 查询串 零命中。

阶段授权边界记录（`2026-12-10 17:29+08:00`）：What 精化范围随 PO 开期授权锁定，允许推进至 `## 3. How` 方案起草；未授权进入 `## 4. Increment` 施工。

## 3. How

### 3.1 精确改动清单（删除 6 ／ 新增 2 ／ 修改 41，不含只读文件）

#### A. 删除文件（6 个；`plugins/ideo-scrum/agents/` 与 `plugins/ideo-scrum/claude-skills/` 目录随之清空移除）

| 路径 | 现行行数 | 归属 | 说明 |
| --- | --- | --- | --- |
| `plugins/ideo-scrum/agents/advisor.md` | 37 | `PBI-121` | 原文已固定于 `tag v0.8.1`（`1e1b715`）交 Supporter 迁往 `seapawn-plugins` |
| `plugins/ideo-scrum/claude-skills/second-opinion/SKILL.md` | 48 | `PBI-121` | 同上，从本仓移除 |
| `plugins/ideo-scrum/claude-skills/project-stakeholder/SKILL.md` | 87 | `PBI-121` | 直接删除、不迁移（本仓 `.claude/agents/*.md` 保留不动） |
| `docs/project-agents.md` | 59 | `PBI-121` | 移除 Claude 专属项目 Agent／参谋指南英文页 |
| `docs/project-agents.zh-CN.md` | 59 | `PBI-121` | 移除对应中文页 |
| `plugins/ideo-scrum/board/board-log.md` | 74 | `PBI-122` | 删除原 14.7 KB 看板长文，精简迁入 `skills/memory/details/board.md`；`board/` 仅留 `scrum-board-template.html` |

#### B. 新增文件（2 个，含本冲刺日志）

| 路径 | 目标规模 | 归属 | 说明 |
| --- | --- | --- | --- |
| `scrum/sprint-34-occam-cleanup/SprintBacklog.md` | 本文件 | Sprint 34 | 规划期按 `v0.8.1` 模板落盘；施工阶段 `W7` 原子迁至新版冲刺模板 |
| `plugins/ideo-scrum/skills/memory/details/board.md` | `48–58` LF 行（约 `4.2–5.2 KB`） | `PBI-122` | 看板最小写入与校验契约（相对路径锚定 `skills/memory/` 根目录） |

#### C. 修改文件（41 个，精确到 `splitlines()` 行数、触及行号与改动点）

| 路径 | 现行行数 | 触及行号 | 归属 | 精确改动点 |
| --- | --- | --- | --- | --- |
| `plugins/ideo-scrum/.claude-plugin/plugin.json` | 8 | `L6-L7` | `PBI-121` | 删除 `L7` `"skills": ["./claude-skills/"]` 及 `L6` 尾逗号，`version` 保持 `"0.8.1"` |
| `plugins/ideo-scrum/hooks/hooks.json` | 27 | `L2` | `PBI-120` | `L2` `"description"` 同步为 `section 1.3 DoD guardrails`、`open Sprint Goal` 与 `section 1.2 Sprint Risks`；命令保持 `sh "${CLAUDE_PLUGIN_ROOT}/hooks/commitments.sh"; exit 0` |
| `plugins/ideo-scrum/hooks/commitments.sh` | 793 | `L2-L3, L450-L456, L482-L487, L567-L574, L604-L763` | `PBI-120`, `PBI-123` | ① `is_past_ch1` 简化 `increment notes` 为 `increment` 并补 `context` 与八进制 `背景`/`上下文`；② DoD `section=="dod"` 表头仅认 `护栏`/`Guardrail`（拒认 `承诺`/`Commitment`）；③ Sprint `§1.2`（标题含 `risk(s)`/`fear`/`风险`/`恐惧`）复用表状态机认首列 `风险`/`Risk`（要求 `first_two_cells($0) && __has_c2`，`leave_table()` 仅在 `got_row` 时锁 `done_sub["risks"]`），抽首列短文本并跳过空/`<...>`/`^(-|\342\200\224|\342\200\223)+$`（含中文双破折号 `——`）；④ `L666-L736` 保存 `s_key`/`risk_key` 并在 `awk END` 与外层 `sh` 同步按五层键 `p_key→g_key→dod_key→s_key→risk_key`（`承诺\|护栏\|风险` 判中文）连接分隔符、放开仅冲刺非空门禁、更新 DoD 护栏尾注并追加 `Sprint Risks (<id>):` / `本期风险（<id>）：`；全程纯 LF、无 BOM、零 `find` 命令、`[...]` 字符类 100% 纯 ASCII |
| `dsh/commitments.js` | 309 | `L40-L44, L86-L106, L148-L153, L195-L305` | `PBI-120`, `PBI-123` | 与 `commitments.sh` 逐字节同构：`isPastChapter1` 简化 `increment` 并补 `context`/`背景`/`上下文`；DoD 仅认 `护栏`/`Guardrail`；`logCommitments(path, true)` 新增 `risks` 数组抽取 `§1.2` `Risk`/`风险` 首列（跳过 `/^(?:-|—|–)+$/`）；将单冲刺读取上移至空值门禁与 `key`/`zh`/`sep` 初始化之前，使五层语种兜底、输出标签与 DoD 尾注 100% 同构 |
| `plugins/ideo-scrum/board/scrum-board-template.html` | 664 | `L3, L7, L195, L265` | `PBI-122` | 4 处 `board-log.md` 引用统一改为 `skills/memory/details/board.md`（`L3` 同步删去 `, beside this file`；`L195` 占位 JSON 行与 `scripts/board_check/check.py:31` 逐字一致）；CSS 样式与 DOM 渲染逻辑 `0 B` 改动 |
| `plugins/ideo-scrum/template/product-backlog-template.md` | 63 | `L1-L63` | `PBI-120`, `PBI-123` | 表头压为 1 行纯元数据（删 `L4`）；注释压为 1–2 行；`§1.3` 改 `Guardrail \| Signal` 与 `Guardrail \| Standard`；`## 2. Architecture` → `## 2. Context`，`### 2.2 Map` → `### 2.2 Architecture`；`§3.1` 第 7 列 `Notes` → `Refinement` |
| `plugins/ideo-scrum/template/sprint-backlog-template.md` | 62 | `L1-L62` | `PBI-122`, `PBI-123` | 表头压为 3 行纯状态（首行收敛为 `Started \| Branch \| PO \| SM \| Dev`，删 `L6-L7`，去 `Now` 行尾规约赘述）；全部注释压为 1–2 行并去反 POV／分票废话；`§1.2` 改 2 列 `\| Risk \| Question \|`；`§2.1` 改 Mermaid 挂 `PBI-xxx` + 2 列 `\| HMW \| PBI \|`（注释明写 `—` 跳过、多号逗号分隔、`NEW` 暂占位不进看板 `items`）；`§2.2` 自由按 Scrum 书写；`§3` 删 `**Key choices**` 与 `**Risks and open points**`；`## 4. Increment notes` → `## 4. Increment` |
| `plugins/ideo-scrum/template/ideo-backlog-template.md` | 29 | `L1-L29` | `PBI-123` | 表头压为 3 行纯状态（首行收敛为 `Opened: <date> \| Question: <question> \| For: ... \| Owner: <who>`、`Now:`、`Waiting for PO:`，删 `L6-L9`）；5 章注释各压为 1 行 |
| `plugins/ideo-scrum/skills/ideo-kernel/methods/risk-questions.md` | 44 | `L18-L44` | `PBI-120`, `PBI-123` | 同步 `§1.2` 2 列 `\| Risk \| Question \|` 写法（Bookmark Checker 示例改为 2 列表，补一句首列短语供 hook 注入）；严守 `≤ 50` LF 行与通用 `UTC` |
| `plugins/ideo-scrum/skills/ideo-kernel/methods/sprint-map.md` | 56 → `≤ 50` | `L18-L56` | `PBI-122`, `PBI-123` | 将现行 56 行压至 `≤ 50` LF 行：同步 `§2.1` Mermaid 节点挂 `(PBI-xxx)` + 紧随 2 列 `\| HMW \| PBI \|` 表（中英同头、`—` 跳过、同格多号、`NEW` 未登记占位在看板抽取时省略、看板按 `PBI` 列保序去重），保持 Bookmark Checker 中立示例 |
| `plugins/ideo-scrum/skills/scrum-kernel/SKILL.md` | 115 | `L27, L35-L36` | `PBI-122` | `L35` `../../board/board-log.md` → `../memory/details/board.md`；校准 `L27` `rules-layer: off` 时豁免 `../memory/*` 而保留 `../../board/scrum-board-template.html`（YAML `description` `0 B` 改动） |
| `plugins/ideo-scrum/skills/sprint-kernel/SKILL.md` | 87 | `L28-L29, L40` | `PBI-123` | `L28` 同步 `§1.2` 2 列 `Risk \| Question`；`L29` 与 `L40` 将 HMW 归位到 `§2.1 Map` 的 `\| HMW \| PBI \|` 表（引出／对应选中 PBI），`§2.2 Refinement` 改为纯粹按 Scrum 精化并删去 `(no mandatory POV copy, grouping, or voting)` 赘语；**`L67-L87` 内联 SGEP 摘录与 YAML `description` `0 B` 改动** |
| `plugins/ideo-scrum/skills/memory/SKILL.md` | 110 | `L8, L25, L37, L40, L46, L48, L55, L57, L58, L62, L97` | `PBI-120`, `PBI-122`, `PBI-123` | `L8, L62` `Increment notes` 章节名改 `chapter 4 (Increment)`（保留规则句柄 `increment-notes`）；`L25` `1.3 DoD anchors in a Guardrail column`；`L37` `2.2 Architecture`；`L40, L46, L48` `Notes` → `Refinement`；`L55` `1.2 Risk \| Question`；`L57`（`select-items`）写 `2.1` Sprint Map + `\| HMW \| PBI \|` 表；`L58`（`refinement`）去掉 `using lightweight HMWs (no mandatory POV or voting)`，回归纯 Scrum 精化；`L97` `Read ../../board/board-log.md first.` → `Read details/board.md first.`（YAML `description` `0 B` 改动） |
| `plugins/ideo-scrum/skills/memory/details/goal-fixed.md` | 32 | `L14, L19, L28` | `PBI-120`, `PBI-123` | `L14` `chapter 4 (Increment)`；`L19, L28` `§1.3` 列名改 `Guardrail`（`护栏`）并补一句 commitments hook 同时提示单开冲刺 `§1.2` `Risk`（`风险`）列（非承诺） |
| `plugins/ideo-scrum/skills/memory/details/product-log.md` | 29 | `L9, L20, L23` | `PBI-123` | `L9, L23` 第 7 列 `Notes` → `Refinement`；`L20` `section 2.2 Architecture` |
| `plugins/ideo-scrum/skills/memory/details/sprint.md` | 68 | `L15, L19, L41` | `PBI-123` | `L15` 去掉把 `Key choices` / `Risks and open points` 当固定小标题的表述（保留方案涵盖取舍与风险）；`L19` 将 HMW 措辞归位到 `§2.1` 地图与 `\| HMW \| PBI \|` 对照表、不强绑进 `§2.2` 精化；`L41` 对齐新精化写法 |
| `plugins/ideo-scrum/skills/memory/details/refinement.md` | 15 | `L11-L12` | `PBI-123` | `L11` 承接 `§2.1` 地图与 `\| HMW \| PBI \|` 表；`L12` 将 HMW 从 `§2.2` 精化步骤移除，改为按 Scrum 展开未决取舍与歧义（删去强制 HMW 及去分组／投票防御语） |
| `plugins/ideo-scrum/skills/memory/details/ideo-ending.md` | 29 | `L8` | `PBI-123` | `a Sprint's chapter 4 (Increment), section 2.2 refinement, or the product log's Refinement column` |
| `plugins/ideo-scrum/skills/memory/details/names.md` | 33 | `L29, L32` | `PBI-123` | 两处 `Increment notes` 章节名更新为 `chapter 4 (Increment)` |
| `plugins/ideo-scrum/skills/memory/details/flow-maps.md` | 90 | `L17, L22, L33` | `PBI-123` | `L17` `product, context, items`；`L22` `Increment: build and record notes`；`L33` `Sprint Map / HMW in 2.1` |
| `plugins/ideo-scrum/commands/supporter.md` | 41 | `L21-L22` | `PBI-122`, `PBI-123` | `L21` `board/board-log.md` → `details/board.md`；`L22` `status and refinement`（YAML `description` `0 B` 改动） |
| `plugins/ideo-scrum/commands/developer.md` | 43 | `L33` | `PBI-123` | `L33` 对齐 `sprint.md:15`（去固定小标题暗示，YAML `description` `0 B` 改动） |
| `README.md` | 198 | `L149, L155, L165, L192, L194` | `PBI-120`–`123` | `L149` `board-log.md` → `skills/memory/details/board.md`；`L155` `Commitment (承诺)` → `Guardrail (护栏)` 并补单开冲刺 `§1.2` `Risk (风险)` 提示；删 `L165` `project-agents.md` 项；`L192` `board template in board/`；`L194` 删 `project-agent guide,` |
| `README.zh-CN.md` | 198 | `L149, L155, L165, L192, L194` | `PBI-120`–`123` | 与 `README.md` 逐节逐项严格对称（确保 `check_docs.py` 行／列表／链接数一致） |
| `docs/quick-start.md` | 89 | `L78, L89` | `PBI-121`, `PBI-123` | `L78` `sprint log's Increment notes` → `sprint log's Increment chapter`；删 `L89` `project-agents.md` 末条列表项 |
| `docs/quick-start.zh-CN.md` | 89 | `L78, L89` | `PBI-121`, `PBI-123` | 与 `docs/quick-start.md` 同步：`L78` `冲刺日志的第 4 章（Increment）`；删 `L89` 末条列表项 |
| `docs/maintaining.md` | 59 | `L11, L17, L59` | `PBI-120`, `PBI-122` | `L11` `board template`；`L17` 更新为 `Guardrail` (`护栏`) 列与单开冲刺 `§1.2` `Risk` (`风险`) 列；`L59` `board-log.md` → `details/board.md` |
| `docs/maintaining.zh-CN.md` | 59 | `L11, L17, L59` | `PBI-120`, `PBI-122` | 与 `docs/maintaining.md` 同步 |
| `docs/glossary.md` | 61 | `L11-L20, L47` | `PBI-120`, `PBI-122`, `PBI-123` | `L12` 五章 `Increment`；`L14` 第 7 列 `refinement` / `精化`；`L15` 单行 `Commitment` 与 `§1.3` `Guardrail` (`护栏`) 区分；`L17` 词条 `Increment notes` / `增量笔记` → `Increment` / `增量（第 4 章）`；`L19` `2.2 Architecture` 与 `2.1 HMW \| PBI`；`L20` 链至 `details/board.md`；`L47` `commitments hook` 补 `Guardrail` 与 `Sprint Risks` |
| `ATTRIBUTION.md` | 93 | `L5` | `PBI-121` | `L5` 删 `、agent 定义`（插件内已无 `agents/`） |
| `.gitignore` | 28 | `L11` | `PBI-122` | 注释 `插件的 board/board-log.md` → `插件的 skills/memory/details/board.md` |
| `scripts/check_docs.py` | 346 | `L30, L38` | `PBI-121`, `PBI-123` | `L30` 从 `PAIRS` 移除 `("docs/project-agents.md", "docs/project-agents.zh-CN.md")`；`L38` `GLOSSARY_TERMS` 中 `"Increment notes"` → `"Increment"` |
| `scripts/check_dsh.mjs` | 1185 | `L296, L315, L506-L594, L680-L805, L950-L1009, L1126` | `PBI-120`–`123` | `L296` `moved.board` 改 `['scrum-board-template.html']`，`L315` 禁旧表补 `board-log\.md`；夹具 DoD 表头切为 `Guardrail`/`护栏`、`## 2. Context`、`L780` `'## 4. Increment'`，并补旧 `Commitment/承诺` DoD 表头拒绝负例（拆分字面量构造防 grep 命中）、`Sprint §1.2` `Risk`/`风险` 双端同构正反例（含多冲刺抑制、空/占位/`—`/`——` 跳过、仅 `护栏`/仅 `风险` 中文识别）；`L1126` 38 字符合成名改 `'synthetic-clamped-budget-kernel-module'` |
| `scripts/board_check/check.py` | 1885 | `L31, L592-L596, L633, L678, L873-L875, L1474, L1582-L1624` | `PBI-122`, `PBI-123` | `L31` `PLACEHOLDER` 同步 `skills/memory/details/board.md`，`L633, L678` 更新注释／提示；新增 `sprint_selected_items(body, ident)` 按 `§2.1` `PBI` 列解析去重并在 `check_data()` 统一输出 `sprint_warnings`；保留 `_git_branches` 的 `git for-each-ref --sort=refname --format=%(refname)%09%(objectname)%00 refs/heads` 与 `git ls-tree -z <40sha>` 不变；更新 `M8`（含 `L1593, L1602` `\| HMW \| PBI \|` 与 `L1612` `## 4. Increment`）及新增 `§2.1` 多号／`—`／`NEW`／短行 `selftest` |
| `scripts/board_check/fixtures/acme/scrum/ProductBacklog.md` | 46 | `L15, L19, L34` | `PBI-120`, `PBI-123` | `L15` `\| 护栏 \| 标准 \|`；`L19` `# 二、Context`（保留 `## 2.2 架构`）；`L34` 第 7 列 `精化` |
| `scripts/board_check/fixtures/acme/scrum/sprint-01-alpha/SprintBacklog.md` | 58 | `L3-L7, L15-L20, L30-L33, L46-L53` | `PBI-122`, `PBI-123` | 3 行表头；`§1.2` `\| 风险 \| 验证问题 \|`；`§2.1` `\| HMW \| PBI \|`；删 `**Key choices**`；`## 4. Increment` |
| `scripts/board_check/fixtures/acme/scrum/sprint-02-beta/SprintBacklog.md` | 53 | `L3-L7, L15-L20, L30-L36, L47` | `PBI-122`, `PBI-123` | 英文夹具同步 3 行表头、`§1.2` `\| Risk \| Question \|`、`§2.1` `\| HMW \| PBI \|`、`L36` `See Definition of Done:`、`## 4. Increment` |
| `scripts/board_check/fixtures/blank/scrum/ProductBacklog.md` | 27 | `L21` | `PBI-123` | `L21` 第 7 列 `备注` → `精化`（注：`acme/scrum/ideo-checkout-flow/IdeoBacklog.md` 26 行特意保留 4 行分拆 `>` 头部以继续覆盖多行头部解析回归） |
| `scripts/stranger_test/verify.py` | 655 | `L166-L171` | `PBI-123` | `_is_past_chapter_1` 简化 `increment` 并补 `context` 与 `背景\|上下文`；保留 `L325` `git ls-tree -r -z` 不变 |
| `scripts/stranger_test/driver.py` | 1195 | `L1078, L1092` | `PBI-122`, `PBI-123` | `L1078` `Notes` → `Refinement`；`L1092` 注释 `board-log.md` → `details/board.md` |
| `scrum/ProductBacklog.md` | 179 | `L26, L35, L42, L44, L60, L70, L116-L118, L123, L127, L135-L138` | `PBI-120`–`123` | 原子自迁：`L26, L35` `承诺` → `护栏` 并去掉 `L42` 过渡暂留括号注；`L44` `## 2. Context`；`L60` `### 2.2 Architecture`（`L70` 图节点 `Context`）；`L116` `board-log.md` → `skills/memory/details/board.md`，`L117` 补护栏与风险提示，删 `L118` `专属扩展能力` 行；`L123, L127` `备注` → `精化`；`L135-L138` 填入 `PBI-120–123` 确认规模（`§3.2` `L140+` 历史完成记录文字不动） |

*(注：`scrum/sprint-34-occam-cleanup/SprintBacklog.md` 自身在施工 `W7` 同步迁至新版冲刺模板，计入上方 B 类新建并原地升级，故修改存量文件共 41 个、新建 2 个、删除 6 个。)*

**绝对只读护栏（施工阶段整文件 `0 B` 改动）**：
- 全部 38 篇 d.school Bootleg 2018 方法整文件（CC BY-NC-SA 4.0）、其余 5 篇未触碰原创 MIT 方法整文件（`end-state-goal.md`、`scope-the-challenge.md`、`cross-domain-reference-scan.md`、`independent-solution-sketches.md`、`interaction-storyboard.md`）与 5 篇 `plugins/ideo-scrum/skills/ideo-kernel/IDEO-modes/*.md`；
- SG2020 / SGEP 原文摘录（`scrum-kernel/assets/**`、`scrum-kernel/references/**`、`sprint-kernel/events/**` 及 `sprint-kernel/SKILL.md:67-87` 内联 `Sprint Backlog` 原文摘录）；
- `scrum/documents/**` 历史归档、`CHANGELOG.md`、`AGENTS.md`、`CLAUDE.md`、`.claude/agents/{veteran-user,first-time-user,public-reader}.md`；
- `plugins/ideo-scrum/.claude-plugin/plugin.json` 与 `package.json` 的 `version`（保持 `"0.8.1"`），以及 `dsh/index.js`、`dsh/chunks.js`、`package.json`、`cordis.patch.yml`、`dsh/locale/*.json`（均已核实无需改动，保持 `0 B`）；顶层 `SKILL.md` YAML `description` 保持单行双引号 JSON 兼容 `≤ 1024` 字符且不重新引入 Sprint 31 删除的旧英文 discipline 短名。

---

### 3.2 四处关键接口与大纲（供 `outline-first` 审定）

#### 1. `commitments.sh` & `dsh/commitments.js` 三层解析规则与双语注入样张（`PBI-120`）

- **解析状态机契约（CC 单趟 `LC_ALL=C awk` 与 DSH JS 100% 同构）**：
  1. **围栏与第 1 章边界**：维持 CommonMark ```` ``` ```` / `~~~`（0–3 前导空格、同字符等长或更长闭合）跳过；`ProductBacklog.md` 遇第 2 章及以上标题（编号 `2..9` / `二..十`，或无编号 `<= H2` 的 `context | architecture | stakeholders | product backlog items | backlog items` / `背景 | 上下文 | 架构 | 利益相关者`）置 `past_ch1 = 1`；`SprintBacklog.md` 遇编号 `2..9` / `二..十` 或无编号 `<= H2` 的 `what | how | increment | test` 置 `past_ch1 = 1`。
  2. **三层表头识别**：
     - **单行承诺表**（`Product §1.1`、`Product Goal §1.2`、`Sprint §1.1`）：仅认 `^\|[ \t]*(Commitment|承诺)[ \t]*\|[ \t]*(.*?)[ \t]*\|[ \t]*$`，取每节首条非空且非 `<...>` 行，同时记录 `s_key` 供语种兜底。
     - **产品 DoD 多行表**（`Product §1.3`）：表头第 1 格**仅认精确 `Guardrail` 或 `护栏`**（旧 `Commitment` / `承诺` 直接落入 `skip_tbl` 静默跳过，不报错、不回退），第 2 格按 `Signal/信号` → `Outcome Done`、`Standard/标准` → `Output Done`、其余 → `DoD` 归类；每个子块取首张含有效数据行的表。
     - **冲刺风险两列表**（`Sprint §1.2`，仅当 `n_sprints == 1` 时读取）：第 1 章内标题非 `Sprint Goal/冲刺目标` 且匹配 `(^|[^a-z])(risks?|fear)([^a-z]|$)`（不区分大小写）或 `风险|恐惧` 时进入 `section = "risks"`；表头第 1 格**仅认精确 `Risk` 或 `风险`** 且存在非空第 2 格（`first_two_cells($0) && __has_c2`），下一行为合法分隔行 `SEPARATOR_ROW_RE`；数据行同样要求至少 2 格（1 格残行忽略），仅抽取第 1 格短文本（忽略第 2 格），跳过空串、`^<.*>$` 及任意长度纯横线占位（`awk` 为 `^(-|\342\200\224|\342\200\223)+$`，JS 为 `/^(?:-|—|–)+$/`，覆盖中文输入法 `——`）；`leave_table()` 仅在 `got_row == 1` 时锁定 `done_sub["risks"]`，取 `§1.2` 首张含有效数据行的表。
  3. **五层语种同步兜底与空库退路**：`dsh/commitments.js` 将单冲刺发现与读取上移至空值门禁前，与 `commitments.sh`（`awk END` 及外层 `sh` 组装）统一按首个非空字段的表头键（优先级 `product.key → productGoal.key → dod.key → sprintGoal.key → risks.key`）判定，`key ∈ {承诺, 护栏, 风险}` 为中文（`：`/`；`/`（...）`），否则为英文（`: `/`; `/` (...)`）；若五类字段全空则不输出任何内容（`n_sprints > 1` 且产品日志三项全空时亦保持静默）。`commitments.sh` 严守纯 LF、无 BOM、零 `find` 命令，所有 `[...]` 字符类仅含纯 ASCII 字节，非 ASCII 标点／汉字一律置于括号外。

- **中文注入精确样张（以本仓 Sprint 34 实盘为例）**：
  ```text
  本项目日志里的承诺（原文）：
  Product：IDEO-Scrum——面向单人与 AI 协同的跨宿主方法论插件，以 Scrum Sprint 为唯一交付主轨、IDEO 五模式为按需探索工具箱，引导人与多 AI 会话把项目从想法推进到可验收增量。
  Product Goal：实战可用与机制自洽：让插件在多项目、多会话的真实日常使用中（Claude Code 与 DSH）稳定运转——AI 少靠口述也能守住承诺与角色边界、长会话不因篇幅与检索失控，且 IDEO 探索与 Scrum 交付同样成熟顺手。
  Outcome Done：角色守规约、少靠口述；压缩重开与换端可续接；IDEO 先发散、助拍板；凭公开文档可走通首冲刺
  Output Done：源文忠实与授权合规；自足、无死链与旧值；双端共正文且校验通过；日志看板同步、零泄密
  （DoD 护栏的信号与标准细则见 scrum/ProductBacklog.md §1.3）
  Sprint Goal（sprint-34-occam-cleanup）：轻量化主干与三层注入闭环：移除 Claude 专属冗余组件、将看板约定精简归入 Memory、瘦身三份日志模板并统一切齐双端承诺／护栏／风险注入，让插件只留清晰主干且新模板在双端校验与看板中端到端自洽。
  本期风险（sprint-34-occam-cleanup）：活文件旧路径与旧列名清零；双端 hook 破坏性切换与风险注入同构；§2.1 PBI 列多号与占位解析稳健；模板与规约瘦身后自足及分片达标
  ```

- **英文注入精确样张**：
  ```text
  Commitments from this project's logs (verbatim):
  Product: Demo CLI: fast daily notes.
  Product Goal: Usable in five seconds: capture without friction.
  Outcome Done: Zero-setup first run; Pipe \| and	tab safe
  Output Done: Offline & strict tests
  (See scrum/ProductBacklog.md §1.3 for full DoD guardrail signals and standards.)
  Sprint Goal (sprint-01-core): Ship single-command note capture.
  Sprint Risks (sprint-01-core): Shell quoting mangles UTF-8 arguments; Slow startup over 50ms
  ```

#### 2. `plugins/ideo-scrum/skills/memory/details/board.md` 大纲与体积预算（`PBI-122`）

- **目标规模**：`48–58` LF 行、`4.2–5.2 KB`（较原 `board-log.md` 74 行 / `14.7 KB` 削减约 65%，零装饰图、零重复说教，100% 保留写入与校验硬契约；内部路径统一锚定 `skills/memory/` 根目录，如模板写作 `` `../../board/scrum-board-template.html` ``、同级细则写作 `` `details/goal-fixed.md` ``）。
- **节标题大纲**：
  1. `# The Scrum board` — 说明本页对应 `one-board`、`board-owns-nothing`、`board-writer`、`board-rules`：从日志只读生成 `scrum/ScrumBoard.html`（模板 `../../board/scrum-board-template.html`），Scrum Sprint 为唯一交付主轨，活动 IDEO 日志按头部 `For:` 作为从属挂件展示。
  2. `## Log discovery and what to read` — 活动路径发现规则（`scrum/ProductBacklog.md`、`scrum/sprint-*/SprintBacklog.md`、单层 `scrum/ideo-*/IdeoBacklog.md`，忽略 `scrum/documents/` 与旧 `scrum/design-*/`；工作区优先，否则用完整 `refs/heads/` + 40 位 SHA 与 `git ls-tree -z` 枚举本地分支最新提交、展示为 `branch <name> @ <7sha>`、同时间戳按分支名字典序决胜）与各日志读取契约（单行 `Commitment`/`承诺` 表；冲刺头部 `> Now:`；冲刺 `§2.1` 首张含 `PBI` 列的合法表按 `,，、/／;；` 或空白/`<br/>` 拆分 `PBI` 格、剥反引号、**跳过空值/`<...>`/纯横线 `-`/`—`/`–`/`——` 及未登记 `NEW`/`NEW-<n>` 占位**并保序去重；冲刺 `§3` 按 `Work item/工作项` + `Done when/完成条件` 定位工作项表并识 `✓`；产品 `§2.2` Mermaid 图与 `§3.1`/`§3.2`；IDEO 首个 `## ` 前 `>` 头部顶层 `|` 切分取 `Question:`/`For:`/`Now:`）。
  3. `## Board JSON schema (board-data)` — 6 行紧凑字段表（`lang`、`generated`、`product`、`items`、`sprints`、`ideos`），显式标明 `★` 逐字机械复制字段、`product.map` 5–8 站主干摘要裁剪与 `note`/`here` 规则、`sprint`/`later`/`next` 分组、工作项名称匹配 PBI 编号计数、以及全部 `<` 转写为 `\u003c`。
  4. `## Writing and checking` — 5 步操作清单（命令复制 `../../board/scrum-board-template.html` → `scrum/ScrumBoard.html`、仅替换 `<script type="application/json" id="board-data">` 内单行占位符且不动模板其余任何字节、转义 `\u003c`、核对 `★` 逐字一致／`target` 三态挂点／浏览器非报错渲染）。

#### 3. `scripts/board_check/check.py` 的 `§2.1` `| HMW | PBI |` 解析规则（`PBI-122` & `PBI-123`）

- **函数替换**：以 `sprint_selected_items(text, sprint_id="") -> (items_list, warnings_list)` 替代 `read_project()` `L594` 的 `[r[0] for r in table_after(body, r"^#{2,3}\s*2\.1\b") if r and r[0]]`，在 `check_data()` 中通过 `for ident in sorted(P["sprints"]): warnings.extend(P["sprints"][ident]["warnings"])` 无条件输出冲刺级 warning；同时保持 `_git_branches()` / `discover()` / `find_product_log()` 的 `git for-each-ref --sort=refname --format=%(refname)%09%(objectname)%00 refs/heads` 与 `git ls-tree -z <40sha>` 逻辑不变。
- **精确规则**：
  1. **围栏断表与章节定界**：用 `iter_unfenced(text)` 定位首个 `^#{2,3}\s*2\.1\b` 标题，向下扫描至下一个 `^#{1,3}\s+` 标题为止；围栏内 `None` 行作为表块边界刷新缓存（与 `work_item_table()` 一致），围栏块（含 `mermaid` 图与围栏内伪表）全部跳过。
  2. **列名定位**：枚举 `§2.1` 内所有合法 Markdown 表（`is_valid_table(rows)` 且 `len(rows[0]) >= 2`），查找表头含精确 `PBI` 列（`re.fullmatch(r"pbi", cell.strip(), re.I)`）的首张目标表（标准表头为中英同头 `| HMW | PBI |`；不含 `PBI` 列的非目标表跳过）。
  3. **短行防护、多号拆分、跳过符、`NEW` 占位与保序去重**：
     - 对目标表每行先做短行守卫 `if len(r) <= pbi_idx: continue`，防止单列残行触发 `IndexError`。
     - 取 `raw = r[pbi_idx].strip()`，先将 `<br\s*/?>`（不区分大小写）替换为空格并剥除 `<[^>\n]*>` 尖括号模板占位（兼容 `` `<PBI>` `` 或 `PBI-120, <todo>`），再按 `re.split(r"[,，、/／;；]+|\s+", raw)` 切分同格多号。
     - 对每个 token 剥除首尾空白与反引号 `` ` ``，过滤空串与任意长度纯横线（`re.fullmatch(r"[-—–]+", tok)`，覆盖 `-`、`--`、`—`、`——`、`–`）。
     - 若 token 匹配未登记占位 `^NEW(?:-\d+)?$`（不区分大小写）：**不加入 `items`**（与 `details/board.md` 写入端契约一致），并按 `tok.upper()` 去重追加非阻塞 warning：`sprint <id>: section 2.1 PBI column holds unregistered placeholder '<tok>'; register a PBI in ProductBacklog.md section 3.1`。
     - 其余 token 按首次出现顺序去重（`if tok not in seen: seen.add(tok); items.append(tok)`）。

#### 4. 三份日志模板的新版精确骨架（`PBI-123`）

- **`plugins/ideo-scrum/template/product-backlog-template.md`（目标约 46 行）**：
  ```markdown
  # Product Backlog — <product>

  > Product Owner: <name> | Started: <date>

  ## 1. Product

  ### 1.1 Product

  | Commitment | <product statement> |
  | --- | --- |

  <!-- One or two sentences stating what the product is; optional boundary prose below stays outside the commitment. -->

  ### 1.2 Product Goal

  | Commitment | <Product Goal> |
  | --- | --- |

  <!-- One current medium-term value objective; optional vision or notes below stay outside the commitment. -->

  ### 1.3 Definition of Done

  <!-- Standing product-wide guardrails (`Guardrail | Signal` and `Guardrail | Standard`; `护栏 | 信号` and `护栏 | 标准` in Chinese). Hooks inject only the short `Guardrail` (`护栏`) column. -->

  **Outcome Done**

  | Guardrail | Signal |
  | --- | --- |

  **Output Done**

  | Guardrail | Standard |
  | --- | --- |

  ## 2. Context

  ### 2.1 Stakeholders

  <!-- One row per stakeholder role card (`stakeholder-table`). -->

  | Who | What they want | When to summon |
  | --- | --- | --- |

  ### 2.2 Architecture

  <!-- One top-down 5–15 step Mermaid `flowchart TD` from actors to outcome (`architecture-map`); add subsections only where needed. -->

  ## 3. Product Backlog Items

  ### 3.1 Current items

  <!-- Unique `PBI-xxx` IDs (enumeration, not priority); seven columns (`item-columns`, `status-lives-here`). -->

  | # | Title | User story | Place | Status | Size | Refinement |
  | --- | --- | --- | --- | --- | --- | --- |

  ### 3.2 Done and closed

  <!-- Compressed record of completed or closed items, linking archived Sprint logs in `scrum/documents/`. -->

  | # | Title | Result | Source |
  | --- | --- | --- | --- |
  ```

- **`plugins/ideo-scrum/template/sprint-backlog-template.md`（目标约 46 行）**：
  ```markdown
  # Sprint Backlog — Sprint <NN> (<short name>)

  > Started: <date> | Branch: <branch> | PO: <name> | SM: <who> | Dev: <who>
  > Now: <current stage and last Product Owner decision>
  > Waiting for PO: <pending questions separated by semicolons, or None>

  ## 1. Why

  ### 1.1 Sprint Goal

  | Commitment | <Sprint Goal> |
  | --- | --- |

  <!-- One unifying end-state value goal decided by the Product Owner (`methods/end-state-goal.md` in `ideo-kernel`); optional background below stays outside the commitment. -->

  ### 1.2 Risk & Fear Questions

  <!-- 2–5 fragile premises paired with checkable questions (`methods/risk-questions.md`; `风险 | 验证问题` in Chinese; hooks inject `Risk`/`风险`, or skip the table for a `small-sprint`). End chapter 1 with the dated Sprint Goal decision and verbatim §1.1 snapshot (`stage-gates`). -->

  | Risk | Question |
  | --- | --- |

  ## 2. What

  ### 2.1 Map

  <!-- Top-down 5–15 step target-state `flowchart TD` tagging `(PBI-xxx)` on affected nodes (`methods/sprint-map.md`), followed by the `HMW | PBI` table (`—` when none, comma-separated for multiple PBIs, `NEW` before registration omitted from board `items`). -->

  ```mermaid
  flowchart TD
      A(["<Actor>"]) --> S1["1. <Target flow step (PBI-xxx)>"] --> E(["<Realized outcome>"])
  ```

  | HMW | PBI |
  | --- | --- |

  ### 2.2 Refinement

  <!-- Free-form Scrum refinement: settled scope, checkable acceptance criteria, link to `../../ProductBacklog.md#13-definition-of-done` with verification focus, Test pass lines, and the Product Owner's What decision (`refinement`, `tests-criteria-first`). -->

  ## 3. How

  <!-- Full solution plan by the Developer (`how-is-a-plan`; diverge with `IDEO-modes/ideate.md` when choosing among routes), work-item table (`<= 1` session each, `✓ <date>` when done), and the `Go-ahead:` line at the end. -->

  | # | Work item | Output | Done when |
  | --- | --- | --- | --- |

  Go-ahead: <date, who authorized building (or waiting), git reach, and verbatim §1.1 goal snapshot>

  ## 4. Increment

  <!-- Running record of changes, decisions, and handoff context so a fresh session can resume from this log alone (`increment-notes`), ending with the Increment decision. -->

  ## 5. Test

  <!-- Developer checks, independent review, Output Done & AC evidence, Outcome signals, §1.2 risk answers (`yes` / `no` / `not yet observed`), and the Product Owner's close or return decision (`record-the-tests`). -->
  ```

- **`plugins/ideo-scrum/template/ideo-backlog-template.md`（目标约 25 行）**：
  ```markdown
  # IDEO Backlog — <suffix>

  > Opened: <date> | Question: <question> | For: <../../ProductBacklog.md or ../sprint-NN-<suffix>/SprintBacklog.md> | Owner: <who>
  > Now: <current mode and next step>
  > Waiting for PO: <pending questions separated by semicolons, or None>

  ## 1. Empathize

  <!-- Findings from people and direct observation, each with its source, sharpening the question (`open-ideo-log`). -->

  ## 2. Define

  <!-- Synthesized insights, Point of View, and the How Might We questions that frame the challenge. -->

  ## 3. Ideate

  <!-- Diverge before converging (`diverge-first`); record distinct options explored and the direction chosen. -->

  ## 4. Prototype

  <!-- Disposable low-fidelity artifacts built to test specific assumptions; never put prototypes into an Increment (`prototype-not-increment`). -->

  ## 5. Test

  <!-- Who tried it, what happened, answers to the questions, and where conclusions flow back (`keep-test-evidence`, `ideo-log-ends`). -->
  ```

---

### 3.3 工作项拆解与规模建议

- **PBI 规模建议（待 PO / SM 确认并在 `W7` 写入 `ProductBacklog.md §3.1` `L135-L138`）**：
  - `PBI-120` → **`M`**（双端 POSIX `sh`/`LC_ALL=C awk` + JS 状态机同步改造、五层语种兜底与双破折号边界同构、`hooks.json:2` 与 `check_dsh.mjs` 全套夹具迁移与新增正反例）
  - `PBI-121` → **`S`**（删除 5 个组件／文档文件、清 `plugin.json:7` 与 8 处活引用）
  - `PBI-122` → **`S`**（`board-log.md` 蒸馏迁入 `details/board.md`、模板占位串同步、`check.py` `§2.1` `PBI` 列解析与 `selftest`）
  - `PBI-123` → **`M`**（三份日志模板瘦身、两篇原创 MIT 方法压至 `≤ 50` 行、`memory/` 7 份细则与 `sprint-kernel`／双语公开文档／`glossary` 收口、本仓双活日志原子迁移）

| # | Work item | Output | Done when |
| --- | --- | --- | --- |
| W1 | `PBI-121` 移除 Claude 专属组件与指南并清零活引用 | 删除 `agents/advisor.md`、`claude-skills/**`、`docs/project-agents*.md`；更新 `plugin.json`、`ATTRIBUTION.md:5`、`scripts/check_docs.py:30`、`scripts/check_dsh.mjs:1126` | ✓ 2026-12-10 5 文件已删、`.claude/agents/*.md` `0 B` 改动、`plugin.json` 无 `skills` 字段且版本仍为 `0.8.1` |
| W2 | `PBI-123` 瘦身三份日志模板并同步原创 MIT 方法（`risk-questions.md`、`sprint-map.md`） | `plugins/ideo-scrum/template/{product,sprint,ideo}-backlog-template.md`、`skills/ideo-kernel/methods/{risk-questions,sprint-map}.md` | ✓ 2026-12-10 表头分别压为 1/3/3 行、注释 1–2 行、新列名与章节名就位；两篇 MIT 方法均 `≤ 50` LF 行且保 Bookmark Checker 中立示例与通用 `UTC` |
| W3 | `PBI-122` 蒸馏新建 `skills/memory/details/board.md`、删除 `board/board-log.md` 并同步 `scrum-board-template.html` | `plugins/ideo-scrum/skills/memory/details/board.md`、`board/scrum-board-template.html`（删 `board/board-log.md`） | ✓ 2026-12-10 `board/` 仅余 `scrum-board-template.html`；`details/board.md` 控制在 `48–58` LF 行、相对路径锚定 `skills/memory/` 且明写 `PBI` 列多号／`—`／`NEW` 契约；HTML 模板仅改 4 处路径文案（`L3` 去 `beside this file`） |
| W4 | `PBI-122` + `PBI-123` 收口插件内部规约与角色／内核引用 | `skills/memory/SKILL.md`、`skills/memory/details/{goal-fixed,product-log,sprint,refinement,ideo-ending,names,flow-maps}.md`、`skills/{scrum-kernel,sprint-kernel}/SKILL.md`、`commands/{supporter,developer}.md` | ✓ 2026-12-10 内部活引用全部对齐 `details/board.md`、`Guardrail`、`Context`/`Architecture`、`Refinement`、`Risk \| Question`、`HMW \| PBI`、`## 4. Increment`；顶层 `description` 与 `sprint-kernel` SGEP 摘录 `0 B` 改动 |
| W5 | `PBI-120` 改造双端 commitments 注入（`commitments.sh` + `hooks.json` + `dsh/commitments.js`）并扩充 `check_dsh.mjs` | `plugins/ideo-scrum/hooks/{commitments.sh,hooks.json}`、`dsh/commitments.js`、`scripts/check_dsh.mjs` | ✓ 2026-12-10 DoD 仅认 `Guardrail/护栏`（拒旧名），单冲刺抽取 `§1.2` `Risk/风险` 首列输出 `Sprint Risks`/`本期风险`，五层语种兜底一致，`sh -n` 过、纯 LF/无 BOM/零 `find` 命令、`awk` `[...]` 0 非 ASCII 字节，`dsh/index.js` 与 `dsh/chunks.js` `0 B` 改动 |
| W6 | `PBI-122` + `PBI-123` 升级 `board_check/check.py`、`fixtures/`、`stranger_test/` 及双语公开文档 | `scripts/board_check/check.py`、`scripts/board_check/fixtures/**`、`scripts/stranger_test/{verify,driver}.py`、`README*.md`、`docs/{quick-start*,maintaining*,glossary}.md`、`scripts/check_docs.py:38`、`.gitignore:11` | ✓ 2026-12-10 `check.py` 按 `§2.1` `PBI` 列多号去重解析（防护短行、跳过 `—`/`——`、`NEW` warning、保持 `git for-each-ref %(refname)%09%(objectname)%00` + `ls-tree -z` 不变），`board_check selftest`、`check_docs.py`（含 `--selftest`）与 `driver.py selftest` 全绿 |
| W7 | `PBI-120`–`123` 原子迁移本仓双活日志（`scrum/ProductBacklog.md` + 本 `SprintBacklog.md`） | `scrum/ProductBacklog.md`、`scrum/sprint-34-occam-cleanup/SprintBacklog.md` | ✓ 2026-12-10 两份活日志表头、列名、章节名一次切齐新模板（本文件同步删除 `§3` 的固定小标题；`scrum/ProductBacklog.md` 的 `L135-L138` 规模列按 PO 放行确认值写入 `M/S/S/M`），且本仓双端 hook 输出与临时看板 `--render` 实测一致 |
| W8 | 全量轻测、只读红线核验、旧值 grep 清零、脱敏扫描与施工记录收口 | `## 4. Increment` 施工自检汇总与分支提交 | ✓ 2026-12-10 `§2.2` 冻结的 7 类校验方法在施工自检中全部跑通（`## 5. Test` 留空待正式 `Sprint Test`），只读文件 `0 B` 改动、活文件旧词 grep（含 `ProductBacklog.md` 前 133 行）为 0、零 `find`、零提供方地址／凭据／`token` 查询串 残留 |

### 3.4 Sprint Test 审阅分层

1. **第 1 层（施工内 Developer 自检，记入 `## 4. Increment`）**：跑完 `§2.2` 全部离线校验（`sh -n` + LF/BOM/零 `find`/`awk` `[...]` 纯 ASCII 字节扫描、`--strict`、`check_dsh.mjs`、`npm pack --dry-run`、`check_docs.py` + `--selftest`、`board_check selftest` + 本仓临时看板 `--render`、`driver.py selftest`、只读文件 `git diff` `0 B`、全仓活文件旧值 grep 清零及提供方地址／凭据／`token` 查询串 脱敏扫描）。
2. **第 2 层（正式 `Sprint Test`：SM 独立 diff 复核 + `plugin-dev:plugin-validator`）**：PO 放行 `Sprint Test` 后，由 SM 逐文件复核逻辑 diff、逐条核对 Output Done 与 `AC-120..123`，并因触及 `plugin.json`、`hooks/` 及删除 `agents/`、`claude-skills/`，显式派 `plugin-dev:plugin-validator`（`model: haiku`）核验插件结构 **0 阻塞**。
3. **第 3 层（按需独立盲审）**：若 SM 或 PO 认为双端 `awk`/JS 边界或精简后 `details/board.md` 自足性需外部复验，再由 SM 召唤全新只读子代理（如 `.claude/agents/veteran-user.md` 或独立 reviewer）做单遍盲审。

### 3.5 关键设计取舍与已知风险收敛

- **关键设计取舍**：

1. **`dsh/index.js` 与 `dsh/chunks.js` 保持 `0 B` 改动**：经核实，`dsh/index.js` 直接委托 `readCommitments()` 且从未挂载 `claude-skills/` 或 `advisor.md`；`dsh/chunks.js` 仅切分顶层 `SKILL.md`（`details/board.md` 走按需 `read`，不进 `<available_skills>` 分片），故两文件无需任何修改。
2. **保留 Memory 规则句柄 `increment-notes`，同步章节标题与词汇表词条为 `Increment`**：`SprintBacklog.md` 第 4 章标题改为 `## 4. Increment` 后，`docs/glossary.md:17` 与 `scripts/check_docs.py:38` `GLOSSARY_TERMS` 同步改为 `"Increment"`（避免活文档 grep `Increment notes` 残留），而 `memory/SKILL.md:62` 规则短句柄保留 `increment-notes`（描述在第 4 章记增量交接笔记的动作，避免句柄重命名波及历史引用）。
3. **`scrum-board-template.html`、`details/board.md` 与 `check.py` 三端契约同步**：`scrum-board-template.html` 的 `L3, L7, L195, L265` 四处 `board-log.md` 与 `check.py:31` `PLACEHOLDER` 逐字同步为 `skills/memory/details/board.md`（`L3` 删去 `, beside this file`），且 `details/board.md` 显式写入与 `check.py` 相同的 `§2.1` `PBI` 列多号切分与 `—`/`NEW` 省略规则，杜绝看板写入端与校验端行为分裂。
4. **双端五层语种同步兜底（`承诺 | 护栏 | 风险`）**：`commitments.sh`（`awk END` + `sh`）与 `dsh/commitments.js`（上移单冲刺读取至空值门禁前）均按 `product → productGoal → dod → sprintGoal → risks` 顺序取首个非空表头键判定中英文，覆盖仅填 `§1.3 护栏` 或仅填 `Sprint §1.2 风险` 的边界场景。


- **摸排与对抗核验捕获的额外耦合（均已纳入 3.1 清单闭环，无范围膨胀）**：
  1. `plugins/ideo-scrum/hooks/hooks.json:2` `"description"` 含旧 `section 1.3 DoD anchors, and the open Sprint Goal` 文案；
  2. `.gitignore:11` 注释写了 `插件的 board/board-log.md`；
  3. `scripts/check_dsh.mjs:296` 的打包可达性测试硬编码了 `board: ['board-log.md', 'scrum-board-template.html']`，且 `:1126` 合成长技能名硬编码了 `'project-stakeholder-registration-agent'`；
  4. `scripts/check_docs.py:38` 的 `GLOSSARY_TERMS` 硬编码了 `"Increment notes"`；
  5. `ATTRIBUTION.md:5` 原创部分列有 `、agent 定义`；
  6. `commitments.sh`、`dsh/commitments.js` 与 `stranger_test/verify.py` 的无编号第 2 章越界守卫需补入 `Context/背景/上下文`，且中文输入法 `Shift+-` 产出的双破折号 `——` 需与单 `—` 一并跳过。
- **待 SM / PO 审阅顺手确认的 4 个微项（均附推荐值，不阻塞审阅）**：
  1. **`details/board.md` 与 `check.py` 遇 `§2.1` `PBI` 列填 `NEW` 时的口径**：**推荐「写入端与校验端均跳过不入 `sprints[].items` + `check.py` 输出非阻塞 `warning`」**（既避免 `What` 早期草拟未登记新项时看板报错崩溃或写入端/校验端不一致，又能在收口前提醒登记 `PBI-xxx`；备选为静默跳过不报 warning）。
  2. **DoD 注入尾注文案**：**推荐同步嵌入「护栏 / guardrail」**——中文 `（DoD 护栏的信号与标准细则见 scrum/ProductBacklog.md §1.3）`、英文 `(See scrum/ProductBacklog.md §1.3 for full DoD guardrail signals and standards.)`（与顶行「承诺（原文）」做出语义区分）。
  3. **`docs/glossary.md:17` 与 `check_docs.py:38` 词条名**：**推荐由 `"Increment notes"`（`增量笔记`）同步更名为 `"Increment"`（`增量（第 4 章）`）**，使活文档中旧章名 `Increment notes` 彻底清零。
  4. **`product-backlog-template.md` 顶部表头删 `L4` 指路句压为 1 行**（与 Sprint / IDEO 3 行纯状态头对称，但超出 PO 原话逐字点名范围）：**推荐默认「压为 1 行纯元数据」**（备选「保留原 `L4` 指路句为 2 行」）。

Go-ahead: 2026-12-10 18:20+08:00 PO SeaPawn 正式放行施工，授权原话：「进行把，直接做到merge main这一步」。放行范围：Developer 在冲刺分支（`sprint-34-occam-cleanup`）完成 `W1–W8` 施工并提交；SM 独立复核、执行正式 `Sprint Test` / `Review` 归档并合入本地 `main`；**仍回 PO 拍板**：改版本号、打 `git tag`、推送／发布、改 Product Goal、取消冲刺、归档子会话／删工作树与向旧项目 `rock mass.harness` 发送跨仓 DoD 列名迁移反馈。放行当时 `§1.1` Sprint Goal 快照：「轻量化主干与三层注入闭环：移除 Claude 专属冗余组件、将看板约定精简归入 Memory、瘦身三份日志模板并统一切齐双端承诺／护栏／风险注入，让插件只留清晰主干且新模板在双端校验与看板中端到端自洽。」

## 4. Increment

<!-- Running record of changes, decisions, and handoff context so a fresh session can resume from this log alone (`increment-notes`), ending with the Increment decision. -->

- **施工执行概况（`2026-12-10 UTC+8`）**：依据 PO `2026-12-10 18:20+08:00` 施工放行授权，在独立工作树分支 `sprint-34-occam-cleanup` 按 `21d78f2` 方案完整落地 `W1–W8`——共**删除 6 个文件、新建 2 个文件（本冲刺日志与 `plugins/ideo-scrum/skills/memory/details/board.md`）、修改 41 个存量文件**，4 个微项与规模列（`M / S / S / M`）均按确认默认值执行，零计划外范围偏离。
- **各工作项落盘记录**：
  - **`W1`（`PBI-121`）**：移除 `plugins/ideo-scrum/agents/advisor.md`、`plugins/ideo-scrum/claude-skills/{second-opinion,project-stakeholder}/SKILL.md`、`docs/project-agents.md`、`docs/project-agents.zh-CN.md`（空目录 `agents/` 与 `claude-skills/` 随之移除）；删除 `plugins/ideo-scrum/.claude-plugin/plugin.json` 的 `skills` 字段（`version` 保持 `"0.8.1"`）；同步 `ATTRIBUTION.md:5`、`scripts/check_docs.py:30` 与 `scripts/check_dsh.mjs:1126` 合成技能名；本仓 `.claude/agents/{veteran-user,first-time-user,public-reader}.md` 保持 `0 B` 改动。
  - **`W2`（`PBI-123`）**：三份日志模板瘦身落盘——`product-backlog-template.md`（`62` LF 行 / `1,600 B`，1 行纯元数据头、`§1.3` `Guardrail | Signal/Standard`、`## 2. Context` + `### 2.2 Architecture`、`§3.1` 第 7 列 `Refinement`）、`sprint-backlog-template.md`（`56` LF 行 / `2,415 B`，3 行纯状态头 `Started | Branch | PO | SM | Dev`、`§1.2` `Risk | Question`、`§2.1` `flowchart TD` + `HMW | PBI`、`§2.2` 纯 Scrum 自由精化、删 `§3` 固定小标题、`## 4. Increment`）、`ideo-backlog-template.md`（`25` LF 行 / `961 B`，3 行纯状态头 `Opened | Question | For | Owner`）；同步两篇原创 MIT 方法并严守 `≤ 50` LF 行预算——`risk-questions.md` **`44` LF 行（`3,502 B`）**、`sprint-map.md` **`49` LF 行（`3,284 B`）**，均保留 Bookmark Checker 中立示例与通用 `UTC`。
  - **`W3`（`PBI-122`）**：删除 `plugins/ideo-scrum/board/board-log.md`（`plugins/ideo-scrum/board/` 仅余 `scrum-board-template.html`）；蒸馏新建 `plugins/ideo-scrum/skills/memory/details/board.md`（**`50` LF 行、`5,189 B`**，内部相对路径锚定 `skills/memory/`，完整保留发现规则、`git for-each-ref` + `ls-tree -z`、`★` 机械复制、`\u003c` 转义与 `§2.1` `PBI` 列多号／`—`／`NEW` 契约）；`scrum-board-template.html` 仅更新 `L3, L7, L195, L265` 四处路径（CSS 与 DOM 渲染逻辑 `0 B` 改动）。
  - **`W4`（`PBI-122` + `PBI-123`）**：同步 `skills/memory/SKILL.md`（保留规则短句柄 `increment-notes`；HMW 归位 `§2.1 Map`、`§2.2` 回归纯 Scrum 精化）、`skills/memory/details/{goal-fixed,product-log,sprint,refinement,ideo-ending,names,flow-maps}.md`、`skills/{scrum-kernel,sprint-kernel}/SKILL.md`（`sprint-kernel` 内联 SGEP 摘录 `0 B` 改动）与 `commands/{supporter,developer}.md`（全部顶层 YAML `description` `0 B` 改动）。
  - **`W5`（`PBI-120`）**：`plugins/ideo-scrum/hooks/commitments.sh`（`854` LF 行）与 `dsh/commitments.js` 同步破坏性切换 `§1.3` DoD 表头仅认 `Guardrail`／`护栏`（拒认旧 `Commitment`／`承诺`），新增单开冲刺 `§1.2` `Risk`／`风险` 首列抽取（输出 `Sprint Risks (<id>):`／`本期风险（<id>）：`，跳过空值、`<...>` 及 `-`/`—`/`–`/`——` 纯横线占位），补入 `Context/背景/上下文` 越界守卫与五层语种同步兜底（`承诺 | 护栏 | 风险`），更新中英 DoD 护栏尾注与 `hooks/hooks.json:2`；扩充 `scripts/check_dsh.mjs`（旧列名与旧路径负例用拆分字面量构造防 grep 命中，实盘测试兼容收官归档后 0 活动冲刺态）。
  - **`W6`（`PBI-122` + `PBI-123`）**：`scripts/board_check/check.py` 新增 `sprint_selected_items()` 按 `§2.1` `PBI` 列多号切分并保序去重（防护缺列短行、跳过 `—`/`——`、对未登记 `NEW`/`NEW-<n>` 跳过并输出非阻塞 `warning`；保留 `git for-each-ref %(refname)%09%(objectname)%00` + `ls-tree -z` 不变），迁移 4 份夹具并将 `selftest` 扩至 `111` 项；同步 `scripts/stranger_test/{verify,driver}.py`、`.gitignore:11`、`README*.md`、`docs/{quick-start*,maintaining*,glossary}.md` 与 `scripts/check_docs.py:38`（词条名改为 `"Increment"`）。
  - **`W7`（`PBI-120`–`123`）**：原子迁移 `scrum/ProductBacklog.md`（`§1.3` `护栏`、`## 2. Context`、`### 2.2 Architecture`、删 `L118` 专属扩展行、`§3.1` `精化`、`PBI-120..123` 规模写入 `M/S/S/M`，**`PBI-109` 行与 `§3.2` 历史记录逐字节未改**）及本冲刺日志。
- **`W8` 施工期 Developer 离线自检汇总（非正式 `Sprint Test`，`## 5. Test` 留空待 SM 独立复核）**：

| # | 自检项 | 实测结果 |
| --- | --- | --- |
| 1 | Shell / Hook 卫生与语法 | `sh -n plugins/ideo-scrum/hooks/commitments.sh` `RC=0`；纯 LF（`0 CR`）、无 BOM、零 `find` 命令、`LC_ALL=C awk` `[...]` 内 `0` 非 ASCII 字节与 `0` `\200–\377` 八进制字节 |
| 2 | Claude 插件严格清单校验 | `claude plugin validate --strict plugins/ideo-scrum` `RC=0`（`✔ Validation passed`，仅暴露 2 hooks + 4 skills + 4 commands）；`plugin-dev:plugin-validator` 交 SM 正式 `Sprint Test` 派发 |
| 3 | DSH 契约、实盘双端同构与打包 | `node --test scripts/check_dsh.mjs` **`13/13` 全过**；本仓实盘 `commitments.sh` 与 `dsh/commitments.js` 输出 **`1,460 B` 逐字节一致**（含 `Guardrail/护栏` DoD 与 `本期风险（sprint-34-occam-cleanup）`）；`npm pack --dry-run` **`99` 文件（`566,405 B`）**，不含 `board-log.md`/`claude-skills/`/`agents/`/`hooks/`，包含 `board/scrum-board-template.html` 与 `skills/memory/details/board.md` |
| 4 | 双语文档与词汇表对等 | `python -X utf8 -I scripts/check_docs.py` **`184` 链 `errors: []`**；`--selftest` **`19/19` `ok`** |
| 5 | 看板自测与本仓临时渲染 | `python -X utf8 -I scripts/board_check/check.py selftest` **`111/111` `ok`**；本仓新模板活日志生成仓外临时看板跑 `check --project . --page <tmp> --render` **`ok: true, errors: [], warnings: []`**（`render: {pbi: 10, nodes: 1, ideo_pills: 0, fail: false, cards: 2}`，临时文件已清理） |
| 6 | 陌生人脚本离线自测 | `python -X utf8 -I scripts/stranger_test/driver.py selftest` **`selftest: "ok", failures: []`** |
| 7 | 只读 `0 B` 红线、旧词清零与脱敏 | `git diff 66dc7a7` 核验 43 篇未改方法（38 Bootleg + 5 MIT）、5 篇 `IDEO-modes`、SG2020/SGEP 摘录（含 `sprint-kernel` 内联段）、8 处顶层 `description`、`scrum/documents/**`、`CHANGELOG.md`、`AGENTS.md`、`CLAUDE.md`、`.claude/agents/*.md`、`dsh/{index,chunks}.js`、`package.json`（`0.8.1`）、`PBI-109` 行与 `ProductBacklog.md §3.2` 全为 **`0 B` 改动**；18 项退休字面量跨全仓活文件（含 `ProductBacklog.md` 前 133 行）**`0` 命中**；全量 diff 脱敏扫描 **`0` 命中** |

- **增量交接状态**：`W1–W8` 已在冲刺分支 `sprint-34-occam-cleanup` 提交完毕（未执行 `merge` / `tag` / `push`，未触碰主检出），交回 Scrum Master 执行独立 diff 复核、`plugin-dev:plugin-validator`、正式 `Sprint Test` 与 `Review` 收官合入 `main`。

## 5. Test

- **正式独立审阅与验证基线**：Developer（`sprint-34-developer-occa`，模型自报 `Gemini 4 Carbon (High)`）提交 `0e3bfd0d86c126e2a9ebdb6b7b10eac36867b385`（`66dc7a7..0e3bfd0`，`49` 文件 `+1118/-659`，`A: 2 / D: 6 / M: 41`）；SM 于 `2026-12-10` 逐项核对改动白名单、`commitments.sh` / `dsh/commitments.js` / `check.py` / `scrum-board-template.html` / `details/board.md` / 三份模板及内核／Memory HMW 归位 `diff`，并独立复跑全部门禁：

| 门禁 | 独立核验结果（基线 `0e3bfd0`） |
| --- | --- |
| Shell / Hook 语法与卫生 | `sh -n` OK；`854` LF 行（`0 CR`、无 BOM、无零宽字符）、`find` `0` 命中、`LC_ALL=C awk` `[...]` 非 ASCII / `\200–\377` `0` 命中 |
| `claude plugin validate --strict` | `✔ Validation passed`（`version: 0.8.1`，无 `skills` 字段，暴露 2 hooks + 4 skills + 4 commands）；`agents/` 与 `claude-skills/` 已删，`board/` 仅余 `scrum-board-template.html` |
| `plugin-dev:plugin-validator` | 派发 `model: haiku`（模型自报 `Gemini 4 Hydrogen (Medium)`）：**0 Blocking，0 Warnings**（`ideo-kernel` `894`、`memory` `353`、`scrum-kernel` `943`、`sprint-kernel` `940` 字，均 `≤ 1024`） |
| `node --test scripts/check_dsh.mjs` | **`13/13` pass**（含 SGEP 内联摘录逐字节一致、`< 8192` cp 分片与模板／看板引用可达） |
| 双端 hook 实盘与负例同构 | 活动工作树实盘 `SH_EQUALS_NODE_EXACT: True`（`648` 字符，`Guardrail / 护栏` DoD 与 `本期风险（sprint-34-occam-cleanup）` 逐字节一致）；隔离负例（清 `CLAUDE_PROJECT_DIR`）`NEG_PARITY_EXACT: True`（旧 `Commitment / 承诺` DoD 静默拒绝、`——` 跳过、不泄漏 `Question` 列） |
| `npm pack --dry-run --json --ignore-scripts` | `@seapawn/ideo-scrum@0.8.1`，`99` entries，`566,405 B`；`bad: []`，`board/scrum-board-template.html` 与 `skills/memory/details/board.md` 均入包 |
| `scripts/check_docs.py` & `--selftest` | **`184` 链，`0` errors**；`--selftest` **`19/19` ok** |
| `scripts/board_check/check.py selftest` | **`111/111` ok**（`sprint_selected_items()` 按 `§2.1` `PBI` 列多号切分去重、跳过 `—`/`——`、`NEW` 报非阻塞 warning；保留 `git for-each-ref` + `ls-tree -z`） |
| `scripts/stranger_test/driver.py selftest` | `selftest: "ok"`（未跑无头 CLI，依 DoD 仅在 PO 点名时运行） |
| 行数、只读红线、旧词与脱敏 | `risk-questions.md` `44` 行、`sprint-map.md` `49` 行（均 `≤ 50` LF）；`details/board.md` `50` 行 / `5,189 B`（较原 `14.7 KB` 约减 `65%`）；三份模板 `62 / 56 / 25` LF 行；38 篇 Bootleg、5 篇未改 MIT、5 篇 `IDEO-modes/`、SG2020/SGEP 摘录、`scrum/documents/**`、`CHANGELOG.md`、`AGENTS.md`、`CLAUDE.md`、`.claude/agents/*.md`、`dsh/{index,chunks}.js`、`PBI-109` 与版本 `0.8.1` 全 `0 B`；19 项退休／禁用字面量活文件 `0` 命中；新增 diff 密钥／`?token=` 扫描 `0` 命中 |

- **Output Done（4/4 满足）**：源文忠实与授权合规 ✓；自足、无死链与旧值 ✓；双端共正文且校验通过 ✓；日志看板同步、零泄密 ✓。*(注：因停在 `merge main` 尚未经 PO 确认删 `refs/heads/sprint-34-occam-cleanup` 分支与工作树，本地跨分支看板需在清分支后刷新为 0 活动冲刺态。)*
- **Outcome Done（4/4 尚未观察）**：均为跨会话／跨项目实战或新用户首冲刺长期观察信号；已装本机 Claude Code / DSH 仍为 `0.8.1`，待发版升级后在日常与隔离实机中持续观察。
- **§1.2 风险回标（4/4 是）**：
  - `活文件旧路径与旧列名清零`：**是**（19 项退休／旧词活文件 `0` 命中，`board/` 仅余 `scrum-board-template.html`）。
  - `双端 hook 破坏性切换与风险注入同构`：**是**（`check_dsh.mjs` `13/13` + SM 实盘与隔离负例 `True`）。
  - `§2.1 PBI 列多号与占位解析稳健`：**是**（`board_check selftest` `111/111` + Dev `W8` 临时看板 `--render ok: true`）。
  - `模板与规约瘦身后自足及分片达标`：**是**（`details/board.md` `50` 行、`risk-questions.md` `44` 行、`sprint-map.md` `49` 行、顶层描述 `≤ 1024`、DSH 分片 `< 8192` cp、SGEP 摘录逐字节一致）。
- **Sprint Review 与收官决定（`2026-12-10 18:55+08:00`）**：依 PO `2026-12-10 18:20+08:00` 授权原话「进行把，直接做到merge main这一步」，已于 `main` 完成 `--no-ff` 合入（`e1ed9e2`，保留前置 `PBI-109` 补充提交 `ffe1f59`），关闭 `PBI-120`、`PBI-121`、`PBI-122`、`PBI-123` 并归档本日志。**按授权边界停在 `merge main` 之后**：暂未改版本号（仍 `0.8.1`）、未打 `sprint-34-occam-cleanup` tag、未推送远端、未归档 Developer 子会话／删工作树与分支、未写入 Retro 记忆（候选项交 PO 挑选），亦暂未向旧项目 `rock mass.harness` 发送 DoD 首列迁移至 `Guardrail / 护栏` 的跨仓反馈（建议待发版升级本机插件后发送）。
- **Retro 记忆候选（待 PO 挑选后分条落盘）**：
  1. 派发明确执行清单的 Developer 规划／施工 brief 时显式禁止自发拉起多视角 Workflow，避免 4 项清理消耗上千条子会话消息。
  2. 模式 X 优于模式 Y（SM 亲手定稿薄版 `Why / What`、`Refinement` 前召齐角色——已应 PO 要求记入 `refinement-summon-all-roles.md` 与 `PBI-109`）。
  3. 破坏性更改插件 hook 表头列名（如 `Commitment → Guardrail`）时，先在 `main` 暂留旧列头直到分支与新 hook 原子合入，下游旧项目迁移反馈延后至本机升级新版插件时再发。
