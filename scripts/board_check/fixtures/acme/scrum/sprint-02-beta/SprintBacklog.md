# Sprint Backlog — Sprint 02 (beta)

> Started: 2026-11-13 | Branch: sprint-02-beta | PO: SeaPawn | SM: Master | Dev: Dev
> Now: Increment: block 1 done, block 2 under way
> Waiting for PO: None

## 1. Why

### 1.1 Sprint Goal

| Commitment | Ship slips that print: a packing slip from any order in two clicks. |
| --- | --- |

### 1.2 Risk & Fear Questions

| Risk | Question |
| --- | --- |
| Browser print sheet clips A4 paper (first-hand) | Does clicking Print produce a single clean page with no cut-off items? |

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    C(["Clerk"]) --> S1["1. Open fulfilled order & click Print slip (PBI-2)"] --> E(["Attach single-page slip to parcel"])
```

| HMW | PBI |
| --- | --- |
| How might we print a one-page packing slip from any fulfilled order in two clicks? | PBI-2 |

### 2.2 Refinement

See Definition of Done: `../ProductBacklog.md#13-definition-of-done` (verification focus: broken-link check and one-page print layout).

## 3. How

| # | Work item | Output | Done when |
| --- | --- | --- | --- |
| H1 | Packing slip template | template | ✓ 2026-11-13 renders |
| H2 | Print button | button | prints one page |

Go-ahead: Master 2026-11-13 放行。

## 4. Increment

none.

## 5. Test

none.
