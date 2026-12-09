# Sprint Backlog — Sprint 01 (alpha)

> Started: 2026-11-13 | Closes when the Sprint Goal is met | Branch: sprint-01-alpha | Product Owner: SeaPawn
> Now: How：Developer 起草方案，等 Master 审
> Waiting for PO: PBI-1 要不要含已取消的订单；PBI-3 退款走原路还是余额
> Full Definition of Done: `../ProductBacklog.md#13-definition-of-done` (applies in full; record this Sprint's verification focus in §2.2).

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 订单一眼看清：列表上直接看到每笔订单的状态。 |
| --- | --- |

### 1.2 Risk & Fear Questions

| # | 必须为真的前提 | 来源（一手 / 二手） | 要回答的恐惧问题 |
| --- | --- | --- | --- |
| Q1 | 状态列命名与店员日常口头叫法一致 | 一手（店员反馈） | 店员扫一眼列表能否不查说明就分清待发与异常单？ |

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    U(["店员"]) --> S1["1. 打开订单台列表看状态（PBI-1 · Q1）"] --> E(["按状态处理订单"])
```

| 编号 | 地图落点 |
| --- | --- |
| PBI-1 | 步骤 1 |

### 2.2 Refinement

完整 DoD 见 `../ProductBacklog.md#13-definition-of-done`；本期重点核验链接与列表状态展示。

## 3. How

| # | Work item | Output | Done when |
| --- | --- | --- | --- |
| 1 | PBI-1 列表页骨架 | 页面 | ✓ 2026-11-13　页面能打开 |
| 2 | PBI-1 状态列 | 一列 | 每行都有状态 |
| 3 | 筛选 | 筛选条 | 能按状态筛 |

**Key choices**

先做骨架。

Go-ahead: 尚未放行。

## 4. Increment notes

无。

## 5. Test

无。
