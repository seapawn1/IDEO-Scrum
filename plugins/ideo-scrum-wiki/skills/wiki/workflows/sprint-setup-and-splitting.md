---
name: sprint-setup-and-splitting
description: "1-to-1 Sprint-to-branch binding, compact small Sprints, goal-driven cadence with no calendar deadline, and verification-based Sprint splitting."
aliases: ["sprint-splitting", "no-end-date", "small Sprint", "branch-sprint binding", "staggered parallel Sprints", "pre-Sprint origin check", "single-Sprint hook constraint", "compaction-safe Sprint split", "mid-Sprint goal pivot"]
sources: [RAW-01#1.2, RAW-01#1.3, RAW-02#1.2, RAW-03#1.1, RAW-03#1.2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-05#1.1, RAW-07#1.1, RAW-07#1.2, RAW-10#1.2, RAW-11#1.1, RAW-11#1.2, SG2020, S28, S29, S30, S31, S35, S36, S37]
updated: "2026-12-14"
---

# Sprint Setup, Branch Binding, and Splitting Rules

Each active Sprint binds 1-to-1 to a matching Git branch and `scrum/sprint-NN-<suffix>/SprintBacklog.md` with no calendar deadline. Even 30-minute changes run as compact Sprints, splitting across Sprints only for live trial-run dependencies or audit clarity — never two-week habit.

## 1-to-1 Branch Binding and Compact Small Sprints (`branch-sprint binding`)

- Pair each Sprint — sole delivery track pulling [[ideo-discovery-and-prototypes]] on demand — with branch `sprint-NN-<suffix>` and `scrum/sprint-NN-<suffix>/SprintBacklog.md` (`sprint-backlog-template.md`), picking `NN` as `max + 1` across `git tag -l 'sprint-*'` and active branches, keeping one Sprint folder/branch ([[scrum-workspace]]), and limiting `## 1. Why` to `§1.1` and `§1.2` (no MVP list/`Map`). [source: RAW-03 §1.1, RAW-04 §1.1, RAW-04 §1.2, RAW-05 §1.1, RAW-11 §1.2, S28, S36 | as-of: 2026-12-14]
- Hooks inject `Sprint Goal` and `§1.2` risks only with one active `scrum/sprint-*/` folder (`single-Sprint hook constraint`, [[commitments-and-dod]]), so isolate parallel Sprints in worktrees. [source: RAW-01 §1.3, RAW-04 §1.1, RAW-07 §1.2, S36, S37 | as-of: 2026-12-12]
- Run 30-minute to single-session tasks as compact Sprints (`small Sprint`, 1–2 lines per chapter), passing [[stage-gates]], deleting the active folder at Review, and retaining its `sprint-*` tag (was archiving to `scrum/sprint/` until 2026-12-14; [[sprint-close-and-retro]]). [source: RAW-04 §1.1, RAW-11 §1.1 | as-of: 2026-12-14]
- Before opening a Sprint (`pre-Sprint origin check`), trace an older PBI's origin to check if current features satisfy PO intent (`facts-then-questions`, [[product-log]] — removing satisfied/rejected items from `§3.1` on `main` with commit rationale and a memory note for dead ends; was closing to `scrum/sprint/README.md` §2 until 2026-12-14) and surface upstream dependencies before cutting the worktree. [source: RAW-03 §1.2, RAW-04 §1.1, RAW-10 §1.2, RAW-11 §1.2, S30 | as-of: 2026-12-14]

## Dialogue Cadence Without Calendar Deadlines (`no-end-date`)

- Set no calendar deadline in `SprintBacklog.md` (`no-end-date`): AI advances in turns rather than days, closing when `Sprint Goal` is met or canceling via PO (or delegated SM) if obsolete (an AI-session operating note, not a departure, [[departures]]). [source: RAW-04 §1.1, RAW-07 §1.1, SG2020 | as-of: 2026-12-12]
- Never rewrite an active `§1.1 Sprint Goal` mid-Sprint to absorb follow-on phases (`mid-Sprint goal pivot`, `compaction-safe Sprint split`, [[commitments-and-dod]]): mega-Sprints compact away early nuance anyway, so merge first without polishing soon-replaced transitional text (holding release, flushing rationale/rejected options to `raws/` or logs, and noting key transcripts on the next PBI, [[session-handoff]]) or cancel (keeping reusable commits) to open a unified Sprint. [source: RAW-01 §1.2, RAW-01 §1.3, RAW-04 §1.1, RAW-04 §1.3, SG2020, S36 | as-of: 2026-12-12]

## Empirical Sprint Splitting vs Parallel Streams (`sprint-splitting`)

- Never split Sprints around two-week fatigue (`sprint-splitting`); split sequentially only when (1) earlier work must merge/upgrade first for live trial runs, (2) combined `## 5. Test` blast radius is too tangled, or (3) running together causes stream collisions. [source: RAW-04 §1.1, S36 | as-of: 2026-12-12]
- Without live-upgrade dependencies, keep one Sprint and run Devs in parallel worktrees (or serial `Wave 1 -> checkpoint -> fresh Wave 2` workers, [[team-and-refinement]], [[context-protection]]). [source: RAW-04 §1.1, S36 | as-of: 2026-12-12]
- Bundle coupled small/medium PBIs into one Sprint against collisions while separating unrelated domains; if `What`/`How` sizing proves heavy, return excess PBIs to `ProductBacklog.md` before `Gate (How -> Increment)` ([[stage-gates]]). [source: RAW-04 §1.1, RAW-04 §1.2, S29 | as-of: 2026-12-12]
- On concurrent Sprints, split "revising conventions or core" vs "adding capabilities" and lock shared files plus merge order upfront (carving newly surfaced orthogonal core cleanup into a single-PBI `Size: S` worktree that merges to `main` first); if PO shapes an overlapping next Sprint mid-run, align `## 1. Why` in chat at zero disk diff and cut its worktree after `main` merges ([[team-and-refinement]]). [source: RAW-02 §1.2, RAW-04 §1.1, S35, S36, S37 | as-of: 2026-12-12]
- On `staggered parallel Sprints`, run zero-overlap legs first and shared-file legs strictly after the upstream Sprint merges to `main` and the downstream worktree merges `refs/heads/main` (re-locating targets by ID/heading and reconciling upstream counts). [source: RAW-04 §1.1, S30, S31, S36, S37 | as-of: 2026-12-12]
- Commit mid-Sprint `scrum/ProductBacklog.md` additions or reprioritizations on primary `main`, then fast-forward idle sibling worktrees. [source: RAW-02 §1.2, RAW-03 §1.2, RAW-04 §1.1, S30, S36 | as-of: 2026-12-12]

## Related nodes

- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `scrum/` folders
- [[product-log]] (`artifacts/product-log.md`) — origin checks
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — pre-What worktrees
- [[stage-gates]] (`workflows/stage-gates.md`) — Sprint Gates
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — closeout & tags
- [[departures]] (`architecture/departures.md`) — `no-end-date`
