---
name: scrum-workspace
description: "Minimalist scrum/ layout holding only live logs and the stateless board (zero Sprint archive files), plus docs/, memory, and sprint-* tag routing."
aliases: ["scrum-layout", "sprint-folder", "zero sprint archive", "repository docs boundary", "active-path hook isolation"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-03#1.1, RAW-04#1.1, RAW-05#1.1, RAW-05#1.3, RAW-06#1.2, RAW-06#2.1, RAW-07#1.2, RAW-07#1.3, RAW-10#1.1, RAW-10#1.2, RAW-10#1.3, RAW-11#1.1, RAW-11#1.2, RAW-11#1.3, S29, S36]
updated: "2026-12-22"
---

# Scrum Workspace and Directory Topology

`scrum/` holds only live logs and the stateless board (zero Sprint archives); specs go to `docs/`, Retro and dead-end lessons go to project memory, and Sprint history stays in Git commits plus `sprint-*` tags.

```mermaid
flowchart TD
    ROOT["{repo-root}/"] --> DOCS["docs/ (lasting specs & ADRs)"]
    ROOT --> SCRUM["scrum/ (live workspace only)"]
    SCRUM --> PB["ProductBacklog.md (sole PBI truth)"]
    SCRUM --> SB["ScrumBoard.html (stateless view)"]
    SCRUM --> ACT_S["sprint-NN-{suffix}/SprintBacklog.md (1:1 branch; delete on close)"]
    SCRUM --> ACT_I["ideo-{suffix}/IdeoBacklog.md (peer discovery; delete on close)"]
    ROOT -. "history & memory" .-> HIST["Git + sprint-* tags | Project memory (Retro & dead-ends)"]
```

## Standing Files and Zero Sprint Archive (`zero sprint archive`)

- Keep two standing files at `scrum/` root: Git-tracked `scrum/ProductBacklog.md` ([[product-log]]) and gitignored `scrum/ScrumBoard.html` ([[stateless-board]], omitted from `.worktreeinclude`, regenerated mechanically, never force-staged); respect existing artifact paths if a repo already sets its own. [RAW-03#1.1, RAW-07#1.3, S29]
- Keep zero Sprint archive files or index inside `scrum/`: Review deletes active `scrum/sprint-NN-<suffix>/` directly and retains the `sprint-NN-<suffix>` annotated Git tag as milestone anchor (was `scrum/documents/` until 2026-12-12; was `scrum/sprint/` archive files and `sprint/README.md` until 2026-12-14). [RAW-03#1.1, RAW-05#1.3, RAW-06#1.2, RAW-07#1.3, RAW-10#1.2, RAW-11#1.1]
- Active discovery matches only hyphenated `scrum/sprint-*/SprintBacklog.md` and `scrum/ideo-*/IdeoBacklog.md` (`active-path hook isolation`): `commitments.sh`, `dsh/commitments.js`, and `ScrumBoard.html` ignore uncleaned legacy archive or `design-*/` folders in older repos so stale commitments never leak (was reading `scrum/sprint/README.md` on the board until 2026-12-14; [[commitments-and-dod]], [[stateless-board]], [[board-extraction]]). [RAW-01#1.3, RAW-03#1.1, RAW-07#1.3, RAW-10#1.3, RAW-11#1.3, S36]

## Active Sprint vs Co-Equal IDEO Folders

- Bind each active `scrum/sprint-NN-<suffix>/SprintBacklog.md` (`sprint-folder`) 1-to-1 to branch `sprint-NN-<suffix>`, keeping at most one active Sprint per branch and deleting the folder at Review while retaining its `sprint-NN-<suffix>` annotated tag ([[sprint-setup-and-splitting]], [[sprint-close-and-retro]]). [RAW-03#1.1, RAW-04#1.1, RAW-06#1.2, RAW-11#1.1]
- Place multi-method or multi-session discovery at `scrum/ideo-<suffix>/IdeoBacklog.md` as Sprint peers; multiple `ideo-<suffix>/` folders may persist while prototypes remain unlanded, and closeout runs Review plus Retro memory then deletes the folder with zero archive file or tag ([[ideo-discovery-and-prototypes]]). [RAW-03#1.1, RAW-05#1.1, RAW-05#1.3]

## Persistent Routing and Workspace Boundaries

- Route durable architecture, interface, research, specs, and architecture/tech-direction rejection ADRs (needing cross-host CC/DSH visibility) to repo-root `docs/` and link them from the PBI `Refinement` field rather than storing reference prose in `scrum/`. [RAW-03#1.1, RAW-10#1.1, RAW-11#1.2]
- Keep repo-root `raws/` (Wiki raw provenance corpus) separate from `scrum/` and public `docs/`, excluding `raws/` from distributed plugin bundles ([[dual-host-architecture]]). [RAW-01#1.1, RAW-07#1.2]
- Record cross-Sprint Retro lessons and process/experiment dead-end negative results of rejected or abandoned PBIs solely as standalone host project-memory entries — never in `scrum/`, `CLAUDE.md`, or `AGENTS.md` (architecture/tech-direction ADRs go to `docs/` above) — using Git commits and retained `sprint-*` tags for Sprint history ([[sprint-close-and-retro]]). [RAW-03#1.1, RAW-06#2.1, RAW-11#1.2]

## Related nodes

- [[product-log]] (`artifacts/product-log.md`) — flat `## 3` cards
- [[stateless-board]] (`artifacts/stateless-board.md`) — board discovery
- [[board-extraction]] (`artifacts/board-extraction.md`) — `board-data` & errors
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — branch binding
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — `ideo-*/` lifecycle
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — closeout, tags & memory
- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — `raws/` exclusion
