# IDEO-Scrum Knowledge Wiki Index

Complete catalog of `ideo-scrum-wiki` conventions. Read the matching `<domain>/<slug>.md` from this skill's base directory before acting.

## Where to start

- **Roles** — [[five-roles]], [[context-protection]], [[delegation-and-authority]], [[escalation-tiers]], [[stakeholder-review]], [[stakeholder-sandbox]].
- **Artifacts** — [[scrum-workspace]], [[commitments-and-dod]], [[product-log]], [[stateless-board]], [[board-extraction]].
- **Workflows** — [[stage-gates]], [[timed-waiting]], [[team-and-refinement]], [[lightweight-how-and-build]], [[increment-and-handback]], [[independent-test]], [[sprint-close-and-retro]], [[ideo-discovery-and-prototypes]], [[ideate-brainstorm-chain]].
- **Architecture** — [[dual-host-architecture]], [[dsh-runtime]], [[departures]].

## Roles & Authority

- [[five-roles]] (`roles/five-roles.md`) — Five roles, ordered kernel loading, Monorepo two-lane track entry, single-Master scope, and Developer bounds.
- [[context-protection]] (`roles/context-protection.md`) — SM context guard, `<= 30`-word briefs, tiered `Workflow`, candor, and review routing.
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — 100% SM delegable parity ceiling with PO, written handovers, and outward guards.
- [[escalation-tiers]] (`roles/escalation-tiers.md`) — L1/L2/L3 escalation bounds by PO intent, no-silence L3 hard stop, companion `second-opinion` (`advisor`) routing, and formative bounds.
- [[supporter-relay]] (`roles/supporter-relay.md`) — Zero-decision PO's secretary for optional static board snapshots, non-source chores, question routing, and verbatim relay.
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — Tier-1 read-only Stakeholder isolation, `§2.1` role cards, visibility bounds, and summoning rules.
- [[stakeholder-sandbox]] (`roles/stakeholder-sandbox.md`) — Tier-2 Hands-on Experiencer Stakeholders, mode switching, interactive `Test` bar, and 4 temp-sandbox redlines.

## Artifacts & Workspace

- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — Clean `<track>/scrum/` (zero archive files), `.ideo-scrum-tracks`, `docs/` & memory routing, and Git history / retained tags.
- [[commitments-and-dod]] (`artifacts/commitments-and-dod.md`) — Fixed `Commitment`, dual `Guardrail` DoD, `Risk` hook tables, Monorepo `.track`/`.fp` lock, and canonical reading.
- [[product-log]] (`artifacts/product-log.md`) — `ProductBacklog.md`: listen-first, `no-tbd`, `§2.2` map, flat `## 3` cards, and status/ID truth.
- [[stateless-board]] (`artifacts/stateless-board.md`) — Live single/multi-track `scrum-board-server.py` (`127.0.0.1`, `WatcherSnapshotState`) and offline `ScrumBoard.html` snapshots.
- [[board-extraction]] (`artifacts/board-extraction.md`) — `board-data` schema: short name, flat `## 3`, 3-col `How` `Done` ticks & attribution, 5 Gates, and legacy-halt errors.
- [[terms-and-templates]] (`artifacts/terms-and-templates.md`) — Pure 5-Gate skeletons, plain log names, 7 MIT methods, deviations, and frozen quotes.

## Workflows & Gates

- [[stage-gates]] (`workflows/stage-gates.md`) — Five Sprint Gates (incl. `Gate (Increment -> Test)`), five IDEO mode Gates, Goal reread, and Git scope.
- [[timed-waiting]] (`workflows/timed-waiting.md`) — Opt-in 5-min `CronCreate` soft-gate mode, `+1m` jitter shift, `CronDelete`, and hard circuit-breaker.
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — 1:1 branch binding, compact small Sprints, no end date, and empirical splitting.
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — Pre-`What` team/worktrees, optional `§2.1 Map`, free-form `§2.2`, and complexity `Size`.
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — Minimal 3-col `| Done | Slice | Actionable Plan |` `## 3. How` (col-1 `✓`, below-table notes) and on-demand `Ideate`.
- [[increment-and-handback]] (`workflows/increment-and-handback.md`) — Scoped `## 4. Increment`, per-file staging, handback, hard stop (`blank` Ch 5), and remediation (`untouched` Ch 5).
- [[session-handoff]] (`workflows/session-handoff.md`) — Disk logs as handoff ledger, `Now`/`Waiting`, staggered writes, `/compact`, and ad-hoc Daily Scrums.
- [[independent-test]] (`workflows/independent-test.md`) — Non-builder `## 5. Test`, shrink-not-skip probes, red-light gates, beyond-literal AC, and 3 ledgers.
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — Unified Sprint/IDEO Review closeout (retaining unapplied `ideo-*/` prototypes), PB refresh, `docs/` & Retro memory, and single `main` commit.
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — Inline vs `scrum/ideo-*/` `IdeoBacklog.md` (`### Proposal`), 5 mode Gates, and prototype-retaining closeout.
- [[ideate-brainstorm-chain]] (`workflows/ideate-brainstorm-chain.md`) — Outer taste-collision brainstorming, pure-problem-frame 3-method subagents, and 3-lens staggering.

## Architecture & Departures

- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — Zero-coupling split between `ideo-scrum` & `ideo-scrum-wiki`, `raws/` exclusion, and CC toggle.
- [[dsh-runtime]] (`architecture/dsh-runtime.md`) — DSH `Config.rules` toggle, `<= 480` catalog, `> 8,192 cp` chunking, turn-1 preload, and reloads.
- [[departures]] (`architecture/departures.md`) — Single intentional departure from Scrum/SGEP (`only-po-human`), word-for-word aligned with `README.md`.
