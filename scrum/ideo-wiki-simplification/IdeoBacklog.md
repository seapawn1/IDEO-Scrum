# IDEO Backlog — wiki-simplification

> Opened: 2026-12-29T01:31:00+08:00 | Question: 面向多项目、多 AI 角色日常协作，伴生 Wiki 该保留哪些真护栏、砍掉哪些繁琐规则，并以怎样的极简骨架组织，才能让 AI 按需查准、按情境灵活执行，而不再机械套流程？ | For: ../ProductBacklog.md | Owner: SeaPawn + Scrum Master
> Now: Close（分支 `ideo-wiki-simplification`）— PO 拍板终止公私混装，将个人工作约定技能移出公开仓至 `seapawn-plugins`、`IDEO-Scrum` 回归纯粹状态；进入统一 Review + Retro 收口并转向冲刺
> Waiting for PO: None

## 1. Empathize

### 选用方法

- **Scope the Challenge**（Empathize，`methods/scope-the-challenge.md`）：PBI-154 下游牵动 `raws/`、`wiki_lint.py`、DSH 分片及 PBI-153/141/152，先聚焦「AI 查阅与 PO 协同体感」这一表面层，暂缓底层管线细节。
- **Interview for Empathy**（Empathize，`methods/interview-for-empathy.md`）：围绕具体发生过的跨项目场景、绕道做法与直觉取舍与 PO 对话，不先抛方案、不追问泛泛的「通常」。

### Scope the Challenge

| 维度 | 内容 |
| --- | --- |
| **Stakes（赌注）** | 若只做表面瘦身而不厘清「真护栏 vs 情境建议」，AI 仍会机械照搬或丢失关键收尾/工作目录指引，并拖累下游 PBI-153/141/152 返工 |
| **Urgency & Stuckness** | 现行伴生 Wiki 达 29 文件 / 161 KB（加 `raws/` 共 44 文件 / 390 KB），维护与阅读成本过高，阻塞后续多项 PBI |
| **聚焦表面（Surface）** | ① AI 角色（Master / Developer / Supporter）在真实工作中按当下动作查阅规约的体感与遵循度；② PO 在多项目日常与 AI 配合时的顺手度与纠偏负担 |
| **暂缓底层（Deferred）** | `raws/` 原料库去留细节、`wiki_lint.py` 校验改写、DSH 分片适配与 CI 脚本（待骨架与取舍原则清晰后倒推） |

### 现行 27 节点纯客观盘点（磁盘实测，2026-12-29）

1. **体量与挤压密度**：Wiki 共 **29 文件 / 1,226 行 / 160,970 B**（均值 5,551 B/文件；`workflows/` 11 篇 60.2 KB、`roles/` 7 篇 40.6 KB、`artifacts/` 6 篇 35.4 KB、`architecture/` 3 篇 14.5 KB、入口 2 篇 10.4 KB）；配套 `raws/` 15 文件 / 230 KB。因自设单文件 `<= 6,144 B` 上限，**27 节点中有 9 篇贴顶 98.6%–99.9%**（如 `context-protection.md` 6,138 B、`ideo-discovery-and-prototypes.md` 6,136 B），全库出现 **54 条超 500 B 单行长句**（最长单行 1,467 B）。
2. **日常任务跨页跳数**：全库 **539 处 `[[wikilinks]]`**；按 `SKILL.md → _index.md → [[links]]` 路径，**跑完一次普通 Sprint 需跨 16–17 个 Wiki 文件**，收官一次 Sprint 需跨 **8–10 个文件**，改产品日志+刷新看板需 **8 个文件**，一次授权/升级判断需 **7 个文件**。
3. **刚性用词与机械触发点（实证）**：
   - `independent-test.md:16,21` & `stakeholder-sandbox.md:28`：默认句把 5 层验证打包，并对任意 CLI/UI/hook/command/状态/安装改动硬性要求至少一路 `%TEMP%` 沙盒实跑。
   - `sprint-close-and-retro.md:33`：硬写 `never ... CLAUDE.md/AGENTS.md`，将 Retro 锁死在 memory。
   - `context-protection.md:19-21,27`：除 1–2 文件微改外默认走 `Workflow` 管线；连 1–2 文件 SM 直改也强制派新 review 子代理；改 DoD/规则必派只读 persona 子代理。
   - `stage-gates.md:29,31` & `sprint-setup-and-splitting.md:17`：30 分钟小冲刺也要求过完 5 道 Gate；每次进阶段与压缩后都要求重读完整 `events/` 与 `references/`。
   - `ideate-brainstorm-chain.md:11,30`：所有 `Ideate` 均要求先跑 d.school brainstorm 且禁止读现仓源码（含存量改造 `## 3. How`）。
   - `increment-and-handback.md:15-16`：无论大小每次施工均要求完整 preflight。
