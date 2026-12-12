# Sprint Backlog — Sprint 36 (protocol-and-raw-corpus)（已归档）

> Started: 2026-12-12 | Closed: 2026-12-12 | Branch: sprint-36-protocol-and-raw-corpus（已 `--no-ff` 合入 `main` @ `56b8c52`） | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: SeaPawn + Sprint 36 Developer
> Status: 已收官归档（`PBI-116`、`PBI-125`、`PBI-126` 全部完成，版本保持 `0.8.2` 暂不发版，tag `sprint-36-protocol-and-raw-corpus`）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 协议定型、双插件可真关与个人意志原料成库：定稿精简的角色命令、双端通用只读外部视角与带显式阶段门禁的日志模板，把规约层拆成可真正启停的独立伴生插件骨架，并逐主题深度沉淀持久可溯源的个人方法论原料库，让新流程可立即真机试跑并为下期 Wiki 编译备齐高保真弹药。 |
| --- | --- |

### 1.2 Risk & Fear Questions（收官回标）

| 风险 | 验证问题 | 收官回标 |
| --- | --- | --- |
| 阶段门禁、轻量 How 与 go-ahead 落点相互打架 | 定稿后的冲刺／IDEO 阶段间显式门禁（默认 PO 拍板、明确授权后 Master 代理）、够开工即止的 `How` 与 `go-ahead` 落点，在 3 命令、3 模板与过渡规约中是否口径一致，既不滑向瀑布详设也不削弱关键拦截？ | **是** |
| 拆双插件后跨插件唤起、链接或双端真开关失效 | 在 CC 禁用独立伴生插件后，规约层是否从 `/` 菜单与模型技能表彻底消失；启用时跨插件唤起、DSH `Config` schema 挂载期真卸载、承诺／护栏／风险注入与 `check_dsh.mjs` 是否全链路通过？ | **是** |
| stakeholder 下沉只读 Agent 后双端失衡或丢角色卡约束 | CC 只读 `stakeholder` Agent 与 DSH 对等配置是否均强制新鲜上下文且禁改源码，调用时强制带入 `ProductBacklog.md §2.1` 角色卡（优先项目专用卡），并守住 Sprint Review 仅由 PO／SM 唤起？ | **是** |
| raw 原料库混入发布包或沦为杂乱转录 | 持久 `raws/` 原料目录是否排除在双端发布包外、按主题结构化分篇且保留 PO 原始判断与出处，可供下期 LLM-Wiki 编译直接消费而不丢真意？ | **是** |

## 2. 关键决策与交付压缩（`PBI-116` M、`PBI-125` M、`PBI-126` L）

提交链：`3d9a09d`（7 份纯骨架协议原件 + `raws/` 初版）→ `792c2b5`（PO 追加门禁第 8 条）→ `d04f13e`（`raws/README.md` + `01–07` 封板 `immutable-raw`）→ `db8b33f`（同步并行 Sprint 37 `main` 基线）→ `7536913`（双插件拆包、DSH 真开关与只读 `stakeholder`、目录迁移与脚本/文档收口）→ `47c14b4`（修复独立复核 `B1/B2/N1–N5` 并补强 PO 两项 `5. Test` 边界规约）→ `1aec88f`（SM 独立 `## 5. Test`）→ `56b8c52`（`--no-ff` 合入 `main`）。

1. **主插件 `ideo-scrum` 去私货纯原典化（`PBI-116` / `PBI-126`）**：
   - 3 份日志模板（`product` / `sprint` / `ideo`）清零备注与顶行元数据，仅留纯格式骨架：冲刺模板固化 `§2.1` 纯体验 Map（零 HMW）、`§2.2` 自由留白、纯 Scrum 轻量 `How` 与 **4 道 `Gate`**（砍掉 `Increment → Test` 冗余门禁）；IDEO 模板固化 `§2.1 POV`（Bootleg 填空句式，已入 `ATTRIBUTION.md §3.2`）+ `§2.2 HMW` 与 **4 道非线性模式 `Gate`**（砍掉 `Prototype → Test` 门禁）；产品日志不设门禁。
   - 角色命令收敛为 3 份纯原典薄核：`commands/master.md`（由 `scrum-master.md` 改名，SG2020 原文）、`commands/developer.md`（SGEP 2026.1 `Product Developer` 去人类限制）、`commands/supporter.md`（SGEP `Supporter` 原文）；删除 `commands/stakeholder.md`，下沉为单源只读 `agents/stakeholder.md`（`tools: Read, Grep, Glob, Skill` + `disallowedTools`）。主插件移除 `skills/memory/`，`plugins/ideo-scrum/**` 对规约层 **0 反向引用**。
2. **伴生插件 `ideo-scrum-wiki` 双端真开关与 DSH 单源只读 `stakeholder`（`PBI-125`）**：
   - `.claude-plugin/marketplace.json` 登记双插件 `ideo-scrum` 与 `ideo-scrum-wiki`（版本 `0.8.2`）；`plugins/ideo-scrum-wiki/` 承载技能 `wiki`（`SKILL.md` + 13 份 `details/*.md`，退役 `flow-maps.md`，按 PO 最新拍板 100% 对齐作 Sprint 38 基板，跨插件零逃逸 `../`），配深度感知 `hooks/wiki-trigger.sh`（`PostToolUse(Skill)` 仅在 `scrum-kernel`/`sprint-kernel` 与 `SessionStart(compact)` 触发，禁用即零残留）。
   - DSH `dsh/index.js` 导出非 volatile `export const Config`（`wiki | memory | off`），关闭时挂载期真卸载 `wiki*`；`cordis.patch.yml` 新增 `preset-stakeholder`（`!!js` 单源剥离 `agents/stakeholder.md` frontmatter，`tool-fs` 锁死 `{ write: false, edit: false }`）与 `tool-stakeholder`（`maxDepth: 1`）。
