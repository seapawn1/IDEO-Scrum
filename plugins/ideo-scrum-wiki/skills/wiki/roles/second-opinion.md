---
name: second-opinion
description: "Self-contained bias-free second-opinion protocol reusing read-only stakeholder with SGEP personas, strong reasoning tiers, formative bounds, and L1/L2/L3 escalation."
aliases: ["neutral second-opinion brief", "independent second opinion", "bias-free second opinion", "L1 L2 L3 escalation", "no silence L3 approval"]
sources: [RAW-01#1.2, RAW-02#1.1, RAW-02#1.2, RAW-02#2, RAW-06#1.1, RAW-06#2.2, RAW-12#1.3, SG2020, SGEP-2026.1, S33, S36]
updated: "2026-12-24"
---

# Independent Bias-Free Second Opinions and L1/L2/L3 Escalation

On high-stakes uncertain tradeoffs, SM and Devs obtain an independent counter-view inside IDEO-Scrum via a bias-free brief to a fresh read-only `ideo-scrum:stakeholder` under L1/L2/L3 bounds.

```mermaid
flowchart TD
    DEC["Uncertain high-stakes tradeoff"] --> TIER{"L1 / L2 / L3 (by PO intent)"}
    TIER -- "L1: PO present (un-delegated)" --> ASK["Ask PO directly"]
    TIER -- "L2: PO away + delegated (0 L3)" --> SO2["Bias-free stakeholder (2.1/SME/Gov)"]
    SO2 --> L2ACT["Notify PO; no timely reply -> SM decides & logs Ch 4"]
    TIER -- "L3: outward, Goal, PO taste/veto, pivot" --> SO3["Bias-free stakeholder: pros/cons + rec"]
    SO3 --> STOP["Waiting for PO hard stop (silence != L3 OK)"]
```

## Self-Contained Packaging and `stakeholder` Carrier

- Keep second opinions 100% self-contained inside IDEO-Scrum — never naming, binding, or requiring any external marketplace plugin or external skill. [RAW-02#1.2]
- Strip prior chat debate, own drafts, leading framing, and preferred answers before dispatch (`neutral second-opinion brief`): pass only the neutral pending question, hard constraints, and clean primary materials (paths or verbatim excerpts). [RAW-02#1.2, S36]
- Reuse Tier-1 cross-host hardware read-only `ideo-scrum:stakeholder` (`agents/stakeholder.md` on CC, read-only `stakeholder` on DSH, zero `Bash`, [[stakeholder-review]]) and explicitly assign one SGEP identity in the prompt — a `<track>/scrum/ProductBacklog.md §2.1` role card (`scrum/...` on single-root/`.` track; user/product), `Subject matter expert (SME)` (technical feasibility), or `Governance` (convention/authority compliance) — so `stakeholder` never halts asking who to embody. [RAW-02#1.1, RAW-02#1.2, RAW-02#2, RAW-12#1.3, SGEP-2026.1]
- Because `stakeholder` loads `ideo-kernel` and `scrum-kernel` upfront ([[five-roles]]), reserve second opinions for consequential, high-rework, or genuinely uncertain tradeoffs rather than routine code. [RAW-02#1.1, RAW-02#1.2]
- Require a high-capability reasoning model tier (never hardcoding vendor model versions and never downgrading to lightweight fast tiers to judge tradeoffs); disclose host schema alias caps upfront and verify the runtime model via `model-alias readback` ([[context-protection]]). [RAW-02#1.2, S33, S36]

## Master vs Developer Formative Boundary

- Developers may summon a bias-free `stakeholder` (`Subject matter expert (SME)`) in `## 3. How` or `## 4. Increment` strictly as formative input — never replacing non-builder `## 5. Test` verification (`reviewer-required`, [[independent-test]]) and never unilaterally altering scope, AC, user-visible taste, or cross-role rules (route those to SM or PO, [[five-roles]]). [RAW-02#2, RAW-06#1.1]

## L1 / L2 / L3 Decision and Escalation Tiers

- Classify prior PO statements by decision intent rather than spoken vs written medium, separating exploratory preferences from explicit PO rulings, settled taste commitments, or vetoes. [RAW-01#1.2, SG2020]
- **L1 (PO present, un-delegated)**: surface options directly to the human PO rather than bypassing PO via autonomous second-opinion calls ([[delegation-and-authority]]). [RAW-01#1.2, SG2020]
- **L2 (PO away under written delegation, in-mandate and zero L3 triggers)**: on uncertain tradeoffs within the signed [[delegation-and-authority]] mandate (including evidence conflicting with an exploratory PO preference), notify PO (directly or via [[supporter-relay]]), run a bias-free `stakeholder` second opinion, and absent a timely reply, decide as SM and log counter-evidence plus adoption/rejection rationale in `SprintBacklog.md ## 4. Increment` (or active `IdeoBacklog.md`). [RAW-01#1.2, RAW-02#1.2]
- **L3 (hard-stop escalation — always overrides deadlock avoidance)**: even under full delegation or [[timed-waiting]], any outward/irreversible action (`outward-needs-po`: `git push`, public release, deleting unmerged work, external writes), `Product`/`Product Goal` edit, reversal of an explicit PO taste ruling or veto, or major direction pivot — unless waived item-by-item in the written handover — requires distilling second-opinion pros/cons and a recommendation, setting `Waiting for PO`, and stopping hard; **silence or timeout never authorizes L3**. [RAW-01#1.2, RAW-06#2.2, SG2020]

## Related nodes

- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — 100% ceiling & handovers
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — `stakeholder` & `§2.1` cards
- [[context-protection]] (`roles/context-protection.md`) — SM routing & `model-alias readback`
- [[timed-waiting]] (`workflows/timed-waiting.md`) — 5-minute circuit-breaker
- [[independent-test]] (`workflows/independent-test.md`) — non-builder `## 5. Test`
- [[five-roles]] (`roles/five-roles.md`) — role entry & Dev bounds
