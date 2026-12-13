---
name: board-extraction
description: "Mechanical board-data JSON extraction for chunked ProductBacklog §3.1, scrum/sprint/README.md archive counts, 2-col How ticks, 5 Sprint/IDEO Gates, and strict legacy errors."
aliases: ["board-data JSON", "mechanical board extraction", "2-col How slice ticks", "board 5-Gate parsing", "strict legacy log errors"]
sources: [RAW-07#1.3, RAW-09#1.1, RAW-10#1.1, RAW-10#1.2, RAW-10#1.3, RAW-10#1.4, S28, S29, S30, S33, S34, S36]
updated: "2026-12-13"
---

# Board Extraction Contract (`board-data` JSON)

`board-data` JSON extracts verbatim fields from active logs and `scrum/sprint/README.md` with zero inference, failing loudly with migration hints on unmigrated legacy formats (see [[stateless-board]] for template copy, offline injection, and branch discovery).

## Product Name, Chunked `§3.1` PBIs, and Archive Group Counts

- Derive `product.name` from `§1.1 Product` verbatim text by splitting at the earliest `——`, ` — `, `：`, or `: `, storing `Product Goal` verbatim in full; `scrum-board-template.html` trims Sprint Goal overview labels at the first colon (`:`/`：`, `<= 24` chars) and trims PBI titles only at em-dashes (`——` or ` — `, never colons or `--` flags, with `.panel { min-width: 0 }`). [source: RAW-07 §1.3, RAW-10 §1.3, S29 | as-of: 2026-12-13]
- Parse `ProductBacklog.md §3.1` as Uniform Bullet Cards (`#### <ID>: <Title>` matching `§3.1` heading level `+ 1`, accepting `:`, `：`, ` — `, `——`, or space; skipping `<ID>: <Title>` placeholders) with bilingual bold bullets `- **Status**` / `- **Size**` (blank allowed) / `- **Place**` / `- **User story**` / `- **Refinement**` (accepting `**Key**:`, `**Key:**`, and full-width `：`) outside fences ([[product-log]]). [source: RAW-10 §1.1 | as-of: 2026-12-13]
- Read `scrum/sprint/README.md` strictly from the exact same source as `ProductBacklog.md` (`working copy` or same Git `<sha>`, checking symlinks/junctions against repo escape), summing all valid `>= 3`-column non-placeholder data rows across its tables (`closed = 0` when absent on blank projects) and rendering `Archived · N groups` / `已归档 N 组` ([[scrum-workspace]]). [source: RAW-10 §1.2, RAW-10 §1.3 | as-of: 2026-12-13]

## Sprint `What`, 2-Column `How` Ticks, and PBI Attribution

- Extract `## 2. What` selected PBIs in two tiers ([[team-and-refinement]]): (1) first valid `PBI`-column table — splitting multi-ID cells on commas, slashes, semicolons, CJK marks, or `<br/>` in deduped order, omitting `<...>`, dash-only, and unregistered `NEW`/`NEW-<n>` (warning) IDs — or (2) an explicit `Selected PBIs:` (`选中条目：`) line (never `Forecast:` prose). [source: RAW-07 §1.3, S34, S36 | as-of: 2026-12-12]
- Extract `blocks` (`{n: "1".."k", title, done}`) directly from the 2-column `| Slice | Actionable Plan |` table in `## 3. How` (was `blocks: []` on 2-column How until 2026-12-13, [source: RAW-09 §1.1, RAW-10 §1.3 | as-of: 2026-12-13]): only a leading `✓ ` (`^✓[ \t]+`) in column 1 `Slice` sets `done: true` — never scan column 2 `Actionable Plan` ([[lightweight-how-and-build]]). [source: RAW-10 §1.3, S28 | as-of: 2026-12-13]
- Attribute slices to PBIs with strict bounds (`PBI-10` never credits `PBI-1`; prefixed IDs like `PBI-5` never fall back to bare digits such as `5-Gate`): tag `(PBI-xxx)` in column 1 for multi-PBI Sprints, auto-attribute untagged slices on single-PBI Sprints, and degrade `0`-done Sprints gracefully to planned labels (`Slices (N planned)` / `切片（计划 N 项）`, zero `✓` or `.full` bar). [source: RAW-07 §1.3, RAW-10 §1.3, S30, S33 | as-of: 2026-12-13]

## Header Parsing, 5 Sprint & 5 IDEO Gates, and Strict Legacy Errors

- Split top `>` header `|` outside escapes/backticks only on whitelisted ASCII keys with half-width `:` (warning on full-width key colons so URLs, `"Option B:"`, or CJK colons never truncate), extracting single-line `Now` and `Waiting for PO` (`isWaiting()` filters empty, `None`/`无`/`暂无` with optional trailing notes, and `<...>` placeholders). [source: RAW-07 §1.3, RAW-10 §1.3, S30, S33 | as-of: 2026-12-13]
- Parse all 5 Sprint Gates (`why-what`..`test-close`) into `sprints[].gates` and all 5 IDEO mode Gates (`Empathize`..`Test`, with `next` target) into `ideos[].gates` (retiring the legacy no-gate IDEO note, [[stage-gates]]): last occurrence wins per Gate (supporting nonlinear `Prototype <-> Test` loops), placeholders match only whole-value `^<[^>\n]+>$` (protecting signed prose containing `<=` or `->`), and ISO-dated lines default to signed unless the decision prefix explicitly says `Pending` or rejected (protecting [[timed-waiting]]). [source: RAW-10 §1.3 | as-of: 2026-12-13]
- Cut over strictly with zero silent legacy fallback (`strict legacy log errors`): `board_check` fails loudly with actionable migration hints pointing to `product-backlog-template.md` and `scrum/sprint/README.md` whenever it encounters a retired multi-column `§3.1` table, residual `### 3.2`, old 4-column `Work item / Done when` table, 3+ column `Slice` table, malformed `§3.1` heading, or table-less `scrum/sprint/README.md`. [source: RAW-10 §1.4 | as-of: 2026-12-13]

## Related nodes

- [[stateless-board]] (`artifacts/stateless-board.md`) — template copy, offline injection & discovery
- [[product-log]] (`artifacts/product-log.md`) — chunked `§3.1` Uniform Bullet Cards
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `scrum/sprint/README.md` archive index
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — 2-col `How` `✓ ` marking
- [[stage-gates]] (`workflows/stage-gates.md`) — 5 Sprint & 5 IDEO Gates
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — `What` PBI extraction
- [[timed-waiting]] (`workflows/timed-waiting.md`) — signed timed-waiting Gate text
