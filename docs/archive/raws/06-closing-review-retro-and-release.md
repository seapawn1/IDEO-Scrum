---
id: RAW-06
title: "独立 Test 分层核验、归档入 scrum/sprint/、Retro 单条记忆与单提交收官"
captured_at: "2026-12-12T13:17:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
status: active-raw
sources:
  - "Sprint 36 PO 结对逐条审定原话 (2026-12-12T12:22–13:10+08:00)"
  - "plugins/ideo-scrum/skills/memory/SKILL.md & details/{sprint,closing}.md @ 0.8.2"
  - "AGENTS.md & MEMORY.md (worktree-close-from-main-checkout, review-commit-vs-evidence-commit, board-check-only-what-conventions-ask)"
supersedes_or_tensions:
  - "冲刺收官归档目标从旧 scrum/documents/（或 scrum/documents/sprint/）统一改为直接落入 scrum/sprint/sprint-NN-<suffix>.md"
  - "将『有独立审阅者（reviewer-required）』从官方指南偏离表移回常规质量保障规约（与遵守 DoD 相辅相成不矛盾）"
  - "显式优先级保留：本篇 §1.2 与 §2.2 中『归档入 scrum/sprint/ 与收官自动打 sprint-* tag』早期条文均由 RAW-11（统一收官即删活跃日志、默认不自动打 tag、保留既有历史 tag）与 RAW-05 §1.3（独立 ideo-*/ 收口删 IdeoBacklog.md 与已合入分支、未应用原型可留存不删）显式优先覆盖；Stakeholder 双档分流与交互体感改动冻结 Test 实跑门槛同步对齐 RAW-02 §1.2/§2"
---

# 06 · 独立 `Test` 分层核验、归档入 `scrum/sprint/`、Retro 单条记忆与单提交收官

## 1. PO 核心判断与原话理由

### 1.1 正式 `## 5. Test`：施工者禁自审、Master 分层调度审阅、三账实证
- **独立审阅与 DoD 相辅相成（`reviewer-required`）**：有独立审阅者与遵守 DoD 毫不矛盾（已从偏离表移归常规规约）。施工者绝不自审正式 `## 5. Test`；默认由 **Master 统筹审阅**，且 Master 须视体量与性质主动分辨是亲自核验，还是调遣干净上下文的 **`review` / 对抗找茬子代理**（尤其大 diff 或 Master 自己动过手的小活）及双档 **`Stakeholder`**（纯文档／规约走第一档硬件只读 `ideo-scrum:stakeholder` 或 `public-reader`，凡触及钩子、命令、`/compact`、选轨、看板／UI、CLI 或安装迁移等交互体感改动必在 `§2.2` 冻结并调度至少一路第二档隔离沙盒实际体验者亲手实跑，详见 `RAW-02 §1.2/§2`），既防盲区又护住 Master 上下文。
- **冻结通过线与脚本误判复盘（`tests-criteria-first`、`check-script-misses`）**：核验方法与通过线须在跑 `Test` 前于 `§2.2` 提交锁死，严禁看结果后改判据；检查脚本不得严于规约自造枷锁，一旦出现误报或漏报须逐案查明原因记录并修准脚本。
- **第 5 章三类证据分明（`record-the-tests`）**：
  1. **`Output Done` 与条目级 AC**：逐项挂可验证的新鲜证据（或说明仍有效的既有证据，精确绑定取证 commit SHA；取证后若有微调提交须注明行级差异与复验情况），缺实证绝不算过；
  2. **`Outcome Done` 价值信号**：与 `Output Done` 分列记录，需长期跨项目运行才能观测的信号如实记为「尚未观察（not yet observed）」，不虚报全量达成；
  3. **`§1.2 Risk & Fear Questions` 回标**：逐条回标 `是 / 否 / 尚未观察` 并附证据；事先约定必过的风险若为 `否` 直接阻断通关。
- 达标后经 `Gate (Test → Close)`（PO 或获权 Master 签署，AC 无特殊要求时过目即验收）进入收官动作。

