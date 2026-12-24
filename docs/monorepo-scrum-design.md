# Monorepo 多独立产品 `scrum/` 单会话选轨与不串轨设计规格

> 写作日期：2026-12-23（UTC+8） · 关联条目：`PBI-135` · 适用宿主：Claude Code（主战场，DSH 侧留待后续大版本同步；多轨看板解耦归 `PBI-124`）
> 定位：记录 `ideo-monorepo-scrum` 探索阶段的全部关键路线取舍、被否决前提、经双路独立第二意见与实机探针验证定版的最终方案，作为后续交付 Sprint（`PBI-135`）与长期维护的持久设计规格。

---

## 1. 一图看穿全链路

```mermaid
flowchart TD
    SS["SessionStart (startup / resume / compact / clear)"] --> CLR{"source == clear?"}
    CLR -- "是" --> DEL["清空本会话 .track 与 .fp"]
    CLR -- "否" --> LOCK{"仓外 .track 已确立身份?"}
    LOCK -- "是（硬不变量 #1）" --> FAST["按 common_git_dir + 实时 PWD<br/>O(depth) 校验锁定轨道"]
    FAST -- "可用" --> REHY["仅重灌已锁产品完整承诺（零父抬头）"]
    FAST -- "缺失/失效（硬不变量 #3）" --> ERR["显式报轨道不可用，绝不回退仓根"]

    LOCK -- "否" --> DISC["发现合格轨道（排除夹具/构建目录/嵌套 .git；<br/>若有 .ideo-scrum-tracks 则以清单为权威）"]
    DISC --> TOPO{"拓扑判定"}
    TOPO -- "仅 1 个根 '.' 且扫描完整无无效清单" --> LEG["单根快车道（字节级零回归）<br/>建立隐式 single 身份"]
    TOPO -- "多轨 或 仅 1 个非根子产品" --> CARD["仅出极简名片（路径｜Product）<br/>零 Product Goal / 零 DoD"]

    CARD --> ENTRY{"入口类别（两类硬切，零新 Skill）"}
    ENTRY -- "第一类：/ideo-scrum:角色 <路径> [自然语言]" --> UPS["UserPromptSubmit 第 0 秒校验<br/>漏参/无效直接 block 拦回"]
    ENTRY -- "第二类：全自然语言（含 Master 派 Dev）" --> PRE["PreToolUse(Skill) 硬校验 args<br/>PostToolUse(Skill) JSON 注入"]
    UPS --> PERSIST["先写胜出原子落盘 .track + 同步 .fp<br/>（硬不变量 #2）"]
    PRE --> PERSIST
    PERSIST --> REHY

    REHY --> SUB["SubagentStart：向执行子代理与 stakeholder 注入<br/>跳过 second-opinion / Explore / claude-code-guide"]
    REHY --> START["PreToolUse(start_session)：校验 Active Scrum track<br/>放行 offer 提议卡与 none 非 Scrum 辅会话"]
```

---

## 2. 问题边界：什么该拆多套 `scrum/`，什么不该？

| 场景 | 是否应拆多套 `scrum/` | 理由 |
| --- | --- | --- |
| **母子双层 Monorepo**（根仓是大工作台 bundle + 下属多个长期独立迭代的细分插件） | **应该** | 根工作台与各插件各有独立 Product Goal、独立冲刺节奏与 DoD，但在桌面端必须从 Git 根或 Worktree 根启动会话 |
| **平级多包 Monorepo**（无根 `scrum/`，多个平级子产品各持 `<subpath>/scrum/`） | **应该** | 同属单仓多独立产品；须兼容刚立项“恰好仅有 1 个非根子产品”的过渡态 |
| **同仓撰写论文（`paper/`）** | **不应** | 论文复用代码仓证据发布背书，直接放顶层 `paper/` 共用根 `scrum/`（或另立独立仓），不拆第二套 `scrum/` |
| **同产品的前端 Web App / 后端分层** | **不应** | 属于同一产品的技术分层而非独立产品，留在同一 `ProductBacklog.md` 内协同管理 |
| **测试夹具与嵌套 Worktree**（如 `scripts/board_check/fixtures/`、`.claude/worktrees/*`） | **绝非产品** | 必须从发现、选轨与压缩恢复全链路彻底排除，避免污染普通单根仓 |

---

## 3. 核心路线取舍与被否决方案（为什么不那样做）

