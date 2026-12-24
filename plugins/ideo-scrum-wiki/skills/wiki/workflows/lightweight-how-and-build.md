---
name: lightweight-how-and-build
description: "Minimal 3-column Done | Slice | Actionable Plan ## 3. How, below-table details, on-demand Ideate, bounded writable locks, and co-developer calibration."
aliases: ["lightweight-how", "emergent How plan"]
sources: [RAW-01#1.2, RAW-02#1.3, RAW-04#1.2, RAW-04#1.3, RAW-05#1.3, RAW-08#1.5, RAW-09#1.1, RAW-10#1.3, SGEP-2026.1, Bootleg-2018, S31, S33, S34, S35]
updated: "2026-12-24"
---

# Lightweight Emergent `## 3. How` Planning

Developers draft a minimal 3-column `| Done | Slice | Actionable Plan |` plan in `## 3. How` — keeping `Actionable Plan` to 1–2 crisp sentences, tagging `Slice` inline with `(PBI-xxx)` on multi-PBI Sprints, sinking micro-decisions and file/pipe details into bullets below, and pulling in `Ideate` only when real tradeoffs exist — before `Gate (How -> Increment)`, then mark col 1 `Done` strictly with `✓` (blank when pending, never `[x]`) during `## 4. Increment` (see [[increment-and-handback]] for Git bounds, hard stop, and remediation).

## Minimal Three-Column `How` Table (`lightweight-how`)

- Write `## 3. How` using the 3-column `| Done | Slice | Actionable Plan |` (`| :---: | --- | --- |`) table (`lightweight-how`, retiring `no-steps`; 1–2 crisp sentences in `Actionable Plan`): during `## 4. Increment`, mark col 1 (`Done`) strictly with `✓` when completed or leave it blank when pending (never `[x]`/`[ ]`/`Yes`/`Done`/`✔`/`✅`, and never putting `✓` in col 2), keep col 2 (`Slice`) for the clean title plus inline `(PBI-xxx)` tags on multi-PBI Sprints (no `PBI-10..PBI-12`/`PBI-10..11`/`(PBI-10, 11)` shorthand), sink file bounds, micro-decisions, and shell `||` pipes into bullets below the table, and keep running build notes in `## 4. Increment` (was table-free until 2026-12-13; was no ticks until 2026-12-13; was 2-column | Slice | Actionable Plan | with column-1 ✓ prefix until 2026-12-24; [[board-extraction]]). [RAW-04#1.3, RAW-09#1.1, RAW-10#1.3, SGEP-2026.1]
- Surface concrete micro-decisions and recommended defaults directly in `## 3. How` before `Gate (How -> Increment)` ([[stage-gates]]) so build boundaries settle cleanly before any source changes. [RAW-04#1.3, S34]
- On bounded bugfix or contract Sprints, lock explicit writable and read-only file bounds before `Gate (How -> Increment)`; if `## 5. Test` later requires a fixture edit, log SM's whitelist expansion in `## 4. Increment` rather than modifying files silently ([[increment-and-handback]]). [RAW-04#1.2, RAW-04#1.3, S33]

## On-Demand `Ideate` and Co-Developer Calibration

- Skip ideation when the engineering route is clear; however, any technical option that alters proof semantics or user-visible value boundaries must hit a PO (or delegated SM) checkpoint first ([[delegation-and-authority]]). [RAW-01#1.2, RAW-04#1.3, RAW-08#1.5]
- When genuine UX or architecture tradeoffs exist, read `ideate.md` and pull `Ideate` before `Gate (How -> Increment)` ([[ideate-brainstorm-chain]], [[ideo-discovery-and-prototypes]]): run outer `brainstorming.md` (with story-grounded `cross-domain-reference-scan.md`) to align PO taste baselines, then dispatch isolated clean-context subagents carrying only the pure problem frame (`POV + HMW + Design Guidelines + confirmed taste baselines + objective host physical bounds`, zero pre-filtered brainstorm pool or combined precedent digest, barring reading/copying current repo implementation source, and treating `AGENTS.md`/`CLAUDE.md` as outer shell only) so each subagent runs `brainstorming.md` (12–15 unjudged ideas) -> `brainstorm-selection.md` (staggering `Rational choice`, `Most likely to delight`, and `Long shot` across same-model lanes, plus optional unrestricted control) -> `independent-solution-sketches.md`, followed by PO taste collision or `prototype-to-decide.md` and `interaction-storyboard.md`. [RAW-04#1.3, RAW-05#1.3, Bootleg-2018, S31, S35]
- Under `po-as-developer` ([[five-roles]]), scout facts into a strawman `## 3. How` and calibrate taste on 2–4 representative samples (recording station notes in `## 4. Increment`, [[session-handoff]]) before solo plumbing closeout. [RAW-02#1.3, RAW-04#1.3, RAW-05#1.3, S35]

## Related nodes

- [[increment-and-handback]] (`workflows/increment-and-handback.md`) — Ch 4 build, hard stop & remediation
- [[stage-gates]] (`workflows/stage-gates.md`) — `Gate (How -> Increment)`
- [[board-extraction]] (`artifacts/board-extraction.md`) — 3-col `How` `Done` ticks & attribution
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — pre-`How` scope
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — proof checkpoints
- [[ideate-brainstorm-chain]] (`workflows/ideate-brainstorm-chain.md`) — brainstorm-first `Ideate` & 3-lens staggering
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — `Ideate` methods & prototypes
- [[five-roles]] (`roles/five-roles.md`) — `po-as-developer`
