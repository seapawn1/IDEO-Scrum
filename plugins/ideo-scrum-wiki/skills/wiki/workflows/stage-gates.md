---
name: stage-gates
description: "Five explicit Sprint Gates, five IDEO mode Gates, Goal reread checks, inline git boundaries, and the gated Increment-to-Test duty handoff."
aliases: ["Gate", "read-the-goal", "git scope at gate", "stage transition permission", "canonical event full read", "gate scope upgrade", "planning-only zero source diff", "role-neutral gate format"]
sources: [RAW-01#1.2, RAW-01#1.3, RAW-02#1.3, RAW-02#1.4, RAW-04#1.2, RAW-05#1.2, RAW-06#1.1, RAW-07#1.1, RAW-08#1.1, RAW-08#1.4, RAW-12#1.3, SGEP-2026.1, S30, S31, S34, S35, S36, S37]
updated: "2026-12-24"
---

# Stage Gates and Duty Handoffs

Explicit `Gate` lines give the human PO clear pacing checkpoints without stripping Developer autonomy.

```mermaid
flowchart TD
    WHY["1. Why: Goal & Risks"] --> G1{"Gate (Why -> What)"}
    G1 -- "SM opens team & worktrees" --> WHAT["2. What: Map + Refinement"]
    WHAT --> G2{"Gate (What -> How)"}
    G2 --> HOW["3. How: lightweight plan"]
    HOW --> G3{"Gate (How -> Increment)<br/>locks inline git scope"}
    G3 --> INC["4. Increment: build, Ch 4 & Dev hard stop"]
    INC --> G4{"Gate (Increment -> Test)<br/>PO / delegated SM / timed-waiting"}
    G4 --> TEST["5. Test: independent verification"]
    TEST --> G5{"Gate (Test -> Close)"}
    G5 --> CLOSE["Closeout: Review, Retro & main merge"]
```

## Signing Authority and Goal Reread (`read-the-goal`)

- Pause at each `Gate` (`Waiting for PO`) until granted: draft approval never crosses a Gate, and peer notices trigger SM disk review rather than un-delegated Gate signing, merges, or releases without direct PO approval or dated verbatim `PO (via Supporter)` relay ([[supporter-relay]]). Keep `Gate` lines role-neutral (`role-neutral gate format`), as delegated SM ([[delegation-and-authority]]) and 5-minute [[timed-waiting]] sign at full parity. [RAW-01#1.2, RAW-02#1.4, RAW-04#1.2, RAW-07#1.1, S35, S36]
- Before signing any Sprint `Gate` (`read-the-goal`), reread the verbatim `Sprint Goal` table in `SprintBacklog.md §1.1` ([[commitments-and-dod]]) without copying `§1.1` onto Gate lines; rolling back expires downstream permissions. [RAW-04#1.2, S35]
- Before entering or advancing a Sprint stage or Scrum event (`canonical event full read`), read the full source in `sprint-kernel`'s `events/` and `scrum-kernel`'s `references/` rather than only a `SKILL.md` table ([[commitments-and-dod]]). [RAW-01#1.3, SGEP-2026.1, S35]

## The Five Explicit Sprint Gates

- `Gate (Why -> What)` closes `## 1. Why` on an observable `§1.1 Sprint Goal` and 2–5 checkable `§1.2 Risk & Fear Questions`; right after it signs, SM opens team sessions and worktrees ([[team-and-refinement]]). [RAW-04#1.2]
- `Gate (What -> How)` closes `## 2. What` once scope is clear and `Test` methods plus pass bars are frozen in `§2.2` ([[independent-test]]). [RAW-04#1.2, RAW-06#1.1]
- Through `## 3. How` (`planning-only zero source diff`), `<track>/scrum/sprint-NN-<suffix>/SprintBacklog.md` (`scrum/...` on single-root/`.` track) is the sole edited file: source, tests, configs, `<track>/scrum/ProductBacklog.md` ([[product-log]]), and all sibling tracks' `scrum/` stay at `0 B` diff with zero product commits, version bumps, `merge`, `tag`, or `push` until `Gate (How -> Increment)` signs. [RAW-04#1.2, RAW-12#1.3, S30, S31, S34, S37]
- `Gate (How -> Increment)` closes `## 3. How` (was non-delegable `Go-ahead:` until 2026-12-12) and locks inline Git/action bounds plus parallel exclusions; under `po-as-developer` ([[five-roles]]), PO may grant it in-window and sync SM. On mid-Sprint expansions (`gate scope upgrade`), keep the original Gate verbatim and append a dated upgrade line. [RAW-02#1.3, RAW-04#1.2, S31, S36]
- `Gate (Increment -> Test)` closes `## 4. Increment` (was 4 gates with no gate before Test until 2026-12-12): Developers stop hard leaving it pending and `## 5. Test` blank ([[increment-and-handback]]), while PO, delegated SM (`master-full-delegate`, [[delegation-and-authority]]), or opt-in [[timed-waiting]] signs to open `## 5. Test` ([[independent-test]]). [RAW-04#1.2, RAW-08#1.1, RAW-08#1.4]
- `Gate (Test -> Close)` closes `## 5. Test` on independent evidence to enter Review, Retro, and closeout ([[sprint-close-and-retro]]), or orders rework. [RAW-04#1.2, RAW-06#1.1]

## Five Non-Linear IDEO Mode Gates

- In `<track>/scrum/ideo-<suffix>/IdeoBacklog.md` ([[ideo-discovery-and-prototypes]]), all five modes (`Empathize`, `Define`, `Ideate`, `Prototype`, `Test`) end with `Gate (<Mode> -> <Next mode or Close>)`, adding `Gate (Prototype -> <Next mode or Close>)` (was 4 mode gates with `4. Prototype <-> 5. Test` ungated until 2026-12-12); delegated SM or [[timed-waiting]] signs at parity while `Prototype` and `Test` iterate tightly on single variables. [RAW-05#1.2, RAW-08#1.1, RAW-12#1.3]

## Related nodes

- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — delegated SM authority
- [[supporter-relay]] (`roles/supporter-relay.md`) — verbatim PO Gate relay
- [[timed-waiting]] (`workflows/timed-waiting.md`) — 5-minute soft-gate fallback
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — pre-What spin-up
- [[increment-and-handback]] (`workflows/increment-and-handback.md`) — Ch 4 hard stop
- [[independent-test]] (`workflows/independent-test.md`) — Ch 5 verification
- [[five-roles]] (`roles/five-roles.md`) — `po-as-developer` signing
