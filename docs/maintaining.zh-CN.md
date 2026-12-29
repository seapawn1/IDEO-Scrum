# 维护 IDEO-Scrum

本指南写给维护 Claude Code 与 DeepSeek Harness（DSH）双宿主仓库的人。要用插件跑项目冲刺，请看[快速上手](quick-start.zh-CN.md)、[README](../README.zh-CN.md) 与[词汇表](glossary.md)。([English](maintaining.md))

## 双宿主共用一份正文

`plugins/ideo-scrum/` 下的主插件是唯一的方法论正文来源。Claude Code 从插件清单加载；DSH 从仓库直接注册相同的技能、角色、Stakeholder 与承诺集成。

| 范围 | Claude Code | DSH |
| --- | --- | --- |
| 角色、内核、模板与看板 | 市场清单与插件文件 | `dsh/src/index.js` 与 `cordis.patch.yml` |
| Stakeholder | `plugins/ideo-scrum/agents/stakeholder.md` | `cordis.patch.yml` 中的 `preset-stakeholder` |
| 承诺上下文 | `commitments.sh` 与 `hooks/lib/` | `dsh/src/commitments.js` context |
| 包元数据 | `plugin.json` 与市场清单 | `package.json`、`cordis.patch.yml` 与 `dsh/locale/` |

Stakeholder 使用为该角色配置的宿主工具。它的边界是从外部视角评估，不接管实现工作或 Product Owner 的决策。

## 校验

按改动文件运行对应检查。确定性 CI 工作流在 Ubuntu 上运行仓库检查；`scripts/stranger_test/driver.py selftest` 仍是本地预检，因为它依赖 Windows `USERPROFILE` 与本机 `claude-magpie` 可执行文件。

```sh
claude plugin validate --strict plugins/ideo-scrum
claude plugin validate --strict .
node --test "dsh/test/*.test.mjs" "scripts/hooks_test/*.test.mjs"
node --test scripts/check_dsh.mjs
node scripts/check_release.mjs
node scripts/check_release.mjs --selftest
node scripts/check_pack.mjs
node scripts/check_pack.mjs --selftest
python -X utf8 -I scripts/check_docs.py
python -X utf8 -I scripts/check_docs.py --selftest
python -X utf8 -I scripts/board_check/check.py selftest
python -X utf8 -I plugins/ideo-scrum/board/scrum-board-server.py --selftest
```

`npm pack --dry-run --json --ignore-scripts` 检查实际打包清单。静态检查不能证明 Claude Code 或 DSH 的实机行为；只有改动需要运行态证据时才做隔离宿主探针。

## 仓库规则与发版

[`AGENTS.md`](../AGENTS.md) 是共用仓库规约；[`CLAUDE.md`](../CLAUDE.md) 导入它。`package.json` 不加 scripts 或依赖，DSH tarball 不包含 `dsh/test/`、`docs/`、`scrum/` 与仓库工具。纯内容修改不改版本号。

发版时开 Release PR，同步插件与包版本、两份 README 版本标记及最新 changelog 条目。PR 工作流会运行发版校验器。经授权合并后，只有得到明确授权的匹配 `vX.Y.Z` tag 才会启动 `release.yml`；该工作流核对 tag 并创建 GitHub Release。日常冲刺收官不打 tag，既有 tag 保留。`1.0.0` 前不启用 `main` 分支保护。

原始测试输出放仓库外。提交证据时不得包含服务商地址、凭据或令牌。
