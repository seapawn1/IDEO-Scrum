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

Gate (Why → What): 2026-11-13T10:00:00+08:00 — PO 批准 Sprint Goal 与风险问题

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    U(["店员"]) --> S1["1. 打开订单台列表看状态（PBI-1）"] --> E(["按状态处理订单"])
```

### 2.2 Refinement

选中条目：PBI-1

完整 DoD 见 `../ProductBacklog.md`（`§1.3`）；本期重点核验链接与列表状态展示。

Gate (What → How): 2026-11-13T10:30:00+08:00 — PO 确认 PBI-1 范围并进入 How

## 3. How

| Done | Slice | Actionable Plan |
| :---: | --- | --- |
| ✓ | PBI-1 列表页骨架 | 搭建订单台列表页骨架并确保页面可正常打开 |
| | PBI-1 状态列 | 为每笔订单渲染清晰的状态标签列 |
| | 筛选条 | 支持按订单状态筛选可见行 |

先做骨架。

Gate (How → Increment): Pending

## 4. Increment

无。

Gate (Increment → Test): Pending

## 5. Test

无。

Gate (Test → Close): Pending
