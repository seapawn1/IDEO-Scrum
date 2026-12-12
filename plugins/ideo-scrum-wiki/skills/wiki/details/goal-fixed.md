# Fixed Commitments, Flexible Plans

> Source: quotations are from The Scrum Guide 2020 (Ken Schwaber & Jeff Sutherland), named where they appear.
> License: quotations are CC BY-SA 4.0 (© 2020 Ken Schwaber and Jeff Sutherland); the plugin's own text is MIT.

Explains what stays fixed, what adapts as more is learned, and how commitment and guardrail tables are formatted for zero-inference dual-host injection (`goal-fixed`, `commitment-table`).

## What Stays Fixed vs. What Adapts (`goal-fixed`)

- **Fixed commitments**: `Product` (`ProductBacklog.md` `1.1`), `Product Goal` (`1.2`), `Definition of Done` (`1.3` `Outcome Done` and `Output Done`, never weakened mid-Sprint), and `Sprint Goal` (`SprintBacklog.md` `1.1`). Commitments change only when empirical evidence invalidates them, decided by the Product Owner (or an explicitly delegated Master; `details/roles.md`), who may also cancel a Sprint whose goal is obsolete.
- **Flexible beneath the commitments**: selected PBIs, item-level acceptance criteria, and the lightweight `How` plan adapt as empirical evidence emerges during the Sprint, recording changes and rationale in chapter 4 (`Increment`) of `SprintBacklog.md`.

## Commitment, Guardrail, and Risk Table Contract (`commitment-table`)

- Keep `Product` (`ProductBacklog.md` `1.1`), `Product Goal` (`ProductBacklog.md` `1.2`), and `Sprint Goal` (`SprintBacklog.md` `1.1`) each in a single-row two-column table: first cell `Commitment` (`承诺` in Chinese logs), second cell the exact plain-text statement without bold markup. Optional background prose stays outside the table below it.
- In `ProductBacklog.md` `1.3` (`Definition of Done`), keep `**Outcome Done**` (`Guardrail | Signal` / `护栏 | 信号`) and `**Output Done**` (`Guardrail | Standard` / `护栏 | 标准`) tables with concise, self-contained entries in the `Guardrail` (`护栏`) column.
- In `SprintBacklog.md` `1.2` (`Risk & Fear Questions`), keep `Risk | Question` (`风险 | 验证问题`) rows; when exactly one Sprint folder is open in `scrum/`, dual-host commitment hooks inject the `Risk` (`风险`) column alongside the commitments and DoD guardrails.
- `IdeoBacklog.md` carries no separate commitment table; its header `For:` points to the log whose commitment it serves (`../ProductBacklog.md` or `../sprint-NN-<suffix>/SprintBacklog.md`).

## Mandatory Full-Source Reading Before Drafting Any Goal

- **Before proposing a `Product Goal` (even as a quick candidate in chat)**: read in full this `wiki` skill, `details/product-log.md`, the `scrum-artifact-product-backlog.md` reference and `scrum-guide-2020.md` Product Goal passage in `scrum-kernel` (*"The Product Goal describes a future state of the product which can serve as a target for the Scrum Team to plan against"* and *"They must fulfill (or abandon) one objective before taking on the next"*), and the `end-state-goal` method in `sprint-kernel`. Frame one medium-term, observable future value state of the product — never a distant slogan or a feature/task checklist.
- **Before proposing a `Sprint Goal` and `1.2` `Risk | Question` pairs**: read in full `details/sprint.md`, `scrum-event-sprint-planning.md`, `end-state-goal.md`, and `risk-questions.md` in `sprint-kernel`, plus `scrum-artifact-sprint-backlog.md` in `scrum-kernel` (*"No changes are made that would endanger the Sprint Goal"*; *"Quality does not decrease"*; *"Scope may be clarified and renegotiated with the Product Owner as more is learned"*).
- Calling a skill or naming a path without reading the full required source text does not satisfy this rule; if a required source cannot be read, stop and report what is missing before drafting.
