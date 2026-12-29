# 工作区与日志

- `scrum/`（多产品仓为 `<track>/scrum/`）只放活跃状态：`ProductBacklog.md`、与分支 1:1 绑定的 `sprint-NN-<suffix>/SprintBacklog.md`，以及多轮探索用的 `ideo-<suffix>/IdeoBacklog.md`（未应用原型可留）。不建归档目录；持久规格与决策放 `docs/`，历史靠 Git 回溯。
- 看板由 `scrum-board-server.py` 自动维护，不需要 Supporter 手工刷新；若导出静态快照，使用相对项目路径 `.`。
- 日志保持最小可解析格式：`ProductBacklog.md` 用 `### <ID>: <标题>` 卡片；冲刺/IDEO 顶部保留 `Now:` 与 `Waiting for PO:`；冲刺 `## 3. How` 用 `| Done | Slice | Actionable Plan |`，完成列只填 `✓`。
- `Product`、`Product Goal`、`Sprint Goal` 与 `Output Done` 在当前周期保持稳定；范围、AC 与执行方案可随证据调整。
