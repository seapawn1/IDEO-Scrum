> Source: Plugin author's original method (2026-12-09)
> License: MIT

# Risk & Fear Questions

> Modes: Empathize, Define
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

Immediately after drafting a Product Goal or Sprint `§1.1` Sprint Goal — and before selecting `What` items — to surface fragile premises in `§1.2`.

## Method

### Purpose

An optimistic goal states where the work should land, while AI sessions tend to build straight along happy-path assumptions unless hidden premises are named early. **Risk & Fear Questions** flips the perspective to a hypothetical failed future — *"Suppose this shipped and was abandoned or caused trouble later: which fragile premise actually failed?"* — turning 2–5 risky assumptions into short `Risk` phrases paired with checkable `Question` checks.

### Steps

1. **Assume future failure**: look at the drafted goal and ask what real-world workflow, user reaction, edge boundary, or maintenance burden is most likely to break it after delivery. Leave standing baseline quality rules in `ProductBacklog.md` `§1.3` Definition of Done rather than repeating them here.
2. **Write a short `Risk` anchor (column 1)**: distill each fragile premise into a concise, self-contained phrase (noting whether it comes from first-hand observation or second-hand inference when helpful); in a single open Sprint, the commitments hook injects column 1 (`Risk` / `风险`) as a non-commitment risk reminder.
3. **Pair each risk with a checkable `Question` (column 2)**: phrase a neutral question answerable as `yes`, `no`, or `not yet observed` from concrete behavior or evidence rather than opinion.
4. **Close the loop at Test**: in a Sprint's `## 5. Test` (or at the end of a discovery run), mark each question `yes`, `no`, or `not yet observed` with brief evidence so unverified assumptions stay visible.

### Neutral Example

Continuing the local **Bookmark Checker** CLI example:

| Risk | Question |
| --- | --- |
| CJK and punctuated heading slugs diverge from viewer anchors (first-hand: 14 false alarms) | On a bilingual notes folder with CJK and punctuated headings, does Bookmark Checker report zero false alarms on valid `#heading` links? |
| Rate-limited external sites look identical to dead URLs (second-hand: HTTP 429/403) | Does the report separate transient rate-limit/timeout responses from confirmed `404` dead links so live bookmarks are never deleted? |

## Use Notes

- In a Sprint log, record `| Risk | Question |` (`| 风险 | 验证问题 |` in Chinese logs) in `### 1.2 Risk & Fear Questions`; in blank-page Product Goal or `IdeoBacklog.md` discovery, use 1–3 lightweight rows inline where uncertainty is high.
- Questions required by the Sprint Goal, acceptance criteria, or a `### 2.2 Refinement` pass line block a Sprint Test pass if unmet or unproven; otherwise mark long-horizon questions without evidence `not yet observed` and contrary evidence `no` (`record-the-tests`).

## Do Not Use When

- Do not pad the table with generic software hygiene checks already covered by `ProductBacklog.md` `§1.3` Output Done.
- For a tiny mechanical fix with no genuine premise uncertainty (`small-sprint`), omit the table and write one short risk line (`None beyond baseline Output Done`).
