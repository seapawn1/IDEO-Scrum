---
id: RAW-02
title: "五方角色分工、Master 护上下文与审阅调度、进 What 前拉齐团队与纯传话 Supporter"
captured_at: "2026-12-12T13:12:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
  - "Sprint 45 Scrum Master & Developer (Claude Code)"
  - "Sprint 48 Scrum Master & Developer (Claude Code)"
  - "Sprint 51 Scrum Master & Developer (Claude Code)"
updated_at: "2026-12-24"
status: active-raw
sources:
  - "Sprint 36 PO 结对逐条审定原话 (2026-12-12T11:27–13:00+08:00)"
  - "plugins/ideo-scrum/commands/{master,developer,supporter}.md & agents/stakeholder.md"
  - "旧 commands/*.md 与 details/roles.md @ 0.8.2 剥离并经 PO 校准的编排条款"
  - "references/dsh-superagent-prototype-zh/prompts/{orchestrator,worker}.md"
  - "scrum/ProductBacklog.md PBI-116, PBI-125, PBI-142, PBI-143, PBI-146 & PBI-150"
  - "Sprint 45 (PBI-142) PO 2026-12-22 定调与 Fable 只读 stakeholder (SME & Governance) 第二意见裁定"
  - "Sprint 48 (PBI-143 fb-038, PBI-146 fb-043) PO 2026-12-24 定调（剥离 Master 施工期与非看板 Test 刷看板负担收归 Supporter／按需辅助；Stakeholder 拆分为硬件只读审阅者与隔离沙盒实际体验者两档）"
  - "Sprint 51 (PBI-150 fb-041) PO 2026-12-26 定调（将独立去偏 second-opinion 技能与默认 effort: max 硬件只读 advisor 迁入伴生插件 plugins/ideo-scrum-wiki/，退役借壳 stakeholder 的旧独立角色第二意见节点并将 L1/L2/L3 决策升级边界无损拆入 roles/escalation-tiers.md）"
supersedes_or_tensions:
  - "确立『Master 保护自身上下文窗口』为编排头号铁律，who-gets-which-work 升级为『Master 负责编排与审阅（审阅按需分流给子代理与 stakeholder）』，并将 scrum/ScrumBoard.html 日常派生刷新彻底从 Master 主流程剥离、划归零决策 Supporter 或按需查看时由轻量辅助生成（2026-12-24 PBI-143）"
  - "明确进 ## 2. What 之前由 Master 先把整个团队会话及对应工作树全部拉齐开好"
  - "彻底删除 relay-limits 与任何『Supporter 代做决定』或『仅限 PO 决定』的旧表述：Supporter 仅为 0 决策纯传话通道与杂务助理"
  - "跨插件调用不再写 ../../ 相对路径，直接点名配合插件的组件／模板文件名"
  - "独立去偏第二意见收口伴生插件并拆分 L1/L2/L3 升级节点（2026-12-26 PBI-150 演进自 2026-12-22 PBI-142）：在伴生插件 plugins/ideo-scrum-wiki/ 内置显式召唤的 skills/second-opinion/SKILL.md 与默认 effort: max 的纯 Read 硬件只读 agents/advisor.md（双端随伴生规约层同步启停、关闭后物理零残留，默认请求宿主最高可用推理档位 + max 思考强度），退役旧借壳 stakeholder 的独立角色第二意见节点并将 L1/L2/L3 决策升级红线无损拆入 roles/escalation-tiers.md"
  - "将外部 Stakeholder 评审拆分为『第一档只读审阅者（主插件硬件只读 ideo-scrum:stakeholder 与 public-reader.md，服务纯文档/规约/架构合规与可选 SGEP 角色视角）』与『第二档隔离沙盒实际体验者（本仓 veteran-user/first-time-user 开放 Bash 严守 %TEMP%//tmp 四条硬沙盒红线与真实工作树 0 B diff，下游/DSH 派隔离沙盒体验子会话承载单张 §2.1 角色卡；凡触及交互体感改动 ## 5. Test 冻结门槛必含实际体验者实跑）』（2026-12-24 PBI-146）"
  - "显式优先级保留：本篇 §1.2 中『明确任务范围时禁开多视角 Workflow』早期条文仍由 RAW-08 §1.2（按任务复杂度分层使用 Workflow，废止一刀切封杀）显式优先覆盖"
---

# 02 · 五方角色分工、Master 护上下文与审阅调度、进 `What` 前拉齐团队与纯传话 Supporter

## 1. PO 核心判断与原话理由

