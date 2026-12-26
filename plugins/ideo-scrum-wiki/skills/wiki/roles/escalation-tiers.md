---
name: escalation-tiers
description: "L1/L2/L3 decision and escalation bounds by PO intent, silence-never-authorizes-L3 hard stop, bias-free companion second-opinion routing, and formative bounds."
aliases: ["L1 L2 L3 escalation", "no silence L3 approval", "neutral second-opinion brief", "decision intent classification", "formative second opinion"]
sources: [RAW-01#1.2, RAW-02#1.1, RAW-02#1.2, RAW-02#2, RAW-06#1.1, RAW-06#2.2, SG2020, SGEP-2026.1, S33, S36]
updated: "2026-12-26"
---

# L1 / L2 / L3 Decision Escalation Tiers and Bias-Free Counter-Views

Under human value accountability, SM and Devs classify uncertain high-stakes tradeoffs into L1/L2/L3 tiers by PO intent, obtaining bias-free counter-views via companion `second-opinion` (`advisor`) or Tier-1 `stakeholder` while enforcing hard stops on every L3 redline.

```mermaid
flowchart TD
    DEC["Uncertain high-stakes tradeoff"] --> TIER{"L1 / L2 / L3 (by PO intent)"}
    TIER -- "L1: PO present (un-delegated)" --> ASK["Ask PO directly"]
    TIER -- "L2: PO away + delegated (0 L3)" --> SO2["Bias-free second-opinion advisor (or Tier-1 stakeholder)"]
    SO2 --> L2ACT["Notify PO; no timely reply -> SM decides & logs Ch 4"]
    TIER -- "L3: outward, Goal, PO taste/veto, pivot" --> SO3["Bias-free counter-view: pros/cons + rec"]
    SO3 --> STOP["Waiting for PO hard stop (silence != L3 OK)"]
```

## L1 / L2 / L3 Decision and Escalation Tiers

- Classify prior PO statements by decision intent rather than spoken vs written medium, separating exploratory preferences from explicit PO rulings, settled taste commitments, or vetoes (`decision intent classification`). [RAW-01#1.2, SG2020]
- **L1 (PO present, un-delegated)**: surface options directly to the human PO rather than bypassing PO via autonomous second-opinion calls ([[delegation-and-authority]]). [RAW-01#1.2, SG2020]
- **L2 (PO away under written delegation, in-mandate and zero L3 triggers)**: on uncertain tradeoffs within the signed [[delegation-and-authority]] mandate (including evidence conflicting with an exploratory PO preference), notify PO (directly or via [[supporter-relay]]), obtain a bias-free counter-view (via companion `second-opinion` dispatching read-only `advisor` at max reasoning effort — where written L2 PO delegation while PO is away constitutes valid explicit authorization — or Tier-1 `stakeholder` with an explicit `§2.1`/SGEP persona, [[stakeholder-review]]), and absent a timely reply, decide as SM and log counter-evidence plus adoption/rejection rationale in `SprintBacklog.md ## 4. Increment` (or active `IdeoBacklog.md`). [RAW-01#1.2, RAW-02#1.2]
- **L3 (hard-stop escalation — always overrides deadlock avoidance)**: even under full delegation or [[timed-waiting]], any outward/irreversible action (`outward-needs-po`: `git push`, public release, deleting unmerged work, external writes), `Product`/`Product Goal` edit, reversal of an explicit PO taste ruling or veto, or major direction pivot — unless waived item-by-item in the written handover — requires distilling bias-free pros/cons and a recommendation, setting `Waiting for PO`, and stopping hard; **silence or timeout never authorizes L3** (`no silence L3 approval`). [RAW-01#1.2, RAW-06#2.2, SG2020]

## Companion Second-Opinion Carrier and Formative Boundary

- Companion `ideo-scrum-wiki` bundles the on-demand `second-opinion` skill (`skills/second-opinion/SKILL.md`) and hardware read-only `advisor` (`agents/advisor.md` with `model: inherit` + `effort: max` on CC as `ideo-scrum-wiki:advisor`, and dynamic read-only `advisor` preset/tool on DSH under [[dsh-runtime]]), unmounting with zero residue when `ideo-scrum-wiki` or `Config.rules` is `"off"` ([[dual-host-architecture]]; was reusing `ideo-scrum:stakeholder` as the sole second-opinion carrier until 2026-12-26). [RAW-02#1.1, RAW-02#1.2]
- Strip prior chat debate, own drafts, leading framing, and preferred answers before dispatch (`neutral second-opinion brief`): pass only the neutral open question, hard constraints, and clean primary materials (on-disk absolute paths or stripped inline facts), requesting the host's highest available reasoning tier and `max` thinking effort by default (disclosing host alias caps upfront, stopping honestly on unsupported models/efforts without silent fallback, and verifying runtime models via `model-alias readback`, [[context-protection]]). [RAW-02#1.2, S33, S36]
- Developers or SM may explicitly invoke a bias-free `second-opinion` (`advisor`) or Tier-1 `stakeholder` (`Subject matter expert (SME)`, `Governance`, or `§2.1` card, [[stakeholder-review]]) in `## 3. How` or `## 4. Increment` strictly as on-demand formative input (`formative second opinion`, consistent with `second-opinion`'s ban on unsolicited routine-chat triggering) — never replacing non-builder `## 5. Test` verification (`reviewer-required`, [[independent-test]]) and never unilaterally altering scope, AC, user-visible taste, or cross-role rules (route those to SM or PO, [[five-roles]]). [RAW-02#2, RAW-06#1.1, SGEP-2026.1]

## Related nodes

- [[delegation-and-authority]] (`roles/delegation-and-authority.md`) — 100% ceiling & handovers
- [[timed-waiting]] (`workflows/timed-waiting.md`) — 5-minute circuit-breaker
- [[stakeholder-review]] (`roles/stakeholder-review.md`) — Tier-1 `stakeholder` & `§2.1` cards
- [[context-protection]] (`roles/context-protection.md`) — SM routing & `model-alias readback`
- [[dual-host-architecture]] (`architecture/dual-host-architecture.md`) — companion toggle
- [[dsh-runtime]] (`architecture/dsh-runtime.md`) — DSH dynamic `advisor` mount
- [[independent-test]] (`workflows/independent-test.md`) — non-builder `## 5. Test`
- [[five-roles]] (`roles/five-roles.md`) — role entry & Dev bounds
