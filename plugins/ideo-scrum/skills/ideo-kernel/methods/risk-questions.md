> Source: Plugin author's original method (2026-12-09)
> License: MIT

# Risk & Fear Questions

> Modes: Empathize, Define
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

Use after drafting a goal to turn unspoken failure assumptions into testable yes/no questions.

## Method

### Purpose

An optimistic goal states where the work should land, while AI sessions tend to build straight along happy-path assumptions unless hidden premises are named early. **Risk & Fear Questions** flips the perspective to a hypothetical failed future — *"Suppose this shipped and was abandoned or caused trouble later: which premise that had to hold true actually failed?"* — turning 2–5 fragile assumptions into neutral, checkable questions that guide refinement, prototyping, and the final check.

### Steps

1. **Assume future failure**: look at the drafted goal and ask what real-world workflow, user reaction, edge boundary, or maintenance burden is most likely to break it after delivery. Leave standing baseline quality rules (linting, link checks, license headers) in the product log's `§1.3` Definition of Done rather than repeating them here.
2. **Separate first-hand facts from second-hand guesses**: for each fragile premise, mark whether it comes from **first-hand** evidence (direct user/Product Owner observation, measured failure) or **second-hand** inference (code reading, analogy, unverified hunch).
3. **Rewrite each premise as a checkable question**: phrase 2–5 neutral questions (`Q1`, `Q2`, ...) that can be answered `yes`, `no`, or `not yet observed` from concrete behavior or evidence rather than opinion.
4. **Close the loop at Test**: in a Sprint's `## 5. Test` (or at the end of the product/IDEO discovery run), mark each question `yes`, `no`, or `not yet observed` with brief evidence so unverified assumptions stay visible across Sprints.

### Neutral Example

Continuing the local **Bookmark Checker** CLI example:

| # | Premise that must hold | Source (first-hand / second-hand) | Risk question to answer |
| --- | --- | --- | --- |
| Q1 | Heading-anchor normalization matches how the user's Markdown viewer resolves CJK and punctuation headings | **First-hand** (user hit 14 false positives on bilingual notes) | When run on a bilingual notes folder with CJK and punctuated headings, does Bookmark Checker report zero false alarms on valid in-file `#heading` links? |
| Q2 | Rate-limited external sites do not look identical to dead URLs during a fast concurrent scan | **Second-hand** (inferred from HTTP 429/403 responses) | Does the report clearly separate transient rate-limit/timeout responses from confirmed `404` dead links so the user never deletes a live bookmark by mistake? |

## Use Notes

- In a Sprint log, record the table in `### 1.2 Risk & Fear Questions`; when framing a blank-page Product Goal or an `IdeoBacklog.md` inquiry, use 1–3 lightweight questions inline where uncertainty is high.
- Questions required for this Sprint's Test by the Sprint Goal, an item's outcome or acceptance criteria, or a pass line set beforehand in `### 2.2 Refinement` block a Sprint Test pass (separate from Increment Output Done) if unmet or unproven; otherwise mark long-horizon questions without evidence `not yet observed` rather than fabricating results, and report contrary evidence as `no` with its effect (`record-the-tests`).

## Do Not Use When

- Do not pad the table with generic software hygiene checks already covered by `ProductBacklog.md` `§1.3` Output Done.
- For a tiny mechanical fix with no genuine premise uncertainty (`small-sprint`), note one short risk line (or `None beyond baseline Output Done`) and move on.
