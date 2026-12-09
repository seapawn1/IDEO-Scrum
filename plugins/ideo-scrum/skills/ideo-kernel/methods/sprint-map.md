> Source: Plugin author's original method (2026-12-09)
> License: MIT

# Sprint Map

> Modes: Define
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

Use in Sprint What to sketch the target actor-to-outcome flow (5–15 steps) and anchor selected items.

## Method

### Purpose

Copying full multi-column rows from `ProductBacklog.md` into every Sprint log duplicates text without showing how the selected items fit together in the user's real flow. A **Sprint Map** opens `### 2.1 Map` with one lightweight Mermaid `flowchart TD` diagram of the **target end-to-end main flow once this Sprint succeeds**, followed immediately by a minimal 2-column `| # | Map step |` index table so anyone reading the Sprint log sees at a glance where each selected PBI and risk question (`Qx`) lands.

### Steps

1. **Draw the target-state main backbone (`flowchart TD`)**: put the actors (human and AI/system roles) at the top, 5–15 main flow steps in the middle, and the realized user outcome at the bottom. Show the target path once this Sprint's goal is met; leave out internal function calls, error-handling sub-branches, and implementation recipes.
2. **Tag affected steps with item and risk IDs**: inside the node labels that this Sprint changes or relies on, append `(PBI-xx)` or `(PBI-xx · Qx)` in parentheses (quote labels containing parentheses or punctuation, e.g. `S2["2. Resolve local file and heading anchors (PBI-004 · Q1)"]`).
3. **List selected items in a 2-column index table right below the map**: write `| # | Map step |` (or `| 编号 | 地图落点 |` in Chinese logs) with one row per PBI selected for this Sprint, in the order the Sprint will tackle or present them. Do not re-copy User story, Place, Status, or Size from `ProductBacklog.md`.
4. **Verify scope boundary**: confirm every row in the 2-column table exists in `ProductBacklog.md` `§3.1` and directly serves `§1.1` Sprint Goal; any prerequisite or neighbor item mentioned only for context in a diagram label stays out of the 2-column table.

### Neutral Example

Continuing the local **Bookmark Checker** CLI example:

```mermaid
flowchart TD
    U(["Notes Author"])
    S1["1. Run checker command on local Markdown folder"]
    S2["2. Parse Markdown links and local #heading slugs (PBI-004 · Q1)"]
    S3["3. Probe external URLs with rate-limit classification (PBI-006 · Q2)"]
    S4["4. Print grouped report: confirmed broken vs transient retry"]
    E(["5. Author fixes real broken links without false-alarm noise"])

    U --> S1 --> S2 --> S3 --> S4 --> E
```

| # | Map step |
| --- | --- |
| PBI-004 | Step 2 |
| PBI-006 | Step 3 |

## Use Notes

- Keep column 1 of the index table as the exact PBI identifier from `ProductBacklog.md` (such as `PBI-004`), because the Scrum board and `check.py` read `### 2.1`'s first column to determine which items sit in the open Sprint.
- When an item's scope needs estimation during `How`, note sizes in refinement or `How` (or update `ProductBacklog.md` when authorized) rather than widening `### 2.1` back into a 5-column duplicate table.

## Do Not Use When

- Do not turn the Sprint Map into a class diagram, module dependency graph, or exhaustive branching tree; module design belongs in `## 3. How` and the Increment.
- When Empathy/Define research needs to trace lived emotional highs, lows, and multi-channel user friction before a goal is clear, use `methods/journey-map.md` instead.
