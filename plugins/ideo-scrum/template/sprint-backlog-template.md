# Sprint Backlog — Sprint <NN> (<short name>)

> Started: <date> | Branch: <branch> | PO: <name> | SM: <who> | Dev: <who>
> Now: <current stage and last Product Owner decision>
> Waiting for PO: <pending questions separated by semicolons, or None>

## 1. Why

### 1.1 Sprint Goal

| Commitment | <Sprint Goal> |
| --- | --- |

<!-- One unifying end-state value goal decided by the Product Owner; optional background below stays outside the commitment. -->

### 1.2 Risk & Fear Questions

<!-- 2–5 fragile premises paired with checkable questions (`风险 | 验证问题` in Chinese). -->

| Risk | Question |
| --- | --- |

## 2. What

### 2.1 Map

<!-- 1) Sketch the 5–15 step target-state `flowchart TD`; 2) derive HMW angles; 3) map each to PBIs (`—` when none — consider registering a new PBI first) and tag `(PBI-xxx)` on affected nodes. -->

```mermaid
flowchart TD
    A(["<Actor>"]) --> S1["1. <Target flow step (PBI-xxx)>"] --> E(["<Realized outcome>"])
```

| HMW | PBI |
| --- | --- |

### 2.2 Refinement

<!-- Free-form Scrum refinement: settled scope, checkable acceptance criteria, link to `../ProductBacklog.md` (§1.3 Definition of Done) with verification focus, Test pass lines, and the Product Owner's What decision. -->

## 3. How

<!-- Full solution plan by the Developer (diverge across options when multiple routes exist), work-item table (`<= 1` session each), and the `Go-ahead:` line at the end. -->

| # | Work item | Output | Done when |
| --- | --- | --- | --- |

Go-ahead: <Pending, or date and Product Owner's decision>

## 4. Increment

<!-- Running record of changes, decisions, and handoff context so a fresh session can resume from this log alone, ending with the Increment decision. -->

## 5. Test

<!-- Developer checks, independent review, Output Done & AC evidence, Outcome signals, §1.2 risk answers (`yes` / `no` / `not yet observed`), and the Product Owner's close or return decision. -->
