---
name: product-log
description: "Non-obvious operational rules for scrum/ProductBacklog.md: blank-page Empathize, no TBD, human-AI architecture map, and PBI status/number invariants."
aliases: ["one-product-log", "ProductBacklog.md", "blank-page", "no-tbd", "numbers-not-ranks", "status-lives-here", "architecture-map", "markdown-and-git-only state", "DoD authoring anti-patterns", "listen-first product log"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-02#1.4, RAW-02#2, RAW-03#1.1, RAW-03#1.2, RAW-03#2, RAW-04#1.1, RAW-06#1.2, RAW-08#1.5, SG2020, SGEP-2026.1, S28, S29, S30, S31, S33, S34, S35, S36, S37]
updated: "2026-12-12"
---

# Product Log (`scrum/ProductBacklog.md`) Rules

Each project keeps one living log at `scrum/ProductBacklog.md` (`product-backlog-template.md`, no header or gates), grounding commitments in actor needs and preventing PBI state drift.

```mermaid
flowchart TD
    INIT["Init ProductBacklog.md"] --> CLEAR{"Product & Goal clear?"}
    CLEAR -- "No (no TBD)" --> EMP["Empathize + Define"] --> SET["1.1, 1.2 & 1.3 DoD"]
    CLEAR -- "Yes" --> SET --> CTX["2.1 cards + 2.2 actor map"]
    CTX --> PBI["3.1 7-col PBIs (ID; Status; Size)"] --> SP["Sprint (sprint-NN-*/)"]
    SP -- "Review" --> REV["Done -> 3.2, open -> 3.1"] --> PBI
```

## Starting Clean and Blank-Page Discovery

- Keep one `scrum/ProductBacklog.md` per project (`one-product-log`): init from `product-backlog-template.md` or distill `README`/code/issues, holding state in Markdown/Git (no tracker sync) and filing fixes as small-Sprint PBIs ([[sprint-setup-and-splitting]]), not a `Product Goal`. [source: RAW-01 §1.1, RAW-03 §1.2, RAW-04 §1.1, S28 | as-of: 2026-12-12]
- Never write `TBD` (`no-tbd`) or placeholders when `§1.1`/`§1.2` is unclear (`blank-page`): pull `ideo-kernel` `Empathize` + `Define` first for human/AI needs, filing unknowns as PBIs or `scrum/ideo-<suffix>/` ([[ideo-discovery-and-prototypes]]). [source: RAW-03 §1.2, S28 | as-of: 2026-12-12]
- Listen to PO original intent first (`listen-first product log`), keeping `§1.1 Product` crisp on what it is, who it serves, and how it delivers while putting lists/bounds below ([[commitments-and-dod]]). [source: RAW-01 §1.3, RAW-03 §1.2, RAW-08 §1.5, SGEP-2026.1, S29, S36 | as-of: 2026-12-12]
- Hold one medium-term `§1.2 Product Goal` stating an observable target product state (reading full canonical `scrum-kernel` sources and `sprint-kernel`'s `end-state-goal.md` first, [[commitments-and-dod]]; no grab-bag; fulfill or abandon on evidence with a dated note below `§1.2` first), vision below and history in Git, no revision table. [source: RAW-01 §1.3, RAW-03 §1.2, SG2020, SGEP-2026.1, S29, S34, S35, S37 | as-of: 2026-12-12]
- Keep `§1.3 Definition of Done` selective ([[commitments-and-dod]]): bar bugs, open PBIs, role habits, disabled suites, or mixed axes from `Outcome Done`; limit `Output Done` to universal quality/secret hygiene, not `AGENTS.md`/Git. [source: RAW-01 §1.3, RAW-03 §1.2, SGEP-2026.1, S29, S36 | as-of: 2026-12-12]
- Trace existing repo facts and PBI origin commits before asking PO or opening a Sprint, batching true human decisions into one message with recommended defaults (`facts-then-questions`) and closing satisfied PBIs to `§3.2` on `main` ([[sprint-setup-and-splitting]]). [source: RAW-03 §1.2, RAW-04 §1.1, RAW-08 §1.5, S30 | as-of: 2026-12-12]

## Context Chapter Boundaries (`§§2.1–2.2`)

- Fill `§2.1 Stakeholders` with personas (`Who | What they want | When to summon`, plus optional `Perspective and boundary`) for [[stakeholder-review]], asking PO when blank. [source: RAW-02 §2, RAW-03 §1.2, S33, S34 | as-of: 2026-12-12]
- Draw `§2.2 Architecture` (`architecture-map`) as a top-level `flowchart TD` of human and AI actors across the experience, omitting module interfaces or internal design (`no-technical-design`). [source: RAW-03 §1.2 | as-of: 2026-12-12]

## PBI Ledger Invariants (`§§3.1–3.2`)

- Treat PBI IDs (`PBI-001`, ...) as permanent counters never renumbered or recycled (`numbers-not-ranks`), locating rows by ID, not lines; PO row order sets priority. [source: RAW-03 §1.2, SG2020, S31 | as-of: 2026-12-12]
- Store PBI `Status` solely in `ProductBacklog.md §3.1` (`status-lives-here`); Sprint logs cite `PBI-xxx` IDs without copying status. [source: RAW-03 §1.2 | as-of: 2026-12-12]
- Leave `Size` to Dev; use `§3.1` col 7 (`Refinement` / `精化`, was `Notes` until 2026-12-10) for decisions, origin, open points, `docs/`, and initial AC — leaving plans to `How` and Sprint scope/tests to `SprintBacklog.md §2.2` without repeating AC ([[team-and-refinement]]). [source: RAW-03 §1.1, RAW-03 §1.2, SGEP-2026.1, S34, S36 | as-of: 2026-12-12]
- Refresh `ProductBacklog.md` at Review ([[sprint-close-and-retro]]): move done items to `§3.2` as one-line index rows (`Source` -> `scrum/sprint/sprint-NN-<suffix>.md` for single-pass `Read`, [[terms-and-templates]], paraphrasing retired terms), return open items to `§3.1`, and prune stale text. [source: RAW-03 §1.2, RAW-06 §1.2, S28, S31, S36 | as-of: 2026-12-12]
- Hold `ProductBacklog.md` at zero diff in normal Dev worktrees (stage sync notes in `SprintBacklog.md` for SM at Review), except schema-cutover Sprints ([[lightweight-how-and-build]], [[commitments-and-dod]]) migrating headers atomically. [source: RAW-01 §1.3, RAW-03 §1.2, RAW-06 §1.2, S33, S34 | as-of: 2026-12-12]
- On mid-Sprint requests (or via [[supporter-relay]]), append to `ProductBacklog.md §3.1` on `main` (`next`, blank `Size`, `Refinement` notes) and refresh `ScrumBoard.html` without altering Sprint scope unless asked. [source: RAW-02 §1.4, RAW-03 §1.2, S33, S34 | as-of: 2026-12-12]

## Related nodes

- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `scrum/`
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — DoD
- [[terms-and-templates]] (`artifacts/terms-and-templates.md`) — sizing
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — cards
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — `§2.2`
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — Review
