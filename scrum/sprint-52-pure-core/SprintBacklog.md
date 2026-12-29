# Sprint Backlog — Sprint 52 (pure-core)

> Started: 2026-12-29 | Branch: claude/sprint-52-pure-core-4967de | PO: SeaPawn | SM: Master | Dev: IDEO-Scrum # [dev]-Sprint 52
> Now: Close — 三层独立 5. Test 与两轮 max 档 codex-review 返修全部复验通过（024d8bd），已签 Gate (Test → Close)，推送开 PR 验云端 Ubuntu CI 后合入收官
> Waiting for PO: None（PO 全权授权至三期 PR 合并本地收官，留待统一开 Review & Retro）

## 1. Why

### 1.1 Sprint Goal

| Commitment | 公开仓回归纯粹单插件核心并配齐灵活 IDEO 与发版维护闭环：撤净伴生 Wiki、过重文档与仓内角色卡并清洗 `AGENTS.md` 后，`IDEO-Scrum` 仅暴露精炼的三核、模板、看板与全权限 Stakeholder，支持任意位置按需裁剪的 IDEO 探索、多轨安全跳过 `advisor`，且确定性 CI 与 Release PR 维护流完整跑通。 |
| --- | --- |

> *范围注记（表外）*：架构模块化重构（重组 `dsh/{src,test,locale,cordis.patch.yml}`、拆分巨型 `commitments.sh` 与 `scripts/` 测试套件）已由 PO 拍板单立 `PBI-156` 紧接排入 Sprint 53，待本冲刺删净伴生死代码后对纯粹核心实施。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 整包撤除 `plugins/ideo-scrum-wiki/` 牵动多处硬耦合（`ci.yml` 强跑 `wiki_lint.py`、`check_docs.py` 硬读 `departures.md`、`package.json`、`marketplace.json`、`dsh/`、`check_dsh.mjs`、`check_pack.mjs`、`stranger_test/{driver,verify}.py` 及双语文档） | 撤除伴生插件并清理全部配套脚本与活文档后，`check_dsh.mjs`、`check_docs.py`、`board_check`、`scrum-board-server.py --selftest`、`check_pack.mjs`、`claude plugin validate --strict` 与 `plugin-validator` 是否全绿且全仓旧引用归零？ |
| 拉满 `stakeholder.md` 与 DSH `cordis.patch.yml` `preset-stakeholder` 工具权限后无硬件只读兜底，且须避免触碰暂缓在 `PBI-100` 的 `0.3.0-rc.4` `baseUrl` 问题 | 放开双端全工具权限后，角色提示是否仍清晰定位为「外部视角评测而非替 Developer 改源码」，且 DSH 静态校验全绿、不引入新加载回归？ |
| `PBI-152` 允许 `ideo-*/` 任意放置（含嵌套 `scrum/sprint-*/ideo-*/`）与裁剪模式章，可能打穿只认平级五模式的 `scrum-board-server.py` 与 `WatcherSnapshotState` 尾门判定 | 看板对嵌套在冲刺目录下及裁掉部分模式章的 `IdeoBacklog.md` 能否正常解析渲染、不被误判 `stale`，且不回归既有 234 项 `board_check` 自测？ |
| `PBI-153` 将 `raws/` 与 30 篇中译本归入 `docs/archive/` 并全删 `.claude/agents/`、大幅精简 `AGENTS.md`，易残留本机盘符、角色卡死链或把 `docs/` 误打入 npm 分发包 | 归档与清理后，`docs/` 与活文件是否零本机盘符、零 `.claude/agents/` 死引用、零断链，且 `npm pack --dry-run` 确认 `docs/` 与 `raws/` 0 文件入包？ |
| 本仓 `main` 当前领先 `origin/main` 未推提交，走 `PBI-141` PR / Release PR 前需与 PO 对齐基线 | 本冲刺结束前走 `push` / PR / Release PR 时，是否已由 PO 明确确认基线同步与对外发布授权？ |

