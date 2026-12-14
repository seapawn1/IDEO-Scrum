---
name: ideo-discovery-and-prototypes
description: "Co-equal scrum/ideo-<suffix>/ discovery folders, Define dual POV+HMW framing, fresh-subagent Ideate, disposable prototypes, and zero-archive closeout."
aliases: ["open-ideo-log", "IdeoBacklog.md", "diverge-first", "fresh subagent ideation", "disposable prototypes", "IDEO zero-archive closeout", "keep-test-evidence", "prototype-not-increment"]
sources: [RAW-01#1.2, RAW-01#1.3, RAW-03#1.1, RAW-05#1.1, RAW-05#1.2, RAW-05#1.3, RAW-06#1.1, RAW-07#1.2, RAW-07#1.3, RAW-08#1.1, RAW-08#1.3, SGEP-2026.1, MiniGuide-2010, Bootleg-2018, S28, S30, S31, S35, S36, S37]
updated: "2026-12-12"
---

# IDEO Five-Mode Discovery, Disposable Prototypes, and Closeout

`ideo-kernel` is the five-mode toolbox (`Empathize`..`Test`) for open questions: clear paths skip ceremony, 1–2 methods stay inline, and multi-step runs use `scrum/ideo-<suffix>/`.

## Inline vs `scrum/ideo-<suffix>/` Incubation

- Pull `ideo-kernel` standalone (`Unpack`, `POV -> HMW`, 2–3 options into `Prototype <-> Test`, or one method): 42 `ideo-kernel` methods (38 *Bootleg* `CC BY-NC-SA 4.0` + 4 `MIT`, alongside 3 `sprint-kernel` `MIT` methods) with `Sprint Stage` (`Why`..`Test`/`—`, primary fit, not waterfall) auto-trigger even with `ideo-scrum-wiki` `off` ([[dual-host-architecture]]); match `Trigger`, read mode + full method file (state method, why, home mode), pairing SM+PO on `Empathize`/`Define`/`Test` and Dev on `Define`/`Ideate`/`Prototype`/`Test` ([[five-roles]]). [source: RAW-05 §1.1, RAW-07 §1.2, RAW-08 §1.3, MiniGuide-2010, Bootleg-2018, S28, S30, S31, S35, S37 | as-of: 2026-12-12]
- Triage in 3 tiers: skip ceremony on clear paths, log 1–2 methods inline in `ProductBacklog.md`/`SprintBacklog.md` (deleting temp prototypes at close), or open `scrum/ideo-<suffix>/IdeoBacklog.md` (`ideo-backlog-template.md`, own branch or sharing current/`main`) as a Sprint peer ([[scrum-workspace]], bare `For: ../ProductBacklog.md` or `For: ../sprint-NN-<suffix>/SprintBacklog.md`, never a Markdown link; unlanded folders may persist). [source: RAW-03 §1.1, RAW-05 §1.1, RAW-07 §1.3, S28, S30 | as-of: 2026-12-12]
- Set `Question:` upfront (revising on evidence, [[commitments-and-dod]]); hooks skip `IdeoBacklog.md` (no Ch 1 hook tables; 1–3 `Risk | Question` rows ok), keeping ASCII header keys (`Opened:`, `Question:`, `For:`, `Owner:`, `Now:`, `Waiting for PO:`) before `## ` for [[stateless-board]]. [source: RAW-01 §1.3, RAW-05 §1.1, RAW-07 §1.2, RAW-07 §1.3, S28, S30 | as-of: 2026-12-12]

## Dual `Define` Framing and Mode Gates

- Split `IdeoBacklog.md ## 2. Define` into `§2.1 Point of View` (`User | Need | Insight` + template 4-part POV slot; log deviations per [[terms-and-templates]]) and `§2.2 How Might We` (`# | How Might We`; `how-might-we-questions.md` is `Sprint Stage: —` outside `SprintBacklog.md`, [[team-and-refinement]], deriving HMW from `§2.1` POV rather than flow steps). [source: RAW-05 §1.2, MiniGuide-2010, Bootleg-2018, S36, S37 | as-of: 2026-12-12]
- Gate all five modes (`1. Empathize`, `2. Define`, `3. Ideate`, `4. Prototype`, `5. Test`) with explicit `Gate (<Mode> -> <Next mode or Close>)`, including `Gate (Prototype -> <Next mode or Close>)` ([[stage-gates]]) (was 4 mode gates with `4. Prototype <-> 5. Test` ungated until 2026-12-12, [source: RAW-08 §1.1 | as-of: 2026-12-12]), while `Prototype` and `Test` still iterate tightly on single variables. [source: RAW-05 §1.2, RAW-08 §1.1, Bootleg-2018, S36 | as-of: 2026-12-12]

## Discovery Practice and Zero-Archive Closeout

- In `Empathize`, capture `"last time..."` stories, workarounds, say-do gaps, and quotes before inventorying tools or architectures (human/AI actors, human PO value, [[departures]]), asking PO on blind spots and pulling `scope-the-challenge.md` on demand to probe surfaces before plumbing. [source: RAW-01 §1.2, RAW-05 §1.1, RAW-05 §1.3, SGEP-2026.1, Bootleg-2018, S31, S35 | as-of: 2026-12-12]
- Run `cross-domain-reference-scan.md` before sketching when precedents exist or ideas feel cliché — splitting 3–5 precedents into `Borrow`/`Leave behind` cards fed one per drafter (never replacing user empathy when pain is unknown, vs live `analogous-empathy.md`). [source: RAW-05 §1.1, RAW-05 §1.3, S31 | as-of: 2026-12-12]
- Diverge via `>= 2` methods (`diverge-first`): `independent-solution-sketches.md` runs 4 steps (constraints, skeleton, 3–4 variations, real-copy card) under 5 isolation rules in brief-only subagents (no fork, separate/no card, no shared digest, no copying code, log host-injected `CLAUDE.md`/commitments; no dot-voting), colliding concrete options naturally with PO taste (or picking 2–3 for `prototype-to-decide.md`) without inducing a vote (was a hard `"never vote"` ban until 2026-12-12). [source: RAW-05 §1.3, S31, S35 | as-of: 2026-12-12]
- Draw 10–15 static frames (`interaction-storyboard.md`: Frame 1 outside modal/command, real copy + transition, marking dead ends) before prototypes; keep prototypes strictly out of Increments (`disposable prototypes`) and log `keep-test-evidence` (actor, reactions, answers, vs [[independent-test]]). [source: RAW-05 §1.3, RAW-06 §1.1, MiniGuide-2010, Bootleg-2018, S28, S31, S35, S36 | as-of: 2026-12-12]
- Close `scrum/ideo-<suffix>/` once landed or abandoned: fold conclusions/AC/PBIs into `ProductBacklog.md`/`SprintBacklog.md` (zero IDEO `.md` archive), save standalone Retro lessons to project memory ([[sprint-close-and-retro]]), skip Git tags, and delete `scrum/ideo-<suffix>/`. [source: RAW-03 §1.1, RAW-05 §1.1, RAW-05 §1.3, S36 | as-of: 2026-12-12]

## Related nodes

- [[five-roles]] (`roles/five-roles.md`) — modes
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `ideo-*/`
- [[product-log]] (`artifacts/product-log.md`) — blank-page
- [[stage-gates]] (`workflows/stage-gates.md`) — Gates
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — `Ideate`
- [[stateless-board]] (`artifacts/stateless-board.md`) — `ideos`
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — Retro
