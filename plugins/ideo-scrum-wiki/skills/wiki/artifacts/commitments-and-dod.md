---
name: commitments-and-dod
description: "Fixed artifact commitments, dual Outcome/Output Done guardrails, mandatory canonical reading before Goal drafting, and zero-inference hook tables."
aliases: ["goal-fixed", "commitment-table", "dod-in-product-log", "commitments hook", "Outcome Done and Output Done", "failure-assumption inversion", "IDEO_SCRUM_COMMITMENTS", "end-state-goal", "risk-questions"]
sources: [RAW-01#1.2, RAW-01#1.3, RAW-03#1.2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-05#1.1, RAW-07#1.2, RAW-11#1.3, SG2020, SGEP-2026.1, S28, S29, S30, S32, S33, S34, S35, S36, S37]
updated: "2026-12-14"
---

# Fixed Commitments, Dual DoD, and Commitment Extraction

`Product`, `Product Goal`, dual `Definition of Done` (`Outcome Done` and `Output Done`), and `Sprint Goal` stay fixed per cycle while scope, AC, and `## 3. How` adapt; exact table headers drive zero-inference dual-host injection.

## Fixed Commitments and Mandatory Source Reading (`goal-fixed`)

- Hold `Product` (`§1.1`), `Product Goal` (`§1.2`), dual `DoD` (`§1.3`), and `Sprint Goal` (`SprintBacklog.md §1.1`) fixed per cycle (`goal-fixed`), adapting scope/AC/`How` without weakening `Output Done` or editing `§1.1` mid-Sprint (close or cancel first, [[sprint-setup-and-splitting]]); `end-state-goal.md` bars unilateral Dev or un-delegated SM Goal edits, while delegated SM holds parity ([[delegation-and-authority]]). [source: RAW-01 §1.2, RAW-01 §1.3, RAW-04 §1.1, SG2020, SGEP-2026.1, S30, S36 | as-of: 2026-12-12]
- Keep `§1.1 Product` crisp on what, who, and how (lists below) and hold one medium-term `§1.2 Product Goal`, fulfilling or abandoning on evidence first (note pivot date/evidence below `§1.2`, no revision table; prune at Review, [[product-log]]). [source: RAW-01 §1.3, RAW-03 §1.2, SG2020, SGEP-2026.1, S29 | as-of: 2026-12-12]
- Set an upfront goal or question for open research ([[ideo-discovery-and-prototypes]]), revising on disproving evidence. [source: RAW-01 §1.3, RAW-05 §1.1 | as-of: 2026-12-12]
- Before drafting or inspecting `Product`, `Product Goal`, `DoD`, or `Sprint Goal` (even post-compaction, [[session-handoff]]), read the full `scrum-kernel` `scrum-artifact-*.md` file plus `sprint-kernel`'s `end-state-goal.md` and `risk-questions.md` on disk — rereading to revise if drafted from summary tables alone — so Goals state observable end states (no `"whether..."`, option lists, or tasks), with context below. [source: RAW-01 §1.3, RAW-04 §1.3, SG2020, SGEP-2026.1, S30, S35, S37 | as-of: 2026-12-12]
- Frame Sprint `§1.2` risks (`2–5` rows, collapsed on trivial fixes) via `failure-assumption inversion`: pair fragile premises with one atomic `## 5. Test` question per row ([[independent-test]], no bundled reminders), keeping standing bars in `§1.3`. [source: RAW-01 §1.3, RAW-04 §1.1, RAW-04 §1.2, S28, S30, S32 | as-of: 2026-12-12]

## Dual Definition of Done (`dod-in-product-log`)

- Keep two `ProductBacklog.md §1.3` tables: `Outcome Done` (`Guardrail | Signal`, value) and `Output Done` (`Guardrail | Standard`, quality) (was `Commitment | Signal` and `Commitment | Standard` until 2026-12-10). [source: RAW-01 §1.3, RAW-03 §1.2, SGEP-2026.1, S29, S34 | as-of: 2026-12-12]
- Keep `§1.3` universal (no Sprint DoD; item checks in PBI AC, [[product-log]]; focal bars in `§2.2`, [[team-and-refinement]]): `Outcome Done` states value signals (no bugs, open PBIs, role habits, disabled suites, or mixed axes); `Output Done` covers universal quality/secret hygiene, not repo `AGENTS.md`/Git chores. [source: RAW-01 §1.3, RAW-03 §1.2, RAW-04 §1.3, SGEP-2026.1, S29, S30 | as-of: 2026-12-12]

## Zero-Inference Table Contract and Runtime Injection (`commitment-table`)

- Use one-row unbolded `| Commitment | <text> |` (`| 承诺 | ... |`), `§1.3` `Guardrail | Signal`/`Standard` (`护栏 | 信号`/`标准`), and `§1.2` `Risk | Question` (`风险 | 验证问题`); `commitments.sh` and `dsh/commitments.js` inject semicolon-joined col-1 `10–18` char anchors + a `scrum/ProductBacklog.md §1.3` pointer with byte parity (skipping `<...>` or dash-only rows and omitting empty DoD lines). [source: RAW-01 §1.3, RAW-07 §1.2, S29, S30, S34 | as-of: 2026-12-12]
- Both hooks scan `ProductBacklog.md` and active `sprint-*/SprintBacklog.md` (ignoring any uncleaned legacy archive folder; was ignoring `scrum/sprint/` until 2026-12-14, [source: RAW-11 §1.3 | as-of: 2026-12-14]; [[scrum-workspace]]), matching `§1.3` `Guardrail` (`护栏`, rejecting legacy `Commitment`) and injecting `Sprint Risks (<id>):` (`本期风险`) only when `n_sprints == 1` (`IDEO_SCRUM_COMMITMENTS=off` disables; check `Now`/`Gate`, [[stage-gates]]); on header cutovers, keep `main` on old headers until atomic merge ([[lightweight-how-and-build]]). [source: RAW-01 §1.3, RAW-04 §1.2, RAW-07 §1.2, RAW-11 §1.3, S29, S33, S34, S35 | as-of: 2026-12-14]
- Scope parsing to Ch 1 outside fences (`<= ch1Level`, sparing `####`, H1s, Ch 2+, duplicate DoD), re-injecting on `UserPromptSubmit` only on `.fp` diff (exit `0`), stopping at nearest `.git`, and rejecting symlinked state dirs. [source: RAW-01 §1.3, RAW-07 §1.2, S28, S29, S33 | as-of: 2026-12-12]
- Split Ch 1 tiers: goals use `Commitment`, `§1.3` bars `Guardrail`, and `§1.2` bets `Risk` so premises are tested, not defended. [source: RAW-01 §1.3, S33, S34 | as-of: 2026-12-12]

## Related nodes

- [[product-log]] (`artifacts/product-log.md`) — `ProductBacklog.md`
- [[scrum-workspace]] (`artifacts/scrum-workspace.md`) — `scrum/` layout
- [[sprint-setup-and-splitting]] (`workflows/sprint-setup-and-splitting.md`) — Goal pivots
- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — Goal parity
- [[stage-gates]] (`workflows/stage-gates.md`) — Goal reread
- [[independent-test]] (`workflows/independent-test.md`) — three ledgers
- [[lightweight-how-and-build]] (`workflows/lightweight-how-and-build.md`) — cutover
- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — hooks
