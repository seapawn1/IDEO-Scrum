# Sprint Backlog — Sprint <NN> (<short name>)

> Started: <date> | Branch: <branch> | PO: <name> | SM: <who> | Dev: <who>
> Now: <current stage and last Product Owner decision>
> Waiting for PO: <pending questions separated by semicolons, or None>

## 1. Why

### 1.1 Sprint Goal

| Commitment | <Sprint Goal> |
| --- | --- |

<!-- One unifying end-state value goal decided by the Product Owner (`methods/end-state-goal.md` in `ideo-kernel`); optional background below stays outside the commitment. -->

### 1.2 Risk & Fear Questions

<!-- 2–5 fragile premises paired with checkable questions (`methods/risk-questions.md`; `风险 | 验证问题` in Chinese; hooks inject `Risk`/`风险`, or skip the table for a `small-sprint`). End chapter 1 with the dated Sprint Goal decision and verbatim §1.1 snapshot (`stage-gates`). -->

| Risk | Question |
| --- | --- |

## 2. What

### 2.1 Map

<!-- Top-down 5–15 step target-state `flowchart TD` tagging `(PBI-xxx)` on affected nodes (`methods/sprint-map.md`), followed by the `HMW | PBI` table (`—` when none, comma-separated for multiple PBIs, `NEW` before registration omitted from board `items`). -->

```mermaid
flowchart TD
    A(["<Actor>"]) --> S1["1. <Target flow step (PBI-xxx)>"] --> E(["<Realized outcome>"])
```

| HMW | PBI |
| --- | --- |

### 2.2 Refinement

<!-- Free-form Scrum refinement: settled scope, checkable acceptance criteria, link to `../ProductBacklog.md#13-definition-of-done` with verification focus, Test pass lines, and the Product Owner's What decision (`refinement`, `tests-criteria-first`). -->

## 3. How

<!-- Full solution plan by the Developer (`how-is-a-plan`; diverge with `IDEO-modes/ideate.md` when choosing among routes), work-item table (`<= 1` session each, `✓ <date>` when done), and the `Go-ahead:` line at the end. -->

| # | Work item | Output | Done when |
| --- | --- | --- | --- |

Go-ahead: <date, who authorized building (or waiting), git reach, and verbatim §1.1 goal snapshot>

## 4. Increment

<!-- Running record of changes, decisions, and handoff context so a fresh session can resume from this log alone (`increment-notes`), ending with the Increment decision. -->

## 5. Test

<!-- Developer checks, independent review, Output Done & AC evidence, Outcome signals, §1.2 risk answers (`yes` / `no` / `not yet observed`), and the Product Owner's close or return decision (`record-the-tests`). -->