4. **仓私有内容与考古噪音（公私混杂）**：通用插件 Wiki 中含 **`RAW-01..12` 溯源标记 1,033 处**（28/29 文件）、内部冲刺号 **`S28..S37` 418 处**（26/29 文件）、历史退休日 **`(was X until YYYY-MM-DD)` 20 处**（12/29 文件），并混入大量本仓私有细节（`dsh/index.js`、`ToolResultPruner`、`dsh plugin add`、`commitments.sh`、`wiki-trigger.sh`、`.panel { min-width: 0 }`、`board_check`、`raws/` 维护、`veteran-user`、7 篇原创 MIT 与 `ATTRIBUTION.md` 跳数等）。
5. **跨层与库内重复**：角色加载顺序、SM/Dev/Supporter/Stakeholder 守则、`Ideate` 链条与必读源文规则已存在于主插件 `commands/` 与三核 `SKILL.md`，Wiki 重复表述；库内亦有规则在 2–4 篇相邻节点反复复述（如第二档沙盒 4 处、L3 停手红线 4 处）。
6. **主插件中不存在的 9 类高价值跨项目实操资产（独存于 Wiki）**：
   - Worktree / 1:1 分支绑定、SM 留 `main`、Dev worktree 零改 PB/看板、逐文件 `git add` 与并行冲刺防冲突；
   - 跨会话磁盘交接（`Now` / `Waiting for PO`、等 `idle` 再跨树写、压缩重读磁盘）；
   - 建验分离（Dev 留空 Ch 5 硬停手、返工期不动已写 Ch 5、冻结 SHA 证据）；
   - 5 道 Gate、书面授权与 L1/L2/L3 升级边界（沉默不授权 L3）；
   - 可选定时等待（`CronCreate` 软门禁与 L3 熔断）；
   - 无归档收官（删活冲刺夹、保留未应用 `ideo-*/` 原型、Git 历史 `max+1` 编号、先归档子会话再删 worktree、解绑 junction、`push` 前核远端 tag 与脱敏）；
   - SM 上下文保护（短 brief、串行重活）与 Supporter 原话转述格式；
   - 沙盒实跑安全红线（隔离 temp HOME/config、真实仓 `0 B` diff）；
   - 多轨选轨锁与看板 `.` 相对路径启动 / 3 列 `How` `✓` 约定。

### PO 访谈记录（2026-12-29T01:36:51+08:00）

1. **最繁琐的一次——过度提示反而把 AI 变笨、拉满全套测试**：
   - 场景：测试阶段明明可以按改动 `diff` 的大小/风险来挑测试方案，但 AI 几乎每次都上全套（Stakeholder 审一次 + Codex review 一次 + 端到端实跑），极其麻烦。
   - 原话核心：「感觉就是被他的提示词误导的，但如果是 AI 自己做，他很有可能是能想明白这个事情的。」
2. **关掉 Wiki 最怕 AI 做乱的几类事（自然想到的真底线）**：
   - 文件提交与开工作树（Git / worktree 纪律）——AI 没明确约定容易弄不明白；
   - 角色的分类与边界；
   - Master 授权尺度（「master 我给他授权，他能不能要我全部的权限」）。
3. **跨项目体感与共创筛选诉求（「太详细以至于连 PO 都记不住」）**：
   - 现行细节过多，PO 本人一时也想不起来具体哪些条款在别的项目水土不服；
   - PO 计划将一份仓外中译版放到 `scrum/ideo-wiki-simplification/` 下一起过目，标记「重要留 / 不重要丢」；同时强调 v1 不必纠结逐句极致微调（后续可迭代），**关键是先定好「怎么选」的筛选原则**。
4. **最劝退的硬锚点——Token 体积**：
   - 原话核心：「最劝退就是实在太多了，我的天哪，占的 token 太多了。我觉得最少要减百分之 80 的 token。」
   - 换算量级：现行 Wiki 161 KB（29 文件）→ **至少削减 80%，目标总量 ≤ ~32 KB**。
