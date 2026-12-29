---
name: stakeholder-sandbox
description: "二档隔离沙盒动手体验者 Stakeholder 规则：无需预配的沙盒子会话、可选的 `.claude/agents` 角色卡、盲测人设的 `cwd` 隔离，以及 4 条硬性沙盒红线。"
aliases: ["hands-on experiencer stakeholder", "stakeholder temp sandbox", "four stakeholder sandbox redlines", "Tier-2 stakeholder"]
sources: [RAW-02#1.1, RAW-02#1.2, RAW-02#2, RAW-03#1.2, RAW-06#1.1, RAW-07#1.2, RAW-12#1.2, SGEP-2026.1, S28, S29, S30, S33, S34, S35]
updated: "2026-12-26"
---

# 二档动手体验者 Stakeholder 与沙盒红线

核心 `ideo-scrum` 随插件交付的 `agents/stakeholder.md` 是一档只读评审者（底层工具权限硬锁为只读）；而涉及交互式与运行时 UX 的改动，则需要派出**二档动手体验者**，在一次性的 `%TEMP%`/`$TMPDIR`/`/tmp` 沙盒中亲手完成真实用户任务，并确保对真实仓库与宿主家目录的影响保持 `0 B`。关于 `§2.1` 角色卡、一档边界与召唤规则，见 [[stakeholder-review]]。

```mermaid
flowchart TD
    SUM["召唤 Stakeholder（一张 2.1 角色卡）"] --> SURF{"改动触及什么？"}
    SURF -- "纯文档 / 规则 / 架构" --> T1["一档只读：0 次 Bash 调用"]
    SURF -- "CLI / UI / 视图 / hook / 命令 / 状态 / 安装" --> T2["二档体验者：隔离的 %TEMP% 或 /tmp 沙盒<br/>（零配置子会话或可选的 .claude/agents 角色卡）"]
    T2 --> GUARD["4 条红线：临时副本 + 隔离配置，仓库与 git refs 0 B，<br/>0 次外部写入，0 次真实家目录读写 + 退出时清理临时目录"]
```

## 零配置通用路径、可选项目角色卡与盲测 `cwd` 隔离

- **一档基线（工具权限硬锁只读，`0 B` 改动）**：CC 随插件交付的 `agents/stakeholder.md`、DSH 的 `stakeholder`（`cordis.patch.yml`，见 [[dsh-runtime]]）以及只读的项目读者卡（`*reader*`），一律禁止运行 `Bash`（[[stakeholder-review]]）。[RAW-02#1.1, RAW-02#2, RAW-06#1.1, RAW-07#1.2]
- **二档零配置通用路径（任意仓库，CC 或 DSH 通用）**：无需提前创建任何 `.claude/agents/` 文件，PO 或 SM 即可派出一个全新的隔离 `%TEMP%`/`$TMPDIR`/`/tmp` 沙盒子会话，扮演一张 `<track>/scrum/ProductBacklog.md §2.1` 角色卡，通过 `Bash` 亲手试用产品。**可选的可复用 CC 角色卡**：若项目有需要反复出场的人设，可定义 `.claude/agents/<name>.md` 角色卡，配置 `tools: Read, Grep, Glob, Skill, Bash` 与 `disallowedTools: Write, Edit, NotebookEdit, Agent`。角色卡的 `name` 须与 `SubagentStart` 规则对齐（[[context-protection]]）：在多轨 CC 会话中，`SubagentStart` 会将锁定轨道的承诺注入从业者角色卡（`veteran-user`）与通用的 `ideo-scrum:stakeholder`，同时跳过盲测通配符（`first-time-*`、`*stranger*`、`*reader*`）。因此，在带承诺的会话里做盲测陌生人／读者评审，必须使用按盲测规则命名的 `.claude/agents/` 角色卡，或在**纯公开的 `%TEMP%`/`/tmp` 副本**中运行（不含 `scrum/`、`raws/`、`AGENTS.md`、`.git` 历史或记忆）。另外，由于 CC 会在启动时缓存 `.claude/agents/`，同一冲刺内修改角色卡后须改用全新的 `claude -p` 子会话加载；盲测人设的 `cwd` 应指向那份纯公开的 `%TEMP%`/`/tmp` 副本，确保 `SessionStart` 不会泄漏任何承诺。[RAW-02#2, RAW-03#1.2, RAW-06#1.1, RAW-12#1.2, S30, S34]

## 模式切换、强制的 `## 5. Test` 门槛与四条硬性红线

- **自动模式切换与冻结的 `Test` 门槛**：在纯文档、约定或静态架构类评审中，二档角色卡同样执行 `0` 次 `Bash` 调用（与一档一致）。一旦改动涉及交互式或运行时 UX（CLI 命令、UI／视图、hook／命令、会话／状态持久化，或安装／迁移），`§2.2` 中已冻结的 `## 5. Test` 判据（[[independent-test]]、[[team-and-refinement]]）就必须包含至少一次二档动手体验者的沙盒实跑——仅靠只读代码绝不能替代。[RAW-02#1.2, RAW-02#2, RAW-06#1.1, S29, S33, S35]
- **四条硬性沙盒红线**约束二档的每一次 `Bash` 调用：(1) 一次性工作区必须严格建在 `%TEMP%`、`$TMPDIR` 或 `/tmp` 下，并隔离 `HOME`/`USERPROFILE`、`XDG_CONFIG_HOME`、`GIT_CONFIG_GLOBAL=/dev/null`（Windows 上为 `NUL`）、`GIT_CONFIG_NOSYSTEM=1` 以及应用／工具／插件的配置与数据目录（`CLAUDE_CONFIG_DIR`/`CLAUDE_PLUGIN_DATA` 或临时 DSH profile），确保 `git` 等子进程 CLI 绝不读取宿主全局 Git 配置或家目录文件；(2) 真实检出、worktree 与 `.git` refs 须保持 `0 B` 差异，禁止编辑、暂存、提交、增删分支、打 tag 或 stash——由父会话的 `SM`/`PO` 在前后各采集一次 `git status --porcelain`、`HEAD` 及分支／tag 列表，避免盲测人设接触真实仓库；(3) 严禁执行 `git push` 或 `gh` 命令、网络发布或产生任何外部副作用；(4) **绝不读取或修改**宿主用户的真实家目录配置（包括真实的 Claude/DSH 配置目录、全局 Git 配置、宿主凭据与项目记忆），退出返回内联的命令与输出摘要前，先解除 junction／符号链接，再删除临时沙盒（盲测人设同样禁止通过 `Bash` 或读文件接触内部仓库记录）。[RAW-02#2, RAW-06#1.1, S28, S33]
- 在 `## 5. Test` 或 Sprint Review 阶段，仅 PO 或 SM 可以派发二档体验者实跑（绝不能由施工者派发，见 [[independent-test]]、[[sprint-close-and-retro]]）。它的职责是暴露真实上手时的阻滞感与满意度落差，而非充当单元测试运行器。[RAW-02#1.2, RAW-02#2, RAW-06#1.1, SGEP-2026.1, S30]

## 相关节点

- [[stakeholder-review]]（`roles/stakeholder-review.md`）—— 一档只读 `stakeholder` 与 `§2.1` 角色卡
- [[independent-test]]（`workflows/independent-test.md`）—— 冻结的 `## 5. Test` 交互式 UX 门槛
- [[context-protection]]（`roles/context-protection.md`）—— SM 评审分派与 `SubagentStart`
- [[five-roles]]（`roles/five-roles.md`）—— 五种角色与子代理边界
- [[dsh-runtime]]（`architecture/dsh-runtime.md`）—— DSH 只读 `stakeholder` 挂载
