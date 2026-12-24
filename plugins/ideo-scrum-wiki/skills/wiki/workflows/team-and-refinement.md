---
name: team-and-refinement
description: "Pre-What team/worktree spin-up by SM, optional §2.1 target Map, and free-form §2.2 Scrum refinement."
aliases: ["sprint-what", "pre-What worktree setup", "free-form refinement", "acceptance-written-once", "sprint map", "AC What-How boundary", "Outcome Criteria in Refinement", "complexity-based PBI sizing"]
sources: [RAW-01#1.3, RAW-02#1.2, RAW-02#1.3, RAW-03#1.2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-05#1.2, RAW-06#1.1, RAW-07#1.3, RAW-08#1.3, RAW-08#1.5, RAW-12#1.2, SG2020, SGEP-2026.1, Bootleg-2018, S29, S30, S31, S32, S33, S34, S35, S36, S37]
updated: "2026-12-24"
---

# Pre-What Team Spin-Up, Map, and Free-Form Refinement

Before `## 2. What`, SM opens Developer sessions and worktrees for sizing and alignment, pairing optional `§2.1 Map` with free-form `§2.2 Refinement`.

## Pre-`What` Team and Worktree Setup

- After `Gate (Why -> What)` ([[stage-gates]]), SM stays on `main` (never `EnterWorktree`, which strands `use_worktree: false` children) and spawns `.claude/worktrees/` Devs (`use_worktree: true`, `sprint-NN-<suffix>`, [[sprint-setup-and-splitting]]; in multi-track Claude Code repos, include `Active Scrum track: <locked_track>` in `start_session` so Devs lock `<locked_track>` via `Skill(args="<locked_track>")` from worktree root without `cd`, [[context-protection]]). [RAW-02#1.2, RAW-02#1.3, RAW-04#1.2, RAW-12#1.2, S31, S32, S35, S36]
- CLI/DSH Devs leave unrelated `main` edits untouched, use `--worktree`/`EnterWorktree` (never `git worktree add`), run `git merge --ff-only main` (native worktrees may cut from `origin/main`), and verify `cwd`/branch/`HEAD` (read-only turn 1 if `change_directory` applies next turn). [RAW-02#1.3, RAW-04#1.2, S32, S33, S34, S35, S36]
- Split `## 2. What`: PO sets scope, rank, and taste; Devs flag blind spots, own `Size`, and check AC verbally (brief pre-`What` Devs for `Size`/bounds, never a `"Refinement draft"` or `How`); SM writes Chapters 1, 2, 5, and Gates while Devs write Chapters 3–4. [RAW-02#1.2, RAW-02#1.3, RAW-04#1.3, SG2020, S35, S36]
- Keep `Why`/`What` (~40–60 lines) with PO and SM, never Dev-ghostwritten (two-hop briefs stiffen prose and trim risks); SM commits `Why + What` on the idle worktree (`main` clean, [[session-handoff]]) so Devs check `What` against code and `git diff` flags drift. [RAW-02#1.2, RAW-02#1.3, RAW-04#1.1, RAW-04#1.3, S32, S33, S34]
- On `po-as-developer` ([[five-roles]]) or 1–2 file solo SM Sprints ([[context-protection]]), skip Dev spin-up while keeping `§2.2` essentials (Forecast, AC, DoD/Test bars) and settling taste in `How`/`Increment` ([[lightweight-how-and-build]]). [RAW-02#1.2, RAW-02#1.3, S35, S36]

## Pure Target-Experience `§2.1 Map`

- Draw a 5–15 step `flowchart TD` in `§2.1 Map` before `Gate (What -> How)` (or omit): actors top, outcome bottom, sketch target flow first, tag affected steps `(PBI-xxx)` per `sprint-map.md`, file unmapped steps as new `ProductBacklog.md` PBIs before closing `What` ([[product-log]]), with no call graphs or `journey-map.md`. [RAW-03#1.2, RAW-04#1.3, SGEP-2026.1, Bootleg-2018, S30, S35, S36, S37]
- Keep `§2.1` pure Map with zero HMW (standing HMW echoed `§1.2` risks; HMW launches `Ideate` from `POV`); `sprint-kernel/methods/` holds only `end-state-goal.md`, `risk-questions.md`, and `sprint-map.md` (`<= 50` LF lines, zero `CC BY-NC-SA`, [[terms-and-templates]]), leaving `how-might-we-questions.md` and `journey-map.md` in `ideo-kernel` / `IdeoBacklog.md §2.2` ([[ideo-discovery-and-prototypes]]). [RAW-04#1.3, RAW-05#1.2, RAW-08#1.3, S36]

## Free-Form `§2.2 Refinement`

- Organize `§2.2` freely with zero `POV`/`HMW` (blank in `sprint-backlog-template.md`, no mandatory table): list selected PBIs via a `PBI`-column table or `Selected PBIs: PBI-xxx` / `选中条目：` ([[stateless-board]]), Dev `Size`, new AC (`acceptance-written-once`, never copying `ProductBacklog.md` AC, [[product-log]]), out-of-scope bounds, focal `§1.3` DoD ([[commitments-and-dod]]), and frozen `Test` bars ([[independent-test]]). [RAW-01#1.3, RAW-03#1.2, RAW-04#1.2, RAW-04#1.3, RAW-05#1.2, RAW-06#1.1, RAW-07#1.3, SGEP-2026.1, S29, S30, S36]
- Read `scrum-event-sprint-planning.md`, `scrum-artifact-product-backlog.md`, and on-demand `define.md` in full before drafting `## 2. What` ([[stage-gates]]); pair Outcome Criteria and dependencies with AC, settle PO scope before `Gate (What -> How)`, and never lock `How` architecture in `What`. [RAW-01#1.3, RAW-04#1.3, SGEP-2026.1, S35, S36]
- Developers own `Size` (`S`/`M`/`L`) strictly by architectural coupling, blast radius, and verification complexity — never session count (`complexity-based PBI sizing`, never a quota; was `S=1-2, M=3-5, L=>5` until 2026-12-12) — keeping cohesive items whole or splitting empirically ([[sprint-setup-and-splitting]]). [RAW-03#1.2, RAW-04#1.1, RAW-04#1.3, RAW-08#1.5, SG2020]
- Stop `What` at checkable AC (pointers without pre-digesting for LLMs), checking facts first ([[product-log]]) and tabulating PO tradeoffs (question, pros/cons, default) for one reply. [RAW-03#1.2, RAW-04#1.3, SGEP-2026.1, S32, S33, S34, S35]

## Related nodes

- [[stage-gates]] (`workflows/stage-gates.md`) — `Why -> What` Gate
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — branches & splitting
- [[product-log]] (`artifacts/product-log.md`) — PBIs & AC
- [[independent-test]] (`workflows/independent-test.md`) — frozen `Test` bars
