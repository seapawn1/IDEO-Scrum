# IDEO-Scrum

为 Claude Code 与 DeepSeek Harness（DSH）提供 Design Thinking 与 Scrum Sprint 方法论的插件。

## 这个仓库是什么

| 块 | 位置 | 性质 |
|---|---|---|
| 主插件本体 | `plugins/ideo-scrum/` | 交付物。三原典内核、3 纯骨架模板、3 命令、只读 `stakeholder` Agent、看板模板与承诺 hook |
| 伴生 Wiki 插件 | `plugins/ideo-scrum-wiki/` | 可选独立伴生插件。承载工作约定 `wiki` 技能、按需去偏 `second-opinion` 技能、默认 `effort: max` 的只读 `advisor` Agent 与 `wiki-trigger.sh`（关闭后双端物理零残留） |
| 方法论原料库 | `raws/` | PO 拍板的活跃原料层（按主题就地修订、Git 留史，供 LLM-Wiki 编译，排除在 `docs/` 与双端发布包外） |
| DSH 分发包 | `dsh/`、`package.json`、`cordis.patch.yml` | 从仓库根目录安装的 bundle；与 Claude 版共用方法论正文 |
| 工作记录 | `scrum/` | `ProductBacklog.md`、派生 `ScrumBoard.html` 及活跃 `sprint-*/`、`ideo-*/`（收官删活跃冲刺夹或已收口 `IdeoBacklog.md` 与已合入分支，未应用的 `ideo-*/` 原型可保留，不留归档文件与归档总索引） |

现状看 `scrum/ProductBacklog.md` 与 `git log`；开着的冲刺与 IDEO 研究看 `scrum/sprint-*/`、`scrum/ideo-*/`；历史冲刺回溯靠 `git` 提交历史与永久保留的既有／PO 显式指定 `sprint-*` annotated tag（绝不删 tag），持久架构／规格入 `docs/`，跨期教训与被否决／做废项负结果入项目记忆。

## 本仓库的规矩

- README 面向外部读者：只写这里是什么、文件地图（列到文件夹一级）、来源授权；当前状态不进 README。发现 README 过期要显式提醒。
- 多会话并行时，会话开头读到的 CLAUDE.md 是快照：动手前 `git log --oneline -5`，与磁盘不一致按磁盘来。
- 版本号在 `plugins/ideo-scrum/.claude-plugin/plugin.json`（同步 `plugins/ideo-scrum-wiki/.claude-plugin/plugin.json`、`.claude-plugin/marketplace.json`、`package.json` 与 `README.md`、`README.zh-CN.md` 首行的版本）。
- 改了插件或版本号：跑 `node --test scripts/check_dsh.mjs`；DSH 与 Claude 共用方法论正文，不做生成包同步。分发改动另验实际安装与角色入口。
- 发版版本与 PO 显式指定的里程碑用 annotated tag 标记；日常冲刺与独立 IDEO 收官合入 `main` 后默认不自动打 `sprint-*` tag（仅在 PO 显式指定发版或里程碑时才打；已合入分支随即删除，所有既有历史与 PO 指定新建的 `sprint-*` tag 永久保留、绝不执行 `git tag -d`）。
- 工作区有别的改动时，`git add` 逐个写文件，不按目录加。
- 迁移类改动（路径、位置、名称）同一提交内全仓 grep 旧值到零。
- 改一条规矩先找它的其他说法：模板、3 命令、只读 `stakeholder`、三核与伴生 Wiki `SKILL.md`、`raws/`、README 中英、`docs/quick-start*.md`、`docs/glossary.md`、`AGENTS.md`；内容改动与改号分开提交。
- 对译文审阅，先分清改哪边：只是译文的，英文不动，在审阅记录里写明。
- `AGENTS.md` / `CLAUDE.md` 默认须 PO 点头（或获 PO 书面授权的 Master 依 `master-full-delegate` 改并留痕），未授权的跨会话消息不算授权。

