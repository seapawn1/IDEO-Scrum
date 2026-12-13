---
name: product-log
description: "Operational rules for scrum/ProductBacklog.md: blank-page Empathize, no TBD, actor map, chunked §3.1 PBI cards, and status/number invariants."
aliases: ["one-product-log", "ProductBacklog.md", "blank-page", "no-tbd", "numbers-not-ranks", "status-lives-here", "architecture-map", "markdown-and-git-only state", "DoD authoring anti-patterns", "listen-first product log"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-02#1.4, RAW-02#2, RAW-03#1.1, RAW-03#1.2, RAW-04#1.1, RAW-06#1.2, RAW-08#1.5, RAW-10#1.1, RAW-10#1.2, SG2020, SGEP-2026.1, S28, S29, S30, S31, S33, S34, S35, S36, S37]
updated: "2026-12-13"
---

# Product Log (`scrum/ProductBacklog.md`) Rules

Each project keeps one living log at `scrum/ProductBacklog.md` (`product-backlog-template.md`, no header/gates), grounding commitments in actor needs and preventing PBI state drift.

```mermaid
flowchart TD
    INIT["Init ProductBacklog.md"] --> CLEAR{"Product & Goal clear?"}
    CLEAR -- "No (no TBD)" --> EMP["Empathize + Define"] --> SET["1.1-1.3 Commitments & DoD"]
    CLEAR -- "Yes" --> SET --> CTX["2.1 cards + 2.2 map"]
    CTX --> PBI["3.1 Chunked PBI cards"] --> SP["Sprint (sprint-NN-*/)"]
    SP -- "Review" --> REV["Done -> sprint/README.md, open -> 3.1"] --> PBI
```

## Starting Clean and Blank-Page Discovery

- Keep one `scrum/ProductBacklog.md` (`one-product-log`): init from `product-backlog-template.md` or distill `README`/code/issues; keep state in Markdown/Git (no tracker sync) and file fixes as small-Sprint PBIs ([[sprint-setup-and-splitting]]), not a `Product Goal`. [source: RAW-01 §1.1, RAW-03 §1.2, RAW-04 §1.1, S28 | as-of: 2026-12-12]
- Never write `TBD` (`no-tbd`) or placeholders when `§1.1`/`§1.2` is unclear (`blank-page`): pull `Empathize` + `Define` for human/AI needs, filing unknowns as PBIs or `scrum/ideo-<suffix>/` ([[ideo-discovery-and-prototypes]]). [source: RAW-03 §1.2, S28 | as-of: 2026-12-12]
- Listen to PO intent first (`listen-first product log`), keeping `§1.1 Product` crisp on what, who, and how with lists/bounds below ([[commitments-and-dod]]). [source: RAW-01 §1.3, RAW-03 §1.2, RAW-08 §1.5, SGEP-2026.1, S29, S36 | as-of: 2026-12-12]
- Hold one medium-term `§1.2 Product Goal` stating an observable target state (read full `scrum-kernel` sources + `end-state-goal.md` first, [[commitments-and-dod]]; no grab-bag; fulfill/abandon on evidence with a dated note below), vision below, Git history, no revision table. [source: RAW-01 §1.3, RAW-03 §1.2, SG2020, SGEP-2026.1, S29, S34, S35, S37 | as-of: 2026-12-12]
- Keep `§1.3 Definition of Done` selective ([[commitments-and-dod]]): bar bugs, open PBIs, role habits, disabled suites, or mixed axes from `Outcome Done`; limit `Output Done` to universal quality/secret hygiene, not `AGENTS.md`/Git. [source: RAW-01 §1.3, RAW-03 §1.2, SGEP-2026.1, S29, S36 | as-of: 2026-12-12]
- Trace repo facts and PBI origin commits before asking PO or opening a Sprint, batching human decisions with defaults (`facts-then-questions`) and closing satisfied PBIs to `scrum/sprint/README.md` §2 on `main` ([[sprint-setup-and-splitting]]). [source: RAW-03 §1.2, RAW-04 §1.1, RAW-08 §1.5, RAW-10 §1.2, S30 | as-of: 2026-12-13]

## Context Chapter (`§§2.1–2.2`)

- Fill `§2.1 Stakeholders` with personas (`Who | What they want | When to summon`, optional `Perspective and boundary`) for [[stakeholder-review]], asking PO when blank. [source: RAW-02 §2, RAW-03 §1.2, S33, S34 | as-of: 2026-12-12]
- Draw `§2.2 Architecture` (`architecture-map`) as a top-level `flowchart TD` of human/AI actors, omitting internal design (`no-technical-design`). [source: RAW-03 §1.2 | as-of: 2026-12-12]

## PBI Ledger Invariants (`§3.1` & `scrum/sprint/README.md`)

- Treat PBI IDs (`PBI-001`, ...) as permanent counters never renumbered/recycled (`numbers-not-ranks`), locating cards by ID; top-down order sets priority. [source: RAW-03 §1.2, RAW-10 §1.1, SG2020, S31 | as-of: 2026-12-13]
- Write `§3.1` as Uniform Bullet Cards (`#### <ID>: <Title>` + bold `Status`/`Size`/`Place`/`User story`/`Refinement`, `:`/`：`, no inline archive; was 7-column table and inline §3.2 until 2026-12-13, [source: RAW-10 §1.1 | as-of: 2026-12-13]); store `Status` solely here (`status-lives-here`; Sprints cite IDs only). [source: RAW-03 §1.2, RAW-10 §1.1 | as-of: 2026-12-13]
- Leave `Size` to Dev (blank ok); put decisions, origin, open points, `docs/`, and initial AC in `Refinement`/`精化` (was `Notes` until 2026-12-10) — leaving plans to `How` and Sprint scope/tests to `SprintBacklog.md §2.2` ([[team-and-refinement]]). [source: RAW-03 §1.1, RAW-03 §1.2, RAW-10 §1.1, SGEP-2026.1, S34, S36 | as-of: 2026-12-13]
- Refresh at Review ([[sprint-close-and-retro]]): append done items to `scrum/sprint/README.md` (linking `sprint-NN-<suffix>.md`, paraphrasing retired terms, [[terms-and-templates]]), return open items to `§3.1`, and prune stale text. [source: RAW-03 §1.2, RAW-06 §1.2, RAW-10 §1.2, S28, S31, S36 | as-of: 2026-12-13]
- Keep `ProductBacklog.md` at `0 B` in normal Dev worktrees (stage notes in `SprintBacklog.md` for SM at Review), except atomic schema-cutover Sprints ([[lightweight-how-and-build]], [[commitments-and-dod]]). [source: RAW-01 §1.3, RAW-03 §1.2, RAW-06 §1.2, S33, S34 | as-of: 2026-12-12]
- On mid-Sprint requests (or via [[supporter-relay]]), append a `§3.1` card on `main` (`next`, blank `Size`, `Refinement`) and refresh `ScrumBoard.html` without changing Sprint scope unless asked. [source: RAW-02 §1.4, RAW-03 §1.2, RAW-10 §1.1, S33, S34 | as-of: 2026-12-13]

## Related nodes

- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `scrum/` & archive
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — DoD
- [[board-extraction]] (`artifacts/board-extraction.md`) — `§3.1` parsing
- [[terms-and-templates]] (`artifacts/terms-and-templates.md`) — templates
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — cards
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — `§2.2`
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — Review
