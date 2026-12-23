# IDEO-Scrum Knowledge Wiki Index

Complete catalog of `ideo-scrum-wiki` conventions. Read the matching `<domain>/<slug>.md` from this skill's base directory before acting.

## Where to start

- **Roles** — [[five-roles]], [[context-protection]], [[delegation-and-authority]], [[second-opinion]].
- **Artifacts** — [[scrum-workspace]], [[commitments-and-dod]], [[product-log]], [[stateless-board]], [[board-extraction]].
- **Workflows** — [[stage-gates]], [[timed-waiting]], [[team-and-refinement]], [[lightweight-how-and-build]], [[increment-and-handback]], [[independent-test]], [[sprint-close-and-retro]], [[ideo-discovery-and-prototypes]].
- **Architecture** — [[dual-host-architecture]], [[dsh-runtime]], [[departures]].

## Roles & Authority

- [[five-roles]] (`roles/five-roles.md`) — Five roles, ordered kernel loading, Monorepo two-lane track entry, single-Master scope, and Developer bounds.
- [[context-protection]] (`roles/context-protection.md`) — SM context guard, `<= 30`-word briefs, tiered `Workflow`, candor, and review routing.
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — 100% SM delegable parity ceiling with PO, written handovers, and outward guards.
- [[second-opinion]] (`roles/second-opinion.md`) — Self-contained bias-free `stakeholder` second opinions, SGEP personas, strong reasoning tiers, and L1/L2/L3 escalation bounds.
- [[supporter-relay]] (`roles/supporter-relay.md`) — Zero-decision PO's secretary for non-source chores, question routing, and verbatim relay.
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — Read-only Stakeholder isolation, `§2.1` role cards, and Review summoning.

## Artifacts & Workspace

- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — Clean `<track>/scrum/` (zero archive files), `.ideo-scrum-tracks`, `docs/` & memory routing, and Git history / retained tags.
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — Fixed `Commitment`, dual `Guardrail` DoD, `Risk` hook tables, Monorepo `.track`/`.fp` lock, and canonical reading.
- [[product-log]] (`artifacts/product-log.md`) — `ProductBacklog.md`: listen-first, `no-tbd`, `§2.2` map, flat `## 3` cards, and status/ID truth.
- [[stateless-board]] (`artifacts/stateless-board.md`) — Offline `ScrumBoard.html` template copy, JSON injection, active discovery, and DOM safety.
- [[board-extraction]] (`artifacts/board-extraction.md`) — `board-data` schema: short name, flat `## 3`, 2-col `How` ticks, 5 Gates, and legacy-halt errors.
- [[terms-and-templates]] (`artifacts/terms-and-templates.md`) — Pure 5-Gate skeletons, plain log names, 7 MIT methods, deviations, and frozen quotes.

## Workflows & Gates

- [[stage-gates]] (`workflows/stage-gates.md`) — Five Sprint Gates (incl. `Gate (Increment -> Test)`), five IDEO mode Gates, Goal reread, and Git scope.
- [[timed-waiting]] (`workflows/timed-waiting.md`) — Opt-in 5-min `CronCreate` soft-gate mode, `+1m` jitter shift, `CronDelete`, and hard circuit-breaker.
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — 1:1 branch binding, compact small Sprints, no end date, and empirical splitting.
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — Pre-`What` team/worktrees, optional `§2.1 Map`, free-form `§2.2`, and complexity `Size`.
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — Minimal 2-col `| Slice | Actionable Plan |` `## 3. How` (`✓ ` ticks) and on-demand `Ideate`.
- [[increment-and-handback]] (`workflows/increment-and-handback.md`) — Scoped `## 4. Increment`, per-file staging, handback, hard stop (`blank` Ch 5), and remediation (`untouched` Ch 5).
- [[session-handoff]] (`workflows/session-handoff.md`) — Disk logs as handoff ledger, `Now`/`Waiting`, staggered writes, `/compact`, and ad-hoc Daily Scrums.
- [[independent-test]] (`workflows/independent-test.md`) — Non-builder `## 5. Test`, shrink-not-skip probes, red-light gates, beyond-literal AC, and 3 ledgers.
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — Unified Sprint/IDEO Review folder deletion, PB refresh, `docs/` & Retro memory, and single commit to `main` (optional tag).
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — Inline vs `scrum/ideo-*/` concise `IdeoBacklog.md` + subfolders, 5 mode Gates, isolated `Ideate`, and disposable prototypes.

## Architecture & Departures

- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — Zero-coupling split between `ideo-scrum` & `ideo-scrum-wiki`, `raws/` exclusion, and CC toggle.
- [[dsh-runtime]] (`architecture/dsh-runtime.md`) — DSH `Config.rules` toggle, `<= 480` catalog, `> 8,192 cp` chunking, turn-1 preload, and reloads.
- [[departures]] (`architecture/departures.md`) — Single intentional departure from Scrum/SGEP (`only-po-human`), word-for-word aligned with `README.md`.