3. **持久 `raws/` 原料库与极简 `scrum/` 架构（`PBI-126`）**：
   - 仓根落盘 `raws/README.md` 与 `raws/01–07` 共 8 份 `status: immutable-raw` 原料档（收纳 PO 拍板的 Master 获权零死禁区、可选 `PO 限时等待授权模式`、Supporter 0 决策纯传话、Dev 完第 4 章必留空第 5 章硬停手、Master `5. Test` 多手段验证调度、单条指南偏离 `only-po-human`、IDEO 收口整夹删净不留档不打 tag 但必做 Retro 记忆等），严格排除在 `docs/` 与双端发布包外。
   - 废除 `scrum/documents/` 中间层，历史冲刺归档迁入 `scrum/sprint/`、`ExpertNotes.md` 迁入 `docs/ExpertNotes.md`；同步适配 `board_check/check.py`、`check_dsh.mjs`、`check_docs.py`、`stranger_test/{driver,verify}.py`、`.claude/agents/*.md` 与中英文公开文档。

## 3. 独立 `## 5. Test` 与收官决定（证据基准：`7536913` 首审 → `47c14b4` 复验全绿）

- **首轮独立复核抓 bug 与闭环**：独立只读 diff 复核子代理（`Explore`）在 `7536913` 抓出 `B1`（`check_dsh.mjs` 误删第 13 条 `PBI-112` 与 Sprint 33 六项安全/同构回归）、`B2`（`check.py` `####` 提前截断、加粗冒号 `**` 残留、`Forecast:` 散文拆词）及 `N1–N5`；`47c14b4` 一次性闭环全部修复并补强 PO 两项 `5. Test` 边界规约。
- **SM 独立复验全绿（`47c14b4`）**：`claude plugin validate --strict` 三处（`ideo-scrum`、`ideo-scrum-wiki`、`.`）全 PASS；`plugin-dev:plugin-validator`（显式 `model: haiku`，实报 `Gemini 4 Hydrogen (Medium)`）两轮均 **0 阻塞 / 0 警告**；`node --test scripts/check_dsh.mjs` **13/13 PASS**；DSH `0.2.3-alpha.4` 真 `app.asar` `@deepseek-ai/schemastery` 实测 `Config`（`VOLATILE: false`）与 `cordis.patch.yml` 挂载通过；`sh -n` x2 OK、`commitments.sh` 同构 **`true`（735 字）**、`wiki-trigger.sh` 正反例/伪造/空行/opt-out 全过；`npm pack` **`0.8.2` · 98 文件（`205,856 B`，`raws/`/`skills/memory/`/`hooks/` 均为 `0`）**；`check_docs.py` **204 链 0 错** / `--selftest` **19/19**；`board_check selftest` **117/117**（实读 `PBI-116/125/126`）；`stranger_test selftest` **ok**；三核心内核、`dsh/chunks.js`、`AGENTS.md`、`CLAUDE.md` 与 `0.8.2` 全 **`0 B` diff**；`git ls-files references/` **`0` 追踪**；UTF-8 无 BOM 全 LF、实密 `0`。Output Done **4/4 满足**、Outcome Done **4/4「尚未观察」**、`§1.2` 四风险 **4/4「是」**。
- **遗留转交（入 Sprint 38 `PBI-109` 精化备忘）**：2 处核心内核冻结红线 `Handback`（`ideo-kernel/SKILL.md:22` `"with no stage gates between modes"` 与 `cross-domain-reference-scan.md:42` 旧 `scrum/documents/`）保持 `0 B` 转交 Sprint 38 统筹；`N6` 15 份迁移前历史归档保持 `R100` 不回改（符合 `AGENTS.md`）；`AGENTS.md:47,59` 旧写法待 PO 另行授权更新。
- **Review & 收官决定（`2026-12-12T14:42:42+08:00[Asia/Shanghai]`）**：PO SeaPawn 签 `Gate (Test → Close)` 并批准直接收口（版本保持 `0.8.2`、暂不推送远端）。已 `--no-ff` 合入 `main`（`56b8c52`）、归档本日志、刷新 `ProductBacklog.md`、打 tag `sprint-36-protocol-and-raw-corpus`、落盘 3 条 Retro 记忆（`dual-plugin-pure-core-and-wiki-substrate.md`、`dev-stops-blank-ch5-master-dispatches-test.md`、`independent-diff-audit-catches-dropped-tests-and-regex-traps.md`），归档 Sprint 36 Dev 会话、删工作树与分支，并同步彻底删除磁盘未追踪临时中文翻译 `references/ideo-scrum-memory-zh/` 与已收编反馈 `scrum/documents/feedback/20261212-0903-solo-ai-sprint-sizing-not-human-fatigue.md`。
