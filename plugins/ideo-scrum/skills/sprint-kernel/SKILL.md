---
name: sprint-kernel
description: "Use only when summoned to open, run, resume or close this plugin's Sprint: an ideo-scrum role command tells you to load it for Sprint work; the user names ideo-scrum or sprint-kernel for that work; or they ask to create or change the plugin's logs (ProductBacklog.md / 产品日志, SprintBacklog.md / sprint log / 冲刺日志) and the work involves a Sprint. When summoned, invoke this skill before answering, even for a brief request. General Sprint, Sprint Goal, Sprint Backlog, Planning, Review or Retro questions alone are not a summons: answer normally without loading this skill. Once summoned, use scrum-kernel first for the product log and roles, and read the matching Scrum event source in `events/` in full before planning or writing the log. Covers the five Scrum events in `events/`, the Sprint Backlog and Sprint Goal, and pulling IDEO modes across Why, Refinement, What, How, Increment and Test (with no Sprint end date)."
---

# Sprint Kernel

> Source: the events and Sprint Backlog excerpts are from the Scrum Guide Expansion Pack v2026.1 (Ralph Jocham, John Coleman, Jeff Sutherland); the 3 Sprint methods in `methods/` and the rest of this guide are the plugin author's.
> License: the quotations are CC BY-SA 4.0 (© 2025 Ralph Jocham, John Coleman, and Jeff Sutherland); the author-original methods and plugin text are MIT.

A Sprint turns selected Product Backlog Items into a usable Increment toward the Product Goal. This kernel holds what running a Sprint takes: the five Scrum events in `events/`, the Sprint Backlog and Sprint Goal source text, the three Sprint methods in `methods/`, the sprint log template (`../../template/sprint-backlog-template.md`), and on-demand links to the IDEO toolbox (`../ideo-kernel/SKILL.md`). The Product, Product Backlog, Product Goal, Definitions of Done, and roles stay in the scrum-kernel skill (`../scrum-kernel/SKILL.md`); load and read it first if it is not loaded yet.

## The Scrum Events in the Expansion Pack

**Mandatory source reading — read the event text in full before acting:** the five event files in `events/` are the core reference of every Sprint stage. Before entering, facilitating, drafting for, or advancing any major Sprint stage or Scrum event — Sprint container rules, Sprint Planning (Why, What, How), progress inspection (Daily Scrum), Sprint Review, or Sprint Retrospective — **you must read the corresponding source file under `events/` in full** (together with `../scrum-kernel/references/scrum-artifact-sprint-backlog.md` for the Sprint Goal and Sprint Backlog, and `../scrum-kernel/references/scrum-artifact-product-backlog.md` when refining items or Acceptance Criteria). Reading the summary table below never substitutes for reading the full source file; if a required file has not been read in full yet, read it first before drafting or deciding.

Scrum combines four timeboxed events for Inspection and Adaptation within a containing fifth event of determinate consistent length, the Sprint. These events support the Scrum pillars of Transparency, Inspection, and Adaptation. Releases enable value, ideally, continuously. Infrequent releases lead to delayed result feedback.

A timebox is a stipulated maximum amount of elapsed time from beginning to end for a defined event, not to be confused with an expectation to use that full amount of time. The purpose of a timebox in Scrum is to foster the selection of essential work, creating Focus to achieve desired results quickly.

Events create cadence and minimize the need for other meetings not part of Scrum. Ideally, each event is held at the same time and place to reduce complexity [12-17] and foster the formation of habits. Skilled facilitation improves effectiveness. Ineffective events risk losing emphasis on the Sprint Goal, Product Goal, Transparency, Inspection, Adaptation, and Scrum Values.

Each event has its own purpose and should include deep, meaningful work. Together, the Scrum events provide a scaffold of Transparency to inspect and adapt, pause, and reflect. The Scrum events support structured thinking and working, effectiveness, and a balanced workload. (SGEP is influenced by Cynefin and Evidence-Based Management)

Communication is key to ensuring the Scrum Team and Supporters Focus on the right thing. Apart from the Sprint, events may consume less time as long as coherence is not lost.