Gate (Why → What): 2026-12-29T18:15:53+08:00 — PO 签发通过

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / 外部用户"])
    AI["AI 角色会话（Master / Dev / 全权限 Stakeholder）"]

    S1["1. 安装纯粹单插件核心 ideo-scrum（撤净伴生 Wiki、全权限 Stakeholder）（PBI-154）"]
    S2["2. 多轨会话安全跳过外部 *:advisor 零串扰（PBI-151）"]
    S3["3. 按需任意位置/冲刺嵌套开展可自由裁剪的 IDEO 探索并直连看板（PBI-152）"]
    S4["4. 仓库清爽易维护：删 .claude/agents/*、归档 raw/中译至 docs/archive/、清洗 AGENTS.md（PBI-153）"]
    S5["5. 确定性 CI、PR 模板与 Release PR 发版维护流闭环跑通（PBI-141）"]
    E(["IDEO-Scrum 回归纯粹干净的单插件核心与现代化维护流"])

    PO --> S1 --> AI
    AI --> S2 --> S3 --> E
    PO --> S4 --> S5 --> E
```

### 2.2 Refinement

- **整体估点**：`PBI-154 (L) + PBI-153 (M) + PBI-151 (S) + PBI-152 (M) + PBI-141 阶段 2 (S–M)`，紧平衡高内聚（已锁定不再扩 scope；架构模块化拆入 `PBI-156` / Sprint 53）。
- **PO 书面授权与边界**：
  - 授权在本次冲刺中按 `PBI-153` + `PBI-141` 大幅清洗并更新仓库根 `AGENTS.md`（去除多余重型 Review 定论与已撤伴生 Wiki 条文，对齐单插件与 PR/CI 维护流）；
  - 授权删除 `.claude/agents/` 下全部 3 个仓内自用角色卡（`first-time-user.md`、`public-reader.md`、`veteran-user.md`）；
  - **`scrum/ideo-wiki-simplification/prototype/`（4 文件）原地保留不删**，供并行的 `SeaPawn-Plugins` Sprint 16（`PBI-039`）消费；
  - 本仓 `scrum/ProductBacklog.md` 在冲刺工作树内保持 `0 B` diff（收官 Review 时再统一刷新）；严禁未经 PO 授权执行 `git push`、开 PR 或发版。

#### PBI-154: 整包撤出伴生插件 `plugins/ideo-scrum-wiki/`、清理主核旧词、拉满 Stakeholder 全权限

- **规模**：L
- **验收标准（AC）**：
  1. 删除 `plugins/ideo-scrum-wiki/` 与 `scripts/wiki_lint.py`；`.claude-plugin/marketplace.json` 仅保留单插件 `ideo-scrum`；`package.json` `files` 移除 `plugins/ideo-scrum-wiki/*`；`.github/workflows/ci.yml` 移除 `wiki_lint`；`.gitattributes` 清理已删伴生路径；
  2. `dsh/{index.js,chunks.js,locale/{en,zh}.json}` 彻底移除 `wikiPlugin`、`Config.rules`、`resolveRules`、`second-opinion` 与动态 `advisor` 挂载，保留纯三核 + 3 角色 + `commitments` + `sprint-kernel` 压缩重装提示；
  3. `scripts/check_docs.py` 改为以 `README.md` / `README.zh-CN.md` 自身为唯一真源（移除对已删 `departures.md` 的外部比对，保留双语结构与链接校验及 `--selftest`）；清理 `scripts/stranger_test/{driver,verify}.py` 对 `ideo-scrum-wiki` 的硬编码；活文件对 `ideo-scrum-wiki`、`wiki-trigger`、`wiki_lint`、`IDEO_SCRUM_RULES` 全仓 grep 归零（`CHANGELOG.md` 历史与 `docs/archive/` 除外）；
  4. 清理主插件「外层头脑风暴 / outer brainstorming」5 处旧词（`ideo-kernel/SKILL.md`、`brainstorming.md`、`independent-solution-sketches.md` + `docs/glossary.md`），保 `ideo-kernel` `description ≤ 1024` 字符；
  5. `plugins/ideo-scrum/agents/stakeholder.md` 移除 `tools` / `disallowedTools` 限制、拉满与主对话一致的全工具权限并按外部评审视角更新描述与守则（不在 Wiki 堆条框）；`cordis.patch.yml` 的 `preset-stakeholder` 解锁 `tool-fs` 读写编辑并补挂 `tool-bash`（非 win32）/`tool-pwsh`（win32）+ `tool-web`（不越界碰 `PBI-100` 的 `baseUrl`）；同步 `scripts/check_dsh.mjs`；通过 `claude plugin validate --strict`（`plugins/ideo-scrum` 与 `.`）、`plugin-dev:plugin-validator`（Haiku）、`check_dsh.mjs` 与 `check_pack.mjs --selftest`；
  6. `scrum/ideo-wiki-simplification/prototype/` 4 文件完整保留不动。

#### PBI-153: 删 `.claude/agents/*`、归档 `raws/` 与 30 篇中译至 `docs/archive/`、瘦身文档与清洗 `AGENTS.md`

- **规模**：M
- **验收标准（AC）**：
  1. 删除 `.claude/agents/{first-time-user,public-reader,veteran-user}.md`（空目录亦清理）并清除活文档、脚本及校验测试中对其的残留死引用；
  2. 将顶层 `raws/`（15 篇）与 `scrum/ideo-wiki-simplification/ideo-scrum-wiki-zh/`（30 篇）迁入 `docs/archive/raws/` 与 `docs/archive/ideo-scrum-wiki-zh/`，删除原目录；剥离归档目录内全部本机盘符路径（含 `ideo-scrum-wiki-zh/README.md` 5 处 `S:\...`），对 `[A-Za-z]:\\`、`SeaPawn\\notes` 扫描归零；既有 `docs/{ExpertNotes,monorepo-scrum-design,pr-ci-dod-agents-guide}.md` 保留原位；
  3. 大幅清洗精简 `AGENTS.md`：移除多余/过重的历史 Review 流程定论（先跑 Codex 再 Stakeholder、五层重型测试、大改约定五步链、已撤伴生 Wiki 段落等），保留清爽简洁的纯核心仓规约、单插件校验命令与 PR/CI 边界；
  4. `README*.md`、`docs/{quick-start*,maintaining*,glossary}.md` 清理全部伴生 Wiki 断链（含 `glossary.md` 31 处）并瘦身，`check_docs.py` 与 `--selftest` 0 错误；`check_pack.mjs` 与 `--selftest` 确认 `docs/` 0 文件进入 DSH tarball。

#### PBI-151: 主核多轨 `SubagentStart` 通用跳过 `*:advisor | advisor`

- **规模**：S
- **验收标准（AC）**：
  1. `plugins/ideo-scrum/hooks/commitments.sh:3211` 将 `second-opinion:*` 改为 `*:advisor | advisor`（纯 LF、POSIX `sh`、全文零 `second-opinion` 字样）；
  2. 同步 `docs/monorepo-scrum-design.md` 3 处引用与 `scripts/check_dsh.mjs` `S47-34` 正/负例断言全绿（正例：`advisor`、`second-opinion:advisor`、`custom:advisor` 跳过；负例：`second-opinion:other`、`custom:advisor-x` 正常注入锁轨承诺），并通过 `plugin-dev:plugin-validator`（Haiku）。

#### PBI-152: IDEO 目录位置自由（含冲刺嵌套）与五模式自由裁剪

- **规模**：M
- **验收标准（AC）**：
  1. `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md` 取消 `ideo-<suffix>/` 必放 `<track>/scrum/` 硬限制（支持独立、跨产品与嵌套 `scrum/sprint-*/ideo-*/`），显式声明五模式与模板可按需自由裁剪/跳步起点/重组，并说明嵌套冲刺探路随冲刺删夹（需留未应用原型须收官前移出）；`template/ideo-backlog-template.md` 保持零 `<!--` 纯骨架且 `For:` 兼容 `../SprintBacklog.md` 与独立探索；
  2. `plugins/ideo-scrum/board/scrum-board-server.py`、`scrum-board-template.html` 与 `scripts/board_check/check.py` 同步支持：工作树与本地 `refs/heads/` 自动发现 `<track>/scrum/ideo-*/` 及嵌套 `<track>/scrum/sprint-*/ideo-*/`（不扫描仓内任意非 `scrum/` 目录）、`/log` 3 段安全路径白名单、识别 `For: ../SprintBacklog.md` 防 ID 冲突、`ideo_gates` 动态仅输出日志中实际出现的模式门、取消 `WatcherSnapshotState`（`:1909-1924`）写死 `Test` 为唯一尾门防误判 `stale`；
  3. `scrum-board-server.py --selftest` 与 `scripts/board_check/check.py selftest` 新增嵌套与裁剪正/负例并全绿（既有 234 项零回归）。

#### PBI-141（阶段 2）: Release PR、PR 模板、单插件 CI 补全与 `AGENTS.md` 对齐

- **规模**：S–M
- **验收标准（AC）**：
  1. 新增 `.github/pull_request_template.md` 与 Release PR / 发版校验自动化流程（版本号一致性、CHANGELOG 核对与推 `v*` tag 自动建 GitHub Release 工作流）；
  2. `.github/workflows/ci.yml` 更新为单插件确定性 CI（移除 `wiki_lint`，补入 `python -X utf8 -I plugins/ideo-scrum/board/scrum-board-server.py --selftest`），本地逐项运行全绿；
  3. `AGENTS.md` 同步落地 PR/CI/Release PR 合入规约，并简明注明 `driver.py selftest` 因强依赖 Windows `USERPROFILE` 与本机 `claude-magpie` 仅作本地预检、不进 Ubuntu CI；暂不开启公开仓 `main` 分支保护（留待 1.0.0 再定）。

Gate (What → How): 2026-12-29T18:45:49+08:00 — PO 确认 Sprint 52 全部精化（含删 `.claude/agents/*`、清洗 `AGENTS.md`、架构模块化拆入 `PBI-156` / Sprint 53），放行进入 How

## 3. How

| Done | Slice | Actionable Plan |
| :---: | --- | --- |
| ✓ | 伴生插件与 DSH 运行时撤除（PBI-154） | 删除 `plugins/ideo-scrum-wiki/`、`scripts/wiki_lint.py` 及伴生清单/打包/CI/行尾规则；净化 `dsh/{index.js,chunks.js,locale/*}`、`scripts/check_dsh.mjs`、`scripts/check_pack.mjs`，保留 `scrum/ideo-wiki-simplification/prototype/` 原样；运行对应自测、`npm pack` 检查与主插件/根清单严格校验。 |
| ✓ | 全权限 Stakeholder 与主核旧词清理（PBI-154） | 移除主 `stakeholder.md` 的工具限制；在 `cordis.patch.yml` 解锁 DSH 文件工具并按平台挂载 shell/web 工具，更新全权限表述与静态断言；清理主核、方法卡、词汇表及校验夹具中的外层头脑风暴旧词；运行 `check_dsh.mjs`、严格校验与 plugin-validator。 |
| ✓ | 多轨 advisor 通用跳过（PBI-151） | 将 `commitments.sh` 的旧匹配改为通用 `*:advisor \| advisor`，同步 monorepo 设计文档；为 `S47-34` 补齐 `advisor`/`second-opinion:advisor`/`custom:advisor` 正例与 `advisor-x`/其他类型负例；运行 DSH 测试、严格校验与 hook validator。 |
| ✓ | IDEO 任意落位、嵌套与裁剪看板（PBI-152） | 更新 `ideo-kernel` 与 IDEO 模板，明确独立/跨产品/`scrum/sprint-*/ideo-*/` 嵌套及五模式自由裁剪；同步服务端、HTML、`board_check` 的发现、指纹、refs、瞬态恢复、`/log` 白名单、`For:` 解析与动态 Gate；补嵌套/裁剪正负例并运行两套 selftest，保持既有回归全绿。 |
| ✓ | 仓内角色卡删除、原料归档与规约清洗（PBI-153） | 删除 `.claude/agents/` 三张角色卡并清理死引用；将 `raws/` 与中文译稿迁入 `docs/archive/`，脱敏盘符样例并移除 `.gitattributes` 旧规则；重写 `check_docs.py` 的 departures 外部依赖，清理双语文档/ATTRIBUTION/脚本引用，按 PO 授权精简 `AGENTS.md`；保留三个既有 docs 文件与 prototype 原样。 |
| ✓ | 单插件 CI、PR 模板与 Release PR（PBI-141） | 新增 PR 模板、零依赖发版一致性 selftest 与 `v*` Release workflow；移除 CI 的 Wiki 检查并加入 board server selftest；在 `AGENTS.md` 补齐 PR/CI/Release PR 规约，注明 `driver.py selftest` 仅本地预检、1.0.0 前不启用分支保护；施工期不改版本、不 push、不打 tag。 |
| ✓ | 全量收口核验（PBI-154/153/151/152/141） | 逐项运行更新后的确定性校验、双插件/根严格校验、打包检查、文档与看板 selftest；扫描活文件旧值、归档盘符、角色卡死链与 npm 包内容；确认 `scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`、prototype 与非 How 章节保持 0 B diff，并记录失败项后再交 Gate。 |

Gate (How → Increment): 2026-12-29T19:15:30+08:00 — Master 依 PO 2026-12-29T19:05:16+08:00 全权授权审阅通过并签发；git 范围：仅允许在工作树分支 claude/sprint-52-pure-core-4967de 逐切片本地提交，保持 scrum/ProductBacklog.md、scrum/ScrumBoard.html 与 scrum/ideo-wiki-simplification/prototype/ 为 0 B diff，不改版本号、不打 tag、不 git push、不开 PR

## 4. Increment

- **切片提交**：`e085718` pure-core；`52daef2` Stakeholder；`19bb73a` advisor；`9e4fcd5` nested/cropped IDEO；`6ba84b4` test fixture；`4474d02` archive/docs；`18522b9` metadata/package correction；`3170461` CI/Release；`a040996` merged-tag + strict SemVer fix。
- **自检证据**：DSH `66/66`；主插件与根目录 strict validation 通过；docs 53 links/0 errors、selftest `13/13`；board `234/234`、server `54/54`；pack 85 entries/0 errors、selftest `26/26`；release checker 与匹配的 `v0.10.2` 检查通过、selftest `8/8`；两个 workflow YAML 解析通过。
- **范围**：ProductBacklog、看板与四个 prototype 均为 `0 B` diff；Ch1/Ch2 和全部 Gate 行未改；`## 5. Test` 正文留空。本地未改版本号、未创建 tag、未 push、未开 PR，停在 `Gate (Increment → Test)` 前。
- **返修提交（响应 codex-review 6 P1 + P2 与 Master 补检）**：`b4f0d70` 看板指纹防软链/联结遍历（P1-01）、`board_check` 嵌套 IDEO ID 校验与端到端用例（P1-03）、实时链接单次编码/空格目录/IDEO `stale` 透传/尾节半截落盘与空日志门禁/防瞬时列表失败静默回退旧分支/嵌套相对 `For:` 解析（P2 #7）；`8aa00c7` `stranger_test` 动态推导真实仓库与额外受保护路径（P1-02）；`1c876c6` DSH `ideo-scrum:core` 条件上下文与核心回归套件/Standard Schema v1/`S47-34`/平台谓词恢复（P1-06、P2 #8）；`e09bf0c` `check_docs.py` 动态版本与 4 列词汇表完整性（P1-04、P2 #9）、`release.yml` 不可变 SHA 检出与发布前远端 tag 复核（P1-05）、`check_release.mjs` 多版本冲突与链接式 changelog 标题、`check_pack.mjs` 单插件目录边界、双语 README DSH 兼容区间对齐（P2 #9）；`8620829` 清理 `ideo-kernel` 残留旧词并补全嵌套原型移出提示、对齐 `AGENTS.md` Retro 路由规则（P2 #8）。
- **返修复跑证据（基准 `8620829`）**：DSH `69/69`；`claude plugin validate --strict` 主插件与 `.` 通过；`check_docs.py` 53 links/0 errors、selftest `17/17`；`board_check/check.py selftest` `241/241`；`scrum-board-server.py --selftest` `62/62`；`check_pack.mjs` 85 entries/4 skill refs/0 errors、selftest `28/28`；`check_release.mjs` 与 `--tag v0.10.2` 通过、selftest `11/11`；`stranger_test/driver.py selftest` 通过；活文件旧词与归档盘符扫描归零；`scrum/ProductBacklog.md`、`scrum/ScrumBoard.html` 与 `scrum/ideo-wiki-simplification/prototype/` 相对 `main` 均为 `0 B` diff。
- **二轮收尾返修（`024d8bd`）**：修正 `release.yml` 使用 `refs/remotes/origin/main`（P1）、`check_release.mjs` 折叠引用链接 `## [x.y.z][]`、`check_dsh.mjs` 覆盖 `.py`/非 `.md` 资源链接、看板服务端允许尾随非模式章/拒签截断 `Pen` 前缀/瞬时扫描失败保留原分支 `source` 且阻止旧分支覆盖新分支、`board_check` 暴露嵌套 `listdir` 异常、`stranger_test` 持久化环境推导受保护路径以复现离线回放结论；全量复跑通过（DSH `69/69`、strict 双检 PASS、`check_docs.py` 53 links/`17/17`、`board_check` `242/242`、`scrum-board-server` `67/67`、`check_pack` 85 entries/`28/28`、`check_release` `12/12`、`driver.py selftest` 纯 JSON PASS，冻结文件 `0 B` diff）。

