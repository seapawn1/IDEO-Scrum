---
name: board-extraction
description: "Exact board-data JSON schema, flat ## 3 PBIs, 3-col How Done ticks & known-ID attribution, 5 Sprint/IDEO Gates, and strict legacy-halt rules."
aliases: ["board-data JSON", "mechanical board extraction", "3-col How slice ticks", "board 5-Gate parsing", "strict legacy log errors"]
sources: [RAW-05#1.2, RAW-05#1.3, RAW-07#1.3, RAW-09#1.1, RAW-10#1.1, RAW-10#1.2, RAW-10#1.3, RAW-10#1.4, RAW-11#1.3, S29, S30, S33, S34, S36]
updated: "2026-12-24"
---

# Board Extraction Contract (`board-data` JSON)

`board-data` extracts verbatim fields from active logs with zero inference (per track in live `scrum-board-server.py` `tracks[]` with `WatcherSnapshotState` `stale` retention, or top-level in static `ScrumBoard.html`); `Supporter`, `Master`, and `board_check` halt on legacy logs ([[stateless-board]]).

## Product Name and Flattened `## 3` PBIs

- Emit `generated: "YYYY-MM-DD HH:MM"` (local), split `product.name` from `§1.1 Product` at earliest `——`/` — `/`：`/`: `, and store `Product Goal` verbatim; template trims Sprint Goal labels at `:`/`：` (`<= 24` chars) and PBI titles only at `——`/` — ` (never `:`/`--`; `.panel { min-width: 0 }`). [RAW-07#1.3, RAW-10#1.3, RAW-10#1.4, S29]
- Parse `ProductBacklog.md ## 3` as Uniform Bullet Cards (`### <ID>: <Title>` at `## 3` level `+ 1`; prefixed IDs accept `:`/`：`/` — `/`——`/space, numeric IDs need delimiters; skip `<ID>: <Title>` placeholders) with bilingual bold bullets (`Status`, optional/blank `Size`, `Place`, `User story`, `Refinement`; `**Key**:`/`**Key:**`/`：`) outside fences ([[product-log]]). [RAW-10#1.1]
- Emit `product: {name, statement, goal, source, map}` with zero archive lookup/badge (`scrum-board-template.html` drops `.closed`; `board_check` accepts omitted/`0` `closed`, rejecting others; was reading `scrum/sprint/README.md` for `Archived · N groups` / `已归档 N 组` until 2026-12-14; [[scrum-workspace]]). [RAW-10#1.2, RAW-10#1.3, RAW-10#1.4, RAW-11#1.3]

## Sprint `What`, 3-Column `How` Ticks, and Attribution

- Extract `## 2. What` selected PBIs in two tiers ([[team-and-refinement]]): (1) first valid `PBI`-col table (splitting multi-ID cells on `,/;`/CJK/`<br/>`, deduped; skipping `<...>`, dashes, and unregistered `NEW`/`NEW-<n>` with warning) or (2) explicit `Selected PBIs:` (`选中条目：`), never `Forecast:` prose. [RAW-07#1.3, S34, S36]
- Extract `blocks` (`{n: "1".."k", title, done}`) from one 3-col `| Done | Slice | Actionable Plan |` (`完成 | 切片 | 行动计划/可执行计划`, pipeless GFM ok, CommonMark fences, `(?<!\\)(?:\\\\)*\|` split) in `## 3. How`: col-1 `✓` -> `done: true`, blank/`-`/`—` -> `false`; reject `[x]`/`[ ]`/`Yes`/`Done`/`✔`/`✅`, empty or tick-tainted col 2 (start or post-`(PBI-xxx)`), `!= 3` cols, blank-line splits, bad separators, or duplicate tables, warning on `0` post-`Gate (How -> Increment)` slices ([[lightweight-how-and-build]]). [RAW-09#1.1, RAW-10#1.3]
- Attribute col-2 `Slice` titles via known `ProductBacklog.md ## 3` IDs + prefix families on `(?<![A-Za-z0-9_-])...(?![A-Za-z0-9_-])` bounds (sparing `UTF-8`/`Tier-2`/`fb-*`/`RAW-*`/`test_PBI-1_lock`, numeric IDs only in standalone `(10, 11)` parens, rejecting `PBI-10..PBI-12`/`PBI-10..11`/`(PBI-10, 11)` shorthands and unknown/non-selected IDs, warning on `0`-slice selected PBIs): roll untagged slices into the sole PBI on 1-PBI Sprints; render `0`-done as `Slices (N planned)` / `切片（计划 N 项）` (no `✓`/`.full`). [RAW-07#1.3, RAW-10#1.3, S30, S33]

## Headers, 5-Gate JSON Schema, and Legacy-Halt Rule

- Split top `>` header `|` outside escapes/backticks only on whitelisted ASCII keys with `:` (warning on full-width `：` in Sprint/IDEO headers), extracting `Now` and `Waiting for PO` (`isWaiting()` strips outer `[*_`~]` and filters empty, `None`/`无`/`暂无` + notes, and `<...>`). [RAW-07#1.3, RAW-10#1.3, S30, S33]
- Emit 5-item `sprints[].gates: [{id, signed, text}]` (`"why-what"`, `"what-how"`, `"how-increment"`, `"increment-test"`, `"test-close"`) and `ideos[].gates: [{mode, signed, next, text}]` (`"Empathize"`, `"Define"`, `"Ideate"`, `"Prototype"`, `"Test"`): last match wins, whole placeholder `^<[^>\n]+>$`, ISO-dated lines default signed unless decision lead (optional `PO`/`Master`/`SM`) signals refusal/Pending/rework; unnumbered `### Proposal` (`### 方案`/`### 原型方案`) under `## 3. Ideate` is optional in `board_check` ([[timed-waiting]], [[stage-gates]], [[ideo-discovery-and-prototypes]]). [RAW-05#1.2, RAW-05#1.3, RAW-10#1.3, RAW-10#1.4]
- Enforce zero silent fallback (`strict legacy log errors`): `Supporter`, `Master` (incl. script-less repos), and `board_check` never output empty items or rewrite logs on a retired multi-col PBI table, orphan `3.1`/unnumbered subheading, unpromoted `####` card (was `### 3.1`/`####` until 2026-12-22), residual inline archive (was `### 3.2` until 2026-12-13), legacy 4-col `Work item / Done when` or retired 2-col `Slice` table (was 2-col `| Slice | Actionable Plan |` until 2026-12-24), non-3-col `Slice` table, malformed heading, or orphan fields. [RAW-10#1.4, RAW-11#1.3]
- On any match above, **halt and print migration steps** to `product-backlog-template.md` and `sprint-backlog-template.md` (3-col `| Done | Slice | Actionable Plan |`, col-1 `✓`): delete `3.1`/orphan subheadings, promote `####` cards to `###` (keeping `Refinement` `####` notes), and delete inline archives (history in Git commits/retained `sprint-*` tags, specs in `docs/`, lessons in memory). [RAW-09#1.1, RAW-10#1.4, RAW-11#1.3]

## Related nodes

- [[stateless-board]] (`artifacts/stateless-board.md`) — template
- [[product-log]] (`artifacts/product-log.md`) — `## 3` cards
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — layout
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — `How`
- [[stage-gates]] (`workflows/stage-gates.md`) — 5 Gates
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — `What`
- [[supporter-relay]] (`roles/supporter-relay.md`) — refresh
- [[timed-waiting]] (`workflows/timed-waiting.md`) — timers
