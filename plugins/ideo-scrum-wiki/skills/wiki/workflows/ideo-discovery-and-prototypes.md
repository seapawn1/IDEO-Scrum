---
name: ideo-discovery-and-prototypes
description: "Co-equal scrum/ideo-<suffix>/ folders, inline IdeoBacklog.md ### Proposal, dual POV+HMW Define, 5 mode Gates, prototypes, and prototype-retaining closeout."
aliases: ["open-ideo-log", "IdeoBacklog.md", "IdeoBacklog Proposal section", "diverge-first", "fresh subagent ideation", "disposable prototypes", "IDEO zero-archive closeout", "keep-test-evidence", "prototype-not-increment"]
sources: [RAW-01#1.2, RAW-01#1.3, RAW-02#1.4, RAW-03#1.1, RAW-04#1.3, RAW-05#1.1, RAW-05#1.2, RAW-05#1.3, RAW-06#1.1, RAW-07#1.2, RAW-07#1.3, RAW-08#1.1, RAW-08#1.3, RAW-11#1.1, RAW-11#1.3, RAW-12#1.3, SGEP-2026.1, MiniGuide-2010, Bootleg-2018, S28, S30, S31, S35, S36]
updated: "2026-12-24"
---

# IDEO Five-Mode Discovery, `### Proposal`, Prototypes, and Closeout

`ideo-kernel` covers five modes (`Empathize`..`Test`) for open questions: skip clear paths, inline 1–2 methods, or open `<track>/scrum/ideo-<suffix>/` (see [[ideate-brainstorm-chain]] for brainstorm-first `Ideate`).

## Three-Tier Triage and Inline `### Proposal` Structure

- Pull `ideo-kernel` standalone: 42 `ideo-kernel` (38 *Bootleg* `CC BY-NC-SA 4.0` + 4 MIT) + 3 `sprint-kernel` MIT methods (`Sprint Stage`: `Why..Test/—`, non-waterfall) auto-trigger even with `ideo-scrum-wiki` `off` ([[dual-host-architecture]]); match `Trigger`, read mode + full method (state method, why, home mode), pairing SM+PO (`Empathize`/`Define`/`Test`) and Dev (`Define`/`Ideate`/`Prototype`/`Test`, [[five-roles]]). [RAW-05#1.1, RAW-07#1.2, RAW-08#1.3, MiniGuide-2010, Bootleg-2018, S28, S30, S31, S35]
- 3-tier triage: skip clear paths, inline 1–2 methods in `ProductBacklog.md`/`SprintBacklog.md` (delete temp prototypes at Sprint close), or open `<track>/scrum/ideo-<suffix>/IdeoBacklog.md` (`scrum/...` on single-root/`.` track; initialized from `ideo-backlog-template.md` on `main`, the current branch, or an `ideo-<suffix>` branch) as a Sprint peer ([[scrum-workspace]], bare `For: ../ProductBacklog.md` or `For: ../sprint-NN-<suffix>/SprintBacklog.md`, no link; unlanded persist). [RAW-03#1.1, RAW-05#1.1, RAW-07#1.3, RAW-12#1.3, S28, S30]
- Set `Question:` upfront (revise on evidence, [[commitments-and-dod]]); hooks skip `IdeoBacklog.md` (no Ch 1 tables; 1–3 `Risk | Question` optional); keep ASCII keys (`Opened:`, `Question:`, `For:`, `Owner:`, `Now:`, `Waiting for PO:`) before `## ` ([[stateless-board]]). [RAW-01#1.3, RAW-05#1.1, RAW-07#1.2, RAW-07#1.3, S28, S30]
- In `IdeoBacklog.md`, keep concise brainstorm takeaways, option comparisons, and taste collision directly under `## 3. Ideate` (never dumping ~45 raw subagent ideas), put the settled proposal (or 2–3 `prototype-to-decide.md` candidates) in unnumbered `### Proposal` before `Gate (Ideate -> <Next mode or Close>)` (`### 方案`/`### 原型方案`; optional in `board_check`, [[terms-and-templates]], [[board-extraction]]), and keep `## 5. Test` evidence plus 5 mode Gates inline (`0 B` L0 coupling; was mandatory concise-only `IdeoBacklog.md` + `sketches/` offloading until 2026-12-24), treating sibling `prototype/` as co-equal while barring prototypes from Increments (`prototype-not-increment`). [RAW-05#1.1, RAW-05#1.2, RAW-05#1.3, RAW-07#1.2]

## Dual `Define` and Five Mode Gates

- Split `## 2. Define` into `§2.1 Point of View` (`User | Need | Insight` + 4-part slot; [[terms-and-templates]]) and `§2.2 How Might We` (`# | How Might We`; `how-might-we-questions.md` is `Sprint Stage: —` outside `SprintBacklog.md`, [[team-and-refinement]], from POV not steps). [RAW-05#1.2, RAW-08#1.3, MiniGuide-2010, Bootleg-2018, S36]
- Gate all 5 modes (`1. Empathize`..`5. Test`) via `Gate (<Mode> -> <Next mode or Close>)`, incl. `Prototype` ([[stage-gates]]; was 4 mode gates until 2026-12-12); `Prototype`/`Test` iterate on single variables. [RAW-05#1.2, RAW-08#1.1, Bootleg-2018]

## Discovery Practice, Prototypes, and Closeout

- In `Empathize`, capture `"last time..."` stories, workarounds, say-do gaps, and quotes before architecture (human+AI actors, human PO value, [[departures]]), ask PO on blind spots, and use `scope-the-challenge.md` (surfaces first). [RAW-01#1.2, RAW-05#1.1, RAW-05#1.3, SGEP-2026.1, Bootleg-2018, S31, S35]
- Diverge in `Ideate` (`diverge-first`, `fresh subagent ideation`) via [[ideate-brainstorm-chain]]: align PO taste externally, run pure-problem-frame subagents (`0` current-source copying) through the 3-lens staggered brainstorm-to-sketch chain, and converge without inducing a vote. [RAW-04#1.3, RAW-05#1.2, RAW-05#1.3, Bootleg-2018, S31, S35]
- Draw 10–15 frames (`interaction-storyboard.md`: Frame 1 outside modal/command, real copy/transitions, dead ends) before prototypes; keep `disposable prototypes` out of Increments and log `keep-test-evidence` (actor, reactions, answers; vs [[independent-test]]). [RAW-05#1.3, RAW-06#1.1, MiniGuide-2010, Bootleg-2018, S28, S31, S35, S36]
- Close `<track>/scrum/ideo-<suffix>/` via unified Review + Retro ([[sprint-close-and-retro]]): write outcomes to `<track>/scrum/` logs and `docs/`, delete closed `IdeoBacklog.md`, merged `ideo-<suffix>` branches, and applied/discarded items while **allowing unadopted/deferred unapplied `prototype/*` assets to remain in `ideo-<suffix>/`** until landed or retired (`0` archive `.md`, `0` ghost capsules, `0` cross-track edits), log Retro/dead-ends to memory, merge to `main` (no auto tag), and leave root `ScrumBoard.html` to [[supporter-relay]] or on-demand helpers. [RAW-02#1.4, RAW-03#1.1, RAW-05#1.1, RAW-05#1.3, RAW-11#1.1, RAW-11#1.3, RAW-12#1.3]

## Related nodes

- [[ideate-brainstorm-chain]] (`workflows/ideate-brainstorm-chain.md`) — `Ideate` chain
- [[five-roles]] (`roles/five-roles.md`) — modes
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `ideo-*/`
- [[product-log]] (`artifacts/product-log.md`) — blank-page
- [[stage-gates]] (`workflows/stage-gates.md`) — Gates
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — `How`
- [[stateless-board]] (`artifacts/stateless-board.md`) — `ideos`
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — Retro