Gate (Increment → Test): 2026-12-29T21:48:00+08:00 — Master 依 PO 2026-12-29T19:05:16+08:00 全权授权签发，冻结初版交付提交 a040996（日志 40379fd）进入独立 5. Test（codex-review 检出 6 P1 + 关键 P2，先交 Developer 返修再复验）

## 5. Test

**独立验收方**：Master（非施工方）；**验证基线**：初冻 `a040996`（日志 `40379fd`），经两轮 `max` 档 `codex-review` 驱动返修（一轮 `b4f0d70`→`8620829`；二轮收尾 `024d8bd` / 日志 `830e41b`）后于终态 `024d8bd` 独立全量复验通过。

### 三层验证台账

| 层级 | 执行命令 / 通道 | 结果 |
| --- | --- | --- |
| **① DSH 与多轨钩子合约** | `node --test scripts/check_dsh.mjs`（含恢复的 6 组核心回归、Standard Schema v1、`S47-34` 完整正负例、`cordis.patch.yml` 平台谓词与 `.py`/非 `.md` 资源链接校验） | **PASS（69/69 通过，0 失败，0 跳过）** |
| **① 双语文档、看板、打包、发版与隔离测试** | `check_docs.py` + `--selftest`、`board_check/check.py selftest`、`scrum-board-server.py --selftest`、`check_pack.mjs` + `--selftest`、`check_release.mjs`（+ `--tag v0.10.2` + `--selftest`）、`stranger_test/driver.py selftest` | **全绿**：docs 53 链 0 错 / `17/17`；board_check `242/242`；board-server `67/67`；pack 85 条目 0 错 / `28/28`；release `v0.10.2` 实检 + `12/12`；`driver.py selftest` 纯 JSON PASS |
| **① CC 严格校验与结构校验器** | `claude plugin validate --strict plugins/ideo-scrum`、`.` 与独立 `plugin-dev:plugin-validator`（Haiku） | **PASS（0 阻塞错误）**；`commitments.sh` `sh -n` / `dash -n` / 纯 LF / 零 `find` / 零 bashism 通过；`ideo-kernel` `description` `1,021` 字符（≤ 1,024） |
| **① 冻结边界与脱敏扫查** | `git diff main` + `git grep`（活文件旧值 & 归档盘符） | **PASS**：`scrum/ProductBacklog.md`、`scrum/ScrumBoard.html`、`scrum/ideo-wiki-simplification/prototype/` 均 `0 B` diff；活文件对 `ideo-scrum-wiki` / `wiki-trigger` / `wiki_lint` / `IDEO_SCRUM_RULES` / `.claude/agents` 归零；`docs/archive/` 45 文件本机盘符归零 |
| **② 两轮跨家族 Diff 审计** | `codex-review`（`GPT-6.3 Astra` / `max` 只读沙盒）：一审 `cr-20261229T133650Z-edf39d4a`（`main..a040996`）+ 二审 `cr-20261229T142222Z-dd7b54e7`（`40d13d3..8620829`）+ Master 逐行审 `024d8bd` | **0 P0**；一审 6 P1 + 17 P2（另 Master 补 `AGENTS.md:53` Retro 路由）于 `b4f0d70`→`8620829` 修复；二审核销 5/6 P1 与绝大多数 P2，余 1 行 P1（`release.yml:67` `refs/remotes/origin/main`）与 7 处小边界 P2 于 `024d8bd` 逐一闭环并经 Master 逐行复核确认 |
| **③ 定向运行态探针** | 临时项目实跑 `scrum-board-server.py` HTTP 探针 + 隔离 `claude-magpie.cmd` 单插件启动探针 | **PASS**：① 实时 HTTP 发现嵌套 `sprint-01-demo/ideo-nested-crop` 与 2 模式裁剪 IDEO（`stale: false`、动态 2 门），`/log` 与 `/scrum` 3 段放行 HTTP 200，4 路路径穿越与非日志路径全部拦截 HTTP 403；② 单插件隔离启动 `rc=0`，暴露 3 核 / 3 角色 / 全权限 `ideo-scrum:stakeholder`，`hook_errors: []` |

