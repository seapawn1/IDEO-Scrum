# The Stateless Scrum Board

Rules for generating and checking `scrum/ScrumBoard.html` (`stateless-board`).

```mermaid
flowchart TD
    LOGS["Live logs (working copy first, then local refs/heads/ branches)<br/>ProductBacklog.md · sprint-NN-*/SprintBacklog.md · ideo-*/IdeoBacklog.md<br/>(ignores permanent archive folder scrum/sprint/)"] --> EXT["Mechanically extract verbatim ★ fields<br/>(Commitments, 3.1 PBIs, 2. What selected items, header Now & For)"]
    TPL["ideo-scrum board/scrum-board-template.html"] -- "copy verbatim without editing HTML/CSS/JS" --> FILL["Replace single board-data JSON line (escape every < as \\u003c)"]
    EXT --> FILL
    FILL --> OUT["scrum/ScrumBoard.html (offline read-only view; delete & regenerate anytime)"]
    SU["Supporter or cheap model"] -. "on log change or PO request" .-> EXT
```

## Discovery and Extraction Contract

- **Stateless derived view**: `scrum/ScrumBoard.html` is copied unchanged from `ideo-scrum`'s `scrum-board-template.html`, replacing only the placeholder line inside `<script type="application/json" id="board-data">`. It holds no state and never modifies any log; committing it to Git is optional per project.
- **Active log discovery**:
  - Read `scrum/ProductBacklog.md`, `scrum/sprint-*/SprintBacklog.md`, and single-level `scrum/ideo-*/IdeoBacklog.md`; **ignore the permanent archive folder `scrum/sprint/`** (and ignore legacy archive folders or `scrum/design-*/` in older repositories).
  - Prefer files present in the current working tree (`source`: `"working copy"`); discover active logs living on other local branches via `git for-each-ref --sort=refname --format='%(refname)%09%(objectname)%00' refs/heads` and `git ls-tree -r --name-only -z <40sha>`, picking the latest commit (`"branch <name> @ <7sha>"`, breaking equal timestamps lexicographically).
- **Extracted fields (`★` = copy mechanically verbatim, never retype or paraphrase)**:
  - **Top level**: `lang` (`"zh"` or `"en"`), `generated` (`"YYYY-MM-DD HH:MM"`).
  - **`product`**: `name` (prefix of `1.1` before `: ` or `：`), `statement` ★ (`1.1`), `goal` ★ (`1.2`), `source`, `closed` (`3.2` data row count), and `map` (the only summarized field: 5–8 stations `<= ~20` chars `{ "text", "here": ["<sprint-id>"], "branch"?, "note"? }` from `2.2 Architecture` `flowchart TD`).
  - **`items`**: every `3.1` row in order `{ "id" ★, "title" ★, "status" ★, "size" ★, "group" }` (`"sprint"` if in any open Sprint's `items`, else `"later"` if `status` matches `later` / `以后`, else `"next"`).
  - **`sprints`**: each open `sprint-NN-<suffix>` `{ "id", "goal" ★, "now" ★, "items", "blocks", "source" }` — where `items` scans **`## 2. What`** (first valid table with a `PBI` column if present, else an explicit `Selected PBIs:` / `选中条目：` line, stripping backticks/placeholders, skipping pure dashes and unregistered `NEW` placeholders, deduplicated in order), and `blocks` reads any legacy 4-column `Work item` + `Done when` table in `## 3. How` (`[]` for the standard lightweight prose `How`).
  - **`ideos`**: each open `ideo-<suffix>` `{ "id", "question" ★, "for" ★, "target", "now" ★, "source" }` parsed strictly from header `>` lines before the first `## ` heading (outside code fences), splitting top-level unescaped `|` segments paired with ASCII keys (`target` = `"product"`, open `"<sprint-id>"`, or `"unattached"`).
- **Encoding safety**: escape every `<` inside the JSON payload as `\u003c` so `</script>` can never close early, and verify with `python -X utf8 -I scripts/board_check/check.py check --project <dir>`.