### 1.1 角色入口纪律与跨插件直呼其名（`role-entry`）
- **进场先按序加载核心技能**：收到角色命令时，必须先按顺序调用所需核心技能（`master` 与 `developer`：`ideo-kernel → scrum-kernel → sprint-kernel`；`supporter` 与 `stakeholder` Agent：`ideo-kernel → scrum-kernel`；伴生插件启用时跟进加载 `ideo-scrum-wiki:wiki`），加载失败立即停止并如实汇报，不得用裸读文件冒充技能调用。
- **子代理免背大内核**：普通代码搜索（`Explore`）、结构校验、局部方案草拟等工具型子代理**绝不强制预加载三大方法论内核**；只有独立角色会话才按角色入口加载技能。
- **跨插件直接点名组件与模板**（PO `2026-12-12 12:43+08:00` 定调）：`ideo-scrum-wiki` 与主插件 `ideo-scrum` 配合出现，Wiki 中涉及主插件模板或内核时，直接写明调用主插件对应的模板／技能名（如「使用 `ideo-scrum` 的 `product-backlog-template.md` / `sprint-backlog-template.md` / `ideo-backlog-template.md` / `scrum-board-template.html`」），不写跨插件 `../../` 相对路径。

### 1.2 Master 头号生存纪律：死守自身上下文窗口，统筹编排与分层审阅
- **保护上下文是第一要务**（PO `2026-12-12 12:14+08:00` 强烈重申：「首先，Master 一定要保护自己的上下文，因为 Master 是负责编排的对话，保护自己上下文非常重要」）：
  - Master 常驻主检出 `main` 统筹全局，绝不自己下场通读海量业务源码、跑长链外部检索或陷入具体编码细节把上下文撑爆，**亦绝不边推进冲刺边维护刷新 `scrum/ScrumBoard.html`**（PO `2026-12-24` `fb-038` / `PBI-143` 明确纠偏：「Master 边做事边维护看板不可取，应该把职责摘清楚」——日常看板刷新划归独立窗口的常驻秘书会话 `/ideo-scrum:supporter`；单窗口仅开 Master 会话时，用户显式要求查看看板或收官后要求刷新时，由 Master 直接派轻量辅助子代理按 `stateless-board.md` + `board-extraction.md` 生成而无需切角色，非看板冲刺 `## 5. Test` 不再要求核查 worktree 看板）；
  - **派单不替写详设**：向独立 Developer 派工时，传递原始日志／需求锚点、已获准的 `Gate` 范围与简短背景说明（参考 SuperAgent `≤ 30` 词便签精神；并行多线需锁死共用文件接口时附接口清单，明确任务范围时禁开多视角 `Workflow`），把具体实现留给 Developer；
  - **1–2 文件小活直做**：仅涉一两个文件的极小改动由 Master 直接完成，免开重型多会话；一段话能说清简报的独立施工派全新 Developer 会话，必须高度承接既有讨论的派共享上下文 Developer（此类 Developer 同样禁自审）。
- **Master 负责「编排与审阅」，接手 `5. Test` 时必须主动组合子智能体与真实运行态验证工具**（PO `2026-12-12 12:22, 12:43 & 14:20+08:00` 拍板强化 `who-gets-which-work`，`2026-12-24` `PBI-146` 升级双档 Stakeholder）：
  - 默认审阅与 `5. Test` 统筹职责归 Master，**Master 绝不死啃长输出或仅靠静态读代码猜通过，而是为保护自身上下文按改动性质主动挑选并组合验证手段**（自身聚焦承诺／护栏核对与证据汇总落笔）：
    1. 轻量变更、流程合规与承诺对齐 → Master 直接审；
    2. 单测、构建、校验脚本、插件 `validator` 等长输出自动化门禁 → 派**测试／校验执行子智能体**跑完带回退出码与关键证据；
    3. 大体量代码 diff、专项缺陷排查、以及 Master 自己动过手的小改动 → 派干净上下文的 **`review` / 对抗审查子智能体**从零偏见逐项挑刺；
    4. UI、浏览器交互、CLI 或宿主配置挂载等静态阅读证不透的行为 → 调度**浏览器工具、隔离沙箱／临时 profile 等真实运行态／端到端探针**实跑取证；
    5. 产品可用性、文档顺手度与用户满意度落差 → 按改动性质分两档调度 **Stakeholder**（`PBI-146`）：纯文档、规约、架构合规走**第一档硬件只读审阅者**（`ideo-scrum:stakeholder` 或 `public-reader.md`）；凡触及钩子提示／拦阻、斜杠命令与技能触发、`/compact` 续接、多轨选轨、看板／UI、`start_session`、CLI 或安装迁移等交互体感改动，`§2.2` 冻结 `## 5. Test` 门槛须至少包含一路**第二档隔离沙盒实际体验者**（本仓 `.claude/agents/{veteran-user,first-time-user}.md` 或下游／DSH 承载单张 `§2.1` 角色卡的隔离沙盒体验子会话，在 `%TEMP%`/`/tmp` 亲手实跑并保真实工作树 `0 B` diff），纯只读审阅不可替代。
