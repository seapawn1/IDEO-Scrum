---
id: RAW-12
title: "Monorepo 多独立产品单会话选轨、仓外跨 Worktree 锁轨与轨道化路径隔离"
captured_at: "2026-12-24T00:32:00+08:00[Asia/Shanghai]"
participants:
  - "Product Owner"
  - "IDEO Discovery & Sprint 47 Scrum Master & Developer (Claude Code)"
updated_at: "2026-12-24"
status: active-raw
sources:
  - "PBI-135 (来源 fb-031) 独立 IDEO 探索定案与持久设计规格 docs/monorepo-scrum-design.md (2026-12-23 PO 拍板)"
  - "Sprint 47 Gate (Why -> What) & Gate (How -> Increment) PO 全权委托与校准验收标准 (2026-12-24)"
  - "plugins/ideo-scrum/hooks/{hooks.json,commitments.sh}"
  - "plugins/ideo-scrum/skills/{scrum-kernel,ideo-kernel}/SKILL.md"
  - "plugins/ideo-scrum-wiki/skills/wiki/"
supersedes_or_tensions:
  - "扩展 RAW-01 §1.3、RAW-02 §1.1–1.4、RAW-03 §1.1–1.2、RAW-04 §1.1–1.2、RAW-05 §1.1/1.3、RAW-06 §1.2/2.2、RAW-07 §1.2–1.3 与 RAW-11 §1.1–1.3 中默认单根字面 scrum/ 的路径假设：普通单根仓保持 100% 零感知快车道与双端逐字节一致；在含多个独立产品 <track>/scrum/（或仅含非根子产品）的 Git Monorepo 中（Claude Code 主战场，DSH 多轨同步与多轨看板 PBI-124 暂缓），实行单会话单主轨锁定，所有日志读写、查号与收官删夹严格锚定 <track>/scrum/，彻底杜绝跨包串轨、父级承诺污染与跨轨误删"
---

# 12 · Monorepo 多独立产品单会话选轨、仓外跨 Worktree 锁轨与轨道化路径隔离

## 1. PO 核心判断与演进定案

### 1.1 单轨零感知快车道、多轨开场中立名片与两类硬切选轨
- **废止按触摸文件叠加与 `cd <子目录>`，确立「单会话单主轨锁定 + 零新 Skill」**：
  1. 按触摸文件在 `PostToolUse` 混入多套 `scrum/` 会造成首改滞后、跨包只读立刻串轨并破坏 Scrum 单产品 Focus；让会话 `cd <子目录>` 在 Claude Code Worktree 下易漂移，且在 DSH 持久/一次性 shell 中均无法改写宿主 `workingDirectory`。
  2. 仅当 Git 检出扫描完整、无无效 `.ideo-scrum-tracks` 清单且唯一合格轨道为根 `.`（或处于无 `.git` 目录的非 Git 回退）时，走现行单根快车道——不输出轨道抬头、不拦截工具，保持与 `dsh/commitments.js` 逐字节一致，并建立隐式 `mode=single` 身份防止会话中途新增子产品后反向切轨。
  3. 当存在多个独立产品 `<track>/scrum/`（或仅存在 1 个非根子产品）时，`SessionStart` 绝不抢跑注入仓根或任何子产品的 `Product Goal` 与 `DoD`，仅用严格限定第 1 章 `Product`/`产品` 表（UTF-8 安全截断、不回退 `Product Goal`）的窄解析器输出每产品 1 行 `路径｜Product` 中立名片（空模板退为仅路径）；非 Scrum 普通开发会话全程零全量承诺打扰。
  4. 轨道发现与校验共享同一安全谓词：拒绝 `..`、盘符、前导 `/` 与 `//`、全路径任一层符号链接/Junction 及跨嵌套 `.git`（任何形态内层 `.git` 含软链或不可读文件均立即硬停，自动隔离 `.claude/worktrees/*` 与 submodule）；默认排除 13+ 类测试夹具/构建/隐藏目录段（`fixtures`、`tests`、`node_modules`、`dist`、`.*` 等），并支持仓根可选权威清单 `.ideo-scrum-tracks`（含无效路径时显式告警，绝不静默退回单根快车道）。
