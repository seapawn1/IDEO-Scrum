> Source: Plugin author's original method (2026-12-09)
> License: MIT

# Interaction Storyboard

> Modes: Ideate, Prototype
> Read rule: Read this full method document before using the method. Do not invoke it by name alone.
> Text status: Original method text by the plugin author (MIT), not from the Stanford d.school Bootleg or any third-party book. Every section (`Use Before`, `Method`, `Use Notes`, and `Do Not Use When`) is the plugin's own convention.

## Use Before

Use after a direction is chosen and before building a prototype to lay out a 10–15 step end-to-end static interaction sequence and expose missing transitions.

## Method

### Purpose

A winning concept or solution sketch (`./independent-solution-sketches.md`) usually highlights two or three core screens or commands, leaving out how a user enters the flow, what happens between steps, and how errors or edge states hand off. Jumping straight into prototype code without mapping those seams wastes building time on mid-flight guesswork. Laying out a connected 10–15 step static storyboard exposes missing transitions, locks down real copy, and marks intentional dead ends at near-zero cost — serving as a clear blueprint before any disposable prototype is built.

### Steps

1. **Anchor a realistic opening trigger (Frame 1).** Do not start inside the new feature's modal or sub-command. Step back one moment to where a user naturally encounters or reaches for the solution in everyday life — seeing a failure notice in terminal output, scanning a README or `--help` listing, opening an existing dashboard, or receiving a routine notification. A believable opening frame produces honest user reactions during testing.
2. **Lay out 10–15 connected static frames to the end outcome.** Walk chronologically from Frame 1 to the moment the user's goal is resolved. Keep every frame static and concrete, specifying three things:
   - **What the user sees**: Exact headings, prompts, buttons, or CLI output lines (use real working copy, not vague placeholders);
   - **User action**: What the user clicks, types, or decides in response;
   - **Transition / next state**: What changes to carry them into the next frame.
3. **Expose gaps without inventing scope creep.** Reuse material from the chosen solution sketch wherever possible. When two frames fail to connect cleanly:
   - Fill the gap *only* if that transition is required to test the risky assumption;
   - Mark non-essential branches, secondary settings, or out-of-scope buttons explicitly as **static dead ends** (visible for realism, intentionally unimplemented in the prototype);
   - Resist inventing brand-new side features on the spot just to fill whitespace.
4. **Cap the walkthrough scope and hand off to prototyping.** Keep the full sequence to roughly 10–15 frames — small enough for a test participant to walk through in about 15 minutes while thinking aloud. Once the Product Owner confirms any risky bets or scope cuts exposed by the frames, build the low-fidelity prototype directly from this sequence (`../../memory/SKILL.md` `prototype-not-increment`).

### Neutral Example

**CLI Scheduled Backup Tool — 12-Frame Recovery Storyboard ("Swap-and-Undo" Direction):**

| Frame | What the user sees (static UI / CLI copy) | User action | Transition / gap note |
| --- | --- | --- | --- |
| 1 | Morning terminal notice: `Last backup interrupted at 02:14Z. Run 'backup status' for details.` | Types `backup status` | Realistic opening trigger before user knows `restore` flags |
| 2 | Status summary listing 1 interrupted run + `Recovery points available: 3 (see 'backup restore --list')` | Types `backup restore --list` | Hands off from diagnosis to recovery discovery |
| 3 | Table of 3 snapshots (`ID`, `Created (UTC)`, `Changed files`, `Size`) | Picks latest clean ID, runs `backup restore 20261209T0100Z-a91c04` | — |
| 4 | Compact dry-run summary: `4 files will be replaced; current copies move to .quarantine/ (18 MB). Continue? [y/N]` | Types `y` | Combines preview + quarantine reassurance |
| 5 | Pre-check inspects free disk space for `.quarantine/` | *(System check)* | **Gap exposed during storyboarding:** original sketch missed low-disk fallback → leads to Frame 6 branch check |
| 6 | *(Low-disk branch tested once)*: `Not enough space for quarantine (need 18 MB, free 6 MB). Free space or pass '--no-quarantine' to overwrite.` | Frees space and re-runs `backup restore ...` | Prevents silent partial failure during user test |
| 7 | Progress line: `Quarantining 4 current files -> .quarantine/20261209T0100Z-a91c04/` | Waits (<1s on sample fixture) | — |
| 8 | Progress line: `Restoring 4 files from snapshot 20261209T0100Z-a91c04... done.` | Reads completion block | — |
| 9 | Completion line with exact undo command: `To revert this restore within 7 days: backup undo 20261209T0100Z-a91c04` | Inspects restored config file | — |
| 10 | User spots a local edit they actually wanted to keep from before the restore | Runs pasted `backup undo 20261209T0100Z-a91c04` | Tests whether undo promise works end-to-end |
| 11 | Undo output: `Restored 4 files from .quarantine/20261209T0100Z-a91c04/ and cleared quarantine entry.` | Runs `backup status` | — |
| 12 | Clean status output; help footer also lists `--remote-bucket` | Ignores `--remote-bucket` | **Static dead end:** `--remote-bucket` prints `Not implemented in prototype` if invoked |

## Use Notes

- **Plain-text friendly:** In Markdown logs (`IdeoBacklog.md` or Sprint notes), a 4-column frame table or numbered ASCII screen boxes work just as well as drawn panels and diff cleanly in version control.
- **Blueprint for a disposable prototype, not an Increment spec:** Remember `prototype-not-increment` (`../../memory/details/ideo-ending.md`) — the storyboard exists to keep a rough learning prototype coherent, not to freeze production engineering specifications prematurely.

## Do Not Use When

- Do not use when the goal is communicating user empathy, conflict, and narrative insight to stakeholders — use `./storytelling.md` instead.
- Do not use when testing physical space, body language, or live multi-role service choreography — use `./scenes-props-roles.md` or `./improvise-to-life.md`.
- Do not lay out a 15-frame sequence when isolating a single micro-variable (such as one headline or flag name) — use `./identify-a-variable.md` with a 1–2 frame check.
