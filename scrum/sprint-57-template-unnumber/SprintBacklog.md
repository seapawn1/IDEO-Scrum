# Sprint Backlog — Sprint 57 (template-unnumber)

> Started: 2026-12-30 | Branch: claude/sprint-57-template-unnumber-3d4da1 | PO: SeaPawn | SM: Master | Dev: Developer
> Now: Master 独立 Test 验收通过（PR #9 云端 CI 全绿、本地专属校验与不变量全过、1 P0 + 3 P1 对抗缺陷全部闭环），停在 Gate (Test → Close) 前待 PO 批准合并收官
> Waiting for PO: 请审阅 PR #9 验收结果，批准后合并 PR #9 并执行 Sprint 57 收官（删除活跃冲刺夹、关闭 PBI-164）

## Why

### Sprint Goal

| 承诺 | **三模板无序号彻底统一**：产品日志与 IDEO 日志模板与冲刺日志同为无序号结构，双端钩子、看板与公开引用全链路同步；新旧中英文日志开箱双兼容不退化，增删章节不再连环改号，照着就能直接写。 |
| --- | --- |

### Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 无序号嵌套标题 `## Product`→`### Product` 击穿多轨名片与常驻看板防抖（一手：`tracks.sh` 吐空名片、`WatcherSnapshotState` 卡 `stale`） | 在无序号中英文 `ProductBacklog.md`（含 `## Product`/`### Product`、`## 产品`/`### 产品` 与无 `### Product` 纯目标变体）上，单轨/多轨名片提取、`WatcherSnapshotState` 连续刷新与残缺表拦截、以及旧带号 `1.1/1.2` 回归是否全部零漏提、零假 `stale`？ |
| 无序号架构图、中文无序号第 3 章与无序号 IDEO 日志致地图失明或钩子泄露（一手：`2\.2` 硬编码、`产品待办` 未截断） | 无序号中英文 `ProductBacklog.md` 与 `IdeoBacklog.md`（含裁剪模式与冲刺嵌套）在 `scrum-board-server.py`、`board_check`、CC/DSH 双端钩子与 `stranger_test/verify.py` 上是否完整提取架构图站点、严格截断后章且保持新旧双兼容？ |
| 清理 `§1.2`/`§1.3`/`§2.1`/`## 3` 旧引用破坏静态守卫、原典/版权红线或 DSH 预算（基线 `3/2/2` 片、`≤480` 字符、`≤50` 行） | 清零活文件旧编号引用后，`check_docs.py`、`check_dsh.mjs`（分片数不增、描述 ≤ 480、零反向引用）、`check_pack.mjs`、`claude plugin validate --strict` 与全部原典/方法卡行数及版权头校验是否 100% 绿灯？ |

## Refinement

选中条目：PBI-164

### 基线与只读摸底结论

- **工作树基线**：独立 worktree（`sprint-57-template-unnumber-3d4da1`），分支 `claude/sprint-57-template-unnumber-3d4da1`，已快进对齐本地 `main@19513fd`（含 `AGENTS.md:27` 无序号 `## Test` 与 `ProductBacklog.md:37` 收窄 `plugin-validator` 触发面），无并行冲刺分支。
- **DSH 与方法卡现状基线**：
  - DSH 分片与紧凑描述：`ideo-kernel` 3 片 / 476 字符、`scrum-kernel` 2 片 / 476 字符、`sprint-kernel` 2 片 / 455 字符（均 ≤ 480）。
  - 待清理引用的方法卡行数：`end-state-goal.md`（48 行）、`risk-questions.md`（44 行）、`sprint-map.md`（44 行）、`cross-domain-reference-scan.md`（48 行）、`design-guidelines.md`（32 行）、`feedback-capture-matrix.md`（32 行），全部 ≤ 50 LF 行。
