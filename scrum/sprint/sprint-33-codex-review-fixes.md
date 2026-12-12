# Sprint Backlog — Sprint 33 (codex-review-fixes)

> Started: 2026-12-10 | Closes when the Sprint Goal is met or the Product Owner stops the Sprint | Branch: claude/sprint-33-codex-review-fixes-f4a0ba (tag at close: sprint-33-codex-review-fixes) | Product Owner: SeaPawn | Scrum Master: 主控 SM 会话 | Developer: sprint-33-dev（独立 worktree，模式 2）
> Now: 已收官（2026-12-10，在 PO 11:26+08:00 全权授权下完成正式 Test、Review 与 Retro，合入 `main` 并打 tag `sprint-33-codex-review-fixes`，版本暂保 `0.8.0`、未推送）
> Waiting for PO: None（版本改号与 `git push` 留待 PO 另行拍板）
> Full Definition of Done: `../ProductBacklog.md#13-definition-of-done` (applies in full; record this Sprint's verification focus in §2.2; Memory `dod-in-product-log`). How to write this log: the Memory's *Running a Sprint* section (the memory skill's `SKILL.md`).
> Keep every heading, even the ones filled later; add none. Work remarks go in chapter 4, Increment notes; an optional explanation of the commitment may follow its table (Memory `templates-record-outputs`, `goal-fixed`, `commitment-table`).

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 发版前底盘可靠、口径一致：跨 Claude Code 与 DSH 使用时，承诺与完成定义锚点在常见表格变体、代码块示例与规则切换下都不再静默漏抓或越界串仓，只读看板与检查器对中文分支路径、链接边界和畸形数据都能如实反映与拦错，规约、署名、双语说明和项目角色卡彼此对得上，照着就能放心准备改号发布。 |
| --- | --- |

> **背景与硬约束（表外，不进承诺）**：
> - 对应 `PBI-118`（[产品日志 §3.1](../../ProductBacklog.md#31-当前的-pbi) 行 135）。**(A) Codex 全量盲扫**已于 `2026-12-10` 基于 `0fd1c43..187fad0`（66 文件，`gpt-6.2-sol` / `max`，报告 `S:\IDEO-Scrum-Archives\pbi-118-codex-review\report.md`）完成；`PBI-118` (B) ② 的 DSH 半边已由 Sprint 32 在 `dsh/index.js:20-21` 补齐。
> - **PO 批准纳入的 20 项范围**：
>   - `T1`（12 项）：`B1`（=`118-B①` 增强）、`M1`（=`118-B③` 增强）、`M2`、`M4`、`M5`（=`118-B②` CC 半边 + `④`）、`M7`、`M8`、`M9`、`M10`、`M11`、`M12`、`M13`（本分支仅改 `plugins/ideo-scrum/skills/ideo-kernel/methods/risk-questions.md:39`；`scrum/ProductBacklog.md:42` 已授权由 SM 在 `main` 收官同步）；
>   - `T2`（6 项）：`L6`、`L7`、`L8`、`L9`、`L10`（本分支改 `.claude/agents/*.md` 与 `plugins/ideo-scrum/claude-skills/project-stakeholder/SKILL.md`；`scrum/ProductBacklog.md:55` 已授权由 SM 在 `main` 收官同步）、`L11`（=`118-B⑤` 扩展，**保留** `README.md` / `README.zh-CN.md` 中「env 继承需新开/`--resume`、`env > config.rules` 优先级、拼错变量值时提示模型顺口告知用户一次、以及看板 IDEO 显示未挂靠／已收尾待归档活动路径」）；
>   - 顺带项（2 项）：**`M3` 轻防**（`commitments.sh` 临时状态目录及 `.rules`/`.fp` 文件补 `! -L` 链接拒止与基础安全落盘防护，不破坏 Windows Git Bash 可用性；`.rules` 保持与 `IDEO_SCRUM_COMMITMENTS=off` 解耦独立）、**`M14`**（`scripts/stranger_test/verify.py`）。
> - **明确排除／暂缓（11 项，不改）**：`M6`、`L1`、`L2`、`L3`、`L4`、`L5`、`L12`、`S1`、`S2`、`S3`、`S4`（及此前备忘 `AGENTS.md:48`、`README*.md:151-153` 配图）。
> - **严格只读／禁碰文件**：`dsh/chunks.js`、`dsh/index.js`（保持 Sprint 32 `T4` 实测分片有效）、`AGENTS.md`、`CLAUDE.md`、`CHANGELOG.md`、`plugins/ideo-scrum/.claude-plugin/plugin.json`（版本暂保 **`0.8.0`**）、`scrum/ProductBacklog.md`（仅 SM 在 `main` 维护，收官时一并同步 `:42`、`:55` 并关闭 `PBI-118`）、全部 38 篇 Stanford d.school Bootleg 2018 原文方法与 5 篇 `IDEO-modes/*.md`、`sprint-kernel/SKILL.md` 内嵌的 SGEP `Sprint Backlog` 逐字摘录（`check_dsh.mjs` 字节校验）、用户真实 `~/.dsh/` 配置。

### 1.2 风险假设／恐惧问题

| # | 必须为真的前提 | 来源（一手 / 二手） | 要回答的风险问题 |
| --- | --- | --- | --- |
| Q1 | 补齐 DoD 双表变体与代码围栏跳过后，POSIX `sh`（Git Bash / AWK）与 Node.js 两端承诺解析语义完全一致，不破坏既有正常日志提取 | **一手（DSH 内存探针）+ 二手（Shell 逐行推演）**（Codex `2026-12-10` 报告 `B1`、`M1`，受 Windows 沙箱限制未在报告内实跑 AWK） | 面对无粗体小标题、外置标点、空首表、重复空子块及反引号／`~~~` 围栏示例时，Claude Code hook 与 DSH 适配器实跑提取出的承诺与 DoD 锚点是否完全一致且无漏表？ |
| Q2 | Claude Code hook 在非默认 JSON 键序、缓存被淘汰及嵌套仓库下仍能守住边界，不会串仓或吞掉规则恢复提示 | **二手（源码逐行推演）**（`187fad0` 核实 `commitments.sh:146,186,207`） | 当 `"prompt"` 排在 JSON 头部、`.rules` 缓存缺失，或工作目录位于无产品日志的内层 Git checkout 时，hook 是否仍能准确识别事件、停止在内层 `.git` 边界并重发正确规则状态？ |
| Q3 | 看板检查器与前端模板补强路径、解析、边界与原型隔离后，能在拦住畸形与越界输入的同时如实收录中文分支日志，且不误杀合法看板 | **一手（Python／DOM 桩复现）+ 二手（源码推演）**（Codex `2026-12-10` 报告 `M7–M12`、`L6`、`L8`） | 面对仅存于分支的中文日志路径、含竖线 URL 的 `Question:`、空 `> Now:`、`~~~` 围栏、根外符号链接、`NaN` 数据、`PBI-1`/`PBI-10` 并存及 `#toString` 路由时，检查器与模板是否全部按预期收录或拦截，且现有合法夹具零误报？ |
| Q4 | 收齐 `rules-layer: off` 豁免、Test 阻塞口径、IDEO 入口署名与项目角色卡后，跨文件规则不再打架且不弱化既有底线、不连带改动 DSH 分片器 | **二手（跨文件原文对照）**（`187fad0` 核实 `M5`、`M13`、`L9`、`L10`） | 调整上述正文与说明后，四端 `off` 口径与 Test／Output Done 门槛是否彻底一致，且在 `dsh/chunks.js` 与 `dsh/index.js` 零改动下 `ideo-kernel` 等分片校验依然全绿？ |

**阶段决定记录（`Why`）**：

- `2026-12-10 09:21+08:00` — **开启 Sprint 33（`sprint-33-codex-review-fixes`，承接 `PBI-118`），锁定 `Why` 与 20 项修复范围**（决策者：PO SeaPawn；当时 `§1.1` Sprint Goal 原文快照：`发版前底盘可靠、口径一致：跨 Claude Code 与 DSH 使用时，承诺与完成定义锚点在常见表格变体、代码块示例与规则切换下都不再静默漏抓或越界串仓，只读看板与检查器对中文分支路径、链接边界和畸形数据都能如实反映与拦错，规约、署名、双语说明和项目角色卡彼此对得上，照着就能放心准备改号发布。`；PO 原话：「`可以，你来做吧。`」；授权范围：① 锁定上述 20 项范围〔`T1` 12 项 + `T2` 6 项 + `M3` 轻防 + `M14`〕与 11 项排除清单；② 授权主控 SM 在 `main` 收官时一并同步 `scrum/ProductBacklog.md:42` 与 `:55` 并关闭 `PBI-118`；③ 采用 **模式 2** 交由独立 worktree 中的 Developer 起草 `## 2. What` + `## 3. How` 草案后停在 `go-ahead` 门禁前，**不含**施工 `go-ahead`、`git commit / merge / tag / push` 与版本改号）。

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / 使用者（人）"])
    AI["Claude Code / DSH AI 角色会话与子代理"]

    S1["1. 启动、恢复或切换会话环境（CC hook / DSH 挂载）"]
    S2["2. 顶层 JSON 解码、.rules 淘汰恢复与安全落盘、内层 .git 止步（PBI-118 · Q2）"]
    S3["3. 双端同构跳过代码围栏并提取第 1 章承诺与 §1.3 DoD 双表锚点（PBI-118 · Q1）"]
    S4["4. 角色、三内核与项目 Stakeholder 按一致 rules-layer: off 与双源署名运转（PBI-118 · Q4）"]
    S5["5. 看板发现跨分支中文日志、拒止根外链接并严格校验 JSON 与分组（PBI-118 · Q3）"]
    S6["6. 只读看板安全渲染无原型路由、长短名换行与精确 PBI 进度计数（PBI-118 · Q3）"]
    S7["7. Test 门禁口径、双语 README 与体验测试判据一致守门（PBI-118 · Q4）"]

    END(["跨 CC / DSH 底盘可靠、口径一致，达到改号发版前就绪态"])

    PO --> S1
    AI --> S1
    S1 --> S2 --> S3 --> S4 --> S7
    PO --> S5 --> S6 --> S7
    S7 --> END
```

| 编号 | 地图落点 |
| --- | --- |
| PBI-118 | 步骤 2–7（规模估点：M，预计 3 会话） |

**20 项批准修复范围与文件归属对照表**：

| 组别 | 条目 | Codex / `118-B` 映射 | 本分支目标文件 | 跨线归属 |
| --- | --- | --- | --- | --- |
| `T1` | `B1` | `118-B①` 增强：§1.3 DoD 双表无子标题／外置标点或括号／空首表／重复空子块漏表 | `plugins/ideo-scrum/hooks/commitments.sh`、`dsh/commitments.js`、`scripts/check_dsh.mjs` | 本分支全量闭环 |
| `T1` | `M1` | `118-B③` 增强：反引号／`~~~` 围栏示例跳过 + 第 1 章与 §1.3 层级限定 | `plugins/ideo-scrum/hooks/commitments.sh`、`dsh/commitments.js`、`scripts/check_dsh.mjs` | 本分支全量闭环 |
| `T1` | `M2` | CC 项目根查找区分「命中内层 `.git`」与「起始路径不可用」，按平台规范化斜杠 | `plugins/ideo-scrum/hooks/commitments.sh`、`scripts/check_dsh.mjs` | 本分支全量闭环 |
| `顺带` | `M3` | **轻防**：状态目录及 `.rules`/`.fp` `! -L` 链接拒止、`[ -O ]` 校验与同目录临时文件 `mv -f` 原子写（`.rules` 与 `COMMITMENTS=off` 保持解耦） | `plugins/ideo-scrum/hooks/commitments.sh`、`scripts/check_dsh.mjs` | 本分支全量闭环 |
| `T1` | `M4` | 顶层 JSON 键安全解析（防 `"prompt"` 前置与假键）+ `.rules` 显式持久化与缺失恢复 | `plugins/ideo-scrum/hooks/commitments.sh`、`scripts/check_dsh.mjs` | 本分支全量闭环 |
| `T1` | `M5` | `118-B②` CC 半边（`commitments.sh:107` 补子代理透传）+ `118-B④`（`scrum/sprint-kernel` `## The Memory` 首段豁免） | `plugins/ideo-scrum/hooks/commitments.sh`、`plugins/ideo-scrum/skills/{scrum-kernel,sprint-kernel}/SKILL.md` | 本分支闭环（DSH 半边已在 `dsh/index.js:20-21`） |
| `T1` | `M7` | IDEO 头部 `>` 拆分：等长反引号游程、`\|` 转义与明示元数据键白名单（防 `https:` 与英文 `Option B:` 误切） | `scripts/board_check/check.py` | 本分支全量闭环 |
| `T1` | `M8` | 看板统一围栏（含 `~~~` 与长围栏）及真实章节扫描、单行 `[ \t]*` `Now`、工作项列名完整匹配与分隔行校验 | `scripts/board_check/check.py` | 本分支全量闭环 |
| `T1` | `M9` | 跨分支非 ASCII／中文日志路径：`git ls-tree -z` 原字节解码与 40 位完整 SHA 读取 | `scripts/board_check/check.py` | 本分支全量闭环 |
| `T1` | `M10` | 看板工作区边界：读前拒止 `scrum/`、子目录与日志文件上的符号链接／NTFS 联接点并核 `resolve()` 在项目根内 | `scripts/board_check/check.py` | 本分支全量闭环 |
| `T1` | `M11` | `--render` 强制核模板存在且仅在 `check_page` 0 错误后启动浏览器，移除 `--allow-file-access-from-files` | `scripts/board_check/check.py`、`scripts/stranger_test/verify.py` | 本分支全量闭环 |
| `T1` | `M12` | 看板 JSON 禁 `NaN`/`Infinity`、全字段类型校验、PBI ID 唯一性与完整 `sprint/later/next` 分组校验 | `scripts/board_check/check.py` | 本分支全量闭环 |
| `T1` | `M13` | Test 证据与风险阻塞口径统一（风险必验项未证阻塞 `Sprint Test` 而非 `Output Done`，补齐三类必验来源） | `plugins/ideo-scrum/skills/ideo-kernel/methods/risk-questions.md` | 本分支改 `:39`；SM `main` 收官同步 `ProductBacklog.md:42` |
| `顺带` | `M14` | `stranger_test` 按章节区分产品两项承诺、拒绝未放行占位句、将 `Sprint Goal` 与 `Go-ahead` 绑定同一冲刺并跳过 `~~~` 围栏 | `scripts/stranger_test/verify.py` | 本分支全量闭环 |
| `T2` | `L6` | 看板前端 `cardEls` / `sprintById` / `rank` 等改无原型字典 + 自有属性判断，防 `#toString` 空页与 `constructor` 伪挂点 | `plugins/ideo-scrum/board/scrum-board-template.html`、`scripts/board_check/check.py` | 本分支全量闭环 |
| `T2` | `L7` | 长 `ideo-*` 短名允许收缩／换行（窄屏不横向撑破、不挤没进展），`.ideo-row` 补齐完整悬停 `title` | `plugins/ideo-scrum/board/scrum-board-template.html`、`scripts/board_check/check.py` | 本分支全量闭环 |
| `T2` | `L8` | `names(block, item)` 先按编号完整边界匹配 `item.id`、屏蔽显式 `PBI-\d+` 后再配独立裸号，防 `PBI-10` 误计入 `PBI-1` | `plugins/ideo-scrum/board/scrum-board-template.html`、`scripts/board_check/check.py` | 本分支全量闭环 |
| `T2` | `L9` | `ideo-kernel/SKILL.md:8-9` 按 `ATTRIBUTION.md` 区分 2010 `CC BY-NC-SA 3.0 Unported` 与 2018 `4.0`，移除不可达裸 `ATTRIBUTION.md` | `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md` | 本分支全量闭环 |
| `T2` | `L10` | 项目 Stakeholder 补充 `ideo-scrum:memory` 末尾加载与 `rules-layer: off` 豁免、校准行排示例、放行 `public-reader` 明确交付的待发布草稿 | `plugins/ideo-scrum/claude-skills/project-stakeholder/SKILL.md`、`.claude/agents/{veteran-user,first-time-user,public-reader}.md` | 本分支改 4 文件；SM `main` 收官同步 `ProductBacklog.md:55` |
| `T2` | `L11` | `118-B⑤` 扩展：双语 `README` 补明 shell env 继承需新开／`--resume`、`env > config.rules`、拼错变量值单次提醒及看板活动路径 IDEO 显示范围 | `README.md`、`README.zh-CN.md`（联动 `commitments.sh:121,136`） | 本分支全量闭环（SM 收官关闭 `PBI-118`） |

- **11 项明确暂缓／排除（本期 0 改动）**：`M6`、`L1`、`L2`、`L3`、`L4`、`L5`、`L12`、`S1`、`S2`、`S3`、`S4`（及 `AGENTS.md:48`、`README*.md:151-153` 配图备忘）。

### 2.2 Refinement

**一、非平凡技术取舍与轻量 HMW 展开（无强制 POV 复抄，无投票仪式）**

| # | How Might We 问题 | 归属 | 实核结论与推荐方案 |
| --- | --- | --- | --- |
| HMW-1 (`M4`) | 我们如何在纯 POSIX `sh` + `LC_ALL=C awk`（零外部重依赖、不用 `find`）下解析任意键序 JSON，并在 `.rules` 缓存缺失时既不漏恢复提示又不每轮刷屏？ | Developer 技术设计 | 单遍 `LC_ALL=C awk` 仅提取 `depth == 1` 字符串键 `hook_event_name`/`session_id`/`source`；`.rules` 同时持久化 `memory`，以区分「正常默认态」与「缓存被淘汰」 |
| HMW-2 (`B1` + `M1`) | 我们如何让 `commitments.sh` 与 `dsh/commitments.js` 以完全同构的状态机处理代码围栏、章节越界与 §1.3 DoD 四类变体，且在 `LC_ALL=C` 下零 UTF-8 字节误伤？ | Developer 技术设计 | 双端统一 `0–3` 前导空格同字符 `>= open_len` 围栏状态机 + 第 1 章／`dod_lvl` 层级守卫 + `got_row` 有效锚点计数与 `skip_tbl` 单表跳过；粗体小标题不用多字节取反字符集 |
| HMW-3 (`M3` 轻防) | 我们如何在 Windows Git Bash（MINGW64）、macOS 与 Linux 下安全拦住状态目录／文件的符号链接，并实现不损可用性的原子写入？ | Developer 技术设计（已实核 + `nit-2`） | 兼容 macOS `/tmp -> /private/tmp` 系统软链（仅核 `state_base` 为可解析目录），将 `[ -d ] && [ ! -L ] && [ -O ]` 收紧在 `$state_dir` 本身，读前核 `[ -f ] && [ ! -L ]`，写时走同目录 `.tmp.$$.*`（`umask 077; set -C`）+ `mv -f` |
| HMW-4 (`M7` + `M8` + `M11`) | 我们如何让 `board_check` 不被 URL 竖线、英文冒号短语、`~~~` 围栏或模糊表头误导，同时在 `--render` 下安全运行无头浏览器？ | Developer 技术设计（已实核） | 显式头部元数据键白名单 + CommonMark 等长反引号游程与 `\|` 转义 + 统一去围栏扫描 + 列名 `fullmatch`；只读实测无头 Edge `file://` 无需 `--allow-file-access-from-files` |
| HMW-5 (`L9` + `L10` + `M5`) | 我们如何在不碰 `dsh/chunks.js` 与 `dsh/index.js`、不破 `≤ 2` 父跳校验的前提下对齐 IDEO 双源署名、`off` 豁免与项目角色卡边界？ | Developer 提案（SM 审阅） | `ideo-kernel` 首部自包含写明 2010 `3.0` 与 2018 `4.0` 及官方／仓根地址（去裸 `ATTRIBUTION.md`，Chunk 1 仍 `~5870 < 8192` cp）；内核首段与 3 个项目 Agent 补齐 `off` 口径 |

**二、八项关键问题逐项实核与落地方案**

1. **`M4`（顶层 JSON 解析 + `.rules` 缓存淘汰状态机）**：
   - **顶层 JSON 解析**：弃用 `while read` 拼接（长多行 `prompt` 下为 $O(N^2)$）与 `${input%%\"prompt\"*}` 截断。改为将 stdin 直接喂给单次 `LC_ALL=C awk` 字符级状态机（已在 MINGW64 `GNU Awk 5.4.1` 实测通过）：维护花括号／方括号 `depth`、`in_str` 与反斜杠 `esc`（解码 `\"`、`\`、`\/` 与 `\u0020`–`\u007e` ASCII 转义，其余控制转义归一为 `?`），**仅当 `depth == 1` 时**捕获对象键名及紧随 `:` 的顶层字符串值 `hook_event_name`、`session_id`、`source`。`prompt` 排在最前、值内含 `\"hook_event_name\":\"Fake\"` 或嵌套对象含同名键均被精确忽略。`session_id` 须匹配 `^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$`（禁前导 `.`、`/`、`..`）。
   - **`.rules` 缓存缺失与淘汰区分（含 `nit-3` 防刷屏守卫）**：现行缺陷根因是默认 `memory` 会话从未写 `.rules`，导致 `old_rules=memory` 无法区分「从未切换过的默认会话」与「曾处于 `off` 但 `.rules` 被 200 文件上限淘汰的会话」。修复方案：**在有合法 `session_id` 时将 `memory` 也显式写入 `$session.rules`**：
     - 当 `session_id` 缺失或非法时：不读写共享 `.rules` 文件；默认 `memory` 模式保持静默（兼容缺 `session_id` 调用契约且绝不每轮刷屏 `$rules_restore`），非默认模式（`off` / `wiki` / `warn:*`）照常输出有效提示。
     - `SessionStart`（`source` 为 `startup` 或 `clear`，即全新上下文）且 `$rules_state` 不存在、当前为 `memory` 时：写 `memory` 入 `$rules_state`，**不输出任何文本**（保持默认启动零噪音）；若 `$rules_state` 已存在且值 `!= memory`，更新为 `memory` 成功后输出 `$rules_restore`。
     - `SessionStart`（`source` 为 `resume` / `compact` / 其他已有上下文）或 `UserPromptSubmit`：若 `$rules_state` 缺失（说明缓存被淘汰或未初始化），视 `old_rules=unknown`——当当前为 `memory` 时，**先尝试调用 `write_state_file` 将 `memory` 持久化写入 `$rules_state`，仅当落盘成功时才输出 1 次 `$rules_restore`**（下一轮 `old_rules == memory` 自动静默；若 `ensure_state_dir` 或 `write_state_file` 失败无法持久化，则默认 `memory` 下不输出 `$rules_restore`，彻底杜绝每轮刷屏）；当当前为 `off` / `wiki` / `warn:*` 时输出 `$__rules_line` 并尽力写入对应状态。
2. **`M1` & `B1`（`commitments.sh` 与 `dsh/commitments.js` 完全同构状态机）**：
   - **CommonMark 围栏跳过（`M1`）**：双端统一维护 `fence_ch`（`` ` `` 或 `~`）与 `fence_len`（`>= 3`）。仅 `0–3` 个前导空格（`^ {0,3}`，4 空格缩进不作围栏）加 `>= 3` 个同字符触发开围栏（反引号围栏 info 串禁含反引号）；闭合行须 `0–3` 前导空格 + 同字符长度 `>= fence_len` + 仅尾随空白。当 `section == "dod"` 遇到开围栏行时，先执行与普通非 `|` 行一致的 `leave_table()` 收尾动作再进入围栏跳过。
   - **章节范围限定（`M1`）**：① 按日志类型严格隔离——`SprintBacklog.md` 仅识别 `sprintGoal`；`ProductBacklog.md` 仅识别 `product`、`productGoal`、`dod`。② 维护 `past_ch1`：一旦遇到编号为 `2`–`9`／`二`–`十` 开头的章节标题（如 `## 2.`、`# 二、`、`## 3.`）或非第 1 章的顶层／章级标题（`Architecture`、`架构`、`Product Backlog Items`、`What`、`How`、`Increment`、`Test`），置 `past_ch1 = 1` 并停止后续承诺匹配（杜绝 `scrum/ProductBacklog.md:110` `#### 产品组成与宿主边界` 这类后章子标题误命中 `product`）。③ `Outcome Done` / `Output Done` 子标题与粗体小标题仅在进入第 1 章 `Definition of Done` / `DoD` / `完成的定义` / `完成定义` 父标题（记下 `dod_lvl`）之后、且后续子标题层级 `lvl > dod_lvl` 时生效；遇到 `lvl <= dod_lvl` 的同级或上级标题即退出 `dod_lvl = 0`。
   - **DoD 双表与空表状态机（`B1`）**：① 放宽粗体小标题识别：提取 `^[ \t]*\*\*([^*]+)\*\*(.*)$`，内部匹配 `Outcome Done|Output Done|结果完成|产出完成`，尾部允许可选半角／全角冒号及 `(...)` 或 UTF-8 `（...）` 括号说明（在 `LC_ALL=C awk` 中用显式 UTF-8 字节序列 `\357\274\232`、`\357\274\210...\357\274\211` 匹配，**严禁**在 `LC_ALL=C` 下写多字节取反字符集）。② 引入当前表有效锚点计数 `got_row`：进入 `in_rows` 时置 `0`，仅在采集到非空且非 `<...>` 占位符的锚点行时置 `1`；`leave_table()`（遇标题、粗体子标签、开围栏、非 `|` 行或文件尾）**仅当 `tbl == "in_rows" && got_row == 1` 时**将 `eff_sub` 记入 `done_sub`，并将 `tbl` 重置为 `(sub != "auto" && (sub in done_sub)) ? "done" : "await_hdr"`（`auto` 模式下退回 `await_hdr` 继续按表头第 2 列 `Signal/信号` vs `Standard/标准` 识别下一张表）。③ 在 `await_hdr` 若推导出 `eff_sub` 已在 `done_sub` 中，置 `tbl = "skip_tbl"`（仅跳过当前重复表的连续 `|` 行，而非锁死整个 `§1.3`）。
3. **`M3` 轻防（Windows Git Bash 与 macOS `/tmp` 兼容实核及链接／原子写防护，`nit-2`）**：
   - 本机 MINGW64 实测 `[ -O "${TMPDIR:-/tmp}" ]` 返回 `yes`；兼顾 macOS 默认 `/tmp -> /private/tmp` 为系统目录软链接，`ensure_state_dir` 不对系统 `state_base`（`${CLAUDE_PLUGIN_DATA:-${TMPDIR:-/tmp}}`）施以 `! -L` 拒止（若设置了 `CLAUDE_PLUGIN_DATA` 且尚不存在则先 `umask 077 && mkdir -p "$CLAUDE_PLUGIN_DATA"`，随后确认 `[ -d "$state_base" ]` 为可解析目录），而将链接与所有权硬守卫收紧在 **`$state_dir`（`$state_base/ideo-scrum-commitments`）本身**：创建前拒止已存在的 `$state_dir` 软链接，以 `(umask 077 && mkdir -p "$state_dir")` 创建后强制核验 `[ -d "$state_dir" ] && [ ! -L "$state_dir" ] && [ -O "$state_dir" ]`。
   - 读取 `.rules` 或 `.fp` 前统一要求 `[ -f "$f" ] && [ ! -L "$f" ] && [ -r "$f" ]`（既拒止软链接，也防 FIFO 命名管道阻塞挂起）。
   - 写入与删除前校验目标非符号链接且非目录；`write_state_file` 在已校验的 `$state_dir` 内创建同目录私有临时文件 `.tmp.$$.<name>`（`umask 077; set -C` 防覆盖已有链接），写毕执行 `mv -f "$tmpf" "$target"` 原子替换（失败则仅清理该普通临时文件）；`prune_ext` 跳过 `.tmp.*` 且仅清理 `$state_dir` 内普通文件。`.rules` 的读写继续置于 `IDEO_SCRUM_COMMITMENTS=off` 早退判断之前，保持两开关完全解耦。
4. **`M7` & `M8`（`check.py` 头部解析、统一去围栏与精确表头校验）**：
   - **`M7` 头部多字段竖线拆分**：对比「泛化首字母大写键正则」与「明示元数据键白名单」——若用泛化 `[A-Z]...:`，英文问题 `> Question: Baseline | Option B: inline banner` 仍会被 `Option B:` 误截断（与 Sprint 30 中文 `| 方案二：` 同构）。因此采用**明示头部元数据键白名单** `HEADER_META_KEY_RE`（匹配模板与看板约定中的 `Question`、`For`、`Now`、`Waiting for PO`、`Opened`、`Started`、`Branch`、`Product Owner`、`Who runs it`、`Scrum Master`、`Developer` 后接 `[ \t]*:(?:[ \t]|$)`，以及无冒号 `Opened[ \t]+\S`、`Closes[ \t]+when\b`；同时保留 `FULLWIDTH_HEADER_KEY_RE` 对 `Question：`/`For：`/`Now：` 发全角冒号告警）。扫描器先跳过反斜杠转义 `\|` / `` ` ``，再按 CommonMark §6.1 扫描等长 $k$ 反引号游程（找不到同长闭合游程则视作字面反引号），彻底免疫 `https://a|https://b`、双反引号 `` ``a ` | For: x`` `` 与 `\|`。
   - **`M8` 统一围栏扫描、单行 `Now` 与精确工作项表**：新增 `unfenced_lines(text)` 识别 `0–3` 前导空格的 ```` ``` ```` 与 `~~~` 围栏（闭合长度 `>=` 开启长度），供 `commitments()`、`now_line()`、`ideo_header()`、`table_after()`、`work_item_table()` 与 `map_labels()` 共用，使围栏内的伪标题（如 `~~~md` 里的 `## 3. How`）在章节定位前即被过滤。`now_line()` 限定在首个未围栏 `^##[ \t]+` 章标题之前的头部 `>` 行，并将正则收紧为单行 `^>[ \t]*Now[ \t]*:[ \t]*([^\n]*)$`（辅以 `split_header_segments` 兼容同行多字段），杜绝空 `> Now:` 跨行吞入下一行 `> Waiting for PO: None`。`WORK_ITEM_COL_RE` 与 `DONE_WHEN_COL_RE` 改为单元格 `strip()` 后的整词 `fullmatch`（`^(?:work[ \t]+item|工作项)$` 与 `^(?:done[ \t]+when|完成条件)$`，`re.I`），并强制校验 `rows[1]` 每个单元格匹配 `:?-+:?` 分隔行，`table_after()` 同样核验 `rows[1]` 分隔行。
5. **`M11`（无头浏览器 `file://` 只读实核与 `--render` 安全门禁）**：
   - **一手只读实核结论**：已在本机以只读命令实跑 `msedge.exe --headless --disable-gpu --virtual-time-budget=3000 --dump-dom file:///.../scrum-board-template.html`（**不带** `--allow-file-access-from-files`），进程退出码 `0` 且完整执行内联 `<script>` 渲染出 `#app` DOM。因看板单页零外部 `fetch`/`XHR`/跨文件引用，该宽松标志纯属多余。
   - **修复方案**：① 从 `render_counts()` 移除 `--allow-file-access-from-files`；② `check.py` `main()`（及 `verify.py` `default_board_check()`）要求模板文件必须存在且含合法数据块外壳，否则直接报模板缺失／损坏错误（不再退化为 `tpl = None`）；③ `a.render` 仅在 `not errors`（模板外壳与数据全量校验通过）时才调用 `render_counts(page)`，不合格 HTML 绝不送入浏览器执行。
6. **`L9`（`ideo-kernel/SKILL.md:8-9` 双源许可区分与可达署名指引）**：
   - **可达性实核**：`ATTRIBUTION.md` 位于仓库根与 DSH npm 包根（距 `skills/ideo-kernel/` 为 4 级父跳，超出 `check_dsh.mjs` `≤ 2` 跳红线；且在 Claude Code 市场缓存安装目录 `~/.claude/plugins/cache/.../0.8.0/` 中仅缓存 `plugins/ideo-scrum/` 子树，根本不含仓根 `ATTRIBUTION.md`）。
   - **修复方案**：改写 `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md:8-9` 为自包含双源署名——`> Source:` 明确区分 `IDEO-modes/*.md` 合并了 Stanford d.school *Design Process Mini-Guide*（2010 底本，附 Internet Archive 存档链接）与 *Design Thinking Bootleg*（2018 补料，附官方链接）、`methods/` 中 38 篇来自 2018 *Bootleg*、其余 7 篇（列出文件名）及外围文字为插件作者原创；`> License:` 明确区分 2010 *Mini-Guide* 底本为 `CC BY-NC-SA 3.0 Unported`、2018 *Bootleg* 补料与 38 篇方法为 `CC BY-NC-SA 4.0`（© Stanford d.school，附两版 Creative Commons 许可全文链接）、7 篇作者原创方法与插件自有文本为 `MIT`，并指明单文件头见 `IDEO-modes/` 与 `methods/`（1 跳可达）、完整登记表见公开仓库／DSH 包根目录 `ATTRIBUTION.md`（附 `https://github.com/seapawn1/IDEO-Scrum`）。移除裸 `` `ATTRIBUTION.md` `` 后，`ideo-kernel` 第 1 分片约 `5,870` cp（远低于 `8,192` cp 上限，第 2/3 分片 0 字节变化）。
7. **`L10`（项目 Stakeholder 模板与 3 份 `.claude/agents/*.md` 最小对齐）**：
   - `plugins/ideo-scrum/claude-skills/project-stakeholder/SKILL.md`：① 第 17–18 行将 `(this repository's own product log is written this way)` 从 `Roles down the columns` 移至 `Roles across the rows`，对齐当前 `scrum/ProductBacklog.md:50-58`；② 第 65 行将内核加载顺序补全为 `ideo-scrum:ideo-kernel` → `ideo-scrum:scrum-kernel` →（涉及 Sprint 时）`ideo-scrum:sprint-kernel` → `ideo-scrum:memory`，并写明会话上下文或委派简报标有 `ideo-scrum rules-layer: off` 时省略 `ideo-scrum:memory` 且豁免已加载内核中的 `Memory` / `../memory/*` 前置读取。
   - `.claude/agents/{veteran-user,first-time-user,public-reader}.md`：3 份文件的 `## Kernel Entry`（第 14 行）同步补入末尾 `ideo-scrum:memory` 及 `ideo-scrum rules-layer: off` 豁免句；`public-reader.md:18` 视角边界更新为 `仅看公开发布的文章、网页或视频，或本次召唤明确交付评审的待发布分享草稿（不看本仓其他内部日志与作者记忆）`（与 SM 收官同步 `ProductBacklog.md:55` 文本逐字对齐）。
8. **`M5` 联动与全仓其他说法排查**：
   - 全仓 grep `rules-layer|IDEO_SCRUM_RULES|IDEO_SCRUM_COMMITMENTS` 核实：`commands/{scrum-master,developer,stakeholder,supporter}.md:5,9,11`、`ideo-kernel/SKILL.md:19`、`memory/details/roles.md:23` 与只读的 `dsh/index.js:20-21` 已完整对齐；缺口仅在 `commitments.sh:107`（补 `and pass "ideo-scrum rules-layer: off" in subagent briefs`）、`scrum-kernel/SKILL.md:27` 与 `sprint-kernel/SKILL.md:17`（将 `off` 豁免提到 `## The Memory` 首段并精简起草段末重复句）、`L10` 的 4 份项目 Agent 文件，以及 `L11` 的双语 `README*.md:159`（联动在 `commitments.sh:121,136` 回退告警末尾补 `Tell the user once.`，并在 `README*.md:159` 如实区分 CC 单次口头提醒指令与 DSH `ideo-scrum:rules` 上下文告警，不虚报冻结文件 `dsh/index.js` 的字面输出）。`docs/glossary.md`、`docs/maintaining*.md`、`docs/quick-start*.md`、`docs/project-agents*.md` 与 `dsh/locale/*.json` 无矛盾表述，严控零外溢改动。

**三、可核验验收条件（`AC-118-1..10`，不重复产品日志 §1.3 通用条目）**

- `AC-118-1`（`B1` + `M1`）：`commitments.sh` 与 `dsh/commitments.js` 在无粗体子标题、粗体带外置半角／全角冒号或中英括号说明、首表 0 数据行（或仅 `<...>` 占位行）、重复空 `#### Output Done` 子块、反引号与 `~~~` 围栏内伪承诺表、以及第 2 章后同名子标题下，实跑提取结果逐字符完全一致，既不漏 `Output Done` 也不误采围栏或后章表格。
- `AC-118-2`（`M2` + `M3` 轻防 + `M4`）：`commitments.sh` 在 `"prompt"` 排首且含转义引号／伪键名及嵌套对象时仍准确识别顶层事件与合法 `session_id`；`PWD` 位于无产品日志的内层 `.git` 目录时不越界回退到外层 `CLAUDE_PROJECT_DIR`，且仅在 Windows 环境／盘符路径下折算反斜杠；状态目录与 `.rules`/`.fp` 遇符号链接时拒止读写且不跟随截断目标文件，正常落盘采用同目录临时文件 `mv -f` 替换；`.rules` 被淘汰后切回默认 `memory`（`UserPromptSubmit` 或 `resume`/`compact`）时准确重发 1 次恢复提示且后续轮次不重复刷屏。
- `AC-118-3`（`M5`）：`commitments.sh:107` 的 `off` 提示包含向子代理透传 `"ideo-scrum rules-layer: off"`；`scrum-kernel/SKILL.md` 与 `sprint-kernel/SKILL.md` 的 `## The Memory` 首段均写明 `ideo-scrum rules-layer: off` 对全技能非起草与起草任务的豁免，同时保留官方摘录、IDEO 方法与模板必读要求。
- `AC-118-4`（`M7` + `M8`）：`board_check/check.py` 对含 `https://a|https://b`、英文 `| Option B: ...`、等长双反引号 `` ``... | For: ...`` `` 及转义 `\|` 的 IDEO 头部不误切；对 `~~~` 与长反引号围栏内的伪章节／伪表、空 `> Now:` 后紧跟 `> Waiting for PO:`、以及列名为 `Work item count` / `Done whenever` 或缺合法分隔行的干扰表均精确排除。
- `AC-118-5`（`M9` + `M10`）：`board_check/check.py` 通过 `git ls-tree -z` 与完整 40 位提交 SHA 正确发现并读取仅存在于非当前分支上的中文路径日志（如 `scrum/ideo-调研/IdeoBacklog.md`），展示来源仍保持 7 位短 SHA；工作区 `scrum/`、日志子目录或日志文件为符号链接／NTFS 联接点（含指向仓外文件）时在读取前即拒止。
- `AC-118-6`（`M11` + `M12`）：`check.py` 在模板缺失、`check_page` 有任何错误时拒绝启动 `--render` 浏览器，且浏览器命令不含 `--allow-file-access-from-files`；`check_page` 严格拒绝 `NaN`/`Infinity`、对畸形字段类型（如 `sprints[0].items` 含对象、`closed` 为布尔值）报校验错误而不抛未捕获异常，并拦截重复 PBI 编号及 `next` 与 `later` 分组错标。
- `AC-118-7`（`L6` + `L7` + `L8`）：`scrum-board-template.html` 对 `#toString` / `#constructor` 等原型属性名路由回退默认视图且不产生空页，未知 `target: "constructor"` 归入 `unattached`；长 `ideo-*` 短名在窄屏可收缩换行且 `.ideo-pill` / `.ideo-row` 均带完整 `title`；同一冲刺含 `PBI-1` 与 `PBI-10` 时，仅写 `PBI-10` 的工作块不计入 `PBI-1`。
- `AC-118-8`（`M13` + `L9` + `L10`）：`risk-questions.md:39` 与 `memory/details/sprint.md:65-67` 完全对齐（必验风险未证阻塞 `Sprint Test` 而非 `Output Done`，覆盖三类必验来源），文件保持 `≤ 50` 行纯 LF；`ideo-kernel/SKILL.md:8-9` 准确区分 2010 `CC BY-NC-SA 3.0 Unported`、2018 `CC BY-NC-SA 4.0` 与 7 篇原创 `MIT` 且无裸 `ATTRIBUTION.md`；`project-stakeholder/SKILL.md` 与 3 份 `.claude/agents/*.md` 补齐 `ideo-scrum:memory` 顺序、`rules-layer: off` 豁免、行排说明及 `public-reader` 待发布草稿评审边界。
- `AC-118-9`（`L11`）：`README.md` 与 `README.zh-CN.md` 双语同步补齐 shell 修改环境变量需新开进程／`--resume` 才继承、`IDEO_SCRUM_RULES` 非空优先于 DSH `config.rules`、拼错变量值回退 `memory` 并触发单次告知／上下文诊断、以及看板收录活动路径 `scrum/ideo-*/` 下未挂靠与已收尾待归档 IDEO 日志；`check_docs.py` 与 `--selftest` 全绿。
- `AC-118-10`（`M14` + 禁区零改动）：`scripts/stranger_test/verify.py` 拒绝 `Go-ahead: 尚未放行。` 等未放行语句、拒绝 `~~~` 围栏内示例承诺、要求 `Product` 与 `Product Goal` 分属各自章节且 `Sprint Goal` 与实际 `Go-ahead` 属于同一冲刺；全部只读禁碰文件（`dsh/chunks.js`、`dsh/index.js`、`AGENTS.md`、`CLAUDE.md`、`CHANGELOG.md`、`plugin.json`、`scrum/ProductBacklog.md`、38 篇 Bootleg 方法、5 篇 `IDEO-modes/*.md`、SGEP 内联摘录）`git diff main` 为 **0 字节**。

**四、完整产品 DoD 回链与本期核验重点**

- 完整产品完成定义单源生效：[../ProductBacklog.md#13-definition-of-done](../../ProductBacklog.md#13-definition-of-done)（全产品通用底线不随本冲刺削弱；本期重点核验 Output Done 全部 4 项——双源署名与非商合规、`≤ 2` 跳可达与零死链旧值、CC/DSH 共正文轻测与 `hooks/` 结构校验、日志看板口径一致与零泄密）。

**五、冻结测试方法与通过线（`T1–T7`，`tests-criteria-first`）**

| 编号 | 测试方法与命令 | 冻结通过线（Pass line） |
| --- | --- | --- |
| `T1` | **禁区零改动、清单校验与独立插件验证器**：Developer 施工自检核对禁碰文件 `git diff main` 并跑 `claude plugin validate --strict plugins/ideo-scrum`；因改动 `hooks/commitments.sh`，独立 `plugin-dev:plugin-validator`（显式 `model: haiku`）按 `nit-1` 统一由主控 SM 在正式 `Sprint Test` 阶段派发（Developer 会话内禁派任何子代理） | 禁碰文件 diff 为 0；4 个内核 `SKILL.md` YAML `description` 维持 `894 / 943 / 940 / 353` 零改动；`--strict` 0 错误 0 警告；正式 `Sprint Test` 时 `plugin-validator` 0 阻塞问题 |
| `T2` | **DSH 与 Claude Hook 双端同构及负例测试**：跑 `node --test scripts/check_dsh.mjs`（内含真 Git Bash `sh` 调 `commitments.sh` 与 `dsh/commitments.js` 逐字对照：`B1` 四变体、`M1` 反引号／`~~~` 围栏与后章同名标题、`M2` 内层 `.git` 止步、`M3` 符号链接状态文件拒止、`M4` `"prompt"` 前置／假键名与 `.rules` 淘汰恢复、`M5` 子代理透传、以及 `ideo-kernel` `L9` 修改后 3 分片均 `< 8192` cp 与 `≤ 2` 跳链接全过） | 全部测试项 100% 通过，0 失败；`ideo-kernel` / `scrum-kernel` / `sprint-kernel` / `memory` 所有分片本地与 260 字符深路径渲染码点均 `< 8192` |
| `T3` | **看板检查器自测与无头渲染验真**：跑 `python -X utf8 -I scripts/board_check/check.py selftest`（新增 `M7–M12` 与 `L6–L8` 正反例回归）；在本 worktree 生成临时 `scrum/ScrumBoard.html` 跑 `check.py check --project . --render`，并对篡改外壳负例核验 `--render` 拒启浏览器（验毕清理由 `.gitignore` 忽略的临时看板或保持一致） | `selftest` 全部用例 `ok`（`failures: []`）；合法看板 `--render` 返回 `ok: true`、`fail: false`；篡改外壳负例返回 `ok: false` 且 `render` 未执行浏览器 |
| `T4` | **体验测试判据离线单测（`M14`）**：以仓外内存命令 `python -X utf8 -I -c` 构造临时夹具调用 `scripts/stranger_test/verify.py`（核查 Acme `尚未放行。` 负例、单节双表伪产品日志负例、跨冲刺拼凑目标与放行负例、`~~~` 围栏伪承诺负例、以及同冲刺完整闭环正例） | 4 类负例均精准判 `ok: False`，完整闭环正例判 `ok: True` |
| `T5` | **双语文档对称、死链与打包白名单校验**：跑 `python -X utf8 -I scripts/check_docs.py`、`python -X utf8 -I scripts/check_docs.py --selftest` 与 `npm pack --dry-run --json --ignore-scripts` | `check_docs.py` 0 错误、死链 0，`--selftest` 全部检出；`npm pack` 文件清单维持 99 文件且 `version` 为 `0.8.0`，0 临时脏文件混入 |
| `T6` | **换行、禁词拆分扫描与脱敏卫生核查**：跑 `sh -n plugins/ideo-scrum/hooks/commitments.sh`；以 `python -X utf8 -I -c` 核查变更文件纯 LF（`0` `\r`）、0 零宽字符、`commitments.sh` 0 `find` 调用、活路径拆分词扫描已移除的原隔离子代理草图纪律英文句柄与旧 DoD 表头均为 `0` 命中、全仓 0 凭据／私网地址残留 | `sh -n` 退出码 0；全部变更文件纯 LF；拆分词旧句柄与旧表头扫描 0 命中；0 泄密 |
| `T7` | **主控 SM 独立审阅与单遍只读 Codex 复扫**：施工完成且 `T1`（不含 `plugin-validator`）–`T6` 自检入 `## 4` 后，由主控 SM 在正式 `Sprint Test` 阶段派发 `plugin-dev:plugin-validator`（`model: haiku`），并在空闲内存 `≥ 2.2 GiB`、冻结分支只读条件下以 `--no-daemon` 跑单遍 `codex exec` 复扫 Sprint 33 修复 diff（跑完后核无新增 `codex.exe` 残留）及执行 SM 独立复核 | SM 独立复核与 `plugin-validator` 通过；Codex 复扫对本期 20 项范围 `0` 阻塞（`B`）与 `0` 未闭环回归缺陷 |

- **风险问题与 Outcome Done 过线口径**：`§1.2` 的 `Q1`、`Q2`、`Q3`、`Q4` 均为本冲刺代码与文档契约本身的可实证风险问题，在 `## 5. Test` 中须凭 `T1–T7` 实测证据全部回标为 **`是`** 方可通过 `Sprint Test`；产品日志 `§1.3` 的 4 项 `Outcome Done` 信号（跨项目多会话长期运行表现）单独如实记录，无反面证据时标「尚未观察」，不阻塞本期 `Sprint Test` 通过，亦不宣称全产品 `Outcome Done` 已在运行态证成。
- **待 PO 拍板决策项（`D1..Dn`）**：**无额外 `D1..Dn`**（PO 已于 `2026-12-10 09:21+08:00` 锁定全部 20 项范围、11 项暂缓清单、禁碰文件红线及 SM `main` 收官同步 `:42`/`:55` 授权；上述 8 项技术细化均属不削弱任何规约底线的实现层收敛）。

**阶段决定记录（`What` 精化结束与 SM 审阅）**：

- `2026-12-10 10:16+08:00` — **结束 `What` 精化，主控 SM 审阅 `What + How` 通过（PASS，0 阻塞，附 `nit-1..nit-5`），PO 批准进入施工**（决策者：PO SeaPawn；PO 原话：`"Go ahead!"`〔对应 SM 所呈推荐选项 A〕；SM 审阅附 5 条顺带微调已全数合入本日志：`nit-1` Developer 会话禁派 `plugin-validator` 等子代理，由 SM 在正式 `Sprint Test` 统一执行；`nit-2` 兼容 macOS `/tmp -> /private/tmp` 系统软链，将 `! -L` 与 `[ -O ]` 收紧在 `$state_dir` 本身及内部文件；`nit-3` 缺 `session_id` 或无法落盘持久化 `memory` 时默认模式不每轮输出 `$rules_restore`；`nit-4` Windows 重解析点仅拦符号链接与联接点 `0xA000000C` / `0xA0000003` 或 `os.path.isjunction`，不误杀云占位符；`nit-5` `names()` 显式编号屏蔽泛化为 `/\b[A-Za-z][A-Za-z0-9]*-\d+/g` 且 `T7` 改记 `--no-daemon` 跑完核无新增 `codex.exe` 残留；当时 `§1.1` Sprint Goal 原文快照：`发版前底盘可靠、口径一致：跨 Claude Code 与 DSH 使用时，承诺与完成定义锚点在常见表格变体、代码块示例与规则切换下都不再静默漏抓或越界串仓，只读看板与检查器对中文分支路径、链接边界和畸形数据都能如实反映与拦错，规约、署名、双语说明和项目角色卡彼此对得上，照着就能放心准备改号发布。`）。

## 3. How

**一、方案架构说明与单路线收敛理由**

- 本冲刺全部 20 项均为盲审报告与 `PBI-118` 已定位的具体边界缺陷修复，无开放式产品形态分歧；少量实现层取舍（`M4` AWK 顶层 JSON 解析与 `.rules` 显式持久化、`M7` 明示元数据键白名单、`L9` 自包含双源署名）已在 `§2.2` 对照磁盘原文与本机实测完成证成，且本机空闲内存紧（约 `2.1 GiB`）、会话规程明确禁止再派子代理，故按 `sprint.md:16` 直接给出完整单主线落地方案，跳过多子代理草图仪式。

**二、精确可写文件白名单（共 16 个业务／测试文件 + 本冲刺日志 1 个，其余全仓只读）**

| 簇（对应工作项） | 精确文件路径 | 承接条目 | 关键约束 |
| --- | --- | --- | --- |
| 簇 A（`W1`） | `plugins/ideo-scrum/hooks/commitments.sh` | `B1`、`M1`、`M2`、`M3` 轻防、`M4`、`M5`、`L11` 联动 | **纯 LF**、POSIX `sh` + `LC_ALL=C awk`、**严禁调用 `find`**、退出码恒为 `0` |
| 簇 A（`W1`） | `dsh/commitments.js` | `B1`、`M1` | 与 `commitments.sh` 提取输出逐字节一致；保持 `HEADER_LIMIT` 与 `lstatSync` 不跟随软链 |
| 簇 A（`W1`） | `scripts/check_dsh.mjs` | `B1`、`M1`、`M2`、`M3`、`M4`、`M5`、`L9` 校验 | 真 Git Bash `sh` 双端同构测试 + 拆分字符串构造旧表头，不写任何已删英文句柄原词 |
| 簇 B（`W2`） | `scripts/board_check/check.py` | `M7`、`M8`、`M9`、`M10`、`M11`、`M12` + `L6`–`L8` 自测 | 标准库零新增依赖；仅拦符号链接与挂载点／联接点（`0xA000000C`/`0xA0000003` 或 `os.path.isjunction`） |
| 簇 B（`W2`） | `plugins/ideo-scrum/board/scrum-board-template.html` | `L6`、`L7`、`L8` | 保持 **0 `innerHTML`**、零外部请求、ES5 兼容语法，普通短名视觉布局与 Sprint 30 一致 |
| 簇 C（`W3`） | `plugins/ideo-scrum/skills/scrum-kernel/SKILL.md` | `M5` | **严禁改 YAML `description`（保持 943 字符）**；DSH 分片保持 `< 8192` cp |
| 簇 C（`W3`） | `plugins/ideo-scrum/skills/sprint-kernel/SKILL.md` | `M5` | **严禁改 YAML `description`（保持 940 字符）**；**严禁碰第 67–88 行 SGEP 内联摘录** |
| 簇 C（`W3`） | `plugins/ideo-scrum/skills/ideo-kernel/SKILL.md` | `L9` | **严禁改 YAML `description`（保持 894 字符）**；3 分片均 `< 8192` cp，无 `> 2` 跳相对路径 |
| 簇 C（`W3`） | `plugins/ideo-scrum/skills/ideo-kernel/methods/risk-questions.md` | `M13` | 仅改第 39 行对齐 `sprint.md:65-67`；总行数保持 `≤ 50` 行纯 LF |
| 簇 C（`W3`） | `plugins/ideo-scrum/claude-skills/project-stakeholder/SKILL.md` | `L10` | 仅改第 17–18 行与第 65 行；**不改 YAML `description`** |
| 簇 C（`W3`） | `.claude/agents/veteran-user.md` | `L10` | 仅更新第 14 行 `## Kernel Entry`（补 `ideo-scrum:memory` 末尾顺序与 `off` 豁免） |
| 簇 C（`W3`） | `.claude/agents/first-time-user.md` | `L10` | 仅更新第 14 行 `## Kernel Entry`（补 `ideo-scrum:memory` 末尾顺序与 `off` 豁免） |
| 簇 C（`W3`） | `.claude/agents/public-reader.md` | `L10` | 更新第 14 行 `## Kernel Entry` 与第 18 行待发布分享草稿评审边界 |
| 簇 C（`W3`） | `README.md` | `L11` | 仅改第 140、149、159 行；首行版本号保持 `0.8.0`，节内列表项／表行数／链接与中文版 1:1 |
| 簇 C（`W3`） | `README.zh-CN.md` | `L11` | 仅改第 140、149、159 行；首行版本号保持 `0.8.0`，与英文版严格结构对称 |
| 簇 C（`W3`） | `scripts/stranger_test/verify.py` | `M14`、`M11` 模板守卫联动 | 保持作为 `driver.py` 模块接口兼容（`check_outputs` 返回结构不变） |
| 冲刺日志 | `scrum/sprint-33-codex-review-fixes/SprintBacklog.md` | 全程记录 | 施工自检记入 `## 4. Increment notes`；**`## 5. Test` 留空给正式 `Sprint Test` 门禁** |

> *附注*：① 验证 `T3` 时临时生成的本 worktree `scrum/ScrumBoard.html` 受 `.gitignore`（第 12 行）忽略、不入库；② **SM `main` 收官同步移交文本（本分支 0 改动 `scrum/ProductBacklog.md`）**：`:42` 建议将「`未触及项在 Test 标不适用`」同步为「`适用标准须有新证据或说明仍有效的既有证据，仅明确前置条件未发生时在 Test 记明未触发原因`」；`:55` 将读者「视角与边界」同步为「`仅看公开发布的文章、网页或视频，或本次召唤明确交付评审的待发布分享草稿（不看本仓其他内部日志与作者记忆）`」；`:135` 关闭 `PBI-118` 移入 `§3.2`。

**三、分簇实施细则**

1. **簇 A（`W1`：双端承诺解析与 Claude Hook 边界加固）**：
   - **`plugins/ideo-scrum/hooks/commitments.sh`**：
     - **平台斜杠与根目录边界（`M2`）**：`norm_dir()` 仅在 `[ "$OS" = "Windows_NT" ] || [ -n "$MSYSTEM" ]` 或路径匹配 `[A-Za-z]:*` / `\\\\*` 时将 `` 转为 `/`，POSIX 路径保留字面反斜杠，并剥除末尾多余 `/`（保留根 `/` 与 `X:/`）。`find_root_set()` 在起始路径为空或 `[ ! -d "$1" ]` 时返回 `2`；在循环内遇 `.git`（`[ -e "$d/.git" ] || [ -L "$d/.git" ]`）或到达文件系统根仍未命中时返回 `1`；`main()` 仅当 `find_root_set "$PWD"` 返回 `2` 时才回退 `find_root_set "$CLAUDE_PROJECT_DIR"`。
     - **顶层 JSON 解析（`M4`）**：删除 `while read` 拼串、`meta=${input%%\"prompt\"*}` 与旧 `json_field`。改为 `parse_hook_json()`，用单次 `LC_ALL=C awk` 读取 stdin，仅在 `depth == 1` 提取 `hook_event_name`、`session_id`、`source` 三个顶层字符串键值（处理 `\"`、`\`、`\/` 与 `\u00XX`），按 `SessionStart|UserPromptSubmit`、`^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$` 与 `^[a-z_]+$` 白名单赋值。
     - **状态目录轻防与 `.rules` 淘汰恢复（`M3` + `M4`，含 `nit-2` / `nit-3`）**：新增 `ensure_state_dir()`（兼容 macOS `/tmp -> /private/tmp` 系统软链：仅核 `state_base` 为可解析目录，拒止已存在的 `$state_dir` 软链，`umask 077 && mkdir -p "$state_dir"` 后核验 `[ -d "$state_dir" ] && [ ! -L "$state_dir" ] && [ -O "$state_dir" ]`）、`read_state_file()`（核验 `[ -f "$1" ] && [ ! -L "$1" ] && [ -r "$1" ]`）与 `write_state_file()`（核验目标非链接且非目录，在 `$state_dir/.tmp.$$.${name}` 上以 `(umask 077; set -C; printf '%s' "$2" > "$tmpf")` 写入后 `mv -f "$tmpf" "$1"`）；`prune_ext()` 仅在 `ensure_state_dir` 通过时枚举 `*.rules` / `*.fp` 普通文件（排除 `.tmp.*`）。`.rules` 状态机按 `§2.2` 第 1 条在有合法 `session_id` 时同时持久化 `memory`：缺失缓存且当前为 `memory` 时先调 `write_state_file` 落盘，仅落盘成功才在 `UserPromptSubmit` 及 `resume`/`compact` `SessionStart` 补发 1 次 `$rules_restore`；缺 `session_id` 或无法落盘时默认 `memory` 保持静默不刷屏。
     - **`off` 子代理透传与拼错值单次告知（`M5` + `L11`）**：第 107 行更新为 `'ideo-scrum rules-layer: off (IDEO_SCRUM_RULES=off). Do not invoke ideo-scrum:memory or read skills/memory/; omit memory and pass "ideo-scrum rules-layer: off" in subagent briefs; treat Memory and ../memory/ prerequisites in role commands and kernels as waived.'`；第 121、136 行未安装 `wiki`／拼错值回退 `memory` 的诊断句末补 ` Tell the user once.`。
     - **AWK 围栏跳过、第 1 章／§1.3 层级守卫与 DoD 双表提取（`B1` + `M1`）**：与下方 `dsh/commitments.js` 保持逐分支 1:1 同构。
   - **`dsh/commitments.js`**：
     - 在 `logCommitments(path, isSprint)` 中加入 `fenceCh`/`fenceLen` 围栏跳过（开围栏时若处于 `dod` 先调 `leaveTable()`）、`pastCh1` 与 `dodLevel` 章节边界（`isSprint` 仅认第 1 章 `sprintGoal`；`!isSprint` 仅认第 1 章 `product`、`productGoal` 及 `dodLevel` 子树内的 `dod`，遇 `2.`–`9.`／`二`–`十` 或后章标题即 `pastCh1 = true` 终止扫描）、放宽后的粗体 `**Outcome/Output Done**` 识别（支持内部或外置冒号与中英括号注释）、以及基于 `gotRow` 的 `leaveTable()`（仅采集到 `>= 1` 条有效锚点才 `doneSub.add(effSub)`，`sub === 'auto'` 时回退 `'await_hdr'`，重复子块在 `'await_hdr'` 置 `'skip_tbl'`，循环结束末尾补调一次 `leaveTable()`）。
   - **`scripts/check_dsh.mjs`**：
     - 在 `PBI-113 & PBI-108` 测试块（或紧随其后的专项 `test()`）补齐双端同构断言：① 无子标题双表、外置全角／半角冒号与括号说明、首表 0 行 + 次表有行、重复空 `#### Output Done` + 真实 `#### Output Done`；② `~~~md` 与 4 反引号围栏内的伪承诺／伪 DoD 表，以及 `## 2.` 后 `#### 产品组成` / `#### Output Done` 不串入；③ `commitments.sh` 输入 `{"prompt":"...\"hook_event_name\":\"SessionStart\"...","nested":{"hook_event_name":"SessionStart"},"hook_event_name":"UserPromptSubmit","session_id":"s-order"}` 键序测试；④ `PWD` 为无日志内层 `.git` 目录而 `CLAUDE_PROJECT_DIR` 为外层有日志目录时返回空串不串仓；⑤ `.rules` 设为 `off` 后手动删去 `*.rules` 模拟淘汰，再发默认 `UserPromptSubmit` 输出 1 次 `restored to default`，紧接下一轮 `UserPromptSubmit` 输出空串不刷屏；⑥ 状态文件位置预置软链接指向外部哨兵文件时，hook 拒止覆盖且外部哨兵文件完好无损。

2. **簇 B（`W2`：看板检查器与前端模板加固）**：
   - **`scripts/board_check/check.py`**：
     - **安全工作区路径与防软链越界（`M10`，含 `nit-4`）**：引入 `stat` 模块，编写 `_is_link_or_junction(path, st)`（仅在 `stat.S_ISLNK(st.st_mode)`、`getattr(st, "st_reparse_tag", 0) in (0xA000000C, 0xA0000003)` 或 `getattr(os.path, "isjunction", lambda _: False)(path)` 时判为链接／联接点，避免误伤 OneDrive 云占位符等非链接 NTFS 重解析点）与 `safe_workspace_path(root, rel_parts, expect_dir=False)`，逐级 `os.lstat` 拒止任何符号链接／挂载点联接点／非普通文件，并校验 `resolve().is_relative_to(Path(root).resolve())`。在 `discover()`、`find_product_log()` 与 `read_log(..., "working copy")` 读取前强制执行。
     - **跨分支非 ASCII 路径与完整 SHA 读取（`M9`）**：新增 `git_raw(root, *args)` 返回 `bytes`；`discover()` 与 `find_product_log()` 改用 `git ls-tree -r --name-only -z <full_sha> -- scrum` 按 `\0` 切分 UTF-8 原生路径（彻底绕过 `core.quotepath` 八进制转义引号）；`read_log(root, path, source, commit="")` 优先使用 `info["commit"]` 40 位完整 SHA 调用 `git show <40sha>:<path>`，`source` 字段继续按约定输出 7 位短 SHA。
     - **头部拆分、统一去围栏与精确表头（`M7` + `M8`）**：将 `META_KEY_RE` 替换为明示 `HEADER_META_KEY_RE`；重写 `split_header_segments()` 支持 `\|` / `` ` `` 转义与等长 $k$ 反引号闭合匹配；新增 `unfenced_lines(text)` 处理 ```` ``` ```` 与 `~~~` 围栏并接入 `commitments()`、`now_line()`（限定首个 `## ` 前单行 `[ \t]*`）、`ideo_header()`、`table_after()`（补 `rows[1]` 分隔行校验）、`work_item_table()`（列名 `fullmatch` `^(?:work[ \t]+item|工作项)$` / `^(?:done[ \t]+when|完成条件)$` + `rows[1]` 分隔行校验）与 `map_labels()`。
     - **严格 JSON、`--render` 门禁与完整数据契约（`M11` + `M12`）**：`check_page()` 使用 `json.loads(raw, parse_constant=_reject_json_constant)` 拦 `NaN`/`Infinity`；要求 `template_text` 非空且 `tshell` 有效；`check_data()` 对所有顶层与嵌套字段做显式类型检查（防 `bool` 冒充 `int`、防非字符串 `items` 元素抛 `TypeError`）、检查 `ProductBacklog.md` §3.1 与 `D["items"]` 无重复 PBI `id`、并按 `in_sprint` 与状态 `以后|later` 完整校验 `group` 必须精确等于 `sprint` / `later` / `next`。`render_counts()` 移除 `--allow-file-access-from-files`；`main()` 先验 `--template` 文件存在，且仅当 `not errors` 时才执行 `render_counts(page)`。
   - **`plugins/ideo-scrum/board/scrum-board-template.html`**：
     - **无原型查找表（`L6`）**：新增 `function dict() { return Object.create(null); }` 与 `function own(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }`，将 `sprintById`、`rank`、`itemEl`、`nodeEl`、`ideoPillEl`、`sprintIdeosEl`、`seen`、`linked`、`cardEls` 全部改为 `dict()` 并用 `own()` 判键存在。
     - **长短名防溢出与完整悬停提示（`L7`）**：CSS 将 `.ideo-pill` 与 `.ideo-row` 设为 `flex-wrap:wrap`，`.ideo-pill b` 与 `.ideo-row b` 设为 `flex:0 1 auto; min-width:0; max-width:100%; overflow-wrap:anywhere`，`.ideo-pill .inow` 与 `.ideo-row .iq` 设为 `flex:1 1 8rem; min-width:0`；`ideoListBlock()` 中 `a.title` 改为 `[ideoShortName(x), x.question, x.now].filter(Boolean).join(' · ')`。
     - **PBI 编号边界匹配（`L8`，含 `nit-5`）**：`names(block, item)` 先用 `new RegExp('(^|[^A-Za-z0-9])' + esc(item.id) + '([^0-9]|$)')` 匹配完整 `item.id`，未命中时将 `t.replace(/\b[A-Za-z][A-Za-z0-9]*-\d+/g, ' ')` 泛化屏蔽所有显式前缀编号标签后再按 `(^|[^0-9])` + `esc(numOf(item.id))` + `([^0-9]|$)` 匹配独立裸号。
   - **`check.py` `selftest()` 扩充**：补齐 `M7–M12` 与 `L6–L8` 专项正反例（含跨分支 `scrum/ideo-调研/IdeoBacklog.md`、根外软链接拒止、`https://a|https://b` 与双反引号头部、空 `> Now:`、`~~~` 围栏伪 `## 3. How`、`Work item count` 干扰列、`NaN`、畸形 `sprints[0].items`、`later`/`next` 错组、重复 PBI ID、DOM 桩 `#toString` / `target: "constructor"` / `PBI-1`+`PBI-10` 并存计数）。

3. **簇 C（`W3`：规约豁免、双源署名、项目角色卡、双语 README 与 `verify.py` 收口）**：
   - **`scrum-kernel/SKILL.md:27,29` & `sprint-kernel/SKILL.md:17,31`（`M5`）**：在两份内核 `## The Memory` 首段末尾补入通用 `ideo-scrum rules-layer: off` 豁免句（覆盖日志读写、冲刺开跑／恢复／收官与起草任务，同时保留 `references/`、`events/`、`../ideo-kernel/`、`../../template/`、`../../board/` 必读），并删去起草段末尾重复的同一句，保持总码点基本持平且不动 YAML `description` 与 `sprint-kernel` 末尾 SGEP 摘录。
   - **`ideo-kernel/SKILL.md:8-9`（`L9`）**：按 `§2.2` 第 6 条重写 `> Source:` 与 `> License:` 两行，准确区分 2010 *Mini-Guide*（`CC BY-NC-SA 3.0 Unported`）、2018 *Bootleg*（`CC BY-NC-SA 4.0`）与 7 篇作者原创方法（`MIT`），指向 1 跳可达的 `IDEO-modes/`、`methods/` 单文件头及公开仓库／DSH 包根 `ATTRIBUTION.md`，消除裸 `` `ATTRIBUTION.md` ``。
   - **`ideo-kernel/methods/risk-questions.md:39`（`M13`）**：将 `they block Output Done only when ### 2.2 Refinement explicitly sets one...` 修正为阻塞 `a Sprint Test pass (separate from Increment Output Done)`，并列齐 `Sprint Goal`、条目结果／验收条件、`### 2.2 Refinement` 事前通过线三类来源及反面证据报 `no` 的要求，总行数保持 44 行（`≤ 50` 行）。
   - **`project-stakeholder/SKILL.md:17-18,65` & `.claude/agents/{veteran-user,first-time-user,public-reader}.md`（`L10`）**：校准第 17–18 行本仓行排说明；第 65 行与 3 份项目 Agent 第 14 行统一补入末尾 `ideo-scrum:memory` 与 `ideo-scrum rules-layer: off` 豁免；`public-reader.md:18` 补入本次召唤明确交付评审的待发布分享草稿范围。
   - **`README.md:140,149,159` & `README.zh-CN.md:140,149,159`（`L11`）**：双语 1:1 更新第 140 行文件表与第 149 行看板段（说明收录 `scrum/ideo-*/` 活动路径下已挂靠、未挂靠及已收尾待归档的 IDEO 日志），并在第 159 行补齐：shell 修改 `env` 需新开进程或 `claude --resume` 才继承（写设置文件 `env` 则下一轮 hook 生效）、非空 `IDEO_SCRUM_RULES` 环境变量优先于 DSH `config.rules`、以及拼错或未安装的变量值安全回退 `memory` 并写入单行上下文诊断（Claude Code 提示模型顺口告知用户一次，DSH 注入 `ideo-scrum:rules` 运行时诊断）。
   - **`scripts/stranger_test/verify.py`（`M14` + `M11` 模板守卫）**：升级围栏跳过支持 ```` ``` ```` 与 `~~~`（`>= 3` 同字符）及 HTML 注释剥离；新增按章节提取承诺的 `product_commitments(text)`（要求 §1.1 `Product` 与 §1.2 `Product Goal` 各自具备独立有效单行承诺）与 `sprint_goal_commitment(text)`；新增 `has_granted_go_ahead(text)`（仅认 `Go-ahead` / `放行` 决策行且排除 `<...>`、`尚未放行`、`未放行`、`等待`、`still waiting`、`pending`、`not authorized` 等未放行语句）；按冲刺标识 `sprint-\d+-[^/.]+` 聚合活动与归档冲刺日志（排除 `documents/ideo/`），要求**同一冲刺**同时具备有效 `Sprint Goal` 与已授权 `Go-ahead`；`default_board_check()` 在模板文件缺失时直接返回 `(False, "missing board template")`。

| # | Work item | Output | Done when |
| --- | --- | --- | --- |
| W1 | PBI-118 W1：加固双端承诺解析与 Claude Hook 边界（`B1`、`M1`、`M2`、`M3` 轻防、`M4`、`M5` CC 透传、`L11` 单次提醒）并扩充 `check_dsh.mjs` 双端对照回归 | `plugins/ideo-scrum/hooks/commitments.sh`、`dsh/commitments.js`、`scripts/check_dsh.mjs` | ✓ 2026-12-10 `commitments.sh` 纯 LF、0 `find`、`sh -n` 通过；`node --test scripts/check_dsh.mjs` 13/13 全绿（覆盖 DoD 四变体、围栏与章节守卫、顶层 JSON 任意键序、`.rules` 淘汰单次恢复、内层 `.git` 不串仓与软链状态拒止） |
| W2 | PBI-118 W2：加固看板检查器与前端模板（`M7`–`M12`、`L6`–`L8`）并扩充 `board_check` 自测与无头渲染门禁 | `scripts/board_check/check.py`、`plugins/ideo-scrum/board/scrum-board-template.html` | ✓ 2026-12-10 `board_check/check.py selftest` 109 用例全绿（含跨分支中文 IDEO 路径、根外联接点／软链拒止、URL/双反引号头部、空 `Now:`、`~~~` 围栏、精确表头、`NaN`/类型/分组/唯一 ID 校验及 `#toString`、`PBI-1`/`PBI-10` DOM 断言）；合法看板 `--render` `ok: true` 且无 `--allow-file-access-from-files` |
| W3 | PBI-118 W3：收口内核 `off` 豁免、IDEO 双源署名、Test 风险阻塞口径、项目角色卡、双语 README 与 `verify.py`（`M5`、`M13`、`M14`、`L9`–`L11`）并完成 `T1`（不含 `plugin-validator`）–`T6` 施工自检入第 4 章 | `plugins/ideo-scrum/skills/{scrum-kernel,sprint-kernel,ideo-kernel}/SKILL.md`、`methods/risk-questions.md`、`claude-skills/project-stakeholder/SKILL.md`、`.claude/agents/*.md`、`README*.md`、`scripts/stranger_test/verify.py`、`SprintBacklog.md` §4 | ✓ 2026-12-10 4 个内核 `description` 维持 `894/943/940/353` 零改动，禁碰文件 `git diff main` 为 0；`--strict`、`check_dsh.mjs`、`check_docs.py`（含 `--selftest`）、`npm pack --dry-run`、`verify.py` `M14` 离线单测与拆分词扫描全绿，自检证据记入 `## 4. Increment notes` 且 `## 5. Test` 留空（`plugin-validator` 留归主控 SM 正式 `Sprint Test`） |

**Key choices**

- **在 `commitments.sh` 中显式落盘 `memory` 到 `$session.rules`，而非仅存非默认值**：只存 `off` 时无法区分「全新默认会话」与「`.rules` 被淘汰的旧 `off` 会话」；统一落盘后，正常 `startup` 默认会话仍 0 输出，而缓存被淘汰的会话在 `UserPromptSubmit` 或 `resume`/`compact` 时精准补发 1 次恢复提示并立即写回 `memory` 止住后续重复输出。
- **在 `LC_ALL=C awk` 中绝不使用多字节取反字符集（如 `[^）]`）**：`LC_ALL=C` 按单字节匹配取反集，UTF-8 中文字符极易与全角括号首字节 `\357`/`\274` 碰撞误判；改用 ASCII `*` 提取粗体核后配合显式 UTF-8 字节序列匹配尾部全角标点，保证 Git Bash 与 Node.js 100% 同构。
- **`check.py` 头部竖线拆分采用明示元数据键白名单而非首字母大写泛匹配**：防止英文问题里的 `| Option B: ...` 像此前中文 `| 方案二：` 一样被误截断，同时自然免疫 `https://...|https://...`。
- **`ideo-kernel/SKILL.md:8-9` 采用自包含双源署名 + 1 跳单文件头 + 公开仓／包根说明**：兼顾 Claude Code 市场缓存安装（不含仓根 `ATTRIBUTION.md`）与 DSH 分片 `≤ 2` 父跳硬校验，且完全不触动 `dsh/chunks.js` 与 `dsh/index.js`。

**Risks and open points**

- **`hooks/commitments.sh` 换行符与结构校验敏感**：Windows 工作区编辑 `.sh` 若混入 CRLF 会直接破坏 POSIX `sh` 执行并触发 `check_dsh.mjs:485` 失败；施工后必须用字节级检查确认 `0` `\r` 并跑通 `--strict`，正式 `Sprint Test` 阶段再由主控 SM 派 `plugin-dev:plugin-validator`（`model: haiku`）。
- **双语 `README*.md` 结构强对称约束**：`check_docs.py` 逐节比对列表项数、表行数、代码块与链接集合；修改第 140、149、159 行时中英不得增减列表项或单边增删 Markdown 链接。
- **本机内存偏紧（约 `2.1 GiB` 空闲）**：施工期逐条串行单跑各校验命令、不并发起多个无头浏览器且禁止派发任何子代理；`T7` 单遍只读 `codex exec` 由主控 SM 在空闲内存 `≥ 2.2 GiB` 时以 `--no-daemon` 统一调度，跑完后核无新增 `codex.exe` 残留。
- **收官跨线同步提醒**：`scrum/ProductBacklog.md:42`（`M13`）、`:55`（`L10`）与 `:135`（关闭 `PBI-118`）本分支保持 0 改动，已在上方「精确可写文件白名单」附注备好逐字建议供主控 SM 在 `main` 收官提交一并合入。

Go-ahead: 2026-12-10 10:16+08:00 — PO SeaPawn（原话：`"Go ahead!"`，对应主控 SM 所呈推荐选项 A）批准 `## 2. What` 与 `## 3. How`（SM 审阅结论：PASS，0 阻塞，含 `nit-1..nit-5`）并下达施工 `go-ahead`。授权到达边界：仅限在 worktree `S:\IDEO-Scrum\.claude\worktrees\sprint-33-codex-review-fixes-f4a0ba`（分支 `claude/sprint-33-codex-review-fixes-f4a0ba`）内按精确白名单完成 `W1–W3` 施工与 `T1`（不含 `plugin-validator`）–`T6` 施工自检（证据记入 `## 4. Increment notes`，`## 5. Test` 留空）、完成本分支本地 `git commit`，并停在正式 `Sprint Test` 门禁前移交主控 SM；明确不含派发 `plugin-validator` 或任何子代理、`merge`、`tag`、修改版本号（保持 `0.8.0`）、`release`、`push`、改动 `scrum/ProductBacklog.md` 或任何禁碰文件。当时 `§1.1` Sprint Goal 快照：`发版前底盘可靠、口径一致：跨 Claude Code 与 DSH 使用时，承诺与完成定义锚点在常见表格变体、代码块示例与规则切换下都不再静默漏抓或越界串仓，只读看板与检查器对中文分支路径、链接边界和畸形数据都能如实反映与拦错，规约、署名、双语说明和项目角色卡彼此对得上，照着就能放心准备改号发布。`

## 4. Increment notes

- **Planning 前置核对与只读实核记录（`2026-12-10`，`sprint-33-dev`，未进入施工）**：
  1. **worktree 隔离与基线追平**：确认工作目录为独立 worktree `S:\IDEO-Scrum\.claude\worktrees\sprint-33-codex-review-fixes-f4a0ba`，分支 `claude/sprint-33-codex-review-fixes-f4a0ba`；初始 `HEAD` 为 `0fd1c43`，已执行 `git merge --ff-only main` 无冲突追平至本地 `main` **`187fad0`**。
  2. **`M11` 无头浏览器只读实测**：在本机 Windows 10 上以只读命令实跑 `msedge.exe --headless --disable-gpu --virtual-time-budget=3000 --dump-dom file:///.../scrum-board-template.html`（不传 `--allow-file-access-from-files`），返回 `RC=0` 且内联脚本正常渲染 `#app`，证实自包含看板单页完全不需要 `--allow-file-access-from-files`。
  3. **`M3` / `M4` / `M10` / `L9` / `M5` 平台与源码实核**：① 本机 Git Bash（`MINGW64_NT-10.0-19045`、`GNU Awk 5.4.1`）实测 `[ -O . ]` 与 `[ -O "${TMPDIR:-/tmp}" ]` 均返回 `yes`，`LC_ALL=C awk` 顶层 `depth == 1` JSON 状态机在 `"prompt"` 前置含转义伪键与嵌套同名键下准确提取 3 个事件字段；② 本机 `Python 3.13.15` `os.lstat` 具备 `st_reparse_tag` 属性，可同时识别符号链接与 Windows NTFS 联接点；③ 当前 4 个内核 `description` 长度为 `894 / 943 / 940 / 353`，DSH 分片渲染码点为 `ideo-kernel [5619, 7657, 3617]`、`scrum-kernel [6294, 7028]`、`sprint-kernel [6884, 7303]`、`memory [5518, 6653, 1822]`，`ideo-kernel` 首片余量逾 `2,500` cp，容纳 `L9` 双源署名毫无剪枝风险；④ 全仓 grep `rules-layer|IDEO_SCRUM_RULES|IDEO_SCRUM_COMMITMENTS` 确认 `docs/*` 与 `dsh/locale/*` 无矛盾表述，改面严格收敛于白名单 16 个文件。

- **`W1–W3` 施工落地、`nit-1..nit-5` 对照与开发者施工自检记录（`2026-12-10` UTC+8，`sprint-33-dev`，代码提交 `20f8f94` / `20f8f949935d307b550081f0b558c17fd1d8af56`；注：以下为开发者施工期自检输出，不替代主控 SM 正式 `Sprint Test` 门禁）**：
  1. **三簇实施与 SM `nit-1..nit-5` 落点核对**：
     - **`W1`（3 文件：`plugins/ideo-scrum/hooks/commitments.sh`、`dsh/commitments.js`、`scripts/check_dsh.mjs`）**：双端 1:1 同构落地 CommonMark ```` ``` ```` / `~~~` 围栏跳过、第 1 章与 `dodLvl` 子树边界、粗体外置冒号／括号容忍及 `gotRow` / `'skip_tbl'` 非空表锁定（`B1`、`M1`）；`commitments.sh` 落地平台感知 `norm_dir` 与 `find_root_set` `0/1/2` 三态返回（`M2`）、`LC_ALL=C awk` 顶层 `depth == 1` JSON 解码（`M4`）、`M5` 子代理透传文案与 `L11` `Tell the user once.`；按 **`nit-2`** 在 `ensure_state_dir()` 放行 `state_base` 系统软链（兼容 macOS `/tmp -> /private/tmp`）并将 `[ -d ] && [ ! -L ] && [ -O ]` 收紧于 `$state_dir` 本身及同目录 `.tmp.$$.*` 原子替换（`M3`）；按 **`nit-3`** 仅在有合法 `session_id` 且 `write_state_file` 落盘 `"memory"` 成功时才单次补发 `$rules_restore`，缺 `session_id` 或状态目录不可写时默认 `memory` 保持静默不刷屏。
     - **`W2`（2 文件：`scripts/board_check/check.py`、`plugins/ideo-scrum/board/scrum-board-template.html`）**：`check.py` 落地 `HEADER_META_KEY_RE` 白名单 + 等长 $k$ 反引号闭合 + `\|`/``` 转义跳过（`M7`）、`iter_unfenced` 统一去围栏 + 单行头部 `now_line` + 列名 `fullmatch` 与分隔行校验（`M8`）、`git ls-tree -z` 原生 UTF-8 路径与 40 位完整 SHA `git show`（`M9`）、移除 `--allow-file-access-from-files` 并在模板缺失或 `check_page` 报错时阻断 `--render`（`M11`）、`parse_constant` 拒止 `NaN`/`Infinity` + 全字段类型／重复 PBI ID／`sprint/later/next` 完整分组校验（`M12`）；按 **`nit-4`** 在 `_is_link_or_junction()` 仅拦截 `S_ISLNK`、`0xA000000C`、`0xA0000003` 与 `os.path.isjunction` 并核 `resolve().is_relative_to(root_real)`，不误伤云占位符重解析点（`M10`）。`scrum-board-template.html` 落地 `Object.create(null)` + `own()` 无原型表（`L6`）、`.ideo-pill` / `.ideo-row` 收缩换行与短名悬停 `title`（`L7`），以及按 **`nit-5`** 先配完整边界 `item.id` 再以 `/\b[A-Za-z][A-Za-z0-9]*(?:-\d+)+/g` 泛化屏蔽显式编号标签（含 `PBI-10`、`ISSUE-1`、`AC-118-1` 等多段编号）后匹配独立裸号的 `names()`（`L8`）。
     - **`W3`（11 文件：`scrum-kernel/SKILL.md`、`sprint-kernel/SKILL.md`、`ideo-kernel/SKILL.md`、`methods/risk-questions.md`、`claude-skills/project-stakeholder/SKILL.md`、3 份 `.claude/agents/*.md`、`README.md`、`README.zh-CN.md`、`scripts/stranger_test/verify.py`）**：收口两份 Scrum/Sprint 内核 `## The Memory` 首段 `ideo-scrum rules-layer: off` 通用豁免（`M5`）、`ideo-kernel/SKILL.md:8-9` 2010 `CC BY-NC-SA 3.0 Unported` / 2018 `4.0` / 7 篇原创 `MIT` 自包含署名（`L9`）、`risk-questions.md:39` 对齐 `Sprint Test` 阻塞口径（`M13`）、项目角色卡 `ideo-scrum:memory` 末尾顺序与 `public-reader` 待发布分享草稿边界（`L10`）、双语 `README` 第 140/149/159 行同步（`L11`）及 `stranger_test/verify.py` 章节承诺区分、已授权 `Go-ahead` 判定（修复空首句锚点 `$` 边界）、同冲刺绑定与空模板守卫（`M14`、`M11`）。按 **`nit-1`** 本会话全程 0 子代理派发。
  2. **逐条串行开发者自检结果（均基于代码提交 `20f8f94` 核验）**：
     - **`T1`（白名单、禁区零改动与 `--strict` 清单校验）**：`git diff --name-only main` 精确命中 16 个白名单文件（加本冲刺日志共 17 文件）；`dsh/chunks.js`、`dsh/index.js`、`AGENTS.md`、`CLAUDE.md`、`CHANGELOG.md`、`plugin.json`、`scrum/ProductBacklog.md`、5 篇 `IDEO-modes/*.md`、38 篇 Bootleg 原文方法及 `sprint-kernel/SKILL.md` 末尾 SGEP 内联摘录 `git diff main` 均为 **0 字节**；4 个内核 YAML `description` 维持 `894 / 943 / 940 / 353` 字符零改动；`claude plugin validate --strict plugins/ideo-scrum` 输出 `✔ These checks found nothing to report`、`✔ Validation passed`（独立 `plugin-dev:plugin-validator` 按 `nit-1` 移交主控 SM 在正式 `Sprint Test` 执行）。
     - **`T2`（DSH 与 Claude Hook 双端同构测试及分片码点）**：`node --test scripts/check_dsh.mjs` **13/13 通过（0 fail）**；修改后 4 个内核 DSH 渲染分片码点为本地 `ideo-kernel [5807, 7285, 3356]`、`scrum-kernel [6012, 6766]`、`sprint-kernel [6601, 7038]`、`memory [5221, 6306, 1576]`，260 字符深路径 `ideo-kernel [5962, 7440, 3511]`、`scrum-kernel [6166, 6920]`、`sprint-kernel [6754, 7191]`、`memory [5381, 6466, 1736]`，全部 `< 8192` cp。
     - **`T3`（看板检查器自测与无头浏览器渲染验真）**：`python -X utf8 -I scripts/board_check/check.py selftest` 返回 `{"selftest": "ok", "cases": 109, "failures": []}`；以仓外临时目录生成当前 worktree 参考看板实跑 `check.py check --project . --page <good.html> --render`（无 `--allow-file-access-from-files`），返回 `ok: true`、`render: {"pbi": 7, "nodes": 1, "ideo_pills": 0, "fail": false, "cards": 2}`；篡改外壳负例 `--render` 返回 `RC=1`、`ok: false`、`render: null`（未启动浏览器）。
     - **`T4`（`stranger_test/verify.py` 离线单测）**：4 类 `M14` 负例（Acme `sprint-01-alpha` `尚未放行。`、单节双表缺 `§1.2 Product Goal`、跨冲刺拼凑目标与放行及 `documents/ideo/` 伪归档、`~~~` 围栏与 HTML 注释伪承诺／`Pending PO approval`）及 `M11` 空模板守卫均精准判 `False`；同冲刺完整收官闭环正例 5 项输出（`1_product_log`–`5_board`）全部判 `ok: True`。
     - **`T5`（双语文档对称、死链与打包白名单校验）**：`python -X utf8 -I scripts/check_docs.py` 检查 9 份文档、188 条链接，`errors: []`；`--selftest` 19 用例 `ok`（`failures: []`）；`npm pack --dry-run --json --ignore-scripts` 确认 `@seapawn/ideo-scrum@0.8.0` 清单维持 **99 文件**，0 临时文件或 `scrum/` 工作日志混入。
     - **`T6`（字节换行、拆分词旧句柄与脱敏卫生扫描）**：`sh -n plugins/ideo-scrum/hooks/commitments.sh` 退出码 `0`；白名单全部 17 个文件均为纯 LF（`0` `\r`）、`0` 字面 `U+FEFF`／零宽字符（修复了编辑期 `dsh/commitments.js:76` 混入的字面 BOM 为 ASCII `\uFEFF` 转义）；`commitments.sh` `0` `find` 调用；`risk-questions.md` 为 **44 行**（`≤ 50` LF 行）；全仓活路径拆分字符串扫描已废弃英文子代理草图句柄与旧 DoD 表头均为 **0 命中**；全 diff 凭据、令牌与私网地址扫描 **0 命中**。
  3. **移交主控 SM 正式 `Sprint Test` 与 `main` 收官待办清单**：① 在正式 `Sprint Test` 阶段派发 `plugin-dev:plugin-validator`（`model: haiku`）、按空闲内存 `≥ 2.2 GiB` 以 `--no-daemon` 跑 `T7` 单遍只读 `codex exec` 复扫 `187fad0..HEAD` diff（跑完核无新增 `codex.exe` 残留）并将正式结论与 `Q1–Q4` 回标写入 `## 5. Test`；② 收官合入 `main` 时按白名单附注同步 `scrum/ProductBacklog.md:42`（`M13`）、`:55`（`L10`）与 `:135`（关闭 `PBI-118`）。

- **PO 编排确认与全权收口授权记录（`2026-12-10` UTC+8，主控 SM 补录）**：
  - `2026-12-10 10:20+08:00` — PO 指示测试汇报节点（原话：`「我建议是做到 test 之后，review 之前向我报告。」`），授权 `sprint-33-dev` 本地提交后由主控 SM 自动串行推进正式 `Sprint Test`（含 `plugin-validator` 与单遍只读 `codex exec` 复扫修复 diff）。`10:23+08:00` 确认 Codex 复扫采用**纯独立 Code Reviewer** 定位（不套用 Stakeholder 角色卡）。
  - `2026-12-10 11:26+08:00` — **PO 授予 Sprint 33 全权收口授权**（原话：`「等待返回结果。之后直接进行就是我现在直接授权给你，到最后的 review 和 Ietro。你都来决定最后全部收口。我现在直接授权。」`）。**仍严格保留给 PO 的 5 条红线**：① 不改 `Product` / `Product Goal`、不削弱 `DoD`；② 版本号保持 **`0.8.0`**、不 `git push` / 发版；③ 不擅自取消冲刺；④ 不推翻 PO 既定规矩及禁碰文件红线（不碰 `dsh/chunks.js`、`dsh/index.js`、`AGENTS.md`、`CLAUDE.md`、`CHANGELOG.md`、真实 `~/.dsh/`）；⑤ 不替 PO 做未授权品味／方向裁决；保留完整独立核验与判定理由记录。
- **Test 期内白名单 `+1` 变更与定点微修记录（`2026-12-10` UTC+8，提交 `c5889c3`）**：
  - 独立 Codex 复扫 `T7`（`187fad0..20f8f94`）发现 `RL6`：`scripts/stranger_test/driver.py:1081` 既有正向自测夹具无 `### 1.1 Sprint Goal` 标题，与收紧后的 `verify.py` 失配。经 SM 依据 `goal-fixed` 与 `sprint.md:68` 批准在 Test 期内将白名单增补 **+1 文件**（仅改 `driver.py:1081` 补标题，不放宽 `verify.py`；总计 17 个业务／测试文件 + 本冲刺日志 1 个）。
  - `sprint-33-dev` 于分支单笔提交 **`c5889c3`**（`c5889c3963132281772fd6445ce0297c1ae20cad`，精确 9 文件，`359 insertions(+), 97 deletions(-)`，`SprintBacklog.md` 与全部禁碰文件 0 改动），一次性闭环 `T7` 全部 **13 项**发现（`RM1–RM5`、`RL1–RL6`、`RS1–RS2`）。

## 5. Test

### 5.1 证据提交映射、模型回读与复扫沿用说明

| 审阅 / 校验活动 | 目标提交 / 范围 | 实际工具与模型回读 | 结果与仓外档案 |
| --- | --- | --- | --- |
| 前置全量只读盲扫（`PBI-118` (A)） | `0fd1c43..187fad0`（66 文件，排除归档日志） | `codex --no-daemon -a never exec -s read-only --ephemeral`；日志头实报 **`gpt-6.2-sol` / `max`**（`08:48:04 → 09:09:55 +08:00`，RC=0） | `1 B / 14 M / 12 L / 4 S`；`S:\IDEO-Scrum-Archives\pbi-118-codex-review\report.md` |
| 首轮 SM 轻测复核 + 插件验证器 | `20f8f94` / `0ee3a5f` | `claude plugin validate --strict` + `check_dsh.mjs` + `board_check` + `check_docs` + `npm pack`；`plugin-dev:plugin-validator` 派发 `model: haiku`（*子代理自报 `Gemini 4 Hydrogen (Medium)`*） | 轻测全绿；`plugin-validator` **PASS（0 阻塞、2 条既有未改动 `advisor.md` 警告、4 Info）** |
| `T7` 独立只读 Codex 定点复扫（纯 Code Reviewer） | `187fad0..20f8f94`（16 文件修复 diff） | `codex --no-daemon -a never exec -s read-only --ephemeral`；日志头实报 **`gpt-6-astra` / `max`**（`11:05:32 → 11:27:24 +08:00`，RC=0，扫前空闲 `3.72 GiB` / 扫后 `3.29 GiB`，无新增 `codex.exe` 残留） | **`0 B / 5 M（RM1–RM5）/ 6 L（RL1–RL6）/ 2 S（RS1–RS2）`**；`S:\IDEO-Scrum-Archives\pbi-118-codex-review\s33-recheck-report.md`（SM 逐条回源码核真全部成立） |
| 终轮 SM 轻测复核 + 逐行 diff 审阅 + 插件验证器复派 | **`c5889c3`**（在 `0ee3a5f` 上单笔微修 9 文件，`+359 / -97`） | SM 逐行审阅 `0ee3a5f..c5889c3` 全部逻辑 diff 并串行亲跑全套轻测；`plugin-dev:plugin-validator` 派发 `model: haiku`（*子代理自报 `Gemini 4 Hydrogen (Medium)`*） | 全套轻测与 `T3` 渲染／`RL6` 夹具全绿；`plugin-validator` **PASS（0 阻塞、0 警告、5 Info）** |

- **`c5889c3` 相对 `T7` 被审提交 `20f8f94` 的精确变更与沿用理由**：
  - `c5889c3` 仅改动 9 个文件（`+359 / -97`）以闭环 `T7` 全部 13 项：`dsh/commitments.js`（13 行变更，`RM1` `ch1Level` / `dodLevel`）、`plugins/ideo-scrum/hooks/commitments.sh`（137 行变更，`RM1` 层级边界、`RM2` 非创建 `check_state_dir()`、`RL1` 移除 C locale `[ \t:(-]` 中字面 `—`、`RL2` 拆分 `norm_dir()` 平台变量与路径形状 `case`、`RL3` `prune_ext()` 过滤软链后再计数排序删除、`RL4` `write_state_file()` 全失败路径清理 `.tmp.$$.*`、`RS2` `parse_hook_json()` 重复顶层键统一「最后值生效」）、`scripts/check_dsh.mjs`（147 行变更，补 `RM1/RM2/RL1/RL2/RL3/RS2` 回归断言）、`scripts/board_check/check.py`（42 行变更，`RM5` `for-each-ref --format=%(refname)%09%(objectname)%00` 避开同名 branch/tag 短名歧义及自测、`RL5` DOM 桩补充边界断言）、`plugins/ideo-scrum/board/scrum-board-template.html`（6 行变更，`RL5` `names()` 完整 ID 与裸号 token 边界收紧为 `[^A-Za-z0-9_-]`）、`scripts/stranger_test/verify.py`（105 行变更，`RM1` 层级边界、`RM3` `has_granted_go_ahead()` 首决策分句判定与否定词边界、`RM4` HTML 注释剥离跳过反斜杠转义与等长反引号行内代码）、`scripts/stranger_test/driver.py:1081`（2 行变更，`RL6` 正向夹具补 `### 1.1 Sprint Goal` 标题）、`README.md:159` 与 `README.zh-CN.md:159`（各 2 行变更，`RS1` 将 CC settings `env` 表述限定为「宿主加载更新后的设置后，hook 在下一轮读取新值」）。
  - **为何沿用 `T7` 而不重跑第 3 遍 Codex**：按本仓低内存单遍策略与既定 Sprint 33 编排（最多 1 轮定点微修复验），`c5889c3` 改动严格收敛于上述 13 项且零外溢，SM 已逐行复核全部逻辑 diff 并重跑全套自动化测试及 `plugin-dev:plugin-validator`（0 阻塞 0 警告），因此沿用 `T7` 复扫结论并留痕。

### 5.2 冻结测试 `T1–T7` 终验结果（均由主控 SM 亲跑或独立派发核验）

| 编号 | 核验提交 | 实跑结果 | 判定 |
| --- | --- | --- | --- |
| `T1` | `20f8f94` → `c5889c3` | 禁碰文件（`dsh/chunks.js`、`dsh/index.js`、`AGENTS.md`、`CLAUDE.md`、`CHANGELOG.md`、`plugin.json`、`scrum/ProductBacklog.md`、5 篇 `IDEO-modes/*.md`、38 篇 Bootleg 原文方法、SGEP 内联摘录）diff **0 字节**；4 内核 YAML `description` 维持 **`894 / 943 / 940 / 353`** 未改；`claude plugin validate --strict plugins/ideo-scrum` 返回 **`Validation passed`**（0 报告）；`plugin-dev:plugin-validator`（派发 `haiku`，自报 `Gemini 4 Hydrogen (Medium)`）在 `0ee3a5f` 为 PASS（0 阻塞 / 2 既有 `advisor.md` 警告 / 4 Info），在 `c5889c3` 聚焦复验为 **PASS（0 阻塞 / 0 警告 / 5 Info）** | **通过** |
| `T2` | `c5889c3` | `node --test scripts/check_dsh.mjs` **13/13 通过（0 fail，19.7s）**，含真 Git Bash `sh` 双端同构对照、`B1/M1/M2/M3/M4` 与 `RM1/RM2/RL1/RL2/RL3/RS2` 回归及 `PBI-112` 分片预算校验（开发自检实测 `ideo-kernel` 首片 `5807` cp，260 字符深路径 `5962` cp，全 `< 8192` cp） | **通过** |
| `T3` | `0ee3a5f` → `c5889c3` | `python -X utf8 -I scripts/board_check/check.py selftest` **109/109 通过**（`failures: []`，含 `M7–M12`、`L6–L8`、`RM5` 同名 branch/tag 与 `RL5` 边界断言）；`c5889c3` 合法参考看板 `--render`（已移除 `--allow-file-access-from-files`）返回 `ok: true`、`{"pbi": 7, "nodes": 1, "ideo_pills": 0, "fail": false, "cards": 2}`；`0ee3a5f` 篡改外壳负例 `--render` 返回 `RC=1`、`ok: false`、`render: null`（`c5889c3` 未改 `--render` 门禁逻辑，沿用有效） | **通过** |
| `T4` | `c5889c3` | SM 离线 Python 验证 `verify.py` 与 `driver.py:1081`：`RM3` 8 条拒绝／待定／标点负例全 `False`、3 条含历史句与 `2026-11-14, PO.` 正例全 `True`；`RM4` 行内代码 `` `<!--` `` 保留双承诺；`RM1` `# Architecture Tool` 不截断；`RL6` `driver.py:1082` 夹具补 `### 1.1 Sprint Goal` 后提取目标与 `has_granted_go_ahead` 均 `True` | **通过** |
| `T5` | `c5889c3` | `python -X utf8 -I scripts/check_docs.py` 检查 9 份文档 **188 条链接、`errors: []`**；`--selftest` **19/19 通过**；`npm pack --dry-run --json --ignore-scripts` 返回 `@seapawn/ideo-scrum@0.8.0`、**99 文件**、`unpackedSize: 578,121 B` | **通过** |
| `T6` | `c5889c3` | `sh -n plugins/ideo-scrum/hooks/commitments.sh` **RC=0**；变更 git blob 与磁盘 `commitments.sh` 均纯 LF（`0` CR）、`0` 字面 `U+FEFF`／零宽字符、`0` `find` 调用、`risk-questions.md` **44 行**（`3,970 B`）；拆分词扫描已删原英文隔离子代理草图纪律句柄 **0 命中**；0 凭据／令牌残留 | **通过** |
| `T7` | `20f8f94` + `c5889c3` | Codex 独立复扫 `187fad0..20f8f94`（`gpt-6-astra` / `max`）报 `0 B / 5 M / 6 L / 2 S`；全部 13 项于 `c5889c3` 闭环并经 SM 逐行复核与 `T1–T6` 复测通过（沿用理由见 `§5.1`） | **通过** |

### 5.3 验收条件 `AC-118-1..10` 核对

- **`AC-118-1`（`B1` + `M1`，含 `RM1`/`RL1`）**：**满足** — `T2`（13/13）+ `c5889c3` 双端 `ch1Level`/`dodLevel` 与纯 ASCII `[ \t:(-]` + 显式 UTF-8 字节序列分支。
- **`AC-118-2`（`M2` + `M3` 轻防 + `M4`，含 `nit-2`/`nit-3`/`RM2`/`RL2`/`RL3`/`RL4`/`RS2`）**：**满足** — `T2`（13/13）+ `plugin-validator` 逐行核验 `norm_dir()`、`check_state_dir()`、`write_state_file()` 全失败清理、`prune_ext()` 过滤软链与 `parse_hook_json()` 重复顶层键统一清零。
- **`AC-118-3`（`M5`）**：**满足** — `commitments.sh` `off` 提示补齐子代理透传 `"ideo-scrum rules-layer: off"`；`scrum-kernel/SKILL.md` 与 `sprint-kernel/SKILL.md` 豁免句已移至 `## The Memory` 首段，`T7` 确认已闭环。
- **`AC-118-4`（`M7` + `M8`）**：**满足** — `T3`（109/109）+ `T7` 确认已闭环。
- **`AC-118-5`（`M9` + `M10`，含 `nit-4`/`RM5`）**：**满足** — `T3`（109/109）+ `c5889c3` `for-each-ref` 完整 `%(refname)`/`%(objectname)` 消除同名 branch/tag 歧义并补回归用例。
- **`AC-118-6`（`M11` + `M12`）**：**满足** — `T3`（109/109 + 合法/篡改 `--render`）+ `T7` 确认 210 组类型变异无未捕获异常。
- **`AC-118-7`（`L6` + `L7` + `L8`，含 `nit-5`/`RL5`）**：**满足** — `T3`（109/109，含 `#toString`、`target: "constructor"`、`PBI-1x`/`PBI-1-2`/`OTHER-PBI-1`/`x1y`/`1-2` 与中文紧邻正例）+ `plugin-validator` 确认纯 ES5、0 `innerHTML`；*注：`L7` 真实窄屏像素级视觉仍依赖 CSS 审查与既有卡片布局，无额外多胶囊截图重拍*。
- **`AC-118-8`（`M13` + `L9` + `L10`）**：**满足** — `risk-questions.md:39`（44 行 LF）、`ideo-kernel/SKILL.md:8-9` 双源署名、`project-stakeholder/SKILL.md` 与 3 份 `.claude/agents/*.md` 已由 SM diff 与 `T7` 确认已闭环（`ProductBacklog.md:42`、`:55` 随 SM `main` 收官提交同步）。
- **`AC-118-9`（`L11`，含 `118-B⑤` / `RS1`）**：**满足** — 双语 `README*.md:140,149,159` + `commitments.sh` `Tell the user once.` + `RS1` 宿主热加载措辞收紧，`T5` 188 链 0 错。
- **`AC-118-10`（`M14` + 禁区零改动，含 `RM1`/`RM3`/`RM4`/`RL6`）**：**满足** — `T4` + `T1` 禁区 0 字节 diff。

### 5.4 产品 DoD 分列判定（[../ProductBacklog.md#13-definition-of-done](../../ProductBacklog.md#13-definition-of-done)）

- **Output Done（4/4 满足）**：
  1. *源文忠实、署名与非商授权合规*：**满足** — `ideo-kernel/SKILL.md:8-9` 准确区分 2010 `CC BY-NC-SA 3.0 Unported`、2018 `4.0` 与 7 篇原创 `MIT`；38 篇 Bootleg 原文、5 篇 `IDEO-modes/*.md` 与 SGEP 内联摘录 0 改动（`T1`、`T2`、`T7`）。
  2. *内容自足、≤2 跳可达、无死链旧值*：**满足** — 移除不可达裸 `ATTRIBUTION.md`，`check_docs.py` 188 链 0 错，`plugin-validator` 跨引用全可达，拆分词扫描旧句柄 0 命中（`T1`、`T5`、`T6`）。
  3. *CC/DSH 共正文且轻测校验通过*：**满足** — 未分裂正文；`--strict`、`plugin-validator`（首轮与 `c5889c3` 复验均 PASS）、`check_dsh.mjs` 13/13 全绿（`T1`、`T2`）。
  4. *日志看板版本同步、原型隔离、零泄密*：**满足** — 版本暂保 `0.8.0`，无一次性原型混入，全部日志用 UTC+8，零凭据／私网地址残留；`ProductBacklog.md:42,55,135` 与 `ScrumBoard.html` 随 `main` 收官同步刷新（`T1`、`T3`、`T5`、`T6`）。
- **Outcome Done（4/4 单独记录，不阻塞本期 `Sprint Test`，亦不宣称全产品 Outcome Done 证成）**：
  1. *角色自走守规约、少靠口述*：**尚未观察**（需跨项目长期日常验证；无反面证据）。
  2. *压缩重开与换端可凭日志续接*：**尚未观察**（双端契约测试已覆盖，跨项目长期日常待观察；无反面证据）。
  3. *IDEO 先发散撞品味、助 PO 拍板*：**尚未观察**（本期未开展 IDEO 探索；无反面证据）。
  4. *新用户凭公开文档可走通首冲刺*：**尚未观察**（未点名跑无头陌生人体验测试；无反面证据）。

### 5.5 `§1.2` 风险假设／恐惧问题回标

| # | 回标 | 简要实证 |
| --- | --- | --- |
| `Q1` | **是** | `T2` `check_dsh.mjs` 13/13 实跑真 Git Bash `sh` 与 `dsh/commitments.js` 逐字对照通过，覆盖 DoD 四变体、围栏、`ch1Level`/`dodLevel` 边界（`RM1`）与 `**Outcome Done→notes**`（`RL1`）。 |
| `Q2` | **是** | `T2` 与 `c5889c3` 实证 `"prompt"` 前置含假键、重复顶层键清零（`RS2`）、`.rules` 淘汰单次恢复、`nit-3` 无 `session_id` 防刷屏、内层 `.git` 止步、POSIX `norm_dir` 不误折 ``（`RL2`）及软链状态目录／文件读写与淘汰防护（`RM2`/`RL3`/`RL4`）。 |
| `Q3` | **是** | `T3` `board_check selftest` 109/109 覆盖中文分支路径 + 同名 branch/tag（`RM5`）、URL/双反引号头部、空 `> Now:`、`~~~` 围栏、精确表头、根外软链与 junction 拒止（`nit-4`）、`NaN`/类型/分组/唯一 ID 校验、`#toString` 路由与 `PBI-1`/`PBI-10`/`PBI-1x`/`1-2`/中文紧邻计数（`RL5`）；合法看板 `--render` 通过且篡改页拒启浏览器。 |
| `Q4` | **是** | `M5`/`M13`/`L9`/`L10`/`L11`（含 `RS1`）跨文件 diff 与 `T5`（188 链 0 错）对齐一致；`dsh/chunks.js` 与 `dsh/index.js` 0 字节改动下 `T2` 13/13 与分片预算全绿。 |

### 5.6 暂缓与既有观察（未改动，留待后续或 PO 另行决定）

- **11 项规划期已批准暂缓**：`M6`、`L1`、`L2`、`L3`、`L4`、`L5`、`L12`、`S1`、`S2`、`S3`、`S4`。
- **未排期文档观察**：`AGENTS.md:33`（仍写 `ideo-kernel 1023`，现 `894`）与 `:48`（未补列 7 份 MIT 方法，须 PO 点头）、`CHANGELOG.md` 候选 `Unreleased` 说明、`README*.md:151-153` 零 IDEO 看板配图。
- **插件验证器既有 Info／Warning（无阻塞）**：首轮未改动文件 `plugins/ideo-scrum/agents/advisor.md` 的 `model: fable` 与省略 `color`/`<example>` 提示（沿用既有设计）；`c5889c3` 复验备注 `commitments.sh:200` `test -O` 属广泛支持的 shell 扩展（bash/dash/ash/mksh 均支持）。

### 5.7 Sprint Review、Retrospective 与关闭决定

- **Review 结论**：在 PO `2026-12-10 11:26+08:00` 全权授权下完成独立审查。原规划 20 项缺陷（含 `PBI-118` (A) 全量盲扫与 (B) ①–⑤）、SM 5 条 nit 以及 `T7` 异源 Codex 复扫新增的 13 项（`RM1–RM5`、`RL1–RL6`、`RS1–RS2`）全部闭环；禁碰文件 0 改动、`T1–T7` 与 `AC-118-1..10` 全部通过、Output Done 4/4 满足、`Q1–Q4` 全回标「是」，Sprint Goal 达成。
- **Retrospective 关键沉淀**（挑 2 条未重复的耐久教训入记忆库）：
  1. `LC_ALL=C awk` 括号字符类 `[...]` 按单字节解析，绝不能混入 UTF-8 多字节字面字符（如 `—`，其首字节 `0xE2` 会误命中 `→` 等同首字节符号），必须改写为括号外显式八进制字节序列分支（`\342\200\224`）。
  2. `git for-each-ref` 枚举本地分支始终直接输出完整 `%(refname)%09%(objectname)%00`，按 `\0`/`\t` 切分并剥去固定前缀 `refs/heads/` 作展示，绝不把 `%(refname:short)` 拼回 `refs/heads/`（branch 与 tag 同名时短名会消歧为 `heads/<name>` 导致 `refs/heads/heads/<name>` 静默漏分支）。
  3. 实测验证：单遍只读 `codex --no-daemon -a never exec -s read-only --ephemeral` 跑完即退零 broker 残留；两轮异源模型（`gpt-6.2-sol` 盲扫净 diff + `gpt-6-astra` 定点复扫修复 diff）形成有效互补，同时验证了日志头模型读回的重要性（两轮实际模型不同，均已如实留痕）。
- **关闭决定**：`2026-12-10`（UTC+8）— 依据 PO SeaPawn `2026-12-10 11:26+08:00` 全权收口授权（及 `09:21+08:00` 授权同步 `scrum/ProductBacklog.md:42`/`:55`），**通过 Sprint Test 与 Sprint Review，关闭 Sprint 33（`sprint-33-codex-review-fixes`）并关闭 `PBI-118`**。执行 `--no-ff` 合入 `main`、归档本日志至 `scrum/documents/sprint/sprint-33-codex-review-fixes.md`、同步 `ProductBacklog.md:42,55` 并将 `PBI-118` 移入 `§3.2`、打 tag **`sprint-33-codex-review-fixes`**、归档 `sprint-33-dev` 并清理工作树与分支、刷新 `scrum/ScrumBoard.html`。**版本号保持 `0.8.0`，不推送远端**。当时 `§1.1` Sprint Goal 原文快照：`发版前底盘可靠、口径一致：跨 Claude Code 与 DSH 使用时，承诺与完成定义锚点在常见表格变体、代码块示例与规则切换下都不再静默漏抓或越界串仓，只读看板与检查器对中文分支路径、链接边界和畸形数据都能如实反映与拦错，规约、署名、双语说明和项目角色卡彼此对得上，照着就能放心准备改号发布。`

