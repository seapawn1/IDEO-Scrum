# The Product Log

Covers non-obvious rules for `scrum/ProductBacklog.md` (created from `ideo-scrum`'s `product-backlog-template.md`): starting from a blank page (`blank-page`), keeping DoD and architecture clean (`dod-in-product-log`, `architecture-map`), and managing PBI rows (`numbers-not-ranks`, `status-lives-here`, `refine-in-sprint`).

```mermaid
flowchart TD
    START["Create single scrum/ProductBacklog.md (no header > line, no stage gates)"] --> CHECK{"Can Product & observable<br/>Product Goal be stated?"}
    CHECK -- "Not yet (never write TBD)" --> EMP["Run IDEO Empathize + Define<br/>(1-2 methods inline, multi-step in scrum/ideo-*/)"]
    EMP --> FILL["Fill 1.1 Product, 1.2 Product Goal & 1.3 Outcome/Output Done"]
    CHECK -- "Clear" --> FILL
    FILL --> CTX["2.1 Stakeholder role cards + 2.2 top-level flowchart TD (human & AI actors, no code design)"]
    CTX --> PBI["3.1 7-column PBIs (unique IDs are counts not ranks; sole owner of Status; Dev sizes)"]
    PBI -- "Open Sprint: finish refinement in SprintBacklog 2.2" --> SP["Run Sprint in scrum/sprint-NN-*/"]
    SP -- "Sprint Review refresh" --> FRESH["Move done to 3.2 (linking sprint/sprint-NN-*.md), return unfinished to 3.1, prune stale prose"]
    FRESH --> PBI
```

## Starting from a Blank Page (`blank-page`, `facts-then-questions`)

- For an existing codebase, distill `scrum/ProductBacklog.md` from `README`, source layout, issues, and active plans while leaving history to Git.
- If `1.1 Product` or `1.2 Product Goal` cannot yet be written clearly, Empathize has not gone far enough: pull in `ideo-kernel` (`Empathize` and `Define` modes, optionally pressure-testing candidate goals with `sprint-kernel`'s `end-state-goal` and `risk-questions` methods) instead of writing `TBD` (`no-tbd`). Record 1–2 methods inline in `Refinement`, or open `scrum/ideo-<suffix>/IdeoBacklog.md` for deeper discovery (`details/ideo-ending.md`).
- Look up repository facts yourself before asking; batch genuine Product Owner questions into one numbered message with a recommended answer per item (`facts-then-questions`).

## Sections `1.3`, `2.1`, `2.2`, and `3.1–3.2` (`numbers-not-ranks`, `status-lives-here`)

- **`1.3 Definition of Done`**: include only precise, product-wide `Outcome Done` signals and `Output Done` standards; put single-item or experimental criteria in that item's acceptance criteria.
- **`2.1 Stakeholders` and `2.2 Architecture`**: each `2.1` row defines one outside role card for `stakeholder` reviews; `2.2` maps top-level actor-to-outcome flow (including AI actors) without internal module or API specifications (`no-technical-design`).
- **`3.1 Current items` non-obvious invariants**:
  - `#` (`PBI-001`, `PBI-002`, …): unique monotonic enumeration only — never renumber to encode priority (`numbers-not-ranks`); order rows explicitly when ranking matters.
  - `Status`: **lives exclusively in `ProductBacklog.md` `3.1`** (`waiting`, `in Sprint NN`, `later`); `SprintBacklog.md` cites `PBI-xxx` IDs without duplicating status columns (`status-lives-here`).
  - `Size`: estimated by Product Developers (by coupling surface and verification scope rather than human fatigue hours; split oversized items during refinement).
  - `Refinement`: holds origin, open questions, and draft acceptance criteria; final refinement settles in `SprintBacklog.md` `2.2` (`refine-in-sprint`) without copying criteria already recorded here (`acceptance-written-once`). Large lasting design or reference documents belong under repo-root `docs/` and are linked from `Refinement`, never stored inside `scrum/`.