| 被否决 / 放弃的做法 | 关键硬伤与实证结论 | 最终取舍 |
| --- | --- | --- |
| **原 `PBI-135` 预设：仿 `CLAUDE.md` 用 `PostToolUse` 按文件触摸混入叠加子 `scrum/`** | 首改滞后、跨包只读立刻串轨、多套 Product/Sprint Goal 与 DoD 叠加直接破坏 Scrum Focus、编辑夹具会误注入 | **废止**；改为“单会话单主轨锁定”，零 `Read`/`Edit`/`Bash` 高频钩子 |
| **让 Dev 建 Worktree 后 `cd <子目录>` 复用现行向上寻根** | ① CC 下 `SessionStart` 先于 `cd` 执行且中途回根即漂，Worktree 默认落回根；② 实查本机 `@deepseek-ai/dsh@0.3.0-rc.4`：无论一次性 `dsh-tool-bash` 还是持久化 `dsh-tool-bash-persistent`，壳内 `cd` 均**完全无法改写 `ctx.workingDirectory`**，对 DSH 100% 失效 | **证伪放弃**；改以显式轨道身份 + 仓外状态持久化 |
| **未锁轨时在 `SessionStart` 抢跑灌入仓根完整承诺（或各子产品 `Product Goal`）** | 对话上下文只追加不回撤，开场灌入的根 DoD/Sprint Goal 在选定子插件后永久残留上下文污染注意力；且 `Product Goal` 应与 `DoD` 成套绑定、产品彻底独立 | **改为开场彻底中立**：多轨仓 `SessionStart` 仅输出 `路径｜Product` 极简名片，锁轨后才首次成套注入 |
| **新增独立 `ideo-scrum:track` 技能** | 增加用户与模型概念负担与组件面；而将入口收敛为两类硬切后，现有 `master`/`developer`/`supporter` 角色已足够闭环 | **零新 Skill**：保持仅 3 个角色入口，不改共用的 `commands/*.md` 正文（护住 DSH `modelInvocable: false`） |
| **仅靠扫 `transcript_path` 充当权威锁** | 换角色（`/master a` → 无参 `developer`）会丢轨；更严重的是 `detect_transcript_role` 只认 `tool_use` 尝试而不关联 `tool_result`，**被拒切轨在 `/compact` 后会复活** | **仓外状态目录存权威锁**：复用 `$CLAUDE_PLUGIN_DATA/ideo-scrum-commitments/`，拆出独立 `.track` 身份文件（仓内仍零锁文件） |
| **在 `UserPromptSubmit` 扫描普通聊天里的 `Active Scrum track:` 自动锁轨** | 用户往普通非 Scrum 会话粘贴 PR/报错/设计稿（若正文含该字样）会被静默劫持锁轨 | **禁止**：语义理解交 AI，`Active Scrum track:` 仅用于派工单人类/AI 清晰交接与 `PreToolUse(start_session)` 校验 |
| **锁子产品后附带 1–2 行父工作台抬头** | 文件系统嵌套不等于领域母子关系；主仓日志改动也不应波及子会话；严守 `developer.md` 单产品聚焦 | **彻底零父抬头**：子会话与仓根 `scrum/` 100% 物理断开，主仓改动对子会话 `0 B` 零波及 |

---

## 4. 最终定版方案规格

### 4.1 五条核心机制

1. **单轨零感知、多轨开场仅出窄解析极简名片**
   - 仅当 `scan_complete == 1 && manifest_invalid == 0 && n_tracks == 1 && first_track == "."` 时走现行单根快车道（字节级零回归，无新轨道头、无拦截）；无 `.git` 目录时回退老 `find_root_set`。
   - 当 `n_tracks >= 2` 或 `n_tracks == 1 && first_track != "."` 时，`SessionStart` 仅以窄解析器（严格匹配第 1 章 `Product`/`产品` 标题、每文件独立状态、UTF-8 安全截断、绝不回退 `Product Goal`）输出每产品 1 行 `路径｜Product` 名片（空模板退为仅路径）+ CC 专属锁轨指引；非 Scrum 对话全程零全量注入、零打扰。
2. **零新 Skill：两类硬切为主（无第三类），`scrum-kernel` 兜底作备选**
   - **第一类（用户敲斜杠命令，必显式传路径）**：`/ideo-scrum:<role> <path> [可选自然语言]`（做根工作台写 `.`）→ `UserPromptSubmit` 第 0 秒校验首词路径即刻锁轨并保留后续自然语言；未锁轨时漏传或路径无效直接返回 `{"decision":"block","reason":"..."}` 拦回并列候选路径（零模型轮次浪费）；已锁轨后同会话换角色敲 `/ideo-scrum:<另一角色>` 免重敲路径（传他轨路径仍拦）。
   - **第二类（全自然语言，不敲斜杠命令，含 Master 派 Dev）**：AI 参照开场名片语义理解后，在调用 `Skill(skill="ideo-scrum:master|developer|supporter", args="<path>")` 时一步锁轨（`PreToolUse(Skill)` 硬校验 `args`，`PostToolUse(Skill)` 以 JSON `additionalContext` 注入承诺并同步写 `.fp` 防次轮双注）。
   - **防绕过与备选第三类**：`PreToolUse(Skill)` / `PostToolUse(Skill)` 同时覆盖 `ideo-scrum:scrum-kernel` 与 `ideo-scrum:sprint-kernel`；若正式实现后桌面端目测接缝 A 发现 `UserPromptSubmit` `block` 交互不佳，可通过开关放开备选第三类（允许命令展开，由 `scrum-kernel` 关卡兜底锁轨）。
