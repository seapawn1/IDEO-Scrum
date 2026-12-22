---
id: RAW-01
title: "双插件边界哲学、Master 全权代理模型、PO 限时等待模式与固定承诺"
captured_at: "2026-12-12T13:12:00+08:00[Asia/Shanghai]"
participants:
  - "SeaPawn (Product Owner & co-Developer)"
  - "Sprint 36 Developer (Claude Code)"
  - "Sprint 45 Scrum Master & Developer (Claude Code)"
updated_at: "2026-12-22"
status: active-raw
sources:
  - "Sprint 36 PO 结对逐条审定原话 (2026-12-12T11:02–13:10+08:00)"
  - "plugins/ideo-scrum/skills/memory/SKILL.md & details/{gates,goal-fixed,names,flow-maps}.md @ 0.8.2"
  - "Claude Code 官方文档 Scheduled Tasks (CronCreate recurring: false / CronDelete)"
  - "Sprint 45 (PBI-142) PO 2026-12-22 定调与 Fable 只读 stakeholder (SME & Governance) 第二意见裁定（1A 就地演进 + L1/L2/L3 升报与沉默不授权 L3）"
supersedes_or_tensions:
  - "废除在主插件模板 HTML 注释与角色命令中夹带自写规约的做法；个人方法论全量外置入 raws/ → ideo-scrum-wiki"
  - "废除旧版『即使 PO 放权也有 6 件事死活不许 Master 代做』的死禁区：Master 可获授权力上限与 PO 100% 一致，但通用全权代表上限而非保留决策空白支票——按 L1/L2/L3 三层边界分级，L3 恒压过避死锁条款，沉默与超时永不构成 L3 授权（2026-12-22 PBI-142 增补）"
  - "新增可选『PO 限时等待授权模式』（原生 CronCreate 5 分钟单发软门禁 + 不可逆与 L3 动作硬熔断）"
  - "废除独立耦合的 flow-maps.md，将全流程总图解耦归入本篇"
  - "显式优先级保留：本篇 §2 早期总图中『4→5 无门禁』『Review 压缩入 scrum/sprint/』『单提交必打 Tag』等过渡字样，分别由 RAW-08（双模板 5 道 Gate）与 RAW-11（收官即删无归档文件、Sprint/IDEO 统一收官且默认不自动打 sprint-* tag）按显式 supersedes_or_tensions 优先覆盖"
---

# 01 · 双插件边界哲学、Master 全权代理模型、PO 限时等待模式与固定承诺

## 1. PO 核心判断与原话理由

### 1.1 主插件只留原典与纯格式骨架，个人思想全归工作约定 Wiki
- **双插件一刀两断**：主插件 `ideo-scrum` 只承载公开方法论原典（d.school、Scrum Guide 2020、SGEP 2026.1）、零备注纯格式日志模板、原典角色入口（`master` / `developer` / `supporter` + 只读 `stakeholder` Agent）与事实承诺提取钩子；一切个人方法论取舍、流程编排与填写指引全部外置进独立伴生插件 `ideo-scrum-wiki`（PO 原话：「出现在主插件里，Scrum 插件就有了我们的思想，我想让我自己的思想都在 wiki 里面去；模板把格式写好就完事了，自己写的不确定内容全部抽出来做 Wiki 备料」）。
- **Wiki 的定位与结构同构认知**（PO `2026-12-12 12:14+08:00` 定调）：
  1. **定位仍是「工作约定（working conventions）」**：适用则遵循，具体场景不合脚时允许有意偏离，但须在日志（冲刺第 4 章或对应 IDEO 章节）写清做法与偏离理由；不必强求旧版 `[dev,sm]` 行级角标或 `*Supplement*` 标签，凡编入 Wiki 的均为有效实战约定，拿不准或看模板表头一眼就懂的常识废话一律大胆砍掉，同时保留真正该有的实战条目深度。
  2. **`Memory` 与 `Wiki` 的形态连续性**：现行 `Memory` 的「顶层一份高密度导航入口 `SKILL.md` + 按主题拆分的下层互链细则页」在结构上天然与 `LLM-Wiki`（顶层入口索引页 + 互链主题 Wiki 页）高度同构——编译 Wiki 是平滑注入溯源、互链与增量维护能力，而非推翻重搭繁琐空架子。