- **摸底检出的 6 类关键依赖与隐蔽缺陷**：
  1. **目标模板（2 份）**：`plugins/ideo-scrum/template/product-backlog-template.md`（8 处 `1.`/`1.1`–`1.3`/`2.`/`2.1`–`2.2`/`3.`）与 `plugins/ideo-scrum/template/ideo-backlog-template.md`（7 处 `1.`–`5.`/`2.1`–`2.2`，保留 Bootleg POV 四段式原文与全部 5 道未勾选复选框 Gate）；`dsh/test/bundle.test.mjs:347-360` 仍正则强断言 `^## 3\. Ideate` 与 `^## 4\. Prototype`。
  2. **多轨名片窄解析器 P0 陷阱（`plugins/ideo-scrum/hooks/lib/tracks.sh:442-447`）**：现行 `read_product_card()` 遇到 `## Product`（`__lvl==2`）即置 `in_prod=1`，下一行遇到嵌套 `### Product`（`__lvl==3`）会命中 `if (in_prod) { in_prod=0; done_prod=1; next }` 直接中止并吐出空名片（旧模板因 `## 1. Product` 不匹配 `1.1` 才侥幸绕过）；须允许 `prod_lvl==2 && __lvl==3 && !seen_prod_tbl && is_strict_product_heading(__htext)` 顺延进入 `### Product`，同时保持对 `### Product Goal` 零泄露。
  3. **常驻看板 `WatcherSnapshotState` P0 陷阱（`plugins/ideo-scrum/board/scrum-board-server.py:1945-1968, 2042-2056`）**：现行硬编码 `_has_closed_1row_table_under(..., r"^#{2,3}\s*1\.1\b")` 与 `1\.2\b`，无序号 `ProductBacklog.md` 首次加载写入 `last_good` 后，第二次刷新因 `h11_closed=False`/`h12_closed=False` 将永久卡死在 `stale: true`；改写时同样必须妥善处理 `## Product` → `### Product` 嵌套（且纯 `## Product` 容器后直跟 `### Product Goal` 无 `### Product` 时不误判未闭合表）。
  4. **架构图与中文无序号后章截断**：
     - `plugins/ideo-scrum/board/scrum-board-server.py:1854,1891` 与 `scripts/board_check/validator.py:55` 均硬编码 `r"^#{2,3}\s*2\.2\b"`（且无 `re.I`），无序号 `### Architecture` / `### 架构` 提取出 0 个站点；须引入双处共享的 `ARCHITECTURE_HEADING_RE` 兼容 `2.2`、`Architecture`、`架构`。
     - `render.sh:83`、`tracks.sh:384`、`dsh/src/commitments.js:44`、`scripts/stranger_test/verify.py:196` 的中文产品后章截断词表缺 `产品待办|产品日志条目|待办事项|待办列表|待办`，且 `render.sh:162` / `commitments.js:202` / `verify.py:267` / `scrum-board-server.py:798` / `board_check/parser.py:96` 仅排除英文 `product backlog`、未排除中文 `产品待办|产品日志`；须四端对等补齐（POSIX `render.sh`/`tracks.sh` 严守无 `{m,n}`、中文全角标点用八进制、纯 LF）。
     - `CHAPTER3_HEADING_RE`（`scrum-board-server.py:130`、`scripts/board_check/constants.py:64`）已匹配 `## Product Backlog Items` / `## 产品待办` / `## 产品日志条目`，可同步补齐无序号 `## Backlog Items` 与 `## 待办`/`## 待办事项`/`## 待办列表`；`_IDEO_MODE_HEADING_RE` 已支持可选序号，补回归测试覆盖即可。
  5. **钩子 DoD 指针与元数据**：`render.sh:315,327` 与 `dsh/src/commitments.js:367,368` 末尾仍输出 `ProductBacklog.md §1.3`（`hooks_test/parity-dod-risks.test.mjs` 与 `monorepo-locking.test.mjs:321` 有精确断言）；`hooks/commitments.sh:2`、`hooks/hooks.json:2`、`dsh/locale/{en,zh}.json:4`、`dsh/src/index.js:66` 仍提及 `section 1.3` / `1.3 节` / `section 2.1`。
  6. **技能、方法卡、归属与文档引用**：`sprint-kernel/SKILL.md:75`（`§2.1`）、`sprint-kernel/methods/{end-state-goal,risk-questions,sprint-map}.md`（`§1.2`/`§1.3`/`## 3`）、`ideo-kernel/methods/{cross-domain-reference-scan,design-guidelines,feedback-capture-matrix}.md`（`§3`/`§1.3`/`chapter 5`）、`ATTRIBUTION.md:5,64,65`（`§2.1`）、`docs/pr-ci-dod-agents-guide.md`（`§1.3` 与遗留 `## 3. How`/`## 4. Increment`/`## 5. Test`）、`docs/monorepo-scrum-design.md:77`（`§1.3`）、以及本仓 `scrum/ProductBacklog.md`（8 处标题 + L115/116/121 3 处正文提及）。`README*.md`、`docs/quick-start*.md`、`docs/maintaining*.md`、`docs/glossary.md`、`commands/*.md`、`agents/stakeholder.md`、`scrum-kernel/SKILL.md` 已核实无待改旧编号。

