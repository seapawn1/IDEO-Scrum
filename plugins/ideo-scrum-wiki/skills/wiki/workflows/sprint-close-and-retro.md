---
name: sprint-close-and-retro
description: "Unified Sprint and IDEO Review closeout (retaining unapplied ideo-*/ prototypes), ProductBacklog refresh, docs/ and Retro memory, and single commit to main."
aliases: ["review-at-close", "fresh-at-review", "retro-in-memory", "one-closing-commit", "disputed-points", "zero-residue migration check", "no-pick-no-write", "unified Sprint and IDEO closeout"]
sources: [RAW-01#1.2, RAW-02#1.4, RAW-03#1.1, RAW-03#1.2, RAW-04#1.1, RAW-05#1.1, RAW-05#1.3, RAW-06#1.2, RAW-06#2.1, RAW-06#2.2, RAW-07#1.3, RAW-10#1.2, RAW-11#1.1, RAW-11#1.2, RAW-11#1.3, RAW-12#1.3, S28, S29, S30, S31, S32, S33, S34, S35, S36, S37]
updated: "2026-12-24"
---

# Unified Sprint and IDEO Closeout: Review, Retro, and `main` Merge

After `Gate (Test -> Close)` or IDEO `Close` (no Ch 6/7), Sprint and standalone IDEO runs share one closeout: Review deletes the Sprint folder (or closed `IdeoBacklog.md` + merged branch, keeping unapplied `ideo-*/` prototypes), routes specs to `docs/`, and refreshes `ProductBacklog.md`; Retro logs lessons/dead ends to memory; one commit merges to `main` (no automatic tag).

```mermaid
flowchart TD
    G5["Gate (Test -> Close) / IDEO Close"] --> REV["Review: del Sprint dir or IdeoBacklog+branch<br/>(keep unapplied ideo-*/ prototypes), refresh PB & docs/"]
    REV --> RET["Retro: lessons & dead ends -> memory (0 if none)"]
    RET --> CMT["1 commit -> exit worktree -> merge main<br/>-> rm worktree/branch (optional tag; Supporter/on-demand board)"]
    CMT --> OUT{"Push authorized?"}
    OUT -- "No / timed-waiting" --> STOP["Stop on local main"]
    OUT -- "Yes" --> REL["Check origin/main tags, push/release"]
```

## Sprint and IDEO Review and Backlog Refresh (`review-at-close`)

- Run Review/Retro without Ch 6/7; only PO/SM summons a fresh Stakeholder ([[stakeholder-review]], [[stakeholder-sandbox]]), never the builder; post-merge findings become `ProductBacklog.md` PBIs ([[sprint-setup-and-splitting]]), not `main` patches. [RAW-04#1.1, RAW-06#1.2, RAW-11#1.1, S29, S31]
- At Sprint Review, delete active `<track>/scrum/sprint-NN-<suffix>/` (`scrum/...` on single-root/`.` track, incl. Sprint-internal prototypes, never sibling tracks' `scrum/`) with zero archive file or index ([[scrum-workspace]]; was `scrum/sprint/` + `README.md` until 2026-12-14), tracing history via Git commits and retained `sprint-*` tags. [RAW-05#1.1, RAW-05#1.3, RAW-06#1.2, RAW-11#1.1, RAW-12#1.3]
- Standalone `<track>/scrum/ideo-<suffix>/` runs (landed or abandoned) share this Review write-back, Retro memory, and single `main` commit: delete closed `IdeoBacklog.md`, its merged local `ideo-<suffix>` branch (preventing `board_check` branch ghost capsules), and applied/discarded items while **allowing unadopted/deferred unapplied prototypes (`prototype/*`) to remain in `ideo-<suffix>/`** until landed or retired (was whole-folder deletion of all `ideo-*/` prototypes until 2026-12-24; [[ideo-discovery-and-prototypes]]). [RAW-05#1.3, RAW-06#1.2, RAW-11#1.1, RAW-11#1.3, RAW-12#1.3]
- Refresh `<track>/scrum/ProductBacklog.md` (`fresh-at-review`, [[product-log]]): delete done cards, return open items, route specs to repo-root `docs/`, delete non-Sprint closed/rejected PBIs on `main` (commit rationale + memory note for dead ends), and prune stale text. [RAW-03#1.2, RAW-06#1.2, RAW-10#1.2, RAW-11#1.1, RAW-11#1.2, RAW-12#1.3]

## Retro Triage and Project Memory (`retro-in-memory`)

- Triage `disputed-points` via SM: file follow-ups as PBIs, durable refs in `docs/`, and universal bars in `§1.3` DoD on confirmation. [RAW-06#2.1, RAW-11#1.2]
- Save cross-Sprint/IDEO lessons and rejected/abandoned negative results as standalone memory files (symptom, cause, practice, index hook; wait for PO picks when undelegated, `no-pick-no-write`, while `"up to merge main"` covers Review + Retro before pausing on local `main`, [[delegation-and-authority]]) — never per-Sprint bundles or `CLAUDE.md`/`AGENTS.md`, zero if none. [RAW-01#1.2, RAW-03#1.1, RAW-06#2.1, RAW-11#1.2, S30, S33, S34]

## Closing Commit and Outward Boundary (`one-closing-commit`)

- On migrations (`zero-residue migration check`), verify zero stale hits (delete old folders, split retired check tokens, paraphrase logs) and scan diffs for leaked URLs, secrets, or private paths. [RAW-06#2.2, RAW-10#1.2, RAW-11#1.1, S30]
- Combine in-repo Review and Retro edits in one closing commit without copying memory in, keeping `CHANGELOG.md` and version bumps separate. [RAW-06#2.2, S28, S29, S35]
- In `.claude/worktrees/`, stop jobs, archive child Dev sessions (active `cwd` locks `git worktree remove`; clean aborted ones from `main`), unlink junctions, verify no host profile targets it, exit to `main`, and ff-merge. [RAW-06#2.2, RAW-07#1.3, S29, S30, S31, S32, S34]
- Merge to `main` with no automatic `sprint-*` tag by default, tagging only when PO explicitly requests one (was automatic `sprint-NN-<suffix>` tag until 2026-12-22); retain all existing and PO-requested `sprint-*` tags (never `git tag -d`), read deleted logs via `git log --all -p -- "<track>/scrum/sprint-NN-*/SprintBacklog.md"` (or `<tag>~1:...`), delete worktree/branch ([[stateless-board]]), and leave any single-root/`.` `ScrumBoard.html` refresh to [[supporter-relay]] or on-demand requests. [RAW-02#1.4, RAW-06#2.2, RAW-07#1.3, RAW-11#1.1, RAW-11#1.3, RAW-12#1.3, S34, S35, S36, S37]
- Never `git push` or release without authorization (blocked under [[timed-waiting]]); when authorized, check `origin/main` tags ([[delegation-and-authority]]), scan `origin/main..HEAD` for secrets, confirm via `git ls-remote`, and update local hosts safely (back up DSH `desktop` manifests). [RAW-01#1.2, RAW-06#2.2, S33, S35]

## Related nodes

- [[stage-gates]] (`workflows/stage-gates.md`) — Gate 5
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `scrum/`
- [[product-log]] (`artifacts/product-log.md`) — refresh
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — IDEO
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — push
