---
name: board-extraction
description: "Exact board-data JSON schema, flat ## 3 PBIs, 2-col How ticks, 5 Sprint/IDEO Gates, and strict legacy-halt rules for AI roles and board_check."
aliases: ["board-data JSON", "mechanical board extraction", "2-col How slice ticks", "board 5-Gate parsing", "strict legacy log errors"]
sources: [RAW-05#1.2, RAW-05#1.3, RAW-07#1.3, RAW-10#1.1, RAW-10#1.2, RAW-10#1.3, RAW-10#1.4, RAW-11#1.3, S29, S30, S33, S34, S36]
updated: "2026-12-24"
---

# Board Extraction Contract (`board-data` JSON)

`board-data` extracts verbatim fields from active logs with zero inference; `Supporter`, `Master`, and `board_check` halt on legacy logs ([[stateless-board]] covers template copy and discovery).

## Product Name and Flattened `## 3` PBIs

- Emit `generated: "YYYY-MM-DD HH:MM"` (local time), split `product.name` from `§1.1 Product` at earliest `——`/` — `/`：`/`: `, and store `Product Goal` verbatim; template trims Sprint Goal labels at `:`/`：` (`<= 24` chars) and PBI titles only at `——`/` — ` (never `:`/`--`; `.panel { min-width: 0 }`). [RAW-07#1.3, RAW-10#1.3, RAW-10#1.4, S29]
- Parse `ProductBacklog.md ## 3` as Uniform Bullet Cards (`### <ID>: <Title>` at `## 3` level `+ 1`; prefixed IDs accept `:`/`：`/` — `/`——`/space, numeric IDs need an explicit delimiter; skip `<ID>: <Title>` placeholders) with bilingual paired-bold bullets (`Status`, optional/blank `Size`, `Place`, `User story`, `Refinement`; `**Key**:`/`**Key:**`/`：`) outside fences ([[product-log]]). [RAW-10#1.1]
- Emit `product: {name, statement, goal, source, map}` with zero archive lookup or archived badge (`scrum-board-template.html` drops `.closed`; `board_check` allows omitted `closed` or legacy `0`, rejecting non-zero/invalid `closed`; was reading `scrum/sprint/README.md` for `Archived · N groups` / `已归档 N 组` until 2026-12-14; [[scrum-workspace]]). [RAW-10#1.2, RAW-10#1.3, RAW-10#1.4, RAW-11#1.3]

## Sprint `What`, 2-Column `How` Ticks, and Attribution

- Extract `## 2. What` selected PBIs in two tiers ([[team-and-refinement]]): (1) first valid `PBI`-column table (splitting multi-ID cells on commas, slashes, semicolons, CJK marks, `<br/>`, deduped; omitting `<...>`, dash-only, and unregistered `NEW`/`NEW-<n>` with warning) or (2) explicit `Selected PBIs:` (`选中条目：`), never `Forecast:` prose. [RAW-07#1.3, S34, S36]
- Extract `blocks` (`{n: "1".."k", title, done}`) from 2-column `| Slice | Actionable Plan |` in `## 3. How`: only leading `✓ ` (`^✓[ \t]+`) in col 1 sets `done: true` — never scan col 2 ([[lightweight-how-and-build]]). [RAW-10#1.3]
- Attribute slices on strict token bounds (`PBI-10` never credits `PBI-1`; prefixed IDs never fall back to bare digits): tag `(PBI-xxx)` in col 1 on multi-PBI Sprints, roll unattributed slices into the sole PBI on single-PBI Sprints, and degrade `0`-done to planned labels (`Slices (N planned)` / `切片（计划 N 项）`, no `✓`/`.full`). [RAW-07#1.3, RAW-10#1.3, S30, S33]

## Headers, 5-Gate JSON Schema, and Legacy-Halt Rule

- Split top `>` header `|` outside escapes/backticks only on whitelisted ASCII keys with `:` (warning on full-width `：` in Sprint/IDEO headers), extracting `Now` and `Waiting for PO` (`isWaiting()` strips outer `[*_`~]` and filters empty, `None`/`无`/`暂无` + notes, and `<...>`). [RAW-07#1.3, RAW-10#1.3, S30, S33]
- Emit 5-element arrays `sprints[].gates: [{id, signed, text}]` (`id`: `"why-what"`, `"what-how"`, `"how-increment"`, `"increment-test"`, `"test-close"`) and `ideos[].gates: [{mode, signed, next, text}]` (`mode`: `"Empathize"`, `"Define"`, `"Ideate"`, `"Prototype"`, `"Test"`): last occurrence wins, whole-value placeholder `^<[^>\n]+>$`, ISO-dated lines default to signed unless decision lead (optional `PO`/`Master`/`SM` subject) signals refusal/Pending/rework, and unnumbered `### Proposal` (`### 方案`/`### 原型方案`) under `## 3. Ideate` stays optional in `board_check` so early or pre-existing `IdeoBacklog.md` logs stay valid ([[timed-waiting]], [[stage-gates]], [[ideo-discovery-and-prototypes]]). [RAW-05#1.2, RAW-05#1.3, RAW-10#1.3, RAW-10#1.4]
- Enforce zero silent fallback (`strict legacy log errors`): `Supporter`, `Master` (even in script-less repos), and `board_check` must never output empty items or rewrite logs on a retired multi-col PBI table, orphan `3.1`/unnumbered subheading, unpromoted `####` card (was `### 3.1`/`####` until 2026-12-22), residual inline archive (was `### 3.2` until 2026-12-13), 4-col `Work item / Done when` table, 3+ col `Slice` table, malformed heading, or orphan fields. [RAW-10#1.4, RAW-11#1.3]
- On any legacy match above, **halt and print migration steps** to `product-backlog-template.md`: delete `3.1`/orphan subheadings, promote `####` cards to `###` (keeping `Refinement` `####` sub-notes), and delete inline archives (history stays in Git commits and any retained `sprint-*` tags, specs in `docs/`, lessons in memory). [RAW-10#1.4, RAW-11#1.3]

## Related nodes

- [[stateless-board]] (`artifacts/stateless-board.md`) — template
- [[product-log]] (`artifacts/product-log.md`) — `## 3` cards
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — layout
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — `How`
- [[stage-gates]] (`workflows/stage-gates.md`) — 5 Gates
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — `What`
- [[supporter-relay]] (`roles/supporter-relay.md`) — refresh
- [[timed-waiting]] (`workflows/timed-waiting.md`) — timers