5. **工作材料就位（2026-12-29T01:39:29+08:00）**：已将 PO 的完整中译阅读本（30 篇：`README.md` + 29 篇 `v0.10.2` 全量中译，原 `S:\SeaPawn\notes\ideo-scrum-wiki-zh\`）剪切移入 `scrum/ideo-wiki-simplification/ideo-scrum-wiki-zh/`（探索期临时阅读本，收官时不并入 `main`）。
6. **分工与方向拍板（2026-12-29T01:43:37+08:00）**：
   - **明确两步分工**：**内容取舍（留哪些方法论约定、丢哪些）由 PO 亲自把关**（PO 最懂自身方法论与跨项目手感，不交 AI 代筛）；**`wiki` Skill 的极简骨架设计（文件层级、入口方式、按需查阅与防误导结构）交给本次 IDEO 探索出方案**。
   - **`raws/` 倾向**：可保留作为未来决策参考，但倾向与 `docs/` 合并（不再绑死在运行时 Wiki 正文里制造 `[RAW-NN]` 考古噪音）。

### 双端宿主客观边界（磁盘核验，`dsh/chunks.js`、`dsh/index.js`、`wiki-trigger.sh`）

| 约束 | 实测值 / 机制 | 对新骨架的直接含义 |
| --- | --- | --- |
| **DSH 剪枝阈值** | `DSH_PRUNER_THRESHOLD_CP = 8,192` cp；`DEFAULT_CHUNK_BUDGET_CP = 7,200` cp | `SKILL.md` 保持单分片（≤ ~6,500–7,000 cp）免拆 `wiki-2`；任何按需 `Read` 的子文件若 `< 8,192 cp` 也天然免疫 DSH 剪枝 |
| **DSH 首轮预载** | 角色入口首轮直接注入 `ideo-kernel` + `scrum-kernel` + `wiki` 的 `SKILL.md` | `SKILL.md` 越精炼，每次 DSH 会话首轮就越省 token |
| **Skill 描述上限** | CC ≤ 1,024 字符；DSH 目录 ≤ 500 cp（`DSH_CATALOG_MAX_LENGTH`） | `description` 控在 ≤ 500 cp 可双端同源免维护覆盖文案 |
| **CC 唤起与卸载** | `wiki-trigger.sh` 在加载 `scrum-kernel`/`sprint-kernel` 后与 `compact` 后唤起 `ideo-scrum-wiki:wiki`；关闭插件零残留；主插件零反向耦合 | 新骨架只需保留 `skills/wiki/SKILL.md` 入口名（及同目录按需相对路径子文件），无需动主插件 |
| **伴生共存边界** | `plugins/ideo-scrum-wiki/` 另含独立 `skills/second-opinion/` 与 `agents/advisor.md` | 新骨架只重构 `skills/wiki/`，不干扰 `second-opinion` 与 `advisor` |
| **PO 体积锚点** | 至少削减 80% token（现行 161 KB → 目标 **≤ ~32 KB** 总量） | 骨架本身脚手架必须极薄，且支持 PO 后续亲手填入/迭代筛出的规则 |

Gate (Empathize → Define): 2026-12-29T01:44:28+08:00 — PO 确认两块核心聚焦（PO 亲自逐步定内容去留与重要度；本次 IDEO 专攻极简 `wiki` Skill 框架方案），进入 Define

## 2. Define

### 选用方法

- **Point of View**（Define，`methods/point-of-view.md`）：将 Empathize 的实测事实与 PO 真实体感浓缩为「用户 + 需求 + 反直觉洞察」，锁定正确的问题锚点而不夹带实现方案。
- **How Might We Questions**（Define，`methods/how-might-we-questions.md`）：从 POV 拆出 5 个不绑死解法的开放式发散入口。
- **Design Guidelines**（Define，`methods/design-guidelines.md`）：将核心发现转译为与具体目录形态无关的设计准则，供后续 Ideate 独立骨架发散与 PO 品味碰撞作硬标尺。

### 2.1 Point of View

| User | Need | Insight |
| --- | --- | --- |
| 多项目日常指挥多个 AI 角色的 solo PO（及按需查规约的 AI 伙伴） | 让 AI 稳守易错底线（提交、工作树、角色分类、授权上限），同时凭常识处理情境工作，且 PO 能轻松亲手增删迭代 | 161 KB / 29 篇的过度细化不仅消耗巨量 token、让 PO 也记不全，反而误导并覆盖了 AI 自己的常识判断（把可按 diff 选的测试逼成全套） |

**We met** 在多项目日常里指挥多个 AI 角色（Master / Developer / Supporter）协作、并亲自把关方法论边界的 solo PO（以及按需翻阅这套规约干活的 AI 会话）。**We were surprised to notice** 现行 161 KB / 29 篇伴生 Wiki 原意是免去反复口述，结果却因为把情境做法写成普适指令、混入上千条仓内考古细节并切得过碎，反倒把本来靠常识就能按改动大小选测试方案的 AI 误导成了每次跑满 Stakeholder + Codex + 端到端的机械执行者，且细到连 PO 本人都无法在脑中把握全貌。**We wonder if this means** AI 协作者真正缺的不是一本事无巨细的操作百科，而是一份极薄、低跳数、严分「必守硬底线」与「留给 AI 常识裁量」的活约定——既守住 AI 真会做乱的边界，又让 PO 能轻松亲手挑内容、定重要度并随实战迭代。**It would be game-changing to** 把这套工作约定削减至少 80% token、重塑其极简 Skill 骨架，让 AI 一眼拿到当下最关键的护栏且不再被过度提示误导，同时让 PO 亲手筛出来的每条约定都能自然落位、单点增改。

### 2.2 How Might We

| # | How Might We |
| --- | --- |
| 1 | **化解张力**：How might we 在结构与表述上天生划清「AI 绝不能越界的硬底线」与「由 AI 按改动大小与风险自行裁量的情境参考」，既不漏守底线又不把 AI 变呆？ |
| 2 | **质疑假设**：How might we 彻底打破「每次干活都要先翻总目录再跨十几篇找规则」的多跳检索模式，让 AI 在任意工作瞬间用最少 token 拿到刚好够用的约定？ |
| 3 | **探索反面**：How might we 把「至少削减 80% token」的硬约束转化为设计优势，把靠文字堆砌防错的百科全书，反过来变成靠少而狠的原则就能立住的极简约定？ |
| 4 | **承接 PO 亲选**：How might we 让这套骨架天然适配 PO 亲手「挑留什么、标重要度、随实战增删迭代」的节奏，让第 1 版轻松落位、后续改一条规则不必牵动全库？ |
| 5 | **跨项目自足**：How might we 让伴生约定在换到任意其他项目时直接顺手生效、零水土不服，同时让本仓的历史决策依据（如 `raws/` 合并至 `docs/`）有处可查却不拖累日常加载？ |

### 2.3 Design Guidelines（与具体解法无关）

1. **把常识还给 AI，只锁真会做乱的边界**：硬约束聚焦 AI 缺约定必出错的实操与职权边界（如提交、工作树、角色分工、授权上限、不可逆动作）；凡 AI 可按改动大小与风险自判之处，只给启发或留白，绝不写成一刀切必做清单。
2. **以「≥ 80% token 削减」为硬标尺，杜绝脚手架通胀**：总量锚定 **≤ ~32 KB** 级；靠重构信息架构减负，而不是电报体塞字，绝不让目录、元数据与交叉引用吃掉正文预算。
3. **按「当下工作瞬间」组织，压低查阅跳数且不与主插件重复**：避免按理论域切碎成数十篇微节点；不复述主插件 `commands/` 与三核已讲清的基础守则。
4. **原生支持重要度分层与单点演进**：骨架需清晰区分「必守底线」与「按需参考」，方便 PO 亲手将从 `ideo-scrum-wiki-zh/` 挑出的内容直接落位，且后续增删单条约定无需联动修改多处索引或校验。
5. **运行时零仓内考古，决策留档归项目文档**：伴生 Skill 跨项目开箱即用，剥离本仓私有脚本、内部冲刺号与退役旧规史；决策背景材料并入本仓 `docs/` 按需翻阅。
6. **天然契合双端客观边界**：兼顾 CC 唤起/按需 `Read` 与 DSH 首轮预载 + `7,200 / 8,192 cp` 单分片不剪枝红线，保持主插件零反向耦合与 `second-opinion`/`advisor` 独立共存。

Gate (Define → Ideate): 2026-12-29T01:47:52+08:00 — PO 通过 Define 并明确愿景：本次 Prototype 产出实质上就是「核心极简 Wiki」原型（放 `prototype/` 验证，后续 Sprint 再正式落盘增量），要求先看 Ideate 执行方案

## 3. Ideate

### 方法与步骤调整（2026-12-29T01:49:12+08:00 PO 纠偏）

- **已废除**：外层头脑风暴（PO 明确指出系历史误导，即刻取消；后续修订方法论/规约时一并清理）。
- **当前第一步（已完成两路 Opus 调研，多路独立骨架发散暂缓）**：并行派发两路 **Opus** 只读子代理执行 `Cross-Domain Reference Scan`（`methods/cross-domain-reference-scan.md`）：
  1. **同类/近邻开源生态扫描**：已完成（见下）。
  2. **跨领域结构类比与抽象模型**：已完成（见下）。
- **PO 协作方式关键纠偏（2026-12-29T01:51:55+08:00）**：逐篇通读 30 篇中译本做减法极其消耗精力、效率太低；改用**「零基做加法 + 整份极简短稿一次性审阅」**——定好骨架后，由 AI 零基起草 3 分钟可读完的极简中文/双语原型稿，并附一张 10 行「大类舍弃清单」，PO 只需整份通读一遍划错补漏，后续靠实战迭代。

#### GitHub / AI 技能生态先例扫描卡片（Opus，2026-12-29T01:58:11+08:00）

| # | 项目 / 来源 | 核心结构机制 | Borrow（可迁移机制） | Leave behind（应舍弃包袱） |
| --- | --- | --- | --- | --- |
| 1 | **Anthropic Agent Skills 规范 & 官方最佳实践** (`agentskills/agentskills`、Claude Docs) | 三级渐进披露（metadata → `SKILL.md` → 扁平 `references/`）；**严格 1-Hop 上限**（禁 `SKILL.md → A → B` 链式跳）；**自由度分层**（「窄桥」硬约束 vs「开阔地」启发裁量） | `SKILL.md` 作紧凑入口 + 单层扁平参考（≤1 hop）；用「窄桥 / 开阔地」显式隔离硬护栏与模型自主裁量 | 规范允许 `1024 chars` 描述与 `500 lines` 正文，相对 DSH `<8,192 cp` 单块与 `≤500 cp` 描述偏宽，需主动压至 1/3 |
| 2 | **`obra/superpowers`** (`writing-skills/SKILL.md`、`discovery.md`) | 按动词动作命名；常驻引导 `<500 words`；`description <500 chars` **只写 `Use when...` 触发条件、严禁写流程摘要**（防模型偷看摘要跳过正文）；**禁用 `@path`**（防急切展开吞上下文），改纯文本相对路径按需 `Read`；红线用 `Iron Law` + 借口对照短表 | 触发探针式 `description`（≤500 chars，零流程摘要）；禁 `@` 用按需 `Read`；仅极少数易违红线用极短 `Iron Law` | 小改动也强套红绿 TDD + 多轮 subagent review 的重型流水线；复杂跨 10+ 宿主 hook 注入层 |
| 3 | **`garrytan/gstack`**（单人 Founder 多角色虚拟团队） | 按动作触发角色（9 技能启动总计仅 **701 tokens**）；用**负向权限边界**锁死职责（谁严禁改代码 / 严禁 commit/push / merge 权留人）；模型能力追平后直接砍掉低 ROI 角色（`/qa` 等） | 极短 `Role / Owns / Never Does` 负向权限矩阵定义 Master / Developer / Supporter；低 ROI 仪式果断删 | 60+ 顶层目录扩张、构建安装脚本与改全局宿主配置 |
| 4 | **`Fission-AI/OpenSpec`**（对比 `github/spec-kit`） | 扁平最多 4 文件；摒弃 `spec-kit` 重型瀑布阶段门（`fluid not waterfall`），允许小改动直通、按需读写单层状态文档 | 流式轻门禁，小改动免全套仪式；约定/状态与业务代码解耦 | 依赖 CLI 生成器与 `SHALL/WHEN/THEN` 八股文 |
| 5 | **`AGENTS.md` + HumanLayer (`<60 lines`) + ETH Zurich 2026 论文** (`arXiv:2602.11988`) | 实证前沿 LLM 稳定遵循约 **150–200 条**指令（系统提示已占 ~50）；大而全上下文引发**过度服从与注意力稀释**，成本升 **19%–23%**、任务成功率反**降 ~3%**，唯有精炼人写不可推断约束带来 **+4%** 正收益；入口压至 **30–60 行（<3 KB）** + `When X -> Read Y.md` 单跳指针 | 每条规则必过「不写它 AI 会不会真犯错」测试；删除通用常识与目录导览，人工单点维护纯 Markdown | `/init` 自动生成全景说明书、lint 风格复述、双向引用网 |
| 6 | **【反面警示】`bmad-code-org/BMAD-METHOD`** | 早期 11+ 角色与多层 step-files 导致 ~80% token 耗在角色设定与检查表（写代码前即耗 100K+ tokens），小修被迫跑满全套仪式；v7 实战收敛出 **Fast Lane（按改动规模直通）** + 简短纯文本状态块 | **Fast Lane vs Full Ceremonies** 规模分级直通，小 diff 明确免仪式 | 拟人化角色背景故事（Persona Lore）、多轮跨会话校验仪式与庞大业务仓内目录 |

- **2025–2026 开源生态 5 条共性结构规律（与跨领域类比高度收敛）**：
  1. **硬护栏与情境判断物理切开**（硬红线 `<30%` 篇幅，祈使句只留给真不可妥协处；测试深度/审查强度显式写成规模启发，绝不写祈使清单）。
  2. **严格 `≤ 1 Hop` 星型拓扑 + 纯 `Read` 惰性加载**（中心 `SKILL.md` 3–6.5 KB 单块防裁剪 + 3–5 份扁平同级文件，零二级跳、零 `@file` 预展开）。
  3. **按「当下动作」分片，不按「理论分类学」分片**（单次任务最多 `SKILL.md` + 1 份动作文件）。
  4. **`description ≤ 500 chars` 只做触发探针，绝不塞流程摘要**。
  5. **用 3–5 行 `Role / Owns / Never Does` 负向权限矩阵取代长篇角色说明书**，保单点人工可维护性。

#### 跨领域结构类比卡片（Opus，2026-12-29T01:51:13+08:00）

| # | 领域与载体 | 核心机制 | Borrow（可迁移机制） | Leave behind（应舍弃包袱） |
| --- | --- | --- | --- | --- |
| 1 | **民航驾驶舱**：Memory Items + QRH vs. FCOM | 三层介质物理拆分：生死红线零翻页记忆 + 按征兆/动作单跳翻阅的 QRH + 退居地面的 FCOM | **常驻红线 + 动作触发式单跳卡片（1 hop）**，彻底剥离长篇背景解释 | 双机长口令复诵仪式与死板机械故障分支树 |
| 2 | **现代军事指挥**：Mission Command (`Auftragstaktik`) + Pocket RoE | 命令只给终态意图、现场怎么打下放给前线；塑封 RoE 口袋卡只锁禁止越权线与请示上限 | **正向给意图、负向锁边界（Negative Bounding）** + 显式比例裁量权（Proportionality） | 多级参谋层层转译与战时静默失联接管链 |
| 3 | **外科医学**：WHO Surgical Safety Checklist (`DO-CONFIRM`) vs. 临床指南 | 区分扼杀直觉的 `READ-DO` 菜谱与只在不可逆切点停顿 30 秒核对致命漏项的 `DO-CONFIRM` | **不可逆切点门禁（`DO-CONFIRM` Pause Points）**：日常自由施工，仅在提交/合并/跨角色派发/外部副作用放 3–5 条安检项 | 多工种唱名签字留痕与防御性免责文书 |
| 4 | **宪制与协议标准**：宪法负面清单 + IETF RFC 2119 规范分层 | 宪法极简只管权力边界；语法硬隔离 `MUST/MUST NOT`（绝对不变量）与 `SHOULD/MAY`（可依理跳过） | **显式规范强度标签**：极少数 `MUST/MUST NOT` 一票否决，重型流程降级为带阈值的 `WHEN <threshold> -> SHOULD` | 判例法考古（把历史踩坑史塞进规则正文）与修宪摩擦 |
| 5 | **高压后厨 / SRE**：Station `Mise en Place` Sheet（工位开档单） | 不发整本菜谱，只在工位贴单页开档单（本工位职责、必检项、出餐线），条目完全解耦、随时增删 | **原子化扁平清单（1 行 = 1 独立规则）**：零跨文件网状引用，支持单人 PO 像改菜单一样增删重排 | 固定流水线肌肉动作规范（不能固化软件解题手势） |

#### 提炼出的 4 套可迁移抽象骨架原型（Opus）

| 原型 | 结构与跳数 | 如何防 AI 过度合规 | 单人 PO 策展演进方式 | 主要权衡 / 失效模式 |
| --- | --- | --- | --- | --- |
| **A. 双层驾驶舱（Cockpit Spine + Action Cards）** | 1 份常驻主干（≤5 KB：全局红线+授权上限+触发路由）+ N 张互不引用的动作触发卡（≤3 KB）；**0–1 跳** | 常驻主干写明比例裁量条款；未命中高危动作不加载重流程卡 | 主干即优先级表；增删场景只改单卡或单行，卡片间零双链 | 触发词模糊可能漏读；需硬锁卡片数上限（如 ≤6）防膨胀 |
| **B. 单页交战规则契约（Single-Sheet RoE + Normative Tiers）** | **纯单文件 0 跳**（硬锁 ≤7,000 chars），按强度硬切三区：`MUST/MUST NOT` → `ASK PO BEFORE` → `SCALE TO DIFF` | 把重型检验关进 Tier 3 并绑规模阈值，语法赋予小改动合法跳过权 | 极致单页排行榜，上下拖动升降级或删行；字数上限倒逼「进一退一」 | 容量天花板硬，复杂机械流程（如 worktree 拓扑）可能放不下 |
| **C. 切点门禁清单（Phase-Gate `DO-CONFIRM`）** | 按工作流不可逆切点组织，中间过程为「零规则自由区」；**0–1 跳** | 从全过程 `READ-DO` 改为关口 `DO-CONFIRM`，每关自带小改动免检通道 | 复盘只需问「在哪个 Gate 加一条 15 字安检项」，单点热插拔 | 对贯穿全周期的隐性品味约束较弱；Gate 塞多易退化成打勾疲劳 |
| **D. 宪章 + 角色工位单（Constitution + Role Station Sheets）** | 1 份共享物理护栏宪章（≤3 KB）+ 每角色 1 张专属工位单（≤3 KB）；**启动 1 跳，运行 0 跳** | 物理隔离视野：小修 Developer 根本看不到重型治理/多方会审条款 | 某角色跑偏只需改对应工位单；跨项目整套原样搬移 | 角色交界协议若未在宪章唯一锚定，易出现双不管地带 |

### Proposal

PO 拍板直接收敛、不另起新架构（2026-12-29T15:32:40+08:00）：

1. **保留既有域目录架构，彻底移除 `_index.md`**：变为纯粹的 Skill——`SKILL.md` 作为唯一入口直接单跳引用子文件（`roles/`、`artifacts/`、`workflows/`），取消二级目录跳转、`[[wikilinks]]` 网状互链与 `architecture/` 仓内实现细节（仅保留 1 句 `only-po-human` 偏离与开关说明在 `SKILL.md`）。
2. **体量削减 ≥ 80%（29 篇 / 161 KB → 11 篇 / 等效英文 ≤ ~28 KB）**：合并重叠主题，清零 `[RAW-NN]`、`S28..S37`、`(was ...)` 考古噪音与本仓私有脚本/CSS/DSH 源码细节，且不复述主插件 `commands/` 与三核已有守则。
3. **显式切分「硬底线」与「按情境裁量」**：保留工作树、提交纪律、角色边界、Master 授权/L3 红线、建验分离、看板格式契约、无归档收官等硬约束；把测试深度（按 diff 规模与风险比例裁量）、Stakeholder 二档沙盒、Retro 落位（memory / DoD / `AGENTS.md` / `docs/` 按适用性归位）与 IDEO 模式裁剪交还 AI 常识判断，并删除已被废除的外层头脑风暴。
4. **桌面端批注驱动迭代**：先在 `prototype/` 产出中文版核心 Wiki 初稿（保留英文专名与字面量），由 PO 在 CC 桌面端直接对文件批量划行评论，AI 按评论集中整理收口；定稿进入 Sprint 交付时再转成等量英文正式稿。

Gate (Ideate → Prototype): 2026-12-29T15:32:40+08:00 — PO 拍板沿用原架构、去 `_index.md` 改为纯 Skill 直引，直接产出初稿原型供桌面端批量评论

## 4. Prototype

### 原型位置与实测指标（2026-12-29T15:39:00+08:00）

- **位置**：`scrum/ideo-wiki-simplification/prototype/`（正式 `plugins/` 保持 `0 B` 未改；中文原型初稿，保留英文专名与协议字面量，供 PO 在 CC 桌面端直接批量评论，定稿进 Sprint 再转英文）。
- **结构**：沿用既有 `SKILL.md` + `roles/` + `artifacts/` + `workflows/`，**彻底删除 `_index.md`、`architecture/` 与 `[[wikilink]]` 图谱**，`SKILL.md` 单跳直连 10 份子文件（10/10 完整覆盖、零考古/仓私货残留）。
- **体量对比（实测）**：
  - 现行英文 Wiki：**29 文件 / 1,226 行 / 160,970 B**（~40K tokens）
  - 本版中文初稿：**11 文件 / 383 行 / 22,789 cp（43,600 B）**；`SKILL.md` `description` **363 chars**（≤ 500），正文 **3,405 cp**（远低于 DSH `7,200 cp` 单片预算）；10 份子文件均在 `1,541–2,613 cp`（远低于 `8,192 cp` 剪枝线）。
  - **换算英文估算**：~42–48 KB（约削减 **70%–73%** token），距离 PO 的 **≥ 80%（英文 ≤ ~32 KB）** 目标还余约 1/4 的减法空间——本版刻意先保住全部 9 类高价值跨项目实操，留给 PO 这一波桌面端划行评论精准砍肉、避免盲删错砍。

### 旧 29 篇 → 新 11 篇映射

| 原型文件 | 合并自旧节点 | 核心变化 |
| --- | --- | --- |
| `SKILL.md` | `SKILL.md` + `_index.md` + `departures.md` + `dual-host-architecture.md`（仅开关） | 去 `_index.md`，保留 `only-po-human` 与硬底线/常识裁量总纲 + 1-Hop 动作直达表 |
| `roles/roles-and-boundaries.md` | `five-roles` + `context-protection` + `supporter-relay` | 五角色 `Owns / Never Does` 矩阵 + SM 护上下文 + Supporter 原话转述 |
| `roles/delegation-and-escalation.md` | `delegation-and-authority` + `escalation-tiers` + `timed-waiting` | Master 100% 书面授权 + L1/L2/L3（沉默永不授权 L3）+ `second-opinion` + 可选定时等待 |
| `roles/stakeholders.md` | `stakeholder-review` + `stakeholder-sandbox` | 一档只读 + 二档沙盒**改为按需**（去一刀切强制）+ 4 条沙盒硬红线 |
| `artifacts/workspace-and-logs.md` | `scrum-workspace` + `product-log` + `commitments-and-dod` | 零归档目录 + 扁平 `## 3` / `max+1` + 固定承诺与钩子表头契约 |
| `artifacts/board-and-templates.md` | `stateless-board` + `board-extraction` + `terms-and-templates` | 看板运行边界 + 4 条防报错格式契约 + 先落盘再审阅与定稿文本不动 |
| `workflows/sprint-planning-and-gates.md` | `stage-gates` + `sprint-setup-and-splitting` + `team-and-refinement` + `lightweight-how-and-build` | 1:1 分支、5 道门与规划期零源码改动、Pre-`What` 工作树、`What` 与 3 列 `How`（允许小冲刺轻跑） |
| `workflows/build-and-handoff.md` | `increment-and-handback` + `session-handoff` | 有界施工、逐文件 `git add`、Ch 5 前硬停与返修边界、磁盘交接与并行防冲突 |
| `workflows/verification-and-test.md` | `independent-test` | 建验分离 + **按 diff 大小与风险比例裁量测试深度**（绝不默认全套）+ 冻结 SHA 三本账 |
| `workflows/closeout-and-retro.md` | `sprint-close-and-retro` | 统一收官（留未应用 IDEO 原型）+ **Retro 按适用性分流至 DoD/`AGENTS.md`/`docs`/memory** + 拆工作树与 push 红线 |
| `workflows/ideo-discovery.md` | `ideo-discovery-and-prototypes` + `ideate-brainstorm-chain` | 3 档分流、自由裁剪五模式、**已废除外层头脑风暴**、多路线隔离纯框架发散与原型隔离 |