- **伴生插件内置的独立去偏第二意见与 `L1/L2/L3` 决策升级分级（`neutral second-opinion brief`，`2026-12-26` `PBI-150` 演进自 `PBI-142`）**：
  1. **伴生独立载体与升级边界分离**：在伴生插件 `plugins/ideo-scrum-wiki/` 内置按需显式触发的 `skills/second-opinion/SKILL.md` 与纯 `Read` 硬件只读 `agents/advisor.md`（`model: inherit` + `effort: max`，CC 为 `ideo-scrum-wiki:advisor`，DSH 仅在 `Config.rules` 启用时动态挂载只读 `advisor` 预设与子代理工具、关闭后物理零残留；不触碰核心主插件 `plugins/ideo-scrum/` 与静态 `cordis.patch.yml`），同时退役旧借壳 `stakeholder` 的独立角色第二意见节点并将 `L1/L2/L3` 决策升级边界无损拆入 `roles/escalation-tiers.md`；
  2. **去偏打包法**：发起调用前必须剥离既有聊天讨论、己方方案草稿、倾向性铺垫与预设结论，只传入**中立表述的待决问题、硬约束条件与干净的一手原始材料（磁盘绝对路径或剥离立场的客观内联事实）**；
  3. **纯材料举证 `advisor` 与可选 `stakeholder` 角色视角分工**：待决方案反证默认走轻量无内核预载的只读 `advisor`（仅读点名材料、原样引述出处，绝不漫游仓库或越俎代庖拍板）；当需要特定利益相关者人格视角时，仍可召唤第一档只读 `ideo-scrum:stakeholder` 并显式指派 `ProductBacklog.md §2.1` 角色卡、`Subject matter expert (SME)` 或 `Governance` 身份；
  4. **默认最高可用推理档位 + `max` 思考强度**：宿主无关策略默认请求**宿主最高可用推理档位 + `max` 思考强度**并支持单次指令覆盖——Claude Code `Agent` 默认显式传 `model: "fable"`（支持 `fable|opus|sonnet|haiku` 四原生短别名，越界或不可用立即诚实停步询问、零静默回退）与 `effort: "max"`；DSH `advisor` 工具走宿主 `modelSelection` 路由（不硬编码 Claude 专有别名，亦不在不支持模型上盲传触发 `UNSUPPORTED_REASONING_EFFORT` 的静态参数；按 `model-alias readback` 披露限制、不虚报底层模型）；
  5. **遵循 `RAW-01 §1.2` L1/L2/L3 决策边界（`roles/escalation-tiers.md`）**：L1 PO 在场直接问 PO；L2 全权且 PO 不在场的授权内不确定权衡由 Master 征求去偏反证后拍板并在日志记明采纳／否决理由；L3 红线事项先汇总去偏利弊与推荐方案后硬停升报 PO（沉默或超时永不授权 L3）。
- **跨项目汇总边界（`one-scrum-master`）**：每个项目由一个本项目专属的 Master 会话统筹各角色；跨项目之上的会话只做状态汇总，事实只存各项目自己的 `scrum/` 日志。

### 1.3 进入 `## 2. What` 之前：由 Master 先把整个团队与工作树开齐
- **团队与工作树前置拉齐**（PO `2026-12-12 13:00+08:00` 明确增补：「在 `What` 之前要把整个团队开好，各种工作树也都得开好，这个交给 Master 去做」）：
  - 一旦 `## 1. Why` 定标过门、判断本期需要独立 Developer（或协作者）参与，**在正式展开 `## 2. What`（`2.1 Map` / `2.2 Refinement`）之前，由 Master 负责先把整个团队会话拉起来，并把对应的隔离 Git worktree（`.claude/worktrees/`，核对追平本地 `main`）全部建好就位**；
  - 这样 Developer 从 `What` 一开场就在场参与精化与 `Size` 评估，彻底根除「Master 闭门定完 `What` 再二传失真」和「中途临时切 worktree 乱目录」的顽疾。
  - 当人类 PO 亲自参与构建时，按 `po-as-developer` 以联合 Developer 身份在场共同拟定 `How`。