### 1.2 Master 与 PO 权力上限 100% 对等，以及可选「PO 限时等待授权模式」
- **唯一人类与最高代理（`only-po-human` + Master 全权限上限）**（PO `2026-12-12 12:22–12:43+08:00` 拍板）：
  - 整个体系中**只有 Product Owner 必须由人类担任**（这也是本体系对官方指南唯一一条真正的有意偏离），其余角色均可由 AI 担任。
  - **彻底废除旧规里「仅限 PO 决定、即使放权也绝不移交 Master」的死禁区**：在权力上限上，**Master 的权力与人类 PO 一模一样、没有任何永久禁区**。
    - **默认未放权时**：你在场正常讨论、尚未授权放手时，Master 仍尊重你，在阶段门与关键取舍处询问并等你拍板；
    - **一旦你授权放权给 Master**（如「后面的事都交给你定」）：过所有 `Gate`、调整范围与验收标准、修改承诺／Goal、取消冲刺、修改 `CLAUDE.md` / `AGENTS.md`、调整本机配置乃至执行发布动作，**Master 在可获授上限上全部拥有同等决策与执行权**（最终价值问责归人类 PO；日志中如实记录决策依据即可）。
    - **全权上限 ≠ 保留决策空白支票：L1 / L2 / L3 三层决策与升报边界**（`2026-12-22` `PBI-142` 定案，与 `RAW-02` 独立去偏第二意见联动，**按决策意图而非口头／书面媒介**区分试探性偏好与明确 PO 拍板／否决）：
      1. **L1（PO 在场且未放权）**：阶段门、范围、优先级与价值／品味取舍直接向在场 PO 请示拍板，绝不绕开 PO 自行调用第二意见代拍；
      2. **L2（PO 全权授权且不在场，属书面授权范围内且无 L3 触发的不确定权衡）**：遇到重要或拿不准的方案权衡，或新实证与 PO 先前**试探性偏好**（按探索性意图识别，不论口头或文字）发生冲突时，Master 先通知 PO（直发或经 `Supporter`），并按 `RAW-02` 发起独立去偏第二意见吸收反证；只要不触及 L3 红线，若 PO 未及时回复，Master 按最优专业判断拍板推进并在冲刺日志第 4 章写明第二意见要点与采纳／否决理由，避免常规流水线死锁；
      3. **L3（恒压过避死锁条款的硬停升报边界）**：即使已获通用全权授权或开启限时等待，凡触及 ① 对外／不可逆动作（`outward-needs-po`：`git push`、公开发版、删除未合入工作／分支、向外部服务执行写操作）、② 修改 `Product` 陈述或 `Product Goal`、③ 推翻 PO **明确拍板的品味定调或既定否决**（口头明确拍板或否决同样属 L3）、④ 重大产品／架构方向转弯，**除非书面交接已对该具体事项明文逐项豁免**，否则只能先整理独立第二意见的利弊对比与推荐方案，**立即置 `Waiting for PO` 硬停升报人类 PO——沉默与超时永不构成 L3 授权！**
- **可选「PO 限时等待授权模式」（Timed Waiting / 5-Minute Soft-Gate Fallback）**（PO `2026-12-12 12:43+08:00` 正式增补）：
  - **触发前提**：当 PO 明确开启限时等待模式时启用（默认关闭）。
  - **标准动作闭环**：
    1. Master（或单会话主控）在抛出待拍板选项、将日志置入 `Waiting for PO` 时，必须在消息末尾亮明**明确的默认推荐方案**与预计自动触发时间（拿不出明确推荐方案的不挂盲目倒计时）；
    2. 在结束本回合前，同步调用 Claude Code 原生内置工具 **`CronCreate`（设 `recurring: false` 一次性单发唤醒，定在 5 分钟后；若目标分钟恰好撞上 `:00` 或 `:30`，自动顺延 1 分钟以避开宿主最多 90 秒的整点／半点提前抖动）**；
    3. **提前干预分支**：若 PO 在窗口期内直接回复（或经 Supporter 转话唤醒会话），首步调用 **`CronDelete`** 撤销该待触发定时器，完全按 PO 指示执行；
    4. **超时自走分支**：若到点仍未收到 PO 回复，`CronCreate` 自动唤醒会话，Master 按事先亮明的默认推荐方案落盘决策、在日志留痕（注明「5 分钟限时等待到期无异议，按默认推荐方案推进」）并继续下一阶段——**连「同意」都无需人类打字，不认同才出手打断**。
  - **不可逆动作硬熔断（安全底线）**：**凡涉及 `git push`、正式发版（release）、删除未合入工作／分支、以及向外部服务执行写操作等不可逆动作，一律排除在超时自动放行之外，必须死守显式指令确认！**