### 本初稿已直接砍掉 / 移出的大类（供 PO 扫一眼防误删）

1. `_index.md` 二级总目录、539 处 `[[wikilink]]` 互链、`architecture/` 3 篇仓内实现说明（DSH 分片/CC hook awk 实现细节）。
2. 全库 1,033 处 `[RAW-NN]`、418 处 `S28..S37`、20 处 `(was X until ...)` 考古标记。
3. 本仓私有细节（`ToolResultPruner`、`dsh plugin add`、`board_check` 内部正则、CSS `.panel`/`.closed`、`raws/` 维护、`veteran-user`、7 篇 MIT 方法写作与 `ATTRIBUTION.md` 跳数）。
4. 与主插件 `commands/` 及三核 `SKILL.md` 重复的角色宣言、内核加载顺序与每次进阶段必重读全套 `events/`/`references/` 复述。
5. 过度机械化条款：默认 5 层测试套餐、交互改动一刀切必跑二档沙盒、Retro 禁止写 `CLAUDE.md`/`AGENTS.md`、已被废除的外层头脑风暴、1–2 文件微改强制派 review 子代理与强制 Workflow 管线。

### PO 批注修订记录

#### 批注波次 #1（2026-12-29T15:41:23+08:00，基于 `ideo-scrum-wiki-zh/SKILL.md`）
- **删除项**：`<= 6,144 B` / `## Related nodes` 说明、`L0/L1/RAW/S28+` 溯源与 `CONFLICT:` 段落、`有意偏离` 强制记录、`宿主开关` 段落，全部移除。
- **入口目录**：删 `_index.md`，各条目按域分级直接列在 `SKILL.md` 下（当年 Sprint 39 拆 `_index.md` 仅因 21 节点目录塞进 `SKILL.md` 涨到 `14,206 B` 触发 ~10 KB 截断与 DSH 2-chunk 拆分；精简后该前提已消失）。
- **Supporter 重定位**：看板已自动化维护，**Supporter 不再维护看板**，定位聚焦为「保障整体运营通畅的零决策秘书」。
- **Stakeholder 去分档与正常工具集**：Stakeholder 仅为**可选的 Review 外部视角**（非每次必上）；**彻底取消一档 / 二档分级**（避免误导 AI 每次必上）；PO 同时提出 `stakeholder` Agent 不应只开放 4 个受限工具，应具备全部正常命令/工具（属主插件 `plugins/ideo-scrum/agents/stakeholder.md` 及 DSH 预设范围，记入待落实清单，后续在 Sprint 落地时同步核对防误改工作树边界）。
- **已即时同步**：上述 6 项已同步刷新到 `prototype/` 对应文件（`SKILL.md`、`roles/roles-and-boundaries.md`、`roles/stakeholders.md`、`artifacts/board-and-templates.md`、`workflows/{build-and-handoff,verification-and-test,closeout-and-retro}.md`）。