### 规模与验收标准（冻结草案）

- **规模**：`S`（维持 `ProductBacklog.md` 估算，范围聚焦、无新架构不确定性）。
- **验收标准（AC）**：
  - `AC-1`：`product-backlog-template.md` 与 `ideo-backlog-template.md` 章节标题全部按 `PBI-164` 去序号，保持零 HTML 注释纯骨架、全部 5 道 IDEO 复选框 Gate 与 Bootleg POV 四段式原句不变，并由 `dsh/test/bundle.test.mjs` 锁死正负断言。
  - `AC-2`：`hooks/lib/{render,tracks}.sh`（POSIX `dash+mawk`、纯 LF）、`dsh/src/commitments.js` 与 `scripts/stranger_test/verify.py` 对无序号新模板与旧带号产品/冲刺日志（EN & ZH）100% 字节级对等，无多轨空名片与中文 `产品待办` 跨章泄露。
  - `AC-3`：`board/scrum-board-server.py` 与 `scripts/board_check/` 双兼容无序号与带号 `ProductBacklog.md` / `IdeoBacklog.md`（含 `### Architecture`/`### 架构` 地图提取、`WatcherSnapshotState` 连续刷新与残缺写入拦截、裁剪模式与冲刺嵌套）。
  - `AC-4`：全部活文件旧编号引用（技能、方法卡、DSH 入口与 locale、`ATTRIBUTION.md`、公开/设计文档及按 OD-1 决定的本仓 `scrum/ProductBacklog.md`）同步清理；`sprint-kernel/SKILL.md:39-59` SGEP 逐字块、命令 `# Identity`、方法卡 ≤ 50 LF 行、DSH 分片数（`3/2/2`）与紧凑描述（≤ 480）、`CC BY-NC-SA` 版权头全部零漂移；`scrum/ScrumBoard.html` 保持 0 改动。
  - `AC-5`：全量 12 项 `AGENTS.md` 确定性校验 + `scripts/stranger_test/driver.py selftest` + `sh -n`/LF 核查全部绿灯，推分支开 PR 后 Ubuntu CI 全绿（依 `19513fd` 新 DoD 口径，本次不改清单也不新增组件类型，跳过 `plugin-validator`）。
- **测试门槛**：执行全量确定性测试集 + 新增双兼容正负回归（多轨名片嵌套 `## Product`→`### Product`、双端中文无序号 `产品待办`/`待办`、看板 `### Architecture`/`### 架构` 地图与无序号 `ProductBacklog`/`IdeoBacklog` `WatcherSnapshotState` 连续刷新/残缺表拦截）+ `sh -n` / LF 核查；属确定性模板/解析器改动，无非确定性 LLM 行为变化，无需昂贵无头陌生人运行。

### 开放决策（2026-12-30 Master 经 PO 全权授权裁决）