### 1.4 Supporter = 0 决策纯传话通道与无源码杂务助理（彻底删除 `relay-limits`）
- **厘清历史错位，彻底去决策化**（PO `2026-12-12 12:22–12:43+08:00` 纠偏拍板）：
  - 以前曾把部分高权限挂在 Supporter 名下是错位——**真正能代 PO 拍板一切决定的是 Master，Supporter 可以完全不做任何决策，它只是一个纯传话系统与无决策杂务助理**。
  - **问题分流新规则（取代旧 `ask-the-po` 与旧 `relay-limits`）**：
    1. 角色本职内的技术／执行问题 → 角色自行决定；
    2. 流程、范围、过门乃至任何需要上级拍板的问题 → 找 **Master**（PO 能决定的事，获授权 Master 都能决定；未获放权时由 Master 请示 PO）；
    3. 当 PO 直接跟 Supporter 对话发消息时 → Supporter 把 PO 原话（附时间与会话出处，记作 `PO (via Supporter): <原话>`）忠实转交给 **Master**（或对应 **Developer**），涉及决策的一律由 Master 拍板统管；彻底删除旧 `relay-limits` 特权白名单条款。
  - **日常杂务范围**：承担从 Master 主流程剥离出来的单根／根轨无状态 `scrum/ScrumBoard.html` 日常派生刷新职责（`PBI-143`）、按 PO 或 Master 指示把已敲定的条目变动整理进 `<track>/scrum/ProductBacklog.md`、从日志忠实汇总进展、解答插件机制（绝不改产品源码、绝不排优先级、绝不审增量、绝不冒充外部新鲜视角）。

## 2. Developer 与双档 `Stakeholder`（只读审阅者 vs 隔离沙盒实际体验者）的硬边界

- **Developer（SuperAgent Worker 纪律）**：
  - 独占 `Size` 估算、`## 3. How` 轻量涌现方案、不进增量的低保真 `Prototype ↔ Test`、`## 4. Increment` 代码构建与交接记录（工作树施工期严禁暂存或改动 `ScrumBoard.html`）；
  - **严守授权范围、超范围显式退单（`handback`）与第 5 章前硬停手留白**（PO `2026-12-12 14:18+08:00` 专门强调：「`Test` 和 `Increment` 分开做是对的，很多时候 `Dev` 自己全给做完了，这是不对的」）：在当期约定范围与 `Gate (How → Increment)` 授予的 git 边界内施工；发现计划外工作或阻塞立即上报 Master / PO（新工作先登记 `ProductBacklog.md` PBI 再议去留），绝不做 A 顺手私做 B；写完第 4 章（含开发者自检）并按授权提交后**必须保持 `## 5. Test` 留空并立即停手交回 Master**，严禁跨章填写第 5 章或私派子代理代跑正式 `Test`。