| Event | Reference | Purpose | Read when (mandatory before the event or stage) |
| --- | --- | --- | --- |
| The Sprint | `events/scrum-event-sprint.md` | Container event that turns ideas into value through an iteration of determinate length. Provides Focus, stability, and a cadence for Inspection and Adaptation toward the Product Goal. | Opening or governing a Sprint: understanding what cannot change during a Sprint, when cancellation by the Product Owner is appropriate, how shorter cycles affect learning and risk, or why frequent releasing matters for result feedback. |
| Sprint Planning | `events/scrum-event-sprint-planning.md` | Initiate the Sprint by defining the Sprint Goal (Why), selecting Product Backlog Items (What), and creating an actionable plan (How). Where the Scrum Team gives Focus and creates commitment. | Before drafting a Sprint Goal, selecting or mapping items, or designing the solution plan (How) — even as a rough candidate in chat. Also when Sprints are chronically overloaded (consult SGEP guidance on buffers and slack). |
| Daily Scrum | `events/scrum-event-daily-scrum.md` | Product Developers inspect progress toward the Sprint Goal and adapt the Sprint Backlog for the next day. Provides Focus, cohesion, urgency, and fosters self-management. | Inspecting progress toward the Sprint Goal at a checkpoint, adapting the actionable plan in the Sprint Backlog, surfacing impediments, curbing excess work in progress, or deciding what to do once the Sprint Goal is met. |
| Sprint Review | `events/scrum-event-sprint-review.md` | Inspect the Sprint outcome with Stakeholders and collaboratively determine future adaptations. Inspects the Increment, Product Goal, Product Backlog, market, and Definition of Outcome Done. | Preparing or running Sprint Review: inspecting the working Increment, Definition of Output Done, and Definition of Outcome Done signals with Stakeholders, adapting the Product Backlog (or Product Goal), and returning incomplete PBIs. |
| Sprint Retrospective | `events/scrum-event-sprint-retrospective.md` | Plan ways to increase quality and effectiveness. The Scrum Team inspects how the last Sprint went and identifies the most helpful changes to improve. | Closing a Sprint: inspecting interactions, processes, tools, and the Definition of Output Done, surfacing broken assumptions, checking follow-through from prior Retrospectives, and distilling the highest-leverage improvements. |

Ongoing **Product Backlog Refinement** (an emergent activity across Sprints, or an optional formal event in SGEP) is covered in `../scrum-kernel/references/scrum-artifact-product-backlog.md`; the sprint log created from `../../template/sprint-backlog-template.md` is `SprintBacklog.md`.

---

> Source: Scrum Guide Expanded v2026.1, "The Scrum Artifacts in the Expansion Pack"
> License: CC BY-SA 4.0 (c) 2025 Ralph Jocham, John Coleman, Jeff Sutherland
> Local reference: [Sprint Backlog](../scrum-kernel/references/scrum-artifact-sprint-backlog.md).

## Sprint Backlog

The Sprint Backlog is an artifact. It is composed of the Sprint Goal (the why for the Sprint), the set of Product Backlog Items selected (the what, also known as the forecast) for the Sprint, and often has an actionable plan for delivering the Increment (the how). It provides Transparency (work clarity) throughout the Sprint.

The Sprint Backlog is a plan by and for the Product Developers. It is the Product Developers' viewpoint of the understood work to achieve the Sprint Goal (the why for the Sprint). Suppose a suboptimal scenario where most items in the Sprint Backlog are continually unrelated to the Product Goal. In that case, the Focus and Commitment Scrum Values are not being upheld.

Within the context of the Sprint Goal, the Product Developers update their plan, even the forecast, throughout the Sprint as more is learned. The Sprint Backlog should have enough work to get started, e.g., start with one or two Product Backlog Items toward the Sprint Goal. (SG2017 idea brought back) The Product Developers inspect their progress toward the Sprint Goal in the Daily Scrum or more often. Product Developers learn to adapt and respond to uncertainty.

### Commitment: Sprint Goal

To attain coherence, the Sprint Goal is a commitment created and owned by the Scrum Team (SG2020 Developers owned the commitment). The Sprint Goal is the single unifying objective (coherent with the Product Goal) of the Sprint (the why) for the Product Developers, created in Sprint Planning. Delivery of the Sprint Goal is a commitment by the Product Developers. The Sprint Backlog (including the why, the what, and, often, the how) provides Focus and flexibility regarding the evolving work, thus improving Transparency.