| # | 开放点 | 裁决结论 |
| --- | --- | --- |
| **OD-1** | 本仓 `scrum/ProductBacklog.md`（8 处标题 + L115/116/121）随本分支 PR 同步切换，还是留到 Master 主干收官？ | **批准随本分支同步切换**（基于 `19513fd` 保留 L37 DoD 条文，保持 `PBI-164` 在冲刺状态，绝不触碰 `scrum/ScrumBoard.html`）。 |
| **OD-2** | 双端钩子末尾 DoD 指针（`render.sh:315,327`、`commitments.js:367,368`）去掉 `§1.3` 后改为什么措辞？ | **批准语言中性无小节号措辞**：中文 `（DoD 护栏的信号与标准细则见 $__scrum_prefix/ProductBacklog.md）` / 英文 `(See $__scrum_prefix/ProductBacklog.md for full DoD guardrail signals and standards.)`，同步更新元数据、`hooks_test` 与 `docs/monorepo-scrum-design.md:77`。 |
| **OD-3** | `AGENTS.md:27` 遗留一处 `` `## 5. Test` ``（受 `AGENTS.md:28` PO 授权门禁保护）是否在本冲刺改动？ | **批准保持不动**（已由 `19513fd` 在 PO 授权下更新并 ff-merge 吸收）。 |
| **OD-4** | `## What` 阶段 `### HMW` 与 `Ideate` 发散是否豁免？ | **显式豁免**：保留简明 `### Map`、省略 `### HMW` 与 `Ideate` 发散。 |

- [x] Gate (Refinement → What) — 2026-12-30 Master（PO 全权授权）裁决 OD-1..OD-4 并签发

## What

### Map

```mermaid
flowchart TD
    PO(["PO / AI 角色打开、新建或切换产品与 IDEO 日志"])
    T1["1. 新建或翻阅产品/IDEO/冲刺日志时，三份模板均为统一无序号结构且增删章节无需改号 (PBI-164)"]
    T2["2. 单根与多轨会话开场即见准确产品名片、承诺与语言中性 DoD 提示，新旧中英文日志零错漏 (PBI-164)"]
    T3["3. 打开本地看板即时看到完整架构地图站点、PBI 卡片与 IDEO 门禁，编辑保存不卡假 stale (PBI-164)"]
    T4["4. 查阅技能、方法卡与公开文档时，所有章节指引均直指无序号小节名 (PBI-164)"]
    E(["人与 AI 跨日志与看板顺畅读写协作，无需记旧编号或担心兼容退化"])

    PO --> T1 --> T2 --> T3 --> T4 --> E
```

### HMW

> `PBI-164` 范围清晰且目标标题已由 PO 冻结，无多方案设计分歧；省略 `HMW` 与 `Ideate` 发散（2026-12-30 Master 经 PO 全权授权于 `OD-4` 显式豁免）。

- [x] Gate (What → How) — 2026-12-30 Master（PO 全权授权，含 OD-4 显式豁免）

## How

| Done | Slice | Actionable Plan |
| :---: | --- | --- |
| ✓ | S1: 模板去序号与结构守卫 (PBI-164) | 去除 `plugins/ideo-scrum/template/{product,ideo}-backlog-template.md` 全部章节序号（保零注释、POV 原句与 5 道未勾选 Gate），在 `dsh/test/bundle.test.mjs` 更新并加强两份模板的无序号结构与零编号正负断言 |
| ✓ | S2: 双端钩子、多轨名片与验证器双兼容 (PBI-164) | 修复 `hooks/lib/tracks.sh` `read_product_card()` 嵌套 `## Product`→`### Product` 截断缺陷；在 `render.sh`、`tracks.sh`、`dsh/src/commitments.js`、`scripts/stranger_test/verify.py` 对等补齐中文无序号第 3 章截断与 `产品待办/产品日志` 防误判；按 OD-2 更新 DoD 指针与 `hooks.json`/`commitments.sh`/`dsh/locale/*.json`；在 `hooks_test/` 与 `stranger_test/driver.py` 补全双兼容回归 |
| ✓ | S3: 看板服务与 board_check 双兼容 (PBI-164) | 在 `scrum-board-server.py` 与 `scripts/board_check/{constants,parser,validator}.py` 新增共享 `ARCHITECTURE_HEADING_RE`（`2.2`/`Architecture`/`架构`）并扩充中文无序号第 3 章匹配；升级 `WatcherSnapshotState` 与 `_has_closed_1row_table_under` 兼容 `1.1/1.2` 与无序号 `Product`/`产品`、`Product Goal`/`产品目标`（含嵌套与纯目标防假 `stale`）；在 `board_check` 与 `scrum-board-server.py --selftest` 新增无序号产品与 IDEO 日志全链路回归 |
| ✓ | S4: 技能、文档、本仓产品日志同步与全量自检 (PBI-164) | 清理 `sprint-kernel/SKILL.md:75`、`sprint-kernel/methods/*.md`、`ideo-kernel/methods/{cross-domain-reference-scan,design-guidelines,feedback-capture-matrix}.md`、`dsh/src/index.js:66`、`ATTRIBUTION.md`、`docs/{pr-ci-dod-agents-guide,monorepo-scrum-design}.md` 及 `scrum/ProductBacklog.md` 旧编号引用；核对版权头/原典逐字块/方法卡行数/DSH 分片与描述预算，跑通 12 项校验 + `stranger_test selftest` + `sh -n`/LF 核查（不触碰 `AGENTS.md` 与 `scrum/ScrumBoard.html`） |