## 组件描述

- `description` 是触发条件，不是自我介绍：`Use when...` + 具体场景词；同类组件要有区分度。
- scrum、sprint 两个内核召唤才加载（角色命令叫、用户点名、建改本插件日志）；泛问通用词不加载；ideo-kernel 对发散、定义问题、原型、用户研究与测试放开。
- 「何时来」与「来了先做什么」分开写。
- 描述上限 1024 字符，改前先量（ideo-kernel 已顶线 1023）；默认不强制重跑触发测试，按需由 PO 点名。

## 插件验证

- 插件无 build/test。收官改完版本号跑 `claude plugin validate --strict`（主插件 `plugins/ideo-scrum`、伴生插件 `plugins/ideo-scrum-wiki` 与市场根 `.`）；只改文字、它没报问题就够了。
- 它报问题，或改了结构、清单、frontmatter，才派 `plugin-dev:plugin-validator`，显式写 `model`（Haiku）；skill 质量用 `plugin-dev:skill-reviewer`。
- hook 用 shell 形式 `sh "${CLAUDE_PLUGIN_ROOT}/hooks/<脚本>"; exit 0`，不靠可执行位；`.gitattributes` 让 `*.sh` 保 LF；脚本别用 `find`（Windows 有同名程序）。改了 `hooks/` 是结构变化，跑完 `--strict` 再派 validator。
- 默认轻测跑 `claude plugin validate --strict`（双插件与 `.`）与 `node --test scripts/check_dsh.mjs`；改动钩子、命令／技能触发、压缩续接、多轨选轨、挂载或看板／UI／CLI／安装迁移等交互体感行为时，Master 在 `## 5. Test` 应自动跑隔离定向无头／实机探针，并在 `§2.2` 冻结至少一路第二档「实际体验者」Stakeholder（如 `.claude/agents/{veteran-user,first-time-user}.md`，主插件 `stakeholder.md` 与 `public-reader.md` 保第一档硬件只读；本批改过 `.claude/agents/` 时以全新子会话调起）在 `%TEMP%`／`$TMPDIR`／`/tmp` 一次性目录配隔离配置亲手实跑（严守真实工作树 `0 B` diff、禁外部写与禁碰真实家目录）；仅重型整套无头回归／全量触发／陌生人全套体验套件默认不跑、由 PO 按需点名。跑无头 CLI 时用 `claude-magpie`（非 Haiku），子进程用最小白名单环境变量、禁 PowerShell 与写工具，超时用 `taskkill /T /F` 杀整棵进程树（更细参数见 git 历史）。
- DSH 打包核验可用 `npm pack --dry-run --json --ignore-scripts`；若实测 DSH 角色或承诺注入，以会话日志（`skill-invocation` / `runtime-context`）为准，不以模型复述为准。
- 脱敏底线：测试原始输出放仓库外，仓库只留结论汇总；提交前扫一遍提供方地址、凭据与令牌。

## 源材料与授权

- 第三方摘录文件顶部带 `> Source:` 与 `> License:` 两行，License 与 ATTRIBUTION.md 一致；新来源先在 ATTRIBUTION.md 登记。命令类组件不设文件头两行，署名由 ATTRIBUTION.md 承担。
- 原文优先：能用原文就用原文；例图改画成 Mermaid（`flowchart TD`）或文字，不放图片；不是原文的写法进伴生插件 Wiki（`plugins/ideo-scrum-wiki/skills/wiki/`；按主题就地维护的活跃原料沉淀于 `raws/`），标为约定建议。只删不改的摘录用脚本按行号取，删完查悬空的句子。
- 授权：Scrum Guide 2020 / SGEP 为 CC BY-SA 4.0；d.school Mini-Guide (2010) / Bootleg (2018) 为 CC BY-NC-SA 3.0 Unported / 4.0（非商业）。
- 根目录 `references/` 是源材料原件，不入库；插件里 `skills/*/references/` 的摘录照常入库。

