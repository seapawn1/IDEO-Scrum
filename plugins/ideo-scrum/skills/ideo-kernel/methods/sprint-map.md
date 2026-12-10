> Source: Plugin author's original method (2026-12-09)
> License: MIT

# Sprint Map

> Modes: Define
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

When opening Sprint `### 2.1 Map` after `§1.1` Sprint Goal is set and candidate PBIs exist in `ProductBacklog.md` `§3.1`.

## Method

### Purpose

Copying full rows from `ProductBacklog.md` into every Sprint log duplicates text without showing how selected items fit together. A **Sprint Map** opens `### 2.1 Map` with one Mermaid `flowchart TD` diagram of the **target end-to-end main flow once this Sprint succeeds**, followed immediately by a 2-column `| HMW | PBI |` table pairing lightweight How Might We questions (`methods/how-might-we-questions.md`) with the PBIs selected for this Sprint.

### Steps

1. **Draw the target-state main backbone (`flowchart TD`)**: put actors (human and AI/system roles) at the top, 5–15 main flow steps in the middle, and the realized user outcome at the bottom; append `(PBI-xxx)` inside affected node labels (quoting labels with parentheses or punctuation).
2. **Pair HMW questions with selected PBIs (`| HMW | PBI |`)**: use the exact `| HMW | PBI |` header in both English and Chinese logs; separate multiple PBIs in one cell with commas, write `—` when an HMW maps to no item (or a selected PBI needs no extra HMW), and write `NEW` temporarily before registering a new PBI.
3. **Verify scope boundary**: confirm every registered ID in the `PBI` column exists in `ProductBacklog.md` `§3.1` and directly serves `§1.1` Sprint Goal; register any `NEW` placeholder as a real `PBI-xxx` before closing `What`.

### Neutral Example

Local **Bookmark Checker** CLI example:

```mermaid
flowchart TD
    U(["Notes Author"]) --> S1["1. Run checker on local Markdown folder"] --> S2["2. Resolve local links and #heading slugs (PBI-004)"]
    S2 --> S3["3. Probe external URLs with rate-limit classification (PBI-006)"] --> E(["4. Author fixes broken links without false-alarm noise"])
```

| HMW | PBI |
| --- | --- |
| How might we match `#heading` slugs across CJK and punctuated notes without viewer-specific flags? | PBI-004 |
| How might we distinguish transient rate limits from confirmed dead links during concurrent scans? | PBI-006 |

## Use Notes

- The Scrum board (`../memory/details/board.md`) and `check.py` extract selected Sprint items from `### 2.1`'s `PBI` column in first-seen order, splitting multi-ID cells and omitting `—` and unregistered `NEW` placeholders.
- Leave `### 2.2 Refinement` free-form for Scrum acceptance criteria, verification focus, and scope trade-offs rather than widening `### 2.1` into a duplicate backlog table.

## Do Not Use When

- Do not turn the Sprint Map into a class diagram, module dependency graph, or exhaustive branching tree; module design belongs in `## 3. How` and the Increment.
- When Empathy/Define research needs to trace lived emotional highs, lows, and multi-channel user friction before a goal is clear, use `methods/journey-map.md` instead.
