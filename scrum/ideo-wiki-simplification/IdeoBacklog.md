# IDEO Backlog — wiki-simplification

> Opened: 2026-12-29T01:31:00+08:00 | Question: 面向多项目、多 AI 角色日常协作，伴生 Wiki 该保留哪些真护栏、砍掉哪些繁琐规则，并以怎样的极简骨架组织，才能让 AI 按需查准、按情境灵活执行，而不再机械套流程？ | For: ../ProductBacklog.md | Owner: SeaPawn + Scrum Master
> Now: Ideate（分支 `ideo-wiki-simplification`）— 已按 PO 纠偏废除外层头脑风暴；正在并行跑两路 Opus 子代理执行第一步（GitHub/AI 生态先例扫描 + 跨领域结构类比与抽象模型），多路发散暂缓
> Waiting for PO: 等待两路 Opus 跨领域扫描与类比结果汇总后共同审阅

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
- **当前第一步（先做这步，多路独立骨架发散暂缓）**：并行派发两路 **Opus** 只读子代理执行 `Cross-Domain Reference Scan`（`methods/cross-domain-reference-scan.md`）：
  1. **同类/近邻开源生态扫描**：检索 GitHub 与公开实践中的极简 AI Agent 技能/工作约定/渐进披露框架，提炼 4-column `Borrow / Leave behind` 先例卡（既看巧结构，也看臃肿反面教材）。
  2. **跨领域结构类比与抽象模型**：跳出软件/AI 语境，对「高智能自主执行者在极严 token/注意力预算下如何兼顾硬底线与情境自主判断」做跨领域深层类比，提炼 3–4 套可迁移抽象骨架模型。

### Proposal

Gate (Ideate → <Next mode or Close>): Pending

## 4. Prototype

Gate (Prototype → <Next mode or Close>): Pending

## 5. Test

Gate (Test → <Next mode or Close>): Pending
