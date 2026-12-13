---
name: scrum-workspace
description: "Minimalist repository scrum/ folder layout, active Sprint and IDEO peer directories, permanent scrum/sprint/ archive + README.md index, and docs/ boundary."
aliases: ["scrum-layout", "sprint-folder", "scrum/sprint/", "repository docs boundary", "archive hook isolation"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-03#1.1, RAW-04#1.1, RAW-05#1.1, RAW-05#1.3, RAW-06#1.2, RAW-06#2.1, RAW-07#1.2, RAW-07#1.3, RAW-10#1.1, RAW-10#1.2, RAW-10#1.3, S29, S36]
updated: "2026-12-13"
---

# Scrum Workspace and Directory Topology

A project adopting IDEO-Scrum keeps one uncluttered `scrum/` folder holding only live logs, the stateless board, and one permanent Sprint archive subdirectory (`scrum/sprint/`, including its sole archive index `README.md`). Large lasting reference documents belong in repository-root `docs/`, and reusable Retrospective lessons belong in project memory rather than inside `scrum/`.

```mermaid
flowchart TD
    ROOT["{repo-root}/"] --> DOCS["docs/ (lasting project & architecture reference docs)"]
    ROOT --> SCRUM["scrum/ (clean operational log workspace)"]
    SCRUM --> PB["ProductBacklog.md (standing product ledger & sole PBI status truth)"]
    SCRUM --> SB["ScrumBoard.html (stateless derived one-page overview)"]
    SCRUM --> ARCH["sprint/ (sole permanent archive: README.md index + sprint-NN-{suffix}.md)"]
    SCRUM --> ACT_S["sprint-NN-{suffix}/SprintBacklog.md (1:1 active Git branch Sprint)"]
    SCRUM --> ACT_I["ideo-{suffix}/IdeoBacklog.md (co-equal discovery folder; deleted on closeout)"]
```

## Standing Files and Permanent Sprint Archive

- Keep two standing files at the root of `scrum/`: Git-tracked `scrum/ProductBacklog.md` ([[product-log]], the project's single living product ledger) and gitignored `scrum/ScrumBoard.html` ([[stateless-board]], omitted from `.worktreeinclude` and regenerated mechanically without force-staging into Git); if an existing repository already establishes its own artifact paths, respect those paths. [source: RAW-03 §1.1, RAW-07 §1.3, S29 | as-of: 2026-12-12]
- Store compressed closed Sprint logs in `scrum/sprint/sprint-NN-<suffix>.md` alongside the sole two-section archive index `scrum/sprint/README.md` (`## 1` Archived Sprints linking `[sprint-NN-<suffix>.md](sprint-NN-<suffix>.md)` + `## 2` Non-Sprint Closed & Triaged) — holding zero prototypes while active scanners ignore legacy `scrum/documents/` paths (was nested under `scrum/documents/` with local `feedback/` until 2026-12-12; was inline ProductBacklog.md §3.2 until 2026-12-13, [source: RAW-10 §1.2 | as-of: 2026-12-13]). [source: RAW-03 §1.1, RAW-05 §1.3, RAW-06 §1.2, RAW-07 §1.3, RAW-10 §1.2, S36 | as-of: 2026-12-13]
- Naming the archive directory `scrum/sprint/` (unhyphenated) while active Sprint discovery matches `scrum/sprint-*/SprintBacklog.md` guarantees structural archive isolation (`archive hook isolation`): `commitments.sh` and `dsh/commitments.js` ignore all of `scrum/sprint/` (including `README.md`) so archived commitments/risks never leak, while `ScrumBoard.html` reads only `scrum/sprint/README.md` for archived group counts and skips `README.md` when listing Sprint archives ([[commitments-and-dod]], [[stateless-board]], [[board-extraction]]). [source: RAW-01 §1.3, RAW-03 §1.1, RAW-06 §1.2, RAW-07 §1.3, RAW-10 §1.2, RAW-10 §1.3, S36 | as-of: 2026-12-13]

## Active Sprint vs Co-Equal IDEO Folders

- Bind each active Sprint folder `scrum/sprint-NN-<suffix>/SprintBacklog.md` (`sprint-folder`) 1-to-1 to its matching Git branch (`sprint-NN-<suffix>`), keeping at most one active Sprint folder per branch and deleting the active folder once Sprint Review compresses it into `scrum/sprint/sprint-NN-<suffix>.md` ([[sprint-setup-and-splitting]], [[sprint-close-and-retro]]). [source: RAW-03 §1.1, RAW-04 §1.1, RAW-06 §1.2 | as-of: 2026-12-12]
- Place multi-method or multi-session discovery runs at `scrum/ideo-<suffix>/IdeoBacklog.md` as top-level peers of Sprint folders; multiple `ideo-<suffix>/` directories may remain for as long as prototypes stay unlanded, and upon closeout they run Review and Retro memory actions and are deleted completely with zero archived IDEO `.md` files or Git tags left behind ([[ideo-discovery-and-prototypes]]). [source: RAW-03 §1.1, RAW-05 §1.1, RAW-05 §1.3, S36 | as-of: 2026-12-12]

## Boundaries Against Workspace Clutter

- Put large lasting reference, research, or specification documents in repository-root `docs/` and link them from the relevant PBI's `Refinement` field rather than storing reference prose inside `scrum/`. [source: RAW-03 §1.1, RAW-10 §1.1, S36 | as-of: 2026-12-13]
- Keep repository-root `raws/` (when maintaining a Knowledge Wiki raw provenance corpus) separated from both `scrum/` and public user-facing `docs/`, and exclude `raws/` from distributed plugin bundles ([[dual-host-architecture]]). [source: RAW-01 §1.1, RAW-07 §1.2, S36 | as-of: 2026-12-12]
- Record cross-Sprint reusable Retrospective lessons exclusively as standalone entries in host project memory, never inside `scrum/` and never in `CLAUDE.md` or `AGENTS.md` ([[sprint-close-and-retro]]). [source: RAW-03 §1.1, RAW-06 §2.1 | as-of: 2026-12-12]

## Related nodes

- [[product-log]] (`artifacts/product-log.md`) — `scrum/ProductBacklog.md` chunked `§3.1` rules
- [[stateless-board]] (`artifacts/stateless-board.md`) — `ScrumBoard.html` discovery & `sprint/README.md`
- [[board-extraction]] (`artifacts/board-extraction.md`) — archive group counting & strict errors
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — 1-to-1 branch binding
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — `ideo-*/` lifecycle
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — Review archive & Retro memory
- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — `raws/` bundle exclusion
