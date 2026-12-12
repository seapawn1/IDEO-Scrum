---
id: RAW-06
title: "独立 Test 核验、Sprint Review 保鲜归档、Retro 记忆沉淀与发版收官纪律"
captured_at: "2026-12-12T11:56:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
status: draft-v1-awaiting-po-review
sources:
  - "旧 plugins/ideo-scrum/template/sprint-backlog-template.md (## 5. Test 备注) @ 0.8.2"
  - "plugins/ideo-scrum/skills/memory/SKILL.md (Running a Sprint 后半核验与收官条款) & details/{sprint,closing}.md @ 0.8.2"
  - "AGENTS.md (冲刺与收官、插件验证、脱敏底线)"
  - "MEMORY.md (worktree-close-from-main-checkout, review-commit-vs-evidence-commit, check-script-explicit-phrase-near-miss, board-check-only-what-conventions-ask, plugin-version-check-origin-before-release)"
supersedes_or_tensions:
  - "明确区分第 4 章施工自检与第 5 章独立正式 Test，两者间以角色职责交接直连，收束于单一 Gate (Test → Close)"
---

# 06 · 独立 `Test` 核验、Sprint Review 保鲜归档、Retro 记忆沉淀与发版收官纪律

## 1. PO 核心判断与原话理由

### 1.1 正式 `## 5. Test`：施工者绝不自审、标准先行冻结、三类账本分明 `[现行定案 + 实战记忆沉淀]`
- **独立审阅铁律（`reviewer-required`）**：谁写的代码／文档，谁绝不能当正式 `## 5. Test` 的主审人。
  - 有独立 Developer 施工时 → 默认由 **Scrum Master** 主审（可按需加派专项校验子代理或 PO 点名的只读 `stakeholder`）；
  - 当 Master 自己亲手改了文件，或像本冲刺一样 **PO 亲自下场与 Developer 结对施工（`po-as-developer`）** 时 → 必须派发**全新只读子代理**开展独立对抗核验，绝不自写自判。
- **标准先行冻结（`tests-criteria-first`）**：测什么、怎么测、通过线是什么，必须在进场跑正式 `Test` 之前就写进 `§2.2 Refinement` 并提交入库，**严禁看到测试结果后再回头改低判据**。
- **检查脚本只查规约真要求的，误判逐案复盘（`check-script-misses`、`board-check-only-what-conventions-ask`）**：当自动化检查脚本报错或漏报时，绝不盲目顺从脚本把模型做对的事判成错，也不草率打补丁糊弄——必须逐例核对规约原意与正反例（含「提到但不是」近邻负例），把误报／漏报原因写清楚再修脚本。
- **第 5 章证据记录三账分列（`record-the-tests`、`review-commit-vs-evidence-commit`）**：
  1. **`Output Done` 与条目级 `Acceptance Criteria`**：逐条挂出可复现的新鲜实证（或指明仍有效的既有证据及未失效原因），每条证据标明取自哪个精确 commit SHA（若取证后又有微调提交，写明改了哪几行、为何旧证据仍成立或补跑重验）；任何适用却无实证的标准一律不算通过。
  2. **`Outcome Done` 价值信号**：与 `Output Done` 分开单列如实记录——跨周期／长期使用后才能观测到的信号诚实记为「尚未观察（not yet observed）」，绝不谎称整份 DoD 已全量达成；若出现反面证据则记「未满足」并评估影响。
  3. **`§1.2 Risk & Fear Questions` 逐条回标**：每条风险问题明确回标 `是（yes）` / `否（no）` / `尚未观察（not yet observed）` 并附简要依据；凡事先约定为本期必过线的风险若标为 `否`，直接阻断 `Test` 通过。
- **轻量修补 vs 退回重做**：`Test` 中抓出的局部小瑕疵可在当章内修复并完整重跑证据；若暴露方案或范围级偏差，须经显式 `Gate` 决定退回更早阶段。最终在章末由 PO（或书面授权范围内的 Master）签署 `Gate (Test → Close)`（若 AC 未额外要求复杂仪式，PO 过目点头即完成验收 `acceptance-when-written`）。

### 1.2 Sprint Review 与收官保鲜：日志只留活真相，历史交给归档与 Git `[现行定案]`
- **Review 与 Retro 是收官动作，不在冲刺日志里额外加第 6、第 7 章**。
- **外部视角独立唤起**：Review 需要外部视角审视增量时，**仅由 PO 或 Master** 唤起只读 `stakeholder` Agent（优先项目专用角色卡，次选通用 Agent 喂 `ProductBacklog.md §2.1` 角色卡），施工者禁自唤；反馈归 PO 决定是否转化为新 PBI。
- **压缩归档与临时物大扫除（`review-at-close`）**：
  1. 将当期 `SprintBacklog.md` 压缩提炼为关键决策、认知转折与证据摘要（**历史承诺表与阶段门快照保持原字不动**），重命名归档至 `scrum/documents/sprint/sprint-NN-<suffix>.md`（或项目既有 `scrum/documents/` 归档路径），删除已空的 `scrum/sprint-NN-<suffix>/` 活跃夹；
  2. 将本期已完结的 `IdeoBacklog.md` 连同测试证据归档至 `scrum/documents/ideo/ideo-<suffix>.md`；
  3. **彻底删除**本期用作参考的一次性低保真原型与临时过程草稿（确认不误删归档日志与保留证据，且全量新增 diff 脱敏零凭据／零私有地址泄漏）。
