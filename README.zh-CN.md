<p align="center"><img src="plugins/ideo-scrum/icon.png" width="96" alt="IDEO-Scrum 图标：一个环绕着菱形的环"></p>

# IDEO-Scrum

一个面向 Claude Code 和 DeepSeek Harness（DSH）的插件：把 Design Thinking 与 Scrum Sprint 带给你一个人加 AI 做的项目。**v0.10.1**

[English](README.md) · [安装](#安装) · [快速上手](docs/quick-start.zh-CN.md) · [词汇表](docs/glossary.md) · [更新记录](CHANGELOG.md)（英文）

> **授权提示。** 本插件里 d.school 的材料只许非商业使用，所以本仓库不算 OSI 意义上的开源软件。见[授权与署名](#授权与署名)。

## 这是什么

一个人带着 AI 做项目，规矩和工作的进度都在你脑子里和聊天里。会话结束，或者被压缩，它们就跟着没了。AI 会跑偏，除了做的那一个，没有别人看它做了什么。

IDEO-Scrum 给这份工作配一支 Scrum 团队。你当 Product Owner：方向、目标、哪些条目进冲刺、什么时候跨过阶段门（Gate），都由你定（也可把决策权明确授权给 Master 代理）。AI 扮演 Scrum Master（`master`）、Developer（`developer`）和 Supporter（`supporter`，秘书）三个角色命令，并配一个硬件只读的 `stakeholder` Agent 提供外部视角（涉及交互体感改动时，再配合在隔离临时沙盒内亲手实跑的实际体验者子会话或可选项目角色卡）。纯方法论原典与骨架模板放在主插件 `ideo-scrum` 里，个人工作约定与多会话编排放在可选伴生插件 `ideo-scrum-wiki` 里，随时可以真正启停。遇到「人要什么」「什么样算好」这类问题，它会把 IDEO 和斯坦福 d.school 的五模式作为共享工具箱带进每一次冲刺。所有东西都写进你仓库里的纯 Markdown 日志，换一个新会话，读日志就能接着干。

它不是项目管理工具：不接 JIRA 或 Linear，也不是给团队用的平台。

## 一次会话大概什么样

这是 Claude Code 里的简化示例，不是实录；措辞会不一样。要看的是显式阶段门（Gate）：默认跨入下一阶段前都等你签门禁放行，不把认可上个结果当成继续做的许可。

```text
你：           /ideo-scrum:master
               我想一个人做个小命令行工具，每天打印一句名言。帮我起个头。
Scrum Master： 先写产品日志：这个产品是什么，接下来要做到什么？
你：           每天早上打印一句名言。一个月后我还乐意用，就算做到了。
Scrum Master： 已写进 scrum/ProductBacklog.md：产品、Product Goal、三条条目。
               要开一个冲刺吗？
你：           开，先开始 Why。
Scrum Master： Why，Sprint Goal：「每日一句：从清单里打印一句名言；加一句名言只要一条命令。」
               是否签署 Gate (Why -> What) 进入 What？
你：           签，进入 What。
               ……What：在 2.2 精化条目；Gate (What -> How) 放行后，Developer 拟定轻量方案……
Developer：    轻量方案已写进冲刺日志第 3 章，请签 Gate (How -> Increment)。
你：           签 Gate (How -> Increment)，允许本地提交。
               ……Developer 施工并在第 4 章记自检与笔记，停在 Gate (Increment -> Test) 前；放行后进入第 5 章 Test 独立审阅，经 Gate (Test -> Close) 收官……
```

留在你仓库里的是可以直接读、直接改的纯 Markdown：常驻的 `scrum/ProductBacklog.md`，以及冲刺活跃期存于工作区的 `scrum/sprint-01-<名字>/SprintBacklog.md`（收官删夹后，历史保留在 Git 提交记录中）。[快速上手](docs/quick-start.zh-CN.md)一步一步带你走完全程。

## 适合谁

适合：

- 你用 Claude Code 或 DSH 做自己的项目，懂 Scrum，或者愿意把 Scrum Guide 放在旁边读（插件自带）。
- 你想让规矩跟着插件走，不用每个会话重新口述；会话断了、被压缩了，能从停下的地方接上。

不适合：

- 你要接 JIRA 或 Linear，或者要一个给整个团队用的平台。
- 你想让项目彻底脱离人类价值问责：除非你明确向 Master 放权，阶段门默认停下来等你放行。
- 你要一字不差的 Scrum Guide：见[和教科书上的 Scrum 有什么不同](#和教科书上的-scrum-有什么不同)。

## 安装

你的项目最好是个 git 仓库；没有的话，Scrum Master 可以替你建。

**Claude Code。** 在 Claude Code 会话里（安装核心方法论主插件 `ideo-scrum`；需要多会话编排与日志工作约定时，一并安装伴生插件 `ideo-scrum-wiki`）：

```text
/plugin marketplace add seapawn1/IDEO-Scrum
/plugin install ideo-scrum@ideo-scrum
/plugin install ideo-scrum-wiki@ideo-scrum
/reload-plugins
```

检查：在终端里运行 `claude plugin list`，里面 `ideo-scrum@ideo-scrum`（以及已装的 `ideo-scrum-wiki@ideo-scrum`）显示已启用。

**DeepSeek Harness（DSH `0.2.2-rc.5`+）。** 这里的版本号是 DSH 宿主版本，不是 IDEO-Scrum 插件版本（`0.10.1`）。把本仓库克隆到会一直保留的目录。在 DSH 侧栏打开**插件 → 添加插件**，在**包名或地址**里填本仓库根目录（有 `package.json` 的目录）的绝对路径，然后点**安装**。DSH 把 `@seapawn/ideo-scrum` 链接到这个目录，不会复制一份。到你要做的项目目录新开一个 **Standard** 会话。

## 升级

**Claude Code。** 在终端里运行（若还安装了伴生插件，也一并运行 `claude plugin update ideo-scrum-wiki@ideo-scrum`）：

```sh
claude plugin update ideo-scrum@ideo-scrum
```

然后在已经打开的会话里运行 `/reload-plugins`。第三方市场默认不会自动更新：想让 Claude Code 代劳，打开 `/plugin`，进 Marketplaces，选 `ideo-scrum`，选 Enable auto-update。每个版本改了什么，见[更新记录](CHANGELOG.md)（英文）。

从 `0.6.3` 升到 `0.7.0`，Claude Code 上已验（2.1.326，`claude plugin update` 成功、已启用，未卸载）。从 `6.0.3` 升到 `0.7.0` 预计是同一条更新路径，尚未验。DSH 上 `0.7.0` 的路径已在 2026-11-23 用桌面端 profile 的临时副本核过（桌面端本身未开）。要核对实际加载的是哪一版，以及 DSH 的迁移，见[已装用户怎样迁移](docs/maintaining.zh-CN.md#已装用户怎样迁移)。

**DSH。** 在 DSH `0.2.2-rc.5` 上，指向本地目录的链接在插件详情页没有原地更新按钮，只有**卸载**。`6.0.3 → 0.6.3` 实测通过的路径是：在**插件**页**卸载**旧链接，再用**添加插件**填新路径，重启 DSH，然后新开一个 **Standard** 会话。原地更新链接仓库未单独实测。

**迁移旧仓库日志。** 升级已有项目时，若 `scrum/ProductBacklog.md` 仍在使用旧 7 列宽表、`## 3` 下的孤立子标题（如 `当前的 PBI`）、`#### <ID>: <Title>` 卡片或内联归档节，或 `SprintBacklog.md ## 3. How` 仍在使用旧 4 列工作项表或旧 2 列 `| Slice | Actionable Plan |` 表，请删除孤立子标题并在 `## 3. Product Backlog Items` 下直接挂 `### <ID>: <Title>` 分块卡片（见 [`product-backlog-template.md`](plugins/ideo-scrum/template/product-backlog-template.md)），删除内联归档节及历史遗留冲刺归档夹（已收官冲刺历史留在 git 提交历史与保留的既有 `sprint-*` tag 中，持久规格归入 `docs/`，可复用教训与被否决 PBI 负结果写入项目记忆），并将 `## 3. How` 改为正式 3 列 `| Done | Slice | Actionable Plan |` 表（`| :---: | --- | --- |`，已完成切片在首列填 `✓`、未完留空，多 PBI 冲刺在第 2 列 `Slice` 保留内联 `(PBI-xxx)` 归属标签，微决策与文件／管道细则沉入表外列表；见 [`sprint-backlog-template.md`](plugins/ideo-scrum/template/sprint-backlog-template.md) 与 [`artifacts/board-extraction.md`](plugins/ideo-scrum-wiki/skills/wiki/artifacts/board-extraction.md)，英文）。

## 第一句话怎么说

在 Claude Code 会话里，叫出三个角色命令之一：

```text
/ideo-scrum:master          # Scrum Master：统筹 Planning、阶段门、Review 和 Retro；保护上下文；分派审阅
/ideo-scrum:developer       # Product Developer：估条目尺寸、拟轻量 How、做一次性探路原型、构建增量
/ideo-scrum:supporter       # Supporter（秘书）：0 决策杂活（刷看板、汇总）与向 Master/Dev 逐字原话传话
```

每个 Claude Code 角色命令都会先按顺序调用所需核心内核，启用 `ideo-scrum-wiki` 时其 `PostToolUse` 钩子会接着提示加载 `ideo-scrum-wiki:wiki`（见[角色规矩](plugins/ideo-scrum-wiki/skills/wiki/roles/five-roles.md)）。需要外部视角挑刺时，传入 `scrum/ProductBacklog.md` 2.1 节的一行角色卡，在全新子代理中唤起只读 [`stakeholder`](plugins/ideo-scrum/agents/stakeholder.md) Agent——触及交互体感改动（CLI 命令、UI／视图、钩子／命令、会话与状态持久化或安装迁移）时，则派承载该 2.1 节角色卡的隔离 `%TEMP%`／`/tmp` 沙盒体验子会话（或可选的项目 `.claude/agents/` 体验角色卡）亲手实跑。启用 `ideo-scrum-wiki` 时，若你在待决问题上显式要求独立第二意见（用自然语言或 `/second-opinion`、`/ideo-scrum-wiki:second-opinion`），[`second-opinion`](plugins/ideo-scrum-wiki/skills/second-opinion/SKILL.md) 会剥离既有倾向打包去偏简报，并以宿主最高可用推理档位加 `max` 思考强度（`effort: max`）唤起全新只读 [`advisor`](plugins/ideo-scrum-wiki/agents/advisor.md) 子代理。

在 DSH **Standard** 会话里，用原生的技能入口：

```text
/master
/developer
/supporter
```

可以直接输入，也可以从 `/` 提示里选（需要外部角色视角时调用只读 `stakeholder` 工具或 `Stakeholder` 预设；`config.rules` 为 `"wiki"` 且你显式请求独立第二意见时，可调用 `/second-opinion` 与只读 `advisor` 工具或预设）。任务可以跟在同一条消息里：`/master 帮我规划下个冲刺。` 在 DSH 中，角色按顺序带入 IDEO 内核、Scrum 内核和（未设 `config.rules="off"` 时的）Wiki，Sprint 按需加载（或用 `/master /sprint-kernel` 显式加载）。DSH 也会识别句中独立出现的 `/名称`；只是提及名称时，在输入里用反引号包住它。

在 Claude Code 中，也可以用自己的话说：

```text
用 ideo-scrum 帮我规划下个冲刺，我们有 5 个待办项要精化
这个功能要不要做我拿不准，先做一轮用户访谈研究
```

什么时候加载什么：Scrum、冲刺的材料和伴生 Wiki 只有召唤才来——叫出角色，点名 `ideo-scrum`、它的某个内核或 `ideo-scrum-wiki`，或者要求建改它的日志；泛泛问 Scrum，照常回答。在 Claude Code 里，做原型、做测试时，IDEO 的方法常会自己介入；发散、定义问题时，模型多半直接作答，想用它的方法就点名 `ideo-kernel`（已知的限制）。

## 和教科书上的 Scrum 有什么不同

IDEO-Scrum 有意在一处根本设定上和官方 Scrum／SGEP 指南不一样，连同理由记在 [`departures.md`](plugins/ideo-scrum-wiki/skills/wiki/architecture/departures.md#departures-from-the-official-guides)（英文）：

| 这里 | 为什么 |
| --- | --- |
| 只有 Product Owner 必须是人 | 一个人和 AI 一起干活，价值上的决定留在他手里 |

## 工作成果放在哪

你的项目里会长出一个清爽的 `scrum/` 文件夹（Monorepo 多独立产品下为各产品自己的 `<track>/scrum/`），不再套一层 `documents/`。这是伴生约定的布局；你的项目自己有地方放，就用自己的。

| 路径 | 里面放什么 |
| --- | --- |
| `scrum/ProductBacklog.md` | 产品日志：产品、Product Goal、1.3 节 DoD、利益相关者角色卡与条目 |
| `scrum/sprint-NN-<名字>/SprintBacklog.md` | 与分支 1:1 绑定的当前活跃冲刺，从 Why 到 Test，连同施工笔记（收官后直接删除活跃夹并合入 `main`，默认不自动打 tag） |
| `scrum/ideo-<名字>/IdeoBacklog.md` | 并行的多方法 IDEO 五模式探索夹——`## 3. Ideate` 下的精炼脑暴要点与竞争方案对比、收口选定方案的不编号 `### Proposal` 小节、测试证据与五模式 Gate 内联记入 `IdeoBacklog.md`，配同等重要的 `prototype/` 原型产物（收官走统一 Review + Retro 删除 `IdeoBacklog.md` 与已合入分支，暂未采纳或延后跟进的未应用 `prototype/*` 原型可保留在 `ideo-<名字>/` 下直至后续冲刺采纳或淘汰） |
| `scrum/ScrumBoard.html` | 看板（离线静态快照）：可选的无状态单页 `file://` 视图，呈现产品、开着的冲刺及活跃 `scrum/ideo-*/` 日志，与本地实时常驻服务 `scrum-board-server.py` 配套 |

插件把这些文件叫日志：产品日志就是 Product Backlog，冲刺日志就是 Sprint Backlog。大型常驻参考文档归入仓库根目录 `docs/`，不塞进 `scrum/`；跨冲刺教训与被否决 PBI 的负结果写入项目记忆；已收官冲刺历史通过 git 提交历史（及保留的既有或 PO 指定 `sprint-*` annotated tag）回溯。真实的例子就是本仓库自己的 `scrum/` 文件夹，中文写的：先看 [`ProductBacklog.md`](scrum/ProductBacklog.md)。

## 看板和 hook

项目里日志一多，有两样小东西帮你找回方位。

**看板。** 可直接让 Scrum Master 或 Supporter 启动零外部依赖的本地只读常驻看板服务（或配置 `.claude/launch.json` 预览项），也可在你的项目根目录用 Python 3（`python` 或 `python3`）指向已装插件脚本运行 `python -I -X utf8 <plugin-root>/board/scrum-board-server.py --project .`（填 Claude 插件缓存目录或 DSH 本地克隆路径；在本仓库内即 `plugins/ideo-scrum/board/scrum-board-server.py`），随后在浏览器打开 `http://127.0.0.1:8765`（可用 `--port <端口>` 或 `PORT` 改端口）：它自动识别单根仓库或 Monorepo 多 `scrum/` 产品轨道（遵循 `.ideo-scrum-tracks` 清单或安全目录发现），单轨项目保持舒展双栏排版，多轨项目在顶部呈现跨轨耦合态势总览条，并随工作区日志与本地分支变化自动就地更新（编辑器 `0 B` 截断或半截保存时自动保留上一有效快照防闪屏），全程零 AI 介入。若需要不常驻服务进程的离线 `file://` 静态快照，运行 `--write-static scrum/ScrumBoard.html`（省略路径参数亦默认写入 `scrum/ScrumBoard.html` 并在写出后立即退出；或由独立秘书会话中的 `supporter`、或在单窗口 Scrum Master 会话中按需／收官后委派轻量辅助子代理写出单根 `scrum/ScrumBoard.html`，无需切换 Master 角色、不打断冲刺推进——按仓库策略选择忽略或在 `main` 追踪，Developer 工作树内保持不改，`file://` 打开时零网络请求）。一张流向图画出产品（短名与第 `3` 章分块条目）、每条流进哪个冲刺，以及活动路径（`scrum/ideo-*/`）下的全部 IDEO 探索日志——按 `For:` 挂在产品或开着的冲刺下，`For:` 未填或指向已关闭冲刺时以「未挂靠」列在产品层。点冲刺卡看目标、路线、五道 Gate、`Waiting for PO` 与 3 列 `How` 切片进展（首列 `Done` `✓`），点 IDEO 胶囊看探索问题、当前进展、五模式 Gate、`Waiting for PO` 与服务的日志。它是为瞥一眼做的：宽屏、竖屏、手机上都读得顺，配色跟着系统的浅色或深色；约定细则见 [`artifacts/stateless-board.md`](plugins/ideo-scrum-wiki/skills/wiki/artifacts/stateless-board.md) 与 [`artifacts/board-extraction.md`](plugins/ideo-scrum-wiki/skills/wiki/artifacts/board-extraction.md)（英文）。

![本仓库的看板，由它自己的日志画出，浅色](docs/images/board-overview-light.png)

![同一张看板，深色](docs/images/board-overview.png)

**承诺。** 产品、Product Goal 和 Sprint Goal 逐字来自日志的单行承诺表；Outcome Done 与 Output Done 的短护栏来自 `scrum/ProductBacklog.md` 1.3 节的 `护栏`（`Guardrail`）列（附一句回查 1.3 节信号与标准细则的短提示）；单个冲刺开着时，还会把该冲刺 1.2 节的 `风险`（`Risk`）列作为非承诺风险提醒一并附上。提醒按 `scrum/` 下的活动路径（`scrum/sprint-*/`）发现冲刺日志，已经结束、尚待收官清理的日志也可能仍在那里；发现日志或报出数量，都不代表阶段门已放行：要查 `Now` 和日志中的 `Gate` 行。

- **Claude Code：** `ideo-scrum` 里一个小 hook 在会话开始、恢复、压缩或承诺变化时，把承诺逐字放进上下文。在含多个独立产品 `scrum/`（或仅含 1 个非根子产品，或配置了可选仓根 `.ideo-scrum-tracks` 清单）的 Git Monorepo 中，未选轨时它只列出中立的 `路径｜Product` 名片；通过 `/ideo-scrum:master <path>` 或自然语言唤起角色一步锁定单个产品轨道后，锁状态保存在仓外 `$CLAUDE_PLUGIN_DATA` 中，跨 worktree、压缩与子代理全程不串轨（本地常驻服务 `scrum-board-server.py` 同时实时监测全部已发现轨道，静态快照 `scrum/ScrumBoard.html` 则面向单根仓库或仓根 `.` 主轨道），普通单根仓库则保持零感知原样。它要 POSIX 的 `sh`：Windows 上要装 Git for Windows。没在 macOS 上试过。
- **DSH：** 每次模型执行前，插件读取当前检出的日志。在首次使用、文字变化或压缩移除了上次快照时，把承诺快照补进上下文。压缩后的补入已在 DSH `0.2.2-rc.5` 配插件 `0.6.3` 上实机验证。活动路径下发现的冲刺日志不止一份时，只报该数量，不替你选目标。自动读不到承诺时，让角色重读原日志。不用 shell hook。
- 要关闭承诺提醒，Claude Code 可把 `IDEO_SCRUM_COMMITMENTS=off` 设在设置文件的 `env` 或 shell 里，DSH 在启动前设置该环境变量。要彻底关闭工作约定层（`ideo-scrum-wiki`）：Claude Code 直接在 `/plugin` 里禁用或卸载 `ideo-scrum-wiki@ideo-scrum`——技能（`wiki`、`second-opinion`）、只读 `advisor` 子代理与钩子会从 `/` 菜单、模型技能表与子代理列表连根卸载、零残留（无头对照测试亦支持 `IDEO_SCRUM_RULES=off`）；DSH 在 `ideo-scrum` 插件配置中设 `config: { "rules": "off" }`（或启动前设优先覆盖它的 `IDEO_SCRUM_RULES=off`），触发插件重挂载并零残留卸载 `wiki`、`/second-opinion` 与动态 `advisor` 预设／工具（`config.rules` 默认 `"wiki"`，向后兼容 `"memory"` 别名）。

## 了解更多

- [快速上手](docs/quick-start.zh-CN.md)：一页，从装好到走完你的第一个冲刺
- [词汇表](docs/glossary.md)：插件自己的词
- [维护 IDEO-Scrum](docs/maintaining.zh-CN.md)：两个宿主共用一份正文、仓库规则从哪里读、怎样迁移与核验候选版本
- [Wiki](plugins/ideo-scrum-wiki/skills/wiki/SKILL.md)：各角色共用的可选工作约定；与官方指南唯一一处有意偏离记在它的 `architecture/departures.md`（英文）
- [更新记录](CHANGELOG.md)：每个版本改了什么（英文）

## 授权与署名

本仓库的原创部分（双插件结构、技能的组织方式、分布在 `ideo-kernel/methods/` 与 `sprint-kernel/methods/` 下的七份原创方法、`raws/` 原料库，以及 `scrum/` 里的工作记录）以 [MIT 许可](LICENSE)发布。插件里带的第三方方法与摘录来自三个来源，各有各的条款，MIT 不覆盖它们：

| 来源 | 许可 |
| --- | --- |
| *The Scrum Guide* 2020，Ken Schwaber 与 Jeff Sutherland | CC BY-SA 4.0 |
| *Scrum Guide Expansion Pack* 2026.1，Ralph Jocham、John Coleman 与 Jeff Sutherland | CC BY-SA 4.0 |
| *Design Process Mini-Guide*（2010）与 *Design Thinking Bootleg*（2018），Stanford d.school | CC BY-NC-SA 3.0 Unported 与 4.0（非商业） |

d.school 的许可禁止商业使用，所以本仓库不算 OSI 意义上的开源软件。打算商业使用的话，先读 [ATTRIBUTION.md](ATTRIBUTION.md)。

每一份摘录都写明了出处和许可，[ATTRIBUTION.md](ATTRIBUTION.md) 列出了它们各在哪里。IDEO-Scrum 是独立的作品，和 Scrum.org、scrumexpansion.org、Stanford d.school、IDEO 都没有关联。

## 反馈

发现了问题，或者有想法？开一个 [issue](https://github.com/seapawn1/IDEO-Scrum/issues)。写上你在哪里用（Claude Code 还是 DSH、它的版本、你的操作系统）、你说了什么、你看到了什么，会有帮助。

## 文件

| 路径 | 是什么 |
| --- | --- |
| `plugins/ideo-scrum/` | 核心 Claude Code 主插件与共用框架源：三个角色命令（`master`、`developer`、`supporter`）、只读 `stakeholder` Agent、三个内核（`ideo`、`scrum`、`sprint`）、`template/` 下的纯骨架日志模板，以及 `board/` 下的双模看板模板与本地只读常驻看板服务 |
| `plugins/ideo-scrum-wiki/` | 可选伴生 Claude Code 插件（`ideo-scrum-wiki:wiki`、按需去偏 `second-opinion` 技能与默认 `effort: max` 的只读 `advisor` Agent）：承载工作约定、角色授权、阶段门、`scrum/` 目录布局与看板提取规则 |
| `dsh/`、`package.json`、`cordis.patch.yml` | DSH 适配与插件包入口（按 `Config` 规约开关动态挂载 `wiki`、`second-opinion` 与只读 `advisor`，以及静态单源只读 `stakeholder` 预设与工具） |
| `docs/` | 快速上手、词汇表、维护说明与常驻项目参考文档 |
| `raws/` | 结构化个人方法论原料库（不打入双端分发包） |
| `scrum/` | 本项目自己的 Scrum 工作，中文写的：`ProductBacklog.md` 与活跃 `sprint-NN-*/`、`ideo-*/` 日志（已收官冲刺历史留在 git 提交历史与保留的既有 `sprint-*` tag 中） |
| `scripts/` | 文档和看板检查、首次冲刺体验测试 |
| `.claude-plugin/` | Claude Code 市场清单（含 `ideo-scrum` 与 `ideo-scrum-wiki`） |
| `LICENSE`、`ATTRIBUTION.md`、`CHANGELOG.md`、`AGENTS.md`、`CLAUDE.md` | 许可、来源和它们的条款、更新记录、改这个仓库时用的指令（正文在 `AGENTS.md`，`CLAUDE.md` 导入它） |
