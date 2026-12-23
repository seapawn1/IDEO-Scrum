---
name: sprint-setup-and-splitting
description: "1-to-1 Sprint-to-branch binding, compact Sprints, goal cadence without deadlines, and empirical Sprint splitting."
aliases: ["sprint-splitting", "no-end-date", "small Sprint", "branch-sprint binding", "staggered parallel Sprints", "pre-Sprint origin check", "single-Sprint hook constraint", "compaction-safe Sprint split", "mid-Sprint goal pivot"]
sources: [RAW-01#1.2, RAW-01#1.3, RAW-02#1.2, RAW-03#1.1, RAW-03#1.2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-05#1.1, RAW-07#1.1, RAW-07#1.2, RAW-11#1.1, RAW-11#1.2, RAW-12#1.3, SG2020, S28, S29, S30, S31, S35, S36, S37]
updated: "2026-12-24"
---

# Sprint Setup, Branch Binding, and Splitting Rules

Each Sprint binds 1-to-1 to a Git branch and `<track>/scrum/sprint-NN-<suffix>/SprintBacklog.md` (`scrum/...` on single-root/`.` track) with no calendar deadline; split across Sprints only for live trial dependencies or audit clarity.

## 1-to-1 Branch Binding and Compact Sprints

- Pair each Sprint (sole delivery track pulling [[ideo-discovery-and-prototypes]] on demand) with branch `sprint-NN-<suffix>` and `<track>/scrum/sprint-NN-<suffix>/SprintBacklog.md` (`scrum/...` on single-root/`.` track; `sprint-backlog-template.md`): increment `NN = max + 1` independently per track across that track's Git commit history (`git log --all --name-only --format= -- "<track>/scrum"` for `<track>/scrum/sprint-<NN>-*/`), active branches touching `"<track>/scrum"`, and retained `sprint-*` tags belonging to that track (on non-root sub-tracks, include the sub-product short name in `<suffix>` such as `sprint-01-sensor-ble` to prevent repo-wide branch/tag collisions), keep one folder/branch ([[scrum-workspace]]), and limit `## 1. Why` to `§1.1–§1.2` (no MVP list/`Map`). [RAW-03#1.1, RAW-04#1.1, RAW-04#1.2, RAW-05#1.1, RAW-11#1.2, RAW-12#1.3, S28]
- Hooks inject `Sprint Goal` and `§1.2` risks only with one active `<track>/scrum/sprint-*/` folder in the active product track (`single-Sprint hook constraint`, [[commitments-and-dod]]), so isolate parallel Sprints of the same product in worktrees. [RAW-01#1.3, RAW-04#1.1, RAW-07#1.2, RAW-12#1.3]
- Run 30-minute to single-session work as compact Sprints (`small Sprint`, 1–2 lines/chapter), passing [[stage-gates]], deleting the folder at Review, and merging to `main` with no automatic tag by default (was archiving to `scrum/sprint/` until 2026-12-14; was automatic `sprint-*` tag until 2026-12-22; [[sprint-close-and-retro]]). [RAW-04#1.1, RAW-11#1.1]
- Before opening a Sprint (`pre-Sprint origin check`), trace older PBIs to check if current features satisfy PO intent ([[product-log]]), removing satisfied/rejected items from `## 3` on `main` with commit rationale and a dead-end memory note, and surface upstream dependencies before cutting the worktree. [RAW-03#1.2, RAW-04#1.1, RAW-11#1.2, S30]

## Dialogue Cadence Without Calendar Deadlines

- Set no calendar deadline (`no-end-date`): AI advances in turns, closing when `Sprint Goal` is met or canceling via PO/delegated SM if obsolete — an operating note, not a departure ([[departures]]). [RAW-04#1.1, RAW-07#1.1, SG2020]
- Never rewrite `§1.1 Sprint Goal` mid-Sprint for follow-on phases (`mid-Sprint goal pivot`, `compaction-safe Sprint split`, [[commitments-and-dod]]): mega-Sprints compact nuance, so merge first without polishing soon-replaced text (hold release, flush rationale/rejected options to `raws/` or logs, note key transcripts on next PBI, [[session-handoff]]) or cancel keeping reusable commits for a unified Sprint. [RAW-01#1.2, RAW-01#1.3, RAW-04#1.1, RAW-04#1.3, SG2020, S36]

## Empirical Sprint Splitting vs Parallel Streams

- Never split around two-week fatigue (`sprint-splitting`); split sequentially only when (1) earlier work must merge/upgrade first for live trial runs, (2) combined `## 5. Test` blast radius is too tangled, or (3) running together causes stream collisions. [RAW-04#1.1]
- Without live-upgrade dependencies, keep one Sprint with Developers in parallel worktrees or serial `Wave 1 -> checkpoint -> fresh Wave 2` workers ([[team-and-refinement]], [[context-protection]]). [RAW-04#1.1, S36]
- Bundle coupled S/M PBIs into one Sprint against collisions while separating unrelated domains; if `What`/`How` sizing proves heavy, return excess PBIs to `ProductBacklog.md` before `Gate (How -> Increment)` ([[stage-gates]]). [RAW-04#1.1, RAW-04#1.2, S29]
- On concurrent Sprints, split "revising core or conventions" vs "adding capabilities" and lock shared files plus merge order upfront, carving orthogonal core cleanup into a single-PBI `Size: S` worktree merging to `main` first; if PO shapes an overlapping next Sprint mid-run, align `## 1. Why` in chat at `0 B` diff and cut its worktree after `main` merges ([[team-and-refinement]]). [RAW-02#1.2, RAW-04#1.1, S35, S36, S37]
- On `staggered parallel Sprints`, run zero-overlap legs first and shared-file legs strictly after upstream merges to `main` and downstream merges `refs/heads/main`, re-locating targets by ID/heading and reconciling upstream counts. [RAW-04#1.1, S30, S31, S36, S37]
- Commit mid-Sprint `<track>/scrum/ProductBacklog.md` edits on `main`, then fast-forward idle sibling worktrees. [RAW-02#1.2, RAW-03#1.2, RAW-04#1.1, RAW-12#1.3, S30, S36]

## Related nodes

- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `scrum/` layout
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — worktrees
- [[stage-gates]] (`workflows/stage-gates.md`) — Sprint Gates
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — closeout & tags
