> Source: Plugin author's original method (2026-12-09)
> License: MIT

# End-State Goal

> Modes: Define
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

Before writing or revising `ProductBacklog.md` `§1.2` Product Goal or `SprintBacklog.md` `§1.1` Sprint Goal, once user need and direction are understood.

## Method

### Purpose

In solo + AI work, a goal stated as a bundle of tasks ("refactor parser, add flags, update docs") gives the AI no independent yardstick when a planned step hits friction or needs trade-offs. Framing an **End-State Goal** describes the single observable value condition that holds true once the Product stage or Sprint succeeds — who benefits and what works smoothly in real use — while keeping item lists and implementation recipes outside the commitment table.

### Steps

1. **Step into the moment after delivery**: picture the user or stakeholder using the Product right after this work lands. Ask: *What can they do or trust now that they could not before, and how would an outside observer tell it works?*
2. **Distill one unifying outcome sentence**: write one concise commitment row (`| Commitment | <exact goal text> |`) that names the value direction and the observable end state. Keep selected item numbers, file names, and build steps out of the commitment cell.
3. **Place current pain outside the table (optional)**: if brief context about today's friction helps later sessions understand why this goal matters, add one or two plain sentences *below* the table so they explain the commitment without becoming part of it.
4. **Run the anti-checklist check**: reread the sentence; if meeting every listed sub-clause could still leave the user's real workflow broken, replace the sub-clauses with the outcome they were meant to serve.

### Neutral Example

Suppose you maintain a local CLI tool, **Bookmark Checker**, that scans Markdown notes for broken links:

- **Task-list draft (avoid)**: *"Add `--concurrency`, rewrite regex link extraction, and output a JSON summary file."*
- **End-State Goal (good)**:

| Commitment | Trustworthy one-command link check: running Bookmark Checker on a local notes folder surfaces genuinely broken links within seconds without false alarms on valid anchors, so routine cleanup needs no manual clicking. |
| --- | --- |

> *Context (outside commitment)*: Today anchor fragments in local Markdown files trigger false errors, causing the user to ignore reports altogether.

## Use Notes

- Match the Product Owner's established phrasing style when drafting candidates (for example: a short bold-free title before a colon, followed by concrete outcome clauses).
- Keep each goal in its single one-row commitment table (`§1.2` of `ProductBacklog.md` or `§1.1` of `SprintBacklog.md`); only the Product Owner sets or changes a commitment (`goal-fixed`, `commitment-table`).
- Pair with `methods/risk-questions.md` right after drafting the goal so hidden failure premises are surfaced before selecting or building items.

## Do Not Use When

- Do not reopen or rewrite an already locked Product Goal or Sprint Goal merely to reflect routine plan adjustments under it.
- For a trivial half-hour Sprint (`small-sprint`), state the single outcome sentence directly without extra ceremony.
