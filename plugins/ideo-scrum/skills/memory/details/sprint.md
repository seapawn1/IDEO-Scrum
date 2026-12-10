# The stages of a Sprint: the details

> Source: quotations from The Scrum Guide 2020 (Ken Schwaber & Jeff Sutherland), marked where they appear.
> License: the quotations are CC BY-SA 4.0 (© 2020 Ken Schwaber and Jeff Sutherland).

The detail behind the Sprint lines that point here: opening, pre-drafting source reads across Why / What / How, the How, the go-ahead, checkpoints, and the Test. Read it when you plan, build or test a Sprint. The list lines that point here are `sprint-folder`, `sprint-goal`, `how-is-a-plan`, `go-ahead`, `checkpoints`, `outline-first`, `full-text-review`, `reviewer-required` and `record-the-tests`.

## Opening a Sprint (`sprint-folder`)

- Give each Sprint one branch, with a separate working copy if wanted, and one folder, `scrum/sprint-NN-<suffix>/` (creating `SprintBacklog.md` from `../../template/sprint-backlog-template.md`): a two-digit number — the previous Sprint's plus one, starting at 01 — and a suffix saying what the Sprint is about.
- The folder's name is also the branch's name, and the tag's at close.

## Mandatory source reads before drafting Why, What, or How (`sprint-goal`, `refinement`, `how-is-a-plan`)

Before drafting a Sprint Goal, a Sprint Map or refinement, or a solution plan — even in chat — read the whole Memory list (`SKILL.md`), this file, `details/goal-fixed.md`, `details/gates.md`, `details/refinement.md`, and `../sprint-kernel/events/scrum-event-sprint-planning.md` in full, plus the stage's sources:

