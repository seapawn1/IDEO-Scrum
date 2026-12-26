# 快速上手

一页，从装好插件到你的第一个冲刺收官。你在一个 Claude Code 或 DeepSeek Harness（DSH）会话里当 Product Owner，Scrum Master 陪在旁边。默认你懂 Scrum；插件自己的词，[词汇表](glossary.md)里有解释。

## 开始之前

- 插件已经装好（[README](../README.zh-CN.md#安装)，需要工作约定时一并装好伴生插件 `ideo-scrum-wiki`）；已经装过旧版的，看[升级说明](../README.zh-CN.md#升级)。
- 你的项目是个 git 仓库（强烈建议）：取消仓内冲刺归档文件与日常收官自动打 tag 后，冲刺历史回溯与 PBI／冲刺编号防重主要依赖 Git 提交历史（兼容保留的既有 `sprint-*` tag）。还没初始化的话，可以让 Scrum Master 替你运行 `git init`。

## 1. 叫出 Scrum Master

在 Claude Code 会话里：

```text
/ideo-scrum:master
```

这个 Claude Code 命令先依次调用 IDEO、Scrum 和 Sprint 内核（启用伴生插件时再加载 `ideo-scrum-wiki:wiki`），然后开始工作；不用你逐个调用。如果是在含多个独立产品 `scrum/`（或仅含 1 个非根子产品）的 Git Monorepo 中，首次调用时在命令后带上目标产品的相对路径（如 `/ideo-scrum:master packages/foo`，根产品传 `.`）或直接用自然语言点名目标产品，即可将该会话锁定在该产品轨道上。其他角色的顺序见[角色规矩](../plugins/ideo-scrum-wiki/skills/wiki/roles/five-roles.md)。

在项目目录里新开的 DSH **Standard** 会话中：

```text
/master
```

说你在做什么。在 DSH 里，任务可以和 `/master` 写在同一条消息里，跟在它后面。你是 Product Owner：价值和方向由你定，Scrum Master 为你服务。

## 2. 写产品日志

Scrum Master 和你一起写 `scrum/ProductBacklog.md`：产品、Product Goal、1.3 节完成的定义，还有几条条目。通常它会自己先把事实查清，再把只有你能定的事放进一条带编号的消息里，每个问题都附上推荐的答案。第 1 章开头是这样的：

```markdown
### 1.1 Product

| Commitment | Daily Quote: a small command that prints one quote a day. |
| --- | --- |

### 1.2 Product Goal

| Commitment | A morning ritual: a command you enjoy running every day. |
| --- | --- |
```

「Commitment」那几行逐字写着你的产品陈述和目标。除非实证推翻，它们保持不变。表下可以写解释，但解释不是承诺的一部分。如果你还说不出产品是什么、Product Goal 该是什么，说明共情还不够：Scrum Master 会陪你用 IDEO 五模式（Empathize 与 Define）补齐产品日志。

## 3. 开一个冲刺

请 Scrum Master 开一个冲刺并开始 Why。它会有一条 1:1 绑定的分支和一个文件夹 `scrum/sprint-01-<名字>/`，历经五个阶段、由五道显式阶段门（Gate）把关（`Why → What`、`What → How`、`How → Increment`、`Increment → Test` 与 `Test → Close`）。除非你把权限明确授予 Master 代理，每道阶段门都等你明确放行：

| 阶段 | 做什么 | 阶段门 / 交接 |
| --- | --- | --- |
| Why | 定下 Sprint Goal（`1.1`）与风险验证问题对（`1.2`），产品日志 `1.3` DoD 全程生效 | `Gate (Why → What)`（通过后 Master 先拉齐所需团队会话与各 worktree） |
| What | 按需画纯目标态体验图（`2.1`，零 HMW），在 `2.2` 自由完成 Scrum 精化并冻结 Test 通过线 | `Gate (What → How)` |
| How | Developer 拟定够开工即止的极简 3 列 `\| Done \| Slice \| Actionable Plan \|` 方案（`Actionable Plan` 格写 1–2 句精炼计划，多 PBI 冲刺在 `Slice` 列内联标注 `(PBI-xxx)`，微决策与文件／管道细则下沉表外列表，多路线取舍时拉入头脑风暴优先的 IDEO Ideate，待做切片首列 `Done` 留空） | `Gate (How → Increment)`（一并记下施工放行与 git 授权边界） |
| Increment | 施工构建（随切片完成在 `How` 首列 `Done` 严格填 `✓`——未完留空、不写 `[x]`，一次性探路原型严禁混入增量），在第 4 章记下自检与续接笔记后停手 | `Gate (Increment → Test)`（交接进入非施工方独立核验） |
| Test | 非施工方独立核验 Output Done、条目 AC、Outcome 信号与 `1.2` 风险回答 | `Gate (Test → Close)`（收官，或退回返工） |

看过第 3 章的轻量方案，再签署 `Gate (How → Increment)` 并指明允许的 git 范围（如仅限本分支本地提交）。单靠夸一句方案好不算放行：签下阶段门后才动手。你的第一个冲刺可以很小；半小时的活也开一个，每一步缩成一两行。

## 4. 做和测

由一个 Developer 会话（Claude Code 用 `/ideo-scrum:developer`，DSH 用 `/developer`）来做，极小改动也可由 Scrum Master 直接做。不管谁做，第 5 章（`Test`）都由非施工方独立审阅：Master 自己动过手或改动较大时，由 Master 派全新只读审阅子代理核验。跑 `Test` 前先在 `2.2` 冻结测试方法与通过线（纯文档或规约审阅走第一档只读 `stakeholder`；凡触及交互体感改动——CLI 命令、UI／视图、钩子／命令、会话与状态持久化或安装迁移——须至少包含一路在 `%TEMP%`／`/tmp` 隔离沙盒内亲手实跑的第二档实际体验者验收：可直接派承载 2.1 节角色卡的零配置沙盒子会话，或用可选的项目 `.claude/agents/` 体验角色卡）；施工期自检留在第 4 章，Developer 在 `Gate (Increment → Test)` 前硬停手并保持第 5 章留空，待 `Gate (Increment → Test)` 放行后转入独立 `Test`。第 5 章逐项留存适用 Output Done 护栏与条目判据的证据，单列 Outcome Done 信号，并回填 `1.2` 风险验证问题。

## 5. 收官

冲刺在 `Test` 达标并签下 `Gate (Test → Close)` 后进入收官；独立 `scrum/ideo-<名字>/` 探索夹（用 `ideo-backlog-template.md` 在 `main`、当前分支或独立 `ideo-<名字>` 分支上开启 `IdeoBacklog.md`，在 `## 3. Ideate` 下内联记录精炼外层脑暴要点与竞争方案对比、在不编号 `### Proposal` 小节收口选定方案，并内联记入测试证据与五模式 Gate，配同等重要的 `prototype/` 原型产物）则在方向落地或决定废弃时直接进入收官，无需先跑冲刺 `Test`。二者执行同一套轻快收官动作：Review 直接整夹删除活跃的 `scrum/sprint-01-<名字>/`（一并清理冲刺内临时探路原型），或删除已收口的 `scrum/ideo-<名字>/IdeoBacklog.md` 与已合入分支而允许暂未采纳或延后跟进的未应用 `prototype/*` 原型保留在 `ideo-<名字>/` 夹内直至后续冲刺采纳或淘汰（不再生成归档文件与归档总索引），将持久规格归入仓库根目录 `docs/`，并刷新 `scrum/ProductBacklog.md`（回写探索结论或从第 `3` 章移出已完成卡片）。Retro 只把高杠杆可复用教训——以及被否决或做废条目的负结果以防重复踩坑——一条一档写进项目记忆，绝不写进指令文件或按冲刺打包的汇总档（没有可复用内容就不写）。一个收官提交装入 Review 与 Retro 实际产生的仓内改动并直接合入 `main`，默认不再自动打 `sprint-*` tag（仅在你为发版或里程碑显式指定时才创建 annotated tag，既有历史 `sprint-*` tag 永久保留、绝不执行 `git tag -d`）；推送仍等明确授权。

## 值得记住的规矩

1. 跨过或退回 `Gate` 须有你、获权代理的 Master 或已开启的限时等待超时放行（[workflows/stage-gates.md](../plugins/ideo-scrum-wiki/skills/wiki/workflows/stage-gates.md)、[workflows/timed-waiting.md](../plugins/ideo-scrum-wiki/skills/wiki/workflows/timed-waiting.md)）。
2. `Gate (How → Increment)` 一并写明施工放行与 git 授权边界（[workflows/lightweight-how-and-build.md](../plugins/ideo-scrum-wiki/skills/wiki/workflows/lightweight-how-and-build.md)）。
3. 承诺固定不变，方案保持轻量可调（[artifacts/commitments-and-dod.md](../plugins/ideo-scrum-wiki/skills/wiki/artifacts/commitments-and-dod.md)）。
4. Developer 在 `Gate (Increment → Test)` 前停手并保持第 5 章留空，且正式 `Test` 绝不由施工方自审（[workflows/independent-test.md](../plugins/ideo-scrum-wiki/skills/wiki/workflows/independent-test.md)）。
5. 日志就是交接：冲刺日志头部的 `Now` 与 `Waiting for PO` 加第 4 章笔记，足以让新会话零猜测接手（[workflows/session-handoff.md](../plugins/ideo-scrum-wiki/skills/wiki/workflows/session-handoff.md)）。

## 向 Master 授权放权

一旦方向清楚，你可以向 Master 书面放权：Master 的可获授决策上限与你 100% 对等，在人类价值问责下代为过阶段门、定范围、调承诺与收官，并严守 L1/L2/L3 三层升报边界（[roles/escalation-tiers.md](../plugins/ideo-scrum-wiki/skills/wiki/roles/escalation-tiers.md)）：你在场未放权时（L1）直接请示你；放权且你不在场时，对书面授权内的不确定权衡（L2）由 Master 通过伴生 `second-opinion`（以满档思考强度唤起只读 `advisor`，或显式指派 `2.1` 角色卡、`Subject matter expert (SME)` 或 `Governance` 身份的第一档只读 `stakeholder`）获取去偏反证后拍板并在日志留痕；触及 L3 红线（`git push`、公开发版、删除未合入工作、外部写操作、更改 `Product`／`Product Goal`、推翻你明确拍板的品味或既定否决、重大方向转弯，除非书面交接明文逐项豁免）时，只能先整理利弊与推荐方案后硬停等你确认——沉默与超时永不构成 L3 授权。此外，你也可单独开启可选的 5 分钟限时等待模式：Master 在等待前先写明默认推荐方案，5 分钟内无新指示仅自动推进该已声明的默认方案（绝不超时自动执行不可逆对外或 L3 动作）。在日志里记下授权即可，例如：

```text
授权记录，2026-12-12：Product Owner 将 Sprint 01 的各阶段门与范围／方案决策权授予 Master；git push 与公开发版仍等 Product Owner 明确确认。
```

## 迷路了怎么办

- 问「现在到哪了？」：Scrum Master 读 `Now` 和 `Waiting for PO` 两行，告诉你。
- 打开看板：请 Scrum Master 或 Supporter 启动本地只读实时看板（或配置 `.claude/launch.json` 预览），也可在你的项目根目录用 Python 3（`python` 或 `python3`）运行 `python -I -X utf8 <plugin-root>/board/scrum-board-server.py --project .`（填已装 Claude 插件缓存目录或 DSH 本地克隆路径；在本仓库内即 `plugins/ideo-scrum/board/scrum-board-server.py`）并打开 `http://127.0.0.1:8765`（`--port <端口>` 可改端口）——它自动识别单根项目或 Monorepo 多 `scrum/` 产品，随日志与分支变化自动就地更新，并在编辑器半截保存时保留上一有效视图，全程无需 AI 介入。若只需一次性离线 `file://` 静态文件而不常驻服务，加上 `--write-static scrum/ScrumBoard.html`（省略路径参数亦默认写入 `scrum/ScrumBoard.html` 并在写出后立即退出），或由独立秘书会话中的 `supporter`（Claude Code 用 `/ideo-scrum:supporter`，DSH 用 `/supporter`）及单窗口 Scrum Master 按需委派的轻量辅助子代理照 [`artifacts/stateless-board.md`](../plugins/ideo-scrum-wiki/skills/wiki/artifacts/stateless-board.md) 与 [`artifacts/board-extraction.md`](../plugins/ideo-scrum-wiki/skills/wiki/artifacts/board-extraction.md) 写出单根 `scrum/ScrumBoard.html`（无需切换角色、不打断冲刺推进；按仓库策略忽略或在 `main` 追踪，Developer 工作树内保持不改，`file://` 打开零网络请求）。
- 想弄清人要什么或发散方案，用 IDEO 五模式找 Scrum Master 或 Developer——或直接点名 `ideo-kernel`（多方法或跨会话探索可在 `main`、当前分支或独立 `ideo-<名字>` 分支上开启 `scrum/ideo-<名字>/IdeoBacklog.md`）。
- 想请一个外部利益相关者视角：纯文档或规约审阅传入 `scrum/ProductBacklog.md` 2.1 节的一行角色卡，召唤第一档只读 [`stakeholder`](../plugins/ideo-scrum/agents/stakeholder.md) 子代理（或 DSH `stakeholder` 工具）；涉及交互体感改动时，则在 `%TEMP%`／`/tmp` 隔离沙盒内派承载该 2.1 节角色卡的第二档实际体验者子会话（或可选的项目 `.claude/agents/` 体验角色卡）亲手实跑（[roles/stakeholder-sandbox.md](../plugins/ideo-scrum-wiki/skills/wiki/roles/stakeholder-sandbox.md)，英文）。
- 想在待决问题上拿一份无偏独立第二意见（启用 `ideo-scrum-wiki` 时）：直接用自然语言显式提出或运行 `/second-opinion`（Claude Code 中亦可用 `/ideo-scrum-wiki:second-opinion`），[`second-opinion`](../plugins/ideo-scrum-wiki/skills/second-opinion/SKILL.md) 会剥离既有讨论倾向，以宿主最高可用推理档位加 `max` 思考强度唤起全新只读 [`advisor`](../plugins/ideo-scrum-wiki/agents/advisor.md) 子代理独立举证。
