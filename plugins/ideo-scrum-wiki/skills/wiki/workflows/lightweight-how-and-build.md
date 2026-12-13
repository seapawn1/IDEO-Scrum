---
name: lightweight-how-and-build
description: "Minimal 2-col Slice | Actionable Plan How, on-demand Ideate, scoped Increment build, and Dev hard stop before Gate (Increment -> Test)."
aliases: ["lightweight-how", "emergent How plan", "handback out-of-scope", "stop before chapter 5", "per-file git staging", "separate log and product commits", "bounded Test remediation"]
sources: [RAW-01#1.1, RAW-01#1.2, RAW-01#1.3, RAW-02#1.1, RAW-02#1.2, RAW-02#1.3, RAW-02#2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-04#2, RAW-05#1.1, RAW-05#1.3, RAW-06#1.1, RAW-08#1.1, RAW-08#1.4, RAW-08#1.5, RAW-09#1.1, RAW-10#1.3, SGEP-2026.1, S28, S29, S30, S31, S32, S33, S34, S35, S36, S37]
updated: "2026-12-13"
---

# Lightweight Emergent `How` and `Increment` Execution

Developers draft a 2-column `| Slice | Actionable Plan |` `## 3. How` (`Ideate` on tradeoffs), build `## 4. Increment` in Git bounds without prototypes, and stop hard before `Gate (Increment -> Test)`.

## Lightweight Emergent `How` (`lightweight-how`)

- Write `## 3. How` with 2 columns `| Slice | Actionable Plan |` (`lightweight-how`, retiring `no-steps`; 1–2 crisp sentences/cell, prefix col 1 with `✓ ` when done and `(PBI-xxx)` on multi-PBI Sprints, ch 4 holds notes; was table-free until 2026-12-13, [source: RAW-09 §1.1 | as-of: 2026-12-13]; was no ticks until 2026-12-13, [source: RAW-10 §1.3 | as-of: 2026-12-13]), surfacing micro-decisions before `Gate (How -> Increment)` ([[board-extraction]]). [source: RAW-04 §1.3, RAW-09 §1.1, RAW-10 §1.3, SGEP-2026.1, S28, S34 | as-of: 2026-12-13]
- Skip ideation on clear routes (routes changing proof or value bounds hit a PO checkpoint first, [[delegation-and-authority]]); on UX/architecture tradeoffs, read `ideate.md` and pull `Ideate` (`cross-domain-reference-scan.md` -> fresh `independent-solution-sketches.md` subagents, PO taste or `prototype-to-decide.md`, `interaction-storyboard.md`, [[ideo-discovery-and-prototypes]]) before `Gate (How -> Increment)` ([[stage-gates]]). [source: RAW-01 §1.2, RAW-04 §1.3, RAW-05 §1.3, RAW-08 §1.5, S31, S35, S36 | as-of: 2026-12-12]
- On bounded bugfix/contract Sprints, lock writable/read-only bounds; if `## 5. Test` needs a fixture edit, log SM's whitelist expansion in `## 4. Increment` (never silently). [source: RAW-04 §1.2, RAW-04 §1.3, S33 | as-of: 2026-12-12]
- Under `po-as-developer` ([[five-roles]]), scout facts into a strawman `## 3. How`, calibrating on 2–4 samples or ch 4 notes ([[session-handoff]]) before solo plumbing closeout. [source: RAW-02 §1.3, RAW-04 §1.3, RAW-05 §1.3, S35, S36 | as-of: 2026-12-12]

## Scoped Build and Out-of-Scope Handback (`handback out-of-scope`)

- Preflight builds: check tools (`TOOL_UNMOUNTED` stop) and worktree `cwd`/branch/`HEAD` (ff `main`), halting at `0 B` on mismatch (`change_directory` only with SM auth + re-check) or turn-end drift (no `main` edits/home reads). [source: RAW-02 §1.1, RAW-02 §1.3, RAW-02 §2, S29, S30, S31, S32, S33 | as-of: 2026-12-12]
- Honor scope, `Gate (How -> Increment)` Git bounds ([[stage-gates]]), and [[sprint-setup-and-splitting]] shared-file barriers (merge `main`, re-locate by ID/heading), staging per file (`per-file git staging`, `git add <file>`, never `ScrumBoard.html`) with zero mid-build verifiers ([[context-protection]]). [source: RAW-02 §1.2, RAW-02 §2, RAW-04 §1.1, RAW-04 §1.2, S29, S30, S31, S34 | as-of: 2026-12-12]
- Under a fixed `Sprint Goal`, absorb tiny in-scope tweaks mid-build, handing new items back to SM/PO for `ProductBacklog.md` ([[product-log]]) before re-scoping (`0 B` out-of-bounds diff). [source: RAW-02 §2, RAW-04 §1.1, RAW-04 §2, S32, S36 | as-of: 2026-12-12]
- On template/hook/board edits, keep `SprintBacklog.md` on installed schema through `How`, migrating atomically in ch 4 (`0 B` on other `ProductBacklog.md` rows). [source: RAW-01 §1.3, RAW-04 §1.2, S34 | as-of: 2026-12-12]
- Probe assumptions via disposable `Prototype <-> Test` outside Increments, deleting Sprint prototypes at close ([[ideo-discovery-and-prototypes]], [[sprint-close-and-retro]]). [source: RAW-02 §2, RAW-05 §1.1, RAW-05 §1.3 | as-of: 2026-12-12]
- Log edits, self-checks, pivots, and deviations in ch 4 ([[session-handoff]], [[terms-and-templates]]), separating `scrum/` log commits from product commits (`separate log and product commits`). [source: RAW-01 §1.1, RAW-04 §1.2, RAW-04 §1.3, RAW-08 §1.5, S35, S36 | as-of: 2026-12-12]
- In `po-as-developer` walkthroughs, fork a worktree worker on a settled slice (`0` outside/`SprintBacklog.md` edits) while the lead keeps context and merges later ([[context-protection]]). [source: RAW-02 §1.2, RAW-04 §1.3, S35 | as-of: 2026-12-12]

## Hard Stop Before `Gate (Increment -> Test)` (`stop before chapter 5`)

- Devs finish code, ch 4 self-checks, cleanup, and local commits, stopping hard BEFORE `Gate (Increment -> Test)` with it pending and `## 5. Test` blank (was ungated until 2026-12-12, [source: RAW-08 §1.1, RAW-08 §1.4 | as-of: 2026-12-12]) — zero `## 5. Test` prose or `Test` subagents ([[stage-gates]], [[independent-test]]). [source: RAW-02 §2, RAW-04 §1.2, RAW-08 §1.1, RAW-08 §1.4, S29, S31, S32, S33, S34, S36, S37 | as-of: 2026-12-12]
- Hold `0 B` diff during SM audits; on `bounded Test remediation`, check `git status` to preserve uncommitted SM `SprintBacklog.md` edits ([[session-handoff]]), commit whitelisted fixes after serial checks, and log only in `## 4. Increment`, keeping `## 5. Test` untouched. [source: RAW-02 §2, RAW-04 §1.2, RAW-04 §2, RAW-06 §1.1, S30, S31, S32, S33, S36 | as-of: 2026-12-12]

## Related nodes

- [[stage-gates]] (`workflows/stage-gates.md`) — `How -> Increment`
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — barriers
- [[five-roles]] (`roles/five-roles.md`) — Dev bounds
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — proof
- [[ideo-discovery-and-prototypes]] (`workflows/ideo-discovery-and-prototypes.md`) — `Ideate`
- [[session-handoff]] (`workflows/session-handoff.md`) — ch 4
- [[independent-test]] (`workflows/independent-test.md`) — ch 5
