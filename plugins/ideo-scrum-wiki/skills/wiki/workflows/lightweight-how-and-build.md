---
name: lightweight-how-and-build
description: "Minimal 2-column Slice | Actionable Plan ## 3. How, on-demand Ideate on tradeoffs, bounded writable locks, and co-developer calibration."
aliases: ["lightweight-how", "emergent How plan"]
sources: [RAW-01#1.2, RAW-02#1.3, RAW-04#1.2, RAW-04#1.3, RAW-05#1.3, RAW-08#1.5, RAW-09#1.1, RAW-10#1.3, SGEP-2026.1, S31, S33, S34, S35]
updated: "2026-12-22"
---

# Lightweight Emergent `## 3. How` Planning

Developers draft a minimal 2-column `| Slice | Actionable Plan |` plan in `## 3. How` — pulling in `Ideate` only when real design or technical tradeoffs exist — and lock micro-decisions before `Gate (How -> Increment)` (see [[increment-and-handback]] for `## 4. Increment` execution, Git bounds, hard stop, and remediation).

## Minimal Two-Column `How` Table (`lightweight-how`)

- Write `## 3. How` using the 2-column `| Slice | Actionable Plan |` table (`lightweight-how`, retiring `no-steps`; 1–2 crisp sentences per cell): prefix col 1 with `✓ ` when a slice completes and `(PBI-xxx)` on multi-PBI Sprints, keeping detailed running notes in `## 4. Increment` (was table-free until 2026-12-13; was no ticks until 2026-12-13; [[board-extraction]]). [RAW-04#1.3, RAW-09#1.1, RAW-10#1.3, SGEP-2026.1]
- Surface concrete micro-decisions and recommended defaults directly in `## 3. How` before `Gate (How -> Increment)` ([[stage-gates]]) so build boundaries settle cleanly before any source changes. [RAW-04#1.3, S34]
- On bounded bugfix or contract Sprints, lock explicit writable and read-only file bounds before `Gate (How -> Increment)`; if `## 5. Test` later requires a fixture edit, log SM's whitelist expansion in `## 4. Increment` rather than modifying files silently ([[increment-and-handback]]). [RAW-04#1.2, RAW-04#1.3, S33]

## On-Demand `Ideate` and Co-Developer Calibration

- Skip ideation when the engineering route is clear; however, any technical option that alters proof semantics or user-visible value boundaries must hit a PO (or delegated SM) checkpoint first ([[delegation-and-authority]]). [RAW-01#1.2, RAW-04#1.3, RAW-08#1.5]
- When genuine UX or architecture tradeoffs exist, read `ideate.md` and pull `Ideate` (`cross-domain-reference-scan.md` -> fresh `independent-solution-sketches.md` subagents, PO taste collision or `prototype-to-decide.md`, and `interaction-storyboard.md`, [[ideo-discovery-and-prototypes]]) before `Gate (How -> Increment)`. [RAW-04#1.3, RAW-05#1.3, S31, S35]
- Under `po-as-developer` ([[five-roles]]), scout facts into a strawman `## 3. How` and calibrate taste on 2–4 representative samples (recording station notes in `## 4. Increment`, [[session-handoff]]) before solo plumbing closeout. [RAW-02#1.3, RAW-04#1.3, RAW-05#1.3, S35]

## Related nodes

- [[increment-and-handback]] (`workflows/increment-and-handback.md`) — Ch 4 build, hard stop & remediation
- [[stage-gates]] (`workflows/stage-gates.md`) — `Gate (How -> Increment)`
- [[board-extraction]] (`artifacts/board-extraction.md`) — 2-col `How` `✓ ` ticks
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — pre-`How` scope
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — proof checkpoints
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — `Ideate` methods
- [[five-roles]] (`roles/five-roles.md`) — `po-as-developer`
