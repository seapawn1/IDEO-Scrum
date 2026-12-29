# Sprint、测试与收官

- **工作树**：Master 通常留在 `main`；Developer 通常在与 Sprint 分支绑定的 worktree 中施工。Sprint 与 IDEO 探索一般伴随分支、worktree 与各自日志，但按任务需要裁量。
- **施工边界**：`Gate (How -> Increment)` 前只改 `SprintBacklog.md`；施工时逐文件提交，范围外发现交回产品日志，原型不进正式增量；跨会话交接以磁盘日志为准。
- **建验分离**：Developer 完成施工与自检后，在 `Gate (Increment -> Test)` 前停下并留空 `## 5. Test`；由非施工方决定是否放行与如何验证。
- **比例测试**：按 diff 大小、风险与影响面选择测试深度。小改动做足确定性校验即可；高风险改动才按需引入额外 Review、Stakeholder 视角或运行态验证，绝不把整套测试机械套在每次改动上。
- **收官**：Review 后删活跃日志、刷新产品日志，持久规格放 `docs/`；Retro 经验按适用性归位到 DoD、`AGENTS.md`、`docs/` 或项目记忆。收官改动简洁合入 `main`，对外发布仍需 PO 授权。
- **IDEO**：路径清晰直接干；需要探索时按需裁剪五模式，不必走满五章。只有存在真实多方案分歧时才发散与做原型。
