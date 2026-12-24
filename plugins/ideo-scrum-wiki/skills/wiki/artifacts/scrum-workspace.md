---
name: scrum-workspace
description: "Minimalist scrum/ layout holding only live logs and the stateless board (zero Sprint archive files), plus docs/, memory, and Git history routing."
aliases: ["scrum-layout", "sprint-folder", "zero sprint archive", "repository docs boundary", "active-path hook isolation"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-03#1.1, RAW-04#1.1, RAW-05#1.1, RAW-05#1.2, RAW-05#1.3, RAW-06#1.2, RAW-06#2.1, RAW-07#1.2, RAW-07#1.3, RAW-10#1.1, RAW-10#1.2, RAW-10#1.3, RAW-11#1.1, RAW-11#1.2, RAW-11#1.3, RAW-12#1.1, RAW-12#1.3, S29, S36]
updated: "2026-12-24"
---

# Scrum Workspace and Directory Topology

Each product track's `<track>/scrum/` (`scrum/` on single-root or locked `.` root track) holds only live logs (plus single-track `ScrumBoard.html`, zero archive logs); lasting specs go to repo-root `docs/`, Retro and dead-end lessons go to project memory, and Sprint history lives in Git commits and retained `sprint-*` tags.

```mermaid
flowchart TD
    ROOT["{repo-root}/"] --> DOCS["docs/ (lasting specs & ADRs)"]
    ROOT --> SCRUM["scrum/ (live workspace only)"]
    SCRUM --> PB["ProductBacklog.md (sole PBI truth)"]
    SCRUM --> SB["ScrumBoard.html (stateless view)"]
    SCRUM --> ACT_S["sprint-NN-{suffix}/SprintBacklog.md (1:1 branch; delete on close)"]
    SCRUM --> ACT_I["ideo-{suffix}/IdeoBacklog.md + prototype/ (del log on close; keep unapplied prototypes)"]
    ROOT -. "history & memory" .-> HIST["Git commits (+ retained/optional tags) | Project memory"]
```

## Standing Files and Zero Sprint Archive (`zero sprint archive`)

- Keep standing Git-tracked `<track>/scrum/ProductBacklog.md` ([[product-log]]) per track plus optional single-root/`.` `scrum/ScrumBoard.html` snapshots ([[stateless-board]], gitignored or tracked per repo policy, omitted from `.worktreeinclude`, `0 B` in Dev worktrees, never overwritten from sub-tracks, while `scrum-board-server.py` monitors all tracks live); in multi-product monorepos (excluding 27 fixture/test/build/hidden segments and nested `.git`, or listed in `.ideo-scrum-tracks`), each product owns `<track>/scrum/`. [RAW-03#1.1, RAW-07#1.3, RAW-11#1.3, RAW-12#1.1, RAW-12#1.3, S29]
- Keep zero Sprint or IDEO archive files or index in `<track>/scrum/`: unified Review closes active folders and merges to `main` with no automatic tag by default, permanently retaining existing and PO-requested `sprint-*` tags (was `scrum/documents/` until 2026-12-12; was `scrum/sprint/` + `README.md` until 2026-12-14; was automatic `sprint-*` tag until 2026-12-22). Assign new PBI and Sprint numbers as `max + 1` scoped to `<track>/scrum` across active cards/branches, `git log` history, and retained `sprint-*` tags ([[product-log]], [[sprint-setup-and-splitting]]). [RAW-03#1.1, RAW-05#1.3, RAW-06#1.2, RAW-07#1.3, RAW-10#1.2, RAW-11#1.1, RAW-12#1.3]
- Active discovery matches only hyphenated `<track>/scrum/sprint-*/SprintBacklog.md` and `<track>/scrum/ideo-*/IdeoBacklog.md` (`active-path hook isolation`): hooks and `ScrumBoard.html` ignore prototype-only `ideo-*/` folders and legacy archive or `design-*/` folders so stale commitments never leak (was reading `scrum/sprint/README.md` until 2026-12-14; [[commitments-and-dod]], [[stateless-board]], [[board-extraction]]). [RAW-01#1.3, RAW-03#1.1, RAW-05#1.1, RAW-05#1.3, RAW-07#1.3, RAW-10#1.3, RAW-11#1.3, RAW-12#1.3, S36]

## Active Sprint vs Co-Equal IDEO Folders

- Bind each active `<track>/scrum/sprint-NN-<suffix>/SprintBacklog.md` (`scrum/...` on single-root/`.` track; `sprint-folder`) 1-to-1 to branch `sprint-NN-<suffix>`, keeping at most one active Sprint per branch and deleting the folder whole at Review before merging to `main` ([[sprint-setup-and-splitting]], [[sprint-close-and-retro]]). [RAW-03#1.1, RAW-04#1.1, RAW-06#1.2, RAW-11#1.1, RAW-12#1.3]
- Place multi-step discovery at `<track>/scrum/ideo-<suffix>/` as Sprint peers — recording concise brainstorm takeaways and option comparisons under `## 3. Ideate`, the settled direction in unnumbered `### Proposal`, `## 5. Test` evidence, and 5 mode Gates inline in `IdeoBacklog.md` alongside co-equal `prototype/` assets (was mandatory `sketches/` offloading until 2026-12-24) — and close via unified Review + Retro deleting closed `IdeoBacklog.md` and merged `ideo-<suffix>` branches while allowing unadopted/deferred unapplied `prototype/*` assets to remain until landed or retired ([[ideo-discovery-and-prototypes]], [[sprint-close-and-retro]]). [RAW-03#1.1, RAW-05#1.1, RAW-05#1.2, RAW-05#1.3, RAW-11#1.1, RAW-12#1.3]

## Persistent Routing and Workspace Boundaries

- Route durable architecture, interface, research, specs, and architecture/tech-direction rejection ADRs (needing cross-host CC/DSH visibility) to repo-root `docs/` and link them from PBI `Refinement` instead of storing reference prose in `scrum/`. [RAW-03#1.1, RAW-10#1.1, RAW-11#1.2]
- Keep repo-root `raws/` (Wiki raw provenance corpus) separate from `scrum/` and public `docs/`, excluding `raws/` from distributed plugin bundles ([[dual-host-architecture]]). [RAW-01#1.1, RAW-07#1.2]
- Record cross-Sprint Retro lessons and process/experiment dead-end negative results of rejected or abandoned PBIs solely as standalone project-memory entries — never in `scrum/`, `CLAUDE.md`, or `AGENTS.md` (tech-direction ADRs go to `docs/` above) — keeping Sprint history in Git commits and retained `sprint-*` tags ([[sprint-close-and-retro]]). [RAW-03#1.1, RAW-06#2.1, RAW-11#1.2]

## Related nodes

- [[product-log]] (`artifacts/product-log.md`) — flat `## 3` cards
- [[stateless-board]] (`artifacts/stateless-board.md`) — board discovery
- [[board-extraction]] (`artifacts/board-extraction.md`) — `board-data` & errors
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — branch binding
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — `ideo-*/` lifecycle
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — closeout, tags & memory
- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — `raws/` exclusion
