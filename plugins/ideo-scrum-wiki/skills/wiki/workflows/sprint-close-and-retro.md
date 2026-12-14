---
name: sprint-close-and-retro
description: "Sprint Review folder deletion and ProductBacklog refresh, docs/ and memory routing, standalone Retro memory, and single closing commit keeping sprint-* tags."
aliases: ["review-at-close", "fresh-at-review", "retro-in-memory", "one-closing-commit", "disputed-points", "zero-residue migration check", "no-pick-no-write"]
sources: [RAW-01#1.2, RAW-03#1.1, RAW-03#1.2, RAW-04#1.1, RAW-05#1.1, RAW-05#1.3, RAW-06#1.2, RAW-06#2.1, RAW-06#2.2, RAW-07#1.3, RAW-10#1.2, RAW-11#1.1, RAW-11#1.2, S28, S29, S30, S31, S32, S33, S34, S35, S36, S37]
updated: "2026-12-14"
---

# Sprint Closeout: Review Cleanup, Retro Memory, and Retained `sprint-*` Tags

After `Gate (Test -> Close)` (no ch 6/7), Review deletes the Sprint folder, routes specs to `docs/`, and refreshes `ProductBacklog.md`; Retro saves lessons/dead ends to memory; one commit merges and retains a `sprint-*` tag.

```mermaid
flowchart TD
    G5["Gate (Test -> Close)"] --> REV["Review: delete active folder & prototypes,<br/>refresh PB, route specs to docs/"]
    REV --> RET["Retro: save lessons & dead-end PBI<br/>negative results to memory (0 if none)"]
    RET --> CMT["1 closing commit -> exit worktree -> merge main<br/>-> keep sprint-* tag -> rm worktree/branch -> board"]
    CMT --> OUT{"Outward push authorized?"}
    OUT -- "No (or timed-waiting)" --> STOP["Stop on local main"]
    OUT -- "Yes" --> REL["Check origin/main tags, push / release"]
```

## Sprint Review Cleanup and Backlog Refresh (`review-at-close`, `fresh-at-review`)

- Run Review/Retro without ch 6/7; only PO/SM summons a fresh `stakeholder` ([[stakeholder-review]]), never the builder; post-merge findings become `ProductBacklog.md` PBIs ([[sprint-setup-and-splitting]]), not `main` patches. [source: RAW-04 §1.1, RAW-06 §1.2, RAW-11 §1.1, S29, S31 | as-of: 2026-12-14]
- Delete `scrum/sprint-NN-<suffix>/` and Sprint prototypes directly at Review with zero archive file or index (`review-at-close`, [[scrum-workspace]]; was `scrum/sprint/sprint-NN-<suffix>.md` + `README.md` until 2026-12-14), tracing history via Git commits and the retained `sprint-NN-<suffix>` annotated tag. [source: RAW-05 §1.1, RAW-06 §1.2, RAW-11 §1.1 | as-of: 2026-12-14]
- When closing a landed or retired `scrum/ideo-<suffix>/` alongside the Sprint, run Review write-back + Retro memory capture and delete `scrum/ideo-<suffix>/` with zero IDEO `.md` archive ([[ideo-discovery-and-prototypes]]). [source: RAW-05 §1.3, RAW-06 §1.2 | as-of: 2026-12-12]
- Refresh `ProductBacklog.md` (`fresh-at-review`, [[product-log]]): delete done `§3.1` cards, return open items, route specs to `docs/`, delete non-Sprint closed/rejected PBIs on `main` (commit rationale + memory note for dead ends; was `ProductBacklog.md §3.2` until 2026-12-13; was `scrum/sprint/README.md` until 2026-12-14), prune stale text. [source: RAW-03 §1.2, RAW-06 §1.2, RAW-10 §1.2, RAW-11 §1.1, RAW-11 §1.2 | as-of: 2026-12-14]

## Retrospective Triage and Atomic Project Memory (`retro-in-memory`, `disputed-points`)

- Triage disputed/deep points via SM (`disputed-points`): file follow-ups as `ProductBacklog.md` PBIs, lasting references in repo-root `docs/`, and universal bars in `§1.3` DoD on confirmation. [source: RAW-06 §2.1, RAW-11 §1.2 | as-of: 2026-12-14]
- Save only high-leverage cross-Sprint lessons and negative results of rejected/abandoned PBIs (preventing repeat dead ends) as standalone project-memory files (`retro-in-memory`: symptom + cause + practice + index hook; wait for PO picks when un-delegated, `no-pick-no-write`, while `"up to merge main"` covers Review cleanup and Retro memory before pausing on local `main`, [[delegation-and-authority]]) — never per-Sprint bundles or `CLAUDE.md`/`AGENTS.md`, zero if none. [source: RAW-01 §1.2, RAW-03 §1.1, RAW-06 §2.1, RAW-11 §1.2, S30, S33, S34 | as-of: 2026-12-14]

## Six-Step Single Closing Commit and Outward Boundary (`one-closing-commit`)

- Before path/name migrations (`zero-residue migration check`), verify zero stale live hits (deleting old folders, splitting retired check tokens, paraphrasing logs) and scan diffs for leaked URLs, secrets, or private paths. [source: RAW-06 §2.2, RAW-10 §1.2, RAW-11 §1.1, S28, S30, S31 | as-of: 2026-12-14]
- Combine in-repo Review and Retro edits into one closing commit (`one-closing-commit`) without copying external memory into the repo, keeping `CHANGELOG.md` and version bumps separate. [source: RAW-06 §2.2, S28, S29, S35 | as-of: 2026-12-12]
- In `.claude/worktrees/`, stop jobs and archive child Dev sessions first (active `cwd` locks `git worktree remove`; clean aborted worktrees from `main`), unlink temp junctions, verify no host profile targets it, exit to `main`, ff-merge, create and retain annotated tag `sprint-NN-<suffix>` with `-m` stating Sprint Goal and closed PBI IDs (for `git tag -n` lookup & PBI `max + 1`; never `git tag -d`; read deleted final logs via `<tag>~1:scrum/<tag>/SprintBacklog.md` or `git show <tag> -- scrum/<tag>/`), remove worktree/branch ([[stateless-board]] sees `refs/heads/sprint-*` until deleted), and refresh `main`'s `scrum/ScrumBoard.html`. [source: RAW-06 §2.2, RAW-07 §1.3, RAW-11 §1.1, S29, S30, S31, S32, S34, S35, S36, S37 | as-of: 2026-12-14]
- Never `git push` or release without explicit authorization (blocked under [[timed-waiting]]); when authorized, check `origin/main` tags against reuse ([[delegation-and-authority]]), scan `origin/main..HEAD` for secrets, confirm via `git ls-remote`, and update local hosts non-destructively (backing up DSH `desktop` manifests). [source: RAW-01 §1.2, RAW-06 §2.2, S33, S35 | as-of: 2026-12-12]

## Related nodes

- [[stage-gates]] (`workflows/stage-gates.md`) — `Gate (Test -> Close)`
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — clean `scrum/` layout
- [[product-log]] (`artifacts/product-log.md`) — `fresh-at-review`
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — IDEO closeout
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — release guards
