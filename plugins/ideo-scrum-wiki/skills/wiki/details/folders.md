# `scrum/` Layout and Project Files

Defines the streamlined `scrum/` directory structure and where working material, large documents, and Retro lessons belong (`scrum-layout`).

## Clean `scrum/` Architecture (`scrum-layout`)

All Scrum process artifacts sit directly under `scrum/` with zero nested `documents/` or `feedback/` clutter:

| Path | Role | Lifecycle |
| --- | --- | --- |
| `scrum/ProductBacklog.md` | Single living product ledger (`Product`, `Product Goal`, `1.3` DoD, `2.1` role cards, `2.2` top-level flow, and sole source of PBI `Status`) | Permanent; refreshed at every Sprint Review |
| `scrum/ScrumBoard.html` | Stateless read-only single-page HTML board derived from live logs (`details/board.md`) | Regenerated on demand; holds zero state |
| `scrum/sprint/` | Sole permanent archive folder holding compressed closed Sprint Review records (`sprint-NN-<suffix>.md`) | Permanent read-only history (except factual fixes) |
| `scrum/sprint-NN-<suffix>/` | Active Sprint work folder holding `SprintBacklog.md` — bound 1-to-1 to its matching Git branch (at most one active Sprint folder on a branch) | Exists while the Sprint runs; compressed into `scrum/sprint/sprint-NN-<suffix>.md` and deleted at close |
| `scrum/ideo-<suffix>/` | Parallel IDEO discovery folder holding `IdeoBacklog.md` and disposable prototypes (`details/ideo-ending.md`) | Stays at the top of `scrum/` for as long as its prototypes remain unlanded; deleted completely upon IDEO Review + Retro closeout |

## Where Other Material Goes

- **Large lasting reference or research documents**: place under repository-root `docs/` (or the project's established documentation folder) and link from `ProductBacklog.md` `Refinement` — never inside `scrum/`.
- **Disposable prototypes and scratch files**: Sprint-internal prototypes stay inside that Sprint's folder and are deleted when the Sprint closes; standalone discovery prototypes stay inside `scrum/ideo-<suffix>/` until landed or discarded, and never enter formal code Increments or `scrum/sprint/`.
- **Retrospective lessons**: save strictly as standalone retrievable entries in the host's project memory (`details/closing.md`), never as Sprint summary files in `scrum/` and never appended into `CLAUDE.md` or `AGENTS.md`.
