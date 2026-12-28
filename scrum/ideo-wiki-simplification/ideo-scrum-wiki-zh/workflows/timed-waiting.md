---
name: timed-waiting
description: "可选开启的 5 分钟 CronCreate 软门审批流程：避开 :00/:30 触发抖动、用 CronDelete 及时取消，并对不可逆动作硬性熔断。"
aliases: ["5-minute soft gate", "CronCreate fallback", "timed PO approval", "irreversible action circuit-breaker", "when not to arm CronCreate", "keep-awake vs CronCreate", "no in-place CronCreate re-arm"]
sources: [RAW-01#1.2, RAW-02#1.4, RAW-04#1.2, RAW-05#1.2, RAW-06#1.1, RAW-06#2.2, RAW-07#1.2]
updated: "2026-12-26"
---

# 可选开启的限时等待软门模式

限时等待（Timed Waiting）是一套默认关闭、需主动开启的 5 分钟软门协议：将具体的推荐方案与一次性 `CronCreate` 唤醒定时器配合使用，同时硬性拦截不可逆的对外动作。

```mermaid
flowchart TD
    WAIT["检查点／Gate 就绪：<br/>先查熔断项"] --> IRR{"git push、发版、删未合入<br/>工作、对外写入？"}
    IRR -- "是（熔断）" --> HARD["停下等真人明确同意<br/>（绝不设定时器）"]
    IRR -- "否且有明确默认" --> ARM["写明默认方案与触发时刻；<br/>CronCreate(recurring: false) +5m（落在 :00/:30 则顺延 1 分钟）"]
    ARM --> REPLY{"PO 先回复？"}
    REPLY -- "是（直接 / Supporter）" --> DEL["先调用 CronDelete；<br/>按 PO 指示办"]
    REPLY -- "否（定时器触发）" --> AUTO["记录 5 分钟无异议；<br/>执行默认方案并继续"]
```

## 主动开启与定时器布置

- 限时等待默认关闭，仅在真人 PO 明确主动开启时启用。[RAW-01#1.2]
- 须直接在当前活跃的编排会话上开启限时等待。本 Wiki 加载后，PO 只需一句话点名 `timed-waiting` 及任何必停 Gate 即可生效；侧聊里的随口一提，绝不会暗中切换未获通知的主会话。另外，宿主用来防止操作系统空闲休眠的保持唤醒租约（`keep-awake vs CronCreate`）与 `CronCreate` 唤醒定时器是两回事，应分开管理。[RAW-01#1.2, RAW-04#1.2]
- 在 [[stage-gates]]（Sprint 或 IDEO）或检查点停步并设为 `Waiting for PO`（[[session-handoff]]）时，必须写明具体的推荐默认方案和预定的自动触发时间；PO 暂时不在时，也可顺带通过活跃的 [[supporter-relay]] 通知通道提醒一声。没有明确推荐方案时，绝不盲目开启倒计时。[RAW-01#1.2, RAW-02#1.4, RAW-04#1.2, RAW-05#1.2]
- 在 Claude Code 中结束本轮回复前，调用 `CronCreate`（`recurring: false`）将唤醒定在 5 分钟后；若目标时间恰好落在 `:00` 或 `:30`，则顺延 1 分钟，以避开最多提前 90 秒的触发抖动。在 DeepSeek Harness 这类缺乏原生一次性唤醒定时器的宿主上（[[dual-host-architecture]]、[[dsh-runtime]]），不设定时器，按常规方式等待，严禁轮询循环。[RAW-01#1.2, RAW-07#1.2]
- 以下情形绝不设置 `CronCreate`（`when not to arm CronCreate`）：一是已委派的 Developer 或后台子代理仍在工作（此时并未设为 `Waiting for PO`，任务完成后宿主会自动唤醒 SM）；二是跨越已按 [[delegation-and-authority]] 授权的中间阶段门（授权运行期间，仅在遇到计划外卡点且存在安全默认方案时，才设定时器）；三是 PO 明确要求在 `Gate (Test -> Close)` 前亲自审看交付物，此时不得设置会自动推进的定时器。[RAW-01#1.2, RAW-04#1.2, RAW-06#1.1]

## 提前回复时取消与超时自动推进

- 如果 PO 在 5 分钟窗口内回复——无论是直接回复，还是经 [[supporter-relay]] 原话转达——第一步就必须调用 `CronDelete` 取消待触发的唤醒定时器，再按 PO 的指示执行。[RAW-01#1.2]
- 如果定时器触发时 PO 仍未回复，被唤醒的 SM 即执行此前写明的默认方案，在活跃日志中记下该决定（注明 5 分钟限时等待已到期且无异议），清除 `Waiting for PO` 后继续推进。[RAW-01#1.2]

## 不可逆动作的硬性熔断

- `git push`、正式发版、删除未合入的分支或工作成果、对外写入请求，以及 L3 升报事项（包括修改 `Product`／`Product Goal`、推翻 PO 明确的品味判断或否决意见、以及重大转向，除非 PO 已逐项书面豁免，见 [[escalation-tiers]]），永久排除在限时等待的自动推进范围之外。沉默或定时器到期，永远不能视作对不可逆动作或 L3 动作的授权（[[delegation-and-authority]]、[[sprint-close-and-retro]]）。[RAW-01#1.2, RAW-06#2.2]
- 为防止陷入每 5 分钟唤醒一次的死循环（`no in-place CronCreate re-arm`），务必始终使用 `recurring: false`；在明确需要真人停步把关的检查点（例如 `Gate (Test -> Close)` 前的集中审阅）或没有默认推进方案的熔断项上，绝不设置 `CronCreate`；一旦定时器唤醒后流程未能推进，也绝不在原地重新设定 `CronCreate`。[RAW-01#1.2, RAW-04#1.2, RAW-06#2.2]

## 相关节点

- [[stage-gates]]（`workflows/stage-gates.md`）—— Sprint 与 IDEO 阶段门
- [[delegation-and-authority]]（`roles/delegation-and-authority.md`）—— 放权 vs 限时等待
- [[escalation-tiers]]（`roles/escalation-tiers.md`）—— L3 必停升报边界
- [[supporter-relay]]（`roles/supporter-relay.md`）—— PO 回复原话转达
- [[session-handoff]]（`workflows/session-handoff.md`）—— `Waiting for PO` 生命周期
- [[dual-host-architecture]]（`architecture/dual-host-architecture.md`）—— 双端宿主分工
- [[dsh-runtime]]（`architecture/dsh-runtime.md`）—— DSH 定时器限制
- [[sprint-close-and-retro]]（`workflows/sprint-close-and-retro.md`）—— 发版护栏
