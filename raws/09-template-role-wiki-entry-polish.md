---
id: RAW-09
title: "冲刺模板 ## 3. How 正式三列表（Done | Slice | Actionable Plan）、角色薄核精准定位与 LLM-Wiki 原生双入口瘦身"
captured_at: "2026-12-13T01:50:00+08:00[Asia/Shanghai]"
participants:
  - "Product Owner"
  - "Sprint 39 Scrum Master & Developer (Claude Code)"
  - "Sprint 49 Scrum Master & Developer (Claude Code)"
updated_at: "2026-12-24"
status: active-raw
sources:
  - "Sprint 38 Review 与 Sprint 39 (PBI-128) PO 拍板决策 (2026-12-12～2026-12-13)"
  - "ideo-how-table 五模式探索收口与 Sprint 49 (PBI-148, 来源 fb-047) PO 拍板定案 (2026-12-24)"
  - "plugins/ideo-scrum/template/sprint-backlog-template.md"
  - "plugins/ideo-scrum/commands/{supporter,master}.md"
  - "plugins/ideo-scrum-wiki/skills/wiki/{SKILL.md,_index.md,workflows/lightweight-how-and-build.md}"
  - "The Scrum Guide 2020 (SG2020) & Scrum Guide Expansion Pack v2026.1 (SGEP)"
supersedes_or_tensions:
  - "覆盖 RAW-01 §1.1 与 RAW-07 §1.2 中『SKILL.md 维持 > 8,192 cp 全量 21 节点目录并走 DSH 2-chunk 切分、加载 SKILL.md 后跳过 _index.md』：SKILL.md 瘦身为 <= 6,144 B 原生 LLM-Wiki 入口（保留使用规范、含 Gate (Increment -> Test) 的总览 Mermaid 图与 _index.md 入口，在 DSH 单分片 < 7,200 cp / 渲染 < 8,192 cp 免切分；3 核心内核仍走 >= 2 分片），_index.md（<= 6,144 B）成为唯一完整的主题节点分域目录"
  - "覆盖 RAW-04 §1.3、RAW-04 §2、RAW-07 §1.3、RAW-08 §2 的『完全禁表（table-free）』及本篇 2026-12-13 初版 / RAW-10 初版的『两列 | Slice | Actionable Plan | 首列行首加 ✓ 空格』过渡形态（2026-12-24 PBI-148 / fb-047）：sprint-backlog-template.md ## 3. How 升级为纯骨架 2 行正式三列表（| Done | Slice | Actionable Plan | + | :---: | --- | --- |，无编号、无占位行、无 HTML 注释）；首列 Done 居中独立标完成 ✓（未完留空，只读兼容 -/—），第 2 列 Slice 放干净标题（多 PBI 带 (PBI-xxx)），第 3 列 Actionable Plan 保持 1–2 句精炼行动计划，微决策、冗长文件路径与含 || 的命令细则一律下沉至表外圆点列表，详细执行与自检留 ## 4. Increment，仍严禁旧 4 列重型任务追踪表与旧 2 列表"
  - "补充并校准 RAW-01 §1.2、RAW-02 §1.2、RAW-07 §1.1 与 RAW-08 §1.1 在 L0 薄核层的落点：plugins/ideo-scrum/commands/master.md 保留 SG2020 原文段落不动，仅在 :2/:54/:55 精确区分 PO 明确授权委托排序（SG2020 问责仍在 PO）与经 PO 约定以 Developer 身份施工（不代其他 Developer 规定 How），同时严守 L0 零反向引用伴生规约层"
  - "补充 RAW-02 §1.4 在 L0 薄核层的落点：plugins/ideo-scrum/commands/supporter.md # Identity 首句明确 Supporter『作为 Product Owner 的秘书』定位小注（保留原 SGEP 段落 0 B 不动），不放宽零决策、不碰源码、原话转述底线"
---

# 09 · 冲刺模板 `## 3. How` 正式三列表（`Done | Slice | Actionable Plan`）、角色薄核精准定位与 LLM-Wiki 原生双入口瘦身

## 1. PO 核心判断与演进定案

