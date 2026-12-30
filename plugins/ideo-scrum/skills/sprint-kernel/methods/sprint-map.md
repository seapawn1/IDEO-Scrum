> Source: Plugin author's original method (2026-12-09)
> License: MIT

# Sprint Map

> Modes: Define
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

When opening Sprint `### Map` on demand after `### Sprint Goal` and `## Refinement` are aligned and candidate PBIs exist in `ProductBacklog.md` `## Product Backlog Items`.

## Method

### Purpose

Copying full rows from `ProductBacklog.md` into every Sprint log duplicates text without showing how selected items fit into the user experience. Drawn on demand in `### Map`, a **Sprint Map** is one Mermaid `flowchart TD` diagram of the **target end-to-end main experience flow once this Sprint succeeds**, making clear where selected PBIs land along the path from actor to realized outcome.

### Steps

1. **Frame actors and realized outcome**: place the human and AI/system actors who trigger or experience the flow at the top, and the realized user outcome aligned with `### Sprint Goal` at the bottom.
2. **Sketch the 5–15 step target main backbone (`flowchart TD`)**: connect the end-to-end main flow steps between actors and outcome; optionally append `(PBI-xxx)` inside affected node labels (always quoting labels that contain parentheses or punctuation).
3. **Verify scope coherence**: check that every tagged `PBI-xxx` exists in `ProductBacklog.md` `## Product Backlog Items` and directly serves `### Sprint Goal`; if the flow exposes an essential missing step, register it as a new PBI with the Product Owner before closing `What`.

### Neutral Example

Local **Bookmark Checker** CLI example:

```mermaid
flowchart TD
    U(["Notes Author"]) --> S1["1. Run checker on local Markdown folder"] --> S2["2. See valid local links and #heading anchors pass cleanly (PBI-004)"]
    S2 --> S3["3. See rate-limited URLs flagged separately from confirmed dead links (PBI-006)"] --> E(["4. Author fixes genuinely broken links without false-alarm noise"])
```

## Use Notes

- Draw `### Map` on demand when seeing the target experience flow clarifies how items connect; for a tiny, self-evident single-spot fix, keep it minimal or omit the diagram.
- Keep `### Map` a clean experience map without extra tables; leave `## Refinement` free-form for Scrum scope decisions, acceptance criteria, and Definition of Done verification focus, and use `### HMW` on demand when uncertainty calls for ideation.

## Do Not Use When

- Do not turn the Sprint Map into a class diagram, module dependency graph, exhaustive branching tree, developer implementation slices, task checklists, or verification steps; keep every node an actor-observable experience step or visible system response.
- When Empathy/Define research needs to trace lived emotional highs, lows, and multi-channel user friction before a goal is clear, use `../ideo-kernel/methods/journey-map.md` instead.
