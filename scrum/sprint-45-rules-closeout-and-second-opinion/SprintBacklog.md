# Sprint Backlog — Sprint 45 (IDEO 摘要外置、统一收官去自动 tag 与第二意见节点)

> Started: 2026-12-22 | Branch: worktree-agent-a2fe9db8118fb2d40 | PO: SeaPawn | SM: Master（全权代理，2026-12-22T15:09:15+08:00 起） | Dev: sprint-45-dev
> Now: ## 5. Test 独立三台账核验与 6 项定修全部通过，Gate (Test → Close) 已由全权 Master 复读 Sprint Goal 签发，进入统一轻快 Review 与 Retro 收官（依 PBI-140 默认不打自动 sprint-* tag）
> Waiting for PO: None（PO 全权授权推进中；三期收官后执行远端查重、脱敏扫描、发版推送与本机插件更新）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 规约更顺手、收官更轻快、决策更有边界：独立 IDEO 日志只留精简摘要而把发散原料放进同夹外置文件、Sprint 与 IDEO 按同一套轻快 Review 与 Retro 收官且不再强制自动打日常冲刺 tag，同时团队拥有插件自足的独立去偏第二意见指南与三层不可越权边界，照着就能在日常与全权委托下稳健推进。 |
| --- | --- |

> 背景（表外，不进承诺）：Sprint 43 已把伴生 Wiki 24 篇余量拉开（中位余量 1,149 B、`_index.md` 余 1,552 B），现集中落地积攒的 3 项规约演进并顺手同步 Sprint 44 预留的两行钩子文案。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 取消自动 tag 破坏历史溯源与编号 | 取消未来冲刺自动打 `sprint-*` tag 后，`wiki_lint.py`、新 PBI 编号（`max+1`）与新冲刺号规则是否仍完整兼容既有 `sprint-28..44` 历史 tag、不动任何历史 tag，且在全仓活跃文件（`AGENTS.md`、Wiki、`raws/`、`README`、`quick-start`、`glossary`）零残留「收官必打 tag」旧说法？ |
| `IdeoBacklog` 摘要规约破坏 L0 零耦合 | 明确 `IdeoBacklog.md` 仅留摘要、发散材料放同夹子目录并在收官时整夹删净后，主插件 L0 模板（`ideo-backlog-template.md`）与核心内核是否保持严格零改动与零 Wiki 反向耦合，且 `board_check` 正常解析含子目录的 `scrum/ideo-*/`？ |
| 第二意见节点触发 `stakeholder` 停手或越权 | 新增的 `roles/second-opinion.md` 是否零绑定外部插件名，并写清 SGEP 身份指派防停手反问、强推理模型档位（不写死厂商型号）、Dev 仅限形成性参考禁代第 5 章 Test、以及 L3 恒压过避死锁且沉默永不构成 L3 授权？ |
| 多规约叠加撞线或引发现有校验回归 | 本次叠加 3 项规约演进与 Sprint 44 两行钩子同步后，全部 25 篇主题节点、`_index.md` 与 `SKILL.md` 是否均保持 `<= 6,144 B` 纯 LF 且留有充足余量，且 `wiki_lint`、`check_docs`、`check_dsh`、`board_check` 与 `validate --strict` 全绿？ |

Gate (Why → What): 2026-12-22T16:30:00+08:00 — Master 经 PO 2026-12-22T15:09:15+08:00 全权授权，复读 Sprint Goal 签发进入 What

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / AI 角色会话"]) --> S1["1. 遇重要不确定决策时按 roles/second-opinion.md 走去偏 stakeholder 第二意见并严守 L1/L2/L3 边界 (PBI-142)"]
    S1 --> S2["2. 独立 IDEO 探索只留精简摘要于 IdeoBacklog.md，发散原料放同夹子目录 (PBI-138)"]
    S2 --> S3["3. Sprint 与 IDEO 统一走 Review 与 Retro 轻快收官、删活跃夹合入 main 且不再强制自动打 sprint-* tag (PBI-140)"]
    S3 --> S4["4. wiki_lint、check_docs、board_check 与双端文档全量自洽无旧说法 (PBI-138/140/142)"]
    S4 --> E(["规约顺手、收官轻快、决策有边界的跨宿主方法论体系"])