- [x] Gate (How → Increment) — 2026-12-30 Master（PO 全权授权，本地施工与自检；按 AGENTS.md:27 交卷进 Test 时推分支开 PR 跑 CI）

## Increment

### 变更摘要（源码提交 `5a7d384`，基于 `main@19513fd`，32 文件 `+635/-97`）

- **S1（模板去序号与结构守卫）**：
  - `plugins/ideo-scrum/template/product-backlog-template.md` 去掉全部 8 处章节序号（`## Product` / `### Product` / `### Product Goal` / `### Definition of Done` / `## Context` / `### Stakeholders` / `### Architecture` / `## Product Backlog Items`），保持零 HTML 注释纯骨架。
  - `plugins/ideo-scrum/template/ideo-backlog-template.md` 去掉全部 7 处章节序号（`## Empathize` / `## Define` / `### Point of View` / `### How Might We` / `## Ideate` / `## Prototype` / `## Test`），完整保留 Bootleg POV 四段式原句、`### Proposal` 与 5 道未勾选复选框 Gate。
  - `dsh/test/bundle.test.mjs` 新增两份模板的无序号全骨架与零编号标题正则断言（旧测试断言零删弱）。
- **S2（双端钩子、多轨名片与验证器双兼容）**：
  - 修复 `plugins/ideo-scrum/hooks/lib/tracks.sh` `read_product_card()` 遇到嵌套 `## Product` → `### Product`（含中文 `## 产品` → `### 产品` 及缩进变体）提前置 `done_prod=1` 吐空名片的缺陷，同时保持对 `### Product Goal` 与占位符零泄露。
  - 四端（`hooks/lib/render.sh` POSIX `dash+mawk` 八进制、`hooks/lib/tracks.sh`、`dsh/src/commitments.js`、`scripts/stranger_test/verify.py`）对等补齐中文无序号第 3 章截断（`产品待办(事项|列表)?|产品日志条目|待办(事项|列表)?` + 行尾/分隔符边界）及 `产品待办|产品日志` 非 `product` 防误判。
  - 按 `OD-2` 裁决将双端钩子末尾 DoD 指针改为语言中性无小节号措辞（`（DoD 护栏的信号与标准细则见 $__scrum_prefix/ProductBacklog.md）` / `(See $__scrum_prefix/ProductBacklog.md for full DoD guardrail signals and standards.)`），同步更新 `hooks/commitments.sh`、`hooks/hooks.json`、`dsh/locale/{en,zh}.json`、`scripts/hooks_test/{parity-dod-risks,monorepo-locking,monorepo-regressions}.test.mjs`（新增 `S57-01` 多轨嵌套名片与中英文无序号产品日志对等用例）及 `scripts/stranger_test/driver.py`。
