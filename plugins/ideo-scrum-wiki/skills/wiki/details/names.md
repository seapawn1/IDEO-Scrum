# Terms and Subagents

Defines the plugin's core terms and how working conventions apply (`names-and-subagents`).

## Core Terms

- **product log** → `scrum/ProductBacklog.md` (created from `ideo-scrum`'s `product-backlog-template.md`)
- **sprint log** → `scrum/sprint-NN-<suffix>/SprintBacklog.md` while active, archived to `scrum/sprint/sprint-NN-<suffix>.md` at close (created from `ideo-scrum`'s `sprint-backlog-template.md`)
- **IDEO log** → `scrum/ideo-<suffix>/IdeoBacklog.md` (created from `ideo-scrum`'s `ideo-backlog-template.md`)
- **PBI** → one Product Backlog Item row in `ProductBacklog.md` `3.1` / `3.2`
- **role card** → one Stakeholder row in `ProductBacklog.md` `2.1` passed to the read-only `stakeholder` agent
- **Gate** → an explicit stage-transition decision line (`Gate (<Stage> → <Next>): ...`) at the end of a chapter in `SprintBacklog.md` or `IdeoBacklog.md` (`details/gates.md`)
- **fresh subagent** → an isolated subagent started from its brief alone (never a conversation fork or standing session carrying prior history)

## Templates vs. Working Conventions

- Templates in `ideo-scrum` define pure structural format (headings, commitment/guardrail/POV/HMW table headers, and `Gate` slots) with zero embedded commentary; keep template headings intact when instantiating a log.
- This `wiki` holds the working conventions behind those sections. Follow what fits; when a convention does not fit the situation, depart from it consciously and explain what you did and why in chapter 4 (`Increment`) of `SprintBacklog.md` or the relevant chapter of `IdeoBacklog.md`.
