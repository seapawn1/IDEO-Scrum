# Closing a Sprint: Review, Retro, and Release

Read this file at `Gate (Test → Close)` when executing Sprint Review, Sprint Retrospective, and the single closing commit (`close-the-sprint`, `fresh-at-review`).

## Sprint Review and `scrum/sprint/` Archival

- Review and Retro are closing actions rather than extra chapters in `SprintBacklog.md`.
- When an outside Stakeholder critique is wanted at Sprint Review, only the Product Owner or Master summons the read-only `stakeholder` agent (preferring project-local `.claude/agents/` role cards, otherwise passing one row of `ProductBacklog.md` `2.1`) — never the builder.
- **Archive directly into `scrum/sprint/`**:
  1. Compress `scrum/sprint-NN-<suffix>/SprintBacklog.md` to key decisions, cognitive shifts, and verification evidence (preserving historical commitment and `Gate` snapshots verbatim), save it to **`scrum/sprint/sprint-NN-<suffix>.md`**, and delete the active `scrum/sprint-NN-<suffix>/` folder along with any Sprint-internal disposable prototypes or scratch files.
  2. If a standalone `scrum/ideo-<suffix>/` exploration also landed in this Sprint, close it via Review action + Retro memory and delete `scrum/ideo-<suffix>/` completely (`details/ideo-ending.md` — leaving no IDEO archive document).
  3. **Refresh `scrum/ProductBacklog.md` (`fresh-at-review`)**: move completed PBIs to `3.2 Done and closed` (linking `sprint/sprint-NN-<suffix>.md`), return unfinished PBIs to `3.1 Current items`, and delete outdated prose (leaving historical diffs to Git).

## Sprint Retrospective (`retro-in-memory`, `disputed-points`)

- The Master surfaces disputed or deep-research points from the Sprint so the Product Owner (or delegated Master) can route follow-up work to `ProductBacklog.md`, lasting topic references to repo-root `docs/`, and reusable lessons to project memory.
- **Standalone memory entries only**: save only high-leverage, reusable lessons — one standalone retrievable file per lesson (stating what happened, why, and how to apply it next time, with a one-line pointer in the memory index). Never write Sprint-bundled Retro summary documents, never append lessons to `CLAUDE.md` or `AGENTS.md`, and write zero entries when no genuinely reusable lesson emerged. Proven product-wide quality standards may be promoted into `ProductBacklog.md` `1.3` DoD.

## Single Closing Commit, Worktree Exit, and Outward Consent

1. When paths or names migrated during the Sprint, sweep the repository to zero stale references before committing (splitting retired tokens inside check scripts so tests do not self-match) and scan the diff to ensure zero leaked credentials, tokens, or private provider endpoints.
2. **Create one closing commit** holding all repository changes from Review and Retro.
3. **Worktree closeout order**: if work ran in an isolated `.claude/worktrees/` directory, stop any background processes or helper sessions rooted in that worktree, exit back to the main checkout `main`, fast-forward merge into `main`, tag `sprint-NN-<suffix>` with an annotated summary, and then remove the worktree and merged local branch.
4. **Outward actions (`outward-needs-consent`)**: `Gate (Test → Close)` does not by itself authorize `git push` or publishing a release (and timed-waiting mode never auto-executes irreversible outward actions; `details/gates.md`). Before bumping a release version, check `origin/main` tags so an already-published version number is never reused for new contents.