#### 批注波次 #2（2026-12-29T15:45:01+08:00，基于 `_index.md` 迁移）
- 删去冗余的「按本技能 Base directory 阅读对应文件」说明句（宿主已自带路径解析指令，纯浪费 token）。
- `prototype/SKILL.md` 的目录区改用更紧凑的分域单行列表，直接替代原 `_index.md`。
- PO 确认转向直接批注并由 AI 实时修订 `prototype/` 原型（旧 29 篇原件与 30 篇中译本均原封未删，仅作对照备份）。

#### 批注波次 #3 与方向收口（2026-12-29T16:03:21+08:00 ～ 16:06:30+08:00）
- **第二意见及 PO 裁决**：独立只读 `second-opinion`（请求 `fable` / `max`）给出「AI 扫 29 篇原子清点 → 编译短稿 → 独立审查 → CI 卡总量」方案，并抓出 `AGENTS.md:42`（强制二档沙盒 Stakeholder）与 `AGENTS.md:62`（Retro 仅写 memory）两处直接冲突。PO 明确否决 AI 多轮编译整合方案（指出「AI 跑再多最后也是一堆 slop」），决定：**把未来真正手写并重点维护完整 Wiki 的问题留给以后，当前先由 PO 亲自挑出真认可的小洞察，交由 AI 组织成真正极简的「最小可用 Wiki」原型**（AI 仅在末尾提醒可能漏掉的少数机械格式契约）。
- **已执行 PO 书面授权改动**：依 PO「改掉就可以，我授权了」同步修正 `AGENTS.md:42`（按 diff/风险比例选测、Stakeholder 可选且不分档）与 `AGENTS.md:61-62`（Retro 按适用性归位 DoD/`AGENTS.md`/`docs/`/项目记忆），改动暂留当前分支工作树。
- **暂存占位极简壳（`prototype/`）**：已清空旧 11 篇 / 41 KB 压缩打包版，先写了一版 4 文件 / 88 行 / 4,386 字（7.4 KB，较旧 161 KB 削减 95.4%）的极简占位壳（`SKILL.md` + `roles/roles.md` + `artifacts/logs.md` + `workflows/sprint.md`）；后续按 PO 亲挑的小洞察清单重写替换。
- **`PBI-153` 仓库整理同步拍板（2026-12-29T16:06:30+08:00）**：后续做仓库整理（`PBI-153`）时，将 `ideo-scrum-wiki-zh/` 中文译稿与 `raws/` 合并归档入 `docs/`，留作 PO 日后手写并重点维护完整 Wiki 的原始参考库（已核验 `package.json` `files` 不含 `docs/`、`scripts/check_docs.py` 不受新增子目录影响；迁入前需剥离 `ideo-scrum-wiki-zh/README.md` 中的本机盘符路径）。