3. **钩子重构：`(common_git_dir, product_root)` 跨 Worktree + 轨道化路径**
   - 仓外 `.track` 存 `(common_git_dir, product_root, mode)`（Windows MSYS2 下 `canon_dir_key` 必用 `pwd -W 2>/dev/null || pwd -P` 防 `/tmp` 与 `/c/Users/.../Temp` 别名漂移）；每次从实时 `$PWD`（回退 `$CLAUDE_PROJECT_DIR`）解算活检出根读取 `$live_checkout_root/$product_root/scrum/`，无缝跨越 `EnterWorktree`、`ExitWorktree` 与 `git worktree remove`。
   - 已锁态采用 $O(\text{depth})$ `is_locked_track_valid`（仅校验锁定轨道及可选 `.ideo-scrum-tracks`），绝不在已锁会话每轮跑全量 BFS。
   - 承诺首行明示轨道与读写隔离声明，末尾引用带轨道前缀（`<track>/scrum/ProductBacklog.md §1.3`，锁根 `.` 保持 `scrum/ProductBacklog.md §1.3`）。
4. **仓外权威状态与三条硬不变量**
   - 复用 `$CLAUDE_PLUGIN_DATA/ideo-scrum-commitments/`，`.track`（先写胜出 `set -C` 原子创建、1000 上限 + 读取续活 mtime）与 `.fp`（正文去重、200 上限）分离；支持 `SessionStart(startup|resume|compact|clear)`（`clear` 清 `.track` 与 `.fp`）；空模板产品锁轨仍输出显式锁轨确认；Sprint Goal / Risks 从无到有、修改或删除在下一事件自动刷新。
   - **硬不变量 #1**：已确立的产品身份（含单根隐式 `mode=single`）永远优先于重新发现；单根会话中途新增子产品时同样拒绝同会话切轨；扫描超时/不全绝不判单根。
   - **硬不变量 #2**：持久化写锁成功前绝不宣告锁轨成功（写失败不可被 `2>/dev/null` 静默吞掉）。
   - **硬不变量 #3**：任何选轨失败、切分支致锁定轨道消失或新 Worktree 缺目标产品时显式报错（纳入 `.fp` 去重），**绝不静默回退仓根或其他产品**。
