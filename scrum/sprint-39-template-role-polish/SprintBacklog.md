# Sprint Backlog — Sprint 39 (template-role-polish)

> Started: 2026-12-13 | Branch: claude/ecstatic-rhodes-2bebab | PO: SeaPawn | SM: Master (main) | Dev: Sprint 39 Developer
> Now: 3. How（PO 已签行 Gate (What → How)，等待 Developer 拟定方案后送审 Gate (How → Increment)）
> Waiting for PO: None

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 模板角色轻打磨与新规首跑闭环：让冲刺计划切片结构清晰却不回流重型任务表、角色薄核身份与授权边界直白无歧义，并在真实小冲刺里走通新版五道门禁、伴生 Wiki 检索与原料增量编译闭环——照着就能在日常小改中一眼看清切片与职责、顺畅检索规约并稳妥演进知识库。 |
| --- | --- |

> 背景（表外）：`v0.9.0` 升级后的首个实战 dogfooding 冲刺，落定 `## 3. How` 切片表、角色薄核精准措辞与 LLM-Wiki 原生双入口瘦身，同时以真实冲刺实测 `v0.9.0` 5-Gate 与 `RAW-09` 增量编译闭环。

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| How 两列表滑回任务清单或与旧规冲突 | 模板与经 `RAW-09` 增量编译后的伴生 Wiki 是否明确 `## 3. How` 仅留两列无状态切片计划、进度归 `## 4. Increment`，且消除了「禁表」旧口径冲突与看板/校验脚本解析异常？ |
| 角色薄核补注伤及原典或模糊默认边界 | 改动后的角色薄核是否完整保留原 SGEP/SG2020 段落、保持主插件零反向引用伴生 Wiki，且未放宽 Supporter 零决策底线与 Master 未获授权时的默认边界？ |
| 入口精简未解截断反致丢失完整节点目录 | （*v0.9.0 首跑一手观察*）瘦身 `SKILL.md` 为原生入口指向 `_index.md` 后，实测加载 `ideo-scrum-wiki:wiki` 与读取 `_index.md` 是否均单次完整不截断（`<= 6,144 B` / DSH 单分片 `< 7,200 cp`），且通过双端预算与 `wiki_lint`？ |
| 小冲刺图省事跳过新 5-Gate 与增量编译 | 本期是否完整跑通 5 道 `Gate` 与「新增 `RAW-09` → 增量编译与 `_log.md` 记账 → `wiki_lint` 校验」闭环，并如实记录 `v0.9.0` 首跑摩擦点？ |

Gate (Why → What): 2026-12-13T01:12:27+08:00 — PO SeaPawn 签行放行，确认 Sprint Goal、4 条风险及纳入 PBI-128 全部四项（含 `master.md` 授权限定与 LLM-Wiki 原生双入口瘦身）。

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    PO(["PO / AI 角色会话"]) --> S1["1. 召唤角色加载薄核与伴生 Wiki (PBI-128)"]
    S1 --> S2["2. 单次读全轻量 SKILL.md 并由 _index.md 直达 21 节点 (PBI-128)"]
    S2 --> S3["3. 开工前在 SprintBacklog ## 3. How 填入极简两列切片计划 (PBI-128)"]
    S3 --> S4["4. 按 5-Gate 推进施工并将进度留在 ## 4. Increment (PBI-128)"]
    S4 --> S5["5. 经 RAW-09 增量编译与双端门禁校验更新知识库 (PBI-128)"]
    S5 --> E(["模板角色无歧义、Wiki 入口零截断、新规增量闭环跑通"])
