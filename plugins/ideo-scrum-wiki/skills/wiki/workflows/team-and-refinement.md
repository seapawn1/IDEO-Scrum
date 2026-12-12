---
name: team-and-refinement
description: "Pre-What team and Git worktree spin-up by SM, optional 2.1 target-experience Map, and free-form 2.2 Scrum refinement."
aliases: ["sprint-what", "pre-What worktree setup", "free-form refinement", "acceptance-written-once", "sprint map", "AC What-How boundary", "Outcome Criteria in Refinement", "complexity-based PBI sizing"]
sources: [RAW-01#1.3, RAW-02#1.2, RAW-02#1.3, RAW-03#1.2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-05#1.2, RAW-06#1.1, RAW-07#1.3, RAW-08#1.3, RAW-08#1.5, SG2020, SGEP-2026.1, Bootleg-2018, S29, S30, S31, S32, S33, S34, S35, S36, S37]
updated: "2026-12-12"
---

# Pre-What Team Spin-Up, Map, and Free-Form Refinement

Before `## 2. What`, SM opens Developer sessions and worktrees for sizing and scope alignment, pairing optional `§2.1 Map` with free-form `§2.2 Refinement`.

## Pre-`What` Team and Worktree Setup

- After `Gate (Why -> What)` ([[stage-gates]]), SM stays on `main` (never `EnterWorktree`, which strands `use_worktree: false` children) and spawns `.claude/worktrees/` Devs (`use_worktree: true`, `sprint-NN-<suffix>`, [[sprint-setup-and-splitting]]); CLI/DSH Devs leave unrelated `main` edits untouched, use `--worktree`/`EnterWorktree` (never `git worktree add`), run `git merge --ff-only main` (native worktrees may cut from `origin/main`), and verify `cwd`/branch/`HEAD` (staying read-only on turn 1 if `change_directory` applies next turn). [source: RAW-02 §1.2, RAW-02 §1.3, RAW-04 §1.2, S31, S32, S33, S34, S35, S36 | as-of: 2026-12-12]
- Split `## 2. What`: PO sets scope, rank, and taste; Dev flags blind spots, owns `Size`, and checks AC verbally (brief pre-`What` Devs for `Size`/bounds, never a `"Refinement draft"` or `How`); SM writes ch 1, 2, 5, Gates while Dev writes 3–4. [source: RAW-02 §1.2, RAW-02 §1.3, RAW-04 §1.3, SG2020, S35, S36 | as-of: 2026-12-12]
- Keep `Why`/`What` (~40–60 lines) with PO+SM, never Dev-ghostwritten (was trialed as Mode 2 Dev-drafted `What` until 2026-12-10; two-hop briefs stiffen prose and trim risks); SM commits `Why + What` on the idle worktree (`main` clean, [[session-handoff]]) so Dev checks `What` against code and `git diff` flags drift. [source: RAW-02 §1.2, RAW-02 §1.3, RAW-04 §1.1, RAW-04 §1.3, S32, S33, S34 | as-of: 2026-12-12]
- On `po-as-developer` ([[five-roles]]) or 1–2 file solo SM Sprints ([[context-protection]]), skip Dev spin-up while keeping `§2.2` essentials (Forecast, AC, DoD/Test bars), settling taste in `How`/`Increment` ([[lightweight-how-and-build]]). [source: RAW-02 §1.2, RAW-02 §1.3, S35, S36 | as-of: 2026-12-12]

## Pure Target-Experience `§2.1 Map`

- Draw a 5–15 step `flowchart TD` in `§2.1 Map` (actors top, outcome bottom: sketch target flow first, tag affected steps `(PBI-xxx)` per `sprint-map.md`, and file unmapped steps as new `ProductBacklog.md` PBIs before closing `What`, [[product-log]]; vs `journey-map.md`, no call graphs, or omit) before `Gate (What -> How)`. [source: RAW-03 §1.2, RAW-04 §1.3, SGEP-2026.1, Bootleg-2018, S30, S35, S36, S37 | as-of: 2026-12-12]
- Keep `§2.1` pure Map with zero HMW (standing HMW echoed `§1.2` risks, while HMW launches `Ideate` from `POV`, not `Map` steps); `sprint-kernel`'s `methods/` holds only `end-state-goal.md`, `risk-questions.md`, `sprint-map.md` (`<= 50` LF lines, zero `CC BY-NC-SA`), leaving `how-might-we-questions.md`/`journey-map.md` in `ideo-kernel`/`IdeoBacklog.md §2.2` ([[ideo-discovery-and-prototypes]]). [source: RAW-04 §1.3, RAW-05 §1.2, RAW-08 §1.3, S30, S36, S37 | as-of: 2026-12-12]

## Free-Form `§2.2 Refinement`

- Organize `§2.2` freely with zero `POV`/`HMW` (blank in `sprint-backlog-template.md`, no mandatory table): list selected PBIs via a `PBI`-column table or `Selected PBIs: PBI-xxx` / `选中条目：` for [[stateless-board]], Dev `Size`, new AC (`acceptance-written-once`, never copying `ProductBacklog.md` AC, [[product-log]]), out-of-scope bounds, focal `§1.3` DoD ([[commitments-and-dod]]), and frozen `Test` bars ([[independent-test]]). [source: RAW-01 §1.3, RAW-03 §1.2, RAW-04 §1.2, RAW-04 §1.3, RAW-05 §1.2, RAW-06 §1.1, RAW-07 §1.3, SGEP-2026.1, S29, S30, S36 | as-of: 2026-12-12]
- Read `sprint-kernel`'s `scrum-event-sprint-planning.md` and `scrum-kernel`'s `scrum-artifact-product-backlog.md` (plus `ideo-kernel`'s `define.md` on demand, [[stage-gates]]) in full before drafting `## 2. What`; pair Outcome Criteria and dependencies with AC, settle PO scope before `Gate (What -> How)`, and never lock `How` architecture in `What`. [source: RAW-01 §1.3, RAW-04 §1.3, SGEP-2026.1, S35, S36 | as-of: 2026-12-12]
- Developers own `Size` (`S`/`M`/`L`) strictly by architectural coupling, blast radius, and verification complexity — never using session count as a Size unit (`complexity-based PBI sizing`, never a management quota; was trialed as session-band heuristics `S=1-2, M=3-5, L=>5` in Sprint 31 until 2026-12-12, [source: RAW-08 §1.5 | as-of: 2026-12-12]), keeping cohesive items whole or splitting empirically ([[sprint-setup-and-splitting]]). [source: RAW-03 §1.2, RAW-04 §1.1, RAW-04 §1.3, RAW-08 §1.5, SG2020, S31 | as-of: 2026-12-12]
- Stop `What` at checkable AC (citing pointers without pre-digesting for LLMs), checking facts first ([[product-log]]) and tabulating real PO tradeoffs (question, pros/cons, default) for one reply. [source: RAW-03 §1.2, RAW-04 §1.3, SGEP-2026.1, S32, S33, S34, S35 | as-of: 2026-12-12]

## Related nodes

- [[stage-gates]] (`workflows/stage-gates.md`) — `Why -> What`
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — branches
- [[context-protection]] (`roles/context-protection.md`) — SM window
- [[session-handoff]] (`workflows/session-handoff.md`) — writes
- [[product-log]] (`artifacts/product-log.md`) — PBIs
- [[stateless-board]] (`artifacts/stateless-board.md`) — `What` PBIs
- [[independent-test]] (`workflows/independent-test.md`) — `Test`
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — `POV`/`HMW`