- **两类硬切选轨入口（零新增 Skill，`scrum-kernel`/`sprint-kernel` 防绕过兜底）**：
  1. **第一类（用户敲斜杠角色命令，必显式传路径）**：`/ideo-scrum:<role> <path> [可选自然语言]`（锁根工作台传 `.`，支持含空格引号路径与紧接中文标点）由 `UserPromptSubmit` 第 0 秒校验并原子落盘锁轨；未锁态漏传或路径不合资格直接返回 JSON `{"decision":"block","reason":"..."}` 拦回并列出可选轨道；已锁态同轨换角色免重传路径，传异轨路径直接 `block`。
  2. **第二类（纯自然语言，含 Master 派发 Developer）**：AI 依据开场名片或派工单，在调用 `Skill(skill="ideo-scrum:master|developer|supporter", args="<path>")` 时一步锁轨——`PreToolUse(Skill)` 硬校验 `args`（缺参或异轨返回 JSON `permissionDecision: "deny"`），`PostToolUse(Skill)` 原子写锁并以 `additionalContext` 注入目标轨道完整承诺（同步写 `.fp` 防次轮 `UserPromptSubmit` 双注）；`PreToolUse`/`PostToolUse(Skill)` 同步覆盖 `ideo-scrum:scrum-kernel` 与 `ideo-scrum:sprint-kernel` 防绕过。

### 1.2 仓外跨 Worktree 轨道锁（`.track` / `.fp`）、三条硬不变量与子代理/派工护栏
- **仓外 `(common_git_dir, product_root, mode)` 权威状态与跨 Worktree 实时解算**：
  1. 仓内保持零锁文件；复用 `$CLAUDE_PLUGIN_DATA/ideo-scrum-commitments/`，将轨道身份 `.track`（`set -C` 先写胜出原子创建、1000 上限 + 读取续活 `mtime`）与承诺内容指纹 `.fp`（200 上限）物理分离。`SessionStart(clear)` 清空本会话 `.track` 与 `.fp`。
  2. `common_git_dir` 经目录规范化（Windows Git Bash 下即使在无 `OS`/`MSYSTEM` 的最小环境也直探 `pwd -W` 转小写盘符路径，POSIX `sh` 回退 `pwd -P` 保大小写敏感）对齐主检出与所有 `.claude/worktrees/*`；每次触发从实时 `$PWD`（回退 hook `cwd` / `$CLAUDE_PROJECT_DIR`）解算当前活检出根读取 `$live_checkout_root/$product_root/scrum/`，已锁态仅做 $O(\text{depth})$ 单轨校验而不重跑全仓目录遍历。
  3. 锁子产品后严守**彻底零父抬头**（主仓 `scrum/` 修改对子会话 `0 B` 零波及），首行明示轨道隔离声明与 `start_session` 口令提示，末尾 DoD 细则指针带轨道前缀 `<track>/scrum/ProductBacklog.md §1.3`（锁根 `.` 为 `scrum/ProductBacklog.md §1.3`）；空模板产品锁轨亦按中英标题语言输出显式锁轨确认回执。
- **三条硬不变量**：
  1. **身份优先于重发现（硬不变量 #1）**：一旦建立 `.track`（含单根隐式 `mode=single`），后续回合、切换 Worktree、`--resume` 与 `/compact` 永远优先认锁，单会话内严禁切往其他轨道。
  2. **先持久化后宣告（硬不变量 #2）**：`.track` 落盘读回校验成功前绝不宣告锁轨成功（并发竞争以先写者 `product_root` 为准）。
  3. **断轨显式报错、零静默回退（硬不变量 #3）**：切分支或进新 Worktree 致锁定轨道缺失/失格时显式输出不可用告警（写入 `.fp` 防同轮双报，轨道恢复后自动重注完整承诺），**绝不静默回退仓根或其他产品**。
- **低频子代理分流、跨会话派工口令与总开关**：
  1. 零 `Read`/`Edit`/`Bash` 高频钩子；`hooks.json` 仅挂载 `SessionStart`、`UserPromptSubmit`、`PreToolUse`（`Skill|mcp__ccd_session__start_session`）、`PostToolUse`（`Skill`）与 `SubagentStart` 五类低频事件。
  2. `SubagentStart` 向执行类子代理与只读 `ideo-scrum:stakeholder`（使其空白上下文精准对准目标产品承诺与 Outcome Done）注入父会话已锁多轨承诺，跳过 `second-opinion:*`、`Explore`、`claude-code-guide`、`statusline-setup`；子代理内调用 `Skill`（非空 `agent_id`）绝不改写父 `.track` 或 `.fp`（传异轨 `args` 仍拒）。
  3. 多轨已锁父会话调用 `mcp__ccd_session__start_session` 时，`PreToolUse` 校验 `prompt`/`background` 必须包含一致的 `Active Scrum track: <locked_track>`（支持引号路径、含空格路径、中文目录名及中英文标点尾随；非 Scrum 辅助会话写 `Active Scrum track: none`；无 `prompt`/`background` 的 `offer` 提议卡直接放行）；严禁在 `UserPromptSubmit` 扫描普通聊天里的 `Active Scrum track:` 字样以防粘贴文本劫持锁轨。
  4. `IDEO_SCRUM_COMMITMENTS=off`（裁剪首尾空白）静默全部多轨名片、承诺注入与选轨护栏，仅保留 `SessionStart(compact)` 角色技能核对提醒。

