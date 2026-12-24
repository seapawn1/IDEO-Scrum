---
name: increment-and-handback
description: "Scoped ## 4. Increment build, Git staging/handback, hard stop before Gate (Increment -> Test) with blank Ch 5, and bounded remediation leaving Ch 5 untouched."
aliases: ["handback out-of-scope", "stop before chapter 5", "per-file git staging", "separate log and product commits", "bounded Test remediation"]
sources: [RAW-01#1.1, RAW-01#1.3, RAW-02#1.1, RAW-02#1.2, RAW-02#1.3, RAW-02#2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-04#2, RAW-05#1.1, RAW-05#1.3, RAW-06#1.1, RAW-08#1.1, RAW-08#1.4, RAW-08#1.5, S29, S30, S31, S32, S33, S34, S35]
updated: "2026-12-24"
---

# Scoped `## 4. Increment` Execution, Handback, and Pre-`Test` Hard Stop

After `Gate (How -> Increment)` signs ([[lightweight-how-and-build]]), Developers build strictly inside worktree and Git bounds, hand out-of-scope discoveries back to SM/PO, and stop hard before `Gate (Increment -> Test)` without touching `## 5. Test`.

## Scoped Build and Out-of-Scope Handback (`handback out-of-scope`)

- Preflight every build before writing a byte: verify mounted tools (`TOOL_UNMOUNTED` stop) and worktree `cwd`/branch/`HEAD` (fast-forwarding local `main`), halting at `0 B` diff on mismatch (`change_directory` only with SM authorization plus re-check) or drift (zero `main` edits or host home reads). [RAW-02#1.1, RAW-02#1.3, RAW-02#2, S31, S32, S33]
- Honor `§2.2` scope, `Gate (How -> Increment)` Git bounds ([[stage-gates]]), and [[sprint-setup-and-splitting]] shared-file barriers (merge `main` and re-locate targets by ID/heading); stage files explicitly by path (`per-file git staging`, `git add <file>`, never `ScrumBoard.html`), and spawn zero mid-build verifier subagents ([[context-protection]]). [RAW-02#1.2, RAW-02#2, RAW-04#1.1, RAW-04#1.2, S29, S30, S31]
- Under a fixed `Sprint Goal`, absorb tiny in-scope tweaks while handing newly surfaced out-of-scope items to SM/PO for `ProductBacklog.md` ([[product-log]]) before re-scoping (`0 B` out-of-bounds diff). [RAW-02#2, RAW-04#1.1, RAW-04#2, S32]
- On template, hook, or board schema cutover Sprints, keep `SprintBacklog.md` on the installed schema through `How` and migrate it atomically during `## 4. Increment`, holding all other `ProductBacklog.md` rows at `0 B` diff. [RAW-01#1.3, RAW-04#1.2, S34]
- Probe risky assumptions via rough, disposable `Prototype <-> Test` artifacts kept strictly outside formal Increments, deleting Sprint-internal temporary prototypes at Sprint closeout while standalone `scrum/ideo-*/` folders may retain unapplied prototypes after deleting closed `IdeoBacklog.md` and merged branches ([[ideo-discovery-and-prototypes]], [[sprint-close-and-retro]]). [RAW-02#2, RAW-05#1.1, RAW-05#1.3]
- Record edits, developer self-checks, empirical pivots, and intentional convention deviations in `## 4. Increment` ([[session-handoff]], [[terms-and-templates]]), keeping `scrum/` log commits separate from product commits (`separate log and product commits`). [RAW-01#1.1, RAW-04#1.2, RAW-04#1.3, RAW-08#1.5]
- In `po-as-developer` runs, fork a worktree worker on a settled slice (`0 B` outside the slice or in `SprintBacklog.md`) while the lead preserves main context and merges afterward ([[context-protection]]). [RAW-02#1.2, RAW-04#1.3, S35]

## Hard Stop Before `Gate (Increment -> Test)` and Remediation (`stop before chapter 5`)

- On initial delivery, finish code, `## 4. Increment` self-checks, cleanup, and local commits, then stop hard BEFORE `Gate (Increment -> Test)` — leaving that Gate pending and **`## 5. Test` completely blank** (was ungated until 2026-12-12) with zero Chapter 5 prose and zero `Test` subagents ([[stage-gates]], [[independent-test]]). [RAW-02#2, RAW-04#1.2, RAW-08#1.1, RAW-08#1.4]
- Hold `0 B` diff during SM audits; when recalled for `bounded Test remediation` after `## 5. Test` has findings, check `git status` to preserve uncommitted SM `SprintBacklog.md` edits ([[session-handoff]]), commit whitelisted fixes after serial checks, log remediation notes strictly in `## 4. Increment`, and leave existing **`## 5. Test` untouched** (never wiping or editing SM's Chapter 5 evidence). [RAW-02#2, RAW-04#1.2, RAW-04#2, RAW-06#1.1, S30, S31, S33]

## Related nodes

- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — 3-col `## 3. How` planning
- [[stage-gates]] (`workflows/stage-gates.md`) — `How -> Increment -> Test` Gates
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — shared-file barriers
- [[five-roles]] (`roles/five-roles.md`) — Dev execution bounds
- [[session-handoff]] (`workflows/session-handoff.md`) — Ch 4 notes & staggered writes
- [[independent-test]] (`workflows/independent-test.md`) — Ch 5 independent verification
- [[product-log]] (`artifacts/product-log.md`) — out-of-scope PBIs
- [[context-protection]] (`roles/context-protection.md`) — zero mid-build verifiers
