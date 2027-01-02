<p align="center"><img src="plugins/ideo-scrum/icon.png" width="96" alt="IDEO-Scrum 图标：一个环绕菱形的环"></p>

# IDEO-Scrum

一个面向 Claude Code 和 DeepSeek Harness（DSH）的插件：把 Design Thinking 与 Scrum Sprint 带给你和 AI 一起做的项目。**v0.10.6**

[English](README.md) · [安装](#安装) · [快速上手](docs/quick-start.zh-CN.md) · [词汇表](docs/glossary.md) · [更新记录](CHANGELOG.md)

> **授权提示。** 本插件中的 d.school 材料只许非商业使用，所以本仓库不算 OSI 意义上的开源软件。见[授权与署名](#授权与署名)。

> **状态：已暂停于 `v0.10.6`。** 当前已暂停主动开发（待完整审阅后再定后续），未计划在此发布 `0.11.0` 或 `1.0.0`，本仓库已按可随时解除的 GitHub 只读归档（Archive / Unarchive）状态准备。`plugins/ideo-scrum/skills/ideo-kernel/` 与 [ATTRIBUTION.md](ATTRIBUTION.md) 中的全部声明与署名均予保留；暂停理由见 [docs/archive-note.md](docs/archive-note.md)。

## 这是什么

IDEO-Scrum 把产品、冲刺和探索工作写进 Markdown 日志，让新会话读完就能接着做。它提供三个角色命令——Scrum Master、Developer 和 Supporter，三个方法论内核、纯骨架日志模板、看板与 Stakeholder Agent。Stakeholder 使用宿主为该角色配置的工具，提供外部评估；它不会接管实现工作或 Product Owner 的决策。

它面向一个人和 AI 协同做项目。它不是项目管理平台，也不集成 JIRA 或 Linear。

## 安装

**Claude Code。** 添加市场、安装唯一插件，然后重载插件：

```text
/plugin marketplace add seapawn1/IDEO-Scrum
/plugin install ideo-scrum@ideo-scrum
/reload-plugins
```

在终端运行 `claude plugin list`，确认 `ideo-scrum@ideo-scrum` 已启用。

**DSH（`>=0.2.2-rc.5 <0.3.0`）。** 将本仓库克隆到固定位置。在**插件 → 添加插件**中输入仓库根目录的绝对路径——即包含 `package.json` 的目录——并安装。到要使用插件的项目中新开一个 **Standard** 会话。

## 第一句话

在 Claude Code 中叫出一个角色：

```text
/ideo-scrum:master
/ideo-scrum:developer
/ideo-scrum:supporter
```

或在 DSH Standard 会话中叫出对应角色：

```text
/master
/developer
/supporter
```

角色按需加载 IDEO 与 Scrum 内核；Sprint 指引可按需加载。说说你在做什么，Scrum Master 会协助建立产品日志，并一起判断是否开冲刺。

## 工作成果放在哪

标准布局是在每个产品下放一个 `scrum/` 目录。Monorepo 可以使用 `<track>/scrum/` 这样的产品轨道。

| 路径 | 内容 |
| --- | --- |
| `scrum/ProductBacklog.md` | 产品、Product Goal、完成的定义、利益相关者与有序工作 |
| `scrum/sprint-<id>-<name>/SprintBacklog.md` | 活跃冲刺的 Sprint Goal、入选工作、方案、增量记录与 Test |
| `scrum/ideo-<id>/IdeoBacklog.md` | 探索发现与决定；也可嵌套在活跃冲刺内 |
| `scrum/ScrumBoard.html` | 可选的离线看板快照 |

日志都是纯 Markdown。已收官冲刺历史留在 Git。长期项目规格放在仓库根目录的 `docs/`。

## 看板和承诺

- 用 Python 3 运行 `plugins/ideo-scrum/board/scrum-board-server.py --project .`，在 `http://127.0.0.1:8765` 打开实时本地看板；传入 `--write-static scrum/ScrumBoard.html` 可一次性写出离线快照。
- 看板会发现产品、冲刺和 IDEO 日志，并随本地文件或分支变化更新。
- 承诺集成会按需把产品、Product Goal、完成定义护栏与 Sprint Goal 放进上下文。设 `IDEO_SCRUM_COMMITMENTS=off` 可关闭。

## 和教科书上的 Scrum 有什么不同

| 这里 | 为什么 |
| --- | --- |
| Product Owner 必须是人 | 人类对产品价值和方向承担责任，AI 协助完成工作 |

## 授权与署名

插件原创内容以 [MIT 许可](LICENSE)发布。插件包含的第三方材料适用各自条款，不受 MIT 覆盖：

| 来源 | 许可 |
| --- | --- |
| *The Scrum Guide* 2020 | CC BY-SA 4.0 |
| *Scrum Guide Expansion Pack* 2026.1 | CC BY-SA 4.0 |
| Stanford d.school *Design Process Mini-Guide*（2010）与 *Design Thinking Bootleg*（2018） | CC BY-NC-SA 3.0 Unported 与 CC BY-NC-SA 4.0；仅限非商业 |

作者、原始来源与本仓库中的位置见 [ATTRIBUTION.md](ATTRIBUTION.md)。IDEO-Scrum 为独立作品，与 Scrum.org、scrumexpansion.org、Stanford d.school 或 IDEO 均无关联。

## 文件

| 路径 | 内容 |
| --- | --- |
| `plugins/ideo-scrum/` | Claude Code 插件：三个角色命令、Stakeholder Agent、三个内核、模板、看板与 hook |
| `dsh/`、`package.json`、`cordis.patch.yml` | DSH 适配（`src/`、`locale/`、`test/`）与 bundle 元数据 |
| `docs/` | 快速上手、词汇表、维护指南、项目参考与历史归档 |
| `scrum/` | 本仓库的产品、活跃冲刺与 IDEO 日志 |
| `scripts/` | 文档、打包、DSH、看板与本地体验检查 |
| `.claude-plugin/` | 单插件的 Claude Code 市场元数据 |
| `LICENSE`、`ATTRIBUTION.md`、`CHANGELOG.md`、`AGENTS.md`、`CLAUDE.md` | 许可、来源条款、发布历史与仓库指令 |

## 反馈

发现问题或有想法？请开一个 [issue](https://github.com/seapawn1/IDEO-Scrum/issues)，并写明宿主及版本、操作系统、你说了什么、看到了什么。