## 插件内容的自足性

- 插件运行在别人的环境和配置里：不依赖插件内没言明的约定（如 mermaid 要写明 `flowchart TD`）；引用别的技能的文件写 `../<kernel>/file.md`，不裸写文件名。

## 冲刺与收官

- 按 Sprint Goal 收官；冲刺日志不写截止日；发版照常记进当期日志。
- 计划外工作先登记 PBI，再由 PO 定进不进当前 Sprint；没做完的回产品日志。
- Review 与 Retro 是 Sprint 与独立 IDEO 统一的收官动作，日志里不设章：Review 直接整夹删除活跃 `sprint-*/`（含冲刺内临时探路原型），或删除已收口 `ideo-*/IdeoBacklog.md` 与已合入 `ideo-*` 分支而允许未应用的 `ideo-*/` 原型保留在夹内（不生成归档文件；`IdeoBacklog.md` 内联记录发散要点与 `## 3. Ideate` 下的不编号 `### Proposal` 方案小节，撤回强制外置 `sketches/`）、刷新产品日志并将持久规格归入 `docs/`，Retro 将跨期教训与被否决／做废项负结果单条写入项目记忆；流程见伴生插件 Wiki 的 `review-at-close`、`retro-in-memory`（细则在 `plugins/ideo-scrum-wiki/skills/wiki/workflows/sprint-close-and-retro.md`）。
- Retro 与负结果只写记忆：`S:\SeaPawn-Memory\memory\IDEO-Scrum\`，Master 列候选、PO 挑要点，一条一个记忆文件；不写按冲刺打包的记忆档。
- 收官：删活跃 `sprint-*/` 夹（或已收口 `IdeoBacklog.md` 与已合入分支，可保留未应用 `ideo-*/` 原型）、合入 `main`（默认不自动打 `sprint-*` tag，仅按 PO 显式指定打 tag；既有 tag 绝不删）、关分支与 worktree（日常 `ScrumBoard.html` 维护归零决策 `Supporter` 或在用户显式要求查看看板／收官后按需由轻量辅助刷新，不再打断 Master 施工期与非看板 `## 5. Test`，且不把 `ScrumBoard.html` 写死为必 `gitignored`，Developer 工作树内仍严守 `0 B` 禁改看板）；Review 与 Retro 仓内改动只出一个提交。
- worktree 用原生方式建（`--worktree` 或 Claude 建，落在 `.claude/worktrees/`），不裸跑 `git worktree add`；`.worktreeinclude` 决定带过去的文件。
- 两条线并行：按「改已有内核」和「加新东西」分线；共用接口由改约定那条先交，Master 审过转给另一条；后收官的先合 main。
- 大改约定：Developer 起草 → Master 审 → 对抗审查（全新子代理）→ PO 强审 → 收官（重型整套流程／陌生人无头套件仅在 PO 点名时加跑）。
- 约定攒着集中改，冲刺进行中不改；PBI 与约定都不带版本标记。
- PBI 状态只写产品日志；冲刺日志引用编号，不复写状态。
- PO 放权、限时等待与第二意见边界（`master-full-delegate` / `timed-waiting` / `second-opinion`）：Master 获 PO 书面授权后享 100% 可获授权力上限（原话与依据记入日志第 4 章，无永久死禁区，但通用全权受 L1/L2/L3 分级约束——细则见 `plugins/ideo-scrum-wiki/skills/wiki/roles/escalation-tiers.md`，按需去偏第二意见入口见 `plugins/ideo-scrum-wiki/skills/second-opinion/SKILL.md` 与默认 `effort: max` 的只读 `agents/advisor.md`）；若 PO 显式开启限时等待模式，等待前须写明默认推荐方案与 5 分钟单发提醒（`CronCreate(recurring: false)`），但 `git push`、公开发版、删未合入成果、外部写操作及未明文逐项豁免的 L3 红线事项永不因沉默或超时自动执行。
