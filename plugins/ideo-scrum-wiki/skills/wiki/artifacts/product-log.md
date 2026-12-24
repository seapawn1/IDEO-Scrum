---
name: product-log
description: "Operational rules for scrum/ProductBacklog.md: blank-page Empathize, no TBD, actor map, chunked ## 3 PBI cards, and status/number invariants."
aliases: ["one-product-log", "ProductBacklog.md", "blank-page", "no-tbd", "numbers-not-ranks", "status-lives-here", "architecture-map", "markdown-and-git-only state", "DoD authoring anti-patterns", "listen-first product log"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-02#1.2, RAW-02#1.4, RAW-02#2, RAW-03#1.1, RAW-03#1.2, RAW-04#1.1, RAW-06#1.2, RAW-07#1.3, RAW-08#1.5, RAW-10#1.1, RAW-10#1.2, RAW-11#1.1, RAW-11#1.2, RAW-12#1.3, SG2020, SGEP-2026.1, S28, S29, S31, S33, S34]
updated: "2026-12-24"
---

# Product Log (`scrum/ProductBacklog.md`) Rules

One living log per product track at `<track>/scrum/ProductBacklog.md` (`scrum/ProductBacklog.md` on single-root or locked `.` root track; `product-backlog-template.md`, no header/gates) grounds commitments and PBI truth.

```mermaid
flowchart TD
    INIT["Init"] --> CLEAR{"Clear?"}
    CLEAR -- "No (no TBD)" --> EMP["Empathize + Define"] --> SET["1.1-1.3 Commitments"]
    CLEAR -- "Yes" --> SET --> CTX["2.1-2.2 Context"]
    CTX --> PBI["Ch 3 PBI cards"] --> SP["Sprint"]
    SP -- "Review" --> REV["Delete folder, refresh Ch 3"] --> PBI
```

## Starting Clean and Commitments (`§§1.1–1.3`)

- Keep one `ProductBacklog.md` (`one-product-log`): initialize from `product-backlog-template.md` or distill `README`, code, and issues; maintain `markdown-and-git-only state` (no tracker sync) and file fixes as small-Sprint PBIs ([[sprint-setup-and-splitting]]), not `Product Goal`. [RAW-01#1.1, RAW-03#1.2, RAW-04#1.1, S28]
- Never write `TBD` (`no-tbd`) when `§1.1`/`§1.2` is unclear (`blank-page`): run `Empathize` + `Define` for human/AI needs, filing unknowns as PBIs or `scrum/ideo-<suffix>/` ([[ideo-discovery-and-prototypes]]). [RAW-03#1.2]
- Listen to PO first (`listen-first product log`): keep `§1.1` crisp on what/who/how (lists below), hold one observable medium-term `§1.2 Product Goal` (no grab-bag; fulfill/abandon with date + evidence; vision below; no revision table), and keep `§1.3 DoD` selective (`DoD authoring anti-patterns` & Goal reading in [[commitments-and-dod]]). [RAW-01#1.3, RAW-03#1.2, RAW-08#1.5, SG2020, SGEP-2026.1, S29]
- Trace repo facts and PBI origins before asking PO or opening a Sprint, batching choices with defaults (`facts-then-questions`); delete satisfied/rejected PBIs on `main` with commit rationale and a dead-end memory note ([[sprint-setup-and-splitting]]). [RAW-03#1.2, RAW-04#1.1, RAW-08#1.5, RAW-10#1.2, RAW-11#1.2]

## Context Chapter (`§§2.1–2.2`)

- Fill `§2.1 Stakeholders` (`Who | What they want | When to summon`, optional `Perspective and boundary`) for [[stakeholder-review]]; ask PO if blank. [RAW-02#2, RAW-03#1.2, S33, S34]
- Draw `§2.2 Architecture` (`architecture-map`) as a `flowchart TD` of human/AI actors, omitting internal design (`no-technical-design`). [RAW-03#1.2]

## PBI Ledger Invariants (`## 3`)

- Treat PBI IDs (`PBI-001`, ...) as non-recycled counters (`numbers-not-ranks`): check `## 3` plus track-scoped Git commit history (`git log -p -- "<track>/scrum/ProductBacklog.md"`, never bare root `scrum/` when locked to a sub-product, plus any retained `sprint-*` tag notes belonging to that track) for `max + 1` (was `scrum/sprint/README.md` until 2026-12-14), locate by ID, rank top-down. [RAW-03#1.2, RAW-10#1.1, RAW-10#1.2, RAW-11#1.2, RAW-12#1.3, SG2020]
- Write `## 3` as Uniform Bullet Cards (`### <ID>: <Title>` + bold `Status`/`Size`/`Place`/`User story`/`Refinement`, `:`/`：`, no inline archive; was 7-col table/§3.2 until 2026-12-13; was ### 3.1/#### until 2026-12-22); `Status` lives solely here (`status-lives-here`; Sprints cite IDs). [RAW-03#1.2, RAW-10#1.1]
- Leave `Size` to Dev (blank ok); put decisions, origin, open points, `docs/`, and AC in `Refinement` (`精化`), plans in `## 3. How`, Sprint scope/tests in `SprintBacklog.md §2.2` ([[team-and-refinement]]). [RAW-03#1.1, RAW-03#1.2, RAW-10#1.1, SGEP-2026.1]
- Refresh at Review ([[sprint-close-and-retro]]): delete done cards, keep open items in `## 3`, route specs to `docs/` and dead ends to memory, paraphrase retired terms ([[terms-and-templates]]), prune stale text. [RAW-03#1.2, RAW-06#1.2, RAW-10#1.2, RAW-11#1.1, RAW-11#1.2, S28, S31]
- Keep `<track>/scrum/ProductBacklog.md` (and all sibling tracks' `scrum/`) `0 B` in Dev worktrees (stage SM notes in `SprintBacklog.md`), except cutover Sprints ([[increment-and-handback]], [[commitments-and-dod]]). [RAW-01#1.3, RAW-03#1.2, RAW-06#1.2, RAW-12#1.3, S33, S34]
- On mid-Sprint asks (or [[supporter-relay]]), append a `## 3` card on `main` in `<track>/scrum/ProductBacklog.md` (`next`, blank `Size`, `Refinement`) without changing Sprint scope unless asked — leaving any single-root/`.` `ScrumBoard.html` refresh to `supporter` or on-demand board requests rather than interrupting SM mid-Sprint ([[stateless-board]]). [RAW-02#1.2, RAW-02#1.4, RAW-03#1.2, RAW-07#1.3, RAW-10#1.1, RAW-12#1.3, S33, S34]

## Related nodes

- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — layout
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — DoD
- [[board-extraction]] (`artifacts/board-extraction.md`) — parsing
- [[terms-and-templates]] (`artifacts/terms-and-templates.md`) — templates
- [[increment-and-handback]] (`workflows/increment-and-handback.md`) — worktrees
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — Review