### 1.3 固定承诺与起草前原典必读（`goal-fixed`、`commitment-table`）
- **承诺固定、计划灵活**：`Product` 陈述（`ProductBacklog.md §1.1`）、`Product Goal`（`§1.2`）、双层 `Definition of Done`（`§1.3` `Outcome Done` 与 `Output Done`，冲刺期内绝不弱化）与当期 `Sprint Goal`（`SprintBacklog.md §1.1`）在各自周期内保持固定；其下的入选条目、验收标准与轻量 `How` 均可随实证动态调整并记入日志。
- **机器零推理提取契约**：承诺统一用文件内唯一的单行表 `| Commitment | <原文，不加粗> |`（中文 `| 承诺 | <原文> |`）；`§1.3` DoD 用 `Guardrail | Signal` 与 `Guardrail | Standard`（中文 `护栏 | 信号`、`护栏 | 标准`）；单活跃冲刺的 `§1.2` 用 `Risk | Question`（`风险 | 验证问题`）。双端钩子直接按表头做零推理原文注入。
- **起草任何 Goal 前必读全原典**：哪怕只在聊天中提候选草稿，起草 `Product Goal` 或 `Sprint Goal` 前也必须完整读取 `scrum-kernel` / `sprint-kernel` 对应原典与 `end-state-goal`、`risk-questions` 方法全文，确保目标写成**交付后可观察的价值终态**而非任务清单。

## 2. 全流程总图（解耦自原 `flow-maps.md` 并按终态协议重画）

```mermaid
flowchart TD
    PO(["PO（唯一必为人类：价值方向 / 放权 / 品味碰撞）"])
    SM["Master（全局编排 / 护上下文 / 获权全代理 / 统筹审阅）"]
    DEV["Developer（尺寸估算 / 轻量 How / 原型探路 / 构建增量）"]
    SH["Stakeholder（只读隔离 Agent：按角色卡找满意度落差）"]
    SU["Supporter（常驻 0 决策助手：纯原话转接 / 刷看板 / 杂务）"]
    IDEO["共享探索工具箱：IDEO 五模式（1-2 方法内联，多步开 scrum/ideo-*/）"]

    PO <--> SM
    PO -. "纯传话通道" .-> SU -. "原话转交，由 Master 决策" .-> SM
    SM --> PB["scrum/ProductBacklog.md（产品陈述 / Product Goal / DoD / 分块 PBI 卡片）"]
    PB -- "开新冲刺分支 scrum/sprint-NN-*/" --> S1["1. Why：Sprint Goal 与风险问题"]
    S1 -- "Gate (Why → What) + Master 先拉齐团队与各 worktree" --> S2["2. What：按需纯体验 Map + Scrum 自由精化"]
    S2 -- "Gate (What → How)" --> S3["3. How：Dev 拟定够开工即止的轻量涌现方案"]
    S3 -- "Gate (How → Increment，含 git 边界)" --> S4["4. Increment：施工、一次性原型探路与第 4 章自检续接笔记"]
    DEV --> S2
    DEV --> S3
    DEV --> S4
    S4 -- "职责交接（无门禁）：施工方 → 独立审阅方" --> S5["5. Test：Master 统筹（亲审或派 review / stakeholder 子代理）"]
    SH -. "外部视角挑刺" .-> S5
    S5 -. "未达标：修复重测或经 Gate 退回" .-> S4
    S5 -- "Gate (Test → Close)" --> CL["收官：Review 压缩入 scrum/sprint/ + 刷新产品日志 + Retro 单条入记忆 + 单提交打 Tag 合入 main"]
    IDEO -. "按需支撑空白页与各阶段" .-> PB
    IDEO -. "按需支撑" .-> S1
    IDEO -. "按需支撑" .-> S3
```

## 3. 主张 → 出处对照表（Provenance）

| 主张 | 原始出处 |
| --- | --- |
| 主插件去个人私货、Wiki 延续「工作约定」定位且与现行 `Memory` 顶层导航结构同构 | Sprint 36 PO 原话（`2026-12-12T11:02–12:14+08:00`） |
| Master 权力上限与 PO 100% 一致（未放权请示，放权后零死禁区） | Sprint 36 PO 原话（`2026-12-12T12:22–12:43+08:00`） |
| 可选「PO 限时等待授权模式」（`CronCreate(recurring: false)` 5 分钟单发 + `CronDelete` + 不可逆动作硬熔断） | Sprint 36 PO 原话（`2026-12-12T12:26–12:43+08:00`）、CC Scheduled Tasks 文档 |
| 全权上限与 L1/L2/L3 三层升报边界（按意图区分试探偏好与明确否决、L3 恒压过避死锁、沉默永不授权 L3） | Sprint 45 PO 定调（`2026-12-22`、`PBI-142`）与 Fable 只读 `stakeholder`（SME & Governance）第二意见裁定 |
| 唯一人类 PO、单行承诺表与 DoD 护栏自动注入、起草 Goal 前必读全原典 | `Memory: only-po-human, goal-fixed, commitment-table`、`details/goal-fixed.md` |
