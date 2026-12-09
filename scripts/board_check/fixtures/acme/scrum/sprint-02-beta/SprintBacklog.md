# Sprint Backlog — Sprint 02 (beta)

> Started: 2026-11-13 | Closes when the Sprint Goal is met | Branch: sprint-02-beta | Product Owner: SeaPawn
> Now: Increment: block 1 done, block 2 under way
> Waiting for PO: None
> Full Definition of Done: `../ProductBacklog.md#13-definition-of-done` (applies in full; record this Sprint's verification focus in §2.2).

## 1. Why

### 1.1 Sprint Goal

| Commitment | Ship slips that print: a packing slip from any order in two clicks. |
| --- | --- |

### 1.2 Risk & Fear Questions

| # | Premise that must hold | Source (first-hand / second-hand) | Risk question to answer |
| --- | --- | --- | --- |
| Q1 | The browser print sheet fits standard A4 paper without clipping | First-hand (clerk printer check) | Does clicking Print produce a single clean page with no cut-off items? |

## 2. What

### 2.1 Map

```mermaid
flowchart TD
    C(["Clerk"]) --> S1["1. Open fulfilled order & click Print slip (PBI-2 · Q1)"] --> E(["Attach single-page slip to parcel"])
```

| # | Map step |
| --- | --- |
| PBI-2 | Step 1 |

### 2.2 Refinement

Full Definition of Done: `../ProductBacklog.md#13-definition-of-done` (verification focus: broken-link check and one-page print layout).

## 3. How

| # | Work item | Output | Done when |
| --- | --- | --- | --- |
| H1 | Packing slip template | template | ✓ 2026-11-13 renders |
| H2 | Print button | button | prints one page |

Go-ahead: Master 2026-11-13 放行。

## 4. Increment notes

none.

## 5. Test

none.
