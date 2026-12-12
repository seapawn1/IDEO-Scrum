---
name: scrum-workspace
description: "Minimalist repository scrum/ folder layout, active Sprint and IDEO peer directories, permanent scrum/sprint/ archive, and repo-root docs/ boundary."
aliases: ["scrum-layout", "sprint-folder", "scrum/sprint/", "repository docs boundary", "archive hook isolation"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-03#1.1, RAW-04#1.1, RAW-05#1.1, RAW-05#1.3, RAW-06#1.2, RAW-06#2.1, RAW-07#1.2, RAW-07#1.3, S29, S36]
updated: "2026-12-12"
---

# Scrum Workspace and Directory Topology

A project adopting IDEO-Scrum keeps one uncluttered `scrum/` folder holding only live logs, the stateless board, and one permanent Sprint archive subdirectory (`scrum/sprint/`). Large lasting reference documents belong in repository-root `docs/`, and reusable Retrospective lessons belong in project memory rather than inside `scrum/`.

```mermaid
flowchart TD
    ROOT["<repo-root>/"] --> DOCS["docs/ (lasting project & architecture reference docs)"]
    ROOT --> SCRUM["scrum/ (clean operational log workspace)"]
    SCRUM --> PB["ProductBacklog.md (standing product ledger & sole PBI status truth)"]
    SCRUM --> SB["ScrumBoard.html (stateless derived one-page overview)"]
    SCRUM --> ARCH["sprint/ (sole permanent archive: sprint-NN-<suffix>.md)"]
    SCRUM --> ACT_S["sprint-NN-<suffix>/SprintBacklog.md (1:1 active Git branch Sprint)"]
    SCRUM --> ACT_I["ideo-<suffix>/IdeoBacklog.md (co-equal discovery folder; deleted on closeout)"]
```

## Standing Files and Permanent Sprint Archive

- Keep two standing files at the root of `scrum/`: Git-tracked `scrum/ProductBacklog.md` ([[product-log]], the project's single living product ledger) and gitignored `scrum/ScrumBoard.html` ([[stateless-board]], omitted from `.worktreeinclude` and regenerated mechanically from active logs without force-staging into Git); if an existing repository already establishes its own artifact paths, respect those paths. [source: RAW-03 §1.1, RAW-07 §1.3, S29 | as-of: 2026-12-12]
- Store compressed closed Sprint logs directly inside `scrum/sprint/sprint-NN-<suffix>.md` — the sole permanent archive folder under `scrum/`, holding zero prototypes — while active log scanners and hooks ignore `scrum/sprint/` and backward-compatibly ignore legacy `scrum/documents/` paths (was nested under `scrum/documents/` with local `feedback/` inboxes until 2026-12-12). [source: RAW-03 §1.1, RAW-05 §1.3, RAW-06 §1.2, RAW-07 §1.3, S36 | as-of: 2026-12-12]
- Naming the permanent archive directory `scrum/sprint/` (unhyphenated) while active Sprint discovery matches single-level hyphenated `scrum/sprint-*/SprintBacklog.md` guarantees structural archive isolation (`archive hook isolation`): archived `Sprint Goal` and `Risk` tables inside `scrum/sprint/` — whether flat `.md` files or nested fixtures — never leak into `commitments.sh`, `dsh/commitments.js`, or `ScrumBoard.html` and never trigger false multiple-open-Sprint warnings ([[commitments-and-dod]], [[stateless-board]]). [source: RAW-01 §1.3, RAW-03 §1.1, RAW-06 §1.2, RAW-07 §1.3, S36 | as-of: 2026-12-12]

## Active Sprint vs Co-Equal IDEO Folders

- Bind each active Sprint folder `scrum/sprint-NN-<suffix>/SprintBacklog.md` (`sprint-folder`) 1-to-1 to its matching Git branch (`sprint-NN-<suffix>`), keeping at most one active Sprint folder on any single branch and deleting the active folder once Sprint Review compresses it into `scrum/sprint/sprint-NN-<suffix>.md` (see [[sprint-setup-and-splitting]] and [[sprint-close-and-retro]]). [source: RAW-03 §1.1, RAW-04 §1.1, RAW-06 §1.2 | as-of: 2026-12-12]
- Place multi-method or multi-session discovery runs at `scrum/ideo-<suffix>/IdeoBacklog.md` as top-level peers of Sprint folders; multiple `ideo-<suffix>/` directories may remain under `scrum/` for as long as their prototypes remain unlanded, and upon closeout (landed or abandoned) they run Review and Retro memory actions and are deleted completely with zero archived IDEO `.md` files or Git tags left behind (see [[ideo-discovery-and-prototypes]]). [source: RAW-03 §1.1, RAW-05 §1.1, RAW-05 §1.3, S36 | as-of: 2026-12-12]

## Boundaries Against Workspace Clutter

- Put large lasting reference, research, or specification documents in repository-root `docs/` and link them from the relevant PBI's `Refinement` column rather than storing reference prose inside `scrum/`. [source: RAW-03 §1.1, S36 | as-of: 2026-12-12]
- Keep repository-root `raws/` (when maintaining a Knowledge Wiki raw provenance corpus) separated from both `scrum/` and public user-facing `docs/`, and exclude `raws/` from distributed plugin bundles ([[dual-host-architecture]]). [source: RAW-01 §1.1, RAW-07 §1.2, S36 | as-of: 2026-12-12]
- Record cross-Sprint reusable Retrospective lessons exclusively as standalone entries in host project memory, never inside `scrum/` and never in `CLAUDE.md` or `AGENTS.md` (see [[sprint-close-and-retro]]). [source: RAW-03 §1.1, RAW-06 §2.1 | as-of: 2026-12-12]

## Related nodes

- [[product-log]] (`artifacts/product-log.md`) — `scrum/ProductBacklog.md` structure and PBI ledger rules
- [[stateless-board]] (`artifacts/stateless-board.md`) — how `scrum/ScrumBoard.html` discovers active folders and ignores `scrum/sprint/`
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — 1-to-1 branch binding when opening `scrum/sprint-NN-<suffix>/`
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — lifecycle and zero-archive deletion of `scrum/ideo-<suffix>/`
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — Review compression into `scrum/sprint/` and project-memory Retro
- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — bundle exclusion of repo-root `raws/`
