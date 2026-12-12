# Sprint Backlog — Sprint 38 (wiki-compiler-cutover)

> Started: 2026-12-12 | Branch: sprint-38-wiki-compiler-cutover | PO: SeaPawn | SM: # [master]-[main]-[manage sprint] | Dev: Sprint 38 Developer
> Now: 1. Why 已定案并跨过 Gate (Why → What)，PO、SM 与 Dev 正在进行 2. What 联合 Refinement
> Waiting for PO: 2. What Refinement 对齐与 Gate (What → How) 放行

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 可自演进且有据可查的方法论 Wiki：用遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链维基百科正式替换伴生插件里的过渡规约，每条核心规约都能追到不可变原料或原典出处、单页紧凑易读且跨宿主校验全过，并跑通「新反馈入原料库 → AI 增量编译与 Lint 查矛盾 → diff 审阅」的长期维护闭环——照着就能在日常多项目里按图索骥调用全部方法论，也能随实战经验持续增量演进而不失真。 |
| --- | --- |

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 扫描 4 条大转录与旧记忆时混入已淘汰旧口径或本机隐私 | 预处理抽取与 Analyzer 核查后，最终编译出的 Wiki 是否严格遵循 L0–L3 权威优先级（零回流 Design Sprint / 4 列工作项 / 冲刺常驻 HMW / 旧 scrum/documents/ 口径），且零混入本仓私有工程技、本机路径或个人隐私？ |
| Wiki 编成空泛百科或单页过胖导致检索漏读与双端截断 | 编译产物是否保留顶层高密度导航 + 专题互链页，单页体积控制在跨宿主一次读取友好的紧凑范围（目标 ≤ 6 KB）且满足 DSH < 8,192 cp 分片与 CC/DSH <= 500 / 1024 描述预算，不会比过渡规约更难检索？ |
| 溯源标注流于形式或与 L0 纯原典主插件口径打架 | 是否每条核心规约均挂有可核验出处（raws/、官方原典或经 PO 确认的记忆／转录），并经 Lint／Analyzer 核实零断链、零孤儿页、零与主插件 3 内核／3 命令／3 模板／只读 stakeholder 矛盾？ |
| 增量维护只停在纸面而跑不通真实闭环 | 是否用一条真实新增原料（或隔离夹具演练）实际跑通「新增原料 → 增量编译 → 结构与矛盾 Lint → diff 审阅」全流程，证明未来不靠人工全量重写即可增量更新 Wiki？ |

Gate (Why → What): `2026-12-12T14:54:41+08:00[Asia/Shanghai]` — PO SeaPawn 确认上述 `§1.1 Sprint Goal`、`§1.2` 4 条风险与随期 4 处尾项并放行进入 `2. What` Refinement。定标当时 `§1.1` Sprint Goal 原文快照：「可自演进且有据可查的方法论 Wiki：用遵循 LLM-Wiki 与 Knowledge Wiki 溯源规范的互链维基百科正式替换伴生插件里的过渡规约，每条核心规约都能追到不可变原料或原典出处、单页紧凑易读且跨宿主校验全过，并跑通「新反馈入原料库 → AI 增量编译与 Lint 查矛盾 → diff 审阅」的长期维护闭环——照着就能在日常多项目里按图索骥调用全部方法论，也能随实战经验持续增量演进而不失真。」

## 2. What

### 2.1 Map

### 2.2 Refinement

Gate (What → How): 待定

## 3. How

Gate (How → Increment): 待定

## 4. Increment

## 5. Test

Gate (Test → Close): 待定