- **刷新 `ProductBacklog.md`（`fresh-at-review`、`SP-2`）**：已完成 PBI 移入 `§3.2 Done and closed` 并链向归档冲刺日志；未完 PBI 退回 `§3.1 Current items`；顺手删掉 `§2.2` 或条目里已过时的旧描述，不留修订流水账（版本历史全权交由 Git）。

## 2. 机制边界与豁免（Retro 记忆、单提交收官与对外动作红线）

### 2.1 Sprint Retrospective：只存高杠杆可复用单条记忆，绝不污染指令文件（`retro-in-memory`、`disputed-points`）
- **争议与深研点提炼（`disputed-points`）**：收官时由 Master 列出本期有争议或值得深挖的候选项，由 PO 挑出哪些存入 `scrum/documents/` 专题档、哪些沉淀进项目记忆、哪些转成新 PBI。
- **一条教训一篇独立可检索记忆**：
  - 只保存经真实踩坑或实战验证、跨冲刺可复用的关键教训（写清：现象／坑点、为什么、下次怎么应用），一条一个独立记忆文件，索引只留一行钩子不重复正文；
  - **三不写**：① 绝不写按冲刺打包的「Sprint NN Retro 总结报告」；② 绝不把教训随手塞进 `CLAUDE.md` / `AGENTS.md` 等全局指令文件，也不私自混入插件规约；③ 本期若无真正有复用价值的新教训，就坦然写 **0 条**，绝不为凑数硬编鸡汤。
  - 若某条质量改进极其普适，经 PO 同意后可正式升格进 `ProductBacklog.md §1.3` DoD。

### 2.2 单提交收官、worktree 退出顺序与对外发布专有许可（`one-closing-commit`、`outward-needs-po`）
- **标准收官六步曲**：
  1. 若本期含路径／名称迁移，收官提交前全仓 grep 旧值到零（注意证据脚本与归档记录避免原样拼出旧禁词造成自命中，`evidence-script-split-old-words`）；
  2. **Review 与 Retro 的仓内改动合并为唯一一个收官提交**（仓外记忆不往仓内硬拷凑数）；
  3. **worktree 安全合入顺序（`worktree-close-from-main-checkout`）**：若在 `.claude/worktrees/` 隔离工作树施工，收官时先停掉任何以该 worktree 为 cwd 的后台进程／子会话（并核对本地测试 profile 未悬挂指向该目录），退出回到主检出 `main`，再执行 fast-forward 合入 `main`；
  4. 打与冲刺文件夹同名的附注 Git Tag（`sprint-NN-<suffix>`，写明本期达成成果）；
  5. 移除 worktree 工作副本并删除已合并的同名本地分支；
  6. **对外动作严守 PO 专有授权（`outward-needs-po`、`mid-sprint-release`、`plugin-version-check-origin-before-release`）**：任何阶段门（含 `Gate (Test → Close)`）默认都不自动涵盖 `git push`、改发版版本号或对外发布 Release；冲刺中途若已有就绪增量也可经 PO 同意先行发版而冲刺继续；每次改号发版前先核 `origin/main` 已发布标签，绝不用远端已占用的旧版本号重装不同内容（防宿主同版本号不刷缓存）。

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 | 状态 |
| --- | --- | --- |
| 施工者绝不自审正式 `## 5. Test`；标准在 `§2.2` 先行提交冻结 | `Memory: reviewer-required`、`tests-criteria-first`、`details/sprint.md` | 现行定案 |
| 检查脚本不得严于规约，误报／漏报逐例复盘并配近邻负例 | `Memory: check-script-misses`、`MEMORY: board-check-only-what-conventions-ask`、`check-script-explicit-phrase-near-miss` | 现行实战沉淀 |
| `Test` 分记 `Output Done`（绑 commit SHA）、`Outcome Done` 信号与 `§1.2` 风险回标 | `Memory: record-the-tests`、`MEMORY: review-commit-vs-evidence-commit` | 现行定案 |
| Review 压缩冲刺日志入 `scrum/documents/`、归档 IDEO 证据、清原型、刷新 `ProductBacklog` | `Memory: review-at-close`、`fresh-at-review`、`details/closing.md` | 现行定案 |
| Retro 只存单条独立可检索记忆，不写按期打包总结、不塞 `CLAUDE.md` | `Memory: retro-in-memory`、`disputed-points`、`AGENTS.md` | 现行定案 |
| Review + Retro 合出单个收官提交，先回主检出再 ff 合入、打同名 Tag、删 worktree 与分支；push/release 必经 PO | `Memory: one-closing-commit`、`outward-needs-po`、`MEMORY: worktree-close-from-main-checkout`、`AGENTS.md` | 现行定案 |

## 4. 待 PO 深聊拍板焦点

1. **冲刺日志归档路径细节**：现行 `details/closing.md` 写的是归档到 `scrum/documents/sprint-NN-<suffix>.md`（或已有归档子目录），而本仓实际归档在 `scrum/documents/sprint/sprint-NN-<suffix>.md`（与 `scrum/documents/ideo/` 对称）。Wiki 里我们直接统一推荐更规整的 **`scrum/documents/sprint/` + `scrum/documents/ideo/` + `scrum/documents/feedback/`** 三子目录标准布局（同时兼容老项目既有平铺目录），好不好？
2. **「打与冲刺同名 Git Tag」这条通用性**：对于插件本体和没正式发版号的普通应用项目，每次冲刺收官都打一个 `sprint-NN-<suffix>` 的 Git Tag 这条习惯，你是希望作为全项目通用默认规矩写进 Wiki，还是标为「可选／按项目发版习惯决定」？
