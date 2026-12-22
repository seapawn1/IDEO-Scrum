# Sprint Backlog — Sprint 44 (双插件压缩条件核对钩子)

> Started: 2026-12-22 | Branch: claude/sprint-44-compact-hook-role-check-7cd48c | PO: SeaPawn | SM: Master（全权代理，2026-12-22T15:09:15+08:00 起） | Dev: sprint-44-dev
> Now: ## 5. Test 全部独立验收与三臂实机 /compact 探针通过（c08ac25），Gate (Test → Close) 已由全权 Master 签发，进入 Review / Retro 收官
> Waiting for PO: None（PO 全权授权并发推进中）

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 压缩后精准续接且零盲打扰：长会话自动压缩后，角色会话能按当前角色核对并仅补载缺失或被截断的核心技能与伴生规约，上下文已完整保留时不白费轮次重载，普通闲聊会话保持零额外提醒且伴生规约物理开关依旧完全独立。 |
| --- | --- |

> 背景（表外，不进承诺）：CC 自动压缩重注入受单篇 5,000 tok / 总量 25,000 tok 静默截断且会丢已 Read 子文档，但未超限时原生重注入已完整保留技能正文；旧版无条件命令式重载会导致无谓重复调工具，且非角色会话也会盲触发伴生提醒。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 角色识别误判或漏判 | 从真实 CC `transcript_path` JSONL 解析最近激活角色（`master`/`developer`/`supporter` 双入口、角色切换、普通无角色会话、噪声与注入负例、路径缺失或符号链接）时，主插件与伴生钩子是否均能准确识别最近角色且对非角色／伪造输入零误报？ |
| 已完整保留仍触发盲重载 | 当压缩后宿主上下文已完整保留对应技能正文时，双插件钩子输出是否为条件核对提示（「已完整在上下文中直接跳过、仅重调缺失／被截断项」）而非无条件命令重载，且在隔离实机 `/compact` 探针中得到验证？ |
| 主插件反向耦合或破真开关 | 关闭伴生插件或设 `IDEO_SCRUM_RULES=off` 后，主插件 `commitments.sh` 的压缩钩子是否保持零 Wiki 提及与零残留，且两个插件各自通过 `claude plugin validate --strict` 与 `plugin-validator`？ |
| 性能退化与 `.fp` 指纹串扰 | 在多 MB（含 50 MB 级噪声）transcript 与含空格／非 ASCII Windows 路径下，纯 POSIX `sh` 解析是否远低于 10s 超时且恒 `exit 0`，并且 `compact` 角色核对输出不会污染 `.fp` 导致紧随其后的 `UserPromptSubmit` 重复注入承诺？ |

Gate (Why → What): 2026-12-22T15:24:00+08:00 — 经 PO 2026-12-22T15:09:15+08:00 全权授权与 15:23:33 并发建议，由 Master 复读 Sprint Goal 签发进入 What 并启动独立 worktree

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    U(["长会话触发 /compact"]) --> S1["1. CC 触发双插件 SessionStart(compact) 并传入 transcript_path (PBI-134)"]
    S1 --> S2["2. 主插件 commitments.sh 解析最近角色，仅对角色会话输出对应核心核条件核对提示，不污染 .fp (PBI-134)"]
    S1 --> S3["3. 伴生插件 wiki-trigger.sh 核验真开关与角色／核心技能／scrum/ 写操作，非相关会话静默 (PBI-134)"]
    S2 --> S4["4. AI 核对上下文：已完整保留直接跳过，仅补载缺失或被截断技能并按需重读子文档 (PBI-134)"]
    S3 --> S4
    S4 --> E(["精准无漏续接、零无效重复重载、普通闲聊零盲触发"])