```

### 2.2 Refinement

- **Selected PBIs**: `PBI-138`, `PBI-140`, `PBI-142`
  - Dev 核对复杂度规模：`PBI-138`（S）、`PBI-140`（M）、`PBI-142`（M），另顺手完成 Sprint 44 预留的两行钩子文案同步（S），整期综合规模 **`L`**。
- **已拍板口径（PO 全权授权 + Fable 只读 `stakeholder` SME & Governance 第二意见裁定）**：
  1. **`PBI-140`（统一 Sprint/IDEO 收官 + 取消自动打 `sprint-*` tag）**：
     - 统一 Sprint 与独立 IDEO 收官动作：二者均走 Review（验收／结论落账、直接删活跃 `scrum/sprint-*/` 或 `scrum/ideo-*/` 夹与原型、刷新 `ProductBacklog.md`、持久规格归入 `docs/`）与 Retro（跨期教训与被否决／做废项负结果单条写入项目记忆），在单次收官提交合入 `main`、清分支与 worktree 并刷新 `ScrumBoard.html`。
     - 取消「收官必须自动打 `sprint-*` tag」强制规定，改为**默认不打 tag、仅在 PO 显式指定（如发版或里程碑）时才打**；既有历史 `sprint-*` tag 永久保留、绝不执行 `git tag -d`；未来无 tag 冲刺的新 PBI 号（`max + 1`）、新冲刺号与已删终版日志回溯改靠 `git log` / 提交历史（兼容既有历史 tag）。
     - 全仓清零「收官必打 `sprint-*` tag」旧说法：同步更新 `AGENTS.md`（PO 已全权授权本轮改 `AGENTS.md`）、`README.md`、`README.zh-CN.md`、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`、`docs/maintaining.md`、`docs/maintaining.zh-CN.md`、`docs/glossary.md`（保留 `sprint-* tag` 词条以满足 `check_docs.py:37` `GLOSSARY_TERMS`，将其定义更新为历史保留与 PO 显式指定可选 tag）、`scrum/ProductBacklog.md`（仅 §2.2 架构图与 §3 备注行，不提前删待选 PBI 卡片）、`raws/11`、`raws/_schema.md`、伴生 Wiki（`SKILL.md` Mermaid、`_index.md`、`workflows/sprint-close-and-retro.md`、`workflows/ideo-discovery-and-prototypes.md`、`artifacts/scrum-workspace.md`、`workflows/sprint-setup-and-splitting.md`、`artifacts/product-log.md`）与 `scripts/board_check/check.py:819` 提示文案。
     - `scripts/wiki_lint.py` 兼容升级：`discover_sprint_sources()` 与 `prepare-corpus` 保留既有 `git tag -l "sprint-[0-9]*-*"`（保证历史 `S28..S44` 有效），同时扩展从 Git 提交历史中出现过的 `scrum/sprint-<NN>-*/SprintBacklog.md`（`NN >= 28`）发现无 tag 新冲刺 `S45+`；`--selftest` #27 同步覆盖「历史 tag + 无 tag 提交派生 `S<NN>` 通过、不存在 `S<NN>` 红灯失败」。
  2. **`PBI-138`（独立 `IdeoBacklog.md` 精简摘要与外置发散／过程材料）**：
     - 严守 L0 零耦合：`plugins/ideo-scrum/template/ideo-backlog-template.md` 与 `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md` 严格 `0 B` 不动。
     - 就地修订 `raws/05-ideo-toolbox-and-disposable-prototypes.md`（`updated_at: "2026-12-22"`）、`workflows/ideo-discovery-and-prototypes.md` 与 `artifacts/scrum-workspace.md`：明文规定 `IdeoBacklog.md` 只留精简摘要、核心共识、选定原型方向与 5 道模式 Gate；参考扫描卡、头脑风暴原始池、候选方案全文、原型脚本统一外置到同夹子目录（如 `sketches/`、`prototype/`），收官时整夹删净；在 `scripts/board_check/check.py` 补 1 条含子目录 `scrum/ideo-*/` 的解析回归自测。
  3. **`PBI-142`（伴生 Wiki 新增 `roles/second-opinion.md`；采纳 Fable 第二意见 1A + L3 压过避死锁）**：
     - `raws/` 采用 **1A 就地演进**（不新建 `RAW-12`）：在 `raws/01`（`§1.2`）补入 L1/L2/L3 升级与沉默不授权边界，在 `raws/02`（`§1.2`/`§2`）补入去偏打包法、`stakeholder` 身份防反问、强推理模型档位与 Master/Dev 边界，并在 `supersedes_or_tensions` 显式保留 `RAW-08..11` 对旧条款的优先覆盖，同步复核并刷新受影响引用 Wiki 节点的 `updated`。
     - 新增 `plugins/ideo-scrum-wiki/skills/wiki/roles/second-opinion.md`（紧凑 `[RAW-NN#X.Y]` 溯源、纯 LF、`<= 5,300 B`，从 `roles/context-protection.md:4` 迁入 `"neutral second-opinion brief"` 别名确保 `0 shared_aliases`）：① 插件独立自足、严禁点名任何外部插件／技能名；② 去偏打包法（剥离前置讨论、己方草稿与倾向，只传待决问题、硬约束与一手原始材料）；③ 载体复用双端硬件只读 `ideo-scrum:stakeholder` 并必须显式指派 SGEP 身份（`§2.1` 角色卡 / `Subject matter expert (SME)` / `Governance`）防停手反问，因先载两内核仅用于重要／高成本／拿不准决策；④ 显式要求强推理高能力模型档位（不写死厂商型号、严禁轻量快模型评判、宿主受限时按 `model-alias readback` 披露）；⑤ Master 与 Dev 共用边界（Dev 仅限设计／施工期形成性参考，严禁替代 `## 5. Test` 正式独立审阅，不越权改范围／AC）；⑥ **L1 / L2 / L3** 三层边界（按决策意图而非口头媒介区分试探性偏好与明确 PO 拍板／否决；L1 PO 在场问 PO；L2 PO 全权且不在场且在书面授权内且无 L3 触发时征求后由 SM 拍板并记理由；L3 外发／不可逆红线、`Product`/`Product Goal` 变更、推翻 PO 明确品味或否决、重大方向转弯，先整理第二意见利弊与推荐后**硬停升报 PO**，除非书面交接明文逐项豁免，**沉默与超时永不构成 L3 授权**）。
     - 同步对齐 `roles/delegation-and-authority.md`（明确全权为上限而非保留决策空白支票；遇实证冲突先通知 PO 并按 `[[second-opinion]]` 分级，仅 L2 允许无及时回复继续，沉默永不授权 L3）、`roles/context-protection.md`、`roles/stakeholder-review.md` 与 `_index.md`（保持 `<= 5,500 B` 充裕余量）。
  4. **Sprint 44 预留 2 行钩子文案同步**：就地更新 `raws/07-board-departures-and-dual-host-boundary.md:41`（`updated_at: "2026-12-22"`）与 `architecture/dual-host-architecture.md:24`，准确同步 `c08ac25` 落地的 `transcript_path` 双插件条件核对压缩钩子（角色/`scrum/` 写操作门控、非角色静默、完整正文判据）。
  5. **日志追加**：按严格式向 `raws/_log.md` 追加 `revise`、`compile`、`lint` 条目。
- **Acceptance Criteria（验收标准）**：
  - **AC1**：全部 25 篇主题节点（含新增 `roles/second-opinion.md`）、`_index.md`、`SKILL.md` 均为纯 LF、`<= 6,144 B`（主题节点 `<= 5,400 B`、`_index.md <= 5,500 B`），`wiki_lint.py check` 0 错 0 警，`0 shared_aliases`。
  - **AC2**：`PBI-140` 全仓活跃文件 grep「收官必打／自动打 `sprint-*` tag」归零，Sprint 与 IDEO 收官表述一致，历史 tag 零删除且 `wiki_lint.py` 兼容既有 tag 与无 tag 提交派生 `S<NN>`。
  - **AC3**：`PBI-138` 零触碰 L0 `plugins/ideo-scrum/**`，`board_check` 对含子目录的 `scrum/ideo-*/` 回归通过。
  - **AC4**：`PBI-142` 新节点零外部插件名、L1/L2/L3 与 `delegation-and-authority.md` 零矛盾，且 `dual-host-architecture.md` / `raws/07` 准确同步 Sprint 44 压缩钩子现状。
  - **AC5**：全套确定性回归全绿（`wiki_lint` check + `--selftest`、`check_dsh.mjs` 14/14、`check_docs.py` + `--selftest`、`board_check` selftest、`driver.py selftest`、`npm pack --dry-run` 0 `raws/`、`validate --strict` 3/3）。
