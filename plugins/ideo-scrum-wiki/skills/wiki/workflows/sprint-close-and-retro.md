---
name: sprint-close-and-retro
description: "Review folder deletion, ProductBacklog refresh, docs/ and Retro memory, and single closing commit with sprint-* tags."
aliases: ["review-at-close", "fresh-at-review", "retro-in-memory", "one-closing-commit", "disputed-points", "zero-residue migration check", "no-pick-no-write"]
sources: [RAW-01#1.2, RAW-03#1.1, RAW-03#1.2, RAW-04#1.1, RAW-05#1.1, RAW-05#1.3, RAW-06#1.2, RAW-06#2.1, RAW-06#2.2, RAW-07#1.3, RAW-10#1.2, RAW-11#1.1, RAW-11#1.2, S28, S29, S30, S31, S32, S33, S34, S35, S36, S37]
updated: "2026-12-22"
---

# Sprint Closeout: Review Cleanup, Retro Memory, and `sprint-*` Tags

After `Gate (Test -> Close)` (no Ch 6/7), Review deletes the folder, routes specs to `docs/`, and refreshes `ProductBacklog.md`; Retro logs lessons/dead ends to memory; one commit merges with a `sprint-*` tag.

```mermaid
flowchart TD
    G5["Gate (Test -> Close)"] --> REV["Review: delete folder & prototypes,<br/>refresh PB, route specs to docs/"]
    REV --> RET["Retro: lessons & dead-end PBIs<br/>-> memory (0 if none)"]
    RET --> CMT["1 commit -> exit worktree -> merge main<br/>-> sprint-* tag -> rm worktree/branch -> board"]
    CMT --> OUT{"Push authorized?"}
    OUT -- "No / timed-waiting" --> STOP["Stop on local main"]
    OUT -- "Yes" --> REL["Check origin/main tags, push/release"]
```

## Sprint Review and Backlog Refresh (`review-at-close`)

- Run Review/Retro without Ch 6/7; only PO/SM summons a fresh `stakeholder` ([[stakeholder-review]]), never the builder; post-merge findings become `ProductBacklog.md` PBIs ([[sprint-setup-and-splitting]]), not `main` patches. [RAW-04#1.1, RAW-06#1.2, RAW-11#1.1, S29, S31]
- Delete `scrum/sprint-NN-<suffix>/` and Sprint prototypes directly at Review with zero archive file or index ([[scrum-workspace]]; was `scrum/sprint/` + `README.md` until 2026-12-14), tracing history via Git and retained `sprint-NN-<suffix>` tag. [RAW-05#1.1, RAW-06#1.2, RAW-11#1.1]
- Co-closing `scrum/ideo-<suffix>/` runs Review write-back, Retro memory, and deletion with zero IDEO `.md` archive ([[ideo-discovery-and-prototypes]]). [RAW-05#1.3, RAW-06#1.2]
- Refresh `ProductBacklog.md` (`fresh-at-review`, [[product-log]]): delete done cards, return open items, route specs to `docs/`, delete non-Sprint closed/rejected PBIs on `main` (commit rationale + memory note for dead ends), and prune stale text. [RAW-03#1.2, RAW-06#1.2, RAW-10#1.2, RAW-11#1.1, RAW-11#1.2]

## Retro Triage and Project Memory (`retro-in-memory`)

- Triage `disputed-points` via SM: file follow-ups as PBIs, durable refs in `docs/`, and universal bars in `§1.3` DoD on confirmation. [RAW-06#2.1, RAW-11#1.2]
- Save high-leverage cross-Sprint lessons and rejected/abandoned PBI negative results as standalone memory files (symptom, cause, practice, index hook; wait for PO picks when undelegated, `no-pick-no-write`, while `"up to merge main"` covers Review + Retro before pausing on local `main`, [[delegation-and-authority]]) — never per-Sprint bundles or `CLAUDE.md`/`AGENTS.md`, zero if none. [RAW-01#1.2, RAW-03#1.1, RAW-06#2.1, RAW-11#1.2, S30, S33, S34]

## Closing Commit and Outward Boundary (`one-closing-commit`)

- On migrations (`zero-residue migration check`), verify zero stale hits (delete old folders, split retired check tokens, paraphrase logs) and scan diffs for leaked URLs, secrets, or private paths. [RAW-06#2.2, RAW-10#1.2, RAW-11#1.1, S30]
- Combine in-repo Review and Retro edits in one closing commit without copying memory in, keeping `CHANGELOG.md` and version bumps separate. [RAW-06#2.2, S28, S29, S35]
- In `.claude/worktrees/`, stop jobs, archive child Dev sessions (active `cwd` locks `git worktree remove`; clean aborted ones from `main`), unlink junctions, verify no host profile targets it, exit to `main`, and ff-merge. [RAW-06#2.2, RAW-07#1.3, S29, S30, S31, S32, S34]
- Retain annotated tag `sprint-NN-<suffix>` (`-m` with Sprint Goal + closed PBI IDs for `git tag -n` and PBI `max + 1`; never `git tag -d`; read final logs via `<tag>~1:scrum/<tag>/SprintBacklog.md` or `git show <tag> -- scrum/<tag>/`), delete worktree/branch ([[stateless-board]] sees `refs/heads/sprint-*` until deleted), and refresh `main`'s `ScrumBoard.html`. [RAW-06#2.2, RAW-07#1.3, RAW-11#1.1, S34, S35, S36, S37]
- Never `git push` or release without authorization (blocked under [[timed-waiting]]); when authorized, check `origin/main` tags ([[delegation-and-authority]]), scan `origin/main..HEAD` for secrets, confirm via `git ls-remote`, and update local hosts safely (back up DSH `desktop` manifests). [RAW-01#1.2, RAW-06#2.2, S33, S35]

## Related nodes

- [[stage-gates]] (`workflows/stage-gates.md`) — Gate 5
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `scrum/`
- [[product-log]] (`artifacts/product-log.md`) — refresh
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — IDEO
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — push