### 1.1 `sprint-backlog-template.md ## 3. How` 正式三列表（`| Done | Slice | Actionable Plan |`）
- **状态独立成列、表内精炼写计划、细则下沉表外**（对照 SG2020 与 SGEP `vertical slicing` / `actionable plan` 原则，在 `2026-12-13` 修正 `table-free` 偏差的基础上，于 `2026-12-24` 经 `ideo-how-table` 五模式探索与 `PBI-148` 定案，彻底解决旧 2 列表首格硬塞 `✓ ` 与切片名黏连错位的问题）：
  1. **纯骨架形态**：`plugins/ideo-scrum/template/sprint-backlog-template.md` 的 `## 3. How` 仅内置 2 行表头 `| Done | Slice | Actionable Plan |` 与 `| :---: | --- | --- |`（首列居中对齐，零 `<...>` 占位行、零 `<!--` HTML 备注，与模板 `§1.2 Risk & Fear Questions` 保持纯骨架同构）。
  2. **三列分工与表外下沉边界**：无编号列、无复选框语法；首列 `Done`（中文日志可用 `完成`）仅填 `✓` 表已完成、留空表未完（解析器只读兼容 `-`/`—` 判未完，对 `[x]`/`[ ]`/`Yes`/`Done`/`✔`/`✅` 等误填显式报错）；第 2 列 `Slice`（`切片`）写干净切片标题（多 PBI 冲刺带 `(PBI-xxx)` 显式全称归属，禁止在此列残留 `✓`）；第 3 列 `Actionable Plan`（`行动计划`/`可执行计划`）保持 1–2 句精炼行动计划，技术微决策、文件读写白名单及含 `||` 管道的命令细则一律沉入表外普通圆点列表；执行记录、自检输出与提交链留在 `## 4. Increment`，严禁滑回旧 4 列 `Work item / Done when` 表或旧 2 列 `| Slice | Actionable Plan |` 表。
  3. **钩子与看板契约对齐**：双端承诺提取器在 `## 2. What` 即停扫，零影响；看板与 `scripts/board_check/check.py` 按严格 3 列契约机械提取 `{n, title, done}`（详见 `RAW-10 §1.3`）。

### 1.2 L0 角色薄核定位与原典边界校准（`supporter.md` 与 `master.md`）
- **`supporter.md` 明示「Product Owner 的秘书」定位**：
  1. 在 `plugins/ideo-scrum/commands/supporter.md` `# Identity` 首句（`:9`）加入简洁定位小注——说明 Supporter 作为 Product Owner 的秘书承接不碰源码的日常杂务与原话转达，同时保持 `:11-13` 原 SGEP 段落逐字 `0 B` 改动、`:2` `description` 默认不动，零决策与不替代外部 `stakeholder` 审阅的底线不变。
  2. 英文公开文档（`README.md`、`docs/quick-start.md`、`docs/glossary.md`）同步对齐 `Product Owner's secretary` 称呼，消除与中文文档（「秘书」）的表述不对等。
- **`master.md` 精准消除与全权委托的字面冲突**：
  1. 完整保留 `plugins/ideo-scrum/commands/master.md:11-36` 的 SG2020 原文段落 `0 B` 不动。
  2. `:54` 将绝对禁止改写为「不得擅自替 PO 排优先级——未经 PO 明确授权仅建言与澄清；获明确授权时按授权范围执行，最终价值问责仍在 PO」（契合 SG2020 允许 PO 委托 backlog 管理但保留问责）。
  3. `:55` 遵循 SG2020「无人替 Developer 决定如何实现，SM/PO 亲自做 Sprint Backlog 条目时以 Product Developer 身份履职」，限定为「不替 Developer 决定或代劳实现，除非经 PO 明确约定以 Developer 身份亲自承担条目」。
  4. `:2` frontmatter `description` 末尾同步收口，消除入口摘要与正文矛盾；全 `plugins/ideo-scrum/**` 严格维持零 `\b(memory|wiki|rules-layer)\b` 反向引用。

