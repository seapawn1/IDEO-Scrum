---
name: sprint-close-and-retro
description: "Sprint Review archival into scrum/sprint/, ProductBacklog refresh, standalone project-memory Retro entries, and six-step single closing commit."
aliases: ["review-at-close", "fresh-at-review", "retro-in-memory", "one-closing-commit", "disputed-points", "zero-residue migration check", "no-pick-no-write"]
sources: [RAW-01#1.2, RAW-03#1.1, RAW-03#1.2, RAW-04#1.1, RAW-05#1.1, RAW-05#1.3, RAW-06#1.2, RAW-06#2.1, RAW-06#2.2, RAW-07#1.3, SG2020, SGEP-2026.1, S28, S29, S30, S31, S32, S33, S34, S35, S36, S37]
updated: "2026-12-12"
---

# Sprint Closeout: Review Archive, Retro Memory, and Single Closing Commit

Review and Retrospective run after `Gate (Test -> Close)` — never chapters 6 or 7 in `SprintBacklog.md`. Review archives into `scrum/sprint/sprint-NN-<suffix>.md` and refreshes `scrum/ProductBacklog.md`; Retro saves standalone lessons to project memory; one closing commit merges and tags `main`.

```mermaid
flowchart TD
    G4["Gate (Test -> Close)"] --> REV["Review: archive to scrum/sprint/,<br/>delete active folder & refresh ProductBacklog.md"]
    REV --> RET["Retro: triage points & save lessons<br/>to project memory (0 if none)"]
    RET --> CMT["One closing commit -> exit worktree -> merge main<br/>-> tag -> remove worktree/branch -> refresh board"]
    CMT --> OUT{"Outward push authorized?"}
    OUT -- "No (or timed-waiting)" --> STOP["Stop on local main"]
    OUT -- "Yes" --> REL["Check origin/main tags, push / release"]
```

## Sprint Review Compression and Backlog Refresh (`review-at-close`, `fresh-at-review`)

- Run Review and Retro without chapters 6 or 7 in `SprintBacklog.md`; at Review, only PO or SM summons a fresh `stakeholder` subagent ([[stakeholder-review]]), never the builder, and post-merge critique findings go into `scrum/ProductBacklog.md` as a new PBI ([[sprint-setup-and-splitting]]) rather than out-of-Sprint `main` patches or archive edits. [source: RAW-04 §1.1, RAW-06 §1.2, S29, S31 | as-of: 2026-12-12]
- Compress `scrum/sprint-NN-<suffix>/SprintBacklog.md` into key decisions, pivots, and test evidence while keeping commitments and signed Gates verbatim, save to `scrum/sprint/sprint-NN-<suffix>.md` ([[scrum-workspace]]), and delete `scrum/sprint-NN-<suffix>/` plus Sprint-attached prototypes (`review-at-close`). [source: RAW-05 §1.1, RAW-06 §1.2 | as-of: 2026-12-12]
- When closing a landed or retired `scrum/ideo-<suffix>/` run alongside the Sprint, run its Review write-back and Retro memory capture and delete `scrum/ideo-<suffix>/` with zero archived IDEO `.md` files ([[ideo-discovery-and-prototypes]]). [source: RAW-05 §1.3, RAW-06 §1.2 | as-of: 2026-12-12]
- Refresh `scrum/ProductBacklog.md` (`fresh-at-review`, [[product-log]]): move done items to `§3.2 Done and closed` (`Source` linking `scrum/sprint/sprint-NN-<suffix>.md`), return unfinished items to `§3.1`, and prune stale text. [source: RAW-03 §1.2, RAW-06 §1.2 | as-of: 2026-12-12]

## Retrospective Triage and Atomic Project Memory (`retro-in-memory`, `disputed-points`)

- Triage disputed or deeper-study points via SM (`disputed-points`): file follow-up work as PBIs in `scrum/ProductBacklog.md`, lasting references in repo-root `docs/`, and universal bars in `ProductBacklog.md §1.3` DoD on confirmation. [source: RAW-06 §2.1 | as-of: 2026-12-12]
- Save only high-leverage cross-Sprint lessons from Sprint or IDEO Retrospectives as standalone project-memory files (`retro-in-memory`, symptom + root cause + next-time practice + one-line index hook; wait for PO picks when un-delegated, `no-pick-no-write`, while `"up to merge main"` delegation covers Review archival and Retro memory before pausing on local `main`, [[delegation-and-authority]]) — never per-Sprint bundles or `CLAUDE.md`/`AGENTS.md`, and zero if none emerged. [source: RAW-01 §1.2, RAW-03 §1.1, RAW-06 §2.1, S30, S33, S34 | as-of: 2026-12-12]

## Six-Step Single Closing Commit and Outward Boundary (`one-closing-commit`)

- Before committing path/name migrations (`zero-residue migration check`), verify zero stale matches on live paths — deleting obsolete folders rather than adding exemptions, splitting retired tokens in check scripts, and paraphrasing retired tokens in `§3.2` and logs — and scan diffs for leaked URLs, credentials, tokens, or private paths. [source: RAW-06 §2.2, S28, S30, S31 | as-of: 2026-12-12]
- Combine in-repo Review and Retro edits into one closing commit (`one-closing-commit`) without copying external memory into the repo, keeping `CHANGELOG.md` and version bumps in separate commits. [source: RAW-06 §2.2, S28, S29, S35 | as-of: 2026-12-12]
- In `.claude/worktrees/`, stop background jobs and archive child Dev sessions first (active `cwd` locks `git worktree remove`; clean aborted worktrees from `main` too), unlink temp junctions, verify no host profile targets the worktree, exit to `main`, fast-forward merge, create annotated tag `sprint-NN-<suffix>`, remove worktree and branch ([[stateless-board]] sees `refs/heads/sprint-*` until deleted), and refresh `main`'s `scrum/ScrumBoard.html`. [source: RAW-06 §2.2, RAW-07 §1.3, S29, S30, S31, S32, S34, S35, S36, S37 | as-of: 2026-12-12]
- Never `git push` or release without explicit authorization (blocked under [[timed-waiting]]); when authorized, check `origin/main` tags against reuse ([[delegation-and-authority]]), scan `origin/main..HEAD` for secrets, confirm refs via `git ls-remote`, and update local hosts non-destructively (backing up DSH `desktop` manifests). [source: RAW-01 §1.2, RAW-06 §2.2, S33, S35 | as-of: 2026-12-12]

## Related nodes

- [[stage-gates]] (`workflows/stage-gates.md`) — `Gate (Test -> Close)`
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `scrum/sprint/`
- [[product-log]] (`artifacts/product-log.md`) — `fresh-at-review`
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — IDEO closeout
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — release guards