- **双档 `Stakeholder`（`2026-12-24` `PBI-146` 定案，主插件 `agents/stakeholder.md` 保持硬件只读 `0 B` 不动）**：
  - **第一档「只读审阅者（Read-Only Reviewer）」**：主插件单源硬件只读 `ideo-scrum:stakeholder`（CC 仅开 `Read, Grep, Glob, Skill`，禁 `Write, Edit, NotebookEdit, Bash, Agent`；DSH `preset-stakeholder` `write: false, edit: false, maxDepth: 1`）及本仓 `.claude/agents/public-reader.md`，服务纯文档、规约、架构合规审阅与显式指派身份的 SGEP 角色视角（没给身份先停下追问）；
  - **第二档「隔离沙盒实际体验者（Hands-on Experiencer）」**：覆盖一切涉及交互与运行态体感的改动（CLI 命令、UI／视图、钩子／斜杠命令、会话与状态持久化、安装迁移等）——零前置通用路径是向隔离沙盒体验子会话传入单张 `<track>/scrum/ProductBacklog.md §2.1` 角色卡在 `%TEMP%`/`$TMPDIR`/`/tmp` 亲手试跑；高频复用项目亦可在 `.claude/agents/<name>.md` 定义可选体验角色卡（如本仓 `.claude/agents/{veteran-user,first-time-user}.md`，保留原 `name` 守住 `commitments.sh` `SubagentStart` 向熟手及多轨通用 `ideo-scrum:stakeholder` 注入锁定轨道承诺、对 `first-time-*`/`*stranger*`/`*reader*` 跳过承诺注入的盲测分流契约；因此在带承诺上下文的会话中做陌生人／读者盲测须用盲测命名 `.claude/agents/` 角色卡或在不含内部 `scrum/`、`raws/`、`AGENTS.md` 与 `.git` 历史的公开产物 `%TEMP%` 副本中运行，全新 `claude -p` 盲测子会话的 `cwd` 亦须指向该公开 `%TEMP%` 副本以防顶层 `SessionStart` 泄漏内部承诺）。体验角色卡开放 `Bash`（仍禁 `Write, Edit, NotebookEdit, Agent` 直改源码），纯文档召唤时调用 `0` 次 `Bash`，交互体感召唤时严守**① `%TEMP%`/`$TMPDIR`/`/tmp` 一次性目录配隔离 `HOME`/`USERPROFILE`、`XDG_CONFIG_HOME`、`GIT_CONFIG_GLOBAL=/dev/null`（Windows `NUL`）、`GIT_CONFIG_NOSYSTEM=1` 及隔离应用／工具／插件配置与数据目录实跑（防 `git` 等子进程隐式读取宿主 `~/.gitconfig`）、② 真实工作树与 Git 引用 `0 B` diff（零提交／建删分支／打删标签，由父协调会话 SM/PO 在派发前后独立核验 `git status --porcelain`、`HEAD` 与分支／tag 列表不变，盲测角色全程不碰真实仓库）、③ 严禁执行任何 `git push` 或 `gh` 命令及任何外部写操作、④ 严禁读取或改写宿主真实家目录（`~/.claude`、`~/.dsh`、`~/.gitconfig`、凭据、记忆）并在返回前先解 junction 再清理临时沙盒、内联回报运行证据摘要**四条硬沙盒红线；
  - 施工途中任何角色均可唤起第一档只读 `stakeholder` 拿早期反馈，**正式 `## 5. Test` 与 Sprint Review 仅限 PO 或 Master 唤起（触及交互体感改动时必含至少一路第二档实际体验者实跑），施工者严禁自唤**；
  - **Master 与 Developer 共用形成性反证边界（`PBI-142`、`PBI-150`）**：Developer 在 `## 3. How` 技术选型或 `## 4. Increment` 施工期遇到重要技术不确定性时，同样可按去偏打包法唤起伴生 `second-opinion`（只读 `advisor`）或第一档只读 `ideo-scrum:stakeholder`（如 `Subject matter expert (SME)`）作**设计／施工期形成性参考**，但**严禁以此替代 `## 5. Test` 正式独立审阅（`reviewer-required`）**，且凡触及范围、AC、用户可见品味或跨角色流程规约的取舍仍须交回 Master / PO 裁决，严禁借第二意见越权改范围或 AC。

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 |
| --- | --- |
| Master 头号铁律是保护自身上下文；审阅由 Master 统筹并按需调度 `review` 子代理与 `stakeholder` | Sprint 36 PO 原话（`2026-12-12T12:14–12:43+08:00`）、`FB-006` |
| 进入 `## 2. What` 之前先由 Master 把整个团队会话与各 worktree 全部开好 | Sprint 36 PO 原话（`2026-12-12T13:00+08:00`）、`MEMORY: refinement-summon-all-roles, developer-owns-worktree` |
| Supporter 定位为 0 决策纯传话系统与杂务助理；删除旧 `relay-limits` 与「仅限 PO 决定」 | Sprint 36 PO 原话（`2026-12-12T12:22–12:43+08:00`） |
| `po-as-developer`、1–2 文件小活 Master 直做、短简报新 Dev vs 重上下文共享 Dev 禁自审 | Sprint 36 PO 逐条确认（`2026-12-12T12:22–12:43+08:00`）、`details/roles.md` |
| 跨插件直呼主插件组件与模板文件名、子代理不强制预加载三大方法论内核 | Sprint 36 PO 原话（`2026-12-12T11:27 & 12:43+08:00`） |
| 伴生内置去偏 `second-opinion` + 默认 `effort: max` 只读 `advisor`、宿主最高推理档位、拆分 `roles/escalation-tiers.md` 及 Dev 仅限形成性参考 | Sprint 45（`2026-12-22`、`PBI-142`）与 Sprint 51 PO 定调（`2026-12-26`、`fb-041`/`PBI-150`） |
| 摘除 Master 施工期与非看板 `## 5. Test` 刷看板负担收归 `Supporter`／按需查看；Stakeholder 拆分为硬件只读审阅者与 `%TEMP%`/`/tmp` 隔离沙盒实际体验者两档 | Sprint 48 PO 定调（`2026-12-24`、`fb-038`/`PBI-143` & `fb-043`/`PBI-146`） |
