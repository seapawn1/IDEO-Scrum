> Source: Plugin author's original method (2026-12-09)
> License: MIT

# Interaction Storyboard

> Modes: Ideate, Prototype
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

Once the Product Owner picks a winning concept or sketch (`methods/independent-solution-sketches.md`) and before writing disposable prototype code or multi-step UX/CLI flows.

## Method

### Purpose & Steps

A chosen sketch (`methods/independent-solution-sketches.md`) usually shows only 2–3 core moments, leaving entry triggers, handoffs, and error seams unmapped. Mapping a connected 10–15 frame static sequence exposes gaps, locks real copy, and marks intentional dead ends before any prototype code is written:

1. **Anchor a realistic opening trigger (Frame 1)**: step back to where a user naturally encounters the flow in daily work (a terminal notice, `--help` output, README, or routine dashboard), never inside the new modal or sub-command itself.
2. **Lay out 10–15 connected static frames to the outcome**: for each frame specify **what the user sees** (real prompts, labels, or CLI lines — no placeholders), **user action**, and **next-state transition**.
3. **Expose gaps without inventing scope creep**: reuse existing sketch material; fill a missing seam *only* if required to test the risky assumption, mark non-essential branches as **static dead ends** (visible for realism, intentionally unimplemented), and never invent new side features on the spot.
4. **Cap scope for a ~15-minute walkthrough**: once the Product Owner confirms any scope cuts or bets exposed by the sequence, build the disposable prototype directly from it (`../memory/SKILL.md` `prototype-not-increment`).

### Neutral Example — 10-Frame CLI Backup Recovery ("Swap-and-Undo")

| # | What the user sees (static UI / CLI copy) | User action | Transition / gap note |
| --- | --- | --- | --- |
| 1 | Terminal notice: `Last backup interrupted at 02:14Z. Run 'backup status'.` | Types `backup status` | Realistic opening trigger |
| 2 | Status summary: `1 interrupted run; 3 recovery points ('backup restore --list')` | Types `backup restore --list` | Diagnosis -> discovery |
| 3 | Snapshot table (`ID`, `Created (UTC)`, `Files`, `Size`) | Runs `backup restore 20261209T0100Z-a91c04` | — |
| 4 | Preview: `Replace 4 files; move current copies to .quarantine/ (18 MB)? [y/N]` | Types `y` | Preview + reassurance |
| 5 | Free-space check fails on low-disk sample: `Need 18 MB, free 6 MB; free space or pass '--no-quarantine'.` | Frees space, re-runs restore | **Gap exposed**: original sketch missed low-disk seam |
| 6 | Progress: `Quarantined 4 files -> Restored snapshot 20261209T0100Z-a91c04.` | Reads completion block | — |
| 7 | Undo hint: `Revert within 7 days: backup undo 20261209T0100Z-a91c04` | Opens restored config file | — |
| 8 | User realizes one prior local edit was still needed | Runs `backup undo 20261209T0100Z-a91c04` | Tests undo promise |
| 9 | Output: `Reverted 4 files from .quarantine/ and cleared entry.` | Runs `backup status` | Clean end state verified |
| 10 | Help footer also shows `--remote-bucket` flag | Invokes or ignores flag | **Static dead end**: prints `Not implemented in prototype` |

## Use Notes

- A 4-column Markdown table or numbered ASCII boxes diff cleanly in logs. Keep it as a blueprint for a rough, disposable learning prototype (`../memory/details/ideo-ending.md` `prototype-not-increment`), never a frozen production spec.

## Do Not Use When

- Do not use to pitch narrative user insight (`methods/storytelling.md`), rehearse live physical/role choreography (`methods/scenes-props-roles.md`, `methods/improvise-to-life.md`), or test one isolated micro-variable (`methods/identify-a-variable.md`).
