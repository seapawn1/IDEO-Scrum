# Sprint Backlog — Sprint 02 (beta)

> Started: 2026-11-13 | Branch: sprint-02-beta | PO: SeaPawn | SM: Master | Dev: Dev
> Now: Increment: slice 1 done, slice 2 under way
> Waiting for PO: None

## 1. Why

### 1.1 Sprint Goal

| Commitment | Ship slips that print: a packing slip from any order in two clicks. |
| --- | --- |

### 1.2 Risk & Fear Questions

| Risk | Question |
| --- | --- |
| Browser print sheet clips A4 paper (first-hand) | Does clicking Print produce a single clean page with no cut-off items? |

Gate (Why → What): 2026-11-13T11:00:00+08:00 — Approved by PO

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    C(["Clerk"]) --> S1["1. Open fulfilled order & click Print slip (PBI-2)"] --> E(["Attach single-page slip to parcel"])
```

### 2.2 Refinement

Selected PBIs: PBI-2

See Definition of Done: `../ProductBacklog.md` (`§1.3`, verification focus: broken-link check and one-page print layout).

Gate (What → How): 2026-11-13T11:20:00+08:00 — Scope locked

## 3. How

| Done | Slice | Actionable Plan |
| :---: | --- | --- |
| ✓ | Packing slip template (PBI-2) | Build single-page A4 packing slip template |
| | Print button (PBI-2) | Wire two-click Print action from any fulfilled order |

Gate (How → Increment): 2026-11-13T11:40:00+08:00 — Master approved (local commits)

## 4. Increment

Slice 1 built and self-checked.

Gate (Increment → Test): Pending

## 5. Test

Gate (Test → Close): Pending
