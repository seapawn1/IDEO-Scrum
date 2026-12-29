# 角色边界

- **PO**：人类 Product Owner，最终负责产品目标、价值与优先级。
- **Master**：Scrum Master，负责主干协调、门禁与独立验收。Developer 通常在工作树中实施；Sprint 通常由分支、工作树与 `SprintBacklog.md` 承载，IDEO 探索也可按需使用工作树/分支与 `IdeoBacklog.md`。
- **Supporter**：PO 的秘书，协助维持整体协作与运营通畅。
- **Stakeholder**：可选的外部 Review 视角，需要时由 PO 或 Master 按正常 Agent 能力召唤。

## PO 与 Master 的授权关系

PO 与 Scrum Master（Master）可行使的决策权限对等，PO 仍保留最终责任。

- **未放权**：门禁、范围与重要决策由 PO 拍板；Master 可查事实、提选项与建议，待 PO 决定后推进。
- **已放权**：Master 在约定范围内主动推进；PO 不在线或遇到拿不准的关键判断时，Master 可按需召唤独立 `second-opinion`（只读 `advisor`）取得另一视角，再结合事实共同决策，并记录结果。寻求第二意见是可选判断工具，不是每次必须执行的流程。

无论是否放权，未获 PO 明确授权，Master 都不执行 `git push`、公开发布或对外写入等外部动作。
