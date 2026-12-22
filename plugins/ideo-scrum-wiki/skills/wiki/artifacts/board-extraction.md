---
name: board-extraction
description: "Exact board-data JSON schema, flat ## 3 PBIs, 2-col How ticks, 5 Sprint/IDEO Gates, and strict legacy-halt rules for AI roles and board_check."
aliases: ["board-data JSON", "mechanical board extraction", "2-col How slice ticks", "board 5-Gate parsing", "strict legacy log errors"]
sources: [RAW-07#1.3, RAW-09#1.1, RAW-10#1.1, RAW-10#1.2, RAW-10#1.3, RAW-10#1.4, RAW-11#1.3, S28, S29, S30, S33, S34, S36]
updated: "2026-12-22"
---

# Board Extraction Contract (`board-data` JSON)

`board-data` JSON extracts verbatim fields strictly from active Markdown logs with zero inference; AI roles (`Supporter` / `Master`) and `board_check` halt with migration steps on legacy logs (see [[stateless-board]] for template copy, offline injection, and branch discovery).

## Product Name and Flattened `## 3` PBIs

- Emit `generated: "YYYY-MM-DD HH:MM"` (local time), split `product.name` from `§1.1 Product` at the earliest `——`/` — `/`：`/`: `, and store `Product Goal` verbatim; the template trims Sprint Goal labels at `:`/`：` (`<= 24` chars) and PBI titles only at `——`/` — ` (never `:`/`--`; `.panel { min-width: 0 }`). [source: RAW-07 §1.3, RAW-10 §1.3, RAW-10 §1.4, S29 | as-of: 2026-12-13]
- Parse `ProductBacklog.md ## 3` as Uniform Bullet Cards (`### <ID>: <Title>` at `## 3` level `+ 1`; prefixed IDs accept `:`/`：`/` — `/`——`/space, numeric IDs require explicit delimiter; skip `<ID>: <Title>` placeholders) with bilingual paired-bold bullets (`Status`, optional/blank `Size`, `Place`, `User story`, `Refinement`; `**Key**:` / `**Key:**` / `：`) outside fences ([[product-log]]). [source: RAW-10 §1.1 | as-of: 2026-12-22]
- Emit `product: {name, statement, goal, source, map}` with no archive-index lookup and no archived group count badge (`scrum-board-template.html` drops `.closed`; `board_check` tolerates omitted `closed` or legacy `0` and rejects non-zero/invalid `closed`; was reading `scrum/sprint/README.md` for `Archived · N groups` / `已归档 N 组` until 2026-12-14, [source: RAW-10 §1.2, RAW-10 §1.3, RAW-11 §1.3 | as-of: 2026-12-14]; [[scrum-workspace]]). [source: RAW-10 §1.2, RAW-10 §1.3, RAW-10 §1.4, RAW-11 §1.3 | as-of: 2026-12-14]

## Sprint `What`, 2-Column `How` Ticks, and PBI Attribution

- Extract `## 2. What` selected PBIs in two tiers ([[team-and-refinement]]): (1) first valid `PBI`-column table (splitting multi-ID cells on commas, slashes, semicolons, CJK marks, `<br/>`, deduped; omitting `<...>`, dash-only, and unregistered `NEW`/`NEW-<n>` with warning) or (2) explicit `Selected PBIs:` (`选中条目：`), never `Forecast:` prose. [source: RAW-07 §1.3, S34, S36 | as-of: 2026-12-12]
- Extract `blocks` (`{n: "1".."k", title, done}`) from 2-column `| Slice | Actionable Plan |` in `## 3. How` (was `blocks: []` on 2-column How until 2026-12-13, [source: RAW-09 §1.1, RAW-10 §1.3 | as-of: 2026-12-13]): only leading `✓ ` (`^✓[ \t]+`) in col 1 sets `done: true` — never scan col 2 ([[lightweight-how-and-build]]). [source: RAW-10 §1.3, S28 | as-of: 2026-12-13]
- Attribute slices on strict token bounds (`PBI-10` never credits `PBI-1`; prefixed IDs never fall back to bare digits): tag `(PBI-xxx)` in col 1 for multi-PBI Sprints, roll all slices not targeting another PBI into the sole PBI on single-PBI Sprints, and degrade `0`-done to planned labels (`Slices (N planned)` / `切片（计划 N 项）`, no `✓`/`.full`). [source: RAW-07 §1.3, RAW-10 §1.3, S30, S33 | as-of: 2026-12-13]

## Header Parsing, Exact 5-Gate JSON Schema, and Legacy-Halt Rule

- Split top `>` header `|` outside escapes/backticks only on whitelisted ASCII keys with `:` (warning on full-width `：` in Sprint and IDEO headers), extracting `Now` and `Waiting for PO` (`isWaiting()` strips outer `[*_`~]` and filters empty, `None`/`无`/`暂无` + notes, and `<...>`). [source: RAW-07 §1.3, RAW-10 §1.3, S30, S33 | as-of: 2026-12-13]
- Emit 5-element arrays `sprints[].gates: [{id, signed, text}]` (`id`: `"why-what"`, `"what-how"`, `"how-increment"`, `"increment-test"`, `"test-close"`) and `ideos[].gates: [{mode, signed, next, text}]` (`mode`: `"Empathize"`, `"Define"`, `"Ideate"`, `"Prototype"`, `"Test"`): last occurrence wins, whole-value placeholder `^<[^>\n]+>$`, ISO-dated lines default to signed unless decision lead (with optional `PO`/`Master`/`SM` subject) signals refusal/Pending/rework ([[timed-waiting]], [[stage-gates]]). [source: RAW-10 §1.3, RAW-10 §1.4 | as-of: 2026-12-13]
- Enforce zero silent legacy fallback (`strict legacy log errors`): when `Supporter`, `Master` (even in script-less downstream repos), or `board_check` hits a retired multi-column PBI table, orphan `3.1`/unnumbered subheading, unpromoted `####` card (was `### 3.1`/`####` until 2026-12-22), residual inline archive (was `### 3.2` until 2026-12-13), 4-column `Work item / Done when` table, 3+ col `Slice` table, malformed heading, or orphan fields, **halt and print migration steps** to `product-backlog-template.md` (delete `3.1`/orphan subheadings, promote `####` cards to `###` keeping `Refinement` `####` sub-notes, delete inline archives; history stays in Git + `sprint-*` tags, specs in `docs/`, lessons in memory) — never silently output empty items or rewrite logs. [source: RAW-10 §1.4, RAW-11 §1.3 | as-of: 2026-12-22]

## Related nodes

- [[stateless-board]] (`artifacts/stateless-board.md`) — template copy, offline injection & discovery
- [[product-log]] (`artifacts/product-log.md`) — flat `## 3` cards & PBI max+1 IDs
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — clean `scrum/` layout
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — 2-col `How` `✓ ` marking
- [[stage-gates]] (`workflows/stage-gates.md`) — 5 Sprint & 5 IDEO Gates
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — `What` PBI extraction
- [[supporter-relay]] (`roles/supporter-relay.md`) — Supporter board refresh & legacy halt
- [[timed-waiting]] (`workflows/timed-waiting.md`) — signed timed-waiting Gate text
