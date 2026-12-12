# Goal fixed, plan flexible

> Source: quotations from The Scrum Guide 2020 (Ken Schwaber & Jeff Sutherland), marked where they appear.
> License: the quotations are CC BY-SA 4.0 (© 2020 Ken Schwaber and Jeff Sutherland).

What stays fixed in a project, what may change, and how each log writes its commitment. Read this file when you write or change a Goal, the Definition of Done or a commitment table, or when someone wants to change what a log committed to. The list lines that point here are `goal-fixed` and `commitment-table`; `po-owns-commitments` stands in the list alone.

## What is fixed and what may change (`goal-fixed`)

Each Scrum log has one fixed commitment: the Product Goal in the product log, the Sprint Goal in the sprint log; the Definition of Done is not weakened either. Everything under a commitment — items, refinement points, acceptance criteria, the How — may change as you learn, and each log records what changed and why. Only the Product Owner changes a commitment, and only the Product Owner cancels a Sprint whose goal can no longer be met (`po-owns-commitments`).

What each log adds:

- **Sprint:** acceptance criteria and refinement points may be renegotiated with the Product Owner, or with the Scrum Master within a written handover; write each change and its reason in chapter 4 (Increment).
- **Product log:** where an item's change and a Product Goal change are written is `product-log-changes`.

## The commitment table (`commitment-table`)

Keep the product statement in the product log's section 1.1, the Product Goal in its section 1.2, and the Sprint Goal in the sprint log's section 1.1. Each has one one-row table: the first cell is `Commitment` (`承诺` in a Chinese log), the second is the exact text, without bold. In the product log's section 1.3 (Definition of Done), Outcome Done and Output Done use multi-row tables (`Guardrail | Signal` and `Guardrail | Standard`; `护栏 | 信号` and `护栏 | 标准` in Chinese) whose `Guardrail` (`护栏`) column holds short, self-contained guardrails.

- Keep one copy, not another at the file's top; its section heading identifies it.
- The table is the only source of the current commitment.
- Optional reasons can follow below it; they are not part of the commitment or what a reader extracts from the table.
- Exact text on a stage decision line is a snapshot of the commitment at that time, not a second source; do not update it when the current goal changes.
- Give each goal one short name and keep using that name.
- An IDEO log has no commitment of its own: its `For` field points to the log it serves.

The commitments hook reads these one-row tables, the section 1.3 `Guardrail` (`护栏`) column, and (when a single Sprint is open) the Sprint log's section 1.2 `Risk` (`风险`) column as non-commitment risk reminders; the board and the check script read only the one-row commitment tables, so keep all table headers exact.

## Before drafting a Goal (even in chat)

- **Product Goal (`§1.2` of `ProductBacklog.md`)**: before proposing or revising a Product Goal — even as a quick candidate in chat — read `SKILL.md` (the Memory list), this file, `details/product-log.md`, `../scrum-kernel/references/scrum-artifact-product-backlog.md`, The Scrum Guide 2020's Product Goal passage (`../scrum-kernel/assets/scrum-guide-2020.md`: *"The Product Goal describes a future state of the product which can serve as a target for the Scrum Team to plan against"*), `../sprint-kernel/methods/end-state-goal.md`, and the `§1.2` comment in `../../template/product-backlog-template.md` in full. Propose one current, medium-term objective describing an observable future state of the product about value — never a distant vision or a list of features/Sprint tasks.
- **Sprint Goal (`§1.1` of `SprintBacklog.md`)**: follow the pre-read checklist in `details/sprint.md` before drafting `Why` (`§1.1` Sprint Goal and `§1.2` `Risk | Question` pairs).
- **Full-read & redraft discipline**: read any method or source in full before using it. Wait for the required text — a path, a Skill call without text, or an unfinished read is not enough; if required text is unavailable, state what is missing and stop before drafting. If the Product Owner says a draft misapplies the method or source, reread the `Commitment: Product Goal` (or `Commitment: Sprint Goal`) passage and the applicable Memory lines, details files, and template comments before redrafting. Drafting never sets a commitment or grants stage permission (`details/gates.md`).

## What the Scrum Guide says

The Scrum Guide says it this way. On the Product Goal: "The Product Goal describes a future state of the product which can serve as a target for the Scrum Team to plan against", and "They must fulfill (or abandon) one objective before taking on the next." During the Sprint: "No changes are made that would endanger the Sprint Goal", "Quality does not decrease", and "Scope may be clarified and renegotiated with the Product Owner as more is learned." And: "Only the Product Owner has the authority to cancel the Sprint."
