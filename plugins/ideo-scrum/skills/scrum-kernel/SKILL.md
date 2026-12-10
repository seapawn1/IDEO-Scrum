---
name: scrum-kernel
description: "Use only when summoned for this plugin's product log and Scrum framework: an ideo-scrum role command tells you to load it; the user names ideo-scrum or scrum-kernel for the work; or they ask to create or change the plugin's logs (ProductBacklog.md / product log / 产品日志, SprintBacklog.md / sprint log / 冲刺日志, IdeoBacklog.md / IDEO log / IDEO 日志). When summoned, invoke this skill before answering, even for a brief log edit. For general Scrum, Product Backlog, Product Goal, DoD or role questions without such a summons, answer normally without loading this skill. Once summoned, load it with ideo-kernel before using the product log template and the Memory. It covers Product, Product Goal, DoD, roles and artifacts, not running a Sprint (sprint-kernel). After this skill is summoned, use ideo-kernel's five modes for research; if a new project's product and Product Goal cannot yet be stated, run Empathize and Define to fill the product log."
---

# Scrum Kernel

> Source: quoted and summarized from The Scrum Guide 2020 (Ken Schwaber & Jeff Sutherland) and the Scrum Guide Expansion Pack (Ralph Jocham, John Coleman, Jeff Sutherland); the artifact chapter comes from the Expansion Pack.
> License: the quotations are CC BY-SA 4.0 (© 2020 Ken Schwaber and Jeff Sutherland; © 2025 Ralph Jocham, John Coleman, and Jeff Sutherland); the plugin's own text is MIT.

## The Scrum Guide

Scrum is described in `assets/scrum-guide-2020.md`, the definitive 2020 Scrum Guide by Ken Schwaber & Jeff Sutherland. Scrum is a lightweight framework for addressing complex work, particularly in Product discovery, development, delivery, and value realization. Scrum is based on empirical process control (decisions informed by evidence) and lean thinking (reducing waste and focusing on the flow of value). Scrum is purposefully incomplete, guiding interactions rather than prescribing detailed recipes.

## Why Use Scrum?

Scrum enables Scrum Teams to identify, represent, or measure emergence, embrace uncertainty, respond to change, deliver and validate value frequently, and continuously improve. Scrum fosters collaboration, accountability, and evidence-informed decision-making, fostering the best possible outcomes in a rapidly changing environment. Self-managing Scrum Teams, organized around value, are crucial for creative problem-solving and opportunity capture; non-self-managing Scrum Teams hinder the ability to deal with complexity. Self-managing Scrum Teams are not to be confused with individual self-management.

## Working with the IDEO Kernel

Scrum Sprint is the single delivery track; the IDEO five modes (`ideo-kernel` skill) are the shared toolbox and foundation used across it. Before or during a Sprint, a question about what people want or what counts as good, with no ready answer, never gets a solution first: use the needed IDEO modes (Empathize, Define, Ideate, Prototype, Test) — recording one or two methods in the log they serve, or opening an IDEO log (`IdeoBacklog.md`, Memory `open-ideo-log`) for multi-method or multi-session discovery — and bring the conclusions back to the Product Owner to decide. The same holds for a blank page: most projects can state a Product Goal directly, and when they cannot yet, Empathize has not gone far enough — run Empathize and Define with the five modes to fill the product log (Memory `blank-page`).

