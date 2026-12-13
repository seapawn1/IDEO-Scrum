# IDEO-Scrum Knowledge Wiki Index

Single complete catalog of `ideo-scrum-wiki` working conventions. Read the matching `<domain>/<slug>.md` node from this skill's base directory before acting.

## Where to start

- **Roles & authority** — [[five-roles]] (`roles/five-roles.md`) for role scope and kernel loading, [[context-protection]] (`roles/context-protection.md`) for Master orchestration, [[delegation-and-authority]] (`roles/delegation-and-authority.md`) for 100% delegable parity.
- **Workspace & artifacts** — [[scrum-workspace]] (`artifacts/scrum-workspace.md`) for `scrum/` layout, [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) for hook tables, [[product-log]] (`artifacts/product-log.md`) for chunked `ProductBacklog.md`, [[stateless-board]] (`artifacts/stateless-board.md`) & [[board-extraction]] (`artifacts/board-extraction.md`) for `ScrumBoard.html`.
- **Workflows & Gates** — [[stage-gates]] (`workflows/stage-gates.md`) & [[timed-waiting]] (`workflows/timed-waiting.md`) for stage permissions, [[team-and-refinement]] (`workflows/team-and-refinement.md`) & [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) for Planning/build, [[independent-test]] (`workflows/independent-test.md`) & [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) for Test/closeout, [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) for IDEO modes.
- **Host toggles & departures** — [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) for zero-coupling toggles and [[departures]] (`architecture/departures.md`) for our single SGEP departure.

## Roles & Authority

- [[five-roles]] (`roles/five-roles.md`) — Five role identities, ordered kernel loading on entry, single-Master project scope, and Developer execution bounds.
- [[context-protection]] (`roles/context-protection.md`) — Scrum Master context guard, `<= 30`-word dispatch, complexity-tiered `Workflow` orchestration, candor-over-sycophancy, and five-mode verification.
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — 100% parity between the Master's delegable ceiling and the PO, written handovers, and outward guards.
- [[supporter-relay]] (`roles/supporter-relay.md`) — Zero-decision PO's secretary Supporter rules for non-source chores, Master question routing, and verbatim PO relay.
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — Read-only Stakeholder subagent isolation, `ProductBacklog.md §2.1` role-card boundaries, and Review summoning.

## Artifacts & Workspace

- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — Clean `scrum/` layout, active Sprint & peer `scrum/ideo-*/` folders, `scrum/sprint/` archive + `README.md` index, and `docs/` boundary.
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — Fixed `Commitment`, dual `Guardrail` DoD, and `Risk` hook tables plus mandatory canonical reading before Goal drafting.
- [[product-log]] (`artifacts/product-log.md`) — `ProductBacklog.md` rules: listen-first drafting, `Empathize` + `Define` (`no-tbd`), `§2.2` actor map, chunked `§3.1` cards (no inline archive), and status truth.
- [[stateless-board]] (`artifacts/stateless-board.md`) — Offline `ScrumBoard.html` template copy, JSON injection, workspace/branch discovery, `scrum/sprint/README.md` count, and DOM/symlink safety.
- [[board-extraction]] (`artifacts/board-extraction.md`) — Mechanical `board-data` extraction for short product name, chunked `§3.1`, 2-col `How` `✓ ` ticks, 5 Sprint & 5 IDEO Gates, `Waiting`, and strict legacy errors.
- [[terms-and-templates]] (`artifacts/terms-and-templates.md`) — Zero-comment 5-Gate L0 templates, 7 `MIT` methods across kernels, plain log names, deviation notes, file-first review, and frozen quotes.

## Workflows & Gates

- [[stage-gates]] (`workflows/stage-gates.md`) — Five explicit Sprint Gates (including `Gate (Increment -> Test)`), five IDEO mode Gates, `Sprint Goal` reread checks, and inline Git reach.
- [[timed-waiting]] (`workflows/timed-waiting.md`) — Opt-in 5-minute `CronCreate` soft-gate mode, `+1m` jitter shift, `CronDelete` cancellation, and irreversible circuit-breaker.
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — 1-to-1 Sprint-to-branch binding, compact small Sprints, no calendar end date, and empirical Sprint splitting.
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — Pre-`What` team/worktree spin-up, optional `§2.1 Map`, and free-form `§2.2 Refinement` with complexity-based PBI `Size` (never session count).
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — Minimal 2-col `| Slice | Actionable Plan |` `## 3. How` (leading `✓ ` in col 1), split commits, scoped `## 4. Increment`, and pre-Test hard stop.
- [[session-handoff]] (`workflows/session-handoff.md`) — Disk logs as sole handoff ledger, live `Now`/`Waiting for PO`, staggered writes, targeted `/compact`, zero busy-session pings, and ad-hoc Daily Scrums.
- [[independent-test]] (`workflows/independent-test.md`) — Non-builder `## 5. Test` after `Gate (Increment -> Test)`, shrink-not-skip probes, red-light mutation gates, beyond-literal AC review, and three-ledger evidence.
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — Sprint Review compression into `scrum/sprint/`, `README.md` + `ProductBacklog.md` refresh, project-memory Retro, and single closing commit.
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — Inline vs `scrum/ideo-<suffix>/` five-mode discovery with five explicit mode Gates, isolated `Ideate`, disposable prototypes, and closeout deletion.

## Architecture & Departures

- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — Zero-reverse-reference split between `ideo-scrum` and `ideo-scrum-wiki`, `/plugin` & DSH `Config.rules` toggles, and `< 8,192` cp chunks.
- [[departures]] (`architecture/departures.md`) — The single intentional departure from official Scrum/SGEP guides (`only-po-human`), aligned word for word with `README.md`.
