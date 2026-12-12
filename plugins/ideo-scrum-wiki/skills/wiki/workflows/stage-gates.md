---
name: stage-gates
description: "Five explicit Sprint Gates, five IDEO mode Gates, Goal reread checks, inline git boundaries, and the gated Increment-to-Test duty handoff."
aliases: ["Gate", "read-the-goal", "git scope at gate", "stage transition permission", "canonical event full read", "gate scope upgrade", "planning-only zero source diff", "role-neutral gate format"]
sources: [RAW-01#1.2, RAW-01#1.3, RAW-02#1.3, RAW-02#1.4, RAW-04#1.2, RAW-05#1.2, RAW-06#1.1, RAW-07#1.1, RAW-08#1.1, RAW-08#1.4, RAW-08#2, SGEP-2026.1, S30, S31, S34, S35, S36, S37]
updated: "2026-12-12"
---

# Stage Gates and Duty Handoffs

Explicit `Gate` lines give the human Product Owner clear pacing checkpoints without stripping Developer technical autonomy: approving a chapter's draft never crosses into the next stage unless granted by the PO, a delegated SM, or opt-in 5-minute timed waiting.

```mermaid
flowchart TD
    WHY["1. Why: Sprint Goal & Risks"] --> G1{"Gate (Why -> What)"}
    G1 -- "SM spins up team & worktrees" --> WHAT["2. What: optional Map + Refinement"]
    WHAT --> G2{"Gate (What -> How)"}
    G2 --> HOW["3. How: lightweight emergent plan"]
    HOW --> G3{"Gate (How -> Increment)<br/>locks inline git scope"}
    G3 --> INC["4. Increment: build, ch 4 notes & Dev hard stop"]
    INC --> G4{"Gate (Increment -> Test)<br/>PO / delegated SM / timed-waiting"}
    G4 --> TEST["5. Test: independent verification"]
    TEST --> G5{"Gate (Test -> Close)"}
    G5 --> CLOSE["Closeout: Review, Retro & close commit"]
```

## Signing Authority and Goal Reread (`read-the-goal`)

- Pause at each `Gate` (`Waiting for PO`) until entry is granted (draft approval never crosses a Gate; peer notices trigger SM disk review, never un-delegated Gate/merge/release without direct PO or dated verbatim `PO (via Supporter)` relay, [[supporter-relay]]); keep `Gate` lines role-neutral (`role-neutral gate format`), as delegated SM signs at full parity ([[delegation-and-authority]]) and [[timed-waiting]] advances on a 5-min default. [source: RAW-01 §1.2, RAW-02 §1.4, RAW-04 §1.2, RAW-07 §1.1, S35, S36 | as-of: 2026-12-12]
- Before signing any Sprint `Gate` (`read-the-goal`), reread the verbatim `Sprint Goal` commitment table in `SprintBacklog.md §1.1` ([[commitments-and-dod]]) without copying `§1.1` onto Gate lines; rolling back expires downstream permissions. [source: RAW-04 §1.2, S35 | as-of: 2026-12-12]
- Before entering or advancing a Sprint stage or Scrum event (`canonical event full read`), read the full event source in `sprint-kernel`'s `events/` and artifact source in `scrum-kernel`'s `references/` — never just a `SKILL.md` table ([[commitments-and-dod]]). [source: RAW-01 §1.3, SGEP-2026.1, S35 | as-of: 2026-12-12]

## The Five Explicit Sprint Gates

- `Gate (Why -> What)` closes `## 1. Why` on an observable `§1.1 Sprint Goal` and 2–5 checkable `§1.2 Risk & Fear Questions`; right after it, SM opens team sessions and worktrees ([[team-and-refinement]]). [source: RAW-04 §1.2 | as-of: 2026-12-12]
- `Gate (What -> How)` closes `## 2. What` once scope is clear and `Test` methods plus pass bars are frozen in `§2.2` ([[independent-test]]). [source: RAW-04 §1.2, RAW-06 §1.1 | as-of: 2026-12-12]
- Through `## 3. How` (`planning-only zero source diff`), `SprintBacklog.md` is the sole edited file: source, tests, configs, and `scrum/ProductBacklog.md` ([[product-log]]) stay at `0 B` diff with zero product commits, version bumps, `merge`, `tag`, or `push` until `Gate (How -> Increment)` is signed. [source: RAW-04 §1.2, S30, S31, S34, S37 | as-of: 2026-12-12]
- `Gate (How -> Increment)` closes `## 3. How` (was non-delegable `Go-ahead:` until 2026-12-12; under `po-as-developer`, [[five-roles]], PO may grant in-window and sync SM) and locks inline Git/action bounds plus parallel exclusions; on mid-Sprint expansions (`gate scope upgrade`), keep the original Gate verbatim and append a dated upgrade line. [source: RAW-02 §1.3, RAW-04 §1.2, S31, S36 | as-of: 2026-12-12]
- `Gate (Increment -> Test)` closes `## 4. Increment` (was 4 gates with no gate before Test until 2026-12-12, [source: RAW-08 §1.1 | as-of: 2026-12-12]): Developers stop hard before this Gate leaving it pending and `## 5. Test` blank ([[lightweight-how-and-build]]); PO, delegated SM (`master-full-delegate`, [[delegation-and-authority]]), or opt-in 5-min [[timed-waiting]] signs it at full parity with zero friction loss to open `## 5. Test` ([[independent-test]]). [source: RAW-04 §1.2, RAW-08 §1.1, RAW-08 §1.4 | as-of: 2026-12-12]
- `Gate (Test -> Close)` closes `## 5. Test` on independent evidence to enter Review, Retro, and the closing commit ([[sprint-close-and-retro]]), or orders rework. [source: RAW-04 §1.2, RAW-06 §1.1 | as-of: 2026-12-12]

## Five Non-Linear IDEO Mode Gates

- In `scrum/ideo-<suffix>/IdeoBacklog.md` ([[ideo-discovery-and-prototypes]]), all five modes (`1. Empathize`, `2. Define`, `3. Ideate`, `4. Prototype`, `5. Test`) end with `Gate (<Mode> -> <Next mode or Close>)`, adding `Gate (Prototype -> <Next mode or Close>)` (was 4 mode gates with `4. Prototype <-> 5. Test` ungated until 2026-12-12, [source: RAW-08 §1.1 | as-of: 2026-12-12]); delegated SM (`master-full-delegate`) or opt-in 5-min [[timed-waiting]] signs it at full parity with zero friction loss while `Prototype` and `Test` still iterate tightly on single variables. [source: RAW-05 §1.2, RAW-08 §1.1 | as-of: 2026-12-12]

## Related nodes

- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — delegated SM Gate authority
- [[supporter-relay]] (`roles/supporter-relay.md`) — verbatim PO Gate relay
- [[timed-waiting]] (`workflows/timed-waiting.md`) — 5-minute soft-gate fallback
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — pre-What team spin-up
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — chapter 4 hard stop
- [[independent-test]] (`workflows/independent-test.md`) — chapter 5 verification
- [[five-roles]] (`roles/five-roles.md`) — in-window `po-as-developer` Gate signing
