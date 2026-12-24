---
name: stateless-board
description: "Live 127.0.0.1 single/multi-track scrum-board-server.py service (WatcherSnapshotState) and offline scrum/ScrumBoard.html derivation."
aliases: ["ScrumBoard.html", "scrum-board-server.py", "stateless scrum board", "board-owns-nothing", "ideos board capsules", "WatcherSnapshotState"]
sources: [RAW-02#1.2, RAW-02#1.4, RAW-05#1.1, RAW-05#1.3, RAW-07#1.3, RAW-07#2, RAW-10#1.2, RAW-10#1.3, RAW-10#1.4, RAW-11#1.3, RAW-12#1.1, RAW-12#1.3, S28, S29, S30, S33, S34]
updated: "2026-12-24"
---

# Stateless Live & Offline Scrum Board (`scrum-board-server.py` & `ScrumBoard.html`)

The stateless board (`board-owns-nothing`) derives mechanically from active logs (`ProductBacklog.md`, `sprint-NN-*/`, `ideo-*/`) via `ideo-scrum`'s dual-mode `scrum-board-template.html`: live across 1..N `<track>/scrum/` tracks via `scrum-board-server.py` (`127.0.0.1`), or offline as single-root `scrum/ScrumBoard.html` ([[board-extraction]]).

```mermaid
flowchart TD
    LOGS["Active logs (<track>/scrum + local refs/heads/)<br/>ProductBacklog.md, sprint-NN-*/, ideo-*/"] --> EXT["Extract fields + WatcherSnapshotState"]
    TPL["scrum-board-template.html (dual-mode)"] --> INJ["Inject escaped board-data JSON"]
    EXT --> INJ --> LIVE["scrum-board-server.py (127.0.0.1, 1/N tracks)"] & OUT["scrum/ScrumBoard.html (offline file://)"]
```

## Live Loopback Service, `WatcherSnapshotState`, and Offline Snapshots

- Run `ideo-scrum`'s zero-dependency Python 3 stdlib `board/scrum-board-server.py` (`.claude/launch.json` or `--project .`, default `127.0.0.1` on `$PORT`/`8765`, `--dump-json`, `--write-static`, `--selftest`; `GET`/`HEAD` only -> `405`, `no-store`, `nosniff`; allowlisted `/`, `/scrum/ScrumBoard.html`, `/api/board?since=<fp>`, and read-only `/log?track=&file=`): it matches `commitments.sh` discovery (`.ideo-scrum-tracks` manifest warning without silent root fallback, or `.` + 5-level/3000-dir BFS skipping 27 fixture/test/build/hidden segments, symlinks/junctions, and nested `.git`), keeps spacious 2-col view on single-root `.` or adds a top coupled multi-track bar (`✓ d / t`, `Gate g/5`, `Waiting`, `stale`), polls `/api/board?since=<fp>` only on `D.live && http(s):` (`0` `fetch`/timers on `file://`) keeping track/`#hash`/`Now`/scroll, and guards non-atomic `0 B`/pre-`## 3.`/unclosed-`Gate (How` writes via per-`(track, log)` `WatcherSnapshotState` (`stale: true`, zero blanking/`500`). [RAW-07#1.3, RAW-07#2, RAW-10#1.3, RAW-12#1.1, RAW-12#1.3, S29, S30]
- For offline `file://` snapshots, copy `scrum-board-template.html` verbatim to `scrum/ScrumBoard.html` (`--write-static`, `textContent` only, zero `innerHTML`; unfilled template opens blank, synthetic previews use external temp dir), replacing only `<script type="application/json" id="board-data">` (`<` -> backslash + `u003c`). Static `scrum/ScrumBoard.html` serves single-root/`.` only (never overwritten by sub-track sessions), stays out of `.worktreeinclude` and `0 B` in Dev worktrees, and is gitignored or tracked on `main` per repo policy (was hardcoded as always gitignored until 2026-12-24); optional static refreshes belong to [[supporter-relay]] or an on-demand helper without interrupting mid-Sprint/non-board `## 5. Test` SM work (was mid-Sprint/Test SM refresh until 2026-12-24). [RAW-02#1.2, RAW-02#1.4, RAW-07#1.3, RAW-10#1.3, RAW-11#1.3, RAW-12#1.3, S29, S30, S34]

## Active-Path Discovery and Zero Archive Reading

- Discover `<track>/scrum/{ProductBacklog.md, sprint-*/SprintBacklog.md, ideo-*/IdeoBacklog.md}` from working tree first (`"working copy"`), then track-scoped local `refs/heads/` (full refnames, 40-char SHAs, NUL trees; latest timestamp then branch name wins). [RAW-07#1.3, RAW-12#1.3, S30, S33]
- Render Product (short name, flat `## 3` PBIs, zero archive badge), active Sprints (5 Gates, `Waiting for PO`, 3-col `How` progress), and `ideos` capsules (5 mode Gates, `Waiting for PO`). [RAW-07#1.3, RAW-10#1.3, RAW-11#1.3]
- Read active log paths only; ignore legacy archive/`documents/`/`design-*/` folders and prototype-only `ideo-*/` folders (once closed `IdeoBacklog.md` and merged `ideo-<suffix>` branches are deleted, emitting `0` ghost capsules/warnings; was reading `scrum/sprint/README.md` until 2026-12-14; [[scrum-workspace]]). [RAW-05#1.3, RAW-07#1.3, RAW-10#1.2, RAW-10#1.3, RAW-11#1.3, S28, S30]
- List each active `ideo-*/` ([[ideo-discovery-and-prototypes]]) once in `ideos` (`[]` when none; `{id, question, for, target, now, waiting, gates, source}`) as cold-gray dashed `ideos board capsules` vs solid-blue Sprints, keeping PBI groups `sprint`/`next`/`later`, percent-encoded relative links on `file://` (`/log?track=&file=` on HTTP), and safe `decodeURIComponent` hashes. [RAW-05#1.1, RAW-07#1.3, RAW-10#1.3, S30, S33]
- Attach `ideo-*/` via bare `For: ../ProductBacklog.md` (`"product"`) or `For: ../sprint-NN-<suffix>/SprintBacklog.md` (open `"<sprint-id>"`), warning and falling back to `"unattached"` on closed Sprints or Markdown links. [RAW-05#1.1, RAW-07#1.3, S30, S33]

## Security, DOM Safety, and Verification

- Reject escaping symlinks/junctions (sparing cloud reparse points) and `..`/backslash traversal on logs and HTTP routes, use prototype-less maps (`#toString`/`constructor`-safe), validate JSON (no `NaN`/`Infinity`, dup PBI IDs, or group mismatches), keep exact `class="card"` and `<span>` badges, halt with migration steps on legacy logs, and run `scrum-board-server.py --selftest` plus headless `file://` `--render` checks ([[board-extraction]]). [RAW-07#1.3, RAW-10#1.4, RAW-11#1.3, RAW-12#1.1, S33]

## Related nodes

- [[board-extraction]] (`artifacts/board-extraction.md`) — extraction
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — layout
- [[supporter-relay]] (`roles/supporter-relay.md`) — snapshots
- [[product-log]] (`artifacts/product-log.md`) — `## 3`
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — `ideos`
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — closeout
