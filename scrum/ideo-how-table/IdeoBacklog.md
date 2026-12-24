# IDEO Backlog — how-table

> Opened: 2026-12-24 | Question: SprintBacklog.md 第 3 章（## 3. How）如何在保持轻量可行动计划、不退回旧 4 列重型任务追踪表的前提下，让切片完成状态的表达正式、独立且支持零 AI 确定性提取？ | For: ../ProductBacklog.md | Owner: SeaPawn (PO) + Master
> Now: 5. Test 已完成双角色隔离沙盒实测并修入原型 v2（24/24 自测全绿），Gate (Test -> Close) 已签批收口合回 main（保留 prototype/* 供 Sprint 49/50 实施）
> Waiting for PO: None

## 1. Empathize

- **已选方法与理由**：
  - `Scope the Challenge`（本位模式：`Empathize`，`methods/scope-the-challenge.md`）：在改动模板、伴生 Wiki 与三处校验脚本之前，先把探索锁定在人一眼评判顺眼度的交互表面（`SprintBacklog.md ## 3. How` 的版式与状态槽位），并对齐下午紧随其后的看板自动更新诉求（`fb-047`、`fb-048`、`fb-006`），暂缓底层解析管道。
  - `What? How? Why?`（本位模式：`Empathize, Define`，`methods/what-how-why.md`）：对照真实多 PBI 冲刺样本（`Sprint 48`）与单 PBI 迷你样本（夹具 `sprint-01/02`），把客观版面现象（What）、读写摩擦与审美感受（How）、背后的动机假设（Why）剥离开来。
  - `Story Share-and-Capture` + `Extreme Users`（本位模式：`Empathize, Define`，`methods/story-share-and-capture.md`、`methods/extreme-users.md`）：留存 PO 两轮 5 条原话与前三次规则摇摆（4 列重表 → 纯无表 → 2 列无勾 → 2 列首格硬塞 `✓ `）的反差头条，覆盖「多 PBI 长计划重度冲刺」「半小时单 PBI 迷你冲刺」「双开关宿主与 `fb-048` 常驻自动监测器」三类极端使用者。

- **Scope the Challenge（范围界定，联动 `fb-047` / `fb-048` / `fb-006`）**：
  - **赌注与卡点**：`## 3. How` 已历经三次摇摆（Sprint 36 砍旧 4 列重表 → Sprint 39 恢复 2 列无勾切片表 → Sprint 40 为看板进度在首列行首硬塞 `✓ `）；同时关联反馈 `fb-047`（把 `How` 表格重新设计得更漂亮更好）与紧随其后的 `fb-048` / `fb-006`（本地常驻服务自动识别并实时监测所有 Scrum 的 Sprint 进度，零 Supporter / Master 人工介入）。若表面版式兼顾不了「正式美观」与「纯静态脚本零推理确定性提取」，两件事都会返工。
  - **聚焦的用户表面**：`SprintBacklog.md ## 3. How` 在 Markdown 源码与渲染预览中的视觉结构——尤其是「切片完成状态」如何独立于「切片名称（含自然附带的 `(PBI-xxx)`）」与「可行动计划正文」，破解「首列放专门复选框很漂亮、但对表格不合适」的设计两难。
  - **暂缓的深层管道**：`scripts/board_check/check.py`（`how_slices`）、`scripts/wiki_lint.py`（`check_raw09_contract`）、`scripts/check_dsh.mjs`、伴生 Wiki `<= 6,144 B` 节点控容、`raws/` 就地修订时间戳规则及 `fb-048` 本地常驻看板服务本身，一律待 `How` 表面版式定案后再倒推适配；本探索不越界改动 `scrum-board-template.html` 样式。

- **实景观察拆解（`What? How? Why?`）**：

| What（可见客观事实） | How（读写费力感与情绪体感） | Why（动机与深层假设，待核实） |
| --- | --- | --- |
| 现行 2 列 `\| Slice \| Actionable Plan \|` 中，已完成切片写为 `\| ✓ (PBI-143, PBI-144, PBI-145, PBI-146) 标题 \| 300~500 字计划 \|`（`Sprint 48` 实录）；其中 `(PBI-xxx)` 挂在 `Slice` 名里 PO 评价“蛮好的其实”，唯独行首 `✓ ` 极度刺眼 | 源码态下已打勾行与未打勾行的切片名左边缘错位，渲染态下状态符号与实体名称黏连；而 `(PBI-xxx)` 作为切片范围修饰词留在名称里完全顺眼 | 状态（做没做完，随施工翻转的动态布尔值）与标识（叫什么、归属哪条 PBI，规划期定下的静态身份）在认知上是两类不同属性——静态归属可随名称走，动态状态寄生在名称前则破坏表格秩序 |
| PO 曾设想“在第一列放专门一列复选框”，认为视觉上确实漂亮，却卡在“对于表格不合适，所以不知道咋办了”；同时认为 Markdown 表格整体可接受，反问不用表格用什么代替 | 陷入两难：想要首列复选框那样的直观漂亮与字段独立，又明显感受到“往正式表格里塞复选框”在语法渲染（GFM 表格 `<td>` 不原生渲染 `- [ ]`）或表格体裁上的违和感 | 真正需要的不是死磕某一种符号，而是同时满足「状态独立成槽、视觉干净正式」与「在标准 Markdown 渲染器 + 纯文本源码下都原生协调、不拧巴」 |
| PO 明确要求“一定要有自动提取”，且在 `fb-048` 规划了无需 Supporter / Master 介入的本地常驻服务自动监测 Sprint 进度；同时现行 `board_check` 靠 `SLICE_NEARMISS_RE` 拦截 `✔`、`✅`、`[x]`、`✓无空格` | 首列前缀隐式语法既让人类和便宜模型容易手误写出近邻变体，也让下游自动监测器背负字符串剥离负担 | 只有让状态槽位显式、无歧义、纯确定性可解析，`fb-048` 的本地常驻服务才能稳定监测任意项目的 Sprint 切片进度 |

- **原话与极端样本头条（`Story Share-and-Capture` & `Extreme Users`）**：
  - **PO 原话头条 1（首轮触发）**：「那个表格太丑了，打对号居然和 slice 名字重合了，而且我觉得很不优雅，想解决下这个呢。」
  - **PO 原话头条 2（二轮聚焦状态列 vs 表格载体）**：「其实我觉得主要是状态这个不优雅，你看谁的正式表格，是在某一列前面打个对号啊。至于 md 表格，只能说见仁见智吧，我觉得还可以接受，不然 how 不用表格，用什么代替呢？」
  - **PO 原话头条 3（三轮锁死自动提取，衔接 `fb-048`）**：「是的一定要有自动提取，你可以看我们的反馈，我后面还要求，自动化更新看板呢。」
  - **PO 原话头条 4（三轮吐露核心卡点——复选框列两难）**：「差不多是这个意思。其实我之前认为有一种方案，就是在第一列啊，放一个专门一列复选框，但是这样确实漂亮，但是对于表格不合适，所以我就不知道咋办了。」
  - **PO 原话头条 5（三轮排除过度拆列——保留 `(PBI-xxx)` 原位）**：「（把 `(PBI-143, PBI-144...)` 挂在 `Slice` 名字里）蛮好的其实。」
  - **极端端 A（半小时迷你冲刺）**：全程仅 1 条 PBI、2 行一句话切片；结构必须一眼干净，绝不能退回旧版 `Work item / Done when / ✓ <date>` 四列重型官僚表。
  - **极端端 B（多 PBI 跨层冲刺，如 `Sprint 48`）**：单期 4 条 PBI、5 行切片，首列挂 `(PBI-143, PBI-144...)` 留在名称内已确认顺眼，只需解耦完成状态。
  - **极端端 C（双开关宿主 + `fb-048` 常驻监测器）**：关闭 `ideo-scrum-wiki` 时主插件纯骨架模板光看表头即自解释；开启本地看板服务时零 AI 介入即可确定性提取切片总数与完成数。

- **共情收口小结**：
  - **已对齐边界**：① 必须保留零 AI 介入的纯静态确定性切片进度提取（支撑现行看板与 `fb-048` 本地自动更新看板服务）；② `(PBI-xxx)` 留在 `Slice` 名称内不动，不额外拆列；③ 核心设计命题聚焦于破解「想要首列独立状态/复选框的漂亮清晰，但复选框直接放进正式表格不合适」的两难。

Gate (Empathize → Define): 2026-12-24T15:06:52+08:00 — PO 放行进入 Define

## 2. Define

- **已选方法与理由**：
  - `Point of View`（本位模式：`Define`，`methods/point-of-view.md`）：将两轮共情与 `fb-047` / `fb-048` 跨仓约束综合为单一可行动的问题锚点，不预先偷渡列数、符号或载体（已按 `fb-050` / `PBI-147` 遵循「三列表极简浓缩、下方四段式详细展开」）。
  - `How Might We Questions`（本位模式：`Define, Ideate`，`methods/how-might-we-questions.md`）：从 POV 按化解张力、直面两难、挑战载体假设、防呆提取与极端伸缩 5 个切面展开方案中立的发散问题。
  - `Design Guidelines`（本位模式：`Define, Ideate`，`methods/design-guidelines.md`）：把已验证的用户洞察译成 5 条与具体语法无关的设计准则，作为下一阶段 `Ideate` 纯问题框（`POV + HMW + Design Guidelines`）的共同标尺。

### 2.1 Point of View

| User | Need | Insight |
| --- | --- | --- |
| 高频审签渲染态日志、拟用常驻服务自动监测进度的 solo PO（协同多 AI Dev） | 让切片完成态拥有独立、正式且可零 AI 静态提取的专属槽位 | 静态 `(PBI-xxx)` 随名称走自然，动态完成态寄生名称前则乱序；复选框仅属 GFM 列表项，强塞进表格必违和退化 |

**We met** 一位主要在图形端渲染视图中高频审阅、签批 `SprintBacklog.md`，并即将用本地常驻服务（`fb-048`）零 AI 介入自动监测多项目冲刺进度的 solo 开发者（与多模型 AI Developer 协同施工）。 **We were surprised to notice** 同样出现在第 1 列里，静态的 `(PBI-xxx)` 归因挂在 `Slice` 名旁完全顺眼，唯独行首动态打上的 `✓ ` 让人一眼觉得“不正规、太丑”；而直觉上很漂亮的“首列独立复选框”放进 Markdown 表格又因体裁违和与 GFM 渲染退化而卡住。 **We wonder if this means** 痛点根源在于动态完成状态缺少一个与标准 Markdown 原生体裁自洽的独立正交槽位——既不能寄生污染实体名称，也不能强塞与表格体裁水土不服的异质控件。 **It would be game-changing to** 为 `## 3. How` 找到一种渲染优雅正式、半小时迷你冲刺与多 PBI 长计划大冲刺皆舒展自解释、且零 AI 介入即可 100% 确定性提取进度的轻量切片表达。

### 2.2 How Might We

| # | How Might We |
| --- | --- |
| HMW-1 | 我们如何在不退回旧 4 列重型任务追踪表的前提下，把「动态完成状态」从「切片名称（含 `(PBI-xxx)`）」中彻底剥离独立，让渲染与结构拥有正式、对齐的视觉秩序？ |
| HMW-2 | 我们如何化解「独立状态/复选框直观漂亮，但塞进标准 Markdown 表格显得违和或渲染退化」的冲突，让状态槽位在通用 GFM 渲染器里原生协调？ |
| HMW-3 | 我们如何重新审视「`## 3. How` 只能是某种表格，或不用表格就无物可替」的假设，检验在正式紧凑表格与非表格原生 Markdown 结构之间谁更能兼顾审美与几百字计划的舒展度？ |
| HMW-4 | 我们如何让状态标记对人类手改和便宜模型写入足够直观防错（无需靠一长串近邻符号告警正则兜底），同时让 `fb-048` 本地常驻看板服务零 AI 推理即可无歧义提取进度？ |
| HMW-5 | 我们如何让同一套纯骨架结构在关闭伴生 Wiki 时仅凭自身字面就一目了然，且在「2 行单 PBI 迷你冲刺」与「多 PBI 数百字长计划冲刺」两端都轻盈不臃肿？ |

### 2.3 Design Guidelines

1. **动态状态与静态名称正交分离**：让随施工翻转的完成状态拥有独立、对齐的专属槽位，绝不以行首前缀侵入 `Slice` 名称；静态 `(PBI-xxx)` 归因保持自然留在切片标题内，不拆冗余归因列。
2. **渲染态视觉优先、通用 GFM 原生体面**：以图形端标准 GFM 渲染美感为最高优先（无需迁就纯文本源码等宽竖线对齐），不依赖私有 HTML/CSS 或在表格内退化露怯的伪控件语法。
3. **严守轻量骨架，禁滑回官僚追踪表**：保持够开工即止的冲刺计划定位，不引入序号列、完成条件列、负责人或完成时间戳（详细施工记录与提交链仍留 `## 4. Increment`），确保半小时迷你冲刺写两行也零负担。
4. **纯骨架零注释自解释（双插件零反向耦合）**：主插件 `sprint-backlog-template.md` 维持零 HTML 注释与零伴生 Wiki 引用；即使关闭 `ideo-scrum-wiki`，光看骨架本身也能直观理解填法。
5. **零 AI 纯静态确定性提取**：每个切片的顺序、干净标题、`(PBI-xxx)` 归因与布尔完成态必须可由无状态解析器唯一判定，直接支撑 `board_check` 与 `fb-048` 本地常驻看板自动刷新服务，并能清晰拦截近邻误写。

Gate (Define → Ideate): 2026-12-24T15:11:46+08:00 — PO 放行进入 Ideate，指定免多路子代理重仪式、先由 Master 直接展开首轮发散

## 3. Ideate

- **已选方法、理由与有意偏离记录**：
  - `Brainstorming`（本位模式：`Ideate`，`methods/brainstorming.md`）+ `Brainstorm selection`（本位模式：`Ideate, Prototype`，`methods/brainstorm-selection.md`）：跨「正式 3 列表（含 Unicode 符号组）」「原生 GFM 任务列表」「分块卡片」「混合拆组」生成 16 个方向并做渲染实测收敛。
  - **有意偏离**：依 PO 2026-12-24T15:11:46+08:00 指示跳过外层先例卡与 4 路隔离子代理扇出，由 Master 直接发散并与 PO 多轮品味碰撞，随后依 PO 15:27 指示引入无偏独立 `second-opinion:advisor` 交叉盲审。

- **多轮品味碰撞与独立第二意见交叉盲审纪要**：
  1. **渲染优先校准（PO 15:16 原话）**：「源码歪没事啊，会渲染的，对我友好没关系，对 ai 不友好也没事其实，因为他不在乎。」
  2. **双强聚焦（PO 15:19 原话）**：「ab 都不错，a 看起来很好啊，这个办法不错。但是 cd，也不错啊，因为可以完全舒展，不受表格的限制有没有。」
  3. **独立第二意见盲审关键发现（`second-opinion:advisor`，请求 `model: "fable"`）**：
     - **淘汰原生任务列表（Option 2 / 2B）的决定性证据**：标准 GFM 软换行会把两行任务项黏成同一段落（失去三列横向分栏扫描感），且任务列表与下方微决策共享 Markdown 列表命名空间、在未升级旧读取器上还会静默输出 `blocks: []` 丢光切片；
     - **加固 3 列表格（Option 1 → 方案 A+）必补的 4 处机械漏洞**：① `check.py:599` 按 `(?<!\\)\|` 切分且 `:438` 不校验数据行列数（格内未转义 `|` 会切碎行却被静默吞掉）；② 需收敛唯一规范完成符 `✓` 与空白未完态，并对 `Yes`/`Done`/`[x]`/`✔`/`✅` 及误写回第 2 列的旧 `✓ ` 显式报错（兜住 L0 关闭 Wiki 时的自解释性）；③ 损坏分隔行与重复切片表不得静默跳过；④ 常驻 watcher 遇半截保存须保留最近一次有效快照。

### Proposal

综合审美直觉与独立第二意见证据，定案采用 **加固版方案 A+：正式 3 列表 `| Done | Slice | Actionable Plan |` + 表内 1–2 句精炼行动计划、细则下沉表外列表 + 4 项确定性机械契约**（PO 于 2026-12-24T15:40–15:41 认同定案并签发进入 `4. Prototype`）：

1. **L0 纯骨架形态**（`plugins/ideo-scrum/template/sprint-backlog-template.md`，零 HTML 注释、零 `<...>` 占位行）：
   ```markdown
   ## 3. How

   | Done | Slice | Actionable Plan |
   | :---: | --- | --- |
   ```
2. **书写与排版分工**：
   - 第 1 列（`Done` / 中文 `完成`）：居中极窄状态列；**唯一规范写法**为已完成填 `✓`、未完成留空（只读兼容 `-`/`—` 为未完成）。
   - 第 2 列（`Slice` / 中文 `切片`）：干净切片标题（多 PBI 冲刺内联 `(PBI-xxx)`）。
   - 第 3 列（`Actionable Plan` / 中文 `行动计划` / `可执行计划`）：严守每格 **1–2 句精炼计划**；具体文件路径白名单、只读边界与实现微决策统一放入**表外下方的普通圆点列表**（从根源消除 400 字窄列拥挤与裸竖线风险，且与表格物理隔离）。
3. **机械解析与防呆契约（供 `board_check` 与 `fb-048` 常驻看板服务共用）**：
   - 严格校验每条数据行 `== 3` 列（漏转义 `|` 立即报行号错误）；接受任意合法 `:?-+:?` 分隔行（样式与数据解耦）；
   - 非法完成值（`[x]`/`Yes`/`Done`/`✔`/`✅`）、误写入第 2 列的旧 `✓ `、损坏分隔行、重复切片表、旧 2 列/4 列表一律显式报错指明修法（零静默空数组）；
   - 多 PBI 归属严守 token 边界（单 PBI 缺省自动归入唯一条目，多 PBI 漏标或显式误标非本期 PBI 显式诊断，`§2.2` 模板保持 `RAW-04` 纯留白不扩字段）；
   - `fb-048` 常驻服务遇保存中半截文件时保留最近一次有效快照并标 `stale` 待重读，绝不把看板刷成 0 切片。

Gate (Ideate → Prototype): 2026-12-24T15:41:22+08:00 — PO 认同加固版方案 A+ 并签发进入 Prototype

## 4. Prototype

- **已选方法与理由**：
  - `Identify a Variable`（本位模式：`Prototype, Test`，`methods/identify-a-variable.md`）：锁定两个待验证核心变量——**变量 V1（视觉舒展度）**「将 `Sprint 48` 400 字重灾区按『首列居中 `✓`/留白 + 表内 1–2 句 + 细则下沉表外』重排后，通篇渲染是否真正清爽体面」；**变量 V2（机械契约完备度）**「第二意见指出的 11 类边缘输入在解析器与 watcher 状态机下是否 100% 零静默漏判」。
  - `Interaction Storyboard`（本位模式：`Ideate, Prototype`，`methods/interaction-storyboard.md`）：在动手写任何正式插件代码前，用 10 帧静态连贯故事板走通「开冲刺空表 → 填计划 → 施工打勾 → 误写报错防呆 → 常驻看板半截写入防抖」全链路真实文案与接缝。

- **10 帧交互故事板（`Interaction Storyboard`）**：

| # | 用户 / 角色看到的真实界面或报错文本（零占位符） | 触发动作 | 状态流转 / 暴露并封堵的接缝 |
| --- | --- | --- | --- |
| 1 | 终端/桌面端启动新冲刺，复制 `sprint-backlog-template.md` 生成 `SprintBacklog.md` | 打开新冲刺日志进入 Planning | 真实入口触发点（不在 `How` 内部开场） |
| 2 | `## 3. How` 仅呈现 2 行空表头 `\| Done \| Slice \| Actionable Plan \|` + `\| :---: \| --- \| --- \|` | 尚未进入 `How`，看板或常驻服务首次扫描该日志 | 提取器输出 `blocks: []`、`0` 报错，看板显示无切片待规划态（无需跳过 `<Slice>` 假占位行） |
| 3 | Developer 进 `How` 填入 5 行切片（首列全留空，第 2 列带 `(PBI-144, PBI-145)`，第 3 列每格 1–2 句，路径白名单放表下 `- **文件读写边界锁**`） | PO 审阅渲染视图并签发 `Gate (How → Increment)` | 看板优雅降级显示 `③ How · 切片（计划 5 项）`，不亮空完成条 |
| 4 | Developer 完成第 1 片，在编辑器将第 1 行首列改为 `\| ✓ \|` 并保存；保存瞬间文件仅写出半行 `\| ✓ \| (PBI-144) 主插件` | `fb-048` 本地常驻服务捕获文件系统 `modify` 事件 | **接缝 1（时序防抖）**：解析器捕获列数不足错误，`WatcherSnapshotState` 保持上一份 5 切片有效快照并标 `stale: true`，看板不闪退为 0 切片 |
| 5 | 50ms 后编辑器落盘完整文件，`fb-048` 重读成功 | 浏览器看板自动无感刷新 | 看板更新为 `③ How · 切片 ✓ 1 / 5`，`PBI-144` 与 `PBI-145` 分项进度条同步推进 |
| 6 | 某便宜模型习惯性按旧规把勾打在第 2 列：`\|   \| ✓ (PBI-146) 角色卡升级 \| ... \|` | 跑 `board_check` 或常驻校验 | **接缝 2（防旧惯性）**：命中 `line 44: completion mark found in Slice title '✓ (PBI-146)...'; put '✓' in column 1 (Done)`，当场纠偏 |
| 7 | 关闭 `ideo-scrum-wiki` 的外部用户在首列手填 `[x]` 或 `Done` | 跑 `board_check` 或常驻校验 | **接缝 3（补 L0 自解释）**：命中 `invalid Done cell '[x]'; use '✓' for completed or leave column 1 blank for pending`，一句报错教会唯一规范符号 |
| 8 | Developer 在第 3 列行内代码写了未转义双竖线 `` `status == A || B` ``，GFM 渲染把该行劈成 5 列 | 跑 `board_check` 或常驻校验 | **接缝 4（封堵 `check.py:438` 盲区）**：命中 `Slice table row has 5 column(s), expected 3 (escape literal '|' ... as '\\|')`，不再静默吞列 |
| 9 | 下游旧仓升级插件后仍存留旧 2 列 `\| Slice \| Actionable Plan \|` 活跃日志 | AI 角色或 `board_check` 读取项目 | 显式阻断并打印迁移指引：`add a leading '\| Done \|' column and move '✓' into column 1` |
| 10 | 用户尝试在看板页面直接点击切片圆点修改 Markdown 完成状态 | 点击只读离线看板切片行 | **静态死胡同（Static dead end）**：看板保持 `board-owns-nothing` 纯只读视图，不反向改写磁盘 Markdown |

- **已落盘可抛弃核心原型（平铺于 `scrum/ideo-how-table/prototype/`，共 2 个文件，正式源码与脚本保持 `0 B` 未动）**：
  1. `scrum/ideo-how-table/prototype/sample-sprint-logs.md`：同屏并排呈现 **样本 1（L0 纯骨架空表态）**、**样本 2（半小时单 PBI 迷你冲刺 `Sprint 49` 预演）**、**样本 3（真实 4-PBI 重度冲刺 `Sprint 48` 按 A+ 重排全文样稿）**，供直观检验视觉颜值与层次。
  2. `scrum/ideo-how-table/prototype/how_parser_proto.py`：独立零依赖 Python 原型脚本，完整实现方案 A+ 3 列表解析、逐行列数校验、非法符号/旧表迁移诊断、多 PBI 严格归属校验与 `WatcherSnapshotState` 半截保存快照保护，内置 `--selftest` 11 组 15 项正反断言。

Gate (Prototype → Test): 2026-12-24T15:49:08+08:00 — PO 放行进入 5. Test

## 5. Test

- **已选方法与理由**：
  - `Scenes/Props/Roles`（本位模式：`Prototype, Test`，`methods/scenes-props-roles.md`）：为首次安装盲测角色在 `%TEMP%` 布置仅含候选纯骨架 `sprint-backlog-template.md` 与 `how_parser_proto.py` 的干净道具夹（物理隔离仓内 `scrum/`、`raws/` 与旧 `quick-start`），并为熟手角色提供独立 `%TEMP%` 临时 Git 仓库沙盒（全套隔离 `HOME`/`GIT_CONFIG_GLOBAL=NUL` 并派发前后核验真实工作树 `0 B` diff）。
  - `Testing with Users`（本位模式：`Test`，`methods/testing-with-users.md`）：严守 *"Show, don't tell"*——对 `first-time-user` 显式关闭伴生 Wiki（模拟 `IDEO_SCRUM_RULES=off`）且零提示 `Done` 列该填什么符号，观察其真实首填行为与仅凭报错文案的自愈过程；对 `veteran-user` 观察真实多 PBI（`PBI-10, PBI-11`）规划、含管道符代码下沉、`git diff` 与 13 组刁钻边缘输入表现。
  - `Feedback Capture Matrix`（本位模式：`Test`，`methods/feedback-capture-matrix.md`）：将两路真实行为证据与原话汇总入 `+ / Δ / ? / 💡` 四象限，并当场迭代 `how_parser_proto.py` 至 v2 验证闭环。

- **实测行为实录（`Testing with Users`）**：
  1. **`first-time-user`（关闭伴生 Wiki 首次安装盲测，独立 `%TEMP%/ftu-how-trial-01` 沙盒）**：
     - **第 1 次盲填行为（印证第二意见假设）**：面对无说明的 2 行空表头 `| Done | Slice | Actionable Plan |`，因担心未完成留空像“漏填”，凭 Markdown 肌肉记忆写下了 `| [x] | 顶栏主题开关... | ... |` 与 `| [ ] | 主题偏好持久化... | ... |`。
     - **报错自愈实测**：运行 `how_parser_proto.py` 命中 `line 41: invalid Done cell '[x]'; use '✓' for completed or leave column 1 blank for pending`；在不看脚本源码的情况下，**第 2 次仅凭报错文案一次改对为 `| ✓ |` 与 `|  |`（`EXIT_CODE=0`）**。
  2. **`veteran-user`（重度 solo 开发者多 PBI 实跑，独立 `%TEMP%/vet-how-trial-01` 临时 Git 沙盒）**：
     - **日常排版与 `git diff` 体感**：确认三尺度样稿（尤其 `Sprint 48` 4-PBI 重排）彻底根治了旧 2 列打勾挤歪标题的硬伤；把 shell `||` 与路径白名单下沉表外普通列表后清爽好读，施工打勾 `git diff` 仅聚焦行首 `| |` → `| ✓ |`。
     - **13 组刁钻边缘实跑挖出原型 v1 的 5 处真实代码缺陷（`Δ-1`..`Δ-5`）**：① 标题写 `(PBI-11) 常驻监听 UTF-8 读取与 Tier-2 沙盒 (fb-048, RAW-02)` 时，v1 的 `[A-Za-z]+-\d+` 盲扫把 `UTF-8`、`Tier-2`、`fb-048`、`RAW-02` 全误杀为越界 PBI 并清零 `PBI-11` 计数，且不支持纯数字 PBI ID；② Windows `open(..., 'w')` 首帧 `0 B` 空文件或未写完闭合 `Gate` 的流式帧仍会把 `WatcherSnapshotState` 清成 0 切片；③ 表内误插空行、无外框 GFM 表或前文行内三反引号 ```` ```foo``` text ```` 会静默吞切片且 `0` 报错；④ 合法双反斜杠紧邻竖线 `C:\foo\\|` 被单字符后顾误判，且 `< 3` 列报错文案误导去找未转义 `|`；⑤ `(PBI-10..11)` 区间简写静默丢掉 `PBI-11`、Python 与看板前端 JS 的 `_` 词边界不一致（`test_PBI-10_lock`）、以及第 2 列 `(PBI-10) ✓ 标题` 标签后打勾漏拦。

- **四象限反馈矩阵（`Feedback Capture Matrix`）**：

| `+` 经实测验证的亮点 | `Δ` 暴露的真实摩擦与原型缺陷 |
| --- | --- |
| • **视觉秩序与审美达标**：首列居中窄槽 `Done` + 次列静态左对齐 `(PBI-xxx) Slice` + 表内 1–2 句精炼计划，迷你冲刺与 `Sprint 48` 重排双端顺眼。<br>• **细则下沉表外解耦转义**：把含 `\|\|` 的 shell 命令与读写白名单放到表下圆点列表，大幅降低表格转义负担。<br>• **防呆报错可一次自愈**：盲测新人首填 `[x]` 后仅看 1 行报错即一次修对为 `✓` / 空白。 | • **`Δ-1` 归因正则盲扫误杀**：`UTF-8` / `Tier-2` / `fb-048` / `RAW-02` 被误判为未知 PBI，纯数字 ID 漏配。<br>• **`Δ-2` 常驻监听 `0 B` 首帧闪退**：覆盖写首帧 `0 B` 空串绕过了行级报错守卫。<br>• **`Δ-3` 表内空行与行内三反引号静默吞片**。<br>• **`Δ-4` 奇偶反斜杠 `\\\|` 切分错误与 `< 3` 列提示误导**。<br>• **`Δ-5` `(PBI-10..11)` 静默丢后半截、`_` 词边界分裂与标签后 `✓` 漏拦**。<br>• **新人冷启动摩擦**：关闭 Wiki 时空表头未明示 `✓`，新人首填易试 `[x]`，且人类键盘手敲 `✓` 不如 AI 顺手。 |
| **`?` 待定边界与角色视角张力** | **`💡` 已验证并合入原型 v2 / `PBI-148` 的改进项** |
| • **张力 1（模板空表头 vs 占位行）**：`first-time-user` 建议加 1 行 `\| <blank or ✓> \| <Slice> \| <Plan> \|` 免首填猜 `[x]`；`veteran-user` 则明确称赞「空表头零占位行免去每次删假行的机械动作」（默认维持 2 行纯空表头，靠公开 `quick-start` + 校验器一行精准提示兜底）。<br>• **边界 2（跨全局切片归因）**：禁止 `(PBI-10..11)` 隐式简写，遇简写直接报错提示显式展开为 `(PBI-10, PBI-11)`。 | • **当场迭代 `how_parser_proto.py` 至 v2（12 组 24 项断言全绿）**：① 归因限定于已知 PBI ID 与同前缀族（`PBI-\d+` + 括号纯数字 ID），对齐前端 `_` 边界，放行 `UTF-8`/`fb-048`/`RAW-02` 并显式拦截 `PBI-10..11`；② `WatcherSnapshotState` 增加非空与闭合 `Gate (How`/`## 4.` 锚点保护；③ 复用严格 `_fence_open`、支持无外框 GFM 表并拦截表内断行孤儿块；④ `(?<!\\)(?:\\\\)*\|` 奇偶反斜杠切分 + `< 3` / `> 3` 列分流提示；⑤ 拦截 `(PBI-10) ✓` 标签后旧勾及已签 `Gate` 空表告警；⑥ 在 `docs/quick-start*` 点明「签 `Gate` 锁范围，施工期回填首列 `✓`」。 |

- **PO 书面授权记录（`written handover`）**：
  - `2026-12-24T16:09+08:00` PO 原话：「`合回 main 开冲刺` / `而且，我发现fb06和48有点像，可能我们之前已经有类似的PBI了，那你就看着弄好吧。反正这回你要解决两个冲刺，一个how这一个，另一个就是48这个线，两个冲刺。`」
  - `2026-12-24T16:13+08:00` PO 原话：「`现在我全权授权给你，你帮我处理掉所有内容，最后升级一个版本号，0.10.1吧。然后注意，全部做完时候，应该处理掉所有分支，历史的旧分支也应该删除，只留main分支即可，远端也是一样，最后全部做完应该推送到远端，并且更新本机插件。`」

Gate (Test → Close): 2026-12-24T16:15:00+08:00 — 依据 PO 全权书面授权签批收口：采纳加固版方案 A+ 立项 PBI-148（连同 PBI-147 入 Sprint 49、去重整合 fb-048/fb-006 立项 PBI-149 入 Sprint 50），合回 main 后删除已收口 IdeoBacklog.md 与 ideo-how-table 分支，保留 prototype/* 供 Sprint 49/50 实施

