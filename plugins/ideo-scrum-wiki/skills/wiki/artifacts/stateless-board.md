---
name: stateless-board
description: "Offline mechanical derivation of scrum/ScrumBoard.html from active workspace/branch logs and same-source scrum/sprint/README.md."
aliases: ["ScrumBoard.html", "stateless scrum board", "board-owns-nothing", "ideos board capsules"]
sources: [RAW-02#1.4, RAW-05#1.1, RAW-07#1.3, RAW-07#2, RAW-10#1.2, RAW-10#1.3, RAW-10#1.4, S28, S29, S30, S33, S34]
updated: "2026-12-13"
---

# Stateless Scrum Board (`scrum/ScrumBoard.html`)

`scrum/ScrumBoard.html` is an offline, stateless HTML overview derived mechanically from active Markdown logs plus same-source `scrum/sprint/README.md` by injecting escaped `board-data` JSON into `ideo-scrum`'s `scrum-board-template.html` (see [[board-extraction]] for exact field, 2-column `How`, 5-Gate, and legacy-error contracts).

```mermaid
flowchart TD
    LOGS["Active logs (workspace + local refs/heads/)<br/>ProductBacklog.md, sprint-NN-*/, ideo-*/"] --> EXT["Extract verbatim fields"]
    ARCH["scrum/sprint/README.md<br/>(same-source archive count)"] --> EXT
    TPL["scrum-board-template.html"] -- "copy verbatim" --> INJ["Inject board-data JSON"]
    EXT --> INJ --> OUT["scrum/ScrumBoard.html (offline view)"]
```

## Template Copy and Offline JSON Injection

- Copy `ideo-scrum`'s `scrum-board-template.html` to `scrum/ScrumBoard.html` verbatim (zero HTML/CSS/JS edits; `textContent` only, zero `innerHTML`), replacing only `<script type="application/json" id="board-data">` (unfilled templates open blank; render synthetic previews in an external temp dir). [source: RAW-07 §1.3, RAW-07 §2, RAW-10 §1.3, S30 | as-of: 2026-12-13]
- Escape `<` in JSON as backslash + `u003c` against `</script>` breaks, keeping the page 100% offline (`board-owns-nothing`); `scrum/ScrumBoard.html` stays gitignored and out of `.worktreeinclude` (never force-staged) — regenerate on log changes via [[supporter-relay]], checking worktrees in Test and refreshing `main` post-merge ([[sprint-close-and-retro]]). [source: RAW-02 §1.4, RAW-07 §1.3, RAW-10 §1.3, S29, S30, S34 | as-of: 2026-12-13]
- Open `scrum/ScrumBoard.html` over `file://`; IDE HTTP previews (like `.claude/launch.json`) must serve relative `'.'` with `Cache-Control: no-store` rather than a hardcoded path so worktree previews never show `main` or stale caches. [source: RAW-07 §1.3, S29 | as-of: 2026-12-12]

## Active-Path Discovery and Archive Index Reading

- Discover `scrum/ProductBacklog.md`, `scrum/sprint-*/SprintBacklog.md`, and `scrum/ideo-*/IdeoBacklog.md` from the working tree first (`"working copy"`), then local `refs/heads/` (full refnames + 40-char SHAs avoiding tag clashes, NUL trees keeping non-ASCII paths; latest commit timestamp then sorted branch wins). [source: RAW-07 §1.3, S30, S33 | as-of: 2026-12-12]
- Show the Product card (short name + chunked `§3.1` PBIs + `Archived · N groups`), active Sprint cards (5 Gates, `Waiting for PO`, 2-column `How` slice progress), and `ideos` capsules (5 mode Gates + `Waiting for PO`, retiring pre-2026-11-24 design-track cards). [source: RAW-07 §1.3, RAW-10 §1.3, S28, S30 | as-of: 2026-12-13]
- Read only `scrum/sprint/README.md` (same source as `ProductBacklog.md`, `closed = 0` when absent) for archived group counts while ignoring individual `scrum/sprint/sprint-*.md` files and ignoring legacy `scrum/documents/` or `scrum/design-*/` folders (was ignoring all `scrum/sprint/` until 2026-12-13, [source: RAW-10 §1.2, RAW-10 §1.3 | as-of: 2026-12-13]; [[scrum-workspace]]). [source: RAW-07 §1.3, RAW-10 §1.2, RAW-10 §1.3, S28, S30 | as-of: 2026-12-13]
- List each active `scrum/ideo-*/` ([[ideo-discovery-and-prototypes]]) once in top-level `ideos` (`[]` when none; `{id, question, for, target, now, waiting, gates, source}` renders as cold-gray dashed `ideos board capsules` vs solid-blue Sprints, keeping PBI groups to `sprint`, `next`, `later`, with percent-encoded links and safe `decodeURIComponent` hash routing), attaching via bare `For: ../ProductBacklog.md` (`"product"`) or `For: ../sprint-NN-<suffix>/SprintBacklog.md` (open `"<sprint-id>"`, warning and falling back to `"unattached"` on closed Sprints or Markdown links). [source: RAW-05 §1.1, RAW-07 §1.3, RAW-10 §1.3, S30, S33 | as-of: 2026-12-13]

## Security, DOM Safety, and Verification

- Reject `scrum/` symlinks/junctions escaping repo root (sparing cloud reparse points) on both active logs and `scrum/sprint/README.md`, use prototype-less maps (`#toString`/`constructor`-safe), validate JSON (no `NaN`/`Infinity`, duplicate PBI IDs, or `sprint`/`next`/`later` mismatches), keep exact `class="card"` and `<span>` overview badges, halt with migration guidance if AI roles or `board_check` meet unmigrated legacy logs, and run headless `file://` checks (`--render`) after structural checks pass ([[board-extraction]]). [source: RAW-07 §1.3, RAW-10 §1.4, S33 | as-of: 2026-12-13]

## Related nodes

- [[board-extraction]] (`artifacts/board-extraction.md`) — `board-data` extraction, 2-col `How`, 5 Gates & strict errors
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `scrum/` vs `scrum/sprint/README.md`
- [[supporter-relay]] (`roles/supporter-relay.md`) — Supporter board refreshes
- [[product-log]] (`artifacts/product-log.md`) — `ProductBacklog.md` chunked `§3.1`
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — `ideos` capsules & 5 mode Gates
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — post-merge refresh