5. **低频护栏、统一资格校验与总开关边界**
   - 零 `Read`/`Edit`/`Bash` 钩子；所有阻断走 CC 官方 JSON 决策协议（避 `; exit 0` 包装吞退出码）。
   - `SubagentStart`：通过 JSON `additionalContext` 向开发/执行子代理与 **`ideo-scrum:stakeholder`**（全新空白上下文、精准对准目标产品 Outcome Done）注入父轨客观承诺；跳过 `second-opinion:advisor`、`Explore`、`claude-code-guide`、`statusline-setup`；`PostToolUse(Skill)` 见非空 `agent_id` 绝不改写父 `.track` 或 `.fp`。
   - `PreToolUse(mcp__ccd_session__start_session)`：同查 `prompt` 与 `background` 是否携带与父轨一致的 `Active Scrum track: <locked_track>`；放行无 prompt/background 的 `offer` 提议卡与 `Active Scrum track: none` 非 Scrum 辅会话。
   - **统一资格校验与路径规范化**：发现、显式选轨、压缩与派工共享同一谓词——拒绝 `..`、盘符、前导 `/` 与 `//`（免 Windows 2.3s UNC 阻塞）、全路径含中间目录非符号链接/Windows Junction、禁跨嵌套 `.git`（自动排除 `.claude/worktrees/*` 与 submodule）；支持 `\` 折 `/`、去 `./` 与尾 `/`、去无空格中文标点（`plugins/sensor，开始`）、含空格目录（`"packages/Product A"` 与 Skill 非引号入参）及尾缀 `/scrum`。默认排除 13+ 类测试/构建/隐藏目录段，并支持仓根**可选权威清单 `.ideo-scrum-tracks`**（畸形项显式告警，绝不静默落回单根快车道）。
   - **`IDEO_SCRUM_COMMITMENTS=off`**（裁剪前后空白）：静默全部多轨名片、注入与新护栏，仅保留现行压缩角色提醒。

---

## 5. 原型与测试实证摘要（`T-01`–`T-18`）

- **Prototype 隔离实机探针（`T-01`–`T-05`，Claude Code `2.1.357` via `claude-magpie.cmd -p`，串行并发=1）**：
  - `T-01`–`T-04` 全 **PASS**（证实原始未展开命令进 `UserPromptSubmit`、漏参 `block` 做到 `num_turns=0`、纯自然语言一步锁轨快于备选第三类、`; exit 0` 下 JSON `deny` 生效、含中文/引号/反斜杠/换行的 `PostToolUse` JSON 转义无损且次轮 `0 B`、`SubagentStart` 精准分流 `stakeholder` 与 `Explore` 且子代理不改父锁）；`T-05` Worktree 全链路与 mock stdio MCP 匹配均 **PASS**。
- **`5. Test` 独立对抗压测（`T-06`–`T-18`，33 项确定性用例 + 3 组隔离真机无头实测）**：
  - 首轮直接压测原型初稿取得 28/33 PASS，真实捕获 **6 项缺陷**（`D-1` 已锁态重复全量 BFS 致大仓 `1.25s`；`D-2` 单根反向过渡未拒切轨；`D-3` 中文标点/含空格路径/`/scrum` 尾缀失败；`D-4` 畸形 `.ideo-scrum-tracks` 静默落回单根；`D-5` `PostToolUse` 断轨删 `.fp` 致重复告警；`D-6` `IDEO_SCRUM_COMMITMENTS` 空白未裁剪）。
  - 修补可抛弃原型后二轮复测 **33/33 PASS（0 FAIL）**，大仓锁后延迟由 **`1.25s` → `0.378s`**，主仓日志修改对子会话 **`0 B` 零波及**（`T-09c`），Sprint Goal/Risks `0→1→修改→未变→0` 全自动刷新（`T-10d`），6 路并发先写胜出与 `>200` 驱逐免疫（`T-13`）全过。
  - 3 组隔离真机无头实测全 **PASS**：`L-01`（锁轨 → 同步改子冲刺目标与仓根日志 → `--resume` → 真实 `/compact` 全程零根泄露）、`L-02`（`off` 总开关 4 事件全 `0 B`）、`L-03`（与真实 `plugins/ideo-scrum-wiki` 双插件同载零循环零冲突）。

---

## 6. 后续交付 Sprint（`PBI-135`）实施与风险清单

1. **两项桌面端专属目测项（无头 CLI 未覆盖）**：
   - **接缝 A**：Claude Code 桌面端 `/` 菜单发漏参命令被 `UserPromptSubmit` `block` 时的 UI 提示与上箭头改写体验（若不顺则启用 `PROTO_ALLOW_THIRD_LANE=1` 备选第三类）；
   - **接缝 C**：桌面内置 `mcp__ccd_session__start_session` `offer` 提议卡真实运行时 `tool_input` 字段。
2. **代码与测试合入要点**：
   - 正式重构 `plugins/ideo-scrum/hooks/commitments.sh` 与 `hooks.json` 时，务必保留 `check_dsh.mjs` 的 5 组强契约（纯 LF、恒 `exit 0`、0 `rulesLeakRe`、末尾精确两行 `main 2>/dev/null` + `exit 0` 供 `source` 测 `norm_dir`、`detect_transcript_role` 保留裸名 `developer`/`supporter`），并带上 `canon_dir_key` 的 `pwd -W` 修复；
   - 将 33 项验收用例吸收进常驻自动化测试与 CI。
3. **下游字面 `scrum/` 路径联动改造清单（静态审计结果）**：
   - **主插件（1 处高风险）**：`plugins/ideo-scrum/skills/scrum-kernel/SKILL.md:104`（字面 `scrum/ScrumBoard.html`）；
   - **伴生 Wiki（12 个高风险节点）**：优先治理 `artifacts/product-log.md:36`（`git log -p -- scrum/ProductBacklog.md` 查 PBI 号极易串根号）与 `workflows/sprint-close-and-retro.md:26-28`（收官删夹极高风险），同步覆盖 `SKILL.md`、`artifacts/{scrum-workspace,stateless-board,terms-and-templates}.md`、`roles/{supporter-relay,stakeholder-review,context-protection}.md`、`workflows/{sprint-setup-and-splitting,ideo-discovery-and-prototypes,stage-gates}.md` 及 `commitments-and-dod.md`。
4. **明确暂缓（不与 `PBI-135` CC 阶段耦合）**：
   - **DSH 多轨对齐**：DSH `skill` 工具当前无 `args` 字段且 `dsh/commitments.js` 独立寻根，延后至 DSH 大版本同步（本规格确保零破坏现有 DSH）；
   - **多轨看板（`ScrumBoard.html`）**：归入 `PBI-124`。
