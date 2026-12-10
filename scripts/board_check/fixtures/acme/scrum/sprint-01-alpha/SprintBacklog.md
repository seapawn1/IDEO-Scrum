# Sprint Backlog — Sprint 01 (alpha)

> Started: 2026-11-13 | Branch: sprint-01-alpha | PO: SeaPawn | SM: Master | Dev: Dev
> Now: How：Developer 起草方案，等 Master 审
> Waiting for PO: PBI-1 要不要含已取消的订单；PBI-3 退款走原路还是余额

## 1. Why

### 1.1 Sprint Goal

| 承诺 | 订单一眼看清：列表上直接看到每笔订单的状态。 |
| --- | --- |

### 1.2 Risk & Fear Questions

| 风险 | 验证问题 |
| --- | --- |
| 状态列命名与店员日常叫法不一（一手） | 店员扫一眼列表能否不查说明就分清待发与异常单？ |

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    U(["店员"]) --> S1["1. 打开订单台列表看状态（PBI-1）"] --> E(["按状态处理订单"])
```

| HMW | PBI |
| --- | --- |
| 我们如何能让店员扫一眼列表就看清每笔订单状态？ | PBI-1 |

### 2.2 Refinement

完整 DoD 见 `../ProductBacklog.md#13-definition-of-done`；本期重点核验链接与列表状态展示。

## 3. How

| # | Work item | Output | Done when |
| --- | --- | --- | --- |
| 1 | PBI-1 列表页骨架 | 页面 | ✓ 2026-11-13　页面能打开 |
| 2 | PBI-1 状态列 | 一列 | 每行都有状态 |
| 3 | 筛选 | 筛选条 | 能按状态筛 |

先做骨架。

Go-ahead: 尚未放行。

## 4. Increment

无。

## 5. Test

无。