- **Outcome Criteria（结果标准）**：独立熟手与陌生人读者仅凭公开文档与伴生 Wiki，能准确说出统一后的轻快收官流程、IDEO 摘要与外置文件做法、以及全权委托下第二意见 L1/L2/L3 边界而不被旧「必打 tag」说法误导。
- **可写／只读范围**：
  - 可写：`plugins/ideo-scrum-wiki/skills/wiki/**`、`raws/01,02,05,07,11`、`raws/_schema.md`、`raws/_log.md`、`AGENTS.md`、`README.md`、`README.zh-CN.md`、`docs/quick-start.md`、`docs/quick-start.zh-CN.md`、`docs/maintaining.md`、`docs/maintaining.zh-CN.md`、`docs/glossary.md`、`scrum/ProductBacklog.md`（仅 §2.2 架构图与 §3 备注行）、`scripts/wiki_lint.py`、`scripts/board_check/check.py`、`scrum/sprint-45-rules-closeout-and-second-opinion/SprintBacklog.md`。
  - 严格 `0 B` 只读：`plugins/ideo-scrum/**`（L0 纯净零耦合）、`plugins/ideo-scrum-wiki/hooks/**`、`dsh/**`、版本号文件（`plugin.json`、`marketplace.json`、`package.json`、`README*.md` 首行版本号）与 `CHANGELOG.md`（留待三期全量收官后统一发版）。
- **冻结 `## 5. Test` 验收门槛**（由非施工方 SM 独立编排）：全套确定性基线 + `wiki_lint` 无 tag `S<NN>` 正反红灯自测 + `board_check` IDEO 子目录自测 + 全仓旧 tag 说法 grep 归零 + 独立零偏见代码／规约审查 + 只读 `veteran-user`（`fable`）与 `first-time-user`（`fable`）双盲审 + 三账本。

Gate (What → How): 2026-12-22T16:30:00+08:00 — Master 经 PO 2026-12-22T15:09:15+08:00 全权授权并采纳 Fable 只读 stakeholder（SME & Governance）第二意见（1A 就地演进 + L3 压过避死锁）后，复读 Sprint Goal 签发进入 How

## 3. How

| Slice | Actionable Plan |
| --- | --- |
| ✓ Slice 1: `raws/` 原料就地演进与 `_schema.md` 对齐 (PBI-138, PBI-140, PBI-142) | 按 1A 就地更新 `raws/01`（`§1.2` L1/L2/L3 升报与沉默不授权 L3）、`raws/02`（`§1.2`/`§2` 去偏打包、`stakeholder` SGEP 身份防反问、强推理档位与 Dev 形成性边界）、`raws/05`（`IdeoBacklog.md` 仅留精简摘要、发散与原型外置同夹子目录）、`raws/07`（Sprint 44 `transcript_path` 压缩钩子）与 `raws/11` + `raws/_schema.md`（Sprint/IDEO 统一收官、取消自动打 `sprint-*` tag、保留既有历史 tag）。同步在 `supersedes_or_tensions` 显式保护 `RAW-08..11` 对旧条款的优先覆盖，并向 `raws/_log.md` 追加 `revise` 记录。 |
| ✓ Slice 2: `wiki_lint.py` 无 tag `S<NN>` 溯源与 `board_check` 子目录回归 (PBI-138, PBI-140) | 升级 `scripts/wiki_lint.py` 的 `discover_sprint_sources()`、`verify_source_token()` 与 `prepare-corpus`，在保留 `sprint-[0-9]*-*` 历史 tag 基础上扩展从已提交 Git 历史 `scrum/sprint-<NN>-*/SprintBacklog.md`（`NN >= 28`）发现无 tag 新冲刺，同步扩展 `--selftest` #27 正反红灯用例。更新 `scripts/board_check/check.py:819` 迁移提示文案，并新增含 `sketches/`、`prototype/` 子目录的 `scrum/ideo-*/` 解析回归自测（若 Gate 批准白名单补漏则同步对齐 `stranger_test` `4_close`）。 |
| ✓ Slice 3: 新增 `roles/second-opinion.md` 与伴生 Wiki 25 节点编译 (PBI-138, PBI-140, PBI-142) | 新建 `plugins/ideo-scrum-wiki/skills/wiki/roles/second-opinion.md`（`<= 5,300 B` LF，零外部插件名，从 `context-protection.md` 迁入 `"neutral second-opinion brief"` 保 `0 shared_aliases`），并同步更新 `roles/{delegation-and-authority,context-protection,stakeholder-review}.md`。对齐收官／编号／IDEO 外置／压缩钩子涉及的 `workflows/`、`artifacts/`、`architecture/dual-host-architecture.md`、`_index.md`（`<= 5,500 B`）与 `SKILL.md`，全量复核引用 `RAW-01/02/05/07/11` 节点的 `updated` 日期并向 `raws/_log.md` 追加 `compile` 记录。 |
| ✓ Slice 4: `AGENTS.md`、双语公开文档与 `ProductBacklog.md` 同步及门禁自检 (PBI-138, PBI-140, PBI-142) | 清零 `AGENTS.md`、`README*.md`（首行版本号 `0 B` 不动）、`docs/{quick-start,maintaining}*.md`、`docs/glossary.md`（保留 `sprint-* tag` 词条并更新为历史保留与 PO 指定可选 tag）及 `scrum/ProductBacklog.md`（仅 `§2.2` 图与 `§3` 备注行）中的「收官必打 tag」旧表述。跑通 AC5 全套确定性测试与只读路径 `0 B` diff 审计，向 `raws/_log.md` 追加 `lint` 记录，在第 4 章写入自检证据后保持 `## 5. Test` 留空硬停手。 |

- **规模核对确认（Dev Sizing）**：确认 `PBI-138` = `S`、`PBI-140` = `M`、`PBI-142` = `M`（含 Sprint 44 两行钩子文案同步 `S`），耦合跨 `raws/`、25 篇伴生 Wiki 节点、8 份仓库／公开中英配对文档与校验脚本，整期综合规模确认为 **`L`**，按「原料真源 → 校验器 → Wiki 节点 → 公开文档与全量回归」4 个切片单工作树顺序推进无需拆冲刺。
- **Gate (`How → Increment`) 前待 Master 拍板的 3 项微决策（均附推荐默认方案）**：
  1. **可写白名单补漏（`raws/README.md` 与 `scripts/stranger_test/{verify,driver}.py`）**：全仓扫描发现 `raws/README.md`（第 12/22/23/28 行仍写「收官即删活跃夹并保留 `sprint-*` tag」且未反映 `01/02/05` 演进）及 `scripts/stranger_test/verify.py:403-414` + `driver.py:1137-1140`（`4_close` 硬卡 `if n not in tags: continue`，未来陌生人按新规无 tag 合入收官会被误判失败）未列入 `§2.2` 初始可写名单。**推荐默认**：在 `Gate (How → Increment)` 将 `raws/README.md` 与 `scripts/stranger_test/{verify,driver}.py` 增补进可写白名单一并对齐（`verify.py` `4_close` 改为校验 Git 历史曾出现 `scrum/sprint-*/` 且工作区与 `HEAD` 树均已删净、若存在可选同名 tag 则该 tag 树亦须已删净；`raws/06` 作为已被 `RAW-11` `supersedes_or_tensions` 显式覆盖的历史条款保持 `0 B` 不动）。
  2. **`wiki_lint.py` 无 tag `S<NN>` 发现边界与语料文件名兼容**：**推荐默认**：`discover_sprint_sources()` 仅从保留的 `git tag -l "sprint-[0-9]*-*"`、已提交 Git 历史（`git log --all --name-only --format= -- scrum` 匹配 `^scrum/sprint-(\d{2,})-[^/]+/SprintBacklog\.md$`，`NN >= 28`）及遗留归档夹提取 `S<NN>`（不扫未提交工作区脏目录防伪造）；`prepare-corpus` 保持 `03_l2_sprint_tags.txt` 文件名向后兼容，合并输出历史 tag 行与无 tag 提交派生冲刺摘要行。
  3. **`SprintBacklog.md §2.2` `Selected PBIs:` 行看板提取净化**：核查 `scripts/board_check/check.py:634-657` 发现 `_consume_pbi_tokens()` 会把 `Selected PBIs:` 同行分号／逗号后的散文说明词（含已收官的 `PBI-134` 及中文词）一并拆入 `sprints[].items`。**推荐默认**：获准进入 `Increment` 后把 `§2.2` 首条拆为纯编号行 `- **Selected PBIs**: \`PBI-138\`（S）、\`PBI-140\`（M）、\`PBI-142\`（M）`，将「顺手完成 Sprint 44 两行钩子同步 + 整期规模 `L`」移作其下缩进子项，确保 `ScrumBoard.html` / `board_check` 提取零杂词。