### §1.2 风险问题逐项核销

| 风险 | 结论 | 证据 |
| --- | :---: | --- |
| 整包撤除伴生插件牵动多处硬耦合 | **yes** | `check_dsh` 69/69、`check_docs` 53/0 + 17/17、`board_check` 242/242、`board-server` 67/67、`check_pack` 85/0 + 28/28、`check_release` 12/12、双 `strict` 校验与 Haiku validator 全绿，活文件旧引用归零 |
| 拉满 `stakeholder.md` 与 DSH `cordis.patch.yml` 权限后的边界与校验 | **yes** | CC 移除 `tools`/`disallowedTools`、DSH 解锁文件与按平台挂 shell/web 且未触碰 `PBI-100` 的 `baseUrl`，`stakeholder.md` 守则清晰界定外部评测边界，`check_dsh` 精确断言平台谓词通过 |
| `PBI-152` 嵌套/裁剪 IDEO 击穿看板解析或安全防线 | **yes** | 实时 HTTP 探针 + `board_check` 242/242 + `board-server` 67/67 验通嵌套/裁剪发现、动态 Gate、软链防线、非模式尾章与瞬时失败保护 |
| `PBI-153` 归档与删 `.claude/agents/` 残留盘符/死链或打进 npm 包 | **yes** | 活文件与 `docs/archive/` 扫描归零，`check_pack` 85 条目 0 错确认 `docs/` 0 文件入包 |
| `main` 领先远端未推提交的 PR 基线对齐 | **yes** | PO 2026-12-29T19:05:16+08:00 已授权 Master 先推齐 `main` 基线、再推分支开 PR 跑云端 Ubuntu CI 并合并收官（不打新版本 tag / 不自动发版） |

Gate (Test → Close): 2026-12-29T22:46:00+08:00 — Master 依 PO 2026-12-29T19:05:16+08:00 全权授权签发通过，推齐基线开 PR 验云端 Ubuntu CI 后合并收官