- **S3（看板服务与 `board_check` 双兼容）**：
  - 在 `plugins/ideo-scrum/board/scrum-board-server.py` 与 `scripts/board_check/{constants,parser,validator}.py` 引入双处共享 `ARCHITECTURE_HEADING_RE`（兼容 `2.2` 与无序号 `Architecture`/`架构` 并拒绝 `Architectural`/`架构说明`/`PBI-5: Architecture` 误匹配），扩展 `CHAPTER3_HEADING_RE` 兼容无序号 `## Backlog Items` 与中文 `## 产品待办`/`## 待办`/`## 待办事项`/`## 待办列表`（同时拒绝 H1 `# 产品待办 — ...` 误判），并在 `commitments()` 排除中文 `产品待办`/`产品日志`。
  - 升级 `scrum-board-server.py` 的 `WatcherSnapshotState` 与 `_has_closed_1row_table_under` 双兼容 `1.1/1.2` 与无序号 `Product`/`产品`、`Product Goal`/`产品目标`（支持 `## Product`→`### Product` 嵌套与纯目标无 `### Product` 防假 `stale`，仍拦截未闭合表与半写截断）。
  - 在 `scripts/board_check/selftest_rules.py`（`+10` 用例）与 `scrum-board-server.py --selftest`（`+7` 用例）补齐中英文无序号 `ProductBacklog.md` / `IdeoBacklog.md`（含架构图站点、裁剪模式、冲刺嵌套与连续刷新防抖）全链路回归。
- **S4（技能、文档、归属与本仓产品日志引用同步）**：
  - 更新 `plugins/ideo-scrum/skills/sprint-kernel/SKILL.md:75`、`sprint-kernel/methods/{end-state-goal,risk-questions,sprint-map}.md`、`ideo-kernel/methods/{cross-domain-reference-scan,design-guidelines,feedback-capture-matrix}.md`、`dsh/src/index.js:66`、`ATTRIBUTION.md:5,64,65`、`docs/monorepo-scrum-design.md:77`、`docs/pr-ci-dod-agents-guide.md` 与（按 `OD-1`）本仓 `scrum/ProductBacklog.md`（保留 `19513fd` L37 DoD 条文与 `PBI-164` 活跃状态）。
  - 红线零触碰：`AGENTS.md`（已由 `19513fd` 吸收）、`scrum/ScrumBoard.html`、`commands/*.md`、`agents/stakeholder.md`、`sprint-kernel/SKILL.md:39-59` SGEP 逐字块及全部 `CC BY-NC-SA` 版权头与 `Cleaned Transcription` 均 0 改动。

### 本地自检证据（源码 `5a7d384`）

| 校验项 | 结果 | 关键指标 / 说明 |
| --- | :---: | --- |
| `claude plugin validate --strict plugins/ideo-scrum` & `.` | **PASS** | 2/2 通过 |
| `node --test --test-concurrency=1 "dsh/test/*.test.mjs" "scripts/hooks_test/*.test.mjs"` | **PASS** | **75/75** 通过（0 失败；含 `S57-01` 多轨嵌套名片与中英文无序号产品日志对等回归） |
| `node --test --test-concurrency=1 scripts/check_dsh.mjs` | **PASS** | **75/75** 通过（0 失败） |
| `node scripts/check_release.mjs` & `--selftest` | **PASS** | `v0.10.5` 对齐；selftest **12/12** |
| `node scripts/check_pack.mjs` & `--selftest` + `npm pack --dry-run` | **PASS** | 85 entries（`hasTest: False`）；selftest **37/37** |
| `python -X utf8 -I scripts/check_docs.py` & `--selftest` | **PASS** | 53 链接 0 错，EN/ZH 1:1 对齐；selftest **17/17** |
| `python -X utf8 -I scripts/board_check/check.py selftest` | **PASS** | **314/314** 通过（`+10` 条 Sprint 57 无序号产品/架构图/IDEO 回归） |
| `python -X utf8 -I plugins/ideo-scrum/board/scrum-board-server.py --selftest` | **PASS** | **89/89** 通过（`+7` 条 Sprint 57 `WatcherSnapshotState` 连续刷新/纯目标/IDEO 回归） |
| `python -X utf8 -I scripts/stranger_test/driver.py selftest` | **PASS** | `selftest: ok`（0 失败；新增中英文无序号 `product_commitments` 与后章截断用例） |
| `sh -n` + LF 核查（`commitments.sh` + 8 个 `hooks/lib/*.sh`） | **PASS** | 0 语法错，0 CRLF，POSIX `dash+mawk` 八进制卫生合规 |
| 不变量与活文件残余扫描 | **PASS** | DSH 分片 `3/2/2`（`ideo` `[4825,7357,4421]` / `scrum` `[6496,6874]` / `sprint` `[6279,6373]` cp），描述 `476/476/455 ≤ 480`；6 篇方法卡 `48/44/44/48/32/32 ≤ 50` LF 行；活文件非兼容测试残余旧引用 0 处；`AGENTS.md` / `scrum/ScrumBoard.html` 0 改动 |