Gate (How → Increment): 2026-12-22T16:42:00+08:00 — Master 经 PO 全权授权、复读 Sprint Goal 并核验 `a863641` 规划期 0 B 源码改动后签发进入 Increment；3 项微决策全部采纳默认：① 将 `raws/README.md` 与 `scripts/stranger_test/{verify,driver}.py` 增补进可写白名单一并清零旧必打 tag 契约（`raws/06` 保持 0 B 不动）；② `discover_sprint_sources()` 仅扫保留 tag + 已提交 Git 历史 `scrum/sprint-<NN>-*/SprintBacklog.md`（不扫未提交脏目录），`prepare-corpus` 保持 `03_l2_sprint_tags.txt` 文件名兼容；③ `§2.2` `Selected PBIs:` 已拆为纯编号行保看板提取零杂词。Git 边界：仅允许在 `worktree-agent-a2fe9db8118fb2d40` 本地逐文件提交（产品改动与日志分提交），仅限白名单（含新增 `raws/README.md` 与 `scripts/stranger_test/{verify,driver}.py`），严守只读路径（`plugins/ideo-scrum/**`、`plugins/ideo-scrum-wiki/hooks/**`、`dsh/**`、`raws/06`、版本号文件与 `CHANGELOG.md`）0 B 改动；禁止 `merge`/`tag`/`push`/改版本号，严禁动 `## 5. Test` 或自派 Test 子代理，施工自检记入 `## 4. Increment` 后在 `Gate (Increment → Test)` 前硬停手。

## 4. Increment

### PO 书面全权交接与第二意见记录（Master 留痕）

- **PO 全权授权原文**（`2026-12-22T14:54:45+08:00` / `2026-12-22T15:09:15+08:00` / `2026-12-22T15:09:47+08:00` / `2026-12-22T15:24:19+08:00`）：
  - 「现在你就可以采用这个我刚才说的这个第二意见。什么的一个规矩了。然后现在我就全权授权给你，好吧。当然，嗯。有需要的话，你可以向我报告。但是我现在就全权授权给你。」
  - 「我直接指定你调用第二意见的时候，直接调用 Fable 模型。」
  - 完整范围：推进并收官本轮三期冲刺（含本 Sprint 45 授权修订 `AGENTS.md`）；全部完成后经远端查重与脱敏核验再执行发版、`git push` 与更新本机版本；遇 L3 红线／异常即停报。
- **Fable 独立去偏第二意见记录**（`2026-12-22T16:29:38+08:00`，载体：内置只读 `ideo-scrum:stakeholder`，身份：`Subject Matter Expert (SME) & Governance`，模型：`fable`）：
  - **结论**：① `raws/` 采用 1A 就地演进（L1/L2/L3 升报放 `RAW-01 §1.2`，第二意见打包与 `stakeholder` 载体放 `RAW-02`，显式以分节 `supersedes_or_tensions` 保护 `RAW-08..11` 优先覆盖并复核引用节点），不拆 `RAW-12`；② L3 恒压过避死锁，全权代表上限而非保留决策空白支票，按决策意图而非口头媒介区分试探性偏好与明确 PO 拍板／否决，仅 L2 允许无及时回复继续，沉默与超时永不授权 L3。
  - **Master 裁决**：**全盘采纳**并写入 `§2.2 Refinement`。

### Developer 施工交接与自检记录（Slice 1–4，产品与产品日志冻结于 `0bd1921`）

#### 1. 逐文件分离提交台账（产品改动与 `SprintBacklog.md` 严格分离）

| Slice / 类型 | Commit SHA | 范围摘要 |
| --- | --- | --- |
| Slice 1（原料层） | `a2c43fd` | 就地修订 `raws/{01,02,05,07,11}-*.md`（均设 `updated_at: "2026-12-22"` 并在 `supersedes_or_tensions` 显式保护 `RAW-08..11` 优先级；`raws/06` 保持 `0 B`）、`raws/_schema.md`、`raws/README.md`，追加 `raws/_log.md` `revise` 条目 |
| Slice 1（冲刺日志） | `24368f7` | 标记 `✓ Slice 1` |
| Slice 2（校验脚本） | `44a10a9` | 升级 `scripts/wiki_lint.py`（`discover_sprint_sources()` 与 `prepare-corpus` 兼容保留 `sprint-*` tag + 已提交 Git 历史 `scrum/sprint-<NN>-*/SprintBacklog.md`、`03_l2_sprint_tags.txt` 向后兼容、自测 `103 -> 105` 覆盖无 tag 提交正例与未提交脏目录负例）、`scripts/board_check/check.py`（`:819` 文案 + `PBI-138` 含 `sketches/`、`prototype/` 子目录隔离自测，`174 -> 176`）、`scripts/stranger_test/{verify,driver}.py`（`4_close` 支持无 tag 已提交删除收官并拦截未提交删除与删前错位 tag） |
| Slice 2（冲刺日志） | `c3a35bf` | 标记 `✓ Slice 2` |
| Slice 3（伴生 Wiki） | `40715e9` | 新增 `roles/second-opinion.md`（`5,296 B <= 5,300 B` LF，从 `context-protection.md` 迁入 `"neutral second-opinion brief"` 保 `0 shared_aliases`，零外部插件／厂商型号硬编码），同步 `roles/{delegation-and-authority,context-protection,stakeholder-review}.md`、`workflows/{sprint-close-and-retro,ideo-discovery-and-prototypes,sprint-setup-and-splitting,stage-gates,timed-waiting}.md`、`artifacts/{scrum-workspace,product-log,board-extraction}.md`、`architecture/dual-host-architecture.md`、`_index.md`（`4,847 B <= 5,500 B`）与 `SKILL.md`（`4,271 B`），追加 `raws/_log.md` `compile` 条目 |
| Slice 3（冲刺日志） | `39916cf` | 标记 `✓ Slice 3` |
| Slice 4（仓库与公开文档） | `7c4ee69` | 同步 `AGENTS.md`、`README.md`、`README.zh-CN.md`（顶部版本号 `0 B` 不动）、`docs/{quick-start,maintaining}{,.zh-CN}.md`、`docs/glossary.md`（保留 `sprint-* tag` 词条并更新为历史保留与 PO 指定可选 tag），追加 `raws/_log.md` `lint` 条目 |
| Slice 4（产品日志） | `0bd1921` | 同步 `scrum/ProductBacklog.md` 的 `§2.2` Mermaid 节点与 `§3` 头部备注行（其余卡片 `0 B` 不动） |

