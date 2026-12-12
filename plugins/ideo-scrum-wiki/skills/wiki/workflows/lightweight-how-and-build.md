---
name: lightweight-how-and-build
description: "Table-free emergent How planning, on-demand Ideate for tradeoffs, out-of-scope handback during Increment build, and hard Developer stop before chapter 5."
aliases: ["lightweight-how", "emergent How plan", "handback out-of-scope", "stop before chapter 5", "per-file git staging", "separate log and product commits", "bounded Test remediation"]
sources: [RAW-01#1.1, RAW-01#1.2, RAW-01#1.3, RAW-02#1.1, RAW-02#1.2, RAW-02#1.3, RAW-02#2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-04#2, RAW-05#1.1, RAW-05#1.3, RAW-06#1.1, SGEP-2026.1, S28, S29, S30, S31, S32, S33, S34, S35, S36, S37]
updated: "2026-12-12"
---

# Lightweight Emergent `How` and `Increment` Execution

In `## 3. How`, Developers write a table-free emergent plan sufficient to start, pulling `Ideate` only for tradeoffs. In `## 4. Increment`, builders honor Git bounds, hand back extra scope, keep prototypes out of Increments, and stop before `## 5. Test`.

## Lightweight Emergent `How` (`lightweight-how`)

- Write `SprintBacklog.md ## 3. How` as a concise plan sufficient to start (`lightweight-how`, retiring `no-steps` bans; no work-block tables or ticks), surfacing micro-decisions beyond PO words with defaults before `Gate (How -> Increment)` and adapting on evidence. [source: RAW-04 §1.3, SGEP-2026.1, S28, S34 | as-of: 2026-12-12]
- Skip ideation on clear routes (ask PO first if a route redefines proof or meaning, [[delegation-and-authority]]); on UX/architecture tradeoffs, read `ideo-kernel`'s `ideate.md` and pull `Ideate` (`cross-domain-reference-scan.md` feeding separate cards to fresh `independent-solution-sketches.md` subagents, PO taste collision or `prototype-to-decide.md`, and `interaction-storyboard.md`, [[ideo-discovery-and-prototypes]]) before `Gate (How -> Increment)` ([[stage-gates]]). [source: RAW-01 §1.2, RAW-04 §1.3, RAW-05 §1.3, S31, S35, S36 | as-of: 2026-12-12]
- On bounded bugfix/contract Sprints, lock writable/read-only file bounds; if `## 5. Test` needs a fixture edit, log SM's whitelist expansion in `## 4. Increment` rather than widening silently. [source: RAW-04 §1.2, RAW-04 §1.3, S33 | as-of: 2026-12-12]
- Under `po-as-developer` ([[five-roles]]), scout facts into a strawman `## 3. How` and calibrate on 2–4 samples or ch 4 station notes ([[session-handoff]]) before solo AI plumbing closeout. [source: RAW-02 §1.3, RAW-04 §1.3, RAW-05 §1.3, S35, S36 | as-of: 2026-12-12]

## Scoped Build and Out-of-Scope Handback (`handback out-of-scope`)

- Preflight isolated builds: verify tools (`TOOL_UNMOUNTED` stop) and worktree `cwd`/branch/`HEAD` (ff local `main`), halting at `0 B` diff on mismatch (`change_directory` only on SM authorization + re-check) or turn-end `cwd` switches without `main` edits or home-dir reads. [source: RAW-02 §1.1, RAW-02 §1.3, RAW-02 §2, S29, S30, S31, S32, S33 | as-of: 2026-12-12]
- Honor scope, `Gate (How -> Increment)` Git bounds ([[stage-gates]]), and [[sprint-setup-and-splitting]] shared-file barriers (merging `main` and re-locating by ID/heading post-upstream), staging per file (`per-file git staging`, `git add <file>`, never `ScrumBoard.html`) with zero mid-build verifiers ([[context-protection]]). [source: RAW-02 §1.2, RAW-02 §2, RAW-04 §1.1, RAW-04 §1.2, S29, S30, S31, S34 | as-of: 2026-12-12]
- Absorb tiny `Sprint Goal` tweaks mid-build, but hand back new items to SM/PO for `ProductBacklog.md` filing ([[product-log]]) before re-scoping (zero out-of-bounds diff). [source: RAW-02 §2, RAW-04 §1.1, RAW-04 §2, S32, S36 | as-of: 2026-12-12]
- On template/hook/board-parser edits, keep `SprintBacklog.md` on the installed schema through `How`, migrating active logs atomically in `## 4. Increment` at `0 B` diff on other `ProductBacklog.md` rows. [source: RAW-01 §1.3, RAW-04 §1.2, S34 | as-of: 2026-12-12]
- Probe assumptions via disposable `Prototype <-> Test` outside Increments, deleting Sprint prototypes at close ([[ideo-discovery-and-prototypes]], [[sprint-close-and-retro]]). [source: RAW-02 §2, RAW-05 §1.1, RAW-05 §1.3 | as-of: 2026-12-12]
- Log edits, self-checks, pivots, and deviations in `## 4. Increment` ([[session-handoff]], [[terms-and-templates]]), separating `scrum/` log commits from product commits (`separate log and product commits`). [source: RAW-01 §1.1, RAW-04 §1.2, RAW-04 §1.3, S35, S36 | as-of: 2026-12-12]
- In `po-as-developer` walkthroughs, fork a worktree worker locked to a settled slice (zero outside/`SprintBacklog.md` edits) while the lead session keeps context and merges links later ([[context-protection]]). [source: RAW-02 §1.2, RAW-04 §1.3, S35 | as-of: 2026-12-12]

## Hard Stop Before `## 5. Test` (`stop before chapter 5`)

- Having no `Gate` between `## 4. Increment` and `## 5. Test` only spares PO wait for SM takeover ([[stage-gates]]) and never lets builders cross chapters: finish edits, ch 4 self-checks (cleaning temp renders), and commits leaving `## 5. Test` blank for SM (was sometimes Dev-prefilled until 2026-12-12) — zero `## 5. Test` prose or `Test` subagents ([[independent-test]]). [source: RAW-02 §2, RAW-04 §1.2, S29, S31, S32, S33, S34, S36, S37 | as-of: 2026-12-12]
- Hold `0 B` worktree diff during SM audits; on `bounded Test remediation`, check `git status` to preserve uncommitted SM `SprintBacklog.md` edits ([[session-handoff]]), commit whitelisted fixes after serial self-checks, and log notes only in `## 4. Increment`, leaving `## 5. Test` blank. [source: RAW-02 §2, RAW-04 §1.2, RAW-04 §2, RAW-06 §1.1, S30, S31, S32, S33, S36 | as-of: 2026-12-12]

## Related nodes

- [[stage-gates]] (`workflows/stage-gates.md`) — `How -> Increment`
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — barriers
- [[five-roles]] (`roles/five-roles.md`) — Dev bounds
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — proof
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — `Ideate`
- [[session-handoff]] (`workflows/session-handoff.md`) — ch 4
- [[independent-test]] (`workflows/independent-test.md`) — ch 5