#### 批注波次 #4（2026-12-29T16:14:00+08:00，基于 roles 节点洞察）
- **移除 Stakeholder 独立详页**：PO 明确两篇 `stakeholder-review.md` / `stakeholder-sandbox.md` 以及一档/二档划分都无必要；Stakeholder 只在 `roles/roles.md` 用一句话声明为**可选 Review 外部视角**。
- **Developer 与工作载体**：记录一般经验——冲刺通常伴随分支、工作树与 `SprintBacklog.md`；IDEO 探索也可按需使用工作树/分支与 `IdeoBacklog.md`，不把工作树写成 Developer 专属本质。
- **PO / Master 授权关系重写**：删掉 L1/L2/L3 分档，极简写清 PO 未放权时由 PO 拍板；PO 放权且不在线时，Master 可主动按需召独立 `second-opinion`（只读 `advisor`）取另一视角后结合事实共同决策；不是每次强制第二意见。Supporter 定位压成「PO 的秘书，协助维持整体协作与运营通畅」。
- **落地**：`prototype/roles/roles.md` 已重写为上述极简边界与放权说明；`prototype/roles/stakeholders.md` 已删除（其 4,386 字中 4,079 字现存）。

#### 批注波次 #5：最小可用原型收口与公私剥离定案（2026-12-29T16:20:00+08:00 ～ 16:54:11+08:00）
- PO 明确：Sprint/IDEO 统一收官重要，但只需保留一两句方向，不展开合入、PR、分支清理等机械细节。
- 已将 `artifacts/logs.md` 与 `workflows/sprint.md` 压成最小重点版（`prototype/` 共 4 文件 / 4,079 字）：只保留 PO 明确认可的日志契约、工作树/建验分离/比例测试、简洁收官与灵活 IDEO。
- **核心方向顿悟与最终定案（2026-12-29T16:46:00+08:00 ～ 16:54:11+08:00）**：PO 确认应直接把个人工作约定技能从 `IDEO-Scrum` 公开仓移出，放到私有的 `seapawn-plugins` 下维护（「我们就应该直接把这个技能给删了，但是应该把这个东西移动到我们的 seapwn 的 plugins 下面去……然后到时候 Scrum 这个项目还是保持着一个非常漂亮的状态」），不在 IDEO 内越界施工，先收口 IDEO 并转入 Sprint 交付。
- **收口保留物**：`IdeoBacklog.md` 存史后在收官提交中删除；未应用的 `prototype/`（4 文件极简原型，作迁往 `seapawn-plugins` 种子）与 `ideo-scrum-wiki-zh/`（30 篇中译本唯一副本，待下个 Sprint 随 `PBI-153` 与 `raws/` 一并归入 `docs/`）暂留 `scrum/ideo-wiki-simplification/`。

Gate (Prototype → Close): 2026-12-29T16:54:11+08:00 — PO 确认按 Review + Retro 清单执行 IDEO 收口，删除 `IdeoBacklog.md`、保留 `prototype/` 与 `ideo-scrum-wiki-zh/`，回写 `ProductBacklog.md` 与 `AGENTS.md` 并合入 `main` 转入冲刺

## 5. Test

（本轮在 Prototype 阶段已触发核心架构方向顿悟并收敛，按 PO 决定跳过独立原型实测、直接收口转入 Sprint 交付。）

Gate (Test → Close): 2026-12-29T16:54:11+08:00 — 经 PO 确认跳过正式原型测试，以方向收敛直接收口