#### 2. AC1 伴生 Wiki 27 文件（25 主题节点 + `_index.md` + `SKILL.md`）字节与纯 LF 核验表

> 校验结果：全部 25 篇主题节点 `<= 5,398 B <= 5,400 B`（新增 `roles/second-opinion.md` `5,296 B <= 5,300 B`），`_index.md` `4,847 B <= 5,500 B`，`SKILL.md` `4,271 B <= 6,144 B`，`27/27` 文件及 `raws/*.md` 均为无 BOM 纯 LF（`CRLF=False`）。

| 文件（相对 `plugins/ideo-scrum-wiki/skills/wiki/`） | 字节数 | 上限门槛 | 纯 LF |
| --- | ---: | ---: | --- |
| `SKILL.md` | 4,271 B | `<= 6,144 B` | Yes |
| `_index.md` | 4,847 B | `<= 5,500 B` | Yes |
| `architecture/departures.md` | 4,006 B | `<= 5,400 B` | Yes |
| `architecture/dsh-runtime.md` | 3,823 B | `<= 5,400 B` | Yes |
| `architecture/dual-host-architecture.md` | 4,545 B | `<= 5,400 B` | Yes |
| `artifacts/board-extraction.md` | 5,284 B | `<= 5,400 B` | Yes |
| `artifacts/commitments-and-dod.md` | 5,261 B | `<= 5,400 B` | Yes |
| `artifacts/product-log.md` | 5,013 B | `<= 5,400 B` | Yes |
| `artifacts/scrum-workspace.md` | 5,284 B | `<= 5,400 B` | Yes |
| `artifacts/stateless-board.md` | 5,121 B | `<= 5,400 B` | Yes |
| `artifacts/terms-and-templates.md` | 5,254 B | `<= 5,400 B` | Yes |
| `roles/context-protection.md` | 5,129 B | `<= 5,400 B` | Yes |
| `roles/delegation-and-authority.md` | 5,382 B | `<= 5,400 B` | Yes |
| `roles/five-roles.md` | 5,294 B | `<= 5,400 B` | Yes |
| `roles/second-opinion.md`（新增） | 5,296 B | `<= 5,300 B` | Yes |
| `roles/stakeholder-review.md` | 5,255 B | `<= 5,400 B` | Yes |
| `roles/supporter-relay.md` | 4,526 B | `<= 5,400 B` | Yes |
| `workflows/ideo-discovery-and-prototypes.md` | 5,398 B | `<= 5,400 B` | Yes |
| `workflows/increment-and-handback.md` | 4,737 B | `<= 5,400 B` | Yes |
| `workflows/independent-test.md` | 5,285 B | `<= 5,400 B` | Yes |
| `workflows/lightweight-how-and-build.md` | 3,376 B | `<= 5,400 B` | Yes |
| `workflows/session-handoff.md` | 5,171 B | `<= 5,400 B` | Yes |
| `workflows/sprint-close-and-retro.md` | 5,386 B | `<= 5,400 B` | Yes |
| `workflows/sprint-setup-and-splitting.md` | 5,147 B | `<= 5,400 B` | Yes |
| `workflows/stage-gates.md` | 5,241 B | `<= 5,400 B` | Yes |
| `workflows/team-and-refinement.md` | 5,221 B | `<= 5,400 B` | Yes |
| `workflows/timed-waiting.md` | 5,261 B | `<= 5,400 B` | Yes |

#### 3. AC2–AC5 确定性回归、旧说法清零与白名单边界自检（均在 `0bd1921` 核验）