*(Author's methodology design for solo + AI teams, 2026-08; revised 2026-11-24 — not part of the Scrum Guide or SGEP.)*

## The Memory

How a solo + AI team keeps its product log and runs its Sprints is in the memory skill (`../memory/SKILL.md`): one list of rules, a line each, with a details file in `../memory/details/` behind the longer ones. The role commands load it after the kernels; if it is not loaded yet, invoke `ideo-scrum:memory` first. A line that ends in `Read details/<file>.md first.` needs that file read before you act on it. When you write the product log or answer a question about how to do it, read the Memory's *The product log* section first, even for a rough answer. The references below are the official texts; the Memory departs from them on purpose in a few places — no Sprint end date, checkpoints instead of the Daily Scrum, a go-ahead before building — and `../memory/details/departures.md` lists them all. Running a Sprint is the sprint-kernel skill's work: the Memory's *Running a Sprint* section has the five stages and the close, and the sprint-kernel skill's `events/` holds the five Scrum events. If session context marks `ideo-scrum rules-layer: off`, skip invoking `ideo-scrum:memory` and reading `../memory/*` across this skill (they do not count as missing text); the official `references/` sources, `../ideo-kernel/` modes and methods, `../../template/`, and `../../board/scrum-board-template.html` remain required.

**Before drafting a Product Goal, even in chat:** read the whole Memory list (`../memory/SKILL.md`) and, in full, `../memory/details/goal-fixed.md`, `../memory/details/product-log.md`, and `references/scrum-artifact-product-backlog.md`, plus the full §1.2 comment in `../../template/product-backlog-template.md`. Use the source to propose one current, medium-term objective about value, not a long-term vision or a list of Sprint deliveries. The Product Owner sets the goal; drafting does not set it or authorize moving on without the Product Owner. Read any other method in full before using it. Wait for the required text; a path, a Skill call without the text, or a partial result is not enough. If the text is unavailable, say what is missing and stop before drafting. If the Product Owner says the draft misapplies the method, reread the `Commitment: Product Goal` passage and the applicable Memory lines, details files, and template comment before redrafting. For Sprint Goal and refinement, see `../sprint-kernel/SKILL.md`.

| File | What it covers | Read when |
| --- | --- | --- |
| `../memory/SKILL.md` | The Memory: how the product log, Sprints, and the IDEO five modes fit together; folders, including `scrum/documents/`; roles; what stays fixed; writing the product log and refining its items. A details file in `../memory/details/` stands behind the longer rules | Starting a project, unsure who does what or where a file goes, or writing, refining, or refreshing the product log |
| `../../template/product-backlog-template.md` | The product log template; the file made from it is `ProductBacklog.md` | Creating a product log |
| `../memory/details/board.md` | The board: one page that shows where the project stands, written from the logs; also the brief for whoever writes it | Asked where the project stands at a glance, or to make or refresh the board |
| `../../board/scrum-board-template.html` | The template the board is written from; the file made from it is `scrum/ScrumBoard.html` | Writing the board |

## Elements of Scrum

### 1. Scrum Theory

Built on three pillars:

- **Transparency** – Making work and value visible for Inspection.
- **Inspection** – Regularly assessing progress and outcomes for Adaptation.
- **Adaptation** – Adjusting plans informed by insights and feedback.

### 2. Scrum Values

**Focus, Openness, Courage, Commitment, and Respect** enable effective teamwork; they support trust.

### 3. Roles / Accountabilities

**Scrum Team** – A small, self-managing, cross-functional, cognitively diverse team consisting of:

- **Product Owner** – Maximizes long-term value, engages Stakeholders, and manages the Product Backlog.
- **Scrum Master** – Guides the Scrum adoption, removes impediments, and fosters continuous improvement.
- **Product Developers** – Deliver Increments every Sprint through their cross-functional capabilities.
- **Stakeholder** – An entity, individual, or group interested in, affected by, or impacting inputs, activities, and outcomes with a direct or indirect interest inside or outside the organization, its Products, or services.
- **Supporter** (a Stakeholder type) – Fosters the climate and environment and participates as requested.
- **AI** – As a tool or also a possible Product Developer, but not to be entirely trusted yet.

*(Here only the Product Owner must be human: see Memory `only-po-human`.)*

### 4. Scrum Events & Activities

Scrum operates in Sprints (iterations of determinate length up to four weeks) with four timeboxed events:

- **Sprint Planning** – Define the Sprint Goal and plan the work.
- **Daily Scrum** – Product Developers align daily on progress toward the Sprint Goal or Product Goal.
- **Sprint Review** – Inspect the Increment, value, and marketplace, and adapt the Product Backlog.
- **Sprint Retrospective** – Reflect and improve the Scrum Team.
- **Refinement** – Clarify upcoming or selected work, formally (as an optional event) or informally.

### 5. Scrum Artifacts & Commitments

- **Product & Definition of Outcome Done** – Product and valuable outcomes that provide evidence of realized benefits.
- **Increment & Definition of Output Done** – A potentially valuable, releasable candidate update for the Product.
- **Product Backlog & Product Goal** – The ordered (sequenced) list of work to achieve a medium-term, more strategic objective.
- **Sprint Backlog & Sprint Goal** – Selected Product Backlog Items and a plan for the Sprint, short-term objective.

---

## The Scrum Artifacts in the Expansion Pack

Scrum’s artifacts provide Transparency about what the Scrum Team and Stakeholders believe will deliver value. Thus, everyone can have the same basis for Inspection and Adaptation.

Each artifact contains a commitment:

For the Product serving the Stakeholders, it is the Definition of Outcome Done. (SGEP added)
For the Increment that is a candidate update for the Product, it is the Definition of Output Done (SGEP renamed).
For the Product Backlog, it is the Product Goal.
For the Sprint Backlog, it is the Sprint Goal.

Upon release of the Increment (output), the Product is what creates value (outcomes). Value is the measurable or observable fulfillment or creation of expectations, needs, or wants from the Stakeholders’ perspective.

These commitments reinforce the pillars of Transparency, Inspection, and Adaptation, enabling empirical process control [27-29]. The Product Goal is fixed for as long as no contrary evidence or observations emerge in the observed Product’s Definition of Outcome Done. The Definition of Output Done is not weakened during the Sprint. So what could be changed instead? It could be the Acceptance Criteria for a specific Product Backlog Item, the implementation or fidelity of a specific feature, or even alternative Product Backlog Items for achieving the Sprint Goal, etc.

If the Product Goal shifts often, it could indicate that something is off, perhaps due to a lack of Focus on what matters. Focus is about being professional and deciding what to work on but also what not to work on.

| Artifact | Reference | Commitment | Read when |
| --- | --- | --- | --- |
| Product | `references/scrum-artifact-product.md` | Definition of Outcome Done | The team needs to define what the Product is (experience vs. platform), identify its Stakeholders, or establish outcome measures for value validation. Also when distinguishing output (Increment) from outcome (realized value). |
| Increment | `references/scrum-artifact-increment.md` | Definition of Output Done | The team negotiates quality standards, inspects whether work meets the Definition of Output Done, or decides if an Increment is releasable. Also when multiple Scrum Teams share a Definition of Output Done. |
| Product Backlog | `references/scrum-artifact-product-backlog.md` | Product Goal | The Product Owner orders the backlog, the team refines PBIs into smaller items, writes Acceptance Criteria or Outcome Criteria, or connects Sprint work to the medium-term Product Goal. Also when evaluating whether a Product Vision should be decomposed into a Product Goal. |
| Sprint Backlog | `references/scrum-artifact-sprint-backlog.md` | Sprint Goal | Sprint Planning is about to start, the Developers need to create or adapt their actionable plan, or the Sprint Goal must be negotiated without endangering it. Also when multiple objectives within one Sprint risk diluting Focus. |

---

## Reference Catalog

| Category | Reference | Contains | Read when |
| --- | --- | --- | --- |
| **Foundation** | `assets/scrum-guide-2020.md` | The definitive 2020 Scrum Guide by Ken Schwaber & Jeff Sutherland | The team is new to Scrum, needs the canonical definitions of roles/events/artifacts, or a dispute about "what Scrum says" must be settled by the source. |
| **SGEP Source** | `assets/scrum-guide-expansion-pack-2026.1.md` | The Scrum Guide Expansion Pack (SGEP) v2026.1, minus its Artifacts and Events chapters — the Artifacts chapters are in `references/`, the Events chapters in the sprint-kernel skill's `events/`. Holds supporting Theory (complexity, emergence, empiricism, lean thinking, cadence), Scrum Values through the OODA lens, Product/Systems/Discovery/Leadership theory, People & Change guidance, and the complete academic reference list (resolves inline citations like `[12-17]` found throughout the reference files). | Specific artifact/event/role content should be looked up in the corresponding reference file first. Read the SGEP source directly when the reference file doesn't cover a topic, when the full theoretical underpinnings are needed, or to look up the full citation for an inline reference marker. |