```

### 2.2 Refinement

- **Selected PBIs**: `PBI-134`（Dev 评估复杂度规模：**`M`**——文件面紧凑但双插件严守零共享跨插件 helper，且需在纯 POSIX `sh` / `LC_ALL=C awk` 实现抗 51 MB 噪声与抗 JSON 注入的双形态解析，叠加 `plugin-validator` 与实机 `/compact` 探针）。
- **已拍板口径**（Master 在 PO 全权授权下结合 Dev 预核查敲定）：
  1. **宿主边界**：`PBI-134` 仅改 Claude Code 侧双插件 hooks 与 `scripts/check_dsh.mjs` 单测断言，DSH 侧零改动（`dsh/index.js` 已原生条件重放）。
  2. **双形态 `transcript_path` 识别契约（纯 POSIX `sh` + `LC_ALL=C awk`，禁 `find`）**：
     - 识别两种合法角色入口并按时间顺序取**最后一次有效角色**（支持角色切换与多次 `/compact`）：① 顶层 `"type":"user"`（非 `isMeta:true`、非 `isSidechain:true`）且字符串型 `message.content` 以 `<command-message>`/`<command-name>` 开头、含 `<command-name>/ideo-scrum:(master|developer|supporter)</command-name>`（兼容两种标签序与 `<command-args>`）；② 顶层 `"type":"assistant"`（非 `isSidechain:true`）的 `tool_use` 块 `"name":"Skill"` 且 `input.skill` 命中 `ideo-scrum:(master|developer|supporter)`（兼容无前缀短名）。
     - 伴生插件另识别：① `Skill` `tool_use` 命中 `scrum-kernel`/`sprint-kernel`/`ideo-scrum-wiki:wiki`；② `Edit`/`Write`/`NotebookEdit` `tool_use` 的 `input.file_path` 命中 `(^|[/\\])scrum([/\\]|$)`（严禁扫 `Bash` 或纯 `Read`/`Glob`/`Grep`）。
     - 排除一切伪造／噪声源：`api-request-blob`、`attachment`、`isMeta:true`、`isSidechain:true`、`isCompactSummary:true`、`tool_result`、`assistant` `text`/`thinking` 与普通用户粘贴文本。
     - 退化安全：`transcript_path` 缺失、为空、非普通文件、为符号链接（`-L`）、不可读或含截断／损坏 JSON 行时一律安全跳过并静默 `exit 0`，绝不回退为无条件盲提醒；正确处理 Windows 反斜杠转义与 UTF-8 路径。
  3. **双插件零反向耦合输出契约**：
     - **主插件 `commitments.sh`**（严格零 `wiki`/`memory`/`rules-layer` 提及，守 `check_dsh.mjs` `rulesLeakRe`）：仅在 `SessionStart` 且 `source == "compact"` 且命中 `last_role ∈ {master, developer, supporter}` 时输出条件核对提示（`master`/`developer` 核对 `ideo-scrum:ideo-kernel`、`ideo-scrum:scrum-kernel`、`ideo-scrum:sprint-kernel`；`supporter` 核对 `ideo-scrum:ideo-kernel`、`ideo-scrum:scrum-kernel`），明文要求**已完整在上下文中的直接跳过、仅按序重调缺失或被截断项**，并提醒先前 `Read` 的参考原典／模板按需重读；非角色会话零角色输出。
     - **伴生插件 `wiki-trigger.sh`**：`IDEO_SCRUM_RULES=off` 保持最高优先级短路（`SessionStart` 沿用 opt-out 声明、`PostToolUse` 静默）；开启且 `SessionStart(compact)` 命中角色／核心技能／`scrum/` 写操作三条件之一时，输出条件核对提示（`ideo-scrum-wiki:wiki` 已完整保留则跳过、仅缺失或被截断时重调，并按需重读曾 `Read` 的 Wiki 子节点）；其余普通会话一律零输出。
  4. **关键边界裁决**：
     - **`.fp` 指纹隔离**：`commitments.sh` 的 `compact` 角色核对提示**严禁拼入写入 `.fp` 的 `$out`**，确保下一次 `UserPromptSubmit` 不重复吐承诺。
     - **空白仓与 `IDEO_SCRUM_COMMITMENTS=off` 正交**：即使尚无 `scrum/ProductBacklog.md` 或已设 `IDEO_SCRUM_COMMITMENTS=off`（仅关闭日志承诺注入），只要处于角色会话触发 `compact`，仍正常输出角色核对提示；`SessionStart(startup)` 下 `IDEO_SCRUM_COMMITMENTS=off` 仍保持空输出。
     - **不重复注册 `SessionStart` hook**：沿用双插件现有无 matcher 的 `SessionStart` 挂载，在脚本内分流 `source == "compact"`，不新增第二条 `SessionStart` 触发器。
- **Acceptance Criteria（验收标准）**：
  - **AC1**：`commitments.sh` 与 `wiki-trigger.sh` 严格按上述双形态解析与零反向耦合契约工作（纯 LF、POSIX `sh`、无 `find`、恒 `exit 0`）。
  - **AC2**：`scripts/check_dsh.mjs` 同步迁移旧 `compact` 断言并覆盖完整合成 JSONL 单测矩阵（正例、角色切换、空白仓、`IDEO_SCRUM_COMMITMENTS=off`、`IDEO_SCRUM_RULES=off`、`.fp` 无串扰、多类伪造／注入负例、坏行／缺路径／符号链接、多 MB 性能与 `rulesLeakRe` 零耦合）。
  - **AC3**：`claude plugin validate --strict`（3/3）全绿，且 `plugin-dev:plugin-validator`（显式 `model: Haiku`）无阻塞项。
  - **AC4**：隔离 `claude-magpie` 定向实机 `/compact` 探针通过（角色臂命中准确角色条件提示且在未超 25K 上限时按提示跳过无谓重调；非角色对照臂零角色提示与零伴生输出）。
- **Outcome Criteria（结果标准）**：在真实长会话压缩中，角色会话能准确自查补缺而不做多余 `Skill` 调用，普通闲聊彻底消除伴生盲打扰。
- **可写／只读范围（与并行 Sprint 43 严守 0 B 零重叠）**：
  - 可写：`plugins/ideo-scrum/hooks/`（`commitments.sh`、必要时 `hooks.json` 描述）、`plugins/ideo-scrum-wiki/hooks/`（`wiki-trigger.sh`、必要时 `hooks.json` 描述）、`scripts/check_dsh.mjs`、`scrum/sprint-44-compact-hook-role-check/SprintBacklog.md`。
  - 严格 `0 B` 只读：`plugins/ideo-scrum-wiki/skills/wiki/**`、`raws/**`、`scripts/wiki_lint.py`、`scrum/ProductBacklog.md`、`dsh/**`、版本号与中英 README（`dual-host-architecture.md` 与 `raws/07` 的 2 行文案同步已明确划归 Sprint 45，本冲刺不碰）。
- **重点 `§1.3` DoD 护栏**：`双端共正文且校验通过`、`自足、无死链与旧值`、`日志看板同步、零泄密`。
- **冻结 `## 5. Test` 验收与红灯门槛**（由非施工方 SM 在 `Gate (Increment → Test)` 后独立编排）：
  1. `claude plugin validate --strict`（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）+ 显式 `model: Haiku` 派 `plugin-dev:plugin-validator`；
  2. `node --test scripts/check_dsh.mjs` 全量通过（含审计测试条数只增不减 + 红灯负例验证）；
  3. 隔离 `claude-magpie` 实机 `/compact` 双臂探针（角色臂 + 非角色对照臂，中性目录、独立 `CLAUDE_CONFIG_DIR`、白名单 env、禁写工具、原始日志放仓外、超时 `taskkill /T /F`）；
  4. 独立零偏见 `review` 子代理审阅 `f5368f9..HEAD` 全量 diff（重点核查 POSIX `sh` / `LC_ALL=C awk` UTF-8 陷阱、安全与 `.fp` 逻辑）+ 只读 `veteran-user` 核对压缩提示清晰度；
  5. 三账本单独记入 `## 5. Test`（`Output Done`、`Outcome Done`、`§1.2` 4 条风险验证问题）。

Gate (What → How): 2026-12-22T15:32:00+08:00 — Master 经 PO 2026-12-22T15:09:15+08:00 全权授权并结合 Dev 实证核查，复读 Sprint Goal 签发进入 How

## 3. How

| Slice | Actionable Plan |
| --- | --- |
| ✓ 1. 主插件 `commitments.sh` 压缩角色核对与 `.fp` 解耦 | 扩展 `parse_hook_json` 提取 `transcript_path`（透传 UTF-8 字节并按 `norm_dir` 折叠 Windows 反斜杠、验常规非符号链接可读），在 `SessionStart(compact)` 下独立运行两阶段单遍 `LC_ALL=C awk` 解析器（行级粗筛加字符级 JSON 状态机，仅认顶层非 `isMeta`/非 `isSidechain` 的 `user` 字符串开头 `<command-name>` 与 `assistant` 的 `Skill` `tool_use`，按行序取最后有效角色）。输出与写入 `.fp` 的承诺 `$out` 彻底分离，使空白仓或 `IDEO_SCRUM_COMMITMENTS=off` 下角色压缩仍出核心技能条件核对提示（`master`/`developer` 3 核、`supporter` 2 核，明文已完整保留则跳过、仅补载缺失或被截断项，并提醒参考原典按需重读），严守零 `wiki`/`memory`/`rules-layer` 字样，按需同步 `plugins/ideo-scrum/hooks/hooks.json` 描述且不新增重复 `SessionStart` 挂载。 |
| ✓ 2. 伴生插件 `wiki-trigger.sh` 压缩三条件核对与真开关保持 | 扩展 `wiki-trigger.sh` 解析 `transcript_path`，保持 `IDEO_SCRUM_RULES=off` 最高优先级短路不变；在 `SessionStart(compact)` 下运行自足两阶段 `LC_ALL=C awk` 扫描器，仅当命中三条件之一（最后有效角色、`Skill` 调过 `scrum-kernel`/`sprint-kernel`/`ideo-scrum-wiki:wiki`、或 `Edit`/`Write`/`NotebookEdit` 的 `file_path` 命中 `scrum/` 路径段且兼容 `/` 与 `\`，严禁扫 `Bash` 或纯读工具）时输出 `ideo-scrum-wiki:wiki` 条件核对提示与 Wiki 子节点按需重读提醒。普通会话、伪造或注入输入、损坏 JSON 行及缺路径/符号链接均安全静默 `exit 0`，按需同步 `plugins/ideo-scrum-wiki/hooks/hooks.json` 描述且不新增重复 `SessionStart` 挂载。 |
| ✓ 3. `scripts/check_dsh.mjs` 合成 JSONL 回归矩阵与旧断言迁移 | 迁移 `scripts/check_dsh.mjs:1017` 旧无条件 `compact` 断言，补充双插件合成 JSONL 单测矩阵：覆盖三角色双入口正例、角色切换、空白仓与 `IDEO_SCRUM_COMMITMENTS=off` / `IDEO_SCRUM_RULES=off` 正交、压缩后紧接 `UserPromptSubmit` `.fp` 无重复注入、`scrum/` 写操作正例与 `Read`/`Bash` 负例、各类伪造注入负例（`api-request-blob`/`attachment`/`isMeta`/`isSidechain`/`isCompactSummary`/`tool_result`/`assistant` `text`）、坏行/缺路径/符号链接/Windows 反斜杠与 UTF-8 路径退化，以及多 MB 合成日志耗时回归与 `rulesLeakRe`/LF 守卫。 |
| ✓ 4. 施工自检、日志留痕与 Gate 前硬停手 | 产品代码与 `SprintBacklog.md` 分开逐文件 `git add` 提交，施工完成后自跑 `node --test scripts/check_dsh.mjs`、`claude plugin validate --strict`（主插件、伴生插件与 `.`）及围栏 `git diff --stat` 核查，将自检结论记入 `## 4. Increment`；保持 `Gate (Increment → Test): Pending` 与 `## 5. Test` 留白硬停手交回 SM 编排独立 `Test`。 |

Gate (How → Increment): 2026-12-22T15:35:00+08:00 — Master 经 PO 全权授权、复读 Sprint Goal 并核验 `dfa311f` 规划期 0 B 源码改动后签发进入 Increment；Git 边界：仅允许在 `claude/sprint-44-compact-hook-role-check-7cd48c` 分支本地逐文件提交（代码与日志分提交），仅限白名单（`plugins/ideo-scrum/hooks/`、`plugins/ideo-scrum-wiki/hooks/`、`scripts/check_dsh.mjs`、本冲刺日志），严守并行 Sprint 43 零重叠路径（`skills/wiki/`、`raws/`、`wiki_lint.py`、`ProductBacklog.md`、`dsh/`）0 B 改动，禁止 `merge`/`tag`/`push`/改版本号，严禁动 `## 5. Test` 或自派 Test 子代理，施工自检记入 `## 4. Increment` 后在 `Gate (Increment → Test)` 前硬停手。

## 4. Increment

### PO 书面全权交接记录（Master 留痕）

- **PO 全权授权与并发指示原文**（`2026-12-22T14:54:45+08:00` / `2026-12-22T15:09:15+08:00` / `2026-12-22T15:23:33+08:00` / `2026-12-22T15:24:19+08:00`）：
  - 「现在你就可以采用这个我刚才说的这个第二意见。什么的一个规矩了。然后现在我就全权授权给你，好吧。当然，嗯。有需要的话，你可以向我报告。但是我现在就全权授权给你。」
  - 「我现在来补充一条。就是能并发的情况下，我建议这些冲刺就并发进行。」「OK，后续依旧全部授权给你。」
  - 完整范围：与 Sprint 43 零重叠并发推进并收官本冲刺（Sprint 44 `PBI-134`）；三期全量完成后统一查重脱敏再执行 `git push` 与本机版本更新；遇 L3 红线／异常即停报。

### 施工增量与自检记录（Dev，2026-12-22）

- **产品提交**：`d85f559`（`feat(hooks): SessionStart(compact) 按角色与 scrum/ 写操作条件核对缺失技能与 Wiki（PBI-134）`），仅改动 5 个白名单文件：
  - `plugins/ideo-scrum/hooks/commitments.sh`、`plugins/ideo-scrum/hooks/hooks.json`：新增 `norm_file`、支持全 UTF-8 `\uXXXX` 解码的 `transcript_path` 提取、`detect_transcript_role`（两阶段单遍 `LC_ALL=C awk` 行粗筛 + 字符级 JSON 状态机，兼容 `"message"` 在 `"type"` 前、双形态角色入口、按行序取最后有效角色、拒绝伪造/注入/坏行/符号链接）与 `emit_compact_role_hint`；将承诺 `.fp` 写入拆入 `emit_commitments`，使 `compact` 角色核对输出与 `.fp` 彻底隔离且与空白仓、`IDEO_SCRUM_COMMITMENTS=off` 正交；零 `memory`/`wiki`/`rules-layer` 提及；不新增重复 `SessionStart` 挂载。
  - `plugins/ideo-scrum-wiki/hooks/wiki-trigger.sh`、`plugins/ideo-scrum-wiki/hooks/hooks.json`：保持 `IDEO_SCRUM_RULES=off` 最高优先级短路与 `PostToolUse(Skill)` 逻辑不变；在 `SessionStart(compact)` 下以自足两阶段 `LC_ALL=C awk` 扫描 `transcript_path`（命中三条件之一即短路退出，严禁扫 `Bash` 或只读工具），非相关会话与异常路径静默 `exit 0`。
  - `scripts/check_dsh.mjs`：迁移第 1017 行旧无条件 `compact` 断言，并新增 `Sprint 44 (PBI-134)` 全量合成 JSONL 回归测试（测试总数由 13 增至 14）。
- **施工期意外发现与就地修复**：初跑单测发现空白非 git 目录下 `commitments.sh` 单次耗时 `~2.4 s`；定位到原 `find_root_set` 向上走到 `/` 时 `[ -d "$d/scrum" ]` 拼出 `//scrum`，在 Windows Git Bash 下触发 SMB/UNC 主机查询超时（实测 `[ -d //scrum ]` `2,303 ms` vs `[ -d /scrum ]` `35 ms`）。已在 `commitments.sh` `find_root_set` 内规范根目录前缀（`/` → 空串、`[A-Za-z]:/` 去尾斜杠），修复后 `Sprint 44` 单测集耗时由 `45.6 s` 降至 `6.4 s`。
- **施工期自检结果（非正式 `## 5. Test` 验收，留待 SM 独立编排）**：
  - `node --test scripts/check_dsh.mjs`：**14/14 pass**（`0 fail`，耗时 `13.8 s`，覆盖双脚本 LF 换行、`rulesLeakRe` 零反向耦合、`.fp` 无串扰、抗注入矩阵、UTF-8/反斜杠/`\uXXXX` 路径与 8 MB 合成日志性能）；
  - `claude plugin validate --strict`：**3/3 pass**（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）；
  - 本机真实 51.00 MB transcript 实测：`commitments.sh` `749 ms`、`wiki-trigger.sh` `308 ms`（远低于 `timeout: 10s`）；两 `.sh` 均无 `find` 命令调用；
  - 围栏核查（`git diff --stat f5368f9..HEAD`）：仅含白名单内 5 个代码/测试文件与本 `SprintBacklog.md`，并行 Sprint 43 路径（`plugins/ideo-scrum-wiki/skills/wiki/**`、`raws/**`、`scripts/wiki_lint.py`、`scrum/ProductBacklog.md`）、`dsh/**`、版本号与中英 README 保持严格 `0 B` 改动。

### 第一轮 Test 有界返工记录（Dev，2026-12-22）

- **产品修复提交**：`c08ac25`（`fix(hooks): 修复 parse_role_cmd 512 B 切分边界漏判并补齐清晰度措辞与边界回归（PBI-134）`），仅改动白名单内 3 文件（`plugins/ideo-scrum/hooks/commitments.sh`、`plugins/ideo-scrum-wiki/hooks/wiki-trigger.sh`、`scripts/check_dsh.mjs`，`+72/-19`）：
  1. **Blocking 修复（512 B 边界切分）**：两脚本追踪 `msg_tail_rolled`，在 `truncated && !tail_rolled` 时将 `head` 末 64 字节与 `tail` 连续拼接后再检验 `</command-args>`，修复总长 `513..526 B` 及 512 B 后跟尾空白的跨边界漏判，同时防止 `tail` 卷绕后跨空洞误拼；
  2. **措辞与注释微调**：两脚本 `SessionStart(compact)` 条件核对提示统一补入 `A summary or prior invocation record does not count as the full body.`；两脚本 Stage 1 粗筛注释补注真实 CC transcript 不对 ASCII 工具/命令字面量做 `\uXXXX` 转义；
  3. **回归单测**：`scripts/check_dsh.mjs` 补齐 `512`/`513`/`520`/`526`/`527 B`、512 B + 尾空白、卷绕伪造负例、乱序 `blk` 内层键（`input` → `name` → `type`）以及新清晰度句断言。
- **返工自检结果**（`Gate (Increment → Test)` 与 `## 5. Test` 保持 untouched）：
  - `node --test scripts/check_dsh.mjs`：**14/14 pass**（`0 fail`，`19.2 s`）；
  - `claude plugin validate --strict`：**3/3 pass**（`plugins/ideo-scrum`、`plugins/ideo-scrum-wiki`、`.`）。

Gate (Increment → Test): 2026-12-22T15:49:30+08:00 — Master 经 PO 全权授权、复读 Sprint Goal 并核验工作区干净、白名单 0 B 越界、4 切片全勾且 ## 5. Test 留白（产品固定提交 d85f559，日志提交 d356aa1），签发进入独立 ## 5. Test 阶段

## 5. Test

> 独立验证编排：Master（非施工方），基线对比 `f5368f9`，初验固定产品提交 `d85f559`，返工复验固定产品提交 `c08ac25`（仅改 `commitments.sh`、`wiki-trigger.sh`、`scripts/check_dsh.mjs`；`hooks.json` 与双清单较 `d85f559` 零差异沿用）。

### 5.1 Output Done 与 AC 验证账本

| 门禁 / 验收项 | 覆盖提交 | 执行方 | 结果与关键证据 |
| --- | --- | --- | --- |
| `claude plugin validate --strict`（主插件、伴生插件、`.`） | `c08ac25` | SM 独立复跑 | **PASS (3/3)**，零错误 |
| `plugin-dev:plugin-validator`（显式 `model: Haiku`） | `d85f559`（`c08ac25` `hooks.json`/清单 0 差异沿用 + SM 复跑 `sh -n` 通过） | 独立 `plugin-validator` | **PASS**（0 Critical；4 条非阻塞提示中 Stage 1 ASCII `\uXXXX` 注释已于 `c08ac25` 补齐） |
| `node --test scripts/check_dsh.mjs` + 测试条数审计 | `c08ac25` | SM 独立复跑 + 代码审阅 | **PASS (14/14, 0 fail, 16.6 s)**；较基线 `13→14` 只增不减，0 条旧断言误删，覆盖双脚本 LF、`rulesLeakRe` 零反向耦合、512/513/520/526/527 B 跨边界与 `tail_rolled` 伪造负例、`blk` 内层乱序键、`.fp` 隔离、多 MB 性能与 `IDEO_SCRUM_RULES=off` / `IDEO_SCRUM_COMMITMENTS=off` 正交 |
| 零偏见独立代码审阅（`f5368f9..d85f559` + SM 逐行复核 `d85f559..c08ac25`） | `d85f559` → `c08ac25` | 独立 `sonnet` 审阅 + SM | 初审捕获 1 处 Blocking（`message.content` 总长 `513..526 B` 跨 512 B 切分漏判）与 1 处 Minor（`blk` 乱序键缺单测）；`c08ac25` 引入 `msg_tail_rolled` 完整修复并补齐全套边界与卷绕伪造回归，SM 逐行核验 diff 无缺陷 |
| 只读 `veteran-user` 熟手盲审（`model: fable`） | `d85f559` → `c08ac25` | 独立 `veteran-user`（Fable） | **PASS（0 阻塞）**；采纳其清晰度建议于 `c08ac25` 补入 `A summary or prior invocation record does not count as the full body.`；记录「同会话从 Sprint 转普通编码仍带历史角色」为已知非阻塞边界（符合本期冻结契约） |
| 隔离 `claude-magpie` 实机三臂 `/compact` 探针（中性目录、独立 `CLAUDE_CONFIG_DIR`、最小白名单 env、禁写工具、仓外日志） | `c08ac25` | SM 独立实测（非自述，核 `--include-hook-events` 原生流） | **PASS (3/3 臂, exit 0)**：① **角色臂**（`/ideo-scrum:developer` → `/compact` → 续轮）：`compact_boundaries=1`，`wiki-trigger.sh` 与 `commitments.sh` 均精准输出 `developer` 条件核对文案（含新增判据句，主插件零 Wiki 提及）；Turn 3 模型 `tool_uses=[]` 明确跳过重复调 `Skill`，且 `UserPromptSubmit` `out=""` 证实 `.fp` 无污染；② **非角色对照臂**：`/compact` 后 `commitments.sh` 零角色提示、`wiki-trigger.sh` 零输出（`""`）；③ **`IDEO_SCRUM_RULES=off` 臂**：`/compact` 后伴生钩子严格保持 opt-out 声明零重载提醒，主插件照常输出 `developer` 条件核对 |
| 围栏、脱敏与 POSIX/LF 底线 | `c08ac25` / `df07075` | SM 独立核查 | 仅改动 5 个白名单产品/测试文件 + 本日志；并行 Sprint 43 路径（`skills/wiki/**`、`raws/**`、`wiki_lint.py`、`ProductBacklog.md`）、`dsh/**`、版本号与 README 严格 `0 B`；两 `.sh` 均为纯 LF、`sh -n` 零错、无 `find`、无私有路径/凭据泄露 |

### 5.2 Outcome Done 信号账本

| Outcome Done 护栏 | 本期实测状态 | 说明 |
| --- | --- | --- |
| 压缩重开与换端可续接 | **部分支持（CC `/compact` 已实机验证；重开/换端长周期 Not yet observed）** | CC 角色会话 `/compact` 精准提示且在完整保留时跳过冗余重调、普通闲聊零盲打扰已获原生 hook 流实证；多项目长周期跨重启与换端体验待日常实战观察 |
| 角色守规约、少靠口述 | **支持（CC 压缩场景）** | 角色切换、空白仓与双开关正交均自动化生效，无需人手提醒重装内核 |
| 其余两项 Outcome Done | **Not yet observed** | 非本冲刺触达面，无回归 |

### 5.3 `§1.2` 风险验证问题回复账本

| 风险 | 结论 | 验证证据 |
| --- | --- | --- |
| 角色识别误判或漏判 | **Yes** | `c08ac25` 修复 `513..526 B` 边界并增加 `tail_rolled` 防伪造；`check_dsh.mjs` 14/14 覆盖双入口、角色切换、乱序键、多类伪造注入、坏行/缺路径/符号链接全通过，实机三臂探针 0 误报 |
| 已完整保留仍触发盲重载 | **Yes** | 实机角色臂 Turn 2 双钩子均输出条件核对提示（含「摘要不等于正文」判据），Turn 3 在未超 25K 上限时模型 `skills_called=[]` 主动跳过重复调 `Skill` |
| 主插件反向耦合或破真开关 | **Yes** | `plugins/ideo-scrum/hooks/*` 全文 0 处 `wiki`/`memory`/`rules-layer` 命中；`arm-c-rules-off` 实机与 `check_dsh.mjs` 均证实 `IDEO_SCRUM_RULES=off` 物理短路；`validate --strict` 3/3 与 `plugin-validator`（Haiku）通过 |
| 性能退化与 `.fp` 指纹串扰 | **Yes** | 顺手修复根目录 `//scrum` Windows UNC 超时；51 MB 真实日志实测 `< 0.75 s`、8 MB 合成回归通过；实机角色臂 `/compact` 后紧接 Turn 3 `UserPromptSubmit` 输出为空，确认 `.fp` 零污染 |

Gate (Test → Close): 2026-12-22T16:08:30+08:00 — Master 经 PO 全权授权、复读 Sprint Goal 并核验三账本全绿（固定提交 c08ac25，含三臂实机 /compact 探针与零阻塞审阅），签发进入 Review / Retro 收官并合入 main
