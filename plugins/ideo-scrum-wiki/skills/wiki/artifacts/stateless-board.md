---
name: stateless-board
description: "Mechanical derivation of scrum/ScrumBoard.html from active logs across workspace and local branches while ignoring scrum/sprint/ archives."
aliases: ["ScrumBoard.html", "board-data JSON", "stateless scrum board", "mechanical board extraction", "board-owns-nothing", "ideos board capsules"]
sources: [RAW-02#1.4, RAW-05#1.1, RAW-07#1.3, RAW-07#2, RAW-09#1.1, S28, S29, S30, S33, S34, S36]
updated: "2026-12-13"
---

# Stateless Scrum Board (`scrum/ScrumBoard.html`)

`scrum/ScrumBoard.html` is an offline, stateless HTML overview derived mechanically from active Markdown logs by injecting escaped `board-data` JSON into `ideo-scrum`'s `scrum-board-template.html`.

```mermaid
flowchart TD
    LOGS["Active logs (workspace + local refs/heads/)<br/>ProductBacklog.md, sprint-NN-*/, ideo-*/ (not scrum/sprint/)"] --> EXT["Extract verbatim fields"]
    TPL["scrum-board-template.html"] -- "copy verbatim" --> INJ["Inject board-data JSON"]
    EXT --> INJ --> OUT["scrum/ScrumBoard.html (offline view)"]
```

## Template Copy and Offline JSON Injection

- Copy `ideo-scrum`'s `scrum-board-template.html` to `scrum/ScrumBoard.html` verbatim (zero HTML/CSS/JS edits; `textContent` only, zero `innerHTML`), replacing only `<script type="application/json" id="board-data">` (unfilled templates open blank; render synthetic previews in an external temp dir). [source: RAW-07 §1.3, RAW-07 §2, S30 | as-of: 2026-12-12]
- Escape `<` in JSON as backslash + `u003c` against `</script>` breaks, keeping the page 100% offline (`board-owns-nothing`); `scrum/ScrumBoard.html` stays gitignored and out of `.worktreeinclude` (never force-staged) — regenerate on log changes via [[supporter-relay]], checking worktrees in Test and refreshing `main` post-merge ([[sprint-close-and-retro]]). [source: RAW-02 §1.4, RAW-07 §1.3, S29, S30, S34 | as-of: 2026-12-12]
- Open `scrum/ScrumBoard.html` over `file://`; IDE HTTP previews (like `.claude/launch.json`) must serve relative `'.'` with `Cache-Control: no-store` rather than a hardcoded path so worktree previews never show `main` or stale caches. [source: RAW-07 §1.3, S29 | as-of: 2026-12-12]

## Active-Path Discovery Across Workspace and Local Branches

- Discover `scrum/ProductBacklog.md`, `scrum/sprint-*/SprintBacklog.md`, and `scrum/ideo-*/IdeoBacklog.md` from the working tree first (`"working copy"`), then local `refs/heads/` (full refnames + 40-char SHAs avoiding tag clashes, NUL trees keeping non-ASCII paths; latest commit timestamp then sorted branch wins). [source: RAW-07 §1.3, S30, S33 | as-of: 2026-12-12]
- Show the Product card, active Sprint cards, and `ideos` capsules (retiring the pre-2026-11-24 design-track card); ignore archive `scrum/sprint/` while ignoring legacy `scrum/documents/` and `scrum/design-*/` folders in older repos ([[scrum-workspace]]). [source: RAW-07 §1.3, S28, S30 | as-of: 2026-12-12]
- List each active `scrum/ideo-*/` ([[ideo-discovery-and-prototypes]]) once in top-level `ideos` (`[]` when none; `{id, question, for, target, now, source}` renders as cold-gray dashed `ideos board capsules` vs solid-blue Sprints, keeping PBI groups to `sprint`, `next`, `later`, with percent-encoded links and safe `decodeURIComponent` hash routing), attaching via bare `For: ../ProductBacklog.md` (`"product"`) or `For: ../sprint-NN-<suffix>/SprintBacklog.md` (open `"<sprint-id>"`, warning and falling back to `"unattached"` on closed Sprints or Markdown links). [source: RAW-05 §1.1, RAW-07 §1.3, S30, S33 | as-of: 2026-12-12]
- Reject `scrum/` symlinks/junctions escaping repo root (sparing cloud reparse points), use prototype-less maps (`#toString`/`constructor`-safe), validate JSON (no `NaN`/`Infinity`, duplicate PBI IDs, or `sprint`/`next`/`later` mismatches), and run headless `file://` checks after structural checks pass. [source: RAW-07 §1.3, S33 | as-of: 2026-12-12]

## Verbatim Extraction and Free-Form Sprint Compatibility

- Extract commitments, `§3.1` PBI titles/statuses/sizes, single-line Sprint `Now`, and IDEO top `>` `Question`/`For`/`Now` (before `## `) verbatim outside fences — splitting header `|` outside escapes/backticks only on whitelisted ASCII keys with half-width `:` (warning on full-width key colons so URLs, `"Option B:"`, or CJK colons never truncate), matching strict PBI bounds (`PBI-10` never credits `PBI-1`). [source: RAW-07 §1.3, S30, S33 | as-of: 2026-12-12]
- Store verbatim Goals and PBI `Title` strings in `board-data` JSON: `scrum-board-template.html` renders `Product Goal` in full, trims `Sprint Goal` overview labels at the first colon (`:`/`：`, `<= 24` chars), and trims PBI titles only at em-dashes (`——` or ` — `, never colons or `--` flags, with `.panel { min-width: 0 }`). [source: RAW-07 §1.3, S29 | as-of: 2026-12-12]
- Extract `## 2. What` selected PBIs in two tiers ([[team-and-refinement]]): (1) first valid `PBI`-column table — splitting multi-ID cells on commas, slashes, semicolons, CJK marks, or `<br/>` in deduped order, omitting `<...>`, dash-only, and unregistered `NEW`/`NEW-<n>` (warning) IDs — or (2) an explicit `Selected PBIs:` (`选中条目：`) line (not `Forecast:` prose). [source: RAW-07 §1.3, S34, S36 | as-of: 2026-12-12]
- Emit `blocks: []` cleanly when `## 3. How` uses the 2-column `| Slice | Actionable Plan |` table, prose, or option tables without work-item headers (was table-free until 2026-12-13, [[lightweight-how-and-build]]). [source: RAW-07 §1.3, RAW-09 §1.1, S28 | as-of: 2026-12-13]

## Related nodes

- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `scrum/` vs `scrum/sprint/`
- [[supporter-relay]] (`roles/supporter-relay.md`) — Supporter refreshes
- [[product-log]] (`artifacts/product-log.md`) — `ProductBacklog.md`
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — `What` PBIs
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — `blocks: []`
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — `ideos` capsules
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — post-merge refresh
