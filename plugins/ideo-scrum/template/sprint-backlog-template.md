# Sprint Backlog — Sprint <NN> (<short name>)

> Started: <date> | Closes when the Sprint Goal is met or the Product Owner stops the Sprint | Branch: <branch> | Product Owner: <name> | Scrum Master: <who> | Developer: <who>
> Now: <the stage the Sprint is in, and the last decision the Product Owner made> — keep it current; read it first on resuming, then check the entry or return permission in the log (Memory `log-is-the-handoff`, `stage-gates`, `read-the-goal`).
> Waiting for PO: <number and short question; separate several with a semicolon; None when there are none>
> Full Definition of Done: `../ProductBacklog.md#13-definition-of-done` (applies in full; record this Sprint's verification focus in §2.2; Memory `dod-in-product-log`). How to write this log: the Memory's *Running a Sprint* section (the memory skill's `SKILL.md`).
> Keep every heading, even the ones filled later; add none. Work remarks go in chapter 4, Increment notes; an optional explanation of the commitment may follow its table (Memory `templates-record-outputs`, `goal-fixed`, `commitment-table`).

## 1. Why

### 1.1 Sprint Goal

| Commitment | <Sprint Goal> |
| --- | --- |

<!-- The Product Owner decides the Sprint Goal: one unifying end-state project value goal (`methods/end-state-goal.md` in the `ideo-kernel` skill; Memory `sprint-goal`), or one commitment that may list the lines of work if this Sprint serves as their index. Keep the exact text in the one-row table; optional 1–2 sentences of background or current pain below the table explain it without becoming part of the commitment. -->

### 1.2 Risk & Fear Questions

<!-- Surface 2–5 fragile premises that must hold true for the Sprint Goal to succeed in real use, turning each into a checkable yes / no / not-yet-observed question (`methods/risk-questions.md` in the `ideo-kernel` skill; keep standing quality rules in the product log's §1.3 DoD, and shrink to one short line for trivial Sprints under Memory `small-sprint`). Record permission to start Why when opening; end chapter 1 with the dated Sprint Goal decision (carrying the verbatim §1.1 goal snapshot) and note whether What has been authorized (Memory `stage-gates`, `read-the-goal`). -->

| # | Premise that must hold | Source (first-hand / second-hand) | Risk question to answer |
| --- | --- | --- | --- |

## 2. What

### 2.1 Map

<!-- Sketch one top-down Mermaid `flowchart TD` diagram of the target end-to-end main flow once this Sprint succeeds (actors at top, 5–15 main steps, outcome at bottom, tagging `PBI-xx` and `Qx` on affected steps; `methods/sprint-map.md` in the `ideo-kernel` skill), followed immediately by the minimal 2-column selected-items index table below (`| # | Map step |`; `| 编号 | 地图落点 |` in Chinese logs). The Product Owner leads the selection; the Scrum Master and the Developer say when it is too much or too little; do not re-copy full PBI rows from `../ProductBacklog.md` (Memory `select-items`). -->

```mermaid
flowchart TD
    A(["<Actor>"]) --> S1["1. <Target flow step (PBI-xxx · Q1)>"] --> E(["<Realized outcome>"])
```

| # | Map step |
| --- | --- |

### 2.2 Refinement

<!-- The Scrum Master leads with the Product Owner and the Developer. Open non-obvious choices with lightweight How Might We questions (`methods/how-might-we-questions.md` in the `ideo-kernel` skill — no mandatory POV copy, grouping, or voting), separate what the Product Owner decides, what the Developer proposes, and what needs IDEO discovery, and write checkable acceptance criteria without repeating criteria already in the product log (Memory `refinement`, `acceptance-written-once`). Include a single-line link to `../ProductBacklog.md#13-definition-of-done`, record this Sprint's verification focus (without weakening the full DoD; Memory `dod-in-product-log`, `share-goal-and-checks`), and freeze the Test method and pass lines before Test (`tests-criteria-first`, `check-script-misses`). End chapter 2 with the Product Owner's refinement decision and note whether How has been authorized (Memory `stage-gates`, `read-the-goal`). -->

## 3. How

<!-- The Developer writes this chapter as a full solution plan for making the selected items (Memory `how-is-a-plan`): expand architecture, tradeoffs, interfaces, and steps to the depth the work needs. When multiple routes or design tradeoffs exist, treat How as IDEO Ideate — read `IDEO-modes/ideate.md` in the `ideo-kernel` skill (for precedent mechanisms or distinct proposals without voting, see `methods/cross-domain-reference-scan.md` and `methods/independent-solution-sketches.md` in the `ideo-kernel` skill) and diverge before converging (Memory `diverge-first`); skip ceremony for straightforward changes. Keep the `# | Work item | Output | Done when` table below (each item done within one session, prefixed `✓ <date>` on completion), followed by Key choices, Risks and open points, and the go-ahead line at the end (Memory `go-ahead`, `review-handover`, `mark-done`). -->

| # | Work item | Output | Done when |
| --- | --- | --- | --- |

**Key choices**

**Risks and open points**

Go-ahead: <date; who authorized building, or still waiting; what the permission covers — for example: commit on the Sprint branch; merge, tag, and release decided at Review; no push. Record the goal at the time as Memory `stage-gates`, `read-the-goal` says. Plan approval alone is not permission to start.>

## 4. Increment notes

<!-- Whoever does the work writes the notes, in whatever form helps: each change and its reason, and what a new session needs to pick the Sprint up; they may refine the How (Memory `increment-notes`, `mark-done`, `goal-fixed`). A session that picks up the Sprint reads these first. Record the Product Owner’s decision on the Increment and whether the Sprint Test has been authorized. Developer checks inside building are not this Test (Memory `stage-gates`, `read-the-goal`). -->

## 5. Test

<!-- Record the Developer’s tests, the independent review and any required Product Owner acceptance. Trace each Output Done standard and item criterion to new evidence, still-valid earlier evidence and why it holds, or a stated condition that did not arise and why; keep missing evidence visible, record outcome signals separately, judge the Test against the pass lines set beforehand, and mark each §1.2 Risk & Fear Question as `yes`, `no`, or `not yet observed` with brief evidence (Memory `record-the-tests`). End with the Product Owner’s close or return decision (Memory `stage-gates`, `read-the-goal`). -->
