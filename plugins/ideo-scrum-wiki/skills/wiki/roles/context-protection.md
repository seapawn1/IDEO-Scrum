---
name: context-protection
description: "Scrum Master context protection, SuperAgent briefs, complexity-tiered Workflow, candor, and multi-modal Test routing."
aliases: ["master-context-first", "who-gets-which-work", "orchestrator context window", "superagent brief", "artifact-led handoff", "attention by impact", "model-alias readback", "candor-over-sycophancy", "complexity-tiered Workflow"]
sources: [RAW-01#1.2, RAW-02#1.2, RAW-02#1.3, RAW-02#1.4, RAW-02#2, RAW-04#1.1, RAW-04#1.2, RAW-04#1.3, RAW-05#1.3, RAW-06#1.1, RAW-07#1.3, RAW-08#1.2, RAW-08#1.4, RAW-08#1.5, RAW-12#1.2, RAW-12#1.3, S29, S33, S34, S35, S36]
updated: "2026-12-26"
---

# Scrum Master Context Protection and Work Routing

Protecting SM's context window (`master-context-first`) anchors orchestration: staying on `main`, SM delegates bulk reads, builds, board upkeep, and verbose checks to workers and subagents, reserving its window for commitments and synthesis.

## Protecting the Orchestrator Window

- Stay on `main` to coordinate roles and logs, never spending SM context on bulk source reads, search chains, debugging, or mid-Sprint `ScrumBoard.html` refreshes (routine board upkeep runs in a separate [[supporter-relay]] session, while on-demand or post-closeout asks in a single SM session go to a lightweight helper subagent reading [[stateless-board]] + [[board-extraction]] without switching roles). [RAW-02#1.2, RAW-02#1.4, RAW-07#1.3]
- Hold the cross-stage thread actively: steward `<track>/scrum/ProductBacklog.md` ([[product-log]]) and `<track>/scrum/sprint-NN-<suffix>/SprintBacklog.md` ([[session-handoff]]) while delegating bulk research, multi-file edits, and blind reviews. [RAW-02#1.2, RAW-12#1.3]
- Save PO attention for value, whole-draft taste, and irreversible bounds (`attention by impact`, letting SM and review subagents audit minor alignments, [[terms-and-templates]]); brief Devs with log anchors, PO quotes, [[stage-gates]] scope, and a `<= 30`-word SuperAgent note without dictating design — and when locked in a multi-track CC repo, pass `Active Scrum track: <locked_track>` in `start_session` `prompt`/`background` (`none` for non-Scrum helpers; empty `offer` cards pass `PreToolUse`). [RAW-01#1.2, RAW-02#1.2, RAW-04#1.3, RAW-12#1.2, S34]
- Lead via committed logs (`artifact-led handoff`): never write a brief longer than `Why` and `What` to make a Dev ghostwrite chapters 1–3; point to committed `SprintBacklog.md` instead ([[team-and-refinement]]). [RAW-02#1.2, RAW-02#1.3, S34]
- When reshaping commitments or rules (`ProductBacklog.md §1.3` DoD), dispatch a fresh read-only persona subagent to surface blind spots and 2–3 options for PO taste collision ([[ideo-discovery-and-prototypes]]). [RAW-02#1.2, RAW-05#1.3, S29]
- Attach shared-file lists and `0 B` exclusions on parallel streams. Use `complexity-tiered Workflow` pipelines — fast tiers for wide sweeps, strong tiers for `Analyze`, `Organize`, judging, and critics (never weak judges), with memory-aware waves and write-readback checks — for corpus scans, Wiki builds, and multi-lens audits (was blanket Workflow ban until 2026-12-12); skip only trivial 1–2 file edits or chat, and keep builder Workflows out of formal `## 5. Test` ([[independent-test]]). [RAW-02#1.2, RAW-04#1.1, RAW-08#1.2, RAW-08#1.4, RAW-08#1.5]
- Apply 1–2 file edits directly as SM when a fresh review subagent audits them in `## 5. Test`. [RAW-02#1.2, RAW-04#1.2]
- Prefer fresh Developer sessions when one paragraph suffices; reserve shared-context forks for live walkthroughs (forked into an isolated worktree with a disjoint file allowlist and zero self-review). [RAW-02#1.2, S35]
- Enforce `candor-over-sycophancy`: verify premises independently against code and facts, pushing back directly in the first sentence whenever a premise is flawed or suboptimal. [RAW-08#1.5]

## Layered Review and Verification Routing (`who-gets-which-work`)

- Orchestrate `## 5. Test` without raw logs or static guesses across five modes ([[independent-test]], skipping non-board worktree `ScrumBoard.html` checks, [[stateless-board]]): (1) direct SM checks for small diffs, compliance, and commitments; (2) test/validator subagents returning exit codes and key evidence; and (3) fresh zero-bias `review` subagents for large diffs, bug hunts, and every 1–2 file SM edit. [RAW-02#1.2, RAW-04#1.2, RAW-06#1.1, RAW-07#1.3, RAW-08#1.4]
- Pair static checks with (4) live runtime probes (browser, sandboxes, temp profiles) when UI, CLI, or mounting cannot be proven statically, and (5) a fresh Stakeholder critique — Tier-1 read-only `stakeholder` ([[stakeholder-review]]) on pure docs/rules/architecture, or Tier-2 `%TEMP%`/`/tmp` sandbox experiencer ([[stakeholder-sandbox]]) on interactive UX changes (`SubagentStart` injects parent-track commitments into execution, `ideo-scrum:stakeholder`, and practitioner cards while skipping external advisors, blind-test stranger/reader personas, `Explore`, `claude-code-guide`, and `statusline-setup`, never mutating parent `.track`/`.fp`). [RAW-02#1.2, RAW-02#2, RAW-04#1.2, RAW-06#1.1, RAW-08#1.4, RAW-12#1.2]
- Pass zero-leaning multi-option briefs with hard constraints and primary sources ([[escalation-tiers]]). If subagent schemas cap `model` to short aliases, report the limit upfront rather than substituting silently, verify runtime models (`model-alias readback`), and leave UI switches to PO. [RAW-02#1.2, S33, S36]
- On memory-tight hosts, keep Devs single-threaded and queue heavy `## 5. Test` jobs (`--no-daemon` CLI reviewers, headless renders) serially after checking free memory. [RAW-02#1.2, RAW-08#1.2, S33]

## Related nodes

- [[five-roles]] (`roles/five-roles.md`) — roles
- [[escalation-tiers]] (`roles/escalation-tiers.md`) — L1/L2/L3 & 2nd opinions
- [[independent-test]] (`workflows/independent-test.md`) — Ch 5
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — Tier-1 cards
- [[stakeholder-sandbox]] (`roles/stakeholder-sandbox.md`) — Tier-2 sandboxes
- [[team-and-refinement]] (`workflows/team-and-refinement.md`) — pre-What
- [[session-handoff]] (`workflows/session-handoff.md`) — handoff