### PO 增补（PR #9 追加提交）

- `plugins/ideo-scrum/skills/sprint-kernel/methods/sprint-map.md`：在 `## Do Not Use When` 第 1 条明确禁止将开发者施工切片、任务清单或校验步骤写入 Sprint Map，要求每个节点保持行动者可观察体验步骤或可见系统响应（无括号旁白），并将 Neutral Example `S2`/`S3` 调整为行动者可见反馈；保留 `5–15 step`、版权头、44 LF 行（≤ 50）与零 `CC BY-NC-SA`，未触碰 `sprint-kernel/SKILL.md`。
- `plugins/ideo-scrum/template/sprint-backlog-template.md:29`：将 `### Map` Mermaid 占位行改为 `A(["<Actor>"]) --> S1["<User Experience Step (PBI-xxx)>"] --> E(["<Realized Outcome>"])`，保持零 HTML 注释、零额外说明正文与纯骨架不变。
- `scrum/sprint-57-template-unnumber/SprintBacklog.md`：将本冲刺 `### Map`（`T1–T4`）重写为 PO/AI 角色体验视角，并追加本节记录；保持 `## Test` 完全留空、`scrum/ScrumBoard.html` 零改动。
- 增补本地快检：`sprint-map.md` 44 LF 行 / 0 CRLF、`LIVE_BOARD_OK`、`node --test dsh/test/bundle.test.mjs`、`node --test --test-concurrency=1 scripts/check_dsh.mjs` 与 `python -X utf8 -I scripts/check_docs.py` 全绿（全量测试交由 PR #9 Ubuntu CI 执行）。

### 定向返工（Master 独立 Test 审阅 P0-1 / P1-1..P1-3）

- **P0-1 & 第一章停章边界**：将 `plugins/ideo-scrum/hooks/lib/{render,tracks}.sh` 的 POSIX `awk` 字符类 `/` 转义为 `\/`（修复 macOS `/usr/bin/awk` 与 BusyBox `awk` 语法报错），并五端对等收紧 `is_past_ch1` / `_PB_PAST_CH1_RE` 非带号停章词边界（`render.sh`、`tracks.sh`、`dsh/src/commitments.js`、`scripts/stranger_test/verify.py`、`plugins/ideo-scrum/board/scrum-board-server.py`），仅在行尾、ATX 闭合 `#` 或标点分隔处截断，防止 `## Architecture Decision Record` / `## Backlog Items Notes` / `## 架构 原则讨论` / `## 待办 说明` 误截第一章。
- **P1-1 & P1-2（看板与校验正则收紧）**：统一收紧 `scrum-board-server.py`（`PB_PRODUCT_HEADING_RE`、`PB_GOAL_HEADING_RE`、`ARCHITECTURE_HEADING_RE`、`CHAPTER3_HEADING_RE`）与 `scripts/board_check/constants.py` 边界，杜绝 `## Product Overview`/`### Product Vision`/`### Product Goal History`/`### 产品 目标`/`## 产品 待办`/`### Architecture Decision Record`/`## Backlog Items Policy`/`## Product Backlog Items Notes`/`## 待办 说明` 误命中，同时恢复 `### 1.1、产品` / `### 1.1：产品` / `### 1.2：产品目标` 旧中文标点兼容。
- **P1-3（`## Product` 下乱序三级标题扫描）**：修复 `scrum-board-server.py` `_has_closed_1row_table_under()` 与 `tracks.sh` `read_product_card()` 在 `## Product` 下先遇 `### Product Goal` 或 `### Summary` 时提前终止导致假 `stale`、漏拦后方未闭合表或丢失多轨名片的问题。
- **回归测试与边界**：在 `scrum-board-server.py --selftest`、`scripts/board_check/selftest_rules.py`、`scripts/hooks_test/{parity-dod-risks,monorepo-regressions}.test.mjs` 与 `scripts/stranger_test/driver.py` 补齐全部正反回归（含斜杠停章 `## 待办/事项`、散文负例、旧标点、乱序 `### Product` 闭合/未闭合、扁平未闭合表与 POSIX `awk` `\/` 转义守卫）；零改动模板、技能、方法卡、`ProductBacklog.md`、`AGENTS.md` 与 `scrum/ScrumBoard.html`，`## Test` 保持完全留空。

