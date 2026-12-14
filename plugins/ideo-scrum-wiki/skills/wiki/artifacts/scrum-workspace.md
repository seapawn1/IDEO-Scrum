---
name: scrum-workspace
description: "Minimalist scrum/ layout holding only live logs and the stateless board (zero Sprint archive files), plus docs/, memory, and sprint-* tag routing."
aliases: ["scrum-layout", "sprint-folder", "zero sprint archive", "repository docs boundary", "active-path hook isolation"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-03#1.1, RAW-04#1.1, RAW-05#1.1, RAW-05#1.3, RAW-06#1.2, RAW-06#2.1, RAW-07#1.2, RAW-07#1.3, RAW-10#1.1, RAW-10#1.2, RAW-10#1.3, RAW-11#1.1, RAW-11#1.2, RAW-11#1.3, S29, S36]
updated: "2026-12-14"
---

# Scrum Workspace and Directory Topology

A project adopting IDEO-Scrum keeps one uncluttered `scrum/` folder holding only live logs and the stateless board — zero Sprint archive files or index. Lasting specs go to `docs/`, cross-Sprint lessons and rejected/abandoned PBI negative results go to project memory, and Sprint history lives in Git commits plus retained `sprint-*` annotated tags.

```mermaid
flowchart TD
    ROOT["{repo-root}/"] --> DOCS["docs/ (lasting specs, architecture & public docs)"]
    ROOT --> SCRUM["scrum/ (live operational workspace only)"]
    SCRUM --> PB["ProductBacklog.md (standing product ledger & sole PBI status truth)"]
    SCRUM --> SB["ScrumBoard.html (stateless derived one-page overview)"]
    SCRUM --> ACT_S["sprint-NN-{suffix}/SprintBacklog.md (1:1 active branch; deleted on close, tag kept)"]
    SCRUM --> ACT_I["ideo-{suffix}/IdeoBacklog.md (co-equal discovery folder; deleted on closeout)"]
    ROOT -. "history & memory" .-> HIST["Git commits + retained sprint-* tags | Project memory (Retro & dead-ends)"]
```

## Standing Files and Zero Sprint Archive Directory (`zero sprint archive`)

- Keep two standing files at `scrum/` root: Git-tracked `scrum/ProductBacklog.md` ([[product-log]], living product ledger) and gitignored `scrum/ScrumBoard.html` ([[stateless-board]], omitted from `.worktreeinclude`, regenerated mechanically without force-staging); respect existing artifact paths if a repository already sets its own. [source: RAW-03 §1.1, RAW-07 §1.3, S29 | as-of: 2026-12-12]
- Keep zero Sprint archive files or index inside `scrum/`: Review deletes active `scrum/sprint-NN-<suffix>/` directly and retains the `sprint-NN-<suffix>` annotated Git tag as milestone anchor (was `scrum/documents/` until 2026-12-12; was inline ProductBacklog.md §3.2 until 2026-12-13; was `scrum/sprint/` archive files + `README.md` until 2026-12-14). [source: RAW-03 §1.1, RAW-05 §1.3, RAW-06 §1.2, RAW-07 §1.3, RAW-10 §1.2, RAW-11 §1.1, S36 | as-of: 2026-12-14]
- Active discovery matches only hyphenated `scrum/sprint-*/SprintBacklog.md` and `scrum/ideo-*/IdeoBacklog.md` (`active-path hook isolation`): `commitments.sh`, `dsh/commitments.js`, and `ScrumBoard.html` ignore any uncleaned legacy archive or `design-*/` folders in older repos so stale commitments never leak (was reading `scrum/sprint/README.md` on the board until 2026-12-14; [[commitments-and-dod]], [[stateless-board]], [[board-extraction]]). [source: RAW-01 §1.3, RAW-03 §1.1, RAW-07 §1.3, RAW-10 §1.3, RAW-11 §1.3, S36 | as-of: 2026-12-14]

## Active Sprint vs Co-Equal IDEO Folders

- Bind each active `scrum/sprint-NN-<suffix>/SprintBacklog.md` (`sprint-folder`) 1-to-1 to branch `sprint-NN-<suffix>`, keeping at most one active Sprint folder per branch and deleting it at Review while retaining its `sprint-NN-<suffix>` annotated tag ([[sprint-setup-and-splitting]], [[sprint-close-and-retro]]). [source: RAW-03 §1.1, RAW-04 §1.1, RAW-06 §1.2, RAW-11 §1.1 | as-of: 2026-12-14]
- Place multi-method or multi-session discovery runs at `scrum/ideo-<suffix>/IdeoBacklog.md` as Sprint peers; multiple `ideo-<suffix>/` folders may persist while prototypes stay unlanded, and closeout runs Review + Retro memory and deletes the folder with zero archive file or tag ([[ideo-discovery-and-prototypes]]). [source: RAW-03 §1.1, RAW-05 §1.1, RAW-05 §1.3, S36 | as-of: 2026-12-12]

## Persistent Information Routing and Workspace Boundaries

- Route durable architecture, interface, research, specification docs, and architecture/tech-direction rejection records (ADRs needing cross-host CC/DSH visibility) to repo-root `docs/` and link them from the relevant PBI `Refinement` field rather than storing reference prose inside `scrum/`. [source: RAW-03 §1.1, RAW-10 §1.1, RAW-11 §1.2, S36 | as-of: 2026-12-14]
- Keep repo-root `raws/` (Knowledge Wiki raw provenance corpus) separated from `scrum/` and public `docs/`, excluding `raws/` from distributed plugin bundles ([[dual-host-architecture]]). [source: RAW-01 §1.1, RAW-07 §1.2, S36 | as-of: 2026-12-12]
- Record cross-Sprint reusable Retro lessons and process/experiment dead-end negative results of rejected/abandoned PBIs solely as standalone entries in host project memory — never inside `scrum/`, `CLAUDE.md`, or `AGENTS.md` (whereas architecture/tech-direction rejections may live as ADRs in `docs/` for cross-host visibility) — while relying on Git commits and retained `sprint-*` tags for Sprint history ([[sprint-close-and-retro]]). [source: RAW-03 §1.1, RAW-06 §2.1, RAW-11 §1.2 | as-of: 2026-12-14]

## Related nodes

- [[product-log]] (`artifacts/product-log.md`) — `ProductBacklog.md` chunked `§3.1`
- [[stateless-board]] (`artifacts/stateless-board.md`) — `ScrumBoard.html` discovery
- [[board-extraction]] (`artifacts/board-extraction.md`) — `board-data` & legacy errors
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — branch binding
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — `ideo-*/` lifecycle
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — closeout, `sprint-*` tags & memory
- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — `raws/` exclusion
