---
name: ideo-discovery-and-prototypes
description: "Co-equal scrum/ideo-<suffix>/ folders, dual POV+HMW Define, fresh-subagent Ideate, disposable prototypes, and zero-archive closeout."
aliases: ["open-ideo-log", "IdeoBacklog.md", "diverge-first", "fresh subagent ideation", "disposable prototypes", "IDEO zero-archive closeout", "keep-test-evidence", "prototype-not-increment"]
sources: [RAW-01#1.2, RAW-01#1.3, RAW-03#1.1, RAW-05#1.1, RAW-05#1.2, RAW-05#1.3, RAW-06#1.1, RAW-07#1.2, RAW-07#1.3, RAW-08#1.1, RAW-08#1.3, SGEP-2026.1, MiniGuide-2010, Bootleg-2018, S28, S30, S31, S35, S36]
updated: "2026-12-22"
---

# IDEO Five-Mode Discovery, Prototypes, and Closeout

`ideo-kernel` covers five modes (`Empathize`..`Test`) for open questions: skip clear paths, inline 1–2 methods, or open `scrum/ideo-<suffix>/`.

## Three-Tier Triage and Incubation

- Pull `ideo-kernel` standalone: 42 `ideo-kernel` (38 *Bootleg* `CC BY-NC-SA 4.0` + 4 MIT) + 3 `sprint-kernel` MIT methods with `Sprint Stage` (`Why..Test/—`, not waterfall) auto-trigger even with `ideo-scrum-wiki` `off` ([[dual-host-architecture]]); match `Trigger`, read mode + full method (state method, why, home mode), pairing SM+PO (`Empathize`/`Define`/`Test`) and Dev (`Define`/`Ideate`/`Prototype`/`Test`, [[five-roles]]). [RAW-05#1.1, RAW-07#1.2, RAW-08#1.3, MiniGuide-2010, Bootleg-2018, S28, S30, S31, S35]
- 3-tier triage: skip clear paths, inline 1–2 methods in `ProductBacklog.md`/`SprintBacklog.md` (delete temp prototypes at close), or open `scrum/ideo-<suffix>/IdeoBacklog.md` (`ideo-backlog-template.md`, own/current/`main` branch) as a Sprint peer ([[scrum-workspace]], bare `For: ../ProductBacklog.md` or `For: ../sprint-NN-<suffix>/SprintBacklog.md`, no Markdown link; unlanded persist). [RAW-03#1.1, RAW-05#1.1, RAW-07#1.3, S28, S30]
- Set `Question:` upfront (revise on evidence, [[commitments-and-dod]]); hooks skip `IdeoBacklog.md` (no Ch 1 tables; 1–3 `Risk | Question` optional); keep ASCII keys (`Opened:`, `Question:`, `For:`, `Owner:`, `Now:`, `Waiting for PO:`) before `## ` ([[stateless-board]]). [RAW-01#1.3, RAW-05#1.1, RAW-07#1.2, RAW-07#1.3, S28, S30]

## Dual `Define` and Five Mode Gates

- Split `## 2. Define` into `§2.1 Point of View` (`User | Need | Insight` + 4-part slot; log deviations, [[terms-and-templates]]) and `§2.2 How Might We` (`# | How Might We`; `how-might-we-questions.md` is `Sprint Stage: —` outside `SprintBacklog.md`, [[team-and-refinement]], from POV not flow steps). [RAW-05#1.2, RAW-08#1.3, MiniGuide-2010, Bootleg-2018, S36]
- Gate all 5 modes (`1. Empathize`..`5. Test`) via `Gate (<Mode> -> <Next mode or Close>)`, incl. `Prototype` ([[stage-gates]]; was 4 mode gates until 2026-12-12); `Prototype`/`Test` still iterate tightly on single variables. [RAW-05#1.2, RAW-08#1.1, Bootleg-2018]

## Discovery Practice and Closeout

- In `Empathize`, capture `"last time..."` stories, workarounds, say-do gaps, and quotes before tools/architecture (human+AI actors, human PO value, [[departures]]), ask PO on blind spots, and use `scope-the-challenge.md` (surfaces before plumbing). [RAW-01#1.2, RAW-05#1.1, RAW-05#1.3, SGEP-2026.1, Bootleg-2018, S31, S35]
- Run `cross-domain-reference-scan.md` when precedents exist or ideas feel cliché: 3–5 precedents into `Borrow`/`Leave behind` cards, one per drafter (never replaces empathy on unknown pain, vs live `analogous-empathy.md`). [RAW-05#1.1, RAW-05#1.3, S31]
- Diverge via `>= 2` methods (`diverge-first`): `independent-solution-sketches.md` runs 4 steps (constraints, skeleton, 3–4 variations, real-copy card) under 5 isolation rules in brief-only subagents (no fork, separate/no card, no digest, no code copy, log injected `CLAUDE.md`/commitments; no dot-voting), colliding with PO taste (or 2–3 for `prototype-to-decide.md`) without inducing a vote (was `"never vote"` until 2026-12-12). [RAW-05#1.3, S31, S35]
- Draw 10–15 frames (`interaction-storyboard.md`: Frame 1 outside modal/command, real copy/transitions, dead ends) before prototypes; keep `disposable prototypes` out of Increments and log `keep-test-evidence` (actor, reactions, answers; vs [[independent-test]]). [RAW-05#1.3, RAW-06#1.1, MiniGuide-2010, Bootleg-2018, S28, S31, S35, S36]
- Close `scrum/ideo-<suffix>/` when landed/abandoned: fold conclusions/AC/PBIs into `ProductBacklog.md`/`SprintBacklog.md` (0 IDEO `.md` archive), save Retro to memory ([[sprint-close-and-retro]]), skip Git tags, delete folder. [RAW-03#1.1, RAW-05#1.1, RAW-05#1.3]

## Related nodes

- [[five-roles]] (`roles/five-roles.md`) — modes
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `ideo-*/`
- [[product-log]] (`artifacts/product-log.md`) — blank-page
- [[stage-gates]] (`workflows/stage-gates.md`) — Gates
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — `Ideate`
- [[stateless-board]] (`artifacts/stateless-board.md`) — `ideos`
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — Retro
