# IDEO-Scrum Knowledge Wiki Index

Catalog of working conventions for `ideo-scrum-wiki`. Read the matching `<domain>/<slug>.md` node from this skill's base directory before acting on its topic.

## Where to start

- **Roles & authority** — Start at [[five-roles]] (`roles/five-roles.md`) for role scope and kernel loading, [[context-protection]] (`roles/context-protection.md`) for Master orchestration, and [[delegation-and-authority]] (`roles/delegation-and-authority.md`) for 100% delegable parity.
- **Workspace & artifacts** — Start at [[scrum-workspace]] (`artifacts/scrum-workspace.md`) for `scrum/` layout, [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) for hook tables, [[product-log]] (`artifacts/product-log.md`) for `ProductBacklog.md`, and [[stateless-board]] (`artifacts/stateless-board.md`) for `ScrumBoard.html`.
- **Workflows & Gates** — Start at [[stage-gates]] (`workflows/stage-gates.md`) and [[timed-waiting]] (`workflows/timed-waiting.md`) for stage permissions, [[team-and-refinement]] (`workflows/team-and-refinement.md`) and [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) for Planning/build, [[independent-test]] (`workflows/independent-test.md`) and [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) for Test/closeout, and [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) for IDEO modes.
- **Host toggles & departures** — Start at [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) for zero-coupling toggles and [[departures]] (`architecture/departures.md`) for our single SGEP departure.

## Roles & Authority

- [[five-roles]] (`roles/five-roles.md`) — Five role identities, ordered kernel loading on entry, single-Master project scope, and Developer execution bounds.
- [[context-protection]] (`roles/context-protection.md`) — Scrum Master context protection, `<= 30`-word artifact-led dispatch, and five-mode verification routing.
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — 100% parity between the Master's delegable ceiling and the Product Owner, written handovers, and outward guards.
- [[supporter-relay]] (`roles/supporter-relay.md`) — Zero-decision Supporter rules for non-source chores, Master question routing, and verbatim `PO (via Supporter)` relay.
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — Read-only Stakeholder subagent isolation, `ProductBacklog.md §2.1` role-card boundaries, and Review summoning.

## Artifacts & Workspace

- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — Clean `scrum/` layout, 1-to-1 active Sprint folders, peer `scrum/ideo-*/` folders, `scrum/sprint/` archive, and `docs/` boundary.
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — Fixed `Commitment`, dual `Guardrail` DoD, and `Risk` hook tables plus mandatory canonical reading before Goal drafting.
- [[product-log]] (`artifacts/product-log.md`) — `scrum/ProductBacklog.md` rules: blank-page `Empathize` + `Define` (`no-tbd`), `§2.2` actor map, PBI IDs, and sole `§3.1` status truth.
- [[stateless-board]] (`artifacts/stateless-board.md`) — Offline mechanical derivation of `scrum/ScrumBoard.html` from active workspace and local branch logs, ignoring `scrum/sprint/`.
- [[terms-and-templates]] (`artifacts/terms-and-templates.md`) — Zero-comment L0 templates, plain log names, intentional deviation notes, file-first review, and frozen verbatim quotes.

## Workflows & Gates

- [[stage-gates]] (`workflows/stage-gates.md`) — Four Sprint Gates, four IDEO mode Gates, `Sprint Goal` reread checks, inline Git reach, and the ungated `Increment -> Test` handoff.
- [[timed-waiting]] (`workflows/timed-waiting.md`) — Opt-in 5-minute `CronCreate` soft-gate mode, `+1m` jitter shift, `CronDelete` cancellation, and irreversible circuit-breaker.
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — 1-to-1 Sprint-to-branch binding, compact small Sprints, no calendar end date, and empirical Sprint splitting.
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — Pre-`What` team and native Git worktree spin-up by the Master, optional pure `§2.1 Map`, and free-form `§2.2 Refinement`.
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — Table-free emergent `## 3. How`, on-demand `Ideate`, scoped `## 4. Increment` builds with handback, and hard stop before `## 5. Test`.
- [[session-handoff]] (`workflows/session-handoff.md`) — Markdown logs as the sole handoff ledger, live `Now` and `Waiting for PO` headers, staggered writes, and ad-hoc Daily Scrums.
- [[independent-test]] (`workflows/independent-test.md`) — Non-builder `## 5. Test` orchestration, frozen `§2.2` pass bars, mutation checks, runtime probes, and three-ledger evidence.
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — Sprint Review compression into `scrum/sprint/`, `ProductBacklog.md` refresh, project-memory Retro, and single closing commit.
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — Inline vs `scrum/ideo-<suffix>/` five-mode discovery, dual `POV` + `HMW`, isolated `Ideate`, disposable prototypes, and deletion on closeout.

## Architecture & Departures

- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — Zero-reverse-reference split between `ideo-scrum` and `ideo-scrum-wiki`, physical `/plugin` and DSH `Config.rules` toggles, and `< 8,192` cp chunks.
- [[departures]] (`architecture/departures.md`) — The single intentional departure from official Scrum/SGEP guides (`only-po-human`), aligned word for word with `README.md`.
