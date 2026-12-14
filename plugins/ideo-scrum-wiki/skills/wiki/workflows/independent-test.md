---
name: independent-test
description: "Non-builder chapter 5 Test orchestration, frozen section 2.2 pass criteria, check-script calibration, and three-ledger Output/Outcome/Risk evidence."
aliases: ["reviewer-required", "tests-criteria-first", "record-the-tests", "check-script-misses", "chapter 5 Test", "isolated runtime probes", "red-light gate self-test", "verification-shrink-not-skip"]
sources: [RAW-02#1.2, RAW-04#1.2, RAW-05#1.3, RAW-06#1.1, RAW-06#1.2, RAW-06#2.2, RAW-07#1.1, RAW-08#1.1, RAW-08#1.4, RAW-08#1.5, RAW-11#1.1, SGEP-2026.1, S28, S29, S30, S31, S32, S33, S35, S36, S37]
updated: "2026-12-14"
---

# Independent `## 5. Test` Verification and Three-Ledger Evidence

`## 5. Test` separates builder and verifier (`reviewer-required`): Dev stops with `## 5. Test` blank, and SM checks frozen `§2.2` bars across three ledgers.

## Non-Builder Review Orchestration (`reviewer-required`)

- Once `Gate (Increment -> Test)` opens `## 5. Test` (was an ungated `4. Increment -> 5. Test` handoff until 2026-12-12, [source: RAW-08 §1.1, RAW-08 §1.4 | as-of: 2026-12-12]; [[stage-gates]], [[lightweight-how-and-build]]), builders (including `po-as-developer`) leave `## 5. Test` untouched with zero `Test` subagents and never self-review (`reviewer-required`, [[departures]]), keeping Sprint `Test` distinct from formative IDEO `Test` ([[ideo-discovery-and-prototypes]]). [source: RAW-04 §1.2, RAW-05 §1.3, RAW-06 §1.1, RAW-07 §1.1, RAW-08 §1.1, RAW-08 §1.4, S35, S36, S37 | as-of: 2026-12-12]
- Default `## 5. Test` to SM ([[context-protection]]), combining commitment checks, suite/validator subagents, zero-bias `review` subagents (large diffs + 1–2 file SM edits), runtime probes, and `stakeholder` critiques ([[stakeholder-review]]: literal AC pass != automatic green light — check holistic UX, cross-file regressions, and stakeholder satisfaction gaps), logging adopt/deviation/PBI dispositions. [source: RAW-02 §1.2, RAW-04 §1.2, RAW-06 §1.1, RAW-08 §1.4, RAW-08 §1.5, S28, S29, S32, S36 | as-of: 2026-12-12]
- On major changes or PO request, run cross-model CLI reviewers *after* deterministic checks before Review (one pass on `origin/main..HEAD`, serial follow-ups; was minus `scrum/sprint/` until 2026-12-14) as read-only no-daemon Code Reviewers (not [[stakeholder-review]]): check clean `git status`/0 processes, log model IDs, and verify `file:line` leads first. [source: RAW-02 §1.2, RAW-06 §1.1, RAW-06 §2.2, RAW-08 §1.4, RAW-11 §1.1, S28, S33, S36 | as-of: 2026-12-14]

## Frozen Criteria and Check-Script Calibration (`tests-criteria-first`)

- Freeze test methods and pass bars in `SprintBacklog.md §2.2` before `## 5. Test` ([[team-and-refinement]], piloting probes on non-exam baseline samples first, never weakening frozen bars post-run); routine Sprints run deterministic checks, validators, runtime probes, and `stakeholder` review on touched surfaces (headless LLM suites only when PO asks). [source: RAW-02 §1.2, RAW-04 §1.2, RAW-06 §1.1, RAW-08 §1.5, S29, S36 | as-of: 2026-12-12]
- Keep check scripts no stricter than conventions (`check-script-misses`, calibrating per root cause); on script/parser/path edits, audit test counts, prove check/lint gates fail on real/mutated negatives and state mechanical blind spots (`red-light gate self-test`), test multi-shape negative fixtures, subdoc links, and parser traps (`####`, `**:**`, key collisions), and shrink samples over skipping real checks (`verification-shrink-not-skip`). [source: RAW-06 §1.1, RAW-08 §1.5, S33, S36, S37 | as-of: 2026-12-12]
- Keep negative prompts free of approval cues; on timeouts, check stream logs for load failures vs catalog loops (~360–420s headroom), preserving raw outputs and frozen SHA when appending replacements. [source: RAW-06 §1.1, S28 | as-of: 2026-12-12]

## Three Separate Evidence Ledgers in `## 5. Test` (`record-the-tests`)

- Bind `Output Done`, AC, and itemized risk/isolation checks to a frozen commit SHA (`0 B` Dev worktree freeze during diff audits so findings batch into one remediation commit); after fixes, re-run touched checks on the new SHA, audit diff lines as SM, and note carried-forward zero-diff items. [source: RAW-06 §1.1, SGEP-2026.1, S29, S30, S31, S32, S33, S36 | as-of: 2026-12-12]
- On UI, offline HTML, mount, or compaction checks (`isolated runtime probes`), verify host logs (`skill-invocation`/`runtime-context`, never self-reports) or live DOM (`navigator.onLine === false`, `<details>` `open`, `checkVisibility()`, height delta) — adding a failing positive control if UI commands bypass code paths (`/compact` vs `ToolResultPruner`), using private BOM-free UTF-8 temp dirs/profiles (no `dsh plugin add`, `?token=` echoes, or `main` `cwd`/full-perm binds), and unlinking junctions before temp deletion. [source: RAW-02 §1.2, RAW-06 §1.1, S29, S30, S32 | as-of: 2026-12-12]
- Store raw outputs outside the repo (summaries in `## 5. Test`), paraphrase retired terms, and split fixture strings against grep self-hits. [source: RAW-06 §1.1, RAW-06 §2.2, S29, S30 | as-of: 2026-12-12]
- Log `Outcome Done` ([[commitments-and-dod]]) apart from `Output Done`, marking long-horizon signals `not yet observed` without blocking `Test`. [source: RAW-06 §1.1, SGEP-2026.1, S28, S33 | as-of: 2026-12-12]
- Answer each `§1.2` risk `Yes`, `No`, or `Not yet observed` with evidence; mandatory risks block `Gate (Test -> Close)` if unproven or `No`. [source: RAW-04 §1.2, RAW-06 §1.1, S33 | as-of: 2026-12-12]
- Finish gates, diff/CLI reviews, and `stakeholder` critiques in `## 5. Test` *before* PO inspection at `Gate (Test -> Close)` ([[stage-gates]], [[sprint-close-and-retro]]). [source: RAW-02 §1.2, RAW-06 §1.1, RAW-06 §1.2, S36 | as-of: 2026-12-12]

## Related nodes

- [[context-protection]] (`roles/context-protection.md`) — SM
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — ch 4
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — `§2.2`
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — cards
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — close
