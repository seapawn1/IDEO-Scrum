---
name: stateless-board
description: "Offline mechanical derivation of scrum/ScrumBoard.html strictly from active workspace and branch logs."
aliases: ["ScrumBoard.html", "stateless scrum board", "board-owns-nothing", "ideos board capsules"]
sources: [RAW-02#1.2, RAW-02#1.4, RAW-05#1.1, RAW-05#1.3, RAW-07#1.3, RAW-07#2, RAW-10#1.2, RAW-10#1.3, RAW-10#1.4, RAW-11#1.3, RAW-12#1.3, S28, S29, S30, S33, S34]
updated: "2026-12-24"
---

# Stateless Scrum Board (`scrum/ScrumBoard.html`)

`scrum/ScrumBoard.html` is an offline, stateless HTML overview derived mechanically from active Markdown logs (`ProductBacklog.md`, `sprint-NN-*/`, `ideo-*/`) by injecting escaped `board-data` JSON into `ideo-scrum`'s `scrum-board-template.html` (see [[board-extraction]] for exact field, 2-column `How`, 5-Gate, and legacy-error contracts).

```mermaid
flowchart TD
    LOGS["Active logs (workspace + local refs/heads/)<br/>ProductBacklog.md, sprint-NN-*/, ideo-*/"] --> EXT["Extract verbatim fields"]
    TPL["scrum-board-template.html"] -- "copy verbatim" --> INJ["Inject board-data JSON"]
    EXT --> INJ --> OUT["scrum/ScrumBoard.html (offline view)"]
```

## Template Copy and Offline JSON Injection

- Copy `ideo-scrum`'s `scrum-board-template.html` to `scrum/ScrumBoard.html` verbatim (zero HTML/CSS/JS edits; `textContent` only, zero `innerHTML`), replacing only `<script type="application/json" id="board-data">`; unfilled templates open blank, and synthetic previews render in an external temp directory. [RAW-07#1.3, RAW-07#2, RAW-10#1.3, S30]
- Escape `<` in JSON as backslash + `u003c` against `</script>` breaks, keeping the page 100% offline (`board-owns-nothing`). `scrum/ScrumBoard.html` renders single-root or locked `.` root `scrum/` logs only (never overwrite root `scrum/ScrumBoard.html` from a session locked to a non-root `<track>/scrum/` sub-product), stays omitted from `.worktreeinclude` and `0 B` untouched inside Developer worktrees, and stays neutral on Git tracking on `main` (repos may gitignore it or track it on `main` for live previews; was hardcoded as always gitignored until 2026-12-24). Routine board refreshes belong to a separate [[supporter-relay]] secretary session; in a single-window SM session, when the user explicitly asks to view/refresh the board or requests a post-closeout refresh, SM delegates generation to a lightweight helper subagent (reading `stateless-board.md` + [[board-extraction]]) without switching SM's role or interrupting mid-Sprint/non-board `## 5. Test` work (was mid-Sprint/Test SM refresh until 2026-12-24). [RAW-02#1.2, RAW-02#1.4, RAW-07#1.3, RAW-10#1.3, RAW-11#1.3, RAW-12#1.3, S29, S30, S34]
- Open `scrum/ScrumBoard.html` over `file://`; IDE HTTP previews such as `.claude/launch.json` must serve relative `'.'` with `Cache-Control: no-store` rather than a hardcoded path so worktree previews never show `main` or stale caches. [RAW-07#1.3, S29]

## Active-Path Discovery and Zero Archive Reading

- Discover `scrum/ProductBacklog.md`, `scrum/sprint-*/SprintBacklog.md`, and `scrum/ideo-*/IdeoBacklog.md` from the working tree first (`"working copy"`), then local `refs/heads/` using full refnames and 40-char SHAs (avoiding tag clashes) plus NUL-delimited trees (preserving non-ASCII paths); latest commit timestamp then sorted branch name wins. [RAW-07#1.3, S30, S33]
- Render the Product card (short name and flat `## 3` PBIs, zero archived group badge), active Sprint cards (5 Gates, `Waiting for PO`, 2-column `How` slice progress), and `ideos` capsules (5 mode Gates and `Waiting for PO`). [RAW-07#1.3, RAW-10#1.3, RAW-11#1.3]
- Read only active log paths (`ProductBacklog.md`, `sprint-*/SprintBacklog.md`, `ideo-*/IdeoBacklog.md`) and ignore legacy uncleaned archive, `scrum/documents/`, or `scrum/design-*/` folders plus prototype-only `ideo-*/` folders (once closed `IdeoBacklog.md` and merged local `ideo-<suffix>` branches are deleted, emitting `0` ghost `ideos` capsules or warnings; was reading `scrum/sprint/README.md` until 2026-12-14; [[scrum-workspace]]). [RAW-05#1.3, RAW-07#1.3, RAW-10#1.2, RAW-10#1.3, RAW-11#1.3, S28, S30]
- List each active `scrum/ideo-*/` ([[ideo-discovery-and-prototypes]]) once in top-level `ideos` (`[]` when none; `{id, question, for, target, now, waiting, gates, source}`) rendered as cold-gray dashed `ideos board capsules` vs solid-blue Sprints, keeping PBI groups to `sprint`, `next`, `later`, with percent-encoded links and safe `decodeURIComponent` hash routing. [RAW-05#1.1, RAW-07#1.3, RAW-10#1.3, S30, S33]
- Attach each `ideo-*/` capsule via bare `For: ../ProductBacklog.md` (`"product"`) or `For: ../sprint-NN-<suffix>/SprintBacklog.md` (open `"<sprint-id>"`), warning and falling back to `"unattached"` on closed Sprints or Markdown links. [RAW-05#1.1, RAW-07#1.3, S30, S33]

## Security, DOM Safety, and Verification

- Reject `scrum/` symlinks or junctions escaping repo root (sparing cloud reparse points) on active logs, use prototype-less maps (`#toString`/`constructor`-safe), validate JSON (no `NaN`/`Infinity`, duplicate PBI IDs, or `sprint`/`next`/`later` mismatches), keep exact `class="card"` and `<span>` overview badges, halt with migration guidance if AI roles or `board_check` meet unmigrated legacy logs, and run headless `file://` checks (`--render`) after structural checks pass ([[board-extraction]]). [RAW-07#1.3, RAW-10#1.4, RAW-11#1.3, S33]

## Related nodes

- [[board-extraction]] (`artifacts/board-extraction.md`) — `board-data` extraction, 2-col `How`, 5 Gates & strict errors
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — clean `scrum/` layout
- [[supporter-relay]] (`roles/supporter-relay.md`) — Supporter board refreshes
- [[product-log]] (`artifacts/product-log.md`) — `ProductBacklog.md` flat `## 3`
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — `ideos` capsules & 5 mode Gates
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — post-merge refresh