- [x] Gate (Increment → Test) — 2026-12-30 PR 模式（PR #9 开出并触发 Ubuntu CI 自动过门）

## Test

- **审阅与证据提交对照**：首轮独立核验与纯静态对抗审 diff 基于 `167f84d`（覆盖 `5a7d384` + `08b2ea1` + PO 两处 `Map` 增补）；定向返工修复与复核基于源码终态 `c1dd0a6`（仅动 11 个解析/钩子/常量/测试与冲刺日志文件，模板/技能/方法卡/`ProductBacklog.md`/`AGENTS.md`/`ScrumBoard.html` 相对 `167f84d` 零改动）；本提交仅落盘 `## Test` 记录，不改任何源码或测试。
- **PR #9 云端 Ubuntu CI（`c1dd0a6`）**：`Deterministic Checks` **SUCCESS**（`MERGEABLE` / `CLEAN`，run `52770282191` / job `163333031418`，覆盖全部确定性 DSH、hook、docs、pack、release、board 校验；按 Sprint 56 Retro 规则未在本地重复跑第 3/4 遍全量慢测）。
- **Master 独立本地专属校验与不变量（`c1dd0a6` 复跑全部 PASS）**：
  - `claude plugin validate --strict plugins/ideo-scrum` & `.`：**2/2 PASS**
  - `python -X utf8 -I scripts/stranger_test/driver.py selftest`：**PASS**（`selftest: ok`, `failures: []`）
  - `sh -n` + Git 索引纯 LF + POSIX `awk` 卫生（`0` `{m,n}`、`0` `[...]` 内非 ASCII、`/` 已转义为 `\/`）：**PASS**
  - 方法卡与版权/分片不变量（`167f84d` 核验、`c1dd0a6` 零触碰沿用）：`sprint-map.md` 44 LF 行（≤ 50，`5–15 step` 保留、`Do Not Use When` 无括号明禁施工切片与校验步骤）、`sprint-backlog-template.md:29` 占位符纯骨架零注释、`sprint-kernel/` 零 `CC BY-NC-SA`、SGEP L39–59 与 `# Identity` 零漂移、活文件旧编号扫描零残留、`AGENTS.md`（相对 `19513fd`）与 `scrum/ScrumBoard.html` 零改动。
- **纯静态对抗审 diff 与返工闭环（禁止子代理重跑全量测试）**：
  - 首轮（`167f84d`）检出并经 Master 逐行核实 **1 P0 + 3 P1**（`P0-1` `render.sh`/`tracks.sh` 字符类内未转义 `/` 致 macOS/BusyBox `awk` 报错；`P1-1` `PB_PRODUCT/GOAL_HEADING_RE` 裸空格误命中、死中文否定前瞻与 `1.1、` 标点回退；`P1-2` `ARCHITECTURE/CHAPTER3_HEADING_RE` 裸空格误命中散文标题；`P1-3` `## Product` 下先见非 `### Product` H3 提前中止）。反测试腐烂核查 0 弱化/删测。
  - 二轮（`c1dd0a6`）Master 逐行复核全部 6 个解析/钩子/常量文件 diff 与状态机分支：1 P0 + 3 P1 全部闭环、五端停章边界一致、正反回归齐备（`board_check` 315/315、`scrum-board-server --selftest` 92/92、`hooks_test` 63/63），无遗留 P0/P1。
- **未覆盖项声明**：本次属确定性模板/解析器变更，不改 LLM 行为提示词，故未跑无头陌生人探针（已于 `Refinement` 冻结跳过）；外部仓 `SeaPawn-Plugins`（`ideo-scrum-wiki`）与 `SeaPawn`（`selfwiki`）旧章节词同步按 Retro #4 约定留待 Sprint 57 收官后执行。

- [ ] Gate (Test → Close)