The Sprint Goal encourages the Scrum Team to work together rather than on separate initiatives. If the work turns out to be different from what the Product Developers expected, the Product Developers collaborate with the Product Owner to negotiate possibilities within the Sprint without affecting the Sprint Goal. No one tells the Product Developers how to size or do their work.

If there are multiple objectives, as long as they are coherent with the Product Goal it might be ok. Be careful. Consider the trade off of context switching and focus. The Scrum Team should strive to attain balance over time –– balancing current team capabilities and climate, current stakeholder value, potential stakeholder value and time to value. (SGEP considers DevSecOps)

---

## Sprint Methods

Each of the 3 Sprint methods is listed once; read its `methods/<file>.md` in full before use.

| Method | Sprint Stage | Document | Trigger |
| --- | --- | --- | --- |
| End-State Goal | Why | `methods/end-state-goal.md` | When a draft Product Goal or Sprint Goal reads like a task checklist — reframe it into one observable post-delivery value outcome inside the commitment table. |
| Risk & Fear Questions | Why | `methods/risk-questions.md` | Right after drafting a goal when happy-path optimism hides fragile premises — assume future failure and turn 2–5 risky assumptions into checkable risk-and-question pairs. |
| Sprint Map | What | `methods/sprint-map.md` | When opening Sprint `### Map` on demand and selected PBIs look like disconnected rows — sketch the 5–15 step target actor-to-outcome experience `flowchart TD` tagging affected `(PBI-xxx)`. |

---

## Using IDEO Modes & Stakeholders Across a Sprint

The IDEO five modes (`../ideo-kernel/SKILL.md`) are the shared discovery toolbox across Sprint stages — read each mode or method in full before use. **Match ceremony to uncertainty:** clear, low-risk small fixes may leave `### Map` and `### HMW` blank and go straight to `## How`; whenever `### Risk & Fear Questions` lists risks or genuine design, architecture, or UX tradeoffs exist, frame neutral `### HMW` questions (`../ideo-kernel/methods/how-might-we-questions.md`) and diverge in `## How` (`../ideo-kernel/modes/ideate.md`) — Developers may not self-exempt (waivers require explicit PO sign-off at the Gate). **Pull Stakeholders forward when blind spots matter:** per SGEP Refinement, PO, SM, or Developers may summon a fresh `stakeholder` (using a `ProductBacklog.md` `### Stakeholders` role card or one identity fitted to the question) during `Refinement`, risk checks, or contested `How` tradeoffs — skip on mechanical internal fixes.

| Sprint stage | On-demand IDEO mode & focal methods | When to pull it in |
| --- | --- | --- |
| **Why** | `methods/end-state-goal.md`, `methods/risk-questions.md` | Frame an observable Sprint Goal and checkable risk questions (no Gate after `Why`) |
| **Refinement** | Empathize / Define (`../ideo-kernel/modes/empathize.md`, `../ideo-kernel/modes/define.md`) + `stakeholder` | Clarify PBIs, acceptance criteria, size, test criteria, and blind spots before `Gate (Refinement → What)` |
| **What** | Define (`../ideo-kernel/modes/define.md`, `methods/sprint-map.md`, `../ideo-kernel/methods/how-might-we-questions.md`) | Sketch `### Map` and neutral `### HMW` (omittable on clear small fixes; mandatory before `How` on risks/tradeoffs unless PO waives) |
| **How** | Ideate (`../ideo-kernel/modes/ideate.md`, `../ideo-kernel/methods/cross-domain-reference-scan.md`, `../ideo-kernel/methods/independent-solution-sketches.md`) + `stakeholder` | Diverge concrete options, check outside reactions on contested UX/tradeoffs, and collide with PO taste before locking slices |
| **Increment** | Prototype (`../ideo-kernel/modes/prototype.md`, `../ideo-kernel/methods/prototype-to-decide.md`, `../ideo-kernel/methods/identify-a-variable.md`) | Build rough disposable mockups for risky assumptions while keeping prototypes strictly out of the formal Increment |
| **Test** | Test (`../ideo-kernel/modes/test.md`, `../ideo-kernel/methods/testing-with-users.md`, `../ideo-kernel/methods/feedback-capture-matrix.md`) + `stakeholder` | Behavior-based learning with users, AI actors, or formal PO/SM-summoned Stakeholder reviews — distinct from Output Done verification |