```

### 2.2 Refinement

- **选中条目**：`PBI-128`（Dev 独立复杂度评定：**`Size: M`**，较初估 `S` 上调——因并入项 ④ 跨 5 层约 16–20 文件，含紧绷字节余量压缩与两套强断言反转，但无运行时算法重构）。
- **验收标准（AC）**：
  1. **`## 3. How` 极简 2 列表**：`plugins/ideo-scrum/template/sprint-backlog-template.md` `## 3. How` 补纯骨架 2 行表头 `| Slice | Actionable Plan |` + `| --- | --- |`（零占位行、零编号、零复选框、零状态列、零 HTML 备注）；`scripts/board_check/check.py` 解析安全跳过并在 `selftest` 补 1 条 2 列 `Slice | Actionable Plan` 回归用例。
  2. **角色薄核与文档校准**：
     - `plugins/ideo-scrum/commands/supporter.md` `# Identity`（`:9`）补一句「作为 Product Owner 的秘书」定位小注，**`:11-13` 原 SGEP 段落逐字 `0 B` 改动**，零决策底线不变；同步对齐英文公开文档（`README.md`、`docs/quick-start.md`、`docs/glossary.md`）称呼（中文版已有「秘书」）。
     - `plugins/ideo-scrum/commands/master.md` **`:11-36` SG2020 原文保 `0 B` 改动**；`:54` 补「未经 PO 明确授权」限定，`:55` 按 SG2020 精准限定为「未经 PO 约定兼任 Developer，且不代其他 Developer 规定 How」，同步更新 `:2` frontmatter `description` 末尾对应短语；`plugins/ideo-scrum/**` 全量保持零 `\b(memory|wiki|rules-layer)\b` 反向引用。
  3. **LLM-Wiki 原生双入口瘦身**：`plugins/ideo-scrum-wiki/skills/wiki/SKILL.md` 瘦身为原生入口（保留核心使用规则、含 `Gate (Increment -> Test)` 的总览 Mermaid 图且去掉 `table-free` 字样、明确指向 `_index.md`，去除与 `_index.md` 重复的 21 节点列表），压至 **`<= 6,144 B`**（自动落入 DSH `7,200 cp` 单分片与 `~10 KB` 桥接免截断区间）；`_index.md`（`<= 6,144 B`）作为唯一完整的 21 节点目录。
  4. **`RAW-09` 封板、增量编译与跨宿主校验契约同步**：
     - 仓根封板不可变 `raws/09-*.md`（`RAW-01..08` 保持 `0 B` diff），`supersedes_or_tensions` 显式覆写旧 `How` 禁表与 `SKILL.md > 8,192 cp` 全目录口径并登记 `raws/README.md`；同步更新 `raws/_schema.md`、`raws/_log.md` 与中英 `docs/maintaining*.md`（`dsh/index.js:193` 保持泛化措辞不动）。
     - 同步更新 `scripts/wiki_lint.py`（`SKILL.md <= 6,144 B` 且指向 `_index.md`、`_index.md` 100% 分域覆盖 21 节点、新增 `has_raw09` 防旧口径回归红灯、同步 `selftest` 用例）与 `scripts/check_dsh.mjs`（`:215-238` 与 `:611` 将 `wiki` 拆出改为断言 1-chunk / `!skills.has('wiki-2')` / `simulatePruner === null`，3 核心内核继续保留 `>= 2` 分片与剪枝正例）。
     - 经真实增量编译更新受影响 Wiki 节点（如 `lightweight-how-and-build`、`stateless-board`、`five-roles`、`supporter-relay`、`terms-and-templates`、`_index.md`、`SKILL.md`；经核 `dual-host-architecture.md` 若无需改动保 `0 B` diff），全部节点严格 `<= 6,144 B` 纯 LF 且保持 frontmatter 与正文行级溯源 1:1 相等。
- **Outcome Criteria**：加载 `ideo-scrum-wiki:wiki` 单次看全入口并经 `_index.md` 无猜测直达 21 节点；`## 3. How` 一眼扫清切片且进度不回流第 3 章；本冲刺自身完整走通 5-Gate 与 `RAW-09` 增量闭环并记录 `v0.9.0` 首跑实测摩擦点。
- **范围之外（Out of Scope）**：不改版本号、不发版（内容与改号分开提交，收官后再由 PO 决定是否发 `v0.9.1`）；不动 `RAW-01..08`、3 核心内核原文与 38 篇 Bootleg/SGEP 摘录；不刷新 `scrum/ScrumBoard.html`（留至收官）；不动 `PBI-124`、`PBI-100`；工作树沿用当前受管分支 `claude/ecstatic-rhodes-2bebab`（收官打同名 tag `sprint-39-template-role-polish`，避免重命名导致宿主追踪脱节）。
- **重点关注 `§1.3` DoD 与冻结 `## 5. Test` 过线口径**：
  - 机械门禁全绿：`claude plugin validate --strict`（主插件、伴生插件、`.`）、`plugin-dev:plugin-validator`（`haiku`）、`node --test scripts/check_dsh.mjs`、`python scripts/wiki_lint.py check` & `--selftest`（含新 `SKILL.md` 单片/指向 `_index.md` 与 `has_raw09` 防回归变异）、`python scripts/check_docs.py` & `--selftest`、`python scripts/board_check/check.py selftest`、`npm pack --dry-run --json --ignore-scripts`（确认 `raws/` 0 入包）、L0 零 `\b(memory|wiki|rules-layer)\b` 复核、`RAW-01..08` 与 SG2020/SGEP 摘录 `0 B` diff 复核。
  - 独立审阅：SM 干净上下文 diff 复核 + 1 轮新鲜只读 `veteran-user` 审阅（重点验 `How` 2 列表与 LLM-Wiki 双入口顺手度；无头测试默认不跑，除非 PO 点名）。

Gate (What → How): 2026-12-13T01:40:31+08:00 — PO SeaPawn 签行放行进入 3. How（确认 Size: M、薄核措辞与分支口径）。

## 3. How

Gate (How → Increment): Pending

## 4. Increment

Gate (Increment → Test): Pending

## 5. Test

Gate (Test → Close): Pending
