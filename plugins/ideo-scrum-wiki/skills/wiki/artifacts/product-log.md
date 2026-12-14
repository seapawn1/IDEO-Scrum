---
name: product-log
description: "Operational rules for scrum/ProductBacklog.md: blank-page Empathize, no TBD, actor map, chunked §3.1 PBI cards, and status/number invariants."
aliases: ["one-product-log", "ProductBacklog.md", "blank-page", "no-tbd", "numbers-not-ranks", "status-lives-here", "architecture-map", "markdown-and-git-only state", "DoD authoring anti-patterns", "listen-first product log"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-02#1.4, RAW-02#2, RAW-03#1.1, RAW-03#1.2, RAW-04#1.1, RAW-06#1.2, RAW-08#1.5, RAW-10#1.1, RAW-10#1.2, RAW-11#1.1, RAW-11#1.2, SG2020, SGEP-2026.1, S28, S29, S30, S31, S33, S34, S35, S36, S37]
updated: "2026-12-14"
---

# Product Log (`scrum/ProductBacklog.md`) Rules

Each project keeps one living log at `scrum/ProductBacklog.md` (`product-backlog-template.md`, no header/gates), grounding commitments in actor needs and preventing PBI state drift.

```mermaid
flowchart TD
    INIT["Init ProductBacklog.md"] --> CLEAR{"Product & Goal clear?"}
    CLEAR -- "No (no TBD)" --> EMP["Empathize + Define"] --> SET["1.1-1.3 Commitments & DoD"]
    CLEAR -- "Yes" --> SET --> CTX["2.1 cards + 2.2 map"]
    CTX --> PBI["3.1 Chunked PBI cards"] --> SP["Sprint (sprint-NN-*/)"]
    SP -- "Review" --> REV["Delete folder, tag sprint-*, refresh 3.1"] --> PBI
```

## Starting Clean and Blank-Page Discovery

- Keep one `scrum/ProductBacklog.md` (`one-product-log`): init from `product-backlog-template.md` or distill `README`/code/issues; Markdown/Git-only state (no tracker sync); file fixes as small-Sprint PBIs ([[sprint-setup-and-splitting]]), not `Product Goal`. [source: RAW-01 §1.1, RAW-03 §1.2, RAW-04 §1.1, S28 | as-of: 2026-12-12]
- Never write `TBD` (`no-tbd`) when `§1.1`/`§1.2` is unclear (`blank-page`): pull `Empathize` + `Define` for human/AI needs, filing unknowns as PBIs or `scrum/ideo-<suffix>/` ([[ideo-discovery-and-prototypes]]). [source: RAW-03 §1.2, S28 | as-of: 2026-12-12]
- Listen to PO intent first (`listen-first product log`), keeping `§1.1 Product` crisp on what/who/how with lists below ([[commitments-and-dod]]). [source: RAW-01 §1.3, RAW-03 §1.2, RAW-08 §1.5, SGEP-2026.1, S29, S36 | as-of: 2026-12-12]
- Hold one medium-term `§1.2 Product Goal` as an observable state (read `scrum-kernel` + `end-state-goal.md`, [[commitments-and-dod]]; no grab-bag; fulfill/abandon with dated note), vision below, Git history, no revision table. [source: RAW-01 §1.3, RAW-03 §1.2, SG2020, SGEP-2026.1, S29, S34, S35, S37 | as-of: 2026-12-12]
- Keep `§1.3 Definition of Done` selective ([[commitments-and-dod]]): bar bugs, open PBIs, role habits, disabled suites, or mixed axes from `Outcome Done`; limit `Output Done` to quality/secret hygiene, not `AGENTS.md`/Git. [source: RAW-01 §1.3, RAW-03 §1.2, SGEP-2026.1, S29, S36 | as-of: 2026-12-12]
- Trace repo facts and PBI origins before asking PO or opening a Sprint, batching choices with defaults (`facts-then-questions`), deleting satisfied/rejected PBIs on `main` (commit rationale + dead-end memory note; was `scrum/sprint/README.md` §2 until 2026-12-14, [[sprint-setup-and-splitting]]). [source: RAW-03 §1.2, RAW-04 §1.1, RAW-08 §1.5, RAW-10 §1.2, RAW-11 §1.2, S30 | as-of: 2026-12-14]

## Context Chapter (`§§2.1–2.2`)

- Fill `§2.1 Stakeholders` with personas (`Who | What they want | When to summon`, optional `Perspective and boundary`) for [[stakeholder-review]], asking PO if blank. [source: RAW-02 §2, RAW-03 §1.2, S33, S34 | as-of: 2026-12-12]
- Draw `§2.2 Architecture` (`architecture-map`) as a `flowchart TD` of human/AI actors, omitting internal design (`no-technical-design`). [source: RAW-03 §1.2 | as-of: 2026-12-12]

## PBI Ledger Invariants (`§3.1`)

- Treat PBI IDs (`PBI-001`, ...) as permanent counters never recycled (`numbers-not-ranks`): check `§3.1` plus `git log`/`sprint-*` tags for `max + 1` (was `scrum/sprint/README.md` until 2026-12-14), locate by ID, rank top-down. [source: RAW-03 §1.2, RAW-10 §1.1, RAW-10 §1.2, RAW-11 §1.2, SG2020, S31 | as-of: 2026-12-14]
- Write `§3.1` as Uniform Bullet Cards (`#### <ID>: <Title>` + bold `Status`/`Size`/`Place`/`User story`/`Refinement`, `:`/`：`, no inline archive; was 7-col table and §3.2 until 2026-12-13); `Status` lives solely here (`status-lives-here`; Sprints cite IDs). [source: RAW-03 §1.2, RAW-10 §1.1 | as-of: 2026-12-13]
- Leave `Size` to Dev (blank ok); put decisions, origin, open points, `docs/`, and AC in `Refinement`/`精化` (was `Notes` until 2026-12-10), plans in `How`, Sprint scope/tests in `SprintBacklog.md §2.2` ([[team-and-refinement]]). [source: RAW-03 §1.1, RAW-03 §1.2, RAW-10 §1.1, SGEP-2026.1, S34, S36 | as-of: 2026-12-13]
- Refresh at Review ([[sprint-close-and-retro]]): delete done cards, return open items to `§3.1`, route specs to `docs/` and dead ends to project memory (was `scrum/sprint/README.md` until 2026-12-14), paraphrase retired terms ([[terms-and-templates]]), prune stale text. [source: RAW-03 §1.2, RAW-06 §1.2, RAW-10 §1.2, RAW-11 §1.1, RAW-11 §1.2, S28, S31, S36 | as-of: 2026-12-14]
- Keep `ProductBacklog.md` `0 B` in normal Dev worktrees (stage SM notes in `SprintBacklog.md`), except cutover Sprints ([[lightweight-how-and-build]], [[commitments-and-dod]]). [source: RAW-01 §1.3, RAW-03 §1.2, RAW-06 §1.2, S33, S34 | as-of: 2026-12-12]
- On mid-Sprint asks (or [[supporter-relay]]), append a `§3.1` card on `main` (`next`, blank `Size`, `Refinement`) and refresh `ScrumBoard.html` without changing Sprint scope unless asked. [source: RAW-02 §1.4, RAW-03 §1.2, RAW-10 §1.1, S33, S34 | as-of: 2026-12-13]

## Related nodes

- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `scrum/` layout
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — DoD
- [[board-extraction]] (`artifacts/board-extraction.md`) — `§3.1` parsing
- [[terms-and-templates]] (`artifacts/terms-and-templates.md`) — templates
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — cards
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — `§2.2`
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — Review