| Draft | Also read in full before drafting | Use in the draft |
| --- | --- | --- |
| **Sprint Goal & risk questions (Why)** | `../scrum-kernel/references/scrum-artifact-sprint-backlog.md`, `../ideo-kernel/methods/end-state-goal.md`, `../ideo-kernel/methods/risk-questions.md`, `../../template/sprint-backlog-template.md` `§§1.1–1.2` comments, and the project's Product Goal in `§1.2` of `ProductBacklog.md` | Frame one unifying end-state objective toward the Product Goal in `§1.1` (keeping item selection and plan out of the commitment table), and pair fragile premises with checkable questions (`Risk \| Question`) in `§1.2`. |
| **Sprint Map & refinement (What)** | `../scrum-kernel/references/scrum-artifact-product-backlog.md`, `details/product-log.md`, `../ideo-kernel/modes/define.md`, `../ideo-kernel/methods/sprint-map.md`, `../ideo-kernel/methods/how-might-we-questions.md`, and `../../template/sprint-backlog-template.md` `§§2.1–2.2` comments | In `§2.1`, follow the 3-step chain: 1) sketch the 5–15 step target `flowchart TD`, 2) derive HMW angles from the flow, 3) map each to PBIs in `HMW \| PBI` (when an angle maps to `—`, evaluate whether to register a new PBI in `ProductBacklog.md` first) and tag `(PBI-xxx)` on affected nodes; in `§2.2` separate PO value/scope calls, Developer technical proposals, and IDEO discovery questions, write checkable acceptance criteria, and link `../ProductBacklog.md` (`§1.3` Definition of Done) with verification focus and Test pass lines. |
| **Solution plan (How)** | `../ideo-kernel/modes/ideate.md` (and `../ideo-kernel/methods/cross-domain-reference-scan.md`, `../ideo-kernel/methods/independent-solution-sketches.md` when multiple routes or tradeoffs exist) plus `../../template/sprint-backlog-template.md` `§3` comment | Diverge before converging when choices exist (isolating wide option generation in fresh subagents and colliding concrete proposals with the PO's taste), write the actionable plan and `<= 1` session work-item table, and wait for the PO's `go-ahead`. |

Read any other method or event source (`../sprint-kernel/events/`) in full before using it. A link, a Skill call without text, or an unfinished read does not count; if required text is missing, state what is missing and stop before drafting. When the Product Owner says a draft misapplies a method, reread the source and instructions before redrafting. Drafting does not grant stage permission (`stage-gates`).

## How: a real solution plan (`how-is-a-plan`)

- The Developer writes chapter 3 as a full solution plan for making the selected items — architecture, interfaces, tradeoffs, and steps to whatever depth the work needs — while covering key choices with their reasons and known risks or open points, and keeping the `# | Work item | Output | Done when` table (each work item done within one session, with its output and how to tell it is done, prefixed `✓ <date>` when finished).
- When the work has multiple viable routes, design or architecture tradeoffs, or solution proposals to choose from, pull in IDEO Ideate: read `../ideo-kernel/modes/ideate.md` first and diverge before converging (`diverge-first`; for precedent mechanisms or isolated distinct proposals, see `../ideo-kernel/methods/cross-domain-reference-scan.md` and `../ideo-kernel/methods/independent-solution-sketches.md`); straightforward small changes need no ceremony.
- **On-demand IDEO modes across the five Sprint stages:**
  - **Why** → Empathize / Define (`../ideo-kernel/modes/empathize.md`, `../ideo-kernel/methods/end-state-goal.md`, `../ideo-kernel/methods/risk-questions.md`): when the user need is unclear, or when framing an end-state Sprint Goal and surfacing failure assumptions;
  - **What** → Define (`../ideo-kernel/modes/define.md`, `../ideo-kernel/methods/sprint-map.md`, `../ideo-kernel/methods/how-might-we-questions.md`): when synthesizing the frame, mapping the target Sprint flow, and pairing lightweight HMW questions with selected PBIs in section 2.1;
  - **How** → Ideate (`../ideo-kernel/modes/ideate.md`): when exploring routes or architecture tradeoffs before committing to a plan;
  - **Increment** → Prototype (`../ideo-kernel/modes/prototype.md`): when low-fidelity disposable checks are needed (never put prototypes into an Increment; `prototype-not-increment`);
  - **Test** → Test (`../ideo-kernel/modes/test.md`): when validating experience with users, AI actors, or role cards (`keep-test-evidence`), distinct from formal Output Done and Sprint Review verification.
- The Scrum Guide's measure, "decomposing Product Backlog items into smaller work items of one day or less", becomes one session here.
- The Scrum Master and the Product Owner review the plan, and building waits for the Product Owner's go-ahead (`go-ahead`). This departs from the Scrum Guide; the reason is in `details/departures.md`.

## The go-ahead (`go-ahead`, `review-handover`)

- Start building only after the Product Owner's go-ahead; approving a plan is not a go-ahead.
- Write it as the last line of chapter 3, with the date and how far it reaches: commit, merge, tag, release, push.
- The Product Owner may hand the review of the How, of new structures, and of full texts to the Scrum Master; write the handover in the log.
- The right to review the How is not the right to give the go-ahead (`stage-gates`).

## Checkpoints (`checkpoints`)

- Stop and check the work against the Sprint Goal at the end of each stage (`stage-gates`), whenever the AI is stuck, and whenever the Product Owner asks how things stand.
- Stuck means one of these: waiting for a decision or a piece of information only the Product Owner can give, a block from outside the team, the same approach tried twice and failed, or the current How no longer showing how to reach the Sprint Goal; anything else is an adjustment inside the plan.
- This departs from the Scrum Guide's Daily Scrum; the reason is in `details/departures.md`.

## Tests: criteria first (`tests-criteria-first`, `check-script-misses`)

- In section 2.2 Refinement, include a single-line link back to `../ProductBacklog.md` (`§1.3` Definition of Done) with this Sprint's verification focus (`dod-in-product-log`, `share-goal-and-checks`), and set the method and pass lines: what needs fresh evidence, what earlier evidence is expected to still hold, and which outcome signals must be shown in this Test.
- Commit the method and pass lines before running the Test; do not change them after seeing results.
- Check a script’s wrong calls — its false alarms and its misses — one by one and write down why.

## Outline first, then the full text (`outline-first`, `full-text-review`)

- Before writing a new lasting document or a new template, show its outline to whoever reviews it: the headings at every level, each with one line on what its part will hold. For a new template, the outline is its chapter list.
- Write the full text once the reviewer agrees.
- Put a new lasting document's full text — word for word, not an outline — where the reviewer can annotate it, with the problems you found and a recommendation for each; change the source files only after approval.
- The version on disk wins: read before you overwrite.

## A reviewer is required (`reviewer-required`)

- Have someone other than the builder review: the Scrum Master by default, or a Stakeholder or a fresh subagent when the Product Owner names one.
- A Stakeholder named as reviewer checks the work item by item against the Definition of Done and the acceptance criteria.
- When the Scrum Master also built the work, a fresh subagent reviews, checking only whether the work was done right.
- When the Developer only shares the Scrum Master's context, the Scrum Master still reviews: a shared context does not make it the builder.
- Brief a review subagent with the task, the project's rules, and the decisions already issued.
- The Scrum Master may send a subagent to do the review or to read a long diff, and still owns the conclusion.
- This departs from the Scrum Guide; the reason is in `details/departures.md`.

## Record the tests (`record-the-tests`)

- In chapter 5, keep the Developer’s tests, the independent check, and any required Product Owner acceptance.
- Show the result of every Output Done standard and item acceptance criterion: link the new evidence or cite the old evidence and why it still holds. When a stated condition did not arise, record it and why it did not apply. An applicable standard without valid evidence does not pass, even if it was not a focus.
- Record the result of each Outcome Done signal separately from Output Done, and mark each section 1.2 Risk & Fear Question as `yes`, `no`, or `not yet observed` with brief evidence. An outcome or risk question required for this Test by the Sprint Goal, an item’s outcome or acceptance criteria, or another pass line set beforehand blocks a Test pass if unmet or unproven. Otherwise record a signal or risk question without evidence as not yet observed; report contrary evidence as not met and explain its effect. Do not claim the full DoD has passed on those signals.
- The Increment’s quality can pass on its own evidence; the Sprint Test passes only when all its required checks, review, and acceptance pass.
- Fix a problem within Test and test again; a return to an earlier stage needs a decision under `stage-gates`.
