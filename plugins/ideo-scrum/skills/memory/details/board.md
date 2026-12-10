# The Scrum board

> Details for `one-board`, `board-owns-nothing`, `board-writer`, and `board-rules`.

`scrum/ScrumBoard.html` is one read-only overview page built from `../../board/scrum-board-template.html`. It keeps no state, edits no log, and regenerates anytime (committing is optional). Scrum Sprints are the single delivery track; open IDEO logs (`scrum/ideo-*/IdeoBacklog.md`) attach under header `For:` with no separate commitments or stage gates.

## Log discovery and what to read

- **Active paths**: `scrum/ProductBacklog.md`, `scrum/sprint-*/SprintBacklog.md`, and single-level `scrum/ideo-*/IdeoBacklog.md`; ignore `scrum/documents/` and legacy `scrum/design-*/`.
- **Working copy first**: read any log on disk from the working copy (`source`: `"working copy"`).
- **Local branches**: for logs absent on disk, enumerate branches by full refname and 40-char SHA (`git for-each-ref --sort=refname --format='%(refname)%09%(objectname)%00' refs/heads` and `git ls-tree -r --name-only -z <40sha>`), pick the newest commit timestamp (lexicographically first branch wins ties), and set `source` to `"branch <name> @ <7sha>"`.
- **Commitments (`details/goal-fixed.md`)**: one-row `Commitment` (`承诺`) tables for Product (`§1.1`), Product Goal (`§1.2`), and each Sprint Goal (`§1.1`).
- **Product log**:
  - `§2.2` (`Architecture`): Mermaid `flowchart TD` node labels inside `["…"]`, `("…")`, or `…`.
  - `§3.1`: `#` (`id`), `Title`, `Status`, and `Size` ★ per row (leave other columns in the log).
  - `§3.2`: row count only (`product.closed`).
- **Sprint logs**:
  - Header `> Now:` ★ (`details/handoff.md`).
  - `§2.1` (`Map`): first valid table with a `PBI` column (`| HMW | PBI |`) — strip `<...>` placeholders and backticks, split `PBI` cells on `,，、/／;；`, `<br/>`, or whitespace, **skip empty values, pure dash runs (`-`, `—`, `–`, `——`), and unregistered `NEW` / `NEW-<n>` placeholders**, and deduplicate IDs in first-seen order.
  - `## 3. How`: 4-column table naming `Work item` (`工作项`) and `Done when` (`完成条件`) — take `#` (`n`), `Work item` (`title`), and whether `Done when` starts with `✓` (`blocks: []` if absent).
- **IDEO logs**:
  - Read **only header `>` lines before the first `## ` heading** (outside code fences).
  - Split multi-field `>` lines only at top-level `|` outside inline backticks where the next segment starts with an ASCII key (`<Key>:` or `Opened ...`), taking `Question:` ★, `For:` ★, and `Now:` ★.

## Board JSON schema (board-data)

Copy **★** fields mechanically verbatim (never reworded, shortened, translated, or retyped by hand).

| Field | Contract |
| --- | --- |
| `lang` | `"zh"` when logs are in Chinese, else `"en"` |
| `generated` | `"YYYY-MM-DD HH:MM"` |
| `product` | `{"name", "statement" ★, "goal" ★, "source", "map", "closed"}` — `name` is text before first `:`/`：` of `statement` (or full `statement`); `map` lists 5–8 stops `{"text", "note"?, "here"?, "branch"?}` |
| `items` | Unfinished `§3.1` rows in product-log order: `{"id" ★, "title" ★, "status" ★, "size" ★, "group"}` (`"sprint"` if in an open Sprint's `items`, else `"later"` if deferred, else `"next"`) |
| `sprints` | Open Sprints: `{"id", "goal" ★, "now" ★, "items", "blocks", "source"}` — `id` is folder name; `items` from `§2.1` `PBI` column; `blocks` is `[{"n" ★, "title" ★, "done": bool}]` |
| `ideos` | Open IDEO logs (`[]` if none): `{"id", "question" ★, "for" ★, "target", "now" ★, "source"}` — `target` is `"product"` for `../ProductBacklog.md`, `"<sprint-id>"` if open in `sprints`, else `"unattached"` |

- **`product.map` summary**: only `product.map` summarizes. Cut each `text` (`<= ~20` chars) verbatim from a `§2.2` node label — drop step numbers (`①`, `1.`), brackets, and text after `:`/`：`; omit top actors, bottom outcome, and side branches (unless `branch: true`), joining consecutive Sprint stages with ` → `.
- **Map annotations**: `note` holds bracketed item numbers (e.g. `"62 · 64"`); `here` lists open Sprint IDs at that stop.
- **Work-item attribution**: a work item counts toward a PBI when `title` names the full PBI ID or bare number (e.g. `68-a`).
- **Escaping**: escape every `<` inside the JSON block as `\u003c` so no string closes `</script>` early.
- **Omitted**: `Waiting for PO`, Sprint stage gates, `§3.2` rows (counted only), and IDEO chapter prose/prototypes.

## Writing and checking

1. Copy `../../board/scrum-board-template.html` to `scrum/ScrumBoard.html` via `cp` or `Copy-Item` — never retype it.
2. Discover active logs across the working copy and local `refs/heads/` branches; extract `★` fields mechanically via script.
3. Build JSON, escape every `<` as `\u003c`, and replace **only** the placeholder line inside `<script type="application/json" id="board-data">` — change zero other template bytes.
4. Check against the logs: valid JSON; every `★` field matches verbatim; `product.map` stops match `§2.2`; every open Sprint and IDEO log appears once with accurate `target` and existing item IDs.
5. Verify rendering in a browser or `--render` check to confirm no `.fail` message appears.