### 1.2 Sprint Review 压缩入 `scrum/sprint/` 与产品日志保鲜
- **Review 与 Retro 是收官时的动作，不在冲刺日志设第 6、7 章**。
- **外部视角把关**：Sprint Review 如需外部视角看增量，仅由 PO 或 Master 唤起只读 `stakeholder` Agent（优先项目专用卡，次选通用 Agent 喂 `ProductBacklog.md §2.1` 角色卡），施工者禁自唤。
- **直接归档至 `scrum/sprint/` 并清场（`review-at-close`）**（PO `2026-12-12 13:10+08:00` 新目录定案）：
  1. 将 `scrum/sprint-NN-<suffix>/SprintBacklog.md` 压缩提炼为关键决策、认知转折与测试证据摘要（保留历史承诺表与门禁快照原字不动），保存为 **`scrum/sprint/sprint-NN-<suffix>.md`**，随即删除活跃文件夹 `scrum/sprint-NN-<suffix>/` 及本期附属临时草稿／探路原型；
  2. 若本期顺带触发某个独立 `scrum/ideo-<suffix>/` 的收口，按 `RAW-05 §1.3` 与 `RAW-11 §1.1` 执行 Review 动作 + Retro 记忆后删除已收口 `IdeoBacklog.md`、已合入本地 `ideo-<suffix>` 分支及已应用／废弃临时物（不留归档 `.md`；未应用的原型可保留在 `ideo-<suffix>/` 下不删）；
  3. **刷新 `scrum/ProductBacklog.md`（`fresh-at-review`）**：完工条目从 `## 3` 移出（历史交由 Git 提交与 `sprint-*` tag），未完保留在 `## 3`，删净过时描述。

## 2. Retro 独立单条记忆与单提交收官六步曲

### 2.1 Retrospective：只写独立可检索记忆条目（`retro-in-memory`、`disputed-points`）
- 收官时 Master 列出本期争议点或深研点供拍板分流（需后续动手的先登记 `ProductBacklog.md` 新 PBI；大型持久专题文档放仓根 `docs/`；可复用经验进项目记忆）。
- **记忆铁律**：无论是 Sprint Retro 还是独立 IDEO Retro，只把真正高杠杆、跨期可复用的核心认知／教训写成项目记忆（memory）中的**单条独立可检索文件**（含现象、根因、下次做法；索引只放一行钩子）。**不写按冲刺打包的 Retro 总结档，不塞进 `CLAUDE.md` / `AGENTS.md`，无真教训则写 0 条**；极具普适性的硬标准可经确认升格进 `ProductBacklog.md §1.3` DoD。

### 2.2 单提交收官与对外发布边界（`one-closing-commit`、`outward-needs-po`）
1. 含路径／名称迁移时，收官提交前全仓 grep 旧值清零（验证脚本与记录拆分旧禁词防自命中），并扫一遍全量新增 diff 确保零私有地址／凭据／令牌泄漏；
2. **Review 与 Retro 在仓库内产生的改动合为唯一一个收官提交**（仓外记忆不往仓内硬拷凑数）；
3. 若在 `.claude/worktrees/` 工作树施工，先停掉占用该目录的后台进程／子会话，退出回主检出 `main`，再 fast-forward 合入 `main`；
4. 打与冲刺同名的附注 Git Tag `sprint-NN-<suffix>`；
5. 移除 worktree 工作树并删除已合入的同名本地分支；
6. **对外动作边界**：未获明确授权（或处于限时等待模式的不可逆熔断保护下）时，绝不擅自 `git push` 或发版（发版改号前必先核 `origin/main` 既有 tag 防同号缓存污染；若 PO 已明确将全权发布交办给 Master，则由 Master 核验完检查点后执行并留痕）。

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 |
| --- | --- |
| 冲刺归档路径统一改为 `scrum/sprint/sprint-NN-<suffix>.md`（废除 `scrum/documents/`） | Sprint 36 PO 原话（`2026-12-12T13:06–13:10+08:00`） |
| 独立审阅者归入常规质量保障（非指南偏离），由 Master 统筹分流子代理与 `stakeholder` | Sprint 36 PO 原话（`2026-12-12T12:22 & 13:00+08:00`） |
| 标准先行冻结、三账分记、Retro 单条入记忆（Sprint 与 IDEO 同核）、单提交打同名 Tag 收官 | Sprint 36 PO 原话（`2026-12-12T13:00–13:06+08:00`）、`details/{sprint,closing}.md`、`AGENTS.md` |