| 检查项 | 命令／核验方式 | 自检结果（非正式 Test，正式门禁见第 5 章） |
| --- | --- | --- |
| `wiki_lint` 知识图谱校验 | `python -X utf8 -I scripts/wiki_lint.py check` | `ok: true`，`topic_nodes: 25`，`has_raw08..11: true`，10 项图指标全 `0`（`shared_aliases: 0`），`errors: []` |
| `wiki_lint` 变异红灯自测 | `python -X utf8 -I scripts/wiki_lint.py --selftest` | `PASSED`，`cases_verified: 105`（新增 27b 未提交脏目录 `S45` 红灯拒绝、27c 无 tag 已提交关闭 `S45` 通过并暂存进 `03_l2_sprint_tags.txt`） |
| DSH 契约与压缩钩子测试 | `node --test scripts/check_dsh.mjs` | `14/14 pass`（0 fail，25 节点伴生 Wiki 单分片 `< 8,192 cp` 与双端承诺一致） |
| 双语公开文档与词汇表校验 | `python -X utf8 -I scripts/check_docs.py` & `--selftest` | `234` 链接核验 `0` errors；`--selftest` `19` cases `ok` |
| 看板解析与 IDEO 子目录隔离 | `python -X utf8 -I scripts/board_check/check.py selftest` + 工作区实测 | `176` cases `ok`（新增 `PBI-138` 含 `sketches/`、`prototype/` 子目录伪造头／门禁隔离回归）；当前工作区提取 Sprint 45 `items: ['PBI-138', 'PBI-140', 'PBI-142']`、`errors: []` |
| 陌生人套件无 tag 收官自测 | `python -X utf8 -I scripts/stranger_test/driver.py selftest` | `selftest: ok`（`4_close` 无 tag 已提交删除通过、未提交删除失败、删前错位 tag 失败） |
| DSH 打包白名单隔离 | `npm pack --dry-run --json --ignore-scripts` | `111` 文件（含 `27` 份 Wiki 文件），`0` `raws/`、`0` `scrum/` |
| 双插件与市场严格校验 | `claude plugin validate --strict`（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`） | `3/3 Validation passed` |
| 全仓旧「必打 tag」与外部插件名自检 | 全仓正则检索 + 历史 tag 清点 | 全仓活跃文件零残留「收官必打／自动打 `sprint-*` tag」（仅只读锁定的历史被覆盖原文 `raws/06:49` 保留原貌）；`skills/wiki/**` 零外部插件名、零硬编码厂商型号；仓库既有 `41` 个历史 `sprint-[0-9]*-*` tag 完整保留（0 删除） |
| 白名单与只读路径 `0 B` 审计 | `git diff main..0bd1921` | `main..0bd1921` 共 37 个文件 100% 落在 `Gate (How → Increment)` 白名单内；`plugins/ideo-scrum/**`、`plugins/ideo-scrum-wiki/hooks/**`、`dsh/**`、`raws/06`、各版本号文件、`README*.md` 首行版本与 `CHANGELOG.md` 均为严格 `0 B` diff |

### Test 阶段三路独立审阅一次性定向定修记录（产品定修提交 `2797b57`，`2026-12-22T17:30:00+08:00`）

#### 1. 定修清单（单次产品提交 `2797b57`，共 14 文件；已有 `Gate (Increment → Test)` 与空白 `## 5. Test` 保持 untouched）

1. **[Blocking 1] 钩子文档与两份钩子脚本 100% 事实对齐**（`plugins/ideo-scrum-wiki/skills/wiki/architecture/dual-host-architecture.md:24`、`raws/07-board-departures-and-dual-host-boundary.md:20,46,73`、`docs/maintaining{,.zh-CN}.md:16`、`raws/_log.md`）：
   - 明确 `.git` 边界内的非符号链接 `scrum/ProductBacklog.md` 向上查根仅在 `commitments.sh` 的 `emit_commitments()` 执行；双插件 `SessionStart(compact)` 的两段式 `LC_ALL=C awk` 扫描器均仅校验 `transcript_path` 为可读非符号链接常规文件（`[ -f ] && [ ! -L ] && [ -r ]`），不依赖 `.git` 或 `scrum/` 存在（空仓也生效）。
   - 分开写清 `.fp` 归属与触发集合：主插件 `commitments.sh` 是唯一维护 `.fp` 承诺指纹文件的钩子，其 `SessionStart(compact)` 角色核对独立于 `.fp` 运行，**仅**在会话激活过 `ideo-scrum` 角色命令（`/ideo-scrum:master|developer|supporter`）或对应角色 `Skill` 时输出，不因 `scrum-kernel`/`sprint-kernel`/`wiki` 或写 `scrum/` 触发；伴生插件 `wiki-trigger.sh` **无** `.fp` 文件，其 `SessionStart(compact)` 仅在会话激活过 `ideo-scrum` 角色命令／`Skill`、调用过 `scrum-kernel`/`sprint-kernel`/`wiki` `Skill`、或通过 `Edit`/`Write`/`NotebookEdit` 写过 `scrum/` 路径时输出（两插件在非角色常规会话中均静默，且均强调核对完整技能正文而非摘要或历史调用记录）；`raws/07:21` 对 `RAW-11` 的显式优先级声明保持原样不变。
2. **[Blocking 2] 修复 `scripts/stranger_test/verify.py` `4_close` 未合入旁支假阳性并补独立红灯自测**（`scripts/stranger_test/verify.py:403-428`、`scripts/stranger_test/driver.py:1150-1182`）：
   - `verify.py`：判定 `n` 进 `committed_deleted` 前，除工作区不存在、`git ls-tree -d HEAD -- scrum/{n}` 为空（及 `n in tags` 时 `refs/tags/{n}` 树无 `scrum/{n}`）外，新增 `git -C <proj> log --full-history -m HEAD --name-only --format= -- scrum/{n}` 返回 `0` 且命中 `scrum/{n}/...` 历史记录的 fail-closed 断言，确认 `scrum/{n}` 曾在 `HEAD` 自身可达提交历史中出现过（兼顾 `--no-ff` 合入场景）。
   - `driver.py` `selftest`：在无任何已关冲刺掩盖的独立夹具仓库 `p_unmerged` 中新增 3 条断言——未合入旁支提交 `scrum/sprint-02-unmerged/SprintBacklog.md` 后切回 `main`（不删不合）断言 `4_close["ok"] == False`、旁支删夹提交但仍未合入 `main` 断言 `4_close["ok"] == False`、`--no-ff` 合入 `main` 后断言 `4_close["ok"] == True`。
3. **[`veteran-user` 场景 4] `artifacts/scrum-workspace.md` 增补 `max + 1` 编号查找锚点**（`plugins/ideo-scrum-wiki/skills/wiki/artifacts/scrum-workspace.md:27`）：
   - 在 `## Standing Files and Zero Sprint Archive` 明确写清取消日常自动 tag 后，新开 PBI 与冲刺编号统一跨「活跃卡片／分支 + `git log` 历史 + 既有 `sprint-*` tag」取 `max + 1`（指向 `[[product-log]]` 与 `[[sprint-setup-and-splitting]]`），且 `frontmatter.sources` 与正文尾标 1:1 对齐。
4. **[`first-time-user` 新手清晰度] 公开文档 2 处微修**：
   - `README.md:40` & `README.zh-CN.md:40`：写清 `scrum/ProductBacklog.md` 常驻，而 `scrum/sprint-01-<name>/SprintBacklog.md` 在冲刺活跃期存于工作区、收官删夹后历史保留在 Git 提交记录中（首行版本号 `0 B` 不动）。
   - `docs/quick-start.md:66` & `docs/quick-start.zh-CN.md:66`：将收官触发条件与共用收官动作拆开写清——冲刺在 `Test` 达标并签下 `Gate (Test → Close)` 后进入收官，独立 `scrum/ideo-<name>/` 在方向落地或决定废弃时直接进入收官（无需跑冲刺 `Test`），二者共用同一套 Review + Retro + 整夹删净 + 单提交无自动 tag 合入 `main` 动作。
5. **[Nits 顺手齐修]**：
   - `scripts/wiki_lint.py:1578`：行内注释补齐 `+ git log --all committed history fallback`。
   - `raws/05-ideo-toolbox-and-disposable-prototypes.md:26`：H1 标题与第 3 行 frontmatter `title` 逐字对齐（保留第 23 行对 `RAW-08 §1.1` 的显式优先级声明不变）。

#### 2. 定修后相关节点字节数更新与全套确定性自检（均在产品提交 `2797b57` 核验）

- **更新节点字节数与纯 LF 核验**：
  - `architecture/dual-host-architecture.md`：`4,545 B → 5,136 B`（`<= 5,400 B`，纯 LF）
  - `artifacts/scrum-workspace.md`：`5,284 B → 5,381 B`（`<= 5,400 B`，纯 LF）
  - 其余节点字节数不变（`roles/second-opinion.md` `5,296 B <= 5,300 B`，25 篇主题节点最大 `5,398 B <= 5,400 B`，`_index.md` `4,847 B <= 5,500 B`，`SKILL.md` `4,271 B <= 6,144 B`；全部 27 份伴生 Wiki 文件及 `raws/*.md` 均为无 BOM 纯 LF）。
- **全套 9 项确定性套件 + `board_check` 工作区实测 + 只读路径 `0 B` 复核（于 `2797b57`）**：
  - `python -X utf8 -I scripts/wiki_lint.py check`：`ok: true`，`topic_nodes: 25`，`has_raw08..11: true`，10 项图指标全 `0`，`errors: []`
  - `python -X utf8 -I scripts/wiki_lint.py --selftest`：`PASSED`，`cases_verified: 105`
  - `node --test scripts/check_dsh.mjs`：`14/14 pass`（`0 fail`）
  - `python -X utf8 -I scripts/check_docs.py` & `--selftest`：`234` 链接 `0` errors；`--selftest` `19` cases `ok`
  - `python -X utf8 -I scripts/board_check/check.py selftest`：`176` cases `ok`（`failures: []`）
  - `python -X utf8 -I scripts/stranger_test/driver.py selftest`：`selftest: ok`（`failures: []`，含独立 `p_unmerged` 未合入旁支红灯负例与合入正例）
  - `claude plugin validate --strict`（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）：`3/3 Validation passed`
  - `npm pack --dry-run --json --ignore-scripts`：`111` 文件（含 `27` 份 Wiki 文件），`0` `raws/`、`0` `scrum/`
  - 只读路径与版本边界 `git diff main..2797b57`：`plugins/ideo-scrum/**`、`plugins/ideo-scrum-wiki/hooks/**`、`dsh/**`、`raws/06`、各版本号文件、`README*.md` 版本号行与 `CHANGELOG.md` 均为严格 `0 B` diff；既有 `41` 个历史 `sprint-*` tag 完整保留。

Gate (Increment → Test): 2026-12-22T17:12:00+08:00 — Master 经 PO 全权授权、复读 Sprint Goal 并核验工作区干净、37 份改动 100% 落在白名单（只读路径与 L0 严格 0 B）、4 切片全勾且 ## 5. Test 留白（产品固定提交 0bd1921，日志提交 5bfdde6），签发进入独立 ## 5. Test 阶段

## 5. Test

> 独立验证由非施工方 Scrum Master 编排并执行；初审产品提交为 `0bd1921`，针对三路独立审阅发现的 6 项问题由 Developer 执行一次性定向定修（产品提交 `2797b57`，日志追加提交 `296b0dd`，已有 `Gate (Increment → Test)` 与本节初态保持 `untouched`），下表所有放行结论均已在 `2797b57` / `296b0dd` 上经 Master 逐行审计 diff 并独立复跑全套确定性套件复验通过。

### 5.1 独立评审与定修闭环轨迹

| 审阅通道 | 被审提交 | 模型／载体 | 发现摘要 | 闭环状态（于 `2797b57` 经 SM 逐行复核） |
| --- | --- | --- | --- | --- |
| 独立零偏见全量 diff 审计（`a84fbb9234918777c`） | `441210d..0bd1921` | `sonnet` 只读子代理 | 2 Blocking：① `dual-host-architecture.md:24` 与 `raws/07:20,46` 将两插件 `SessionStart(compact)` 触发条件、`.fp` 归属与 `.git` 工作区查根混写失实；② `stranger_test/verify.py:394-420` `4_close` 因 `git log --all` 未核 `HEAD` 历史可达性导致未合入旁支假阳性。2 Nits：`wiki_lint.py:1578` 注释未补回退说明、`raws/05:26` H1 未与 frontmatter `title` 对齐 | **全部闭环**：`dual-host-architecture.md:24`、`raws/07:20,46,73`、`docs/maintaining{,.zh-CN}.md:16` 精准拆清两插件实装边界；`verify.py:411-419` 增 `git log --full-history -m HEAD` fail-closed 断言并在 `driver.py:1150-1182` 独立夹具 `p_unmerged` 补齐 3 条正反自测；2 Nits 同步修齐 |
| `veteran-user` 盲审（`a16709cfd1faa1e14`） | `0bd1921` | `fable` 只读 Stakeholder | 场景 1–3 通过；场景 4 建议在 `artifacts/scrum-workspace.md` 补 1 句去自动 tag 后的 `max + 1` PBI/冲刺编号跨来源查找锚点 | **已闭环**：`scrum-workspace.md:27` 增补 1 句跨活跃卡片／分支 + `git log` + 既有 `sprint-*` tag 取 `max + 1` 锚点并链接 `[[product-log]]` / `[[sprint-setup-and-splitting]]`（`5,381 B <= 5,400 B`） |
| `first-time-user` 盲审（`ace41d21f3ed61d2d`） | `0bd1921` | `fable` 只读 Stakeholder | 去自动 tag 口径与 `glossary.md` 通过；提 2 处新手清晰度微修：① `README*.md:40` 注明 `SprintBacklog.md` 仅活跃期存于工作区、收官后历史留 Git；② `docs/quick-start*.md:66` 将冲刺（过 `Test` + Gate 5）与独立 IDEO（落地或废弃直入收官）触发条件同共用收官动作拆开 | **已闭环**：`README.md:40`、`README.zh-CN.md:40`、`docs/quick-start.md:66`、`docs/quick-start.zh-CN.md:66` 全部同步拆清（版本号行 `0 B` 不动） |

### 5.2 台账 1：Output Done 与冻结 AC1–AC5 逐项核验证据（于 `2797b57` / `296b0dd`）

| 护栏 / AC | 判定 | 独立核验证据 |
| --- | --- | --- |
| Output Done · 源文忠实与授权合规 | **PASS** | `plugins/ideo-scrum/**`（含 `ideo-backlog-template.md` 与三核心内核）及 `raws/06` 相对 `main` 严格 `0 B` diff；`raws/{01,02,05,07,11}` 就地演进均保留 `RAW-08..11` 显式优先级；`roles/second-opinion.md` 零外部插件名与厂商型号硬编码 |
| Output Done · 自足、无死链与旧值 | **PASS** | `python -X utf8 -I scripts/wiki_lint.py check`：`ok: true`，`topic_nodes: 25`，10 项图指标（`dangling_links` / `path_links` / `shared_aliases` / `oversized` 等）全 `0`；`python -X utf8 -I scripts/check_docs.py`：`234` 链接 `0` 错、`--selftest` `19/19` ok；全仓活跃文件零残留「收官必打／自动打 `sprint-*` tag」旧说法 |
| Output Done · 双端共正文且校验通过 | **PASS** | `node --test scripts/check_dsh.mjs`：`14/14 pass`（`0 fail`）；`claude plugin validate --strict`（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）：`3/3 Validation passed`；`npm pack --dry-run --json --ignore-scripts`：`111` 文件（含 `27` 份 Wiki 文件），`0` `raws/`、`0` `scrum/`；`dsh/**` 与 `plugins/ideo-scrum-wiki/hooks/**` 严格 `0 B` diff |
| Output Done · 日志看板同步、零泄密 | **PASS** | `python -X utf8 -I scripts/board_check/check.py selftest`：`176/176` ok；版本号文件与 `CHANGELOG.md` 严格 `0 B` diff（留待三期合并后统一发版）；本分支零凭据／令牌／私有路径泄露 |
| **AC1**（25 节点字节、纯 LF、0 错 0 警） | **PASS** | 25 篇主题节点最大 `5,398 B <= 5,400 B`（`roles/second-opinion.md` `5,296 B <= 5,300 B`，`dual-host-architecture.md` `5,136 B`，`scrum-workspace.md` `5,381 B`），`_index.md` `4,847 B <= 5,500 B`，`SKILL.md` `4,271 B <= 6,144 B`；`27/27` 文件 `crlf: []`；`wiki_lint.py check` `errors: []`、`shared_aliases: 0` |
| **AC2**（`PBI-140` 统一收官、去自动 tag 归零、无 tag `S<NN>` 溯源） | **PASS** | 全仓活跃文件旧说法归零；`wiki_lint.py --selftest` `105/105` PASSED（含无 tag 已提交 `S45` 正例与未提交脏目录 `S45` 红灯负例）；`stranger_test/driver.py selftest` `ok`（含无 tag 收官、未提交删夹红灯、错位 tag 红灯及独立 `p_unmerged` 未合入旁支红灯与 `--no-ff` 合入正例）；仓库既有 `41` 个历史 `sprint-*` tag 零删除 |
| **AC3**（`PBI-138` L0 零改动 + `board_check` IDEO 子目录回归） | **PASS** | `git diff main..2797b57 -- plugins/ideo-scrum` 为空（`0 B`）；`board_check/check.py selftest` 新增 `#8i` 回归验证 `scrum/ideo-*/{sketches,prototype}/` 含伪造头／门禁文本隔离通过（`176/176` ok） |
| **AC4**（`PBI-142` 零外部绑定与边界零矛盾 + Sprint 44 钩子文案实装对齐） | **PASS** | `roles/second-opinion.md` 零外部插件名、零厂商型号硬编码，与 `delegation-and-authority.md` / `context-protection.md` / `stakeholder-review.md` / `timed-waiting.md` 经独立审阅核定零矛盾；`dual-host-architecture.md:24`、`raws/07:20,46,73`、`docs/maintaining{,.zh-CN}.md:16` 经源码逐行对照与 `commitments.sh` / `wiki-trigger.sh` 100% 事实一致 |
| **AC5**（全套确定性回归全绿） | **PASS** | Master 于 `2797b57` / `296b0dd` 独立复跑 8 项确定性套件全部一次通过（见上） |

### 5.3 台账 2：Outcome Done 信号记录

| Outcome 护栏 | 观测信号与评价 |
| --- | --- |
| 角色守规约、少靠口述 | `veteran-user`（`fable`）盲审确认 L1/L2/L3 第二意见边界、`stakeholder` SGEP 身份防停手、以及 IDEO 外置子目录规约均清晰可执行，补齐 `scrum-workspace.md:27` `max + 1` 编号锚点后 4/4 场景无歧义 |
| 压缩重开与换端可续接 | `dual-host-architecture.md` 与 `raws/07` 经定修已与双端钩子实装 100% 吻合，消除对 `.git` 门控与 `.fp` 归属的误读风险；DSH 单分片 `SKILL.md` 与 25 节点余量充裕 |
| IDEO 先发散、助拍板 | `PBI-138` 明确主日志只留精简摘要、发散原料外置 `sketches/` 与 `prototype/` 并在统一收官时整夹删净；本冲刺自身亦于 Planning 实战启用了 `fable` 只读 `stakeholder` 第二意见并留痕 |
| 凭公开文档可走通首冲刺 | `first-time-user`（`fable`）盲审通过去自动 tag 与词汇表口径，定修后 `README*.md:40` 与 `docs/quick-start*.md:66` 彻底消除冲刺日志生命周期与废弃 IDEO 是否需跑 `Test` 两处新手歧义 |

### 5.4 台账 3：`§1.2` Risk & Fear Questions 逐条回答

| 风险 | 实证回答 |
| --- | --- |
| 取消自动 tag 破坏历史溯源与编号 | **已消除**：既有 `41` 个 `sprint-*` tag 零删改；`wiki_lint.py` 兼容既有 tag 与已提交 Git 历史 `S45+`（`105/105` 通过，脏目录拦截）；`scrum-workspace.md` / `product-log.md` / `sprint-setup-and-splitting.md` / `AGENTS.md` 均统一为跨活跃卡片／分支 + `git log` + 既有 tag 取 `max + 1`；`verify.py` `4_close` 已封堵未合入旁支假阳性；全仓活跃文件零残留旧必打 tag 说法。 |
| `IdeoBacklog` 摘要规约破坏 L0 零耦合 | **已消除**：`plugins/ideo-scrum/**` 全路径严格 `0 B` diff；`board_check/check.py` `176/176`（含 `#8i` 含伪造头的 `sketches/`、`prototype/` 子目录隔离回归）全绿。 |
| 第二意见节点触发 `stakeholder` 停手或越权 | **已消除**：`roles/second-opinion.md` 零外部插件名与厂商型号，硬性要求显式指派 `§2.1` 角色卡 / `Subject matter expert (SME)` / `Governance` 身份、强推理模型档位、Dev 仅限形成性参考禁代 `## 5. Test`，且 L3 恒压过避死锁、沉默与超时永不授权 L3，与 `delegation-and-authority.md` 等 4 节点零矛盾。 |
| 多规约叠加撞线或引发现有校验回归 | **已消除**：全部 25 篇主题节点最大 `5,398 B <= 5,400 B`（最小硬上限余量 `746 B`）、`_index.md` `4,847 B`、`SKILL.md` `4,271 B`、纯 LF，8 项确定性套件在 `2797b57` / `296b0dd` 上全部 100% 绿灯。 |

Gate (Test → Close): 2026-12-22T17:38:00+08:00 — Master 经 PO 2026-12-22T15:09:15+08:00 全权授权，复读 Sprint Goal 并核验三路独立评审 6 项定修（`2797b57` / `296b0dd`）与 8 项确定性门禁全绿、三台账完备、只读边界与 L0 严格 `0 B`，签发进入统一轻快 Review 与 Retro 收官（依本期 `PBI-140` 默认不打自动 `sprint-45-*` tag）