### 1.3 轨道化日志路径（`<track>/scrum/`）、查号删夹防串轨与单轨看板暂缓边界
- **全链路日志操作按 `<track>/scrum/` 解析（单根或锁根 `.` 时即 `scrum/`）**：
  1. **产品日志与防撞号查号**：每个独立产品维护各自的 `<track>/scrum/ProductBacklog.md`；新开 PBI 编号必须带轨道路径查历史 `git log -p -- <track>/scrum/ProductBacklog.md`（配合本产品 `## 3` 活跃卡与相关历史 tag 附注）取 `max + 1`，严禁不带路径前缀裸查仓根 `scrum/ProductBacklog.md` 导致母子或兄弟产品串号。
  2. **冲刺建夹、规划隔离与独立 IDEO 探索**：活跃冲刺与探索夹分别落于 `<track>/scrum/sprint-NN-<suffix>/SprintBacklog.md` 与 `<track>/scrum/ideo-<suffix>/IdeoBacklog.md`；查最大冲刺号限定 `git log --all --name-only --format= -- <track>/scrum`（配合相关分支与历史 tag），单轨钩子仅统计本产品 `<track>/scrum/sprint-*/` 数量而不受兄弟产品开冲刺影响；规划期 `0 B` 边界同时保护本轨 `<track>/scrum/ProductBacklog.md` 与所有其他轨道 `scrum/`；`stakeholder` 角色卡从本轨 `<track>/scrum/ProductBacklog.md §2.1` 选取；持久规格文档仍统一归入仓根共享 `docs/`。
  3. **收官删夹硬隔离**：Sprint 与独立 IDEO 收官执行 Review 删除活跃目录时，**仅限删除当前锁定轨道下的 `<track>/scrum/sprint-NN-<suffix>/` 或 `<track>/scrum/ideo-<suffix>/`** 并刷新本轨 `<track>/scrum/ProductBacklog.md`，严禁越界触碰仓根或其他子产品的活跃冲刺/探索夹。
  4. **单轨看板与 DSH 多轨暂缓边界**：多轨看板聚合归后续 `PBI-124`，现阶段 `scrum/ScrumBoard.html` 仅服务单根项目或锁定仓根 `.` 的主工作台；任何锁定非根子产品 `<track>` 的会话（含 `Master`、`Supporter` 与收官步骤）严禁生成或覆写仓根 `scrum/ScrumBoard.html`。DSH 侧因 `skill` 工具暂未暴露 `args` 参数，维持现行 `dsh/commitments.js` 向上寻根行为不变，留待后续宿主同步。

## 2. 校准流图（Monorepo 单会话选轨、跨 Worktree 锁轨与轨道化隔离）

```mermaid
flowchart TD
    SS["SessionStart (startup / resume / compact / clear)"] --> TOPO{"已锁 .track 或拓扑判定"}
    TOPO -- "单根 '.' 快车道" --> SINGLE["隐式 mode=single（与 DSH 逐字节同构）"]
    TOPO -- "多轨 / 单非根子产品（未锁）" --> CARD["仅出中立名片（路径｜Product，零 Goal/DoD）"]
    CARD -- "/ideo-scrum:role <path>" --> UPS["UserPromptSubmit 校验路径（漏参/无效 block）"]
    CARD -- "自然语言调 Skill(args='<path>')" --> SK["PreToolUse 校验 args + PostToolUse 注入并写 .fp"]
    UPS & SK --> LOCK["仓外 .track (common_git_dir, product_root) 先写胜出"]
    TOPO -- "已锁 .track" --> LOCK
    LOCK --> ISO["全程仅读 <track>/scrum/（零父抬头；断轨显式报错不回退仓根）"]
    ISO --> GUARD["SubagentStart 注入执行子代理/stakeholder（跳过顾问/Explore）<br/>PreToolUse(start_session) 校验 Active Scrum track: <track|none>"]
    ISO --> OPS["查号 git log -- <track>/scrum/ · 收官仅删本轨活跃夹 · 子轨禁覆写根 ScrumBoard.html"]
```