### 1.3 LLM-Wiki 原生双入口瘦身（`SKILL.md <= 6,144 B` 单分片 + `_index.md` 唯一目录）
- **实测驱动的入口瘦身（源自 `v0.9.0` 首跑体验）**：原 `SKILL.md`（`14,206 B`）将 21 节点完整摘要重复内嵌，既在 `~10 KB` 宿主工具桥接上限处被截断、又与 `_index.md` 冗余双维护。现改为原生 LLM-Wiki 双入口分工：
  1. **`SKILL.md` 瘦身至 `<= 6,144 B`（UTF-8 无 BOM、纯 LF）**：保留 2 键 frontmatter（`name: wiki`、`description <= 500` 字符）、使用协议（溯源/时间线/`CONFLICT`/有意偏离/双端开关）、含 `Gate (Increment -> Test)` 且去掉 `table-free` 字样的顶层总览 Mermaid `flowchart TD`，以及明确指引先读 `_index.md` 再直达主题节点；去除与 `_index.md` 重复的 21 节点长清单，废止「加载 `SKILL.md` 后跳过 `_index.md`」旧句。
  2. **`_index.md`（`<= 6,144 B`）作为唯一完整的 21 节点目录**：保持 `## Where to start`（`<= 40` 行）与 4 个分域 `##` 目录全覆盖 21 个主题节点；新增或演进节点时只维护 `_index.md` 一处总目录。
  3. **DSH 单分片自然生效**：`SKILL.md <= 6,144 B` 使正文自然低于 DSH `DEFAULT_CHUNK_BUDGET_CP = 7,200 cp` 且渲染后 `< 8,192 cp`，在 DSH 呈 1 个完整 `wiki` 技能（无 `wiki-2` 续片、`ToolResultPruner` 零触发），三个核心内核（`ideo-kernel`、`scrum-kernel`、`sprint-kernel`）仍继续保持 `>= 2` 分片与剪枝正例验证。

### 1.4 跨宿主校验契约与维护文档同步
- **`scripts/wiki_lint.py` 契约反转与 `has_raw09` 防回归**：取消对 `SKILL.md > 8,192 cp` 与 21 节点直嵌 `SKILL.md` 的旧断言，改为强制 `SKILL.md <= 6,144 B`（且 `< 8,192 cp`）并显式路由 `_index.md`；当 `RAW-09` 入库时启用防回归红灯（`2026-12-24` `PBI-148` 同步升级为检测模板 `## 3. How` 含 2 行纯骨架三列表 `| Done | Slice | Actionable Plan |` + `| :---: | --- | --- |`，并按分句拦截伴生 Wiki 活跃正文与 Mermaid 流图残留 `table-free`、旧 2 列 `| Slice | Actionable Plan |` / `2-col How` 或 `skip reading _index.md`）；同步更新合成夹具、变异自测与动态 `RAW` 范围声明。
- **`scripts/check_dsh.mjs` 与维护文档同构**：将 `'wiki'` 从多分片断言组拆出（含配置回退测试），改为断言 `parts.length === 1`、`!skills.has('wiki-2')` 与 `simulatePruner === null`，并断言 `sprint-backlog-template.md ## 3. How` 2 行三列表骨架；`dsh/index.js:193` 保持泛化措辞（`including any continuation parts`）不破兼容，中英 `docs/maintaining.md:16` 与 `docs/maintaining.zh-CN.md:16` 同构更新说明仅 `> 8,192 cp` 的模型可调用正文拆续片。

## 2. 校准流图（正式三列 `How`、5-Gate 与原生双入口检索）

```mermaid
flowchart TD
    ENT["SKILL.md (<= 6,144 B, single-chunk entry)"] -- "read catalog" --> IDX["_index.md (<= 6,144 B, sole topical catalog)"]
    IDX -- "Read matched node" --> NOD["<domain>/<slug>.md (<= 6,144 B)"]
    S2["2. What: optional 2.1 Map + free-form 2.2 Refinement"] -- "Gate (What -> How)" --> S3["3. How: minimal 3-col | Done | Slice | Actionable Plan |"]
    S3 -- "Gate (How -> Increment, git scope)" --> S4["4. Increment: build, ch 4 notes & Dev hard stop"]
    S4 -- "Gate (Increment -> Test)" --> S5["5. Test: independent checks & 3 ledgers"]
    S5 -- "Gate (Test -> Close)" --> CL["Close: unified Review + Retro memory"]
```
