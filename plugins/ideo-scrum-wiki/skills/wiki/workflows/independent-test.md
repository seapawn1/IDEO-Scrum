---
name: independent-test
description: "Non-builder ## 5. Test, frozen §2.2 bars, check calibration, and 3-ledger evidence."
aliases: ["reviewer-required", "tests-criteria-first", "record-the-tests", "check-script-misses", "chapter 5 Test", "isolated runtime probes", "red-light gate self-test", "verification-shrink-not-skip"]
sources: [RAW-02#1.2, RAW-04#1.2, RAW-05#1.3, RAW-06#1.1, RAW-06#1.2, RAW-06#2.2, RAW-07#1.1, RAW-08#1.1, RAW-08#1.4, RAW-08#1.5, SGEP-2026.1, S28, S29, S30, S31, S32, S33, S35, S36, S37]
updated: "2026-12-22"
---

# Independent `## 5. Test` and Three-Ledger Evidence

`## 5. Test` separates builder from verifier (`reviewer-required`): Dev leaves it blank; SM checks frozen `§2.2` bars across three ledgers.

## Non-Builder Orchestration (`reviewer-required`)

- After `Gate (Increment -> Test)` opens `## 5. Test` ([[stage-gates]], [[increment-and-handback]]), builders (including `po-as-developer`) leave `## 5. Test` untouched with zero `Test` subagents and never self-review ([[departures]]), distinct from IDEO `Test` ([[ideo-discovery-and-prototypes]]). [RAW-04#1.2, RAW-05#1.3, RAW-06#1.1, RAW-07#1.1, RAW-08#1.1, RAW-08#1.4, S35]
- Default `## 5. Test` to SM ([[context-protection]]), combining commitment checks, suite/validator subagents, zero-bias `review` subagents (large diffs + 1–2 file SM edits), runtime probes, and `stakeholder` critiques ([[stakeholder-review]]: literal AC != auto-green — check UX, cross-file regressions, and satisfaction gaps), logging adopt/deviation/PBI dispositions. [RAW-02#1.2, RAW-04#1.2, RAW-06#1.1, RAW-08#1.4, RAW-08#1.5, S32]
- On major changes or PO request, run cross-model CLI reviewers *after* deterministic checks before Review (one pass on `origin/main..HEAD`, serial follow-ups) as read-only no-daemon Code Reviewers (not [[stakeholder-review]]): verify clean `git status`/0 processes, log model IDs, and verify `file:line` leads first. [RAW-02#1.2, RAW-06#1.1, RAW-06#2.2, RAW-08#1.4, S28, S33, S36]

## Frozen Criteria and Check Calibration (`tests-criteria-first`)

- Freeze test methods and pass bars in `§2.2` before `## 5. Test` ([[team-and-refinement]]), piloting probes on non-exam baselines first and never weakening bars post-run; routine Sprints run deterministic checks, validators, runtime probes, and `stakeholder` review on touched surfaces (headless LLM suites only when PO asks). [RAW-02#1.2, RAW-04#1.2, RAW-06#1.1, RAW-08#1.5, S29]
- Keep check scripts no stricter than conventions (`check-script-misses`, calibrated per root cause); on script/parser/path edits, audit test counts, prove gates fail on real/mutated negatives and state mechanical blind spots (`red-light gate self-test`), cover multi-shape negatives, subdoc links, and parser traps (`####`, `**:**`, key collisions), and shrink samples over skipping checks (`verification-shrink-not-skip`). [RAW-06#1.1, RAW-08#1.5, S33, S36, S37]
- Keep negative prompts free of approval cues; on timeouts, inspect stream logs for load failures vs catalog loops (~360–420s headroom), preserving raw outputs and the frozen SHA on replacements. [RAW-06#1.1, S28]

## Three Evidence Ledgers (`record-the-tests`)

- Bind `Output Done`, AC, and risk/isolation checks to a frozen commit SHA (`0 B` Dev freeze during diff audits, batching fixes into one remediation commit); after fixes, re-run touched checks on the new SHA, audit diff lines as SM, and note carried-forward zero-diff items. [RAW-06#1.1, SGEP-2026.1, S29, S30, S31, S32, S33, S36]
- On UI, offline HTML, mount, or compaction checks (`isolated runtime probes`), verify host logs (`skill-invocation`/`runtime-context`, never self-reports) or live DOM (`navigator.onLine === false`, `<details>` `open`, `checkVisibility()`, height delta). [RAW-02#1.2, RAW-06#1.1, S29, S30, S32]
- Add a failing positive control when UI commands bypass code paths (`/compact` vs `ToolResultPruner`, [[dsh-runtime]]), in private BOM-free UTF-8 temp dirs/profiles (no `dsh plugin add`, `?token=` echoes, or `main` `cwd`/full-perm binds), unlinking junctions before deletion. [RAW-02#1.2, RAW-06#1.1, S29, S30, S32]
- Store raw outputs outside the repo (summaries in `## 5. Test`), paraphrase retired terms, and split fixture strings against grep self-hits. [RAW-06#1.1, RAW-06#2.2, S29, S30]
- Log `Outcome Done` ([[commitments-and-dod]]) apart from `Output Done`, marking long-horizon signals `not yet observed` without blocking `Test`. [RAW-06#1.1, SGEP-2026.1]
- Answer each `§1.2` risk `Yes`, `No`, or `Not yet observed` with evidence; mandatory risks block `Gate (Test -> Close)` if unproven or `No`. [RAW-04#1.2, RAW-06#1.1]
- Finish all gates, diff/CLI reviews, and `stakeholder` critiques *before* PO inspection at `Gate (Test -> Close)` ([[stage-gates]], [[sprint-close-and-retro]]). [RAW-02#1.2, RAW-06#1.1, RAW-06#1.2, RAW-08#1.4]

## Related nodes

- [[context-protection]] (`roles/context-protection.md`) — SM
- [[increment-and-handback]] (`workflows/increment-and-handback.md`) — Ch 4
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — `§2.2`
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — cards
- [[dsh-runtime]] (`architecture/dsh-runtime.md`) — DSH
- [[sprint-close-and-retro]] (`workflows/sprint-close-and-retro.md`) — close
